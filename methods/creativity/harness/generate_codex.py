#!/usr/bin/env python3
"""Generate one HTML page per prompt with the Codex CLI (OpenAI GPT models).

Each task is one non-interactive `codex exec` run in an empty temporary
directory, read-only sandbox, no session saved. The prompt is the shared
preamble + the task, plus one line asking Codex not to use tools (Codex is an
agent; the Qwen run was a plain single-turn chat). Per task it writes:

  runs/<run>/<ID>/prompt.txt     exact text sent to codex
  runs/<run>/<ID>/events.jsonl   codex --json event stream
  runs/<run>/<ID>/reasoning.md   reasoning summaries, if codex emits any
  runs/<run>/<ID>/content.md     the final message
  runs/<run>/<ID>/index.html     extracted HTML (if any)
  runs/<run>/<ID>/meta.json      model, effort, tokens, time, tool calls, extraction status

Tasks with meta.json are skipped, so re-running resumes. A failed codex call
(non-zero exit, timeout, empty reply) is retried once; if it still fails the
reason goes to error.txt, no meta.json is written, and the next run of this
script tries the task again.

Usage:
  python3 harness/generate_codex.py --run gpt-r1                    # all 18, 3 at a time
  python3 harness/generate_codex.py --run gpt-r1 --only F1-T3 D2    # some tasks / themes
  python3 harness/generate_codex.py --run gpt-r1 --model gpt-6.2-sol --effort high --jobs 3
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPTS = ROOT / "prompts.md"

DEFAULT_MODEL = "gpt-6.2-sol"
DEFAULT_EFFORT = "high"
NO_TOOLS = (
    "Do not run any shell commands, read files, or write files. "
    "Answer in a single final message that contains only the ```html code block."
)


QUOTA_EXIT = 75  # exit code meaning "Codex usage limit hit; rerun after the reset time"
STOP = threading.Event()  # set once any call hits the usage limit: no new Codex calls start
QUOTA = {}  # what the first limit error said: message, reset_at (epoch seconds or None)


class QuotaExhausted(Exception):
    pass


def detect_quota(stdout, stderr):
    """Return {"message", "reset_at"} if this codex call stopped on a usage limit, else None."""
    msgs = []
    for line in stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "error":
            msgs.append(ev.get("message") or "")
        elif ev.get("type") == "turn.failed":
            msgs.append((ev.get("error") or {}).get("message") or "")
    msgs.append(stderr or "")
    for m in msgs:
        if LIMIT_RE.search(m):
            return {"message": m.strip()[:1000], "reset_at": parse_reset(m)}
    return None


# Seen 2026-12-05 (codex-cli 0.173.0, exit 1 after ~7 s, empty stderr), as an "error" event and a "turn.failed" event:
#   You’ve hit your usage limit. Upgrade to Pro (...), visit ... to purchase more credits or try again at 9:58 PM.
# Other versions reportedly say "try again at Apr 30th, 2026 11:21 AM" or "try again in 2 hours 5 minutes".
LIMIT_RE = re.compile(r"usage limit|hit your limit|rate limit|usage_limit|quota exceeded|purchase more credits", re.I)


def parse_reset(msg, now=None):
    """Epoch seconds of the reset time in a limit message (local time), or None."""
    import datetime as dt
    now = now or dt.datetime.now()
    m = re.search(r"try again in ((?:\s*\d+\s*(?:days?|d|hours?|hrs?|h|minutes?|mins?|m|seconds?|secs?|s)\b[\s,and]*)+)", msg, re.I)
    if m:
        secs = 0
        for v, u in re.findall(r"(\d+)\s*([a-z]+)", m.group(1), re.I):
            u = u.lower()
            secs += int(v) * (86400 if u.startswith("d") else 3600 if u.startswith("h") else 60 if u.startswith("m") else 1)
        return (now + dt.timedelta(seconds=secs)).timestamp() if secs else None
    m = re.search(r"try again at\s+(?:([A-Za-z]{3,9})\.?\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(\d{4})?,?\s*)?"
                  r"(\d{1,2})(?::(\d{2}))?\s*([AaPp])\.?[Mm]\.?", msg)
    if not m:
        return None
    mon, day, year, hh, mm, ap = m.groups()
    h = int(hh) % 12 + (12 if ap.lower() == "p" else 0)
    t = dt.time(h, int(mm or 0))
    if mon:
        try:
            d = dt.datetime.strptime(f"{mon[:3]} {day} {year or now.year}", "%b %d %Y").date()
        except ValueError:
            return None
        return dt.datetime.combine(d, t).timestamp()
    when = dt.datetime.combine(now.date(), t)
    if when <= now:  # a bare clock time means its next occurrence
        when += dt.timedelta(days=1)
    return when.timestamp()


def note_quota(q, run_dir):
    """Record the first limit hit, stop new calls, and write runs/<run>/quota.json for the supervisor."""
    if not STOP.is_set():
        QUOTA.update(q)
        STOP.set()
        (run_dir / "quota.json").write_text(json.dumps(
            {**q, "hit_at": time.strftime("%Y-%m-%d %H:%M:%S"),
             "reset_at_local": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(q["reset_at"])) if q.get("reset_at") else None},
            ensure_ascii=False, indent=2))
        print(f"== Codex usage limit: {q['message'][:200]} (reset {q.get('reset_at')}); no new Codex calls", flush=True)


def parse_prompts(text):
    """Return (preamble, {task_id: prompt}). Fences are lines that start with ```."""
    lines = text.splitlines()
    blocks = []
    theme = tier = section = None
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("## "):
            section = line[3:].strip()
            m = re.match(r"([FD]\d)\b", section)
            theme = m.group(1) if m else None
            tier = None
        elif line.startswith("### "):
            m = re.match(r"(T\d)\b", line[4:].strip())
            tier = m.group(1) if m else None
        elif line.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            blocks.append((section, theme, tier, "\n".join(lines[i + 1 : j]).strip()))
            i = j
        i += 1
    preamble, tasks = None, {}
    for section, theme, tier, body in blocks:
        if section and section.startswith("公共前言"):
            preamble = body
        elif theme and tier:
            tasks[f"{theme}-{tier}"] = body
    if not preamble or len(tasks) != 18:
        sys.exit(f"prompts.md: preamble {'ok' if preamble else 'missing'}, {len(tasks)} tasks (expected 18)")
    return preamble, tasks


def extract_html(content):
    """Return (html, status). status: ok | unclosed | bare | none."""
    blocks = re.findall(r"```html[^\n]*\n(.*?)```", content, re.S | re.I)
    if blocks:
        return max(blocks, key=len).strip() + "\n", "ok"
    m = re.search(r"```html[^\n]*\n(.*)", content, re.S | re.I)
    if m:
        return m.group(1).strip() + "\n", "unclosed"
    m = re.search(r"(<!DOCTYPE html.*|<html.*)", content, re.S | re.I)
    if m:
        return m.group(1).strip() + "\n", "bare"
    return None, "none"


