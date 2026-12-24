"""24.12.2026 (Ник): лендинг /veb-doktor/ «Веб-доктор» — личная работа Николая: кризис-менеджмент, рост продаж, развитие компании.
Как /missiya/: skin.py берёт собранную about/index.html (шапка, подвал, Метрика, cookie) и меняет <main>, title, описание.
Цену НЕ указываем (Ник: «от 50 тысяч в месяц, но цену не указываем»). Форм нет (152-ФЗ, правило 11.12) — только Telegram и WhatsApp.
Цифры и отзывы — из src/cases.mjs. Префикс классов vdk- (свободен по всему сайту)."""
import json
import os
import re
import subprocess

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
URL = 'https://rebornlab.ru/veb-doktor/'
TITLE = 'Веб-доктор: кризис-менеджмент, рост продаж и развитие компании — Николай, REBORN LAB'
DESC = ('Личная работа Николая из REBORN LAB: разбираю ваш бизнес и сайт, нахожу, где проект встал, и помогаю вернуть заказы и рост. '
        'Помесячно, только проекты, за которые готов отвечать. Пришлите проект в Telegram или WhatsApp.')
TG = 'https://t.me/Reborn_Lab'
WA = 'https://wa.me/79680306779'


def ic(d):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'


ARR = ic('<path d="M5 12h14M13 6l6 6-6 6"/>')
TGI = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M21.5 3.6 2.9 10.8c-1.3.5-1.2 1.2-.2 1.5l4.7 1.5 1.8 5.6c.2.6.4.8.9.8.4 0 .6-.2.9-.4l2.3-2.2 4.7 3.5c.9.5 1.5.2 1.7-.8l3.1-14.6c.3-1.3-.5-1.8-1.3-1.5ZM9 13.5l9.4-5.9c.5-.3.9-.1.5.2l-7.8 7-.3 3.4L9 13.5Z"/></svg>'
WAI = ic('<path d="M4.5 19.5l1.1-3.8A8.2 8.2 0 1 1 8.6 18.6z"/><path d="M9.5 8.5c0 3 3 6 6 6l1-1.5-2-1-1 .8c-1-.5-1.8-1.3-2.3-2.3l.8-1-1-2z"/>')

SYMPTOMS = [
    ('Заявок стало меньше', 'а почему, никто толком объяснить не может.'),
    ('Сайт есть, продаж нет', 'красиво, дорого, и тишина.'),
    ('Проект встал', 'вроде всё делаете, а движения нет уже несколько месяцев.'),
    ('Всё держится на вас', 'команда ждёт решений, а сил на них не остаётся.'),
    ('Реклама не окупается', 'деньги уходят, звонков столько же.'),
    ('Хочется вырасти', 'но непонятно, куда вкладывать следующий рубль.'),
]

STEPS = [
    ('Присылаете проект', 'Ссылку на сайт и пару слов о том, что болит. Можно голосовым. Длинных брифов не нужно.'),
    ('Я смотрю и изучаю', 'Ваш бизнес, ваше дело: что уже есть, что не работает, где и почему всё встало. Сайт, заявки, продажи, путь клиента от первого касания до оплаты.'),
    ('Отвечаю прямо: могу или нет', 'Если вижу, чем помочь, и готов отвечать за этот проект перед Богом, говорю «да» и объясняю план. Если нет, то нет. Без уговоров и без «давайте попробуем».'),
    ('Работаем помесячно', 'Каждый месяц: внимание к проекту, решения, действия команды REBORN LAB по сайту и цифровой части. Вы видите, что сделано и что изменилось.'),
]

AREAS = [
    (ic('<path d="M12 3 3 20h18z"/><path d="M12 10v4M12 17h.01"/>'), 'Кризис-менеджмент',
     'Когда всё сыпется: падают заявки, ушёл ключевой человек, сайт лёг, клиенты пропали. Сначала останавливаем потерю, потом разбираемся с причиной.'),
    (ic('<path d="M3 20h18M6 16l4-5 3 3 6-8"/><path d="M15 6h4v4"/>'), 'Рост продаж',
     'Ищу, где теряются деньги: на сайте, в обработке заявок, в предложении. Чаще всего они лежат на виду, просто на них давно никто не смотрел.'),
    (ic('<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>'), 'Развитие компании',
     'Куда расти дальше и что для этого убрать. Новые направления, новые продукты, порядок в том, что уже работает.'),
    (ic('<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/><path d="m8 11 2.5 2.5L16 8"/>'), 'Сайт и цифровая часть',
     'Это руками делает студия: сайт, скорость, поиск, заявки, автоматизация, боты. Без подрядчиков на стороне, всё в одних руках.'),
]


