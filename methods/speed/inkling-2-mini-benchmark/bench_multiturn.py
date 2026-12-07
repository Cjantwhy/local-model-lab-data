"""Multi-turn prefix-cache check: turn 2 appends to turn 1 (true chat), at ~24K context.
Usage: python3 -I bench_multiturn.py <label> [load cfg as JSON]"""
import json, sys, time
sys.path.insert(0, "~/Projects/lm-studio-optimization/inkling-2-mini-benchmark")
import common
from common import load, _post
from bench_longctx import build_codebase

OUT = "~/Projects/lm-studio-optimization/inkling-2-mini-benchmark/multiturn_results.jsonl"
label = sys.argv[1]
cfg = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
load(context_length=32768, **cfg)
msgs = [{"role": "user", "content": build_codebase(int(32768 * 0.82)) + "\n\nSummarize what asyncio.Queue does in 3 sentences."}]
with open(OUT, "a") as f:
    for turn, follow in enumerate([None, "Now list its public methods.", "Which of those can block?"]):
        if follow:
            msgs.append({"role": "user", "content": follow})
        d = _post("/api/v0/chat/completions", dict(model=common.MODEL, messages=msgs, max_tokens=400,
                                                   reasoning_effort="low", **common.SAMPLING))
        s, u = d["stats"], d["usage"]
        msgs.append({"role": "assistant", "content": d["choices"][0]["message"]["content"]})
        rec = dict(label=label, turn=turn, prompt_tokens=u["prompt_tokens"], ttft=round(s["time_to_first_token"], 2),
                   gen_tps=round(s["tokens_per_second"], 1))
        f.write(json.dumps(rec) + "\n"); f.flush(); print(rec, flush=True)
