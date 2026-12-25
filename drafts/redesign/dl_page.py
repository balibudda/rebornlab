# -*- coding: utf-8 -*-
"""Тёмные лендинги услуг (25.12.2026, Ник: «каждой услуге крутой лендинг в стиле Веб-доктора и защиты от DDoS, с тарифами „от“;
тёмный фон нравится больше белого; начать с одной и присылать»). Префикс dl-.
Страница услуги собирается build.mjs из content/services/<slug>.md как обычно; здесь её <main> заменяется лендингом,
а основной текст md (SEO) и «Частые вопросы» берутся со старой страницы и идут ниже в тёмном оформлении.
title/description/schema остаются из md. Новая услуга: запись в PAGES (accent, hero, nums, pains, do, cases, engines, steps, plans).
Цены «от» на этих страницах — по слову Ника 25.12."""
import re

import vd_page

TG = 'https://t.me/Reborn_Lab'
WA = 'https://wa.me/79680306779'
ic = vd_page.ic
TGI, WAI = vd_page.TGI, vd_page.WAI

I = {
    'clock': ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
    'cpu': ic('<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>'),
    'disk': ic('<ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>'),
    'admin': ic('<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M3 9h18M8 21h8"/>'),
    'chart': ic('<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>'),
    'plug': ic('<path d="M9 2v5M15 2v5M6 7h12v4a6 6 0 0 1-12 0zM12 17v5"/>'),
    'bolt': ic('<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>'),
    'query': ic('<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4M8 11h6"/>'),
    'img': ic('<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/>'),
    'code': ic('<path d="m8 8-5 4 5 4M16 8l5 4-5 4M14 4l-4 16"/>'),
    'server': ic('<rect x="3" y="4" width="18" height="6" rx="1.5"/><rect x="3" y="14" width="18" height="6" rx="1.5"/><path d="M7 7h.01M7 17h.01"/>'),
    'archive': ic('<rect x="3" y="4" width="18" height="5" rx="1"/><path d="M5 9v10a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V9M10 13h4"/>'),
    'copy': ic('<rect x="8" y="8" width="13" height="13" rx="2"/><path d="M16 8V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h3"/>'),
    'search': ic('<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>'),
    'box': ic('<path d="M3 7 12 3l9 4-9 4zM3 7v10l9 4 9-4V7M12 11v10"/>'),
    'link': ic('<path d="M10 14a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1"/><path d="M14 10a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/>'),
    'shield': ic('<path d="M12 3 4 6v6c0 4.5 3.4 8.2 8 9 4.6-.8 8-4.5 8-9V6z"/>'),
    'wrench': ic('<path d="M14.5 6.5a4 4 0 0 0 5 5L21 13l-8 8-3-3 8-8-1.5-1.5a4 4 0 0 0-5-5z"/><path d="M3 21l6-6"/>'),
    'broom': ic('<path d="M14 3 9 12M5 13h9l2 8H3z"/><path d="M8 17v4M11 17v4"/>'),
}

PAGES = {}

PAGES['services/site-optimization'] = {
    'accent': '#ffc24a', 'rgb': '255,194,74',
    'crumb': 'Оптимизация сайта',
    'status': ('Сайт открывается за 0,09 с', 'Замеряем…'),
    'h1': 'Оптимизация сайта: <em>быстрее, легче, без переезда.</em>',
    'sub': 'Находим, что тормозит сайт и забивает хостинг, и чиним на том движке, где он уже работает. Дизайн и адреса страниц не трогаем. <b>От 3 000 ₽</b> за разбор, результат показываем в цифрах «до» и «после».',
    'cta': 'Ускорить сайт',
    'hero': 'race',
    'race': {'label': 'Раздел каталога магазина Funlight, без кэша', 'before': 12.0, 'after': 2.7, 'x': 'в 4,4 раза быстрее'},
    'nums': [('12 → 2,7 с', 'раздел магазина без кэша', 'Funlight'), ('86 → 18 ГБ', 'объём сайта на хостинге', 'Funlight'),
             ('1,2 → 0,09 с', 'ответ сервера', 'Vellum'), ('8–55 → 0,05 с', 'страницы выставок', 'Influence Gallery'),
             ('до 14 раз', 'меньше нагрузка на хостинг', 'Funlight')],
    'pains_h': 'Сайт тормозит <em>и вот почему это видно.</em>',
    'pains': [('Страницы грузятся по 5–10 секунд', 'Посетитель смотрит на белый экран и уходит к конкуренту, так и не увидев товар.'),
              ('Хостинг пишет о нагрузке', 'Письма о превышении лимита процессора, угрозы ограничить сайт, предложение тарифа дороже.'),
              ('Место на хостинге кончается', 'Десятки гигабайт: копии, дубли картинок, старые бэкапы в открытых папках.'),
              ('Админка еле шевелится', 'Товар сохраняется минуту, список заказов открывается с третьей попытки.'),
              ('Плагинов полсотни', 'Половина не нужна, никто не помнит, зачем их ставили, а каждый добавляет запросы.'),
              ('Старый PHP', 'Версия 7.4 или ниже: медленнее и без исправлений безопасности. Новые плагины не ставятся.')],
    'do_h': 'Что ускоряем. <em>По-настоящему, а не галочкой в PageSpeed.</em>',
    'do': [('clock', 'Кэш страниц и базы', 'Посетитель получает готовую страницу за доли секунды, а сервер не собирает её заново на каждый заход.'),
           ('query', 'Тяжёлые запросы', 'Ищем запрос, который роняет раздел. У Funlight сортировка перебирала 17 тыс. товаров: было 9,9 с, стало 0,08 с.'),
           ('img', 'Фото и видео', 'Пережимаем тяжёлые оригиналы и убираем лишние нарезки. У Funlight минус 4,9 ГБ без видимой разницы.'),
           ('plug', 'Плагины и код', 'Убираем лишнее и дубли, правим тему. Было 54 плагина, осталось 23, и ничего не сломалось.'),
           ('server', 'PHP и сервер', 'Переводим на PHP 8.x, настраиваем кэш объектов и расписание задач, проверяем каждую страницу.'),
           ('broom', 'Место и мусор', 'Старые копии, бэкапы в открытых папках, логи и кэш, который никто не чистил. С копией и карантином.')],
    'cases': [('funlight', 'funlight', 'Funlight', 'Магазин на 16 000 товаров', [('86 → 18 ГБ', 'объём'), ('12 → 2,7 с', 'раздел без кэша')]),
              ('vellum', 'vellum-new', 'Vellum', 'Галерея, 1 215 работ', [('23 → 5,3 ГБ', 'объём'), ('1,2 → 0,09 с', 'ответ сервера')]),
              ('helvetart-influencegallery', 'influencegallery', 'Influence Gallery', 'Онлайн-выставки художников', [('8–55 с', 'было'), ('0,05 с', 'стало')])],
    'engines': [('#21759b', 'W', 'WordPress и WooCommerce'), ('#d5232b', 'Б', '1С-Битрикс'), ('#102c53', 'M', 'MODX и OpenCart'),
                ('#ef8a1d', 'S', 'Shop-Script и PHP'), ('#e2233a', 'iS', 'Tilda и InSales')],
    'steps': [('Делаем копию', 'Резервная копия сайта и базы до любых правок.'), ('Замеряем и ищем причины', 'Скорость, файлы, плагины, база, нагрузка.'),
              ('Согласуем список', 'Что делаем и сколько стоит, письменно.'), ('Ускоряем и проверяем', 'Каждую страницу, корзину, формы, админку.'),
              ('Отчёт в цифрах', 'Было, стало и что поменяли.')],
    'plans_h': 'Ускорение от 3 000 ₽. <em>Цена после замера, без сюрпризов.</em>',
    'plans': [('Разбор скорости', 'от 3 000 ₽', 'разово', 'Поймём, что тормозит', False,
               ['Замер ключевых страниц и админки', 'Что занимает место на хостинге', 'Причины: запросы, плагины, фото, PHP', 'План работ с оценкой']),
              ('Ускорение', 'от 10 000 ₽', 'разово', 'Сайт компании или небольшой магазин', True,
               ['Кэш страниц и базы', 'Сжатие фото, лишние плагины', 'Переход на свежий PHP', 'Чистка места на хостинге', 'Отчёт «до» и «после»']),
              ('Глубокая оптимизация', 'от 25 000 ₽', 'разово', 'Большие магазины, каталоги, Битрикс', False,
               ['Всё из «Ускорения»', 'Тяжёлые запросы к базе', 'Нагрузка на хостинг и лимиты тарифа', 'Проверка всех разделов и выгрузок', 'Защита от ботов, которые грузят сайт']),
              ('Скорость под присмотром', 'от 3 000 ₽', 'в месяц', 'Чтобы сайт не обрастал снова', False,
               ['Замеры скорости и доступности', 'Обновления плагинов и PHP по графику', 'Чистка кэша и мусора', 'Отчёт раз в месяц'])],
    'plans_note': 'Точную сумму называем после разбора: она зависит от движка, размера каталога и того, что найдём. Если сайту хватит пары правок, так и скажем.',
    'about': 'оптимизации сайта',
    'end_h': 'Пришлите адрес сайта. <em>Замерим и скажем, что тормозит.</em>',
    'end_p': 'Покажем, где теряются секунды и гигабайты, и что из этого исправить в первую очередь.',
    'also': [('/zashchita-ot-ddos/', 'защита от DDoS и ботов'), ('/services/php-update/', 'обновление PHP'), ('/services/support/', 'поддержка сайта')],
}


