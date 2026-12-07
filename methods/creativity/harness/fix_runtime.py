#!/usr/bin/env python3
"""Runtime check + fix step for generated pages (runs after fix_syntax.py).

Check: harness/runtime_check.mjs opens the page in headless Chromium for ~8 s,
then scrolls, sweeps sliders and moves the mouse. It grades the page:
  fatal    blank canvas, animation loop stopped, SyntaxError, NaN in the DOM,
           3+ errors                                  -> fixed here
  minor    other errors, page keeps running           -> recorded only
  network  CDN/network failures even after retries    -> inconclusive, not fixed
  ok

Fix (fatal pages only, up to --rounds rounds):
  - Codex gets the shared preamble + no-tools line, a plain description of
    what went wrong (with the source lines the errors point to), the design
    spec if there is one (for intent only), the attempts that already failed,
    and the whole page.
  - It answers with SEARCH/REPLACE blocks, not a whole page. They are applied
    here; a block that does not match exactly once, or a patch over
    --max-lines changed lines, is rejected.
  - The result must pass `node --check` and the runtime check again, and may
    not be fatal. Otherwise it is discarded: every round starts from the same
    page (never from a failed attempt), and learns what the earlier rounds
    tried and what they led to.
  - If no round succeeds the page stays as it was.

Per task, in runs/<run>/<ID>/:
  runtime.json, runtime/       the check of the current page
  runtime_fix.json             {"severity", "flags", "rounds": [...], "fixed", "severity_after"}
  index.pre-runtime.html       the page before the fix (only when a fix was kept)
  fix-rt/r<N>/                 prompt.txt, events.jsonl, content.md, patch.txt,
                               index.html, runtime.json, meta.json of each round

Tasks with runtime_fix.json are skipped. Usage:
  python3 harness/fix_runtime.py --run combo-r3
  python3 harness/fix_runtime.py --run combo-r3 --only D2-T2
  python3 harness/fix_runtime.py --run combo-r3 --check-only    # grade only, change nothing
"""
import argparse
import difflib
import json
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fix_syntax import check as syntax_check  # noqa: E402
from generate_codex import (NO_TOOLS, PROMPTS, QUOTA_EXIT, ROOT, STOP, QuotaExhausted,  # noqa: E402
                            note_quota, parse_prompts, run_codex)

CHECKER = ROOT / "harness" / "runtime_check.mjs"
SR = re.compile(r"<<<<<<< SEARCH\n(.*?)\n=======\n(.*?)\n?>>>>>>> REPLACE", re.S)

FIX_NOTE = """---

The HTML file below was written for a design task. Its scripts parse, but when the page is opened in Chromium (1440×900, waiting 8 seconds, then scrolling through it, dragging every slider from end to end and moving the mouse) it does not work:

{problems}
{design}{attempts}
Find the cause of these problems and fix it with the smallest possible change. Do not redesign, restyle, rename, reformat or "improve" anything else. Keep the page's look and behaviour as it was clearly meant to be.

Answer only with one or more SEARCH/REPLACE blocks, nothing else. Each SEARCH part must be copied exactly from the file (whitespace included) and occur exactly once in it; keep it short, just enough lines to be unique:

<<<<<<< SEARCH
exact lines from the file
=======
the lines that replace them
>>>>>>> REPLACE

```html
{html}
```
"""


def check_runtime(run, rel, timeout=300):
    """Run runtime_check.mjs on one page; return its runtime.json (or a synthetic fatal result)."""
    p = subprocess.run(["node", str(CHECKER), "--run", run, "--page", rel],
                       capture_output=True, text=True, timeout=timeout, cwd=ROOT)
    f = ROOT / "runs" / run / Path(rel).parent / "runtime.json"
    if p.returncode != 0 or not f.exists():
        return {"severity": "fatal", "flags": ["checkFailed"], "notes": [(p.stderr or p.stdout)[-500:]],
                "pageErrors": [], "consoleErrors": []}
    return json.loads(f.read_text())


