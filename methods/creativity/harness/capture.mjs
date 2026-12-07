// Render each generated page in headless Chromium and capture screenshots,
// a video, console errors and frame rate, following the plan in rubric.md.
//
// Output per task: runs/<run>/<ID>/shots/*.png, video.webm, capture.json
//
// Usage:
//   node harness/capture.mjs --run r1                  # all tasks with an index.html
//   node harness/capture.mjs --run r1 --only F3 D1-T2   # some themes / tasks
//   node harness/capture.mjs --run r1 --headed          # watch it (real GPU)
//
// Model-specific interactions (e.g. a T3 page that invented its own controls)
// can be added after reading the source: put runs/<run>/<ID>/extra-steps.json,
// a list of actions run after the standard plan:
//   {"do":"click","x":700,"y":500}  {"do":"key","key":"KeyW"}  {"do":"wait","ms":1000}
//   {"do":"drag","from":[700,450],"to":[900,450]}  {"do":"wheel","x":720,"y":450,"dy":-400}
//   {"do":"hover","x":700,"y":500}  {"do":"clickText","text":"Night"}  {"do":"scroll","y":1200}
//   {"do":"shot","name":"lamp-off"}  {"do":"fullPage","name":"after"}
//   {"do":"down","x":700,"y":500} ... {"do":"up"}   (press and hold)
//   {"do":"clearSelection"}   (drop text selected by earlier drags, before a shot)
import { chromium } from 'playwright';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const VIEW = { width: 1440, height: 900 };
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// ---------- args ----------
const argv = process.argv.slice(2);
const arg = (name) => {
  const i = argv.indexOf(name);
  return i >= 0 ? argv[i + 1] : undefined;
};
const run = arg('--run');
if (!run) {
  console.error('usage: node harness/capture.mjs --run <name> [--only F1 D2-T3] [--headed] [--force]');
  process.exit(1);
}
const onlyIdx = argv.indexOf('--only');
const only = onlyIdx >= 0 ? argv.slice(onlyIdx + 1).filter((a) => !a.startsWith('--')) : null;
const headed = argv.includes('--headed');
const force = argv.includes('--force');
const runDir = path.join(ROOT, 'runs', run);

