"""Round 1: short coding prompts at 8K ctx, generation speed per load config.
Usage: python3 -I bench_speed.py [config names...]"""
import json, sys, time
sys.path.insert(0, "~/Projects/lm-studio-optimization/inkling-2-mini-benchmark")
from common import load, chat

OUT = "~/Projects/lm-studio-optimization/inkling-2-mini-benchmark/speed_results.jsonl"
REPS, MAX_TOKENS = 2, 600
BASE = dict(context_length=8192)
CONFIGS = [
    ("default", {}),                      # FA on, eval batch 2048, ubatch 512, 8 experts, parallel 4
    ("fa-off", dict(flash_attention=False)),
    ("parallel1", dict(parallel=1)),
    ("experts6", dict(num_experts=6)),
    ("experts4", dict(num_experts=4)),
    # MLX variant (nvfp4). Only selectable when it is the model's selected variant in LM Studio;
    # MLX load accepts only context_length / parallel.
    ("mlx", {}),
    ("mlx parallel1", dict(parallel=1)),
    # oMLX runtime + mlx-community/Inkling-2-Mini-oQ4e-mtp (run with INKLING_MODEL=inkling-2-mini-oq4e-mtp)
    ("omlx", {}),
    # DSpark is toggled by set_dspark.py (per-model config), not by load args
    ("omlx 0.8 dspark-off", {}),
    ("omlx 0.8 dspark-on", {}),
]
if len(sys.argv) > 1:
    CONFIGS = [c for c in CONFIGS if c[0] in sys.argv[1:]]

PROMPTS = {
    "code-write": "Implement an LRU cache class in Python with get/put in O(1), using a dict and a doubly linked list. Include type hints and docstrings. Output only code.",
    "code-refactor": "Refactor this TypeScript to be cleaner and add error handling, output the full file:\n\n"
        "async function getUsers(ids){let r=[];for(let i=0;i<ids.length;i++){let res=await fetch('/api/users/'+ids[i]);let j=await res.json();if(j.active==true){r.push({id:j.id,name:j.first+' '+j.last,email:j.email})}}r.sort(function(a,b){return a.name>b.name?1:-1});return r}",
    "code-tests": "Write a comprehensive pytest test suite for a function `parse_duration(s: str) -> int` that converts strings like '1h30m', '45s', '2d' to seconds and raises ValueError on invalid input. Output only code.",
    "chat": "Explain the trade-offs between microservices and a monolith for a 5-person startup, in a few paragraphs.",
}

with open(OUT, "a") as f:
    for name, cfg in CONFIGS:
        t0 = time.time()
        try:
            load(**BASE, **cfg)
        except RuntimeError as e:
            print(f"LOAD FAILED {name}: {e}", flush=True); continue
        chat("hi", max_tokens=20)  # warmup
        for pname, prompt in PROMPTS.items():
            for rep in range(REPS):
                r = chat(prompt, max_tokens=MAX_TOKENS)
                rec = dict(config=name, prompt=pname, rep=rep, tps=r["gen_tps"], tokens=r["gen_tokens"])
                f.write(json.dumps(rec) + "\n"); f.flush()
                print(rec, flush=True)
        print(f"== {name} done in {time.time()-t0:.0f}s", flush=True)
