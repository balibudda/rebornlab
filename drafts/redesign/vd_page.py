"""24.12.2026 (Ник): лендинг /veb-doktor/ «Веб-доктор» — личная работа Николая: кризис-менеджмент, рост продаж, развитие компании.
v2 (Ник: «слабо, сделай Полтергейст, фантастику, лендинг на миллион долларов»): тёмная кино-сцена.
Первый экран — проект «без пульса»: плоская линия на мониторе, фонарик под курсором высвечивает «призраков» (проблемы),
разряд дефибриллятора (кнопка или сам через 6 с) — вспышка, линия оживает в сердцебиение, страница загорается.
Дальше: карточки-симптомы переворачиваются в лечение, манифест загорается по словам при прокрутке, шаги с ЭКГ по прокрутке,
карточки со светом за курсором, счётчики, снимки живых кейсов в 3D, отзывы, бьющееся сердце в финале.
Собирается как /missiya/: skin.py берёт about/index.html (шапка, подвал, Метрика) и меняет <main>. Всё своё, без библиотек.
Цену НЕ указываем (Ник: от 50 тыс./мес — только в разговоре). Форм нет (правило 11.12) — Telegram и WhatsApp.
Цифры и отзывы — из src/cases.mjs. Префикс классов vdk- (свободен по сайту)."""
import vd_voice
import json
import os
import re
import subprocess

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
URL = 'https://rebornlab.ru/veb-doktor/'
TITLE = 'Веб-доктор — кризис-менеджмент и рост продаж для бизнеса | REBORN LAB'
DESC = ('Веб-доктор REBORN LAB: кризис-менеджмент, увеличение продаж и развитие компании. Разбираю бизнес и сайт, нахожу, '
        'где проект встал, и помогаю сдвинуть его с места. Можно просто попробовать, без обязательств. Пришлите проект в Telegram.')
OG = 'https://rebornlab.ru/assets/og-veb-doktor.jpg'
FAQ = [
    ('Что такое «Веб-доктор»?', 'Это моя личная работа с вашим проектом: кризис-менеджмент, увеличение продаж и развитие компании. '
     'Я разбираю бизнес целиком, нахожу, где он встал, и вместе со студией REBORN LAB делаю то, что нужно, чтобы заказы пошли снова.'),
    ('Чем это отличается от маркетолога или агентства?', 'Агентство обычно продаёт одну услугу: рекламу, SEO или сайт. Я смотрю на всё сразу и отвечаю за результат целиком. '
     'Если дело не в рекламе, я не стану её продавать. А всё, что касается сайта и техники, делает моя же студия, без лишних звеньев.'),
    ('Сколько стоит работа?', 'Стоимость называю после того, как посмотрю проект. У каждого проекта своя мера: кому-то хватает небольшого шага, чтобы сдвинуться с места, кому-то нужна большая перестройка. Можно начать с малого и просто попробовать, а продолжать или остановиться, решаете вы.'),
    ('С какими проектами вы работаете?', 'Интернет-магазины, производство, услуги, школы, студии, клиники, сервисы. Главное условие одно: я должен видеть, чем могу помочь, и быть готов отвечать за проект. Если нет, говорю об этом сразу.'),
    ('Когда будет результат?', 'Первые правки на сайте и в обработке заявок студия делает в первые дни. А вот рост продаж зависит от рынка и от самого проекта, поэтому сроки и цифры заранее не обещаю. После разбора скажу, чего реально ждать.'),
    ('Нужен ли новый сайт?', 'Не обязательно. Иногда хватает нескольких точных правок. Иногда нужен новый сайт или премиальный лендинг. А иногда проблема вообще не в сайте, и тогда я так и скажу.'),
    ('Как начать?', 'Напишите в Telegram или WhatsApp: ссылка на сайт и пара слов о том, что происходит. Можно голосовым. Я посмотрю и отвечу сам.'),
]
TG = 'https://t.me/Reborn_Lab'
WA = 'https://wa.me/79680306779'


def ic(d, w=1.7):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'


ARR = ic('<path d="M5 12h14M13 6l6 6-6 6"/>', 2)
TGI = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M21.5 3.6 2.9 10.8c-1.3.5-1.2 1.2-.2 1.5l4.7 1.5 1.8 5.6c.2.6.4.8.9.8.4 0 .6-.2.9-.4l2.3-2.2 4.7 3.5c.9.5 1.5.2 1.7-.8l3.1-14.6c.3-1.3-.5-1.8-1.3-1.5ZM9 13.5l9.4-5.9c.5-.3.9-.1.5.2l-7.8 7-.3 3.4L9 13.5Z"/></svg>'
WAI = ic('<path d="M4.5 19.5l1.1-3.8A8.2 8.2 0 1 1 8.6 18.6z"/><path d="M9.5 8.5c0 3 3 6 6 6l1-1.5-2-1-1 .8c-1-.5-1.8-1.3-2.3-2.3l.8-1-1-2z"/>')
BOLT = ic('<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>', 2)

GHOSTS = ['заявок нет', 'реклама сливает', 'сайт молчит', 'всё на мне', 'клиенты ушли', 'проект встал', 'продажи упали',
          'команда устала', 'непонятно куда расти', 'звонков нет', 'деньги уходят', 'никто не отвечает']

SYMPTOMS = [
    ('Заявок стало меньше', 'а почему, никто толком объяснить не может.',
     'Прохожу путь клиента от поиска до оплаты и нахожу место, где он теряется.'),
    ('Сайт есть, продаж нет', 'красиво, дорого, и тишина.',
     'Смотрю, что сайт говорит человеку за первые секунды и почему тот уходит молча.'),
    ('Проект встал', 'вроде всё делаете, а движения нет уже несколько месяцев.',
     'Ищу, что тормозит: предложение, процесс, люди или техника. Убираем по одному.'),
    ('Всё держится на вас', 'команда ждёт решений, а сил на них не остаётся.',
     'Беру часть решений на себя и выстраиваю порядок, где дело идёт без ручного толкания.'),
    ('Реклама не окупается', 'деньги уходят, звонков столько же.',
     'Сначала чиним то, куда ведёт реклама. Потом решаем, стоит ли за неё платить дальше.'),
    ('Хочется вырасти', 'но непонятно, куда вкладывать следующий рубль.',
     'Считаем, что уже работает, и вкладываемся туда, где отдача видна, а не обещана.'),
]

STEPS = [
    ('Присылаете проект', 'Ссылку на сайт и пару слов о том, что болит. Можно голосовым. Длинных брифов не нужно.'),
    ('Я смотрю и изучаю', 'Ваше дело целиком: что уже есть, что не работает, где и почему всё встало. Сайт, заявки, продажи, путь клиента.'),
    ('Отвечаю прямо: могу или нет', 'Если вижу, чем помочь, и готов отвечать за этот проект перед Богом, говорю «да» и объясняю план. Если нет, то нет.'),
    ('Пробуем', 'Начинаем с шага, который сдвинет проект. Захотите продолжить, продолжим. Захотите остановиться, остановимся. Вы видите, что сделано и что изменилось.'),
]

