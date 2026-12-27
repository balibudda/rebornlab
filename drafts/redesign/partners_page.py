# -*- coding: utf-8 -*-
"""Лендинг /partners/ «Технический партнёр для веб-студий» (26.12.2026, Ник: «сделай её крутой, но легко читаемой,
прямо показать наш уровень, ноу-хау, вау»). Под рассылку веб-студиям: внешний техотдел без найма, можно от имени студии.
Цифры — только из src/cases.mjs. Цены «от» — по образцу услуг (кроме «от 3 000» суммы мои, ждут Ника). Префикс ptn-.
Собирается в skin.py из about/index.html (как /zashchita-ot-ddos/). Тёмная шапка/подвал — body[data-ptn]."""
import json
import re

import vd_page

URL = 'https://rebornlab.ru/partners/'
TITLE = 'Технический партнёр для веб-студий: аутсорс разработки и поддержки сайтов | REBORN LAB'
H1A, H1B = 'Технический отдел вашей студии.', 'Без найма в штат.'
DESC = ('Внешний технический отдел для веб-студий и digital-агентств: 1С-Битрикс, WordPress, серверы, переезды, PHP, '
        'восстановление и защита сайтов. Можно от имени вашей студии. Разовые задачи от 3 000 ₽ и постоянное сопровождение.')
TG = 'https://t.me/Reborn_Lab'
WA = 'https://wa.me/79680306779'
A, AR = '#9aa8ff', '154,168,255'

ic = vd_page.ic
TGI, WAI = vd_page.TGI, vd_page.WAI

# доска на первом экране: задача от студии → результат (всё из кейсов)
TASKS = [
    ('Битрикс', 'Магазин на 33 325 товаров переезжает. Нельзя потерять Яндекс', '98 % адресов из Яндекса открываются как раньше', 'ОММАТЕХ'),
    ('Сервер', 'Портал на 70 000+ материалов тонет от ботов, хостинг грозит блокировкой', 'Нагрузка 650 → 53 при лимите 150', 'Либмонстр'),
    ('WordPress', 'Магазин весит 86 ГБ и тормозит', '86 → 18 ГБ, раздел 12 → 2,7 с', 'Funlight'),
    ('PHP', 'Старый сайт на PHP 5.6, страница грузится 8–55 секунд', 'PHP 8.3, страница за 0,05 с', 'HelvetArt'),
    ('Срочно', 'Сайт клиента пропал, рабочей копии нет', '2 часа от «не вернуть» до рабочего сайта', 'Кристон'),
    ('Скорость', 'Галерея на 23 ГБ, страницы открываются по 1,2 с', '5,3 ГБ и 0,09 с на страницу', 'Веллум'),
    ('Архив', 'Магазин исчез вместе с хостингом', '638 товаров вернули из 703 снимков архива', 'Свой мир цветов'),
    ('Скорость', 'Каталог тканей отвечает 0,5–0,9 с', '0,04 с на ответ', 'ТканиМикс'),
]

PAINS = [
    ('Завал перед сдачей', 'Три проекта горят одновременно, разработчик один, клиент звонит каждый день.'),
    ('Сложный Битрикс', 'Десятки тысяч товаров, обмен с 1С, тормоза. Штатный специалист не вытягивает или боится трогать.'),
    ('Старые сайты клиентов', 'PHP 5.6, заброшенные плагины, никто не помнит, как это собрано. Трогать страшно, бросить нельзя.'),
    ('Серверы и хостинг', 'VPS, nginx, почта, сертификаты, нагрузка. В студии нет человека, который в этом живёт.'),
    ('Аварии в выходные', 'Сайт упал ночью или в праздники, команда отдыхает, а клиент уже пишет в чат.'),
    ('Клиент на грани ухода', 'Задача висит месяц, отношения портятся. Жалко терять клиента, а закрыть некому.'),
]

AREAS = [
    (ic('<path d="M4 6h16M4 12h16M4 18h10"/>'), '1С-Битрикс', 'Крупные каталоги, переезды на чистую установку, ускорение, обмен с 1С.', '/services/bitrix/'),
    (ic('<circle cx="12" cy="12" r="9"/><path d="M3.5 9h17M3.5 15h17M12 3c2.5 3 2.5 15 0 18M12 3c-2.5 3-2.5 15 0 18"/>'), 'WordPress и WooCommerce', 'Тяжёлые магазины, чистка плагинов, своя тема вместо конструктора.', '/services/wordpress/'),
    (ic('<rect x="3" y="4" width="18" height="6" rx="1.5"/><rect x="3" y="14" width="18" height="6" rx="1.5"/><path d="M7 7h.01M7 17h.01"/>'), 'Серверы и VPS', 'Linux, nginx, PHP, базы, почта, сертификаты, журналы, мониторинг.', '/services/site-optimization/'),
    (ic('<path d="M5 12h14M13 6l6 6-6 6"/>'), 'Переезды без потери SEO', 'Между хостингами и движками: адреса, 301, карта сайта, позиции.', '/services/site-migration/'),
    (ic('<path d="M12 3v4M12 17v4M3 12h4M17 12h4"/><circle cx="12" cy="12" r="4"/>'), 'Обновление PHP и CMS', 'Со старых версий на свежие, правим то, что ломается по дороге.', '/services/php-update/'),
    (ic('<path d="M3 12a9 9 0 1 0 3-6.7"/><path d="M3 4v5h5"/>'), 'Восстановление сайтов', 'Из веб-архива, кэша и обломков, когда копии нет.', '/services/site-restore/'),
    (ic('<path d="M12 3 4 6v6c0 4.5 3.4 8.2 8 9 4.6-.8 8-4.5 8-9V6z"/>'), 'Защита и лечение', 'Вирусы, взломы, боты, перебор паролей, сервер-щит от DDoS.', '/zashchita-ot-ddos/'),
    (ic('<path d="M13 3 4 14h7l-1 7 9-11h-7z"/>'), 'Ускорение', 'Кэш, база, картинки, тяжёлые запросы. Считаем секунды до и после.', '/services/site-optimization/'),
    (ic('<path d="M4 17l6-6 4 4 6-8"/><path d="M14 7h6v6"/>'), 'Автоматизация и ИИ', 'Заявки, боты, интеграции, ИИ-помощники на сайте.', '/services/automation/'),
]

