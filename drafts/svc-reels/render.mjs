// Рендер роликов услуг: node drafts/svc-reels/render.mjs [svc-bitrix …] → src/assets/video/<имя>.mp4 + <имя>-poster.jpg
// Кадры — headless Chrome (render(t) по времени, 30 к/с, 720×1280), звук — sound.py (numpy), сборка — ffmpeg.
import { spawn, execFileSync } from 'node:child_process'; import fs from 'node:fs'; import path from 'node:path'
import { REELS } from './scenes.mjs'
const HERE = path.dirname(new URL(import.meta.url).pathname), ROOT = path.resolve(HERE, '../..')
const FPS = 30, names = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(REELS)
const C = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', tmp = fs.mkdtempSync('/private/tmp/claude-501/s/464059282471/scratchpad/reel-')
const ch = spawn(C, ['--headless=new', '--remote-debugging-port=9371', '--user-data-dir=' + tmp, '--disable-gpu', '--allow-file-access-from-files', 'about:blank'], { stdio: 'ignore' })
const kill = setTimeout(() => { ch.kill('SIGKILL'); process.exit(2) }, 20 * 60000); const sl = (ms) => new Promise((r) => setTimeout(r, ms)); await sl(2500)
const t = (await (await fetch('http://127.0.0.1:9371/json')).json()).find((x) => x.type === 'page')
const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise((r) => (ws.onopen = r))
let id = 0; const pend = {}; ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) { pend[m.id](m.result || m.error); delete pend[m.id] } }
const s = (method, params = {}) => new Promise((r) => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })) })
await s('Page.enable'); await s('Runtime.enable'); await s('Emulation.setDeviceMetricsOverride', { width: 720, height: 1280, deviceScaleFactor: 1, mobile: false })
const tpl = fs.readFileSync(path.join(HERE, 'reel.html'), 'utf8')
for (const name of names) {
  const page = path.join(HERE, `_${name}.html`)
  fs.writeFileSync(page, tpl.replace('<script>', `<script>window.SCENES=${JSON.stringify(REELS[name])}</script><script>`))
  await s('Page.navigate', { url: 'file://' + page }); await sl(1500)
  await s('Runtime.evaluate', { expression: 'document.fonts.ready', awaitPromise: true })
  const { total, ev } = (await s('Runtime.evaluate', { expression: 'events()', returnByValue: true })).result.value
  const dir = path.join(tmp, name); fs.mkdirSync(dir); const N = Math.round(total * FPS)
  for (let f = 0; f < N; f++) {
    await s('Runtime.evaluate', { expression: `render(${f / FPS})` })
    const r = await s('Page.captureScreenshot', { format: 'jpeg', quality: 92 })
    fs.writeFileSync(path.join(dir, String(f).padStart(5, '0') + '.jpg'), Buffer.from(r.data, 'base64'))
    if (f % 150 === 0) console.log(name, f, '/', N)
  }
  fs.writeFileSync(path.join(dir, 'events.json'), JSON.stringify({ total, ev }))
  execFileSync('python3', ['-I', path.join(HERE, 'sound.py'), path.join(dir, 'events.json'), path.join(dir, 'a.wav')])
  const out = path.join(ROOT, 'src/assets/video', name + '.mp4')
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', String(FPS), '-i', path.join(dir, '%05d.jpg'), '-i', path.join(dir, 'a.wav'), '-c:v', 'libx264', '-preset', 'slow', '-crf', '26', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '96k', '-shortest', '-movflags', '+faststart', out])
  // постер — кадр, где первый заголовок уже целиком на экране
  fs.copyFileSync(path.join(dir, String(Math.round(2.4 * FPS)).padStart(5, '0') + '.jpg'), path.join(ROOT, 'src/assets/video', name + '-poster.jpg'))
  fs.unlinkSync(page); console.log('ok', name, (fs.statSync(out).size / 1e6).toFixed(1) + ' МБ', total.toFixed(1) + ' с')
}
ws.close(); ch.kill('SIGKILL'); clearTimeout(kill); process.exit(0)
