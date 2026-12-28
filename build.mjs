// REBORN LAB static site generator — no dependencies. `node build.mjs` → writes the site into ./ (GitHub Pages root).
// Sources: src/data.mjs (projects, services…), content/journal/*.md (articles with front matter), src/styles.css, src/main.js.
// New article = new .md file in content/journal → `node build.mjs` → commit + push.
import { createHash } from 'node:crypto'
import { readFileSync, writeFileSync, mkdirSync, readdirSync, existsSync, copyFileSync, rmSync } from 'node:fs'
import path from 'node:path'
import { SITE, PROJECTS, SERVICES, PROBLEMS, MARKET, START_SMALL, JOURNAL_CATEGORIES } from './src/data.mjs'
import { SERVICE_SEO } from './src/services-seo.mjs'
import { CASES, CASE_TYPES, LAB, REVIEWS } from './src/cases.mjs'   // 28.11: раздел /cases/

const ROOT = path.dirname(new URL(import.meta.url).pathname)
const OUT = ROOT
const GENERATED_DIRS = ['karta-sajta', 'cases', 'instrumenty', 'oferta', 'consent-order', 'services', 'projects', 'journal', 'about', 'contact', 'privacy', 'consent', 'assets']
const today = new Date().toISOString().slice(0, 10)
const ASSET_V = createHash('md5').update(readFileSync(path.join(ROOT, 'src/styles.css'))).update(readFileSync(path.join(ROOT, 'src/main.js'))).digest('hex').slice(0, 8)

// ---------- helpers ----------
const esc = (s) => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')
function write(rel, html) {
  const f = path.join(OUT, rel)
  mkdirSync(path.dirname(f), { recursive: true })
  writeFileSync(f, html)
}
const ru = (d) => new Date(d + 'T12:00:00Z').toLocaleDateString('ru-RU', { day: 'numeric', month: 'long', year: 'numeric' })
// 13.11.2026: front matter `h1:` — заголовок на странице статьи, *слова в звёздочках* — салатовым (title для поиска не меняется)
// 06.11.2026 Ник: у новостей — время публикации по Москве (front matter `time: ЧЧ:ММ`)
const ruDT = (p) => ru(p.date) + (p.time ? `, ${p.time} МСК` : '')
const isoDT = (p) => (p.time ? `${p.date}T${p.time}:00+03:00` : p.date)
// 06.11.2026 Ник: во всех новостях о Бегет (Beget) — ссылка на бота
// 09.11.2026 (Ник): под каждой статьёй — «Поделиться». 10.11: комментарии убраны (Ник: «никто не пишет»)
// 12.12 Ник: «зачем столько ссылок в журнале… сайт выглядит как спам» — блок «Поделиться» убран, api.rebornlab.ru больше не используем
const SHARE_COMMENTS = (p) => ''

const BOT_BOX = `<div class="bot-box" style="margin:0 0 28px;padding:18px 20px;border:1px solid var(--acc);border-radius:16px;background:rgba(198,242,78,.06)"><b>🔔 Ждёте свой сайт на Бегет (Beget)?</b><br>Бесплатный Telegram-бот <a href="https://t.me/rebornlab_bot" style="color:var(--acc)">@rebornlab_bot</a> проверяет ваш сайт каждые 10 минут и пишет, когда включится сервер и когда сайт откроется. Живая статистика восстановления: <a href="/beget/" style="color:var(--acc)">rebornlab.ru/beget</a>.</div>`

