#!/usr/bin/env python3
"""Generate one HTML page per prompt from the local LM Studio server (Inkling 2 Mini).

Port of lm-studio-optimization/qwen4-creativity/harness/generate.py (the Qwen4
run), same single-turn request shape; only model and sampling differ. Settings
are the best config from lm-studio-optimization/inkling-2-mini-benchmark/README.md:
oMLX 0.8 + DSpark, ctx 65536 (both from LM Studio's per-model default config),
temp 1.0 / top_p 1.0 / min_p 0 / repeat 1.0, effort medium (0.7), max 32768.
Note: LM Studio drops request `reasoning_effort` for this non-hub model; the
effective effort is the default in the model dir's chat_template.jinja (0.7).

Reads prompts.md, sends each task as a single-turn chat (system = shared
preamble, user = task prompt), streams the reply, and writes per-task:

  runs/<run>/<ID>/request.json   exact request body
  runs/<run>/<ID>/reasoning.md   the model's thinking
  runs/<run>/<ID>/content.md     the visible reply
  runs/<run>/<ID>/index.html     extracted HTML (if any)
  runs/<run>/<ID>/meta.json      timing, token usage, finish reason, extraction status

Already finished tasks (meta.json present) are skipped, so the script can be
re-run to resume. Stdlib only.

Usage:
  python3 harness/generate_local.py --run r1                 # all 18 tasks
  python3 harness/generate_local.py --run r1 --only F1-T3 D2  # a task, or a whole theme
  python3 harness/generate_local.py --list                    # print parsed task ids
"""
import argparse
import json
import random
import re
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPTS = ROOT / "prompts.md"

MODEL = "inkling-2-mini-oq4e-mtp"
SAMPLING = {"temperature": 1.0, "top_p": 1.0, "min_p": 0, "repeat_penalty": 1.0}
MAX_TOKENS = 32768
REASONING_EFFORT = "medium"


def parse_prompts(text):
    """Return (preamble, {task_id: prompt}). Fences are lines that start with ```."""
    lines = text.splitlines()
    blocks = []  # (heading context, block text)
    theme = tier = None
    section = None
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

    preamble = None
    tasks = {}
    for section, theme, tier, body in blocks:
        if section and section.startswith("公共前言"):
            preamble = body
        elif theme and tier:
            tasks[f"{theme}-{tier}"] = body
    if not preamble:
        sys.exit("could not find the shared preamble in prompts.md")
    if len(tasks) != 18:
        sys.exit(f"expected 18 tasks in prompts.md, parsed {len(tasks)}: {sorted(tasks)}")
    return preamble, tasks


def extract_html(content):
    """Return (html, status). status: ok | unclosed | bare | none."""
    blocks = re.findall(r"```html[^\n]*\n(.*?)```", content, re.S | re.I)
    if blocks:
        return max(blocks, key=len).strip() + "\n", "ok"
    m = re.search(r"```html[^\n]*\n(.*)", content, re.S | re.I)
    if m:  # reply was cut off before the closing fence
        return m.group(1).strip() + "\n", "unclosed"
    m = re.search(r"(<!DOCTYPE html.*|<html.*)", content, re.S | re.I)
    if m:
        return m.group(1).strip() + "\n", "bare"
    return None, "none"