CASES = [
    ('libmonster', 'libmonster-v2', 'Либмонстр', 'Портал, сервер и защита от ботов', [('70 862', 'материала перенесено'), ('650 → 53', 'нагрузка при лимите 150')]),
    ('ommatech', 'ommatech', 'ОММАТЕХ', '1С-Битрикс, переезд каталога', [('33 325', 'товаров в каталоге'), ('98 %', 'адресов из Яндекса как раньше')]),
    ('funlight', 'funlight', 'Funlight', 'WordPress-магазин, чистка и скорость', [('86 → 18 ГБ', 'объём на хостинге'), ('12 → 2,7 с', 'раздел без кэша')]),
    ('helvetart-influencegallery', 'helvetart-new', 'HelvetArt', 'Старый сайт, PHP и спам', [('5.6 → 8.3', 'версия PHP'), ('0,05 с', 'вместо 8–55 с')]),
]

STEPS = [
    ('Присылаете задачу', 'В Telegram: что сломано или что нужно, доступы, срок. Можно голосом.'),
    ('Оценка до работы', 'Смотрим и называем срок и сумму. Цена фиксируется до начала, ваша наценка остаётся вашей.'),
    ('Делаем и показываем', 'Работаем на копии или в согласованное окно. Пишем, что меняем, и не трогаем лишнего.'),
    ('Сдаём с отчётом', 'Что было, что сделали, цифры до и после. Отчёт можно отдать клиенту от имени вашей студии.'),
]

PLANS = [
    ('Разовая задача', 'от 3 000 ₽', 'за задачу', 'Починить, обновить, перенести', False, [
        'Ошибка, обновление, мелкая доработка', 'Оценка до начала работы', 'Отчёт: что сделали и почему', 'Можно от имени студии']),
    ('Срочный выезд', 'от 5 000 ₽', 'за задачу', 'Упало сейчас, вечером, в выходные', False, [
        'Берём в работу в день обращения', 'Сначала поднимаем сайт, потом ищем причину', 'Пишем клиенту текст для вас', 'Разбор, чтобы не повторилось']),
    ('Техотдел студии', 'от 15 000 ₽', 'в месяц', 'Постоянный партнёр', True, [
        'Задачи по всем вашим проектам', 'Дежурство и оповещения о падениях', 'Свой человек, который знает ваши сайты', 'Приоритет перед разовыми заказами', 'Отчёт за месяц']),
    ('Сложный проект', 'от 30 000 ₽', 'за проект', 'Битрикс, переезд, восстановление', False, [
        'Крупные каталоги и порталы', 'Переезд без потери позиций', 'Восстановление из архива', 'План работ и сроки письменно']),
]

FAQ = [
    ('Вы будете общаться с нашим клиентом напрямую?', 'Только если вы этого хотите. По умолчанию мы работаем с вами, а клиент видит вашу студию: отчёты, письма и тексты для клиента готовим от вашего имени. Клиентов студий себе не забираем.'),
    ('Как вы оцениваете задачу?', 'По доступам и описанию. Смотрим сайт, хостинг и журналы, называем срок и сумму до начала работы. Если задача окажется больше, сначала скажем и согласуем, и только потом продолжим.'),
    ('Можно ли начать с одной небольшой задачи?', 'Да, так и предлагаем. Пришлите то, что давно висит. По одной задаче проще понять, как нам работать вместе, без долгих обязательств.'),
    ('С какими движками и хостингами работаете?', '1С-Битрикс, WordPress и WooCommerce, OpenCart, MODX, Tilda, самописные сайты. Хостинги: Beget, REG.RU, Timeweb, свои серверы (VPS) на Linux.'),
    ('Как устроена безопасность доступов?', 'Доступы храним отдельно от проектов и никому не передаём. После работы можно сменить пароли, подскажем, какие. Перед правками делаем копию сайта.'),
    ('Сколько задач вы можете взять?', 'Зависит от их размера. Об очереди и сроках говорим честно до начала. Партнёры на постоянном сопровождении получают приоритет.'),
    ('Как платить?', 'По договорённости: за задачу или раз в месяц за сопровождение. Сумма согласуется заранее и письменно.'),
]

