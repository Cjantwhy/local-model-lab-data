#!/usr/bin/env python3
"""Print one table of generation + capture facts for a run, and write it to
runs/<run>/summary.md. Scores are filled in by hand later (scores.json).

Usage: python3 harness/summarize.py --run r1
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(p):
    return json.loads(p.read_text()) if p.exists() else {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    args = ap.parse_args()
    run_dir = ROOT / "runs" / args.run

    head = "| 编号 | 结束原因 | HTML | 输出 token | 思考字符 | 用时 | 速度 | 报错 | FPS | 截图 |"
    rows = [head, "|" + "---|" * (head.count("|") - 1)]
    for d in sorted(p for p in run_dir.iterdir() if p.is_dir() and not p.name.startswith((".", "_"))):
        m, c = load(d / "meta.json"), load(d / "capture.json")
        if not m:
            rows.append(f"| {d.name} | 未生成 |  |  |  |  |  |  |  |  |")
            continue
        usage = m.get("usage") or {}
        errs = len(c.get("pageErrors", [])) + len(c.get("consoleErrors", [])) if c else "—"
        fails = len(c.get("failedRequests", [])) if c else 0
        fps = " / ".join(f"{k} {v}" for k, v in (c.get("fps") or {}).items()) or "—"
        shots = len(list((d / "shots").glob("*.png"))) if (d / "shots").exists() else 0
        rows.append(
            f"| {d.name} | {m.get('finish_reason')} | {m.get('extract_status')} {m.get('html_bytes', 0) // 1024} KB "
            f"| {usage.get('completion_tokens', '?')} | {m.get('reasoning_chars')} | {m.get('seconds_total')} s "
            f"| {m.get('tokens_per_second')} tok/s | {errs}{f' (+{fails} 请求失败)' if fails else ''} | {fps} | {shots} |"
        )
    text = "\n".join(rows)
    print(text)
    (run_dir / "summary.md").write_text(f"# {args.run} 运行汇总\n\n{text}\n")


if __name__ == "__main__":
    main()
