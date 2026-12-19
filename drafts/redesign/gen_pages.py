"""12.12.2026 (Ник, макеты): страницы услуг SEO-аудит, Дизайн, Резервные копии, Защита от спама, Перенос сайта.
Общий каркас: первый экран (заголовок + своя картинка) и набор блоков. Только реальные цифры из src/cases.mjs.
Подключается в skin.py: import gen_pages (дописывает svc_page.PAGES / TOPS / I)."""
import svc_page as S
from svc_page import I, ic

I['bug'] = ic('<rect x="8" y="7" width="8" height="12" rx="4"/><path d="M12 7V4M9 4l1.5 2M15 4l-1.5 2M8 11H4M16 11h4M8 15H5M16 15h3M9 19l-2 2M15 19l2 2"/>')
I['lock'] = ic('<rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3M12 14v2"/>')
I['cloud'] = ic('<path d="M7 18h10a4 4 0 0 0 .5-7.97A6 6 0 0 0 6 11a3.5 3.5 0 0 0 1 7z"/>')
I['upload'] = ic('<path d="M7 18h10a4 4 0 0 0 .5-7.97A6 6 0 0 0 6 11a3.5 3.5 0 0 0 1 7zM12 16v-5M9.5 13.5 12 11l2.5 2.5"/>')
I['pin'] = ic('<path d="M12 21s-6-5.5-6-11a6 6 0 0 1 12 0c0 5.5-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>')
I['user'] = ic('<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>')
I['useradd'] = ic('<circle cx="10" cy="8" r="4"/><path d="M3 21a7 7 0 0 1 14 0M19 8v6M16 11h6"/>')
I['target'] = ic('<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/>')
I['filter'] = ic('<path d="M4 5h16l-6 7.5V19l-4 2v-8.5z"/>')
I['sprout'] = ic('<path d="M12 21v-8M12 13c0-4-3-6-7-6 0 4 3 6 7 6zM12 11c0-4 3-6 7-6 0 4-3 6-7 6z"/>')
I['key'] = ic('<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M16 7l3 3M14 9l2 2"/>')
I['clock'] = ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>')
I['globe'] = ic('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>')
I['pen'] = ic('<path d="M4 20l4-1 11-11-3-3L5 16zM14 6l3 3"/>')
I['type'] = ic('<path d="M5 7V5h14v2M12 5v14M9 19h6"/>')
I['eye'] = ic('<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>')
I['sun'] = ic('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.4 1.4M17.6 17.6 19 19M5 19l1.4-1.4M17.6 6.4 19 5"/>')
I['net'] = ic('<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="19" r="2.5"/><circle cx="19" cy="19" r="2.5"/><path d="M12 7.5v4M12 11.5 6.5 17M12 11.5l5.5 5.5"/>')
I['robot'] = ic('<rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 8V5M9.5 13h.01M14.5 13h.01M9 16.5h6"/>')
I['x'] = ic('<path d="M6 6l12 12M18 6 6 18"/>')
I['ya'] = '<svg viewBox="0 0 24 24"><text x="12" y="19" text-anchor="middle" font-size="20" font-weight="800" fill="#fc3f1d" font-family="Arial">Я</text></svg>'
I['g'] = '<svg viewBox="0 0 24 24"><text x="12" y="19" text-anchor="middle" font-size="20" font-weight="800" fill="#4285f4" font-family="Arial">G</text></svg>'


def crumb(P):
    return (f'<nav class="sv-crumb" aria-label="Хлебные крошки"><a href="/" aria-label="Главная">{I["home"]}</a>›<a href="/">Главная</a>›'
            f'<a href="/services/">Услуги</a>›<span>{P["crumb"]}</span></nav>')


def k(t):
    return f'<p class="sv-k">{t}</p>'


def cards(items, cls='op-pains'):
    return f'<div class="{cls}">' + ''.join(f'<div class="sv-card">{I[i]}<b>{t}</b><span>{d}</span></div>' for i, t, d in items) + '</div>'


def checkcards(items):
    out = ''
    for i, t, lst in items:
        li = ''.join(f'<li>{I["check"]}{x}</li>' for x in lst)
        out += f'<div class="sv-card gn-cc"><div class="gn-cc-h">{I[i]}<b>{t}</b></div><ul>{li}</ul></div>'
    return f'<div class="gn-ccs">{out}</div>'


def steps(items, num=True):
    return '<ol class="sv-steps ph-steps gn-steps" style="--n:%d">' % len(items) + ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in items) + '</ol>'


def cases(items):
    out = ''
    for slug, img, name, txt in items:
        out += (f'<a class="gn-case" href="/cases/{slug}/"><div class="gn-case-i"><img src="/assets/cases/{img}.jpg" alt="" loading="lazy"></div>'
                f'<div><b>{name}</b><p>{txt}</p></div><span class="sv-go">{I["arrow"]}</span></a>')
    return f'<div class="gn-cases">{out}</div>'


def band(icon, h, p):
    return f'<div class="ph-cta op-yours">{I[icon]}<div><h3>{h}</h3><p>{p}</p></div></div>'


def limits(items):
    return '<div class="gn-lim">' + ''.join(f'<div>{I[i]}<p><b>{t}</b>{d}</p></div>' for i, t, d in items) + '</div>'


def sec(inner, first=False, id_=''):
    return f'<section class="sv-sec"{" id=" + chr(34) + id_ + chr(34) if id_ else ""} style="padding-top:{"20px" if first else "0"}"><div class="sv-w">{inner}</div></section>'


def hero(P, art):
    b2 = P.get('btn2', ('Примеры работ', '#cases'))
    return f'''<section class="sv-hero"><div class="sv-w sv-hero-in">
  <div>{crumb(P)}<p class="sv-k">{P["kicker"]}</p><h1>{P["h1"]}</h1><p class="sv-lead">{P["lead"]}</p>
  <div class="sv-btns"><a class="sv-btn" href="#task">{P["btn"]} {I["arrow"]}</a><a class="sv-btn o" href="{b2[1]}">{b2[0]}</a></div></div>
  <div class="sv-art gn-art" aria-hidden="true">{art}</div>
</div></section>'''


def page(P):
    return f'<div class="sv ph gn {P.get("cls", "")}">' + hero(P, P['art']) + ''.join(P['blocks']) + '</div>\n<span id="more"></span>'


def reg(key, P):
    P.update({'layout': key, 'do': [], 'why': [], 'tech': [], 'tiles': [], 'screen': '', 'cases_layout': 'grid', 'cases': [], 'steps': []})
    S.PAGES[key] = P
    S.TOPS[key] = page


# ───────────────────────── SEO-аудит ─────────────────────────
def codes(title, logo, rows):
    r = ''.join(f'<li><i></i><span>{u}</span><em class="c{c[0]}">{c}</em></li>' for u, c in rows)
    return f'<div class="sa-col"><b>{logo}{title}</b><ul>{r}</ul></div>'


SA_ART = f'''<div class="sa-scr">
  {codes("Яндекс", "", [("/", "200"), ("/catalog/", "200"), ("/catalog/page/2/", "200"), ("/filter/brand=…", "404"), ("/old-page/", "301"), ("/product/…", "200")])}
  {codes("Google", "", [("/", "200"), ("/catalog/", "200"), ("/catalog/page/2/", "200"), ("/filter/brand=…", "200"), ("/old-page/", "301"), ("/product/…", "200")])}
  <div class="sa-map"><b>Карта сайта</b><svg viewBox="0 0 120 60"><g fill="none" stroke="#3fb34a" stroke-width="2"><rect x="48" y="4" width="24" height="12" rx="2"/><rect x="8" y="40" width="24" height="12" rx="2"/><rect x="48" y="40" width="24" height="12" rx="2"/><rect x="88" y="40" width="24" height="12" rx="2"/><path d="M60 16v12M20 40V28h80v12M60 28v12"/></g></svg>
   <p>{I["check"]}Обход</p><p>{I["check"]}Индексация</p><p class="w">{I["warn"]}Исключено</p></div>
  <div class="sa-log"><b>Журнал сервера (фрагмент)</b><code>YandexBot  200  /catalog/<br>Googlebot  200  /product/…<br>YandexBot  404  /filter/brand=…<br>Googlebot  301  /old-page/ → /</code></div>
</div>'''

FINDS = [('Редирект на главную', '/catalog/old/ → / (301)', 'Вместо нужной категории — переадресация на главную.'),
         ('Неверный canonical', 'canonical: /product/123/', 'Указан канонический адрес другого или несуществующего товара.'),
         ('Ошибки в sitemap', 'в карте сайта адреса с кодом 404', 'В карте есть страницы, которых уже нет.'),
         ('Блокировка в robots.txt', 'Disallow: /assets/', 'Закрыты CSS и JS — поисковик не видит страницу целиком.'),
         ('Дубли от фильтров', '/catalog/?color=…&size=…', 'Тысячи похожих страниц тратят обход робота.'),
         ('Ошибка сервера (5xx)', '/api/catalog/ — 503', 'Часть страниц недоступна для ботов.'),
         ('Ссылки только в JS', 'меню собирается скриптом', 'Нет обычных ссылок — робот не находит страницы.')]
fr = ''.join(f'<li>{I["warn"]}<b>{a}</b><span><code>{b}</code><small>{c}</small></span></li>' for a, b, c in FINDS)
fr += f'<li class="ok">{I["check"]}<b>После исправлений</b><span><code>чистая структура, доступные ресурсы, корректные адреса</code></span></li>'
GET = [('check', 'Исправленные ошибки', 'если есть доступ к сайту.'), ('page', 'Подробный отчёт', 'проблемы, примеры адресов, ответы сервера, снимки Вебмастера и Search Console.'),
       ('sliders', 'Список доработок по важности', 'что критично, что важно, что можно позже.'), ('chat', 'Решения на согласование', 'структура, редиректы, канонические адреса.'),
       ('refresh', 'Повторная проверка', 'после очередного обхода поисковиков.')]
get = ''.join(f'<li>{I[i]}<p><b>{t}</b> {d}</p></li>' for i, t, d in GET)

