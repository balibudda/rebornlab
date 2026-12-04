// Картинки статей 2027 (05.12.2026): PORT=9381 node drafts/j27-pics.mjs drafts/j27/<slug>.json → src/assets/journal/<file>
// Типы: cover (1200×630), bars, compare, flow, cards, table, shot (снимок сайта в рамке). Только реальные данные! Chrome закрывается по таймеру.
import { spawn } from 'node:child_process'; import fs from 'node:fs'; import path from 'node:path'
const spec = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const PORT = +(process.env.PORT || 9381)
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..'), F = 'file://' + ROOT + '/src/assets/fonts/'
const esc = (s) => String(s ?? '')
const CSS = `@font-face{font-family:Onest;font-weight:100 900;src:url(${F}onest-cyrillic.woff2);unicode-range:U+0400-045F,U+2116}@font-face{font-family:Onest;font-weight:100 900;src:url(${F}onest-latin.woff2);unicode-range:U+0000-00FF,U+2000-206F,U+2190-2193,U+2212}
@font-face{font-family:Corm;font-style:italic;font-weight:300 700;src:url(${F}cormorant-italic-cyrillic.woff2);unicode-range:U+0400-045F}@font-face{font-family:Corm;font-style:italic;font-weight:300 700;src:url(${F}cormorant-italic-latin.woff2);unicode-range:U+0000-00FF}
*{box-sizing:border-box;margin:0}body{background:#000}.c{width:1200px;position:relative;overflow:hidden;color:#edebe6;font-family:Onest,-apple-system,Arial,sans-serif;padding:46px 52px 40px;background:radial-gradient(760px 480px at 108% -12%,rgba(198,242,78,.15),transparent 60%),radial-gradient(700px 500px at -10% 120%,rgba(59,91,219,.16),transparent 60%),#0f1012}
.c::before{content:'';position:absolute;inset:0;background-image:linear-gradient(rgba(237,235,230,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(237,235,230,.035) 1px,transparent 1px);background-size:40px 40px;pointer-events:none}
.top{display:flex;justify-content:space-between;font:600 15px/1 ui-monospace,Menlo,monospace;letter-spacing:.08em;text-transform:uppercase;color:#8d8b85;position:relative}.top b{color:#edebe6}.top b i{color:#c6f24e;font-style:normal}
h1{position:relative;font-size:46px;line-height:1.08;font-weight:780;letter-spacing:-.015em;margin:16px 0 26px;max-width:1040px}h1 em{font-family:Corm,serif;font-style:italic;font-weight:600;color:#c6f24e;font-size:1.1em}
.cover h1{font-size:60px;margin-top:22px}.note{position:relative;margin-top:22px;font-size:17px;color:#8d8b85}
.g{position:relative;display:grid;gap:14px}.card{background:#16181b;border:1px solid rgba(237,235,230,.1);border-radius:16px;padding:20px 22px}
.n{font-size:48px;font-weight:800;line-height:1;color:#c6f24e;letter-spacing:-.02em}.t{font-size:18px;color:#c9c7c0;margin-top:10px;line-height:1.35}
.bar{display:grid;grid-template-columns:240px 1fr 120px;gap:16px;align-items:center;margin:10px 0;font-size:19px;position:relative}.bar .tr{height:22px;border-radius:8px;background:rgba(237,235,230,.08);overflow:hidden}.bar .tr i{display:block;height:100%;border-radius:8px;background:#77756f}.bar.hl .tr i{background:#c6f24e}.bar b{text-align:right;font-variant-numeric:tabular-nums}.bar.hl span{color:#c6f24e;font-weight:650}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:18px;position:relative}.cmp .card h3{font-size:22px;margin-bottom:14px}.cmp .bad h3{color:#e8735a}.cmp .good h3{color:#c6f24e}.cmp li{list-style:none;padding:9px 0;border-top:1px solid rgba(237,235,230,.08);font-size:18px;line-height:1.35}.cmp ul{padding:0}
.flow{display:grid;gap:12px;position:relative}.st{display:grid;grid-template-columns:54px 1fr;gap:16px;align-items:start}.st .no{width:54px;height:54px;border-radius:14px;background:#c6f24e;color:#0f1012;font-weight:800;font-size:24px;display:grid;place-items:center}.st b{display:block;font-size:22px}.st span{display:block;color:#a9a7a0;font-size:17px;margin-top:4px;line-height:1.35}
table{position:relative;width:100%;border-collapse:collapse;font-size:18px}th{text-align:left;color:#8d8b85;font-weight:600;font-size:14px;letter-spacing:.06em;text-transform:uppercase;padding:10px 12px;border-bottom:1px solid rgba(237,235,230,.15)}td{padding:12px;border-bottom:1px solid rgba(237,235,230,.08)}td:first-child{font-weight:650}td.ok{color:#c6f24e}td.no{color:#e8735a}
.term{position:relative;background:#070809;border:1px solid rgba(237,235,230,.1);border-radius:14px;padding:16px 20px;font:18px/1.6 ui-monospace,Menlo,monospace;color:#c6f24e;white-space:pre-wrap;margin-bottom:20px}.term s{color:#77756f;text-decoration:none}
.shot{position:relative;border-radius:16px;overflow:hidden;border:1px solid rgba(237,235,230,.14);background:#16181b}.shot .bb{display:flex;gap:7px;align-items:center;padding:10px 14px;border-bottom:1px solid rgba(237,235,230,.1)}.shot .bb i{width:11px;height:11px;border-radius:50%;background:#33363b}.shot .bb span{margin-left:10px;font:14px ui-monospace,Menlo,monospace;color:#8d8b85}.shot img{display:block;width:100%}`
const top = (k) => `<div class="top"><span>${esc(k)}</span><b>REBORN <i>LAB</i></b></div>`
const T = {
  cover: (x) => `<div class="c cover" style="height:630px;display:flex;flex-direction:column">${top(x.k)}<h1>${x.h}</h1>${x.term ? `<div class="term">${x.term.join('\n')}</div>` : ''}<div class="g" style="grid-template-columns:repeat(${x.big.length},1fr);margin-top:auto">${x.big.map(([n, t]) => `<div class="card"><div class="n">${n}</div><div class="t">${t}</div></div>`).join('')}</div></div>`,
  bars: (x) => { const m = x.max || Math.max(...x.items.map((i) => i[1])); return `<div class="c">${top(x.k)}<h1>${x.h}</h1>${x.items.map(([l, v, s, hl]) => `<div class="bar${hl ? ' hl' : ''}"><span>${l}</span><div class="tr"><i style="width:${Math.max(1.2, v / m * 100)}%"></i></div><b>${s ?? v}</b></div>`).join('')}${x.note ? `<div class="note">${x.note}</div>` : ''}</div>` },
  compare: (x) => `<div class="c">${top(x.k)}<h1>${x.h}</h1><div class="cmp"><div class="card bad"><h3>${x.a.t}</h3><ul>${x.a.rows.map((r) => `<li>${r}</li>`).join('')}</ul></div><div class="card good"><h3>${x.b.t}</h3><ul>${x.b.rows.map((r) => `<li>${r}</li>`).join('')}</ul></div></div>${x.note ? `<div class="note">${x.note}</div>` : ''}</div>`,
  flow: (x) => `<div class="c">${top(x.k)}<h1>${x.h}</h1><div class="flow">${x.steps.map(([t, d], i) => `<div class="st"><div class="no">${i + 1}</div><div><b>${t}</b>${d ? `<span>${d}</span>` : ''}</div></div>`).join('')}</div>${x.note ? `<div class="note">${x.note}</div>` : ''}</div>`,
  cards: (x) => `<div class="c">${top(x.k)}<h1>${x.h}</h1><div class="g" style="grid-template-columns:repeat(${x.cols || 3},1fr)">${x.items.map(([n, t]) => `<div class="card"><div class="n" style="font-size:${x.fs || 40}px">${n}</div><div class="t">${t}</div></div>`).join('')}</div>${x.note ? `<div class="note">${x.note}</div>` : ''}</div>`,
  table: (x) => `<div class="c">${top(x.k)}<h1>${x.h}</h1><table><thead><tr>${x.head.map((h) => `<th>${h}</th>`).join('')}</tr></thead><tbody>${x.rows.map((r) => `<tr>${r.map((c) => { const m = String(c).match(/^([+-])\s(.*)$/); return m ? `<td class="${m[1] === '+' ? 'ok' : 'no'}">${m[2]}</td>` : `<td>${c}</td>` }).join('')}</tr>`).join('')}</tbody></table>${x.note ? `<div class="note">${x.note}</div>` : ''}</div>`,
  shot: (x) => `<div class="c">${top(x.k)}<h1>${x.h}</h1><div class="shot"><div class="bb"><i></i><i></i><i></i><span>${x.url}</span></div><img src="file://${x.src}"></div>${x.note ? `<div class="note">${x.note}</div>` : ''}</div>`,
}
const C = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', tmp = fs.mkdtempSync('/private/tmp/claude-501/s/464059282471/scratchpad/j27-')
const ch = spawn(C, ['--headless=new', '--remote-debugging-port=' + PORT, '--user-data-dir=' + tmp, '--disable-gpu', '--allow-file-access-from-files', 'about:blank'], { stdio: 'ignore' })
const kill = setTimeout(() => { ch.kill('SIGKILL'); process.exit(2) }, 180000); const sl = (ms) => new Promise((r) => setTimeout(r, ms)); await sl(2500)
const t = (await (await fetch(`http://127.0.0.1:${PORT}/json`)).json()).find((x) => x.type === 'page')
const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise((r) => (ws.onopen = r))
let id = 0; const pend = {}; ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) { pend[m.id](m.result || m.error); delete pend[m.id] } }
const s = (method, params = {}) => new Promise((r) => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })) })
await s('Page.enable'); await s('Runtime.enable'); await s('Emulation.setDeviceMetricsOverride', { width: 1200, height: 630, deviceScaleFactor: 1, mobile: false })
for (const x of spec) {
  const f = path.join(tmp, 'p.html'); fs.writeFileSync(f, `<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>${CSS}</style></head><body>${T[x.type](x)}</body></html>`)
  await s('Page.navigate', { url: 'file://' + f }); await sl(900); await s('Runtime.evaluate', { expression: 'document.fonts.ready', awaitPromise: true })
  const h = x.type === 'cover' ? 630 : (await s('Runtime.evaluate', { expression: 'document.querySelector(".c").offsetHeight', returnByValue: true })).result.value
  const r = await s('Page.captureScreenshot', { format: 'jpeg', quality: 88, clip: { x: 0, y: 0, width: 1200, height: h, scale: 1 }, captureBeyondViewport: true })
  fs.writeFileSync(path.join(ROOT, 'src/assets/journal', x.file), Buffer.from(r.data, 'base64')); console.log('ok', x.file, h)
}
ws.close(); ch.kill('SIGKILL'); clearTimeout(kill); process.exit(0)
