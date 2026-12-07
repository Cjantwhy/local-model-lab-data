#!/usr/bin/env python3
"""Syntax check + fix step for generated pages.

Check: every inline <script> in runs/<run>/<ID>/index.html (classic or
type="module"; import maps, JSON and shaders are skipped) goes through
`node --check`. Only syntax: runtime errors are not looked for.

Fix: if a script fails, Codex gets the shared preamble + no-tools line, the
error messages and the whole page, and is asked to fix only those errors with
the smallest change and return the complete page. The result is checked again;
up to --rounds rounds. A fix is kept only if its page still has an html block;
the original page is kept as index.orig.html.

Per task:
  check.json             {"ok", "errors", "rounds": [...], "fixed"}
  index.orig.html        the page before any fix (only when a fix ran)
  fix/r<N>/              prompt.txt, events.jsonl, content.md, index.html, meta.json of each fix call

Tasks with check.json are skipped. Usage:
  python3 harness/fix_syntax.py --run combo-r2                 # check + fix all pages
  python3 harness/fix_syntax.py --run combo-r2 --check-only    # report only, change nothing
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_codex import (NO_TOOLS, PROMPTS, QUOTA_EXIT, ROOT, STOP, QuotaExhausted, extract_html,  # noqa: E402
                            note_quota, parse_prompts, run_codex)

SKIP_TYPES = re.compile(r"importmap|json|shader|x-|template|text/plain", re.I)

FIX_NOTE = """---

The HTML file below was written for a design task, but some of its inline JavaScript does not parse. `node --check` reported these syntax errors:

{errors}

Fix only these syntax errors, with the smallest possible change. Do not redesign, restyle, rename, reformat or "improve" anything else; every other line stays exactly as it is. Output the complete corrected HTML file.

```html
{html}
```
"""


def check(html):
    """Return a list of error strings (empty = every inline script parses)."""
    errors = []
    scripts = re.finditer(r"<script\b([^>]*)>(.*?)</script\s*>", html, re.S | re.I)
    with tempfile.TemporaryDirectory(prefix="syntax-") as tmp:
        for k, m in enumerate(scripts, 1):
            attrs, body = m.group(1), m.group(2)
            if re.search(r"\bsrc\s*=", attrs, re.I) or not body.strip():
                continue
            t = re.search(r"\btype\s*=\s*[\"']?([^\"'\s>]+)", attrs, re.I)
            typ = t.group(1) if t else ""
            if typ and SKIP_TYPES.search(typ):
                continue
            module = typ.lower() == "module"
            f = Path(tmp) / f"script{k}.{'mjs' if module else 'cjs'}"
            f.write_text(body)
            p = subprocess.run(["node", "--check", str(f)], capture_output=True, text=True)
            if p.returncode != 0:
                line0 = html[: m.start(2)].count("\n")  # line offset of the script body in the page
                msg = p.stderr.strip()
                lm = re.search(rf"{re.escape(f.name)}:(\d+)", msg)
                where = f"page line {int(lm.group(1)) + line0}" if lm else "unknown line"
                # keep node's code excerpt + error line, drop its stack trace and temp paths
                lines = [l for l in msg.splitlines() if l.strip() and not l.strip().startswith("at ")
                         and not l.startswith("Node.js")]
                lines = [l for l in lines if f.name not in l]
                errors.append(f"- inline <script{' type=\"module\"' if module else ''}> #{k}, {where}:\n    "
                              + "\n    ".join(lines[:6]))
    return errors


def fix_task(d, preamble, args):
    cj = d / "check.json"
    if cj.exists() or not (d / "index.html").exists() or STOP.is_set():
        return
    html = (d / "index.html").read_text()
    errs = check(html)
    result = {"ok": not errs, "errors": errs, "rounds": [], "fixed": False}
    if errs:
        print(f"{d.name}: {len(errs)} syntax error(s)", flush=True)
    if errs and not getattr(args, "check_only", False):
        if not (d / "index.orig.html").exists():  # a resumed fix keeps the true original
            shutil.copy(d / "index.html", d / "index.orig.html")
        for rnd in range(1, args.rounds + 1):
            out = d / "fix" / f"r{rnd}"
            out.mkdir(parents=True, exist_ok=True)
            prompt = f"{preamble}\n\n{NO_TOOLS}\n\n" + FIX_NOTE.format(errors="\n".join(errs), html=html.strip())
            (out / "prompt.txt").write_text(prompt)
            print(f"    {d.name}: fix round {rnd} (codex) ...", flush=True)
            r = run_codex(prompt, args.model, args.effort, args.timeout, out)
            if r["quota"]:  # leave check.json unwritten: the fix resumes from this round after the reset
                note_quota(r["quota"], d.parent)
                raise QuotaExhausted(d.name)
            (out / "content.md").write_text(r["content"])
            new, status = extract_html(r["content"]) if r["rc"] == 0 else (None, "none")
            rec = {"round": rnd, "rc": r["rc"], "extract_status": status, "seconds": r["seconds"],
                   "output_tokens": r["usage"].get("output_tokens"), "tool_calls": r["tool_calls"]}
            if new and status == "ok":
                (out / "index.html").write_text(new)
                errs2 = check(new)
                rec["errors_after"] = errs2
                rec["changed_lines"] = sum(1 for l in __import__("difflib").unified_diff(
                    html.splitlines(), new.splitlines(), lineterm="", n=0)
                    if l[:1] in "+-" and not l.startswith(("+++", "---")))
                html, errs = new, errs2
                (d / "index.html").write_text(html)
            (out / "meta.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2))
            result["rounds"].append(rec)
            print(f"    {d.name}: round {rnd}: {status}, {len(rec.get('errors_after', errs))} error(s) left, "
                  f"{rec.get('changed_lines', 0)} lines changed, {r['seconds']} s", flush=True)
            if not errs:
                result["fixed"] = True
                break
        result["errors_left"] = errs
    if not getattr(args, "check_only", False):
        cj.write_text(json.dumps(result, ensure_ascii=False, indent=2))
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--model", default="gpt-6.2-sol")
    ap.add_argument("--effort", default="high")
    ap.add_argument("--rounds", type=int, default=2)
    ap.add_argument("--timeout", type=int, default=2400)
    ap.add_argument("--check-only", action="store_true")
    args = ap.parse_args()
    preamble, tasks = parse_prompts(PROMPTS.read_text())
    run_dir = ROOT / "runs" / args.run
    ids = [t for t in tasks if not args.only or any(t == o or t.startswith(o + "-") for o in args.only)]
    for tid in ids:
        try:
            r = fix_task(run_dir / tid, preamble, args)
        except QuotaExhausted:
            sys.exit(QUOTA_EXIT)
        if getattr(args, "check_only", False) and r:
            print(f"{tid}: {'ok' if r['ok'] else chr(10).join(r['errors'])}")


if __name__ == "__main__":
    main()