reg('services/seo-audit', {
    'crumb': 'SEO-аудит сайта', 'about': 'SEO-аудитом', 'kicker': 'Технический SEO-аудит',
    'h1': 'Поисковики видят не тот сайт, который видите вы? <em>Найдём, что мешает индексации.</em>',
    'lead': 'Проверяем, как Яндекс и Google обходят страницы, что получают от сервера и почему важные адреса не попадают в поиск. Исправляем технические ошибки, а не просто присылаем список.',
    'btn': 'Заказать аудит', 'btn2': ('Примеры работ', '#cases'), 'art': SA_ART, 'cls': 'sa',
    'consult': ('Покажите сайт — <em>разберём, что мешает поиску.</em>', 'Адрес сайта и пара слов о проблеме — этого достаточно, чтобы начать.'),
    'blocks': [
        sec(k('Что проверяем в рамках аудита') + checkcards([
            ('net', 'Индексация и обход', ['Страницы с кодами 3xx, 4xx, 5xx и soft 404', 'Цепочки и петли редиректов', 'robots.txt, noindex и их конфликты', 'Sitemap: ошибки и запрещённые адреса', 'Страницы без внутренних ссылок', 'Частота обхода по журналу сервера']),
            ('link', 'Дубли и адреса', ['www / http / https / слеш', 'Параметры сортировки и фильтров', 'Пагинация и канонические адреса', 'UTM и служебные параметры', 'canonical: цепочки и конфликты', 'Дубли карточек и категорий']),
            ('ya', 'Яндекс — отдельная проверка', ['Исключённые страницы в Вебмастере и причины', 'Статистика обхода', 'Запросы YandexBot в журнале сервера', 'Clean-param для параметров', 'Обработка sitemap Яндексом']),
            ('g', 'Google — отдельная проверка', ['Индексирование в Search Console', 'Как Google видит конкретные страницы', 'Статистика обхода Googlebot', 'Mobile-first: мобильная версия', 'Выбранный Google канонический адрес']),
            ('layers', 'Структура и качество страниц', ['Title и description: дубли, пустые, длина', 'H1: нет, несколько, одинаковые', 'Внутренние ссылки', 'Микроразметка Schema.org', 'Хлебные крошки']),
            ('gauge', 'Скорость и мобильная версия', ['Время ответа сервера', 'Тяжёлые изображения', 'Блокирующие CSS и JS', 'Шрифты', 'Вёрстка на ширинах 320–1440']),
        ]), first=True),
        sec(f'<div class="gn-two"><div>{k("Что реально находим")}<ul class="sa-finds">{fr}</ul></div><div>{k("Как проходит аудит")}'
            + steps([('Сбор данных', 'и доступов'), ('Полный обход', 'сайта'), ('Анализ журнала', 'сервера'), ('Сравнение', 'Яндекса и Google'), ('План исправлений', 'по важности'), ('Внедрение', 'и повторная проверка')])
            + f'{k("Что вы получаете")}<ul class="sa-get">{get}</ul></div></div>'),
        sec(band('shield', 'Не обещаем позиции и <em>сроки индексации.</em>', 'Убираем технические препятствия и проверяем результат в Яндекс Вебмастере и Google Search Console.')),
        sec(k('Примеры из нашей практики') + cases([
            ('electricbrakes', 'electricbrakes', 'Электротормоз', 'Новый сайт без дублей title и description, один H1 на страницу, 315 старых адресов сохранено.'),
            ('tkanimix', 'tkanimix-demo', 'ТканиМикс', 'Alt у 1 072 картинок, один H1 на страницу, страница из кэша за 0,04 с вместо 0,5–0,9 с.'),
            ('ommatech', 'ommatech', 'ОММАТЕХ', 'Title, description и H1 из архива для 9 267 страниц; 98% адресов из Яндекса открываются как раньше.')]), id_='cases'),
    ]})

# ───────────────────────── Дизайн ─────────────────────────
DS_ART = '''<div class="ds-art">
  <div class="ds-w ds-a"><span class="ds-tag">Прототип</span><div class="ds-wire"><i></i><i></i><i></i><i class="b"></i><i class="s"></i><i class="s"></i></div></div>
  <div class="ds-w ds-b"><span class="ds-tag g">Дизайн</span><img src="/assets/cases/kolody.jpg" alt=""></div>
  <div class="ds-ph"><span class="ds-tag g">Реальный сайт</span><img src="/assets/cases/kolody-m.jpg" alt=""></div>
</div>'''
DS_EX = [('parvona', 'parvona', 'Твоя Новая Норма', 'Лендинг-«фильм» со встроенным тестом'),
         ('svobodna', 'svobodna', 'Ипотека — не приговор', 'Граффити-лендинг, который читают до конца'),
         ('kolody', 'kolody', 'Авторские колоды', '203 авторские карты с толкованиями'),
         ('dopusk', 'dopusk', 'ДОПУСК', 'Деталь печатается на первом экране, цена — по файлу STL'),
         ('sosny', 'sosny', 'Сосны', '228 страниц и подбор из 133 квартир'),
         ('teadaze', 'teadaze', 'Tea Daze', 'Своя тема для магазина на InSales: 442 товара')]
dsx = ''.join(f'<a class="ds-ex" href="/cases/{s}/"><img src="/assets/cases/{i}.jpg" alt="" loading="lazy"><div><b>{t}</b><span>{d}</span></div><i class="sv-go">{I["arrow"]}</i></a>' for s, i, t, d in DS_EX)
SCR = [('320', 'ds-p1'), ('390', 'ds-p2'), ('768', 'ds-t'), ('1024', 'ds-l'), ('1440', 'ds-d')]
scr = ''.join(f'<figure class="{c}"><div><img src="/assets/cases/sosny{"-m" if c in ("ds-p1", "ds-p2") else ""}.jpg" alt="" loading="lazy"></div><figcaption>{w} px</figcaption></figure>' for w, c in SCR)
DET = [('type', 'Типографика', 'Читаемые шрифты и правильные акценты.'), ('eye', 'Доступность', 'Контраст и размер текста для всех.'),
       ('sun', 'Светлая и тёмная темы', 'Когда это нужно проекту.'), ('db', 'Свои шрифты и картинки', 'Без чужих серверов и библиотек.'), ('bolt', 'Лёгкая анимация', 'Плавно, быстро, без лишней нагрузки.')]

reg('services/design', {
    'crumb': 'Дизайн', 'about': 'дизайном', 'kicker': 'Дизайн и цифровые продукты',
    'h1': 'Дизайн, который становится <em>реальностью.</em>',
    'lead': 'Сайты, интерфейсы и цифровые продукты. Придумываем, проектируем и сразу собираем в коде — чтобы идея работала на любом экране.',
    'btn': 'Обсудить дизайн', 'btn2': ('Смотреть проекты', '#cases'), 'art': DS_ART, 'cls': 'ds',
    'consult': ('Есть идея? <em>Давайте придадим ей форму.</em>', 'Расскажите о задаче — предложим, как её показать.'),
    'blocks': [
        sec(f'<div class="ds-sense"><p class="ds-q">Сначала смысл.<br>Потом форма.</p><p>Дизайн начинается не с красивой картинки, а с того, что должен понять посетитель и какое действие совершить — оставить заявку, купить или просто узнать больше.</p>'
            + ''.join(f'<span>{I[i]}{t}</span>' for i, t in [('target', 'Цель бизнеса'), ('user', 'Удобство для человека'), ('layers', 'Чистый дизайн'), ('code', 'Рабочий сайт')]) + '</div>', first=True),
        sec(k('Примеры наших проектов') + f'<div class="ds-exs">{dsx}</div><p class="tl-note"><a href="/cases/">Все кейсы →</a></p>', id_='cases'),
        sec(f'<div class="gn-two ds-fig"><h2 class="sv-h2">Макет не заканчивается в Figma. <em>Он сразу становится сайтом.</em></h2>'
            + steps([('Идея', 'Формируем задачу и концепцию'), ('Интерфейс', 'Проектируем и согласуем макет'), ('Разработка', 'Собираем в коде, тестируем'), ('Готовый продукт', 'Рабочий сайт к запуску')]) + '</div>'),
        sec(f'<div class="ds-five"><div><h2 class="sv-h2">Проверяем <em>на пяти экранах.</em></h2><p class="ph-p">Смотрим, как сайт работает на разных устройствах: вёрстку, шрифты, кнопки, формы и поведение на телефонах.</p></div><div class="ds-scr">{scr}</div></div>'),
        sec(cards([('net', 'UX и структура', 'Логика, удобная навигация и понятные сценарии.'), ('pen', 'Визуальная система', 'Современный стиль, сильные акценты и единый дизайн.'),
                   ('sliders', 'Интерактив, тесты, калькуляторы', 'Элементы, которые помогают выбрать и принять решение.'), ('code', 'Адаптивная вёрстка', 'Чистый и быстрый код на всех устройствах.')], 'gn-4')),
        sec(f'<div class="ds-det"><h2 class="sv-h2">Внимание к деталям, <em>которые важны.</em></h2>' + cards(DET, 'gn-5') + '</div>'),
    ]})

# ───────────────────────── Резервные копии ─────────────────────────
BK_ART = f'''<div class="bk-art">
  <div class="bk-n"><span class="ds-tag">Сайт</span><div class="bk-lap"><img src="/assets/cases/funlight.jpg" alt=""></div></div>
  <i class="bk-ar"></i>
  <div class="bk-n"><span class="ds-tag">Архив копии</span><div class="bk-box">{I["lock"]}</div></div>
  <i class="bk-ar"></i>
  <div class="bk-n"><span class="ds-tag">Отдельное хранилище</span><div class="bk-srv">{I["server"]}<em>{I["shield"]}</em></div></div>
  <div class="bk-note">{I["shield"]}Копия должна пережить аварию хостинга.</div>
</div>'''
reg('services/backup', {
    'crumb': 'Резервное копирование', 'about': 'резервным копированием', 'kicker': 'Резервное копирование сайта',
    'h1': 'Копия, из которой сайт ни разу не поднимали, — <em>ещё не копия.</em>',
    'lead': 'Настраиваем автоматические копии файлов и базы в отдельное хранилище. Проверяем, что из них действительно можно восстановить работающий сайт.',
    'btn': 'Настроить копии', 'btn2': ('Как устроено', '#how'), 'art': BK_ART, 'cls': 'bk',
    'consult': ('Расскажите, <em>что нужно сохранить.</em>', 'Подберём надёжную схему резервного копирования для вашего сайта.'),
    'blocks': [
        sec(k('Почему копий у хостинга мало') + f'''<div class="gn-two bk-vs">
  <div class="sv-card bad">{I["warn"]}<b>Сайт и копия у одного провайдера</b><ul><li>{I["x"]}При сбое хостинга теряются и сайт, и копия</li><li>{I["x"]}Риск блокировки аккаунта</li><li>{I["x"]}Ограниченный срок хранения</li></ul></div>
  <div class="sv-card good">{I["check"]}<b>Сайт и копия в независимом хранилище</b><ul><li>{I["check"]}Сайт можно восстановить даже при полной недоступности хостинга</li><li>{I["check"]}Защита от блокировок и технических сбоев</li><li>{I["check"]}Контроль, срок хранения и проверка восстановления</li></ul></div></div>''', first=True),
        sec(f'''<div class="bk-321"><p><b>Принцип 3-2-1</b>для надёжной защиты</p>
  <div>{I["db"]}<strong>3</strong><span><b>экземпляра данных</b>рабочая версия и минимум две копии</span></div>
  <div>{I["pin"]}<strong>2</strong><span><b>разных места</b>например, хостинг и облачное хранилище</span></div>
  <div>{I["cloud"]}<strong>1</strong><span><b>копия вне площадки</b>в отдельном дата-центре или у вас</span></div></div>'''),
        sec(k('Как устроены наши копии') + steps([
            ('Каждую ночь', 'собираем файлы и базу данных'), ('Сравниваем', 'с прошлой копией — новая только при изменениях'), ('Обычный архив', 'tar.gz открывается и без нас'),
            ('В облако', 'российское хранилище, храним 4 последние'), ('Копия у вас', 'дополнительно на рабочий компьютер дважды в день'), ('Перед правкой', 'отдельная копия перед каждым изменением сайта')])
            + f'<div class="bk-tg">{I["tg"]}<b>Контроль и уведомления.</b> Если копия не загрузилась или возникла ошибка — сразу сообщаем в Telegram.</div>', id_='how'),
        sec(f'''<div class="gn-two bk-rest"><div class="bk-rest-i"><div class="bk-chk"><b>Тест восстановления</b>{"".join(f"<p>{I['check']}{x}</p>" for x in ("Главная страница", "Каталог и разделы", "Формы и заявки"))}</div></div>
  <div><h2 class="sv-h2">Проверяем <em>восстановление.</em></h2><p class="ph-p">Разворачиваем копию в отдельной папке или на тестовом адресе и проверяем, что сайт запускается: работают главная, каталог и формы.</p>
  {band("shield", "Копия полезна только тогда, когда из неё <em>можно восстановить сайт.</em>", "")}</div></div>'''),
        sec(k('Что входит в работу') + cards([('layers', 'Автоматические копии', 'Ежедневно: файлы, база и заявки из форм.'), ('cloud', 'Внешнее хранилище', 'Российское облако, второй сервер или ваше S3-хранилище.'),
                                              ('db', 'Хранение и очистка', '4 последние копии, старые удаляются сами.'), ('tg', 'Уведомления в Telegram', 'Сразу сообщаем, если копия не создалась.'),
                                              ('laptop', 'Тест восстановления', 'Проверяем копию и даём короткую инструкцию.')], 'gn-5')),
        sec(k('Ограничения, о которых важно знать') + limits([('bug', 'Копия не удаляет вредоносный код.', 'Если на сайте уже есть вирус, он попадёт и в копию.'),
                                                            ('layers', 'Tilda и конструкторы.', 'Полноценную серверную копию сделать нельзя — только экспорт, который даёт платформа.'),
                                                            ('mail', 'Почта — отдельная задача.', 'Копии почтовых ящиков настраиваются отдельно, по запросу.')])),
    ]})

