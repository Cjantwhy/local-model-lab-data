"""Smoke-test d1-omni-2b-mlx on whatever MLX runtime LM Studio has selected.
Usage: python3 -I check.py <label> <image.png> <speech.wav>   -> appends to results.jsonl"""
import base64, json, subprocess, sys, time, urllib.request

MODEL = "d1-omni-2b-mlx"
LMS = "~/.lmstudio/bin/lms"
OUT = "~/Projects/lm-studio-optimization/d1-omni-2b-mlx-check/results.jsonl"
label, img, wav = sys.argv[1:4]


def post(path, body, timeout=300):
    req = urllib.request.Request("http://localhost:1234" + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        return json.load(urllib.request.urlopen(req, timeout=timeout))
    except urllib.error.HTTPError as e:
        return {"error": e.read().decode()[:400]}


def chat(messages, **kw):
    t0 = time.time()
    d = post("/api/v0/chat/completions", dict(model=MODEL, messages=messages, temperature=0.2, **kw))
    if "error" in d:
        return dict(ok=False, error=d["error"])
    m, s = d["choices"][0]["message"], d.get("stats", {})
    return dict(content=(m.get("content") or "")[:300], tool_calls=m.get("tool_calls"), tokens=d["usage"]["completion_tokens"],
                tps=round(s.get("tokens_per_second", 0), 1), ttft=round(s.get("time_to_first_token", 0), 2), wall=round(time.time() - t0, 1))


subprocess.run([LMS, "unload", "--all"], capture_output=True)
t0 = time.time()
ld = post("/api/v1/models/load", dict(model=MODEL, context_length=8192))
res = dict(label=label, load=("ok" if "error" not in ld else ld["error"]), load_s=round(time.time() - t0, 1))
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()

r = chat([{"role": "user", "content": "Write a Python function that returns the n-th Fibonacci number iteratively, with a docstring."}], max_tokens=400)
res["text"] = r
r = chat([{"role": "user", "content": [{"type": "text", "text": "What shape and color is in this image? Answer in one short sentence."},
                                       {"type": "image_url", "image_url": {"url": "data:image/png;base64," + b64(img)}}]}], max_tokens=100)
res["image"] = r
r = chat([{"role": "user", "content": [{"type": "text", "text": "Transcribe this audio, then say what the secret word is."},
                                       {"type": "input_audio", "input_audio": {"data": b64(wav), "format": "wav"}}]}], max_tokens=100)
res["audio"] = r
tools = [{"type": "function", "function": {"name": "get_weather", "description": "Get current weather for a city",
          "parameters": {"type": "object", "properties": {"city": {"type": "string"}}, "required": ["city"]}}}]
r = chat([{"role": "user", "content": "What's the weather in Tokyo right now? Use the tool."}], tools=tools, max_tokens=200)
res["tool"] = r
open(OUT, "a").write(json.dumps(res, ensure_ascii=False) + "\n")
print(json.dumps(res, ensure_ascii=False, indent=1))