AREAS = [
    (ic('<path d="M12 3 3 20h18z"/><path d="M12 10v4M12 17h.01"/>'), 'Кризис-менеджмент',
     'Всё сыпется: падают заявки, ушёл ключевой человек, сайт лёг. Сначала останавливаем потерю, потом разбираемся с причиной.'),
    (ic('<path d="M3 20h18M6 16l4-5 3 3 6-8"/><path d="M15 6h4v4"/>'), 'Рост продаж',
     'Ищу, где теряются деньги: на сайте, в обработке заявок, в самом предложении. Чаще всего они лежат на виду.'),
    (ic('<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>'), 'Развитие компании',
     'Куда расти дальше и что для этого убрать. Новые направления, новые продукты, порядок в том, что уже работает.'),
    (ic('<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/><path d="m8 11 2.5 2.5L16 8"/>'), 'Сайт и цифровая часть',
     'Руками делает студия: сайт, скорость, поиск, заявки, автоматизация, боты. Всё в одних руках, без подрядчиков на стороне.'),
]

MANIFEST = ('Моё внимание всегда стоило денег. И всегда давало результат тем, кто ко мне обращался. '
            'Никакой магии. Просто так работает: я даю внимание, а вы отбиваете вложенное и получаете новое.')



def _data():
    js = ('import("./src/cases.mjs").then(m=>console.log(JSON.stringify({n:m.CASES.length,'
          'c:Object.fromEntries(m.CASES.map(c=>[c.slug,{m:c.metrics||[],img:c.img,d:c.domain}])),'
          'r:m.REVIEWS.map(r=>({who:r.who,role:r.role,src:r.src,text:r.text}))})))')
    return json.loads(subprocess.check_output(['node', '-e', js], cwd=REPO))


def _short(t, n=230):
    if len(t) <= n:
        return t
    cut = t[:n]
    k = max(cut.rfind('. '), cut.rfind('! '))
    return cut[:k + 1] if k > 80 else cut.rsplit(' ', 1)[0] + '…'


def _num(v):
    # «33 325» → считаем до 33325; «86 → 18 ГБ» и прочее — показываем как есть
    d = v.replace(' ', '').replace('\u00a0', '')
    return d if d.isdigit() else ''


