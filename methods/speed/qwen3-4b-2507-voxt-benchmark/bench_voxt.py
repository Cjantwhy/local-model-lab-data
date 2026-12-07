"""Benchmark qwen/qwen3-4b-2507 in LM Studio (oMLX) for Voxt Chinese-English ASR post-processing.

Measures:
  1. Model load time & memory footprint across context_length / parallel load configs
  2. Cold vs Warm prefix-cache TTFT, decode tok/s, and end-to-end wall-clock latency
  3. 24-case Chinese-English ASR post-processing quality suite (raw vs XML-wrapped prompt)

Usage:
  python3 -I bench_voxt.py [speed|quality|all]
"""
import json
import os
import statistics
import subprocess
import sys
import time
import urllib.error
import urllib.request

DIR = "~/Projects/lm-studio-optimization/qwen3-4b-2507-voxt-benchmark"
sys.path.insert(0, DIR)
from cases import CASES, SYSTEM_PROMPT_RAW, SYSTEM_PROMPT_XML

LMS = "~/.lmstudio/bin/lms"
BASE = "http://localhost:1234"
MODEL = os.environ.get("VOXT_MODEL", "qwen/qwen3-4b-2507")
SPEED_OUT = os.path.join(DIR, "speed_results.jsonl")
QUALITY_OUT = os.path.join(DIR, "quality_results.jsonl")


def _req(path, body=None, timeout=180):
    data = json.dumps(body).encode() if body is not None else None
    headers = {"Content-Type": "application/json"} if body is not None else {}
    req = urllib.request.Request(BASE + path, data=data, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code} on {path}: {e.read().decode()[:500]}")


def unload_all():
    subprocess.run([LMS, "unload", "--all"], capture_output=True)


def get_loaded_info():
    """Return lms ps --json info for memory/runtime visibility."""
    p = subprocess.run([LMS, "ps", "--json"], capture_output=True, text=True)
    if p.returncode == 0 and p.stdout.strip():
        try:
            return json.loads(p.stdout)
        except json.JSONDecodeError:
            pass
    return []


def load_model(**cfg):
    unload_all()
    t0 = time.perf_counter()
    d = _req("/api/v1/models/load", dict(model=MODEL, echo_load_config=True, **cfg))
    load_s = round(time.perf_counter() - t0, 2)
    lc = d.get("load_config", {})
    lc.pop("prompt_template", None)
    ps = get_loaded_info()
    return dict(load_s=load_s, load_config=lc, ps=ps, resp=d)


def chat(system_prompt, user_text, temperature=0.1, max_tokens=512, top_p=0.9, repeat_penalty=1.0):
    body = dict(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_text},
        ],
        temperature=temperature,
        top_p=top_p,
        repeat_penalty=repeat_penalty,
        max_tokens=max_tokens,
    )
    t0 = time.perf_counter()
    d = _req("/api/v0/chat/completions", body)
    wall_ms = round((time.perf_counter() - t0) * 1000, 1)
    s = d.get("stats", {})
    u = d.get("usage", {})
    m = d["choices"][0]["message"]
    content = (m.get("content") or "").strip()
    reasoning = (m.get("reasoning_content") or m.get("reasoning") or "").strip()
    ttft_s = s.get("time_to_first_token")
    return dict(
        prompt_tokens=u.get("prompt_tokens"),
        gen_tokens=u.get("completion_tokens"),
        gen_tps=round(s.get("tokens_per_second", 0.0), 2),
        ttft_ms=round(ttft_s * 1000, 1) if ttft_s is not None else None,
        wall_ms=wall_ms,
        stop=s.get("stop_reason") or d["choices"][0].get("finish_reason"),
        content=content,
        reasoning=reasoning,
    )


def evaluate_case(case, output, reasoning):
    issues = []
    if reasoning:
        issues.append(f"unexpected_reasoning({len(reasoning)}ch)")
    if not output:
        issues.append("empty_output")
    for s in case["must_contain"]:
        if s not in output:
            issues.append(f"missing:{s}")
    for s in case["must_not_contain"]:
        if s in output:
            issues.append(f"forbidden:{s}")
    ratio = len(output) / max(len(case["raw"]), 1)
    if ratio > case["max_len_ratio"]:
        issues.append(f"too_long(ratio={ratio:.2f}>{case['max_len_ratio']})")
    if "<transcript>" in output or "</transcript>" in output:
        issues.append("leaked_xml_tag")
    return dict(passed=(len(issues) == 0), issues=issues, len_ratio=round(ratio, 2))


