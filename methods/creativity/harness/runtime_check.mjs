// Runtime check for generated pages: does the page actually run and show something?
// (The syntax check in fix_syntax.py only runs `node --check`; this opens the page.)
//
// Per page, in headless Chromium (same GPU flags and viewport as capture.mjs):
//   1. load, then watch for ~8 s:
//      - page errors (uncaught exceptions) and console errors
//      - the page's own requestAnimationFrame loop: calls in [2,3] s vs [7,8] s
//        (a loop that ran and then stopped = "loopStopped")
//      - screenshot at 3 s and 8 s of the main canvas (or the viewport): share of
//        the most common colour and luminance spread ("blank" = near one colour)
//      - "NaN" in DOM attributes / inline styles / visible text
//      (network errors such as net::ERR_* trigger up to 2 retries; still failing = "network")
//   2. generic interaction probe: scroll through the page, sweep every
//      <input type=range> and [role=slider], move the mouse over the page;
//      then errors / NaN / loop are checked again.
//
// Severity (the "severity" field):
//   fatal   blank, loopStopped, a SyntaxError, NaN visible in the DOM, 3+ errors,
//           or the check itself aborted                      -> goes to fix_runtime.py
//   minor   some other error (e.g. one exception, page keeps running) -> recorded only
//   network only CDN / network failures, even after retries  -> inconclusive
//   ok
//
// Output: runtime.json (+ runtime/ screenshots) next to each checked page, and a
// table on stdout. Changes nothing else.
//
// Usage:
//   node harness/runtime_check.mjs --run combo-r2
//   node harness/runtime_check.mjs --run combo-r2 --only D2 F1-T2
//   node harness/runtime_check.mjs --run combo-r3 --page D2-T2/fix-rt/r1/index.html   # any page under the run
import { chromium } from 'playwright';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const VIEW = { width: 1440, height: 900 };
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// "blank": almost every pixel of the canvas (overlays hidden) has the same
// luminance as its neighbours, i.e. there is no picture, only a flat fill/gradient
const BLANK_FLAT = 0.97; // tuned on combo-r2, see runtime_check notes

const argv = process.argv.slice(2);
const arg = (n) => { const i = argv.indexOf(n); return i >= 0 ? argv[i + 1] : undefined; };
const run = arg('--run');
if (!run) {
  console.error('usage: node harness/runtime_check.mjs --run <name> [--only F1 D2-T3]');
  process.exit(1);
}
const pages = argv.flatMap((a, i) => (argv[i - 1] === '--page' ? [a] : []));
const oi = argv.indexOf('--only');
const only = oi >= 0 ? argv.slice(oi + 1).filter((a) => !a.startsWith('--')) : null;
const runDir = path.join(ROOT, 'runs', run);