def _data():
    js = ('import("./src/cases.mjs").then(m=>console.log(JSON.stringify({n:m.CASES.length,'
          'c:Object.fromEntries(m.CASES.map(c=>[c.slug,(c.metrics||[])])),r:m.REVIEWS.map(r=>({who:r.who,role:r.role,src:r.src,text:r.text}))})))')
    return json.loads(subprocess.check_output(['node', '-e', js], cwd=REPO))


def _short(t, n=240):
    if len(t) <= n:
        return t
    cut = t[:n]
    k = max(cut.rfind('. '), cut.rfind('! '))
    return (cut[:k + 1] if k > 80 else cut.rsplit(' ', 1)[0] + '…')


def _pulse():
    # «пульс проекта»: прямая линия → удары сердца (рисуется один раз и бежит дальше)
    pts = 'M0 120 H150 L170 120 L182 92 L194 150 L210 40 L226 168 L240 120 H330 L346 120 L358 96 L370 146 L384 60 L398 160 L410 120 H520 L536 120 L548 88 L560 152 L574 30 L590 176 L604 120 H720'
    return f'''<div class="vdk-mon" aria-hidden="true">
  <div class="vdk-mon-h"><span><i></i>Пульс проекта</span><span class="vdk-mon-t">до · после</span></div>
  <svg viewBox="0 0 720 200" preserveAspectRatio="none" class="vdk-ecg">
    <defs><linearGradient id="vdkG" x1="0" x2="1"><stop offset="0" stop-color="#b9c2bd"/><stop offset=".22" stop-color="#b9c2bd"/><stop offset=".3" stop-color="#2f8f3a"/><stop offset="1" stop-color="#1f6b2a"/></linearGradient></defs>
    <g class="vdk-grid">{''.join(f'<path d="M0 {y}H720"/>' for y in range(20, 200, 40))}{''.join(f'<path d="M{x} 0V200"/>' for x in range(40, 720, 80))}</g>
    <path class="vdk-ln" d="{pts}" stroke="url(#vdkG)"/>
    <circle class="vdk-dot" r="6" cx="720" cy="120"/>
  </svg>
  <div class="vdk-mon-f"><div><small>Внимание</small><b>к делу</b></div><div><small>Разбор</small><b>что встало</b></div><div><small>Действие</small><b>каждый месяц</b></div></div>
</div>'''


