#!/usr/bin/env python3
"""从私有工作区单向导出公开数据。

用法：
  python3 -I export/export.py            # 导出并替换 data/ 和 methods/
  python3 -I export/export.py --check    # 只检查，不写仓库

规则固定，不需要人工挑文件：
- 清单在 export/sources.json；加一轮测试或一个测速目录只改清单。
- 每题导出 index.html、修复前的原页面、设计稿、修复记录、截图（PNG 转 JPEG）、精简后的 meta 和 capture。
- 模型思考过程只在 0 分题里导出。
- 不导出：录屏、日志、agent 说明、事件流、请求原文、编译产物。
- 文本里的本机 home 路径换成 ~；本人邮箱（git 配置里的）和 LAB_PRIVATE_TERMS 里列的词换成 [redacted]。作品里模型虚构的邮箱不动。
- 写完后全量扫描：发现本机路径、本人标识或疑似密钥就以退出码 2 停止，仓库保持原样。
- 输出可复现：没有时间戳，图片转换按源文件哈希缓存，源不变则重跑无差异。

退出码：0 成功；2 扫描到敏感内容；3 源文件缺失或清单有误。
"""
import argparse, fnmatch, hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
HOME = str(Path.home())
TEXT_EXT = {'.md', '.json', '.jsonl', '.html', '.py', '.mjs', '.js', '.txt', '.sh', '.jinja'}
SHOT_MAX_PX = 1600
JPEG_QUALITY = 80
META_KEYS = ['id', 'runner', 'model', 'sampling', 'reasoning_effort', 'max_tokens', 'attempts',
             'finish_reason', 'extract_status', 'html_bytes', 'tool_calls', 'reasoning_chars',
             'seconds_total', 'seconds_to_first_token', 'seconds_thinking', 'tokens_per_second', 'finished_at']
CAPTURE_KEYS = ['id', 'consoleErrors', 'pageErrors', 'failedRequests', 'fps', 'gl', 'blank', 'seconds', 'notes']
RUN_DROP_KEYS = set()
TASK_FILES = ['index.html', 'index.orig.html', 'index.pre-runtime.html', 'check.json',
              'runtime.json', 'runtime_fix.json', 'extra-steps.json']
SPEED_DATA_GLOBS = ['*.jsonl', 'lmstudio-default-config*.json']
SPEED_METHOD_GLOBS = ['*.py', 'README.md']
SPEED_SKIP = ['*.before.json', '*.orig.*']



def personal_terms():
    """本人的邮箱等标识：运行时从 git 配置和环境变量读取，不写进脚本。
    作品里模型虚构的邮箱是作品的一部分，不替换。"""
    terms = set()
    for key in ('user.email',):
        try:
            v = subprocess.run(['git', 'config', '--global', key], capture_output=True, text=True).stdout.strip()
        except FileNotFoundError:
            v = ''
        if v:
            terms.add(v)
    terms.update(t.strip() for t in os.environ.get('LAB_PRIVATE_TERMS', '').split(',') if t.strip())
    return sorted(terms, key=len, reverse=True)


PERSONAL = personal_terms()
SECRET_RES = [
    re.compile(r'sk-[A-Za-z0-9_-]{20,}'),
    re.compile(r'gh[pousr]_[A-Za-z0-9]{20,}'),
    re.compile(r'AKIA[0-9A-Z]{16}'),
    re.compile(r'xox[abpr]-[A-Za-z0-9-]{10,}'),
    re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----'),
    re.compile(r'AIza[0-9A-Za-z_-]{35}'),
]


class ExportError(Exception):
    pass


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def scrub(text: str) -> str:
    text = text.replace(HOME, '~')
    for t in PERSONAL:
        text = text.replace(t, '[redacted]')
    return text


