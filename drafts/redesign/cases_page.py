# 12.12.2026 (Ник, макет «Проекты, которые работают прямо сейчас»): /cases/ в новом дизайне.
# Только настоящие снимки сайтов (assets/cases/<img>.jpg) и цифры из src/cases.mjs. Отзывы и контакты — со старой страницы (настоящие).
import json, os, re, subprocess
from svc_page import I

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BIG = ['funlight', 'vellum', 'ommatech', 'electricbrakes']
MID = ['turkprivod', 'vak-academy', 'tkanimix']


def load():
    js = 'import("./src/cases.mjs").then(m=>console.log(JSON.stringify(m.CASES.map(c=>({slug:c.slug,img:c.img,type:c.type,rd:!!c.redesign,cc:!!c.concept,name:c.name,domain:c.domain,industry:c.industry,title:c.title||"",year:c.year||"",metrics:c.metrics||[]})))))'
    return json.loads(subprocess.check_output(['node', '-e', js], cwd=REPO))


TYPES = {'build': 'Разработка', 'rescue': 'Восстановление', 'optimize': 'Оптимизация', 'concept': 'Концепт'}


def shot(c, cls, eager=False):
    return (f'<div class="{cls}"><div class="cx-bar"><i></i><i></i><i></i><span>{c["domain"]}</span></div>'
            f'<img src="/assets/cases/{c["img"]}.jpg" alt="{c["name"]}: {c["industry"]}" width="1440" height="900"{"" if eager else " loading=\"lazy\""} decoding="async"></div>')


def tags(c):
    t = f'<span class="cx-tg cx-tg-{c["type"]}">{TYPES.get(c["type"], "Проект")}</span>'
    if c['rd']:
        t += '<span class="cx-tg cx-tg-rd">Редизайн</span>'
    if c.get('cc') and c['type'] != 'concept':
        t += '<span class="cx-tg cx-tg-concept">Концепт</span>'
    return t + (f'<span class="cx-yr">{c["year"]}</span>' if c['year'] else '')


def nums(c, n):
    ms = c['metrics'][:n]
    if not ms:
        return ''
    return '<div class="cx-n">' + ''.join(f'<div><b>{m[0]}</b><small>{m[1] if len(m) > 1 else ""}</small></div>' for m in ms) + '</div>'


# 24.12.2026 (Ник: «где-то очень мелко, глаза не видят — не так стильно, страница важная для работы»):
# все кейсы — крупными карточками в 2 колонки (снимок ~640 px вместо ~250), заголовок кейса крупно, 2 цифры, тип и месяц;
# первый (самый свежий) — во всю ширину. Фильтр — плитками со счётчиками.
def card(c, first=False):
    attrs = f'data-type="{c["type"]}" data-rd="{1 if c["rd"] else 0}" data-cc="{1 if c.get("cc") else 0}"'
    return (f'<a class="cx{" cx-one" if first else ""}" href="/cases/{c["slug"]}/" {attrs}>'
            f'<div class="cx-pic">{shot(c, "cx-s", first)}</div>'
            f'<div class="cx-t"><div class="cx-tags">{tags(c)}</div>'
            f'<p class="cx-nm">{c["name"]} <span>· {c["industry"]}</span></p>'
            f'<h3>{c["title"] or c["industry"]}</h3>{nums(c, 3 if first else 2)}'
            f'<span class="cx-more">Смотреть кейс {I["arrow"]}</span></div></a>')


