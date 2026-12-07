#!/usr/bin/env python3
"""Two-stage generation: Qwen designs, GPT (Codex CLI) builds.

Stage 1, designer: the local Qwen4-35B-A3B (LM Studio) gets a designer system
message (the same technical constraints as the shared preamble, but asked for a
written design spec, no code) and the task prompt unchanged. Sampling, reasoning
effort and max tokens are the same as the qwen4-r1 run.

Stage 2, engineer: Codex gets exactly what generate_codex.py sends (shared
preamble + no-tools line + task), followed by the designer's spec and an
instruction to build it faithfully. So the only difference from a gpt run is
the spec, and the only difference from the qwen run is who writes the code.

Stage 3, syntax fix (on by default; --no-fix for the combo-r1 setup): every
inline script of the page goes through `node --check`; if any fails, Codex is
asked to fix only those errors (harness/fix_syntax.py, up to --rounds rounds).

Stage 4, runtime fix (on for runs created from combo-r3 on; --no-runtime-fix to
leave it out): the page is opened in headless Chromium (runtime_check.mjs); if
it is graded fatal (blank, loop stopped, NaN on the page, 3+ errors), Codex is
asked for a minimal SEARCH/REPLACE patch (harness/fix_runtime.py, up to
--rt-rounds rounds). Whether a run has this stage is fixed in its run.json
("runtime_fix"), so re-running an older run never adds it.

Per task, in runs/<run>/<ID>/:
  design/request.json   request sent to Qwen
  design/reasoning.md   Qwen's thinking
  design/design.md      the design spec (what Codex receives)
  design/meta.json      Qwen tokens, time, finish reason
  prompt.txt, events.jsonl, content.md, reasoning.md, index.html, meta.json
                        Codex stage, same files as generate_codex.py
  check.json, index.orig.html, fix/r<N>/
                        syntax check and fix (see fix_syntax.py)
  runtime.json, runtime/, runtime_fix.json, index.pre-runtime.html, fix-rt/r<N>/
                        runtime check and fix (see fix_runtime.py)

Designs run one at a time on the local server; each finished design is handed
to a pool of --jobs Codex workers right away. Finished stages are skipped on
re-run (design/meta.json, meta.json).

Usage:
  python3 harness/generate_combo.py --run combo-r1
  python3 harness/generate_combo.py --run combo-r1 --only D2-T3 --jobs 1
  python3 harness/generate_combo.py --run combo-r1 --design-only     # stage 1 only
"""
import argparse
import json
import subprocess
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_codex import PROMPTS, QUOTA_EXIT, ROOT, STOP, QuotaExhausted, build_prompt, do_task, parse_prompts  # noqa: E402
from fix_syntax import fix_task  # noqa: E402
from fix_runtime import fix_task as fix_runtime_task  # noqa: E402

# Same as qwen4-creativity/harness/generate.py (the qwen4-r1 run)
QWEN_MODEL = "qwen4-35b-a3b"
SAMPLING = {"temperature": 1.0, "top_p": 0.95, "top_k": 20, "min_p": 0, "presence_penalty": 0}
QWEN_MAX_TOKENS = 32768
QWEN_EFFORT = "high"

DESIGNER_SYSTEM = """You are a creative director and visual designer with a strong eye for visual design. You design; a front-end / creative developer will build your design. You do not write code.

The developer will build it as one self-contained HTML file, under these technical constraints:
- All CSS and JS inline. JS libraries and web fonts may come from a CDN. No external images, video, audio, or 3D model files: every graphic is made with CSS, SVG, Canvas, or code.
- 3D scenes use Three.js 0.170.0.
- All visible text on the page is in English.
- If anything on the page unfolds over time, it must fully play out within 5 minutes of the page being opened.
- It runs in a 1440×900 desktop browser window.

Write a design spec for the task the user gives you, in English Markdown. Cover:
- The concept: your idea and interpretation, and what should surprise or stay with the visitor.
- Mood, palette (hex values) and typography (named web fonts).
- Layout or scene composition, section by section or object by object, with sizes and positions.
- All visible copy, word for word.
- Every interaction, animation and change over time: what triggers it, what happens, how long it takes.
- The small details that make it feel finished.

Be concrete enough that two developers would build the same thing. If the task lists numbered requirements, say how your design meets each one. Do not write HTML, CSS or JS. Aim for roughly 800–1500 words."""