class Exporter:
    def __init__(self, src: Path, stage: Path, cache: Path):
        self.src, self.stage, self.cache = src, stage, cache
        self.manifest = {}
        self.missing = []

    def _record(self, rel: str, source: str):
        self.manifest[rel] = {'sha256': sha256(self.stage / rel), 'source': source}

    def put_text(self, rel: str, text: str, source: str):
        out = self.stage / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(scrub(text), encoding='utf-8')
        self._record(rel, source)

    def put_json(self, rel: str, obj, source: str):
        self.put_text(rel, json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + '\n', source)

    def copy(self, src: Path, rel: str):
        if src.suffix in TEXT_EXT:
            self.put_text(rel, src.read_text(encoding='utf-8', errors='replace'), self.rel_src(src))
        else:
            out = self.stage / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, out)
            self._record(rel, self.rel_src(src))

    def rel_src(self, p: Path) -> str:
        return str(p.relative_to(self.src))

    def shot(self, src: Path, rel_dir: str):
        """PNG/JPEG 统一转成长边不超过 SHOT_MAX_PX 的 JPEG，按源哈希缓存。"""
        key = sha256(src)
        cached = self.cache / f'{key}-{SHOT_MAX_PX}-{JPEG_QUALITY}.jpg'
        if not cached.exists():
            self.cache.mkdir(parents=True, exist_ok=True)
            tmp = cached.with_suffix('.tmp.jpg')
            subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', str(JPEG_QUALITY),
                            '-Z', str(SHOT_MAX_PX), str(src), '--out', str(tmp)],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            tmp.rename(cached)
        rel = f'{rel_dir}/{src.stem}.jpg'
        out = self.stage / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(cached, out)
        self._record(rel, self.rel_src(src))

    def need(self, p: Path) -> bool:
        if not p.exists():
            self.missing.append(str(p.relative_to(self.src)) if p.is_relative_to(self.src) else str(p))
            return False
        return True

    # ---------- 方法 ----------
    def methods(self, cfg):
        c = cfg['methods']['creativity']
        for f in c['files']:
            p = self.src / f
            if self.need(p):
                self.copy(p, f'methods/creativity/{p.name}')
        hd = self.src / c['harness_dir']
        if self.need(hd):
            for p in sorted(hd.iterdir()):
                if p.is_file() and any(fnmatch.fnmatch(p.name, g) for g in c['harness_globs']):
                    self.copy(p, f'methods/creativity/harness/{p.name}')

    # ---------- 创造力 ----------
    def creativity(self, cfg):
        index = []
        for run in cfg['creativity_runs']:
            rdir = self.src / run['src']
            if not self.need(rdir):
                continue
            rid = run['id']
            base = f'data/creativity/{rid}'
            scores = {}
            sp = rdir / 'scores.json'
            if run['counted']:
                if self.need(sp):
                    scores = json.loads(sp.read_text())
                    self.copy(sp, f'{base}/scores.json')
            if run.get('report'):
                rp = self.src / run['report']
                if self.need(rp):
                    self.copy(rp, f'{base}/report.md')
            for extra in run.get('extra_files', []):
                ep = rdir / extra
                if self.need(ep):
                    self.copy(ep, f'{base}/{extra}')

            run_meta = {}
            rj = rdir / 'run.json'
            if rj.exists():
                run_meta = json.loads(rj.read_text())
            tasks = sorted(p.name for p in rdir.iterdir() if p.is_dir() and re.fullmatch(r'[FD]\d-T\d', p.name))
            for tid in tasks:
                self.task(rdir / tid, f'{base}/{tid}', failed=(run['counted'] and scores.get(tid, {}).get('total', 1) == 0))

            totals = [v.get('total', 0) for v in scores.values()]
            entry = {k: run[k] for k in ('id', 'label', 'kind', 'counted') if k in run}
            if 'base' in run:
                entry['base'] = run['base']
            entry['date'] = run.get('date') or str(run_meta.get('started_at', ''))[:10]
            entry['tasks'] = tasks
            if run_meta:
                entry['run'] = run_meta
            if totals:
                entry['avg'] = round(sum(totals) / len(totals), 1)
                entry['runnable'] = sum(1 for t in totals if t > 0)
            index.append(entry)
        self.put_json('data/creativity/runs.json', index, 'export/sources.json')

    def task(self, tdir: Path, rel: str, failed: bool):
        # 失败题可能没有页面（例如思考耗尽 token），其余文件照常导出
        if not failed and not self.need(tdir / 'index.html'):
            return
        for name in TASK_FILES:
            p = tdir / name
            if p.exists():
                self.copy(p, f'{rel}/{name}')
        meta = {}
        for mp, key in ((tdir / 'meta.json', None), (tdir / 'design' / 'meta.json', 'design')):
            if mp.exists():
                m = json.loads(mp.read_text())
                slim = {k: m[k] for k in META_KEYS if k in m}
                u = m.get('usage') or {}
                if u:
                    slim['usage'] = {k: u[k] for k in ('prompt_tokens', 'completion_tokens') if k in u}
                    rt = (u.get('completion_tokens_details') or {}).get('reasoning_tokens')
                    if rt is not None:
                        slim['usage']['reasoning_tokens'] = rt
                if key:
                    meta[key] = slim
                else:
                    meta.update(slim)
        if meta:
            self.put_json(f'{rel}/meta.json', meta, self.rel_src(tdir / 'meta.json'))
        cp = tdir / 'capture.json'
        if cp.exists():
            c = json.loads(cp.read_text())
            self.put_json(f'{rel}/capture.json', {k: c[k] for k in CAPTURE_KEYS if k in c}, self.rel_src(cp))
        dp = tdir / 'design' / 'design.md'
        if dp.exists():
            self.copy(dp, f'{rel}/design.md')
        shots = tdir / 'shots'
        if shots.is_dir():
            for p in sorted(shots.iterdir()):
                if p.suffix.lower() in ('.png', '.jpg', '.jpeg'):
                    self.shot(p, f'{rel}/shots')
        if failed:
            for rp, name in ((tdir / 'reasoning.md', 'reasoning.md'), (tdir / 'design' / 'reasoning.md', 'design-reasoning.md')):
                if rp.exists():
                    self.copy(rp, f'{rel}/{name}')

    # ---------- 调速 ----------
    def speed(self, cfg):
        env = cfg['speed_env']
        for b in cfg['speed_benchmarks']:
            bdir = self.src / b
            if not self.need(bdir / 'README.md'):
                continue
            for p in sorted(bdir.iterdir()):
                if not p.is_file() or any(fnmatch.fnmatch(p.name, g) for g in SPEED_SKIP):
                    continue
                if any(fnmatch.fnmatch(p.name, g) for g in SPEED_METHOD_GLOBS):
                    self.copy(p, f'methods/speed/{bdir.name}/{p.name}')
                elif p.name == 'lab.json':
                    # 网站用的汇总：默认 → 调优后，每个数字都出自同目录的 README 和原始结果
                    self.copy(p, f'data/speed/{env}/{bdir.name}/summary.json')
                elif any(fnmatch.fnmatch(p.name, g) for g in SPEED_DATA_GLOBS):
                    self.copy(p, f'data/speed/{env}/{bdir.name}/{p.name}')


