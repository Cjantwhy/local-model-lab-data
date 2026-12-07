"""Round 3: answer quality vs reasoning effort / sampling / FA, on auto-graded tasks.
Usage: python3 -I bench_quality.py <run-name> [run-name...]   (see RUNS)"""
import json, re, subprocess, sys, tempfile, time
sys.path.insert(0, "~/Projects/lm-studio-optimization/inkling-2-mini-benchmark")
from common import load, chat
from hard_tasks import HARD_MATH, HARD_CODE
import common

OUT = "~/Projects/lm-studio-optimization/inkling-2-mini-benchmark/quality_results.jsonl"
MAX_TOKENS = 16384
VENDOR = dict(temperature=1.0, top_p=1.0, min_p=0.0, repeat_penalty=1.0)          # Unsloth/Inkling card
LMS_DEFAULT = dict(temperature=1.0, top_p=0.95, top_k=40, min_p=0.05, repeat_penalty=1.1)  # LM Studio UI defaults
# name: (load cfg, effort, sampling, reps)
RUNS = {
    "low":      (dict(flash_attention=False), "low", VENDOR, 2),
    "medium":   (dict(flash_attention=False), "medium", VENDOR, 2),
    "high":     (dict(flash_attention=False), "high", VENDOR, 2),
    "xhigh":    (dict(flash_attention=False), "xhigh", VENDOR, 2),
    "high-lmsdefault": (dict(flash_attention=False), "high", LMS_DEFAULT, 2),
    "high-fa-on": (dict(flash_attention=True), "high", VENDOR, 1),
}
RUNS["mlx-medium"] = ({}, "medium", VENDOR, 2)       # MLX variant
RUNS["hard-mlx-medium"] = ({}, "medium", VENDOR, 2)
# oMLX + oQ4e-mtp: LM Studio ignores reasoning_effort for this non-hub model; effort comes from the
# default in the model's chat_template.jinja (set to 0.7). Run with INKLING_MODEL=inkling-2-mini-oq4e-mtp
RUNS["hard-omlx-medium"] = ({}, "medium", VENDOR, 2)
RUNS["hard-omlx-dspark-medium"] = ({}, "medium", VENDOR, 2)  # DSpark on via set_dspark.py
for e in ("low", "medium", "high", "xhigh"):  # harder set: hard_tasks.py
    RUNS["hard-" + e] = (dict(flash_attention=False), e, VENDOR, 2)

MATH = {  # id: (question, answer)
    "m1": ("How many positive integers less than 1000 are divisible by 7 but not by 11?", 130),
    "m2": ("What is the sum of all positive divisors of 360?", 1170),
    "m3": ("In how many distinct ways can you climb a staircase of 12 steps if each move climbs either 1 or 2 steps?", 233),
    "m4": ("What is the remainder when 2^100 is divided by 13?", 3),
    "m5": ("At 3:40 on an analog clock, what is the smaller angle in degrees between the hour hand and the minute hand?", 130),
    "m6": ("How many trailing zeros does 125! (125 factorial) have?", 31),
}
MATH_SUFFIX = "\n\nEnd your reply with a line of the form `Final answer: <integer>`."

CODE = {  # id: (task, test code)
    "c1": ("Write a Python function `roman_to_int(s: str) -> int` converting a Roman numeral (I..MMMCMXCIX) to an integer.",
           "assert roman_to_int('III')==3\nassert roman_to_int('LVIII')==58\nassert roman_to_int('MCMXCIV')==1994\nassert roman_to_int('MMMCMXCIX')==3999\nassert roman_to_int('XLIV')==44"),
    "c2": ("Write a Python function `merge_intervals(iv: list[list[int]]) -> list[list[int]]` that merges overlapping or touching closed intervals and returns them sorted by start. Input may be unsorted.",
           "assert merge_intervals([[1,3],[2,6],[8,10],[15,18]])==[[1,6],[8,10],[15,18]]\nassert merge_intervals([[1,4],[4,5]])==[[1,5]]\nassert merge_intervals([])==[]\nassert merge_intervals([[5,7],[1,2],[2,3]])==[[1,3],[5,7]]\nassert merge_intervals([[1,10],[2,3]])==[[1,10]]"),
    "c3": ("Write a Python function `calc(expr: str) -> int` that evaluates an integer arithmetic expression with + - * / , parentheses, unary minus and arbitrary spaces. `/` is integer division truncating toward zero. Do not use eval or exec.",
           "assert calc('1 + 2 * 3')==7\nassert calc('(1+2)*3')==9\nassert calc('7/-2')==-3\nassert calc('-(2+3)*2')==-10\nassert calc(' 14 - 3 / 2 ')==13\nassert calc('2*(3+(4-1))/4')==3\nassert calc('-7/2')==-3"),
    "c4": ("Write a Python function `topo_order(n: int, edges: list[tuple[int,int]]) -> list[int]` returning the lexicographically smallest topological order of nodes 0..n-1, where edge (a,b) means a must come before b. Return [] if there is a cycle.",
           "assert topo_order(4,[(1,0),(2,0),(3,1)])==[2,3,1,0]\nassert topo_order(3,[])==[0,1,2]\nassert topo_order(2,[(0,1),(1,0)])==[]\nassert topo_order(5,[(4,0),(3,0),(0,1),(2,1)])==[2,3,4,0,1]"),
}
CODE_SUFFIX = "\n\nReturn only the function in a single ```python code block."


def grade_math(content, ans):
    m = re.findall(r"Final answer:\s*\**\s*\$?(-?[\d,]+)", content)
    return bool(m) and int(m[-1].replace(",", "")) == ans


def grade_code(content, tests):
    blocks = re.findall(r"```(?:python)?\n(.*?)```", content, re.S)
    if not blocks:
        return False
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as t:
        t.write(blocks[-1] + "\n\n" + tests + "\n")
    try:
        return subprocess.run([sys.executable, "-I", t.name], capture_output=True, timeout=20).returncode == 0
    except subprocess.TimeoutExpired:
        return False


with open(OUT, "a") as f:
    for run in sys.argv[1:]:
        cfg, effort, sampling, reps = RUNS[run]
        load(context_length=32768, **cfg)
        common.SAMPLING = sampling
        chat("hi", max_tokens=20)
        t0 = time.time()
        for rep in range(reps):
            maths, codes = (HARD_MATH, HARD_CODE) if run.startswith("hard-") else (MATH, CODE)
            for tid, (q, key) in list(maths.items()) + list(codes.items()):
                is_math = tid in maths
                r = chat(q + (MATH_SUFFIX if is_math else CODE_SUFFIX), max_tokens=MAX_TOKENS, effort=effort)
                ok = grade_math(r["content"], key) if is_math else grade_code(r["content"], key)
                rec = dict(run=run, rep=rep, task=tid, ok=ok, gen_tokens=r["gen_tokens"], reasoning_tokens=r["reasoning_tokens"],
                           gen_tps=r["gen_tps"], stop=r["stop"], wall=r["wall"], content_tail=r["content"][-160:])
                f.write(json.dumps(rec) + "\n"); f.flush()
                print({k: v for k, v in rec.items() if k != "content_tail"}, flush=True)
        print(f"== {run} done in {time.time()-t0:.0f}s", flush=True)
