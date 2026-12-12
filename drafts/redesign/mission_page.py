"""12.12.2026 (Ник, макет «Наша миссия — возвращать сайты к жизни», рассвет в горах, ноутбук REBORN LAB): новая страница /missiya/.
Собирается только в новом дизайне: skin.py копирует собранную about/index.html (шапка, подвал, Метрика, cookie) и меняет
заголовки, разметку и <main>. Сцена — CSS/SVG, без сгенерированных картинок. В меню — пункт «Миссия» (site/index.html)."""
import re
import json
from svc_page import I, ic

URL = 'https://rebornlab.ru/missiya/'
TITLE = 'Миссия REBORN LAB — возвращать сайтам жизнь и делать их надёжной частью бизнеса'
DESC = ('Во что верит REBORN LAB: сайт — это актив бизнеса, технологии должны быть понятными, результат важнее обещаний. '
        'Создаём, восстанавливаем и развиваем сайты, серверы и автоматизацию.')

I['target2'] = ic('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.3"/><path d="m15 9 5-5M17 4h3v3"/>')
I['bolt2'] = ic('<path d="M13 3 5 14h6l-1 7 8-11h-6z"/>')
I['shield2'] = ic('<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><path d="m8.8 12.2 2.3 2.3 4.2-4.4"/>')
I['layers4'] = ic('<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/><path d="m3 10.5 9 5 9-5" opacity=".6"/>')
I['okm'] = ic('<circle cx="12" cy="12" r="9"/><path d="m8 12.3 2.7 2.7L16 9.5"/>')
ARR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

VALUES = [('target2', 'Стабильность', 'Сайты, которые работают и доступны для ваших клиентов.'),
          ('bolt2', 'Результат', 'Решения, которые дают реальную пользу бизнесу.'),
          ('shield2', 'Ответственность', 'Честно говорим, что можно сделать, а где есть ограничения.'),
          ('layers4', 'Развитие', 'Помогаем сайту расти вместе с вашим бизнесом, а не только чиним.')]
BELIEF = ['Сайт — это актив, а не разовая задача.', 'Проблемы нужно решать по делу, а не усложнять.',
          'Технологии должны помогать людям.', 'Долгосрочный результат важнее быстрых обещаний.']