ENGINEER_NOTE = """---

A designer has already written the design spec below for this task. Build it faithfully: keep its concept, layout, copy, palette, typography, interactions and timing. Where the spec is vague, decide in its spirit. Where it is technically impossible or breaks the technical requirements, make the smallest change that works and keeps its intent. If it conflicts with the design task's own requirements, the task wins.

Design spec:

"""


def stream_chat(base_url, body, timeout):
    req = urllib.request.Request(
        f"{base_url}/chat/completions", data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "Authorization": "Bearer lmstudio"})
    reasoning, content, usage, finish = [], [], None, None
    t0 = time.time()
    t_first = None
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
            for ch in chunk.get("choices", []):
                d = ch.get("delta") or {}
                r, c = d.get("reasoning_content") or d.get("reasoning"), d.get("content")
                if (r or c) and t_first is None:
                    t_first = time.time()
                if r:
                    reasoning.append(r)
                if c:
                    content.append(c)
                if ch.get("finish_reason"):
                    finish = ch["finish_reason"]
    total = round(time.time() - t0, 1)
    return {"reasoning": "".join(reasoning), "content": "".join(content).strip(), "usage": usage or {},
            "finish_reason": finish, "seconds_total": total,
            "gen_seconds": total - ((t_first - t0) if t_first else 0)}


def design(tid, task, args, out, n, total):
    """Stage 1. Returns the spec text, or None on failure."""
    d = out / "design"
    if (d / "meta.json").exists():
        print(f"[{n}/{total}] {tid}: design done already", flush=True)
        return (d / "design.md").read_text()
    d.mkdir(parents=True, exist_ok=True)
    body = {"model": args.designer, "messages": [{"role": "system", "content": DESIGNER_SYSTEM},
                                                  {"role": "user", "content": task}],
            "max_tokens": QWEN_MAX_TOKENS, "reasoning_effort": QWEN_EFFORT, "stream": True,
            "stream_options": {"include_usage": True}, **SAMPLING}
    (d / "request.json").write_text(json.dumps(body, ensure_ascii=False, indent=2))
    print(f"[{n}/{total}] {tid}: designing (qwen) ...", flush=True)
    for attempt in (1, 2):
        try:
            r = stream_chat(args.base_url, body, args.timeout)
        except Exception as e:
            r = {"content": "", "finish_reason": f"error: {e!r}"}
        if r["content"] and r["finish_reason"] == "stop":
            break
        print(f"    {tid}: design attempt {attempt} failed ({r['finish_reason']}, {len(r['content'])} chars)", flush=True)
    else:
        (d / "error.txt").write_text(f"finish_reason {r['finish_reason']}\n\n{r['content'][-2000:]}")
        if r.get("reasoning") is not None:
            (d / "reasoning.md").write_text(r["reasoning"])
        return None
    (d / "reasoning.md").write_text(r["reasoning"])
    (d / "design.md").write_text(r["content"] + "\n")
    u = r["usage"]
    meta = {"id": tid, "model": args.designer, "sampling": SAMPLING, "reasoning_effort": QWEN_EFFORT,
            "max_tokens": QWEN_MAX_TOKENS, "attempts": attempt, "finish_reason": r["finish_reason"],
            "design_chars": len(r["content"]), "design_words": len(r["content"].split()), "usage": u,
            "seconds_total": r["seconds_total"],
            "tokens_per_second": round(u["completion_tokens"] / r["gen_seconds"], 1)
            if u.get("completion_tokens") and r["gen_seconds"] > 0 else None,
            "finished_at": time.strftime("%Y-%m-%d %H:%M:%S")}
    (d / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2))
    (d / "error.txt").unlink(missing_ok=True)
    print(f"    {tid}: design ok, {meta['design_words']} words, {u.get('completion_tokens')} tokens, "
          f"{r['seconds_total']} s", flush=True)
    return r["content"]