def describe(rt, html):
    """Plain-language list of what went wrong, with the source lines errors point to."""
    lines = html.splitlines()
    src = lambda n: lines[n - 1].strip()[:200] if 0 < n <= len(lines) else ""
    out = []
    flags = rt.get("flags", [])
    if any(f.startswith("blank") for f in flags):
        s = rt.get("shot8") or {}
        c = s.get("canvasOnly") or s
        what = "the main <canvas>, with the HTML overlays hidden," if s.get("region") == "canvas" else "the whole page"
        out.append(f"- Blank picture: at 3 s and at 8 s {what} is one flat tone (about {c.get('topColor')}); "
                   "nothing of the scene is visible." + ("" if rt.get("pageErrors") or rt.get("consoleErrors")
                                                         else " No error is thrown, so look for values that end up NaN/Infinity or a render step that produces nothing."))
    if "loopStopped" in flags:
        out.append("- The requestAnimationFrame loop stops: the page requested frames at first, then none after an exception, "
                   "so all animation and interaction that depends on it freezes.")
    nan = (rt.get("nanLoad") or []) + [x for x in (rt.get("nanProbe") or []) if x not in (rt.get("nanLoad") or [])]
    if nan:
        when = "right after loading" if rt.get("nanLoad") else "after the scrolling / slider / mouse interaction"
        out.append(f"- NaN reaches the page {when}: " + "; ".join(nan[:5]))
    seen = set()
    for e in (rt.get("pageErrors") or []) + (rt.get("consoleErrors") or []):
        key = e["msg"]
        if key in seen:
            continue
        seen.add(key)
        n = sum(1 for x in (rt.get("pageErrors") or []) + (rt.get("consoleErrors") or []) if x["msg"] == key)
        when = "while loading" if e["phase"] == "load" else "during the interaction"
        out.append(f"- Error {when}{f' ({n}×)' if n > 1 else ''}: {e['msg']}")
        for fr in e.get("at", [])[:3]:
            out.append(f"    at line {fr['line']}{' in ' + fr['fn'] if fr.get('fn') else ''}: {src(fr['line'])}")
    for n in rt.get("notes", []):
        if n.startswith("aborted"):
            out.append(f"- The check could not finish: {n}")
    return "\n".join(out) or "- (no details)"


def apply_patch(html, content):
    """Apply SEARCH/REPLACE blocks. Returns (new_html, None) or (None, reason)."""
    blocks = SR.findall(content.replace("\r\n", "\n"))
    if not blocks:
        return None, "no SEARCH/REPLACE blocks in the answer"
    for k, (old, new) in enumerate(blocks, 1):
        n = html.count(old)
        if n != 1:
            return None, f"block {k}: SEARCH text found {n} times (must be exactly once)"
        html = html.replace(old, new, 1)
    return html, None


def changed(a, b):
    return sum(1 for l in difflib.unified_diff(a.splitlines(), b.splitlines(), lineterm="", n=0)
               if l[:1] in "+-" and not l.startswith(("+++", "---")))