ART = [
    ('Аутсорс технической части для веб-студий', [
        'У веб-студии сильная сторона обычно в продажах, дизайне и ведении клиента. Техническая часть приходит волнами: месяц тишины, потом три переезда, обновление PHP и сайт, упавший в пятницу вечером. <b>Держать под такие волны сильного специалиста в штате дорого</b>, а без него задачи висят и портят отношения с клиентами.',
        'Мы закрываем именно эту часть: сложные и неудобные технические задачи по сайтам ваших клиентов. Подключаемся, когда нужно, сдаём результат с отчётом и уходим, пока не понадобимся снова. Или остаёмся постоянным техотделом, если задач много.',
    ]),
    ('Работа от имени вашей студии', [
        'Клиент остаётся вашим. Мы можем вообще не появляться в переписке с ним: задачи приходят от вас, отчёты уходят вам, а тексты для клиента пишем от имени студии. <b>Для клиента это просто ваша студия, которая быстро решила проблему.</b>',
        'Цену для студии фиксируем до начала работы. Сколько вы возьмёте с клиента, решаете вы. Многие студии так зарабатывают на задачах, за которые раньше не брались.',
    ]),
    ('Почему с нами спокойно', [
        'Мы много лет разбираем сайты, которые другие боялись трогать: каталоги на десятки тысяч товаров, порталы на семьдесят тысяч материалов, магазины, пропавшие вместе с хостингом. Каждый кейс на сайте с цифрами до и после, их можно открыть и проверить.',
        'Перед каждой правкой делаем копию. Работаем на копии или в согласованное время. <b>Не трогаем лишнего и не меняем то, о чём не договорились.</b> Если задачу проще и дешевле решить иначе, скажем об этом сразу.',
    ]),
]


