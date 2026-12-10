// Обложки статей-услуг 1200×675 (05.12.2026): node drafts/svc-covers.mjs [slug…] → src/assets/services/<slug>.jpg
// Только реальные цифры из кейсов (src/cases.mjs) и настоящие команды. Chrome headless, закрывается по таймеру.
import {spawn} from 'node:child_process'; import fs from 'node:fs'; import path from 'node:path';
const D = {
  bitrix: ['Сайты и движки · 2027', 'Сайты на <em>1С-Битрикс</em>: разработка, поддержка, перенос', ['$ php -d short_open_tag=on bitrix/modules/main/tools/cron_events.php', '<span># агенты — на cron, а не на хитах посетителей</span>'], [['33 325', 'товаров перенесли на чистый Битрикс'], ['315', 'старых адресов сохранили при переезде'], ['0', 'дублей title и description на запуске']]],
  wordpress: ['Сайты и движки · 2027', 'Сайты на <em>WordPress</em> без лишних плагинов', ['$ curl -s -o /dev/null -w "%{time_total}\\n" https://site.ru/', '0.04 <span># было 0,5–0,9 с</span>'], [['0,04 с', 'отдача страницы из кэша вместо 0,5–0,9 с'], ['1,6 → 0,4 ГБ', 'фото без лишних нарезок, качество ≥ 90 %'], ['3 821', 'страница перенесена — 0 расхождений']]],
  cms: ['Сайты и движки', '<em>MODX</em>, Shop-Script, OpenCart, InSales', ['$ ls core/cache/resource/web/resources/', '<span># страницы MODX можно достать даже без базы</span>'], [['MODX', 'сайт собран из кэша без базы данных'], ['638', 'товаров магазина на Shop-Script'], ['PHP', 'старый магазин поднят на подходящей версии']]],
  'tilda-migration': ['Сайты и движки', 'Переезд <em>с Тильды</em>: тот же дизайн, свой код', ['$ curl -s https://site.ru/ | wc -c', '<span># главная: было</span> 470 КБ <span>→ стало</span> 20 КБ'], [['470 → 20 КБ', 'вес главной после пересборки'], ['WebP', 'свои картинки на своём сервере'], ['=', 'те же адреса, тексты и вид']]],
  'site-migration': ['Перенос и серверы', 'Перенос сайта <em>без простоя</em> и потери позиций', ['$ curl -sI --resolve site.ru:443:<span>НОВЫЙ_IP</span> https://site.ru/', 'HTTP/2 200 <span># проверяем новое место до смены DNS</span>'], [['98 %', 'адресов из Яндекса открываются как раньше'], ['301', 'для каждого адреса, который поменялся'], ['TTL', 'снижаем заранее — DNS переключается быстро']]],
  'seo-audit': ['Поиск', 'SEO-аудит <em>и правки</em> — сами, а не списком', ['$ grep YandexBot access.log | awk \'{print $9}\' | sort | uniq -c', '    985 200    10 404    9 301'], [['9 267', 'страниц получили title, description и H1'], ['1 072', 'картинки с alt на одном сайте'], ['0', 'дублей title на 269 страницах']]],
  support: ['Поддержка и защита', 'Техподдержка <em>сайтов</em> и интернет-магазинов', ['$ cp -a site site.bak-$(date +%d%m) && <span>правка</span>', '<span># копия — перед каждой правкой</span>'], [['10 мин', 'проверка, пока сайт не открывается'], ['80 %', 'диска — и тревога уже в Telegram'], ['1', 'копия перед каждой правкой']]],
  backup: ['Поддержка и защита', 'Резервные копии, <em>которые разворачиваются</em>', ['$ mysqldump site | gzip | openssl enc -aes-256-cbc -pbkdf2 …', '<span># каждую ночь, шифрованно, вне хостинга</span>'], [['ночью', 'файлы, база и заявки — в облако'], ['4', 'последние копии хранятся всегда'], ['0', 'лишних закачек, если сайт не менялся']]],
  'site-security': ['Поддержка и защита', 'Лечение от вирусов и <em>защита</em> от взлома', ['$ find . -name "*.php" -newer wp-config.php', '$ grep -rl "eval(base64_decode" . <span># первые улики</span>'], [['nginx', 'фильтр ботов и закрытые служебные пути'], ['fail2ban', 'блокирует перебор паролей'], ['ночью', 'антивирус по новым и изменённым файлам']]],
  'php-update': ['Сайты и движки', 'Обновление PHP: <em>проверка до</em> переключения', ['$ php8.3 -l theme/*.php && wp core update', '<span># сначала проверка под новой версией, потом переключение</span>'], [['7.4 → 8.3', 'галерея, WordPress 7.2'], ['1 322', 'адреса проверены под новой версией'], ['7.4 → 8.2', 'магазин на 16 тыс. товаров']]],
  'spam-protection': ['Поддержка и защита', 'Спам в заявках — <em>без капчи</em> и плагинов', ['ловушка → время ≥ 3 с → метка страницы → лимит с IP', '<span># бот получает «спасибо», в почту не попадает</span>'], [['3 с', 'быстрее — значит бот, а не человек'], ['8 в час', 'заявок с одного IP на сайте совета'], ['SPAM', 'отсеянное — в журнал, ничего не теряется']]],
  'site-optimization': ['Сайты и движки', 'Оптимизация: <em>легче и быстрее</em> на том же движке', ['$ du -sh --apparent-size ~', '18G <span># было 86 ГБ — интернет-магазин, 16 тыс. товаров</span>'], [['86 → 18 ГБ', 'на хостинге после чистки'], ['12 → 2,7 с', 'раздел каталога без кэша'], ['54 → 23', 'плагинов, PHP 7.4 → 8.2']]],
  redesign: ['Сайты и движки', 'Редизайн <em>до основного договора</em>: сначала демо', ['$ curl -s https://site.ru/sitemap.xml | grep -c "&lt;loc&gt;"', '<span># считаем старые адреса до редизайна — и сохраняем их</span>'], [['311 / 315', 'старых адресов открываются как раньше'], ['2–3 ч', 'до демо главной на ваших материалах'], ['13', 'живых сайтов в кейсах — редизайн']]],
  'site-restore': ['Перенос и серверы', 'Вернём сайт <em>после сбоя</em> хостинга', ['$ curl -s "web.archive.org/cdx/search/cdx?url=site.ru/*" | wc -l', '<span># сколько страниц сохранил веб-архив</span>'], [['33 325', 'товаров вернули из архива и клона'], ['703 → 638', 'снимков архива → товаров магазина'], ['9 883', 'из 10 116 адресов — родные страницы']]],
  'site-fix': ['Перенос и серверы', 'Сайт открывается <em>у всех</em>', ['$ curl -s https://site.ru/ | grep -oE \'src="https?://[^/"]+\' | sort -u', '<span># чужие ресурсы, из-за которых сайт виснет</span>'], [['0,06 с', 'страница из кэша вместо 0,5–4 с'], ['3 → 1', 'счётчик Метрики на одном сайте'], ['15 с', 'молчали чужие сервисы — убрали их']]],
  seo: ['Поиск', 'SEO и GEO: <em>чтобы находили</em> и советовали', ['$ python3 uniq.py site/', ' 93 %  ок   <span># своих текстов на странице</span>'], [['3 825', 'страниц под поиск из одной таблицы'], ['90 → 46 %', 'похожесть страниц после ручных текстов'], ['9 267', 'страниц с title, description и H1']]],
  design: ['Сайты и движки', 'Дизайн, <em>который запоминают</em>', ['$ ls assets/fonts/', 'onest.woff2  cormorant.woff2  <span># всё своё, без чужих серверов</span>'], [['203', 'карты — с переворотом и звуком'], ['91', 'рендер в галерее жилого комплекса'], ['0', 'чужих шрифтов и библиотек']]],
  'web-development': ['Сайты и движки', 'Цифровые продукты: <em>сайты и сервисы</em>', ['$ diff -q old/ new/ | wc -l', '0  <span># 3 821 страница после переноса — без расхождений</span>'], [['3 821', 'страница перенесена, 0 расхождений'], ['766', 'строк в базе подбора по шильдику'], ['33 325', 'товаров с умным поиском']]],
  'telegram-bots': ['Автоматизация и AI', 'Telegram-боты, <em>которые работают</em>', ['порт 443 за 3 с → страница за 6 с → 2 проверки подряд', '<span># только потом бот пишет «сайт упал»</span>'], [['1 500+', 'сайтов на слежении в нашем боте'], ['10 мин', 'проверка, пока сайт не открывается'], ['1 ч', 'копия базы бота']]],
  automation: ['Автоматизация и AI', 'Автоматизация: <em>заявки не теряются</em>', ['форма → журнал заявок → Telegram + письмо', '<span># письмо — от домена клиента, с DKIM</span>'], [['0,07 с', 'ответ формы посетителю'], ['5 / 10 мин', 'лимит заявок с одного адреса'], ['DKIM', 'письма от вашего домена']]],
  ai: ['Автоматизация и AI', 'AI там, <em>где он экономит</em> время', ['сумма не из расчёта → переспросить → не помогло → убрать', '<span># помощник не выдумывает цены</span>'], [['766', 'строк базы подбора — без платного ИИ'], ['12 / 10 мин', 'лимит сообщений помощнику'], ['0', 'ошибок в прогоне 11 вопросов']]],
}
const html = ([k, t, term, cards]) => `<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>
*{box-sizing:border-box}body{margin:0}
.c{width:1200px;height:675px;position:relative;overflow:hidden;background:radial-gradient(800px 520px at 105% -10%,rgba(198,242,78,.16),transparent 60%),#101113;color:#edebe6;font-family:-apple-system,"Segoe UI",Roboto,Arial,sans-serif;padding:50px 54px;display:flex;flex-direction:column}
.k{font:600 18px/1 -apple-system,Arial;color:#9a9890;letter-spacing:.06em;text-transform:uppercase}
h1{font-size:60px;line-height:1.06;margin:16px 0 26px;font-weight:800;letter-spacing:-.015em;max-width:1000px}
h1 em{font-style:normal;color:#c6f24e}
.f{font:19px/1.6 "SF Mono",Menlo,monospace;color:#c6f24e;background:#0b0c0e;border:1px solid rgba(237,235,230,.1);border-radius:14px;padding:16px 20px;white-space:pre;overflow:hidden}
.f span{color:#7d7b75}.f i{display:inline-block;width:11px;height:11px;border-radius:50%;background:#3a3c40;margin-right:6px}
.g{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:auto}
.card{background:#16181b;border:1px solid rgba(237,235,230,.1);border-radius:16px;padding:24px 22px;min-height:150px}
.n{font-size:46px;font-weight:800;line-height:1;color:#c6f24e}.t{font-size:18px;color:#c9c7c0;margin-top:10px;line-height:1.35}
.site{position:absolute;right:54px;top:48px;font:700 18px Arial;color:#edebe6}.site b{color:#c6f24e}
</style></head><body><div class="c"><div class="site">REBORN <b>LAB</b></div><div class="k">${k}</div><h1>${t}</h1>
<div class="f"><i></i><i></i><i></i>\n${term.join('\n')}</div>
<div class="g">${cards.map(([n, d]) => `<div class="card"><div class="n">${n}</div><div class="t">${d}</div></div>`).join('')}</div></div></body></html>`
const only = process.argv.slice(2), slugs = only.length ? only : Object.keys(D)
const C = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', tmp = fs.mkdtempSync('/private/tmp/claude-501/svccover-')
const ch = spawn(C, ['--headless=new', '--remote-debugging-port=9351', '--user-data-dir=' + tmp, '--disable-gpu', 'about:blank'], { stdio: 'ignore' })
const kill = setTimeout(() => { ch.kill('SIGKILL'); process.exit(2) }, 90000); const sl = (ms) => new Promise((r) => setTimeout(r, ms)); await sl(2500)
const t = (await (await fetch('http://127.0.0.1:9351/json')).json()).find((x) => x.type === 'page')
const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise((r) => (ws.onopen = r))
let id = 0; const pend = {}; ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) { pend[m.id](m.result || m.error); delete pend[m.id] } }
const s = (method, params = {}) => new Promise((r) => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })) })
await s('Page.enable'); await s('Emulation.setDeviceMetricsOverride', { width: 1200, height: 675, deviceScaleFactor: 1, mobile: false })
fs.mkdirSync('src/assets/services', { recursive: true })
for (const slug of slugs) {
  const f = path.join(tmp, slug + '.html'); fs.writeFileSync(f, html(D[slug]))
  await s('Page.navigate', { url: 'file://' + f }); await sl(700)
  const r = await s('Page.captureScreenshot', { format: 'jpeg', quality: 86, clip: { x: 0, y: 0, width: 1200, height: 675, scale: 1 } })
  fs.writeFileSync(`src/assets/services/${slug}.jpg`, Buffer.from(r.data, 'base64')); console.log('ok', slug)
}
ws.close(); ch.kill('SIGKILL'); clearTimeout(kill); process.exit(0)