// ---------- static server for the run directory ----------
const server = http.createServer((req, res) => {
  const p = path.join(runDir, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (!p.startsWith(runDir) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) {
    res.writeHead(404).end();
    return;
  }
  res.writeHead(200, { 'Content-Type': p.endsWith('.html') ? 'text/html; charset=utf-8' : 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
});
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${server.address().port}`;

// ---------- helpers bound to one page ----------
function tools(page, dir, log) {
  const shotsDir = path.join(dir, 'shots');
  fs.mkdirSync(shotsDir, { recursive: true });
  let n = 0;
  const t = {
    async shot(name) {
      const file = `${String(++n).padStart(2, '0')}-${name}.png`;
      await page.screenshot({ path: path.join(shotsDir, file) }).catch((e) => log.notes.push(`shot ${name} failed: ${e.message}`));
    },
    async fullPage(name) {
      const file = `${String(++n).padStart(2, '0')}-${name}-full.png`;
      await page.screenshot({ path: path.join(shotsDir, file), fullPage: true }).catch((e) => log.notes.push(`fullPage ${name} failed: ${e.message}`));
    },
    async fps(label, ms = 3000) {
      const v = await page
        .evaluate(
          (ms) =>
            new Promise((res) => {
              let frames = 0;
              const t0 = performance.now();
              const tick = () => {
                frames++;
                if (performance.now() - t0 < ms) requestAnimationFrame(tick);
                else res(Math.round((frames * 1000) / (performance.now() - t0)));
              };
              requestAnimationFrame(tick);
            }),
          ms,
        )
        .catch(() => null);
      log.fps[label] = v;
    },
    async drag([x1, y1], [x2, y2], steps = 20) {
      await page.mouse.move(x1, y1);
      await page.mouse.down();
      await page.mouse.move(x2, y2, { steps });
      await page.mouse.up();
    },
    async wheel(x, y, dy) {
      await page.mouse.move(x, y);
      for (let i = 0; i < 5; i++) {
        await page.mouse.wheel(0, dy / 5);
        await sleep(60);
      }
    },
    // Click the first visible control whose text / aria-label / title / value matches.
    async clickText(re) {
      const hit = await page.evaluate((src) => {
        const re = new RegExp(src, 'i');
        const sel = 'button, [role=button], [role=switch], input[type=checkbox], input[type=radio], input[type=button], label, a, [onclick]';
        for (const el of document.querySelectorAll(sel)) {
          const txt = [el.innerText, el.getAttribute('aria-label'), el.title, el.value, el.id, el.className?.toString()].join(' ');
          const r = el.getBoundingClientRect();
          if (re.test(txt) && r.width > 0 && r.height > 0) {
            el.scrollIntoView({ block: 'center' });
            const r2 = el.getBoundingClientRect();
            return { x: r2.x + r2.width / 2, y: r2.y + r2.height / 2, text: txt.trim().slice(0, 60) };
          }
        }
        return null;
      }, re.source);
      if (hit) {
        await page.mouse.click(hit.x, hit.y);
        log.notes.push(`clicked "${hit.text}" for /${re.source}/`);
      } else log.notes.push(`no control found for /${re.source}/`);
      return !!hit;
    },
    async scrollWalk(prefix, step = 800, max = 20) {
      const h = await page.evaluate(() => document.documentElement.scrollHeight);
      let i = 0;
      for (let y = 0; y < h && i < max; y += step, i++) {
        await page.evaluate((y) => window.scrollTo(0, y), y);
        await sleep(1300);
        await t.shot(`${prefix}-y${y}`);
      }
      log.notes.push(`page height ${h}px, ${i} scroll shots`);
      await page.evaluate(() => window.scrollTo(0, 0));
      await sleep(800);
    },
    async glInfo() {
      log.gl = await page.evaluate(() => {
        const c = document.createElement('canvas');
        const gl = c.getContext('webgl2') || c.getContext('webgl');
        if (!gl) return null;
        const ext = gl.getExtension('WEBGL_debug_renderer_info');
        return ext ? gl.getParameter(ext.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER);
      });
    },
    async extras() {
      const f = path.join(dir, 'extra-steps.json');
      if (!fs.existsSync(f)) return;
      for (const s of JSON.parse(fs.readFileSync(f, 'utf8'))) {
        if (s.do === 'click') await page.mouse.click(s.x, s.y);
        else if (s.do === 'hover') await page.mouse.move(s.x, s.y, { steps: 10 });
        else if (s.do === 'key') await page.keyboard.press(s.key);
        else if (s.do === 'wait') await sleep(s.ms);
        else if (s.do === 'down') { await page.mouse.move(s.x, s.y); await page.mouse.down(); }
        else if (s.do === 'up') await page.mouse.up();
        else if (s.do === 'drag') await t.drag(s.from, s.to);
        else if (s.do === 'wheel') await t.wheel(s.x, s.y, s.dy);
        else if (s.do === 'clickText') await t.clickText(new RegExp(s.text, 'i'));
        else if (s.do === 'scroll') await page.evaluate((y) => window.scrollTo(0, y), s.y);
        else if (s.do === 'clearSelection') await page.evaluate(() => window.getSelection()?.removeAllRanges());
        else if (s.do === 'shot') await t.shot(`extra-${s.name}`);
        else if (s.do === 'fullPage') await t.fullPage(`extra-${s.name}`);
      }
    },
  };
  return t;
}

// ---------- capture plans (see rubric.md) ----------
const C = { x: VIEW.width / 2, y: VIEW.height / 2 };

const plans = {
  // F1 rainy-day bookshop
  async F1(page, t) {
    await sleep(3000);
    await t.shot('hero');
    await t.scrollWalk('scroll');
    await t.fullPage('page');
    if (await t.clickText(/rain|clear|sun|weather|toggle|open today|switch/)) {
      await sleep(2000);
      await page.evaluate(() => window.scrollTo(0, 0));
      await sleep(1000);
      await t.shot('toggled-hero');
      await t.fullPage('toggled');
    }
  },

  // F2 24 hours in a city
  async F2(page, t, log) {
    await sleep(3000);
    await t.shot('hero');
    await t.scrollWalk('scroll', 600, 30);
    await t.fullPage('page');
    // hover a data point: scroll to the middle and pick a small svg mark in view
    const h = await page.evaluate(() => document.documentElement.scrollHeight);
    await page.evaluate((y) => window.scrollTo(0, y), Math.round(h * 0.4));
    await sleep(1500);
    const pt = await page.evaluate(() => {
      const marks = [...document.querySelectorAll('svg circle, svg rect')].filter((el) => {
        const r = el.getBoundingClientRect();
        return r.width > 1 && r.width < 40 && r.height > 1 && r.top > 0 && r.bottom < innerHeight;
      });
      if (!marks.length) return null;
      const r = marks[Math.floor(marks.length / 2)].getBoundingClientRect();
      return { x: r.x + r.width / 2, y: r.y + r.height / 2, n: marks.length };
    });
    if (pt) {
      await page.mouse.move(pt.x, pt.y, { steps: 10 });
      await sleep(800);
      await t.shot('hover');
      log.notes.push(`hovered one of ${pt.n} svg marks`);
    } else log.notes.push('no svg data marks found to hover');
  },

  // F3 a page that ages. Real time, with Playwright's clock installed so we can
  // fast-forward at the end. Timestamps are seconds since load.
  async F3(page, t) {
    const at = async (sec, t0) => {
      const wait = t0 + sec * 1000 - Date.now();
      if (wait > 0) await sleep(wait);
    };
    const t0 = Date.now();
    await t.shot('t000');
    await t.fullPage('t000');
    for (const s of [45, 90, 135, 180, 240, 300]) {
      await at(s, t0);
      await t.shot(`t${String(s).padStart(3, '0')}`);
      if (s === 180 || s === 300) await t.fullPage(`t${s}`);
    }
    // mouse sweep: zig-zag across the viewport
    for (let row = 0; row < 5; row++) {
      const y = 120 + row * 160;
      await page.mouse.move(row % 2 ? 1340 : 100, y, { steps: 25 });
    }
    await t.shot('wipe-now');
    await sleep(5000);
    await t.shot('wipe-plus5s');
    // anything still running past the 5-minute limit shows up here
    await page.clock.fastForward('05:00');
    await sleep(2000);
    await t.shot('t600-fastforward');
    await t.fullPage('t600');
  },

  // D1 moonlit lake
  async D1(page, t) {
    await sleep(4000);
    await t.glInfo();
    await t.shot('initial');
    await t.fps('initial');
    await t.drag([C.x, C.y], [C.x + 300, C.y]);
    await sleep(800);
    await t.shot('orbit-right');
    await t.drag([C.x, C.y], [C.x - 150, C.y - 150]);
    await sleep(800);
    await t.shot('orbit-up');
    await t.drag([C.x - 150, C.y - 150], [C.x, C.y]);
    await t.drag([C.x + 300, C.y], [C.x, C.y]);
    await sleep(800);
    await page.mouse.click(C.x, 780);
    await sleep(500);
    await t.shot('click-lake');
    await sleep(1500);
    await t.shot('click-lake-2s');
    await page.keyboard.press('Space');
    await sleep(1000);
    await t.shot('space');
  },

  // D2 miniature studio. OrbitControls turns 2π·dx/height, so 225 px ≈ 90°.
  async D2(page, t) {
    await sleep(4000);
    await t.glInfo();
    await t.shot('initial');
    await t.fps('initial');
    await t.drag([C.x, C.y], [C.x + 225, C.y]);
    await sleep(800);
    await t.shot('rot90');
    await t.drag([C.x, C.y], [C.x + 225, C.y]);
    await sleep(800);
    await t.shot('rot180');
    await t.drag([C.x + 450, C.y], [C.x, C.y], 30);
    await sleep(800);
    await t.wheel(C.x, C.y, -1500);
    await sleep(1000);
    await t.shot('zoom-in');
    await t.wheel(C.x, C.y, 1500);
    await sleep(800);
  },

  // D3 click-to-grow trees
  async D3(page, t, log) {
    await sleep(4000);
    await t.glInfo();
    await t.shot('initial');
    await t.fps('empty');
    const ring = [
      [0, 0], [-120, 40], [130, 30], [-60, -40], [80, -50], [-200, 10], [200, -10], [30, 90],
    ].map(([dx, dy]) => [C.x + dx, C.y + 50 + dy]);
    await page.mouse.click(...ring[0]);
    await sleep(1500);
    await t.shot('tree1-growing');
    for (const p of ring.slice(1)) {
      await sleep(1000);
      await page.mouse.click(...p);
    }
    await sleep(6000);
    await t.shot('trees8');
    await t.fps('trees8');
    for (const [name, re] of [
      ['spring', /spring/], ['summer', /summer/], ['autumn', /autumn|fall/], ['winter', /winter/],
    ]) {
      if (await t.clickText(re)) {
        await sleep(2500);
        await t.shot(`season-${name}`);
        if (name === 'autumn') {
          await sleep(4000);
          await t.shot('season-autumn-later');
        }
      }
    }
    await t.clickText(/summer/);
    await sleep(2500);
    // 24 more clicks on a grid around the centre -> 32 trees, the first ones should wither
    let k = 0;
    for (let gy = -2; gy <= 1 && k < 24; gy++)
      for (let gx = -3; gx <= 2 && k < 24; gx++, k++) {
        await page.mouse.click(C.x + gx * 70 + 35, C.y + 50 + gy * 45 + 20);
        await sleep(400);
      }
    await sleep(6000);
    await t.shot('trees32');
    await t.fps('trees32');
    log.notes.push('clicked 32 positions in total (some may miss the ground)');
  },
};

// ---------- main loop ----------
const ids = fs
  .readdirSync(runDir)
  .filter((d) => /^[FD]\d-T\d$/.test(d) && fs.existsSync(path.join(runDir, d, 'index.html')))
  .filter((d) => !only || only.some((o) => d === o || d.startsWith(o + '-')))
  .sort();

const browser = await chromium.launch({
  headless: !headed,
  args: ['--ignore-gpu-blocklist', '--enable-gpu', '--use-angle=metal', '--autoplay-policy=no-user-gesture-required'],
});

for (const id of ids) {
  const dir = path.join(runDir, id);
  if (!force && fs.existsSync(path.join(dir, 'capture.json'))) {
    console.log(`${id}: captured already (use --force to redo)`);
    continue;
  }
  fs.rmSync(path.join(dir, 'shots'), { recursive: true, force: true });
  const log = { id, started: new Date().toISOString(), consoleErrors: [], consoleWarnings: [], pageErrors: [], failedRequests: [], fps: {}, gl: null, notes: [] };
  const ctx = await browser.newContext({
    viewport: VIEW,
    deviceScaleFactor: 1,
    recordVideo: { dir: path.join(dir, '.video'), size: { width: 720, height: 450 } },
  });
  const page = await ctx.newPage();
  page.on('console', (m) => {
    if (m.type() === 'error') log.consoleErrors.push(m.text().slice(0, 500));
    if (m.type() === 'warning') log.consoleWarnings.push(m.text().slice(0, 300));
  });
  page.on('pageerror', (e) => log.pageErrors.push(String(e.message).slice(0, 500)));
  page.on('requestfailed', (r) => log.failedRequests.push(`${r.url()} ${r.failure()?.errorText}`));

  const theme = id.slice(0, 2);
  process.stdout.write(`${id}: capturing ... `);
  const t0 = Date.now();
  try {
    if (theme === 'F3') await page.clock.install();
    await page.goto(`${base}/${id}/index.html`, { waitUntil: 'load', timeout: 60000 });
    const t = tools(page, dir, log);
    await plans[theme](page, t, log);
    await t.extras();
    log.blank = await page.evaluate(() => document.body?.innerText.trim().length === 0 && !document.querySelector('canvas, svg'));
  } catch (e) {
    log.notes.push(`capture aborted: ${e.message}`);
  }
  const video = page.video();
  await ctx.close();
  if (video) {
    fs.renameSync(await video.path(), path.join(dir, 'video.webm'));
    fs.rmSync(path.join(dir, '.video'), { recursive: true, force: true });
  }
  log.seconds = Math.round((Date.now() - t0) / 1000);
  fs.writeFileSync(path.join(dir, 'capture.json'), JSON.stringify(log, null, 2));
  console.log(`${log.seconds}s, ${log.pageErrors.length + log.consoleErrors.length} errors${log.gl ? `, GL: ${log.gl}` : ''}`);
}

await browser.close();
server.close();