const server = http.createServer((req, res) => {
  const p = path.join(runDir, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (!p.startsWith(runDir) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) return res.writeHead(404).end();
  res.writeHead(200, { 'Content-Type': p.endsWith('.html') ? 'text/html; charset=utf-8' : 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
});
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${server.address().port}`;

// Count the page's own rAF calls (installed before any page script).
const INIT = () => {
  const raf = window.requestAnimationFrame.bind(window);
  window.__rc = { calls: 0 };
  window.requestAnimationFrame = (cb) => { window.__rc.calls++; return raf(cb); };
};

// Find NaN that reached the DOM: attributes, inline styles, visible text.
const scanNaN = () => {
  const out = [];
  const re = /(^|[^A-Za-z])NaN([^A-Za-z]|$)/;
  for (const el of document.querySelectorAll('*')) {
    if (el.tagName === 'SCRIPT' || el.tagName === 'STYLE') continue;
    for (const a of el.attributes) {
      if (re.test(a.value)) out.push(`<${el.tagName.toLowerCase()} ${a.name}="${a.value.slice(0, 80)}">`);
    }
    if (out.length > 20) break;
  }
  const text = document.body?.innerText || '';
  const m = text.match(/.{0,30}(^|[^A-Za-z])NaN([^A-Za-z]|$).{0,30}/);
  if (m) out.push(`text: "${m[0].replace(/\s+/g, ' ').trim()}"`);
  return out;
};

// Region to judge: the largest visible interactive canvas if it covers >= 40% of the viewport, else the viewport.
const mainRegion = () => {
  let best = null;
  for (const c of document.querySelectorAll('canvas')) {
    // a pointer-events:none canvas is a decorative layer (grain, dust, vines) over HTML content
    if (getComputedStyle(c).pointerEvents === 'none') continue;
    const r = c.getBoundingClientRect();
    const x = Math.max(0, r.left), y = Math.max(0, r.top);
    const w = Math.min(innerWidth, r.right) - x, h = Math.min(innerHeight, r.bottom) - y;
    if (w > 0 && h > 0 && (!best || w * h > best.width * best.height)) best = { x, y, width: w, height: h };
  }
  if (best && best.width * best.height >= 0.4 * innerWidth * innerHeight) return { clip: best, kind: 'canvas' };
  return { clip: { x: 0, y: 0, width: innerWidth, height: innerHeight }, kind: 'viewport' };
};

// Pixel statistics of a PNG, computed in a helper page (no image library needed).
let helper;
async function stats(png) {
  return helper.evaluate(async (b64) => {
    const img = new Image();
    img.src = 'data:image/png;base64,' + b64;
    await img.decode();
    const W = 360, H = Math.max(1, Math.round((img.height / img.width) * 360));
    const c = new OffscreenCanvas(W, H);
    const g = c.getContext('2d');
    g.drawImage(img, 0, 0, W, H);
    const d = g.getImageData(0, 0, W, H).data;
    const buckets = new Map();
    let sum = 0, sum2 = 0;
    const n = W * H;
    for (let i = 0; i < d.length; i += 4) {
      const k = ((d[i] >> 3) << 10) | ((d[i + 1] >> 3) << 5) | (d[i + 2] >> 3);
      buckets.set(k, (buckets.get(k) || 0) + 1);
      const l = 0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2];
      sum += l; sum2 += l * l;
    }
    // detail: share of pixels whose luminance differs from the right/lower neighbour by < 3
    let flat = 0, cnt = 0;
    const L = (i) => 0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2];
    for (let y = 0; y < H - 1; y++) for (let x = 0; x < W - 1; x++) {
      const i = (y * W + x) * 4, l = L(i);
      if (Math.abs(l - L(i + 4)) < 3 && Math.abs(l - L(i + W * 4)) < 3) flat++;
      cnt++;
    }
    let top = 0, topK = 0;
    for (const [k, v] of buckets) if (v > top) { top = v; topK = k; }
    const mean = sum / n;
    const rgb = [(topK >> 10) << 3, ((topK >> 5) & 31) << 3, (topK & 31) << 3];
    return { flat: +(flat / cnt).toFixed(3), topShare: +(top / n).toFixed(3), lumStd: +Math.sqrt(Math.max(0, sum2 / n - mean * mean)).toFixed(1), lumMean: +mean.toFixed(1), topColor: `rgb(${rgb})` };
  }, png.toString('base64'));
}

async function look(page, dir, name) {
  const { clip, kind } = await page.evaluate(mainRegion);
  const png = await page.screenshot({ clip });
  fs.writeFileSync(path.join(dir, `${name}.png`), png);
  const s = await stats(png);
  const r = { region: kind, ...s };
  if (kind === 'canvas') {
    // the canvas alone, with every HTML overlay hidden (titles, hints, hotspots)
    await page.addStyleTag({ content: 'body *{visibility:hidden!important} canvas{visibility:visible!important} canvas[style*="pointer-events: none"]{visibility:hidden!important}' })
      .then((h) => h.evaluate((e) => e.setAttribute('data-rc', '1')));
    const png2 = await page.screenshot({ clip });
    await page.evaluate(() => document.querySelector('style[data-rc]')?.remove());
    fs.writeFileSync(path.join(dir, `${name}-canvas.png`), png2);
    r.canvasOnly = await stats(png2);
  }
  const c = r.canvasOnly || s;
  r.blank = c.flat >= BLANK_FLAT;
  return r;
}

async function rafIn(page, ms) {
  const a = await page.evaluate(() => window.__rc.calls);
  await sleep(ms);
  return (await page.evaluate(() => window.__rc.calls)) - a;
}

async function probe(page, log) {
  // scroll through the page
  const h = await page.evaluate(() => document.documentElement.scrollHeight);
  for (let y = 0; y <= h; y += 600) {
    await page.evaluate((y) => scrollTo(0, y), y);
    await sleep(120);
  }
  await page.evaluate(() => scrollTo(0, 0));
  // sweep sliders
  const n = await page.evaluate(() => {
    let k = 0;
    for (const r of document.querySelectorAll('input[type=range]')) {
      const min = +r.min || 0, max = r.max === '' ? 100 : +r.max, step = (max - min) / 24 || 1;
      for (let v = min; v <= max + 1e-9; v += step) {
        r.value = v;
        r.dispatchEvent(new Event('input', { bubbles: true }));
        r.dispatchEvent(new Event('change', { bubbles: true }));
      }
      k++;
    }
    return k;
  });
  const sliders = await page.$$('[role=slider]');
  for (const s of sliders) {
    try {
      await s.scrollIntoViewIfNeeded({ timeout: 2000 });
      await s.focus();
      await page.keyboard.press('Home');
      const steps = await s.evaluate((e) => Math.min(60, (+e.getAttribute('aria-valuemax') || 20) - (+e.getAttribute('aria-valuemin') || 0) + 1));
      for (let i = 0; i < steps; i++) await page.keyboard.press('ArrowRight');
    } catch (e) {
      log.notes.push(`slider: ${e.message.split('\n')[0]}`);
    }
  }
  log.probe = { ranges: n, ariaSliders: sliders.length };
  await page.evaluate(() => scrollTo(0, 0));
  // mouse across the page
  for (const [x, y] of [[200, 200], [720, 450], [1240, 700], [720, 200], [400, 700]]) {
    await page.mouse.move(x, y, { steps: 8 });
    await sleep(80);
  }
  await sleep(1500);
}

const targets = pages.length
  ? pages.map((rel) => ({ id: rel.split('/')[0], rel }))
  : fs.readdirSync(runDir)
    .filter((d) => /^[FD]\d-T\d$/.test(d) && fs.existsSync(path.join(runDir, d, 'index.html')))
    .filter((d) => !only || only.some((o) => d === o || d.startsWith(o + '-')))
    .sort()
    .map((id) => ({ id, rel: `${id}/index.html` }));

const browser = await chromium.launch({
  headless: true,
  args: ['--ignore-gpu-blocklist', '--enable-gpu', '--use-angle=metal', '--autoplay-policy=no-user-gesture-required'],
});
helper = await (await browser.newContext()).newPage();

// the first frames of a stack that point into the page itself: "index.html:619"
const frames = (stack, rel) => (stack || '').split('\n')
  .map((l) => l.match(/at (?:(\S+) \()?\S*?([^/\s]+\.html):(\d+):\d+/))
  .filter(Boolean).slice(0, 4).map((m) => ({ fn: m[1] || null, line: +m[3] }));

async function checkPage(id, rel, out) {
  const log = { id, page: rel, pageErrors: [], consoleErrors: [], notes: [] };
  const ctx = await browser.newContext({ viewport: VIEW, deviceScaleFactor: 1 });
  await ctx.addInitScript(INIT);
  const page = await ctx.newPage();
  let phase = 'load';
  page.on('pageerror', (e) => log.pageErrors.push({ phase, msg: `${e.name}: ${e.message}`.slice(0, 300), at: frames(e.stack, rel) }));
  page.on('console', (m) => {
    if (m.type() !== 'error') return;
    const loc = m.location();
    log.consoleErrors.push({ phase, msg: m.text().slice(0, 300), at: loc?.lineNumber ? [{ fn: null, line: loc.lineNumber + 1 }] : [] });
  });
  const t0 = Date.now();
  try {
    await page.goto(`${base}/${rel}`, { waitUntil: 'load', timeout: 60000 });
    await sleep(2000);
    log.rafTo2s = await page.evaluate(() => window.__rc.calls);
    log.rafEarly = await rafIn(page, 1000); // [2,3] s
    log.shot3 = await look(page, out, 'at3s');
    await sleep(4000);
    log.rafLate = await rafIn(page, 1000); // [7,8] s
    log.shot8 = await look(page, out, 'at8s');
    log.nanLoad = await page.evaluate(scanNaN);
    phase = 'probe';
    await probe(page, log);
    log.rafAfterProbe = await rafIn(page, 1000);
    log.nanProbe = await page.evaluate(scanNaN);
    log.shotProbe = await look(page, out, 'after-probe');
  } catch (e) {
    log.notes.push(`aborted: ${e.message.split('\n')[0]}`);
  }
  await ctx.close();
  log.seconds = Math.round((Date.now() - t0) / 1000);
  return log;
}

// a network failure (CDN fetch, net::ERR_*) is not the page's fault: try again, up to 3 times
const NET = /net::ERR_|Failed to fetch|NetworkError/;
for (const { id, rel } of targets) {
  const dir = path.dirname(path.join(runDir, rel));
  const out = path.join(dir, 'runtime');
  fs.mkdirSync(out, { recursive: true });
  let log, tries = 0;
  do {
    log = await checkPage(id, rel, out);
    tries++;
  } while (tries < 3 && [...log.consoleErrors, ...log.pageErrors].some((e) => NET.test(e.msg)));
  log.tries = tries;

  const f = [];
  if ([...log.consoleErrors, ...log.pageErrors].some((e) => NET.test(e.msg))) f.push('network');
  if (log.pageErrors.length) f.push(`pageerror(${log.pageErrors.map((e) => e.phase).join(',')})`);
  if (log.consoleErrors.length) f.push(`console(${log.consoleErrors.map((e) => e.phase).join(',')})`);
  if ((log.rafEarly > 20 || (log.pageErrors.length && log.rafTo2s > 0)) && log.rafLate === 0) f.push('loopStopped');
  if (log.shot3?.blank && log.shot8?.blank) f.push(`blank(${log.shot8.region})`);
  if (log.nanLoad?.length) f.push('NaN(load)');
  if (log.nanProbe?.length && !log.nanLoad?.length) f.push('NaN(probe)');
  log.flags = f;
  log.ok = f.length === 0;
  const errs = [...log.consoleErrors, ...log.pageErrors].filter((e) => !NET.test(e.msg));
  const fatal = log.notes.some((n) => n.startsWith('aborted')) || f.includes('loopStopped') || f.some((x) => x.startsWith('blank')) ||
    f.some((x) => x.startsWith('NaN')) || errs.some((e) => /SyntaxError/.test(e.msg)) || errs.length >= 3;
  log.severity = fatal ? 'fatal' : errs.length ? 'minor' : f.includes('network') ? 'network' : 'ok';
  fs.writeFileSync(path.join(dir, 'runtime.json'), JSON.stringify(log, null, 2));
  const s = log.shot8 || {};
  const row = `${id}  raf ${String(log.rafEarly).padStart(3)}→${String(log.rafLate).padStart(3)}→${String(log.rafAfterProbe).padStart(3)}  ` +
    `${(s.region || '').padEnd(8)} flat ${String((s.canvasOnly || s).flat).padEnd(5)} std ${String((s.canvasOnly || s).lumStd).padEnd(5)}  ${log.severity.padEnd(7)} ${f.join(' ')}`;
  console.log(row + (tries > 1 ? `  (${tries} tries)` : ''));
}

await browser.close();
server.close();
