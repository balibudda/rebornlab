# 12.12.2026 (Ник, макет «Проекты, которые работают прямо сейчас»): /cases/ в новом дизайне.
# Только настоящие снимки сайтов (assets/cases/<img>.jpg) и цифры из src/cases.mjs. Отзывы и контакты — со старой страницы (настоящие).
import json, os, re, subprocess
from svc_page import I

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BIG = ['funlight', 'vellum', 'ommatech', 'electricbrakes']
MID = ['turkprivod', 'vak-academy', 'tkanimix']


def load():
    js = 'import("./src/cases.mjs").then(m=>console.log(JSON.stringify(m.CASES.map(c=>({slug:c.slug,img:c.img,type:c.type,rd:!!c.redesign,cc:!!c.concept,name:c.name,domain:c.domain,industry:c.industry,metrics:c.metrics||[]})))))'
    return json.loads(subprocess.check_output(['node', '-e', js], cwd=REPO))


def mic(label):
    l = label.lower()
    for k, i in (('гб', 'db'), (' с', 'bolt'), ('товар', 'cart'), ('адрес', 'link'), ('страниц', 'page'), ('стат', 'page'), ('запис', 'search'), ('карт', 'layers')):
        if k in ' ' + l:
            return i
    return 'chart'


def metrics(c, n):
    out = ''
    for m in c['metrics'][:n]:
        v, lab = m[0], (m[1] if len(m) > 1 else '')
        out += f'<div>{I[mic(lab + " " + v)]}<p><b>{v}</b><small>{lab}</small></p></div>'
    return out


def shot(c, cls):
    return (f'<div class="{cls}"><div class="cx-bar"><i></i><i></i><i></i><span>{c["domain"]}</span></div>'
            f'<img src="/assets/cases/{c["img"]}.jpg" alt="{c["name"]}: {c["industry"]}" width="1440" height="900" loading="lazy" decoding="async"></div>')


def card(c, tier):
    attrs = f'data-type="{c["type"]}" data-rd="{1 if c["rd"] else 0}" data-cc="{1 if c.get("cc") else 0}"'
    if tier == 'big':
        return (f'<a class="cx cx-big" href="/cases/{c["slug"]}/" {attrs}><div class="cx-t"><h3>{c["name"]}</h3><p class="cx-ind">{c["industry"]}</p>'
                f'<div class="cx-m">{metrics(c, 3)}</div></div>{shot(c, "cx-s")}<span class="sv-go">{I["arrow"]}</span></a>')
    if tier == 'mid':
        return (f'<a class="cx cx-mid" href="/cases/{c["slug"]}/" {attrs}><div class="cx-t"><h3>{c["name"]}</h3><p class="cx-ind">{c["industry"]}</p>'
                f'<div class="cx-m">{metrics(c, 1)}</div></div>{shot(c, "cx-s")}<span class="sv-go">{I["arrow"]}</span></a>')
    return (f'<a class="cx cx-sm" href="/cases/{c["slug"]}/" {attrs}>{shot(c, "cx-s")}<div class="cx-t"><h3>{c["name"]}</h3><p class="cx-ind">{c["industry"]}</p></div>'
            f'<span class="sv-go">{I["arrow"]}</span></a>')