def page(about_html):
    tasks = json.dumps([{'t': t, 'q': q, 'r': r, 'c': c} for t, q, r, c in TASKS], ensure_ascii=False)
    pains = ''.join(f'<li class="ptn-pa vdk-rv-up"><i>{i + 1:02d}</i><b>{a}</b><span>{b}</span></li>' for i, (a, b) in enumerate(PAINS))
    areas = ''.join(f'<li class="vdk-rv-up"><a class="ptn-ar" href="{u}">{i}<h3>{a}</h3><p>{b}</p><span>Подробнее →</span></a></li>' for i, a, b, u in AREAS)
    cases = ''.join(f'<a class="ptn-cs vdk-rv-up" href="/cases/{s}/"><div class="ptn-cs-i"><img src="/assets/cases/{im}.jpg" alt="{n}" loading="lazy"></div>'
                    f'<div class="ptn-cs-t"><small>{sub}</small><h3>{n}</h3><div class="ptn-cs-m">' + ''.join(f'<p><b>{v}</b><span>{l}</span></p>' for v, l in m)
                    + '</div><span class="ptn-cs-go">Смотреть кейс →</span></div></a>' for s, im, n, sub, m in CASES)
    steps = ''.join(f'<li class="vdk-rv-up"><i>{i + 1:02d}</i><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(STEPS))
    plans = ''.join(f'<li class="ptn-pl{" ptn-pl-hot" if hot else ""} vdk-rv-up">{"<em>Для постоянной работы</em>" if hot else ""}<h3>{n}</h3><p class="ptn-pl-s">{sub}</p>'
                    f'<p class="ptn-pl-p"><b>{p}</b><small>{per}</small></p><ul>' + ''.join(f'<li>{x}</li>' for x in feats) + '</ul>'
                    f'<a class="ptn-pl-b" href="{TG}" data-goal="partners_plan">Обсудить</a></li>' for n, p, per, sub, hot, feats in PLANS)
    faq = ''.join(f'<details class="vdk-rv-up"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
    art = ''.join(f'<h2 class="vdk-rv-up">{h}</h2>' + ''.join(f'<p class="vdk-rv-up">{p}</p>' for p in ps) for h, ps in ART)
    btns = (f'<a class="vdk-b vdk-b1" href="{TG}" data-goal="partners_telegram">{TGI}<span>Обсудить партнёрство</span></a>'
            f'<a class="vdk-b vdk-b2" href="{WA}" data-goal="whatsapp">{WAI}<span>WhatsApp</span></a>')
    body = f'''<div class="vdk ptn" id="ptn">
<section class="ptn-hero">
  <div class="ptn-bg" aria-hidden="true"></div>
  <div class="vdk-w ptn-hero-in">
    <div class="ptn-ht">
      <nav class="vdk-crumb" aria-label="Хлебные крошки"><a href="/">Главная</a><span>/</span><span>Партнёрам</span></nav>
      <p class="vdk-k"><i class="ptn-led"></i>Для веб-студий и digital-агентств</p>
      <h1 class="vdk-h1 ptn-h1">{H1A} <em>{H1B}</em></h1>
      <p class="vdk-sub">Берём сложную техническую часть проектов ваших клиентов: Битрикс, WordPress, серверы, переезды, восстановление, защиту. <b>Можно от имени вашей студии.</b> Подключаемся, когда нужно, и сдаём с отчётом.</p>
      <div class="vdk-btns">{btns}</div>
    </div>
    <div class="ptn-board" aria-hidden="true">
      <div class="ptn-board-top"><span><i></i>доска задач студии</span><b><em id="ptn-n">0</em> сдано</b></div>
      <div class="ptn-cols">
        <div class="ptn-col"><h4>Пришло от студии</h4><div class="ptn-l" id="ptn-c0"></div></div>
        <div class="ptn-col ptn-col-w"><h4>REBORN LAB в работе</h4><div class="ptn-l" id="ptn-c1"></div></div>
        <div class="ptn-col ptn-col-d"><h4>Сдано клиенту</h4><div class="ptn-l" id="ptn-c2"></div></div>
      </div>
      <p class="ptn-board-n">Задачи и цифры из наших кейсов</p>
    </div>
  </div>
</section>

<section class="vdk-sec"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Знакомо?</p>
  <h2 class="vdk-rv-up">Клиенты есть. <em>Техническая часть не успевает.</em></h2>
  <ul class="ptn-pas">{pains}</ul>
</div></section>

<section class="vdk-sec ptn-wl-s"><div class="vdk-w ptn-wl-g">
  <div class="vdk-rv-up">
    <p class="vdk-k">Ноу-хау: работаем невидимо</p>
    <h2>Клиент видит <em>вашу студию.</em></h2>
    <p class="ptn-p">Отчёт, письмо, текст в чат клиента: всё готовим от вашего имени. Переключите и посмотрите, как это выглядит.</p>
    <div class="ptn-sw" role="group" aria-label="От чьего имени отчёт">
      <button type="button" class="on" data-m="0">От имени вашей студии</button><button type="button" data-m="1">От REBORN LAB</button>
    </div>
  </div>
  <div class="ptn-rep vdk-rv-up" id="ptn-rep">
    <div class="ptn-rep-h"><span class="ptn-logo" id="ptn-logo">◆ ВАША СТУДИЯ</span><small>Отчёт по сайту клиента</small></div>
    <h3>Магазин снова быстрый</h3>
    <div class="ptn-rep-m"><p><b>86 → 18 ГБ</b><span>объём на хостинге</span></p><p><b>12 → 2,7 с</b><span>раздел без кэша</span></p><p><b>0</b><span>удалённых товаров</span></p></div>
    <ul><li>Убрали дубли картинок и мусор в базе</li><li>Почистили плагины, обновили PHP</li><li>Включили кэш, проверили каталог и корзину</li></ul>
    <p class="ptn-rep-f" id="ptn-sign">С уважением, команда <b>вашей студии</b></p>
  </div>
</div></section>

<section class="vdk-sec"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Что берём на себя</p>
  <h2 class="vdk-rv-up">Всё, что неудобно делать <em>штатной командой.</em></h2>
  <ul class="ptn-ars">{areas}</ul>
</div></section>

<section class="vdk-sec ptn-cs-s"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Наш уровень</p>
  <h2 class="vdk-rv-up">Цифры, которые <em>можно проверить.</em></h2>
  <div class="ptn-css">{cases}</div>
  <p class="ptn-more vdk-rv-up"><a href="/cases/">Все кейсы →</a></p>
</div></section>

<section class="vdk-sec"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Как подключаемся</p>
  <h2 class="vdk-rv-up">От сообщения <em>до сданной задачи.</em></h2>
  <ol class="ptn-steps">{steps}</ol>
</div></section>

<section class="vdk-sec" id="tarify"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Форматы</p>
  <h2 class="vdk-rv-up">Разовая задача <em>или свой техотдел.</em></h2>
  <ul class="ptn-pls">{plans}</ul>
  <p class="ptn-pls-n vdk-rv-up">Точную сумму называем после того, как посмотрим задачу, и фиксируем её до начала работы. Цена для студии остаётся между нами, свою цену клиенту ставите вы.</p>
</div></section>

<section class="vdk-sec ptn-art"><div class="vdk-w ptn-art-g"><div class="vdk-txt">{art}</div>
  <aside class="ptn-aside vdk-rv-up"><p class="vdk-k">В цифрах</p>
    <div class="ptn-n"><b>70 862</b><span>материала перенесли на портале Либмонстр</span></div>
    <div class="ptn-n"><b>33 325</b><span>товаров в каталоге на 1С-Битрикс у ОММАТЕХ</span></div>
    <div class="ptn-n"><b>9 883</b><span>родных страниц вернули из 10 116 старых адресов</span></div>
    <div class="ptn-n"><b>31</b><span>кейс на сайте, с цифрами до и после</span></div>
    <a class="ptn-pl-b ptn-pl-b1" href="{TG}" data-goal="partners_aside">Обсудить партнёрство</a></aside>
</div></section>

<section class="vdk-sec vdk-faq"><div class="vdk-w vdk-fmt">
  <div class="vdk-rv-up"><p class="vdk-k">Вопросы</p><h2>Что спрашивают <em>студии.</em></h2></div>
  <div class="vdk-faq-l">{faq}</div>
</div></section>

<section class="vdk-end ptn-end"><div class="vdk-w vdk-end-in">
  <h2>Пришлите задачу, <em>которая давно висит.</em></h2>
  <p>Посмотрим и скажем срок и сумму. Начнём с одной задачи, без долгих обязательств.</p>
  <div class="vdk-btns">{btns}</div>
  <p class="vdk-note">Также: <a href="/services/">все услуги</a> · <a href="/cases/">кейсы</a> · <a href="/services/support/">поддержка сайтов</a></p>
</div></section>
</div>
<script>window.PTN_T={tasks};{JS}</script>'''
    s = about_html
    a, b = s.index('<main>') + 6, s.index('</main>')
    s = s[:a] + '\n' + body + '\n' + s[b:]
    s = s.replace('<body', '<body data-ptn="1"', 1)
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', s, count=1, flags=re.S)
    s = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]*', lambda m: m.group(1) + DESC, s)
    s = re.sub(r'(<meta (?:property|name)="(?:og:title|twitter:title|og:image:alt)" content=")[^"]*', lambda m: m.group(1) + TITLE, s)
    s = s.replace('https://rebornlab.ru/about/"', URL + '"')
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://rebornlab.ru/"},
        {"@type": "ListItem", "position": 2, "name": "Партнёрам", "item": URL}]},
        {"@context": "https://schema.org", "@type": "Service", "name": "Технический партнёр для веб-студий",
         "serviceType": "Аутсорс технической разработки и поддержки сайтов для веб-студий", "areaServed": "RU", "url": URL,
         "audience": {"@type": "BusinessAudience", "audienceType": "Веб-студии и digital-агентства"},
         "provider": {"@type": "Organization", "name": "REBORN LAB", "url": "https://rebornlab.ru/"},
         "offers": {"@type": "AggregateOffer", "priceCurrency": "RUB", "lowPrice": "3000", "highPrice": "30000", "offerCount": len(PLANS)}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
    s = s.replace('</head>', '<meta name="theme-color" content="#07080d">\n<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n</head>', 1)
    return s


JS = r"""
(()=>{
const R=document.getElementById('ptn');if(!R)return;
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
R.querySelectorAll('.vdk-rv-up').forEach((el,i)=>{el.style.setProperty('--d',(i%4)*80+'ms');io.observe(el)});
// переключатель «от чьего имени»
const rep=document.getElementById('ptn-rep'),logo=document.getElementById('ptn-logo'),sign=document.getElementById('ptn-sign');
R.querySelectorAll('.ptn-sw button').forEach(b=>b.addEventListener('click',()=>{R.querySelectorAll('.ptn-sw button').forEach(x=>x.classList.toggle('on',x===b));
 const us=b.dataset.m==='1';rep.classList.add('flip');setTimeout(()=>{logo.textContent=us?'REBORN LAB':'◆ ВАША СТУДИЯ';sign.innerHTML=us?'Николай, <b>REBORN LAB</b>':'С уважением, команда <b>вашей студии</b>';rep.classList.toggle('us',us);rep.classList.remove('flip')},260)}));
// доска задач
const T=window.PTN_T||[],C=[0,1,2].map(i=>document.getElementById('ptn-c'+i)),N=document.getElementById('ptn-n');
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let k=0,done=0,on=true,tm=0;
function card(t){const d=document.createElement('div');d.className='ptn-c';d.innerHTML='<small>'+t.t+'</small><p>'+t.q+'</p><div class="ptn-pr"><i></i></div><div class="ptn-r"><b>✓ '+t.r+'</b><span>'+t.c+'</span></div>';return d}
function put(col,d){C[col].prepend(d);requestAnimationFrame(()=>requestAnimationFrame(()=>d.classList.add('in')));const M=innerWidth<=700?[1,1,2]:[2,2,3];while(C[col].children.length>M[col]){const x=C[col].lastElementChild;x.remove()}}
function move(d,col){d.classList.remove('in');setTimeout(()=>{d.remove();d.classList.toggle('w',col===1);d.classList.toggle('d',col===2);put(col,d);if(col===2){done++;N.textContent=done}},320)}
function tick(){if(!on){tm=0;return}const d=card(T[k%T.length]);k++;put(0,d);
 setTimeout(()=>move(d,1),2000);setTimeout(()=>move(d,2),4700);tm=setTimeout(tick,2700)}
if(RM){T.slice(0,3).forEach((t,i)=>{const d=card(t);d.classList.add('in','d');C[2].append(d)});N.textContent=3}
else{new IntersectionObserver(es=>{on=es[0].isIntersecting;if(on&&!tm)tick()}).observe(R.querySelector('.ptn-board'))}
// фон: мягкий свет за курсором
const bg=R.querySelector('.ptn-hero');bg.addEventListener('pointermove',e=>{const r=bg.getBoundingClientRect();bg.style.setProperty('--mx',(e.clientX-r.left)+'px');bg.style.setProperty('--my',(e.clientY-r.top)+'px')});
})();
"""

CSS = r"""
/* ── Партнёрам: веб-студиям (ptn-) ── */
.ptn{--ptn:#9aa8ff;--vgold:#9aa8ff;--vbg:#07080d}
.ptn h2 em,.ptn h1 em{color:var(--ptn)!important}
.ptn-hero{position:relative;min-height:calc(100svh - 70px);display:flex;align-items:center;overflow:hidden;--mx:70%;--my:40%;background:#07080d}
.ptn-bg{position:absolute;inset:0;background:radial-gradient(600px circle at var(--mx) var(--my),rgba(154,168,255,.13),transparent 60%),radial-gradient(60% 70% at 80% 30%,rgba(154,168,255,.08),transparent 70%);transition:background .2s}
.ptn-bg::after{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(154,168,255,.16) 1px,transparent 1px);background-size:26px 26px;-webkit-mask:radial-gradient(70% 70% at 65% 45%,#000,transparent);mask:radial-gradient(70% 70% at 65% 45%,#000,transparent)}
.ptn-hero-in{position:relative;z-index:2;display:grid;grid-template-columns:1fr 1.05fr;gap:56px;align-items:center;padding:40px 0 70px}
.ptn-led{display:inline-block;width:9px;height:9px;border-radius:50%;background:var(--ptn);box-shadow:0 0 12px var(--ptn);margin-right:10px;animation:ptnLed 1.8s ease-in-out infinite}
@keyframes ptnLed{50%{opacity:.35}}
.ptn-h1{color:#f3efe6!important;font-size:clamp(44px,5.6vw,94px)!important}
.ptn-h1 em{display:block}
.ptn .vdk-sub b{color:#fff;font-weight:600;background:linear-gradient(transparent 60%,rgba(154,168,255,.35) 60%)}
.ptn .vdk-b1{background:linear-gradient(135deg,#c9d0ff,#9aa8ff 55%,#6f7fe8)!important;color:#0b0d1a!important;box-shadow:0 10px 36px rgba(154,168,255,.35)!important}
.ptn-board{border-radius:24px;padding:16px 16px 14px;background:linear-gradient(180deg,rgba(255,255,255,.055),rgba(255,255,255,.02));box-shadow:inset 0 0 0 1px rgba(255,255,255,.09),0 30px 80px rgba(0,0,0,.5)}
.ptn-board-top{display:flex;justify-content:space-between;align-items:center;margin:2px 4px 12px;font-family:ui-monospace,Menlo,monospace;font-size:13px;color:#9aa0b4;text-transform:uppercase;letter-spacing:.06em}
.ptn-board-top span i{display:inline-block;width:7px;height:7px;border-radius:50%;background:#5ee6a8;margin-right:8px;animation:ptnLed 1.2s infinite}
.ptn-board-top b{color:#f3efe6;font-weight:600}.ptn-board-top b em{font-style:normal;color:#5ee6a8;font-size:18px;font-variant-numeric:tabular-nums}
.ptn-cols{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.ptn-col{height:440px;overflow:hidden;padding:10px;border-radius:16px;background:rgba(0,0,0,.28)}
.ptn-col h4{margin:2px 4px 10px;font:600 13px/1.3 "Onest",sans-serif;letter-spacing:.04em;text-transform:uppercase;color:#8d93a8}
.ptn-col-w h4{color:var(--ptn)}.ptn-col-d h4{color:#5ee6a8}
.ptn-l{display:flex;flex-direction:column;gap:8px;height:calc(100% - 30px);overflow:hidden;-webkit-mask:linear-gradient(#000 82%,transparent);mask:linear-gradient(#000 82%,transparent)}
.ptn-c{padding:11px 12px;border-radius:12px;background:rgba(255,255,255,.06);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08);opacity:0;transform:translateY(-12px) scale(.97);transition:opacity .35s,transform .35s,box-shadow .4s,background .4s}
.ptn-c.in{opacity:1;transform:none}
.ptn-c small{display:inline-block;padding:2px 8px;border-radius:99px;font-size:13px;font-weight:600;color:#cfd4ff;background:rgba(154,168,255,.16)}
.ptn-c p{margin:7px 0 0;font-size:14px;line-height:1.4;color:#e2e4ea}
.ptn-pr,.ptn-r{display:none}
.ptn-c.w{box-shadow:inset 0 0 0 1px rgba(154,168,255,.55),0 0 24px rgba(154,168,255,.15)}
.ptn-c.w .ptn-pr{display:block;margin-top:9px;height:4px;border-radius:4px;background:rgba(255,255,255,.08);overflow:hidden}
.ptn-c.w .ptn-pr i{display:block;height:100%;width:0;background:linear-gradient(90deg,#6f7fe8,#c9d0ff);animation:ptnPr 2.7s linear forwards}
@keyframes ptnPr{to{width:100%}}
.ptn-c.d{background:rgba(94,230,168,.07);box-shadow:inset 0 0 0 1px rgba(94,230,168,.4)}
.ptn-c.d p{display:none}.ptn-c.d small{color:#bff3da;background:rgba(94,230,168,.14)}
.ptn-c.d .ptn-r{display:block;margin-top:7px}
.ptn-r b{display:block;font-size:14.5px;line-height:1.35;color:#fff}.ptn-r span{display:block;margin-top:4px;font-size:13px;color:#8fd9b6}
.ptn-board-n{margin:10px 4px 0;font-size:13px;color:#7d8296}
.ptn-pas{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.ptn-pa{padding:26px 24px;border-radius:20px;background:rgba(255,255,255,.035);box-shadow:inset 0 0 0 1px rgba(255,255,255,.07);transition:box-shadow .3s,background .3s}
.ptn-pa:hover{background:rgba(154,168,255,.06);box-shadow:inset 0 0 0 1px rgba(154,168,255,.4)}
.ptn-pa i{display:block;font-style:normal;font-family:ui-monospace,Menlo,monospace;font-size:13px;color:var(--ptn);letter-spacing:.12em;margin-bottom:12px}
.ptn-pa b{display:block;font-size:21px;line-height:1.25;margin-bottom:8px;color:#f3efe6}
.ptn-pa span{font-size:17px;line-height:1.55;color:#b4b8c2}
.ptn-wl-g{display:grid;grid-template-columns:1fr 1fr;gap:70px;align-items:center}
.ptn-wl-g h2{margin:0}
.ptn-p{margin:22px 0 28px;font-size:19px;line-height:1.65;color:#c9ccd0;max-width:30em}
.ptn-sw{display:inline-flex;padding:5px;border-radius:999px;background:rgba(255,255,255,.06);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1)}
.ptn-sw button{border:0;border-radius:999px;padding:12px 20px;font:600 15px/1 "Onest",sans-serif;color:#b4b8c2;background:transparent;cursor:pointer;transition:background .25s,color .25s}
.ptn-sw button.on{background:var(--ptn);color:#0b0d1a}
.ptn-rep{padding:30px 30px 26px;border-radius:24px;background:#f4f2ec;color:#1d1f26;box-shadow:0 40px 100px rgba(0,0,0,.55),0 0 0 1px rgba(255,255,255,.1);transition:transform .26s,opacity .26s;transform-origin:50% 50%}
.ptn-rep.flip{transform:rotateY(80deg) scale(.96);opacity:.3}
.ptn-rep-h{display:flex;justify-content:space-between;align-items:center;gap:10px;padding-bottom:16px;border-bottom:1px solid rgba(0,0,0,.1)}
.ptn-logo{font:800 17px/1 "Onest",sans-serif;letter-spacing:.06em;color:#3a46b8}
.ptn-rep.us .ptn-logo{color:#0b0d1a}
.ptn-rep-h small{font-size:13px;color:#6b6f7a}
.ptn-rep h3{margin:18px 0 14px;font-size:26px;color:#12141a}
.ptn-rep-m{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:16px}
.ptn-rep-m p{margin:0;padding:12px;border-radius:12px;background:#fff;box-shadow:0 1px 0 rgba(0,0,0,.06)}
.ptn-rep-m b{display:block;font-size:20px;color:#12141a;letter-spacing:-.01em}.ptn-rep-m span{display:block;margin-top:3px;font-size:13px;color:#6b6f7a}
.ptn-rep ul{margin:0 0 16px;padding-left:20px;font-size:16px;line-height:1.6;color:#33363f}
.ptn-rep-f{margin:0;font-size:15px;color:#6b6f7a}.ptn-rep-f b{color:#12141a}
.ptn-ars{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.ptn-ar{display:block;height:100%;padding:28px 24px;border-radius:20px;text-decoration:none;background:radial-gradient(120% 120% at 0 0,rgba(154,168,255,.08),transparent 60%),rgba(255,255,255,.03);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08);transition:box-shadow .3s,transform .3s}
.ptn-ar:hover{box-shadow:inset 0 0 0 1px rgba(154,168,255,.55);transform:translateY(-3px)}
.ptn-ar svg{width:32px;height:32px;color:var(--ptn);margin-bottom:14px}
.ptn-ar h3{margin:0 0 8px;font-size:21px;color:#f3efe6}.ptn-ar p{margin:0 0 14px;font-size:17px;line-height:1.55;color:#b4b8c2}
.ptn-ar span{font-size:15px;font-weight:600;color:var(--ptn)}
.ptn-css{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.ptn-cs{display:flex;flex-direction:column;border-radius:22px;overflow:hidden;text-decoration:none;background:rgba(255,255,255,.035);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08);transition:box-shadow .3s}
.ptn-cs:hover{box-shadow:inset 0 0 0 1px rgba(154,168,255,.55)}
.ptn-cs-i{position:relative;aspect-ratio:16/10;overflow:hidden;background:#fff}.ptn-cs-i img{display:block;width:100%;height:100%;object-fit:cover;object-position:top;transition:transform .8s}
.ptn-cs:hover .ptn-cs-i img{transform:scale(1.04)}
.ptn-cs-t{padding:24px 26px 26px;display:flex;flex-direction:column;flex:1}
.ptn-cs-t small{font-size:14px;color:#9aa0b4}.ptn-cs-t h3{margin:6px 0 14px;font-size:24px;color:#f3efe6}
.ptn-cs-m{display:grid;grid-template-columns:1fr 1fr;gap:18px;flex:1}
.ptn-cs-m p{margin:0}.ptn-cs-m b{display:block;font-size:26px;font-weight:700;color:var(--ptn);letter-spacing:-.02em}.ptn-cs-m span{font-size:15px;color:#b4b8c2}
.ptn-cs-go{margin-top:14px;font-size:15px;font-weight:600;color:#f3efe6}
.ptn-more{margin:26px 0 0}.ptn-more a{font-size:18px;font-weight:600;color:var(--ptn)}
.ptn-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.ptn-steps li{padding:24px 22px;border-radius:20px;background:rgba(255,255,255,.035);box-shadow:inset 0 0 0 1px rgba(255,255,255,.07)}
.ptn-steps i{display:block;font-family:var(--vserif);font-style:italic;font-size:48px;line-height:1;color:var(--ptn);margin-bottom:10px}
.ptn-steps h3{margin:0 0 8px;font-size:20px;color:#f3efe6}.ptn-steps p{margin:0;font-size:17px;line-height:1.55;color:#b4b8c2}
.ptn-pls{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:16px;align-items:stretch}
.ptn-pl{position:relative;display:flex;flex-direction:column;padding:28px 22px 24px;border-radius:22px;background:rgba(255,255,255,.035);box-shadow:inset 0 0 0 1px rgba(255,255,255,.09)}
.ptn-pl-hot{background:linear-gradient(180deg,rgba(154,168,255,.13),rgba(154,168,255,.03));box-shadow:inset 0 0 0 1.5px rgba(154,168,255,.65),0 20px 60px rgba(154,168,255,.15)}
.ptn-pl>em{position:absolute;top:-12px;left:22px;padding:5px 12px;border-radius:999px;font-style:normal;font-size:13px;font-weight:600;color:#0b0d1a;background:var(--ptn)}
.ptn-pl h3{margin:0;font-size:24px;color:#f3efe6}
.ptn-pl-s{margin:6px 0 16px;font-size:15px;color:#9aa0b4}
.ptn-pl-p{margin:0 0 18px;display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}
.ptn-pl-p b{font-size:32px;font-weight:700;color:#fff;letter-spacing:-.02em}.ptn-pl-p small{font-size:15px;color:#9aa0b4}
.ptn-pl ul{list-style:none;margin:0 0 22px;padding:0;display:flex;flex-direction:column;gap:9px;flex:1}
.ptn-pl ul li{position:relative;padding-left:24px;font-size:16px;line-height:1.45;color:#c6cad3}
.ptn-pl ul li::before{content:"";position:absolute;left:2px;top:7px;width:11px;height:6px;border-left:2px solid var(--ptn);border-bottom:2px solid var(--ptn);transform:rotate(-45deg)}
.ptn-pl-b{display:block;text-align:center;padding:14px;border-radius:14px;font-weight:600;text-decoration:none;color:#f3efe6;box-shadow:inset 0 0 0 1px rgba(255,255,255,.2);transition:background .2s}
.ptn-pl-b:hover{background:rgba(255,255,255,.08)}
.ptn-pl-hot .ptn-pl-b,.ptn-pl-b1{background:var(--ptn);color:#0b0d1a;box-shadow:none}
.ptn-pls-n{margin:26px 0 0;max-width:820px;font-size:17px;line-height:1.6;color:#b4b8c2}
.ptn-art-g{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:70px;align-items:start}
.ptn-aside{position:sticky;top:100px;padding:26px 24px;border-radius:22px;background:radial-gradient(120% 100% at 100% 0,rgba(154,168,255,.1),transparent 60%),rgba(255,255,255,.03);box-shadow:inset 0 0 0 1px rgba(255,255,255,.09)}
.ptn-n{padding:16px 0;border-bottom:1px solid rgba(255,255,255,.08)}.ptn-n:last-of-type{border:0;margin-bottom:8px}
.ptn-n b{display:block;font-size:32px;font-weight:700;color:var(--ptn);letter-spacing:-.02em}
.ptn-n span{display:block;margin-top:4px;font-size:15px;line-height:1.5;color:#a3a8b4}
.ptn-art h2{margin:56px 0 22px!important;font-size:clamp(28px,3vw,42px)!important}.ptn-art h2:first-child{margin-top:0!important}
.ptn-art p b{color:#fff;font-weight:600;background:linear-gradient(transparent 60%,rgba(154,168,255,.3) 60%)}
.ptn .vdk-note a{color:var(--ptn)}
@media (max-width:1100px){.ptn-hero-in,.ptn-wl-g,.ptn-art-g{grid-template-columns:1fr;gap:40px}.ptn-aside{position:static}.ptn-pas,.ptn-ars{grid-template-columns:1fr 1fr}.ptn-steps,.ptn-pls{grid-template-columns:1fr 1fr}.ptn-css{grid-template-columns:1fr}}
@media (max-width:700px){.ptn-hero{min-height:0}.ptn-hero-in{padding:20px 0 50px}.ptn-pas,.ptn-ars,.ptn-steps,.ptn-pls{grid-template-columns:1fr}.ptn-pls{gap:26px}
 .ptn-cols{grid-template-columns:1fr}.ptn-col{height:auto}.ptn-col .ptn-l{height:112px}.ptn-col-w .ptn-l{height:128px}.ptn-col-d .ptn-l{height:220px}.ptn-board{padding:12px}
 .ptn-cs-m{gap:12px}.ptn-cs-m b{font-size:22px}.ptn-rep{padding:22px 18px}.ptn-rep-m{grid-template-columns:1fr 1fr 1fr;gap:6px}.ptn-rep-m b{font-size:16px}
 .ptn-sw{display:flex}.ptn-sw button{flex:1;padding:12px 10px;font-size:14px}}
@media (prefers-reduced-motion:reduce){.ptn-led,.ptn-board-top span i{animation:none}.ptn-c{transition:none}}
"""
# тёмная шапка и подвал — как у «Веб-доктора», свой цвет
_dark = re.findall(r'body\[data-vdk\][^{]*\{[^}]*\}', vd_page.CSS)
CSS += 'body[data-ptn] .nx-hdr a.ddnav{color:#fff;background:rgba(53,224,194,.2);box-shadow:inset 0 0 0 1px rgba(53,224,194,.6)}\n'
CSS += '\n'.join(r.replace('body[data-vdk]', 'body[data-ptn]').replace('#e2b65e', A).replace('#ff3d57', A).replace('255,61,87', AR)
                 for r in _dark if 'vdnav' not in r) + '\n'
