#!/usr/bin/env python3
"""Move works picked in the local results site into the showcase project, in batches.

The queue lives in site/collect/queue.json; site/serve.py adds and removes items from the
browser. `start` processes every item that is queued or failed:

  1. import    node scripts/import-run.mjs <run dir> --id <slug> --manifest <m.json>
               (prompt from prompts.md, model names, the screenshots picked in scores.json)
  2. adapt     one `claude -p` session in the showcase project for the whole batch:
               sandbox check (harness/sandbox_check.mjs), minimal fixes for what breaks only
               in the showcase's sandboxed iframe, summary / tags / hint / stages, npm run check.
               It writes site/collect/results/<slug>.json per work.
  3. commit    git commit in the showcase, only the paths of works that finished. Never deploys.

Usage:
  python3 harness/collect.py add --run combo-r2 --task F1-T3 [--slug name]
  python3 harness/collect.py remove --run combo-r2 --task F1-T3
  python3 harness/collect.py start [--no-adapt]
  python3 harness/collect.py status
"""
import argparse
import datetime as dt
import fcntl
import json
import os
import re
import subprocess
import sys
from contextlib import contextmanager
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "harness"))
from generate_codex import parse_prompts  # noqa: E402

SHOWCASE = Path(os.environ.get("SHOWCASE_DIR", Path.home() / "Projects" / "ai-web-design-showcase"))
DIR = ROOT / "site" / "collect"
QUEUE = DIR / "queue.json"
LOCK = DIR / ".lock"
PRETTY = {"gpt-6.2-sol": "GPT-6.2 Sol", "gpt-6.2-astra": "GPT-6.2 Astra", "qwen4-35b-a3b": "Qwen4-35B-A3B"}
CLOSED = ("gpt", "claude", "gemini")
FLAG_ZH = {"blank": "画面空白", "frozen": "动画停止", "nan": "页面出现 NaN", "syntax": "语法错误", "errors": "多次报错"}
ALLOWED = ["Read", "Edit", "Write", "Glob", "Grep", "Bash(node:*)", "Bash(npm run check:*)", "Bash(npx astro check:*)",
           "Bash(ls:*)", "Bash(cat:*)", "Bash(head:*)", "Bash(tail:*)", "Bash(grep:*)", "Bash(find:*)", "Bash(wc:*)",
           "Bash(diff:*)", "Bash(cp:*)", "Bash(mkdir:*)", "Bash(sips:*)", "Bash(python3:*)", "Bash(jq:*)"]


def now():
    return dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def load(p, default=None):
    return json.loads(p.read_text()) if p.exists() else default


