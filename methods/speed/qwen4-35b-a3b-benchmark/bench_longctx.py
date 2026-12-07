"""Round 2: long-context coding benchmark.
Usage: python3 -I bench_longctx.py <max_draft> [<min_continue_prob>]
"""
import glob, json, subprocess, sys, time, urllib.request

LMS = "~/.lmstudio/bin/lms"
MODEL = "qwen4-35b-a3b"
OUT = "~/Projects/lm-studio-optimization/qwen4-35b-a3b-benchmark/longctx_results.jsonl"
STDLIB = "/Library/Frameworks/Python.framework/Versions/3.15/lib/python3.15"
MAX_TOKENS = 600

best = dict(max=int(sys.argv[1]))
if len(sys.argv) > 2:
    best["p"] = float(sys.argv[2])
CONTEXTS = [(32768, 26000), (65536, 54000), (131072, 112000)]  # (ctx, target prompt tokens)
MTP_CFGS = [("no-mtp", None), ("mtp best", best)]

FILES = sorted(glob.glob(f"{STDLIB}/asyncio/*.py")) + sorted(glob.glob(f"{STDLIB}/http/*.py")) + \
        sorted(glob.glob(f"{STDLIB}/email/*.py")) + sorted(glob.glob(f"{STDLIB}/json/*.py"))

QUESTIONS = [
    "Above is part of a Python codebase. Find the implementation of asyncio.Queue.get and write a new method "
    "`get_with_timeout(self, timeout: float)` that raises TimeoutError if no item arrives in time. Output only code.",
    "Above is part of a Python codebase. Pick one function that lacks type hints and rewrite it with full type hints "
    "and a docstring. Output only code.",
]


def build_codebase(target_tokens):
    chunks, chars = [], 0
    limit = int(target_tokens * 3.2)  # rough chars-per-token for code
    for path in FILES:
        src = open(path, encoding="utf-8", errors="ignore").read()
        piece = f"# ===== FILE: {path.removeprefix(STDLIB + '/')} =====\n{src}\n"
        if chars + len(piece) > limit:
            piece = piece[: limit - chars]
        chunks.append(piece); chars += len(piece)
        if chars >= limit:
            break
    return "".join(chunks)


def load(ctx, cfg):
    subprocess.run([LMS, "unload", "--all"], capture_output=True)
    cmd = [LMS, "load", MODEL, "-c", str(ctx), "--identifier", MODEL, "-y"]
    if cfg is None:
        cmd.append("--no-speculative-draft-mtp")
    else:
        cmd += ["--speculative-draft-mtp", "--speculative-draft-max-tokens", str(cfg["max"])]
        if "p" in cfg:
            cmd += ["--speculative-draft-min-continue-probability", str(cfg["p"])]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stdout + r.stderr)


def ask(content):
    body = dict(model=MODEL, messages=[{"role": "user", "content": content}], max_tokens=MAX_TOKENS,
                temperature=1.0, top_p=0.95, top_k=20, min_p=0)
    req = urllib.request.Request("http://localhost:1234/api/v0/chat/completions",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    t0 = time.time()
    d = json.load(urllib.request.urlopen(req, timeout=1800))
    s = d["stats"]
    return dict(prompt_tokens=d["usage"]["prompt_tokens"], gen_tokens=d["usage"]["completion_tokens"],
                ttft=round(s["time_to_first_token"], 2), gen_tps=round(s["tokens_per_second"], 2),
                prefill_tps=round(d["usage"]["prompt_tokens"] / max(s["time_to_first_token"], 1e-6), 1),
                wall=round(time.time() - t0, 1))


with open(OUT, "a") as f:
    for ctx, target in CONTEXTS:
        code = build_codebase(target)
        for name, cfg in MTP_CFGS:
            try:
                load(ctx, cfg)
            except RuntimeError as e:
                print(f"LOAD FAILED ctx={ctx} {name}: {e}", flush=True)
                f.write(json.dumps(dict(ctx=ctx, config=name, error=str(e)[:500])) + "\n"); f.flush()
                continue
            mem = subprocess.run([LMS, "ps"], capture_output=True, text=True).stdout
            ask("hi")  # warmup
            for i, q in enumerate(QUESTIONS):  # q0 = cold prefill; q1 reuses cached prefix
                rec = dict(ctx=ctx, config=name, question=i, **ask(code + "\n\n" + q))
                f.write(json.dumps(rec) + "\n"); f.flush()
                print(rec, flush=True)
            print(mem, flush=True)