# ───────────────────────── Защита от спама ─────────────────────────
SP_ART = f'''<div class="sp-art">
  <div class="sp-form"><b>Оставить заявку</b><i>{I["user"]}Ваше имя</i><i>{I["mail"]}Email</i><i class="t">{I["chat"]}Сообщение</i><span>Отправить заявку</span></div>
  <div class="sp-bots">{I["robot"]}{I["robot"]}{I["robot"]}</div>
  <div class="sp-cube">{I["layers"]}</div>
  <div class="sp-out"><p class="ok">{I["user"]}<span><b>Настоящая заявка</b>→ на вашу почту</span>{I["check"]}</p><p>{I["robot"]}<span><b>Боты и спам</b>→ в журнал</span>{I["page"]}</p></div>
  <div class="sp-badge">{I["check"]}Для людей — без капчи</div>
</div>'''
LOGR = [('Слишком быстро', 'форма заполнена за доли секунды'), ('Заполнено скрытое поле', 'человек его не видит'), ('Ссылка и нет русских букв', 'типичный рекламный спам'), ('Превышен лимит', 'много отправок с одного адреса')]
logr = ''.join(f'<li class="s"><em>{I["warn"]}Спам</em><span>{a}</span><small>{b}</small></li>' for a, b in LOGR) + f'<li class="o"><em>{I["check"]}Заявка</em><span>Прошла все проверки</span><small>ушла на почту владельцу</small></li>'
reg('services/spam-protection', {
    'crumb': 'Защита от спама и ботов', 'about': 'защитой от спама', 'kicker': 'Защита сайта от спама и ботов',
    'h1': 'Спам в заявках можно убрать <em>без капчи и без плагинов.</em>',
    'lead': 'Форма продолжает принимать заявки от людей, а боты получают обычное подтверждение и не доходят до вашей почты. Всё отсеянное сохраняется в журнале.',
    'btn': 'Настроить защиту', 'btn2': ('Как это работает', '#how'), 'art': SP_ART, 'cls': 'sp',
    'consult': ('Покажите, <em>откуда приходит спам.</em>', 'Посмотрим журнал или примеры заявок и предложим настройку защиты.'),
    'blocks': [
        sec(k('Откуда приходит спам') + cards([('mail', 'Заявки из форм', 'Боты массово заполняют формы и отправляют рекламу.'), ('chat', 'Комментарии и отзывы', 'Спам-сообщения и ссылки под статьями и товарами.'),
                                               ('useradd', 'Фальшивые регистрации', 'Ненужные аккаунты для рассылок и поиска уязвимостей.'), ('target', 'Подбор паролей и сканеры', 'Попытки входа в админку и поиск уязвимостей.')], 'gn-4'), first=True),
        sec(k('Защита в несколько слоёв') + cards([('sprout', 'Скрытое поле', 'Человек его не видит, бот заполняет — и отсеивается.'), ('timer', 'Время заполнения', 'Слишком быстрая отправка — признак программы.'),
                                                  ('shield', 'Одноразовый токен', 'Ключ формы с сервера, который сложно подделать.'), ('layers', 'Лимиты по адресу', 'Ограничиваем частоту отправок с одного IP.'),
                                                  ('filter', 'Проверка текста', 'Ссылки, чужой алфавит и известные шаблоны рассылок.'), ('code', 'Старые обработчики', 'Отключаем забытые скрипты приёма форм, которые находят боты.')])),
        sec(f'''<div class="gn-two" id="how"><div>{k("Капча не всегда решает проблему")}<div class="sp-cap"><div class="sp-robot"><i></i>Я не робот{I["refresh"]}</div>
  <ul><li>{I["x"]}Отвлекает и раздражает клиентов</li><li>{I["x"]}Иногда не срабатывает у реальных людей</li><li>{I["x"]}Современные боты умеют её обходить</li></ul></div>
  <div class="sv-card sp-our"><b>{I["check"]}Наш подход — <em>невидимая проверка</em></b><ul><li>{I["check"]}Человек просто заполняет форму</li><li>{I["check"]}Проверки работают на сервере</li><li>{I["check"]}Боты отсеиваются без лишних шагов</li><li>{I["check"]}Заявки от людей проходят как обычно</li></ul></div></div>
  <div>{k("Что видно в журнале")}<ul class="sp-log">{logr}</ul><p class="tl-note">На сайте ОММАТЕХ так отсекаются заявки со ссылкой и без русских букв. У галереи HelvetArt удалили 7 251 спам-сообщение и поставили защиту. <a href="/cases/helvetart-influencegallery/">Кейс →</a></p></div></div>'''),
        sec(f'''<div class="gn-two"><div>{k("Отдельная защита входа в админку")}<div class="sp-adm"><div class="sp-login">{I["wp"]}<i>{I["user"]}Логин</i><i>{I["lock"]}Пароль</i><span>Войти</span></div>
  <ul>{"".join(f"<li>{I['check']}{x}</li>" for x in ("Лимит попыток входа: например, 5 за 10 минут — и бан адреса на сутки", "Логин администратора нигде не виден на сайте", "Одинаковая ошибка входа — подбор не узнаёт, верен ли логин", "Сканеры и подбор получают отказ сервера 403"))}</ul></div></div>
  <div>{k("Что важно знать")}<ul class="sa-get">{"".join(f"<li>{I[i]}<p><b>{t}</b> {d}</p></li>" for i, t, d in (("user", "Спам, написанный руками, тоже бывает.", "Его не блокируем вслепую, но при необходимости добавляем фильтры."), ("gear", "Боты меняются.", "Смотрим журнал и при необходимости добавляем правила."), ("mail", "Доставка писем — отдельная задача.", "SPF, DKIM и DMARC настраиваем отдельно, чтобы заявки не уходили в спам.")))}</ul></div></div>'''),
        sec(k('Как проходит работа') + steps([('Анализ форм', 'Как устроены формы и откуда приходит спам'), ('Настройка защиты', 'Скрытое поле, время, токен, лимиты, фильтры'),
                                               ('Запуск и журнал', 'Причины отсева видно в журнале'), ('Поддержка', 'Смотрим результат и усиливаем правила')])),
    ]})

# ───────────────────────── Перенос сайта ─────────────────────────
MG_ART = f'''<div class="mg-art">
  <div class="mg-n"><span class="ds-tag">Текущий хостинг<br><small>сайт работает</small></span><div class="mg-srv">{I["server"]}<div class="mg-scr"><img src="/assets/cases/vellum.jpg" alt="">{I["check"]}</div></div></div>
  <i class="bk-ar"></i>
  <div class="mg-n"><span class="ds-tag">Новый хостинг<br><small>копия проверена</small></span><div class="mg-srv">{I["server"]}<div class="mg-scr"><img src="/assets/cases/vellum.jpg" alt="">{I["check"]}</div></div></div>
  <i class="bk-ar"></i>
  <div class="mg-dns">{I["globe"]}<b>Переключение домена</b>{I["check"]}</div>
</div>'''
reg('services/site-migration', {
    'crumb': 'Перенос сайта', 'about': 'переносом сайта', 'kicker': 'Перенос сайта на другой хостинг или VPS',
    'h1': 'Переезд сайта, <em>который никто не заметит.</em>',
    'lead': 'Сайт продолжает работать на старом месте, пока мы поднимаем и проверяем его на новом. Домен переключаем последним, когда всё уже открывается.',
    'btn': 'Перенести сайт', 'btn2': ('Примеры переноса', '#cases'), 'art': MG_ART, 'cls': 'mg',
    'consult': ('Расскажите, <em>куда нужно переехать.</em>', 'Оценим проект, подготовим план переноса и подскажем подходящий вариант.'),
    'blocks': [
        sec(k('Почему переезд проходит незаметно') + cards([('db', 'Копируем всё содержимое', 'Файлы сайта и базу без потери данных.'), ('code', 'Проверяем окружение', 'Версия PHP, расширения и работа почты.'),
                                                           ('net', 'Готовим DNS заранее', 'Записи настроены и проверены до переключения.'), ('globe', 'Домен — последним', 'Меняем запись только после полной проверки.')], 'gn-4'), first=True),
        sec(k('Как мы переносим сайт') + steps([('Резервная копия', 'Файлы и база, чтобы всегда можно было вернуться'), ('Новый хостинг', 'PHP, база, почта, записи домена'),
                                                 ('Проверка', 'Копия на новом месте: страницы, формы, заявки, админка'), ('Подготовка DNS', 'A, AAAA, MX и другие записи'),
                                                 ('Домен и SSL', 'Переключаем и проверяем сертификат'), ('Неделя наблюдения', 'Следим за сайтом, почтой и сервером')])),
        sec(k('Что важно проверить при переезде') + cards([('code', 'Совместимость PHP', 'Версия и расширения под вашу CMS и плагины.'), ('globe', 'DNS и IPv6', 'Записи A/AAAA, CNAME, MX — до и после.'),
                                                          ('lock', 'SSL-сертификат', 'Выпуск и перенаправление с http на https.'), ('mail', 'Почта: MX, SPF, DKIM', 'Чтобы письма не попадали в спам.'),
                                                          ('cal', 'Задачи cron', 'Импорты, рассылки, обновления по расписанию.'), ('swap', 'Редиректы и адреса', 'Все важные страницы открываются как раньше.')])),
        sec(k('Примеры переноса') + cases([
            ('vellum', 'vellum', 'Vellum', 'Перенос галереи: новые DNS и SSL, 1 199 ссылок http → https, после переключения проверены 1 322 адреса и админка.'),
            ('ommatech', 'ommatech', 'ОММАТЕХ', 'Каталог на 33 325 товаров перенесли на чистый 1С-Битрикс: 98% адресов из Яндекса открываются как раньше.'),
            ('electricbrakes', 'electricbrakes', 'Электротормоз', 'Новый сайт на месте старого: из 315 адресов 311 открываются как раньше, 4 ведут на новые через 301.')]), id_='cases'),
        sec(f'''<div class="ph-cta op-yours mg-own">{I["shield"]}<div><h3>Сайт и сервер <em>оформлены на вас.</em></h3><p>Мы не «забираем» проект: хостинг или сервер, домен и доступы принадлежат вам.</p></div>
  <ul>{"".join(f"<li>{I[i]}<b>{t}</b><span>{d}</span></li>" for i, t, d in (("user", "Аккаунт на ваше имя", "Вы — владелец хостинга"), ("key", "Полные доступы", "Передаём логины и настройки"), ("db", "Ваши данные", "Файлы и база у вас")))}</ul></div>'''),
        sec(k('Честно об ограничениях') + limits([('bug', 'Вредоносный код не исчезнет.', 'Если на сайте есть вирус, он переедет вместе с сайтом — сначала проверка и чистка.'),
                                                 ('clock', 'Иногда нужен короткий простой.', 'Если базу нельзя выгрузить на лету, нужен небольшой перерыв.'),
                                                 ('warn', 'Нет доступа или копии?', 'Это уже восстановление — сначала возвращаем данные, потом переносим.')])),
    ]})


