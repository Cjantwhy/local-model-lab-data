"""Shared helpers: load inkling-2-mini via LM Studio REST with a given load config, then chat."""
import json, os, subprocess, time, urllib.request

LMS = "~/.lmstudio/bin/lms"
MODEL = os.environ.get("INKLING_MODEL", "thinkingmachines/inkling-2-mini")  # e.g. inkling-2-mini-oq4e-mtp
BASE = "http://localhost:1234"
SAMPLING = dict(temperature=1.0)  # GGUF general.sampling.temp; no other vendor values shipped


def _post(path, body, timeout=1800):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        return json.load(urllib.request.urlopen(req, timeout=timeout))
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{e.code}: {e.read().decode()[:500]}")


def load(**cfg):
    """cfg keys = REST load_config names: context_length, eval_batch_size, flash_attention, num_experts, parallel, ..."""
    subprocess.run([LMS, "unload", "--all"], capture_output=True)
    d = _post("/api/v1/models/load", dict(model=MODEL, echo_load_config=True, **cfg))
    lc = d["load_config"]; lc.pop("prompt_template", None)
    return lc


def chat(content, max_tokens=600, effort="low", **extra):
    body = dict(model=MODEL, messages=[{"role": "user", "content": content}], max_tokens=max_tokens,
                reasoning_effort=effort, **SAMPLING, **extra)
    t0 = time.time()
    d = _post("/api/v0/chat/completions", body)
    s, u, m = d["stats"], d["usage"], d["choices"][0]["message"]
    return dict(prompt_tokens=u["prompt_tokens"], gen_tokens=u["completion_tokens"],
                reasoning_tokens=(u.get("completion_tokens_details") or {}).get("reasoning_tokens"),
                gen_tps=round(s["tokens_per_second"], 2), ttft=round(s["time_to_first_token"], 2),
                stop=s.get("stop_reason"), wall=round(time.time() - t0, 1),
                content=m.get("content") or "", reasoning=m.get("reasoning_content") or m.get("reasoning") or "")
