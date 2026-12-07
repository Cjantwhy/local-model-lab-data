#!/usr/bin/env python3
"""Agreement between the two scorers: runs/<run>/scores.json (Claude) vs scores_gemini.json (Gemini).

Prints Markdown (per-task table + summary) and writes runs/<run>/scorers.json with the numbers.
Tasks missing from one side are listed and left out of the statistics.

Usage: python3 harness/compare_scorers.py --run combo-r2
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIMS = "ABCDE"


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(a, b):
    if len(a) < 3:
        return None
    ra, rb = ranks(a), ranks(b)
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    cov = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    va, vb = sum((x - ma) ** 2 for x in ra) ** .5, sum((y - mb) ** 2 for y in rb) ** .5
    return round(cov / (va * vb), 2) if va and vb else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    args = ap.parse_args()
    d = ROOT / "runs" / args.run
    c = json.loads((d / "scores.json").read_text())
    gp = d / "scores_gemini.json"
    g = json.loads(gp.read_text()) if gp.exists() else {}
    if not g:  # partial: whatever per-task files exist
        for f in sorted((d / "gemini").glob("[FD][0-9]-T[0-9].json")):
            g[f.stem] = {k: v for k, v in json.loads(f.read_text()).items() if not k.startswith("_")}
    both = [t for t in c if t in g]
    missing = [t for t in c if t not in g]
    rows, stats = [], {"tasks_compared": len(both), "missing_gemini": missing}
    for t in both:
        a, b = c[t], g[t]
        rows.append(f"| {t} | {a['total']} | {b['total']} | {b['total'] - a['total']:+d} | "
                    + " | ".join(f"{a.get(k, '—')}/{b.get(k, '—')}" for k in DIMS) + f" | {b.get('note', '')} |")
    ran = [t for t in both if c[t]["total"] and g[t]["total"]]
    stats["run_fail_agree"] = sum((c[t]["total"] > 0) == (g[t]["total"] > 0) for t in both)
    stats["run_fail_disagree"] = [t for t in both if (c[t]["total"] > 0) != (g[t]["total"] > 0)]
    stats["mean_total"] = {"claude": round(sum(c[t]["total"] for t in both) / len(both), 2) if both else None,
                           "gemini": round(sum(g[t]["total"] for t in both) / len(both), 2) if both else None}
    stats["spearman_total"] = spearman([c[t]["total"] for t in both], [g[t]["total"] for t in both])
    stats["mean_abs_diff_total_running"] = round(sum(abs(c[t]["total"] - g[t]["total"]) for t in ran) / len(ran), 2) if ran else None
    per = {}
    for k in DIMS + "F":
        key = "fid" if k == "F" else k
        pairs = [(c[t][key], g[t][key]) for t in ran if c[t].get(key) and g[t].get(key)]
        if pairs:
            per["fid" if k == "F" else k] = {
                "claude_mean": round(sum(x for x, _ in pairs) / len(pairs), 2),
                "gemini_mean": round(sum(y for _, y in pairs) / len(pairs), 2),
                "mean_abs_diff": round(sum(abs(x - y) for x, y in pairs) / len(pairs), 2),
                "exact": round(sum(x == y for x, y in pairs) / len(pairs), 2),
                "within_1": round(sum(abs(x - y) <= 1 for x, y in pairs) / len(pairs), 2), "n": len(pairs)}
    stats["per_dimension_running"] = per
    cp = [(x, y) for t in ran for x, y in zip(c[t].get("cp", []), g[t].get("cp", []))]
    stats["checkpoint_agree"] = f"{sum(x == y for x, y in cp)}/{len(cp)}"
    t1 = [(x, y) for t in both if t.endswith("T1") for x, y in zip(c[t].get("t1", []), g[t].get("t1", []))]
    stats["t1_item_agree"] = f"{sum(x == y for x, y in t1)}/{len(t1)}"
    big = sorted(ran, key=lambda t: -abs(c[t]["total"] - g[t]["total"]))[:3]
    stats["largest_gaps"] = [{"id": t, "claude": c[t]["total"], "gemini": g[t]["total"]} for t in big]
    (d / "scorers.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2))

    print(f"## Claude vs Gemini（{args.run}，{len(both)} 题{'；缺 Gemini：' + '、'.join(missing) if missing else ''}）\n")
    print("| 编号 | Claude | Gemini | 差 | " + " | ".join(f"{k} C/G" for k in DIMS) + " | Gemini 一句话 |")
    print("|---|---|---|---|" + "---|" * 5 + "---|")
    print("\n".join(rows))
    print(f"\n- 能否运行判断一致：{stats['run_fail_agree']}/{len(both)}"
          + (f"（不一致：{'、'.join(stats['run_fail_disagree'])}）" if stats["run_fail_disagree"] else ""))
    print(f"- 平均总分（含 0 分）：Claude {stats['mean_total']['claude']}，Gemini {stats['mean_total']['gemini']}")
    print(f"- 总分排序相关（Spearman）：{stats['spearman_total']}；两边都能跑的题，总分平均相差 {stats['mean_abs_diff_total_running']}")
    for k, v in per.items():
        print(f"- {k}：Claude {v['claude_mean']} / Gemini {v['gemini_mean']}，平均差 {v['mean_abs_diff']}，"
              f"完全一致 {v['exact']:.0%}，相差不超过 1 分 {v['within_1']:.0%}（{v['n']} 题）")
    print(f"- 主题检查点一致 {stats['checkpoint_agree']}；T1 必做项一致 {stats['t1_item_agree']}")
    print("- 分歧最大：" + "、".join(f"{x['id']}（Claude {x['claude']} / Gemini {x['gemini']}）" for x in stats["largest_gaps"]))


if __name__ == "__main__":
    sys.exit(main())