CSS = r"""
/* ── общие блоки страниц gen_pages (12.12) ── */
.gn-art{height:440px}
.gn-ccs{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.gn-cc .gn-cc-h{display:flex;gap:12px;align-items:center;margin-bottom:12px}.gn-cc .gn-cc-h svg{width:34px!important;height:34px!important;margin:0!important;flex:none;color:var(--g)}.gn-cc .gn-cc-h b{font-size:18px!important;margin:0!important}
.gn-cc ul{list-style:none;margin:0;padding:0;display:grid;gap:6px}.gn-cc li{display:flex;gap:8px;font-size:14px;line-height:1.4;color:var(--ink2)}.gn-cc li svg{width:16px!important;height:16px!important;flex:none;margin:2px 0 0!important;color:var(--g3)}
.gn-two{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:start}
.gn-steps{grid-template-columns:repeat(var(--n),1fr)!important}
.gn-4{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.gn-5{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}
.gn-4>*,.gn-5>*,.gn-ccs>*,.gn-two>*{min-width:0}
.gn-cases{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.gn-case{position:relative;display:grid;grid-template-columns:44% 1fr;gap:16px;align-items:center;padding:14px 50px 14px 14px;border-radius:18px;background:#fbfcfb;border:1px solid var(--line);box-shadow:0 18px 36px -28px rgba(20,40,30,.45);color:var(--ink)!important;text-decoration:none!important}
.gn-case-i{border-radius:10px;overflow:hidden;aspect-ratio:16/10;border:5px solid #1b211e}.gn-case-i img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}
.gn-case b{font-size:18px}.gn-case p{margin:6px 0 0;font-size:14px;line-height:1.45;color:var(--ink2)}.gn-case .sv-go{position:absolute;right:14px;bottom:14px}
.gn-lim{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border-radius:18px;background:#fbf6e9;border:1px solid #efe3c4;padding:18px 0}
.gn-lim>div{display:flex;gap:14px;padding:4px 22px;border-left:1px solid #ecdfbd}.gn-lim>div:first-child{border:0}.gn-lim svg{width:34px;height:34px;flex:none;color:#b07d1a}
.gn-lim p{margin:0;font-size:14px;line-height:1.45;color:var(--ink2)}.gn-lim b{display:block;color:var(--ink);font-size:15.5px;margin-bottom:4px}
.ds-tag{position:absolute;z-index:4;padding:6px 14px;border-radius:12px;background:#fff;font-size:14px;font-weight:600;box-shadow:0 10px 24px -12px rgba(0,0,0,.4);white-space:nowrap}.ds-tag.g{background:var(--g2);color:#fff}.ds-tag small{font-weight:400;color:var(--mute)}
/* SEO-аудит */
.sa-scr{position:absolute;inset:4% 0 8% 4%;display:grid;grid-template-columns:1fr 1fr .9fr;grid-template-rows:auto 1fr;gap:10px;padding:14px;border-radius:16px;background:#fbfcfb;border:10px solid #1b211e;box-shadow:0 34px 60px -30px rgba(0,0,0,.6);font-size:11px}
.sa-col b,.sa-map b,.sa-log b{display:block;font-size:13px;margin-bottom:6px}.sa-col ul{list-style:none;margin:0;padding:0;display:grid;gap:4px}
.sa-col li{display:flex;gap:6px;align-items:center}.sa-col li i{width:6px;height:6px;border-radius:50%;background:var(--g3)}.sa-col li span{flex:1;color:var(--ink2)}
.sa-col em{font-style:normal;font-weight:700}.sa-col .c2{color:var(--g)}.sa-col .c3{color:#b07d1a}.sa-col .c4{color:#c0392b}
.sa-map{grid-row:span 2;border-left:1px solid var(--line);padding-left:10px}.sa-map svg{width:100%;margin:4px 0 8px}.sa-map p{display:flex;gap:6px;align-items:center;margin:0 0 5px;font-weight:600}.sa-map p svg{width:14px;margin:0;color:var(--g3)}.sa-map p.w svg{color:#d39b1e}
.sa-log{grid-column:span 2}.sa-log code{display:block;font-size:10.5px;line-height:1.6;color:var(--ink2);white-space:pre}
.sa-finds{list-style:none;margin:0;padding:0;display:grid;gap:6px}
.sa-finds li{display:grid;grid-template-columns:22px 170px 1fr;gap:10px;align-items:center;padding:9px 12px;border-radius:12px;background:#fdf0ef}.sa-finds li>svg{width:20px;height:20px;color:#c0392b}
.sa-finds li.ok{background:#eef7ec}.sa-finds li.ok>svg{color:var(--g3)}.sa-finds b{font-size:14px}.sa-finds code{display:block;font-size:12.5px;font-weight:600;color:var(--ink)}.sa-finds small{display:block;font-size:12px;color:var(--mute)}
.sa-get{list-style:none;margin:10px 0 0;padding:16px 18px;border-radius:16px;background:linear-gradient(120deg,#eef7ec,#fbfcfb);display:grid;gap:10px}
.sa-get li{display:flex;gap:12px;align-items:flex-start}.sa-get svg{width:22px;height:22px;flex:none;color:var(--g)}.sa-get p{margin:0;font-size:14px;line-height:1.45;color:var(--ink2)}.sa-get b{color:var(--ink)}
.sa .gn-steps{margin-bottom:26px}.sa .gn-steps li b{font-size:14px}.sa .gn-steps li span{font-size:12.5px}
/* Дизайн */
.ds-art{position:absolute;inset:0}
.ds-w{position:absolute;border-radius:14px;background:#fff;border:1px solid var(--line);box-shadow:0 30px 60px -30px rgba(0,0,0,.5);overflow:visible}
.ds-w .ds-tag,.ds-ph .ds-tag{top:-14px;left:16px}
.ds-a{left:0;top:18%;width:34%;height:46%;transform:rotate(-4deg);padding:28px 14px 14px}
.ds-wire{display:grid;gap:8px}.ds-wire i{height:10px;border-radius:4px;background:#e6ebe7}.ds-wire i.b{height:60px;background:repeating-linear-gradient(45deg,#eef2ef 0 6px,#e2e8e3 6px 12px)}.ds-wire i.s{width:60%}
.ds-b{left:26%;top:6%;width:56%;aspect-ratio:16/10;padding:8px}.ds-b img{width:100%;height:100%;object-fit:cover;object-position:top;border-radius:8px;display:block}
.ds-ph{position:absolute;right:0;top:20%;width:21%;aspect-ratio:9/19;border-radius:22px;border:7px solid #1b211e;background:#1b211e;box-shadow:0 30px 60px -24px rgba(0,0,0,.6)}
.ds-ph img{width:100%;height:100%;object-fit:cover;object-position:top;border-radius:15px;display:block}.ds-ph .ds-tag{left:auto;right:-6px;top:-20px}
.ds-sense{display:grid;grid-template-columns:auto 1.4fr repeat(4,auto);gap:26px;align-items:center;padding:22px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.ds-q{margin:0;font-family:var(--serif,'Cormorant Garamond',serif);font-style:italic;font-size:34px;line-height:1.05;padding-left:18px;border-left:3px solid var(--g)}
.ds-sense>p:not(.ds-q){margin:0;font-size:14.5px;line-height:1.5;color:var(--ink2)}.ds-sense span{display:flex;flex-direction:column;gap:6px;font-size:13px;font-weight:600;max-width:110px}.ds-sense span svg{width:30px;height:30px;color:var(--g)}
.ds-exs{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.ds-ex{position:relative;display:block;height:220px;border-radius:18px;overflow:hidden;color:#fff!important;text-decoration:none!important;box-shadow:0 22px 44px -28px rgba(0,0,0,.6)}
.ds-ex img{width:100%;height:100%;object-fit:cover;object-position:top;display:block;transition:transform .5s}.ds-ex:hover img{transform:scale(1.04)}
.ds-ex>div{position:absolute;inset:auto 0 0;padding:40px 18px 18px;background:linear-gradient(0deg,rgba(10,16,12,.88),rgba(10,16,12,0))}
.ds-ex b{display:block;font-family:var(--serif,'Cormorant Garamond',serif);font-size:28px;font-weight:600;line-height:1}.ds-ex span{display:block;font-size:13.5px;margin-top:6px;opacity:.9;max-width:80%}.ds-ex .sv-go{position:absolute;right:16px;bottom:16px}
.ds-fig{grid-template-columns:.8fr 1.6fr;align-items:center}
.ds-five{display:grid;grid-template-columns:.7fr 2fr;gap:30px;align-items:end}
.ds-scr{display:flex;gap:16px;align-items:flex-end;justify-content:space-between}.ds-scr figure{margin:0;text-align:center}
.ds-scr figure>div{border:6px solid #1b211e;border-radius:12px;overflow:hidden;background:#1b211e;box-shadow:0 20px 40px -24px rgba(0,0,0,.6)}.ds-scr img{display:block;width:100%;height:100%;object-fit:cover;object-position:top}
.ds-p1>div{width:58px;height:116px}.ds-p2>div{width:66px;height:132px}.ds-t>div{width:120px;height:150px}.ds-l>div{width:170px;height:110px}.ds-d>div{width:220px;height:140px}
.ds-scr figcaption{font-size:13px;font-weight:600;margin-top:8px;color:var(--ink2)}
.ds-det{display:grid;grid-template-columns:.6fr 2.4fr;gap:24px;align-items:center}
/* Резервные копии */
.bk-art{position:absolute;inset:0;display:flex;align-items:center;gap:6px;padding-top:30px}
.bk-n{position:relative;flex:1;display:flex;justify-content:center}.bk-n .ds-tag{top:-34px;left:50%;transform:translateX(-50%);white-space:normal;text-align:center;width:max-content;max-width:150px}
.bk-lap{width:100%;aspect-ratio:16/10;border:7px solid #1b211e;border-radius:10px;overflow:hidden;box-shadow:0 26px 50px -26px rgba(0,0,0,.6)}.bk-lap img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}
.bk-box{width:120px;height:120px;border-radius:18px;display:grid;place-items:center;background:linear-gradient(160deg,rgba(63,179,74,.25),rgba(63,179,74,.08));border:2px solid rgba(63,179,74,.6);box-shadow:0 0 40px rgba(63,179,74,.35)}.bk-box svg{width:56px;height:56px;color:#fff;filter:drop-shadow(0 2px 4px rgba(0,0,0,.4))}
.bk-srv{position:relative;width:130px;height:160px;border-radius:16px;display:grid;place-items:center;background:linear-gradient(160deg,#2a312d,#151a17);box-shadow:0 30px 50px -24px rgba(0,0,0,.6)}.bk-srv>svg{width:70px;height:70px;color:#8fd697}
.bk-srv em{position:absolute;right:-14px;bottom:-14px;width:54px;height:54px;border-radius:50%;background:var(--g2);display:grid;place-items:center}.bk-srv em svg{width:30px;height:30px;color:#fff}
.bk-ar{flex:none;width:34px;height:4px;border-radius:2px;background:var(--g2);position:relative}.bk-ar::after{content:"";position:absolute;right:-2px;top:-5px;border:7px solid transparent;border-left-color:var(--g2);border-right:0}
.bk-note{position:absolute;right:0;bottom:6%;display:flex;gap:10px;align-items:center;padding:12px 16px;border-radius:14px;background:rgba(255,255,255,.96);font-weight:600;font-size:14px;box-shadow:0 20px 40px -20px rgba(0,0,0,.45)}.bk-note svg{width:28px;height:28px;color:var(--g)}
.bk-vs .sv-card{display:block}.bk-vs .sv-card>svg{width:30px!important;height:30px!important}.bk-vs ul{list-style:none;margin:10px 0 0;padding:0;display:grid;gap:7px}.bk-vs li{display:flex;gap:8px;font-size:14.5px;color:var(--ink2)}.bk-vs li svg{width:16px;height:16px;flex:none;margin-top:3px}
.bk-vs .bad{background:linear-gradient(120deg,#fdf0ef,#fbfcfb)}.bk-vs .bad>svg,.bk-vs .bad li svg{color:#c0392b}.bk-vs .good{background:linear-gradient(120deg,#eef7ec,#fbfcfb)}.bk-vs .good li svg{color:var(--g3)}
.bk-321{display:grid;grid-template-columns:.8fr 1fr 1fr 1fr;align-items:center;padding:18px 22px;border-radius:18px;background:#fbfcfb;border:1px solid var(--line)}
.bk-321>p{margin:0;font-size:14px;color:var(--ink2)}.bk-321>p b{display:block;font-size:22px;color:var(--ink)}
.bk-321>div{display:flex;gap:12px;align-items:center;padding:0 18px;border-left:1px solid var(--line)}.bk-321 svg{width:32px;height:32px;color:var(--g);flex:none}.bk-321 strong{font-size:46px;color:var(--g2);line-height:1}
.bk-321 span{font-size:12.5px;color:var(--mute)}.bk-321 span b{display:block;font-size:15px;color:var(--ink)}
.bk-tg{display:flex;gap:12px;align-items:center;margin-top:16px;padding:14px 18px;border-radius:14px;background:linear-gradient(90deg,#eef7ec,#fbfcfb);font-size:14.5px;color:var(--ink2)}.bk-tg svg{width:28px;height:28px;color:var(--g);flex:none}.bk-tg b{color:var(--ink)}
.bk-rest{align-items:center}.bk-rest-i{min-height:280px;border-radius:20px;display:grid;place-items:center;background:linear-gradient(180deg,rgba(233,240,242,.2),rgba(200,220,205,.5)),url(/nx/img/mountains.svg) center bottom/700px auto no-repeat,linear-gradient(180deg,#dfe9ee,#cfe3d2)}
.bk-chk{padding:20px 24px;border-radius:16px;background:linear-gradient(160deg,#2f8a3a,#1f6a2a);color:#fff;box-shadow:0 22px 40px -20px rgba(0,0,0,.5)}.bk-chk b{display:block;font-size:18px;margin-bottom:10px}.bk-chk p{display:flex;gap:8px;align-items:center;margin:6px 0 0}.bk-chk svg{width:18px;height:18px}
.bk-rest .ph-cta{margin-top:16px}
/* Спам */
.sp-art{position:absolute;inset:0}
.sp-form{position:absolute;left:0;top:10%;width:38%;padding:18px;border-radius:16px;background:#fff;border:8px solid #1b211e;box-shadow:0 30px 60px -30px rgba(0,0,0,.6);display:grid;gap:8px;font-size:12px}
.sp-form b{font-size:15px;margin-bottom:4px}.sp-form i{display:flex;gap:6px;align-items:center;font-style:normal;padding:7px 9px;border-radius:8px;border:1px solid var(--line);color:var(--mute)}.sp-form i svg{width:14px;height:14px}.sp-form i.t{padding-bottom:22px}
.sp-form span{margin-top:4px;padding:9px;border-radius:8px;background:var(--g2);color:#fff;text-align:center;font-weight:600}
.sp-bots{position:absolute;left:41%;top:24%;display:grid;gap:14px}.sp-bots svg{width:38px;height:38px;padding:6px;border-radius:10px;background:#fff;color:var(--ink2);box-shadow:0 10px 20px -10px rgba(0,0,0,.4)}
.sp-cube{position:absolute;left:52%;top:30%;width:96px;height:96px;border-radius:20px;display:grid;place-items:center;background:linear-gradient(160deg,rgba(63,179,74,.3),rgba(63,179,74,.1));border:2px solid rgba(63,179,74,.7);box-shadow:0 0 40px rgba(63,179,74,.45)}.sp-cube svg{width:48px;height:48px;color:var(--g)}
.sp-out{position:absolute;right:0;top:16%;width:32%;display:grid;gap:14px}.sp-out p{display:flex;gap:10px;align-items:center;margin:0;padding:12px 14px;border-radius:14px;background:rgba(255,255,255,.96);box-shadow:0 18px 36px -18px rgba(0,0,0,.45);font-size:13px}
.sp-out p>svg{width:26px;height:26px;flex:none;color:var(--ink2)}.sp-out p.ok>svg:last-child{color:var(--g3)}.sp-out span{flex:1}.sp-out b{display:block;font-size:14px}
.sp-badge{position:absolute;left:24%;top:2%;display:flex;gap:8px;align-items:center;padding:8px 14px;border-radius:12px;background:#fff;font-weight:600;font-size:13.5px;box-shadow:0 14px 30px -14px rgba(0,0,0,.4)}.sp-badge svg{width:24px;height:24px;color:#fff;background:var(--g2);border-radius:50%;padding:4px}
.sp-cap{display:grid;grid-template-columns:1fr;gap:12px;padding:16px;border-radius:16px;background:#fbfcfb;border:1px solid var(--line);margin-bottom:14px}
.sp-robot{display:flex;gap:12px;align-items:center;padding:14px;border-radius:10px;border:1px solid var(--line);background:#fff;font-weight:600}.sp-robot i{width:24px;height:24px;border:2px solid #b8c2bb;border-radius:4px}.sp-robot svg{margin-left:auto;width:28px;height:28px;color:#4a8fd6}
.sp-cap ul,.sp-our ul{list-style:none;margin:0;padding:0;display:grid;gap:7px}.sp-cap li,.sp-our li{display:flex;gap:8px;font-size:14px;color:var(--ink2)}.sp-cap li svg{width:16px;height:16px;color:#9aa49d;flex:none;margin-top:2px}
.sp-our{background:linear-gradient(120deg,#eef7ec,#fbfcfb)!important;display:block!important}.sp-our>b{display:flex!important;gap:10px;align-items:center;font-size:18px!important;margin-bottom:12px!important}.sp-our>b svg{width:30px;height:30px;color:#fff;background:var(--g2);border-radius:50%;padding:5px;flex:none}.sp-our em{color:var(--g)}
.sp-our li svg{width:16px;height:16px;color:var(--g3);flex:none;margin-top:2px}
.sp-log{list-style:none;margin:0;padding:12px;border-radius:16px;background:#fbfcfb;border:1px solid var(--line);display:grid;gap:6px}
.sp-log li{display:grid;grid-template-columns:96px 1fr;gap:2px 12px;align-items:center;padding:10px 12px;border-radius:10px;background:#fdf0ef}.sp-log li.o{background:#eef7ec}
.sp-log em{grid-row:span 2;display:flex;gap:6px;align-items:center;font-style:normal;font-weight:700;color:#c0392b}.sp-log li.o em{color:var(--g)}.sp-log em svg{width:18px;height:18px}
.sp-log span{font-weight:600;font-size:14px}.sp-log small{font-size:12.5px;color:var(--mute)}
.sp-adm{display:grid;grid-template-columns:.9fr 1.1fr;gap:20px;align-items:center}
.sp-login{display:grid;gap:8px;padding:20px;border-radius:14px;background:#1f2a24;border:8px solid #111613;color:#fff;box-shadow:0 26px 50px -26px rgba(0,0,0,.6)}.sp-login>svg{width:40px;height:40px;margin:0 auto 4px}
.sp-login i{display:flex;gap:6px;align-items:center;font-style:normal;font-size:12px;padding:8px;border-radius:7px;background:#f4f6f5;color:#6b756f}.sp-login i svg{width:14px;height:14px}.sp-login span{padding:8px;border-radius:7px;background:var(--g2);text-align:center;font-weight:600;font-size:13px}
.sp-adm ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}.sp-adm li{display:flex;gap:10px;font-size:14px;line-height:1.45;color:var(--ink2)}.sp-adm li svg{width:18px;height:18px;flex:none;color:var(--g3);margin-top:2px}
/* Перенос */
.mg-art{position:absolute;inset:0;display:flex;align-items:center;gap:8px;padding-top:40px}
.mg-n{position:relative;flex:1}.mg-n .ds-tag{top:-58px;left:50%;transform:translateX(-50%);text-align:center}
.mg-srv{position:relative;height:200px;border-radius:16px;background:linear-gradient(160deg,#2a312d,#151a17);box-shadow:0 30px 50px -24px rgba(0,0,0,.6)}.mg-srv>svg{position:absolute;left:12px;top:12px;width:40px;height:40px;color:#8fd697}
.mg-scr{position:absolute;right:-14px;bottom:18px;width:80%;aspect-ratio:16/10;border:5px solid #1b211e;border-radius:8px;overflow:visible;background:#1b211e}.mg-scr img{width:100%;height:100%;object-fit:cover;object-position:top;display:block;border-radius:4px}
.mg-scr svg{position:absolute;right:-12px;bottom:-12px;width:34px;height:34px;padding:6px;border-radius:50%;background:var(--g2);color:#fff}
.mg-dns{flex:.7;display:flex;flex-direction:column;align-items:center;gap:8px;padding:18px 12px;border-radius:16px;background:#fff;box-shadow:0 22px 40px -20px rgba(0,0,0,.45);text-align:center;font-size:14px}.mg-dns svg{width:40px;height:40px;color:var(--g)}.mg-dns svg:last-child{width:26px;height:26px;color:#fff;background:var(--g2);border-radius:50%;padding:5px}
.mg-own{display:grid!important;grid-template-columns:auto 1.2fr 1.6fr;gap:20px;align-items:center}
.mg-own ul{list-style:none;margin:0;padding:0 0 0 20px;border-left:1px solid var(--line);display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.mg-own li{display:grid;grid-template-columns:auto 1fr;gap:2px 10px}.mg-own li svg{grid-row:span 2;width:28px!important;height:28px!important;color:var(--g)}.mg-own li b{font-size:14px}.mg-own li span{font-size:12.5px;color:var(--mute)}
@media (max-width:1180px){.gn-ccs,.gn-cases,.ds-exs{grid-template-columns:1fr 1fr}.gn-5{grid-template-columns:repeat(3,1fr)}.gn-steps{grid-template-columns:repeat(3,1fr)!important;row-gap:18px}.gn-steps li::after{display:none}
 .gn-two,.ds-fig,.ds-five,.ds-det,.sp-adm{grid-template-columns:1fr}.ds-sense{grid-template-columns:1fr 1fr 1fr 1fr}.ds-q,.ds-sense>p:not(.ds-q){grid-column:span 4}.ds-scr{overflow-x:auto}
 .bk-321{grid-template-columns:1fr 1fr;row-gap:16px}.bk-321>div:nth-child(3){border:0}.mg-own{grid-template-columns:auto 1fr}.mg-own ul{grid-column:span 2;border:0;padding:0}}
@media (max-width:1000px){.gn-4{grid-template-columns:1fr 1fr}.gn-lim{grid-template-columns:1fr;gap:16px}.gn-lim>div{border:0}.gn-cases{grid-template-columns:1fr}}
@media (max-width:640px){.gn-art{height:320px}.gn-ccs,.ds-exs,.gn-4,.gn-5{grid-template-columns:1fr}.gn-steps{grid-template-columns:1fr!important}
 .sa-scr{grid-template-columns:1fr 1fr;border-width:6px;padding:8px;font-size:9.5px}.sa-map{display:none}.sa-log code{font-size:9px}.sa-finds li{grid-template-columns:20px 1fr}.sa-finds li span{grid-column:2}
 .ds-sense{grid-template-columns:1fr 1fr}.ds-q,.ds-sense>p:not(.ds-q){grid-column:span 2}.ds-q{font-size:28px}
 .bk-321{grid-template-columns:1fr}.bk-321>div{border:0;padding:0}.bk-box{width:70px;height:70px}.bk-box svg{width:34px;height:34px}.bk-srv{width:80px;height:100px}.bk-srv>svg{width:40px;height:40px}.bk-n .ds-tag{font-size:11px;padding:4px 8px;top:-30px}.bk-ar{width:14px}.bk-note{font-size:12px}
 .sp-form{width:46%;padding:10px;font-size:10px;border-width:5px}.sp-bots{display:none}.sp-cube{left:48%;width:60px;height:60px;top:34%}.sp-cube svg{width:30px;height:30px}.sp-out{width:36%}.sp-out p{padding:8px;font-size:10px}.sp-out p>svg{display:none}.sp-out b{font-size:11px}.sp-badge{left:8%;font-size:11px}
 .mg-srv{height:120px}.mg-n .ds-tag{font-size:10.5px;padding:4px 7px;top:-50px}.mg-dns{padding:10px 6px;font-size:11px}.mg-dns svg{width:26px;height:26px}.mg-own{grid-template-columns:1fr}.mg-own ul{grid-column:auto;grid-template-columns:1fr}
 .ds-a{display:none}.ds-b{left:0;width:72%}.ds-ph{width:28%}.gn-case{grid-template-columns:1fr;padding:14px}}
"""