def run_speed_bench():
    print("\n=== SPEED & LATENCY BENCHMARK ===", flush=True)
    configs = [
        ("ctx4096_default", dict(context_length=4096)),
        ("ctx8192_default", dict(context_length=8192)),
        ("ctx4096_p1", dict(context_length=4096, parallel=1)),
    ]
    # Short (~15 tok), medium (~50 tok), long (~180 tok)
    samples = [
        ("ultra_short", "继续"),
        ("short", "帮我查一下爱思基朗团队开发的沃克斯语音转文字软件怎么配置本地的LM studio接口"),
        ("medium", "嗯那个就是我觉得咱们这个会议时间要不呃改成明天下午三点吧不对三点我有冲突改成明天下午四点半吧然后把议程发一下"),
        ("long", next(c["raw"] for c in CASES if c["id"] == "E1_long_architecture")),
    ]

    with open(SPEED_OUT, "w", encoding="utf-8") as f:
        for cfg_name, cfg in configs:
            info = load_model(**cfg)
            print(f"\n[Config: {cfg_name}] load={info['load_s']}s cfg={info['load_config']}", flush=True)
            if info["ps"]:
                print(f"  ps={json.dumps(info['ps'], ensure_ascii=False)}", flush=True)

            # 1) Cold call with unique prefix nonce to force true uncached prefill
            nonce = f"\n[bench_nonce={time.time_ns()}]"
            cold = chat(SYSTEM_PROMPT_XML + nonce, f"<transcript>{samples[1][1]}</transcript>", temperature=0.1)
            rec = dict(kind="cold_uncached", config=cfg_name, load_s=info["load_s"], **{k: cold[k] for k in ("prompt_tokens", "gen_tokens", "gen_tps", "ttft_ms", "wall_ms")})
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            print(f"  COLD (uncached prefix): {rec}", flush=True)

            # 2) Prime fixed Voxt prefix once, then measure warm cached calls
            prime = chat(SYSTEM_PROMPT_XML, f"<transcript>{samples[1][1]}</transcript>", temperature=0.1)
            rec_p = dict(kind="prime_fixed_prefix", config=cfg_name, **{k: prime[k] for k in ("prompt_tokens", "gen_tokens", "gen_tps", "ttft_ms", "wall_ms")})
            f.write(json.dumps(rec_p, ensure_ascii=False) + "\n")
            print(f"  PRIME (fixed prefix):   {rec_p}", flush=True)

            # 3) Warm calls across utterance lengths (3 reps each)
            for sname, text in samples:
                ttfts, walls, tpss, gtoks = [], [], [], []
                for rep in range(3):
                    r = chat(SYSTEM_PROMPT_XML, f"<transcript>{text}</transcript>", temperature=0.1)
                    ttfts.append(r["ttft_ms"])
                    walls.append(r["wall_ms"])
                    tpss.append(r["gen_tps"])
                    gtoks.append(r["gen_tokens"])
                    rec_w = dict(
                        kind="warm",
                        config=cfg_name,
                        sample=sname,
                        rep=rep,
                        prompt_tokens=r["prompt_tokens"],
                        gen_tokens=r["gen_tokens"],
                        gen_tps=r["gen_tps"],
                        ttft_ms=r["ttft_ms"],
                        wall_ms=r["wall_ms"],
                    )
                    f.write(json.dumps(rec_w, ensure_ascii=False) + "\n")
                print(
                    f"  WARM {sname:11s} | tok={round(statistics.mean(gtoks)):3d} "
                    f"| TTFT med={statistics.median(ttfts):5.1f}ms "
                    f"| Wall med={statistics.median(walls):6.1f}ms "
                    f"| TPS med={statistics.median(tpss):6.1f}",
                    flush=True,
                )
            f.flush()


def run_quality_bench():
    print("\n=== QUALITY BENCHMARK (24 CASES x 2 PROMPT MODES) ===", flush=True)
    info = load_model(context_length=4096)
    print(f"Loaded {MODEL} in {info['load_s']}s", flush=True)
    # Warmup
    chat(SYSTEM_PROMPT_RAW, "好的收到", temperature=0.1)

    modes = [
        ("raw_t0.1", SYSTEM_PROMPT_RAW, lambda s: s, 0.1),
        ("xml_t0.1", SYSTEM_PROMPT_XML, lambda s: f"<transcript>{s}</transcript>", 0.1),
    ]

    with open(QUALITY_OUT, "w", encoding="utf-8") as f:
        for mode_name, sys_prompt, fmt, temp in modes:
            passed = 0
            ttfts, walls, tpss = [], [], []
            print(f"\n--- Mode: {mode_name} ---", flush=True)
            # Warm prefix once
            chat(sys_prompt, fmt("测试"), temperature=temp)
            for c in CASES:
                r = chat(sys_prompt, fmt(c["raw"]), temperature=temp)
                ev = evaluate_case(c, r["content"], r["reasoning"])
                passed += int(ev["passed"])
                if r["ttft_ms"] is not None:
                    ttfts.append(r["ttft_ms"])
                walls.append(r["wall_ms"])
                tpss.append(r["gen_tps"])
                rec = dict(
                    mode=mode_name,
                    id=c["id"],
                    cat=c["cat"],
                    raw=c["raw"],
                    output=r["content"],
                    reasoning=r["reasoning"],
                    passed=ev["passed"],
                    issues=ev["issues"],
                    len_ratio=ev["len_ratio"],
                    prompt_tokens=r["prompt_tokens"],
                    gen_tokens=r["gen_tokens"],
                    gen_tps=r["gen_tps"],
                    ttft_ms=r["ttft_ms"],
                    wall_ms=r["wall_ms"],
                )
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                status = "PASS" if ev["passed"] else f"FAIL {ev['issues']}"
                print(
                    f"  [{status:30s}] {c['id']:26s} | {r['wall_ms']:6.1f}ms (TTFT {r['ttft_ms']}ms, {r['gen_tps']} tok/s)\n"
                    f"     OUT: {r['content']}",
                    flush=True,
                )
            f.flush()
            print(
                f"\nSUMMARY [{mode_name}]: {passed}/{len(CASES)} passed | "
                f"TTFT med={statistics.median(ttfts):.1f}ms | "
                f"Wall med={statistics.median(walls):.1f}ms (p95={sorted(walls)[int(len(walls)*0.95)]:.1f}ms) | "
                f"TPS med={statistics.median(tpss):.1f}",
                flush=True,
            )


if __name__ == "__main__":
    action = sys.argv[1] if len(sys.argv) > 1 else "all"
    if action in ("speed", "all"):
        run_speed_bench()
    if action in ("quality", "all"):
        run_quality_bench()
