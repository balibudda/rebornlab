# -*- coding: utf-8 -*-
"""Лендинг /zashchita-ot-ddos/ «Защита сайта от DDoS и ботов» (25.12.2026, Ник: «как веб-доктор, только то, что мы можем дать;
цены от 3 000 ₽ и сетка тарифов; плюс чистим сайт, код и настраиваем хостинг — всю систему»).
Цены на этой странице — по слову Ника (исключение из «цены не на сайт»). Префикс классов ddg-.
Собирается в skin.py из about/index.html (как /veb-doktor/). Тёмная шапка/подвал — body[data-ddg]."""
import json
import re

import vd_page

URL = 'https://rebornlab.ru/zashchita-ot-ddos/'
TITLE = 'Защита сайта от DDoS-атак и ботов от 3 000 ₽ | REBORN LAB'
DESC = ('Защита сайта от DDoS-атак, ботов и перебора паролей без переезда: сервер-щит перед вашим хостингом, проверка «вы человек?», '
        'кэш, скрытый IP, чистка сайта и настройка хостинга. От 3 000 ₽, подключаем в день обращения.')
OG = 'https://rebornlab.ru/assets/og.jpg'
TG = 'https://t.me/Reborn_Lab'
WA = 'https://wa.me/79680306779'

ic = vd_page.ic
TGI, WAI = vd_page.TGI, vd_page.WAI

SYMPTOMS = [
    ('Сайт падает по вечерам', 'Днём всё работает, а в часы пик страницы не открываются или отдают ошибку 502, 503, 508.'),
    ('Хостинг пишет о нагрузке', 'Письма «превышение нагрузки на CPU», угрозы ограничить сайт, предложение перейти на тариф дороже.'),
    ('В Метрике толпа роботов', 'Визиты по 0 секунд, отказы под 90 %, странные переходы. Поведенческие портятся, позиции падают.'),
    ('Подбирают пароль к админке', 'Тысячи попыток входа в wp-admin, bitrix/admin, xmlrpc.php. Рано или поздно пароль подберут.'),
    ('Парсят цены и тексты', 'Боты выкачивают каталог по ночам, а конкуренты держат цены на рубль ниже ваших.'),
    ('Сайт уже ломали', 'Чужие файлы, спам-страницы, переадресации на казино. Почистили, а через месяц всё вернулось.'),
]

STEPS = [
    ('Смотрим сайт и журнал', 'Кто приходит, откуда, какие адреса долбят, где сайт тормозит. По журналу сервера видно, что это: боты, перебор паролей или настоящая атака.'),
    ('Ставим щит', 'Отдельный сервер перед вашим хостингом. Сайт остаётся, где лежит: тот же хостинг, та же админка, почта домена не меняется.'),
    ('Переключаем домен', 'Меняем одну запись в DNS. Люди и поисковики идут через щит, мусор отсекается на входе и до хостинга не доходит.'),
    ('Смотрим и отчитываемся', 'Неделю наблюдаем, подкручиваем правила и присылаем отчёт: сколько отсеяли и как упала нагрузка. Откат в любой момент за пару минут.'),
]

LAYERS = [
    (ic('<path d="M12 3 4 6v6c0 4.5 3.4 8.2 8 9 4.6-.8 8-4.5 8-9V6z"/>'), 'Щит перед сайтом',
     'Отдельный сервер принимает весь трафик. Лимиты запросов, бан ботов, проверка «вы человек?» для подозрительных, фильтр по странам. Настоящий IP хостинга скрыт.'),
    (ic('<path d="M4 7h16M4 12h16M4 17h10"/><path d="m17 15 2 2 3-3"/>'), 'Чистка сайта и кода',
     'Ищем вирусы и чужие файлы, удаляем лишние плагины, закрываем служебные файлы и старые копии. Убираем тяжёлые запросы, на которых сайт падает первым.'),
    (ic('<rect x="3" y="4" width="18" height="6" rx="1.5"/><rect x="3" y="14" width="18" height="6" rx="1.5"/><path d="M7 7h.01M7 17h.01"/>'), 'Настройка хостинга',
     'Свежий PHP, кэш страниц и базы, задания по расписанию, журналы. Сайт быстрее отвечает и держит больше посетителей на том же тарифе.'),
    (ic('<path d="M3 12h4l2-6 4 12 2-6h6"/>'), 'Дежурство и оповещения',
     'Сайт под присмотром круглые сутки. Упал, начали атаковать, появились чужие файлы: сообщение приходит в Telegram, мы уже разбираемся.'),
    (ic('<path d="M7 17a5 5 0 1 1 1-9.9A6 6 0 0 1 19.5 9 4 4 0 0 1 18 17z"/>'), 'Кэш и скорость',
     'Картинки, стили и скрипты отдаёт щит. Хостингу меньше работы, страницы открываются быстрее, и это видят и люди, и поисковики.'),
    (ic('<path d="M4 4h16v12H4z"/><path d="M8 20h8M12 16v4"/><path d="M9 9h.01M15 9h.01"/>'), 'План на большую атаку',
     'Запасной щит и короткая запись в DNS: переключаемся за минуты. Если атака на десятки гигабит, подключаем крупную сеть фильтрации и настраиваем её под вас.'),
]