BODY = '''
<section class="ms-sec"><div class="sv-w ms-txt">
<p class="ms-lead">Мы верим, что технологии должны помогать людям и бизнесу двигаться вперёд. Сайт должен открываться, принимать заявки, помогать клиентам находить нужное и приносить пользу владельцу. Сервер должен работать стабильно. Данные должны оставаться доступными. Автоматизация должна освобождать время, а не создавать новые проблемы.</p>
<p class="ms-quote"><b>Миссия REBORN LAB — создавать, восстанавливать и развивать цифровые инструменты, на которые можно положиться.</b></p>
<p>Мы берёмся за задачи, где важны техническая точность, ответственность и результат: от восстановления сайта без резервной копии до разработки сложных систем, интеграций и автоматизации бизнеса.</p>

<h2>Почему мы этим занимаемся</h2>
<p>За каждым сайтом стоит чья-то работа: вложенное время, деньги, знания, отношения с клиентами и планы на будущее. Когда сайт перестаёт работать, теряются не только страницы и файлы. Бизнес теряет обращения, заказы и доверие людей.</p>
<p>Мы не считаем, что хороший проект нужно выбрасывать при первой серьёзной проблеме. Иногда его можно восстановить из старых материалов, иногда хватает исправить несколько технических ошибок, а иногда правильнее построить всё заново.</p>
<p>Нам интересно находить решение там, где другие видят тупик: разобраться в устройстве системы, найти причину и вернуть проекту возможность нормально работать.</p>

<h2>Во что мы верим</h2>
<div class="ms-bel">
<div><h3>Сайт — это актив бизнеса</h3><p>У него есть история, посетители, позиции в поиске, адреса и накопленные данные. Мы стараемся сохранить то, что уже создано, и развивать это дальше.</p></div>
<div><h3>Технологии должны быть понятными</h3><p>Владелец бизнеса не обязан разбираться в PHP, DNS, серверах и базах данных. Наша задача — объяснить, что происходит, какие есть варианты и что действительно нужно сделать.</p></div>
<div><h3>Работать нужно на результат</h3><p>Важен не список выполненных действий, а то, что изменилось: сайт снова принимает заявки, страницы открываются быстрее, данные сохранены, система держит нагрузку.</p></div>
<div><h3>Ответственность важнее красивых обещаний</h3><p>Говорим о технических ограничениях, рисках и реальных сроках. Если задачу нельзя выполнить так, как задумано, предлагаем другой путь.</p></div>
<div><h3>Развитие не должно начинаться с нуля</h3><p>В уже работающем сайте, сервере или системе часто больше ценности, чем кажется. Мы умеем её находить и использовать для следующего этапа.</p></div>
</div>

<h2>Что мы делаем</h2>
<p>REBORN LAB объединяет разработку, техническую инженерию и практическую работу с цифровой инфраструктурой.</p>
<ul class="ms-do">
<li><b>Создаём сайты и системы.</b> Проекты на WordPress, 1С-Битрикс и других CMS. <a href="/services/web-development/">Разработка</a></li>
<li><b>Восстанавливаем проекты.</b> Сайты после потери хостинга, базы данных, повреждения файлов и других сбоев. <a href="/vosstanovlenie-sajta/">Восстановление</a></li>
<li><b>Приводим сайты в порядок.</b> Ошибки, скорость, формы, почта и интеграции. <a href="/services/site-fix/">Исправление сайта</a></li>
<li><b>Настраиваем серверы.</b> Linux, VPS, базы данных, DNS, SSL и резервные копии. <a href="/servery/">Серверы и защита</a></li>
<li><b>Автоматизируем процессы.</b> Telegram-боты, интеграции и ИИ-помощники. <a href="/services/automation/">Автоматизация</a></li>
<li><b>Сопровождаем проекты.</b> Доступность, безопасность и стабильная работа. <a href="/services/support/">Поддержка</a></li>
</ul>
<p>Для нас эти направления связаны. Сайт не существует отдельно от сервера, формы — отдельно от почты, а автоматизация — отдельно от процессов компании. Поэтому смотрим на задачу целиком.</p>

<h2>Как мы работаем</h2>
<ol class="ms-how">
<li><b>Сначала разбираемся.</b> Изучаем проект, доступные материалы, техническое состояние и настоящую причину проблемы.</li>
<li><b>Предлагаем решение.</b> Объясняем, что можно сохранить, что нужно изменить и какой получится результат.</li>
<li><b>Работаем аккуратно.</b> Перед серьёзными изменениями делаем копии, проверяем совместимость и учитываем то, что уже работает.</li>
<li><b>Проверяем результат.</b> Сайт, формы, интеграции, мобильную версию и основные сценарии.</li>
<li><b>Остаёмся на связи.</b> Передаём доступы и инструкции, при необходимости продолжаем сопровождение.</li>
</ol>

<h2>Проекты, в которых есть смысл</h2>
<p>Нам близок бизнес, который строит что-то надолго: развивает продукт, улучшает обслуживание, бережно относится к клиентам и хочет использовать технологии с пользой.</p>
<p>Мы любим сложные технические задачи, но не усложняем то, что можно решить проще. Иногда лучший результат — несколько точных исправлений вместо полной переделки. Мы не стремимся внедрить как можно больше технологий, мы хотим, чтобы выбранные решения работали.</p>

<div class="ms-end"><p class="ms-end-h">Создавать, восстанавливать, развивать</p>
<p>Цифровые проекты переживают сбои, меняются, растут и начинают новый этап. Наша работа — помогать им проходить этот путь. Если у вас есть идея, действующий проект или сайт, которому нужна новая жизнь, расскажите о нём — обсудим, что можно сделать.</p>
<p class="ms-btns"><a class="ms-b1" href="https://t.me/Reborn_Lab" rel="noopener">Написать в Telegram ''' + ARR + '''</a><a class="ms-b2" href="/cases/">Посмотреть кейсы</a></p></div>
</div></section>'''


def _scene():
    ridge = lambda d, c, o: f'<path d="{d}" fill="{c}" opacity="{o}"/>'
    return ('<svg class="ms-sky" viewBox="0 0 1000 560" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            '<defs><linearGradient id="ms-s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe0ef"/><stop offset=".45" stop-color="#f6dcc0"/><stop offset=".62" stop-color="#ffd59a"/><stop offset="1" stop-color="#f3efe8"/></linearGradient>'
            '<radialGradient id="ms-sun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff7df"/><stop offset=".35" stop-color="#ffd77f" stop-opacity=".9"/><stop offset="1" stop-color="#ffb347" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="ms-fog" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".85"/></linearGradient></defs>'
            '<rect width="1000" height="560" fill="url(#ms-s)"/><circle cx="560" cy="300" r="170" fill="url(#ms-sun)"/>'
            + ridge('M0 330 120 270 230 300 340 240 450 290 560 250 680 300 800 240 1000 300V560H0z', '#9fb3c4', .55)
            + ridge('M0 370 140 320 260 350 380 300 520 350 640 320 760 360 880 310 1000 340V560H0z', '#6f8597', .6)
            + '<rect y="340" width="1000" height="110" fill="url(#ms-fog)"/>'
            + ridge('M0 430 160 390 300 420 420 380 560 420 700 390 840 430 1000 400V560H0z', '#4d6470', .7)
            + '</svg>')