PAGES['services/site-restore'] = {
    'accent': '#9be15d', 'rgb': '155,225,93',
    'crumb': 'Восстановление сайта',
    'status': ('Сайт снова работает', 'Ищем в веб-архиве…'),
    'h1': 'Восстановление сайта: <em>возвращаем по кусочкам, но целиком.</em>',
    'sub': 'Хостинг закрылся, база пропала, копии нет. Собираем сайт из того, что уцелело: веб-архива, старых копий, кэша и выгрузок. Прежние адреса и тексты остаются, поисковик узнаёт тот же сайт. <b>Демо за 2–3 часа, 2 000 ₽.</b>',
    'cta': 'Вернуть сайт',
    'hero': 'rebuild',
    'rebuild': {'url': 'ommatech.ru', 'snaps': 10116, 'ok': 9883, 'label': 'Каталог ОММАТЕХ: 33 325 товаров, полной копии не было'},
    'nums': [('33 325', 'товаров вернули без полной копии', 'ОММАТЕХ'), ('9 883 из 10 116', 'старых адресов открывают родную страницу', 'ОММАТЕХ'),
             ('98 %', 'адресов из Яндекса открываются как раньше', 'ОММАТЕХ'), ('638 из 703', 'товаров собрали из снимков архива', 'Свой мир цветов'),
             ('в тот же день', 'MODX без базы данных снова работает', 'Кристон')],
    'pains_h': 'Сайт пропал. <em>Знакомо?</em>',
    'pains': [('Хостинг закрылся или удалил аккаунт', 'Сбой, неоплата, блокировка. Сайт исчез вместе с файлами и базой.'),
              ('Копии нет или она пустая', 'Резервные копии не делали, или оказалось, что они не сохранялись.'),
              ('Подрядчик пропал', 'Доступы были у одного человека, а он не выходит на связь.'),
              ('Сайт взломали и снесли', 'Вместо страниц пустота, ошибка или чужая реклама.'),
              ('Поиск теряет страницы', 'Каждый день без сайта Яндекс и Google выкидывают из выдачи новые адреса.'),
              ('Никто не берётся', 'Старый Битрикс, MODX без базы, самописный код. Везде отвечают «только с нуля».')],
    'do_h': 'Из чего собираем. <em>Каждый источник даёт свою часть.</em>',
    'do': [('copy', 'Резервная копия', 'Даже частичная или битая: достаём файлы, базу и настройки.'),
           ('archive', 'Веб-архив', 'Страницы, тексты, картинки и структура. В ноябре 2026 года проверили 454 пропавших сайта: копия нашлась у 332.'),
           ('search', 'Кэш поисковиков', 'Фото товаров и картинки, которых нет в архиве. Так добрали фото «Своему миру цветов».'),
           ('box', 'Клон и выгрузки', 'Старая копия у подрядчика, выгрузка 1С или YML: товары, артикулы, цены. У ОММАТЕХ 26 445 товаров вернулись с клона.'),
           ('code', 'Кэш движка', 'У Кристона база пропала, а страницы нашлись в кэше MODX. Сайт заработал в тот же день.'),
           ('link', 'Прежние адреса', 'Сверяем старый список адресов. Где адрес не сохранить, ставим переадресацию 301, чтобы не терять поиск.')],
    'cases': [('ommatech', 'ommatech', 'ОММАТЕХ', 'Каталог на 33 325 товаров', [('33 325', 'товаров'), ('98 %', 'адресов как раньше')]),
              ('svoimirzvetov', 'svoimirzvetov', 'Свой мир цветов', 'Магазин комнатных растений', [('638', 'товаров из архива'), ('43', 'раздела')]),
              ('kriston', 'kriston', 'Кристон', 'Консалтинг на MODX, базы не было', [('2 часа', 'до рабочего сайта'), ('MODX 3', 'без старой базы')])],
    'engines': [('#21759b', 'W', 'WordPress'), ('#d5232b', 'Б', '1С-Битрикс'), ('#102c53', 'M', 'MODX'), ('#2a9d47', 'OC', 'OpenCart'),
                ('#ef8a1d', 'S', 'Shop-Script'), ('#6b7280', '&lt;/&gt;', 'Самописные'), ('#e2233a', 'T', 'Tilda')],
    'steps_h': 'Сначала смотрим, что уцелело. <em>Потом обещаем.</em>',
    'steps': [('Проверяем источники', 'Архив, копии, кэш, выгрузки. Сразу говорим, что вернётся.'), ('Демо за 2–3 часа', 'Главная и первые страницы на вашем домене.'),
              ('Собираем сайт', 'Каталог, тексты, картинки, прежние адреса.'), ('Проверяем всё', 'Адреса, формы, почта, мобильная версия.'),
              ('Ставим защиту и копии', 'Чтобы больше не собирать по кусочкам.')],
    'plans_h': 'Демо за 2 000 ₽. <em>Видите сайт до основной оплаты.</em>',
    'plans': [('Демо', '2 000 ₽', 'разово', 'С этого начинают', True,
               ['Проверка, что сохранилось', 'Главная и до 12 страниц за 2–3 часа', 'Честный ответ: что вернётся, а что нет', 'Видите результат до основной оплаты']),
              ('Сайт компании', 'от 10 000 ₽', 'разово', 'WordPress, визитка, блог, лендинг', False,
               ['Страницы, тексты и картинки', 'Прежние адреса и заголовки', 'Формы и почта с вашего домена', 'Карта сайта в Вебмастер']),
              ('Магазин и Битрикс', 'от 50 000 ₽', 'разово', 'Каталоги, тысячи товаров', False,
               ['Каталог из архива, клона и выгрузок', 'Фото товаров из всех источников', '301 для каждого старого адреса', 'Каждая следующая 1 000 страниц +15 000 ₽']),
              ('Чтобы не пропал снова', 'от 3 000 ₽', 'в месяц', 'Копии и присмотр', False,
               ['Ночные копии вне вашего хостинга', 'Проверка, что сайт открывается', 'Обновления и защита', 'Сообщим сразу, если что-то случится'])],
    'plans_note': 'Большие каталоги оцениваем после проверки архива, и работа по ним идёт с авансом: сборка может занять несколько дней. Если восстанавливать нет смысла, так и скажем и предложим собрать новый сайт из того, что сохранилось.',
    'about': 'восстановление сайта',
    'end_h': 'Пришлите адрес пропавшего сайта. <em>Посмотрим, что уцелело.</em>',
    'end_p': 'Проверим веб-архив и другие источники и честно скажем, что можно вернуть. Чем раньше начнём, тем меньше страниц потеряет поиск.',
    'also': [('/vosstanovlenie-sajta/', 'сроки восстановления'), ('/beget/vosstanovit/', 'проверить архив самому'), ('/services/backup/', 'резервные копии'), ('/zashchita-ot-ddos/', 'защита от DDoS')],
}