PLANS = [
    ('Старт', 'от 3 000 ₽', 'разово', 'Защита на вашем хостинге', False, [
        'Правила против ботов и мусорных запросов', 'Закрываем админку, xmlrpc и служебные файлы', 'Бан перебора паролей',
        'Проверяем, что Яндекс и Google проходят', 'Короткий отчёт: что нашли и закрыли']),
    ('Щит', 'от 7 000 ₽', 'разово', 'Отдельный сервер перед сайтом', False, [
        'Всё из «Старта»', 'Сервер-щит, настоящий IP хостинга скрыт', 'Проверка «вы человек?», лимиты, фильтр по странам',
        'Кэш статики и SSL-сертификат', 'Неделя наблюдения и отчёт']),
    ('Щит + система', 'от 15 000 ₽', 'разово', 'Настраиваем всё целиком', True, [
        'Всё из «Щита»', 'Чистка сайта: вирусы, чужие файлы, лишние плагины', 'Защита от взлома через формы и адреса (WAF)',
        'Настройка хостинга: PHP, кэш, база, расписание', 'Запасной щит на случай большой атаки']),
    ('Дежурство', 'от 3 000 ₽', 'в месяц', 'Присмотр круглые сутки', False, [
        'Проверка сайта и щита каждые 5 минут', 'Оповещения в Telegram при атаке и падении', 'Правим правила, когда меняется атака',
        'Обновления и отчёт раз в месяц', 'Подключаем крупную сеть фильтрации, если нужно']),
]

FAQ = [
    ('Что такое DDoS-атака и как понять, что она идёт?', 'Это когда на сайт одновременно идёт столько запросов, что сервер перестаёт отвечать людям. '
     'Чаще всего это не «хакеры», а боты: парсеры, сканеры уязвимостей, накрутка. Признаки: сайт тормозит или падает в одно и то же время, хостинг пишет о нагрузке, в журнале тысячи запросов с одних и тех же адресов. Мы смотрим журнал и говорим точно.'),
    ('Нужно ли переносить сайт?', 'Нет. Сайт остаётся на вашем хостинге: те же файлы, база, админка и почта. Меняется одна запись в DNS: домен начинает указывать на щит, а щит пересылает людей на ваш хостинг.'),
    ('Чем вы отличаетесь от крупных сервисов защиты за 20 000 ₽ в месяц?', 'Крупные сервисы продают огромную сеть фильтрации на терабиты. Она нужна, когда сайт целенаправленно заливают десятками гигабит, а такое бывает редко. '
     'Большинство сайтов страдает от ботов, перебора паролей и тяжёлых страниц. С этим справляется правильно настроенный сервер за 200–300 ₽ в месяц плюс наша работа. А если атака действительно большая, мы подключаем крупную сеть и настраиваем её.'),
    ('Не пострадает ли SEO?', 'Нет. Яндекс, Google и другие поисковые роботы проходят без проверок, адреса страниц не меняются. Обычно позиции даже растут: сайт быстрее отвечает и меньше падает.'),
    ('Чей будет сервер-щит?', 'Ваш. Вы покупаете его на свой аккаунт у хостинга, это около 200–300 ₽ в месяц, мы подскажем, какой выбрать. Мы его настраиваем и, если хотите, следим за ним.'),
    ('С какими сайтами работаете?', 'WordPress, 1С-Битрикс, OpenCart, MODX, самописные сайты. Хостинги: Beget, REG.RU, Timeweb, свой сервер (VPS) и другие. Если сайт на конструкторе, скажем после проверки, что можно сделать.'),
    ('Сколько времени занимает подключение?', 'Начинаем в день обращения. Защита на вашем хостинге обычно готова за несколько часов, щит с переключением домена за день. Остальное зависит от того, как быстро обновится DNS.'),
    ('А если атакуют сам щит?', 'Для этого запасной щит и короткое время записи в DNS: переключаем домен за минуты, а настоящий хостинг всё это время цел, его адреса атакующий не знает.'),
]