@contextmanager
def locked():
    DIR.mkdir(parents=True, exist_ok=True)
    with open(LOCK, "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        q = load(QUEUE, {"items": [], "job": {"state": "idle"}})
        yield q
        tmp = QUEUE.with_suffix(".tmp")
        tmp.write_text(json.dumps(q, ensure_ascii=False, indent=1))
        tmp.replace(QUEUE)


def read_queue():
    return load(QUEUE, {"items": [], "job": {"state": "idle"}})


def update(slug, **kw):
    with locked() as q:
        for it in q["items"]:
            if it["slug"] == slug:
                it.update(kw)


def set_job(**kw):
    with locked() as q:
        q["job"].update(kw)


def slugify(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return "-".join(s.split("-")[:6])


def page_title(run, task):
    p = ROOT / "runs" / run / task / "index.html"
    m = re.search(r"<title>([^<]*)</title>", p.read_text(errors="ignore"), re.I) if p.exists() else None
    return (m.group(1).strip() if m else "") or task


def taken_slugs(q):
    have = {p.stem for p in (SHOWCASE / "content" / "exhibits").glob("*.json")}
    return have | {it["slug"] for it in q["items"]}


def add(run, task, slug=None, base=None):
    """base: the run that holds run.json / meta.json / scores.json, when `run` only holds a later
    version of the page (e.g. rt-test: the same page after the runtime-fix step)."""
    task = task.upper()
    if base and not (ROOT / "runs" / base / task).exists():
        raise SystemExit(f"runs/{base}/{task} not found")
    if not (ROOT / "runs" / run / task / "index.html").exists():
        raise SystemExit(f"runs/{run}/{task}/index.html not found")
    with locked() as q:
        for it in q["items"]:
            if it["run"] == run and it["task"] == task:
                if it["status"] in ("queued", "failed") and slug and slug != it["slug"]:
                    it["slug"] = slug
                return it
        title = page_title(run, task)
        stem = slugify(slug or re.split(r"\s+[—–|:·-]\s+", title)[0]) or slugify(f"{run}-{task}")
        cand, n, taken = stem, 2, taken_slugs(q)
        while cand in taken:
            cand, n = f"{stem}-{n}", n + 1
        it = {"run": run, "task": task, "slug": cand, "title": title, "status": "queued", "addedAt": now()}
        if base:
            it["base"] = base
        q["items"].append(it)
        return it


def remove(run, task):
    task = task.upper()
    with locked() as q:
        before = len(q["items"])
        q["items"] = [it for it in q["items"]
                      if not (it["run"] == run and it["task"] == task and it["status"] in ("queued", "failed"))]
        return before != len(q["items"])


# ---------- 1. import ----------

def openness(models):
    """open / closed, or mixed when open and closed models worked together (e.g. Qwen designs, GPT codes)."""
    kinds = {"closed" if any(m.startswith(c) for c in CLOSED) else "open" for m in models if m}
    return kinds.pop() if len(kinds) == 1 else "mixed"


def manifest(it):
    run_dir = ROOT / "runs" / it["run"]
    d = run_dir / it["task"]
    base_dir = ROOT / "runs" / it.get("base", it["run"])
    run = load(base_dir / "run.json", {})
    meta = load(base_dir / it["task"] / "meta.json", {})
    # the score belongs to the page it was given for: not carried over to a fixed version
    score = load(run_dir / "scores.json", {}).get(it["task"], {})
    picks = load(d / "shots.json")  # optional [[shot name, caption], ...] for runs without scores.json
    fix = load(d / "runtime_fix.json", {})
    _, prompts = parse_prompts((ROOT / "prompts.md").read_text())
    model = run.get("model") or meta.get("model") or ""
    designer = run.get("designer")
    name = PRETTY.get(model, model)
    if designer:
        name = f"{PRETTY.get(designer, designer)} 设计 × {name} 编码"
    u = meta.get("usage") or {}
    params = []
    if designer:
        params.append({"label": "设计", "value": f"{designer} · 推理强度 {run.get('designer_effort', '?')}"})
    params.append({"label": "编码" if designer else "模型", "value": f"{model} · Codex CLI"})
    params.append({"label": "推理强度", "value": run.get("reasoning_effort") or meta.get("reasoning_effort") or "?"})
    gen = [f"{u['completion_tokens']:,} tok" if u.get("completion_tokens") else None,
           f"{meta['seconds_total']} s" if meta.get("seconds_total") else None]
    if any(gen):
        params.append({"label": "生成", "value": " · ".join(g for g in gen if g)})
    if score.get("total") is not None:
        params.append({"label": "评测得分", "value": f"{score['total']} / 30（{it['run']} · {it['task']}）"})
    if fix.get("fixed") and (d / "index.pre-runtime.html").exists():
        import difflib
        old = (d / "index.pre-runtime.html").read_text().splitlines()
        new = (d / "index.html").read_text().splitlines()
        lines = sum(max(i2 - i1, j2 - j1) for tag, i1, i2, j1, j2 in
                    difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes() if tag != "equal")
        flags = [FLAG_ZH.get(f.split("(")[0], f) for f in fix.get("flags", [])]
        params.append({"label": "运行时修复", "value": f"Codex 补丁 {len(fix.get('rounds', []))} 轮 · 改 {lines} 行"
                                                    f"（修复前：{'、'.join(dict.fromkeys(flags))}）"})
    shots = []
    for name_, cap in picks or score.get("shots", []):
        m = re.search(r"-t(\d{3})\b", name_)
        shots.append({"file": f"{name_}.png", "at": int(m.group(1)) if m else 0, "cap": cap})
    # works that change over time: also bring every timed shot (NN-tNNN.png), for the showcase's stage timeline
    have = {x["file"] for x in shots}
    for f in sorted((d / "shots").glob("*-t[0-9][0-9][0-9].png")):
        if f.name not in have:
            shots.append({"file": f.name, "at": int(f.stem[-3:])})
    if not shots:  # fall back to the hero shot
        shots = [{"file": f.name, "at": 0} for f in sorted((d / "shots").glob("01-*.png"))[:1]]
    return {
        "prompt": prompts.get(it["task"], ""),
        "model": f"{designer}+{model}" if designer else model,
        "modelName": name,
        "openness": openness([designer, model] if designer else [model]),
        "params": params,
        "source": {"project": "llm-capability-test", "run": it["run"], "task": it["task"], "score": score.get("total"),
                   **({"base": it["base"]} if it.get("base") else {})},
        "shots": shots,
    }


def do_import(it, log):
    mdir = DIR / "manifests"
    mdir.mkdir(parents=True, exist_ok=True)
    mp = mdir / f"{it['slug']}.json"
    mp.write_text(json.dumps(manifest(it), ensure_ascii=False, indent=1))
    cmd = ["node", "scripts/import-run.mjs", str(ROOT / "runs" / it["run"] / it["task"]), "--id", it["slug"], "--manifest", str(mp)]
    log.write(f"\n== import {it['slug']} {now()}\n$ {' '.join(cmd)}\n")
    log.flush()
    p = subprocess.run(cmd, cwd=SHOWCASE, stdout=log, stderr=subprocess.STDOUT)
    return p.returncode == 0


# ---------- 2. adapt ----------

def adapt_prompt(items):
    lines = []
    for it in items:
        d = ROOT / "runs" / it["run"] / it["task"]
        b = it.get("base", it["run"])
        design = d / "design" / "design.md"
        fixed = (d / "index.pre-runtime.html").exists()
        lines.append(
            f"- `{it['slug']}`：来自 {it['run']} 的 {it['task']}（页面 `{d}/index.html`，截图 `{d}/shots/`，"
            f"评分理由在 `{ROOT}/runs/{b}/scores.json` 的 \"{it['task']}\" 键"
            + (f"，设计稿 `{design}`" if design.exists() else "")
            + (f"；这是经过运行时修复的版本，修复前是 `{d}/index.pre-runtime.html`，评分是给修复前打的，"
               "评分理由里说的空白/黑屏等问题已经修好，以截图为准" if fixed else "") + "）")
    res = DIR / "results"
    return f"""你在展示馆项目 {SHOWCASE}（Astro 静态站，作品在 `<iframe sandbox="allow-scripts allow-forms">` 里运行，详情页另加 allow-pointer-lock，
没有 same-origin；`public/_headers` 给 /works/* 加了 CSP sandbox）里，把刚导入的几件模型生成的作品适配好。先读 README.md 和
`content/exhibits/ada-balcony-garden.json`（手写字段的范例）、`src/lib/exhibits.ts`（字段定义）。

本批作品（已经由导入脚本放好 `public/works/<slug>/index.html`、`public/shots/<slug>/`、`content/exhibits/<slug>.json`）：
{chr(10).join(lines)}

对每一件：
1. 沙箱检查：`node {ROOT}/harness/sandbox_check.mjs {SHOWCASE}/public/works/<slug>/index.html --out {res}/<slug>-check`
   （同一页面在沙箱 iframe 和普通 iframe 里各跑一次，输出两边的报错、`onlyInSandbox` 和截图）。看截图，和原截图对比。
   如果作品的主要交互需要点击或按键才会触发存储、弹窗、跳转等，读源码确认那些路径在沙箱里会不会抛错。
2. 只修“放进展示馆才出的问题”：沙箱里 localStorage / sessionStorage / cookie 抛错、alert / confirm 被忽略导致逻辑走错、
   top 跳转、iframe 尺寸或滚动导致的布局问题等。表单提交已经由站点的 allow-forms 放开，不要再为表单写特殊逻辑。改动要最小（例如给存储访问包 try/catch），不重写、不美化，
   改的是 `public/works/<slug>/index.html`。改之前先 `cp` 一份到 `{res}/<slug>.orig.html`，改完 `diff` 核对并重新跑沙箱检查。
   模型自己的 bug（不放进沙箱也有的）不修，作品要保持模型原样，只在结果里记下来。
3. 补 `content/exhibits/<slug>.json` 的手写字段（保留导入脚本写的字段）：
   - `title`：页面 `<title>` 不合适（太长、带副标题、是占位）时改成作品自己的名字；
   - `summary`：卡片上的一句话中文简介，像范例的“停留 4 分钟，看它老去”，说看点或怎么看，不超过 20 个字；
   - `tags`：`3d`（Three.js / WebGL）、`motion`（要停留观看才看得懂）按实际填；
   - `cover`：从 `shots` 里挑最能代表作品的一张（默认是第一张）；
   - `hint`、`stages`：只给需要停留或交互才看得懂的作品填，格式照范例；stages 的 shot 只能用 `public/shots/<slug>/` 里已有的图，
     `at` 是秒，要和作品源码里的实际时间对得上；不需要就保持 null。
4. 不要动别的作品和站点代码，不要 git commit，不要部署。

全部做完后跑一次 `npm run check`（在 {SHOWCASE}），有和本批作品相关的错误就修。

最后为每件作品写 `{res}/<slug>.json`：
{{"slug": "...", "ok": true, "fixes": ["改了什么、为什么，一条一句；没改就空数组"], "issues": ["模型自己的问题，没修，一条一句"], "summary": "最终写的 summary"}}
ok 为 false 表示这件作品放进展示馆后仍然不能正常看（写清原因）。全程中文，不要提问。"""


def adapt(items, log):
    res = DIR / "results"
    res.mkdir(parents=True, exist_ok=True)
    for it in items:
        (res / f"{it['slug']}.json").unlink(missing_ok=True)
    cmd = ["claude", "-p", adapt_prompt(items), "--permission-mode", "acceptEdits",
           "--add-dir", str(ROOT), "--allowedTools", *ALLOWED]
    log.write(f"\n== claude adapt {', '.join(i['slug'] for i in items)} {now()}\n")
    log.flush()
    p = subprocess.run(cmd, cwd=SHOWCASE, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    log.write(f"\n== claude exit {p.returncode} {now()}\n")
    return {it["slug"]: load(res / f"{it['slug']}.json") for it in items}


# ---------- 3. commit ----------

def commit(done, results, log):
    paths = []
    for it in done:
        s = it["slug"]
        paths += [f"public/works/{s}", f"public/shots/{s}", f"content/exhibits/{s}.json"]
    paths = [p for p in paths if (SHOWCASE / p).exists()]
    if not paths:
        return None
    git = lambda *a: subprocess.run(["git", *a], cwd=SHOWCASE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    git("add", "--", *paths)
    if not git("diff", "--cached", "--quiet", "--", *paths).returncode:
        log.write("\n== commit: nothing changed\n")
        return None
    subj = "Add exhibit" + ("s" if len(done) > 1 else "") + ": " + ", ".join(it["slug"] for it in done)
    body = []
    for it in done:
        r = results.get(it["slug"]) or {}
        body.append(f"- {it['slug']}: {it['run']} {it['task']}")
        body += [f"  - fix: {f}" for f in r.get("fixes", [])]
    msg = subj + "\n\nImported from llm-capability-test and adapted for the sandboxed showcase.\n\n" + "\n".join(body) + \
        "\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
    p = git("commit", "-m", msg, "--", *paths)
    log.write(f"\n== commit\n{p.stdout}\n")
    if p.returncode:
        return None
    return git("rev-parse", "--short", "HEAD").stdout.strip()


def start(no_adapt=False):
    with locked() as q:
        if q["job"].get("state") == "running" and q["job"].get("pid") and pid_alive(q["job"]["pid"]):
            raise SystemExit("a batch is already running")
        batch = [it for it in q["items"] if it["status"] in ("queued", "failed")]
        if not batch:
            raise SystemExit("nothing queued")
        for it in batch:
            it.update(status="importing", error=None)
        logp = ROOT / "logs" / f"collect-{dt.datetime.now():%Y%m%d-%H%M%S}.log"
        q["job"] = {"state": "running", "pid": os.getpid(), "started": now(), "log": str(logp.relative_to(ROOT)),
                    "slugs": [it["slug"] for it in batch]}
    logp.parent.mkdir(exist_ok=True)
    with open(logp, "w") as log:
        ok = []
        for it in batch:
            if do_import(it, log):
                update(it["slug"], status="adapting" if not no_adapt else "imported")
                ok.append(it)
            else:
                update(it["slug"], status="failed", error="导入失败，见日志")
        results = {}
        if ok and not no_adapt:
            set_job(phase="adapt")
            results = adapt(ok, log)
        done = []
        for it in ok:
            r = results.get(it["slug"])
            if no_adapt:
                done.append(it)
            elif r is None:
                update(it["slug"], status="failed", error="适配会话没写结果文件，见日志")
            else:
                update(it["slug"], status="done" if r.get("ok") else "failed", result=r,
                       error=None if r.get("ok") else "适配后仍不能正常看：" + "；".join(r.get("issues", [])[:2]))
                if r.get("ok"):
                    done.append(it)
        set_job(phase="commit")
        sha = commit(done, results, log) if done else None
        for it in done:
            update(it["slug"], status="committed" if sha else "done", commit=sha)
    set_job(state="done", phase=None, finished=now(), commit=sha,
            summary=f"{len(done)}/{len(batch)} 件完成" + (f"，已提交 {sha}（未部署）" if sha else ""))


def pid_alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("add", "remove"):
        s = sub.add_parser(c)
        s.add_argument("--run", required=True)
        s.add_argument("--task", required=True)
        if c == "add":
            s.add_argument("--slug")
            s.add_argument("--base", help="run holding run.json/meta.json when --run only has a later version of the page")
    s = sub.add_parser("start")
    s.add_argument("--no-adapt", action="store_true")
    sub.add_parser("status")
    a = ap.parse_args()
    if a.cmd == "add":
        print(json.dumps(add(a.run, a.task, a.slug, a.base), ensure_ascii=False))
    elif a.cmd == "remove":
        print("removed" if remove(a.run, a.task) else "not removable")
    elif a.cmd == "start":
        try:
            start(a.no_adapt)
        except BaseException as e:
            if not isinstance(e, SystemExit):
                set_job(state="failed", error=repr(e), finished=now())
            raise
    else:
        print(json.dumps(read_queue(), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
