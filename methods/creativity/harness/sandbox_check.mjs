// Open one page the way the showcase site (~/Projects/ai-web-design-showcase) runs it:
// inside <iframe sandbox="allow-scripts allow-pointer-lock allow-forms"> (the detail page's set;
// no same-origin), and also plainly for comparison.
// Errors that appear only in the sandbox are what an exhibit has to be adapted for
// (localStorage / sessionStorage / cookies / alert / top navigation ...).
const SANDBOX = 'allow-scripts allow-pointer-lock allow-forms';
//
//   node harness/sandbox_check.mjs <page.html> [--out dir] [--wait ms]
//
// Prints JSON { sandbox: {errors, shot}, plain: {errors, shot}, onlyInSandbox: [...] }.
// Screenshots (1440x900) go to --out (default: a folder next to the page, sandbox-check/).
import { chromium } from 'playwright';
import { createServer } from 'node:http';
import { readFileSync, mkdirSync, existsSync } from 'node:fs';
import { dirname, resolve, join, extname } from 'node:path';

const args = process.argv.slice(2);
const flag = (n, d) => { const i = args.indexOf(n); return i === -1 ? d : args[i + 1]; };
const page = args[0] && resolve(args[0]);
if (!page || !existsSync(page)) { console.error('usage: node harness/sandbox_check.mjs <page.html> [--out dir] [--wait ms]'); process.exit(1); }
const out = resolve(flag('--out', join(dirname(page), 'sandbox-check')));
const wait = Number(flag('--wait', 8000));
mkdirSync(out, { recursive: true });

const html = readFileSync(page);
const wrapper = (sandbox) => `<!doctype html><html><body style="margin:0;background:#000">
<iframe ${sandbox ? `sandbox="${SANDBOX}"` : ''} src="/work.html" style="border:0;width:1440px;height:900px;display:block"></iframe></body></html>`;
const types = { '.html': 'text/html; charset=utf-8' };
const server = createServer((req, res) => {
  const p = req.url.split('?')[0];
  if (p === '/work.html') { res.writeHead(200, { 'content-type': types['.html'] }); return res.end(html); }
  if (p === '/sandbox') { res.writeHead(200, { 'content-type': types['.html'] }); return res.end(wrapper(true)); }
  if (p === '/plain') { res.writeHead(200, { 'content-type': types['.html'] }); return res.end(wrapper(false)); }
  res.writeHead(404, { 'content-type': types[extname(p)] || 'text/plain' }); res.end();
});
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${server.address().port}`;

const browser = await chromium.launch({
  headless: true,
  args: ['--ignore-gpu-blocklist', '--enable-gpu', '--use-angle=metal', '--autoplay-policy=no-user-gesture-required'],
});

async function run(mode) {
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const p = await ctx.newPage();
  const errors = [];
  p.on('pageerror', (e) => errors.push(`pageerror: ${e.message}`));
  p.on('console', (m) => { if (m.type() === 'error') errors.push(`console: ${m.text()}`); });
  p.on('dialog', (d) => { errors.push(`dialog(${d.type()}): ${d.message()}`); d.dismiss().catch(() => {}); });
  await p.goto(`${base}/${mode}`, { waitUntil: 'load', timeout: 30000 }).catch((e) => errors.push(`goto: ${e.message}`));
  await p.waitForTimeout(wait / 2);
  await p.mouse.move(720, 450); await p.mouse.move(900, 300, { steps: 8 });
  await p.mouse.wheel(0, 600);
  await p.waitForTimeout(wait / 2);
  const shot = join(out, `${mode}.png`);
  await p.screenshot({ path: shot });
  await ctx.close();
  return { errors: [...new Set(errors)], shot };
}

const sandbox = await run('sandbox');
const plain = await run('plain');
await browser.close();
server.close();
const norm = (e) => e.replace(/:\d+:\d+/g, '');
const plainSet = new Set(plain.errors.map(norm));
console.log(JSON.stringify({ page, sandbox, plain, onlyInSandbox: sandbox.errors.filter((e) => !plainSet.has(norm(e))) }, null, 2));