def scan(stage: Path):
    hits = []
    user = Path.home().name
    for p in sorted(stage.rglob('*')):
        if not p.is_file() or p.suffix not in TEXT_EXT:
            continue
        text = p.read_text(encoding='utf-8', errors='replace')
        rel = p.relative_to(stage)
        if HOME in text or f'/Users/{user}' in text:
            hits.append(f'{rel}: 本机路径')
        for t in PERSONAL:
            if t in text:
                hits.append(f'{rel}: 本人标识 {t[:3]}…')
        for r in SECRET_RES:
            if r.search(text):
                hits.append(f'{rel}: 疑似密钥 {r.pattern[:12]}')
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=str(Path.home() / 'Projects'))
    ap.add_argument('--check', action='store_true', help='只检查，不替换仓库里的 data/ 和 methods/')
    a = ap.parse_args()

    cfg = json.loads((REPO / 'export' / 'sources.json').read_text())
    stage = REPO / '.export-stage'
    shutil.rmtree(stage, ignore_errors=True)
    stage.mkdir()
    ex = Exporter(Path(a.src).expanduser().resolve(), stage, REPO / '.export-cache')
    ex.methods(cfg)
    ex.creativity(cfg)
    ex.speed(cfg)

    if ex.missing:
        print('源文件缺失，未导出：', *ex.missing, sep='\n  ')
        sys.exit(3)
    hits = scan(stage)
    if hits:
        print(f'扫描到 {len(hits)} 处敏感内容，仓库未改动：', *hits[:50], sep='\n  ')
        sys.exit(2)

    ex.put_json('MANIFEST.json', dict(sorted(ex.manifest.items())), 'export/export.py')
    n = len(ex.manifest)
    size = sum((stage / k).stat().st_size for k in ex.manifest)
    if a.check:
        print(f'检查通过：{n} 个文件，{size / 1e6:.1f} MB（未写入）')
        shutil.rmtree(stage)
        return
    for d in ('data', 'methods'):
        shutil.rmtree(REPO / d, ignore_errors=True)
        if (stage / d).exists():
            (stage / d).rename(REPO / d)
    (stage / 'MANIFEST.json').replace(REPO / 'MANIFEST.json')
    shutil.rmtree(stage)
    print(f'导出完成：{n} 个文件，{size / 1e6:.1f} MB')


if __name__ == '__main__':
    try:
        main()
    except ExportError as e:
        print(e)
        sys.exit(3)