# ───────────────────────── /vosstanovlenie-sajta/ (Ник 12.12, макет «Восстанавливаем сайты, даже когда копий уже нет») ─────────────────────────
import re as _re
RS_CASES = [('vellum', 'vellum-demo', 'Vellum', ['Объём: 23 → 5,3 ГБ', '1 215 работ в каталоге', 'Отдача 0,09 с вместо 1,2 с', '990 адресов с 301']),
            ('ommatech', 'ommatech', 'ОММАТЕХ', ['33 325 товаров в каталоге', '9 883 из 10 116 старых адресов — родные страницы', '98% адресов из Яндекса открываются как раньше']),
            ('svoimirzvetov', 'svoimirzvetov', 'Свой мир цветов', ['638 товаров из 703 снимков веб-архива', '43 раздела каталога']),
            ('tkanimix', 'tkanimix-demo', 'ТканиМикс', ['Сайт вернулся после атаки на хостинг', 'Страница из кэша 0,04 с вместо 0,5–0,9 с']),
            ('kriston', 'kriston', 'Кристон', ['Сайт на MODX без базы данных', '2 часа от «не вернуть» до рабочего сайта']),
            ('teplokabel', 'teplokabel', 'Теплокабель', ['Сайт из веб-архива за несколько часов', 'Прежние адреса, заголовки и тексты'])]