def build(html):
    C = load()
    n = len(C)
    cnt = lambda f: sum(1 for c in C if f(c))
    chips = [('', 'Все проекты', n), ('build', 'Разработка', cnt(lambda c: c['type'] == 'build')), ('rescue', 'Восстановление', cnt(lambda c: c['type'] == 'rescue')),
             ('rd', 'Редизайн', cnt(lambda c: c['rd'])), ('concept', 'Концепты', cnt(lambda c: c['type'] == 'concept' or c.get('cc')))]
    flt = ''.join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if not k else "false"}"><b>{q}</b><span>{t}</span></button>' for k, t, q in chips)
    cards = ''.join(card(c, i == 0) for i, c in enumerate(C))
    hero_c = next((c for c in C if c['slug'] == 'funlight'), C[0])
    top = f'''
<div class="sv cx-page">
<section class="sv-hero cx-hero"><div class="sv-w sv-hero-in">
  <div>
    <nav class="sv-crumb" aria-label="Хлебные крошки"><a href="/" aria-label="Главная">{I["home"]}</a>›<a href="/">Главная</a>›<span>Кейсы</span></nav>
    <p class="sv-k">Кейсы · {n} проектов</p>
    <h1>Проекты, которые работают <em>прямо сейчас.</em></h1>
    <p class="sv-lead">Разработка, редизайн, восстановление и концепты. У каждого живого проекта — ссылка: откройте сайт и проверьте сами. Цифры — из наших замеров, без округлений в большую сторону.</p>
  </div>
  <div class="cx-lap" aria-hidden="true"><div class="cx-lap-scr">{shot(hero_c, "cx-s", True)}</div><div class="cx-lap-base"></div></div>
</div></section>
<section class="sv-sec cx-sec"><div class="sv-w">
  <div class="cx-flt" role="group" aria-label="Фильтр кейсов">{flt}</div>
  <div class="cx-all" id="cx-all">{cards}</div>
</div></section>
</div>
<script>(()=>{{const w=document.getElementById('cx-all'),bs=document.querySelectorAll('.cx-flt button');bs.forEach(b=>b.addEventListener('click',()=>{{const f=b.dataset.f;bs.forEach(x=>x.setAttribute('aria-pressed',x===b));w.classList.toggle('cx-f',!!f);w.querySelectorAll('.cx').forEach(c=>{{c.hidden=!!f&&!(f==='rd'?c.dataset.rd==='1':c.dataset.type===f||(f==='concept'&&c.dataset.cc==='1'))}})}}))}})()</script>
'''
    a = html.find('<main>') + 6
    i = html.find('<section class="px-sec" style="padding-top:0">', a)  # отзывы — со старой страницы
    if i < 0:
        return html
    return html[:a] + top + html[i:]


