// Обложка журнала из иллюстрации новости (13.12.2026, Ник: «картинка справа сразу идёт в миниатюру»).
// node drafts/redesign/news_cover.mjs <адрес-сервера> <путь-страницы> <файл.jpg>
// Страница уже собрана в новом дизайне (skin.py) и раздаётся локально; берём .nw-art, кладём на светлый фон 1200×630.
import {spawn} from 'child_process';
import fs from 'fs';
const [base, path, out] = process.argv.slice(2);
const PORT = 9391;
const ch = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${PORT}`,
  '--user-data-dir=' + (process.env.TMPDIR || '/tmp') + '/news-cover-prof', '--no-first-run', 'about:blank'], {stdio: 'ignore'});
const kill = () => { try { ch.kill('SIGKILL') } catch (e) {} };
process.on('exit', kill); process.on('uncaughtException', e => { console.error(e); kill(); process.exit(1) });
const sl = ms => new Promise(r => setTimeout(r, ms));
for (let k = 0; k < 40; k++) { try { await fetch(`http://127.0.0.1:${PORT}/json/version`); break } catch (e) { await sl(300) } }
const t = await (await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, {method: 'PUT'})).json();
const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const P = {};
ws.onmessage = e => { const m = JSON.parse(e.data); if (P[m.id]) { P[m.id](m); delete P[m.id] } };
const s = (method, params = {}) => new Promise(r => { const i = ++id; P[i] = r; ws.send(JSON.stringify({id: i, method, params})) });
await s('Emulation.setDeviceMetricsOverride', {width: 600, height: 315, deviceScaleFactor: 2, mobile: false});
await s('Page.navigate', {url: base + path}); await sl(2200);
const js = `(() => {
  const a = document.querySelector('.nw-art'); if (!a) return 'нет .nw-art';
  const art = a.firstElementChild.cloneNode(true);
  const f = document.createElement('div');
  f.style.cssText = 'position:fixed;inset:0;z-index:2147483647;display:grid;place-items:center;' +
    'background:radial-gradient(120% 90% at 80% 10%,#e8f3e5 0%,#f4f6f5 45%,#eef1f3 100%)';
  const w = document.createElement('div'); w.className = 'nw'; w.style.cssText = 'width:430px';
  art.style.margin = '0 auto'; art.style.maxWidth = '430px';
  w.appendChild(art); f.appendChild(w); document.body.appendChild(f);
  document.querySelectorAll('.cookie,.rl-cookie,[class*=cookie]').forEach(e => { if (e !== f) e.style.display = 'none' });
  return 'ok';
})()`;
const r0 = await s('Runtime.evaluate', {expression: js, returnByValue: true});
if (r0.result.result.value !== 'ok') { console.error(r0.result.result.value); process.exit(1) }
await sl(500);
const r = await s('Page.captureScreenshot', {format: 'jpeg', quality: 88, clip: {x: 0, y: 0, width: 600, height: 315, scale: 1}});
fs.writeFileSync(out, Buffer.from(r.result.data, 'base64'));
console.log('обложка', out); kill(); process.exit(0);
