"""Round 2: long-context prefill + generation per load config, at several ctx sizes.
Usage: python3 -I bench_longctx.py [ctx,...] [config,...]   (defaults: 32768,65536,131072 / fa-on,fa-off)"""
import glob, json, subprocess, sys, time, uuid
sys.path.insert(0, "~/Projects/lm-studio-optimization/inkling-2-mini-benchmark")
from common import load, chat, LMS

OUT = "~/Projects/lm-studio-optimization/inkling-2-mini-benchmark/longctx_results.jsonl"
STDLIB = "/Library/Frameworks/Python.framework/Versions/3.15/lib/python3.15"
CTXS = [int(x) for x in sys.argv[1].split(",")] if __name__ == "__main__" and len(sys.argv) > 1 else [32768, 65536, 131072]
FILL = 0.82  # fraction of ctx filled with code (qwen run used ~0.8)
CFGS = [("fa-on", dict(flash_attention=True)), ("fa-off", dict(flash_attention=False)),
        ("fa-off b512", dict(flash_attention=False, eval_batch_size=512)),
        ("fa-off b4096", dict(flash_attention=False, eval_batch_size=4096)),
        ("fa-off b2048 ub1024", dict(flash_attention=False, physical_batch_size=1024)),
        ("fa-off b2048 ub2048", dict(flash_attention=False, physical_batch_size=2048)),
        ("mlx", {}),
        ("omlx", {}),
        ("omlx 0.8 dspark-on", {})]  # DSpark toggled via set_dspark.py
CFGS = [c for c in CFGS if c[0] in (sys.argv[2].split(",") if __name__ == "__main__" and len(sys.argv) > 2 else ["fa-on", "fa-off"])]
FILES = sorted(glob.glob(f"{STDLIB}/asyncio/*.py")) + sorted(glob.glob(f"{STDLIB}/http/*.py")) + \
        sorted(glob.glob(f"{STDLIB}/email/*.py")) + sorted(glob.glob(f"{STDLIB}/json/*.py")) + \
        sorted(glob.glob(f"{STDLIB}/concurrent/futures/*.py")) + sorted(glob.glob(f"{STDLIB}/logging/*.py"))
QUESTIONS = [
    "Above is part of a Python codebase. Find the implementation of asyncio.Queue.get and write a new method "
    "`get_with_timeout(self, timeout: float)` that raises TimeoutError if no item arrives in time. Output only code.",
    "Above is part of a Python codebase. Pick one function that lacks type hints and rewrite it with full type hints "
    "and a docstring. Output only code.",
]


def build_codebase(target_tokens):
    chunks, chars, limit = [], 0, int(target_tokens * 3.2)
    for path in FILES:
        piece = f"# ===== FILE: {path.removeprefix(STDLIB + '/')} =====\n" + open(path, encoding="utf-8", errors="ignore").read() + "\n"
        piece = piece[: limit - chars]
        chunks.append(piece); chars += len(piece)
        if chars >= limit:
            break
    return "".join(chunks)


if __name__ == "__main__":
    with open(OUT, "a") as f:
        for ctx in CTXS:
            code = build_codebase(int(ctx * FILL))
            for name, cfg in CFGS:
                try:
                    load(context_length=ctx, **cfg)
                except RuntimeError as e:
                    print(f"LOAD FAILED ctx={ctx} {name}: {e}", flush=True)
                    f.write(json.dumps(dict(ctx=ctx, config=name, error=str(e)[:300])) + "\n"); f.flush(); continue
                chat("hi", max_tokens=20)
                # unique first line defeats cross-load prefix caches (oMLX keeps an SSD cache);
                # q1 shares q0's prefix, so it still measures in-session reuse
                nonce = f"# run {uuid.uuid4().hex}\n"
                for i, q in enumerate(QUESTIONS):  # q0 cold prefill; q1 reuses cached prefix
                    r = chat(nonce + code + "\n\n" + q, max_tokens=600)
                    rec = dict(ctx=ctx, config=name, question=i, prompt_tokens=r["prompt_tokens"], gen_tokens=r["gen_tokens"],
                               ttft=r["ttft"], gen_tps=r["gen_tps"],
                               prefill_tps=round(r["prompt_tokens"] / max(r["ttft"], 1e-6), 1), wall=r["wall"])
                    f.write(json.dumps(rec) + "\n"); f.flush(); print(rec, flush=True)
