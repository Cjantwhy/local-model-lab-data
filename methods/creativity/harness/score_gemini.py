#!/usr/bin/env python3
"""Second, independent scorer: Gemini via the Antigravity CLI (`agy`).

For each task, one read-only `agy -p` call (--mode plan) with a JSON schema. The
prompt carries the general part of rubric.md, the task's theme section, the task
text, the design spec (combo runs), the capture record, and the list of screenshot
and source files to open. Gemini does not see Claude's scores or reports.

The script, not the model, computes total = A + B + 2C + D + E (0 when A = 1).

Writes runs/<run>/gemini/<ID>.json (+ <ID>.raw.json, the agy reply) and, when all
are done, runs/<run>/scores_gemini.json in the scores.json shape (plus fid/fidNote).
Finished tasks are skipped.

Usage limits: when a call fails, `agy usage` is read; if a Gemini limit is at 0%,
the reset time goes to runs/<run>/gemini/quota.json and the script exits 75
(the caller sleeps and reruns). Other failures: one retry, then the task is left
for the next run and the script exits 1.

Usage:
  python3 harness/score_gemini.py --run combo-r2
  python3 harness/score_gemini.py --run combo-r2 --only D2-T3 --model gemini-4-neon-high
"""
import argparse
import datetime as dt
import json
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_codex import PROMPTS, QUOTA_EXIT, ROOT, parse_prompts  # noqa: E402

MAX_SHOTS = 14

SCHEMA = {
    "type": "object",
    "properties": {
        "fail": {"type": "string", "description": "Empty if the page runs (A >= 2). If A = 1: 2-3 sentences in Chinese on what error and its effect."},
        "failShort": {"type": "string", "description": "If A = 1: at most 12 Chinese characters. Otherwise empty."},
        "A": {"type": "integer", "minimum": 1, "maximum": 5},
        "B": {"type": "integer", "minimum": 1, "maximum": 5},
        "C": {"type": "integer", "minimum": 1, "maximum": 5},
        "D": {"type": "integer", "minimum": 1, "maximum": 5},
        "E": {"type": "integer", "minimum": 1, "maximum": 5},
        "why": {"type": "array", "items": {"type": "string"}, "minItems": 5, "maxItems": 5,
                "description": "One reason per dimension A..E, in Chinese, citing concrete visible things."},
        "cp": {"type": "array", "items": {"type": "integer", "minimum": 0, "maximum": 1}, "minItems": 2, "maxItems": 2},
        "t1": {"type": "array", "items": {"type": "integer", "minimum": 0, "maximum": 1},
               "description": "T1 tasks: exactly 8 entries in the order of the T1 checklist. Other tiers: empty array."},
        "fid": {"type": "integer", "minimum": 0, "maximum": 5, "description": "Design fidelity 1-5; 0 if there is no design spec."},
        "fidNote": {"type": "string"},
        "note": {"type": "string", "description": "One-sentence verdict in Chinese."},
    },
    "required": ["fail", "failShort", "A", "B", "C", "D", "E", "why", "cp", "t1", "fid", "fidNote", "note"],
}

INSTRUCTIONS = """You are an independent judge in a creativity test of AI-generated web pages. Score ONE page, strictly by the rubric below. Another judge scores the same pages separately; you never see their scores. Do not open any file other than the ones listed for this task (in particular, never open scores*.json, report.json, RESULTS*.md, STATUS.md or anything under reference/). Do not run shell commands: only open and read the listed files.

How to judge:
1. Open the screenshots (PNG files; names say what each shows: the time point in seconds like t045, an automatic action, or "extra-..." for interactions the page itself invented). Open at most {max_shots}; prefer the first one, every "extra-" one, and those named in the theme's screenshot plan.
2. Read the page source (index.html) to verify what the screenshots cannot show: whether interactions really work, whether numbers are consistent, whether anything that unfolds over time finishes within 5 minutes.
3. Read the capture record below: console errors, page errors, failed requests and frame rate are measured facts.
4. Score A-E from 1 to 5 using the rubric's descriptions literally. If A = 1 (blank, syntax error, incomplete code), fill "fail" and "failShort" and set B-E to 1, cp to [0, 0], t1 to all zeros.
5. Write every text field in Chinese, concrete: name what you see (copy on the page, objects, numbers, colours). No empty praise.
{fid_rule}
Total is computed from your A-E; do not compute it.

=== Rubric (general part) ===
{rubric_general}

=== This task's theme: screenshot plan, 2 checkpoints, and (T1 only) the 8 required items ===
{rubric_theme}

=== Task {tid} (tier {tier}) — the exact prompt the page was generated from ===
{task}
{design}
=== Capture record (measured by the headless browser) ===
{capture}

=== Files for this task (paths relative to the current directory) ===
Page source: {html}
Screenshots, in order:
{shots}
"""