def page(about_html):
    gh = ''.join(f'<span style="--gx:{(i * 37 + 9) % 88 + 4}%;--gy:{(i * 53 + 17) % 78 + 8}%;--gd:{(i * 0.7) % 5:.1f}s;--gs:{0.8 + (i % 4) * 0.22:.2f}">{w}</span>' for i, w in enumerate(GHOSTS))
    sy = ''.join(f'<li class="vdk-card" tabindex="0"><div class="vdk-card-in"><div class="vdk-card-f"><i>симптом {i + 1:02d}</i><b>{a}</b><span>{b}</span><em>навести · лечение</em></div>'
                 f'<div class="vdk-card-b"><i>что делаю</i><p>{c}</p></div></div></li>' for i, (a, b, c) in enumerate(SYMPTOMS))
    st = ''.join(f'<li class="vdk-step" data-i="{i}"><i>{i + 1:02d}</i><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(STEPS))
    ar = ''.join(f'<li class="vdk-glow vdk-rv-up">{i}<h3>{a}</h3><p>{b}</p></li>' for i, a, b in AREAS)
    mw = ''.join(f'<span>{w} </span>' for w in MANIFEST.split(' '))
    faq = ''.join(f'<details class="vdk-rv-up"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
    btns = (f'<a class="vdk-b vdk-b1" href="{TG}" data-goal="vd_telegram">{TGI}<span>Прислать проект</span></a>'
            f'<a class="vdk-b vdk-b2" href="{WA}" data-goal="whatsapp">{WAI}<span>WhatsApp</span></a>')
    body = f'''<div class="vdk" id="vdk">
<section class="vdk-hero" id="vdk-hero">
  <canvas class="vdk-cv" id="vdk-cv" aria-hidden="true"></canvas>
  <div class="vdk-ghost" aria-hidden="true">{gh}</div>
  <div class="vdk-scan" aria-hidden="true"></div>
  <div class="vdk-flash" aria-hidden="true"></div>
  <div class="vdk-w vdk-hero-in">
    <nav class="vdk-crumb" aria-label="Хлебные крошки"><a href="/">Главная</a><span>/</span><span>Веб-доктор</span></nav>
    <p class="vdk-k"><i class="vdk-led"></i><span class="vdk-st" data-dead="Пациент: ваш проект · пульса нет" data-live="Пульс есть · проект оживает">Пациент: ваш проект · пульса нет</span></p>
    <h1 class="vdk-h1"><span class="vdk-gl" data-t="Вдохну жизнь">Вдохну жизнь</span><em>в ваш проект.</em></h1>
    <p class="vdk-sub">Веб-доктор. Кризис-менеджмент, рост продаж и развитие компании. Смотрю на дело целиком, нахожу, где всё встало, и запускаю снова.</p>
    <div class="vdk-btns">
      <button type="button" class="vdk-b vdk-shock" id="vdk-shock">{BOLT}<span>Разряд</span></button>
      {btns}
    </div>
    <div class="vdk-hud" aria-hidden="true"><div class="vdk-cd"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" class="vdk-cd-bg"/><circle cx="50" cy="50" r="44" class="vdk-cd-ar" id="vdk-cd-ar"/></svg><b id="vdk-cd">5</b><small>до разряда</small></div><div><small>пульс</small><b id="vdk-bpm">0</b><small>уд/мин</small></div><div><small>статус</small><b class="vdk-hud-s">нет ритма</b></div><div class="vdk-hud-hint">поводите курсором по экрану: видно, что мешает проекту</div></div>
  </div>
  <a class="vdk-down" href="#vdk-sym" aria-label="Листать ниже"><i></i></a>
</section>

<section class="vdk-sec" id="vdk-sym"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Диагноз</p>
  <h2 class="vdk-rv-up">Узнаёте свой проект? <em>Наведите на симптом.</em></h2>
  <ul class="vdk-cards">{sy}</ul>
</div></section>

<section class="vdk-man" id="vdk-man"><div class="vdk-man-st"><div class="vdk-w">
  <p class="vdk-k">Почему это работает</p>
  <p class="vdk-man-q">{mw}</p>
  <p class="vdk-sign">Николай, REBORN LAB</p>
</div></div></section>

{vd_voice.html()}

<section class="vdk-proc" id="vdk-proc"><div class="vdk-proc-st"><div class="vdk-w">
  <p class="vdk-k">Как это устроено</p>
  <h2>Четыре шага. <em>Без брифов на сорок вопросов.</em></h2>
  <svg class="vdk-proc-ln" viewBox="0 0 1200 120" preserveAspectRatio="none" aria-hidden="true"><path class="vdk-pl-bg" d="M0 60H1200"/><path class="vdk-pl" id="vdk-pl" d="M0 60H120l18-30 22 70 26-100 24 110 18-50H420l18-30 22 70 26-100 24 110 18-50H720l18-30 22 70 26-100 24 110 18-50H1020l18-30 22 70 26-100 24 110 18-50H1200"/></svg>
  <ol class="vdk-steps">{st}</ol>
</div></div></section>

<section class="vdk-sec"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Что лечу</p>
  <h2 class="vdk-rv-up">Не только сайт. <em>Всё, от чего зависят заказы.</em></h2>
  <ul class="vdk-areas">{ar}</ul>
  <div class="vdk-txt vdk-rv-up">
    <p>Проекты бывают разные. Магазин, который перестал продавать. Производство, где заявки теряются между сайтом и менеджером. Студия, мастерская, школа, клиника, сервис. Иногда хватает одной точной правки. Иногда нужен новый сайт или премиальная страница, которая наконец говорит о вас так, как вы того стоите. Иногда дело вообще не в сайте, и это я тоже скажу.</p>
    <p>За цифровую часть отвечает студия REBORN LAB: сайты на 1С-Битрикс, WordPress и своём коде, возвращение упавших проектов, скорость, защита, автоматизация. От разговора до результата не нужно искать ещё пятерых исполнителей.</p>
  </div>
</div></section>

<section class="vdk-sec vdk-fmt-s"><div class="vdk-w vdk-fmt">
  <div class="vdk-rv-up"><p class="vdk-k">Формат</p><h2>Просто попробовать. <em>Ни к чему не обязывает.</em></h2></div>
  <div class="vdk-txt vdk-rv-up">
    <p>Первый разговор ничего не стоит: присылаете проект, я смотрю и честно говорю, могу ли помочь. Дальше можно просто попробовать: один шаг, столько внимания, сколько нужно, чтобы проект сдвинулся с места. Захотите продолжить, продолжим. Захотите остановиться, остановимся. Никаких абонементов и обязательств.</p>
    <p>Да, моё внимание стоит денег. Сумму называю лично, после того как посмотрю проект: она зависит от его масштаба и от того, сколько нужно энергии. Обещать рост «в три раза за месяц» не буду. Буду говорить, что вижу, что делаем и что изменилось.</p>
    <p>Если проект не мой, скажу сразу и без обид. Лучше прямое «нет» на старте, чем полгода вместе впустую.</p>
  </div>
</div></section>

<section class="vdk-sec vdk-faq"><div class="vdk-w vdk-fmt">
  <div class="vdk-rv-up"><p class="vdk-k">Вопросы</p><h2>Что обычно <em>спрашивают.</em></h2></div>
  <div class="vdk-faq-l">{faq}</div>
</div></section>

<section class="vdk-end" id="vdk-end"><div class="vdk-w vdk-end-in">
  <div class="vdk-heart" aria-hidden="true"><svg viewBox="0 0 100 90"><path d="M50 84 C18 62 4 44 4 27 C4 13 15 4 28 4 C38 4 46 10 50 18 C54 10 62 4 72 4 C85 4 96 13 96 27 C96 44 82 62 50 84Z"/></svg><i></i><i></i></div>
  <h2>Если откликнулось, пишите. <em>Я не кусаюсь.</em></h2>
  <p>Ссылка на сайт и пара слов о том, что происходит. Можно голосовым. Отвечаю сам.</p>
  <div class="vdk-btns vdk-end-b"><a class="vdk-b vdk-b1" href="{TG}" data-goal="vd_welcome">{TGI}<span>Добро пожаловать</span></a><a class="vdk-b vdk-b2" href="{WA}" data-goal="whatsapp">{WAI}<span>WhatsApp</span></a></div>
  <p class="vdk-note">Беру не всех. Сначала смотрю и говорю, могу ли помочь.</p>
</div></section>
</div>
<script>{JS}</script><script>{vd_voice.JS}</script>'''
    s = about_html
    a, b = s.index('<main>') + 6, s.index('</main>')
    s = s[:a] + '\n' + body + '\n' + s[b:]
    s = s.replace('<body', '<body data-vdk="1"', 1)
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', s, count=1, flags=re.S)
    s = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]*', lambda m: m.group(1) + DESC, s)
    s = re.sub(r'(<meta (?:property|name)="(?:og:title|twitter:title|og:image:alt)" content=")[^"]*', lambda m: m.group(1) + TITLE, s)
    s = s.replace('https://rebornlab.ru/about/"', URL + '"')
    s = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*', lambda m: m.group(1) + OG, s)
    s = s.replace('<meta property="og:image"', '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">\n<meta property="og:image"', 1)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://rebornlab.ru/"},
        {"@type": "ListItem", "position": 2, "name": "Веб-доктор", "item": URL}]},
        {"@context": "https://schema.org", "@type": "Service", "name": "Веб-доктор: кризис-менеджмент, рост продаж и развитие компании",
         "serviceType": "Кризис-менеджмент, увеличение продаж, развитие компании", "image": OG,
         "provider": {"@type": "Organization", "name": "REBORN LAB", "url": "https://rebornlab.ru/"}, "areaServed": "RU", "url": URL},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
    s = s.replace('</head>', '<meta name="theme-color" content="#07080b">\n<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n</head>', 1)
    return s