PAGES['services/bitrix'] = {
    'accent': '#4cc9ff', 'rgb': '76,201,255',
    'crumb': '1С-Битрикс',
    'status': ('Проверка пройдена', 'Проверяем сайт…'),
    'h1': '1С-Битрикс, <em>который не страшно открыть в админке.</em>',
    'sub': 'Делаем сайты и каталоги на Битриксе со своим шаблоном, переносим без потери адресов, чиним почту, агенты, кэш и заявки. Если Битрикс достался от прошлого подрядчика и в нём боязно что-то трогать, начнём с разбора. <b>Сайт от 50 000 ₽.</b>',
    'cta': 'Обсудить Битрикс',
    'hero': 'audit',
    'audit': {'label': 'Проверка сайта на 1С-Битрикс', 'from': 38, 'items': [
        ('Агенты запускаются на хитах посетителей', 'Агенты переведены на cron'),
        ('Письма с форм не доходят', 'Письма с домена, SPF и DKIM'),
        ('Заявка «отправлена», а в базе пусто', 'Ошибки ловим, заявка в журнале'),
        ('Кэш компонентов выключен', 'Кэш включён, каталог быстрее'),
        ('Правило nginx закрыло .default', 'Админка снова выглядит как надо'),
        ('Старый PHP и обновления не ставились', 'PHP 8 и свежее ядро')]},
    'nums': [('33 325', 'товаров на чистом Битриксе', 'ОММАТЕХ'), ('36 579', 'адресов в карте сайта', 'ОММАТЕХ'),
             ('311 из 315', 'старых адресов работают без изменений', 'Electricbrakes'), ('0', 'дублей title и description на 269 страницах', 'Electricbrakes'),
             ('250', 'товаров с подбором по моменту', 'Electricbrakes')],
    'pains_h': 'С этим приходят <em>чаще всего.</em>',
    'pains': [('Сайт тормозит', 'Каталог открывается медленно, фильтры думают, админка отвечает с задержкой.'),
              ('Заявки и письма через раз', 'Форма пишет «отправлено», а письмо теряется или заявки нет в базе.'),
              ('Нужно переехать', 'Старый хостинг не устраивает, а адреса и поисковый трафик терять нельзя.'),
              ('Наследство прошлого подрядчика', 'Доступы есть, сайт работает, но доработки разбросаны по файлам купленного шаблона.'),
              ('Страшно обновлять', 'Обновления не ставились годами: вдруг после них всё сломается.'),
              ('Нужны новые возможности', 'Фильтры, подбор оборудования, корзина-заявка, обмен с 1С.')],
    'do_h': 'Что делаем на Битриксе. <em>Без купленных шаблонов-монстров.</em>',
    'do': [('code', 'Свой шаблон', 'Шаблон в /local/ на стандартных компонентах. Обновления ядра его не ломают.'),
           ('box', 'Каталоги и подбор', 'Характеристики, фильтры, поиск, подбор продукции, корзина-заявка. У Electricbrakes подбор тормоза по моменту.'),
           ('link', 'Перенос без потери адресов', 'Карта старых адресов, 301 через штатные механизмы, проверка конечных ответов без цепочек.'),
           ('server', 'Сервер, кэш, агенты', 'PHP, MySQL, nginx, кэш компонентов, агенты на cron. Правила безопасности под структуру проекта.'),
           ('admin', 'Понятная админка', 'Разделы для сотрудников: каталог, новости, бренды. Опасные разделы закрыты, журнал действий.'),
           ('chart', 'Почта, формы, 1С', 'Письма от домена с SPF и DKIM, заявки не теряются. Обмен с 1С после проверки конфигурации.')],
    'cases_h': 'Два проекта, <em>которые показывают работу лучше слов.</em>',
    'cases': [('electricbrakes', 'electricbrakes', 'Electricbrakes', 'B2B-поставщик электромагнитных тормозов', [('311 из 315', 'адресов на месте'), ('250', 'товаров с подбором')]),
              ('ommatech', 'ommatech', 'ОММАТЕХ', 'Промышленный каталог, перенос на чистый Битрикс', [('228', 'разделов'), ('2 876', 'страниц брендов')])],
    'steps_h': 'Сначала разбор. <em>Потом правки на копии.</em>',
    'steps': [('Знакомимся', 'Ядро, PHP, модули, база, шаблоны, доработки.'), ('Составляем план', 'Работы, сроки и стоимость, письменно.'),
              ('Делаем на копии', 'Проверяем и только потом переносим на рабочий сайт.'), ('Проверяем', 'Формы, каталог, поиск, админку, почту.'),
              ('Остаёмся на связи', 'Обновления, копии, мониторинг.')],
    'plans_h': 'Битрикс без страха. <em>Цены «от», точная после разбора.</em>',
    'plans': [('Технический разбор', 'от 5 000 ₽', 'разово', 'Что с сайтом на самом деле', False,
               ['Ядро, модули, PHP и сервер', 'База, кэш, агенты, почта', 'Что работает, что сломано', 'План работ с оценкой']),
              ('Починка и перенос', 'от 15 000 ₽', 'разово', 'Почта, агенты, кэш, переезд', False,
               ['Письма и заявки без потерь', 'Агенты на cron, кэш компонентов', 'Перенос с картой адресов и 301', 'Проверка на копии до запуска']),
              ('Сайт на Битриксе', 'от 50 000 ₽', 'разово', 'Свой шаблон, каталог, админка', True,
               ['Свой шаблон в /local/', 'Каталог, фильтры, поиск, заявка', 'Перенос старых адресов', 'Каждая следующая 1 000 страниц +15 000 ₽']),
              ('Поддержка Битрикса', 'от 5 000 ₽', 'в месяц', 'Чтобы обновления не пугали', False,
               ['Обновления ядра и модулей на копии', 'Резервные копии и мониторинг', 'Мелкие доработки', 'Отчёт раз в месяц'])],
    'hot': 'Под ключ',
    'plans_note': 'Лицензия 1С-Битрикс оплачивается отдельно, её продаёт вендор и его партнёры. Поможем выбрать редакцию и перенести ключ на новую установку. Обмен с 1С оцениваем после проверки конфигурации.',
    'about': '1С-Битрикс',
    'end_h': 'Расскажите, что с вашим Битриксом. <em>Посмотрим и скажем честно.</em>',
    'end_p': 'Разберёмся, как устроен сайт, и предложим конкретный план: что исправить сейчас, а что можно спокойно оставить на потом.',
    'also': [('/services/site-migration/', 'перенос сайта'), ('/services/site-optimization/', 'оптимизация сайта'), ('/services/support/', 'поддержка'), ('/zashchita-ot-ddos/', 'защита от DDoS')],
}


PAGES['services/wordpress'] = {
    'accent': '#b49cff', 'rgb': '180,156,255',
    'crumb': 'WordPress',
    'status': ('Своя тема, ничего лишнего', 'Убираем лишнее…'),
    'h1': 'WordPress, <em>который не тормозит и не падает.</em>',
    'sub': 'Делаем сайты на WordPress со своей темой, чиним упавшие и приводим в порядок те, что достались по наследству. Плагинов ставим ровно столько, сколько нужно. <b>Починка от 3 000 ₽.</b>',
    'cta': 'Обсудить WordPress',
    'hero': 'plugins',
    'plugins': {'label': 'Что обычно убираем со старого WordPress', 'removed': 12, 'from_mb': 3.7, 'to_mb': 1.4, 'from_s': '0,5–4 с', 'to_s': '0,06 с', 'who': 'главная Dissersovet',
                'items': ['Конструктор страниц', 'Второй слайдер', 'AMP', 'Плагин кэша №2', 'Галерея', 'Соцкнопки', 'Анимации', 'Счётчик просмотров', 'Иконки', 'Ещё одна форма', 'Шрифты извне', 'Импорт, который не нужен']},
    'nums': [('0,06 с', 'страница из кэша вместо 0,5–4 с', 'Dissersovet'), ('3,7 → 1,4 МБ', 'вес главной страницы', 'Dissersovet'),
             ('12', 'плагинов убрали, функции в одном своём', 'Dissersovet'), ('1,6 ГБ → 424 МБ', 'фото без лишних нарезок', 'Питомник Звезда'),
             ('0,6 с', 'страница отеля из кэша вместо 1,3 с', 'Комнаты')],
    'pains_h': 'С WordPress обычно <em>случается одно из трёх.</em>',
    'pains': [('«На сайте возникла критическая ошибка»', 'Белый экран, ошибка 500 или нет соединения с базой. Чаще всего после обновления плагина, темы или PHP.'),
              ('Сайт тормозит', 'Страницы по несколько секунд, админка подвисает, хостинг пишет о нагрузке.'),
              ('Полсотни плагинов', 'Каждый грузит свои скрипты на каждую страницу, а половина давно не нужна.'),
              ('Старый WordPress на новом PHP', 'Хостинг отключает старую версию PHP, а тема и плагины на новой падают.'),
              ('Папка загрузок раздулась', 'Каждое фото в десяти размерах, дубли, картинки, которые тема давно не использует.'),
              ('Нужен новый сайт', 'Сайт компании, каталог, магазин или курс с оплатой, чтобы владелец сам менял тексты и цены.')],
    'do_h': 'Что делаем на WordPress. <em>Своя тема вместо комбайна.</em>',
    'do': [('code', 'Своя тема', 'Только нужные стили и скрипты. Вместо сотни настроек понятные поля: цена, площадь, фото. У «Комнат» номера редактируются как карточки.'),
           ('wrench', 'Починка ошибок', 'Критическая ошибка, 500, белый экран, база, вход в админку. Находим причину по журналу, а не наугад.'),
           ('server', 'Старый сайт на новом PHP', 'Правим тему и модули под PHP 8. Свои исправления выносим в MU-плагин, чтобы обновления их не стёрли.'),
           ('clock', 'Скорость и кэш', 'Свой кэш страниц, лёгкая главная, WebP и отложенная загрузка картинок. У Dissersovet 0,06 с из кэша.'),
           ('img', 'Фото и файлы', 'Оставляем только размеры, которые использует тема. У питомника было 1,6 ГБ, стало 424 МБ, битых картинок 0.'),
           ('shield', 'Безопасность', 'Файловые менеджеры и плагины «выполнить PHP» запрещены, редактор файлов выключен, письма с подписью домена.')],
    'cases_h': 'Три сайта на WordPress. <em>Три разные задачи.</em>',
    'cases': [('dissersovet', 'dissersovet', 'Dissersovet', 'Новый дизайн и SEO без переписывания текстов', [('0,06 с', 'из кэша'), ('3,7 → 1,4 МБ', 'главная')]),
              ('komnatyspb', 'komnatyspb', 'Комнаты', 'Мини-отель с бронированием TravelLine', [('0,6 с', 'из кэша'), ('20', 'ответов в FAQ')]),
              ('pitomnikzvezda', 'pitomnikzvezda', 'Питомник Звезда', 'Каталог, который владелица ведёт сама', [('1,6 ГБ → 424 МБ', 'фото'), ('0', 'битых картинок')])],
    'steps_h': 'Всё важное делаем на копии. <em>Рабочий сайт не трогаем до проверки.</em>',
    'steps': [('Изучаем сайт', 'Версии, тема, плагины, сервер, журнал ошибок.'), ('Составляем план', 'Изменения, сроки и стоимость.'),
              ('Работаем на копии', 'Страницы, формы, админка, интеграции.'), ('Переносим на рабочий', 'И проверяем на основном домене.'),
              ('Поддерживаем', 'Обновления, защита, копии, новые функции.')],
    'plans_h': 'WordPress от 3 000 ₽. <em>Без лишних плагинов в счёте.</em>',
    'plans': [('Починка', 'от 3 000 ₽', 'разово', 'Критическая ошибка, 500, белый экран', False,
               ['Причина по журналу ошибок', 'Сайт снова работает', 'Проверка темы и плагинов', 'Совет, как не повторилось']),
              ('Порядок и скорость', 'от 10 000 ₽', 'разово', 'Сайт работает, но тяжёлый', True,
               ['Лишние плагины и файлы', 'Кэш, WebP, лёгкая главная', 'Переход на PHP 8', 'Защита и письма с домена']),
              ('Сайт со своей темой', 'от 30 000 ₽', 'разово', 'Компания, каталог, курс с оплатой', False,
               ['Своя тема без конструкторов', 'Понятная админка под ваши данные', 'Перенос старых адресов', 'Оплата, бронирование, формы']),
              ('Обслуживание', 'от 3 000 ₽', 'в месяц', 'Обновления без сюрпризов', False,
               ['Обновления на копии, потом на сайте', 'Резервные копии', 'Проверка на вредоносный код', 'Мелкие правки'])],
    'plans_note': 'Точную сумму называем после того, как посмотрим сайт. Если хватит пары исправлений, не будем продавать переделку.',
    'about': 'WordPress',
    'end_h': 'Расскажите, что с вашим WordPress. <em>Посмотрим и предложим план.</em>',
    'end_p': 'Если сайт уже не открывается, начнём с восстановления. Если дело в версии PHP, с обновления.',
    'also': [('/services/php-update/', 'обновление PHP'), ('/services/site-security/', 'лечение и защита'), ('/services/support/', 'поддержка'), ('/zashchita-ot-ddos/', 'защита от DDoS')],
}