FID_RULE = """6. Design fidelity: a designer wrote the spec below and a separate coder built the page from it. Score "fid" 1-5 (5: core idea, composition, copy and interactions of the spec are all there; 3: the main body is there but some key ideas are lost; 1: the spec was basically not followed) and say in "fidNote" what the spec's core idea was and what was built, lost or changed."""
NO_FID = """6. There is no design spec for this run: set "fid" to 0 and "fidNote" to an empty string."""


def rubric_parts(tid):
    text = (ROOT / "rubric.md").read_text()
    general = text.split("## 各主题截图方案")[0]
    theme = tid.split("-")[0]
    m = re.search(rf"^### {theme}\b.*?(?=^### |^## |\Z)", text, re.S | re.M)
    return general.strip(), (m.group(0).strip() if m else "")


def agy_limits():
    """Gemini rows of `agy usage`: [(window, percent_left, reset_epoch)]."""
    try:
        out = subprocess.run(["agy", "usage"], capture_output=True, text=True, timeout=60).stdout
    except Exception:
        return []
    rows = []
    for line in out.splitlines():
        parts = [p.strip() for p in line.split("\t")]
        if len(parts) >= 4 and parts[0].lower().startswith("gemini"):
            try:
                pct = float(parts[2].rstrip("%"))
                reset = dt.datetime.fromisoformat(parts[3].replace("Z", "+00:00")).timestamp()
            except ValueError:
                continue
            rows.append((parts[1], pct, reset))
    return rows


def quota_block():
    """If a Gemini window is exhausted, return {"message", "reset_at"} (the latest exhausted window's reset)."""
    dead = [r for r in agy_limits() if r[1] <= 0]
    if not dead:
        return None
    reset = max(r[2] for r in dead)
    return {"message": "; ".join(f"Gemini {w}: {p:.0f}% left" for w, p, _ in dead), "reset_at": reset}


def score_one(tid, task, run_dir, args, has_design):
    d = run_dir / tid
    out = run_dir / "gemini"
    gen, theme = rubric_parts(tid)
    shots = sorted((d / "shots").glob("*.png")) if (d / "shots").exists() else []
    cap = (d / "capture.json").read_text() if (d / "capture.json").exists() else "(no capture record)"
    design = ""
    if has_design and (d / "design" / "design.md").exists():
        design = f"\n=== Design spec the coder was given (written by the designer) ===\n{(d / 'design' / 'design.md').read_text()}\n"
    html = d / "index.html"
    prompt = INSTRUCTIONS.format(
        max_shots=MAX_SHOTS, fid_rule=FID_RULE if has_design else NO_FID, rubric_general=gen, rubric_theme=theme,
        tid=tid, tier=tid.split("-")[1], task=task, design=design, capture=cap[:6000],
        html=html.relative_to(ROOT) if html.exists() else "(none: the model produced no page)",
        shots="\n".join(f"- {s.relative_to(ROOT)}" for s in shots) or "(none)")
    (out / f"{tid}.prompt.txt").write_text(prompt)
    schema = out / "schema.json"
    cmd = ["agy", "-p", prompt, "--model", args.model, "--output-format", "json", "--json-schema", str(schema),
           "--mode", "plan", "--print-timeout", f"{args.timeout}s"]
    for attempt in (1, 2):
        t0 = time.time()
        try:
            p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=args.timeout + 120)
            rc, stdout, stderr = p.returncode, p.stdout, p.stderr
        except subprocess.TimeoutExpired:
            rc, stdout, stderr = "timeout", "", "timeout"
        secs = round(time.time() - t0, 1)
        (out / f"{tid}.raw.json").write_text(stdout or stderr)
        try:
            data = json.loads(stdout)
        except (json.JSONDecodeError, TypeError):
            data = {}
        so = data.get("structured_output")
        if rc == 0 and data.get("status") == "SUCCESS" and isinstance(so, dict):
            return finish(tid, so, data, secs, out)
        q = quota_block()
        if q:
            return {"quota": q}
        print(f"    {tid}: attempt {attempt} failed (rc {rc}, status {data.get('status')}): "
              f"{(stderr or stdout or '')[-300:]}", flush=True)
    return None