def page(about_html):
    D = _data()
    cm = D['c']
    mv = lambda slug, i=0: (cm.get(slug) or [['', '']])[i]
    proofs = [(str(D['n']), 'проект в кейсах: у живых есть ссылки, можно открыть и проверить'),
              (mv('ommatech')[0], 'товаров: каталог вернули с нуля и перевели на 1С-Битрикс'),
              (mv('libmonster')[0], 'материала перенесли со старой платформы без потери адресов'),
              (mv('funlight')[0], 'весил магазин электротехники на хостинге до и после нашей работы')]
    pr = ''.join(f'<li><b>{v}</b><span>{t}</span></li>' for v, t in proofs if v)
    rv = ''.join(f'<figure><blockquote>«{_short(r["text"])}»</blockquote><figcaption><b>{r["who"]}</b>{(", " + r["role"]) if r["role"] else ""}<small>{r["src"]}</small></figcaption></figure>'
                 for r in D['r'][:3])
    sy = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in SYMPTOMS)
    st = ''.join(f'<li><i>{i + 1:02d}</i><div><h3>{a}</h3><p>{b}</p></div></li>' for i, (a, b) in enumerate(STEPS))
    ar = ''.join(f'<li>{i}<h3>{a}</h3><p>{b}</p></li>' for i, a, b in AREAS)
    btns = (f'<a class="vdk-b vdk-b1" href="{TG}" data-goal="vd_telegram">{TGI}Прислать проект в Telegram</a>'
            f'<a class="vdk-b vdk-b2" href="{WA}" data-goal="whatsapp">{WAI}WhatsApp</a>')
    body = f'''<div class="vdk">
<section class="vdk-hero"><div class="vdk-w vdk-hero-in">
  <div class="vdk-head">
    <nav class="sv-crumb" aria-label="Хлебные крошки"><a href="/">Главная</a>›<span>Веб-доктор</span></nav>
    <p class="vdk-k">Веб-доктор · личная работа Николая</p>
    <h1>Вдохну жизнь <em>в ваш проект.</em></h1>
    <p class="vdk-sub">Кризис-менеджмент, рост продаж и развитие компании. Я смотрю на дело целиком: сайт, заявки, продажи, то, как вы работаете с клиентом. Нахожу, где всё встало. И помогаю сдвинуть.</p>
    <div class="vdk-btns">{btns}</div>
    <p class="vdk-note">Беру не всех. Сначала смотрю проект и говорю, могу ли помочь.</p>
  </div>
  {_pulse()}
</div></section>

<section class="vdk-sec"><div class="vdk-w">
  <p class="vdk-k">Когда зовут доктора</p>
  <h2>Узнаёте свой проект?</h2>
  <ul class="vdk-sym">{sy}</ul>
</div></section>

<section class="vdk-man"><div class="vdk-w vdk-man-in">
  <p class="vdk-man-q">Моё внимание всегда стоило денег. И всегда давало результат тем, кто ко мне обращался.</p>
  <div class="vdk-man-t">
    <p>Никакой магии. Просто так работает.</p>
    <p>Я даю внимание вашему делу. Не «посмотрю, когда будет время», а внимание, с которым разбираются в своём собственном бизнесе. Вы отбиваете вложенное и получаете новое: через заказы, через клиентов, через своё развитие.</p>
    <p>Можно назвать это энергетическим подъёмом проекта. Можно проще: когда в дело наконец смотрит человек, которому не всё равно, оно начинает двигаться.</p>
    <p class="vdk-sign">Николай, REBORN LAB</p>
  </div>
</div></section>

<section class="vdk-sec"><div class="vdk-w">
  <p class="vdk-k">Как это устроено</p>
  <h2>Четыре шага, и никаких брифов на сорок вопросов</h2>
  <ol class="vdk-steps">{st}</ol>
</div></section>

<section class="vdk-sec vdk-sec-alt"><div class="vdk-w">
  <p class="vdk-k">С чем работаю</p>
  <h2>Не только сайт. Всё, от чего зависят заказы</h2>
  <ul class="vdk-areas">{ar}</ul>
  <div class="vdk-txt">
    <p>Проекты бывают разные. Интернет-магазин, который перестал продавать. Производство, где заявки теряются между сайтом и менеджером. Студия, мастерская, школа, клиника, сервис. Иногда хватает одной точной правки. Иногда нужен новый сайт, премиальная страница, которая наконец говорит о вас так, как вы того стоите. Иногда дело вообще не в сайте, и это я тоже скажу.</p>
    <p>За цифровую часть отвечает студия REBORN LAB: мы делаем сайты на 1С-Битрикс, WordPress и своём коде, возвращаем упавшие проекты, ускоряем, защищаем, подключаем автоматизацию. Поэтому от разговора до результата не нужно искать ещё пятерых исполнителей.</p>
  </div>
</div></section>

<section class="vdk-sec"><div class="vdk-w">
  <p class="vdk-k">Почему мне доверяют</p>
  <h2>Результат, который можно открыть и проверить</h2>
  <ul class="vdk-proof">{pr}</ul>
  <div class="vdk-rv">{rv}</div>
  <p class="vdk-more"><a href="/cases/">Все кейсы {ARR}</a></p>
</div></section>

<section class="vdk-sec vdk-sec-alt"><div class="vdk-w vdk-fmt">
  <div>
    <p class="vdk-k">Формат</p>
    <h2>Помесячная работа. Только то, за что готов отвечать</h2>
  </div>
  <div class="vdk-txt">
    <p>Это не разовая консультация и не «аудит за пять минут». Это моё постоянное внимание к вашему проекту, месяц за месяцем, пока он не встанет на ноги и не пойдёт сам.</p>
    <p>Да, это стоит денег. Стоимость называю после того, как посмотрю проект: она зависит от масштаба и от того, сколько там работы. Обещать рост «в три раза за месяц» не буду. Буду говорить, что вижу, что делаем и что изменилось.</p>
    <p>Если проект не мой, скажу сразу и без обид. Лучше честное «нет» на старте, чем полгода вместе впустую.</p>
  </div>
</div></section>

<section class="vdk-end"><div class="vdk-w vdk-end-in">
  <h2>Пришлите проект. <em>Я посмотрю.</em></h2>
  <p>Ссылка на сайт и пара слов о том, что происходит. Отвечаю сам.</p>
  <div class="vdk-btns">{btns}</div>
</div></section>
</div>'''
    s = about_html
    a, b = s.index('<main>') + 6, s.index('</main>')
    s = s[:a] + '\n' + body + '\n' + s[b:]
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', s, count=1, flags=re.S)
    s = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]*', lambda m: m.group(1) + DESC, s)
    s = re.sub(r'(<meta (?:property|name)="(?:og:title|twitter:title|og:image:alt)" content=")[^"]*', lambda m: m.group(1) + TITLE, s)
    s = s.replace('https://rebornlab.ru/about/"', URL + '"')
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://rebornlab.ru/"},
        {"@type": "ListItem", "position": 2, "name": "Веб-доктор", "item": URL}]},
        {"@context": "https://schema.org", "@type": "Service", "name": "Веб-доктор: кризис-менеджмент, рост продаж и развитие компании",
         "provider": {"@type": "Organization", "name": "REBORN LAB", "url": "https://rebornlab.ru/"}, "areaServed": "RU", "url": URL}]
    s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n</head>', 1)
    return s