# 19.12 (Ник: страница в МПК у Яндекса — «добавь 4–5 тысяч уникального полезного текста»). Цифры — из статей журнала и src/cases.mjs.
RS_TXT = '''<div class="rs-txt">
<div class="rs-txt-b"><h2 class="sv-h2 rs-h2">Что на самом деле лежит в веб-архиве</h2>
<p>Многие открывают свой сайт на web.archive.org, видят разъехавшееся меню и картинки поверх текста и решают, что спасать нечего. Обычно это не так. Архив сохраняет файлы оформления отдельно от страниц и часто не отдаёт их с первого раза, а <strong>тексты, заголовки и адреса страниц при этом на месте</strong>. Недостающие стили мы ищем в снимках за другие даты, а то, чего нет нигде, пишем заново.</p>
<p>В ноябре мы проверили в архиве 454 сайта, которые так и не вернулись после сбоя хостинга. У 258 из них нашлось больше десяти страниц, то есть копия, из которой можно собрать сайт. Обычно это <strong>около 449 страниц и 180 картинок</strong>. Цифры показывают и слабое место: картинок почти всегда меньше, чем страниц. У одного магазина автотоваров в архиве было около 2 700 страниц и всего 161 картинка, описания товаров сохранились, а фотографии нет. Поэтому до начала работ мы <strong>считаем не только страницы, но и фото</strong>, и говорим, каких не хватает.</p></div>
<div class="rs-txt-b"><h2 class="sv-h2 rs-h2">Что подготовить, пока мы смотрим сайт</h2>
<p>Для первой оценки хватит адреса сайта и пары слов о том, что случилось и когда. Дальше пригодится всё, что есть под рукой, даже если кажется мелочью. <strong>Старая копия годичной давности</strong> лучше, чем никакой: из неё берём базу товаров, а свежие тексты добираем из архива.</p>
<ul><li>Доступ к домену: личный кабинет регистратора или того, кто держит DNS. Без него сайт не переключить на новый сервер.</li>
<li>Любые копии и выгрузки: архив с хостинга, выгрузка товаров из 1С, прайс в Excel, папка с фотографиями.</li>
<li>Доступы к Яндекс Метрике и Вебмастеру, если они были. По ним видно, какие страницы приводили людей, и их проверяем первыми.</li>
<li>Куда раньше приходили заявки с сайта: почта, Telegram, CRM. Формы после восстановления должны отправлять туда же.</li></ul>
<p>Пароль от старого хостинга нужен, только если там что-то осталось. Если аккаунт удалён, работаем без него.</p></div>
<div class="rs-txt-b"><h2 class="sv-h2 rs-h2">Как не потерять поиск при восстановлении</h2>
<p>Для Яндекса и Google сайт складывается из адресов страниц. Если они поменялись, <strong>поисковик видит новый сайт</strong> и проверяет его заново, а это месяцы. Поэтому <strong>адреса оставляем прежними</strong>, вплоть до хвостов вроде <code>.html</code> и параметров. Там, где старый адрес сохранить нельзя, ставим постоянную переадресацию 301 на ближайшую по смыслу страницу. Заголовки, описания и тексты переносим как были, даже если хочется их улучшить: менять их лучше потом и по одной группе страниц.</p>
<p>Сверку делаем по списку: берём все адреса из архива и из Вебмастера и проверяем каждый на новом сайте. На каталоге ОММАТЕХ из 10 116 старых адресов <strong>9 883 открылись как родные страницы</strong>, остальные ведут переадресацией. После запуска отправляем карту сайта в Вебмастер и смотрим, какие страницы поисковик исключает. Позиции не обещаем, но так риск их потерять минимальный.</p></div>
<div class="rs-txt-b"><h2 class="sv-h2 rs-h2">Ошибки, которые всплывают после запуска</h2>
<p>Сайт открылся, и кажется, что всё готово. Но часть поломок видна только через неделю, когда владелец замечает, что заявок нет. Мы проверяем их до переключения домена.</p>
<ul><li><b>Форма молча не отправляется.</b> На одном восстановленном сайте скрытая галочка согласия была обязательной, и браузер блокировал отправку без всякого сообщения. <strong>Каждую форму мы отправляем сами</strong> и смотрим, дошло ли письмо.</li>
<li><b>Письма уходят в спам.</b> Отправляем их от домена сайта и с подписью DKIM, тогда почтовые сервисы им доверяют.</li>
<li><b>Ссылки на архив внутри страниц.</b> В снимках все адреса переписаны на web.archive.org. Пропущенная ссылка уводит посетителя в архив, поэтому после сборки ищем их по всему коду.</li>
<li><b>Нет замка в браузере.</b> Картинки, вставленные по старому адресу с http, ломают защищённое соединение. Переводим всё на https.</li>
<li><b>Сайт закрыт от поиска.</b> Временный адрес для показа мы закрываем от индексации, и эту настройку нельзя унести на боевой домен. Проверяем robots.txt и заголовки после переключения.</li>
<li><b>Не считает Метрика.</b> Счётчик возвращаем с прежним номером, чтобы статистика продолжилась, а не началась с нуля.</li></ul></div>
<div class="rs-txt-b"><h2 class="sv-h2 rs-h2">Чтобы не пришлось собирать сайт второй раз</h2>
<p>Самая частая причина, по которой к нам приходят, одна и та же: <strong>все копии лежали у того же хостинга</strong>, что и сайт. Когда он пропадает, пропадает всё сразу. После восстановления настраиваем копии в другом месте, вне основного хостинга и его аккаунта, и <strong>ставим сайт на слежение</strong>: если он перестанет открываться, вы узнаете об этом из Telegram раньше клиентов. Доступы к домену, хостингу и копиям остаются у вас.</p></div>
</div>'''