ART = [
    ('Как устроена защита сайта от DDoS-атак', [
        'Любая защита работает по одному принципу: <b>между посетителем и сайтом ставится фильтр</b>. Он смотрит на каждый запрос и решает, пропустить его или отбросить. Разница между сервисами в том, где стоит этот фильтр, сколько трафика он выдерживает и насколько тонко настроен.',
        'Крупные сервисы защиты ставят фильтр в своей сети. Вы меняете адрес домена на их адрес, и весь трафик идёт через их узлы. Это работает, но стоит от 8 000 ₽ в месяц на младшем тарифе и до 200 000 ₽ на старшем, а настраивать правила под ваш сайт всё равно придётся самим.',
        'Мы делаем то же самое на <b>отдельном сервере, который принадлежит вам</b>. Сервер за 200–300 ₽ в месяц спокойно отсекает тысячи мусорных запросов в секунду: отказать боту для веб-сервера почти ничего не стоит. Дорого обходится другое: когда мусор доходит до сайта и запускает PHP и базу данных. Именно это и кладёт сайт, и именно это щит останавливает на входе.',
    ]),
    ('Почему одной защиты мало', [
        'Часто сайт падает не из-за огромной атаки, а потому что <b>одна тяжёлая страница</b> выдерживает десять запросов в секунду, а не сто. Поиск по каталогу без индекса, фильтр, который перебирает всю базу, плагин, который на каждый заход пишет в журнал. Ботам достаточно найти такую страницу.',
        'Поэтому мы не выдаём IP со словами «живите с этим». Мы смотрим сайт целиком: чистим код и лишние плагины, включаем кэш, обновляем PHP, настраиваем базу и задания по расписанию. Защита на входе плюс крепкий сайт внутри: <b>такую связку обычной атакой не положить</b>.',
        'Отдельно закрываем то, через что сайты взламывают: вход в админку, xmlrpc.php, старые копии сайта в открытых папках, служебные файлы установки. На одном из клиентских хостингов наша ловушка за сутки поймала 39 заходов ботов с пяти адресов, и ни одна их команда не выполнилась.',
    ]),
    ('Защита от ботов, парсинга и перебора паролей', [
        'Ботов на сайте больше, чем кажется. Часть полезных: Яндекс, Google, другие поисковые роботы. Их мы пропускаем всегда и без проверок. Остальные выкачивают каталог, подбирают пароли, ищут уязвимости и накручивают визиты, от чего портятся поведенческие факторы в Метрике.',
        'Щит отличает их по поведению: сколько запросов в секунду, какие адреса, есть ли у «браузера» настоящие признаки браузера. Подозрительному посетителю показывается короткая проверка, человек её даже не замечает, а бот застревает. <b>Перебор паролей обрубается после нескольких попыток</b>, а сканеры уязвимостей получают отказ ещё до того, как сайт их увидит.',
    ]),
]


