#!/usr/bin/env python3
"""Run one unattended `claude -p` phase with a usage-limit watchdog.

A phase is done when its marker file exists (the prompt tells Claude to write it
as the very last step). If `claude -p` exits without the marker:
  - its output mentions a usage limit -> sleep until the reset it names (+5 min;
    30 min if it names none), then start a new session told to resume;
  - overloaded / 5xx / network errors -> retry in 10 min;
  - anything else -> retry, at most --attempts times in all.
Total sleep is capped by --max-wait. Each attempt's output goes to
logs/claude-<run>-<phase>-<n>.log.

Exit: 0 done, 75 gave up waiting for the limit, 1 gave up after errors.

Usage (from run_combo.sh):
  python3 harness/run_claude.py --run combo-r2 --phase extra --prompt "..."
"""
import argparse
import datetime as dt
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_codex import QUOTA_EXIT, ROOT  # noqa: E402

ALLOWED = ["Read", "Edit", "Write", "Glob", "Grep",
           "Bash(python3:*)", "Bash(node:*)", "Bash(codex:*)", "Bash(ls:*)", "Bash(cat:*)", "Bash(head:*)",
           "Bash(tail:*)", "Bash(grep:*)", "Bash(find:*)", "Bash(wc:*)", "Bash(sips:*)", "Bash(mkdir:*)",
           "Bash(cp:*)", "Bash(mv:*)", "Bash(jq:*)", "Bash(date:*)", "Bash(diff:*)",
           "mcp__claude-artifacts__guide", "mcp__claude-artifacts__publish_files",
           "mcp__claude-artifacts__get_artifact", "mcp__claude-artifacts__list_files"]

# Claude Code has said, in different versions: "Claude AI usage limit reached|1733500000",
# "5-hour limit reached ∙ resets 3am", "You've hit your limit · resets 3:30pm (Asia/Shanghai)".
LIMIT_RE = re.compile(r"usage limit|limit reached|hit your limit|out of extra usage|weekly limit", re.I)
TRANSIENT_RE = re.compile(r"overloaded|\b5\d\d\b|ECONNRESET|ETIMEDOUT|network error|socket hang up|fetch failed", re.I)


def parse_reset(text, now=None):
    """Epoch seconds of the reset named in a limit message, or None."""
    now = now or dt.datetime.now()
    m = re.search(r"limit reached\|(\d{10})", text)
    if m:
        return float(m.group(1))
    m = re.search(r"(?:resets?|try again)(?:\s+at|\s+on)?\s+(?:([A-Za-z]{3,9})\.?\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(?:(\d{4}),?\s+)?(?:at\s+)?)?"
                  r"(\d{1,2})(?::(\d{2}))?\s*([AaPp])\.?[Mm]\.?", text)
    if not m:
        return None
    mon, day, year, hh, mm, ap = m.groups()
    t = dt.time(int(hh) % 12 + (12 if ap.lower() == "p" else 0), int(mm or 0))
    if mon:
        try:
            d = dt.datetime.strptime(f"{mon[:3]} {day} {year or now.year}", "%b %d %Y").date()
        except ValueError:
            return None
        return dt.datetime.combine(d, t).timestamp()
    when = dt.datetime.combine(now.date(), t)
    return (when + dt.timedelta(days=1) if when <= now else when).timestamp()


RESUME = ("\n\n（这是续跑：上一次会话在这个阶段中途被打断了，可能是额度用完或出错。先看哪些已经做完——"
          "已有的文件、草稿脚本、日志——不要从头重做，接着把没做完的做完。）")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--phase", required=True, help="short name, used for the marker and log files")
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--attempts", type=int, default=3, help="non-limit failures allowed")
    ap.add_argument("--max-wait", type=int, default=86400, help="total seconds to sleep on limits")
    args = ap.parse_args()
    marker = ROOT / "runs" / args.run / f".phase-{args.phase}-done"
    if marker.exists():
        print(f"== claude phase {args.phase}: already done")
        return
    prompt = (args.prompt + f"\n\n这个阶段全部完成后，最后一步用 Write 写文件 `{marker.relative_to(ROOT)}`，"
              "内容写一行完成时间和一句总结；没做完不要写它。")
    waited, fails, n = 0, 0, 0
    while True:
        n += 1
        log = ROOT / "logs" / f"claude-{args.run}-{args.phase}-{n}.log"
        print(f"== claude phase {args.phase}, session {n} {time.strftime('%m-%d %H:%M')} -> {log.relative_to(ROOT)}", flush=True)
        cmd = ["claude", "-p", prompt if n == 1 else prompt + RESUME,
               "--permission-mode", "acceptEdits", "--allowedTools", *ALLOWED]
        with open(log, "w") as f:
            p = subprocess.run(cmd, cwd=ROOT, stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        if marker.exists():
            print(f"== claude phase {args.phase}: done (exit {p.returncode})", flush=True)
            return
        out = log.read_text(errors="replace")
        tail = out.strip()[-600:]  # a limit notice is the last thing printed; earlier text may quote other limits
        if LIMIT_RE.search(tail):
            reset = parse_reset(tail)
            secs = max(60, int(reset - time.time()) + 300) if reset else 1800
            why = "usage limit"
        elif TRANSIENT_RE.search(tail):
            secs, why = 600, "transient error"
        else:
            fails += 1
            print(f"== claude phase {args.phase}: exit {p.returncode} without finishing ({fails}/{args.attempts}); "
                  f"last output: {tail[-300:]!r}", flush=True)
            if fails >= args.attempts:
                sys.exit(1)
            continue
        if waited + secs > args.max_wait:
            print(f"== claude phase {args.phase}: {why}; waiting {secs}s more would pass --max-wait; giving up", flush=True)
            sys.exit(QUOTA_EXIT)
        until = time.strftime("%m-%d %H:%M", time.localtime(time.time() + secs))
        print(f"== claude phase {args.phase}: {why} ({tail.strip()[-160:]!r}); sleeping {secs}s, until {until}", flush=True)
        time.sleep(secs)
        waited += secs


if __name__ == "__main__":
    main()