def build_prompt(preamble, task):
    return f"{preamble}\n\n{NO_TOOLS}\n\n---\n\nDesign task:\n\n{task}\n"


def run_codex(prompt, model, effort, timeout, out):
    """One codex exec call. Returns dict with content, events, usage, seconds, returncode."""
    with tempfile.TemporaryDirectory(prefix="codex-task-") as cwd:
        last = Path(cwd).parent / f"{Path(cwd).name}-last.md"
        cmd = [
            "codex", "exec",
            "-m", model,
            "-c", f'model_reasoning_effort="{effort}"',
            "-s", "read-only",
            "--skip-git-repo-check", "--ephemeral", "--json",
            "-o", str(last),
            "-C", cwd,
            "-",
        ]
        t0 = time.time()
        try:
            p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=timeout)
            rc, stdout, stderr = p.returncode, p.stdout, p.stderr
        except subprocess.TimeoutExpired as e:
            rc, stdout, stderr = "timeout", (e.stdout or b"").decode() if isinstance(e.stdout, bytes) else (e.stdout or ""), "timeout"
        secs = round(time.time() - t0, 1)
        content = last.read_text() if last.exists() else ""
        last.unlink(missing_ok=True)
    (out / "events.jsonl").write_text(stdout)
    if stderr:
        (out / "stderr.txt").write_text(stderr[-20000:])
    usage, reasoning, tool_calls, agent_msgs = {}, [], 0, []
    for line in stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "turn.completed" and ev.get("usage"):
            u = ev["usage"]  # several turns would be summed
            for k, v in u.items():
                if isinstance(v, (int, float)):
                    usage[k] = usage.get(k, 0) + v
        item = ev.get("item") or {}
        if ev.get("type") == "item.completed":
            t = item.get("type")
            if t == "reasoning":
                reasoning.append(item.get("text") or json.dumps(item.get("summary", ""), ensure_ascii=False))
            elif t == "agent_message":
                agent_msgs.append(item.get("text", ""))
            elif t in ("command_execution", "file_change", "mcp_tool_call", "web_search"):
                tool_calls += 1
    if not content and agent_msgs:
        content = agent_msgs[-1]
    return {"quota": detect_quota(stdout, stderr), "rc": rc, "content": content, "usage": usage, "reasoning": "\n\n".join(reasoning),
            "tool_calls": tool_calls, "seconds": secs, "stderr_tail": (stderr or "")[-600:]}