def restore(html):
    a, b = html.find('<main'), html.find('</main>')
    a = html.find('>', a) + 1
    main = html[a:b]
    h1 = _re.search(r'<h1>(.*?)</h1>', main, _re.S)
    faq = ''.join(_re.findall(r'<details.*?</details>', main[main.find('id="voprosy"'):], _re.S)).replace('<details open>', '<details>', 1)
    P = {'crumb': 'Восстановление сайта', 'kicker': 'Восстановление сайта',
         'h1': 'Восстанавливаем любые сайты, <em>даже когда копий уже нет.</em>',
         'lead': 'Хостинг закрылся, сервер удалили, сайт взломали или подрядчик пропал вместе с доступами. Не начинайте с нуля: вернём страницы, тексты, картинки и прежние адреса. Сначала бесплатно посмотрим, что сохранилось, и честно скажем, что получится.',
         'btn': 'Прислать адрес сайта', 'btn2': ('Посмотреть примеры', '#cases')}
    art = f'''<div class="rs-art">
  <div class="rs-dead"><div>{I["warn"]}<span>Сайт недоступен</span></div></div>
  <div class="rs-src"><span>Веб-архив</span><span>Кэш поисковиков</span><span>Сохранённые страницы</span></div>
  <svg class="rs-wave" viewBox="0 0 300 80"><path d="M5 60C70 70 90 10 150 30s90 20 140-20" fill="none" stroke="#3fb34a" stroke-width="5" stroke-linecap="round"/></svg>
  <div class="rs-ok"><div class="bk-lap"><img src="/assets/cases/ommatech.jpg" alt=""></div><p>Сайт восстановлен{I["check"]}</p></div>
</div>'''
    crumb_ = f'<nav class="sv-crumb" aria-label="Хлебные крошки"><a href="/" aria-label="Главная">{I["home"]}</a>›<a href="/">Главная</a>›<span>Восстановление сайта</span></nav>'
    hero_ = hero(P, art).replace(crumb(P), crumb_)
    stats = f'''<div class="rs-stats"><div>{I["layers"]}<b>10</b><span>восстановленных сайтов в кейсах</span></div><div>{I["bolt"]}<span><b>2–3 часа</b> — демо на временном адресе</span></div><div>{I["monitor"]}<span><b>Любая CMS</b> или самописный сайт</span></div></div>'''
    cs = ''
    for slug, img, name, pts in RS_CASES:
        li = ''.join(f'<li>{I["check"]}{x}</li>' for x in pts)
        cs += f'<a class="gn-case rs-case" href="/cases/{slug}/"><div class="gn-case-i"><img src="/assets/cases/{img}.jpg" alt="" loading="lazy"></div><div><b>{name}</b><ul>{li}</ul></div><span class="sv-go">{I["arrow"]}</span></a>'
    chips = ''.join(f'<span>{x}</span>' for x in ('WordPress', '1С-Битрикс', 'MODX', 'OpenCart', 'Shop-Script', 'Tilda', 'InSales', 'Самописные'))
    blocks = [
        sec(stats, first=True),
        sec('<h2 class="sv-h2 rs-h2">Когда к нам приходят</h2>' + cards([('cloud', 'Хостинг закрылся', 'Удалил сервер или аккаунт вместе с сайтом.'), ('shield', 'Сайт взломали', 'Вирусы, редиректы, чужая реклама, блокировка в поиске.'),
                                                       ('useradd', 'Подрядчик пропал', 'Доступов нет, а сайт перестал открываться.'), ('globe', 'Забыли продлить', 'Хостинг или домен — и всё удалили.'),
                                                       ('gear', 'Сломался после обновления', 'Движка, PHP или плагинов.'), ('db', 'Копий не осталось', 'И кажется, что остаётся делать сайт заново.')])),
        sec('<h2 class="sv-h2 rs-h2">Откуда возвращаем</h2>' + cards([('db', 'Резервная копия файлов и базы', 'От хостинга, подрядчика или ваша. Сайт возвращается целиком: админка, товары, пользователи.'),
                                                    ('monitor', 'Клон или кэш страниц', 'Если сайт ещё частично открывается или остался на старом сервере.'),
                                                    ('cloud', 'Веб-архив и кэш поисковиков', 'Страницы, тексты и картинки, даже когда копий нет ни у кого.'),
                                                    ('folder', 'Ваши материалы', 'Прайсы, выгрузки товаров, фото, тексты из документов и соцсетей.')], 'gn-4')),
        sec('<h2 class="sv-h2 rs-h2">Что получится в итоге</h2>' + cards([('refresh', 'Есть копия: возвращаем ваш движок', 'Разворачиваем сайт на родной CMS с админкой, заказами и пользователями. Обновляем движок и PHP, если старые версии уже не работают.'),
                                                        ('layers', 'Копии нет: собираем сайт по архиву', 'Те же страницы, тексты, адреса и внешний вид. Родную админку без копии вернуть нельзя — сайт собираем на лёгком движке или подключаем новую админку.'),
                                                        ('cart', 'Нужна админка или магазин: делаем новый', 'С корзиной, оплатой и доставкой. Переносим содержимое и каталог, сохраняем адреса страниц.')], 'rs-3c')
            + f'<div class="rs-chips"><b>Работаем с разными платформами:</b>{chips}</div>'),
        sec('<h2 class="sv-h2 rs-h2">Реальные восстановления</h2>' + f'<div class="gn-cases">{cs}</div><p class="tl-note"><a href="/cases/">Все кейсы →</a></p>', id_='cases'),
        sec('<h2 class="sv-h2 rs-h2">Что делаем вместе с восстановлением</h2>' + cards([('globe', 'Домен и https', 'Подключаем домен и сертификат.'), ('mail', 'Почта', 'Помогаем с почтой домена.'),
                                                                      ('page', 'Рабочие формы', 'Письма с заявок не попадают в спам.'), ('chart', 'Метрика и Вебмастер', 'Возвращаем счётчики и подтверждение.'),
                                                                      ('db', 'Копии и мониторинг', 'О следующем сбое узнаете раньше клиентов.'), ('shield', 'Согласия по 152-ФЗ', 'Политика обработки данных и формы согласия.')])),
        sec('<div class="rs-work"><div><h2 class="sv-h2 rs-h2">Как работаем</h2>' + steps([('Адрес сайта', 'Присылаете адрес и что случилось'), ('Смотрим бесплатно', 'Что сохранилось и как вернуть'),
                                                                                       ('Цена письменно', 'Цена и срок до начала работ'), ('Временный адрес', 'Показываем сайт — вы проверяете'),
                                                                                       ('Переключаем домен', 'Проверяем все адреса и формы')])
            + f'</div><div class="rs-promise">{I["shield"]}<p>Сначала бесплатно смотрим, что сохранилось. <em>Потом называем цену и срок письменно.</em></p></div></div>'),
        sec(RS_TXT),
        sec(f'''<div class="sv-faqbox rs-faq"><div><h2 class="sv-h2 rs-h2" id="voprosy">Частые вопросы</h2>{faq}</div>
  <div class="rs-know">{I["warn"]}<b>Важно знать</b><p>По архивным снимкам возвращаются страницы, тексты, структура и картинки. Без резервной копии нельзя вернуть админку, базу заказов, личные кабинеты и внутренние данные пользователей.</p><p>Конкретных позиций в поиске не обещаем: сохраняем прежние адреса, заголовки и тексты, а после запуска проверяем индексацию.</p></div></div>'''),
        sec(f'''<div class="ph-cta rs-cta">{I["chat"]}<div><h3>Напишите адрес сайта <em>и что случилось.</em></h3><p>Посмотрим, что можно восстановить, и предложим вариант. Отвечаю лично и письменно.</p></div>
  <div class="rs-btns"><a class="sv-btn o" href="https://t.me/Reborn_Lab" target="_blank" rel="noopener" data-goal="telegram">{I["tg"]}Telegram</a><a class="sv-btn o" href="mailto:info@rebornlab.ru" data-goal="email">{I["mail"]}info@rebornlab.ru</a><a class="sv-btn o" href="https://wa.me/79680306779" target="_blank" rel="noopener" data-goal="whatsapp">{I["phone"]}WhatsApp</a></div></div>''', id_='task'),
    ]
    new = '<div class="sv ph gn rs">' + hero_ + ''.join(blocks) + '</div>'
    return html[:a] + new + html[b:]


CSS += r"""
/* ── /vosstanovlenie-sajta/ ── */
.rs-art{position:absolute;inset:0}
.rs-dead{position:absolute;left:0;top:30%;width:34%;aspect-ratio:16/11;border-radius:10px;border:7px solid #3a403c;background:#e9ecea;display:grid;place-items:center;transform:rotate(-3deg);box-shadow:0 24px 44px -24px rgba(0,0,0,.5);filter:grayscale(1)}
.rs-dead div{display:flex;flex-direction:column;align-items:center;gap:8px;font-size:13px;color:#555}.rs-dead svg{width:44px;height:44px;color:#666}
.rs-src{position:absolute;left:28%;top:2%;display:grid;gap:8px;transform:rotate(-6deg)}.rs-src span{padding:8px 14px;border-radius:10px;background:#fff;border:1px solid var(--line);font-size:12.5px;font-weight:600;box-shadow:0 12px 24px -14px rgba(0,0,0,.4)}
.rs-wave{position:absolute;left:18%;top:46%;width:46%}
.rs-ok{position:absolute;right:0;top:14%;width:56%}.rs-ok p{position:absolute;left:12%;bottom:22%;display:flex;gap:8px;align-items:center;margin:0;padding:8px 14px;border-radius:12px;background:rgba(31,106,42,.92);color:#fff;font-family:var(--serif,'Cormorant Garamond',serif);font-style:italic;font-size:22px}.rs-ok p svg{width:24px;height:24px;background:#fff;color:var(--g);border-radius:50%;padding:3px}
.rs-stats{display:grid;grid-template-columns:repeat(3,1fr);padding:16px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.rs-stats>div{display:flex;gap:12px;align-items:center;justify-content:center;font-size:15px;border-left:1px solid var(--line)}.rs-stats>div:first-child{border:0}.rs-stats svg{width:30px;height:30px;color:var(--g);flex:none}.rs-stats>div>b{font-size:30px;color:var(--ink)}
.rs-h2{font-size:clamp(24px,2.4vw,32px)!important;margin:0 0 18px!important}
.rs-3c{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.rs-3c>*{min-width:0}
.rs-chips{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:16px;font-size:14px}.rs-chips b{margin-right:6px}.rs-chips span{padding:6px 14px;border-radius:999px;border:1px solid #bfe0c2;background:#f3faf2;color:var(--g);font-weight:600;font-size:13px}
.rs-case ul{list-style:none;margin:8px 0 0;padding:0;display:grid;gap:4px}.rs-case li{display:flex;gap:6px;font-size:13px;line-height:1.4;color:var(--ink2)}.rs-case li svg{width:15px;height:15px;flex:none;color:var(--g3);margin-top:2px}
.rs-work{display:grid;grid-template-columns:2.4fr 1fr;gap:20px;align-items:end}.rs-work>*{min-width:0}
.rs-promise{display:flex;gap:14px;align-items:center;padding:22px;border-radius:18px;background:linear-gradient(120deg,#eef7ec,#fbfcfb);border:1px solid #d5ead3}.rs-promise svg{width:46px;height:46px;flex:none;color:var(--g)}
.rs-promise p{margin:0;font-family:var(--serif,'Cormorant Garamond',serif);font-style:italic;font-size:22px;line-height:1.2}.rs-promise em{color:var(--g)}
.rs-know{padding:22px 24px;border-radius:18px;background:linear-gradient(180deg,#f3faf2,#fbfcfb);border:1px solid #d5ead3}.rs-know>svg{width:26px;height:26px;color:var(--g);vertical-align:-6px;margin-right:8px}.rs-know b{font-size:18px}.rs-know p{font-size:14.5px;line-height:1.55;color:var(--ink2)}
.rs-cta{display:grid!important;grid-template-columns:auto 1fr auto;gap:20px;align-items:center}.rs-btns{display:flex;gap:10px;flex-wrap:wrap}.rs-btns .sv-btn svg{width:18px;height:18px;margin-right:6px}
.rs-txt{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.rs-txt-b{padding:clamp(22px,2.6vw,36px);border-radius:20px;background:#fafafb;border:1px solid var(--line);font-size:17px;line-height:1.65;color:var(--ink2)}
.rs-txt-b:nth-child(n+3){grid-column:1/-1}
.rs-txt-b p{margin:0 0 14px}.rs-txt-b p:last-child{margin:0}
.rs-txt-b ul{margin:0 0 14px;padding-left:20px}.rs-txt-b li{margin:0 0 8px}.rs-txt-b li b{color:var(--ink)}
.rs-txt-b strong{color:var(--ink);font-weight:600;background:linear-gradient(transparent 58%,#e2ead3 58%);padding:0 2px}
.rs-txt-b code{font-size:.9em;padding:1px 5px;border-radius:5px;background:#eef1ee}
@media (max-width:1000px){.rs-txt{grid-template-columns:1fr}.rs-txt-b{font-size:16px}}
@media (max-width:1180px){.rs-work{grid-template-columns:1fr}.rs-cta{grid-template-columns:auto 1fr}.rs-btns{grid-column:span 2}}
@media (max-width:1000px){.rs-3c{grid-template-columns:1fr}.rs-stats{grid-template-columns:1fr;gap:12px}.rs-stats>div{border:0;justify-content:flex-start}}
@media (max-width:640px){.rs-src{display:none}.rs-dead{width:40%}.rs-ok{width:62%}.rs-ok p{font-size:15px}.rs-cta{grid-template-columns:1fr}.rs-btns{grid-column:auto}.rs-cta>svg{display:none}}
"""


