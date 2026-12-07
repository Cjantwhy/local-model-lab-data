// Open the built results site at desktop and phone widths and report problems.
// Usage: node harness/check_site.mjs --run gpt-r1
// Writes screenshots to site/out/<run>-check/ and prints page errors and page widths.
// Exit code 1 if the page throws, logs a console error, or scrolls sideways.
import { chromium } from 'playwright';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const argv = process.argv.slice(2);
const run = argv[argv.indexOf('--run') + 1];
if (!argv.includes('--run') || !run) { console.error('usage: node harness/check_site.mjs --run <name>'); process.exit(1); }
const dir = path.join(ROOT, 'site', 'out', run);
const outDir = path.join(ROOT, 'site', 'out', `${run}-check`);
fs.mkdirSync(outDir, { recursive: true });
const types = { html: 'text/html; charset=utf-8', js: 'text/javascript', jpg: 'image/jpeg', png: 'image/png' };
const srv = http.createServer((q, r) => {
  let u = decodeURIComponent(new URL(q.url, 'http://x').pathname); if (u === '/') u = '/index.html';
  const p = path.join(dir, u);
  if (!p.startsWith(dir) || !fs.existsSync(p)) { r.writeHead(404).end(); return; }
  r.writeHead(200, { 'Content-Type': types[p.split('.').pop()] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r);
});
await new Promise((r) => srv.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${srv.address().port}/`;
const data = JSON.parse(fs.readFileSync(path.join(dir, 'data.js'), 'utf8').replace(/^window\.DATA=/, '').replace(/;\s*$/, ''));
const best = data.works.reduce((a, b) => (b.total > a.total ? b : a)).id.toLowerCase();
const failed = data.works.find((w) => w.total === 0)?.id.toLowerCase();

const browser = await chromium.launch({ args: ['--ignore-gpu-blocklist', '--enable-gpu', '--use-angle=metal'] });
let bad = 0;
const views = [['home', ''], ['method', '#method'], ['best', '#' + best], ...(failed ? [['failed', '#' + failed]] : [])];
for (const [w, h, tag] of [[1440, 900, 'desk'], [400, 860, 'phone']]) {
  for (const [name, hash] of views) {
    const page = await browser.newPage({ viewport: { width: w, height: h } });
    const errs = [];
    page.on('pageerror', (e) => errs.push(e.message));
    page.on('console', (m) => m.type() === 'error' && errs.push(m.text()));
    await page.goto(base + hash);
    await page.waitForTimeout(1200);
    const sw = await page.evaluate(() => document.documentElement.scrollWidth);
    await page.screenshot({ path: path.join(outDir, `${name}-${tag}.png`), fullPage: tag === 'desk' && name !== 'best' });
    const okw = sw <= w;
    if (errs.length || !okw) bad++;
    console.log(`${name}-${tag}: width ${sw}${okw ? '' : ' (SCROLLS SIDEWAYS)'}${errs.length ? ' errors: ' + errs.join(' | ') : ''}`);
    await page.close();
  }
}
// live tab of the best work
const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
await page.goto(base + '#' + best);
await page.waitForTimeout(800);
const tab = page.locator('text=运行原页面');
if (await tab.count()) { await tab.click(); await page.waitForTimeout(5000); await page.screenshot({ path: path.join(outDir, 'best-live.png') }); console.log('best-live: ok'); }
await browser.close();
srv.close();
console.log(`screenshots in ${outDir}`);
process.exit(bad ? 1 : 0);
