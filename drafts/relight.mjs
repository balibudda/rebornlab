// 13.12.2026 (Ник: «зелёным с чёрным мне вообще не нравились никогда»): перекраска старых тёмных картинок статей в светлый стиль.
// Открывает старый html-исходник картинок, на лету меняет цвета (тёмный фон → светлый, светлый текст → тёмный, лайм → зелёный #2f8f3a)
// и снимает нужные блоки заново. Обложки НЕ трогает — только то, что передано.
//   node drafts/relight.mjs drafts/zashch-pics.html 1 hours=zashch-hours.png chain=zashch-chain.png
//   (id элемента = имя файла в src/assets/journal; масштаб 1 или 2)
import { spawn } from 'node:child_process'; import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'
const [html, scale, ...pairs] = process.argv.slice(2)
const PORT = 9391, C = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'relight-'))
const ch = spawn(C, ['--headless=new', '--remote-debugging-port=' + PORT, '--user-data-dir=' + tmp, '--disable-gpu', '--allow-file-access-from-files', 'about:blank'], { stdio: 'ignore' })
const kill = setTimeout(() => { ch.kill('SIGKILL'); process.exit(2) }, 120000); const sl = (ms) => new Promise((r) => setTimeout(r, ms))
process.on('exit', () => { try { ch.kill('SIGKILL') } catch {} }); process.on('uncaughtException', (e) => { console.error(e.message); process.exit(1) }); process.on('unhandledRejection', (e) => { console.error(String(e)); process.exit(1) })   // 14.12: при ошибке Chrome оставался висеть и мешал Нику открыть свой
for (let i = 0; i < 40; i++) { try { await fetch(`http://127.0.0.1:${PORT}/json`); break } catch { await sl(250) } }
const t = (await (await fetch(`http://127.0.0.1:${PORT}/json`)).json()).find((x) => x.type === 'page')
const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise((r) => (ws.onopen = r))
let id = 0; const pend = {}; ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) { pend[m.id](m.result || m.error); delete pend[m.id] } }
const s = (method, params = {}) => new Promise((r) => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })) })
await s('Page.enable'); await s('Runtime.enable')
await s('Emulation.setDeviceMetricsOverride', { width: 1300, height: 1000, deviceScaleFactor: +scale || 1, mobile: false })
await s('Page.navigate', { url: 'file://' + path.resolve(html) }); await sl(1500)
const LIGHT = `(() => {
  const P = (c) => { const m = c && c.match(/rgba?\\(([^)]+)\\)/); if (!m) return null; const v = m[1].split(/[ ,\\/]+/).filter(Boolean).map(Number); return { r: v[0], g: v[1], b: v[2], a: v.length > 3 ? v[3] : 1 } }
  const hsl = ({ r, g, b }) => { r /= 255; g /= 255; b /= 255; const mx = Math.max(r, g, b), mn = Math.min(r, g, b); let h = 0, s = 0; const l = (mx + mn) / 2
    if (mx !== mn) { const d = mx - mn; s = l > .5 ? d / (2 - mx - mn) : d / (mx + mn); h = mx === r ? (g - b) / d + (g < b ? 6 : 0) : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; h *= 60 } return { h, s, l } }
  const rgb = (h, s, l) => { const k = (n) => (n + h / 30) % 12, a = s * Math.min(l, 1 - l), f = (n) => l - a * Math.max(-1, Math.min(k(n) - 3, 9 - k(n), 1)); return [f(0), f(8), f(4)].map((x) => Math.round(x * 255)) }
  const S = (a, x) => 'rgba(' + x.join(',') + ',' + a + ')'
  const map = (c, bg) => { const p = P(c); if (!p || p.a === 0) return null; const { h, s, l } = hsl(p)
    if (s > .35 && l > .12 && l < .9) {   // цветное
      if (h > 60 && h < 100) return S(p.a, bg && p.a < .5 ? [47, 143, 58] : bg ? [88, 184, 95] : [47, 143, 58])   // лайм → зелёный
      if (bg && p.a >= .5) return S(p.a, rgb(h, Math.min(s, .62), .58))
      return S(p.a, rgb(h, Math.min(s, .7), Math.min(l, .45)))
    }
    if (bg) { const nl = l < .5 ? Math.min(1, .955 + (l - .03) * .9) : Math.max(.85, 1 - l * .1); return S(p.a, rgb(h, s * .2, nl)) }
    return S(p.a, rgb(h, s * .3, Math.max(.08, Math.min(.6, 1 - l))))
  }
  const swap = (str, bg) => str.replace(/rgba?\\([^)]+\\)/g, (c) => map(c, bg) || c)
  document.documentElement.style.background = '#f4f6f5'; document.body.style.background = '#f4f6f5'
  for (const el of document.querySelectorAll('*')) {
    const cs = getComputedStyle(el), st = el.style
    const bc = map(cs.backgroundColor, true); if (bc) st.setProperty('background-color', bc, 'important')
    if (cs.backgroundImage && cs.backgroundImage !== 'none' && !cs.backgroundImage.includes('url(')) st.setProperty('background-image', swap(cs.backgroundImage, true), 'important')
    const fc = map(cs.color, false); if (fc) st.setProperty('color', fc, 'important')
    for (const side of ['Top', 'Right', 'Bottom', 'Left']) { const v = cs['border' + side + 'Color']; const m = map(v, false); if (m && cs['border' + side + 'Width'] !== '0px') st.setProperty('border-' + side.toLowerCase() + '-color', m, 'important') }
    if (cs.boxShadow && cs.boxShadow !== 'none') st.setProperty('box-shadow', '0 18px 40px -26px rgba(20,40,30,.35)', 'important')
    if (cs.textShadow && cs.textShadow !== 'none') st.setProperty('text-shadow', 'none', 'important')
    if (el instanceof SVGElement) { for (const a of ['fill', 'stroke', 'stop-color']) { const v = cs[a === 'stop-color' ? 'stopColor' : a]; if (v && v.startsWith('rgb')) { const isBg = a === 'fill' && !(el.tagName === 'text' || el.tagName === 'tspan'); const m = map(v, isBg && P(v) && hsl(P(v)).l < .25); if (m) st.setProperty(a, m, 'important') } } }
  }
  let css = '', n = 0
  for (const el of document.querySelectorAll('*')) for (const ps of ['::before', '::after']) {
    const b = getComputedStyle(el, ps); if (!b.content || b.content === 'none') continue
    const cls = 'rlp' + (n++); el.classList.add(cls); let r = ''
    const bc = map(b.backgroundColor, true); if (bc) r += 'background-color:' + bc + '!important;'
    if (b.backgroundImage && b.backgroundImage !== 'none' && !b.backgroundImage.includes('url(')) r += (b.backgroundImage.includes('linear-gradient') && el === document.body ? 'background-image:none!important;' : 'background-image:' + swap(b.backgroundImage, true) + '!important;')
    const fc = map(b.color, false); if (fc) r += 'color:' + fc + '!important;'
    for (const side of ['top', 'right', 'bottom', 'left']) { const m = map(b.getPropertyValue('border-' + side + '-color'), false); if (m) r += 'border-' + side + '-color:' + m + '!important;' }
    if (r) css += '.' + cls + ps + '{' + r + '}'
  }
  const x = document.createElement('style'); x.textContent = css; document.head.appendChild(x)
  return 'ok'
})()`
console.log('перекраска', (await s('Runtime.evaluate', { expression: LIGHT, returnByValue: true })).result.value)
await sl(300)
for (const p of pairs) {
  const [el, file] = p.split('=')
  const v = (await s('Runtime.evaluate', { expression: `JSON.stringify(document.getElementById(${JSON.stringify(el)}).getBoundingClientRect())`, returnByValue: true })).result.value
  const b = JSON.parse(v)
  const fmt = file.endsWith('.png') ? 'png' : 'jpeg'
  const r = await s('Page.captureScreenshot', { format: fmt, quality: fmt === 'jpeg' ? 88 : undefined, captureBeyondViewport: true, clip: { x: b.x, y: b.y + window_scroll(), width: b.width, height: b.height, scale: 1 } })
  fs.writeFileSync(path.join('src/assets/journal', file), Buffer.from(r.data, 'base64')); console.log('ok', file, Math.round(b.width) + '×' + Math.round(b.height))
}
function window_scroll () { return 0 }
ws.close(); ch.kill('SIGKILL'); clearTimeout(kill); process.exit(0)