def _hero_race(P):
    r = P['race']
    win = lambda k, t: (f'<div class="dl-win dl-win-{k}"><div class="dl-win-b"><i></i><i></i><i></i><span>{t}</span><b class="dl-t" data-k="{k}">0,0 с</b></div>'
                        '<div class="dl-win-p"><span></span></div><div class="dl-pg">'
                        '<div class="dl-sk dl-sk-h" data-at="8"></div><div class="dl-sk dl-sk-hero" data-at="25"></div>'
                        '<div class="dl-sk-row"><div class="dl-sk" data-at="45"></div><div class="dl-sk" data-at="60"></div><div class="dl-sk" data-at="75"></div></div>'
                        '<div class="dl-sk dl-sk-l" data-at="90"></div><div class="dl-sk dl-sk-l s" data-at="97"></div>'
                        '<div class="dl-spin"></div></div></div>')
    return (f'<div class="dl-race" id="dl-race" data-b="{r["before"]}" data-a="{r["after"]}" aria-hidden="true">'
            f'<div class="dl-race-top"><span><i></i>{r["label"]}</span><button type="button" id="dl-again" tabindex="-1">↻ Ещё раз</button></div>'
            f'<div class="dl-race-g"><div><p class="dl-race-l">До</p>{win("b", "funlight.ru/rexant")}</div>'
            f'<div><p class="dl-race-l dl-race-l-a">После</p>{win("a", "funlight.ru/rexant")}</div></div>'
            f'<div class="dl-race-x" id="dl-x">⚡ {r["x"]}</div></div>')


def _hero_rebuild(P):
    r = P['rebuild']
    pcs = ['h', 'n', 'hero', 'c', 'c', 'c', 'c', 'c', 'c', 'l', 'l s', 'f']
    pieces = ''.join(f'<div class="dl-rb-p dl-rb-{c.split()[0]}{" s" if " s" in c else ""}" style="--i:{i}"></div>' for i, c in enumerate(pcs))
    return (f'<div class="dl-race dl-rb" id="dl-rb" data-n="{r["snaps"]}" data-ok="{r["ok"]}" aria-hidden="true">'
            f'<div class="dl-race-top"><span><i></i>{r["label"]}</span><button type="button" id="dl-again" tabindex="-1">↻ Ещё раз</button></div>'
            f'<div class="dl-win dl-rb-w"><div class="dl-win-b"><i></i><i></i><i></i><span>{r["url"]}</span><b class="dl-rb-code" id="dl-rb-code">502</b></div>'
            f'<div class="dl-rb-pg"><div class="dl-rb-err"><b>502</b><span>Сайт не открывается</span></div>{pieces}<div class="dl-rb-scan"></div></div></div>'
            f'<div class="dl-rb-st"><div><small>снимков в архиве</small><b id="dl-rb-n">0</b></div><div><small>родных страниц</small><b id="dl-rb-ok">0</b></div><div><small>статус</small><b id="dl-rb-s">не работает</b></div></div>'
            f'<div class="dl-race-x" id="dl-x">✓ Сайт снова работает</div></div>')


def _hero_audit(P):
    r = P['audit']
    rows = ''.join(f'<li style="--i:{i}"><i></i><span class="dl-au-bad">{b}</span><span class="dl-au-ok">{o}</span></li>' for i, (b, o) in enumerate(r['items']))
    return (f'<div class="dl-race dl-au" id="dl-au" data-from="{r["from"]}" aria-hidden="true">'
            f'<div class="dl-race-top"><span><i></i>{r["label"]}</span><button type="button" id="dl-again" tabindex="-1">↻ Ещё раз</button></div>'
            f'<div class="dl-au-g"><div class="dl-au-ring"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="52" class="bg"/><circle cx="60" cy="60" r="52" class="fg" id="dl-au-arc"/></svg>'
            f'<p><b id="dl-au-n">{r["from"]}</b><small>из 100</small></p></div><ul class="dl-au-l">{rows}</ul></div>'
            f'<div class="dl-race-x" id="dl-x">✓ Проверка пройдена</div></div>')


def _hero_plugins(P):
    r = P['plugins']
    li = ''.join(f'<li style="--i:{i}"><i></i>{t}<b>Удалить</b></li>' for i, t in enumerate(r['items']))
    return (f'<div class="dl-race dl-pg2" id="dl-pg2" data-n="{r["removed"]}" data-a="{r["from_mb"]}" data-b="{r["to_mb"]}" aria-hidden="true">'
            f'<div class="dl-race-top"><span><i></i>{r["label"]}</span><button type="button" id="dl-again" tabindex="-1">↻ Ещё раз</button></div>'
            f'<div class="dl-pg2-g"><ul class="dl-pg2-l">{li}</ul><div class="dl-pg2-m">'
            f'<div><small>убрано плагинов</small><b id="dl-pg2-n">0</b></div>'
            f'<div><small>{r["who"]}</small><b id="dl-pg2-mb">{str(r["from_mb"]).replace(".", ",")} МБ</b><span class="dl-pg2-bar"><i id="dl-pg2-bar"></i></span></div>'
            f'<div><small>ответ из кэша</small><b id="dl-pg2-s" data-a="{r["from_s"]}" data-b="{r["to_s"]}">{r["from_s"]}</b></div></div></div>'
            f'<div class="dl-race-x" id="dl-x">✓ {P["status"][0]}</div></div>')


