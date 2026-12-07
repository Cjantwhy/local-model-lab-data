"""Verify whether temperature=0.0 vs 0.1 affects oMLX TTFT, and inspect default config path."""
import json, os, statistics, sys, time, urllib.request

DIR = "~/Projects/lm-studio-optimization/qwen3-4b-2507-voxt-benchmark"
sys.path.insert(0, DIR)
from bench_round2 import SYSTEM_PROMPT_XML_FEWSHOT

BASE = "http://localhost:1234"
MODEL = "qwen/qwen3-4b-2507"
CFG_PATH = os.path.expanduser("~/.lmstudio/.internal/user-concrete-model-default-config/qwen/qwen3-4b-2507.json")


def call(temp):
    body = dict(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT_XML_FEWSHOT},
            {"role": "user", "content": "<transcript>帮我查一下本地的LM studio接口怎么配置</transcript>"},
        ],
        temperature=temp,
        top_p=0.9,
        repeat_penalty=1.0,
        max_tokens=128,
    )
    t0 = time.perf_counter()
    req = urllib.request.Request(BASE + "/api/v0/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        d = json.load(r)
    s = d.get("stats", {})
    return round(s.get("time_to_first_token", 0) * 1000, 1), round((time.perf_counter() - t0) * 1000, 1), round(s.get("tokens_per_second", 0), 1)


print("existing_cfg:", os.path.exists(CFG_PATH), CFG_PATH)
if os.path.exists(CFG_PATH):
    print(open(CFG_PATH).read())

for temp in (0.1, 0.0, 0.2, 0.0):
    res = [call(temp) for _ in range(5)]
    print(f"temp={temp}: ttft_ms={[x[0] for x in res]} med={statistics.median([x[0] for x in res])} | wall_ms={[x[1] for x in res]} | tps={[x[2] for x in res]}")