def finish(tid, so, data, secs, out):
    r = {k: so.get(k) for k in ("A", "B", "C", "D", "E", "why", "cp", "fid", "fidNote", "note")}
    if tid.endswith("T1"):
        r["t1"] = (list(so.get("t1") or []) + [0] * 8)[:8]
    if (so.get("A") or 1) <= 1:
        r = {"total": 0, "fail": so.get("fail", ""), "failShort": so.get("failShort", ""), "note": so.get("note", "")}
        if tid.endswith("T1"):
            r["t1"] = [0] * 8
    else:
        r["total"] = r["A"] + r["B"] + 2 * r["C"] + r["D"] + r["E"]
        if not r.get("fid"):
            r.pop("fid", None), r.pop("fidNote", None)
    u = data.get("usage") or {}
    r["_gen"] = {"seconds": secs, "tokens": u.get("total_tokens"), "turns": data.get("num_turns")}
    (out / f"{tid}.json").write_text(json.dumps(r, ensure_ascii=False, indent=2))
    print(f"    {tid}: total {r['total']}, {u.get('total_tokens')} tokens, {secs} s", flush=True)
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--model", default="gemini-4-neon-high")
    ap.add_argument("--timeout", type=int, default=900, help="seconds per agy call")
    args = ap.parse_args()
    _, tasks = parse_prompts(PROMPTS.read_text())
    run_dir = ROOT / "runs" / args.run
    out = run_dir / "gemini"
    out.mkdir(parents=True, exist_ok=True)
    (out / "schema.json").write_text(json.dumps(SCHEMA, indent=2))
    has_design = any((run_dir / t / "design").exists() for t in tasks)
    ids = [t for t in tasks if not args.only or any(t == o or t.startswith(o + "-") for o in args.only)]
    failed = False
    for n, tid in enumerate(ids, 1):
        if (out / f"{tid}.json").exists():
            continue
        print(f"[{n}/{len(ids)}] {tid}: scoring (gemini {args.model}) ...", flush=True)
        r = score_one(tid, tasks[tid], run_dir, args, has_design)
        if r and r.get("quota"):
            q = r["quota"]
            (out / "quota.json").write_text(json.dumps({**q, "hit_at": time.strftime("%Y-%m-%d %H:%M:%S"),
                "reset_at_local": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(q["reset_at"]))},
                ensure_ascii=False, indent=2))
            print(f"== Gemini usage limit: {q['message']}; reset {time.strftime('%m-%d %H:%M', time.localtime(q['reset_at']))}", flush=True)
            sys.exit(QUOTA_EXIT)
        if r is None:
            failed = True
    (out / "quota.json").unlink(missing_ok=True)
    done = {t: json.loads((out / f"{t}.json").read_text()) for t in tasks if (out / f"{t}.json").exists()}
    if len(done) == len(tasks):
        merged = {t: {k: v for k, v in s.items() if not k.startswith("_")} for t, s in done.items()}
        (run_dir / "scores_gemini.json").write_text(json.dumps(merged, ensure_ascii=False, indent=2))
        print(f"wrote runs/{args.run}/scores_gemini.json")
    print(f"gemini scored {len(done)}/{len(tasks)}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
