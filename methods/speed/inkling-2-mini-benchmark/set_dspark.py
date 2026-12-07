"""Toggle DSpark speculative decoding for mlx-community/Inkling-2-Mini-oQ4e-mtp (oMLX runtime).
LM Studio's CLI/REST don't expose it; it only reads llm.load.speculativeDecoding.draftDspark from the
per-model default config. Only that key is changed; every other saved field is kept.
Usage: python3 -I set_dspark.py on|off"""
import json, os, sys
P = "~/.lmstudio/.internal/user-concrete-model-default-config/mlx-community/Inkling-2-Mini-oQ4e-mtp.json"
KEY = "llm.load.speculativeDecoding.draftDspark"
on = sys.argv[1] == "on"
cfg = json.load(open(P)) if os.path.exists(P) else {"preset": "", "operation": {"fields": []}, "load": {"fields": []}}
fields = [f for f in cfg["load"]["fields"] if f["key"] != KEY] + [{"key": KEY, "value": on}]
cfg["load"]["fields"] = fields
json.dump(cfg, open(P, "w"), indent=2)
print("dspark", "on" if on else "off", "| other fields kept:", [f["key"] for f in cfg["load"]["fields"] + cfg["operation"]["fields"] if f["key"] != KEY])