def _tree():
    return ('<svg class="ms-tree" viewBox="0 0 300 300" aria-hidden="true"><path d="M150 300c10-60 0-90 -20-130s-10-70 30-90" stroke="#5a4636" stroke-width="12" fill="none" stroke-linecap="round"/>'
            '<path d="M140 170c30-10 60-20 90-50M132 120c-30-10-60-5-90 10" stroke="#5a4636" stroke-width="7" fill="none" stroke-linecap="round"/>'
            '<g fill="#3d6b3a"><ellipse cx="230" cy="110" rx="60" ry="22"/><ellipse cx="170" cy="70" rx="70" ry="24"/><ellipse cx="60" cy="125" rx="55" ry="20"/><ellipse cx="120" cy="40" rx="50" ry="18"/></g>'
            '<g fill="#5e8f4e" opacity=".8"><ellipse cx="240" cy="100" rx="40" ry="12"/><ellipse cx="160" cy="60" rx="45" ry="12"/><ellipse cx="70" cy="118" rx="35" ry="10"/></g></svg>')


def page(about_html):
    vals = ''.join(f'<li>{I[i]}<div><h3>{t}</h3><p>{d}</p></div></li>' for i, t, d in VALUES)
    bel = ''.join(f'<li>{I["okm"]}<span>{t}</span></li>' for t in BELIEF)
    hero = f'''<div class="sv msx">
<section class="ms-hero">{_scene()}{_tree()}<i class="ms-rock"></i>
  <div class="ms-lap" aria-hidden="true"><div class="ms-scr"><span class="ms-logo"><i></i>REBORN LAB</span></div><i class="ms-kb"></i></div>
  <div class="ms-mug" aria-hidden="true"><i></i><i></i><i></i></div>
  <div class="sv-w ms-in"><div class="ms-head">
    <nav class="sv-crumb" aria-label="Хлебные крошки"><a href="/" aria-label="Главная">{I["home"]}</a>›<a href="/">Главная</a>›<a href="/about/">О студии</a>›<span>Миссия</span></nav>
    <p class="ms-k">О студии</p>
    <h1>Наша миссия <span>возвращать сайты <em>к жизни</em> и делать их надёжной частью бизнеса.</span></h1>
    <p class="ms-sub">Мы решаем реальные задачи: восстанавливаем, приводим в порядок, ускоряем и автоматизируем сайты, чтобы они стабильно работали, приносили клиентов и не создавали проблем.</p>
    <a class="ms-b1" href="/about/">Познакомиться со студией {ARR}</a></div></div>
</section>
<section class="ms-vals"><div class="sv-w"><ul>{vals}</ul></div></section>
<section class="ms-belw"><div class="sv-w"><div class="ms-belb"><i class="ms-mnt" aria-hidden="true"></i><div><p class="ms-belh">Во что мы верим</p><ul>{bel}</ul></div></div></div></section>
{BODY}
</div>'''
    s = about_html
    a, b = s.index('<main>') + 6, s.index('</main>')
    s = s[:a] + '\n' + hero + '\n' + s[b:]
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', s, count=1, flags=re.S)
    s = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]*', lambda m: m.group(1) + DESC, s)
    s = re.sub(r'(<meta (?:property|name)="(?:og:title|twitter:title|og:image:alt)" content=")[^"]*', lambda m: m.group(1) + TITLE, s)
    s = s.replace('https://rebornlab.ru/about/"', URL + '"')
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://rebornlab.ru/"},
        {"@type": "ListItem", "position": 2, "name": "О студии", "item": "https://rebornlab.ru/about/"},
        {"@type": "ListItem", "position": 3, "name": "Миссия", "item": URL}]}
    s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n</head>', 1)
    return s