def stream_chat(base_url, body, timeout):
    req = urllib.request.Request(
        f"{base_url}/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "Authorization": "Bearer lmstudio"},
    )
    reasoning, content = [], []
    usage, finish = None, None
    t0 = time.time()
    t_first = t_first_content = None
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        for raw in resp:
            line = raw.decode("utf-8", "replace").strip()
            if not line.startswith("data:"):
                continue
            data = line[5:].strip()
            if data == "[DONE]":
                break
            chunk = json.loads(data)
            if chunk.get("usage"):
                usage = chunk["usage"]
            for choice in chunk.get("choices", []):
                delta = choice.get("delta") or {}
                r = delta.get("reasoning_content") or delta.get("reasoning")
                c = delta.get("content")
                if (r or c) and t_first is None:
                    t_first = time.time()
                if r:
                    reasoning.append(r)
                if c:
                    if t_first_content is None:
                        t_first_content = time.time()
                    content.append(c)
                if choice.get("finish_reason"):
                    finish = choice["finish_reason"]
    t_end = time.time()
    return {
        "reasoning": "".join(reasoning),
        "content": "".join(content),
        "usage": usage,
        "finish_reason": finish,
        "seconds_total": round(t_end - t0, 1),
        "seconds_to_first_token": round(t_first - t0, 1) if t_first else None,
        "seconds_thinking": round(t_first_content - t_first, 1) if t_first and t_first_content else None,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", help="run name, e.g. r1 (output goes to runs/<run>/)")
    ap.add_argument("--only", nargs="*", help="task ids (F1-T2) or theme ids (D3)")
    ap.add_argument("--base-url", default="http://localhost:1234/v1")
    ap.add_argument("--timeout", type=int, default=3600, help="seconds per request")
    ap.add_argument("--shuffle", action="store_true", help="run tasks in random order")
    ap.add_argument("--max-tokens", type=int, default=MAX_TOKENS, help="output limit incl. thinking (default 32768)")
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()

    preamble, tasks = parse_prompts(PROMPTS.read_text())
    if args.list:
        for tid, p in tasks.items():
            print(f"{tid}  {p.splitlines()[0][:90]}")
        return
    if not args.run:
        ap.error("--run is required")

    ids = list(tasks)
    if args.only:
        ids = [t for t in ids if any(t == o or t.startswith(o + "-") for o in args.only)]
    if args.shuffle:
        random.shuffle(ids)

    run_dir = ROOT / "runs" / args.run
    run_dir.mkdir(parents=True, exist_ok=True)
    if not (run_dir / "run.json").exists():
        (run_dir / "run.json").write_text(json.dumps({
            "runner": "LM Studio chat/completions (single turn)",
            "model": MODEL, "runtime": "oMLX 0.8.0 + DSpark, ctx 65536",
            "reasoning_effort": REASONING_EFFORT + " (0.7, from chat_template.jinja default)",
            "sampling": SAMPLING, "max_tokens": args.max_tokens,
            "started_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        }, ensure_ascii=False, indent=2))
    for n, tid in enumerate(ids, 1):
        out = run_dir / tid
        if (out / "meta.json").exists():
            print(f"[{n}/{len(ids)}] {tid}: done already, skipping")
            continue
        out.mkdir(parents=True, exist_ok=True)
        body = {
            "model": MODEL,
            "messages": [
                {"role": "system", "content": preamble},
                {"role": "user", "content": tasks[tid]},
            ],
            "max_tokens": args.max_tokens,
            "reasoning_effort": REASONING_EFFORT,
            "stream": True,
            "stream_options": {"include_usage": True},
            **SAMPLING,
        }
        (out / "request.json").write_text(json.dumps(body, ensure_ascii=False, indent=2))
        print(f"[{n}/{len(ids)}] {tid}: generating ...", flush=True)
        try:
            r = stream_chat(args.base_url, body, args.timeout)
        except Exception as e:  # keep going; no meta.json means it will be retried next run
            print(f"    error: {e!r}")
            (out / "error.txt").write_text(repr(e))
            continue

        (out / "reasoning.md").write_text(r["reasoning"])
        (out / "content.md").write_text(r["content"])
        html, status = extract_html(r["content"])
        if html:
            (out / "index.html").write_text(html)
        usage = r["usage"] or {}
        completion = usage.get("completion_tokens")
        gen_seconds = r["seconds_total"] - (r["seconds_to_first_token"] or 0)
        meta = {
            "id": tid,
            "runner": "lmstudio",
            "model": MODEL,
            "sampling": SAMPLING,
            "reasoning_effort": REASONING_EFFORT,
            "max_tokens": args.max_tokens,
            "finish_reason": r["finish_reason"],
            "extract_status": status,
            "html_bytes": len(html.encode()) if html else 0,
            "reasoning_chars": len(r["reasoning"]),
            "usage": usage,
            "seconds_total": r["seconds_total"],
            "seconds_to_first_token": r["seconds_to_first_token"],
            "seconds_thinking": r["seconds_thinking"],
            # decode speed, measured from the first streamed token
            "tokens_per_second": round(completion / gen_seconds, 1) if completion and gen_seconds > 0 else None,
            "finished_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        }
        (out / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2))
        (out / "error.txt").unlink(missing_ok=True)
        print(
            f"    {r['finish_reason']}, html {status} ({meta['html_bytes']} B), "
            f"{completion} tokens, {r['seconds_total']} s"
        )


if __name__ == "__main__":
    main()
