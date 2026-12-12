"""12.12.2026 (Ник, макет «Журнал лаборатории»): страница /journal/ в новом дизайне.
Две большие карточки сверху, дальше сетка в 4 колонки, справа «Практика REBORN LAB». Подписки на почту НЕТ (Ник),
вместо страниц с номерами — кнопка «Показать ещё» (как было). Без JS видны все статьи — ссылки для поиска остаются в HTML."""
import re
import html as H

CAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/></svg>'
ARR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
S_IC = {
    'layers': '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
    'bars': '<path d="M5 20V11M12 20V5M19 20v-7"/><path d="M3 20h18"/>',
    'code': '<path d="m8 7-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
}
SIDE = [('layers', 'Живые проекты', 'Разбираем реальные кейсы с цифрами и результатами.'),
        ('bars', 'Собственные замеры', 'Проверяем хостинги, скорость, доступность и другие параметры.'),
        ('code', 'Технические разборы', 'Показываем, как устроено изнутри: команды, настройки, решения.')]
ORDER = ['Сайты', 'Разработка', 'SEO', 'Бизнес', 'Инструменты', 'AI', 'GEO', 'Кейсы']


def ic(k):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{S_IC[k]}</svg>'


def build(html):
    a, b = html.find('<main>'), html.find('</main>')
    main = html[a + 6:b]
    box = re.search(r'<div class="posts" id="jr-posts"[^>]*>(.*?)</div><p style="text-align:center[^>]*><button[^>]*id="jr-more".*?</p></div>', main, re.S)
    if not box:
        return html
    posts = []
    for m in re.finditer(r'<a class="post[^"]*" href="([^"]+)">(.*?)</a>', box.group(1), re.S):
        inner = m.group(2)
        img = re.search(r'<img src="([^"]+)"', inner)
        meta = re.search(r'<div class="meta">(.*?)</div>', inner, re.S)
        h3 = re.search(r'<h3>(.*?)</h3>', inner, re.S)
        p = re.search(r'<p>(.*?)</p>', inner, re.S)
        cat, _, dt = (meta.group(1) if meta else '').partition(' · ')
        dt = re.sub(r'\s*г\.,.*$', '', dt).strip()
        posts.append(dict(href=m.group(1), img=img.group(1) if img else '', cat=cat.strip(), date=dt,
                          title=h3.group(1).strip() if h3 else '', desc=p.group(1).strip() if p else ''))
    if len(posts) < 3:
        return html
    cats = [c for c in ORDER if any(x['cat'] == c for x in posts)] + sorted({x['cat'] for x in posts if x['cat'] and x['cat'] not in ORDER})

    def card(x, big=False):
        im = f'<div class="jx-i"><img src="{x["img"]}" alt="" loading="{"eager" if big else "lazy"}" width="1200" height="630"></div>' if x['img'] else ''
        return (f'<a class="jx-c{" big" if big else ""}" href="{x["href"]}" data-cat="{H.escape(x["cat"])}">{im}<div class="jx-t">'
                f'<span class="jx-cat">{x["cat"]}</span><h3>{x["title"]}</h3><p>{x["desc"]}</p>'
                f'<div class="jx-f"><span>{CAL}{x["date"]}</span><b>{"Читать статью " if big else ""}{ARR}</b></div></div></a>')

    chips = '<button type="button" class="on" data-f="">Все</button>' + ''.join(f'<button type="button" data-f="{H.escape(c)}">{c}</button>' for c in cats)
    side = ''.join(f'<li>{ic(i)}<p><b>{t}</b>{d}</p></li>' for i, t, d in SIDE)
    new = f'''<div class="wrap page-hd jx-hd"><div class="crumbs"><a href="/">Главная</a> / Журнал</div>
<div class="jx-top"><div><h1>Журнал лаборатории</h1><p class="sub">Разборы, кейсы и инструкции: то, что сами применяем в проектах.</p></div>
<div class="jx-chips" role="group" aria-label="Темы">{chips}</div></div></div>
<div class="wrap jx"><div class="jx-main"><h2 class="jx-sr">Все статьи</h2>
<div class="jx-feat">{card(posts[0], True)}{card(posts[1], True)}</div>
<div class="jx-grid" id="jx-grid" data-step="12">{"".join(card(x) for x in posts[2:])}</div>
<p class="jx-morep"><button class="jx-more" id="jx-more" type="button">Показать ещё <span></span></button></p></div>
<aside class="jx-side"><div class="jx-box"><p class="jx-box-h">Практика REBORN LAB</p><p>Пишем о реальных задачах, с которыми сталкиваемся в проектах: от сбоев хостинга до сложных доработок и восстановления сайтов.</p><ul>{side}</ul></div></aside></div>
<script>(()=>{{const g=document.getElementById('jx-grid'),btn=document.getElementById('jx-more'),feat=document.querySelector('.jx-feat');if(!g)return;
const all=[...document.querySelectorAll('.jx-c')],step=+g.dataset.step||12;let f='',shown=step;
function show(){{let list=all.filter(c=>!f||c.dataset.cat===f);feat.style.display=f?'none':'';let grid=f?list:list.filter(c=>!c.classList.contains('big'));
 if(f){{all.filter(c=>c.classList.contains('big')).forEach(c=>{{if(c.parentNode!==g)g.prepend(c)}})}}else{{all.filter(c=>c.classList.contains('big')).forEach(c=>{{if(c.parentNode!==feat)feat.append(c)}})}}
 all.forEach(c=>{{c.style.display=c.parentNode===g?'none':''}});grid.forEach((c,i)=>c.style.display=i<shown?'':'none');
 const left=grid.length-shown;btn.parentNode.style.display=left>0?'':'none';btn.querySelector('span').textContent=left>0?Math.min(step,left)+' из '+left:''}}
document.querySelectorAll('.jx-chips button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.jx-chips button').forEach(x=>x.classList.toggle('on',x===b));f=b.dataset.f;shown=step;show()}});
btn.onclick=()=>{{shown+=step;show()}};show()}})()</script>'''
    # шапку и список заменяем, остальное (блок связи) оставляем
    hd = re.search(r'<div class="wrap page-hd">.*?</div>\s*(?=<div class="wrap"><h2)', main, re.S)
    start = hd.start() if hd else main.find('<div class="wrap"><h2')
    rest = main[box.end():]
    main2 = main[:start] + new + rest
    return html[:a + 6] + main2 + html[b:]


