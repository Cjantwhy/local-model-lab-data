"""LFM3-1.7B speed: GGUF Q8_0 vs MLX 8bit in LM Studio.
Usage: python3 -I bench.py <label> <model-key> [short|long|multi ...]
Unloads only LFM3 instances (other loaded models stay). Appends to results.jsonl."""
import glob, json, subprocess, sys, time, urllib.request, uuid

LMS = "~/.lmstudio/bin/lms"
BASE = "http://localhost:1234"
OUT = "~/Projects/lm-studio-optimization/lfm3-1.7b-benchmark/results.jsonl"
STDLIB = "/Library/Frameworks/Python.framework/Versions/3.15/lib/python3.15"
# Liquid's recommended "general" sampling (model card)
SAMPLING = dict(temperature=0.1, top_k=50, repeat_penalty=1.1)

label, MODEL = sys.argv[1], sys.argv[2]
PHASES = sys.argv[3:] or ["short", "long", "multi"]


def post(path, body, timeout=1800):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    try:
        return json.load(urllib.request.urlopen(req, timeout=timeout))
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{e.code}: {e.read().decode()[:500]}")


def unload_lfm3():
    ps = subprocess.run([LMS, "ps", "--json"], capture_output=True, text=True).stdout
    try:
        for m in json.loads(ps):
            ident = m.get("identifier") or m.get("modelKey") or ""
            if "lfm3" in ident.lower():
                subprocess.run([LMS, "unload", ident], capture_output=True)
    except json.JSONDecodeError:
        pass


def load(**cfg):
    unload_lfm3()
    d = post("/api/v1/models/load", dict(model=MODEL, echo_load_config=True, **cfg))
    lc = d.get("load_config", {}); lc.pop("prompt_template", None)
    return lc


def chat(messages, max_tokens=600):
    if isinstance(messages, str):
        messages = [{"role": "user", "content": messages}]
    t0 = time.time()
    d = post("/api/v0/chat/completions", dict(model=MODEL, messages=messages, max_tokens=max_tokens, **SAMPLING))
    s, u, m = d["stats"], d["usage"], d["choices"][0]["message"]
    return dict(prompt_tokens=u["prompt_tokens"], gen_tokens=u["completion_tokens"],
                gen_tps=round(s["tokens_per_second"], 1), ttft=round(s["time_to_first_token"], 3),
                wall=round(time.time() - t0, 2), content=m.get("content") or "",
                reasoning=m.get("reasoning_content") or m.get("reasoning") or "")


PROMPTS = {
    "code-write": "Implement an LRU cache class in Python with get/put in O(1), using a dict and a doubly linked list. Include type hints and docstrings. Output only code.",
    "code-refactor": "Refactor this TypeScript to be cleaner and add error handling, output the full file:\n\n"
        "async function getUsers(ids){let r=[];for(let i=0;i<ids.length;i++){let res=await fetch('/api/users/'+ids[i]);let j=await res.json();if(j.active==true){r.push({id:j.id,name:j.first+' '+j.last,email:j.email})}}r.sort(function(a,b){return a.name>b.name?1:-1});return r}",
    "chat": "Explain the trade-offs between microservices and a monolith for a 5-person startup, in a few paragraphs.",
    "zh-chat": "用三段话解释为什么小模型在手机上运行时，量化精度会比大模型更敏感。",
}
FILES = sorted(glob.glob(f"{STDLIB}/asyncio/*.py")) + sorted(glob.glob(f"{STDLIB}/http/*.py")) + \
        sorted(glob.glob(f"{STDLIB}/email/*.py")) + sorted(glob.glob(f"{STDLIB}/json/*.py")) + \
        sorted(glob.glob(f"{STDLIB}/logging/*.py")) + sorted(glob.glob(f"{STDLIB}/concurrent/futures/*.py"))


def codebase(target_tokens):
    out, n, limit = [], 0, int(target_tokens * 3.2)
    for p in FILES:
        piece = f"# ===== FILE: {p.removeprefix(STDLIB + '/')} =====\n" + open(p, encoding="utf-8", errors="ignore").read() + "\n"
        piece = piece[: limit - n]; out.append(piece); n += len(piece)
        if n >= limit:
            break
    return "".join(out)


def rec(f, **r):
    r = dict(label=label, model=MODEL, **r)
    f.write(json.dumps(r, ensure_ascii=False) + "\n"); f.flush(); print(r, flush=True)


with open(OUT, "a") as f:
    if "short" in PHASES:
        t = time.time(); lc = load(context_length=8192)
        rec(f, phase="load", ctx=8192, load_s=round(time.time() - t, 2), load_config=lc)
        chat("hi", max_tokens=20)
        for pname, prompt in PROMPTS.items():
            for rep in range(3):
                r = chat(prompt, max_tokens=800)
                rec(f, phase="short", prompt=pname, rep=rep, gen_tokens=r["gen_tokens"], gen_tps=r["gen_tps"], ttft=r["ttft"])
    if "long" in PHASES:
        for ctx in (16384, 65536):
            load(context_length=ctx); chat("hi", max_tokens=20)
            code = codebase(int(ctx * 0.8))
            nonce = f"# run {uuid.uuid4().hex}\n"  # defeats cross-load prefix caches
            q = "Above is part of a Python codebase. Find asyncio.Queue.get and write `get_with_timeout(self, timeout: float)`. Output only code."
            r = chat(nonce + code + "\n\n" + q, max_tokens=400)
            rec(f, phase="long", ctx=ctx, prompt_tokens=r["prompt_tokens"], ttft=r["ttft"],
                prefill_tps=round(r["prompt_tokens"] / max(r["ttft"], 1e-6)), gen_tokens=r["gen_tokens"], gen_tps=r["gen_tps"])
    if "multi" in PHASES:
        load(context_length=32768); chat("hi", max_tokens=20)
        msgs = [{"role": "user", "content": f"# run {uuid.uuid4().hex}\n" + codebase(16000) + "\n\nSummarize what the asyncio package files above do, in 5 bullets."}]
        for turn in range(3):
            r = chat(msgs, max_tokens=300)
            rec(f, phase="multi", turn=turn, prompt_tokens=r["prompt_tokens"], ttft=r["ttft"], gen_tps=r["gen_tps"])
            msgs += [{"role": "assistant", "content": r["content"]},
                     {"role": "user", "content": ["Now list 3 risks in that code.", "Which file is longest?", "Done, thanks."][turn]}]
    unload_lfm3()