// 05.12: вопросы FAQ — из «### вопрос» или из абзаца, целиком набранного жирным (так их делает админка); на сайте — раскрывающийся список, НЕ заголовки (правило Ника: между заголовками ≥2000 знаков)
function parseFaq(src) {
  src = (src || '').replace(/\r/g, '')
  if (/^### /m.test(src)) return src.split(/^### /m).slice(1).map((ch) => { const i = ch.indexOf('\n'); return [ch.slice(0, i).trim(), ch.slice(i + 1).trim()] })
  const out = []
  for (const b of src.trim().split(/\n\s*\n/)) { const m = b.trim().match(/^\*\*([^*\n]+)\*\*$/); if (m) out.push([m[1].trim(), '']); else if (out.length) out[out.length - 1][1] += (out[out.length - 1][1] ? '\n\n' : '') + b.trim() }
  return out.filter(([q, a]) => q && a)
}
function faqHtml(faq) { return faq.length ? `<h2 id="voprosy">Частые вопросы</h2><div class="svc-faq">${faq.map(([q, a], i) => `<details${i ? '' : ' open'}><summary>${esc(q)}</summary><div class="faq-a">${md(a)}</div></details>`).join('')}</div>` : '' }
// tiny markdown → html (headings, paragraphs, lists, quotes, bold/italic/code/links)
function md(src) {
  const inline = (t) => esc(t)
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
    .replace(/(^|[\s(])\*([^*\n]+)\*/g, '$1<em>$2</em>')
    .replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (m, a, h) => `<a href="${h}"${/^https?:/.test(h) && !h.startsWith(SITE.url) ? ' rel="noopener" target="_blank"' : h.startsWith('/go/') ? ' rel="sponsored nofollow noopener" target="_blank"' : ''}>${a}</a>`)
  const out = []
  const blocks = src.trim().split(/\n\s*\n/)
  for (const b of blocks) {
    const lines = b.split('\n')
    // 06.11.2026: блоки кода, таблицы и картинки (раньше выводились сырым текстом в статьях о Бегет)
    // 05.12: живые блоки в статьях (data-w: bars, check, quiz, filter, count, calc — логика в src/main.js) — HTML как есть
    if (/^<(div|section|figure|details|aside)\b/.test(b.trim())) { out.push(b.trim()); continue }
    if (/^```/.test(b)) { out.push('<pre><code>' + esc(lines.filter((l) => !/^```/.test(l)).join('\n')) + '</code></pre>'); continue }
    if (lines.length > 1 && lines.every((l) => /^\s*\|/.test(l))) {
      const cells = (l) => l.trim().replace(/^\||\|$/g, '').split('|').map((c) => c.trim())
      const rows = lines.filter((l) => !/^\s*\|?\s*:?-{2,}/.test(l))
      out.push('<div class="tbl"><table><thead><tr>' + cells(rows[0]).map((c) => `<th>${inline(c)}</th>`).join('') + '</tr></thead><tbody>' +
        rows.slice(1).map((r) => '<tr>' + cells(r).map((c) => `<td>${inline(c)}</td>`).join('') + '</tr>').join('') + '</tbody></table></div>')
      continue
    }
    const im = b.trim().match(/^!\[([^\]]*)\]\(([^)\s]+)\)$/)
    if (im) { out.push(`<figure><img src="${im[2]}" alt="${esc(im[1])}" loading="lazy" style="display:block;width:100%;height:auto;border-radius:14px">${im[1] ? `<figcaption>${inline(im[1])}</figcaption>` : ''}</figure>`); continue }
    if (/^#{2,3} /.test(b)) { const lvl = b.match(/^#+/)[0].length; out.push(`<h${lvl} id="${slugify(b.replace(/^#+ /, ''))}">${inline(b.replace(/^#+ /, ''))}</h${lvl}>`) }
    else if (lines.every((l) => /^\s*[-*] /.test(l))) out.push('<ul>' + lines.map((l) => `<li>${inline(l.replace(/^\s*[-*] /, ''))}</li>`).join('') + '</ul>')
    else if (lines.every((l) => /^\s*\d+\. /.test(l))) out.push('<ol>' + lines.map((l) => `<li>${inline(l.replace(/^\s*\d+\. /, ''))}</li>`).join('') + '</ol>')
    else if (lines.every((l) => /^> ?/.test(l))) out.push('<blockquote><p>' + inline(lines.map((l) => l.replace(/^> ?/, '')).join(' ')) + '</p></blockquote>')
    else out.push('<p>' + inline(lines.join(' ')) + '</p>')
  }
  return out.join('\n')
}
function slugify(s) {
  const tr = { а:'a',б:'b',в:'v',г:'g',д:'d',е:'e',ё:'e',ж:'zh',з:'z',и:'i',й:'y',к:'k',л:'l',м:'m',н:'n',о:'o',п:'p',р:'r',с:'s',т:'t',у:'u',ф:'f',х:'h',ц:'ts',ч:'ch',ш:'sh',щ:'sch',ъ:'',ы:'y',ь:'',э:'e',ю:'yu',я:'ya' }
  return s.toLowerCase().split('').map((c) => tr[c] ?? c).join('').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 60)
}
function frontMatter(raw) {
  const m = raw.match(/^---\n([\s\S]*?)\n---\n?([\s\S]*)$/)
  if (!m) return { meta: {}, body: raw }
  const meta = {}
  for (const l of m[1].split('\n')) { const i = l.indexOf(':'); if (i > 0) meta[l.slice(0, i).trim()] = l.slice(i + 1).trim().replace(/^["']|["']$/g, '') }
  return { meta, body: m[2] }
}

// ---------- brand ----------
const MARK = `<svg width="30" height="22" viewBox="0 0 30 22" aria-hidden="true"><path d="M1 15h10" stroke="#edebe6" stroke-width="2" stroke-linecap="round"/><circle cx="14.5" cy="15" r="2" fill="#c6f24e"/><path d="M18 15c4 0 5-9 11-9" stroke="#edebe6" stroke-width="2" fill="none" stroke-linecap="round"/></svg>`
const LOGO = `<a class="logo" href="/" aria-label="REBORN LAB: на главную">${MARK}<b>REBORN</b><span>LAB</span></a>`

const svImg = (s) => existsSync(`src/assets/services/${s.slug}.jpg`) ? `<img class="cap-img" src="/assets/services/${s.slug}.jpg" alt="" width="800" height="450" loading="lazy">` : ''   // 10.11: картинки карточек (drafts/services-pics.*)
const svIcon = (s) => `<svg class="sv-ico" width="28" height="28" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${s.icon || ''}</svg>`
const svPains = (s) => s.pains ? `<div class="sv-pain"><b>Если у вас:</b><ul>${s.pains.map((x) => `<li>${esc(x)}</li>`).join('')}</ul></div>` : ''
const HAS_SELLER = !!SITE.operator   // 10.11: оферта с ФИО самозанятого; ИНН добавится, когда будет   // оферта и данные продавца — только с реквизитами
// 05.11.2026 Ник: живые проекты с сайта убраны (чтобы не привлекать к ним внимание) — раздела «Проекты» нет
// 12.11 (Ник): «Добавить в мониторинг» на главной (тот же блок, что на /monitoring-saitov/ и /hosting/*; логика — src/main.js)
const WATCH_BOX = "<section class=\"card wbx\" data-watch><div class=\"wbx-h\"><h2>➕ Добавить сайт или сервер на слежение</h2><p class=\"sub\">Любой сайт, IP сервера или подсеть: на любом хостинге в мире. Сразу покажем, что с ним сейчас, а следить будет бесплатный бот @rebornlab_bot и напишет в Telegram, когда упадёт или заработает. Пока сайт не открывается, бот проверяет его каждые 10 минут, работающий, раз в 3 часа, сервер по IP, каждые 5 минут.</p></div><form class=\"wbx-f\" autocomplete=\"off\"><input name=\"a\" type=\"text\" inputmode=\"url\" placeholder=\"mysite.ru, 45.130.41.12 или 45.130.41.0/24\" aria-label=\"Сайт, IP или подсеть\" required><button class=\"btn btn-acc\" type=\"submit\" data-goal=\"watch_site\">Добавить и следить</button></form><div class=\"wbx-r\" hidden></div><details class=\"wbx-how\"><summary>Как узнать IP сервера и как работает слежение?</summary><ul><li><b>Сайт</b> — открываем его как обычный посетитель: открывается ли, нет ли заглушки, ошибки PHP или проблем с сертификатом.</li><li><b>IP сервера</b>: отвечает ли сервер на портах 443 и 80. IP сайта видно в нашей <a href=\"/monitoring-saitov/\">проверке сайта</a> или командой <code>nslookup mysite.ru</code>.</li><li><b>Подсеть</b> (вида <code>45.130.41.0/24</code>) — сколько её первых серверов отвечает: видно, лежит ли вся сеть хостинга.</li><li><b>Постоянное слежение: в Telegram-боте</b>: нажмите «Следить в боте» после проверки — адрес сразу окажется в списке. До 10 сайтов и серверов на человека, бесплатно.</li><li>Хостинги, которые закрывают наши проверки (Timeweb), добавить нельзя: честно об этом скажем.</li></ul></details><div class=\"wbx-feed\"><div class=\"wbx-ft\"><span class=\"dot\"></span>Только что поставили на слежение в боте <span data-wtot></span></div><ul data-wfeed><li class=\"wbx-e\">загружаем…</li></ul></div></section>"
// 28.11 (Ник: «всё слабое — на задний план, дорогое — вперёд»): меню для бизнеса; Бегет, бот, банки, мониторинг — в «Инструменты»
// 29.11 (Ник: «верни кнопку Бегет в меню, а то люди могут не найти»)
const NAV = [   /* 11.12.2026 (Ник): «Бегет» убран из шапки, раздел /beget/ и его подменю остаются */ ['/cases/', 'Кейсы'], ['/services/', 'Услуги'], ['/vosstanovlenie-sajta/', 'Восстановление'], ['/servery/', 'Серверы<span class="nav-x"> и защита</span>'], ['/journal/', 'Журнал'], ['/about/', 'О студии'], ['/instrumenty/', 'Инструменты']]

// 07.11.2026 Ник: одна шапка везде (и на ручных страницах /beget/ — вставляется ниже, при обработке), на страницах о Beget — полоса навигации по теме
function HEADER(current = '') {
  return `<header class="hdr"><div class="wrap">
  ${LOGO}
  <nav class="nav" aria-label="Основное меню">${NAV.map(([h, t]) => `<a href="${h}"${current === h ? ' aria-current="page"' : ''}>${t}</a>`).join('')}<a class="nav-tg" href="https://t.me/Reborn_Lab" target="_blank" rel="noopener" data-goal="tg_menu"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M21.9 4.3 18.7 19.4c-.2 1.1-.9 1.3-1.8.8l-4.9-3.6-2.4 2.3c-.3.3-.5.5-1 .5l.4-5 9.1-8.2c.4-.4-.1-.6-.6-.2L6.3 13.1l-4.8-1.5c-1-.3-1.1-1 .2-1.5L20.5 2.8c.9-.3 1.7.2 1.4 1.5z"/></svg><span>Написать в Telegram</span><b>@Reborn_Lab</b></a><a class="nav-cta" href="/#contact" data-goal="cta_menu">Обсудить проект →</a></nav>
  <a class="hdr-cta hdr-go" href="/#contact" data-goal="cta_header"><i></i>Обсудить проект</a>
  <button class="theme-btn" type="button" data-theme-toggle aria-label="Светлая или тёмная тема" title="Светлый / тёмный фон"><svg class="ic-moon" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg><svg class="ic-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><path stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
  <button class="srch-btn" type="button" aria-label="Поиск по сайту" data-search><svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M16.5 16.5 21 21M18 11a7 7 0 1 1-14 0 7 7 0 0 1 14 0z"/></svg></button>
  <button class="burger" aria-label="Меню" aria-expanded="false">☰</button>
</div></header>`
}
function BEGET_BAR(at = '') {
  const L = [['/beget/server/', '📡 Мониторинг серверов'], ['/beget/vosstanovit/', '♻️ Восстановить сайт'], ['/beget/voprosy/', '❓ Вопросы и ответы'], ['https://t.me/rebornlab_bot', '🔔 Бот']]   // 07.11: короче — кнопка бота не влезала
  return `<div class="bbar"><div class="wrap"><span class="bbar-t"><i></i>Бегет</span>${L.map(([h, t]) => `<a href="${h}"${h === at ? ' aria-current="page"' : ''}${h.startsWith('http') ? ' target="_blank" rel="noopener"' : ''}>${t}</a>`).join('')}</div></div>`
}
// 21.11 (Ник): светлая/тёмная тема — до отрисовки, чтобы не мигало
// 28.11 (Ник: «светлей, современней»): светлая тема ПО УМОЛЧАНИЮ, тёмная — если человек сам выбрал ☾
const THEME_TAG = `<script>try{if(localStorage.getItem('rl_theme')!=='dark')document.documentElement.setAttribute('data-theme','light')}catch(e){document.documentElement.setAttribute('data-theme','light')}</script>`
// 16.11 (Ник): Метрика грузится сразу на ВСЕХ страницах (и на статичных /hosting/, /monitoring-saitov/, /beget/* — вставляется ниже)
const METRIKA_TAG0 = SITE.metrikaId ? `<script>window.RL_METRIKA=${SITE.metrikaId};window.RL_LOAD_METRIKA=function(){if(window.RL_YM_ON)return;try{if(localStorage.getItem('rl_cookie_ok')==='0')return}catch(e){}window.RL_YM_ON=1;(function(m,e,t,r,i,k,a){m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};m[i].l=1*new Date();k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)})(window,document,'script','https://mc.yandex.ru/metrika/tag.js?id=${SITE.metrikaId}','ym');ym(${SITE.metrikaId},'init',{ssr:true,webvisor:true,clickmap:true,ecommerce:'dataLayer',referrer:document.referrer,url:location.href,accurateTrackBounce:true,trackLinks:true})};</script>` : ''
// 25.12 (Ник): невидимый счётчик LiveInternet — на всех страницах вместе с Метрикой; «Отклонить» в плашке cookie выключает и его
const LI_TAG = `<!--LiveInternet counter--><script>try{if(localStorage.getItem('rl_cookie_ok')!=='0')new Image().src="https://counter.yadro.ru/hit?r"+escape(document.referrer)+((typeof(screen)=="undefined")?"":";s"+screen.width+"*"+screen.height+"*"+(screen.colorDepth?screen.colorDepth:screen.pixelDepth))+";u"+escape(document.URL)+";h"+escape(document.title.substring(0,150))+";"+Math.random()}catch(e){}</script><!--/LiveInternet-->`
const METRIKA_TAG = METRIKA_TAG0 ? METRIKA_TAG0 + LI_TAG : LI_TAG
function shell({ title, description, canonical, body, jsonLd = [], ogType = 'website', image = '/assets/og.jpg', current = '', noindex = false }) {
  const url = SITE.url + canonical
  const metrika = METRIKA_TAG
  return `<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
${THEME_TAG}
<title>${esc(title)}</title>
<meta name="description" content="${esc(description)}">
${noindex ? '<meta name="robots" content="noindex, nofollow, noarchive">' : `<link rel="canonical" href="${url}">`}
<meta property="og:type" content="${ogType}">
<meta property="og:site_name" content="REBORN LAB">
<meta property="og:locale" content="${SITE.locale}">
<meta property="og:title" content="${esc(title)}">
<meta property="og:description" content="${esc(description)}">
<meta property="og:url" content="${url}">
<meta property="og:image" content="${SITE.url}${image}">
<meta property="og:image:secure_url" content="${SITE.url}${image}">
<meta property="og:image:type" content="${image.endsWith('.png') ? 'image/png' : 'image/jpeg'}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="${esc(title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="${esc(title)}">
<meta name="twitter:description" content="${esc(description)}">
<meta name="twitter:image" content="${SITE.url}${image}">
<meta name="theme-color" content="#08090a">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="REBORN LAB — Журнал" href="/rss.xml">
<link rel="stylesheet" href="/assets/styles.css?v=${ASSET_V}">
${jsonLd.map((j) => `<script type="application/ld+json">${JSON.stringify(j)}</script>`).join('\n')}
${metrika}
</head>
<body>
${HEADER(current)}${/^\/(beget|journal\/beget)/.test(canonical) ? BEGET_BAR(canonical) : ''}
<main>
${body}
</main>
<footer class="ftr"><div class="ftr2"><div class="px-wrap">
  <p class="ftr2-big"><a href="/#contact" data-goal="cta_footer">Обсудим ваш проект <span class="arrow">→</span></a></p>
  <div class="ftr2-g">
    <div>${LOGO}<p style="margin:16px 0 0;max-width:24em;line-height:1.6">Студия цифровой инженерии: сайты, каталоги и сервисы для бизнеса, восстановление, защита и сопровождение.</p></div>
    <div><h4>Студия</h4><a href="/cases/">Кейсы</a><a href="/services/">Услуги</a><a href="/about/">О студии</a><a href="/journal/">Журнал</a><a href="/contact/">Контакты</a><a href="/karta-sajta/">Карта сайта</a></div>
    <div><h4>Услуги</h4><a href="/services/bitrix/">Сайты на 1С-Битрикс</a><a href="/services/wordpress/">Сайты на WordPress</a><a href="/services/tilda-migration/">Перенос с Тильды</a><a href="/services/site-migration/">Перенос на другой хостинг</a><a href="/services/support/">Техподдержка сайтов</a><a href="/vosstanovlenie-sajta/">Восстановление сайтов</a><a href="/servery/">Серверы и защита</a><a href="/services/" style="color:var(--acc)">Все услуги →</a></div>
    <div><h4>Инструменты</h4><a href="/monitoring-saitov/">Проверка сайта</a><a href="/hosting/">Мониторинг хостингов</a><a href="/beget/">Статус Beget</a></div>
    <div><h4>Связь</h4><a href="https://t.me/${SITE.telegram}" rel="noopener" target="_blank">Telegram @${SITE.telegram}</a><a href="https://wa.me/${SITE.whatsapp}" rel="noopener" target="_blank" data-goal="whatsapp">WhatsApp +7 968 030-67-79</a><a href="mailto:${SITE.pdEmail}">${SITE.pdEmail}</a><a href="/rss.xml">RSS журнала</a></div>
  </div>
  <div class="ftr2-b"><span>© ${new Date().getFullYear()} REBORN LAB</span><span class="ftr-legal"><a href="/privacy/">Политика конфиденциальности</a><a href="/consent/">Согласие на обработку данных</a>${HAS_SELLER ? '<a href="/oferta/">Оферта</a>' : ''}</span></div>
</div></div></footer>
<div class="cookie" id="cookie" hidden><p>Сайт использует cookie, Яндекс Метрику и LiveInternet для статистики. <a href="/privacy/">Подробнее</a></p><div class="ck-btns"><button type="button" class="btn btn-acc" id="cookie-ok">Принять</button><button type="button" class="btn btn-ghost" id="cookie-no">Отказаться</button></div></div>
<script src="/assets/main.js?v=${ASSET_V}" defer></script>
</body>
</html>`
}

const ORG = { '@context': 'https://schema.org', '@type': 'Organization', name: 'REBORN LAB', url: SITE.url, logo: SITE.url + '/assets/logo.png', description: SITE.tagline, sameAs: [`https://t.me/${SITE.telegram}`], telephone: '+79680306779' }
const crumbsLd = (items) => ({ '@context': 'https://schema.org', '@type': 'BreadcrumbList', itemListElement: items.map(([n, u], i) => ({ '@type': 'ListItem', position: i + 1, name: n, item: SITE.url + u })) })
const crumbs = (items) => `<div class="crumbs">${items.map(([n, u], i) => i < items.length - 1 ? `<a href="${u}">${esc(n)}</a> / ` : esc(n)).join('')}</div>`

// ---------- reusable blocks ----------
const byslug = Object.fromEntries(PROJECTS.map((p) => [p.slug, p]))
function projCard(p, big = false) {
  const shot = p.image ? `<img src="/assets/projects/${p.image}" alt="${esc(p.name)}: скриншот" loading="lazy" width="1200" height="750">` : `<svg width="120" height="80" viewBox="0 0 120 80" aria-hidden="true"><rect x="22" y="8" width="76" height="64" rx="12" fill="none" stroke="#2a2e33"/><path d="M40 40h14" stroke="#edebe6" stroke-width="2" stroke-linecap="round"/><circle cx="60" cy="40" r="3" fill="#c6f24e"/><path d="M66 40c6 0 8-12 16-12" stroke="#edebe6" stroke-width="2" fill="none" stroke-linecap="round"/></svg>`
  return `<a class="proj rv${big ? ' big' : ''}" href="/projects/${p.slug}/" data-goal="project_${p.slug}"${p.private ? ' rel="nofollow" data-nosnippet' : ''}>
    <div class="shot${p.image ? '' : ' empty'}">${p.status ? `<span class="status">${esc(p.status)}</span>` : ''}${shot}</div>
    <div class="body"><div class="kind">${esc(p.kind)}</div><h3>${esc(p.name)}</h3><p>${esc(p.lead)}</p>
      <div class="tags">${p.stack.slice(0, big ? 8 : 4).map((s) => `<span class="tag">${esc(s)}</span>`).join('')}</div>
      <span class="card-link">Как сделано <span class="arrow">→</span></span></div></a>`
}
const BIZ_CHIPS = { hot: ['Новый сайт или каталог', 'Редизайн'], rest: ['Восстановить сайт', 'Защита и сервер', 'AI и автоматизация', 'Другая задача'] }   // 28.11: форма для бизнеса (главная, кейсы)
function leadForm(id, label = 'Обсудить проект', biz = false, lead = '') {   // 28.12.2026: lead — свой текст над кнопками (cta_lead статьи)
   // 09.12.2026 (Ник): формы заявки больше нет — «мало кто отправляет»; вместо неё контакты: Telegram, почта, Николя Аи, WhatsApp (когда будет номер в SITE.whatsapp)
  const wa = SITE.whatsapp ? `<a class="btn btn-ghost" href="https://wa.me/${SITE.whatsapp}" target="_blank" rel="noopener" data-goal="whatsapp">WhatsApp</a>` : ''
  return `<div class="contact-ways" id="${id}">
    <p class="cw-lead">${lead ? esc(lead) : biz ? 'Напишите, как вам удобнее: что за компания, что нужно сделать, есть ли сайт сейчас и к какому сроку.' : 'Напишите адрес сайта и что случилось: посмотрим, что сохранилось, и предложим, как вернуть или сделать заново.'}</p>
    <div class="form-row">
      <a class="btn btn-acc" href="https://t.me/${SITE.telegram}" target="_blank" rel="noopener" data-goal="telegram">Написать в Telegram <span class="arrow">→</span></a>
      <a class="btn btn-ghost" href="mailto:${SITE.pdEmail}" data-goal="email">${SITE.pdEmail}</a>
      ${wa}
    </div>
    <p class="hint">${biz ? 'Ответим лично и письменно в течение дня: вопросы по задаче, план и следующий шаг.' : 'Отвечаю лично и письменно.'}</p>
  </div>`
}

// ---------- journal ----------
const JDIR = path.join(ROOT, 'content', 'journal')
const POSTS = (existsSync(JDIR) ? readdirSync(JDIR).filter((f) => f.endsWith('.md')) : []).map((f) => {
  const { meta, body } = frontMatter(readFileSync(path.join(JDIR, f), 'utf8'))
  const slug = meta.slug || f.replace(/\.md$/, '')
  const imgF = path.join(ROOT, 'src/assets/journal', slug + '.jpg')
  // 06.11: обложка статьи. 12.11: + ?v=<хеш файла> — браузеры и мессенджеры держат картинку 7 дней; новая обложка видна сразу, адрес статьи тот же
  const img = existsSync(imgF) ? `/assets/journal/${slug}.jpg?v=${createHash('md5').update(readFileSync(imgF)).digest('hex').slice(0, 8)}` : ''
  const [jMain, jFaqSrc = ''] = body.split(/\n## Частые вопросы\s*\n/)   // 05.12: вопросы — раскрывающимся списком, не заголовками
  const faq = parseFaq(jFaqSrc)
  return { ...meta, slug, image: meta.image || img, faq, html: md(jMain) + (faq.length ? faqHtml(faq) : jFaqSrc ? md('## Частые вопросы\n\n' + jFaqSrc) : ''), words: body.split(/\s+/).length }
}).filter((p) => p.date <= new Date(Date.now() + 3 * 3600e3).toISOString().slice(0, 10) && p.draft !== 'true').sort((a, b) => (isoDT(a) < isoDT(b) ? 1 : -1))   // 11.11: дата статьи — по Москве (было по UTC: статьи после 00:00 МСК прятались до 03:00); сортировка — новые сверху (комментарий не ставить перед .sort!)
const postCard = (p) => `<a class="post rv" href="/journal/${p.slug}/">${p.image ? `<img src="${p.image}" alt="" loading="lazy" width="1200" height="630" style="display:block;width:100%;height:auto;border-radius:12px;margin:0 0 14px">` : ''}<div class="meta">${esc(JOURNAL_CATEGORIES[p.category] || p.category)} · ${ruDT(p)}</div><h3>${esc(p.title)}</h3><p>${esc(p.description)}</p></a>`

// ---------- HOME ----------
const SYS_NODES = [
  ['IDEA', 'Идея или проблема: с этого начинается любой проект. Можно прийти даже без ТЗ.'],
  ['UX', 'Сценарии: кто пользователь, что он хочет сделать, где он застрянет.'],
  ['DESIGN', 'Интерфейс и визуальный язык, которые понятны с первого взгляда.'],
  ['FRONTEND', 'Быстрый интерфейс на сайте, в приложении или в Telegram.'],
  ['BACKEND', 'Логика, база данных, оплаты, личные кабинеты, API.'],
  ['AI', 'Интеллект там, где он экономит время: ответы, поиск, обработка данных.'],
  ['AUTOMATION', 'Всё, что повторяется, делается само: заявки, уведомления, отчёты.'],
  ['SEO / GEO', 'Чтобы продукт находили: в поиске и в ответах AI-ассистентов.'],
  ['ANALYTICS', 'Цифры, по которым видно, что работает и что улучшать.'],
  ['PRODUCT', 'Работающий продукт, который приносит результат и развивается.'],
]
// ---------- 28.11.2026 PREMIUM: кейсы и главная ----------
// 05.12: из кейса — ссылки на услуги по движку и работам (перелинковка)
const caseSvc = (c) => { const t = [c.stack.join(' '), (c.tech || []).join(' '), c.did.join(' ')].join(' ').toLowerCase(); const r = []
  if (/битрикс/.test(t)) r.push(['/services/bitrix/', '1С-Битрикс']); if (/wordpress|woocommerce/.test(t)) r.push(['/services/wordpress/', 'WordPress'])
  if (/modx|shop-script|webasyst|opencart|insales/.test(t)) r.push(['/services/cms/', 'другие CMS']); if (/тильд|tilda/.test(t)) r.push(['/services/tilda-migration/', 'перенос с Тильды'])
  if (/архив/.test(t)) r.push(['/services/site-restore/', 'восстановление']); if (/троян|антивирус|ботов|fail2ban|защит/.test(t)) r.push(['/services/site-security/', 'защита'])
  if (/301|перенос|переезд/.test(t)) r.push(['/services/site-migration/', 'перенос']); if (/title|description|h1|карт[аы] сайта|alt/.test(t)) r.push(['/services/seo-audit/', 'SEO-аудит'])
  return r.slice(0, 5) }
const caseImg = (c) => `/assets/cases/${c.img}.jpg`
const hasFile = (f) => existsSync(path.join(ROOT, 'src/assets/cases', f))
// 10.12: longOk (длинный снимок кейса) убран вместе с блоком
const bframe = (c, lazy = true) => `<div class="bf"><div class="bf-bar"><i></i><i></i><i></i><span>${esc(c.domain)}</span></div><img src="${caseImg(c)}" alt="${esc(c.name)}: ${esc(c.industry)}" width="1440" height="900"${lazy ? ' loading="lazy"' : ''} decoding="async"></div>`
const typeTag = (c) => `<span class="cc-t ${c.type}">${CASE_TYPES[c.type]}</span>${c.concept && c.type !== 'concept' ? '<span class="cc-t concept">Концепт</span>' : ''}${c.redesign ? '<span class="cc-t rd">Редизайн</span>' : ''}`
function caseCard(c, cls = '') {
  const nums = (c.metrics || []).slice(0, cls === 'big' ? 4 : cls === 'third' ? 2 : 3)
  return `<a class="cc rv ${cls}" href="/cases/${c.slug}/" data-type="${c.type}"${c.redesign ? ' data-rd="1"' : ''}${c.concept ? ' data-cc="1"' : ''} data-goal="case_${c.slug}">${bframe(c)}
  <div class="cc-b"><div class="cc-m">${typeTag(c)}<span>${esc(c.industry)}</span></div><h3>${esc(c.title)}</h3>${cls === 'third' ? '' : `<p>${esc(c.lead)}</p>`}
  ${nums.length ? `<div class="cc-n">${nums.map(([n, l]) => `<div><b>${esc(n)}</b><span>${esc(l)}</span></div>`).join('')}</div>` : ''}
  <div class="cc-f"><span>Смотреть кейс <span class="arrow">→</span></span><span class="d">${esc(c.domain)}</span></div></div></a>`
}
const revCard = (r) => { const c = CASES.find((x) => x.slug === r.case); return `<figure class="rvw rv${r.scan ? ' has-scan' : ''}${r.wide ? ' wide' : ''}">${r.scan ? `<a class="rvw-scan" href="/assets/cases/review-${r.scan}.jpg" target="_blank" rel="noopener" title="Открыть целиком"><img src="/assets/cases/review-${r.scan}-s.jpg" alt="${esc(r.scanAlt || 'Отзыв: ' + r.who)}" width="${r.wide ? 720 : 360}" height="${Math.round((r.wide ? 720 : 360) * r.scanH / r.scanW)}" loading="lazy"><span>${esc(r.scanLabel || 'Открыть')}</span></a>` : ''}<div class="rvw-b"><blockquote>«${esc(r.text)}»</blockquote><figcaption>${r.photo ? `<img src="/assets/cases/reviews/${r.photo}" alt="" width="48" height="48" loading="lazy">` : ''}<span><b>${esc(r.who)}</b>${esc(r.role || '')}${c ? ` · <a href="/cases/${c.slug}/">${esc(c.domain)}</a>` : ''}${r.date ? `<br>${r.src ? (r.srcUrl ? `<a href="${r.srcUrl}" target="_blank" rel="noopener">${esc(r.src)}</a>` : esc(r.src)) + ', ' : ''}${esc(r.date)}` : ''}</span></figcaption></div></figure>` }   // 28.11: отзывы
const REV_BLOCK = (list) => list.length ? `<section class="px-sec" style="padding-top:0"><div class="px-wrap"><div class="px-hd rv"><div><div class="px-k">Отзывы клиентов</div><h2 class="px-h">Что говорят <em>те, кому мы помогли</em></h2></div><p>Настоящие слова клиентов: со ссылками на их сайты.</p></div><div class="rvws">${list.map(revCard).join('')}</div></div></section>` : ''
const LIVE = CASES.filter((c) => c.type !== 'concept' && !c.demo && !c.own)  // own — свой проект Ника, не клиент
const FEAT = CASES.filter((c) => c.featured).sort((a, b) => a.featured - b.featured)
const featLayout = ['big', '', '', 'third', 'third', 'third', '', '']
const MARQUEE = LIVE.map((c) => `<a href="/cases/${c.slug}/">${esc(c.domain)}</a>`).join('')
const DIRS = [
  ['01', 'Сайты, каталоги и редизайн', 'Корпоративные сайты, b2b-каталоги на тысячи товаров, редизайн устаревших сайтов, личные кабинеты и сервисы с оплатой.', ['1С-Битрикс, WordPress, Shop-Script, любая CMS или свой код', 'Редизайн: новый вид, мобильная версия, скорость', 'Перенос без потери адресов и позиций'], '/services/web-development/'],
  ['02', 'Восстановление и переезд', 'Возвращаем сайты, которые пропали вместе с хостингом: из копии, клона или веб-архива — за часы, а не месяцы.', ['Каталоги на десятки тысяч товаров', 'Без базы данных и без бэкапа', 'Переезд на сервер в России'], '/vosstanovlenie-sajta/'],
  ['03', 'Надёжность и защита', 'Настраиваем сервер там, где уже стоит сайт: фильтр ботов без капчи, копии, запасной сервер, сигнал в Telegram.', ['Защита от парсеров и взлома', 'Копии каждую ночь, проверка восстановления', 'Сопровождение и сторожа'], '/servery/'],
  ['04', 'AI и автоматизация', 'ИИ-помощник на сайте, Telegram-боты, заявки и уведомления, которые доходят до нужного человека сами.', ['Помощник, который отвечает 24/7', 'Бот и сайт: одна система', 'Кабинет заявок со статусами'], '/services/ai/'],
]
const STEPS = [
  ['Разбор задачи', 'Бесплатно. Смотрим сайт, бизнес и цели, задаём неудобные вопросы.'],
  ['Демо на вашем контенте', 'За 2–3 часа показываем первый экран с вашими текстами и фото: решение о проекте принимаете, уже видя результат.', 'hl'],
  ['Договор и этапы', 'Фиксируем объём, сроки и этапы оплаты. Акты и закрывающие документы.'],
  ['Запуск', 'Сохраняем адреса и SEO, проверяем каждую страницу и все ширины экрана.'],
  ['Сопровождение', 'Копии, защита, сторожа и правки: сайт не остаётся без присмотра.'],
]
const home = shell({
  // 12.12 Ник: «title обновить» — под новую главную (цифровая инженерия), без «восстановления» в начале и без «по договору»
  title: 'REBORN LAB — цифровая инженерия бизнеса: разработка сайтов, серверы и автоматизация',
  description: 'Создаём, развиваем и поддерживаем сайты и веб-сервисы на 1С-Битрикс, WordPress и своём коде. Серверы и защита, интеграции, Telegram-боты и ИИ. Кейсы со ссылками на живые проекты.',
  canonical: '/',
  jsonLd: [ORG, { '@context': 'https://schema.org', '@type': 'WebSite', name: 'REBORN LAB', url: SITE.url, inLanguage: 'ru' }],
  body: `
<section class="px-hero" aria-labelledby="h1"><div class="px-wrap px-hero-g">
  <div>
    <!-- 29.11 (Ник: «наше качество — быстрота и качество», «сделай красиво»): плашка-слоган под строкой «REBORN LAB · студия цифровой инженерии» (Ник вернул её) -->
    <div class="px-k">REBORN LAB · студия цифровой инженерии</div>
    <div class="px-fast"><span class="px-fast-i" aria-hidden="true"><svg viewBox="0 0 24 24" width="18" height="18"><circle cx="12" cy="13.5" r="8" fill="none" stroke="currentColor" stroke-width="2"/><path d="M10 2.5h4M12 2.5v3M19 6l1.5-1.5" stroke="currentColor" stroke-width="2" stroke-linecap="round" fill="none"/><path class="px-fast-h" d="M12 13.5V8.5" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></span><span>Первый результат: через <b>2–3 часа</b>, <s>а&nbsp;не&nbsp;через месяц</s></span></div>
    <h1 id="h1">Сайты и системы для компаний, <em>которым нельзя останавливаться</em></h1>
    <p class="lead">Разрабатываем сайты, b2b-каталоги и сервисы на 1С-Битрикс, WordPress и собственном коде. Делаем редизайн устаревших сайтов: новый вид и скорость без потери позиций в поиске. Возвращаем к жизни упавшие проекты за часы, а не месяцы. Защищаем, сопровождаем, автоматизируем.</p>
    <div class="row"><a class="btn btn-acc" href="#contact" data-goal="cta_hero">Обсудить проект <span class="arrow">→</span></a><a class="btn btn-ghost" href="/cases/" data-goal="cta_cases">Смотреть кейсы</a></div>
    <div class="px-trust"><span>Работаем по договору</span><span>Демо до основного договора</span><span>Адреса и SEO сохраняем</span></div>
  </div>
  <div class="px-col" aria-hidden="true">${['vakacademy', 'electricbrakes', 'svobodna'].map((k) => { const c = CASES.find((x) => x.img === k); return `<div class="bf"><div class="bf-bar"><i></i><i></i><i></i><span>${esc(c.domain)}</span></div><img src="${caseImg(c)}" alt="" width="1440" height="900"${k === 'svobodna' ? '' : ' loading="lazy"'}></div>` }).join('')}<div class="phone"><img src="/assets/cases/svoimirzvetov-m.jpg" alt="" width="390" height="844" loading="lazy"></div></div>
</div></section>

<div class="px-wrap"><div class="px-proof rv">
  <div><b>${LIVE.length}</b><span>живых сайтов клиентов: разработаны или возвращены к жизни</span></div>
  <div><b>33 325</b><span>товаров в самом большом каталоге, который мы вернули с нуля</span></div>
  <div><b>2–3 ч</b><span>до первого демо на вашем контенте</span></div>
  <div><b>3 469</b><span>запросов в секунду без ошибок на нашем сервере</span></div>
</div></div>
<div class="px-mq" aria-label="Сайты клиентов"><div class="px-mq-t">${MARQUEE}${MARQUEE}</div></div>

<section class="px-sec" id="cases"><div class="px-wrap">
  <div class="px-hd rv"><div><div class="px-k">Избранные кейсы</div><h2 class="px-h">Работа, за которую <em>не стыдно</em> поставить подпись</h2></div><p>Каждый проект ниже: живой сайт со ссылкой. Открывайте, листайте, проверяйте: адреса, скорость, мобильную версию.</p></div>
  <div class="px-cases">${FEAT.map((c, i) => caseCard(c, featLayout[i] || '')).join('\n')}</div>
  <p style="margin-top:40px" class="rv"><a class="btn btn-ghost" href="/cases/">Все ${CASES.length} проектов <span class="arrow">→</span></a></p>
</div></section>

<section class="px-sec" id="uslugi" style="padding-top:0"><div class="px-wrap">
  <div class="px-hd rv"><div><div class="px-k">Что мы делаем</div><h2 class="px-h">Четыре направления. <em>Одна команда</em> на весь путь</h2></div><p>От разбора задачи до сопровождения: не нужно искать отдельно дизайнера, программиста, сисадмина и SEO-специалиста.</p></div>
  <div class="px-dirs">${DIRS.map(([n, t, d, li, u]) => `<a class="px-dir rv" href="${u}"><span class="no">${n}</span><h3>${t}</h3><p>${d}</p><ul>${li.map((x) => `<li>${x}</li>`).join('')}</ul><span class="go">Подробнее <span class="arrow">→</span></span></a>`).join('')}</div>
  <div class="px-more rv">${SERVICES.map((s) => `<a href="/services/${s.slug}/">${esc(s.title)}</a>`).join('')}</div>
</div></section>

<section class="px-sec" style="padding-top:0"><div class="px-wrap">
  <div class="px-hd rv"><div><div class="px-k">Как мы работаем</div><h2 class="px-h">Вы видите результат <em>до основного договора</em></h2></div><p>Никаких «пакетов» и обещаний на словах. Сначала разбор и демо на вашем контенте, потом договор на весь проект.</p></div>
  <div class="px-steps">${STEPS.map(([b, t, c]) => `<div class="px-step rv${c ? ' ' + c : ''}"><b>${b}</b><p>${t}</p></div>`).join('')}</div>
</div></section>

${REV_BLOCK(REVIEWS.slice(0, 6))}
<section class="px-sec" style="padding-top:0"><div class="px-wrap"><div class="px-ink rv">
  <div><div class="px-k">Официально и прозрачно</div><h2>Договор, акты и <em>ваша собственность</em> на всё</h2><p>Договор, закрывающие документы, оплата по этапам. Код, доступы и данные: ваши с первого дня.</p></div>
  <ul>
    <li><div><b>Договор и этапы оплаты</b><span>объём, сроки и результат каждого этапа: на бумаге</span></div></li>
    <li><div><b>Всё: ваше</b><span>исходный код, админка, доступы к хостингу и домену</span></div></li>
    <li><div><b>Копия перед каждой правкой</b><span>всё, что убрали, лежит отдельно, пока вы не скажете удалить</span></div></li>
    <li><div><b>Сопровождение после запуска</b><span>сторожа, копии, обновления и правки</span></div></li>
  </ul>
</div></div></section>

<section class="px-sec" style="padding-top:0"><div class="px-wrap">
  <div class="px-hd rv"><div><div class="px-k">Лаборатория</div><h2 class="px-h">Свои продукты, <em>которыми пользуются</em> тысячи людей</h2></div><p>Мы не только делаем сайты клиентам: мы строим инструменты для себя и для всех. Так мы проверяем технологии до того, как ставим их вам.</p></div>
  <div class="px-lab">${LAB.map((l) => `<a class="lb rv" href="${l.url}"><div class="bf"><div class="bf-bar"><i></i><i></i><i></i><span>rebornlab.ru${l.url}</span></div><img src="/assets/cases/${l.img}.jpg" alt="${esc(l.name)}" width="1440" height="900" loading="lazy"></div><small>${esc(l.tag)}</small><h3>${esc(l.name)}</h3><p>${esc(l.text)}</p></a>`).join('')}</div>
</div></section>

<section class="sec reel-sec" id="reel" aria-labelledby="reel-h" style="padding-top:0"><div class="wrap reel-wrap">
  <div class="reel-txt">
    <div class="px-k">40 секунд о студии</div>
    <h2 id="reel-h">Вдохнём в ваш сайт <em>вторую жизнь</em></h2>
    <p class="sub">Нажмите на пункт: ролик перемотается к нему.</p>
    <ol class="reel-list">
      <li><button type="button" data-t="6.8"><span>01</span>Первый результат: через 2–3 часа</button></li>
      <li><button type="button" data-t="11"><span>02</span>Серверы, переезд, почта, защита от парсинга, автоматизация</button></li>
      <li><button type="button" data-t="15.4"><span>03</span>Битрикс, WordPress, MODX, Webasyst, Tilda: любой движок</button></li>
      <li><button type="button" data-t="19.8"><span>04</span>Современный дизайн, продуманная логика, свой кабинет</button></li>
      <li><button type="button" data-t="24"><span>05</span>ИИ-помощник продаёт 24/7 и учится на ваших ответах</button></li>
      <li><button type="button" data-t="30.2"><span>06</span>Сайт и Telegram-бот: одна система, заявки сразу вам</button></li>
    </ol>
  </div>
  <div class="reel-phone">
    <video class="reel-v" muted loop playsinline preload="none" poster="/assets/video/reel2-poster.jpg" aria-label="Ролик REBORN LAB" data-src="/assets/video/reel2.mp4"></video>
    <button type="button" class="reel-snd" aria-label="Включить звук">🔈 Со звуком</button>
    <div class="reel-prog"><i></i></div>
  </div>
</div></section>

${POSTS.length ? `<section class="px-sec" style="padding-top:0"><div class="px-wrap">
  <div class="px-hd rv"><div><div class="px-k">Журнал</div><h2 class="px-h">Разборы и кейсы <em>из практики</em></h2></div><p>Пишем о том, что сделали сами: цифры, методика, что пошло не так.</p></div>
  <div class="posts">${POSTS.slice(0, 3).map(postCard).join('')}</div>
  <p style="margin-top:26px" class="rv"><a class="px-link" href="/journal/">Все материалы <span class="arrow">→</span></a></p>
  <div class="sl-logo rv" style="margin-top:40px"><img src="/assets/svoya-liniya-logo.jpg" alt="" width="88" height="88" loading="lazy"></div>
</div></section>` : ''}

<section class="px-sec" id="contact" style="padding-top:0"><div class="px-wrap"><div class="px-final rv">
  <div class="side"><div><div class="px-k">Новый проект</div><h2>Расскажите о задаче: <em>предложим решение</em></h2></div><p>Ответим лично в течение дня. Сначала разберёмся в задаче, потом назовём сроки и стоимость. Демо: до основного договора.</p>
    <div class="px-contact"><a href="https://t.me/${SITE.telegram}" target="_blank" rel="noopener" data-goal="telegram">Telegram <span>@${SITE.telegram}</span></a><a href="https://wa.me/${SITE.whatsapp}" target="_blank" rel="noopener" data-goal="whatsapp">WhatsApp <span>+7 968 030-67-79</span></a><a href="mailto:${SITE.pdEmail}" data-goal="mail">Почта <span>${SITE.pdEmail}</span></a></div></div>
  <div>${leadForm('f-final', 'Обсудить проект', true)}</div>
</div></div></section>`,
})
write('index.html', home)

// ---------- /cases/ ----------
const CASE_LD = { '@context': 'https://schema.org', '@type': 'ItemList', name: 'Кейсы REBORN LAB', itemListElement: CASES.map((c, i) => ({ '@type': 'ListItem', position: i + 1, url: `${SITE.url}/cases/${c.slug}/`, name: c.title })) }
const cnt = (t) => CASES.filter((c) => !t || (t === 'redesign' ? c.redesign : c.type === t || (t === 'concept' && c.concept))).length
write('cases/index.html', shell({
  title: 'Кейсы REBORN LAB — сайты, каталоги и восстановление сайтов со ссылками на проекты',
  description: `${CASES.length} проектов студии: b2b-каталоги на 1С-Битрикс, сервисы с оплатой, восстановление сайтов из веб-архива за часы, лендинги и концепты. С цифрами и ссылками на живые сайты.`,
  canonical: '/cases/', current: '/cases/', jsonLd: [ORG, CASE_LD, crumbsLd([['Главная', '/'], ['Кейсы', '/cases/']])],
  body: `<section class="cs-top"><div class="px-wrap">
  <div class="px-k">Кейсы · ${CASES.length} проектов</div>
  <h1>Проекты, которые <em>работают</em> прямо сейчас</h1>
  <p>Разработка, редизайн, восстановление и концепты. У каждого живого проекта — ссылка: откройте сайт и проверьте сами. Цифры: из наших замеров, без округлений в большую сторону.</p>
  <div class="cs-flt" role="group" aria-label="Фильтр кейсов">${[['', 'Все'], ['build', 'Разработка'], ['concept', 'Концепты']].map(([t, n], i) => `<button type="button" data-f="${t}" aria-pressed="${i ? 'false' : 'true'}">${n}<sup>${cnt(t)}</sup></button>`).join('')}</div>
</div></section>
<section class="px-sec" style="padding-top:10px"><div class="px-wrap"><div class="px-cases" data-cases>${CASES.map((c, i) => caseCard(c, i === 0 ? 'big' : i < 7 ? '' : 'third')).join('\n')}</div></div></section>
${REV_BLOCK(REVIEWS)}
<section class="px-sec" id="contact" style="padding-top:0"><div class="px-wrap"><div class="px-final rv">
  <div class="side"><div><div class="px-k">Ваш проект: следующий</div><h2>Обсудим, каким <em>может стать</em> ваш сайт</h2></div><p>Покажем демо на вашем контенте до основного договора: решите, когда увидите результат.</p></div>
  <div>${leadForm('f-cases', 'Обсудить проект', true)}</div>
</div></div></section>
<script>(function(){var b=document.querySelectorAll('.cs-flt button'),c=document.querySelectorAll('[data-cases] .cc');b.forEach(function(x){x.onclick=function(){b.forEach(function(y){y.setAttribute('aria-pressed',y===x)});var f=x.dataset.f;c.forEach(function(k){k.hidden=!!f&&(f==='redesign'?k.dataset.rd!=='1':k.dataset.type!==f&&!(f==='concept'&&k.dataset.cc==='1'));k.classList.add('in')})}})})();</script>`,
}))
CASES.forEach((c, i) => {
  const nx = CASES[(i + 1) % CASES.length], pv = CASES[(i - 1 + CASES.length) % CASES.length]
  const live = !c.demo && c.type !== 'concept'
  write(`cases/${c.slug}/index.html`, shell({
    title: `${c.name} — кейс REBORN LAB: ${c.title}`.slice(0, 140),
    description: c.lead.slice(0, 200),
    canonical: `/cases/${c.slug}/`, current: '/cases/', image: `/assets/cases/${c.img}.jpg`,
    jsonLd: [ORG, crumbsLd([['Главная', '/'], ['Кейсы', '/cases/'], [c.name, `/cases/${c.slug}/`]]), { '@context': 'https://schema.org', '@type': 'CreativeWork', name: c.title, about: c.industry, url: `${SITE.url}/cases/${c.slug}/`, image: `${SITE.url}/assets/cases/${c.img}.jpg`, creator: { '@type': 'Organization', name: 'REBORN LAB', url: SITE.url } }],
    body: `<section class="cs-hero"><div class="px-wrap">
  <div class="cs-crumbs"><a href="/">Главная</a> / <a href="/cases/">Кейсы</a> / ${esc(c.name)}</div>
  <h1>${esc(c.title)}</h1>
  <div class="cs-meta"><div><span>Клиент</span><b>${esc(c.name)}</b></div><div><span>Отрасль</span><b>${esc(c.industry)}</b></div><div><span>Работа</span><b>${CASE_TYPES[c.type]}${c.redesign ? ' / Редизайн' : ''}${c.concept && c.type !== 'concept' ? ' / Концепт' : ''}</b></div><div><span>${c.concept ? 'Концепт' : live ? 'Сайт' : c.type === 'concept' ? 'Концепт' : 'Наша версия'}</span><b><a href="${c.url}" target="_blank" rel="${c.nofollow ? 'nofollow noopener' : 'noopener'}"${c.nofollow ? ' data-nf' : ''} data-goal="case_open">${esc(c.domain)} ↗</a></b></div></div>
</div></section>
<section><div class="px-wrap"><div class="cs-shot">${bframe(c, false)}${hasFile(`${c.img}-m.jpg`) ? `<div class="phone"><img src="/assets/cases/${c.img}-m.jpg" alt="${esc(c.name)}: мобильная версия" width="390" height="844" loading="lazy"></div>` : ''}</div></div></section>
${(c.also || []).filter((a) => hasFile(`${a.img}.jpg`)).map((a) => `<section class="px-sec" style="padding-bottom:0"><div class="px-wrap"><div class="px-k rv" style="margin-bottom:${a.note ? 10 : 22}px">Второй сайт · ${esc(a.domain)}</div>${a.note ? `<p class="rv" style="max-width:820px;margin:0 0 12px;font-size:17px">${esc(a.note)}</p>` : ''}${a.url ? `<p class="rv cs-also-l" style="margin:0 0 22px;font-size:17px;font-weight:600"><a href="${a.url}" target="_blank" rel="noopener" data-goal="case_open">${esc(a.domain)} ↗</a></p>` : ''}<div class="cs-shot">${bframe({ ...c, ...a })}${hasFile(`${a.img}-m.jpg`) ? `<div class="phone"><img src="/assets/cases/${a.img}-m.jpg" alt="${esc(a.domain)}: мобильная версия" width="390" height="844" loading="lazy"></div>` : ''}</div></div></section>`).join('')}
${(c.concepts || []).filter((a) => hasFile(`${a.img}.jpg`)).map((a, i) => `<section class="px-sec" style="padding-bottom:0"><div class="px-wrap"><div class="px-k rv" style="margin-bottom:10px">Концепт редизайна · ${esc(a.name)}</div>${i === 0 && c.concepts_note ? `<p class="rv" style="max-width:820px;margin:0 0 22px;font-size:17px">${esc(c.concepts_note)}</p>` : ''}<div class="cs-shot">${bframe({ ...c, ...a })}${hasFile(`${a.img}-m.jpg`) ? `<div class="phone"><img src="/assets/cases/${a.img}-m.jpg" alt="${esc(a.name)}: концепт, мобильная версия" width="390" height="844" loading="lazy"></div>` : ''}</div><p class="rv" style="margin-top:18px"><a class="btn btn-ghost" href="${a.url}" target="_blank" rel="noopener" data-goal="case_open">Открыть концепт ${esc(a.name)} ↗</a></p></div></section>`).join('')}
${c.before && hasFile(`${c.before.img}.jpg`) ? `<section class="px-sec" style="padding-bottom:0"><div class="px-wrap"><div class="px-k rv" style="margin-bottom:22px">Было → стало</div><div class="cs-ba rv"><figure><figcaption><b>Было</b> · ${esc(c.before.domain)}</figcaption><div class="bf"><div class="bf-bar"><i></i><i></i><i></i><span>${esc(c.before.domain)}</span></div><img src="/assets/cases/${c.before.img}.jpg" alt="${esc(c.name)}: сайт до нас" width="1440" height="900" loading="lazy"></div></figure><figure><figcaption><b>Стало</b> · ${esc(c.domain)}</figcaption>${bframe(c)}</figure></div>${c.before.note ? `<p class="cs-ba-n">${esc(c.before.note)}</p>` : ''}</div></section>` : ''}
<section class="px-sec" style="padding-bottom:0"><div class="px-wrap"><p class="cs-lead rv">${esc(c.lead)}</p>
${c.metrics?.length ? `<div class="cs-nums rv" style="margin-top:50px">${c.metrics.map(([n, l]) => `<div><b>${esc(n)}</b><span>${esc(l)}</span></div>`).join('')}</div>` : ''}
${(c.figs || []).filter((g) => hasFile(`${g.img}.jpg`)).map((g) => `<figure class="cs-fig rv" style="margin:50px 0 0"><img src="/assets/cases/${g.img}.jpg" alt="${esc(g.alt || g.cap)}" width="${g.w}" height="${g.h}" loading="lazy" style="width:100%;height:auto;border-radius:14px;display:block"><figcaption style="margin-top:12px;font-size:15px;opacity:.75">${esc(g.cap)}</figcaption></figure>`).join('')}</div></section>
<section class="px-sec"><div class="px-wrap cs-g">
  <div class="rv"><h2>Задача</h2><p class="cs-task">${esc(c.task)}</p><h2>Технологии</h2><div class="cs-stack">${c.stack.map((x) => `<span>${esc(x)}</span>`).join('')}</div>
  <p style="margin-top:30px"><a class="btn btn-ghost" href="${c.url}" target="_blank" rel="${c.nofollow ? 'nofollow noopener' : 'noopener'}"${c.nofollow ? ' data-nf' : ''} data-goal="case_open">Открыть ${live ? 'сайт' : 'проект'} ↗</a></p></div>
  <div class="rv"><h2>Что сделали</h2><ol>${c.did.map((d) => `<li>${esc(d)}</li>`).join('')}</ol></div>
</div></section>
${c.tech?.length ? `<section class="px-sec" style="padding-top:0"><div class="px-wrap"><div class="cs-tech rv"><div class="cs-tech-h"><div class="px-k">Под капотом</div><h2>Что сделали <em>технически</em></h2>${caseSvc(c).length ? `<p>Подробнее об услугах: ${caseSvc(c).map(([u, t]) => `<a href="${u}">${t}</a>`).join(' · ')}</p>` : ''}</div><ul>${c.tech.map((t) => `<li>${esc(t)}</li>`).join('')}</ul></div></div></section>` : ''}
${REV_BLOCK(REVIEWS.filter((r) => r.case === c.slug))}
${''/* 10.12 Ник: длинный снимок «Наведите на снимок: страница прокрутится» убран из всех кейсов — плохое качество, бесполезен */}
<section class="px-sec" style="padding-top:0"><div class="px-wrap"><div class="px-final rv">
  <div class="side"><div><div class="px-k">Похожая задача?</div><h2>Сделаем так же: <em>для вас</em></h2></div><p>Опишите задачу: ответим лично в течение дня и покажем демо до основного договора.</p></div>
  <div>${leadForm('f-case', 'Обсудить проект', true)}</div>
</div></div></section>
<section class="px-sec" style="padding-top:0"><div class="px-wrap"><div class="px-k" style="margin-bottom:22px">Другие кейсы</div><div class="px-cases">${[pv, nx].map((x) => caseCard(x)).join('')}</div></div></section>`,
  }))
})

// ---------- /instrumenty/ — бесплатные инструменты (с главной и меню убраны 28.11) ----------
const TOOLS = [
  ['/monitoring-saitov/', 'Проверка сайта без VPN', 'Открывается ли сайт в России и из-за рубежа, хостинг, сертификат, домен, почта: и как исправить ошибку.'],
  ['https://t.me/rebornlab_bot', 'Бот мониторинга в Telegram', 'Следит за сайтами и серверами на любом хостинге и пишет, когда сайт упал или заработал. Бесплатно.'],
  ['/hosting/', 'Мониторинг хостингов', 'Какой хостинг не работает сейчас: панели, DNS и сайты клиентов 27 хостингов.'],
  ['/hosting/reyting/', 'Рейтинг хостингов по надёжности', 'Место — по нашим замерам за неделю: сбои панели и DNS, самый долгий сбой.'],
  ['/beget/', 'Статус Beget', 'Живые замеры восстановления: серверы, сайты, графики.'],
  ['/beget/server/', 'Мониторинг серверов Beget по IP', 'Включён ли сервер, имя сервера, соседи по сети.'],
  ['/beget/vosstanovit/', 'Можно ли восстановить сайт', 'Что сохранилось в веб-архиве и Яндекс Картинках.'],
]
write('instrumenty/index.html', shell({
  title: 'Бесплатные инструменты REBORN LAB — проверка сайта, мониторинг хостингов, бот',
  description: 'Проверка сайта без VPN, бот мониторинга в Telegram, мониторинг 27 хостингов, статус Beget, проверка восстановления из веб-архива. Бесплатно и без рекламы.',
  canonical: '/instrumenty/', current: '/instrumenty/', jsonLd: [ORG, crumbsLd([['Главная', '/'], ['Инструменты', '/instrumenty/']])],
  body: `<section class="cs-top"><div class="px-wrap"><div class="px-k">Лаборатория</div><h1>Бесплатные <em>инструменты</em></h1><p>Сделали для себя: открыли для всех. Без рекламы и регистрации.</p></div></section>
<section class="px-sec" style="padding-top:10px"><div class="px-wrap"><div class="px-dirs" style="grid-template-columns:repeat(2,1fr)">${TOOLS.map(([u, t, d], i) => `<a class="px-dir rv" href="${u}"${u.startsWith('http') ? ' target="_blank" rel="noopener"' : ''} style="min-height:0;${i % 2 ? '' : 'padding-left:0;border-left:0;'}${i > 1 ? 'border-top:1px solid var(--line);' : ''}"><span class="no">${String(i + 1).padStart(2, '0')}</span><h3 style="margin-top:8px">${t}</h3><p>${d}</p><span class="go">Открыть <span class="arrow">→</span></span></a>`).join('')}</div></div></section>`,
}))

// ---------- SERVICES ----------
// 05.12.2026 (Ник: «страницы под каждую услугу, как Хабр и vc.ru, без ИИ-штампов; в меню не ставить — подвал, карта сайта, хаб»):
// статьи-услуги — content/services/<slug>.md (front matter: slug, title, description, h1, lead, crumb, group, related, card);
// в конце md — «## Частые вопросы» и «### вопрос» → видимый блок вопросов + FAQPage. Обложка — src/assets/services/<slug>.jpg (drafts/svc-covers.mjs).
const SDIR = path.join(ROOT, 'content', 'services')
const plain = (s) => String(s || '').replace(/```[\s\S]*?```/g, ' ').replace(/!\[[^\]]*\]\([^)]*\)/g, ' ').replace(/\[([^\]]+)\]\([^)]+\)/g, '$1').replace(/[*`>#|]/g, '').replace(/\s+/g, ' ').trim()
const SVC = (existsSync(SDIR) ? readdirSync(SDIR).filter((f) => f.endsWith('.md')) : []).map((f) => {
  const { meta, body } = frontMatter(readFileSync(path.join(SDIR, f), 'utf8'))
  const slug = meta.slug || f.replace(/\.md$/, '')
  const [main, faqSrc = ''] = body.split(/\n## Частые вопросы\s*\n/)
  const faq = parseFaq(faqSrc)
  const imgF = path.join(ROOT, 'src/assets/services', slug + '.jpg')
  const img = existsSync(imgF) ? `/assets/services/${slug}.jpg?v=${createHash('md5').update(readFileSync(imgF)).digest('hex').slice(0, 8)}` : ''
  const toc = [...main.matchAll(/^## (.+)$/gm)].map((m) => m[1].trim())
  return { ...meta, slug, main, faq, img, toc, related: (meta.related || '').split(',').map((x) => x.trim()).filter(Boolean), chars: plain(body).length }
}).filter((p) => p.draft !== 'true')   // 05.12: md есть и для старых услуг — тогда страница собирается из md, адрес прежний
const SVC_NEW = SVC.filter((p) => !SERVICES.some((x) => x.slug === p.slug))   // новые адреса (старые slug уже есть в SERVICES)
// единый справочник всех услуг для хаба, подвала, «смежных» и карты сайта: [slug-или-адрес, название, коротко]
const SVC_CARD = { bitrix: 'Разработка, поддержка, перенос, сервер', wordpress: 'Своя тема, починка, скорость, обновления', cms: 'MODX, Shop-Script, OpenCart, InSales', 'tilda-migration': 'Тот же дизайн без конструктора', 'site-migration': 'На другой хостинг без простоя', 'seo-audit': 'Находим ошибки и сами исправляем', support: 'Разовые задачи и сопровождение', backup: 'Копии вне хостинга с проверкой', 'site-security': 'Лечение от вирусов, защита от взлома' }
const SVC_ALL = {
  ...Object.fromEntries(SERVICES.map((s) => [s.slug, [`/services/${s.slug}/`, s.title, s.short]])),
  ...Object.fromEntries(SVC.map((p) => [p.slug, [`/services/${p.slug}/`, p.crumb || p.title, p.card || SVC_CARD[p.slug] || '']])),
  'site-restore': ['/vosstanovlenie-sajta/', 'Восстановление сайта', 'После сбоя хостинга, из копии или веб-архива'],
  servery: ['/servery/', 'Серверы и защита', 'VPS и облако: настройка, защита, копии'],
  monitoring: ['/monitoring-saitov/', 'Проверка и мониторинг сайта', 'Открывается ли сайт и что с ним сейчас'],
}
const HUB_GROUPS = [
  ['01', 'Сайты и движки', 'Делаем новые сайты и доводим до ума старые: на том движке, который вам удобен.', ['redesign', 'site-optimization', 'php-update', 'web-development', 'bitrix', 'wordpress', 'cms', 'tilda-migration', 'design']],
  ['02', 'Перенос, серверы, восстановление', 'Переезд без простоя, сервер под ваш сайт, возвращение сайта после сбоя.', ['site-migration', 'servery', 'site-restore', 'site-fix']],
  ['03', 'Поддержка и защита', 'Чтобы сайт работал каждый день: обновления, копии, мониторинг, лечение.', ['support', 'backup', 'site-security', 'spam-protection', 'monitoring']],
  ['04', 'Поиск', 'Почему сайт не растёт в Яндексе: находим и исправляем сами.', ['seo-audit']],
  ['05', 'Автоматизация и AI', 'Заявки, боты и помощники, которые снимают рутину.', ['automation', 'telegram-bots', 'ai']],
]
const svLink = (k) => { const x = SVC_ALL[k]; return x ? `<a class="svh-i" href="${x[0]}"><b>${esc(x[1])}</b>${x[2] ? `<i>${esc(x[2])}</i>` : ''}<span class="arrow">→</span></a>` : '' }
write('services/index.html', shell({
  title: 'Услуги REBORN LAB — сайты на Битриксе и WordPress, перенос, серверы, поддержка',
  description: 'Разработка и поддержка сайтов на 1С-Битрикс, WordPress и других движках, перенос с Тильды и между хостингами, серверы, резервные копии, лечение от вирусов, SEO-аудит.',
  canonical: '/services/', current: '/services/',
  jsonLd: [crumbsLd([['Главная', '/'], ['Услуги', '/services/']]), { '@context': 'https://schema.org', '@type': 'ItemList', name: 'Услуги REBORN LAB', itemListElement: HUB_GROUPS.flatMap((g) => g[3]).filter((k) => SVC_ALL[k]).map((k, i) => ({ '@type': 'ListItem', position: i + 1, name: SVC_ALL[k][1], url: SITE.url + SVC_ALL[k][0] })) }],
  body: `<div class="wrap page-hd">${crumbs([['Главная', '/'], ['Услуги', '']])}<h1>Технические <em>решения</em> для сайтов и бизнеса</h1><p class="sub">Разрабатываем сайты, переносим их между хостингами и движками, настраиваем серверы и берём сайты на поддержку. Выберите, что болит, или просто опишите задачу.</p><p style="margin-top:22px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-acc" href="#task" data-goal="cta_services">Обсудить задачу <span class="arrow">→</span></a><a class="btn" href="/cases/">Кейсы</a></p></div>
  <section class="sec" style="padding-top:10px"><div class="wrap"><div class="svh">${HUB_GROUPS.map(([n, t, d, ks]) => `<div class="svh-g rv"><div class="svh-h"><span class="no">${n}</span><h2>${esc(t)}</h2><p>${esc(d)}</p></div><div class="svh-l">${ks.map(svLink).join('')}</div></div>`).join('')}</div></div></section>
  <section class="sec" style="padding-top:0"><div class="wrap"><div class="sv-flow rv"><div class="kicker" style="margin-bottom:14px">Как организована работа</div><ol>
    <li><b>Разбор задачи</b><span>смотрим сайт или сервер и пишем, что и в каком порядке делать</span></li>
    <li><b>Демо или план</b><span>для редизайна, демо на ваших материалах, для техники, план работ</span></li>
    <li><b>Делаем по договору</b><span>копия перед каждой правкой, этапы и акты</span></li>
    <li><b>Сопровождаем</b><span>обновления, копии, мониторинг: если нужно</span></li></ol></div></div></section>
  <section class="sec" style="padding-top:0"><div class="wrap"><div class="sec-hd rv"><div><div class="kicker">Свои инструменты</div><h2>Сначала проверяем <em>на себе</em></h2></div><p><a href="/instrumenty/">Все инструменты →</a></p></div>
  <div class="svh-tools rv"><a href="/monitoring-saitov/"><b>Проверка сайта</b><span>Открывается ли сайт в России и из-за рубежа, хостинг, сертификат, домен, почта.</span></a><a href="https://t.me/rebornlab_bot" target="_blank" rel="noopener"><b>Бот мониторинга @rebornlab_bot</b><span>Пока сайт лежит: проверяет каждые 10 минут, работающий: раз в 3 часа, сервер по IP: каждые 5 минут. Пишет в Telegram.</span></a><a href="/hosting/"><b>Мониторинг хостингов</b><span>Какой хостинг сейчас не работает: панели, DNS и сайты клиентов.</span></a></div></div></section>
  <section class="sec" id="task" style="padding-top:0"><div class="wrap"><div class="final-box rv"><h2 style="font-size:clamp(30px,4vw,52px)">Опишите задачу: <em>ответим письменно</em></h2>${leadForm('f-svc', 'Отправить заявку', true)}</div></div></section>`,
}))
// 05.12 (Ник: «редизайн — до кейсов пустыри, сделай круто»): шторка «было ↔ стало» в первом экране — front matter ba: sosny,teadaze (кейсы с полем before)
const svcBA = (p) => { const cs = (p.ba || '').split(',').map((x) => CASES.find((c) => c.slug === x.trim() && c.before)).filter(Boolean); if (!cs.length) return ''
  const live = CASES.filter((c) => c.redesign && c.type !== 'concept').length
  return `<div class="sba-r"><div class="sba" data-ba>${cs.map((c, i) => `<div class="sba-pane"${i ? ' hidden' : ''} data-pane="${i}"><div class="sba-bar"><i></i><i></i><i></i><span class="sba-url" data-u0="${esc(c.before.domain)}" data-u1="${esc(c.domain)}">${esc(c.before.domain)}</span></div><div class="sba-view" style="--x:50%"><img class="sba-after" src="/assets/cases/${c.img}.jpg" alt="${esc(c.name)}: после редизайна" width="1440" height="900"${i ? ' loading="lazy"' : ''}><div class="sba-before"><img src="/assets/cases/${c.before.img}.jpg" alt="${esc(c.name)}: как было" width="1440" height="900"${i ? ' loading="lazy"' : ''}></div><div class="sba-h" aria-hidden="true"><span>‹ ›</span></div><b class="sba-lb l">Было</b><b class="sba-lb r">Стало</b></div></div>`).join('')}
  <div class="sba-tabs">${cs.map((c, i) => `<button type="button" class="${i ? '' : 'on'}" data-tab="${i}">${esc(c.name)}</button>`).join('')}<a href="/cases/${cs[0].slug}/" data-case-link>Смотреть кейс →</a></div></div>
  <div class="sba-facts"><div><b>${live}</b><span>живых сайтов в кейсах: редизайн</span></div><div><b>2–3 ч</b><span>до первого демо на ваших материалах</span></div><div><b>301</b><span>для каждого адреса, который меняется</span></div></div></div>
  <script>(function(){var r=document.querySelector('[data-ba]');if(!r)return;var cs=${JSON.stringify(cs.map((c) => '/cases/' + c.slug + '/'))};
  function bind(v){var u=v.parentNode.querySelector('.sba-url'),drag=false;function set(x){var b=v.getBoundingClientRect();var p=Math.max(0,Math.min(100,(x-b.left)/b.width*100));v.style.setProperty('--x',p+'%');u.textContent=p<50?u.dataset.u1:u.dataset.u0}
  v.addEventListener('pointerdown',function(e){drag=true;v.setPointerCapture(e.pointerId);set(e.clientX)});v.addEventListener('pointermove',function(e){if(drag)set(e.clientX)});v.addEventListener('pointerup',function(){drag=false});
  var t0=null;function sweep(ts){if(drag)return;if(!t0)t0=ts;var k=(ts-t0)/2600;if(k>1){v.style.setProperty('--x','50%');return}var p=50+40*Math.sin(k*Math.PI*2)*(1-k*.3);v.style.setProperty('--x',p+'%');requestAnimationFrame(sweep)}
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){io.disconnect();t0=null;setTimeout(function(){requestAnimationFrame(sweep)},500)}});io.observe(v)}}
  r.querySelectorAll('.sba-view').forEach(bind);
  r.querySelectorAll('[data-tab]').forEach(function(b){b.onclick=function(){var i=+b.dataset.tab;r.querySelectorAll('[data-pane]').forEach(function(p){p.hidden=+p.dataset.pane!==i});r.querySelectorAll('[data-tab]').forEach(function(x){x.classList.toggle('on',x===b)});r.querySelector('[data-case-link]').href=cs[i]}});})();</script>` }
const SVC_GROUP_NAME = { dev: 'Сайты и движки', infra: 'Перенос и серверы', support: 'Поддержка и защита', seo: 'Поиск', auto: 'Автоматизация и AI' }
// 05.12: ролик на странице услуги — front matter video: <имя> → /assets/video/<имя>.mp4 + -poster.jpg; video_marks: 0:Подпись|6.5:Подпись… (перемотка)
const svcReel = (p) => { if (!p.video || !existsSync(path.join(ROOT, 'src/assets/video', p.video + '.mp4'))) return ''; const marks = (p.video_marks || '').split('|').map((x) => { const i = x.indexOf(':'); return i > 0 ? [x.slice(0, i), x.slice(i + 1)] : null }).filter(Boolean)
  return `<section class="sec reel-sec" id="reel" aria-labelledby="reel-h" style="padding-top:10px"><div class="wrap reel-wrap"><div class="reel-txt"><div class="px-k">${esc(p.video_k || 'Ролик за полминуты')}</div><h2 id="reel-h">${esc(p.video_h || p.crumb || p.title).replace(/\*([^*]+)\*/g, '<em>$1</em>')}</h2>${marks.length ? `<p class="sub">Нажмите на пункт: ролик перемотается к нему.</p><ol class="reel-list">${marks.map(([t, x], i) => `<li><button type="button" data-t="${esc(t)}"><span>${String(i + 1).padStart(2, '0')}</span>${esc(x.trim())}</button></li>`).join('')}</ol>` : ''}</div>
  <div class="reel-phone"><video class="reel-v" muted loop playsinline preload="none" poster="/assets/video/${p.video}-poster.jpg" aria-label="${esc(p.video_h || p.crumb || p.title).replace(/\*/g, '')}" data-src="/assets/video/${p.video}.mp4"></video><button type="button" class="reel-snd" aria-label="Включить звук">🔈 Со звуком</button><div class="reel-prog"><i></i></div></div></div></section>` }
for (const p of SVC) {
  const rel = p.related.filter((k) => SVC_ALL[k] && k !== p.slug)
  const h1 = p.h1 ? esc(p.h1).replace(/\*([^*]+)\*/g, '<em>$1</em>') : esc(p.title)
  write(`services/${p.slug}/index.html`, shell({
    title: `${p.title} | REBORN LAB`, description: p.description,
    canonical: `/services/${p.slug}/`, current: '/services/', ...(p.img ? { image: p.img } : {}),
    jsonLd: [crumbsLd([['Главная', '/'], ['Услуги', '/services/'], [p.crumb || p.title, `/services/${p.slug}/`]]),
      { '@context': 'https://schema.org', '@type': 'Service', name: p.crumb || p.title, description: p.description, serviceType: p.crumb || p.title, areaServed: 'RU', url: `${SITE.url}/services/${p.slug}/`, provider: { '@type': 'Organization', name: 'REBORN LAB', url: SITE.url }, ...(p.img ? { image: SITE.url + p.img.split('?')[0] } : {}) },
      ...(p.faq.length ? [{ '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: p.faq.map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: plain(a) } })) }] : [])],
    body: `<article><div class="wrap page-hd${p.ba ? ' sba-hero' : ''}">${p.ba ? '<div class="sba-l">' : ''}${crumbs([['Главная', '/'], ['Услуги', '/services/'], [p.crumb || p.title, '']])}<div class="kicker" style="margin-top:18px">${esc(SVC_GROUP_NAME[p.group] || 'Услуги')} · ${Math.max(3, Math.round(p.chars / 1100))} мин чтения</div><h1 style="max-width:22ch">${h1}</h1><p class="sub">${esc(p.lead || p.description)}</p><p style="margin-top:22px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-acc" href="#task" data-goal="cta_service">Обсудить задачу <span class="arrow">→</span></a>${p.cta_url ? `<a class="btn" href="${p.cta_url}">${esc(p.cta_text || 'Подробнее')}</a>` : ''}<a class="btn" href="/services/">Все услуги</a></p>${p.ba ? '</div>' + svcBA(p) : ''}</div>${svcReel(p)}
    <div class="wrap"><div class="prose">${p.toc.length > 2 ? `<nav class="svc-toc" aria-label="Содержание"><b>Содержание</b><ol>${p.toc.map((t) => `<li><a href="#${slugify(t)}">${esc(t.replace(/\*/g, ''))}</a></li>`).join('')}${p.faq.length ? '<li><a href="#voprosy">Частые вопросы</a></li>' : ''}</ol></nav>` : ''}${md(p.main)}${p.img ? `<figure class="svc-fig"><img src="${p.img}" alt="${esc(p.crumb || p.title)}" width="1200" height="675" loading="lazy"></figure>` : ''}
    ${p.cases ? `</div></div><section class="px-sec" style="padding:30px 0 10px"><div class="px-wrap"><div class="sec-hd rv"><div><div class="kicker">Примеры</div><h2>Как было: <em>как стало</em></h2></div><p><a href="/cases/">Все кейсы →</a></p></div><div class="px-cases">${CASES.filter((c) => (p.cases.includes(',') ? p.cases.split(',').map((x) => x.trim()).includes(c.slug) : p.cases === 'redesign' ? c.redesign : c.type === p.cases) && c.type !== 'concept').slice(0, 6).map((c) => caseCard(c, 'third')).join('')}</div></div></section><div class="wrap"><div class="prose">` : ''}${faqHtml(p.faq)}</div></div></article>
    ${rel.length ? `<section class="sec" style="padding-top:20px"><div class="wrap"><div class="kicker rv" style="margin-bottom:14px">Смежные услуги</div><div class="svh-l svh-rel rv">${rel.map(svLink).join('')}</div></div></section>` : ''}
    <section class="sec" id="task" style="padding-top:0"><div class="wrap"><div class="final-box rv"><h2 style="font-size:clamp(30px,4vw,52px)">Расскажите, <em>что случилось</em></h2><p class="sub" style="margin:-6px 0 18px">Адрес сайта или сервера и пара слов о задаче: этого достаточно, чтобы начать.</p>${leadForm('f-' + p.slug, 'Отправить заявку', true)}</div></div></section>`,
  }))
}
for (const s of SERVICES) {
  if (SVC.some((p) => p.slug === s.slug)) continue   // 05.12: переписана статьёй в content/services/
  const proofs = []   // 05.11: проекты не показываем
  const x = SERVICE_SEO[s.slug] || {}
  const faq = [...(x.faq || []), ...s.faq]
  const offers = (x.terms || []).map(([n, v]) => [n, (v.match(/^([\d ]+) ₽/) || [])[1]]).filter(([, p]) => p).map(([n, p]) => ({ '@type': 'Offer', name: n, price: p.replace(/ /g, ''), priceCurrency: 'RUB' }))
  const related = (x.related || []).map((k) => SERVICES.find((z) => z.slug === k)).filter(Boolean)
  const ctaTop = s.slug === 'site-fix' ? '<a class="btn btn-acc" href="#task" data-goal="cta_service">Обсудить задачу <span class="arrow">→</span></a>'
    : s.slug === 'redesign' ? '<a class="btn btn-acc" href="#task" data-goal="cta_service_demo">Заказать демо редизайна <span class="arrow">→</span></a>'
    : s.slug === 'site-restore' ? '<a class="btn btn-acc" href="/vosstanovlenie-sajta/" data-goal="cta_restore_tarify">Восстановление любых сайтов · демо за 2–3 часа <span class="arrow">→</span></a> <a class="btn" href="#task" data-goal="cta_service">Обсудить задачу</a>'
    : '<a class="btn btn-acc" href="#task" data-goal="cta_service">Обсудить задачу <span class="arrow">→</span></a>'
  write(`services/${s.slug}/index.html`, shell({
    title: x.title ? `${x.title} | REBORN LAB` : `${s.seoTitle} — REBORN LAB`,
    description: x.description || s.lead,
    canonical: `/services/${s.slug}/`, current: '/services/',
    jsonLd: [crumbsLd([['Главная', '/'], ['Услуги', '/services/'], [s.title, `/services/${s.slug}/`]]),
      { '@context': 'https://schema.org', '@type': 'Service', name: s.seoTitle, description: x.description || s.lead, provider: { '@type': 'Organization', name: 'REBORN LAB', url: SITE.url },
        areaServed: 'RU', serviceType: s.title, url: `${SITE.url}/services/${s.slug}/`, ...(offers.length ? { offers } : {}) },
      { '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: faq.map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } })) }],
    body: `<div class="wrap page-hd">${crumbs([['Главная', '/'], ['Услуги', '/services/'], [s.title, '']])}<div class="kicker sv-k" style="margin-top:18px">${svIcon(s)} ${s.code} · ${esc(s.short)}</div><h1>${esc(s.seoTitle)}</h1><p class="sub">${esc(s.lead)}</p>${svPains(s).replace('sv-pain', 'sv-pain big')}<p style="margin-top:26px;display:flex;gap:12px;flex-wrap:wrap">${ctaTop}</p></div>
    ${x.about ? `<section class="sec" style="padding-top:20px"><div class="wrap" style="max-width:860px"><h2 class="rv" style="font-size:clamp(26px,3.2vw,38px)">${esc(x.h2)}</h2>${x.about.map((t) => `<p class="rv sv-p">${esc(t)}</p>`).join('')}</div></section>` : ''}
    ${x.included ? `<section class="sec" style="padding-top:0"><div class="wrap"><div class="sec-hd rv"><div><div class="kicker">Что входит</div><h2>${esc(s.title)}: <em>что мы делаем</em></h2></div></div>
      <div class="sv-inc">${x.included.map(([t, d]) => `<div class="rv"><b>${esc(t)}</b>${d ? `<span>${esc(d)}</span>` : ''}</div>`).join('')}</div></div></section>`
      : `<section class="sec" style="padding-top:30px"><div class="wrap"><div class="kicker rv">Что входит</div><div class="wants rv">${s.items.map((i) => `<span>${esc(i)}</span>`).join('')}</div></div></section>`}
    ${x.steps ? `<section class="sec" style="padding-top:0"><div class="wrap"><div class="sv-flow rv"><div class="kicker" style="margin-bottom:14px">Как работаем</div><ol style="grid-template-columns:repeat(${x.steps.length},1fr)">${x.steps.map(([t, d]) => `<li><b>${esc(t)}</b><span>${esc(d)}</span></li>`).join('')}</ol></div></div></section>` : ''}
    ${x.terms ? `<section class="sec" style="padding-top:0"><div class="wrap" style="max-width:860px"><div class="kicker rv">Сроки и стоимость</div><div class="sv-terms rv">${x.terms.map(([n, v]) => `<div><span>${esc(n)}</span><b>${esc(v)}</b></div>`).join('')}</div></div></section>` : ''}
    ${s.slug === 'redesign' ? `<section class="px-sec" style="padding-top:0"><div class="px-wrap"><div class="sec-hd rv"><div><div class="kicker">Примеры редизайна</div><h2>Как было: <em>как стало</em></h2></div><p><a href="/cases/">Все кейсы →</a></p></div><div class="px-cases">${CASES.filter((c) => c.redesign && c.type !== 'concept').slice(0, 6).map((c) => caseCard(c, 'third')).join('')}</div></div></section>` : ''}
    ${proofs.length ? `<section class="sec" style="padding-top:0"><div class="wrap"><div class="sec-hd rv"><div><div class="kicker">Доказательства</div><h2>Как мы это <em>уже делали</em></h2></div></div><div class="grid-proj">${proofs.map((p) => projCard(p)).join('')}</div></div></section>` : ''}
    <section class="sec" style="padding-top:0"><div class="wrap" style="max-width:860px"><div class="kicker rv">Частые вопросы</div><div class="faq rv">${faq.map(([q, a]) => `<details><summary>${esc(q)}</summary><p>${esc(a)}</p></details>`).join('')}</div></div></section>
    ${related.length ? `<section class="sec" style="padding-top:0"><div class="wrap"><div class="kicker rv" style="margin-bottom:14px">Ещё может пригодиться</div><div class="sv-rel">${related.map((r) => `<a class="rv" href="/services/${r.slug}/">${svIcon(r)}<span><b>${esc(r.title)}</b><i>${esc(r.short)}</i></span></a>`).join('')}</div></div></section>` : ''}
    <section class="sec" id="task" style="padding-top:0"><div class="wrap"><div class="final-box rv"><h2 style="font-size:clamp(30px,4vw,52px)">Расскажите, <em>что нужно</em></h2>${leadForm('f-' + s.slug)}</div></div></section>`,
  }))
}

// ---------- ПРОВЕРКА САЙТА — закрыта 05.11.2026 (Ник: «отключи вообще и удали с сайта»), лендинг убран ----------

// ---------- PROJECTS — убраны 05.11.2026 ----------

// ---------- JOURNAL ----------
// 05.12.2026 (Ник: «давай»): автор статей — человек со своей страницей (E-E-A-T), а не только студия
const AUTHOR = { '@type': 'Person', '@id': `${SITE.url}/about/#nick`, name: 'Николай Чечельницкий', jobTitle: 'Основатель REBORN LAB', url: `${SITE.url}/about/`, image: `${SITE.url}/assets/nick.jpg`, worksFor: { '@type': 'Organization', name: 'REBORN LAB', url: SITE.url }, sameAs: ['https://t.me/Reborn_Lab'] }
write('journal/index.html', shell({
  title: 'Журнал REBORN LAB — AI, автоматизация, сайты, SEO и GEO',
  description: 'Практические разборы: как автоматизировать заявки, внедрить AI, сделать сайт, который продаёт, и попасть в ответы AI-поисковиков. Без воды.',
  canonical: '/journal/', current: '/journal/',
  jsonLd: [crumbsLd([['Главная', '/'], ['Журнал', '/journal/']])],
  body: `<div class="wrap page-hd">${crumbs([['Главная', '/'], ['Журнал', '/journal/']])}<div class="kicker" style="margin-top:18px">Lab notes</div><h1>Журнал <span style="color:var(--acc)">лаборатории</span></h1><p class="sub">Разборы, кейсы и инструкции: то, что сами применяем в проектах.</p></div>
  <div class="wrap"><h2 style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">Все статьи</h2><div class="posts" id="jr-posts" data-step="15">${POSTS.map(postCard).join('') || '<p class="muted">Скоро здесь появятся первые материалы.</p>'}</div>${POSTS.length > 15 ? `<p style="text-align:center;margin:30px 0 0"><button class="btn" id="jr-more" type="button">Показать ещё <span class="arrow">↓</span></button></p>` : ''}</div>
  <section class="sec"><div class="wrap"><div class="final-box rv"><h2 style="font-size:clamp(30px,4vw,52px)">Сайт не открывается или нужен новый? <em>Поможем.</em></h2>${leadForm('f-jr')}</div></div></section>`,
}))
for (const p of POSTS) {
  const related = POSTS.filter((x) => x.slug !== p.slug).sort((a, b) => (a.category === p.category ? -1 : 0) - (b.category === p.category ? -1 : 0)).slice(0, 3)
  write(`journal/${p.slug}/index.html`, shell({
    title: `${p.title} — REBORN LAB`,
    description: p.description,
    canonical: `/journal/${p.slug}/`, current: '/journal/', ogType: 'article', ...(p.image ? { image: p.image } : {}),
    jsonLd: [crumbsLd([['Главная', '/'], ['Журнал', '/journal/'], [p.title, `/journal/${p.slug}/`]]),
      { '@context': 'https://schema.org', '@type': 'Article', headline: p.title, description: p.description, datePublished: isoDT(p), dateModified: p.updated || isoDT(p), inLanguage: 'ru', author: AUTHOR, publisher: { '@type': 'Organization', name: 'REBORN LAB', logo: { '@type': 'ImageObject', url: SITE.url + '/assets/logo.png' } }, mainEntityOfPage: SITE.url + `/journal/${p.slug}/`, image: SITE.url + (p.image || '/assets/og.jpg'), articleSection: JOURNAL_CATEGORIES[p.category] || p.category, wordCount: p.words },
      ...(p.faq?.length ? [{ '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: p.faq.map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a.replace(/```[\s\S]*?```/g, ' ').replace(/[*`>#|]/g, '').replace(/\[([^\]]+)\]\([^)]+\)/g, '$1').replace(/\s+/g, ' ').trim() } })) }] : [])],
    body: `<article><div class="wrap page-hd">${crumbs([['Главная', '/'], ['Журнал', '/journal/'], [p.title, '']])}<div class="kicker" style="margin-top:18px">${esc(JOURNAL_CATEGORIES[p.category] || p.category)} · ${ruDT(p)} · ${Math.max(1, Math.round(p.words / 180))} мин</div><h1 style="max-width:20ch">${p.h1 ? esc(p.h1).replace(/\*([^*]+)\*/g, '<span style="color:var(--acc)">$1</span>') : esc(p.title)}</h1><p class="sub">${esc(p.description)}</p><p style="margin:12px 0 0;font-size:14px;color:var(--muted,#667)">Автор: <a href="/about/" rel="author">Николай Чечельницкий</a>, основатель REBORN LAB${p.updated ? ` · обновлено ${String(p.updated).slice(0,10).split('-').reverse().join('.')}` : ''}<br>Текст подготовлен с помощью ИИ и проверен человеком</p>${p.image ? `<img src="${p.image}" alt="${esc(p.title)}" width="1200" height="630" style="display:block;width:100%;max-width:900px;height:auto;border-radius:16px;margin-top:22px">` : ''}</div>
    <div class="wrap"><div class="prose">${''/* 11.12.2026 (Ник): плашка «Ждёте свой сайт на Бегет?» убрана */}${p.html}${SHARE_COMMENTS(p)}</div></div></article>
    <section class="sec"><div class="wrap"><div class="final-box rv"><div class="kicker">${esc(p.cta_kicker || 'Восстановление и создание сайтов')}</div><h2 style="font-size:clamp(30px,4vw,52px)">${p.cta_title ? esc(p.cta_title).replace(/\*([^*]+)\*/g, '<em>$1</em>') : 'Нужно вернуть сайт или сделать новый? <em>Сделаем быстро.</em>'}</h2>${leadForm('f-post', undefined, false, p.cta_lead || '')}</div></div></section>
    ${related.length ? `<section class="sec" style="padding-top:0"><div class="wrap"><div class="kicker rv">Читайте также</div><div class="posts" style="margin-top:18px">${related.map(postCard).join('')}</div></div></section>` : ''}`,
  }))
}

// ---------- ABOUT / CONTACT ----------
write('about/index.html', shell({   // 11.11.2026 ночь: v3 — знакомство с человеком (концепция ChatGPT, одобрена Ником), факты и кейсы коротко
  title: 'О студии REBORN LAB — разработка, восстановление и защита сайтов для бизнеса',   // 28.11 (Ник: «идти в сторону компании»)
  description: 'REBORN LAB — студия цифровой инженерии: сайты и каталоги на 1С-Битрикс и WordPress, восстановление сайтов за часы, серверы и защита, AI. Работаем по договору, основатель: Николай Чечельницкий, в интернет-проектах с 2011 года.',
  canonical: '/about/', current: '/about/',
  jsonLd: [ORG, crumbsLd([['Главная', '/'], ['О студии', '/about/']]), { '@context': 'https://schema.org', ...AUTHOR }],
  body: `<div class="wrap page-hd">${crumbs([['Главная', '/'], ['О студии', '']])}<h1>REBORN LAB: студия, которая <em>доводит до результата</em></h1><p class="sub">Мы делаем и возвращаем к жизни сайты, каталоги и сервисы для бизнеса: от разбора задачи до сопровождения после запуска. Разработка, дизайн, серверы и автоматизация: в одних руках, без цепочки подрядчиков.</p></div>
  <div class="px-wrap" style="margin:10px auto 50px"><div class="px-proof rv"><div><b>${LIVE.length}</b><span>живых сайтов клиентов</span></div><div><b>${CASES.length}</b><span>проектов в <a href="/cases/">кейсах</a></span></div><div><b>2011</b><span>год, с которого основатель в интернет-проектах</span></div><div><b>ИП</b><span>договор, акты, закрывающие документы</span></div></div></div>
  <div class="wrap"><div class="prose about-me"><h2>Как устроена студия</h2>
  <ul><li><strong>Один ответственный за результат.</strong> Каждый проект ведёт основатель лично: от первого письма до запуска. Вы не теряетесь между менеджерами.</li>
  <li><strong>Своя инфраструктура.</strong> Свои серверы, фильтр ботов, ночные копии, сторожа и мониторинг: то, что мы ставим клиентам, сначала проверено на себе.</li>
  <li><strong>Скорость команды без раздутого штата.</strong> Свои генераторы, автоматизация и ИИ-инструменты делают рутину за часы: поэтому демо готово за 2–3 часа, а восстановленный сайт работает в тот же день.</li>
  <li><strong>Официально.</strong> Договор, этапы оплаты, закрывающие документы.</li>
  <li><strong>Копия перед каждой правкой.</strong> Всё, что убираем с сайта, лежит отдельно, пока вы не скажете удалить. Пишем, что сделали, зачем и как это откатить.</li></ul>
  <h2>Что мы делаем: примеры из кейсов</h2>
  <h3>Новые сайты и каталоги</h3>
  <ul>
  <li><a href="/cases/electricbrakes/">Электротормоз · EMF</a>: свой шаблон на чистом 1С-Битрикс вместо шаблонного, 250 товаров, подбор тормоза по моменту.</li>
  <li><a href="/cases/turkprivod/">TurkPrivod</a>: новый сайт и домен поставщика приводов, 265 товаров с новыми текстами и 87 заводских PDF-каталогов.</li>
  <li><a href="/cases/vak-academy/">VAK.academy</a>: из одной страницы с таблицей сделали сервис с поиском по перечню ВАК (3 243 записи), тарифами и оплатой.</li>
  </ul>
  <h3>Восстановление</h3>
  <ul>
  <li><a href="/cases/ommatech/">ОММАТЕХ</a>: сервер магазина удалили вместе с сайтом. Каталог на 33 325 товаров собрали заново из веб-архива и клона старого сайта, адреса страниц сохранили.</li>
  <li><a href="/cases/svoimirzvetov/">Свой мир цветов</a>: магазин пропал вместе с хостингом, собрали 638 товаров по снимкам веб-архива и запустили с новым дизайном.</li>
  <li><a href="/cases/kriston/">Кристон</a>: база данных не сохранилась, сайт собрали из кэша страниц, он заработал в тот же день.</li>
  </ul>
  <h3>Ускорение и обслуживание</h3>
  <ul>
  <li><a href="/cases/funlight/">Funlight</a>: магазин на WooCommerce занимал на хостинге 86 ГБ, после чистки 18 ГБ. Перевели с PHP 7.4 на 8.3.</li>
  <li><a href="/cases/vellum/">Галерея «Веллум»</a>: сайт не открывался месяц. Вернули, почистили, перевели на PHP 8.3 и после переключения проверили все 1 322 адреса.</li>
  </ul>
  <p><a href="/cases/">Все кейсы →</a></p>
  <h2>Где живут сайты и копии</h2>
  <ul>
  <li>Сайты клиентов работают на их собственных хостингах: доступы, данные и сам сайт остаются у владельца.</li>
  <li>Этот сайт и служебные программы работают на наших серверах. Мы настраивали их сами: фильтр ботов, журнал посещений, сторожа. У каждой служебной программы свой ключ, который умеет ровно одно действие.</li>
  <li>Копии сайтов уходят в облако каждую ночь, хранятся четыре последние. Восстановление из них проверяем на деле.</li>
  </ul>
  <h2>Основатель</h2></div></div>
  <div class="wrap"><div class="prose about-me">
  <div class="me-card"><img class="me-ava" src="/assets/nick.jpg?v=1" alt="Николай Чечельницкий" width="72" height="72"><div><b>Николай Чечельницкий</b><span>основатель REBORN LAB</span><span>в интернет-проектах с 2011 года · Telegram <a href="https://t.me/Reborn_Lab" target="_blank" rel="noopener">@Reborn_Lab</a></span></div></div>
  <p>Сайтами занимаюсь с 2011 года. Начинал с поддержки чужих проектов: хостинг, почта, формы, которые не доходили, «у нас всё упало». Потом были свои проекты: самый крупный собирал 5,66 млн визитов и 8,79 млн просмотров в месяц.</p>
  <div class="me-stats"><figure><img src="/assets/journal/about-metrika-month.jpg" alt="Яндекс Метрика: 5,66 млн визитов и 8,79 млн просмотров за июнь" width="620" height="1246" loading="lazy"><figcaption>Метрика за месяц: 5,66 млн визитов</figcaption></figure><figure><img src="/assets/journal/about-metrika-day.jpg" alt="Яндекс Метрика: 519 773 просмотра за 14 июля" width="620" height="596" loading="lazy"><figcaption>Один день: 519 773 просмотра</figcaption></figure></div>
  <p>Был свой интернет-магазин часов Garmin: вырастил и продал. С 2022 года сделал паузу, теперь работаю вместе с ИИ: он берёт на себя рутину, а решения и ответственность остаются за мной.</p>
  <p>Срок и цену называю после того, как посмотрел сайт, а не до. Невозможного не обещаю. Если что-то пошло не так, пишу об этом прямо: так и в кейсах.</p>
  <div class="me-end"><h2>Есть задача: напишите</h2><p>Расскажите, что с сайтом и какой результат нужен. Ответим, что можно сделать, за какой срок и сколько это будет стоить.</p><a class="btn btn-acc" href="https://t.me/${SITE.telegram}" target="_blank" rel="noopener" data-goal="telegram">Написать в Telegram</a> <a class="btn btn-ghost" href="https://wa.me/${SITE.whatsapp}" target="_blank" rel="noopener" data-goal="whatsapp">WhatsApp</a></div>
  </div></div>`,
}))
// 11.12.2026 (Ник: «переделать полностью, убрать Бегет, общей без тарифов. Восстанавливаем любые сайты!»): страница собирается здесь, ручной файл больше не используется
{
  const RESC = CASES.filter((c) => c.type === 'rescue')
  const FAQ_R = [
    ['Можно ли восстановить сайт, если нет никакой копии?', 'Чаще всего да. Страницы, тексты и картинки берём из веб-архива, кэша поисковиков и ваших материалов и собираем сайт заново с теми же адресами. Не вернутся только админка, база заказов и личные кабинеты: их нет ни в одном архиве.'],
    ['С какими CMS вы работаете?', 'С любыми: WordPress, 1С-Битрикс, Joomla, MODX, OpenCart, Drupal, Tilda, InSales и самописные сайты. Если есть копия, возвращаем сайт на родном движке (для 1С-Битрикс нужна ваша лицензия). Если копии нет, собираем по архиву независимо от того, на чём он был.'],
    ['Можно ли восстановить интернет-магазин?', 'Витрину, каталог, описания и картинки собираем по архиву. Заказы, покупателей и админку можно вернуть только из резервной копии. Если её нет, делаем новый магазин с админкой, корзиной и оплатой и переносим в него каталог.'],
    ['Сохранятся ли позиции в Яндексе и Google?', 'Гарантировать позиции не может никто. Мы сохраняем прежние адреса страниц, заголовки и тексты: так поисковик видит тот же сайт, и риск потерять трафик минимальный.'],
    ['Где будет работать сайт после восстановления?', 'На вашем хостинге: доступы, файлы и домен остаются у вас. Если хостинга нет, поможем выбрать и всё перенесём: файлы, базу, домен, почту, сертификат.'],
    ['Сколько это стоит и сколько ждать?', 'Зависит от объёма и от того, что сохранилось. Сначала бесплатно смотрим сайт, потом называем цену и срок письменно. Небольшие сайты обычно работают в тот же день, демо готово за 2–3 часа.'],
    ['Что если сайт взломали?', 'Убираем вредоносный код, закрываем дыру, через которую зашли, обновляем движок и плагины, меняем пароли. Если чистить уже нечего, восстанавливаем из копии или собираем заново.'],
  ]
  write('vosstanovlenie-sajta/index.html', shell({
    title: 'Восстановление сайта после сбоя хостинга, взлома или удаления — REBORN LAB',
    description: 'Восстанавливаем любые сайты: из копии, клона, кэша или веб-архива. WordPress, 1С-Битрикс, Joomla, MODX, OpenCart, Tilda и самописные. Те же адреса страниц, демо за 2–3 часа, цену называем до начала работ.',
    canonical: '/vosstanovlenie-sajta/', current: '/vosstanovlenie-sajta/',
    jsonLd: [crumbsLd([['Главная', '/'], ['Восстановление сайта', '/vosstanovlenie-sajta/']]), { '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: FAQ_R.map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } })) }],
    body: `<div class="wrap page-hd">${crumbs([['Главная', '/'], ['Восстановление сайта', '']])}<h1>Восстанавливаем <em style="white-space:nowrap">любые сайты</em></h1><p class="sub">Хостинг закрылся, сервер удалили, сайт взломали или подрядчик пропал вместе с доступами. Не начинайте с нуля: вернём страницы, тексты, картинки и прежние адреса. Сначала бесплатно посмотрим, что сохранилось, и честно скажем, что получится.</p>
  <div class="form-row" style="margin-top:22px"><a class="btn btn-acc" href="https://t.me/${SITE.telegram}" target="_blank" rel="noopener" data-goal="telegram">Прислать адрес сайта <span class="arrow">→</span></a><a class="btn btn-ghost" href="/monitoring-saitov/">Проверить, открывается ли сайт</a></div></div>
  <div class="px-wrap" style="margin:10px auto 50px"><div class="px-proof rv"><div><b>${RESC.length}</b><span>восстановленных сайтов в <a href="/cases/">кейсах</a></span></div><div><b>2–3 ч</b><span>демо на временном адресе</span></div><div><b>любая</b><span>CMS или самописный сайт</span></div></div></div>
<style>.rs-g{display:grid;grid-template-columns:repeat(2,1fr);gap:22px;margin:0 0 22px}.rs-c{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:clamp(22px,3vw,44px);font-size:18px;line-height:1.7;color:var(--text-3)}.rs-c h2{margin-top:0}.rs-c h3{margin:0 0 8px}.rs-c li{margin:8px 0}.rs-full{grid-column:1/-1}.rs-3{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}.rs-3 p{margin:0}@media(max-width:900px){.rs-g,.rs-3{grid-template-columns:1fr}}</style>
  <div class="px-wrap"><div class="rs-g">
  <div class="rs-c"><h2>Когда к нам приходят</h2>
  <ul><li>Хостинг закрылся, удалил сервер или аккаунт вместе с сайтом.</li><li>Сайт взломали: вирусы, редиректы, чужая реклама, блокировка в поиске.</li><li>Подрядчик пропал, доступов нет, а сайт перестал открываться.</li><li>Забыли продлить хостинг или домен, и всё удалили.</li><li>Сайт сломался после обновления движка, PHP или плагинов.</li><li>Копий нет совсем, и кажется, что остаётся делать сайт заново.</li></ul>
</div>
  <div class="rs-c"><h2>Откуда возвращаем</h2>
  <ul><li><strong>Резервная копия</strong> файлов и базы: от хостинга, подрядчика или ваша. Сайт возвращается целиком, с админкой, товарами и пользователями.</li>
  <li><strong>Клон или кэш страниц</strong>, если сайт ещё частично открывается или остался на старом сервере.</li>
  <li><strong>Веб-архив и кэш поисковиков</strong>: страницы, тексты и картинки, даже когда копий нет ни у кого.</li>
  <li><strong>Ваши материалы</strong>: прайсы, выгрузки товаров, фото, тексты из документов и соцсетей.</li></ul>
</div>
  <div class="rs-c rs-full"><h2>Что получится в итоге</h2><div class="rs-3"><div>
  <h3>Есть копия: возвращаем ваш движок</h3>
  <p>Разворачиваем сайт на родной CMS, WordPress, 1С-Битрикс, Joomla, MODX, OpenCart и других, с админкой, заказами и пользователями. Обновляем движок и PHP, если старые версии уже не работают.</p>
  </div><div><h3>Копии нет: собираем сайт по архиву</h3>
  <p>Те же страницы, тексты, адреса и внешний вид. Родную админку без копии вернуть нельзя, её нет в архиве, поэтому сайт собираем на лёгком движке или подключаем новую админку.</p>
  </div><div><h3>Нужна админка или магазин: делаем новый</h3>
  <p>Сайт или интернет-магазин с админкой, корзиной, оплатой и доставкой. Переносим содержимое и каталог, сохраняем адреса страниц. Можно сразу обновить дизайн.</p>
</div></div>
</div>
  <div class="rs-c"><h2>Что делаем вместе с восстановлением</h2>
  <ul><li>Подключаем домен и https, помогаем с почтой домена.</li><li>Настраиваем формы заявок так, чтобы письма не попадали в спам.</li><li>Возвращаем счётчики Метрики и подтверждение Вебмастера.</li><li>Ставим ночные копии и мониторинг: о следующем сбое узнаете раньше клиентов.</li><li>Помогаем с политикой обработки персональных данных и формами согласия.</li></ul>
</div>
  <div class="rs-c"><h2>Как работаем</h2>
  <ol><li>Вы присылаете адрес сайта и что случилось. Бесплатно смотрим, что сохранилось.</li><li>Предлагаем вариант, называем цену и срок письменно, до начала работ.</li><li>Собираем сайт и показываем на временном адресе: вы проверяете и принимаете.</li><li>Переключаем домен, проверяем все адреса страниц и формы.</li></ol>
</div>
  </div></div>
  ${RESC.length ? `<section class="px-sec" style="padding-top:10px"><div class="px-wrap"><div class="px-k" style="margin-bottom:22px">Восстановленные сайты</div><div class="px-cases">${RESC.map((c) => caseCard(c)).join('\n')}</div><p style="margin-top:18px"><a href="/cases/">Все кейсы →</a></p></div></section>` : ''}
  <div class="px-wrap"><div class="rs-g"><div class="rs-c rs-full"><h2>Напишите адрес сайта</h2>${leadForm('f-restore')}</div>
  <div class="rs-c rs-full">${faqHtml(FAQ_R)}</div></div></div>
  <div style="height:60px"></div>`,
  }))
}
write('contact/index.html', shell({
  title: 'Обсудить проект — REBORN LAB',
  description: 'Опишите задачу или идею обычными словами: ответим лично и предложим решение. Telegram @Reborn_Lab.',
  canonical: '/contact/', current: '/contact/',
  jsonLd: [crumbsLd([['Главная', '/'], ['Контакты', '/contact/']])],
  body: `<div class="wrap page-hd">${crumbs([['Главная', '/'], ['Контакты', '']])}<h1>Что хотите <span style="color:var(--acc)">сделать?</span></h1><p class="sub">Выберите направление и расскажите подробнее. Не нужно ТЗ: достаточно описать задачу своими словами.</p></div>
  <div class="wrap"><div class="contact-grid" style="margin-top:0"><div class="ask-box" style="position:static">${leadForm('f-contact')}</div>
  <div class="contact-side"><div><div class="kicker">Напрямую</div><p style="font-size:22px;margin:8px 0 0"><a href="https://t.me/${SITE.telegram}" target="_blank" rel="noopener" data-goal="telegram">Telegram @${SITE.telegram}</a></p><p style="font-size:22px;margin:8px 0 0"><a href="https://wa.me/${SITE.whatsapp}" target="_blank" rel="noopener" data-goal="whatsapp">WhatsApp +7 968 030-67-79</a></p></div><p>Отвечаем лично. Сначала разбираемся в задаче, потом предлагаем решение, срок и стоимость.</p></div></div></div>
  <div style="height:80px"></div>`,
}))


// ---------- LEGAL (152-ФЗ) ----------
const LEGAL_DATE = '25.12.2026'   // 09.12 (Ник): форм заявки нет, сервер не в РЕГ.РУ, без ЮKassa и Яндекс Почты
const OPERATOR = SITE.operator
  ? `${SITE.operator}${SITE.operatorInn ? ', ИНН ' + SITE.operatorInn : ''}${SITE.operatorOgrn ? ', ОГРНИП ' + SITE.operatorOgrn : ''}${SITE.operatorAddress ? ', адрес: ' + SITE.operatorAddress : ''}`
  : 'Чечельницкий Н. Н. (владелец сайта rebornlab.ru)'   // 11.12.2026 Ник: «просто оператор — Чечельницкий Н.Н., без ОГРН и ИП»
const PD_CONTACT = `Telegram <a href="https://t.me/${SITE.telegram}" target="_blank" rel="noopener">@${SITE.telegram}</a> или почта <a href="mailto:${SITE.pdEmail}">${SITE.pdEmail}</a>`
const legalCss = '<style>.legal h2{font-size:22px;margin:30px 0 10px}.legal li{margin:6px 0}.legal table{border-collapse:collapse;width:100%;font-size:15px}.legal td,.legal th{border:1px solid var(--line-2);padding:8px 10px;vertical-align:top;text-align:left}</style>'
write('privacy/index.html', shell({
  title: 'Политика обработки персональных данных — REBORN LAB',
  description: 'Как REBORN LAB обрабатывает и защищает персональные данные: переписка с оператором, статистика посещений.',
  canonical: '/privacy/',
  jsonLd: [crumbsLd([['Главная', '/'], ['Политика конфиденциальности', '/privacy/']])],
  body: `${legalCss}<div class="wrap page-hd legal" style="max-width:860px">${crumbs([['Главная', '/'], ['Политика конфиденциальности', '']])}<h1 style="font-size:clamp(32px,5vw,52px)">Политика обработки персональных данных</h1>
  <p class="sub">Редакция от ${LEGAL_DATE}. Документ определяет политику оператора в отношении обработки персональных данных по ст. 18.1 Федерального закона № 152-ФЗ «О персональных данных» и действует на сайте rebornlab.ru.</p>
  <h2>1. Оператор</h2>
  <p>Оператор персональных данных — ${esc(OPERATOR)}. Вопросы о данных, запросы и отзыв согласия: ${PD_CONTACT}.</p>
  <h2>2. Чьи данные, какие и зачем</h2>
  <table><tr><th>Кто</th><th>Какие данные</th><th>Цель</th><th>Основание</th><th>Срок</th></tr>
  <tr><td>Человек, написавший оператору на почту, в Telegram или WhatsApp</td><td>контакт, с которого пришло сообщение, текст сообщения, адрес сайта (если указан)</td><td>ответить, обсудить задачу, подготовить предложение</td><td>согласие (п. 1 ч. 1 ст. 6), выраженное отправкой сообщения</td><td>до достижения цели, не дольше 3 лет с последнего общения, или до отзыва согласия</td></tr>
  <tr><td>Посетитель сайта</td><td>cookie и данные о посещении через Яндекс Метрику: страницы, источник перехода, устройство, действия на странице (Вебвизор, без содержимого полей форм)</td><td>статистика и улучшение сайтов</td><td>согласие: кнопка «Принять» в уведомлении о cookie или продолжение пользования сайтом без отказа; отказ — кнопка «Отклонить», после неё Метрика отключается</td><td>по правилам Яндекс Метрики, не дольше 12 месяцев</td></tr>
  <tr><td>Любой посетитель сайта</td><td>журнал веб-сервера: IP-адрес, время, адрес страницы, браузер</td><td>защита сайта от атак и вредоносных роботов</td><td>законный интерес оператора (п. 7 ч. 1 ст. 6)</td><td>2 дня, затем удаляется автоматически</td></tr>
  <tr><td>Заказчик, оплативший услугу</td><td>контакт для связи, адрес сайта, описание задачи, сведения о платеже (сумма, дата, назначение)</td><td>оказание услуги, расчёты, чек</td><td>договор (п. 5 ч. 1 ст. 6)</td><td>5 лет, для расчётных документов, остальное, как для заявок</td></tr></table>
  <p>Форм заявки на сайте нет: сайт не собирает ваши контакты. Специальные категории данных (здоровье, убеждения и т. п.) и биометрию мы не запрашиваем и не обрабатываем: пожалуйста, не указывайте их в сообщениях.</p>
  <h2>3. Что мы делаем с данными</h2>
  <p>Сбор, запись, систематизация, накопление, хранение, уточнение, извлечение, использование, передача (предоставление доступа) лицам из раздела 4, блокирование, удаление и уничтожение: с использованием средств автоматизации. Данные не продаём, для рекламы третьим лицам не передаём, решений, порождающих юридические последствия, только на основе автоматической обработки не принимаем.</p>
  <h2>4. Кому передаются данные</h2>
  <ul><li>ООО «Яндекс» (Россия): Яндекс Метрика, подключается при входе на сайт, с уведомлением о cookie и возможностью отказаться («Отклонить»);</li>
  <li>LiveInternet (liveinternet.ru): счётчик посещаемости, подключается при входе на сайт; получает адрес страницы, источник перехода и размер экрана; отключается кнопкой «Отклонить»;</li>
  <li>ООО «Яндекс» (Россия): Яндекс Почта: письма на ${SITE.pdEmail} хранятся в почтовом ящике оператора в Яндексе;</li>
  <li>хостинг-провайдер сервера сайта (Швеция): журнал веб-сервера из раздела 2;</li>
  <li>Telegram и WhatsApp: только переписка, если вы сами выбрали этот мессенджер для связи.</li></ul>
  <h2>5. Где хранятся данные</h2>
  <p>Сайт не собирает и не хранит контакты посетителей: форм заявки на нём нет. Журнал веб-сервера хранится 2 дня на сервере сайта в Швеции и затем удаляется автоматически. Если вы сами пишете оператору на почту, в Telegram или WhatsApp, переписка хранится у выбранного вами сервиса (почта — в Яндекс Почте). Данные не продаются и не передаются иным лицам, кроме указанных в разделе 4.</p>
  <h2>6. Как мы защищаем данные</h2>
  <ul><li>передача только по защищённому соединению (HTTPS);</li><li>доступ к данным: только у оператора, по ключам, без паролей в открытом виде; серверы закрыты от посторонних подключений;</li>
  <li>запись содержимого полей форм в Вебвизоре отключена;</li>
  <li>данные удаляются по окончании сроков из раздела 2.</li></ul>
  <h2>7. Ваши права</h2>
  <p>Вы можете узнать, какие ваши данные у нас есть, потребовать уточнить, заблокировать или удалить их, отозвать согласие. Напишите: ${PD_CONTACT}. Ответим в течение 10 рабочих дней. Вы вправе обратиться в Роскомнадзор или в суд.</p>
  <h2>8. Cookie</h2>
  <p>Cookie используются для статистики посещений (Яндекс Метрика, включая Вебвизор, и счётчик LiveInternet) и подключаются при входе на сайт; при первом посещении показывается уведомление с кнопками «Принять» и «Отклонить». Если нажать «Отклонить», Метрика и счётчик LiveInternet отключаются и больше не загружается в этом браузере, а её cookie удаляются. Если ничего не нажимать и продолжить пользоваться сайтом, это считается согласием. Передумать можно в любой момент: очистите данные сайта в браузере, и уведомление появится снова.</p>
  <h2>9. Изменения</h2>
  <p>Политика может обновляться; актуальная редакция всегда на этой странице. Согласие на обработку данных: <a href="/consent/">на отдельной странице</a>.</p></div>`,
}))
const consentPage = (slug, title, intro, data, purpose, extra) => write(`${slug}/index.html`, shell({
  title: `${title} — REBORN LAB`,
  description: `${title}: текст согласия на обработку персональных данных на сайте rebornlab.ru.`,
  canonical: `/${slug}/`,
  jsonLd: [crumbsLd([['Главная', '/'], [title, `/${slug}/`]])],
  body: `${legalCss}<div class="wrap page-hd legal" style="max-width:860px">${crumbs([['Главная', '/'], [title, '']])}<h1 style="font-size:clamp(32px,5vw,52px)">${title}</h1>
  <p class="sub">Редакция от ${LEGAL_DATE}. Отдельный документ согласия по ст. 9 Федерального закона № 152-ФЗ.</p>
  <p>${intro} я свободно, своей волей и в своём интересе даю конкретное, предметное, информированное, сознательное и однозначное согласие оператору — ${esc(OPERATOR)} — на обработку моих персональных данных на следующих условиях.</p>
  <ul><li><b>Данные:</b> ${data}</li><li><b>Цель:</b> ${purpose}</li>
  <li><b>Действия:</b> сбор, запись, систематизация, накопление, хранение, уточнение, извлечение, использование, передача (предоставление доступа) лицам, указанным в <a href="/privacy/">политике</a>, блокирование, удаление и уничтожение: с использованием средств автоматизации.</li>
  ${extra}
  <li><b>Где хранятся данные:</b> в почтовом ящике или мессенджере оператора, который я сам(а) выбрал(а) для связи. Переписка хранится у этого сервиса (почта, Telegram или WhatsApp).</li>
  <li><b>Срок:</b> до достижения цели обработки, но не дольше 3 лет с момента последнего общения, либо до отзыва согласия.</li>
  <li><b>Отзыв:</b> в любой момент, написав оператору: ${PD_CONTACT}. Данные будут удалены в течение 10 рабочих дней, кроме сведений, которые оператор обязан хранить по закону.</li></ul>
  <p>Подробнее: в <a href="/privacy/">политике обработки персональных данных</a>.</p></div>`,
}))
consentPage('consent', 'Согласие на обработку персональных данных', 'Направляя оператору сообщение на info@rebornlab.ru, в Telegram или WhatsApp,',
  'контакт, с которого я пишу (почта, ник в Telegram или номер WhatsApp), текст сообщения, адрес сайта (если указан).',
  'ответ на моё обращение, связь со мной, обсуждение задачи и подготовка предложения.', '')
write('consent-order/index.html', '<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><link rel="canonical" href="https://rebornlab.ru/consent/"><meta http-equiv="refresh" content="0;url=/consent/"><a href="/consent/">Согласие на обработку персональных данных</a>')   // 09.11: оплаты на сайте нет

// ---------- ОФЕРТА (появляется, только когда в data.mjs есть реквизиты: operator + operatorInn) ----------
write('oferta/index.html', shell({   // 12.11.2026: без фиксированных цен на сайте; демо — по договорённости; оплата по ссылке исполнителя
  title: 'Публичная оферта — REBORN LAB', description: 'Договор-оферта REBORN LAB: восстановление и перенос сайтов, демо по договорённости, оплата и возврат.', canonical: '/oferta/',
  jsonLd: [crumbsLd([['Главная', '/'], ['Публичная оферта', '/oferta/']])],
  body: `${legalCss}<div class="wrap page-hd legal" style="max-width:860px">${crumbs([['Главная', '/'], ['Публичная оферта', '']])}<h1 style="font-size:clamp(32px,5vw,52px)">Публичная оферта</h1>
  <p class="sub">Редакция от ${LEGAL_DATE}. Предложение заключить договор возмездного оказания услуг (ст. 435, 437, 779 ГК РФ).</p>
  <h2>1. Исполнитель</h2><p>${esc(OPERATOR.charAt(0).toUpperCase() + OPERATOR.slice(1))}. Связь: ${PD_CONTACT}. Сведения об исполнителе (ФИО, ИНН) сообщаются заказчику до оплаты и указываются в чеке. Исполнитель не является плательщиком НДС; чек выдаётся через приложение «Мой налог».</p>
  <h2>2. Услуги</h2><ul>
  <li><b>Демо (по договорённости):</b> аналог сайта заказчика (несколько страниц) на современном коде на временном адресе: сайт выглядит и работает как прежде, но пока без системы управления (CMS) — её подключают позже, при основной работе. Демо нужно, чтобы заказчик увидел результат до основной оплаты. Делается, только если стороны договорились о нём письменно; стоимость и срок согласуются заранее. На демо уходит реальная работа, поэтому <b>после того как демо подготовлено и показано заказчику, его оплата не возвращается</b>.</li>
  <li><b>Как идёт работа:</b> проверка сайта: бесплатно; исполнитель называет цену и срок письменно; при желании заказчика: демо; затем предоплата и полная работа (все страницы, формы, https, перенос на сервер в России); запуск на вашем домене; по желанию: подключение системы управления.</li>
  <li><b>Восстановление и перенос сайта</b> (из веб-архива, резервной копии или выгрузки товаров), пересборка сайта с Тильды или Битрикса на лёгкий движок, доработки, сайты и боты: цена и срок согласуются с заказчиком письменно (в мессенджере или по почте) до начала работы. Цена зависит от объёма и сложности сайта (число страниц, движок, каталоги, магазины, личные кабинеты, интеграции) и называется после бесплатной проверки.</li></ul>
  <h2>3. Как заключается договор</h2><p>Договор заключён с момента оплаты (акцепт оферты): по ссылке на оплату или по реквизитам, которые прислал исполнитель. Данные банковской карты исполнитель не получает и не хранит. Основная работа начинается после предоплаты, размер которой согласуется письменно.</p>
  <h2>4. Результат и приёмка</h2><p>Результат показывается заказчику на временном или его собственном адресе. Если в течение 5 дней после показа заказчик не прислал замечаний, работа считается принятой. Замечания в пределах согласованной задачи исправляются без доплаты. Восстановление из веб-архива возможно в объёме, который в нём сохранился: если чего-то в архиве нет, исполнитель сообщает об этом до начала работы.</p>
  <h2>5. Возврат</h2><p>Если услуга не оказана в согласованный срок по вине исполнителя: возвращается вся сумма. Оплата согласованного демо после того, как демо подготовлено и показано заказчику, не возвращается: она покрывает уже выполненную работу. Заказчик вправе отказаться от услуги в любой момент, оплатив фактически выполненную работу (ст. 32 Закона «О защите прав потребителей», ст. 782 ГК РФ). Возврат: тем же способом, что и оплата, в течение 10 дней после заявления, направленного по контактам из раздела 1.</p>
  <h2>6. Права на материалы сайта</h2><p>Заказчик подтверждает, что обладает правами на материалы сайта (тексты, изображения, логотипы, товарные данные) либо правом на их использование, в том числе при восстановлении сайта из веб-архива, резервной копии или выгрузки. Исполнитель восстанавливает сайт по поручению заказчика, не проверяет законность этих прав и не отвечает за претензии третьих лиц к содержанию сайта.</p>
  <h2>7. Ответственность</h2><p>Исполнитель не гарантирует позиции сайта в поисковых системах и не отвечает за работу сторонних сервисов (хостинга заказчика, регистратора домена, поисковиков).</p>
  <h2>8. Заказчики: организации и ИП</h2><p>Если заказчиком является юридическое лицо или индивидуальный предприниматель, положения Закона «О защите прав потребителей» не применяются; отношения сторон регулируются Гражданским кодексом РФ.</p>
  <h2>9. Персональные данные</h2><p>Обрабатываются только данные, необходимые для связи и оказания услуги (контакт, адрес сайта, описание задачи, сведения о платеже), на основании согласия заказчика и договора. Состав данных, сроки хранения и порядок отзыва согласия: в <a href="/privacy/">политике</a> и <a href="/consent/">согласии</a>.</p>
  <h2>10. Споры</h2><p>Споры решаются переговорами; претензию можно направить по контактам из раздела 1, ответ: в течение 10 дней. При недостижении согласия спор рассматривается в порядке, установленном законодательством РФ.</p>
  <h2>11. Срок действия и изменения</h2><p>Предложение действует с даты публикации на rebornlab.ru до момента его отзыва исполнителем. Исполнитель может изменить оферту, опубликовав новую редакцию на этой странице; новая редакция применяется к отношениям, возникшим после её публикации. К уже оплаченным услугам применяется редакция, действовавшая на момент оплаты.</p></div>`,
}))

write('404.html', shell({ title: 'Страница не найдена — REBORN LAB', description: 'Такой страницы нет.', canonical: '/404.html',
  body: `<div class="wrap page-hd"><div class="kicker">404</div><h1>Такой страницы <span style="color:var(--acc)">нет</span></h1><p class="sub">Зато есть <a href="/services/" style="color:var(--acc)">услуги</a>, <a href="/journal/" style="color:var(--acc)">журнал</a> и <a href="/contact/" style="color:var(--acc)">форма для вашей задачи</a>.</p></div><div style="height:120px"></div>` }))

// ---------- assets, sitemap, robots, rss ----------
for (const d of ['assets']) mkdirSync(path.join(OUT, d), { recursive: true })
copyFileSync(path.join(ROOT, 'src/styles.css'), path.join(OUT, 'assets/styles.css'))
copyFileSync(path.join(ROOT, 'src/main.js'), path.join(OUT, 'assets/main.js'))
if (existsSync(path.join(ROOT, 'src/assets/journal'))) {   // 06.11: обложки статей
  mkdirSync(path.join(OUT, 'assets/journal'), { recursive: true })
  for (const f of readdirSync(path.join(ROOT, 'src/assets/journal'))) copyFileSync(path.join(ROOT, 'src/assets/journal', f), path.join(OUT, 'assets/journal', f))
}
if (existsSync(path.join(ROOT, 'src/assets/video'))) { mkdirSync(path.join(OUT, 'assets/video'), { recursive: true }); for (const f of readdirSync(path.join(ROOT, 'src/assets/video'))) copyFileSync(path.join(ROOT, 'src/assets/video', f), path.join(OUT, 'assets/video', f)) }   // 26.11: рилс на главной
if (existsSync(path.join(ROOT, 'src/assets/services'))) { mkdirSync(path.join(OUT, 'assets/services'), { recursive: true }); for (const f of readdirSync(path.join(ROOT, 'src/assets/services'))) copyFileSync(path.join(ROOT, 'src/assets/services', f), path.join(OUT, 'assets/services', f)) }   // 10.11: картинки карточек услуг
for (const d of ['cases', 'fonts']) if (existsSync(path.join(ROOT, 'src/assets', d))) { mkdirSync(path.join(OUT, 'assets', d), { recursive: true }); for (const f of readdirSync(path.join(ROOT, 'src/assets', d))) copyFileSync(path.join(ROOT, 'src/assets', d, f), path.join(OUT, 'assets', d, f)) }   // 28.11: кейсы и шрифты
for (const f of ['favicon.svg', 'og.jpg', 'og-veb-doktor.jpg', 'logo.png', 'svoya-liniya-logo.jpg', 'nick.jpg']) if (existsSync(path.join(ROOT, 'src/assets', f))) copyFileSync(path.join(ROOT, 'src/assets', f), path.join(OUT, 'assets', f))

// 12.11: страницы мониторинга хостингов (генерит tools-mk_proverka.py publish) — в карту сайта, поиск, шапку/подвал
const HOSTING_PAGES = existsSync(path.join(ROOT, 'hosting')) ? readdirSync(path.join(ROOT, 'hosting')).filter((d) => existsSync(path.join(ROOT, 'hosting', d, 'index.html'))).sort() : []
const urls = [['/', today, '1.0'], // 20.11 (Ник): досье WB открыто для индексации (страница собирается в ~/WebstormProjects/wb-dossier)
  ['/cases/', today, '0.9'], ...CASES.map((c) => [`/cases/${c.slug}/`, today, '0.7']), ['/instrumenty/', today, '0.6'],
  ['/journal/', POSTS[0]?.date || today, '0.8'], ['/about/', today, '0.5'], ['/missiya/', today, '0.5'], ['/veb-doktor/', today, '0.6'], ['/zashchita-ot-ddos/', today, '0.7'], ['/partners/', today, '0.7'], ['/contact/', today, '0.6'], ['/beget/', today, '0.9'], ['/beget/server/', today, '0.8'], ['/beget/vosstanovit/', today, '0.8'], ['/beget/voprosy/', today, '0.8'], ['/vosstanovlenie-sajta/', today, '0.8'], ['/monitoring-saitov/', today, '0.9'], ['/servery/', today, '0.9'], ['/hosting/', today, '0.8'], ...HOSTING_PAGES.map((h) => [`/hosting/${h}/`, today, '0.7']), ['/beget/pravila/', today, '0.4'], ['/oferta/', today, '0.3'],
  ['/services/', today, '0.9'], ...SERVICES.map((s) => [`/services/${s.slug}/`, today, '0.8']), ...SVC_NEW.map((p) => [`/services/${p.slug}/`, p.updated || today, '0.8']), ['/karta-sajta/', today, '0.3'], ...POSTS.map((p) => [`/journal/${p.slug}/`, p.updated || p.date, '0.7'])]
// 09.11 (Ник): поиск по всему сайту — индекс /search.json (страницы, услуги, статьи, вопросы); noindex и закрытое сюда не попадает
{
  const strip = (s) => String(s || '').replace(/\s+/g, ' ').trim()
  const items = [
    { t: 'Статус восстановления Бегет', u: '/beget/', d: 'Живые замеры: серверы, сайты, график', k: 'Бегет' },
    { t: 'Мониторинг серверов Бегет по IP', u: '/beget/server/', d: 'Проверка сервера: включён ли, на каком сервере сайт, имя сервера, очередь восстановления', k: 'Бегет' },
    { t: 'Можно ли восстановить сайт', u: '/beget/vosstanovit/', d: 'Что сохранилось в веб-архиве и Яндекс Картинках', k: 'Бегет' },
    { t: 'Вопросы и ответы', u: '/beget/voprosy/', d: 'Сайт, почта, домен, копии, переезд', k: 'Бегет' },
    { t: 'Проверка сайта: открывается ли он у всех', u: '/monitoring-saitov/', d: 'Открывается ли сайт в России и из-за рубежа, хостинг, сертификат, домен, почта: и как исправить ошибку', k: 'Инструмент' },
    { t: 'Защита сайта от DDoS-атак и ботов', u: '/zashchita-ot-ddos/', d: 'Щит перед хостингом без переезда, защита от ботов, парсинга и перебора паролей, чистка сайта и настройка хостинга, тарифы от 3 000 ₽', k: 'Услуги' },
    { t: 'Технический партнёр для веб-студий', u: '/partners/', d: 'Внешний техотдел для веб-студий и агентств: Битрикс, WordPress, серверы, переезды, восстановление, защита, можно от имени студии', k: 'Услуги' },
    { t: 'Веб-доктор: кризис-менеджмент и рост продаж', u: '/veb-doktor/', d: 'Личная работа Николая: разбор бизнеса и сайта, рост заказов и развитие компании, помесячно', k: 'Услуги' },
    { t: 'Миссия REBORN LAB', u: '/missiya/', d: 'Во что мы верим: сайт — актив бизнеса, понятные технологии, результат важнее обещаний', k: 'Студия' },
  { t: 'Серверы и защита сайта', u: '/servery/', d: 'Настройка VPS и облака, защита от парсеров, ботов и взлома, копии, запасной сервер, сопровождение', k: 'Услуги' },
    { t: 'Мониторинг хостингов', u: '/hosting/', d: 'Какой хостинг не работает сейчас: панели, DNS и сайты клиентов', k: 'Инструмент' },
    ...HOSTING_PAGES.map((h) => { const f = readFileSync(path.join(ROOT, 'hosting', h, 'index.html'), 'utf8'); const n = (f.match(/<h1>Проверка ([^:<]+):/) || [])[1]
      if (!n) { const tt = ((f.match(/<title>([^<]+)<\/title>/) || [])[1] || h).replace(/\s*[|—]\s*REBORN LAB.*$/, '').trim(); const dd = (f.match(/name="description" content="([^"]+)"/) || [])[1] || ''; return { t: tt, u: `/hosting/${h}/`, d: dd, k: 'Рейтинг' } }   // 05.12: рейтинги — своё название, а не «Мониторинг reyting-2027»
      return { t: 'Мониторинг ' + n, u: `/hosting/${h}/`, d: `Работает ли ${n} сейчас: панель, DNS, сайты клиентов — проверка из России и из-за рубежа`, k: 'Хостинги' } }),
    { t: 'Восстановление любых сайтов', u: '/vosstanovlenie-sajta/', d: 'Из копии, кэша или веб-архива · демо за 2–3 часа', k: 'Услуги' },
    { t: 'Все услуги', u: '/services/', d: 'Битрикс, WordPress, перенос, серверы, поддержка, SEO', k: 'Услуги' },
    ...SVC_NEW.map((p) => ({ t: p.crumb || p.title, u: `/services/${p.slug}/`, d: p.description, k: 'Услуги' })),
    { t: 'Карта сайта', u: '/karta-sajta/', d: 'Все страницы сайта списком', k: 'Страница' },
    { t: 'Кейсы', u: '/cases/', d: 'Проекты студии со ссылками на живые сайты', k: 'Страница' },
    ...CASES.map((c) => ({ t: c.name + ': ' + c.title, u: `/cases/${c.slug}/`, d: c.lead, k: 'Кейсы' })),
    { t: 'Бесплатные инструменты', u: '/instrumenty/', d: 'Проверка сайта, бот, мониторинг хостингов', k: 'Страница' },
    { t: 'Журнал', u: '/journal/', d: 'Разборы, кейсы и инструкции', k: 'Журнал' },
    { t: 'О студии', u: '/about/', d: 'Николай Чечельницкий: кто стоит за REBORN LAB', k: 'Страница' },
    { t: 'Контакты', u: '/contact/', d: 'Обсудить задачу', k: 'Страница' },
    ...SERVICES.map((s) => ({ t: s.title, u: `/services/${s.slug}/`, d: s.lead, k: 'Услуги' })),
    ...POSTS.map((p) => ({ t: p.title, u: `/journal/${p.slug}/`, d: p.description, k: 'Журнал' })),
  ]
  for (const it of items) { const p = SVC.find((x) => it.u === `/services/${x.slug}/`); if (p) { it.t = p.crumb || it.t; it.d = p.description || it.d; it.w = [p.title, (p.h1 || '').replace(/\*/g, ''), p.lead, ...p.faq.map(([q]) => q)].join(' ') } }
  for (const it of items) { const c = CASES.find((x) => it.u === `/cases/${x.slug}/`); if (c) it.w = [c.domain, c.industry, (c.stack || []).join(' '), (c.tech || []).join(' ')].join(' ') }
  const vp = path.join(ROOT, 'beget/voprosy/index.html')
  if (existsSync(vp)) for (const m of readFileSync(vp, 'utf8').matchAll(/<summary>([^<]+)<\/summary>/g)) items.push({ t: strip(m[1]), u: '/beget/voprosy/?q=' + encodeURIComponent(strip(m[1])), d: 'Вопросы и ответы', k: 'Вопрос' })
  items.push({ t: 'Бот @rebornlab_bot: напишет, когда сайт заработает', u: 'https://t.me/rebornlab_bot', d: 'Бесплатно, проверка каждые 10 минут', k: 'Бот', w: 'телеграм telegram бот уведомления оповещение мониторинг отслеживание сообщит' })
  // 05.12 (Ник: «умный поиск, чтобы чётко работал»): заголовки страницы (h1–h3, вопросы) — в скрытые слова; полный текст — отдельный индекс search-x.json (грузится в фоне)
  const pageText = (u) => { if (/^https?:|\?/.test(u)) return null; const f = path.join(OUT, u, 'index.html'); if (!existsSync(f)) return null
    const h = readFileSync(f, 'utf8'); const m = h.match(/<main[^>]*>([\s\S]*?)<\/main>/) || h.match(/<!--HDR:END-->([\s\S]*?)<footer/) || h.match(/<body[^>]*>([\s\S]*)<\/body>/); return m ? m[1] : null }
  const untag = (s) => s.replace(/<(script|style|svg|nav)[\s\S]*?<\/\1>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&[a-z#0-9]+;/g, ' ')
  const LISTS = new Set(['/', '/journal/', '/karta-sajta/', '/cases/', '/services/', '/instrumenty/', '/hosting/'])   // страницы-списки содержат заголовки всех статей — в полный текст не берём
  const XW = items.map((it) => { const html = LISTS.has(it.u) ? null : pageText(it.u); if (!html) return null
    if (!it.w) it.w = [...html.matchAll(/<(h1|h2|h3|summary)[^>]*>([\s\S]*?)<\/\1>/g)].map((m) => untag(m[2])).join(' ')
    const h1 = (html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/) || [])[1]; if (h1) it.h = untag(h1).replace(/\s+/g, ' ').trim()
    const words = untag(html).toLowerCase().replace(/ё/g, 'е').match(/[a-zа-я0-9][a-zа-я0-9.+#-]*[a-zа-я0-9+#]/g) || []
    const set = new Set(); for (const w of words) for (const x of [w, ...(/[-.]/.test(w) ? w.split(/[-.]/) : [])]) if (x.length >= 3 && !/^\d+$/.test(x) || /^\d{3,4}$/.test(x)) set.add(x.slice(0, 7))
    return set })
  const inv = new Map(); XW.forEach((s, i) => s && s.forEach((w) => { if (!inv.has(w)) inv.set(w, []); inv.get(w).push(i) }))
  const nDocs = XW.filter(Boolean).length, vocab = [...inv.keys()].filter((w) => inv.get(w).length <= nDocs * 0.6).sort()
  write('search-x.json', JSON.stringify({ n: items.length, v: vocab.join(' '), p: vocab.map((w) => { let prev = -1; return inv.get(w).map((i) => { const d = (i - prev - 1).toString(36); prev = i; return d }).join('.') }) }))
  write('search.json', JSON.stringify(items.map((x) => ({ ...x, t: strip(x.t), d: strip(x.d).slice(0, 140), ...(x.h && strip(x.h) !== strip(x.t) ? { h: strip(x.h) } : {}), ...(x.w ? { w: strip(x.w).toLowerCase().slice(0, 1500) } : {}) }))))
}
// 05.12.2026 (Ник: «карта сайта человеческая, а не xml»): /karta-sajta/ — все адреса из XML-карты, названия берём из h1 готовых страниц
{
  const nameOf = (u) => { const f = path.join(OUT, u, 'index.html'); if (!existsSync(f)) return ''; const h = readFileSync(f, 'utf8'); const m = h.match(/<h1[^>]*>([\s\S]*?)<\/h1>/) || h.match(/<title>([^<|—]+)/); return m ? m[1].replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim() : '' }
  const G = [['Главное', (u) => !/^\/(services|cases|journal|beget|hosting)\//.test(u) || /^\/(services|cases|journal|beget|hosting)\/$/.test(u)], ['Услуги', (u) => u.startsWith('/services/')], ['Кейсы', (u) => u.startsWith('/cases/')], ['Хостинги и Бегет', (u) => /^\/(beget|hosting)\//.test(u)], ['Журнал', (u) => u.startsWith('/journal/')]]
  const seen = new Set(); const list = urls.map(([u]) => u).filter((u) => u !== '/karta-sajta/' && !seen.has(u) && seen.add(u))
  write('karta-sajta/index.html', shell({
    title: 'Карта сайта REBORN LAB — все страницы', description: 'Все страницы rebornlab.ru списком: услуги, кейсы, инструменты, мониторинг хостингов и статьи журнала.',
    canonical: '/karta-sajta/', current: '', jsonLd: [crumbsLd([['Главная', '/'], ['Карта сайта', '/karta-sajta/']])],
    body: `<div class="wrap page-hd">${crumbs([['Главная', '/'], ['Карта сайта', '']])}<h1>Карта <em>сайта</em></h1><p class="sub">Все страницы сайта на одной странице.</p></div>
    <div class="wrap"><div class="karta">${G.map(([t, f]) => { const us = list.filter((u) => f(u) && (G.findIndex(([, g]) => g(u)) === G.findIndex(([x]) => x === t))); return us.length ? `<section><h2>${t} <span>${us.length}</span></h2><ul>${us.map((u) => `<li><a href="${u}">${esc(nameOf(u) || u)}</a></li>`).join('')}</ul></section>` : '' }).join('')}</div></div><div style="height:60px"></div>`,
  }))
}
write('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.map(([u, d, pr]) => `  <url><loc>${SITE.url}${u}</loc><lastmod>${d}</lastmod><priority>${pr}</priority></url>`).join('\n')}\n</urlset>\n`)
write('robots.txt', `User-agent: *\nDisallow: /admin/\nDisallow: /api/\nDisallow: /go/\nClean-param: utm_source&utm_medium&utm_campaign&utm_content&utm_term&yclid&gclid&q\n\nSitemap: ${SITE.url}/sitemap.xml\n`)   // 05.12 (Ник: «сделай человечный»): обычный robots без перечня ИИ-роботов — всё открыто, кроме служебного. 14.12: /demo/ НЕ в Disallow — иначе Google не видит noindex; демо закрыты заголовком X-Robots-Tag (nginx se, map $rl_demo_robots) и метатегом
write('rss.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>REBORN LAB — Журнал</title><link>${SITE.url}/journal/</link><description>AI, автоматизация, сайты, SEO и GEO — практические разборы.</description><language>ru</language>\n${POSTS.map((p) => `<item><title>${esc(p.title)}</title><link>${SITE.url}/journal/${p.slug}/</link><guid>${SITE.url}/journal/${p.slug}/</guid><pubDate>${new Date(p.time ? isoDT(p) : p.date + 'T09:00:00Z').toUTCString()}</pubDate><description>${esc(p.description)}</description></item>`).join('\n')}\n</channel></rss>\n`)
write('llms.txt', `# REBORN LAB\n\n> ${SITE.tagline}. Принесите задачу — соберём решение: сайты, веб-сервисы, AI-ассистенты и агенты, автоматизация, SEO/GEO, дизайн.\n\n## Услуги\n${SERVICES.map((s) => `- [${s.seoTitle}](${SITE.url}/services/${s.slug}/): ${s.lead}`).join('\n')}\n${SVC_NEW.map((p) => `- [${p.title}](${SITE.url}/services/${p.slug}/): ${p.description}`).join('\n')}\n\n## Журнал\n${POSTS.map((p) => `- [${p.title}](${SITE.url}/journal/${p.slug}/): ${p.description}`).join('\n')}\n\n## Контакт\n- Telegram: https://t.me/${SITE.telegram}\n`)
{
  const home = readFileSync(path.join(OUT, 'index.html'), 'utf8')
  const foot = home.match(/<footer class="ftr">[\s\S]*?<\/footer>/)[0]
  for (const f of ['beget/index.html', 'beget/server/index.html', 'beget/vosstanovit/index.html', 'beget/voprosy/index.html', 'beget/pravila/index.html', 'servery/index.html', 'monitoring-saitov/index.html', 'hosting/index.html', ...HOSTING_PAGES.map((h) => `hosting/${h}/index.html`)]) {
    const fp = path.join(OUT, f)
    if (!existsSync(fp)) continue
    const news = POSTS.filter((x) => x.slug.startsWith('beget')).map((x) => `<a class="news-card" href="/journal/${x.slug}/">${x.image ? `<img src="${x.image}" alt="" loading="lazy" width="1200" height="630">` : ''}<span class="news-dt">${ruDT(x)}</span><b>${esc(x.title)}</b><span class="news-d">${esc(x.description)}</span></a>`).join('')
    const at = '/' + f.replace(/index\.html$/, '')
    const noBar = f.startsWith('monitoring-saitov/') || f.startsWith('hosting/') || f.startsWith('servery/')   // 12.11: инструмент для любого сайта — без полосы «Бегет»
    const hdr = `<!--HDR:START-->${HEADER(at === '/beget/pravila/' ? '' : at.startsWith('/hosting/') ? '/monitoring-saitov/' : at)}${noBar ? '' : BEGET_BAR(at)}<!--HDR:END-->`
    let src = readFileSync(fp, 'utf8')
    if (METRIKA_TAG && !src.includes('RL_LOAD_METRIKA')) src = src.replace('</head>', () => METRIKA_TAG + '\n</head>')
    else if (!src.includes('counter.yadro.ru')) src = src.replace('</head>', () => LI_TAG + '\n</head>')   // 25.12: LiveInternet и на ручных страницах
    src = src.replace(/\n*<script>try\{if\(localStorage\.getItem\('rl_theme'\)[^<]*<\/script>/, '')   // 05.12: вместе с переводами строки — иначе каждая сборка добавляла пустую строку   // 28.11: старый тег темы (тёмная по умолчанию) → новый
    src = src.replace(/<head>/, () => '<head>\n' + THEME_TAG)
    src = src.includes('<!--HDR:START-->') ? src.replace(/<!--HDR:START-->[\s\S]*?<!--HDR:END-->/, () => hdr) : src.replace(/<body>/, () => '<body>\n' + hdr)
    const html = src.replace(/<footer class="ftr">[\s\S]*?<\/footer>/, () => foot)
      .replace(/<!--NEWS:START-->[\s\S]*?<!--NEWS:END-->/, () => `<!--NEWS:START--><div class="news-grid">${news}</div><!--NEWS:END-->`)
      .replace(/\/assets\/styles\.css(\?v=\w+)?"/, `/assets/styles.css?v=${ASSET_V}"`).replace(/\/assets\/main\.js(\?v=\w+)?"/, `/assets/main.js?v=${ASSET_V}"`)
    writeFileSync(fp, html)
  }
}
{   // 05.12 (Ник): страница голосового помощника «Николя Аи» — своя полноэкранная, без шапки; только Метрика
  const fp = path.join(OUT, 'nikolya-ai/index.html')
  if (false && existsSync(fp) && METRIKA_TAG) {   // 11.12 (Ник): чат и страница голоса удалены
   const s = readFileSync(fp, 'utf8'); if (!s.includes('RL_LOAD_METRIKA')) writeFileSync(fp, s.replace('</head>', () => METRIKA_TAG + '<script>window.RL_LOAD_METRIKA()</script>\n</head>')) }
}
writeFileSync(path.join(OUT, 'CNAME'), 'rebornlab.ru\n')
writeFileSync(path.join(OUT, '.nojekyll'), '')
console.log(`built: ${urls.length} urls · ${POSTS.length} posts · ${PROJECTS.length} projects · ${SERVICES.length} services`)

// 06.12.2026 (Ник согласился с рецензентом: «согласен, делай»): обычные внешние ссылки на источники — БЕЗ nofollow (rel="noopener");
// партнёрские /go/… — rel="sponsored nofollow"; nofollow остаётся только там, где в теге стоит data-nf (кейсы с nofollow: true и т. п.).
// Проход идёт по всем страницам, включая ручные (beget, hosting, servery…), и убирает nofollow, который туда записал проход от 05.12.
{
  const SKIP = new Set(['demo', '_live', 'node_modules', '.git', 'drafts', 'src', 'content', '__pycache__'])
  const extA = /<a\b([^>]*?)\bhref="(https?:\/\/[^"]+|\/go\/[^"]*)"([^>]*)>/g
  let files = 0, sp = 0, freed = 0
  const fix = (html) => html.replace(extA, (m, a, href, b) => {
    const go = /^(https?:\/\/(www\.)?rebornlab\.ru)?\/go\//i.test(href)
    if (!go && /^https?:\/\/(www\.)?rebornlab\.ru(\/|$|:)/i.test(href)) return m
    const attrs = a + b, rm = attrs.match(/\brel="([^"]*)"/)
    if (go) {
      const need = ['sponsored', 'nofollow']
      if (rm && need.every((w) => new RegExp('\\b' + w + '\\b').test(rm[1]))) return m
      sp++
      if (rm) return m.replace(/\brel="([^"]*)"/, (x, v) => `rel="${[v, ...need.filter((w) => !new RegExp('\\b' + w + '\\b').test(v))].join(' ').trim()}"`)
      return m.replace(/>$/, ` rel="sponsored nofollow noopener">`)
    }
    if (/\bdata-nf\b/.test(attrs) || /\bsponsored\b|\bugc\b/.test(rm ? rm[1] : '')) return m
    if (!rm || !/\bnofollow\b/.test(rm[1])) return m
    freed++
    return m.replace(/\brel="([^"]*)"/, (x, v) => { const r = v.split(/\s+/).filter((w) => w && w !== 'nofollow'); return r.length ? `rel="${r.join(' ')}"` : '' }).replace(/\s+>$/, '>')
  })
  const walk = (d) => { for (const n of readdirSync(d, { withFileTypes: true })) { if (SKIP.has(n.name)) continue; const p = path.join(d, n.name)
    if (n.isDirectory()) walk(p); else if (n.name.endsWith('.html')) { const h = readFileSync(p, 'utf8'), h2 = fix(h); if (h2 !== h) { writeFileSync(p, h2); files++ } } } }
  walk(OUT)
  console.log(`ссылки: партнёрских sponsored +${sp}, nofollow снят с ${freed} обычных внешних, файлов ${files}`)
}