CSS = r"""
/* ── /missiya/ по макету (12.12) ── */
.ms-hero{position:relative;overflow:hidden;min-height:560px;background:#f3efe8}
.ms-sky{position:absolute;inset:0;width:100%;height:100%}
.ms-hero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(247,248,250,.97) 0,rgba(247,248,250,.9) 32%,rgba(247,248,250,.35) 52%,transparent 66%);pointer-events:none}
.ms-tree{position:absolute;right:-30px;top:-10px;width:380px;height:380px;z-index:1}
.ms-rock{position:absolute;right:-4%;bottom:-40px;width:60%;height:200px;border-radius:50% 40% 0 0/80% 70% 0 0;background:linear-gradient(170deg,#7d7a72,#4f4c46 60%,#3a3833);z-index:1}
.ms-lap{position:absolute;right:15%;bottom:96px;width:300px;z-index:2;transform:rotate(-4deg)}
.ms-scr{height:190px;border-radius:10px 10px 4px 4px;border:7px solid #2b2d30;background:linear-gradient(160deg,#1f2b33,#3c5465 55%,#6d8493);display:flex;align-items:center;justify-content:center;box-shadow:0 20px 40px -20px rgba(0,0,0,.6)}
.ms-logo{display:flex;align-items:center;gap:8px;color:#fff;font-weight:800;font-style:italic;font-size:22px;letter-spacing:.01em}.ms-logo i{width:9px;height:30px;background:#22c55e;transform:skewX(-18deg);border-radius:2px}
.ms-kb{display:block;height:12px;margin:0 -16px;border-radius:0 0 12px 12px;background:linear-gradient(180deg,#c9cdd2,#8d9298)}
.ms-mug{position:absolute;right:38%;bottom:100px;width:46px;height:50px;border-radius:4px 4px 10px 10px;background:linear-gradient(90deg,#8c9196,#d5d9dd 45%,#7d8287);z-index:2}
.ms-mug::after{content:"";position:absolute;right:-14px;top:10px;width:14px;height:22px;border:5px solid #9ba0a5;border-left:0;border-radius:0 12px 12px 0}
.ms-mug i{position:absolute;bottom:56px;width:6px;height:30px;border-radius:50%;background:rgba(255,255,255,.7);filter:blur(4px);animation:ms-st 3s ease-in-out infinite}.ms-mug i:nth-child(1){left:8px}.ms-mug i:nth-child(2){left:20px;animation-delay:.8s}.ms-mug i:nth-child(3){left:32px;animation-delay:1.6s}
@keyframes ms-st{0%{opacity:0;transform:translateY(8px)}50%{opacity:.8}100%{opacity:0;transform:translateY(-14px)}}
@media (prefers-reduced-motion:reduce){.ms-mug i{animation:none}}
.ms-in{position:relative;z-index:3;padding-top:22px;padding-bottom:56px}
.ms-head{max-width:640px}
.ms-k{display:flex;align-items:center;gap:12px;margin:26px 0 10px;font-size:15px;font-weight:700;letter-spacing:.06em;text-transform:uppercase}.ms-k::before{content:"";width:26px;height:3px;background:#1f8a3c}
.ms-head h1{margin:0 0 18px;font-size:clamp(44px,5vw,76px);line-height:1;letter-spacing:-.035em}
.ms-head h1 span{display:block;margin-top:14px;font-size:clamp(26px,2.7vw,40px);line-height:1.15;font-weight:600;letter-spacing:-.02em;color:#20262b}
.ms-head h1 em{font-style:italic;color:#1f8a3c}
.ms-sub{margin:0 0 28px;font-size:18px;line-height:1.5;color:#2f3638;max-width:560px}
.ms-b1{display:inline-flex;align-items:center;gap:10px;padding:16px 28px;border-radius:12px;background:linear-gradient(180deg,#1f8a3c,#166b2e);color:#fff;font-weight:600;font-size:17px;text-decoration:none;box-shadow:0 16px 28px -14px rgba(22,107,46,.8)}.ms-b1 svg{width:20px;height:20px}.ms-b1:hover{filter:brightness(1.08)}
.ms-vals{padding:30px 0 10px}
.ms-vals ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}
.ms-vals li{display:flex;gap:16px;padding:6px 24px}.ms-vals li:first-child{padding-left:0}.ms-vals li+li{border-left:1px solid #e3e6e4}
.ms-vals svg{width:42px;height:42px;flex:none;color:#1f8a3c}.ms-vals h3{margin:2px 0 6px;font-size:20px}.ms-vals p{margin:0;font-size:15px;line-height:1.5;color:#4a5650}
.ms-belw{padding:24px 0 10px}
.ms-belb{position:relative;display:grid;grid-template-columns:25% 1fr;align-items:center;border-radius:22px;overflow:hidden;background:#f6f8f7;border:1px solid #e6ebe8}
.ms-mnt{align-self:stretch;min-height:200px;background:linear-gradient(160deg,#cfe3d6,#6fa287 50%,#2f6a4c);clip-path:polygon(0 100%,0 40%,22% 12%,40% 38%,58% 8%,82% 44%,100% 30%,100% 100%)}
.ms-belb>div{padding:28px 30px}
.ms-belh{margin:0 0 18px;display:flex;align-items:center;gap:18px;font-size:clamp(26px,2.4vw,34px);font-weight:700;letter-spacing:-.02em}.ms-belh::after{content:"";width:42px;height:3px;background:#1f8a3c}
.ms-belb ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}
.ms-belb li{display:flex;gap:12px;padding:0 20px;font-size:16.5px;line-height:1.4}.ms-belb li:first-child{padding-left:0}.ms-belb li+li{border-left:1px solid #dfe5e1}.ms-belb li svg{width:28px;height:28px;flex:none;color:#1f8a3c}
.ms-sec{padding:40px 0 30px}
.ms-txt{max-width:860px}
.ms-txt h2{margin:46px 0 14px;font-size:clamp(26px,2.4vw,34px);letter-spacing:-.02em}
.ms-txt p{font-size:17.5px;line-height:1.65;color:#2f3638;margin:0 0 14px}
.ms-lead{font-size:19px!important}
.ms-quote{padding:20px 24px;border-left:4px solid #1f8a3c;border-radius:0 14px 14px 0;background:#eef6ef;font-size:19px!important}
.ms-bel{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.ms-bel div{padding:20px 22px;border-radius:16px;background:#fff;border:1px solid #e6ebe8}.ms-bel h3{margin:0 0 8px;font-size:18px}.ms-bel p{margin:0!important;font-size:15.5px!important}
.ms-do{list-style:none;margin:0 0 16px;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:12px}
.ms-do li{padding:16px 18px;border-radius:14px;background:#fff;border:1px solid #e6ebe8;font-size:15.5px;line-height:1.5;color:#2f3638}.ms-do b{display:block;color:#16201a;margin-bottom:2px}.ms-do a{display:inline-block;margin-top:6px;color:#1f8a3c;font-weight:600;font-size:14.5px}
.ms-how{margin:0 0 10px;padding:0;list-style:none;counter-reset:m;display:grid;gap:10px}
.ms-how li{counter-increment:m;position:relative;padding:14px 18px 14px 58px;border-radius:14px;background:#fff;border:1px solid #e6ebe8;font-size:16px;line-height:1.5;color:#2f3638}
.ms-how li::before{content:counter(m);position:absolute;left:16px;top:13px;display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:#1f8a3c;color:#fff;font-weight:700;font-size:14px}
.ms-end{margin-top:40px;padding:30px 32px;border-radius:20px;background:linear-gradient(135deg,#eaf5ec,#fbfcfb);border:1px solid #d6e8d2}
.ms-end-h{margin:0 0 10px!important;font-size:clamp(24px,2.2vw,30px)!important;font-weight:700;color:#16201a!important}
.ms-btns{display:flex;flex-wrap:wrap;gap:12px;margin:18px 0 0!important}
.ms-b2{display:inline-flex;align-items:center;padding:15px 24px;border-radius:12px;border:1px solid #cfd9d3;background:#fff;color:#16201a;font-weight:600;text-decoration:none}
@media (max-width:1180px){.ms-lap{right:4%;width:250px}.ms-scr{height:160px}.ms-mug{right:34%}.ms-tree{width:300px;height:300px}.ms-vals ul{grid-template-columns:1fr 1fr;gap:20px 0}.ms-vals li:nth-child(3){padding-left:0;border:0}
 .ms-belb{grid-template-columns:1fr}.ms-mnt{min-height:90px}.ms-belb ul{grid-template-columns:1fr 1fr;gap:14px 0}.ms-belb li:nth-child(3){padding-left:0;border:0}}
@media (max-width:760px){.ms-hero{min-height:0}.ms-hero::after{background:linear-gradient(180deg,rgba(247,248,250,.95) 0,rgba(247,248,250,.88) 62%,rgba(247,248,250,.2) 100%)}
 .ms-lap{position:relative;right:auto;bottom:auto;margin:-20px auto 30px;width:240px;transform:none;z-index:3}.ms-mug,.ms-tree{display:none}.ms-rock{width:120%;right:-10%;height:120px}
 .ms-vals ul,.ms-belb ul,.ms-bel,.ms-do{grid-template-columns:1fr}.ms-vals li,.ms-belb li{padding:0!important;border:0!important}.ms-head h1{font-size:44px}.ms-head h1 span{font-size:26px}}
"""
