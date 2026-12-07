// Helper for writing extra-steps.json: load a generated page at 1440x900,
// scroll the n-th match of a CSS selector to the viewport centre and print
// window.scrollY plus the element's viewport rect.
// Usage: node harness/locate.mjs runs/<run>/<ID>/index.html "<selector>" [index] [waitMs]
import { chromium } from 'playwright';
import path from 'node:path';

const [file, sel, idx = '0', wait = '2500'] = process.argv.slice(2);
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
await page.goto('file://' + path.resolve(file));
await page.waitForTimeout(Number(wait));
const out = await page.evaluate(([sel, i]) => {
  const all = document.querySelectorAll(sel);
  const el = all[i];
  if (!el) return { count: all.length };
  document.documentElement.style.scrollBehavior = 'auto';
  el.scrollIntoView({ block: 'center', behavior: 'instant' });
  const r = el.getBoundingClientRect();
  return { count: all.length, scrollY: Math.round(scrollY), x: Math.round(r.x + r.width / 2), y: Math.round(r.y + r.height / 2), w: Math.round(r.width), h: Math.round(r.height) };
}, [sel, Number(idx)]);
console.log(JSON.stringify(out));
await browser.close();