JS = r"""
(()=>{
const R=document.getElementById('vdk');if(!R)return;
const hero=document.getElementById('vdk-hero'),cv=document.getElementById('vdk-cv'),cx=cv.getContext('2d');
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches,TOUCH=matchMedia('(hover: none)').matches;
let W=0,H=0,DPR=1,alive=false,aliveT=0,bpm=0,shake=0;
const P=[];const NP=innerWidth<700?55:130;
function size(){DPR=Math.min(devicePixelRatio||1,2);W=hero.clientWidth;H=hero.clientHeight;cv.width=W*DPR;cv.height=H*DPR;cx.setTransform(DPR,0,0,DPR,0,0);buf=new Float32Array(Math.ceil(W/2)+2)}
let buf=new Float32Array(10),ph=0,head=0;
for(let i=0;i<NP;i++)P.push({x:Math.random(),y:Math.random(),vx:0,vy:-(.0002+Math.random()*.0006),r:.4+Math.random()*1.8,a:.15+Math.random()*.5,t:Math.random()*6.28});
// форма удара сердца (P-QRS-T) по фазе 0..1
function beat(p){if(p<.08)return Math.sin(p/.08*Math.PI)*.08;if(p<.14)return 0;if(p<.16)return -.12;if(p<.19)return 1;if(p<.22)return -.35;if(p<.26)return 0;if(p<.4)return Math.sin((p-.26)/.14*Math.PI)*.18;return 0}
let audio=null;function beep(f,d){try{audio=audio||new (window.AudioContext||window.webkitAudioContext)();const o=audio.createOscillator(),g=audio.createGain();o.type='sine';o.frequency.value=f;g.gain.setValueAtTime(.0001,audio.currentTime);g.gain.exponentialRampToValueAtTime(.12,audio.currentTime+.01);g.gain.exponentialRampToValueAtTime(.0001,audio.currentTime+d);o.connect(g).connect(audio.destination);o.start();o.stop(audio.currentTime+d+.02)}catch(e){}}
let sound=0,zap=0,zapT=-1e9,bpm0=0,jit=0,jitT=0;
function shock(withSound){
  zap=90;zapT=performance.now();bpm0=bpm;
  if(withSound){sound=7;beep(180,.35)}
  R.classList.remove('vdk-zap');void R.offsetWidth;R.classList.add('vdk-zap');shake=1;
  for(const p of P){const dx=p.x-.5,dy=p.y-.55,d=Math.hypot(dx,dy)+.02;p.vx+=dx/d*.012*(.5+Math.random());p.vy+=dy/d*.012*(.5+Math.random())}
  if(!alive){alive=true;aliveT=performance.now();R.classList.add('vdk-alive');const st=R.querySelector('.vdk-st');st.textContent=st.dataset.live;R.querySelector('.vdk-hud-s').textContent='синусовый ритм'}
}
document.getElementById('vdk-shock').addEventListener('click',()=>shock(true));
const cdEl=document.getElementById('vdk-cd'),cdAr=document.getElementById('vdk-cd-ar'),CD=5,t0=performance.now()+900;let cdLast=-1;
(function cd(now){if(alive)return;const left=CD-(now-t0)/1000;if(left<=0){cdEl.textContent='⚡';shock(false);return}
 const n=Math.min(CD,Math.ceil(left));if(n!==cdLast){cdLast=n;cdEl.textContent=n;cdEl.classList.remove('tick');void cdEl.offsetWidth;cdEl.classList.add('tick')}
 cdAr.style.strokeDashoffset=276.5*(1-Math.min(1,Math.max(0,left/CD)));requestAnimationFrame(cd)})(performance.now());
if(RM)shock(false);
// фонарик
let mx=-999,my=-999,tx=.5,ty=.5;
hero.addEventListener('pointermove',e=>{const b=hero.getBoundingClientRect();mx=e.clientX-b.left;my=e.clientY-b.top;hero.style.setProperty('--mx',mx+'px');hero.style.setProperty('--my',my+'px')});
let last=performance.now(),acc=0,seen=true;
new IntersectionObserver(es=>es.forEach(e=>seen=e.isIntersecting)).observe(hero);
function frame(now){
  const dt=Math.min(50,now-last);last=now;
  if(seen){
  if(TOUCH||mx<0){const k=now/2400;const x=W*(.5+.38*Math.sin(k)),y=H*(.45+.28*Math.sin(k*1.7));hero.style.setProperty('--mx',x+'px');hero.style.setProperty('--my',y+'px')}
  cx.clearRect(0,0,W,H);
  // искры
  for(const p of P){p.t+=dt*.002;p.x+=p.vx*dt*.06+Math.sin(p.t)*.00015;p.y+=p.vy*dt*.06;p.vx*=.96;p.vy=p.vy*.96+(-(.0002+p.r*.00025))*.04;
    if(p.y<-.02){p.y=1.02;p.x=Math.random()}if(p.x<-.02)p.x=1.02;if(p.x>1.02)p.x=-.02;if(p.y>1.05)p.y=-.02;
    const al=p.a*(alive?1:.45)*(.6+.4*Math.sin(p.t*2));cx.fillStyle=alive?`rgba(242,196,110,${al})`:`rgba(180,190,200,${al*.6})`;cx.beginPath();cx.arc(p.x*W,p.y*H,p.r,0,6.283);cx.fill()}
  // монитор: бегущая линия
  const n=buf.length,step=2,base=H-(innerWidth<700?52:105),amp=innerWidth<700?50:80;
  if(alive&&now-jitT>900){jitT=now;jit=Math.max(-4,Math.min(4,jit+(Math.random()-.5)*3))}
  const tz=now-zapT,target=alive?Math.round(tz<350?bpm0+(150-bpm0)*tz/350:72+78*Math.exp(-(tz-350)/2600)+jit*Math.min(1,tz/6000)):0;if(bpm!==target){bpm=target;document.getElementById('vdk-bpm').textContent=bpm}
  const per=alive?Math.max(60,6000/Math.max(bpm,40)*0.9):1e9;
  const adv=Math.max(1,Math.round(dt*.18));
  const boost=1+1.4*Math.exp(-(now-zapT)/2600);
  for(let k=0;k<adv;k++){ph+=1;head=(head+1)%n;let v=(Math.random()-.5)*.02;if(zap>0){const z=90-zap;zap--;let d=z<3?z*1.3:3.4*Math.exp(-(z-3)/11)*Math.cos((z-3)*.55);if(d<0)d*=.4;v+=d}else if(alive){const p=(ph%per)/per;v+=beat(p)*boost;if(p<1/per&&sound>0){sound--;beep(880,.09)}}buf[head]=v}
  cx.lineJoin='round';cx.lineCap='round';
  const hot=now-zapT<700,col=hot?'255,235,240':alive?'255,61,87':'150,160,170';
  for(const pass of hot?[[22,.12],[9,.3],[3,1]]:[[10,.10],[4,.25],[2,1]]){cx.strokeStyle=`rgba(${col},${pass[1]})`;cx.lineWidth=pass[0];cx.beginPath();
    for(let i=0;i<n;i++){const j=(head+1+i)%n;const x=i*step;const y=base-buf[j]*amp;const gap=i>n-14;if(gap)break;i?cx.lineTo(x,y):cx.moveTo(x,y)}cx.stroke()}
  const hx=(n-14)*step,hy=base-buf[(head+n-13)%n]*amp;const g=cx.createRadialGradient(hx,hy,0,hx,hy,26);g.addColorStop(0,`rgba(${col},.9)`);g.addColorStop(1,`rgba(${col},0)`);cx.fillStyle=g;cx.beginPath();cx.arc(hx,hy,26,0,6.283);cx.fill();
  if(shake>0){shake=Math.max(0,shake-dt/500);hero.style.transform=`translate(${(Math.random()-.5)*14*shake}px,${(Math.random()-.5)*10*shake}px)`;if(!shake)hero.style.transform=''}
  }
  requestAnimationFrame(frame)}
size();addEventListener('resize',size);if(window.ResizeObserver)new ResizeObserver(()=>{if(hero.clientHeight!==H||hero.clientWidth!==W)size()}).observe(hero);requestAnimationFrame(frame);
// появление при прокрутке
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.15});
R.querySelectorAll('.vdk-rv-up,.vdk-card,.vdk-step').forEach((el,i)=>{el.style.setProperty('--d',(i%4)*90+'ms');io.observe(el)});
// карточки: на телефоне переворот по нажатию
R.querySelectorAll('.vdk-card').forEach(c=>c.addEventListener('click',()=>c.classList.toggle('flip')));
// свет за курсором
R.querySelectorAll('.vdk-glow,.vdk-card-in').forEach(c=>c.addEventListener('pointermove',e=>{const b=c.getBoundingClientRect();c.style.setProperty('--gx',(e.clientX-b.left)+'px');c.style.setProperty('--gy',(e.clientY-b.top)+'px');
  if(c.classList.contains('vdk-glow')&&!TOUCH){c.style.transform=`perspective(900px) rotateX(${((e.clientY-b.top)/b.height-.5)*-6}deg) rotateY(${((e.clientX-b.left)/b.width-.5)*8}deg)`}}));
R.querySelectorAll('.vdk-glow').forEach(c=>c.addEventListener('pointerleave',()=>c.style.transform=''));
// прокрутка: манифест по словам, ЭКГ шагов, 3D-снимки
const man=document.getElementById('vdk-man'),words=[...man.querySelectorAll('.vdk-man-q span')];
const proc=document.getElementById('vdk-proc'),pl=document.getElementById('vdk-pl'),steps=[...proc.querySelectorAll('.vdk-step')];
const PL=pl.getTotalLength();pl.style.strokeDasharray=PL;
function onScroll(){
  const pm=Math.min(1,Math.max(0,(innerHeight*.75-man.getBoundingClientRect().top)/(man.offsetHeight*.75)));
  const lit=Math.round(pm*words.length*1.15);words.forEach((w,i)=>w.classList.toggle('on',i<lit));
  const b=proc.getBoundingClientRect(),pp=Math.min(1,Math.max(0,(-b.top+innerHeight*.35)/(proc.offsetHeight-innerHeight*.4)));
  pl.style.strokeDashoffset=PL*(1-pp);steps.forEach((s,i)=>s.classList.toggle('on',pp>=i/4+.02));
}
addEventListener('scroll',onScroll,{passive:true});onScroll();
// счётчики
const cio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;cio.unobserve(e.target);const el=e.target,to=+el.dataset.n,t0=performance.now();
  const f=n=>{const k=Math.min(1,(n-t0)/1600),v=Math.round(to*(1-Math.pow(1-k,3)));el.textContent=v.toLocaleString('ru-RU');if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)}),{threshold:.6});
R.querySelectorAll('[data-n]').forEach(el=>cio.observe(el));
})();
"""