def build(html, key):
    P = PAGES[key]
    a, b = html.find('<main>'), html.find('</main>')
    main = html[a + 6:b]
    pa, pv = main.find('<div class="wrap"><div class="prose">'), main.find('<h2 id="voprosy">')
    prose = main[pa:pv] if pa >= 0 and pv > pa else ''
    prose = re.sub(r'<figure class="svc-fig">.*?</figure>', '', prose, flags=re.S)
    prose = re.sub(r'<section class="px-sec".*?</section>', '', prose, flags=re.S)
    prose = re.sub(r'<div class="wrap"><div class="prose">\s*$', '', prose)
    if prose and not prose.rstrip().endswith('</div></div>'):
        prose += '</div></div>'
    import prose_fx
    prose = prose_fx.fx(prose)
    fq = re.search(r'<div class="svc-faq">(.*?)</div></div></div></article>', main, re.S)
    faq = (fq.group(1) if fq else '').replace('<details open>', '<details>', 1)
    faq = faq.replace('<details>', '<details class="vdk-rv-up">')

    btns = (f'<a class="vdk-b dl-b1" href="{TG}" data-goal="svc_telegram">{TGI}<span>{P["cta"]}</span></a>'
            f'<a class="vdk-b vdk-b2" href="{WA}" data-goal="whatsapp">{WAI}<span>WhatsApp</span></a>')
    nums = ''.join(f'<li class="vdk-rv-up"><b>{n}</b><span>{l}</span><small>{w}</small></li>' for n, l, w in P['nums'])
    pains = ''.join(f'<li class="dl-pain vdk-rv-up"><i>{i + 1:02d}</i><b>{t}</b><span>{d}</span></li>' for i, (t, d) in enumerate(P['pains']))
    do = ''.join(f'<li class="dl-do vdk-rv-up">{I[k]}<h3>{t}</h3><p>{d}</p></li>' for k, t, d in P['do'])
    cases = ''.join(f'<a class="dl-case vdk-rv-up" href="/cases/{s}/"><div class="dl-case-i"><img src="/assets/cases/{im}.jpg" alt="{n}" loading="lazy"></div>'
                    f'<div class="dl-case-t"><small>{sub}</small><h3>{n}</h3><div class="dl-case-m">'
                    + ''.join(f'<p><b>{v}</b><span>{l}</span></p>' for v, l in m) + '</div><span class="dl-case-go">Смотреть кейс →</span></div></a>'
                    for s, im, n, sub, m in P['cases'])
    eng = ''.join(f'<li style="--c:{c}"><i>{l}</i>{n}</li>' for c, l, n in P.get('engines', []))
    steps = ''.join(f'<li class="vdk-rv-up"><i>{i + 1}</i><b>{t}</b><span>{d}</span></li>' for i, (t, d) in enumerate(P['steps']))
    plans = ''.join(f'<li class="dl-pl{" dl-pl-hot" if hot else ""} vdk-rv-up">{("<em>" + P.get("hot", "Чаще всего берут") + "</em>") if hot else ""}<h3>{n}</h3><p class="dl-pl-s">{sub}</p>'
                    f'<p class="dl-pl-p"><b>{p}</b><small>{per}</small></p><ul>' + ''.join(f'<li>{x}</li>' for x in feats) + '</ul>'
                    f'<a class="dl-pl-b" href="{TG}" data-goal="svc_plan">Обсудить</a></li>' for n, p, per, sub, hot, feats in P['plans'])
    also = ' · '.join(f'<a href="{u}">{t}</a>' for u, t in P['also'])
    hero_art = _hero_race(P) if P['hero'] == 'race' else _hero_rebuild(P) if P['hero'] == 'rebuild' else _hero_audit(P) if P['hero'] == 'audit' else _hero_plugins(P) if P['hero'] == 'plugins' else ''

    body = f'''<div class="vdk dl" id="dl" style="--a:{P["accent"]};--ar:{P["rgb"]}">
<section class="dl-hero">
  <div class="dl-hero-bg" aria-hidden="true"></div>
  <div class="vdk-w dl-hero-in">
    <div>
      <nav class="vdk-crumb" aria-label="Хлебные крошки"><a href="/">Главная</a><span>/</span><a href="/services/">Услуги</a><span>/</span><span>{P["crumb"]}</span></nav>
      <p class="vdk-k"><i class="dl-led"></i><span id="dl-st">{P["status"][0]}</span></p>
      <h1 class="vdk-h1 dl-h1">{P["h1"]}</h1>
      <p class="vdk-sub">{P["sub"]}</p>
      <div class="vdk-btns">{btns}</div>
    </div>
    {hero_art}
  </div>
</section>

<section class="dl-nums"><div class="vdk-w"><ul>{nums}</ul></div></section>

<section class="vdk-sec"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Узнаёте?</p>
  <h2 class="vdk-rv-up">{P["pains_h"]}</h2>
  <ul class="dl-pains">{pains}</ul>
</div></section>

<section class="vdk-sec"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Что делаем</p>
  <h2 class="vdk-rv-up">{P["do_h"]}</h2>
  <ul class="dl-dos">{do}</ul>
</div></section>

<section class="vdk-sec" id="cases"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Реальные проекты</p>
  <h2 class="vdk-rv-up">{P.get("cases_h", "Цифры из наших кейсов. <em>Не обещания.</em>")}</h2>
  <div class="dl-cases" style="--n:{len(P["cases"])}">{cases}</div>
  {f'<ul class="dl-eng vdk-rv-up">{eng}</ul>' if eng else ''}
</div></section>

<section class="vdk-sec"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Как работаем</p>
  <h2 class="vdk-rv-up">{P.get("steps_h", "Сначала копия. <em>Потом всё остальное.</em>")}</h2>
  <ol class="dl-steps">{steps}</ol>
</div></section>

<section class="vdk-sec" id="tarify"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Тарифы</p>
  <h2 class="vdk-rv-up">{P["plans_h"]}</h2>
  <ul class="dl-pls">{plans}</ul>
  <p class="dl-pls-n vdk-rv-up">{P["plans_note"]}</p>
</div></section>

<section class="vdk-sec dl-txt"><div class="vdk-w">
  <p class="vdk-k vdk-rv-up">Подробно</p>
  {prose}
</div></section>

<section class="vdk-sec vdk-faq"><div class="vdk-w vdk-fmt">
  <div class="vdk-rv-up"><p class="vdk-k">Вопросы</p><h2 id="voprosy">Что спрашивают <em>про {P["about"]}.</em></h2></div>
  <div class="vdk-faq-l">{faq}</div>
</div></section>

<section class="vdk-end dl-end"><div class="vdk-w vdk-end-in">
  <h2>{P["end_h"]}</h2>
  <p>{P["end_p"]}</p>
  <div class="vdk-btns">{btns}</div>
  <p class="vdk-note">Также: {also}</p>
</div></section>
</div>
<script>{JS}</script>'''
    s = html[:a + 6] + '\n' + body + '\n' + html[b:]
    s = s.replace('<body', f'<body data-dl="1" style="--a:{P["accent"]};--ar:{P["rgb"]}"', 1)
    s = s.replace('</head>', '<meta name="theme-color" content="#07080b">\n</head>', 1)
    return s


JS = r"""
(()=>{
const R=document.getElementById('dl');if(!R)return;
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
R.querySelectorAll('.vdk-rv-up').forEach((el,i)=>{el.style.setProperty('--d',(i%4)*80+'ms');io.observe(el)});
const pg=document.getElementById('dl-pg2');if(pg){
 const li=[...pg.querySelectorAll('.dl-pg2-l li')],N=+pg.dataset.n,A=+pg.dataset.a,Bv=+pg.dataset.b,n=document.getElementById('dl-pg2-n'),mb=document.getElementById('dl-pg2-mb'),bar=document.getElementById('dl-pg2-bar'),sp=document.getElementById('dl-pg2-s'),x=document.getElementById('dl-x'),st=document.getElementById('dl-st'),st0=st.textContent;
 let tm=[],shown=false;const show=k=>{const v=A-(A-Bv)*k;mb.textContent=v.toFixed(1).replace('.',',')+' МБ';bar.style.width=(v/A*100)+'%'};
 function go(){tm.forEach(clearTimeout);tm=[];li.forEach(e=>e.classList.remove('del','gone'));x.classList.remove('on');pg.classList.remove('ok');n.textContent='0';show(0);sp.textContent=sp.dataset.a;st.textContent='Убираем лишнее…';
  li.forEach((e,i)=>{tm.push(setTimeout(()=>{e.classList.add('del');n.textContent=i+1;show((i+1)/li.length)},700+i*330));tm.push(setTimeout(()=>e.classList.add('gone'),700+i*330+320))});
  tm.push(setTimeout(()=>{pg.classList.add('ok');sp.textContent=sp.dataset.b;x.classList.add('on');st.textContent=st0},700+li.length*330+500))}
 document.getElementById('dl-again').addEventListener('click',go);
 new IntersectionObserver(es=>{if(es[0].isIntersecting&&!shown){shown=true;go()}}).observe(pg);
}
const au=document.getElementById('dl-au');if(au){
 const F=+au.dataset.from,li=[...au.querySelectorAll('.dl-au-l li')],n=document.getElementById('dl-au-n'),arc=document.getElementById('dl-au-arc'),x=document.getElementById('dl-x'),st=document.getElementById('dl-st'),st0=st.textContent;
 const L=2*Math.PI*52;arc.style.strokeDasharray=L;let tm=[],shown=false;
 const set=v=>{n.textContent=Math.round(v);arc.style.strokeDashoffset=L*(1-v/100);au.style.setProperty('--h',v>=100?1:0)};
 function go(){tm.forEach(clearTimeout);tm=[];li.forEach(e=>e.classList.remove('fix'));x.classList.remove('on');au.classList.remove('ok');set(F);st.textContent='Проверяем сайт…';
  li.forEach((e,i)=>tm.push(setTimeout(()=>{e.classList.add('fix');const v=F+(100-F)*(i+1)/li.length;const a=+n.textContent,t0=performance.now();const f=now=>{const p=Math.min(1,(now-t0)/500);set(a+(v-a)*p);if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)},900+i*650)));
  tm.push(setTimeout(()=>{au.classList.add('ok');x.classList.add('on');st.textContent=st0},900+li.length*650+400))}
 document.getElementById('dl-again').addEventListener('click',go);
 new IntersectionObserver(es=>{if(es[0].isIntersecting&&!shown){shown=true;go()}}).observe(au);
}
const rb=document.getElementById('dl-rb');if(rb){
 const N=+rb.dataset.n,OK=+rb.dataset.ok,elN=document.getElementById('dl-rb-n'),elO=document.getElementById('dl-rb-ok'),elS=document.getElementById('dl-rb-s'),code=document.getElementById('dl-rb-code'),x=document.getElementById('dl-x'),st=document.getElementById('dl-st'),st0=st.textContent;
 const ps=[...rb.querySelectorAll('.dl-rb-p')];let tm=[],shown=false;const fm=n=>Math.round(n).toLocaleString('ru-RU');
 ps.forEach(p=>{p.style.setProperty('--x',(Math.random()*260-130)+'px');p.style.setProperty('--y',(Math.random()*200-100)+'px');p.style.setProperty('--r',(Math.random()*70-35)+'deg')});
 function cnt(el,to,ms){const t0=performance.now();const f=now=>{const p=Math.min(1,(now-t0)/ms);el.textContent=fm(to*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)}
 function go(){tm.forEach(clearTimeout);tm=[];rb.classList.remove('scan','build','ok');x.classList.remove('on');elN.textContent='0';elO.textContent='0';elS.textContent='не работает';code.textContent='502';st.textContent=st0==='Сайт снова работает'?'Ищем в веб-архиве…':st0;
  tm.push(setTimeout(()=>{rb.classList.add('scan');elS.textContent='ищем';cnt(elN,N,1800)},700));
  tm.push(setTimeout(()=>{rb.classList.add('build');elS.textContent='собираем';cnt(elO,OK,2200)},2600));
  tm.push(setTimeout(()=>{rb.classList.add('ok');code.textContent='200';elS.textContent='работает';x.classList.add('on');st.textContent=st0},5000))}
 document.getElementById('dl-again').addEventListener('click',go);
 new IntersectionObserver(es=>{if(es[0].isIntersecting&&!shown){shown=true;go()}}).observe(rb);
}
const race=document.getElementById('dl-race');if(!race)return;
const B=+race.dataset.b,A=+race.dataset.a,again=document.getElementById('dl-again'),x=document.getElementById('dl-x'),st=document.getElementById('dl-st');
const W={b:race.querySelector('.dl-win-b'),a:race.querySelector('.dl-win-a')};const T={b:W.b.querySelector('.dl-t'),a:W.a.querySelector('.dl-t')};
const st0=st.textContent;let t0=0,run=false,shown=false;
const f=v=>v.toFixed(1).replace('.',',')+' с';
function reset(){for(const k of['b','a']){W[k].classList.remove('done');W[k].style.setProperty('--p','0%');W[k].querySelectorAll('[data-at]').forEach(e=>e.classList.remove('on'));T[k].textContent='0,0 с'}x.classList.remove('on')}
function go(){reset();t0=performance.now();run=true;st.textContent='Замеряем…';requestAnimationFrame(fr)}
function step(k,dur,t){const p=Math.min(1,t/dur);const e=k==='b'?p*(.6+.4*p):1-Math.pow(1-p,1.6);W[k].style.setProperty('--p',(e*100).toFixed(1)+'%');
 W[k].querySelectorAll('[data-at]').forEach(el=>{if(e*100>=+el.dataset.at)el.classList.add('on')});T[k].textContent=f(Math.min(t,dur));if(p>=1&&!W[k].classList.contains('done')){W[k].classList.add('done');T[k].textContent=f(dur)}return p>=1}
function fr(now){if(!run)return;const t=(now-t0)/1000;const da=step('a',A,t),db=step('b',B,t);if(da&&!x.classList.contains('on')){x.classList.add('on');st.textContent=st0}
 if(db){run=false;return}requestAnimationFrame(fr)}
again.addEventListener('click',go);
new IntersectionObserver(es=>{if(es[0].isIntersecting&&!shown){shown=true;setTimeout(go,600)}}).observe(race);
})();
"""

