// Headless Chrome (SwiftShader) frame renderer. Resumable: skips frames already on disk.
// node film/render.mjs --w 720 --h 1280 --from 0 --to 960 [--step 1] [--times 1.0,2.5] --out frames
import http from 'http'; import fs from 'fs'; import path from 'path'; import { createRequire } from 'module';
const require = createRequire(import.meta.url); const { chromium } = require('playwright');
const A = {}; for (let i = 2; i < process.argv.length; i += 2) A[process.argv[i].replace(/^--/, '')] = process.argv[i + 1];
const W = +(A.w || 540), H = +(A.h || 960), S = +(A.s || 0), FROM = +(A.from || 0), TO = +(A.to || 960), STEP = +(A.step || 1), OUT = A.out || 'frames', QL = +(A.q || 0.95);
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.ttf': 'font/ttf', '.glb': 'model/gltf-binary', '.webp': 'image/webp' };
const srv = http.createServer((q, r) => { const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream', 'Cache-Control': 'no-store' }); fs.createReadStream(p).pipe(r); });
await new Promise(r => srv.listen(0, '127.0.0.1', r)); const port = srv.address().port;
fs.mkdirSync(path.join(ROOT, OUT), { recursive: true });
const browser = await chromium.launch({ executablePath: process.env.CHROME || (fs.existsSync('/usr/bin/google-chrome') ? '/usr/bin/google-chrome' : undefined), headless: true, args: ['--use-angle=swiftshader', '--use-gl=angle', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-gpu-vsync', '--disable-frame-rate-limit', '--no-sandbox', '--disable-background-timer-throttling', '--disable-renderer-backgrounding', '--force-color-profile=srgb', '--disable-background-networking', '--disable-component-update', '--disable-sync', '--no-first-run', '--disable-default-apps', '--disable-extensions'] });
const page = await browser.newPage({ viewport: { width: Math.min(W, 1200), height: Math.min(H, 1200) } });
page.on('console', m => { const t = m.text(); if (m.type() === 'error' || m.type() === 'warning' || t.startsWith('[')) console.log('  page:', t.slice(0, 1500)); });
page.on('pageerror', e => console.log('  PAGEERROR:', String(e.stack || e).slice(0, 2000)));
await page.goto(`http://127.0.0.1:${port}/film/${A.clip ? 'clip' : 'index'}.html?clip=${A.clip || ''}&w=${W}&h=${H}&s=${S}&v=${Date.now()}`); await page.waitForFunction('window.READY===true', null, { timeout: 120000 });
let jobs = [];
if (A.times) jobs = A.times.split(',').map(Number).map(t => ({ f: Math.round(t * 30), t, name: `s_${t.toFixed(2).padStart(5, '0')}.jpg` }));
else for (let f = FROM; f < TO; f += STEP) jobs.push({ f, name: `f_${String(f).padStart(5, '0')}.jpg` });
const T0 = Date.now(); let n = 0, sum = 0; const log = [];
for (const j of jobs) {
  const fp = path.join(ROOT, OUT, j.name); if (!A.times && !A.force && fs.existsSync(fp) && fs.statSync(fp).size > 1000) continue;
  const w0 = Date.now(); const r = await page.evaluate(async ([f, t, q]) => { const r = await window.renderFrame(f, t === null ? undefined : t); r.url = window.grab(q); return r; }, [j.f, j.t === undefined ? null : j.t, QL]);
  fs.writeFileSync(fp + '.tmp', Buffer.from(r.url.split(',')[1], 'base64')); fs.renameSync(fp + '.tmp', fp);
  r.ms = Date.now() - w0; n++; sum += r.ms; const bad = r.checks.filter(c => c.bad);
  if (A.times || n % 10 === 1 || bad.length || A.v) console.log(`${j.name} ${r.ms.toFixed(0)}ms (scene ${r.scene.toFixed(0)} post ${r.post.toFixed(0)}) [${r.act}] avg ${(sum / n).toFixed(0)}ms wall ${((Date.now() - T0) / 1000).toFixed(0)}s` + (A.checks ? ' ' + JSON.stringify(r.checks) : bad.length ? ' UNSAFE ' + JSON.stringify(bad) : ''));
}
console.log(`DONE ${n} frames, avg ${(sum / Math.max(1, n)).toFixed(0)} ms, wall ${((Date.now() - T0) / 1000).toFixed(0)} s`);
await browser.close(); srv.close();