def do_task(tid, prompt, args, run_dir, n, total):
    out = run_dir / tid
    if (out / "meta.json").exists():
        print(f"[{n}/{total}] {tid}: done already, skipping", flush=True)
        return
    if STOP.is_set():
        return
    out.mkdir(parents=True, exist_ok=True)
    (out / "prompt.txt").write_text(prompt)
    print(f"[{n}/{total}] {tid}: generating ...", flush=True)
    for attempt in (1, 2):
        r = run_codex(prompt, args.model, args.effort, args.timeout, out)
        if r["quota"]:  # not this task's fault: leave it unfinished, it is redone after the reset
            (out / "quota.txt").write_text(r["quota"]["message"])
            note_quota(r["quota"], run_dir)
            raise QuotaExhausted(tid)
        if r["rc"] == 0 and r["content"].strip():
            break
        print(f"    {tid}: attempt {attempt} failed (exit {r['rc']}): {r['stderr_tail'][-300:]}", flush=True)
    else:
        (out / "error.txt").write_text(f"exit {r['rc']}\n{r['stderr_tail']}")
        return
    (out / "quota.txt").unlink(missing_ok=True)
    (out / "content.md").write_text(r["content"])
    (out / "reasoning.md").write_text(r["reasoning"])
    html, status = extract_html(r["content"])
    if html:
        (out / "index.html").write_text(html)
    u = r["usage"]
    meta = {
        "id": tid,
        "runner": "codex exec",
        "model": args.model,
        "reasoning_effort": args.effort,
        "attempts": attempt,
        "finish_reason": "completed",
        "extract_status": status,
        "html_bytes": len(html.encode()) if html else 0,
        "tool_calls": r["tool_calls"],
        # same shape as the Qwen run so the site builder reads both
        "usage": {
            "prompt_tokens": u.get("input_tokens"),
            "completion_tokens": u.get("output_tokens"),
            "completion_tokens_details": {"reasoning_tokens": u.get("reasoning_output_tokens")},
            "raw": u,
        },
        "seconds_total": r["seconds"],
        "tokens_per_second": round(u["output_tokens"] / r["seconds"], 1) if u.get("output_tokens") and r["seconds"] else None,
        "finished_at": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    (out / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2))
    (out / "error.txt").unlink(missing_ok=True)
    print(f"    {tid}: html {status} ({meta['html_bytes']} B), {u.get('output_tokens')} out tokens "
          f"({u.get('reasoning_output_tokens')} reasoning), {r['tool_calls']} tool calls, {r['seconds']} s", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True, help="run name, output goes to runs/<run>/")
    ap.add_argument("--only", nargs="*", help="task ids (F1-T2) or theme ids (D3)")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--effort", default=DEFAULT_EFFORT, help="low | medium | high | xhigh | max")
    ap.add_argument("--jobs", type=int, default=3, help="tasks run at the same time")
    ap.add_argument("--timeout", type=int, default=2400, help="seconds per codex call")
    args = ap.parse_args()

    preamble, tasks = parse_prompts(PROMPTS.read_text())
    ids = list(tasks)
    if args.only:
        ids = [t for t in ids if any(t == o or t.startswith(o + "-") for o in args.only)]
    run_dir = ROOT / "runs" / args.run
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "run.json").write_text(json.dumps(
        {"runner": "codex exec", "model": args.model, "reasoning_effort": args.effort,
         "codex_version": subprocess.run(["codex", "--version"], capture_output=True, text=True).stdout.strip(),
         "started_at": time.strftime("%Y-%m-%d %H:%M:%S")}, ensure_ascii=False, indent=2))
    with ThreadPoolExecutor(max_workers=args.jobs) as ex:
        futs = [ex.submit(do_task, tid, build_prompt(preamble, tasks[tid]), args, run_dir, n, len(ids))
                for n, tid in enumerate(ids, 1)]
        for f in futs:
            try:
                f.result()
            except QuotaExhausted:
                pass
    done = sum((run_dir / t / "meta.json").exists() for t in ids)
    print(f"finished: {done}/{len(ids)} tasks have output")
    if STOP.is_set():
        sys.exit(QUOTA_EXIT)
    (run_dir / "quota.json").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