CSS = r"""
/* ── журнал по макету (12.12) ── */
.jx-top{display:flex;justify-content:space-between;align-items:flex-end;gap:30px;flex-wrap:wrap;margin-top:6px}
.jx-hd h1{margin:0;font-size:clamp(36px,4.2vw,56px);letter-spacing:-.03em;line-height:1.05}.jx-hd .sub{margin:10px 0 0;font-size:18px;color:var(--ink2,#4a5650)}
.jx-chips{display:flex;flex-wrap:wrap;gap:8px}.jx-chips button{padding:9px 18px;border-radius:999px;border:1px solid var(--line,#e3e8e5);background:#f6f8f7;font:inherit;font-size:15px;color:var(--ink,#16201a);cursor:pointer}
.jx-chips button:hover{border-color:#9fcf98}.jx-chips button.on{background:#1f7a2e;border-color:#1f7a2e;color:#fff;font-weight:600}
.jx{display:grid;grid-template-columns:minmax(0,1fr) 270px;gap:26px;align-items:start;padding-top:26px;padding-bottom:20px}
.jx-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.jx-feat{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-bottom:18px}
.jx-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}
.jx-c{display:flex;flex-direction:column;border-radius:16px;background:#fff;border:1px solid var(--line,#e3e8e5);overflow:hidden;color:var(--ink,#16201a);text-decoration:none;box-shadow:0 16px 30px -26px rgba(20,40,30,.45);transition:transform .2s,box-shadow .2s;min-width:0}
.jx-c:hover{transform:translateY(-3px);box-shadow:0 24px 40px -26px rgba(20,40,30,.55)}
.jx-i{aspect-ratio:1200/630;overflow:hidden;background:#eef2ef}.jx-i img{width:100%;height:100%;object-fit:cover;display:block}
.jx-t{display:flex;flex-direction:column;flex:1;padding:14px 16px 14px}
.jx-cat{font-size:12.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#1f7a2e}
.jx-c h3{margin:6px 0 8px;font-size:18px;line-height:1.25;letter-spacing:-.01em}
.jx-c p{margin:0 0 12px;font-size:14.5px;line-height:1.5;color:var(--ink2,#4a5650);display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.jx-f{margin-top:auto;display:flex;justify-content:space-between;align-items:center;gap:10px;font-size:13.5px;color:var(--ink2,#4a5650)}
.jx-f span{display:flex;align-items:center;gap:6px}.jx-f svg{width:16px;height:16px}.jx-f b{display:flex;align-items:center;gap:6px;color:#1f7a2e;font-weight:600}.jx-f b svg{width:18px;height:18px}
.jx-c.big{flex-direction:row}.jx-c.big .jx-i{flex:0 0 52%;aspect-ratio:auto;min-height:230px}.jx-c.big .jx-t{padding:20px 22px}
.jx-c.big h3{font-size:clamp(20px,1.8vw,26px);line-height:1.15}.jx-c.big p{-webkit-line-clamp:4;font-size:15px}
.jx-morep{text-align:center;margin:28px 0 0}.jx-more{padding:13px 26px;border-radius:999px;border:1px solid #1f7a2e;background:#fff;color:#1f7a2e;font:inherit;font-size:15.5px;font-weight:600;cursor:pointer}.jx-more:hover{background:#1f7a2e;color:#fff}.jx-more span{opacity:.75;font-weight:500;margin-left:4px}
.jx-side{position:sticky;top:96px}
.jx-box{padding:24px 22px;border-radius:18px;background:linear-gradient(160deg,#eef7ec,#fbfcfb);border:1px solid #d6e8d2}
.jx-box-h{margin:0 0 10px;font-size:24px;font-weight:700;line-height:1.15;letter-spacing:-.02em}.jx-box>p{margin:0 0 16px;font-size:14.5px;line-height:1.5;color:var(--ink2,#4a5650)}
.jx-box ul{list-style:none;margin:0;padding:0}.jx-box li{display:flex;gap:14px;padding:14px 0;border-top:1px solid #d6e8d2}
.jx-box li svg{width:30px;height:30px;flex:none;color:#1f7a2e}.jx-box li p{margin:0;font-size:14px;line-height:1.45;color:var(--ink2,#4a5650)}.jx-box li b{display:block;font-size:16px;color:var(--ink,#16201a);margin-bottom:2px}
@media (max-width:1280px){.jx-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:1100px){.jx{grid-template-columns:1fr}.jx-side{position:static;order:-1}.jx-box ul{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.jx-box li{border:0;padding:0}
 .jx-feat{grid-template-columns:1fr}}
@media (max-width:800px){.jx-grid{grid-template-columns:1fr 1fr;gap:14px}.jx-box ul{grid-template-columns:1fr}.jx-box li{padding:10px 0;border-top:1px solid #d6e8d2}.jx-side{order:0}
 .jx-c.big{flex-direction:column}.jx-c.big .jx-i{flex:none;aspect-ratio:1200/630;min-height:0}.jx-chips{overflow-x:auto;flex-wrap:nowrap;max-width:100%;padding-bottom:4px}.jx-chips button{flex:none}}
@media (max-width:520px){.jx-grid{grid-template-columns:1fr}}
"""