# ───────────────────────── Разработка сайтов и веб-сервисов (Ник 12.12, макет «Не сайт ради сайта») ─────────────────────────
WD_CHIPS = [('layers', 'Каталог', 'c1'), ('search', 'Умный поиск', 'c2'), ('sliders', 'Подбор', 'c3'), ('page', 'Заявка', 'c4'), ('wallet', 'Оплата', 'c5'), ('user', 'Личный кабинет', 'c6')]
I.setdefault('wallet', ic('<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M16 14.5h2"/>'))
WD_ART = ('<div class="wd-art"><div class="wd-lap bk-lap"><img src="/assets/cases/vakacademy.jpg" alt=""></div><div class="wd-core">' + I['layers'] + '</div>'
          + ''.join(f'<span class="wd-chip {c}">{I[i]}{t}</span>' for i, t, c in WD_CHIPS) + '</div>')
WD_FLOW = ''.join(f'<div class="wd-f">{I[i]}<b>{t}</b></div>' for i, t, c in WD_CHIPS)
WD_CASES = [('vak-academy', 'vakacademy', 'VAK.academy', ['Поиск по 3 243 записям перечня ВАК', '3 тарифа с оплатой', '3 825 страниц под поисковые запросы']),
            ('turkprivod', 'turkprivod', 'TurkPrivod', ['Заявка и подбор аналога по фото шильдика', 'База подбора на 766 строк', '419 страниц каталога']),
            ('ommatech', 'ommatech', 'ОММАТЕХ', ['33 325 товаров', 'Умный поиск: артикулы, раскладка, опечатки', 'Заявка с файлами до 5 шт.'])]
wdc = ''
for slug, img, name, pts in WD_CASES:
    wdc += (f'<a class="gn-case rs-case" href="/cases/{slug}/"><div class="gn-case-i"><img src="/assets/cases/{img}.jpg" alt="" loading="lazy"></div><div><b>{name}</b><ul>'
            + ''.join(f'<li>{I["check"]}{x}</li>' for x in pts) + f'</ul></div><span class="sv-go">{I["arrow"]}</span></a>')
reg('services/web-development', {
    'crumb': 'Разработка сайтов', 'about': 'разработкой сайтов', 'kicker': 'Разработка сайтов и веб-сервисов',
    'h1': 'Не сайт ради сайта. <em>Инструмент, который работает.</em>',
    'lead': 'Делаем сайты, каталоги и веб-сервисы, где у каждой страницы есть работа: продать, подобрать, принять оплату или довести заявку до нужного человека.',
    'btn': 'Обсудить проект', 'btn2': ('Посмотреть кейсы', '#cases'), 'art': WD_ART, 'cls': 'wd',
    'consult': ('Расскажите, <em>что должен делать ваш сайт.</em>', 'Начать можно с малого и быстро проверить идею.'),
    'blocks': [
        sec(k('От страницы — к работающему продукту') + f'<div class="wd-flow">{WD_FLOW}</div>', first=True),
        sec(f'<div class="ds-sense wd-sense"><p class="ds-q">Сначала задача.<br>Потом технология.</p>'
            + ''.join(f'<span class="wd-qq">{I[i]}{t}</span>' for i, t in [('target', 'Что человек хочет сделать?'), ('bolt', 'Что ему мешает сейчас?'), ('chart', 'Как поймём, что получилось?')]) + '</div>'),
        sec(k('Реальные проекты') + f'<div class="gn-cases">{wdc}</div>', id_='cases'),
        sec(k('Что мы создаём') + cards([('cart', 'Каталоги и магазины', 'Каталог, фильтры, карточки, корзина и заказы.'), ('wallet', 'Сервисы с оплатой', 'Тарифы, подписки, онлайн-оплата, чеки.'),
                                         ('user', 'Личные кабинеты', 'Доступ, история заказов, документы и настройки.'), ('sliders', 'Подбор и калькуляторы', 'Помощь в выборе и расчёты.'),
                                         ('gear', 'Заявки и автоматизация', 'Формы, уведомления, интеграции и сценарии.'), ('rocket', 'Первая версия продукта', 'Быстрый запуск, чтобы проверить идею на практике.')])),
        sec(k('Выбираем подходящую технологию') + '<div class="wd-tech">' + ''.join(
            f'<div class="sv-card cm-pl" style="--c:{c}"><i>{lg}</i><div><b>{n}</b><span>{d}</span></div></div>' for c, lg, n, d in [
                ('#21759b', '<b class="lg-m">W</b>', 'WordPress', 'Гибкая платформа для сайтов, каталогов и блогов: быстрый запуск и простое управление.'),
                ('#d5232b', '<b class="lg-m">Б</b>', '1С-Битрикс', 'Сложные проекты: большие каталоги, интеграция с 1С, права доступа и процессы.'),
                ('#1f6a2a', I['code'], 'Свой код', 'Когда нужны нетиповые функции, высокая скорость или особая логика работы.')]) + '</div>'),
        sec(k('От идеи до запуска') + steps([('Разбираемся в задаче', 'Цели, аудитория, функции и приоритеты'), ('Первая версия', 'Рабочий прототип на ваших материалах'),
                                              ('Разработка и проверка', 'Функции, скорость и безопасность'), ('Запуск и развитие', 'Аналитика и доработки')])
            + '<div class="wd-band">' + ''.join(f'<span>{I[i]}{t}</span>' for i, t in [('monitor', 'Первый показ — на ваших материалах'), ('phone', 'Проверка с телефона'), ('check', 'Формы и заявки тестируем'), ('code', 'Доступы и код остаются у вас')]) + '</div>'),
        sec(k('Безопасность и надёжность') + cards([('shield', 'Проверка форм', 'Отсекаем спам и ошибочные отправки.'), ('filter', 'Ограничение обращений', 'Лимиты и блокировка вредных запросов.'),
                                                   ('db', 'Резервные копии', 'Регулярно сохраняем сайт и базу.'), ('tg', 'Уведомления', 'Заявки приходят на почту и в Telegram.')], 'gn-4')),
        sec(band('page', 'Мы не продаём <em>готовые шаблоны.</em>', 'Каждый проект собираем под вашу задачу: от простого сайта до веб-сервиса с оплатой, подбором и личным кабинетом.')),
    ]})

CSS += r"""
/* ── Разработка ── */
.wd-art{position:absolute;inset:0}
.wd-lap{position:absolute;left:0;bottom:12%;width:44%}
.wd-core{position:absolute;left:52%;top:34%;width:110px;height:110px;border-radius:24px;display:grid;place-items:center;background:linear-gradient(160deg,rgba(63,179,74,.35),rgba(63,179,74,.1));border:2px solid rgba(63,179,74,.75);box-shadow:0 0 60px rgba(63,179,74,.5);transform:rotate(45deg)}.wd-core svg{width:54px;height:54px;color:#1f6a2a;transform:rotate(-45deg)}
.wd-chip{position:absolute;display:flex;gap:8px;align-items:center;padding:9px 14px;border-radius:14px;background:rgba(255,255,255,.96);font-weight:600;font-size:13.5px;box-shadow:0 16px 30px -16px rgba(0,0,0,.45);animation:svFloat 6s ease-in-out infinite}.wd-chip svg{width:22px;height:22px;color:var(--g)}
.wd-chip.c1{left:38%;top:6%}.wd-chip.c2{left:68%;top:2%;animation-delay:-1s}.wd-chip.c3{right:0;top:24%;animation-delay:-2s}.wd-chip.c4{right:2%;top:48%;animation-delay:-3s}.wd-chip.c5{left:64%;bottom:10%;animation-delay:-4s}.wd-chip.c6{left:30%;top:28%;animation-delay:-5s}
.wd-flow{display:grid;grid-template-columns:repeat(6,1fr);gap:28px}
.wd-f{position:relative;display:flex;flex-direction:column;align-items:center;gap:10px;padding:22px 10px;border-radius:16px;background:linear-gradient(180deg,#f3faf2,#fbfcfb);border:1px solid var(--line);box-shadow:0 16px 30px -24px rgba(20,40,30,.45)}
.wd-f svg{width:44px;height:44px;color:var(--g)}.wd-f b{font-size:15px}
.wd-f:not(:last-child)::after{content:"→";position:absolute;right:-22px;top:50%;transform:translateY(-50%);color:var(--g2);font-weight:700;font-size:18px}
.wd-sense{grid-template-columns:auto repeat(3,1fr)!important}.wd-qq{flex-direction:row!important;align-items:center;max-width:none!important;font-size:15px!important;padding-left:18px;border-left:1px solid var(--line)}.wd-qq svg{flex:none}
.wd-tech{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.wd-tech>*{min-width:0}.wd-tech .cm-pl b{font-size:18px!important}
.wd-band{display:grid;grid-template-columns:repeat(4,1fr);margin-top:18px;padding:16px 10px;border-radius:16px;background:linear-gradient(90deg,#eef7ec,#fbfcfb)}
.wd-band span{display:flex;gap:12px;align-items:center;padding:0 16px;font-weight:600;font-size:14.5px;border-left:1px solid #d5ead3}.wd-band span:first-child{border:0}.wd-band svg{width:28px;height:28px;flex:none;color:var(--g)}
@media (max-width:1180px){.wd-flow{grid-template-columns:repeat(3,1fr)}.wd-f:nth-child(3)::after{display:none}.wd-sense{grid-template-columns:1fr 1fr 1fr!important}.wd-sense .ds-q{grid-column:span 3}.wd-band{grid-template-columns:1fr 1fr;row-gap:14px}.wd-band span:nth-child(3){border:0}}
@media (max-width:1000px){.wd-tech{grid-template-columns:1fr}}
@media (max-width:640px){.wd-flow{grid-template-columns:1fr 1fr}.wd-f::after{display:none}.wd-sense{grid-template-columns:1fr!important}.wd-sense .ds-q{grid-column:auto}.wd-qq{border:0;padding:0}.wd-band{grid-template-columns:1fr}.wd-band span{border:0}
 .wd-chip{font-size:11px;padding:6px 9px}.wd-chip svg{width:16px;height:16px}.wd-chip.c6,.wd-chip.c5{display:none}.wd-lap{width:52%}.wd-core{width:70px;height:70px}.wd-core svg{width:34px;height:34px}}
"""
