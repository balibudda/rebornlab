# 12.12.2026 (Ник, макет «REBORN LAB — технический партнёр для ваших проектов»): /about/ в новом дизайне.
# Сверху новые блоки, ниже прежний текст «Как устроена студия…» (SEO), без блока «ИП / договор» (правило 10.12: данных ИП на сайте нет).
import os, re
from svc_page import I, ic

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site')
I['target'] = ic('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.3"/>')
I['inf'] = ic('<path d="M12 12c-2.6-3.4-4.4-5-7-5a5 5 0 0 0 0 10c2.6 0 4.4-1.6 7-5zm0 0c2.6 3.4 4.4 5 7 5a5 5 0 0 0 0-10c-2.6 0-4.4 1.6-7 5z"/>')
I['globe'] = ic('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>')


def _globe():
    s = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read()
    a = s.index('<section class="globe">'); b = s.index('</section>', a) + 10
    g = s[a:b].replace('src="img/', 'src="/nx/img/')
    g = re.sub(r'<p class="kicker"><span></span>[^<]*</p>', '<p class="sv-k">Опыт и взгляд</p>', g)
    g = re.sub(r'<h2 class="h2">.*?</h2>', '<h2 class="sv-h2">Широкий опыт <em>из разных стран.</em></h2>', g, flags=re.S)
    g = g.replace('<svg><use href="#i-pin"/></svg>', '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-6.5-6.1-6.5-11a6.5 6.5 0 0 1 13 0c0 4.9-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/></svg>')
    g = g.replace('class="wrap globe-in"', 'class="sv-w globe-in"')
    return g


def _globe_css():
    c = open(os.path.join(SITE, 'style.css'), encoding='utf-8').read().splitlines()
    out = []
    for ln in c:
        if re.match(r'\s*(\.globe|\.map|\.arcs|\.fly|@keyframes draw|\.pts|@keyframes pulse|\.places|@media \(max-width:(1100|640)px\)\{\.globe)', ln) or ln.startswith(('  linear-gradient(180deg,#eef1ef', '  url(img/mountains', '  linear-gradient(180deg,#f4f7f6')):
            out.append(ln)
    css = '\n'.join(out).replace('url(img/', 'url(/nx/img/')
    css = re.sub(r'(^|\n)([.@])', r'\1.ab \2', css).replace('.ab @keyframes', '@keyframes').replace('.ab @media', '@media')
    css = re.sub(r'@media ([^{]+)\{\.', r'@media \1{.ab .', css)
    css = re.sub(r'\}\.(?=[a-z])', '}.ab .', css)
    return css


def build(html):
    a = html.find('<main>') + 6
    pa = html.find('<div class="wrap"><div class="prose about-me">', a)
    if pa < 0:
        return html
    stats = [('12+ лет', None, 'в Азии и за рубежом, проекты в России'), ('30', None, 'проектов в <a href="/cases/">кейсах</a>'),
             (None, 'inf', 'долгосрочных партнёрств: ведём сайты после запуска'), (None, 'globe', 'опыт работы в России, Азии, Европе и США')]
    st = ''.join(f'<li>{"<b>" + n + "</b>" if n else I[i]}<span>{t}</span></li>' for n, i, t in stats)
    do = [('code', 'Разработка сайтов и цифровых продуктов'), ('server', 'Серверы, переносы и инфраструктура'), ('shield', 'Поддержка и безопасность'),
          ('chart', 'SEO и развитие проектов'), ('bolt', 'Автоматизация и интеграции')]
    dl = ''.join(f'<li>{I[i]}<b>{t}</b></li>' for i, t in do)
    pr = [('target', 'Результат', 'Решаем реальные задачи бизнеса, а не пишем отчёты.'), ('layers', 'Надёжность', 'Делаем так, чтобы работало долго: копии, проверки, сторожа.'),
          ('chat', 'Понятный диалог', 'Говорим на понятном языке и держим в курсе каждого шага.'), ('leaf', 'Развитие', 'Думаем на перспективу и помогаем проекту расти.')]
    pl = ''.join(f'<div class="sv-card">{I[i]}<b>{t}</b><span>{d}</span></div>' for i, t, d in pr)
    shots = ''.join(f'<img src="/assets/cases/{n}.jpg" alt="" loading="lazy">' for n in ('ommatech', 'vellum', 'tkanimix-demo', 'electricbrakes'))
    top = f'''
<div class="sv ab">
<section class="sv-hero ab-hero"><div class="sv-w sv-hero-in">
  <div>
    <nav class="sv-crumb" aria-label="Хлебные крошки"><a href="/" aria-label="Главная">{I["home"]}</a>›<a href="/">Главная</a>›<span>О студии</span></nav>
    <p class="sv-k">О студии</p>
    <h1>REBORN LAB — технический партнёр <em>для ваших проектов.</em></h1>
    <p class="sv-lead">Создаём, развиваем и поддерживаем сайты и цифровые продукты. Решаем сложные технические задачи, чтобы ваш проект работал стабильно, быстро и приносил результат.</p>
    <div class="sv-btns"><a class="sv-btn" href="#task">Обсудить проект {I["arrow"]}</a><a class="sv-btn o" href="/cases/">Наши кейсы</a></div>
  </div>
  <div class="ab-art" aria-hidden="true"><svg class="ab-r" viewBox="0 0 100 80"><defs><linearGradient id="abst" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f1f2f0"/><stop offset=".55" stop-color="#b9bdb8"/><stop offset="1" stop-color="#7f857f"/></linearGradient></defs><path d="M9 74 L38 9 H66 A18 18 0 0 1 66 45 H46 L72 74" fill="none" stroke="#5d635e" stroke-width="15" stroke-linejoin="round" transform="translate(2.5 3)" opacity=".35"/><path d="M9 74 L38 9 H66 A18 18 0 0 1 66 45 H46 L72 74" fill="none" stroke="url(#abst)" stroke-width="14" stroke-linejoin="round"/></svg><div class="sv-rock ab-rock"></div></div>
</div></section>
<section class="sv-sec ph-gains-s"><div class="sv-w"><ul class="ab-stats">{st}</ul></div></section>
<section class="sv-sec"><div class="sv-w ab-do">
  <div class="ab-shots">{shots}</div>
  <div><p class="sv-k">Что мы делаем</p><h2 class="sv-h2">Соединяем технологии, бизнес-задачи <em>и здравый смысл.</em></h2>
  <p class="ph-p">Берём на себя разработку, поддержку и развитие сайтов, настраиваем серверы, интеграции и процессы. Помогаем компаниям растить проекты, повышать стабильность и получать больше от своих цифровых решений.</p></div>
  <ul class="ab-dl">{dl}</ul>
</div></section>
{_globe()}
<section class="sv-sec"><div class="sv-w"><p class="sv-k">Наши принципы в работе</p><div class="ab-pr">{pl}</div></div></section>
</div>
<section class="sv sv-more"><div class="sv-w"><p class="sv-k">Подробно о студии</p></div>
'''
    # прежний текст: от prose до конца main; блок «ИП / договор» (px-proof) остаётся выше и выбрасывается
    rest = html[pa:html.find('</main>')]
    rest = re.sub(r'<li><strong>Официально\.</strong>.*?</li>', '', rest, flags=re.S)
    cta = f'''<div class="sv"><section class="sv-sec" style="padding-top:10px"><div class="sv-w"><div class="ph-cta">{I["chat"]}<div><h3>Расскажите <em>о своём проекте.</em></h3><p>Обсудим задачу, предложим подход и план реализации.</p></div><a class="sv-btn" href="https://t.me/Reborn_Lab" target="_blank" rel="noopener">Обсудить проект {I["arrow"]}</a></div></div></section></div><span id="task"></span>'''
    return html[:a] + top + rest + '</section>' + cta + html[html.find('</main>'):]


