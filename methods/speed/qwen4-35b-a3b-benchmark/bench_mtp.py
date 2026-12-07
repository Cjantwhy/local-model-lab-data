import json, subprocess, statistics, sys, time, urllib.request

LMS = "~/.lmstudio/bin/lms"
MODEL = "qwen4-35b-a3b"
OUT = "~/Projects/lm-studio-optimization/qwen4-35b-a3b-benchmark/bench_results.jsonl"
REPS = 2
MAX_TOKENS = 600

CONFIGS = [
    ("no-mtp", None),
    ("mtp max2", dict(max=2)),
    ("mtp max3", dict(max=3)),
    ("mtp max4", dict(max=4)),
    ("mtp max2 p0.6", dict(max=2, p=0.6)),
    ("mtp max2 p0.9", dict(max=2, p=0.9)),
    ("mtp max3 p0.6", dict(max=3, p=0.6)),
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


def load(cfg):
    subprocess.run([LMS, "unload", "--all"], capture_output=True)
    cmd = [LMS, "load", MODEL, "-c", "8192", "--identifier", MODEL, "-y"]
    if cfg is None:
        cmd.append("--no-speculative-draft-mtp")
    else:
        cmd += ["--speculative-draft-mtp", "--speculative-draft-max-tokens", str(cfg["max"])]
        if "p" in cfg:
            cmd += ["--speculative-draft-min-continue-probability", str(cfg["p"])]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stdout + r.stderr)


def ask(prompt):
    body = dict(model=MODEL, messages=[{"role": "user", "content": prompt}], max_tokens=MAX_TOKENS,
                temperature=1.0, top_p=0.95, top_k=20, min_p=0)
    req = urllib.request.Request("http://localhost:1234/api/v0/chat/completions",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(req, timeout=600))
    return d["stats"]["tokens_per_second"], d["usage"]["completion_tokens"]


with open(OUT, "a") as f:
    for name, cfg in CONFIGS:
        t0 = time.time()
        load(cfg)
        ask("hi")  # warmup
        for pname, prompt in PROMPTS.items():
            for rep in range(REPS):
                tps, n = ask(prompt)
                rec = dict(config=name, prompt=pname, rep=rep, tps=round(tps, 2), tokens=n)
                f.write(json.dumps(rec) + "\n"); f.flush()
                print(rec, flush=True)
        print(f"== {name} done in {time.time()-t0:.0f}s", flush=True)