CSS = r"""
/* ── /veb-doktor/ (vd_page.py, 24.12) ── */
@font-face{font-family:'Cormorant';font-style:italic;font-weight:300 700;font-display:swap;src:url(/nx/fonts/cormorant-italic-cyrillic.woff2) format('woff2');unicode-range:U+0400-045F}
.vdk{--vi:#14181a;--vi2:#3a4146;--vm:#626b70;--vl:rgba(20,24,26,.1);--vg:#1f6b2a;--vg2:#2f8f3a;--vgold:#b0874a;--vbg:#f7f5f0;--vserif:"Cormorant","Times New Roman",Georgia,serif;
 background:var(--vbg);color:var(--vi);font-family:"Onest",-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
.vdk *{box-sizing:border-box}
.vdk-w{width:min(1240px,100% - 48px);margin-inline:auto}
.vdk-k{display:flex;align-items:center;gap:14px;margin:0 0 16px;font-size:13px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--vgold)}
.vdk-k::before{content:"";width:34px;height:1.5px;background:var(--vgold)}
.vdk h2{margin:0 0 34px;font-size:clamp(30px,3.4vw,50px);line-height:1.08;letter-spacing:-.03em;font-weight:600;max-width:22ch}
.vdk h3{margin:0}
.vdk-hero{position:relative;overflow:hidden;background:radial-gradient(70% 80% at 85% 20%,#fff 0,rgba(255,255,255,0) 60%),linear-gradient(180deg,#f2efe8,#f7f5f0)}
.vdk-hero-in{display:grid;grid-template-columns:1.05fr .95fr;gap:56px;align-items:center;min-height:620px;padding:30px 0 70px}
.vdk .sv-crumb{display:flex;gap:10px;font-size:14px;color:var(--vm)}.vdk .sv-crumb a{color:var(--vm);text-decoration:none}.vdk .sv-crumb a:hover{color:var(--vg)}
.vdk-head .vdk-k{margin-top:34px}
.vdk-hero h1{margin:0;font-size:clamp(48px,6vw,92px);line-height:.96;letter-spacing:-.045em;font-weight:600}
.vdk-hero h1 em{display:block;font-family:var(--vserif);font-style:italic;font-weight:500;font-size:1.12em;letter-spacing:-.02em;color:var(--vg)}
.vdk-sub{margin:28px 0 0;max-width:34em;font-size:clamp(17px,1.4vw,19.5px);line-height:1.6;color:var(--vi2)}
.vdk-btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:34px}
.vdk-b{display:inline-flex;align-items:center;gap:10px;min-height:58px;padding:0 26px;border-radius:14px;font-size:16.5px;font-weight:600;text-decoration:none!important;transition:transform .2s,box-shadow .2s,background .2s}
.vdk-b svg{width:21px;height:21px}
.vdk-b1{background:var(--vi);color:#fff!important;box-shadow:0 20px 40px -22px rgba(20,24,26,.8)}.vdk-b1:hover{background:var(--vg);transform:translateY(-2px)}
.vdk-b2{background:#fff;color:var(--vi)!important;border:1px solid var(--vl)}.vdk-b2:hover{border-color:var(--vg2);color:var(--vg)!important}
.vdk-note{margin:18px 0 0;font-size:14.5px;color:var(--vm)}
.vdk-mon{position:relative;padding:22px 22px 20px;border-radius:26px;background:#fff;border:1px solid var(--vl);box-shadow:0 50px 90px -50px rgba(20,40,30,.55),0 2px 6px rgba(20,24,26,.04)}
.vdk-mon-h{display:flex;justify-content:space-between;align-items:center;font-size:13px;font-weight:600;color:var(--vm);letter-spacing:.04em}
.vdk-mon-h span:first-child{display:inline-flex;align-items:center;gap:9px;color:var(--vi)}
.vdk-mon-h i{width:9px;height:9px;border-radius:50%;background:var(--vg2);box-shadow:0 0 0 0 rgba(47,143,58,.5);animation:vdkPing 1.6s infinite 2.4s}
.vdk-mon-t{font-family:ui-monospace,Menlo,monospace;font-size:13px;text-transform:uppercase}
.vdk-ecg{display:block;width:100%;height:clamp(180px,20vw,250px);margin:14px 0 10px;border-radius:14px;background:#fbfbf9}
.vdk-grid path{stroke:rgba(20,24,26,.06);stroke-width:1;fill:none}
.vdk-ln{fill:none;stroke-width:3.2;stroke-linejoin:round;stroke-linecap:round;stroke-dasharray:1400;stroke-dashoffset:1400;animation:vdkDraw 3.2s cubic-bezier(.45,.05,.3,1) .3s forwards}
.vdk-dot{fill:var(--vg2);opacity:0;animation:vdkDot .4s 3.3s forwards,vdkPing2 1.6s 3.7s infinite}
.vdk-mon-f{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--vl)}
.vdk-mon-f div{padding:14px 4px 2px}.vdk-mon-f div+div{padding-left:16px;border-left:1px solid var(--vl)}
.vdk-mon-f small{display:block;font-size:13px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--vgold)}.vdk-mon-f b{display:block;margin-top:4px;font-size:17px}
@keyframes vdkDraw{to{stroke-dashoffset:0}}
@keyframes vdkDot{to{opacity:1}}
@keyframes vdkPing{0%{box-shadow:0 0 0 0 rgba(47,143,58,.5)}80%,100%{box-shadow:0 0 0 9px rgba(47,143,58,0)}}
@keyframes vdkPing2{0%,100%{r:6}50%{r:8.5}}
@media (prefers-reduced-motion:reduce){.vdk-ln{animation:none;stroke-dashoffset:0}.vdk-dot{opacity:1;animation:none}.vdk-mon-h i{animation:none}}
.vdk-sec{padding:96px 0}
.vdk-sec-alt{background:#fff;border-block:1px solid var(--vl)}
.vdk-sym{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.vdk-sym li{padding:26px 26px 28px;border-radius:20px;background:#fff;border:1px solid var(--vl);transition:transform .25s,box-shadow .25s}
.vdk-sym li:hover{transform:translateY(-3px);box-shadow:0 26px 50px -34px rgba(20,40,30,.5)}
.vdk-sym b{display:block;font-size:21px;letter-spacing:-.015em;line-height:1.25}
.vdk-sym span{display:block;margin-top:8px;font-size:16px;line-height:1.5;color:var(--vm)}
.vdk-man{padding:110px 0;background:linear-gradient(160deg,#1d2a22,#14181a 70%);color:#eef0ec}
.vdk-man-in{display:grid;grid-template-columns:1.1fr .9fr;gap:70px;align-items:start}
.vdk-man-q{margin:0;font-family:var(--vserif);font-style:italic;font-weight:500;font-size:clamp(36px,4vw,60px);line-height:1.08;letter-spacing:-.01em;color:#fff}
.vdk-man-q::before{content:"“";display:block;margin-bottom:-.25em;font-size:1.6em;line-height:1;color:var(--vgold)}
.vdk-man-t p{margin:0 0 16px;font-size:18px;line-height:1.65;color:rgba(238,240,236,.82)}
.vdk-man-t p:first-child{font-size:22px;font-weight:600;color:#fff}
.vdk-sign{margin-top:26px!important;padding-top:18px;border-top:1px solid rgba(255,255,255,.14);font-family:var(--vserif);font-style:italic;font-size:24px!important;color:var(--vgold)!important}
.vdk-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:0;border-top:1px solid var(--vl)}
.vdk-steps li{padding:30px 28px 10px 0}
.vdk-steps li+li{padding-left:28px;border-left:1px solid var(--vl)}
.vdk-steps i{display:block;font-style:normal;font-family:var(--vserif);font-style:italic;font-size:54px;line-height:1;color:var(--vgold)}
.vdk-steps h3{margin-top:18px;font-size:21px;letter-spacing:-.015em}
.vdk-steps p{margin:10px 0 0;font-size:16px;line-height:1.6;color:var(--vi2)}
.vdk-areas{list-style:none;margin:0 0 44px;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.vdk-areas li{padding:28px 24px;border-radius:20px;background:var(--vbg);border:1px solid var(--vl)}
.vdk-areas svg{width:38px;height:38px;color:var(--vg)}
.vdk-areas h3{margin-top:18px;font-size:20px}
.vdk-areas p{margin:10px 0 0;font-size:15.5px;line-height:1.55;color:var(--vi2)}
.vdk-txt{max-width:820px}
.vdk-txt p{margin:0 0 16px;font-size:18px;line-height:1.7;color:var(--vi2)}
.vdk-proof{list-style:none;margin:0 0 40px;padding:0;display:grid;grid-template-columns:repeat(4,1fr);border-block:1px solid var(--vl)}
.vdk-proof li{padding:28px 24px 26px 0}.vdk-proof li+li{padding-left:24px;border-left:1px solid var(--vl)}
.vdk-proof b{display:block;font-size:clamp(32px,3.4vw,48px);line-height:1;letter-spacing:-.04em;font-weight:600;color:var(--vg)}
.vdk-proof span{display:block;margin-top:10px;font-size:15px;line-height:1.45;color:var(--vm)}
.vdk-rv{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.vdk-rv figure{margin:0;display:flex;flex-direction:column;justify-content:space-between;gap:20px;padding:28px;border-radius:20px;background:#fff;border:1px solid var(--vl)}
.vdk-rv blockquote{margin:0;font-size:16.5px;line-height:1.6;color:var(--vi)}
.vdk-rv figcaption{font-size:14.5px;color:var(--vm)}.vdk-rv figcaption b{color:var(--vi)}.vdk-rv small{display:block;margin-top:3px;font-size:13px}
.vdk-more{margin:30px 0 0}.vdk-more a{display:inline-flex;align-items:center;gap:8px;font-size:17px;font-weight:600;color:var(--vg);text-decoration:none}.vdk-more svg{width:18px;height:18px}
.vdk-fmt{display:grid;grid-template-columns:.9fr 1.1fr;gap:60px;align-items:start}
.vdk-end{padding:110px 0;text-align:center;background:radial-gradient(60% 90% at 50% 0,#fff,rgba(255,255,255,0) 70%),linear-gradient(180deg,#f7f5f0,#ecefe9)}
.vdk-end h2{margin:0 auto 16px;max-width:none}
.vdk-end h2 em{font-family:var(--vserif);font-style:italic;font-weight:500;color:var(--vg)}
.vdk-end p{margin:0;font-size:18px;color:var(--vi2)}
.vdk-end .vdk-btns{justify-content:center}
@media (max-width:1100px){.vdk-hero-in{grid-template-columns:1fr;gap:36px;min-height:0}.vdk-sym,.vdk-rv{grid-template-columns:1fr 1fr}.vdk-steps,.vdk-areas,.vdk-proof{grid-template-columns:1fr 1fr}
 .vdk-steps li:nth-child(3){padding-left:0;border-left:0}.vdk-proof li:nth-child(3){padding-left:0;border-left:0}.vdk-man-in,.vdk-fmt{grid-template-columns:1fr;gap:30px}}
@media (max-width:640px){.vdk-w{width:calc(100% - 36px)}.vdk-sec{padding:64px 0}.vdk-man,.vdk-end{padding:72px 0}
 .vdk-hero-in{padding:20px 0 50px}.vdk-head .vdk-k{margin-top:24px}.vdk-hero h1{font-size:min(calc((100vw - 36px) * .145),64px)}
 .vdk-sym,.vdk-rv,.vdk-steps,.vdk-areas{grid-template-columns:1fr}.vdk-steps li,.vdk-steps li+li{padding:24px 0 6px;border-left:0}.vdk-steps li+li{border-top:1px solid var(--vl)}
 .vdk-proof li{padding:20px 12px 18px 0}.vdk-proof li+li{padding-left:12px}.vdk-proof li:nth-child(3){padding-left:0}.vdk-proof b{font-size:28px}.vdk-proof span{font-size:13.5px}
 .vdk-b{width:100%;justify-content:center}.vdk-mon{padding:16px}.vdk-mon-f b{font-size:14.5px}.vdk-mon-f div+div{padding-left:10px}.vdk-sym li{padding:22px}.vdk-txt p,.vdk-man-t p{font-size:17px}}
"""