CSS = r"""
/* ── /about/ в новом дизайне (about_page.py) ── */
.ab{--ink-2:#3b4146;--g-2:#2f8f3a;--g-3:#4cc24f}
.ab-hero{background:radial-gradient(50% 60% at 78% 40%,rgba(255,255,255,.9),transparent 70%),url(/nx/img/mountains.svg) right -60px bottom -10px/1200px auto no-repeat,linear-gradient(180deg,#e9f0f2,#f6f7f6)}
.ab-art{position:relative;height:440px}
.ab-r{position:absolute;left:50%;top:44%;width:min(380px,74%);transform:translate(-50%,-50%) rotate(-4deg);filter:drop-shadow(0 30px 34px rgba(30,40,35,.35));animation:svFloat 7s ease-in-out infinite;z-index:1}
.ab-rock{left:16%;right:12%;bottom:30px}
.ab-stats{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr)}
.ab-stats li{padding:0 26px;border-left:1px solid var(--line)}.ab-stats li:first-child{border:0;padding-left:0}
.ab-stats b{display:block;font-size:40px;font-weight:600;color:var(--g);letter-spacing:-.03em;line-height:1;margin-bottom:8px}
.ab-stats svg{width:42px;height:42px;color:var(--g);margin-bottom:8px}.ab-stats span{display:block;font-size:15px;color:var(--ink2);line-height:1.4}
.ab-do{display:grid;grid-template-columns:1fr 1.05fr;gap:24px 50px;align-items:center}
.ab-shots{display:grid;grid-template-columns:1fr 1fr;gap:10px;border-radius:20px;overflow:hidden;box-shadow:0 30px 50px -32px rgba(20,40,30,.55)}
.ab-shots img{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;object-position:top}
.ab-dl{grid-column:1/-1;list-style:none;margin:16px 0 0;padding:0;display:grid;grid-template-columns:repeat(5,1fr)}
.ab-dl li{padding:0 22px;border-left:1px solid var(--line)}.ab-dl li:first-child{border:0;padding-left:0}
.ab-dl svg{width:34px;height:34px;color:var(--g);margin-bottom:12px}.ab-dl b{display:block;font-size:16.5px;line-height:1.3;font-weight:600}
.ab-pr{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}.ab-pr .sv-card b{font-size:19px}.ab-pr .sv-card span{font-size:15px}
.ab .globe-in .places{grid-template-columns:1fr 1fr}
@media (max-width:1100px){.ab-stats,.ab-pr{grid-template-columns:1fr 1fr;row-gap:24px}.ab-stats li:nth-child(3){border:0;padding-left:0}.ab-dl{grid-template-columns:repeat(3,1fr);row-gap:22px}.ab-dl li:nth-child(4){border:0;padding-left:0}}
@media (max-width:1000px){.ab-do{grid-template-columns:1fr}.ab-art{height:340px}}
@media (max-width:640px){.ab-stats li{padding:0 14px}.ab-stats b{font-size:30px}.ab-pr{grid-template-columns:1fr}.ab-dl{grid-template-columns:1fr 1fr}.ab-dl li{padding:0 12px}.ab-dl li:nth-child(odd){border:0;padding-left:0}.ab-dl li:nth-child(4){border-left:1px solid var(--line);padding-left:12px}.ab-art{height:260px}}
"""
CSS += _globe_css()