def build(html):
    C = load()
    by = {c['slug']: c for c in C}
    n = len(C)
    cnt = lambda f: sum(1 for c in C if f(c))
    chips = [('', 'Все', n), ('build', 'Разработка', cnt(lambda c: c['type'] == 'build')), ('rescue', 'Восстановление', cnt(lambda c: c['type'] == 'rescue')),
             ('rd', 'Редизайн', cnt(lambda c: c['rd'])), ('concept', 'Концепты', cnt(lambda c: c['type'] == 'concept' or c.get('cc')))]
    flt = ''.join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if not k else "false"}">{t}<sup>{q}</sup></button>' for k, t, q in chips)
    big = ''.join(card(by[s], 'big') for s in BIG if s in by)
    mid = ''.join(card(by[s], 'mid') for s in MID if s in by)
    sm = ''.join(card(c, 'sm') for c in C if c['slug'] not in BIG + MID)
    hero_c = by.get('funlight')
    top = f'''
<div class="sv cx-page">
<section class="sv-hero cx-hero"><div class="sv-w sv-hero-in">
  <div>
    <nav class="sv-crumb" aria-label="Хлебные крошки"><a href="/" aria-label="Главная">{I["home"]}</a>›<a href="/">Главная</a>›<span>Кейсы</span></nav>
    <p class="sv-k">Кейсы · {n} проектов</p>
    <h1>Проекты, которые работают <em>прямо сейчас.</em></h1>
    <p class="sv-lead">Разработка, редизайн, восстановление и концепты. У каждого живого проекта — ссылка: откройте сайт и проверьте сами. Цифры — из наших замеров, без округлений в большую сторону.</p>
  </div>
  <div class="cx-lap" aria-hidden="true"><div class="cx-lap-scr">{shot(hero_c, "cx-s")}</div><div class="cx-lap-base"></div></div>
</div></section>
<section class="sv-sec" style="padding-top:8px"><div class="sv-w">
  <div class="cx-flt" role="group" aria-label="Фильтр кейсов">{flt}</div>
  <div class="cx-all" id="cx-all"><div class="cx-g2">{big}</div><div class="cx-g3">{mid}</div><div class="cx-g5">{sm}</div></div>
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
/* ── /cases/ в новом дизайне (cases_page.py) ── */
.cx-hero .sv-hero-in{min-height:440px}
.cx-hero h1 em{display:inline}
.cx-lap{position:relative;width:min(560px,100%);margin-inline:auto;transform:perspective(1400px) rotateY(-12deg) rotateX(3deg)}
.cx-lap-scr{border-radius:14px 14px 4px 4px;background:#141a17;padding:10px;box-shadow:0 40px 70px -34px rgba(0,0,0,.6),inset 0 0 0 2px #2b332f}
.cx-lap-scr .cx-s{border-radius:6px}
.cx-lap-base{height:14px;margin:0 -7%;border-radius:2px 2px 14px 14px;background:linear-gradient(180deg,#e7eaec,#b5bbbf);box-shadow:0 18px 24px -14px rgba(0,0,0,.5)}
.cx-s{overflow:hidden;background:#fff;border-radius:10px;border:1px solid rgba(22,25,27,.1)}
.cx-bar{display:flex;align-items:center;gap:5px;height:22px;padding:0 9px;background:#f1f3f2;border-bottom:1px solid rgba(22,25,27,.08);font-size:10.5px;color:#6b7378;white-space:nowrap;overflow:hidden}
.cx-bar i{width:6px;height:6px;border-radius:50%;background:#d4d8d6;flex:none}.cx-bar span{margin-left:6px;overflow:hidden;text-overflow:ellipsis}
.cx-s img{display:block;width:100%!important;height:auto!important;max-height:none!important;aspect-ratio:16/10!important;object-fit:cover;object-position:top;margin:0!important}
.cx-bar{height:22px!important;box-sizing:border-box}
.cx-flt{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 24px}
.cx-flt button{font:600 15px/1 "Onest",sans-serif;height:44px;padding:0 18px;border-radius:12px;border:1px solid var(--line);background:#fbfcfb;color:var(--ink);cursor:pointer;transition:.2s}
.cx-flt button sup{margin-left:7px;font-size:11px;padding:2px 6px;border-radius:7px;background:var(--gs);color:var(--g);vertical-align:2px}
.cx-flt button[aria-pressed=true]{background:var(--g);border-color:var(--g);color:#fff}.cx-flt button[aria-pressed=true] sup{background:rgba(255,255,255,.2);color:#fff}
.cx-all>div{display:grid;gap:18px;margin-bottom:18px}
.cx-g2{grid-template-columns:1fr 1fr}.cx-g3{grid-template-columns:repeat(3,1fr)}.cx-g5{grid-template-columns:repeat(5,1fr)}
.cx{position:relative;display:grid;border-radius:18px;overflow:hidden;background:#fbfcfb;border:1px solid var(--line);box-shadow:0 1px 2px rgba(20,30,25,.05),0 20px 40px -28px rgba(20,40,30,.45);color:var(--ink)!important;text-decoration:none!important;transition:transform .3s,box-shadow .3s}
.cx:hover{transform:translateY(-4px);box-shadow:0 1px 2px rgba(20,30,25,.05),0 28px 48px -26px rgba(20,40,30,.5)}
.cx[hidden]{display:none}
.cx h3{margin:0;font-size:22px;font-weight:700;letter-spacing:-.02em;line-height:1.1}
.cx-ind{margin:8px 0 0;font-size:14px;line-height:1.4;color:var(--ink2)}
.cx-m{display:grid;gap:12px;margin-top:18px}
.cx-m div{display:flex;align-items:center;gap:12px}.cx-m svg{width:26px;height:26px;color:var(--g);flex:none}
.cx-m p{margin:0}.cx-m b{display:block;font-size:18px;letter-spacing:-.02em;line-height:1.1}.cx-m small{display:block;font-size:12.5px;color:var(--mute);line-height:1.3}
.cx-big{grid-template-columns:.85fr 1.15fr;align-items:center;gap:6px;padding:26px 22px 26px 26px;min-height:300px}
.cx-big .cx-s{box-shadow:0 26px 44px -26px rgba(20,40,30,.55);transform:perspective(1200px) rotateY(-6deg)}
.cx-mid{grid-template-columns:1fr 1fr;align-items:center;gap:12px;padding:22px 18px 22px 22px;min-height:210px}
.cx-mid h3{font-size:19px}.cx-mid .cx-ind{font-size:13px}
.cx-sm{grid-template-columns:1fr;align-content:start}
.cx-sm .cx-s{border:0;border-radius:0}.cx-sm .cx-bar{display:none}
.cx-sm .cx-t{padding:14px 16px 54px}.cx-sm h3{font-size:16.5px}.cx-sm .cx-ind{font-size:12.5px}
.cx .sv-go{width:38px;height:38px;right:14px;bottom:14px}
.cx-f>div{display:contents}
.cx-all.cx-f{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.cx-f .cx{grid-template-columns:1fr;align-content:start;padding:0;min-height:0}
.cx-f .cx .cx-s{order:-1;border:0;border-radius:0;transform:none;box-shadow:none}.cx-f .cx-bar{display:none}
.cx-f .cx .cx-t{padding:14px 16px 54px}.cx-f .cx h3{font-size:17px}.cx-f .cx .cx-m{display:none}
@media (max-width:1180px){.cx-g5{grid-template-columns:repeat(4,1fr)}.cx-g3{grid-template-columns:1fr 1fr}.cx-all.cx-f{grid-template-columns:repeat(3,1fr)}}
@media (max-width:1000px){.cx-g2{grid-template-columns:1fr}.cx-g5{grid-template-columns:repeat(3,1fr)}.cx-lap{width:min(520px,92%)}}
@media (max-width:640px){.cx-big,.cx-mid{grid-template-columns:1fr;padding:18px}.cx-big .cx-s,.cx-mid .cx-s{order:-1;transform:none}.cx-g3{grid-template-columns:1fr}.cx-g5,.cx-all.cx-f{grid-template-columns:1fr 1fr;gap:12px}
 .cx-sm .cx-t,.cx-f .cx .cx-t{padding:10px 12px 46px}.cx-sm h3{font-size:15px}.cx-flt button{height:40px;padding:0 13px;font-size:14px}.cx-lap{transform:none}}
"""