CSS = r"""
/* ── /veb-doktor/ (vd_page.py, 24.12 v2 «Полтергейст») ── */
@font-face{font-family:'Cormorant';font-style:italic;font-weight:300 700;font-display:swap;src:url(/nx/fonts/cormorant-italic-cyrillic.woff2) format('woff2');unicode-range:U+0400-045F}
body[data-vdk]{background:#07080b}
body[data-vdk] .nx-hdr{background:rgba(7,8,11,.72)!important;color:#f3efe6;border-bottom-color:rgba(255,255,255,.06)!important}
body[data-vdk] .nx-hdr a,body[data-vdk] .nx-hdr button,body[data-vdk] .nx-hdr svg{color:#f3efe6}
body[data-vdk] .nx-hdr small{color:rgba(243,239,230,.6)!important}
body[data-vdk] .nx-burger span{background:#f3efe6}
body[data-vdk] .nx-srch{color:#f3efe6}
.vdk{--vi:#f3efe6;--vm:#a3a8ae;--vl:rgba(255,255,255,.09);--vgold:#e2b65e;--vred:#ff3d57;--vbg:#07080b;--vp:#0e1116;--vserif:"Cormorant","Times New Roman",Georgia,serif;
 background:var(--vbg);color:var(--vi);font-family:"Onest",-apple-system,"Segoe UI",Roboto,Arial,sans-serif;overflow:clip}
.vdk *{box-sizing:border-box}
.vdk-w{position:relative;width:min(1240px,100% - 48px);margin-inline:auto}
.vdk-k{display:flex;align-items:center;gap:12px;margin:0 0 18px;font-size:13px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--vgold)}
.vdk-k:not(:has(.vdk-led))::before{content:"";width:34px;height:1.5px;background:var(--vgold)}
.vdk h2{margin:0 0 44px;font-size:clamp(34px,4.4vw,66px);line-height:1.02;letter-spacing:-.035em;font-weight:600;max-width:20ch}
.vdk h2 em,.vdk h1 em{font-family:var(--vserif)!important;font-style:italic;font-weight:500;letter-spacing:-.01em;color:var(--vgold)!important;-webkit-text-fill-color:currentColor}
.vdk h3{margin:0}
/* появление */
.vdk-rv-up{opacity:0;transform:translateY(34px);transition:opacity .9s cubic-bezier(.2,.7,.2,1) var(--d,0ms),transform .9s cubic-bezier(.2,.7,.2,1) var(--d,0ms)}
.vdk-rv-up.in{opacity:1;transform:none}
/* ── первый экран ── */
.vdk-hero{position:relative;min-height:max(680px,calc(100vh - 80px));display:flex;align-items:center;overflow:hidden;isolation:isolate;
 background:radial-gradient(60% 70% at 70% 40%,rgba(80,90,110,.18),transparent 70%),radial-gradient(40% 50% at 15% 90%,rgba(226,182,94,.06),transparent 70%),#07080b}
.vdk-alive .vdk-hero{background:radial-gradient(60% 70% at 70% 40%,rgba(255,61,87,.16),transparent 70%),radial-gradient(50% 60% at 15% 90%,rgba(226,182,94,.14),transparent 70%),#07080b;transition:background 1.5s}
.vdk-cv{position:absolute;inset:0;width:100%;height:100%;z-index:0}
.vdk-ghost{position:absolute;inset:0;z-index:1;pointer-events:none;-webkit-mask:radial-gradient(circle 210px at var(--mx,-500px) var(--my,-500px),#000 0,rgba(0,0,0,.55) 45%,transparent 100%);mask:radial-gradient(circle 210px at var(--mx,-500px) var(--my,-500px),#000 0,rgba(0,0,0,.55) 45%,transparent 100%);transition:opacity 1.2s}
.vdk-ghost span{position:absolute;left:var(--gx);top:var(--gy);font-family:var(--vserif);font-style:italic;font-size:calc(clamp(26px,3vw,46px) * var(--gs));color:#c9d1da;white-space:nowrap;text-shadow:0 0 18px rgba(200,215,230,.5);animation:vdkFl 4.5s steps(1) var(--gd) infinite}
@keyframes vdkFl{0%,100%{opacity:.9}7%{opacity:.15}9%{opacity:.9}52%{opacity:.7;transform:translate(2px,-1px)}54%{opacity:.1}56%{opacity:.8;transform:none}}
.vdk-alive .vdk-ghost{opacity:0}
.vdk-scan{position:absolute;inset:0;z-index:1;pointer-events:none;background:repeating-linear-gradient(0deg,rgba(255,255,255,.025) 0 1px,transparent 1px 3px);mix-blend-mode:overlay}
.vdk-flash{position:absolute;inset:0;z-index:5;pointer-events:none;background:radial-gradient(circle at 50% 60%,#fff,rgba(255,240,220,.9) 30%,rgba(255,61,87,.25) 70%);opacity:0}
.vdk-zap .vdk-flash{animation:vdkZap .9s ease-out}
@keyframes vdkZap{0%{opacity:0}6%{opacity:1}22%{opacity:.15}30%{opacity:.6}100%{opacity:0}}
.vdk-hero-in{z-index:3;padding:40px 0 170px}
.vdk-crumb{display:flex;gap:10px;font-size:14px;color:var(--vm)}.vdk-crumb a{color:var(--vm)!important;text-decoration:none}.vdk-crumb a:hover{color:var(--vi)!important}
.vdk-hero .vdk-k{margin-top:36px;letter-spacing:.14em}
.vdk-led{width:10px;height:10px;border-radius:50%;background:#7d848c;box-shadow:0 0 0 0 rgba(255,61,87,.6)}
.vdk-alive .vdk-led{background:var(--vred);animation:vdkPing 1s infinite}
@keyframes vdkPing{0%{box-shadow:0 0 0 0 rgba(255,61,87,.65)}80%,100%{box-shadow:0 0 0 12px rgba(255,61,87,0)}}
.vdk-h1{margin:0;font-size:clamp(54px,8.6vw,148px);line-height:.9;letter-spacing:-.05em;font-weight:600;color:#59606a;transition:color 1.4s .2s,text-shadow 1.4s .2s}
.vdk .vdk-h1 em{display:block;font-size:1.04em;color:#6c6250!important;transition:color 1.4s .35s,text-shadow 1.4s .35s}
.vdk-alive .vdk-h1{color:var(--vi);text-shadow:0 0 60px rgba(255,255,255,.12)}
.vdk.vdk-alive .vdk-h1 em{color:var(--vgold)!important;text-shadow:0 0 50px rgba(226,182,94,.35)}
.vdk-gl{position:relative;display:inline-block}
.vdk-gl::before,.vdk-gl::after{content:attr(data-t);position:absolute;inset:0;opacity:0;pointer-events:none}
.vdk-gl::before{color:#ff3d57;animation:vdkG1 3.2s steps(1) infinite}.vdk-gl::after{color:#4fd1ff;animation:vdkG2 3.2s steps(1) infinite}
@keyframes vdkG1{0%,86%,100%{opacity:0}87%{opacity:.8;transform:translate(-5px,2px);clip-path:inset(10% 0 60% 0)}90%{opacity:.8;transform:translate(4px,-2px);clip-path:inset(55% 0 20% 0)}93%{opacity:0}}
@keyframes vdkG2{0%,87%,100%{opacity:0}88%{opacity:.7;transform:translate(5px,-1px);clip-path:inset(40% 0 35% 0)}91%{opacity:.7;transform:translate(-3px,2px);clip-path:inset(5% 0 75% 0)}94%{opacity:0}}
.vdk-alive .vdk-gl::before,.vdk-alive .vdk-gl::after{animation-duration:9s}
.vdk-sub{margin:30px 0 0;max-width:33em;font-size:clamp(17px,1.45vw,21px);line-height:1.6;color:#c9ccd0}
.vdk-btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:38px}
.vdk-b{position:relative;display:inline-flex;align-items:center;gap:10px;min-height:60px;padding:0 28px;border-radius:16px;font:600 17px "Onest",sans-serif;text-decoration:none!important;cursor:pointer;border:0;transform:none!important;transition:box-shadow .3s,background .3s,filter .3s}
.vdk-b1:hover{filter:brightness(1.06)}
.vdk-b svg{width:21px;height:21px;flex:none}
.vdk-b1{background:linear-gradient(135deg,#f1cf86,#d9a443);color:#14110a!important;box-shadow:0 20px 50px -18px rgba(226,182,94,.7),inset 0 1px 0 rgba(255,255,255,.5)}
.vdk-b1:hover{box-shadow:0 26px 60px -16px rgba(226,182,94,.9),inset 0 1px 0 rgba(255,255,255,.5)}
.vdk-b2{background:rgba(255,255,255,.06);color:var(--vi)!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.14)}.vdk-b2:hover{background:rgba(255,255,255,.12)}
.vdk-shock{background:rgba(255,61,87,.12);color:#ff8a9a;box-shadow:inset 0 0 0 1px rgba(255,61,87,.45),0 0 40px -10px rgba(255,61,87,.6);animation:vdkSh 1.6s ease-in-out infinite}
.vdk-shock:hover{background:rgba(255,61,87,.22);color:#fff}
.vdk-alive .vdk-shock{animation:none;opacity:.75}
@keyframes vdkSh{50%{box-shadow:inset 0 0 0 1px rgba(255,61,87,.8),0 0 60px -6px rgba(255,61,87,.85)}}
.vdk-hud{position:absolute;right:0;top:96px;display:flex;flex-direction:column;align-items:flex-end;gap:22px;text-align:right;font-family:ui-monospace,Menlo,monospace}
.vdk-hud small{display:block;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--vm)}
.vdk-hud b{display:block;font-size:44px;line-height:1;font-weight:500;color:#8a9098;font-variant-numeric:tabular-nums}
.vdk-hud-s{font-size:20px!important;margin-top:8px;letter-spacing:.04em}
.vdk-alive .vdk-hud b{color:var(--vred);text-shadow:0 0 24px rgba(255,61,87,.6)}
.vdk-hud-hint{max-width:230px;font-family:"Onest",sans-serif;font-size:14px;line-height:1.4;color:var(--vm);text-align:right;transition:opacity 1s}
.vdk-alive .vdk-hud-hint{opacity:0}
.vdk-down{position:absolute;left:50%;bottom:22px;z-index:4;width:28px;height:44px;margin-left:-14px;border-radius:14px;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.3)}
.vdk-down i{position:absolute;left:50%;top:9px;width:4px;height:8px;margin-left:-2px;border-radius:2px;background:var(--vgold);animation:vdkDn 1.8s infinite}
@keyframes vdkDn{0%{opacity:0;transform:translateY(0)}30%{opacity:1}100%{opacity:0;transform:translateY(16px)}}
/* отсчёт до разряда */
.vdk-cd{position:relative;width:132px;height:132px;display:grid;place-items:center;align-content:center;transition:opacity .6s,transform .6s}
.vdk-cd svg{position:absolute;inset:0;width:100%;height:100%;transform:rotate(-90deg)}
.vdk-cd-bg{fill:rgba(255,61,87,.05);stroke:rgba(255,255,255,.1);stroke-width:4}
.vdk-cd-ar{fill:none;stroke:var(--vred);stroke-width:4;stroke-linecap:round;stroke-dasharray:276.5;filter:drop-shadow(0 0 6px rgba(255,61,87,.9))}
.vdk-cd b{position:relative;font-size:58px!important;line-height:1;color:#fff!important;text-shadow:0 0 30px rgba(255,61,87,.8)}
.vdk-cd b.tick{animation:vdkTick .9s cubic-bezier(.2,.7,.2,1)}
.vdk-cd small{position:relative;margin-top:4px;font-size:11.5px!important;letter-spacing:.12em}
@keyframes vdkTick{0%{transform:scale(1.6);opacity:0}25%{opacity:1}100%{transform:scale(1)}}
.vdk-alive .vdk-cd{opacity:0;transform:scale(.6);pointer-events:none;position:absolute}
/* ── секции ── */
.vdk-sec{position:relative;padding:140px 0}
.vdk-sec::before{content:"";position:absolute;left:0;right:0;top:0;height:1px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.1),transparent)}
/* карточки-симптомы с переворотом */
.vdk-cards{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:18px;perspective:1400px}
.vdk-card{height:300px;opacity:0;translate:0 40px;transition:opacity .9s var(--d),translate .9s cubic-bezier(.2,.7,.2,1) var(--d);outline:none;cursor:pointer}
.vdk-card.in{opacity:1;translate:none}
.vdk-card-in{position:relative;height:100%;transform-style:preserve-3d;transition:transform .55s cubic-bezier(.4,.1,.2,1)}
.vdk-card:hover .vdk-card-in,.vdk-card:focus-visible .vdk-card-in,.vdk-card.flip .vdk-card-in{transform:rotateY(180deg)}
.vdk-card-f,.vdk-card-b{position:absolute;inset:0;display:flex;flex-direction:column;padding:30px;border-radius:24px;backface-visibility:hidden;-webkit-backface-visibility:hidden;overflow:hidden;transition:opacity 0s linear .22s}
.vdk-card-b{opacity:0}.vdk-card:hover .vdk-card-f,.vdk-card:focus-visible .vdk-card-f,.vdk-card.flip .vdk-card-f{opacity:0}.vdk-card:hover .vdk-card-b,.vdk-card:focus-visible .vdk-card-b,.vdk-card.flip .vdk-card-b{opacity:1}
.vdk-card-f{background:linear-gradient(160deg,#12151b,#0b0d11);box-shadow:inset 0 0 0 1px var(--vl)}
.vdk-card-f::after{content:"";position:absolute;inset:0;background:radial-gradient(240px circle at var(--gx,-200px) var(--gy,-200px),rgba(255,61,87,.14),transparent 70%)}
.vdk-card-f i,.vdk-card-b i{font-style:normal;font-family:ui-monospace,Menlo,monospace;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:#ff7486}
.vdk-card-f b{margin-top:auto;font-size:28px;line-height:1.1;letter-spacing:-.02em}
.vdk-card-f span{margin-top:10px;font-size:16.5px;line-height:1.5;color:var(--vm)}
.vdk-card-f em{margin-top:18px;font-style:normal;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:rgba(243,239,230,.45)}
.vdk-card-b{transform:rotateY(180deg);background:linear-gradient(150deg,#f1cf86,#d39b3a 60%,#b77d22);color:#16110a}
.vdk-card-b i{color:rgba(22,17,10,.65)}
.vdk-card-b p{margin:auto 0 0;font-size:21px;line-height:1.4;font-weight:600;letter-spacing:-.01em}
/* манифест */
.vdk-man{position:relative;height:220vh;background:radial-gradient(50% 50% at 50% 50%,rgba(226,182,94,.08),transparent 70%)}
.vdk-man-st{position:sticky;top:0;height:100vh;display:flex;align-items:center}
.vdk-man-q{margin:0;font-family:var(--vserif);font-style:italic;font-weight:500;font-size:clamp(38px,5.6vw,92px);line-height:1.04;letter-spacing:-.015em}
.vdk-man-q span{color:rgba(243,239,230,.12);transition:color .5s,text-shadow .5s}
.vdk-man-q span.on{color:var(--vi)}
.vdk-man-q span.on:nth-child(-n+5){color:var(--vgold);text-shadow:0 0 40px rgba(226,182,94,.35)}
.vdk-sign{margin:40px 0 0;font-family:var(--vserif);font-style:italic;font-size:28px;color:var(--vgold)}
/* шаги */
.vdk-proc{position:relative;height:260vh}
.vdk-proc-st{position:sticky;top:0;min-height:100vh;display:flex;align-items:center;padding:90px 0 40px}
.vdk-proc-ln{display:block;width:100%;height:110px;margin:-10px 0 10px;overflow:visible}
.vdk-pl-bg{fill:none;stroke:rgba(255,255,255,.08);stroke-width:2}
.vdk-pl{fill:none;stroke:var(--vred);stroke-width:3.5;stroke-linejoin:round;filter:drop-shadow(0 0 8px rgba(255,61,87,.8))}
.vdk-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.vdk-step{padding:28px 26px;border-radius:22px;background:rgba(255,255,255,.03);box-shadow:inset 0 0 0 1px var(--vl);opacity:.32;transform:translateY(16px);transition:opacity .6s,transform .6s,background .6s,box-shadow .6s}
.vdk-step.on{opacity:1;transform:none;background:linear-gradient(160deg,rgba(255,61,87,.1),rgba(255,255,255,.03));box-shadow:inset 0 0 0 1px rgba(255,61,87,.35),0 30px 60px -40px rgba(255,61,87,.6)}
.vdk-step i{display:block;font-family:var(--vserif);font-style:italic;font-size:60px;line-height:.9;color:var(--vgold)}
.vdk-step h3{margin-top:20px;font-size:22px;letter-spacing:-.015em}
.vdk-step p{margin:12px 0 0;font-size:16px;line-height:1.6;color:#c2c6cb}
/* что лечу */
.vdk-areas{list-style:none;margin:0 0 60px;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.vdk-glow{position:relative;padding:32px 26px;border-radius:24px;background:linear-gradient(160deg,#12151b,#0b0d11);box-shadow:inset 0 0 0 1px var(--vl);transition:transform .35s cubic-bezier(.2,.7,.2,1),opacity .9s var(--d),box-shadow .3s;overflow:hidden}
.vdk-glow.in{transition:transform .35s cubic-bezier(.2,.7,.2,1),opacity .9s var(--d),box-shadow .3s}
.vdk-glow::before{content:"";position:absolute;inset:0;background:radial-gradient(300px circle at var(--gx,-300px) var(--gy,-300px),rgba(226,182,94,.16),transparent 70%);pointer-events:none}
.vdk-glow:hover{box-shadow:inset 0 0 0 1px rgba(226,182,94,.4),0 40px 70px -40px rgba(226,182,94,.45)}
.vdk-glow svg{width:42px;height:42px;color:var(--vgold)}
.vdk-glow h3{margin-top:22px;font-size:22px}
.vdk-glow p{margin:12px 0 0;font-size:16px;line-height:1.6;color:#c2c6cb}
.vdk-txt{max-width:840px}
.vdk-txt p{margin:0 0 18px;font-size:19px;line-height:1.7;color:#c9ccd0}
.vdk-more{margin:36px 0 0}.vdk-more a{display:inline-flex;align-items:center;gap:10px;font-size:18px;font-weight:600;color:var(--vgold)!important;text-decoration:none}.vdk-more svg{width:20px;height:20px;transition:transform .25s}.vdk-more a:hover svg{transform:translateX(5px)}
.vdk-fmt{display:grid;grid-template-columns:.9fr 1.1fr;gap:70px;align-items:start}
.vdk-fmt h2{margin-bottom:0}
.vdk-faq-l details{border-bottom:1px solid var(--vl)}
.vdk-faq-l summary{position:relative;list-style:none;padding:24px 48px 24px 0;font-size:20px;font-weight:600;letter-spacing:-.01em;cursor:pointer}
.vdk-faq-l summary::-webkit-details-marker{display:none}
.vdk-faq-l summary::after{content:"+";position:absolute;right:6px;top:50%;translate:0 -50%;font-size:30px;font-weight:300;color:var(--vgold);transition:rotate .3s}
.vdk-faq-l details[open] summary::after{rotate:45deg}
.vdk-faq-l p{margin:0 0 24px;font-size:17px;line-height:1.7;color:#c2c6cb;max-width:44em}
/* подвал и меню в стиле лендинга */
body[data-vdk] .nx-ftr{--nx-bg:#07080b;--nx-ink:#f3efe6;--nx-ink-2:#b4b9bf;--nx-mute:#8f959c;--nx-line:rgba(255,255,255,.08);--nx-g:#e2b65e;--nx-g-2:#e2b65e;background:radial-gradient(60% 120% at 50% 0,rgba(255,61,87,.08),transparent 60%),#07080b;color:#f3efe6;border-top-color:rgba(255,61,87,.25)}
body[data-vdk] .nx-ftr::before{content:"";position:absolute;left:0;right:0;top:0;height:1px;background:linear-gradient(90deg,transparent,#ff3d57,transparent);box-shadow:0 0 18px 1px rgba(255,61,87,.6)}
body[data-vdk] .nx-ftr-mnt{display:none}
body[data-vdk] .nx-ftr .nx-fcol a,body[data-vdk] .nx-ftr-low,body[data-vdk] .nx-ftr-low a{color:#b4b9bf}
body[data-vdk] .nx-ftr .nx-fcol a:hover,body[data-vdk] .nx-ftr-ic a:hover{color:#e2b65e}
body[data-vdk] .nx-ftr summary::after{border-color:#f3efe6}
body[data-vdk] .nx-hdr a.vdnav{color:#fff;background:rgba(255,61,87,.22);box-shadow:inset 0 0 0 1px rgba(255,61,87,.6)}
/* финал */
.vdk-end{position:relative;padding:150px 0 160px;text-align:center;overflow:hidden;background:radial-gradient(50% 60% at 50% 30%,rgba(255,61,87,.16),transparent 70%)}
.vdk-heart{position:relative;width:120px;height:110px;margin:0 auto 40px}
.vdk-heart svg{position:relative;z-index:2;width:100%;height:100%;fill:var(--vred);filter:drop-shadow(0 0 30px rgba(255,61,87,.8));animation:vdkHb 1s cubic-bezier(.3,.7,.3,1) infinite}
.vdk-heart i{position:absolute;inset:-10px;border-radius:50%;box-shadow:0 0 0 2px rgba(255,61,87,.5);animation:vdkRing 2s ease-out infinite}.vdk-heart i+i{animation-delay:1s}
@keyframes vdkHb{0%,100%{transform:scale(1)}12%{transform:scale(1.14)}24%{transform:scale(.98)}36%{transform:scale(1.08)}}
@keyframes vdkRing{0%{transform:scale(.6);opacity:1}100%{transform:scale(2.4);opacity:0}}
.vdk-end h2{margin:0 auto 20px;max-width:none;font-size:clamp(40px,6vw,96px)}
.vdk-end p{margin:0;font-size:19px;color:#c9ccd0}
.vdk-end .vdk-btns{justify-content:center}
.vdk-note{margin:22px 0 0!important;font-size:15px!important;color:var(--vm)!important}
@media (prefers-reduced-motion:reduce){.vdk-rv-up,.vdk-card{opacity:1;transform:none;transition:none}.vdk-ghost span,.vdk-gl::before,.vdk-gl::after,.vdk-heart svg,.vdk-heart i,.vdk-shock,.vdk-card-f b{animation:none}
 .vdk-man{height:auto}.vdk-man-st{position:static;height:auto;padding:120px 0}.vdk-man-q span{color:var(--vi)}.vdk-proc{height:auto}.vdk-proc-st{position:static}.vdk-step{opacity:1;transform:none}}
@media (max-width:1100px){.vdk-hero-in{padding-bottom:200px}.vdk-hud{position:static;flex-direction:row;align-items:flex-end;text-align:left;margin-top:30px}.vdk-hud-hint{text-align:left}.vdk-cards{grid-template-columns:1fr 1fr}.vdk-areas,.vdk-steps{grid-template-columns:1fr 1fr}.vdk-fmt{grid-template-columns:1fr;gap:30px}
 .vdk-proc{height:auto}.vdk-proc-st{position:static;min-height:0;padding:120px 0}.vdk-step{opacity:0;transform:translateY(30px)}.vdk-step.in{opacity:1;transform:none}.vdk-step.in.on{background:linear-gradient(160deg,rgba(255,61,87,.1),rgba(255,255,255,.03))}}
@media (max-width:700px){.vdk-w{width:calc(100% - 36px)}.vdk-sec{padding:90px 0}
 .vdk-hero{min-height:calc(100svh - 66px)}.vdk-hero-in{padding:24px 0 140px}.vdk-hero .vdk-k{margin-top:26px;font-size:11.5px;letter-spacing:.1em}
 .vdk-h1{font-size:min(calc((100vw - 36px) * .155),74px)}
 .vdk-btns{gap:10px}.vdk-b{min-height:54px;padding:0 20px;font-size:16px;width:100%;justify-content:center;white-space:nowrap}
 .vdk-ghost{opacity:.4;-webkit-mask:radial-gradient(circle 120px at var(--mx,-500px) var(--my,-500px),#000 0,rgba(0,0,0,.5) 45%,transparent 100%);mask:radial-gradient(circle 120px at var(--mx,-500px) var(--my,-500px),#000 0,rgba(0,0,0,.5) 45%,transparent 100%)}.vdk-ghost span{font-size:calc(19px * var(--gs))}
 .vdk-hud{position:static;flex-direction:row;align-items:flex-end;text-align:left;margin-top:28px;gap:26px}.vdk-hud b{font-size:32px}.vdk-cd{width:96px;height:96px}.vdk-cd b{font-size:40px!important}.vdk-cd small{font-size:9.5px!important;letter-spacing:.08em}.vdk-hud-s{font-size:15px!important}.vdk-hud-hint{display:none}.vdk-down{display:none}
 .vdk-cards,.vdk-areas,.vdk-steps{grid-template-columns:1fr}.vdk-faq-l summary{font-size:17.5px;padding:20px 40px 20px 0}.vdk-faq-l p{font-size:16px}.vdk-card{height:250px}.vdk-card-f,.vdk-card-b{padding:24px}.vdk-card-f b{font-size:24px}.vdk-card-b p{font-size:19px}
 .vdk-man{height:180vh}.vdk-man-q{font-size:min(11vw,50px)}.vdk-txt p{font-size:17px}.vdk-end{padding:110px 0}}
"""

CSS += vd_voice.CSS
