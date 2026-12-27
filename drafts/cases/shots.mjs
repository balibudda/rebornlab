// 28.11.2026: снимки сайтов для раздела /cases/: node drafts/cases/shots.mjs [slug…]
import {spawn} from 'node:child_process'; import fs from 'node:fs';
const ALL = {
  'vellum-new': 'https://vellum.ru/', libmonster: 'https://libmonster.ru/', 'libmonster-net': 'https://libmonster.ru/net-demo/', 'libmonster-art': 'https://libmonster.ru/m/articles/view/%D0%9B%D1%83%D0%BD%D0%BD%D1%8B%D0%B9-%D0%BA%D1%80%D0%B0%D1%82%D0%B5%D1%80-%D0%A3%D0%BA%D0%B5%D1%80%D1%82-%D0%BB%D1%8E%D0%BA-%D0%9A%D0%BE%D0%BD%D1%82%D0%B0%D0%BA%D1%82%D0%B0/',   // 23.12: новый сайт на тех-домене до переключения libmonster.ru
  electricbrakes: 'https://electricbrakes.ru/', ommatech: 'https://ommatech.ru/', turkprivod: 'https://turkprivod.ru/',
  vakacademy: 'https://vak.academy/', journalvak: 'https://journal-vak.ru/', svoimirzvetov: 'https://svoimirzvetov.ru/',
  pitomnikzvezda: 'https://pitomnikzvezda.ru/', parvona: 'https://parvonamuradova.ru/', komnatyspb: 'https://komnatyspb.ru/',
  tkanimix: 'https://tkanimix.ru/', 'tkanimix-demo': 'https://rebornlab.ru/demo/tkanimix/', progressive: 'https://progressive-economy.ru/', dopusk: 'https://rebornlab.ru/demo/dopusk/',
  servery: 'https://rebornlab.ru/servery/', hosting: 'https://rebornlab.ru/hosting/', beget: 'https://rebornlab.ru/beget/',
  svobodna: 'https://parvonamuradova.ru/svoboda/', dissersovet: 'https://dissersovet.ru/', pokovka: 'https://rebornlab.ru/demo/pokovka-new/', ultravodorod: 'https://xn--80aega5aubamfpk2j.xn--p1ai/', tvoybasseyn: 'https://rebornlab.ru/demo/tvoybasseyn/', kriston: 'https://kriston-konsalting.ru/', teplokabel: 'https://teplokabel.ru/', imgeo: 'https://rebornlab.ru/demo/imgeo/', velan: 'https://rebornlab.ru/demo/velan/', ekomebel: 'https://rebornlab.ru/demo/ekomebel/', nevskaja: 'https://rebornlab.ru/demo/nevskaja2/', paradigma: 'https://rebornlab.ru/demo/paradigma/', sosny: 'https://rebornlab.ru/demo/sosny/', kolody: 'https://blajen.ru/', 'sosny-before': 'https://xn----7sb3abqcdekmb5joa.xn--p1ai/', teadaze: 'https://tea-daze.ru/', 'teadaze-before': 'https://tea-daze.ru/', vellum: 'https://vellum.ru/', funlight: 'https://www.funlight.ru/', helvetart: 'https://helvetart.ch/', influencegallery: 'https://influencegallery.com/', 'helvetart-new': 'https://rebornlab.ru/demo/helvetart/', 'influencegallery-new': 'https://rebornlab.ru/demo/influencegallery/',
}
const only = process.argv.slice(2); const LIST = Object.entries(ALL).filter(([k]) => !only.length || only.includes(k))
const OUT = 'src/assets/cases', C = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", tmp = fs.mkdtempSync('/private/tmp/claude-501/caseshots-');
const ch = spawn(C, ['--headless=new', '--remote-debugging-port=9371', '--user-data-dir=' + tmp, '--disable-gpu', '--hide-scrollbars', '--disable-features=HttpsUpgrades,HttpsFirstBalancedModeAutoEnable', 'about:blank'], {stdio: 'ignore'});
const kill = setTimeout(() => { ch.kill('SIGKILL'); process.exit(2) }, 420000); const sl = ms => new Promise(r => setTimeout(r, ms)); let t; for (let k = 0; k < 30 && !t; k++) { await sl(1000); try { t = (await (await fetch('http://127.0.0.1:9371/json')).json()).find(x => x.type === 'page') } catch {} }
const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const pend = {}; ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) { pend[m.id](m.result || m.error); delete pend[m.id] } };
const s = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({id: i, method, params})) });
await s('Page.enable'); await s('Runtime.enable'); await s('Network.enable'); await s('Network.setCookie', {name: 'beget', value: 'begetok', domain: 'www.funlight.ru', path: '/'}); for (const d of ['helvetart.ch','influencegallery.com','libmonster.beget.tech','libmonster.ru']) await s('Network.setCookie', {name: 'beget', value: 'begetok', domain: d, path: '/'}); await s('Network.setUserAgentOverride', {userAgent: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'});
const hideCookie = `document.querySelectorAll('[id*=cookie i],[class*=cookie i],[class*=consent i],#fl-ck,.demo-note').forEach(e=>{if(e.offsetHeight<400)e.style.display='none'});window.scrollTo(0,0)`
for (const [k, url] of LIST) {
  try {
    await s('Emulation.setDeviceMetricsOverride', {width: 1440, height: 900, deviceScaleFactor: 1, mobile: false})
    await s('Page.navigate', {url}); await sl(9000); await s('Runtime.evaluate', {expression: hideCookie}); await sl(800)
    let r = await s('Page.captureScreenshot', {format: 'jpeg', quality: 84, clip: {x: 0, y: 0, width: 1440, height: 900, scale: 1}})
    fs.writeFileSync(`${OUT}/${k}.jpg`, Buffer.from(r.data, 'base64'))
    // длинный снимок для страницы кейса (прокрутка), 1440×3600 → 0.5
    await s('Emulation.setDeviceMetricsOverride', {width: 1440, height: 3600, deviceScaleFactor: 1, mobile: false}); await sl(2500)
    await s('Runtime.evaluate', {expression: `(async()=>{for(let y=0;y<3600;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,250))};scrollTo(0,0)})()`}); await sl(2500)
    await s('Runtime.evaluate', {expression: hideCookie}); await sl(500)
    r = await s('Page.captureScreenshot', {format: 'jpeg', quality: 78, clip: {x: 0, y: 0, width: 1440, height: 3600, scale: 0.5}})
    fs.writeFileSync(`${OUT}/${k}-long.jpg`, Buffer.from(r.data, 'base64'))
    // телефон
    await s('Emulation.setDeviceMetricsOverride', {width: 390, height: 844, deviceScaleFactor: 2, mobile: true})
    await s('Page.navigate', {url}); await sl(8000); await s('Runtime.evaluate', {expression: hideCookie}); await sl(600)
    r = await s('Page.captureScreenshot', {format: 'jpeg', quality: 80, clip: {x: 0, y: 0, width: 390, height: 844, scale: 1}})
    fs.writeFileSync(`${OUT}/${k}-m.jpg`, Buffer.from(r.data, 'base64'))
    console.log(k, 'ok')
  } catch (e) { console.log(k, 'ERR', e.message) }
}
ws.close(); ch.kill('SIGKILL'); clearTimeout(kill); process.exit(0);
