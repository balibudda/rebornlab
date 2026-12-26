#!/usr/bin/env python3
"""12.12.2026 (Ник): весь сайт rebornlab.ru в новом дизайне — демо на new.rebornlab.ru.
Берёт собранные страницы репо (после node build.mjs), ставит новую шапку/подвал (классы nx-*, чтобы старый main.js их не трогал),
подгоняет цвета (nx/skin.css), убирает Метрику и плашку cookie (демо не портит статистику), noindex.
Главная — новая (site/index.html), её файлы — в /nx/.
  python3 -I drafts/redesign/skin.py OUT_DIR      → потом rsync OUT_DIR/ se:/var/www/rl-new/
"""
import os, re, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svc_icons
import svc_page
import gen_pages
import migr_page
import sec_page
import journal_page
import news_page
import auto_page
import tg_page
import ai_page
import fix_page
import restore_page
import mission_page
import vd_page
import ddos_page
import partners_page
import dl_page
import rating_page
import go_links
import nofollow
import flow_block
import prose_fx
import cases_page
import adv
import about_page
import hashlib

# 12.12 (Ник: «переноси на боевой»): --prod — для rebornlab.ru: Метрика, плашка cookie, индексация и SEO старой главной остаются.
#   На se: /usr/local/bin/rebornlab-pull после git pull запускает  skin.py --prod /var/www/rebornlab-nx/<версия>  и переключает ссылку /var/www/rebornlab-live.
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = os.path.join(REPO, 'drafts/redesign/site')
PROD = '--prod' in sys.argv
OUT = [a for a in sys.argv[1:] if not a.startswith('--')][0]

EXCL = ['.git', 'drafts', 'src', 'content', '_live', '_removed-1112', '__pycache__', 'node_modules',
        '*.md', '*.py', '*.mjs', 'CNAME', 'tools-*', '.DS_Store', '.gitignore', 'package.json', 'package-lock.json']
if not PROD:
    EXCL += ['demo', '*.txt', 'google*.html', 'yandex_*.html', '2e7953*.html']
os.makedirs(OUT, exist_ok=True)
subprocess.run(['rsync', '-a', '--delete'] + [f'--exclude={e}' for e in EXCL] + ['--exclude=/nx', REPO + '/', OUT + '/'], check=True)

# ── новая главная и её файлы в /nx/ ──
NX = os.path.join(OUT, 'nx')
if os.path.isdir(NX):
    shutil.rmtree(NX)
for d in ('img', 'js', 'fonts'):
    shutil.copytree(os.path.join(SITE, d), os.path.join(NX, d))
for f in ('style.css', 'app.js'):
    shutil.copy(os.path.join(SITE, f), os.path.join(NX, f))
home = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read()
# 24.12 Ник: «пишется 30, на самом деле 31» — число кейсов считаем из src/cases.mjs
_ncs = len(re.findall(r"\bslug: '", open(os.path.join(ROOT if 'ROOT' in globals() else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'), 'src', 'cases.mjs'), encoding='utf-8').read()))
_w = 'кейс' if _ncs % 10 == 1 and _ncs % 100 != 11 else 'кейса' if 2 <= _ncs % 10 <= 4 and not 12 <= _ncs % 100 <= 14 else 'кейсов'
home = home.replace('Все КЕЙСОВ_N', f'Все {_ncs} {_w}')
home = re.sub(r'(href|src)="(style\.css|app\.js|js/|img/|fonts/)', lambda m: f'{m.group(1)}="/nx/{m.group(2)}', home)
home = home.replace('https://rebornlab.ru/', '/')
home = home.replace('href="#top" class="on">Главная', 'href="/" class="on">Главная')

# ── шапка и подвал главной → общие для всех страниц (классы nx-*) ──
CLS = ['hdr-in', 'hdr-ic', 'hdr', 'brand-r', 'brand-t', 'brand', 'nav', 'burger', 'mnav-hi-e', 'mnav-hi', 'mnav-ic', 'mnav', 'ftr-mnt', 'ftr-in', 'ftr-brand',
       'ftr-ic', 'ftr-low', 'ftr', 'fcol', 'wrap', 'on', 'sc']
def nxcls(html):
    def fix(m):
        return 'class="' + ' '.join(('nx-' + c) if c in CLS else c for c in m.group(1).split()) + '"'
    return re.sub(r'class="([^"]*)"', fix, html)
sprite = re.search(r'<svg width="0" height="0".*?</svg>\n', home, re.S).group(0)
hdr = re.search(r'<header class="hdr".*?</header>\n<div class="mnav".*?\n</div>\n', home, re.S).group(0)
ftr = re.search(r'<footer class="ftr">.*?</footer>\n', home, re.S).group(0)
hdr = nxcls(hdr).replace('<a href="/" class="nx-on">Главная</a>', '<a href="/">Главная</a>').replace('href="#', 'href="/#')
hdr = hdr.replace('<div class="nx-hdr-ic">', '<div class="nx-hdr-ic"><button class="nx-srch" type="button" aria-label="Поиск по сайту" data-search><svg viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M16.5 16.5 21 21M18 11a7 7 0 1 1-14 0 7 7 0 0 1 14 0z"/></svg></button>')
ftr = nxcls(ftr).replace('href="#', 'href="/#').replace('use href="/#', 'use href="#')
hdr = hdr.replace('use href="/#', 'use href="#')
SHELL = sprite + hdr
SRCH_BTN = '<button class="nx-srch" type="button" aria-label="Поиск по сайту" data-search><svg viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M16.5 16.5 21 21M18 11a7 7 0 1 1-14 0 7 7 0 0 1 14 0z"/></svg></button>'
home = home.replace('<div class="hdr-ic">', '<div class="hdr-ic">' + SRCH_BTN, 1)
home = home.replace('</body>', '<script src="/nx/search.js?v=SKV" defer></script>\n</body>', 1)
if PROD:
    old = open(os.path.join(REPO, 'index.html'), encoding='utf-8').read()
    oh = old[old.index('<title>'):old.index('</head>')]
    oh = re.sub(r'<link rel="stylesheet"[^>]*>\n?', '', oh)
    oh = oh.replace('<meta name="theme-color" content="#08090a">', '<meta name="theme-color" content="#ffffff">')
    home = re.sub(r'<title>.*?</title>\n', '', home, count=1, flags=re.S)
    home = re.sub(r'<meta name="(robots|description)"[^>]*>\n', '', home)
    home = re.sub(r'<link rel="icon"[^>]*>\n', '', home, count=1)
    home = home.replace('<meta name="viewport" content="width=device-width, initial-scale=1">\n', '<meta name="viewport" content="width=device-width, initial-scale=1">\n' + oh, 1)
    ck = re.search(r'<div class="cookie" id="cookie".*?</div></div>', old, re.S)
    if ck:
        home = home.replace('</body>', ck.group(0) + '\n<script src="/nx/cookie.js?v=SKV" defer></script>\n</body>', 1)


# ── стили оболочки: блоки шапки и подвала из style.css с классами и переменными nx- ──
css = open(os.path.join(SITE, 'style.css'), encoding='utf-8').read()
blk = css[css.index('/* ── шапка ── */'):css.index('/* ── первый экран ── */')] + css[css.index('/* подвал */'):css.index('@media (prefers-reduced-motion', css.index('/* подвал */'))]   # 12.12: ищем конец ПОСЛЕ подвала (выше есть своё reduced-motion у меню)
blk = re.sub(r'\.(' + '|'.join(sorted(CLS, key=len, reverse=True)) + r')(?![\w-])', r'.nx-\1', blk)
blk = re.sub(r'var\(--', 'var(--nx-', blk)
blk = blk.replace('url(img/', 'url(/nx/img/')
root = re.search(r':root\{(.*?)\}', css, re.S).group(1)
root = re.sub(r'--([\w-]+):', r'--nx-\1:', root)
shell_css = ('/* оболочка нового дизайна для внутренних страниц (skin.py) */\n:root{' + root + '}\n'
             '.nx-hdr,.nx-ftr,.nx-mnav{font-family:var(--nx-font);color:var(--nx-ink);-webkit-font-smoothing:antialiased}\n'
             '.nx-hdr *,.nx-ftr *,.nx-mnav *{box-sizing:border-box}.nx-hdr svg,.nx-ftr svg,.nx-mnav svg{display:block}\n'
             '.nx-wrap{width:min(1320px,100% - 48px);margin-inline:auto}@media (max-width:640px){.nx-wrap{width:calc(100% - 36px)}}\n'
             '.nx-hdr a,.nx-ftr a,.nx-mnav a{color:inherit;text-decoration:none}\n'
             '.nx-srch{width:22px;height:22px;padding:0;border:0;background:none;color:var(--nx-ink);cursor:pointer}.nx-srch svg{width:100%;height:100%}.nx-srch:hover{color:var(--nx-g-2)}\n'
             + blk
             + '@media (max-width:1180px){.nx-hdr .nx-hdr-ic{display:flex!important;margin-left:auto;margin-right:14px}.nx-hdr-ic a{display:none!important}}\n')
open(os.path.join(NX, 'shell.css'), 'w', encoding='utf-8').write(shell_css)
open(os.path.join(NX, 'skin.css'), 'w', encoding='utf-8').write(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'skin.css'), encoding='utf-8').read() + svc_icons.CSS + svc_page.CSS + gen_pages.CSS + migr_page.CSS + sec_page.CSS + journal_page.CSS + auto_page.CSS + tg_page.CSS + ai_page.CSS + fix_page.CSS + restore_page.CSS + mission_page.CSS + vd_page.CSS + ddos_page.CSS + partners_page.CSS + dl_page.CSS + rating_page.CSS + go_links.CSS + prose_fx.CSS + cases_page.CSS + adv.CSS + about_page.CSS + flow_block.CSS + news_page.CSS)
open(os.path.join(NX, 'shell.js'), 'w', encoding='utf-8').write(r"""// меню и подсветка раздела в новой шапке
(() => {
  const h = document.querySelector('.nx-hdr'); if (!h) return
  addEventListener('scroll', () => h.classList.toggle('nx-sc', scrollY > 8), { passive: true })
  const b = document.getElementById('burger'), m = document.getElementById('mnav')
  const close = () => { m.hidden = true; b.setAttribute('aria-expanded', 'false'); document.body.style.overflow = '' }
  b.addEventListener('click', () => { const o = m.hidden; m.hidden = !o; b.setAttribute('aria-expanded', String(o)); document.body.style.overflow = o ? 'hidden' : '' })
  m.addEventListener('click', e => { if (e.target.closest('a')) close() })
  addEventListener('resize', () => { if (innerWidth > 1180) close() })
  const p = location.pathname
  document.querySelectorAll('.nx-nav a').forEach(a => { const u = a.getAttribute('href'); if (u.length > 1 && !u.startsWith('/#') && p.startsWith(u)) a.classList.add('nx-on') })
})()
""")

# ── поиск и cookie для новой главной (на остальных страницах их делает старый main.js) ──
mj = open(os.path.join(REPO, 'src/main.js'), encoding='utf-8').read()
core = mj[mj.index('/*SEARCH-CORE:START*/'):mj.index('/*SEARCH-CORE:END*/')]
a = mj.index('// 09.11: поиск по всему сайту'); b = mj.index('})();', a) + 5
open(os.path.join(NX, 'search.js'), 'w', encoding='utf-8').write('// поиск по сайту для новой главной — вырезан из src/main.js при сборке (skin.py)\n' + core + '\n' + mj[a:b] + '\n')
open(os.path.join(NX, 'cookie.js'), 'w', encoding='utf-8').write(r"""// Метрика и плашка cookie на новой главной — как в src/main.js (11.12: «Принять / Отклонить», отказ выключает Метрику)
(() => {
  window.RL_LOAD_METRIKA && window.RL_LOAD_METRIKA()
  const ck = document.getElementById('cookie'); let agreed = false
  try { agreed = localStorage.getItem('rl_cookie_ok') !== null } catch (e) {}
  if (ck && !agreed) {
    ck.hidden = false
    document.getElementById('cookie-ok').addEventListener('click', () => { try { localStorage.setItem('rl_cookie_ok', '1') } catch (e) {} ck.hidden = true })
    const no = document.getElementById('cookie-no')
    if (no) no.addEventListener('click', () => {
      try { localStorage.setItem('rl_cookie_ok', '0') } catch (e) {}
      if (window.RL_METRIKA) window['disableYaCounter' + window.RL_METRIKA] = true
      document.cookie.split(';').forEach(c => { const n = c.split('=')[0].trim(); if (/^_ym|^yandexuid|^yabs/.test(n)) { document.cookie = n + '=; Max-Age=0; path=/'; document.cookie = n + '=; Max-Age=0; path=/; domain=.' + location.hostname } })
      ck.hidden = true
    })
  }
  document.querySelectorAll('[data-goal]').forEach(a => a.addEventListener('click', () => { if (window.ym && window.RL_METRIKA) ym(window.RL_METRIKA, 'reachGoal', a.getAttribute('data-goal')) }))
  document.querySelectorAll('a[href^="https://t.me/"]').forEach(a => { if (!a.dataset.goal) a.addEventListener('click', () => { if (window.ym && window.RL_METRIKA) ym(window.RL_METRIKA, 'reachGoal', 'telegram') }) })
})()
""")
HOME_CSS = r"""
/* главная: окно поиска и плашка cookie (на остальных страницах — из styles.css) */
.nx-home-x .srch{position:fixed;inset:0;z-index:200;display:none;background:rgba(10,20,14,.55);padding:72px 16px 16px;overflow-y:auto;font-family:var(--font)}
.srch.on{display:block}.srch-box{max-width:640px;margin:0 auto;background:#fff;color:#16201a;box-shadow:0 20px 60px rgba(0,0,0,.35);border:1px solid #e2e8e3;border-radius:18px;overflow:hidden}
.srch-top{display:flex;align-items:center;gap:8px;padding:8px 8px 8px 16px;border-bottom:1px solid #e2e8e3}
.srch-top input{flex:1;min-width:0;font:inherit;font-size:17px;padding:11px 4px;background:transparent;border:0;outline:0;color:#16201a}.srch-top input::-webkit-search-cancel-button{display:none}
.srch-x{width:40px;height:40px;flex:none;border:0;border-radius:50%;background:#eef2ef;color:#16201a;font-size:22px;line-height:1;cursor:pointer}
.srch-r a{display:block;padding:12px 18px;color:inherit;text-decoration:none;border-top:1px solid #e2e8e3}.srch-r a:first-child{border-top:0}.srch-r a:hover,.srch-r a.sel{background:#eef7ec}
.srch-r i{font-style:normal;font-size:11px;letter-spacing:.05em;text-transform:uppercase;color:#2f8a3a}
.srch-r b{display:block;font-size:15.5px;font-weight:600;line-height:1.35;margin-top:2px;overflow-wrap:anywhere}.srch-r span{display:block;font-size:13.5px;color:#5d6b62;margin-top:2px;overflow-wrap:anywhere}
.srch-e{padding:18px;color:#5d6b62;font-size:15px;line-height:1.5}.srch-r .srch-e a{display:inline;padding:0;border:0;color:#2f8a3a}
.srch-f{padding:12px 18px 4px;color:#5d6b62;font-size:13px}.srch-r .srch-f .srch-fq{display:inline;margin:0;font-size:inherit;font-weight:600;color:#16201a}
body.srch-lock{overflow:hidden}
.hdr-ic .nx-srch{width:22px;height:22px;padding:0;border:0;background:none;color:var(--ink);cursor:pointer}.hdr-ic .nx-srch svg{width:100%;height:100%}.hdr-ic .nx-srch:hover{color:var(--g-2)}
@media (max-width:1180px){.hdr .hdr-ic{display:flex!important;margin-left:auto;margin-right:14px}.hdr-ic a{display:none!important}}
.cookie{position:fixed;left:12px;bottom:12px;z-index:80;max-width:460px;display:flex;gap:12px;align-items:center;padding:12px 12px 12px 16px;background:rgba(255,255,255,.97);border:1px solid #e2e8e3;border-radius:16px;box-shadow:0 8px 30px rgba(22,24,29,.14);font-family:var(--font)}
.cookie[hidden]{display:none}.cookie p{margin:0;flex:1;font-size:12.5px;line-height:1.4;color:#3c4741}.cookie a{color:#16201a}
.cookie .ck-btns{display:flex;gap:8px;flex:none}.cookie .btn{padding:8px 14px;border-radius:10px;font:600 14px var(--font);cursor:pointer;border:1px solid #2f8a3a}
.cookie .btn-acc{background:#2f8a3a;color:#fff}.cookie .btn-ghost{background:#fff;color:#2f8a3a}
@media (max-width:560px){.cookie{right:12px;max-width:none;flex-direction:column;align-items:stretch}.cookie .btn{flex:1}}
""".replace('.nx-home-x .srch{', '.srch{')
css_home = open(os.path.join(NX, 'style.css'), encoding='utf-8').read() + HOME_CSS
open(os.path.join(NX, 'style.css'), 'w', encoding='utf-8').write(css_home)

# ── favicon (Ник 12.12: «favicon тоже обнови»): новая R на белом; /favicon.ico — для Яндекса ──
FAV_OLD = '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">'
FAV = ('<link rel="icon" href="/nx/img/favicon.svg?v=2" type="image/svg+xml">\n<link rel="icon" href="/nx/img/favicon-32.png?v=2" sizes="32x32" type="image/png">\n'
       '<link rel="apple-touch-icon" href="/nx/img/favicon-180.png?v=2">')
shutil.copy(os.path.join(NX, 'img/favicon.ico'), os.path.join(OUT, 'favicon.ico'))
shutil.copy(os.path.join(NX, 'img/favicon.svg'), os.path.join(OUT, 'assets/favicon.svg'))
home = home.replace(FAV_OLD, FAV)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(home)

# ── хлебные крошки старых страниц → как в кейсах (Ник 12.12: «одна и та же высота») ──
HOME_IC = svc_page.I['home']
def nx_crumbs(html):
    def rep(m):
        parts = [x.strip() for x in m.group(2).split(' / ')]
        out = []
        for i, x in enumerate(parts):
            out.append(x if x.startswith('<a') else f'<span>{x}</span>')
        return f'<nav class="sv-crumb nx-crumb" aria-label="Хлебные крошки"><a href="/" aria-label="Главная">{HOME_IC}</a>›' + '›'.join(out) + '</nav>'
    return re.sub(r'<div class="(crumbs|cs-crumbs)">(.*?)</div>', rep, html, count=1, flags=re.S)

# ── все страницы сайта ──
SKV = hashlib.md5(open(os.path.join(NX, 'skin.css'), 'rb').read() + open(os.path.join(NX, 'shell.css'), 'rb').read() + css_home.encode() + open(os.path.join(NX, 'search.js'), 'rb').read()).hexdigest()[:8]
home = home.replace('/nx/style.css?v=11', '/nx/style.css?v=' + SKV).replace('?v=SKV', '?v=' + SKV)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(home)
HEAD_ADD = ('' if PROD else '<meta name="robots" content="noindex, nofollow">\n') + '<link rel="stylesheet" href="/nx/shell.css?v=' + SKV + '">\n<link rel="stylesheet" href="/nx/skin.css?v=' + SKV + '">\n'
# 12.12 Ник: новая страница /missiya/ — из собранной about/index.html (шапка, подвал, Метрика), в меню «Миссия»
_ab = os.path.join(OUT, 'about', 'index.html')
if os.path.exists(_ab):
    os.makedirs(os.path.join(OUT, 'missiya'), exist_ok=True)
    open(os.path.join(OUT, 'missiya', 'index.html'), 'w', encoding='utf-8').write(mission_page.page(open(_ab, encoding='utf-8').read()))
    # 24.12 Ник: лендинг «Веб-доктор» (личная работа Николая, без цены и форм) — так же из about/index.html
    os.makedirs(os.path.join(OUT, 'veb-doktor'), exist_ok=True)
    open(os.path.join(OUT, 'veb-doktor', 'index.html'), 'w', encoding='utf-8').write(vd_page.page(open(_ab, encoding='utf-8').read()))
    os.makedirs(os.path.join(OUT, 'zashchita-ot-ddos'), exist_ok=True)   # 25.12 Ник: лендинг «Защита от DDoS»
    open(os.path.join(OUT, 'zashchita-ot-ddos', 'index.html'), 'w', encoding='utf-8').write(ddos_page.page(open(_ab, encoding='utf-8').read()))
    os.makedirs(os.path.join(OUT, 'partners'), exist_ok=True)   # 26.12 Ник: «Технический партнёр для веб-студий»
    open(os.path.join(OUT, 'partners', 'index.html'), 'w', encoding='utf-8').write(partners_page.page(open(_ab, encoding='utf-8').read()))
n = bad = 0
for dp, dn, fn in os.walk(OUT):
    if dp.startswith(NX):
        continue
    for f in fn:
        if not f.endswith('.html') or (dp == OUT and f == 'index.html'):
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding='utf-8').read()
        s2, k1 = re.subn(r'<header class="hdr">.*?</header>\n?', lambda m: SHELL, s, count=1, flags=re.S)
        s2, k2 = re.subn(r'<footer class="ftr">.*?</footer>\n?', lambda m: ftr, s2, count=1, flags=re.S)
        if not k1:
            bad += 1
            continue
        if not PROD:
            s2 = re.sub(r'<script>window\.RL_METRIKA.*?</script>\n?', '', s2, flags=re.S)
            s2 = re.sub(r'<div class="cookie" id="cookie".*?</div></div>\n?', '', s2, flags=re.S)
            s2 = s2.replace('<meta name="robots" content="index, follow">', '')
        s2 = s2.replace('</head>', HEAD_ADD + '</head>', 1).replace(FAV_OLD, FAV)
        if 'class="svh-i"' in s2:
            s2 = svc_icons.apply(s2)
        rel = os.path.relpath(dp, OUT)
        if rel == 'about':
            s2 = about_page.build(s2)
        if rel == 'vosstanovlenie-sajta':
            s2 = gen_pages.restore(s2)
        if rel == 'hosting/reyting-2027':   # 12.12 Ник: рейтинг по макету, цифры — из mk_rating2027.py
            s2 = rating_page.build(s2)
        s2 = go_links.apply(rel, s2)   # 12.12 Ник: партнёрские ссылки на страницах мониторинга
        if rel == 'journal':   # 12.12 Ник: журнал по макету, без подписки и без страниц с номерами
            s2 = journal_page.build(s2)
        if rel == 'cases':
            s2 = cases_page.build(s2)
        if rel in dl_page.PAGES:   # 25.12 Ник: тёмные лендинги услуг с тарифами
            s2 = dl_page.build(s2, rel)
        elif rel in svc_page.PAGES:
            s2 = svc_page.build(s2, rel)
            s2 = svc_icons.apply(s2)
        elif rel.startswith('services/') or rel in ('servery', 'monitoring-saitov'):
            s2 = svc_icons.service_page(s2, rel)
        if rel == 'services' or (rel in adv.FAST and rel not in dl_page.PAGES):
            s2 = adv.apply(s2, rel, n)
        if rel == 'services':   # 12.12 Ник (Image #83): «Как мы работаем» по макету
            s2 = flow_block.apply(s2)
        if rel == 'services':   # 12.12 Ник: «делаем быстро» — справа от заголовка, чтобы услуги были видны на первом экране
            hb = adv.hub(); k = s2.find(hb); a0 = s2.find('<div class="wrap page-hd">')
            if 0 <= a0 < k:
                hd = s2[a0 + len('<div class="wrap page-hd">'):k]
                hd = hd[:hd.rfind('</div>')]
                s2 = s2[:a0] + '<div class="wrap svh-top"><div class="page-hd">' + hd + '</div>' + hb[len('<div class="wrap">'):-len('</div>')] + '</div>' + s2[k + len(hb):]
        s2 = nx_crumbs(s2)
        if news_page.has(rel):   # 13.12 Ник (Image #88): новости в своём шаблоне — drafts/redesign/news/<slug>.json
            s2 = news_page.build(s2, rel)
        if 'class="sv ' in s2:   # 12.12 Ник: «h1 один, h2–h3 по сути» — карточка консультации не заголовок
            s2 = re.sub(r'(<div class="sv-cons">.*?)<h3>(.*?)</h3>', r'\1<p class="sv-cons-h">\2</p>', s2, count=1, flags=re.S)
        if rel.startswith('services/') or rel.startswith('journal/'):
            s2 = s2.replace('<body', '<body data-nx="svc"', 1)
        s2 = s2.replace('</body>', '<script src="/nx/shell.js?v=1" defer></script>\n</body>', 1)
        open(p, 'w', encoding='utf-8').write(s2)
        n += 1
print('страниц в новом дизайне:', n, 'без старой шапки (оставлены как есть):', bad)

# 12.12 Ник: «закрой все внешние ссылки на сайте в nofollow» — последним проходом по ВСЕМ страницам (главная, /nx/, старые)
nf = 0
for dp, dn, fn in os.walk(OUT):
    for f in fn:
        if f.endswith('.html'):
            p = os.path.join(dp, f)
            s = open(p, encoding='utf-8').read()
            if not os.path.relpath(p, OUT).startswith('demo/'):   # /demo/ закрыт в robots, там сайты клиентов
                s2 = nofollow.unlink(s)
                if os.path.relpath(p, OUT).startswith('journal/'):
                    s2 = nofollow.journal_body(s2)
                s2 = nofollow.apply(s2)
            else:
                s2 = nofollow.apply(s)
            if s2 != s:
                open(p, 'w', encoding='utf-8').write(s2)
                nf += 1
print('nofollow проставлен на страницах:', nf, '· чужих ссылок снято:', len(nofollow.log))