CSS = r"""
/* ── /cases/ в новом дизайне (cases_page.py; 24.12 — крупные карточки) ── */
.cx-hero .sv-hero-in{min-height:440px}
.cx-hero h1 em{display:inline}
.cx-lap{position:relative;width:min(560px,100%);margin-inline:auto;transform:perspective(1400px) rotateY(-12deg) rotateX(3deg)}
.cx-lap-scr{border-radius:14px 14px 4px 4px;background:#141a17;padding:10px;box-shadow:0 40px 70px -34px rgba(0,0,0,.6),inset 0 0 0 2px #2b332f}
.cx-lap-scr .cx-s{border-radius:6px}
.cx-lap-base{height:14px;margin:0 -7%;border-radius:2px 2px 14px 14px;background:linear-gradient(180deg,#e7eaec,#b5bbbf);box-shadow:0 18px 24px -14px rgba(0,0,0,.5)}
.cx-s{overflow:hidden;background:#fff;border-radius:12px;border:1px solid rgba(22,25,27,.1)}
.cx-bar{display:flex;align-items:center;gap:5px;height:22px!important;box-sizing:border-box;padding:0 9px;background:#f1f3f2;border-bottom:1px solid rgba(22,25,27,.08);font-size:10.5px;color:#6b7378;white-space:nowrap;overflow:hidden}
.cx-bar i{width:6px;height:6px;border-radius:50%;background:#d4d8d6;flex:none}.cx-bar span{margin-left:6px;overflow:hidden;text-overflow:ellipsis}
.cx-page .cx-bar{gap:6px;height:28px!important;padding:0 12px;font-size:12.5px;color:#5d656b}.cx-page .cx-bar i{width:8px;height:8px}.cx-page .cx-bar span{margin-left:8px}
.cx-s img{display:block;width:100%!important;height:auto!important;max-height:none!important;aspect-ratio:16/10!important;object-fit:cover;object-position:top;margin:0!important;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}
.cx-sec{padding-top:12px!important}
.cx-flt{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin:0 0 34px}
.cx-flt button{display:flex;flex-direction:column;align-items:flex-start;gap:6px;padding:18px 20px;border-radius:18px;border:1px solid var(--line);background:#fbfcfb;color:var(--ink);cursor:pointer;text-align:left;font-family:"Onest",sans-serif;transition:background .2s,border-color .2s,transform .2s,box-shadow .2s}
.cx-flt button b{font-size:38px;line-height:1;font-weight:700;letter-spacing:-.04em;color:var(--g)}
.cx-flt button span{font-size:16px;font-weight:600}
.cx-flt button:hover{border-color:var(--g2);transform:translateY(-2px)}
.cx-flt button[aria-pressed=true]{background:var(--g);border-color:var(--g);color:#fff;box-shadow:0 18px 34px -20px rgba(31,107,42,.8)}.cx-flt button[aria-pressed=true] b{color:#fff}
.cx-all{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.cx{position:relative;display:flex;flex-direction:column;border-radius:24px;overflow:hidden;background:#fbfcfb;border:1px solid var(--line);box-shadow:0 1px 2px rgba(20,30,25,.05),0 24px 50px -36px rgba(20,40,30,.5);color:var(--ink)!important;text-decoration:none!important;transition:transform .35s,box-shadow .35s}
.cx:hover{transform:translateY(-5px);box-shadow:0 1px 2px rgba(20,30,25,.05),0 34px 60px -30px rgba(20,40,30,.55)}
.cx:hover .cx-s img{transform:scale(1.03)}
.cx[hidden]{display:none}
.cx-pic{padding:18px 18px 0;background:linear-gradient(180deg,#eef2ef,#f6f8f6)}
.cx-pic .cx-s{border-radius:12px 12px 0 0;border-bottom:0;box-shadow:0 -10px 30px -22px rgba(20,40,30,.5)}
.cx-t{display:flex;flex-direction:column;gap:12px;padding:24px 28px 28px;flex:1}
.cx-tags{display:flex;flex-wrap:wrap;align-items:center;gap:8px}
.cx-tg{display:inline-flex;padding:5px 11px;border-radius:99px;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;background:#eef1ef;color:var(--ink2)}
.cx-tg-build{background:#e4efe3;color:var(--g)}.cx-tg-rescue{background:#fdeedd;color:#9a5a12}.cx-tg-optimize{background:#e3edfb;color:#2c5ea8}.cx-tg-rd{background:#efe6fb;color:#6b3fb0}.cx-tg-concept{background:transparent;box-shadow:inset 0 0 0 1px var(--line);color:var(--ink2)}
.cx-yr{font-size:13.5px;color:var(--mute);margin-left:4px}
.cx-nm{margin:4px 0 0;font-size:15px;font-weight:700;color:var(--ink)}.cx-nm span{font-weight:400;color:var(--mute)}
.cx h3{margin:0;font-size:25px;font-weight:700;letter-spacing:-.022em;line-height:1.2}
.cx-n{display:flex;flex-wrap:wrap;gap:14px 34px;margin-top:6px;padding-top:16px;border-top:1px solid var(--line)}
.cx-n div{min-width:0;max-width:15em}.cx-n b{display:block;font-size:28px;line-height:1.05;font-weight:700;letter-spacing:-.03em;color:var(--g)}.cx-n small{display:block;margin-top:5px;font-size:14px!important;line-height:1.35;color:var(--mute)}
.cx-more{display:inline-flex;align-items:center;gap:8px;margin-top:auto;padding-top:8px;font-size:15.5px;font-weight:700;color:var(--g)}
.cx-more svg{width:18px;height:18px;transition:transform .25s}.cx:hover .cx-more svg{transform:translateX(4px)}
.cx-one{grid-column:1/-1;display:grid;grid-template-columns:1.25fr 1fr}
.cx-one .cx-pic{padding:28px 0 28px 28px;display:flex;align-items:center}
.cx-one .cx-pic .cx-s{border-radius:12px;border-bottom:1px solid rgba(22,25,27,.1);box-shadow:0 30px 60px -34px rgba(20,40,30,.6);width:100%}
.cx-one .cx-t{padding:40px 40px 36px;justify-content:center}
.cx-one h3{font-size:clamp(26px,2.4vw,34px)}
.cx-f .cx-one{grid-column:auto;display:flex}.cx-f .cx-one .cx-pic{padding:18px 18px 0;display:block}.cx-f .cx-one .cx-t{padding:24px 28px 28px}.cx-f .cx-one h3{font-size:25px}
@media (max-width:1100px){.cx-flt{grid-template-columns:repeat(3,1fr)}.cx-one{grid-template-columns:1fr 1fr}.cx-one .cx-t{padding:30px}}
@media (max-width:1000px){.cx-lap{width:min(520px,92%)}}
@media (max-width:860px){.cx-all{grid-template-columns:1fr;gap:20px}.cx-one{display:flex}.cx-one .cx-pic{padding:14px 14px 0;display:block}.cx-one .cx-pic .cx-s{border-radius:12px 12px 0 0;border-bottom:0}.cx-one .cx-t{padding:22px}}
@media (max-width:640px){.cx-flt{display:flex;overflow-x:auto;gap:8px;margin:0 -18px 22px;padding:0 18px 4px;scrollbar-width:none}.cx-flt::-webkit-scrollbar{display:none}
 .cx-flt button{flex:none;padding:12px 16px;border-radius:14px;gap:3px}.cx-flt button b{font-size:26px}.cx-flt button span{font-size:14px}
 .cx-pic{padding:12px 12px 0}.cx-t{padding:18px 18px 22px;gap:10px}.cx h3,.cx-one h3,.cx-f .cx-one h3{font-size:21px}.cx-n{gap:12px 24px}.cx-n b{font-size:23px}.cx-n small{font-size:13px}.cx-page .cx-bar{height:22px!important;font-size:10.5px}.cx-lap{transform:none}}
"""