def build(tid, prompt, preamble, args, run_dir, n, total):
    """Stage 2 (Codex builds the page), then, unless --no-fix, stage 3: syntax check + fix,
    then, if the run has it, stage 4: runtime check + fix."""
    do_task(tid, prompt, args, run_dir, n, total)
    if not args.no_fix and (run_dir / tid / "meta.json").exists():
        fix_task(run_dir / tid, preamble, args)
    if args.runtime_fix and (run_dir / tid / "meta.json").exists() and not STOP.is_set():
        fix_runtime_task(run_dir / tid, preamble, argparse.Namespace(
            model=args.model, effort=args.effort, timeout=args.timeout,
            rounds=args.rt_rounds, max_lines=args.max_lines, check_only=False))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--designer", default=QWEN_MODEL)
    ap.add_argument("--base-url", default="http://localhost:1234/v1")
    ap.add_argument("--model", default="gpt-6.2-sol")
    ap.add_argument("--effort", default="high")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--timeout", type=int, default=2400, help="seconds per call (either stage)")
    ap.add_argument("--design-only", action="store_true")
    ap.add_argument("--no-fix", action="store_true", help="skip the syntax check + fix step (combo-r1 had none)")
    ap.add_argument("--rounds", type=int, default=2, help="max fix rounds per page")
    ap.add_argument("--no-runtime-fix", action="store_true", help="new run without the runtime check + fix step")
    ap.add_argument("--rt-rounds", type=int, default=2, help="max runtime fix rounds per page")
    ap.add_argument("--max-lines", type=int, default=60, help="reject a runtime patch that changes more lines")
    args = ap.parse_args()

    preamble, tasks = parse_prompts(PROMPTS.read_text())
    ids = [t for t in tasks if not args.only or any(t == o or t.startswith(o + "-") for o in args.only)]
    run_dir = ROOT / "runs" / args.run
    run_dir.mkdir(parents=True, exist_ok=True)
    rj = run_dir / "run.json"
    if not rj.exists():  # keep the first start date across resumed runs
        rj.write_text(json.dumps({
            "runner": "qwen design (LM Studio) + codex exec", "designer": args.designer,
            "designer_sampling": SAMPLING, "designer_effort": QWEN_EFFORT, "model": args.model,
            "reasoning_effort": args.effort,
            "syntax_fix": None if args.no_fix else {"check": "node --check on every inline script", "max_rounds": args.rounds},
            "runtime_fix": None if args.no_runtime_fix else {
                "check": "runtime_check.mjs: headless Chromium 8 s + scroll/slider/mouse probe; fatal = blank, loop stopped, "
                         "SyntaxError, NaN on the page or 3+ errors", "max_rounds": args.rt_rounds,
                "patch": "SEARCH/REPLACE blocks", "max_changed_lines": args.max_lines},
            "codex_version": subprocess.run(["codex", "--version"], capture_output=True, text=True).stdout.strip(),
            "started_at": time.strftime("%Y-%m-%d %H:%M:%S")}, ensure_ascii=False, indent=2))

    # the run's own setting decides (older runs have no "runtime_fix" key: never added afterwards)
    args.runtime_fix = bool(json.loads(rj.read_text()).get("runtime_fix"))

    with ThreadPoolExecutor(max_workers=args.jobs) as ex:
        futs = []
        for n, tid in enumerate(ids, 1):
            spec = design(tid, tasks[tid], args, run_dir / tid, n, len(ids))
            if spec is None or args.design_only or STOP.is_set():
                continue  # after a usage limit, Qwen keeps designing (local, free); pages wait for the reset
            prompt = build_prompt(preamble, tasks[tid]) + "\n" + ENGINEER_NOTE + spec.strip() + "\n"
            futs.append(ex.submit(build, tid, prompt, preamble, args, run_dir, n, len(ids)))
        for f in futs:
            try:
                f.result()
            except QuotaExhausted:
                pass
    nd = sum((run_dir / t / "design" / "meta.json").exists() for t in ids)
    nc = sum((run_dir / t / "meta.json").exists() for t in ids)
    nf = sum((run_dir / t / "index.orig.html").exists() for t in ids)
    nr = sum((run_dir / t / "index.pre-runtime.html").exists() for t in ids)
    print(f"finished: {nd}/{len(ids)} designs, {nc}/{len(ids)} pages, {nf} pages went through a syntax fix"
          + (f", {nr} through a runtime fix" if args.runtime_fix else ""))
    if STOP.is_set():
        print(f"stopped on the Codex usage limit; rerun after the reset (exit {QUOTA_EXIT})", flush=True)
        sys.exit(QUOTA_EXIT)
    (run_dir / "quota.json").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