def fix_task(d, preamble, args):
    run = d.parent.name
    rf = d / "runtime_fix.json"
    if rf.exists() or not (d / "index.html").exists() or STOP.is_set():
        return
    html = (d / "index.html").read_text()
    rt = check_runtime(run, f"{d.name}/index.html")
    result = {"severity": rt["severity"], "flags": rt.get("flags", []), "rounds": [], "fixed": False}
    print(f"    {d.name}: runtime {rt['severity']} {' '.join(rt.get('flags', []))}", flush=True)
    if rt["severity"] == "fatal" and not getattr(args, "check_only", False):
        problems = describe(rt, html)
        spec = d / "design" / "design.md"
        design = ("\nThe design spec the page was built from, for intent only (do not add anything from it):\n\n"
                  f"<design>\n{spec.read_text().strip()}\n</design>\n") if spec.exists() else ""
        attempts = []
        for rnd in range(1, args.rounds + 1):
            out = d / "fix-rt" / f"r{rnd}"
            out.mkdir(parents=True, exist_ok=True)
            att = ("\nEarlier attempts that did not work (the page below is the original, without them); "
                   "do not repeat them:\n\n" + "\n\n".join(attempts) + "\n") if attempts else ""
            prompt = f"{preamble}\n\n{NO_TOOLS}\n\n" + FIX_NOTE.format(problems=problems, design=design, attempts=att, html=html.strip())
            (out / "prompt.txt").write_text(prompt)
            print(f"    {d.name}: runtime fix round {rnd} (codex) ...", flush=True)
            r = run_codex(prompt, args.model, args.effort, args.timeout, out)
            if r["quota"]:  # leave runtime_fix.json unwritten: redone after the reset
                note_quota(r["quota"], d.parent)
                raise QuotaExhausted(d.name)
            (out / "content.md").write_text(r["content"])
            rec = {"round": rnd, "rc": r["rc"], "seconds": r["seconds"],
                   "output_tokens": r["usage"].get("output_tokens"), "tool_calls": r["tool_calls"]}
            new, why = apply_patch(html, r["content"]) if r["rc"] == 0 else (None, f"codex exit {r['rc']}")
            patch = "\n\n".join(f"<<<<<<< SEARCH\n{a}\n=======\n{b}\n>>>>>>> REPLACE" for a, b in SR.findall(r["content"]))
            (out / "patch.txt").write_text(patch)
            if new is not None:
                rec["changed_lines"] = changed(html, new)
                if rec["changed_lines"] > args.max_lines:
                    new, why = None, f"patch changes {rec['changed_lines']} lines (limit {args.max_lines})"
            if new is not None:
                (out / "index.html").write_text(new)
                serr = syntax_check(new)
                if serr:
                    why = "syntax error after the patch: " + serr[0].splitlines()[-1].strip()
                    rec["syntax_errors"] = serr
                else:
                    rt2 = check_runtime(run, f"{d.name}/fix-rt/r{rnd}/index.html")
                    rec["severity_after"], rec["flags_after"] = rt2["severity"], rt2.get("flags", [])
                    if rt2["severity"] in ("ok", "minor"):
                        rec["accepted"] = True
                        (out / "meta.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2))
                        result["rounds"].append(rec)
                        shutil.copy(d / "index.html", d / "index.pre-runtime.html")
                        (d / "index.html").write_text(new)
                        # keep runtime.json / runtime/ describing the page that is now index.html
                        shutil.copy(out / "runtime.json", d / "runtime.json")
                        shutil.rmtree(d / "runtime", ignore_errors=True)
                        shutil.copytree(out / "runtime", d / "runtime")
                        result.update(fixed=True, severity_after=rt2["severity"], flags_after=rt2.get("flags", []))
                        print(f"    {d.name}: round {rnd}: fixed ({rt2['severity']}), {rec['changed_lines']} lines changed, "
                              f"{r['seconds']} s", flush=True)
                        break
                    why = "still fatal after the patch:\n" + describe(rt2, new)
            rec["accepted"], rec["rejected_because"] = False, why
            (out / "meta.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2))
            result["rounds"].append(rec)
            print(f"    {d.name}: round {rnd}: rejected, {why.splitlines()[0]}", flush=True)
            attempts.append(f"Attempt {rnd}:\n{patch or r['content'][:2000]}\nResult: {why}")
        if not result["fixed"]:
            result["severity_after"] = rt["severity"]
    if not getattr(args, "check_only", False):
        rf.write_text(json.dumps(result, ensure_ascii=False, indent=2))
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--model", default="gpt-6.2-sol")
    ap.add_argument("--effort", default="high")
    ap.add_argument("--rounds", type=int, default=2)
    ap.add_argument("--max-lines", type=int, default=60)
    ap.add_argument("--timeout", type=int, default=2400)
    ap.add_argument("--check-only", action="store_true")
    args = ap.parse_args()
    preamble, tasks = parse_prompts(PROMPTS.read_text())
    run_dir = ROOT / "runs" / args.run
    ids = [t for t in tasks if not args.only or any(t == o or t.startswith(o + "-") for o in args.only)]
    t0 = time.time()
    for tid in ids:
        try:
            fix_task(run_dir / tid, preamble, args)
        except QuotaExhausted:
            sys.exit(QUOTA_EXIT)
    print(f"done in {round(time.time() - t0)} s")


if __name__ == "__main__":
    main()