CSS = r"""
/* ── тёмные лендинги услуг (dl-) ── */
.dl{--vgold:var(--a);--vbg:#07080b}
.dl h1 em,.dl h2 em{color:var(--a)!important}
.dl .vdk-sub b{color:#fff;font-weight:600;background:linear-gradient(transparent 60%,rgba(var(--ar),.35) 60%)}
.dl .dl-b1{background:linear-gradient(135deg,#fff3,transparent),var(--a)!important;color:#140f02!important;box-shadow:0 10px 36px rgba(var(--ar),.35)!important}
.dl-hero{position:relative;min-height:calc(100svh - 70px);display:flex;align-items:center;overflow:hidden;background:#07080b}
.dl-hero-bg{position:absolute;inset:0;background:radial-gradient(60% 70% at 75% 45%,rgba(var(--ar),.13),transparent 70%),radial-gradient(40% 50% at 10% 90%,rgba(var(--ar),.06),transparent 70%)}
.dl-hero-bg::after{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.07) 1px,transparent 1px);background-size:26px 26px;-webkit-mask:radial-gradient(70% 70% at 65% 45%,#000,transparent);mask:radial-gradient(70% 70% at 65% 45%,#000,transparent)}
.dl-hero-in{position:relative;z-index:2;display:grid;grid-template-columns:1fr 1.05fr;gap:56px;align-items:center;padding:40px 0 70px}
.dl-h1{color:#f3efe6!important;font-size:clamp(44px,5.6vw,92px)!important}
.dl-h1 em{display:block;font-size:.74em}
.dl-led{display:inline-block;width:9px;height:9px;border-radius:50%;background:var(--a);box-shadow:0 0 12px var(--a);margin-right:10px;animation:dlLed 1.6s ease-in-out infinite}
@keyframes dlLed{50%{opacity:.35}}
/* гонка «до/после» */
.dl-race{position:relative;padding:16px 18px 20px;border-radius:24px;background:linear-gradient(180deg,rgba(255,255,255,.05),rgba(255,255,255,.02));box-shadow:inset 0 0 0 1px rgba(255,255,255,.09),0 30px 80px rgba(0,0,0,.5)}
.dl-race-top{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:14px;font-family:ui-monospace,Menlo,monospace;font-size:13px;color:#9aa3ab}
.dl-race-top i{display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--a);margin-right:8px;animation:dlLed 1s infinite}
.dl-race-top button{border:0;border-radius:999px;padding:8px 14px;font:600 13px/1 "Onest",sans-serif;color:#fff;background:rgba(var(--ar),.16);box-shadow:inset 0 0 0 1px rgba(var(--ar),.5);cursor:pointer;white-space:nowrap}
.dl-race-top button:hover{background:rgba(var(--ar),.3)}
.dl-race-g{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.dl-race-l{margin:0 0 8px;font-family:ui-monospace,Menlo,monospace;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:#ff7a8c}
.dl-race-l-a{color:var(--a)}
.dl-win{--p:0%;border-radius:12px;overflow:hidden;background:#0d1014;box-shadow:inset 0 0 0 1px rgba(255,255,255,.08)}
.dl-win-b{display:flex;align-items:center;gap:5px;padding:8px 10px;background:rgba(255,255,255,.04);font-family:ui-monospace,Menlo,monospace;font-size:13px;color:#7d868e}
.dl-win-b i{width:7px;height:7px;border-radius:50%;background:rgba(255,255,255,.15)}
.dl-win-b span{flex:1;min-width:0;margin-left:6px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.dl-t{font-size:15px;color:#f3efe6;font-variant-numeric:tabular-nums}
.dl-win-a .dl-t{color:var(--a)}.dl-win-b.done .dl-t{color:#ff7a8c}
.dl-win-p{height:3px;background:rgba(255,255,255,.05)}.dl-win-p span{display:block;height:100%;width:var(--p);background:#ff4860;box-shadow:0 0 10px #ff4860}
.dl-win-a .dl-win-p span{background:var(--a);box-shadow:0 0 10px var(--a)}
.dl-pg{position:relative;padding:12px;height:230px;display:flex;flex-direction:column;gap:9px}
.dl-sk{border-radius:7px;background:rgba(255,255,255,.08);opacity:0;transform:translateY(6px);transition:opacity .35s,transform .35s}
.dl-sk.on{opacity:1;transform:none}
.dl-sk-h{height:14px;width:60%}.dl-sk-hero{height:70px;background:linear-gradient(120deg,rgba(var(--ar),.25),rgba(255,255,255,.06))}
.dl-win-b~* .dl-sk-hero{background:linear-gradient(120deg,rgba(255,72,96,.18),rgba(255,255,255,.06))}
.dl-sk-row{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.dl-sk-row .dl-sk{height:56px}
.dl-sk-l{height:9px}.dl-sk-l.s{width:55%}
.dl-spin{position:absolute;left:50%;top:50%;width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;border:3px solid rgba(255,255,255,.1);border-top-color:#ff7a8c;animation:dlSpin .8s linear infinite}
.dl-win-a .dl-spin{border-top-color:var(--a)}
.dl-win.done .dl-spin{opacity:0;animation:none}
@keyframes dlSpin{to{transform:rotate(360deg)}}
.dl-race-x{position:absolute;right:22px;bottom:-18px;padding:10px 18px;border-radius:999px;background:var(--a);color:#140f02;font-weight:700;font-size:16px;box-shadow:0 12px 40px rgba(var(--ar),.5);opacity:0;transform:scale(.7) translateY(10px);transition:opacity .4s,transform .5s cubic-bezier(.2,1.6,.4,1)}
.dl-race-x.on{opacity:1;transform:none}
/* цифры */
.dl-nums{padding:40px 0 20px;background:#07080b}
.dl-nums ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:1px;border-radius:22px;overflow:hidden;background:rgba(255,255,255,.07)}
.dl-nums li{padding:26px 22px;background:#0b0d11}
.dl-nums b{display:block;font-size:clamp(24px,2.3vw,34px);font-weight:700;letter-spacing:-.02em;color:var(--a);white-space:nowrap}
.dl-nums span{display:block;margin-top:6px;font-size:15.5px;line-height:1.4;color:#d4d7da}
.dl-nums small{display:block;margin-top:6px;font-family:ui-monospace,Menlo,monospace;font-size:13px;color:#7d868e}
/* боли, что делаем */
.dl-pains,.dl-dos{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.dl-pain{padding:26px 24px;border-radius:20px;background:rgba(255,255,255,.035);box-shadow:inset 0 0 0 1px rgba(255,255,255,.07);transition:background .3s,box-shadow .3s}
.dl-pain:hover{background:rgba(255,72,96,.06);box-shadow:inset 0 0 0 1px rgba(255,72,96,.4)}
.dl-pain i{display:block;font-style:normal;font-family:ui-monospace,Menlo,monospace;font-size:13px;letter-spacing:.12em;color:#ff7a8c;margin-bottom:12px}
.dl-pain b{display:block;font-size:21px;line-height:1.25;margin-bottom:8px;color:#f3efe6}
.dl-pain span,.dl-do p{font-size:16.5px;line-height:1.55;color:#aeb4ba}
.dl-do{padding:28px 24px;border-radius:20px;background:radial-gradient(120% 120% at 0 0,rgba(var(--ar),.09),transparent 60%),rgba(255,255,255,.03);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08)}
.dl-do svg{width:34px;height:34px;color:var(--a);margin-bottom:14px}
.dl-do h3{margin:0 0 8px;font-size:21px;color:#f3efe6}.dl-do p{margin:0}
/* кейсы */
.dl-cases{display:grid;grid-template-columns:repeat(var(--n,3),1fr);gap:18px}.dl-cases[style*="--n:2"] .dl-case-i{height:300px}
.dl-case{display:flex;flex-direction:column;border-radius:22px;overflow:hidden;background:rgba(255,255,255,.035);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08);color:#f3efe6!important;text-decoration:none!important;transition:transform .3s,box-shadow .3s}
.dl-case:hover{transform:translateY(-4px);box-shadow:inset 0 0 0 1px rgba(var(--ar),.5),0 24px 60px -20px rgba(var(--ar),.3)}
.dl-case-i{height:210px;overflow:hidden;position:relative}.dl-case-i img{width:100%;height:100%;object-fit:cover;object-position:top;transition:transform .6s}
.dl-case-i::after{content:"";position:absolute;inset:auto 0 0;height:70px;background:linear-gradient(0deg,#0d0f13,transparent)}
.dl-case:hover .dl-case-i img{transform:scale(1.04)}
.dl-case-t{padding:6px 22px 22px;display:flex;flex-direction:column;flex:1}
.dl-case-t small{font-size:14px;color:#9aa3ab}.dl-case-t h3{margin:4px 0 14px;font-size:24px}
.dl-case-m{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:16px}
.dl-case-m p{margin:0;padding:12px 14px;border-radius:14px;background:rgba(255,255,255,.04)}
.dl-case-m b{display:block;font-size:20px;color:var(--a);white-space:nowrap}.dl-case-m span{font-size:13.5px;color:#9aa3ab}
.dl-case-go{margin-top:auto;font-weight:600;color:var(--a)}
.dl-eng{list-style:none;margin:28px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:10px}
.dl-eng li{display:inline-flex;align-items:center;gap:10px;padding:10px 16px 10px 10px;border-radius:999px;background:rgba(255,255,255,.04);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08);font-size:15.5px;color:#d4d7da}
.dl-eng i{display:grid;place-items:center;min-width:28px;height:28px;padding:0 5px;border-radius:8px;background:var(--c);color:#fff;font-style:normal;font-weight:800;font-size:13px}
/* шаги */
.dl-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:14px;counter-reset:s}
.dl-steps li{position:relative;padding:24px 20px;border-radius:20px;background:rgba(255,255,255,.035);box-shadow:inset 0 0 0 1px rgba(255,255,255,.07)}
.dl-steps i{display:block;font-family:var(--vserif);font-style:italic;font-size:48px;line-height:1;color:var(--a);margin-bottom:10px}
.dl-steps b{display:block;font-size:19px;color:#f3efe6;margin-bottom:6px}.dl-steps span{font-size:15.5px;line-height:1.5;color:#aeb4ba}
/* тарифы */
.dl-pls{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:16px;align-items:stretch}
.dl-pl{position:relative;display:flex;flex-direction:column;padding:28px 22px 24px;border-radius:22px;background:rgba(255,255,255,.035);box-shadow:inset 0 0 0 1px rgba(255,255,255,.09)}
.dl-pl-hot{background:linear-gradient(180deg,rgba(var(--ar),.13),rgba(var(--ar),.03));box-shadow:inset 0 0 0 1.5px rgba(var(--ar),.7),0 20px 60px rgba(var(--ar),.15)}
.dl-pl>em{position:absolute;top:-12px;left:22px;padding:5px 12px;border-radius:999px;font-style:normal;font-size:13px;font-weight:600;color:#140f02;background:var(--a)}
.dl-pl h3{margin:0;font-size:24px;color:#f3efe6}.dl-pl-s{margin:6px 0 16px;font-size:15px;color:#9aa3ab}
.dl-pl-p{margin:0 0 18px;display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}
.dl-pl-p b{font-size:32px;font-weight:700;color:#fff;letter-spacing:-.02em}.dl-pl-p small{font-size:15px;color:#9aa3ab}
.dl-pl ul{list-style:none;margin:0 0 22px;padding:0;display:flex;flex-direction:column;gap:9px;flex:1}
.dl-pl ul li{position:relative;padding-left:24px;font-size:15.5px;line-height:1.45;color:#c6cbd0}
.dl-pl ul li::before{content:"";position:absolute;left:2px;top:7px;width:11px;height:6px;border-left:2px solid var(--a);border-bottom:2px solid var(--a);transform:rotate(-45deg)}
.dl-pl-b{display:block;text-align:center;padding:14px;border-radius:14px;font-weight:600;text-decoration:none!important;color:#f3efe6!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.2);transition:background .2s}
.dl-pl-b:hover{background:rgba(255,255,255,.08)}
.dl-pl-hot .dl-pl-b{background:var(--a);color:#140f02!important;box-shadow:none}
.dl-pls-n{margin:26px 0 0;max-width:820px;font-size:16.5px;line-height:1.6;color:#aeb4ba}
/* текст услуги из md — тёмное оформление */
.dl-txt .wrap{width:auto;max-width:none;padding:0;margin:0}
.dl-txt .prose{max-width:900px;color:#c9ccd0;font-size:18px;line-height:1.7}
.dl-txt .prose h2{margin:56px 0 20px;font-size:clamp(28px,3vw,42px);line-height:1.15;color:#f3efe6}.dl-txt .prose h2:first-child{margin-top:0}
.dl-txt .prose h3{color:#f3efe6}.dl-txt .prose p,.dl-txt .prose li{color:#c9ccd0}
.dl-txt .prose strong{color:#fff;background:linear-gradient(transparent 60%,rgba(var(--ar),.28) 60%)}
.dl-txt .prose a{color:var(--a)}
.dl-txt .prose table{width:100%;border-collapse:collapse;font-size:16px}.dl-txt .prose th,.dl-txt .prose td{padding:12px 14px;border-bottom:1px solid rgba(255,255,255,.1);text-align:left;color:#c9ccd0}.dl-txt .prose th{color:#f3efe6}
.dl-txt .prose pre{background:#0d1014!important;color:#e8e8e8!important;border:0!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.1)!important;border-radius:14px;padding:16px 18px;overflow-x:auto;max-width:100%;white-space:pre}
.dl-txt .prose code{background:rgba(255,255,255,.06)!important;color:#e8e8e8!important}.dl-txt .prose pre code{background:none!important;white-space:pre}
.dl-txt .pr-cards li,.dl-txt .pr-steps li,.dl-txt .pr-q,.dl-txt .pr-h3{background:rgba(255,255,255,.035);border-color:rgba(255,255,255,.08);box-shadow:none;color:#aeb4ba}
.dl-txt .pr-cards li strong,.dl-txt .pr-steps li strong,.dl-txt .pr-q strong,.dl-txt .pr-h3 h3{color:#f3efe6;background:none}
.dl-txt .pr-h3 h3{border-left-color:var(--a)}.dl-txt .pr-steps li::before{background:var(--a);color:#140f02}
.dl-txt .pr-note{background:rgba(var(--ar),.07);border-left-color:var(--a);color:#d4d7da}
.dl-txt .pr-sub{color:var(--a)}.dl-txt .pr-more a{border-color:var(--a);color:var(--a)!important}.dl-txt .pr-more a:hover{background:var(--a);color:#140f02!important}
.dl .vdk-note a{color:var(--a)}
.dl-txt .prose{background:none!important;border:0!important;box-shadow:none!important;padding:0!important}
.dl-txt .svc-toc{display:block;margin:0 0 40px;padding:20px 22px;border-radius:18px;background:rgba(255,255,255,.035)!important;border:0!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.08)}
.dl-txt .svc-toc b{display:block;font-size:13px;text-transform:uppercase;letter-spacing:.08em;color:var(--a);margin-bottom:12px}
.dl-txt .svc-toc ol{display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0;list-style:none}
.dl-txt .svc-toc li{margin:0;padding:0}.dl-txt .svc-toc li::before{display:none}
.dl-txt .svc-toc a{display:inline-flex;padding:8px 15px;border-radius:999px;background:rgba(255,255,255,.05)!important;border:0!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);color:#d4d7da!important;font-size:15px;text-decoration:none}
.dl-txt .svc-toc a:hover{box-shadow:inset 0 0 0 1px var(--a);color:var(--a)!important}
.dl-txt .tbl{background:none!important;border:0!important;box-shadow:none!important;overflow-x:auto;max-width:100%;border-radius:16px}
.dl-txt .tbl table,.dl-txt .prose table{background:rgba(255,255,255,.03)!important}
.dl-txt .prose tr,.dl-txt .prose thead,.dl-txt .prose tbody{background:none!important}
.dl-txt .prose th{background:rgba(255,255,255,.05)!important}
/* сцена «сборка из кусочков» */
.dl-rb-pg{position:relative;height:270px;padding:12px;display:grid;grid-template-columns:repeat(6,1fr);grid-template-rows:14px 10px 74px 50px 50px 9px 9px 18px;gap:8px;overflow:hidden}
.dl-rb-p{border-radius:7px;background:rgba(255,255,255,.09);opacity:0;transform:translate(var(--x),var(--y)) rotate(var(--r)) scale(.6);transition:transform .9s cubic-bezier(.2,.9,.3,1.15),opacity .5s;transition-delay:calc(var(--i)*120ms)}
.dl-rb-h{grid-column:1/4}.dl-rb-n{grid-column:1/7;height:6px;align-self:center}.dl-rb-hero{grid-column:1/7;background:linear-gradient(120deg,rgba(var(--ar),.35),rgba(255,255,255,.06))}
.dl-rb-c{grid-column:span 2}.dl-rb-l{grid-column:1/7}.dl-rb-l.s{grid-column:1/5}.dl-rb-f{grid-column:1/7;background:rgba(255,255,255,.05)}
.dl-rb.build .dl-rb-p{opacity:1;transform:none}
.dl-rb-err{position:absolute;inset:0;z-index:2;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;background:#0d1014;transition:opacity .5s}
.dl-rb-err b{font-size:56px;font-weight:800;color:#ff4860;text-shadow:0 0 30px rgba(255,72,96,.6);letter-spacing:-.02em}
.dl-rb-err span{font-size:15px;color:#9aa3ab}
.dl-rb.build .dl-rb-err{opacity:0}
.dl-rb-scan{position:absolute;left:0;right:0;top:-40%;height:40%;z-index:3;background:linear-gradient(180deg,transparent,rgba(var(--ar),.18),rgba(var(--ar),.5) 98%,transparent);opacity:0;pointer-events:none}
.dl-rb.scan .dl-rb-scan{animation:dlScan 1.1s linear 2}
@keyframes dlScan{0%{top:-40%;opacity:1}100%{top:100%;opacity:1}}
.dl-rb-code{color:#ff7a8c}.dl-rb.ok .dl-rb-code{color:var(--a)}
.dl-rb.ok .dl-rb-w{box-shadow:inset 0 0 0 1px rgba(var(--ar),.5),0 0 50px rgba(var(--ar),.15)}
.dl-rb-st{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:14px}
.dl-rb-st div{padding:12px 14px;border-radius:14px;background:rgba(255,255,255,.04)}
.dl-rb-st small{display:block;font-family:ui-monospace,Menlo,monospace;font-size:13px;color:#8a939b;text-transform:uppercase;letter-spacing:.06em}
.dl-rb-st b{display:block;margin-top:4px;font-size:22px;font-weight:700;color:#f3efe6;font-variant-numeric:tabular-nums}
.dl-rb.ok .dl-rb-st div:last-child b{color:var(--a)}
@media (max-width:700px){.dl-rb-pg{height:210px;grid-template-rows:12px 8px 52px 36px 36px 8px 8px 12px;gap:6px}.dl-rb-st b{font-size:17px}.dl-rb-st div{padding:10px}.dl-rb-err b{font-size:44px}}
@media (prefers-reduced-motion:reduce){.dl-rb-p{transition:none}}
/* сцена «проверка сайта» */
.dl-au-g{display:grid;grid-template-columns:170px 1fr;gap:22px;align-items:center}
.dl-au-ring{position:relative;width:170px;height:170px}
.dl-au-ring svg{width:100%;height:100%;transform:rotate(-90deg)}
.dl-au-ring circle{fill:none;stroke-width:10}.dl-au-ring .bg{stroke:rgba(255,255,255,.08)}
.dl-au-ring .fg{stroke:#ff7a8c;stroke-linecap:round;transition:stroke .4s;filter:drop-shadow(0 0 8px rgba(255,122,140,.5))}
.dl-au.ok .dl-au-ring .fg{stroke:var(--a);filter:drop-shadow(0 0 10px rgba(var(--ar),.7))}
.dl-au-ring p{position:absolute;inset:0;margin:0;display:flex;flex-direction:column;align-items:center;justify-content:center}
.dl-au-ring b{font-size:46px;font-weight:800;color:#f3efe6;line-height:1;font-variant-numeric:tabular-nums}.dl-au.ok .dl-au-ring b{color:var(--a)}
.dl-au-ring small{font-size:14px;color:#8a939b;margin-top:4px}
.dl-au-l{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
.dl-au-l li{position:relative;display:flex;align-items:center;gap:12px;min-height:44px;padding:8px 14px;border-radius:12px;background:rgba(255,72,96,.07);box-shadow:inset 0 0 0 1px rgba(255,72,96,.25);transition:background .4s,box-shadow .4s}
.dl-au-l li i{flex:none;width:18px;height:18px;border-radius:50%;background:#ff4860;box-shadow:0 0 10px rgba(255,72,96,.7);position:relative;transition:background .3s}
.dl-au-l li i::after{content:"!";position:absolute;inset:0;display:grid;place-items:center;font-style:normal;font-weight:800;font-size:12px;color:#fff}
.dl-au-l span{font-size:15px;line-height:1.3;transition:opacity .3s}
.dl-au-bad{color:#f1c3ca}.dl-au-ok{position:absolute;left:44px;right:14px;opacity:0;color:#e8f6ff}
.dl-au-l li.fix{background:rgba(var(--ar),.08);box-shadow:inset 0 0 0 1px rgba(var(--ar),.35)}
.dl-au-l li.fix i{background:var(--a);box-shadow:0 0 10px rgba(var(--ar),.8)}.dl-au-l li.fix i::after{content:"✓";color:#04131a}
.dl-au-l li.fix .dl-au-bad{opacity:0}.dl-au-l li.fix .dl-au-ok{opacity:1}
@media (max-width:700px){.dl-au-g{grid-template-columns:1fr;gap:14px}.dl-au-ring{width:120px;height:120px;margin:0 auto}.dl-au-ring b{font-size:34px}.dl-au-l span{font-size:14px}}
/* сцена «лишние плагины» */
.dl-pg2-g{display:grid;grid-template-columns:1.15fr 1fr;gap:18px;align-items:start}
.dl-pg2-l{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:5px;height:300px;overflow:hidden;align-content:flex-start}
.dl-pg2-l li{display:flex;align-items:center;gap:10px;flex:none;height:30px;padding:0 10px;border-radius:9px;background:rgba(255,255,255,.05);box-shadow:inset 0 0 0 1px rgba(255,255,255,.07);font-size:14px;color:#d4d7da;overflow:hidden;transition:opacity .3s,transform .3s,height .3s,margin .3s,padding .3s,background .2s}
.dl-pg2-l li i{width:8px;height:8px;border-radius:50%;background:#ff7a8c;flex:none}
.dl-pg2-l li b{margin-left:auto;font-size:13px;font-weight:600;color:#ff7a8c;opacity:.75}
.dl-pg2-l li.del{background:rgba(255,72,96,.14);transform:translateX(30px);opacity:0}
.dl-pg2-l li.gone{height:0;margin-top:-5px}
.dl-pg2-l::after{content:"Своя тема: только нужное";display:none}
.dl-pg2.ok .dl-pg2-l{background:radial-gradient(70% 60% at 50% 40%,rgba(var(--ar),.12),transparent 70%);border-radius:14px}
.dl-pg2.ok .dl-pg2-l::after{display:grid;place-items:center;height:100%;font-family:var(--vserif);font-style:italic;font-size:26px;color:var(--a);text-align:center}
.dl-pg2-m{display:flex;flex-direction:column;gap:10px}
.dl-pg2-m>div{padding:14px 16px;border-radius:14px;background:rgba(255,255,255,.04)}
.dl-pg2-m small{display:block;font-family:ui-monospace,Menlo,monospace;font-size:13px;color:#8a939b;text-transform:uppercase;letter-spacing:.05em}
.dl-pg2-m b{display:block;margin-top:4px;font-size:28px;font-weight:700;color:#f3efe6;font-variant-numeric:tabular-nums}
.dl-pg2.ok .dl-pg2-m b{color:var(--a)}
.dl-pg2-bar{display:block;height:6px;margin-top:10px;border-radius:9px;background:rgba(255,255,255,.08);overflow:hidden}
.dl-pg2-bar i{display:block;height:100%;width:100%;border-radius:9px;background:linear-gradient(90deg,var(--a),#ff7a8c);transition:width .3s}
@media (max-width:700px){.dl-pg2-g{grid-template-columns:1fr}.dl-pg2-l{height:200px}.dl-pg2-m{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.dl-pg2-m>div{padding:10px}.dl-pg2-m b{font-size:17px}.dl-pg2-m small{font-size:13px;letter-spacing:0;text-transform:none}.dl-pg2-bar{display:none}}
@media (max-width:1100px){.dl-hero-in{grid-template-columns:1fr;gap:34px}.dl-nums ul{grid-template-columns:repeat(3,1fr)}.dl-pains,.dl-dos,.dl-cases{grid-template-columns:1fr 1fr}.dl-steps{grid-template-columns:repeat(3,1fr)}.dl-pls{grid-template-columns:1fr 1fr}}
@media (max-width:700px){.dl-hero{min-height:0}.dl-hero-in{padding:20px 0 50px}.dl-race{padding:12px 12px 26px}.dl-race-g{gap:8px}.dl-pg{height:170px;padding:8px;gap:6px}.dl-sk-hero{height:44px}.dl-sk-row .dl-sk{height:36px}.dl-win-b span{display:none}.dl-win-b i{display:none}
 .dl-nums ul{grid-template-columns:1fr 1fr}.dl-nums li{padding:18px 14px;min-width:0}.dl-nums b{font-size:20px;white-space:normal}.dl-nums span{font-size:14px}.dl-nums li:last-child{grid-column:1/-1}.dl-txt .prose{font-size:17px}.dl-pains,.dl-dos,.dl-cases,.dl-steps,.dl-pls{grid-template-columns:1fr}.dl-pls{gap:26px}.dl-race-top span{font-size:12px}.dl-race-x{right:12px;font-size:14px}}
@media (prefers-reduced-motion:reduce){.dl-led,.dl-race-top i,.dl-spin{animation:none}}
"""
# тёмные шапка и подвал — как у «Веб-доктора», акцент страницы через --a/--ar на body
_dark = re.findall(r'body\[data-vdk\][^{]*\{[^}]*\}', vd_page.CSS)
CSS += '\n'.join(r.replace('body[data-vdk]', 'body[data-dl]').replace('#e2b65e', 'var(--a)').replace('#ff3d57', 'var(--a)').replace('255,61,87', 'var(--ar)')
                 for r in _dark if 'vdnav' not in r) + '\n'
CSS += 'body[data-dl] .nx-hdr a.ddnav{color:#fff;background:rgba(53,224,194,.2);box-shadow:inset 0 0 0 1px rgba(53,224,194,.6)}\nbody[data-dl] .nx-hdr a.vdnav{color:#fff;background:rgba(255,61,87,.22);box-shadow:inset 0 0 0 1px rgba(255,61,87,.6)}\n'