def page(about_html):
    sy = ''.join(f'<li class="ddg-sy vdk-rv-up"><i>{i + 1:02d}</i><b>{a}</b><span>{b}</span></li>' for i, (a, b) in enumerate(SYMPTOMS))
    st = ''.join(f'<li class="vdk-rv-up"><i>{i + 1:02d}</i><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(STEPS))
    ly = ''.join(f'<li class="ddg-ly vdk-rv-up">{i}<h3>{a}</h3><p>{b}</p></li>' for i, a, b in LAYERS)
    pl = ''.join(f'<li class="ddg-pl{" ddg-pl-hot" if hot else ""} vdk-rv-up">{"<em>Чаще всего берут</em>" if hot else ""}<h3>{n}</h3><p class="ddg-pl-s">{sub}</p>'
                 f'<p class="ddg-pl-p"><b>{p}</b><small>{per}</small></p><ul>' + ''.join(f'<li>{x}</li>' for x in feats) + '</ul>'
                 f'<a class="ddg-pl-b" href="{TG}" data-goal="ddos_plan">Обсудить</a></li>' for n, p, per, sub, hot, feats in PLANS)
    faq = ''.join(f'<details class="vdk-rv-up"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
    art = ''.join(f'<h2 class="vdk-rv-up">{h}</h2>' + ''.join(f'<p class="vdk-rv-up">{p}</p>' for p in ps) for h, ps in ART)
    btns = (f'<a class="vdk-b vdk-b1" href="{TG}" data-goal="ddos_telegram">{TGI}<span>Защитить сайт</span></a>'
            f'<a class="vdk-b vdk-b2" href="{WA}" data-goal="whatsapp">{WAI}<span>WhatsApp</span></a>')
    body = f'''<div class="vdk ddg" id="ddg">
<section class="ddg-hero" id="ddg-hero">
  <div class="ddg-grid-bg" aria-hidden="true"></div>
  <div class="vdk-w ddg-hero-in">
    <div class="ddg-ht">
      <nav class="vdk-crumb" aria-label="Хлебные крошки"><a href="/">Главная</a><span>/</span><span>Защита от DDoS</span></nav>
      <p class="vdk-k"><i class="ddg-led"></i><span id="ddg-st">Щит включён · сайт работает</span></p>
      <h1 class="vdk-h1 ddg-h1">Защита сайта от DDoS <em>и ботов. Без переезда.</em></h1>
      <p class="vdk-sub">Ставим щит перед вашим хостингом, чистим сайт и настраиваем сервер. Мусор отсекается на входе, люди и поисковики проходят. <b>От 3 000 ₽</b>, а не от 20 000 ₽ в месяц.</p>
      <div class="vdk-btns">{btns}</div>
    </div>
    <div class="ddg-mon" aria-hidden="true">
      <div class="ddg-mon-top"><span><i></i>трафик на сайт · в реальном времени</span><button type="button" class="ddg-atk" id="ddg-atk" tabindex="-1">⚡ Запустить атаку</button></div>
      <canvas class="ddg-cv" id="ddg-cv"></canvas>
      <div class="ddg-lbl"><span>Интернет</span><span>Щит</span><span>Ваш хостинг</span></div>
      <div class="ddg-stats"><div><small>отсеяно</small><b id="ddg-bad">0</b></div><div><small>людей прошло</small><b id="ddg-ok">0</b></div><div><small>ответ сайта</small><b id="ddg-ms">0,09 с</b></div></div>
    </div>
  </div>
</section>

<section class="vdk-sec"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Узнаёте?</p>
  <h2 class="vdk-rv-up">Сайт под атакой <em>выглядит так.</em></h2>
  <ul class="ddg-sys">{sy}</ul>
</div></section>

<section class="vdk-sec ddg-how"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Как это устроено</p>
  <h2 class="vdk-rv-up">Сайт остаётся, где лежит. <em>Мусор до него не доходит.</em></h2>
  <div class="ddg-flow vdk-rv-up" aria-hidden="true"><div class="ddg-fn"><b>🌐</b>Посетители и боты</div><i></i><div class="ddg-fn ddg-fn-s"><b>🛡</b>Щит REBORN LAB</div><i class="ddg-ok"></i><div class="ddg-fn"><b>🖥</b>Ваш хостинг</div></div>
  <ol class="ddg-steps">{st}</ol>
</div></section>

<section class="vdk-sec"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Не просто IP</p>
  <h2 class="vdk-rv-up">Мы не выдаём адрес со словами «живите с этим». <em>Настраиваем всю систему.</em></h2>
  <ul class="ddg-lys">{ly}</ul>
</div></section>

<section class="vdk-sec ddg-pls-s" id="tarify"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Тарифы</p>
  <h2 class="vdk-rv-up">Защита от 3 000 ₽. <em>Без абонентки за терабиты.</em></h2>
  <ul class="ddg-pls">{pl}</ul>
  <p class="ddg-pls-n vdk-rv-up">Сервер-щит вы оплачиваете хостингу сами, около 200–300 ₽ в месяц, и он остаётся вашим. Точную сумму работы называем после того, как посмотрим сайт и журнал. Атака идёт прямо сейчас? Пишите в Telegram, начинаем в день обращения.</p>
</div></section>

<section class="vdk-sec ddg-art"><div class="vdk-w ddg-art-g"><div class="vdk-txt">{art}</div>
  <aside class="ddg-aside vdk-rv-up"><p class="vdk-k">В цифрах</p>
    <div class="ddg-n"><b>от 8 000 ₽</b><span>в месяц у крупных сервисов защиты, до 200 000 ₽ на старших тарифах</span></div>
    <div class="ddg-n ddg-n-us"><b>от 3 000 ₽</b><span>у нас, разово. Плюс сервер-щит 200–300 ₽ в месяц, и он ваш</span></div>
    <div class="ddg-n"><b>39</b><span>заходов ботов за сутки поймала наша ловушка на одном хостинге. Ни одна команда не выполнилась</span></div>
    <div class="ddg-n"><b>1 день</b><span>от обращения до работающего щита</span></div>
    <a class="ddg-pl-b" href="{TG}" data-goal="ddos_aside">Защитить сайт</a></aside>
</div></section>

<section class="vdk-sec vdk-faq"><div class="vdk-w vdk-fmt">
  <div class="vdk-rv-up"><p class="vdk-k">Вопросы</p><h2>Что спрашивают <em>про защиту.</em></h2></div>
  <div class="vdk-faq-l">{faq}</div>
</div></section>

<section class="vdk-end ddg-end"><div class="vdk-w vdk-end-in">
  <div class="ddg-end-sh" aria-hidden="true">🛡</div>
  <h2>Пришлите адрес сайта. <em>Посмотрим журнал.</em></h2>
  <p>Скажем, кто на самом деле нагружает сайт и что поможет. Если хватит пары правил на хостинге, так и скажем.</p>
  <div class="vdk-btns">{btns}</div>
  <p class="vdk-note">Также: <a href="/services/site-security/">лечение и защита сайта от взлома</a> · <a href="/services/spam-protection/">защита от спама</a> · <a href="/services/site-optimization/">ускорение сайта</a></p>
</div></section>
</div>
<script>{JS}</script>'''
    s = about_html
    a, b = s.index('<main>') + 6, s.index('</main>')
    s = s[:a] + '\n' + body + '\n' + s[b:]
    s = s.replace('<body', '<body data-ddg="1"', 1)
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', s, count=1, flags=re.S)
    s = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]*', lambda m: m.group(1) + DESC, s)
    s = re.sub(r'(<meta (?:property|name)="(?:og:title|twitter:title|og:image:alt)" content=")[^"]*', lambda m: m.group(1) + TITLE, s)
    s = s.replace('https://rebornlab.ru/about/"', URL + '"')
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://rebornlab.ru/"},
        {"@type": "ListItem", "position": 2, "name": "Защита от DDoS", "item": URL}]},
        {"@context": "https://schema.org", "@type": "Service", "name": "Защита сайта от DDoS-атак и ботов",
         "serviceType": "Защита сайта от DDoS-атак, ботов и перебора паролей", "areaServed": "RU", "url": URL,
         "provider": {"@type": "Organization", "name": "REBORN LAB", "url": "https://rebornlab.ru/"},
         "offers": {"@type": "AggregateOffer", "priceCurrency": "RUB", "lowPrice": "3000", "highPrice": "15000", "offerCount": len(PLANS)}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
    s = s.replace('</head>', '<meta name="theme-color" content="#06090c">\n<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n</head>', 1)
    return s


JS = r"""
(()=>{
const R=document.getElementById('ddg');if(!R)return;
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
R.querySelectorAll('.vdk-rv-up').forEach((el,i)=>{el.style.setProperty('--d',(i%4)*80+'ms');io.observe(el)});
const cv=document.getElementById('ddg-cv'),cx=cv.getContext('2d'),RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let W=0,H=0,DPR=1;function size(){DPR=Math.min(devicePixelRatio||1,2);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*DPR;cv.height=H*DPR;cx.setTransform(DPR,0,0,DPR,0,0)}
size();addEventListener('resize',size);if(window.ResizeObserver)new ResizeObserver(size).observe(cv);
const P=[],S=[];let bad=0,ok=0,atk=0,last=performance.now(),acc=0,on=true,hit=0;
const elB=document.getElementById('ddg-bad'),elO=document.getElementById('ddg-ok'),elMs=document.getElementById('ddg-ms'),btn=document.getElementById('ddg-atk'),st=document.getElementById('ddg-st');
const fmt=n=>n.toLocaleString('ru-RU');
function spawn(badOne){P.push({x:-6,y:14+Math.random()*(H-28),vx:(badOne?1.6:1.1)+Math.random()*(badOne?1.4:.6),bad:badOne,r:badOne?1.8+Math.random()*1.4:2.4,ph:Math.random()*6})}
function attack(){atk=performance.now()+6500;R.classList.add('ddg-uatk');st.textContent='Идёт атака · щит держит';btn.disabled=true;setTimeout(()=>{R.classList.remove('ddg-uatk');st.textContent='Щит включён · сайт работает';btn.disabled=false},6800)}
btn.addEventListener('click',attack);
setTimeout(()=>{if(!atk)attack()},3500);
new IntersectionObserver(es=>{on=es[0].isIntersecting;if(on){last=performance.now();requestAnimationFrame(fr)}}).observe(cv);
function fr(now){if(!on)return;const dt=Math.min(50,now-last);last=now;const under=now<atk;
 acc+=dt*(under?.32:.035);while(acc>1){acc--;spawn(Math.random()<(under?.93:.55))}
 const sx=W*.56,hx=W*.88;cx.clearRect(0,0,W,H);
 // щит
 const glow=Math.min(1,.35+hit*.08);hit*=.9;
 const g=cx.createLinearGradient(sx-30,0,sx+10,0);g.addColorStop(0,'rgba(53,224,194,0)');g.addColorStop(1,'rgba(53,224,194,'+(.18+glow*.25)+')');cx.fillStyle=g;cx.fillRect(sx-30,0,40,H);
 cx.strokeStyle='rgba(53,224,194,'+(.55+glow*.45)+')';cx.lineWidth=2.5;cx.shadowColor='#35e0c2';cx.shadowBlur=14+glow*20;cx.beginPath();cx.moveTo(sx,6);cx.quadraticCurveTo(sx+16,H/2,sx,H-6);cx.stroke();cx.shadowBlur=0;
 // хостинг
 for(let k=0;k<3;k++){const y=H/2-36+k*26;cx.fillStyle='rgba(255,255,255,.06)';cx.strokeStyle='rgba(255,255,255,.18)';cx.lineWidth=1;cx.beginPath();cx.roundRect?cx.roundRect(hx-26,y,52,20,5):cx.rect(hx-26,y,52,20);cx.fill();cx.stroke();cx.fillStyle='#35e0c2';cx.beginPath();cx.arc(hx-16,y+10,2.6,0,6.3);cx.fill()}
 for(let i=P.length-1;i>=0;i--){const p=P[i];p.x+=p.vx*dt*.09;p.ph+=.08;
  if(p.bad&&p.x>=sx-4){bad++;hit++;for(let k=0;k<4;k++)S.push({x:sx-4,y:p.y,vx:-(.5+Math.random()*2),vy:(Math.random()-.5)*2.4,l:1});P.splice(i,1);continue}
  let y=p.y;if(!p.bad&&p.x>sx){const t=Math.min(1,(p.x-sx)/(hx-sx-26));y=p.y+(H/2-p.y)*t*t}
  if(!p.bad&&p.x>=hx-26){ok++;P.splice(i,1);continue}
  cx.fillStyle=p.bad?'rgba(255,72,96,.9)':'rgba(230,255,248,.95)';cx.shadowColor=p.bad?'#ff4860':'#35e0c2';cx.shadowBlur=p.bad?6:10;
  cx.beginPath();cx.arc(p.x,y+(p.bad?Math.sin(p.ph)*2:0),p.r,0,6.3);cx.fill();cx.shadowBlur=0}
 for(let i=S.length-1;i>=0;i--){const s=S[i];s.x+=s.vx;s.y+=s.vy;s.l-=.04;if(s.l<=0){S.splice(i,1);continue}cx.fillStyle='rgba(255,150,120,'+s.l+')';cx.fillRect(s.x,s.y,2,2)}
 elB.textContent=fmt(bad);elO.textContent=fmt(ok);elMs.textContent=(under?'0,10 с':'0,09 с');
 if(P.length>600)P.splice(0,P.length-600);
 if(!RM)requestAnimationFrame(fr)}
requestAnimationFrame(fr);
})();
"""

CSS = r"""
/* ── Защита от DDoS (ddg-) ── */
.ddg{--ddg:#35e0c2;--vgold:#35e0c2;--vbg:#06090c}
.ddg h2 em,.ddg h1 em{color:var(--ddg)!important}
.ddg-hero{position:relative;min-height:calc(100svh - 70px);display:flex;align-items:center;overflow:hidden;background:radial-gradient(70% 70% at 70% 40%,rgba(53,224,194,.10),transparent 70%),#06090c}
.ddg-grid-bg{position:absolute;inset:0;background-image:linear-gradient(rgba(53,224,194,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(53,224,194,.06) 1px,transparent 1px);background-size:44px 44px;-webkit-mask:radial-gradient(80% 80% at 60% 40%,#000,transparent);mask:radial-gradient(80% 80% at 60% 40%,#000,transparent)}
.ddg-hero-in{position:relative;z-index:2;display:grid;grid-template-columns:1.05fr 1fr;gap:56px;align-items:center;padding:40px 0 70px}
.ddg-led{display:inline-block;width:9px;height:9px;border-radius:50%;background:var(--ddg);box-shadow:0 0 12px var(--ddg);margin-right:10px;animation:ddgLed 1.6s ease-in-out infinite}
.ddg-uatk .ddg-led{background:#ff4860;box-shadow:0 0 14px #ff4860}
@keyframes ddgLed{50%{opacity:.35}}
.ddg-h1{color:#f3efe6!important;font-size:clamp(46px,6.2vw,104px)!important}
.ddg-h1 em{display:block;font-size:.78em}
.ddg .vdk-sub b{color:#fff;font-weight:600;background:linear-gradient(transparent 60%,rgba(53,224,194,.35) 60%)}
.ddg .vdk-b1{background:linear-gradient(135deg,#7ff5df,#35e0c2 55%,#16b79c)!important;color:#04130f!important;box-shadow:0 10px 36px rgba(53,224,194,.35)!important}
.ddg-mon{position:relative;border-radius:24px;background:linear-gradient(180deg,rgba(255,255,255,.05),rgba(255,255,255,.02));box-shadow:inset 0 0 0 1px rgba(255,255,255,.09),0 30px 80px rgba(0,0,0,.5);padding:16px 18px 18px;transition:box-shadow .4s}
.ddg-uatk .ddg-mon{box-shadow:inset 0 0 0 1px rgba(255,72,96,.45),0 30px 90px rgba(255,72,96,.18)}
.ddg-mon-top{display:flex;justify-content:space-between;align-items:center;gap:10px;font-family:ui-monospace,Menlo,monospace;font-size:13px;color:#9aa3ab;margin-bottom:10px}
.ddg-mon-top span i{display:inline-block;width:7px;height:7px;border-radius:50%;background:#ff4860;margin-right:8px;animation:ddgLed 1s infinite}
.ddg-atk{border:0;border-radius:999px;padding:8px 14px;font:600 13px/1 "Onest",sans-serif;color:#fff;background:rgba(255,72,96,.18);box-shadow:inset 0 0 0 1px rgba(255,72,96,.55);cursor:pointer;transition:background .2s}
.ddg-atk:hover{background:rgba(255,72,96,.32)}.ddg-atk:disabled{opacity:.45;cursor:default}
.ddg-cv{display:block;width:100%;height:300px;border-radius:14px;background:rgba(0,0,0,.35)}
.ddg-lbl{display:flex;justify-content:space-between;margin:8px 4px 0;font-family:ui-monospace,Menlo,monospace;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#7d868e}
.ddg-lbl span:nth-child(2){margin-left:18%;color:var(--ddg)}
.ddg-stats{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:14px}
.ddg-stats div{padding:12px 14px;border-radius:14px;background:rgba(255,255,255,.04)}
.ddg-stats small{display:block;font-family:ui-monospace,Menlo,monospace;font-size:13px;color:#8a939b;text-transform:uppercase;letter-spacing:.06em}
.ddg-stats b{display:block;margin-top:4px;font-size:26px;font-weight:700;color:#f3efe6;font-variant-numeric:tabular-nums}
.ddg-stats div:first-child b{color:#ff7a8c}.ddg-stats div:nth-child(2) b{color:var(--ddg)}
.ddg-sys{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.ddg-sy{padding:26px 24px;border-radius:20px;background:rgba(255,255,255,.035);box-shadow:inset 0 0 0 1px rgba(255,255,255,.07);transition:box-shadow .3s,background .3s}
.ddg-sy:hover{background:rgba(255,72,96,.06);box-shadow:inset 0 0 0 1px rgba(255,72,96,.4)}
.ddg-sy i{display:block;font-style:normal;font-family:ui-monospace,Menlo,monospace;font-size:13px;color:#ff7a8c;letter-spacing:.12em;margin-bottom:12px}
.ddg-sy b{display:block;font-size:21px;line-height:1.25;margin-bottom:8px;color:#f3efe6}
.ddg-sy span{font-size:16.5px;line-height:1.55;color:#aeb4ba}
.ddg-flow{display:flex;align-items:center;justify-content:center;gap:0;margin:10px 0 50px}
.ddg-fn{display:flex;flex-direction:column;align-items:center;gap:8px;padding:20px 22px;border-radius:18px;background:rgba(255,255,255,.04);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08);font-size:16px;color:#cfd3d7;text-align:center;min-width:170px}
.ddg-fn b{font-size:32px}
.ddg-fn-s{background:rgba(53,224,194,.08);box-shadow:inset 0 0 0 1px rgba(53,224,194,.5),0 0 40px rgba(53,224,194,.18);color:#fff}
.ddg-flow>i{flex:1;max-width:160px;height:2px;margin:0 6px;background:repeating-linear-gradient(90deg,#ff4860 0 8px,transparent 8px 14px);background-size:28px 2px;animation:ddgRun .8s linear infinite}
.ddg-flow>i.ddg-ok{background:repeating-linear-gradient(90deg,#35e0c2 0 8px,transparent 8px 14px);background-size:28px 2px}
@keyframes ddgRun{to{background-position:28px 0}}
.ddg-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.ddg-steps li{padding:24px 22px;border-radius:20px;background:rgba(255,255,255,.035);box-shadow:inset 0 0 0 1px rgba(255,255,255,.07)}
.ddg-steps i{display:block;font-family:var(--vserif);font-style:italic;font-size:48px;line-height:1;color:var(--ddg);margin-bottom:10px}
.ddg-steps h3{margin:0 0 8px;font-size:20px;color:#f3efe6}.ddg-steps p{margin:0;font-size:16.5px;line-height:1.55;color:#aeb4ba}
.ddg-lys{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.ddg-ly{padding:28px 24px;border-radius:20px;background:radial-gradient(120% 120% at 0 0,rgba(53,224,194,.08),transparent 60%),rgba(255,255,255,.03);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08)}
.ddg-ly svg{width:34px;height:34px;color:var(--ddg);margin-bottom:14px}
.ddg-ly h3{margin:0 0 8px;font-size:21px;color:#f3efe6}.ddg-ly p{margin:0;font-size:16.5px;line-height:1.55;color:#aeb4ba}
.ddg-pls{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:16px;align-items:stretch}
.ddg-pl{position:relative;display:flex;flex-direction:column;padding:28px 22px 24px;border-radius:22px;background:rgba(255,255,255,.035);box-shadow:inset 0 0 0 1px rgba(255,255,255,.09)}
.ddg-pl-hot{background:linear-gradient(180deg,rgba(53,224,194,.12),rgba(53,224,194,.03));box-shadow:inset 0 0 0 1.5px rgba(53,224,194,.65),0 20px 60px rgba(53,224,194,.15)}
.ddg-pl>em{position:absolute;top:-12px;left:22px;padding:5px 12px;border-radius:999px;font-style:normal;font-size:13px;font-weight:600;color:#04130f;background:var(--ddg)}
.ddg-pl h3{margin:0;font-size:24px;color:#f3efe6}
.ddg-pl-s{margin:6px 0 16px;font-size:15px;color:#9aa3ab}
.ddg-pl-p{margin:0 0 18px;display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}
.ddg-pl-p b{font-size:32px;font-weight:700;color:#fff;letter-spacing:-.02em}.ddg-pl-p small{font-size:15px;color:#9aa3ab}
.ddg-pl ul{list-style:none;margin:0 0 22px;padding:0;display:flex;flex-direction:column;gap:9px;flex:1}
.ddg-pl ul li{position:relative;padding-left:24px;font-size:15.5px;line-height:1.45;color:#c6cbd0}
.ddg-pl ul li::before{content:"";position:absolute;left:2px;top:7px;width:11px;height:6px;border-left:2px solid var(--ddg);border-bottom:2px solid var(--ddg);transform:rotate(-45deg)}
.ddg-pl-b{display:block;text-align:center;padding:14px;border-radius:14px;font-weight:600;text-decoration:none;color:#f3efe6;box-shadow:inset 0 0 0 1px rgba(255,255,255,.2);transition:background .2s}
.ddg-pl-b:hover{background:rgba(255,255,255,.08)}
.ddg-pl-hot .ddg-pl-b{background:var(--ddg);color:#04130f;box-shadow:none}
.ddg-pls-n{margin:26px 0 0;max-width:820px;font-size:16.5px;line-height:1.6;color:#aeb4ba}
.ddg-art-g{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:70px;align-items:start}
.ddg-aside{position:sticky;top:100px;padding:26px 24px;border-radius:22px;background:radial-gradient(120% 100% at 100% 0,rgba(53,224,194,.1),transparent 60%),rgba(255,255,255,.03);box-shadow:inset 0 0 0 1px rgba(255,255,255,.09)}
.ddg-n{padding:16px 0;border-bottom:1px solid rgba(255,255,255,.08)}.ddg-n:last-of-type{border:0;margin-bottom:8px}
.ddg-n b{display:block;font-size:30px;font-weight:700;color:#f3efe6;letter-spacing:-.02em}.ddg-n-us b{color:var(--ddg)}
.ddg-n span{display:block;margin-top:4px;font-size:15px;line-height:1.5;color:#9aa3ab}
.ddg-art h2{margin:56px 0 22px!important;font-size:clamp(28px,3vw,42px)!important}.ddg-art h2:first-child{margin-top:0!important}
.ddg-art p b{color:#fff;font-weight:600;background:linear-gradient(transparent 60%,rgba(53,224,194,.3) 60%)}
.ddg-end-sh{font-size:76px;line-height:1;margin-bottom:18px;filter:drop-shadow(0 0 30px rgba(53,224,194,.6));animation:ddgSh 3s ease-in-out infinite}
@keyframes ddgSh{50%{transform:scale(1.08);filter:drop-shadow(0 0 50px rgba(53,224,194,.9))}}
.ddg .vdk-note a{color:var(--ddg)}
@media (max-width:1100px){.ddg-art-g{grid-template-columns:1fr;gap:40px}.ddg-aside{position:static}.ddg-hero-in{grid-template-columns:1fr;gap:34px}.ddg-sys,.ddg-lys{grid-template-columns:1fr 1fr}.ddg-steps,.ddg-pls{grid-template-columns:1fr 1fr}}
@media (max-width:700px){.ddg-hero{min-height:0}.ddg-hero-in{padding:20px 0 50px}.ddg-cv{height:220px}.ddg-sys,.ddg-lys,.ddg-steps,.ddg-pls{grid-template-columns:1fr}
 .ddg-flow{flex-direction:column}.ddg-flow>i{width:2px;height:34px;max-width:none;flex:none;margin:6px 0;background:repeating-linear-gradient(180deg,#ff4860 0 8px,transparent 8px 14px)}.ddg-flow>i.ddg-ok{background:repeating-linear-gradient(180deg,#35e0c2 0 8px,transparent 8px 14px)}
 .ddg-stats b{font-size:21px}.ddg-mon{padding:12px}.ddg-pls{gap:26px}}
@media (prefers-reduced-motion:reduce){.ddg-led,.ddg-flow>i,.ddg-end-sh,.ddg-mon-top span i{animation:none}}
"""
# тёмная шапка и подвал — как у «Веб-доктора», свой цвет
_dark = re.findall(r'body\[data-vdk\][^{]*\{[^}]*\}', vd_page.CSS)
CSS += 'body[data-ddg] .nx-hdr a.ddnav,body[data-vdk] .nx-hdr a.ddnav{color:#fff;background:rgba(53,224,194,.2);box-shadow:inset 0 0 0 1px rgba(53,224,194,.6)}\n'
CSS += '\n'.join(r.replace('body[data-vdk]', 'body[data-ddg]').replace('#e2b65e', '#35e0c2').replace('#ff3d57', '#35e0c2').replace('255,61,87', '53,224,194')
                 for r in _dark if 'vdnav' not in r) + '\n'
