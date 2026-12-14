# 12.12.2026 (Ник, макет «Сайты на 1С-Битрикс для серьёзных бизнес-задач»): шаблон страницы услуги в новом дизайне.
# Берёт собранную страницу услуги, сохраняет её текст (SEO), вопросы и блок связи, а сверху строит новые блоки.
# Данные страниц — в PAGES (пока bitrix). Цифры — только из src/cases.mjs.
import re

S = 'fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"'
def ic(d, vb=24):
    return f'<svg viewBox="0 0 {vb} {vb}" {S}>{d}</svg>'

I = {
  'laptop': ic('<rect x="4" y="5" width="16" height="11" rx="1.2"/><path d="M2 19h20"/>'),
  'sliders': ic('<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>'),
  'swap': ic('<path d="M4 8h14m-4-4 4 4-4 4M20 16H6m4-4-4 4 4 4"/>'),
  'gauge': ic('<path d="M4.5 17a8.5 8.5 0 1 1 15 0"/><path d="m12 13 4-5"/><circle cx="12" cy="13" r="1.2"/>'),
  'link': ic('<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>'),
  'shield': ic('<path d="M12 3 5 6v5.5c0 4.4 3 7.9 7 9.5 4-1.6 7-5.1 7-9.5V6z"/><path d="m9 12 2.2 2.2L15.5 10"/>'),
  'cart': ic('<path d="M3 4h2l2.4 11h10.2l2-8H6.3"/><circle cx="9" cy="19" r="1.4"/><circle cx="17" cy="19" r="1.4"/>'),
  'layers': ic('<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>'),
  'gear': ic('<circle cx="12" cy="12" r="3.2"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M5.3 18.7l2.1-2.1M16.6 7.4l2.1-2.1"/>'),
  'chart': ic('<path d="M4 20h16M7 20v-5M11 20v-8M15 20v-11M19 20V6"/>'),
  'code': ic('<path d="m8 8-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/>'),
  'db': ic('<ellipse cx="12" cy="6" rx="7" ry="2.6"/><path d="M5 6v12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V6M5 12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6"/>'),
  'grid': ic('<rect x="4" y="4" width="7" height="7" rx="1"/><rect x="13" y="4" width="7" height="7" rx="1"/><rect x="4" y="13" width="7" height="7" rx="1"/><rect x="13" y="13" width="7" height="7" rx="1"/>'),
  'page': ic('<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>'),
  'rocket': ic('<path d="M5 15c-1 1-1.5 3.5-1.5 5.5 2 0 4.5-.5 5.5-1.5M9 15l-3-3c1.5-4 5-8 12-8.5C17.5 10.5 13.5 14 9.5 15.5z"/><circle cx="14.5" cy="9.5" r="1.6"/>'),
  'diamond': ic('<path d="M7 4h10l4 5-9 11L3 9z"/><path d="M3 9h18M9.5 4 12 20l2.5-16"/>'),
  'hands': ic('<path d="m11 7-2-2-6 6 2 2M13 7l2-2 6 6-2 2"/><path d="m5 13 5 5c.8.8 2 .8 2.8 0l5.7-5.7M9 9l3-3 4 4"/>'),
  'server': ic('<rect x="4" y="4" width="16" height="6" rx="1.4"/><rect x="4" y="14" width="16" height="6" rx="1.4"/><path d="M7.5 7h.01M7.5 17h.01"/>'),
  'bolt': ic('<path d="M13 3 5 14h6l-1 7 8-11h-6z"/>'),
  'mail': ic('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 6 8 7 8-7"/>'),
  'chat': ic('<path d="M4 5h16v11H9l-5 4z"/><path d="M8.5 10.5h.01M12 10.5h.01M15.5 10.5h.01"/>'),
  'arrow': ic('<path d="M5 12h13m-5-6 6 6-6 6"/>'),
  'brush': ic('<path d="M20 4 10 14M9 15c-2 0-4 1.5-4 4 0 1-1 2-2 2 1.5 1 3.2 1 5 0 2-1 3-3 3-4.5z"/><path d="m13 11 2 2"/>'),
  'refresh': ic('<path d="M20 11a8 8 0 0 0-14-5l-2 2M4 13a8 8 0 0 0 14 5l2-2"/><path d="M4 4v4h4M20 20v-4h-4"/>'),
  'cap': ic('<path d="m12 4 10 5-10 5L2 9z"/><path d="M6 11v5c2 2 10 2 12 0v-5M22 9v6"/>'),
  'search': ic('<circle cx="11" cy="11" r="6.5"/><path d="m16 16 5 5"/>'),
  'wp': ic('<circle cx="12" cy="12" r="9"/><path d="M5 8.5 9 19l3-8 3 8 3.8-10.5M3.5 8.5h4M10.5 8.5h4"/>'),
  'home': ic('<path d="m4 11 8-7 8 7v9h-5v-6H9v6H4z"/>'),
}

PAGES = {
 'services/bitrix': {
  'crumb': '1С-Битрикс',
  'h1': 'Сайты на 1С-Битрикс <em>для серьёзных бизнес-задач.</em>',
  'lead': 'Разработка, развитие и поддержка проектов на 1С-Битрикс. От корпоративных сайтов до крупных интернет-магазинов с тысячами товаров, интеграциями и сложной логикой.',
  'screen': '1С-Битрикс',
  'tiles': ['cart', 'layers', 'gear', 'chart', 'code', 'db'],
  'do': [
    ('laptop', 'Разработка и запуск сайтов', 'Корпоративные сайты, каталоги, интернет-магазины на своём шаблоне.'),
    ('sliders', 'Развитие и доработка', 'Новые разделы, фильтры, подбор товара, корзина-заявка.'),
    ('swap', 'Перенос и восстановление', 'Переезд на новый сервер без потери адресов, восстановление проекта и данных.'),
    ('gauge', 'Оптимизация и скорость', 'Настройка сервера, кэша, агентов и базы данных.'),
    ('link', 'Интеграции', 'CRM, выгрузки цен и остатков, оплата, уведомления в Telegram.'),
    ('shield', 'Поддержка и сопровождение', 'Обновления, резервные копии, безопасность и стабильная работа.'),
  ],
  'cases': [
    {'slug': 'ommatech', 'mark': '<span class="sv-omma"><i></i><i></i><i></i>OMMATECH</span>', 'title': 'Восстановление и развитие крупного каталога',
     'm': [('layers', '33 325', 'товаров'), ('grid', '228', 'разделов'), ('page', '2 876', 'страниц брендов')],
     'text': 'Собрали каталог заново после потери сайта, перенесли на чистый 1С-Битрикс и сохранили 98 % адресов, по которым приходили из Яндекса.'},
    {'slug': 'electricbrakes', 'mark': '<span class="sv-eb">electricbrakes</span>', 'title': 'Новый b2b-сайт для промышленного оборудования',
     'm': [('cart', '250', 'товаров'), ('link', '315', 'старых адресов'), ('page', '0', 'дублей title')],
     'text': 'Сделали сайт на 1С-Битрикс с подбором по моменту и корзиной-заявкой. Все 315 старых адресов работают.'},
  ],
  'why': [
    ('rocket', 'Опыт и экспертиза', 'Знаем Битрикс изнутри: ядро, модули, шаблоны и типичные грабли.'),
    ('layers', 'Комплексный подход', 'От осмотра и задачи до запуска, сервера и дальнейшего развития.'),
    ('diamond', 'Практические результаты', 'Измеримые цифры: адреса, скорость, товары, заявки.'),
    ('hands', 'Долгосрочное сотрудничество', 'Остаёмся рядом после запуска и помогаем проекту расти.'),
  ],
  'steps': [
    ('Изучаем задачу', 'Смотрим ядро, PHP, модули, базу и шаблон. Разбираемся в целях бизнеса.'),
    ('Предлагаем решение', 'Письменный разбор: что работает, что сломано, что делать первым.'),
    ('Реализуем', 'Разрабатываем и настраиваем на копии, проверяем каждую страницу.'),
    ('Запускаем и развиваем', 'Переключаем без простоя, по желанию берём на поддержку.'),
  ],
  'tech': [
    ('code', '1С-Битрикс', 'Архитектура, модули, свой шаблон на стандартных компонентах.'),
    ('server', 'Серверы и Linux', '«Веб-окружение», nginx, PHP 8.x, перенос и настройка.'),
    ('db', 'Базы данных', 'Производительность, чистка, резервные копии.'),
    ('bolt', 'Кэш и агенты', 'Агенты на cron, автокэширование, ускорение.'),
    ('shield', 'Почта и безопасность', 'SPF и DKIM, письма с форм доходят, защита проекта.'),
  ],
  'consult': ('Нужна консультация <em>по 1С-Битрикс?</em>', 'Расскажите о вашем проекте — подскажем решение и оценим сроки.'),
 },
 'services/wordpress': {
  'crumb': 'WordPress', 'about': 'WordPress',
  'h1': 'WordPress. Сайт, который <em>работает на ваш бизнес.</em>',
  'lead': 'Создаём сайты, интернет-магазины и цифровые проекты на WordPress. Делаем удобный дизайн, полезные функции, настраиваем скорость и при необходимости восстанавливаем работу сайта.',
  'hero': 'shots', 'shots': [('komnatyspb', 'komnatyspb.ru'), ('tkanimix-demo', 'rebornlab.ru/demo/tkanimix'), ('vakacademy', 'vak.academy'), ('progressive', 'progressive-economy.ru')],
  'btn2': ('Примеры работ', '#cases'),
  'kinds_h': 'Что можно создать на WordPress',
  'kinds': [('komnatyspb', 'laptop', 'Корпоративный сайт', 'Для компании, услуг и бренда'),
            ('funlight', 'cart', 'Интернет-магазин', 'С удобным каталогом и оплатой'),
            ('journalvak', 'cap', 'Образовательный проект', 'Курсы, обучение, оплата'),
            ('progressive-journal', 'page', 'Медийный сайт / журнал', 'Статьи, исследования, публикации')],
  'do_h': 'Что мы умеем',
  'do': [
    ('laptop', 'Разработка сайта с нуля', 'Продуманная структура, дизайн и весь необходимый функционал.'),
    ('brush', 'Редизайн и свой шаблон', 'Современный дизайн, своя тема без лишних плагинов.'),
    ('cart', 'Интернет-магазин на WooCommerce', 'Каталог, корзина, оплата, доставка и нужные интеграции.'),
    ('refresh', 'Восстановление и ремонт', 'Возвращаем сайт к работе, исправляем ошибки, чистим после взлома.'),
    ('gauge', 'Оптимизация и скорость', 'Кэш, картинки, база, лишние плагины и файлы на хостинге.'),
    ('gear', 'Обновления и поддержка', 'WordPress, плагины, PHP 8.x, защита и резервные копии.'),
  ],
  'cases_layout': 'grid',
  'cases': [
    {'slug': 'tkanimix', 'img': 'tkanimix-demo', 'mark': '<span class="sv-tm">Tkani<b>Mix</b></span>', 'title': 'После атаки на хостинг',
     'text': 'Вернули сайт, починили тему под PHP 8.4, убрали 15 263 лишних файла, перевели картинки в WebP. Страница отдаётся за 0,04 с вместо 0,5–0,9 с.'},
    {'slug': 'komnatyspb', 'img': 'komnatyspb', 'mark': '<span class="sv-sr">Комнаты</span>', 'title': 'Сайт мини-отеля',
     'text': 'Своя тема вместо упавшего Битрикса: номера с ценами и галереями, бронирование TravelLine, 20 ответов в FAQ. Страница из кэша — 0,6 с.'},
    {'slug': 'progressive-economy', 'img': 'progressive', 'mark': '<span class="sv-sr">Прогрессивная экономика</span>', 'title': 'Научный журнал',
     'text': 'Выгрузка OAI-PMH на 912 статей, файлы Crossref на 820, ORCID у 479 авторов сверены с реестром, JATS XML для каждой статьи.'},
    {'slug': 'funlight', 'img': 'funlight', 'mark': '<span class="sv-fl">FUNLIGHT</span>', 'title': 'Магазин электротехники',
     'text': 'За 2 дня: объём на хостинге 86 → 18 ГБ, PHP 8.2, раздел без кэша 12 → 2,7 с, плагинов 54 → 23. Ни одна карточка товара не удалена.'},
    {'slug': 'vellum', 'img': 'vellum', 'mark': '<span class="sv-sr">Веллум</span>', 'title': 'Галерея русского искусства',
     'text': 'Вернули сайт, ужали с 23 до 5,3 ГБ, перевели с PHP 7.4 на 8.3. Страница отдаётся за 0,09 с вместо 1,2 с, битых картинок нет.'},
    {'slug': 'helvetart-influencegallery', 'img': 'helvetart', 'mark': '<span class="sv-sr">HelvetArt + Influence</span>', 'title': 'Два сайта галерей',
     'text': 'Вычистили взлом и 7 251 спам-сообщение, освободили 29 ГБ на хостинге, перевели с PHP 5.6 на 8.3.'},
  ],
  'why_h': 'Сайт должен быть <em>удобным</em> и для посетителей, и для владельца',
  'why': [
    ('sliders', 'Удобное управление', 'Легко обновлять тексты, товары и страницы.'),
    ('bolt', 'Быстрая работа', 'Сайт грузится быстро и стабильно на любых устройствах.'),
    ('link', 'Интеграции', 'Оплата, бронирование, доставка, CRM и другие сервисы.'),
    ('search', 'Видимость в поиске', 'Описания, разметка, карта сайта, один H1 на странице.'),
    ('shield', 'Безопасность', 'Защита входа, резервные копии, обновления.'),
  ],
  'steps': [
    ('Обсуждаем задачу', 'Уточняем цели, требования и пожелания.'),
    ('Предлагаем решение', 'Подбираем подход, составляем план работ и сроки.'),
    ('Реализуем', 'Разрабатываем, настраиваем и проверяем каждую страницу.'),
    ('Запускаем и сопровождаем', 'Передаём готовый сайт, по желанию берём на поддержку.'),
  ],
  'tech': [
    ('wp', 'WordPress', 'Разработка, настройка, своя тема.'),
    ('cart', 'WooCommerce', 'Интернет-магазины и расширения.'),
    ('code', 'PHP', 'Современные версии, совместимость старых тем.'),
    ('db', 'Базы данных', 'Оптимизация, чистка, резервные копии.'),
    ('server', 'Серверы', 'Настройка хостинга, перенос сайтов.'),
    ('shield', 'Бэкапы и защита', 'Резервное копирование и безопасность.'),
  ],
  'consult': ('Обсудим <em>ваш проект?</em>', 'Расскажите о задаче — предложим подходящее решение.'),
 },
}

CSS = r"""
/* ── страница услуги в новом дизайне (svc_page.py) ── */
.sv{--g:#1f6b2a;--g2:#2f8f3a;--g3:#4cc24f;--gs:#e4efe3;--ink:#16191b;--ink2:#3b4146;--mute:#5d656b;--line:rgba(22,25,27,.1);font-family:"Onest",system-ui,sans-serif;color:var(--ink)}
.sv *{box-sizing:border-box}.sv svg{display:block}
.sv-w{width:min(1320px,100% - 48px);margin-inline:auto}
@media (max-width:640px){.sv-w{width:calc(100% - 36px)}}
.sv em{font-family:"Cormorant",Georgia,serif;font-style:italic;font-weight:600;color:var(--g);font-size:1.1em;letter-spacing:-.01em}
.sv-k{display:flex;align-items:center;gap:14px;margin:0 0 22px;font-size:17px;font-weight:600}
.sv-k::before{content:"";width:38px;height:2px;background:var(--g2)}
/* герой */
.sv-hero{position:relative;overflow:hidden;background:radial-gradient(60% 60% at 75% 40%,#fff,transparent 70%),url(/nx/img/mountains.svg) right -80px bottom -20px/1100px auto no-repeat,linear-gradient(180deg,#f2f5f3,#f6f7f6)}
.sv-hero-in{display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:center;min-height:520px;padding:26px 0 40px}
.sv-crumb{display:flex;align-items:center;gap:8px;font-size:13.5px;color:var(--mute);margin-bottom:26px}
.sv-crumb a{color:var(--mute)}.sv-crumb a:hover{color:var(--g)}.sv-crumb svg{width:16px;height:16px}
.sv h1{margin:0;font-size:clamp(38px,4.6vw,64px);line-height:1;font-weight:600;letter-spacing:-.035em}
.sv h1 em{display:block}
.sv-lead{margin:26px 0 0;max-width:520px;padding-left:20px;border-left:2.5px solid var(--g2);font-size:17.5px;line-height:1.55;color:var(--ink2)}
.sv-btns{display:flex;gap:14px;flex-wrap:wrap;margin-top:30px}
.sv-btn{display:inline-flex;align-items:center;gap:10px;height:54px;padding:0 26px;border-radius:12px;background:var(--g);color:#fff!important;font-weight:600;font-size:16px;text-decoration:none!important;box-shadow:0 14px 30px -14px rgba(31,107,42,.7);transition:background .2s,transform .2s}
.sv-btn:hover{background:#174f20;transform:translateY(-2px)}.sv-btn svg{width:18px;height:18px}
.sv-btn.o{background:#fff;color:var(--g)!important;border:1.5px solid var(--g2);box-shadow:none}.sv-btn.o:hover{background:var(--gs)}
/* иллюстрация: ноутбук на камне и стеклянные плитки */
.sv-art{position:relative;height:440px}
.sv-rock{position:absolute;left:12%;right:6%;bottom:8px;height:110px;border-radius:50% 50% 46% 46%/60% 60% 40% 40%;background:radial-gradient(120% 90% at 40% 20%,#c9ccc6,#8d928b 60%,#6f746d);box-shadow:0 30px 40px -20px rgba(30,40,35,.45)}
.sv-rock::after{content:"";position:absolute;inset:-30px -10px auto;height:60px;background:radial-gradient(40% 70% at 15% 80%,#5aa84a 0 40%,transparent 41%),radial-gradient(30% 60% at 85% 85%,#3d8a3a 0 40%,transparent 41%);opacity:.9}
.sv-lap{position:absolute;left:50%;bottom:92px;width:min(400px,78%);transform:translateX(-50%) perspective(1200px) rotateY(-14deg) rotateX(4deg);transform-origin:50% 100%}
.sv-scr{position:relative;aspect-ratio:16/10;border-radius:14px 14px 4px 4px;background:#141a17;padding:12px;box-shadow:0 30px 60px -30px rgba(0,0,0,.6),inset 0 0 0 2px #2b332f}
.sv-scr>div{height:100%;border-radius:6px;background:radial-gradient(90% 80% at 50% 110%,#5fd65a,#1f8a2e 45%,#0f4a19 90%);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;color:#fff;overflow:hidden;position:relative}
.sv-scr>div::after{content:"";position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,255,255,.16),transparent 40%)}
.sv-scr i{display:grid;place-items:center;width:58px;height:58px;border-radius:50%;background:#d5232b;font-style:normal;font-weight:800;font-size:28px;box-shadow:0 0 0 5px rgba(255,255,255,.85),0 10px 24px -8px rgba(0,0,0,.6)}
.sv-scr b{font-size:clamp(22px,2.6vw,32px);font-weight:800;letter-spacing:-.02em;text-transform:uppercase;text-shadow:0 2px 10px rgba(0,0,0,.35)}
.sv-base{height:14px;margin:0 -7%;border-radius:2px 2px 14px 14px;background:linear-gradient(180deg,#e7eaec,#b5bbbf);box-shadow:0 18px 24px -14px rgba(0,0,0,.5)}
.sv-tile{position:absolute;display:grid;place-items:center;width:76px;height:76px;border-radius:18px;background:rgba(233,247,231,.72);border:1px solid rgba(76,194,79,.45);box-shadow:0 18px 34px -18px rgba(31,107,42,.6),inset 0 1px 0 #fff;backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);color:var(--g);animation:svFloat 6s ease-in-out infinite}
.sv-tile svg{width:38px;height:38px}
.sv-tile:nth-child(1){left:2%;top:4%}.sv-tile:nth-child(2){left:-2%;top:33%;animation-delay:-1s}.sv-tile:nth-child(3){left:4%;top:61%;animation-delay:-2s}
.sv-tile:nth-child(4){right:2%;top:2%;animation-delay:-3s}.sv-tile:nth-child(5){right:-1%;top:30%;animation-delay:-4s}.sv-tile:nth-child(6){right:3%;top:58%;animation-delay:-5s}
@keyframes svFloat{50%{transform:translateY(-8px)}}
/* что делаем */
.sv-sec{padding:56px 0}
.sv-do{display:grid;grid-template-columns:repeat(6,1fr);gap:14px}
.sv-card{background:#fbfcfb;border:1px solid var(--line);border-radius:16px;padding:20px 18px;box-shadow:0 1px 2px rgba(20,30,25,.04),0 16px 34px -26px rgba(20,40,30,.35);transition:transform .25s,box-shadow .25s}
.sv-card:hover{transform:translateY(-3px);box-shadow:0 1px 2px rgba(20,30,25,.04),0 24px 40px -24px rgba(20,40,30,.4)}
.sv-card svg{width:34px;height:34px;color:var(--g);margin-bottom:14px}
.sv-card b{display:block;font-size:16.5px;line-height:1.25;margin-bottom:8px}
.sv-card span{display:block;font-size:14px;line-height:1.45;color:var(--mute)}
/* кейсы */
.sv-cases{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.sv-case{position:relative;display:grid;grid-template-columns:1.15fr 1fr;min-height:250px;border-radius:20px;overflow:hidden;background:#fbfcfb;border:1px solid var(--line);box-shadow:0 1px 2px rgba(20,30,25,.05),0 22px 44px -28px rgba(20,40,30,.45);text-decoration:none!important;color:var(--ink)!important;transition:transform .3s}
.sv-case:hover{transform:translateY(-4px)}
.sv-case-t{position:relative;z-index:1;padding:24px 10px 24px 26px}
.sv-case h3{margin:14px 0 14px;font-size:20px;line-height:1.25;font-weight:600}
.sv-case-m{display:flex;gap:20px;margin-bottom:14px}
.sv-case-m div{display:flex;align-items:center;gap:8px}.sv-case-m svg{width:24px;height:24px;color:var(--g)}
.sv-case-m b{display:block;font-size:19px;letter-spacing:-.02em;line-height:1}.sv-case-m small{display:block;font-size:12px;color:var(--mute)}
.sv-case p{margin:0;font-size:14.5px;line-height:1.5;color:var(--ink2)}
.sv-case-i{position:relative}
.sv-case-i img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:left top}
.sv-case-i::before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,#fbfcfb 0,rgba(251,252,251,0) 40%)}
.sv-go{position:absolute;right:18px;bottom:18px;z-index:2;width:44px;height:44px;border-radius:50%;background:#fff;display:grid;place-items:center;box-shadow:0 8px 20px -8px rgba(0,0,0,.45);color:var(--ink)}
.sv-go svg{width:18px;height:18px}.sv-case:hover .sv-go{background:var(--g2);color:#fff}
.sv-omma{font-weight:800;font-size:22px;letter-spacing:-.01em;display:inline-flex;align-items:center}
.sv-omma i{display:inline-block;width:6px;height:19px;background:#d9262b;transform:skewX(-20deg);margin-right:-3px}.sv-omma i:nth-child(3){margin-right:7px}
.sv-eb{font-weight:600;font-size:24px;letter-spacing:-.03em}
/* почему мы */
.sv-why{background:linear-gradient(90deg,rgba(246,247,246,.96) 0 28%,rgba(246,247,246,.82)),url(/nx/img/mountains.svg) center bottom/1600px auto no-repeat,#eef3f0;border-block:1px solid var(--line)}
.sv-why-in{display:grid;grid-template-columns:300px 1fr;gap:30px;align-items:center}
.sv-why h2,.sv-h2{margin:0;font-size:clamp(28px,3vw,40px);line-height:1.08;font-weight:600;letter-spacing:-.03em}
.sv-why ul,.sv-tech{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr)}
.sv-why li,.sv-tech li{padding:4px 22px;border-left:1px solid var(--line)}
.sv-why svg,.sv-tech svg{width:34px;height:34px;color:var(--g);margin-bottom:12px}
.sv-why b,.sv-tech b{display:block;font-size:16.5px;margin-bottom:6px}
.sv-why span,.sv-tech span{display:block;font-size:14.5px;line-height:1.45;color:var(--ink2)}
/* как работаем */
.sv-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:0;counter-reset:st}
.sv-steps li{position:relative;padding:0 46px 0 0;counter-increment:st}
.sv-steps li::before{content:counter(st);display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--g2);color:#fff;font-weight:700;margin-bottom:14px}
.sv-steps li:not(:last-child)::after{content:"";position:absolute;right:16px;top:10px;width:16px;height:16px;border-top:2px solid var(--ink);border-right:2px solid var(--ink);transform:rotate(45deg)}
.sv-steps b{display:block;font-size:17px;margin-bottom:6px}.sv-steps span{display:block;font-size:14.5px;line-height:1.45;color:var(--ink2)}
.sv-tech{grid-template-columns:repeat(5,1fr)}
.sv-tech li:first-child,.sv-why li:first-child{border-left:0;padding-left:0}
/* подробно */
.sv-more{padding-top:10px}
.sv-more .prose{max-width:860px}
.sv-more>.sv-w>h2{margin:0 0 6px}
/* вопросы + консультация */
.sv-faqbox{display:grid;grid-template-columns:1.25fr 1fr;gap:28px;align-items:start}
.sv-faqbox details{background:#fbfcfb;border:1px solid var(--line);border-radius:14px;margin:0 0 10px;padding:0 18px}
.sv-faqbox summary{cursor:pointer;list-style:none;padding:15px 30px 15px 0;position:relative;font-weight:600;font-size:15.5px}
.sv-faqbox summary::-webkit-details-marker{display:none}
.sv-faqbox summary::after{content:"+";position:absolute;right:0;top:10px;font-size:24px;font-weight:400;color:var(--ink);transition:transform .2s}
.sv-faqbox details[open] summary::after{transform:rotate(45deg)}
.sv-faqbox .faq-a{padding:0 0 16px;font-size:15px;line-height:1.55;color:var(--ink2)}
.sv-cons{position:sticky;top:100px;border-radius:20px;overflow:hidden;padding:30px 30px 34px;min-height:300px;background:linear-gradient(90deg,#fbfcfb 0 45%,rgba(251,252,251,.4)),url(/nx/img/mountains.svg) right bottom/900px auto no-repeat,#eef3f0;border:1px solid var(--line);box-shadow:0 22px 44px -28px rgba(20,40,30,.45)}
.sv-cons svg{width:34px;height:34px;color:var(--g);margin-bottom:16px}
.sv-cons h3{margin:0 0 12px;font-size:26px;line-height:1.15;font-weight:600;letter-spacing:-.02em;max-width:320px}
.sv-cons p{margin:0 0 22px;color:var(--ink2);max-width:300px;font-size:15px}
/* адаптив */
@media (max-width:1180px){.sv-do{grid-template-columns:repeat(3,1fr)}.sv-why-in{grid-template-columns:1fr}.sv-tech{grid-template-columns:repeat(3,1fr);row-gap:24px}.sv-tech li:nth-child(4){border-left:0;padding-left:0}}
@media (max-width:1000px){.sv-hero-in{grid-template-columns:1fr;min-height:0}.sv-art{height:380px}.sv-cases{grid-template-columns:1fr}.sv-faqbox{grid-template-columns:1fr}.sv-cons{position:static}
 .sv-steps{grid-template-columns:1fr 1fr;row-gap:28px}.sv-steps li:nth-child(2)::after{display:none}}
@media (max-width:640px){
 .sv-sec{padding:40px 0}.sv-do{grid-template-columns:1fr 1fr;gap:10px}.sv-card{padding:16px 14px}.sv-card b{font-size:15px}.sv-card span{font-size:13px}
 .sv-art{height:300px}.sv-lap{width:58%}.sv-more code{overflow-wrap:anywhere;word-break:break-word}.sv-tile{width:56px;height:56px;border-radius:14px}.sv-tile svg{width:28px;height:28px}
 .sv-case{grid-template-columns:1fr}.sv-case-i{height:170px;order:-1}.sv-case-i::before{background:linear-gradient(0deg,#fbfcfb 0,rgba(251,252,251,0) 50%)}.sv-case-m{gap:14px}
 .sv-why ul,.sv-tech{grid-template-columns:1fr}.sv-why li,.sv-tech li{border-left:0;padding:14px 0;border-top:1px solid var(--line);display:grid;grid-template-columns:44px 1fr;column-gap:12px}.sv-why li svg,.sv-tech li svg{grid-row:span 2;margin:0}
 .sv-steps{grid-template-columns:1fr}.sv-steps li{padding:0}.sv-steps li::after{display:none}
 .sv-lead{font-size:16.5px}.sv-btn{flex:1;justify-content:center}
}

/* ── 12.12 вечер: WordPress-вариант и широкий текст ── */
.sv-why ul{grid-template-columns:repeat(var(--n,4),1fr)}
.sv-tech{grid-template-columns:repeat(var(--n,5),1fr)}
.sv-shots{height:470px}
.sv-shot{position:absolute;margin:0;width:56%;border-radius:12px;overflow:hidden;background:#fff;border:1px solid rgba(22,25,27,.12);box-shadow:0 30px 50px -28px rgba(20,40,30,.55),0 4px 10px -4px rgba(0,0,0,.12);transition:transform .4s}
.sv-shot figcaption{display:flex;align-items:center;gap:5px;height:24px;padding:0 10px;background:#f1f3f2;border-bottom:1px solid rgba(22,25,27,.08);font-size:11px;color:#6b7378}
.sv-shot figcaption i{width:7px;height:7px;border-radius:50%;background:#d4d8d6}.sv-shot figcaption span{margin-left:8px}
.sv-shot img{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;object-position:top}
.sv-shot.s0{left:0;top:4%;transform:rotate(-3deg);z-index:2}
.sv-shot.s1{right:0;top:0;transform:rotate(2.5deg);z-index:1}
.sv-shot.s2{left:8%;bottom:4%;transform:rotate(1.5deg);z-index:3}
.sv-shot.s3{right:2%;bottom:0;transform:rotate(-2deg);z-index:4}
.sv-shots:hover .sv-shot.s3{transform:rotate(-2deg) translateY(-6px)}
.sv-kinds{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.sv-kind{border-radius:16px;overflow:hidden;background:#fbfcfb;border:1px solid var(--line);box-shadow:0 16px 34px -26px rgba(20,40,30,.4)}
.sv-kind-i{height:150px;overflow:hidden;background:#e9eeeb}.sv-kind-i img{width:100%;height:100%;object-fit:cover;object-position:top;transition:transform .6s}
.sv-kind:hover .sv-kind-i img{transform:scale(1.04)}
.sv-kind-t{display:flex;gap:14px;align-items:center;padding:16px 18px}.sv-kind-t svg{width:30px;height:30px;color:var(--g);flex:none}
.sv-kind-t p{margin:0}.sv-kind-t b{display:block;font-size:16.5px}.sv-kind-t span{display:block;font-size:13.5px;color:var(--mute)}
.sv-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.sv-gc{position:relative;display:flex;flex-direction:column;border-radius:18px;overflow:hidden;background:#fbfcfb;border:1px solid var(--line);box-shadow:0 20px 40px -28px rgba(20,40,30,.45);color:var(--ink)!important;text-decoration:none!important;transition:transform .3s}
.sv-gc:hover{transform:translateY(-4px)}
.sv-gc-i{height:190px;overflow:hidden;position:relative}.sv-gc-i img{width:100%;height:100%;object-fit:cover;object-position:top}
.sv-gc-i::after{content:"";position:absolute;inset:auto 0 0;height:60px;background:linear-gradient(0deg,#fbfcfb,rgba(251,252,251,0))}
.sv-gc-t{padding:4px 22px 70px}
.sv-gc h3{margin:8px 0 10px;font-size:19px;font-weight:600}
.sv-gc p{margin:0;font-size:14.5px;line-height:1.5;color:var(--ink2)}
.sv-tm{font-family:"Cormorant",Georgia,serif;font-style:italic;font-weight:600;font-size:28px;color:#3d4a44}.sv-tm b{color:#c0485e}
.sv-sr{font-weight:700;font-size:20px;letter-spacing:-.02em;color:#24302b}
.sv-fl{font-weight:800;font-size:21px;letter-spacing:.04em;color:#e2591f}
/* текст услуги — по ширине меню */
.sv-more .wrap{max-width:none;width:min(1320px,100% - 48px);padding:0;margin-inline:auto}
.sv-more .prose{max-width:none}
@media (max-width:1180px){.sv-why ul{grid-template-columns:repeat(3,1fr);row-gap:24px}.sv-tech{grid-template-columns:repeat(3,1fr)}.sv-kinds{grid-template-columns:1fr 1fr}.sv-grid{grid-template-columns:1fr 1fr}}
@media (max-width:1000px){.sv-shots{height:420px;max-width:640px;margin-inline:auto;width:100%}}
@media (max-width:640px){.sv-more .wrap{width:calc(100% - 36px)}.sv-why ul,.sv-tech{grid-template-columns:1fr}.sv-kinds,.sv-grid{grid-template-columns:1fr}.sv-shots{height:270px}.sv-shot figcaption{height:18px}.sv-shot figcaption span{display:none}.sv-kind-i{height:130px}}
"""


def build(html, key):
    P = PAGES[key]
    a, b = html.find('<main>'), html.find('</main>')
    main = html[a + 6:b]
    # из старой страницы берём: основной текст (SEO), вопросы, смежные услуги, блок связи
    pa = main.find('<div class="wrap"><div class="prose">')
    pv = main.find('<h2 id="voprosy">')
    prose = main[pa:pv]
    prose = re.sub(r'<figure class="svc-fig">.*?</figure>', '', prose, flags=re.S)
    prose = re.sub(r'<section class="px-sec".*?</section>', '', prose, flags=re.S)
    prose = re.sub(r'<div class="wrap"><div class="prose">\s*$', '', prose)
    if not prose.rstrip().endswith('</div></div>'):
        prose += '</div></div>'
    import prose_fx
    prose = prose_fx.fx(prose)
    fq = re.search(r'<div class="svc-faq">(.*?)</div></div></div></article>', main, re.S)
    faq = fq.group(1) if fq else ''
    faq = faq.replace('<details open>', '<details>', 1)
    rel = re.search(r'<section class="sec" style="padding-top:20px">.*?</section>', main, re.S)
    task = re.search(r'<section class="sec" id="task".*?</section>', main, re.S)

    if P.get('hero') == 'shots':
        sh = ''.join(f'<figure class="sv-shot s{i}"><figcaption><i></i><i></i><i></i><span>{d}</span></figcaption><img src="/assets/cases/{im}.jpg" alt=""></figure>' for i, (im, d) in enumerate(P['shots']))
        art = f'<div class="sv-art sv-shots" aria-hidden="true">{sh}</div>'
    else:
        tiles = ''.join(f'<span class="sv-tile">{I[t]}</span>' for t in P['tiles'])
        art = f'<div class="sv-art" aria-hidden="true">{tiles}<div class="sv-rock"></div><div class="sv-lap"><div class="sv-scr"><div><i>Б</i><b>{P["screen"]}</b></div></div><div class="sv-base"></div></div></div>'
    b2t, b2h = P.get('btn2', ('Наши кейсы', '/cases/'))
    kinds = ''
    if P.get('kinds'):
        kk = ''.join(f'<div class="sv-kind"><div class="sv-kind-i"><img src="/assets/cases/{im}.jpg" alt="" loading="lazy"></div><div class="sv-kind-t">{I[i]}<p><b>{t}</b><span>{d}</span></p></div></div>' for im, i, t, d in P['kinds'])
        kinds = f'<section class="sv-sec" style="padding-bottom:0"><div class="sv-w"><p class="sv-k">{P["kinds_h"]}</p><div class="sv-kinds">{kk}</div></div></section>'
    do = ''.join(f'<div class="sv-card">{I[i]}<b>{t}</b><span>{d}</span></div>' for i, t, d in P['do'])
    grid = P.get('cases_layout') == 'grid'
    cases = ''
    for c in P['cases']:
        im = c.get('img', c['slug'])
        if grid:
            cases += (f'<a class="sv-gc" href="/cases/{c["slug"]}/"><div class="sv-gc-i"><img src="/assets/cases/{im}.jpg" alt="" loading="lazy"></div>'
                      f'<div class="sv-gc-t">{c["mark"]}<h3>{c["title"]}</h3><p>{c["text"]}</p></div><span class="sv-go">{I["arrow"]}</span></a>')
        else:
            ms = ''.join(f'<div>{I[i]}<p><b>{n}</b><small>{l}</small></p></div>' for i, n, l in c['m'])
            cases += (f'<a class="sv-case" href="/cases/{c["slug"]}/"><div class="sv-case-t">{c["mark"]}<h3>{c["title"]}</h3>'
                      f'<div class="sv-case-m">{ms}</div><p>{c["text"]}</p></div>'
                      f'<div class="sv-case-i"><img src="/assets/cases/{im}.jpg" alt="" loading="lazy"></div><span class="sv-go">{I["arrow"]}</span></a>')
    why = ''.join(f'<li>{I[i]}<b>{t}</b><span>{d}</span></li>' for i, t, d in P['why'])
    why_h = P.get('why_h', 'Почему выбирают <em>REBORN LAB</em>')
    steps = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in P['steps'])
    tech = ''.join(f'<li>{I[i]}<b>{t}</b><span>{d}</span></li>' for i, t, d in P['tech'])
    ch, cp = P['consult']
    nw, nt = len(P['why']), len(P['tech'])
    new = f'''
<div class="sv">
<section class="sv-hero"><div class="sv-w sv-hero-in">
  <div>
    <nav class="sv-crumb" aria-label="Хлебные крошки"><a href="/" aria-label="Главная">{I["home"]}</a>›<a href="/">Главная</a>›<a href="/services/">Услуги</a>›<span>{P["crumb"]}</span></nav>
    <h1>{P["h1"]}</h1>
    <p class="sv-lead">{P["lead"]}</p>
    <div class="sv-btns"><a class="sv-btn" href="#task">Обсудить проект {I["arrow"]}</a><a class="sv-btn o" href="{b2h}">{b2t}</a></div>
  </div>
  {art}
</div></section>
{kinds}
<section class="sv-sec"><div class="sv-w"><p class="sv-k">{P.get("do_h", "Что мы делаем")}</p><div class="sv-do">{do}</div></div></section>
<section class="sv-sec" id="cases" style="padding-top:0"><div class="sv-w"><p class="sv-k">Реальные проекты</p><div class="{"sv-grid" if grid else "sv-cases"}">{cases}</div></div></section>
<section class="sv-sec sv-why"><div class="sv-w sv-why-in"><h2>{why_h}</h2><ul style="--n:{nw}">{why}</ul></div></section>
<section class="sv-sec"><div class="sv-w"><p class="sv-k">Как мы работаем</p><ol class="sv-steps">{steps}</ol></div></section>
<section class="sv-sec" style="padding-top:10px;border-top:1px solid var(--line)"><div class="sv-w"><p class="sv-k">Техническая экспертиза</p><ul class="sv-tech" style="--n:{nt}">{tech}</ul></div></section>
</div>
<section class="sv sv-more"><div class="sv-w"><p class="sv-k" style="font-family:Onest,sans-serif">Подробно о работе с {P.get("about", P["crumb"])}</p></div>
{prose}
</section>
<div class="sv"><section class="sv-sec"><div class="sv-w"><p class="sv-k" id="voprosy">Частые вопросы</p>
<div class="sv-faqbox"><div>{faq}</div>
<aside class="sv-cons">{I["chat"]}<h3>{ch}</h3><p>{cp}</p><a class="sv-btn" href="#task">Обсудить проект {I["arrow"]}</a></aside></div>
</div></section></div>
{rel.group(0) if rel else ''}
{task.group(0) if task else ''}
'''
    if P.get('layout') in TOPS:
        k = new.index('<section class="sv sv-more">')
        if P.get('noprose'):  # макет уже содержит весь текст страницы — второй раз его не показываем
            k = new.index('</section>', k) + len('</section>')
        new = TOPS[P['layout']](P) + '\n' + new[k:]
    return html[:a + 6] + new + html[b:]


# ── страница «Обновление PHP» (Ник 12.12, макет «Обновим PHP на вашем сайте — быстро и безопасно») ──
I['leaf'] = ic('<path d="M5 19c0-8 5-13 15-14-1 10-6 15-14 15"/><path d="M5 19 13 11"/>')
I['puzzle'] = ic('<path d="M10 4h4v3a2 2 0 1 0 4 0V7h2v5h-3a2 2 0 1 0 0 4h3v4H4V7h6z"/>')
I['warn'] = ic('<path d="M12 4 2.5 20h19z"/><path d="M12 10v4.5M12 17.5h.01"/>')
I['check'] = ic('<circle cx="12" cy="12" r="9"/><path d="m8 12.3 2.7 2.7L16 9.7"/>')

PAGES['services/php-update'] = {
  'layout': 'php', 'crumb': 'Обновление PHP', 'about': 'обновлением PHP',
  'h1': 'Обновим PHP на вашем сайте — <em>быстро и безопасно.</em>',
  'lead': 'Переведём сайт на современную версию PHP, чтобы он работал быстрее, стабильнее и безопаснее. Сначала проверяем тему и плагины под новой версией на копии, правим то, что сломается, и только потом переключаем.',
  'gains': [('bolt', 'Быстрее', 'Новые версии PHP работают быстрее на том же сервере.'),
            ('shield', 'Безопаснее', 'Для PHP 7.4 исправления безопасности больше не выходят.'),
            ('layers', 'Стабильнее', 'Убираем код, который на новой версии роняет страницы.'),
            ('leaf', 'Актуально', 'Новые WordPress, WooCommerce и модули требуют PHP 8.')],
  'steps': [('Проверяем', 'сайт, тему и плагины'), ('Обновляем PHP', 'на копии и правим код'), ('Тестируем', 'страницы, формы, админку'), ('Запускаем', 'и передаём результат')],
  'when': [('code', 'Сайт стал медленно работать'), ('warn', 'В админке плашка «Требуется обновление PHP»'), ('puzzle', 'Не устанавливаются или не обновляются плагины'),
           ('server', 'Хостинг отключает старую версию'), ('chart', 'Хотите, чтобы сайт работал быстрее и стабильнее')],
  'cases': [
    {'slug': 'vellum', 'img': 'vellum', 'mark': '<span class="sv-sr">Веллум</span>', 'title': 'PHP 7.4 → 8.3',
     'text': 'Галерея: код темы исправлен под PHP 8, старая форма подписки перенесена, WordPress обновлён до 7.2. Страница 0,09 с вместо 1,2 с.'},
    {'slug': 'helvetart-influencegallery', 'img': 'helvetart', 'mark': '<span class="sv-sr">HelvetArt + Influence</span>', 'title': 'PHP 5.6 → 8.3',
     'text': 'Платную тему и конструкторы без лицензии поправили вручную в десяти местах, прошли 118–121 страницу админки каждого сайта — ни одной ошибки.'},
    {'slug': 'funlight', 'img': 'funlight', 'mark': '<span class="sv-fl">FUNLIGHT</span>', 'title': 'Переход на PHP 8.2',
     'text': 'Магазин электротехники на WooCommerce: PHP 8.2, объём на хостинге 86 → 18 ГБ, раздел без кэша 12 → 2,7 с.'},
    {'slug': 'tkanimix', 'img': 'tkanimix-demo', 'mark': '<span class="sv-tm">Tkani<b>Mix</b></span>', 'title': 'Починка под PHP 8.4',
     'text': '«Критическая ошибка» на PHP 8.4: старый конструктор виджетов и функция без скобок в шапке темы. Исправили, сайт работает.'},
  ],
  'result': ['Актуальная версия PHP (например, 8.3 или 8.4)', 'Стабильная и быстрая работа сайта', 'Совместимость с нужными плагинами и модулями', 'Проверка и настройка окружения на сервере'],
  'consult': ('Хотите обновить <em>PHP на своём сайте?</em>', 'Пришлите адрес — посмотрим версию, тему и плагины и скажем, что нужно поправить.'),
  # нужны общему шаблону
  'do': [], 'why': [], 'tech': [], 'tiles': [], 'screen': '', 'cases_layout': 'grid',
}


def php_top(P):
    gains = ''.join(f'<li>{I[i]}<b>{t}</b><span>{d}</span></li>' for i, t, d in P['gains'])
    steps = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in P['steps'])
    when = ''.join(f'<div class="sv-card ph-w">{I[i]}<span>{t}</span></div>' for i, t in P['when'])
    cases = ''.join(f'<a class="sv-gc" href="/cases/{c["slug"]}/"><div class="sv-gc-i"><img src="/assets/cases/{c["img"]}.jpg" alt="" loading="lazy"></div>'
                    f'<div class="sv-gc-t">{c["mark"]}<h3>{c["title"]}</h3><p>{c["text"]}</p></div><span class="sv-go">{I["arrow"]}</span></a>' for c in P['cases'])
    res = ''.join(f'<li>{I["check"]}{t}</li>' for t in P['result'])
    term = ''.join(f'<li>{I["check"]}{t}</li>' for t in ('Проверка совместимости', 'Обновление PHP', 'Тестирование', 'Запуск'))
    ch, cp = P['consult']
    return f'''
<div class="sv ph">
<section class="sv-hero"><div class="sv-w sv-hero-in">
  <div>
    <nav class="sv-crumb" aria-label="Хлебные крошки"><a href="/" aria-label="Главная">{I["home"]}</a>›<a href="/">Главная</a>›<a href="/services/">Услуги</a>›<span>{P["crumb"]}</span></nav>
    <p class="sv-k">Обновление PHP</p>
    <h1>{P["h1"]}</h1>
    <p class="sv-lead">{P["lead"]}</p>
    <div class="sv-btns"><a class="sv-btn" href="#task">Обсудить обновление {I["arrow"]}</a><a class="sv-btn o" href="#more">Узнать подробнее</a></div>
  </div>
  <div class="sv-art ph-art" aria-hidden="true"><div class="sv-rock"></div>
    <div class="sv-lap"><div class="sv-scr"><div class="ph-scr"><b>PHP</b><svg viewBox="0 0 120 60"><path d="M6 52C40 50 70 40 104 10" fill="none" stroke="#7dff8a" stroke-width="6" stroke-linecap="round"/><path d="M86 8h20v20" fill="none" stroke="#7dff8a" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div><div class="sv-base"></div></div>
    <div class="ph-badge old"><b>PHP 7.4</b><small>устаревшая версия</small></div>
    <div class="ph-badge new"><b>PHP <i>8.4</i></b><small>современная версия {I["check"]}</small></div>
  </div>
</div></section>
<section class="sv-sec ph-gains-s"><div class="sv-w"><ul class="ph-gains">{gains}</ul></div></section>
<section class="sv-sec"><div class="sv-w ph-how">
  <div class="ph-term" aria-hidden="true"><div class="ph-term-bar"><i></i><i></i><i></i></div><p>Сайт</p><ul>{term}</ul></div>
  <div><p class="sv-k">Как мы это делаем</p><h2 class="sv-h2">Обновление без рисков <em>и лишних забот</em></h2>
  <p class="ph-p">Всё берём на себя: загружаем сайт под новой версией на том же хостинге, не трогая рабочий, находим места, которые упадут, правим их и только потом переключаем.</p></div>
  <ol class="sv-steps ph-steps">{steps}</ol>
</div></section>
<section class="sv-sec ph-when-s"><div class="sv-w"><p class="sv-k">Когда стоит обновить PHP</p><h2 class="sv-h2">Актуальная версия PHP <em>решает сразу несколько задач.</em></h2><div class="ph-when">{when}</div></div></section>
<section class="sv-sec" id="cases"><div class="sv-w"><p class="sv-k">Реальные проекты</p><div class="sv-grid ph-cases">{cases}</div></div></section>
<section class="sv-sec" style="padding-top:0"><div class="sv-w ph-res">
  <div><p class="sv-k">Результат</p><h2 class="sv-h2">Современный, быстрый <em>и защищённый сайт.</em></h2><p class="ph-p">Сайт работает на актуальной версии PHP и готов к обновлениям движка и новым задачам.</p></div>
  <ul class="ph-check">{res}</ul>
  <div class="ph-ok"><b>PHP 8.4</b>{I["check"]}</div>
</div></section>
<section class="sv-sec" style="padding-top:0"><div class="sv-w"><div class="ph-cta">{I["chat"]}<div><h3>{ch}</h3><p>{cp}</p></div><a class="sv-btn" href="#task">Обсудить проект {I["arrow"]}</a></div></div></section>
</div>
<span id="more"></span>'''


CSS += r"""
/* ── страница PHP ── */
.ph-scr{background:radial-gradient(90% 80% at 50% 110%,#3fae45,#17652a 45%,#0b3a14 90%)!important;flex-direction:row!important;gap:4px!important}
.ph-scr b{font-style:italic;font-size:clamp(30px,4vw,52px)!important;text-transform:none!important}
.ph-scr svg{width:34%;height:auto;margin-top:-18%}
.ph-badge{position:absolute;padding:12px 16px;border-radius:14px;line-height:1.15;box-shadow:0 18px 34px -18px rgba(0,0,0,.45)}
.ph-badge b{display:block;font-size:20px;font-style:italic}.ph-badge small{display:flex;align-items:center;gap:6px;font-size:12px}
.ph-badge.old{left:4%;top:36%;background:rgba(40,46,44,.82);color:#fff;backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}
.ph-badge.new{right:0;top:2%;background:#fff;color:var(--ink)}.ph-badge.new i{color:var(--g2);font-style:italic}.ph-badge.new small{color:var(--g)}.ph-badge svg{width:16px;height:16px;color:var(--g3)}
.ph-gains-s{padding:26px 0 40px;border-bottom:1px solid var(--line)}
.ph-gains{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr)}
.ph-gains li{padding:0 26px;border-left:1px solid var(--line)}.ph-gains li:first-child{border:0;padding-left:0}
.ph-gains svg{width:36px;height:36px;color:var(--g);margin-bottom:12px}.ph-gains b{display:block;font-size:20px;margin-bottom:6px}.ph-gains span{display:block;font-size:14.5px;color:var(--ink2);line-height:1.45}
.ph-how{display:grid;grid-template-columns:1fr 1fr;gap:20px 50px;align-items:center}
.ph-term{border-radius:20px;min-height:300px;padding:22px 26px;background:linear-gradient(135deg,#1f2a25,#121815);color:#e9f1ec;box-shadow:0 30px 50px -30px rgba(0,0,0,.6);grid-row:span 2;position:relative;overflow:hidden}
.ph-term::after{content:"";position:absolute;right:-60px;bottom:-60px;width:240px;height:240px;border-radius:50%;background:radial-gradient(closest-side,rgba(76,194,79,.35),transparent)}
.ph-term-bar{display:flex;gap:7px;margin-bottom:22px}.ph-term-bar i{width:11px;height:11px;border-radius:50%;background:#ff5f57}.ph-term-bar i:nth-child(2){background:#febc2e}.ph-term-bar i:nth-child(3){background:#28c840}
.ph-term p{margin:0 0 14px;font-size:20px;font-weight:600}
.ph-term ul{list-style:none;margin:0;padding:0;display:grid;gap:14px}.ph-term li{display:flex;align-items:center;gap:12px;font-size:17px}.ph-term svg{width:24px;height:24px;color:#5fd65a}
.ph-p{margin:16px 0 0;font-size:16.5px;line-height:1.55;color:var(--ink2);max-width:560px}
.ph-steps{grid-template-columns:repeat(4,1fr)!important;background:#fbfcfb;border:1px solid var(--line);border-radius:16px;padding:20px 22px;box-shadow:0 18px 36px -28px rgba(20,40,30,.4)}
.ph-steps li{padding-right:30px!important}.ph-steps li::after{right:10px!important}.ph-steps b{font-size:15.5px}.ph-steps span{font-size:13.5px}
.ph-when-s{background:linear-gradient(180deg,rgba(246,247,246,.9),rgba(246,247,246,.6)),url(/nx/img/mountains.svg) right bottom/1300px auto no-repeat}
.ph-when{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;margin-top:26px}
.ph-w span{font-size:15.5px!important;color:var(--ink)!important;line-height:1.4!important}
.ph-cases{grid-template-columns:repeat(4,1fr)}
.ph-res{display:grid;grid-template-columns:1.1fr 1fr auto;gap:40px;align-items:center}
.ph-check{list-style:none;margin:0;padding:0 0 0 36px;border-left:1px solid var(--line);display:grid;gap:14px}
.ph-check li{display:flex;gap:10px;align-items:center;font-size:15.5px}.ph-check svg{width:22px;height:22px;color:var(--g2);flex:none}
.ph-ok{display:flex;align-items:center;gap:14px;padding:30px 34px;border-radius:20px;background:radial-gradient(120% 120% at 100% 0,#cfeecb,#f3f9f2 60%);border:1px solid var(--line);box-shadow:0 22px 40px -28px rgba(20,40,30,.45)}
.ph-ok b{font-size:30px;font-style:italic;font-weight:700}.ph-ok svg{width:52px;height:52px;color:#fff;background:var(--g3);border-radius:50%;padding:8px}
.ph-cta{display:flex;align-items:center;gap:22px;padding:30px 34px;border-radius:20px;background:linear-gradient(90deg,#f1f7f0 0 50%,rgba(241,247,240,.5)),url(/nx/img/mountains.svg) right bottom/900px auto no-repeat,#eaf2e9;border:1px solid var(--line)}
.ph-cta>svg{width:46px;height:46px;color:var(--g);flex:none}.ph-cta div{flex:1}.ph-cta h3{margin:0 0 6px;font-size:26px;font-weight:600;letter-spacing:-.02em}.ph-cta p{margin:0;color:var(--ink2)}
@media (max-width:1180px){.ph-when{grid-template-columns:repeat(3,1fr)}.ph-cases{grid-template-columns:1fr 1fr}.ph-res{grid-template-columns:1fr 1fr}.ph-ok{display:none}}
@media (max-width:1000px){.ph-how{grid-template-columns:1fr}.ph-term{grid-row:auto;min-height:0}.ph-gains{grid-template-columns:1fr 1fr;row-gap:26px}.ph-gains li:nth-child(3){border:0;padding-left:0}.ph-steps{grid-template-columns:1fr 1fr!important;row-gap:18px}.ph-steps li:nth-child(2)::after{display:none}}
@media (max-width:640px){.ph-when{grid-template-columns:1fr 1fr}.ph-cases{grid-template-columns:1fr}.ph-res{grid-template-columns:1fr;gap:22px}.ph-check{border:0;padding:0}.ph-steps{grid-template-columns:1fr!important}.ph-steps li::after{display:none}
 .ph-cta{flex-direction:column;align-items:flex-start;padding:24px}.ph-badge b{font-size:16px}.ph-badge{padding:8px 11px}.ph-badge.old{top:40%}.ph-gains li{padding:0 14px}.ph-gains b{font-size:17px}}
"""


# ── страница «Перенос с Тильды» (Ник 12.12, макет «Перенесём сайт с Тильды на полноценную платформу») ──
PAGES['services/tilda-migration'] = {
  'layout': 'tilda', 'crumb': 'Перенос с Тильды', 'about': 'переносом с Тильды',
  'h1': 'Перенесём сайт с Тильды <em>на полноценную платформу.</em>',
  'lead': 'Сохраним дизайн, тексты, адреса и позиции в поиске, а заодно дадим сайту больше возможностей для развития. Файлы, заявки и сервер станут вашими.',
  'gains': [('layers', 'Больше возможностей', 'Каталог, личный кабинет, своя логика заказа, интеграции.'),
            ('bolt', 'Лёгкие страницы', 'На последнем проекте главная: 470 КБ на Тильде → около 20 КБ.'),
            ('chart', 'SEO сохраняем', 'Те же адреса, тексты и заголовки, переадресации там, где нужно.'),
            ('server', 'Сайт — ваш', 'Файлы, копии, заявки и хостинг в России у вас, а не у конструктора.')],
  'when': ['Нужен каталог товаров или расширенная структура', 'Хотите подключить интеграции: CRM, оплату, выгрузки',
           'Важно развивать SEO и получать больше трафика', 'Нужна гибкость в дизайне и функционале', 'Хотите держать сайт и данные у себя'],
  'steps': [('Анализируем сайт', 'Изучаем страницы, контент, формы и задачи.'), ('Создаём новую версию', 'Пересобираем каждую страницу в том же дизайне: свой код или WordPress.'),
            ('Переносим контент', 'Тексты, картинки, адреса страниц, настраиваем переадресации.'), ('Запускаем и проверяем', 'Вес страниц, формы, SEO — и передаём готовый сайт.')],
  'result': ['Сохраняем внешний вид и структуру', 'Переносим весь контент', 'Сохраняем адреса и позиции в поиске', 'Подключаем нужные интеграции и функции', 'Сайт готов к развитию и новым задачам'],
  'cases': [
    {'slug': 'journal-vak', 'img': 'journalvak', 'mark': '<span class="sv-sr">Журнал в ВАК</span>', 'title': 'Курс: с конструктора на свой сайт',
     'text': 'WordPress со своей темой, оплата Т-Банк с «Долями», письма от домена сайта, документы по 152-ФЗ переписаны.'},
    {'slug': 'paradigma', 'img': 'paradigma', 'mark': '<span class="sv-sr">Paradigma Car Service</span>', 'title': 'Тот же дизайн без конструктора',
     'text': 'Демо новой главной для сайта на Тильде: фирменные цвета, оборудование и обучение в одном экране, товары и FAQ.'},
  ],
  'consult': ('Не уверены, нужна ли <em>вам миграция?</em>', 'Расскажите о проекте — подскажем, стоит ли уходить с Тильды. Иногда честный ответ: пока не нужно.'),
  'do': [], 'why': [], 'tech': [], 'tiles': [], 'screen': '', 'cases_layout': 'grid',
}


def tilda_top(P):
    gains = ''.join(f'<li>{I[i]}<b>{t}</b><span>{d}</span></li>' for i, t, d in P['gains'])
    when = ''.join(f'<li>{I["check"]}{t}</li>' for t in P['when'])
    steps = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in P['steps'])
    res = ''.join(f'<li>{I["check"]}{t}</li>' for t in P['result'])
    cases = ''.join(f'<a class="sv-gc" href="/cases/{c["slug"]}/"><div class="sv-gc-i"><img src="/assets/cases/{c["img"]}.jpg" alt="" loading="lazy"></div>'
                    f'<div class="sv-gc-t">{c["mark"]}<h3>{c["title"]}</h3><p>{c["text"]}</p></div><span class="sv-go">{I["arrow"]}</span></a>' for c in P['cases'])
    ok = ''.join(f'<li>{I["check"]}{t}</li>' for t in ('Тот же дизайн', 'Больше возможностей', 'Готово к развитию'))
    return f'''
<div class="sv ph tl">
<section class="sv-hero"><div class="sv-w sv-hero-in">
  <div>
    <nav class="sv-crumb" aria-label="Хлебные крошки"><a href="/" aria-label="Главная">{I["home"]}</a>›<a href="/">Главная</a>›<a href="/services/">Услуги</a>›<span>{P["crumb"]}</span></nav>
    <p class="sv-k">Перенос с Тильды</p>
    <h1>{P["h1"]}</h1>
    <p class="sv-lead">{P["lead"]}</p>
    <div class="sv-btns"><a class="sv-btn" href="#task">Обсудить перенос {I["arrow"]}</a><a class="sv-btn o" href="#cases">Посмотреть примеры</a></div>
  </div>
  <div class="sv-art tl-art" aria-hidden="true"><div class="sv-rock"></div>
    <div class="tl-lap a"><div class="sv-scr"><div class="tl-from"><span class="tl-t">T</span><b>Tilda</b></div></div><div class="sv-base"></div></div>
    <div class="tl-lap b"><div class="sv-scr"><div class="tl-to"><span class="tl-w">W</span><i>/</i><span class="tl-b">Б</span></div></div><div class="sv-base"></div></div>
    <svg class="tl-arrow" viewBox="0 0 200 90"><path d="M10 80C50 20 120 8 176 30" fill="none" stroke="#3fb34a" stroke-width="12" stroke-linecap="round"/><path d="M150 8l32 24-36 18" fill="none" stroke="#3fb34a" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <ul class="tl-ok">{ok}</ul>
  </div>
</div></section>
<section class="sv-sec ph-gains-s"><div class="sv-w"><ul class="ph-gains">{gains}</ul></div></section>
<section class="sv-sec ph-when-s"><div class="sv-w tl-when">
  <div><p class="sv-k">Когда стоит переходить</p><h2 class="sv-h2">Тильда отлично подходит для быстрого старта. <em>Но со временем часто возникают ограничения.</em></h2></div>
  <ul class="ph-check">{when}</ul>
</div></section>
<section class="sv-sec"><div class="sv-w"><p class="sv-k">Как проходит перенос</p><ol class="sv-steps ph-steps">{steps}</ol></div></section>
<section class="sv-sec"><div class="sv-w tl-res">
  <div class="tl-cmp" id="tlcmp" style="--x:50%">
    <img src="/assets/cases/paradigma.jpg" alt="Стало: наша сборка без конструктора">
    <div class="tl-cmp-a"><img src="/nx/img/paradigma-tilda.jpg" alt="Было: сайт на Тильде"></div>
    <span class="tl-lb a">Было<small>на Тильде</small></span><span class="tl-lb b">Стало<small>без конструктора</small></span>
    <span class="tl-h"><i>‹ ›</i></span>
    <input type="range" min="0" max="100" value="50" aria-label="Сравнить было и стало">
  </div>
  <div><p class="sv-k">Результат</p><h2 class="sv-h2">Знакомый сайт, <em>но с большими возможностями.</em></h2><ul class="ph-check" style="margin-top:22px;border:0;padding:0">{res}</ul>
  <p class="tl-note">Слева — настоящий сайт клиента на Тильде, справа — наше демо его главной (Paradigma Car Service).</p></div>
</div></section>
<section class="sv-sec" id="cases" style="padding-top:0"><div class="sv-w"><p class="sv-k">Реальные проекты</p><div class="sv-grid tl-cases">{cases}</div></div></section>
</div>
<script>(()=>{{const c=document.getElementById('tlcmp');if(!c)return;const r=c.querySelector('input');r.addEventListener('input',()=>c.style.setProperty('--x',r.value+'%'))}})()</script>
<span id="more"></span>'''


CSS += r"""
/* ── страница «Перенос с Тильды» ── */
.tl-art{height:440px}
.tl-lap{position:absolute;bottom:92px;width:46%}
.tl-lap.a{left:0;transform:perspective(1200px) rotateY(16deg);z-index:1;bottom:110px;width:40%}
.tl-lap.b{right:0;transform:perspective(1200px) rotateY(-14deg);z-index:2}
.tl-from{background:linear-gradient(160deg,#f4f5f4,#dfe2e0)!important;color:#1b1f1d!important;flex-direction:row!important;gap:10px!important}
.tl-from .tl-t{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;border:2.5px solid #1b1f1d;font-weight:700;font-size:20px;font-family:Georgia,serif}
.tl-from b{font-size:26px!important;text-transform:none!important;text-shadow:none!important;font-style:italic}
.tl-to{flex-direction:row!important;gap:12px!important}
.tl-to span{display:grid;place-items:center;width:58px;height:58px;border-radius:50%;font-weight:800;font-size:28px;box-shadow:0 0 0 4px rgba(255,255,255,.9)}
.tl-to .tl-w{background:#fff;color:#21759b;font-family:Georgia,serif}.tl-to .tl-b{background:#d5232b;color:#fff}.tl-to i{font-style:normal;font-size:40px;opacity:.7}
.tl-arrow{position:absolute;left:24%;top:2%;width:42%;z-index:3;filter:drop-shadow(0 8px 14px rgba(31,107,42,.35))}
.tl-ok{position:absolute;right:0;bottom:40px;z-index:4;list-style:none;margin:0;padding:14px 18px;border-radius:16px;background:rgba(255,255,255,.92);box-shadow:0 20px 40px -20px rgba(0,0,0,.4);display:grid;gap:8px;font-size:13.5px;font-style:italic}
.tl-ok li{display:flex;align-items:center;gap:8px}.tl-ok svg{width:18px;height:18px;color:var(--g3)}
.tl-when{display:grid;grid-template-columns:1.1fr 1fr;gap:50px;align-items:center}
.tl-res{display:grid;grid-template-columns:1.1fr 1fr;gap:50px;align-items:center}
.tl-cmp{position:relative;border-radius:16px;overflow:hidden;aspect-ratio:16/10;border:8px solid #1b211e;box-shadow:0 30px 60px -32px rgba(0,0,0,.6);background:#fff}
.tl-cmp img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top}
.tl-cmp-a{position:absolute;inset:0;clip-path:inset(0 calc(100% - var(--x)) 0 0)}
.tl-cmp input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0}
.tl-h{position:absolute;top:0;bottom:0;left:var(--x);width:3px;background:#fff;transform:translateX(-50%);pointer-events:none;box-shadow:0 0 10px rgba(0,0,0,.3)}
.tl-h i{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:#fff;font-style:normal;font-weight:700;color:var(--ink);box-shadow:0 6px 16px rgba(0,0,0,.3)}
.tl-lb{position:absolute;top:14px;padding:8px 12px;border-radius:10px;font-weight:700;font-size:15px;line-height:1.1;pointer-events:none}
.tl-lb small{display:block;font-weight:500;font-size:12px}.tl-lb.a{left:14px;background:rgba(60,66,64,.85);color:#fff}.tl-lb.b{right:14px;background:var(--g2);color:#fff}
.tl-note{margin:16px 0 0;font-size:13.5px;color:var(--mute)}
.tl-cases{grid-template-columns:1fr 1fr}
@media (max-width:1000px){.tl-when,.tl-res{grid-template-columns:1fr;gap:26px}}
@media (max-width:640px){.tl-art{height:300px}.tl-ok{font-size:12px;padding:10px 12px;bottom:10px}.tl-to span{width:38px;height:38px;font-size:18px}.tl-to i{font-size:26px}.tl-from b{font-size:16px!important}.tl-from .tl-t{width:28px;height:28px;font-size:14px}.tl-cases{grid-template-columns:1fr}}
"""
TOPS = {'php': lambda P: php_top(P), 'tilda': lambda P: tilda_top(P)}


# ── страница «Другие CMS» (Ник 12.12, макет «Сайт на MODX, OpenCart или Shop-Script? Тоже возьмёмся») ──
I['bag'] = ic('<path d="M5 8h14l-1 12H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>')
PL = [('modx', 'MODX', '#102c53', '<b class="lg-m">M</b>', 'Восстановление и развитие сайтов'),
      ('oc', 'OpenCart', '#23a8e0', I['cart'], 'Ремонт, обновление и настройка'),
      ('ss', 'Shop-Script', '#ef8a1d', I['bag'], 'Интернет-магазины и каталоги'),
      ('ins', 'InSales', '#e2233a', '<b class="lg-i">iS</b>', 'Новые темы и доработки')]

PAGES['services/cms'] = {
  'layout': 'cms', 'crumb': 'Другие CMS', 'about': 'MODX, OpenCart, Shop-Script и InSales',
  'h1': 'Сайт на MODX, OpenCart или Shop-Script? <em>Тоже возьмёмся.</em>',
  'lead': 'Починим, перенесём или восстановим сайт. Сохраним привычную платформу, если она подходит вашему бизнесу.',
  'cases': [
    {'slug': 'kriston', 'img': 'kriston', 'mark': '<span class="sv-sr">Кристон / MODX</span>', 'title': 'Сайт вернули без базы данных',
     'text': 'Восстановили страницы из кэша MODX, когда база не сохранилась: от «не вернуть» до рабочего сайта — 2 часа.'},
    {'slug': 'svoimirzvetov', 'img': 'svoimirzvetov', 'mark': '<span class="sv-sr">Свой мир цветов / Shop-Script</span>', 'title': 'Магазин собрали заново',
     'text': '638 товаров в 43 разделах по 703 снимкам веб-архива, своя тема, лицензии перенесены на новую установку.'},
    {'slug': 'teadaze', 'img': 'teadaze', 'mark': '<span class="sv-sr">Tea Daze / InSales</span>', 'title': 'Новая тема на InSales',
     'text': 'Своя тема вместо типового шаблона: 442 товара и 42 раздела, старые адреса сохранены один в один.'},
  ],
  'steps': [('Изучаем сайт', 'и версию движка'), ('Проверяем файлы', 'базу и дополнения'), ('Объясняем', 'варианты и риски'), ('Выполняем работу', 'и проверяем результат')],
  'consult': ('Расскажите, <em>что случилось.</em>', 'Посмотрим сайт, оценим ситуацию и предложим решение.'),
  'do': [], 'why': [], 'tech': [], 'tiles': [], 'screen': '', 'cases_layout': 'grid',
}


def cms_top(P):
    win = ''.join(f'<div class="cm-win w{k}"><div class="cx-bar"><i></i><i></i><i></i></div><div class="cm-scr" style="--c:{c}"><span class="cm-lg">{lg}</span><b>{n}</b></div></div>'
                  for k, (_, n, c, lg, _d) in enumerate(PL))
    chips = ''.join(f'<span style="--c:{c}"><i>{lg}</i>{n}</span>' for _, n, c, lg, _d in PL)
    pls = ''.join(f'<div class="sv-card cm-pl" style="--c:{c}"><i>{lg}</i><div><b>{n}</b><span>{d}</span></div></div>' for _, n, c, lg, d in PL)
    cases = ''.join(f'<a class="sv-gc" href="/cases/{c["slug"]}/"><div class="sv-gc-i"><img src="/assets/cases/{c["img"]}.jpg" alt="" loading="lazy"></div>'
                    f'<div class="sv-gc-t">{c["mark"]}<h3>{c["title"]}</h3><p>{c["text"]}</p></div><span class="sv-go">{I["arrow"]}</span></a>' for c in P['cases'])
    steps = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in P['steps'])
    return f'''
<div class="sv ph cm">
<section class="sv-hero"><div class="sv-w sv-hero-in">
  <div>
    <nav class="sv-crumb" aria-label="Хлебные крошки"><a href="/" aria-label="Главная">{I["home"]}</a>›<a href="/">Главная</a>›<a href="/services/">Услуги</a>›<span>{P["crumb"]}</span></nav>
    <p class="sv-k">Другие CMS</p>
    <h1>{P["h1"]}</h1>
    <p class="sv-lead">{P["lead"]}</p>
    <div class="sv-btns"><a class="sv-btn" href="#task">Обсудить задачу {I["arrow"]}</a><a class="sv-btn o" href="#cases">Примеры работ</a></div>
  </div>
  <div class="sv-art cm-art" aria-hidden="true"><svg class="cm-swirl" viewBox="0 0 600 300"><path d="M20 250C150 300 420 260 560 120 600 70 540 20 430 60" fill="none" stroke="#4cc24f" stroke-width="10" stroke-linecap="round" opacity=".85"/></svg>{win}<div class="cm-chips">{chips}</div></div>
</div></section>
<section class="sv-sec" style="padding-top:20px"><div class="sv-w"><p class="sv-k">С какими платформами работаем</p><div class="cm-pls">{pls}</div></div></section>
<section class="sv-sec" id="cases" style="padding-top:0"><div class="sv-w"><h2 class="sv-h2" style="margin-bottom:24px">Реальные задачи — <em>реальные решения</em></h2><div class="sv-grid">{cases}</div></div></section>
<section class="sv-sec" style="padding-top:0"><div class="sv-w"><h2 class="sv-h2" style="margin-bottom:24px">Сначала разбираемся — <em>потом предлагаем решение</em></h2><ol class="sv-steps ph-steps">{steps}</ol></div></section>
<section class="sv-sec" style="padding-top:0"><div class="sv-w"><div class="cm-oc">
  <div class="cm-oc-l">{I["cart"]}<div><h3>Важно про OpenCart</h3><p>Старые версии OpenCart могут перестать работать после обновления PHP: появляются ошибки, не открывается админка или модули.</p></div></div>
  <div class="cm-oc-r"><p class="cm-q">Как поступить?</p><ul class="ph-check"><li>{I["check"]}Обновить OpenCart до актуальной версии и проверить все модули.</li><li>{I["check"]}Если обновление невозможно или нецелесообразно — подобрать версию PHP, на которой магазин работает, или перенести его на другую платформу.</li></ul></div>
</div></div></section>
<section class="sv-sec ph-when-s"><div class="sv-w cm-keep"><h2 class="sv-h2">Когда лучше <em>сохранить текущую платформу</em></h2>
  <p class="ph-p">Если сайт работает, вам удобна его админка и система уже закрывает основные задачи, не обязательно всё переделывать с нуля. Часто достаточно восстановить его работу, перенести на новый сервер, обновить версию или доработать нужные функции. Так и скажем на разборе.</p></div></section>
</div>
<span id="more"></span>'''


CSS += r"""
/* ── страница «Другие CMS» ── */
.cm-art{height:440px}
.cm-swirl{position:absolute;left:-4%;top:6%;width:108%;z-index:0}
.cm-win{position:absolute;width:52%;border-radius:12px;overflow:hidden;background:#fff;border:1px solid rgba(22,25,27,.12);box-shadow:0 30px 50px -28px rgba(20,40,30,.55)}
.cm-win .cx-bar{height:22px}
.cm-win.w0{left:0;top:30%;z-index:4;transform:rotate(-4deg)}.cm-win.w1{left:18%;top:17%;z-index:3;transform:rotate(-2deg)}
.cm-win.w2{left:34%;top:6%;z-index:2}.cm-win.w3{right:0;top:-2%;z-index:1;transform:rotate(2deg)}
.cm-scr{aspect-ratio:16/9;display:flex;align-items:center;justify-content:center;gap:14px;background:linear-gradient(160deg,#fff,#eef3f1);color:var(--c)}
.cm-scr b{font-size:clamp(20px,2.3vw,30px);font-weight:800;letter-spacing:-.02em}
.cm-lg{display:grid;place-items:center;width:50px;height:50px;border-radius:14px;background:var(--c);color:#fff}.cm-lg svg{width:28px;height:28px}
.lg-m,.lg-i{font-weight:800;font-size:24px;font-family:"Onest",sans-serif}
.cm-chips{position:absolute;left:0;right:0;bottom:6px;display:flex;justify-content:center;flex-wrap:wrap;gap:10px;z-index:5}
.cm-chips span{display:flex;align-items:center;gap:8px;height:42px;padding:0 16px 0 8px;border-radius:999px;background:#fff;border:1px solid var(--line);font-weight:600;font-size:14.5px;box-shadow:0 10px 24px -14px rgba(0,0,0,.4)}
.cm-chips i{display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--c);color:#fff;font-style:normal}.cm-chips i svg{width:16px;height:16px}.cm-chips .lg-m,.cm-chips .lg-i{font-size:13px}
.cm-pls{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.cm-pl{display:flex!important;gap:14px;align-items:center}.cm-pl i{display:grid;place-items:center;width:52px;height:52px;border-radius:14px;background:var(--c);color:#fff;flex:none;font-style:normal}
.cm-pl i svg{width:28px;height:28px;color:#fff;margin:0}.cm-pl b{font-size:19px!important;margin-bottom:4px!important}
.cm-oc{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center;padding:28px 32px;border-radius:20px;background:linear-gradient(90deg,#f1f7f0,#fbfcfb);border:1px solid var(--line)}
.cm-oc-l{display:flex;gap:18px}.cm-oc-l>svg{width:46px;height:46px;color:var(--g);flex:none}.cm-oc h3{margin:0 0 8px;font-size:22px;font-weight:600}.cm-oc p{margin:0;color:var(--ink2);font-size:15px;line-height:1.5}
.cm-oc-r{padding-left:36px;border-left:1px solid var(--line)}.cm-oc-r .ph-check{border:0;padding:0}
.cm-q{font-family:"Cormorant",Georgia,serif;font-style:italic;font-weight:600;font-size:24px!important;color:var(--g)!important;margin:0 0 12px!important}
.cm-keep{display:grid;grid-template-columns:1fr 1.2fr;gap:50px;align-items:center}.cm-keep .ph-p{margin:0;padding-left:36px;border-left:1px solid var(--line);max-width:none}
@media (max-width:1180px){.cm-pls{grid-template-columns:1fr 1fr}}
@media (max-width:1000px){.cm-oc,.cm-keep{grid-template-columns:1fr;gap:20px}.cm-oc-r,.cm-keep .ph-p{border:0;padding:0}}
@media (max-width:640px){.cm-art{height:330px}.cm-win{width:62%}.cm-win.w1{left:12%}.cm-win.w2{left:24%}.cm-lg{width:34px;height:34px;border-radius:10px}.cm-lg svg{width:20px;height:20px}.lg-m,.lg-i{font-size:16px}
 .cm-chips span{height:34px;font-size:12.5px;padding:0 10px 0 5px}.cm-chips i{width:24px;height:24px}.cm-pls{grid-template-columns:1fr}.cm-oc{padding:22px}}
"""
TOPS['cms'] = lambda P: cms_top(P)


# ── страница «Редизайн» (Ник 12.12, макет «Обновим дизайн вашего сайта без потери SEO») ──
I['phone'] = ic('<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 18h2"/>')
I['tree'] = ic('<rect x="9" y="3" width="6" height="5" rx="1"/><rect x="3" y="16" width="6" height="5" rx="1"/><rect x="15" y="16" width="6" height="5" rx="1"/><path d="M12 8v4M6 16v-4h12v4"/>')
I['monitor'] = ic('<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M9 20h6M12 16v4"/>')

PAGES['services/redesign'] = {
  'layout': 'redesign', 'crumb': 'Редизайн', 'about': 'редизайном',
  'h1': 'Обновим дизайн вашего сайта <em>без потери SEO.</em>',
  'lead': 'Современный дизайн, удобная структура и понятные действия для клиентов. Сохраним позиции в поиске, контент и все важные адреса страниц.',
  'gains': [('bolt', 'Современный вид', 'Дизайн, который выглядит надёжно и современно.'), ('chart', 'Понятный путь к заявке', 'Удобная структура и ясные действия для клиентов.'),
            ('search', 'Сохраняем SEO', 'Тексты, адреса страниц, заголовки и позиции в поиске.'), ('shield', 'Стабильная работа', 'Проверим, обновим и настроим сайт под новые задачи.')],
  'inc': [('monitor', 'Новый дизайн', 'Современный и удобный, в вашем фирменном стиле.'), ('tree', 'Улучшение структуры', 'Логичная навигация и удобный поиск.'),
          ('phone', 'Адаптация для телефонов', 'Проверяем вёрстку на ширинах от 320 до 1440.'), ('gear', 'Обновление и настройка', 'Движок, плагины, интеграции и нужные функции.'),
          ('gauge', 'Ускорение сайта', 'Код, изображения и загрузка страниц.'), ('chart', 'Сохранение SEO', 'Адреса, метатеги, контент и позиции в поиске.')],
  'steps': [('Анализируем', 'Изучаем текущий сайт, цели и задачи.'), ('Предлагаем решение', 'Показываем первый экран на ваших текстах.'),
            ('Делаем редизайн', 'Разрабатываем и внедряем новый дизайн.'), ('Запускаем и проверяем', 'Сверяем адреса и SEO, передаём результат.')],
  'consult': ('Хотите обновить <em>свой сайт?</em>', 'Расскажите о проекте — предложим подходящее решение.'),
  'do': [], 'why': [], 'tech': [], 'tiles': [], 'screen': '', 'cases_layout': 'grid', 'cases': [],
}


def redesign_top(P):
    gains = ''.join(f'<li>{I[i]}<b>{t}</b><span>{d}</span></li>' for i, t, d in P['gains'])
    inc = ''.join(f'<div class="sv-card">{I[i]}<b>{t}</b><span>{d}</span></div>' for i, t, d in P['inc'])
    steps = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in P['steps'])
    ok = ''.join(f'<li>{I["check"]}{t}</li>' for t in ('Без «переезда» с нуля', 'С сохранением контента', 'Без потери трафика'))
    return f'''
<div class="sv ph tl rd">
<section class="sv-hero"><div class="sv-w sv-hero-in">
  <div>
    <nav class="sv-crumb" aria-label="Хлебные крошки"><a href="/" aria-label="Главная">{I["home"]}</a>›<a href="/">Главная</a>›<a href="/services/">Услуги</a>›<span>{P["crumb"]}</span></nav>
    <p class="sv-k">Редизайн сайта</p>
    <h1>{P["h1"]}</h1>
    <p class="sv-lead">{P["lead"]}</p>
    <div class="sv-btns"><a class="sv-btn" href="#task">Обсудить редизайн {I["arrow"]}</a><a class="sv-btn o" href="#example">Посмотреть пример</a></div>
  </div>
  <div class="sv-art tl-art rd-art" aria-hidden="true"><div class="sv-rock"></div>
    <div class="tl-lap a"><div class="sv-scr"><img src="/assets/cases/vellum.jpg" alt=""></div><div class="sv-base"></div><span class="rd-lb a">Было</span></div>
    <div class="tl-lap b"><div class="sv-scr"><img src="/assets/cases/vellum-demo.jpg" alt=""></div><div class="sv-base"></div><span class="rd-lb b">Стало</span></div>
    <svg class="tl-arrow" viewBox="0 0 200 90"><path d="M10 80C50 20 120 8 176 30" fill="none" stroke="#3fb34a" stroke-width="12" stroke-linecap="round"/><path d="M150 8l32 24-36 18" fill="none" stroke="#3fb34a" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>
  </div>
</div></section>
<section class="sv-sec ph-gains-s"><div class="sv-w"><ul class="ph-gains">{gains}</ul></div></section>
<section class="sv-sec"><div class="sv-w rd-inc"><div><p class="sv-k">Что входит в редизайн</p><div class="rd-grid">{inc}</div></div>
  <div class="rd-photo"><ul>{ok}</ul></div></div></section>
<section class="sv-sec" style="padding-top:0"><div class="sv-w"><p class="sv-k">Как проходит работа</p><ol class="sv-steps ph-steps">{steps}</ol></div></section>
<section class="sv-sec" id="example"><div class="sv-w tl-res">
  <div class="tl-cmp" id="tlcmp" style="--x:50%">
    <img src="/assets/cases/teadaze.jpg" alt="После: своя тема Tea Daze">
    <div class="tl-cmp-a"><img src="/assets/cases/teadaze-before.jpg" alt="До: стандартная тема InSales"></div>
    <span class="tl-lb a">До<small>типовой шаблон</small></span><span class="tl-lb b">После<small>своя тема</small></span>
    <span class="tl-h"><i>‹ ›</i></span>
    <input type="range" min="0" max="100" value="50" aria-label="Сравнить до и после">
  </div>
  <div><p class="sv-k">Пример из практики</p><h2 class="sv-h2">Редизайн магазина <em>чайного клуба.</em></h2>
  <p class="ph-p">Вместо стандартной темы InSales, как у тысяч других магазинов, — своя тема в стиле чайной. Платформу оставили, старые адреса сохранили один в один ради позиций в поиске.</p>
  <div class="rd-m"><div>{I["cart"]}<p><b>442</b><small>товара в новом оформлении</small></p></div><div>{I["grid"]}<p><b>42</b><small>раздела каталога</small></p></div><div>{I["search"]}<p><b>SEO</b><small>адреса сохранены</small></p></div></div>
  <p class="tl-note">Слева — как было на их домене, справа — сейчас. <a href="/cases/teadaze/">Весь кейс →</a></p></div>
</div></section>
</div>
<script>(()=>{{const c=document.getElementById('tlcmp');if(!c)return;const r=c.querySelector('input');r.addEventListener('input',()=>c.style.setProperty('--x',r.value+'%'))}})()</script>
<span id="more"></span>'''


CSS += r"""
/* ── страница «Редизайн» ── */
.rd-art .sv-scr{padding:8px}.rd-art .sv-scr img{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;object-position:top;border-radius:5px}
.rd-art .tl-lap.a{width:44%;bottom:120px}.rd-art .tl-lap.b{width:52%}
.rd-lb{position:absolute;top:-16px;padding:6px 14px;border-radius:10px;font-weight:700;font-size:15px;color:#fff;box-shadow:0 8px 18px -8px rgba(0,0,0,.5)}
.rd-lb.a{left:-6px;background:rgba(60,66,64,.9)}.rd-lb.b{right:-6px;background:var(--g2)}
.rd-art .tl-arrow{left:30%;top:0;width:34%}
.rd-inc{display:grid;grid-template-columns:2.3fr 1fr;gap:20px;align-items:stretch}
.rd-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.rd-photo{position:relative;border-radius:20px;overflow:hidden;min-height:300px;background:linear-gradient(180deg,rgba(233,240,242,.2),rgba(200,220,205,.5)),url(/nx/img/mountains.svg) center bottom/700px auto no-repeat,linear-gradient(180deg,#dfe9ee,#cfe3d2);display:flex;align-items:center;justify-content:center;box-shadow:0 22px 44px -28px rgba(20,40,30,.45)}
.rd-photo ul{list-style:none;margin:0;padding:18px 22px;border-radius:16px;background:rgba(255,255,255,.92);display:grid;gap:10px;font-weight:600;font-size:15px;box-shadow:0 18px 34px -18px rgba(0,0,0,.35)}
.rd-photo li{display:flex;gap:10px;align-items:center}.rd-photo svg{width:22px;height:22px;color:var(--g3)}
.rd-m{display:flex;gap:26px;flex-wrap:wrap;margin-top:22px}.rd-m div{display:flex;gap:10px;align-items:center}.rd-m svg{width:28px;height:28px;color:var(--g)}
.rd-m p{margin:0}.rd-m b{display:block;font-size:24px;color:var(--g);letter-spacing:-.02em;line-height:1}.rd-m small{display:block;font-size:13px;color:var(--mute)}
@media (max-width:1180px){.rd-inc{grid-template-columns:1fr}.rd-photo{min-height:220px}}
@media (max-width:1000px){.rd-grid{grid-template-columns:1fr 1fr}}
@media (max-width:640px){.rd-grid{grid-template-columns:1fr}.rd-lb{font-size:12px;padding:4px 9px;top:-12px}}
"""
TOPS['redesign'] = lambda P: redesign_top(P)


# ── страница «Оптимизация сайта» (Ник 12.12, макет «Сайт стал медленным и занимает слишком много места?») ──
I['folder'] = ic('<path d="M3 6.5A1.5 1.5 0 0 1 4.5 5H9l2 2h8.5A1.5 1.5 0 0 1 21 8.5v9a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 17.5z"/>')
I['timer'] = ic('<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2M9.5 2.5h5"/>')
I['plug'] = ic('<path d="M9 3v5M15 3v5M6 8h12v3a6 6 0 0 1-12 0zM12 17v4"/>')
I['img'] = ic('<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="10" r="1.8"/><path d="m21 16-5-5-9 8"/>')

PAGES['services/site-optimization'] = {
  'layout': 'opt', 'crumb': 'Оптимизация сайта', 'about': 'оптимизацией сайта',
  'h1': 'Сайт стал медленным и занимает слишком много места? <em>Приведём его в порядок.</em>',
  'lead': 'Найдём, что тормозит сайт, занимает место и создаёт лишнюю нагрузку. Освободим место, ускорим страницы и проверим работу — на вашей нынешней платформе.',
  'consult': ('Расскажите, <em>что тормозит сайт.</em>', 'Оценим ситуацию, предложим план работ и сроки.'),
  'do': [], 'why': [], 'tech': [], 'tiles': [], 'screen': '', 'cases_layout': 'grid', 'cases': [], 'steps': [],
}
OPT_PAINS = [('folder', 'Лишние файлы и копии', 'Старые резервные копии, временные файлы и неиспользуемые картинки.'),
             ('timer', 'Медленные страницы', 'Тяжёлые изображения, неоптимальный код и лишние запросы.'),
             ('puzzle', 'Плагины и модули', 'Неактуальные, дублирующие или больше не нужные расширения.'),
             ('db', 'Кэш и база данных', 'Кэш, который стирается целиком, мусор и раздутые таблицы.'),
             ('code', 'Старая версия PHP', 'Снижает скорость и больше не получает исправлений безопасности.'),
             ('shield', 'Лишняя нагрузка', 'Парсеры, ненужные скрипты, служебные файлы и открытые точки входа.')]
OPT_PL = [('#21759b', '<b class="lg-m">W</b>', 'WordPress / WooCommerce', 'Магазины, каталоги, корпоративные сайты.'),
          ('#d5232b', '<b class="lg-m">Б</b>', '1С-Битрикс', 'Сайты компаний, каталоги, интеграции.'),
          ('#102c53', '<b class="lg-m">M</b>', 'MODX / OpenCart', 'Гибкие сайты и интернет-магазины.'),
          ('#ef8a1d', I['bag'], 'Shop-Script / PHP-сайты', 'Магазины, каталоги и проекты на своём коде.'),
          ('#e2233a', '<b class="lg-i">iS</b>', 'Tilda и InSales', 'Нет доступа к серверу: работаем с изображениями, скриптами и разметкой.')]
OPT_STEPS = [('Делаем копию', 'Резервная копия сайта и базы до любых правок.'), ('Находим причины', 'Скорость, файлы, плагины, база и нагрузка.'),
             ('Согласуем список', 'Конкретные действия и объём работ — письменно.'), ('Исправляем и проверяем', 'Оптимизируем и проверяем каждую страницу.'),
             ('Отдаём отчёт', 'Что сделано и какой получился эффект — в цифрах.')]


def opt_top(P):
    pains = ''.join(f'<div class="sv-card">{I[i]}<b>{t}</b><span>{d}</span></div>' for i, t, d in OPT_PAINS)
    pls = ''.join(f'<div class="sv-card cm-pl" style="--c:{c}"><i>{lg}</i><div><b>{n}</b><span>{d}</span></div></div>' for c, lg, n, d in OPT_PL)
    steps = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in OPT_STEPS)
    fm = [('db', '86 → 18 ГБ', 'место на хостинге'), ('gauge', '12 → 2,7 с', 'раздел без кэша'), ('plug', '54 → 23', 'плагина'), ('code', 'PHP 7.4 → 8.2', 'версия')]
    fms = ''.join(f'<div>{I[i]}<p><b>{v}</b><small>{l}</small></p></div>' for i, v, l in fm)
    return f'''
<div class="sv ph op">
<section class="sv-hero"><div class="sv-w sv-hero-in">
  <div>
    <nav class="sv-crumb" aria-label="Хлебные крошки"><a href="/" aria-label="Главная">{I["home"]}</a>›<a href="/">Главная</a>›<a href="/services/">Услуги</a>›<span>{P["crumb"]}</span></nav>
    <p class="sv-k">Оптимизация сайта</p>
    <h1>{P["h1"]}</h1>
    <p class="sv-lead">{P["lead"]}</p>
    <div class="sv-btns"><a class="sv-btn" href="#task">Обсудить оптимизацию {I["arrow"]}</a><a class="sv-btn o" href="#cases">Посмотреть примеры</a></div>
  </div>
  <div class="sv-art op-art" aria-hidden="true"><div class="sv-rock"></div>
    <div class="sv-lap op-lap"><div class="sv-scr"><img src="/assets/cases/funlight.jpg" alt=""></div><div class="sv-base"></div></div>
    <div class="op-card c1">{I["db"]}<small>Занимаемое место</small><p>86 ГБ <i>→</i> <b>18 ГБ</b></p></div>
    <div class="op-card c2">{I["gauge"]}<small>Раздел без кэша</small><p>12 с <i>→</i> <b>2,7 с</b></p></div>
  </div>
</div></section>
<section class="sv-sec" style="padding:10px 0 30px" id="cases"><div class="sv-w"><a class="op-strip" href="/cases/funlight/">{I["cart"]}<p class="op-strip-t">Пример: магазин <b>Funlight</b>, 16 000+ товаров</p><div class="op-fm">{fms}</div></a></div></section>
<section class="sv-sec" style="padding-top:20px"><div class="sv-w"><p class="sv-k">Что обычно мешает сайту</p><div class="op-pains">{pains}</div></div></section>
<section class="sv-sec" style="padding-top:0"><div class="sv-w"><p class="sv-k">Работаем с вашей платформой</p><div class="op-pls">{pls}</div></div></section>
<section class="sv-sec" style="padding-top:0"><div class="sv-w"><a class="op-case" href="/cases/vellum/">
  <div class="op-case-i"><img src="/assets/cases/vellum.jpg" alt="" loading="lazy"></div>
  <div class="op-case-t"><p class="sv-k">Кейс: галерея на WordPress</p><h2 class="sv-h2">Очистили сайт <em>и ускорили работу.</em></h2>
  <p class="ph-p">Галерея русского искусства: удалили бэкап в открытой папке, лишние миниатюры, плагины и неиспользуемые видео, перевели фото в лёгкие форматы. Сайт стал быстрее и занимает в 4 раза меньше места.</p>
  <div class="rd-m"><div>{I["db"]}<p><b>23 → 5,3 ГБ</b><small>объём сайта</small></p></div><div>{I["gauge"]}<p><b>1,2 → 0,09 с</b><small>отдача страницы</small></p></div><div>{I["img"]}<p><b>0</b><small>битых картинок после чистки</small></p></div></div></div>
</a></div></section>
<section class="sv-sec" style="padding-top:0" id="calc"><div class="sv-w"><div class="oc">
  <div class="oc-l"><p class="sv-k">Примерьте на свой сайт</p><h2 class="sv-h2">Сколько места <em>может освободиться?</em></h2>
    <p class="ph-p">Введите, сколько сейчас занимает ваш сайт, и посмотрите, что было бы при таких же результатах, как в двух наших проектах. Это не обещание и не расчёт: что занимает место у вас, видно только после разбора.</p>
    <label class="oc-in"><span>Ваш сайт занимает</span><input type="number" id="oc-gb" min="1" max="2000" step="1" value="40" inputmode="decimal"><b>ГБ</b></label>
    <input type="range" id="oc-r" min="1" max="200" step="1" value="40" aria-label="Объём сайта, ГБ"></div>
  <div class="oc-r">
    <div class="oc-row"><div class="oc-h"><a href="/cases/funlight/">Магазин Funlight</a><span>было 86 ГБ, стало 18 ГБ</span></div>
      <div class="oc-bar"><i class="oc-was"></i><i class="oc-now" data-k="0.2093"></i></div>
      <p class="oc-res">Ваши <b class="oc-v">40</b> ГБ стали бы примерно <b class="oc-o" data-k="0.2093">8,4</b> ГБ</p>
      <p class="oc-why">Что занимало место: медиатека 43 → 16 ГБ, лишние нарезки фото, база 1 023 → 845 МБ, 31 лишний плагин.</p></div>
    <div class="oc-row"><div class="oc-h"><a href="/cases/vellum/">Галерея Vellum</a><span>было 23 ГБ, стало 5,3 ГБ</span></div>
      <div class="oc-bar"><i class="oc-was"></i><i class="oc-now" data-k="0.2304"></i></div>
      <p class="oc-res">Ваши <b class="oc-v">40</b> ГБ стали бы примерно <b class="oc-o" data-k="0.2304">9,2</b> ГБ</p>
      <p class="oc-why">Что занимало место: бэкап 7,5 ГБ в открытой папке, 22 900 лишних миниатюр, тяжёлые видео, база 334 → 89 МБ.</p></div>
    <p class="oc-note">Бывает, что лишнего почти нет — тогда так и скажем, и предложим, что ускорить без чистки.</p>
  </div>
</div></div></section>
<script>(()=>{{const g=document.getElementById('oc-gb'),r=document.getElementById('oc-r');if(!g)return;
const f=x=>x>=10?Math.round(x).toLocaleString('ru-RU'):x.toLocaleString('ru-RU',{{maximumFractionDigits:1}});
const up=v=>{{v=Math.max(0,+v||0);document.querySelectorAll('.oc-v').forEach(e=>e.textContent=f(v));document.querySelectorAll('.oc-o').forEach(e=>e.textContent=f(v*e.dataset.k));
document.querySelectorAll('.oc-now').forEach(e=>e.style.width=(e.dataset.k*100)+'%')}};
g.addEventListener('input',()=>{{r.value=Math.min(200,g.value);up(g.value)}});r.addEventListener('input',()=>{{g.value=r.value;up(r.value)}});up(g.value)}})()</script>
<section class="sv-sec" style="padding-top:0"><div class="sv-w"><p class="sv-k">Как проходит работа</p><ol class="sv-steps ph-steps op-steps">{steps}</ol></div></section>
<section class="sv-sec" style="padding-top:0"><div class="sv-w"><div class="ph-cta op-yours">{I["shield"]}<div><h3>Сайт остаётся <em>вашим.</em></h3><p>Дизайн и адреса страниц остаются без изменений, если вы не просите иначе. Перед каждой правкой — копия, после — проверка, что всё работает.</p></div></div></div></section>
</div>
<span id="more"></span>'''


CSS += r"""
/* ── страница «Оптимизация» ── */
.oc{display:grid;grid-template-columns:1fr 1.15fr;gap:34px;padding:30px 34px;border-radius:22px;background:linear-gradient(130deg,#eef7ec,#fbfcfb 60%);border:1px solid #d6e8d2;box-shadow:0 24px 46px -34px rgba(20,40,30,.5)}.oc>*{min-width:0}
.oc-in{display:flex;align-items:center;gap:12px;margin:20px 0 14px;font-size:16px;font-weight:600}.oc-in input{width:120px;padding:10px 14px;border-radius:12px;border:1px solid #bfd8b9;font:inherit;font-size:22px;text-align:right;background:#fff}
.oc-in b{font-size:20px}#oc-r{width:100%;accent-color:var(--g2)}
.oc-row{padding:16px 0;border-bottom:1px solid #d6e8d2}.oc-row:first-child{padding-top:0}
.oc-h{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:10px}.oc-h a{font-weight:700;font-size:17px;color:var(--ink)}.oc-h span{font-size:14px;color:var(--ink2)}
.oc-bar{position:relative;height:14px;border-radius:8px;background:#dfe6e1;overflow:hidden}.oc-bar i{position:absolute;left:0;top:0;bottom:0;border-radius:8px}.oc-was{width:100%;background:repeating-linear-gradient(135deg,#d4dcd6 0 6px,#e4eae6 6px 12px)}.oc-now{background:var(--g2);transition:width .3s}
.oc-res{margin:10px 0 4px;font-size:17px}.oc-res b{font-size:20px;color:var(--g)}.oc-why{margin:0;font-size:14.5px;line-height:1.5;color:var(--ink2)}.oc-note{margin:14px 0 0;font-size:14.5px;color:var(--ink2)}
@media (max-width:900px){.oc{grid-template-columns:1fr;padding:22px 18px}}
.op-art{height:440px}
.op-lap{width:min(420px,72%)!important;left:42%!important}
.op-lap .sv-scr{padding:8px}.op-lap .sv-scr img{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;object-position:top;border-radius:5px}
.op-card{position:absolute;right:0;z-index:3;padding:14px 18px;border-radius:16px;background:rgba(255,255,255,.95);box-shadow:0 20px 40px -20px rgba(0,0,0,.4);min-width:190px}
.op-card svg{width:22px;height:22px;color:var(--g);display:inline-block;vertical-align:-5px;margin-right:6px}
.op-card small{font-size:13px;font-weight:600}.op-card p{margin:8px 0 0;font-size:24px;font-weight:600;letter-spacing:-.02em}.op-card i{font-style:normal;color:var(--mute);margin:0 4px}.op-card b{color:var(--g2);font-size:30px}
.op-card.c1{top:4%}.op-card.c2{top:36%}
.op-strip{display:flex;align-items:center;gap:24px;padding:20px 26px;border-radius:18px;background:linear-gradient(90deg,#eef7ec,#fbfcfb);border:1px solid var(--line);box-shadow:0 18px 36px -28px rgba(20,40,30,.45);color:var(--ink)!important;text-decoration:none!important}
.op-strip>svg{width:40px;height:40px;color:var(--g);flex:none}.op-strip-t{margin:0;font-size:17px;max-width:240px;padding-right:20px;border-right:1px solid var(--line)}
.op-fm{flex:1;display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.op-fm div{display:flex;gap:10px;align-items:center}.op-fm svg{width:28px;height:28px;color:var(--g);flex:none}
.op-fm p{margin:0}.op-fm b{display:block;font-size:19px;letter-spacing:-.02em}.op-fm small{font-size:12.5px;color:var(--mute)}
.op-fm>div,.op-pains>*,.op-pls>*,.op-strip>*{min-width:0}.op-pains .sv-card b,.op-pls b{overflow-wrap:anywhere}
.op-pains{display:grid;grid-template-columns:repeat(6,1fr);gap:12px}.op-pains .sv-card b{font-size:15.5px}.op-pains .sv-card span{font-size:13px}
.op-pls{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}.op-pls .cm-pl b{font-size:15.5px!important}.op-pls .cm-pl i{width:44px;height:44px}.op-pls .cm-pl span{font-size:12.5px}
.op-case{display:grid;grid-template-columns:1fr 1.1fr;gap:40px;align-items:center;border-radius:20px;overflow:hidden;background:#fbfcfb;border:1px solid var(--line);box-shadow:0 22px 44px -28px rgba(20,40,30,.45);color:var(--ink)!important;text-decoration:none!important}
.op-case-i{height:100%;min-height:300px}.op-case-i img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}
.op-case-t{padding:28px 30px 28px 0}
.op-steps{grid-template-columns:repeat(5,1fr)!important}
.op-yours>svg{width:54px!important;height:54px!important}
@media (max-width:1180px){.op-pains{grid-template-columns:repeat(3,1fr)}.op-pls{grid-template-columns:repeat(3,1fr)}.op-fm{grid-template-columns:1fr 1fr}.op-steps{grid-template-columns:repeat(3,1fr)!important;row-gap:18px}.op-steps li:nth-child(3)::after{display:none}}
@media (max-width:1000px){.op-case{grid-template-columns:1fr;gap:0}.op-case-i{min-height:220px}.op-case-t{padding:22px}.op-strip{flex-wrap:wrap}.op-strip-t{border:0;max-width:none}}
@media (max-width:640px){.op-art{height:320px}.op-lap{left:36%!important;width:64%!important}.op-card{min-width:0;padding:10px 12px}.op-card p{font-size:16px}.op-card b{font-size:20px}.op-card small{font-size:11px}
 .op-pains,.op-pls{grid-template-columns:1fr 1fr}.op-steps{grid-template-columns:1fr!important}.op-steps li::after{display:none}.op-strip{padding:18px}}
"""
TOPS['opt'] = lambda P: opt_top(P)


# ── страница «Поддержка» (Ник 12.12, макет «Сайт работает. Мы следим, чтобы так и оставалось») ──
I['wrench'] = ic('<path d="M14.5 6.5a4 4 0 0 0 5 5L14 17l-1 1-5-5 1-1 5.5-5.5zM8 13l-4.5 4.5a1.8 1.8 0 0 0 2.5 2.5L10.5 15.5"/>')
I['cal'] = ic('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>')
I['tg'] = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M21.5 4.3 2.9 11.5c-1 .4-1 1.6.1 1.9l4.6 1.4 1.8 5.6c.2.7 1.1.9 1.6.4l2.6-2.4 4.8 3.5c.6.4 1.5.1 1.6-.6l3.1-15.8c.2-.9-.7-1.6-1.6-1.2zM9.6 14.6l8.4-7.4-6.9 8.5-.3 3z"/></svg>'

PAGES['services/support'] = {
  'layout': 'sup', 'crumb': 'Техническая поддержка', 'about': 'поддержкой сайтов',
  'h1': 'Сайт работает. Мы следим, <em>чтобы так и оставалось.</em>',
  'lead': 'Берём сайт на сопровождение или решаем одну конкретную задачу. Обновляем, проверяем, защищаем и помогаем ему стабильно работать.',
  'consult': ('Расскажите, <em>что случилось.</em>', 'Адрес сайта и пара слов о задаче — этого достаточно, чтобы начать.'),
  'do': [], 'why': [], 'tech': [], 'tiles': [], 'screen': '', 'cases_layout': 'grid', 'cases': [], 'steps': [],
}
SUP_DO = [('refresh', 'Обновления сайта', 'Движок, модули и PHP.'), ('wrench', 'Исправление ошибок', 'Формы, страницы и сбои.'), ('mail', 'Почта и заявки', 'Настройка отправки писем, чтобы заявки не терялись.'),
          ('gauge', 'Скорость работы', 'Кэш, изображения и база данных.'), ('shield', 'Защита сайта', 'Закрытие уязвимостей и фильтр ботов.'), ('db', 'Резервные копии', 'Регулярные копии сайта и базы, проверка восстановления.')]
SUP_CASES = [
  {'slug': 'tkanimix', 'img': 'tkanimix-demo', 'mark': '<span class="sv-tm">Tkani<b>Mix</b></span>', 'title': 'Вернули и ускорили',
   'text': 'Восстановили сайт после атаки, убрали 15 263 лишних файла; страница из кэша отдаётся за 0,04 с вместо 0,5–0,9 с.'},
  {'slug': 'komnatyspb', 'img': 'komnatyspb', 'mark': '<span class="sv-sr">Мини-отель «Комнаты»</span>', 'title': 'Защита и кэш',
   'text': 'Фильтр ботов, журнал посещений, защита входа и кэш: страница отдаётся примерно за 0,6 с.'},
  {'slug': 'electricbrakes', 'img': 'electricbrakes', 'mark': '<span class="sv-sr">Электротормоз</span>', 'title': 'Сторож и права доступа',
   'text': 'Уведомления о сбоях в Telegram, опасные разделы админки закрыты, права сотрудников разделены.'},
]
SUP_STEPS = [('Знакомимся с сайтом', 'Получаем доступы, уточняем движок и сервер.'), ('Проверяем состояние', 'Ошибки, копии, кэш, почту и безопасность.'),
             ('Составляем план', 'Что важно сделать сейчас и что можно запланировать.'), ('Берём задачи в работу', 'Согласуем объём и сроки, поддерживаем проект.')]


def sup_top(P):
    do = ''.join(f'<div class="sv-card">{I[i]}<b>{t}</b><span>{d}</span></div>' for i, t, d in SUP_DO)
    cases = ''.join(f'<a class="sv-gc" href="/cases/{c["slug"]}/"><div class="sv-gc-i"><img src="/assets/cases/{c["img"]}.jpg" alt="" loading="lazy"></div>'
                    f'<div class="sv-gc-t">{c["mark"]}<h3>{c["title"]}</h3><p>{c["text"]}</p></div><span class="sv-go">{I["arrow"]}</span></a>' for c in SUP_CASES)
    steps = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in SUP_STEPS)
    rows = ''.join(f'<li>{I["check"]}<span>{d}</span><em>Сайт работает</em></li>' for d in ('tkanimix.ru', 'komnatyspb.ru', 'electricbrakes.ru'))
    mon = [('laptop', 'Работающие сайты', 'проверяем каждые', '3 часа'), ('warn', 'Недоступные сайты', 'проверяем каждые', '10 минут'), ('server', 'Круг проверки', 'по всем адресам — раз в', '5 минут')]
    ms = ''.join(f'<div class="sv-card su-m">{I[i]}<div><b>{t}</b><span>{a}</span><strong>{v}</strong></div></div>' for i, t, a, v in mon)
    return f'''
<div class="sv ph su">
<section class="sv-hero"><div class="sv-w sv-hero-in">
  <div>
    <nav class="sv-crumb" aria-label="Хлебные крошки"><a href="/" aria-label="Главная">{I["home"]}</a>›<a href="/">Главная</a>›<a href="/services/">Услуги</a>›<span>{P["crumb"]}</span></nav>
    <p class="sv-k">Техническая поддержка сайтов</p>
    <h1>{P["h1"]}</h1>
    <p class="sv-lead">{P["lead"]}</p>
    <div class="sv-btns"><a class="sv-btn" href="#task">Обсудить задачу {I["arrow"]}</a><a class="sv-btn o" href="/services/">Все услуги</a></div>
  </div>
  <div class="sv-art su-art" aria-hidden="true">
    <div class="su-mon"><div class="su-scr"><div class="su-side"><b><svg viewBox="0 0 100 80"><use href="#logo-r"/></svg>REBORN LAB</b><span class="on">Мониторинг</span><span>Сайты</span><span>Серверы</span><span>Отчёты</span></div>
      <div class="su-main"><p>Статус проектов</p><ul>{rows}</ul></div>
      <div class="su-beat"><svg viewBox="0 0 120 50"><path d="M0 30h30l8-18 10 34 9-26 6 10h57" fill="none" stroke="#3fb34a" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg><small>{I["check"]}Система под контролем</small></div></div>
      <div class="su-stand"></div></div>
    <div class="su-toast"><i>{I["tg"]}</i><p><b>Уведомление в Telegram</b><span>Сайт снова доступен. Проверка: 10:24</span></p></div>
  </div>
</div></section>
<section class="sv-sec" style="padding-top:20px"><div class="sv-w"><p class="sv-k">Что берём на себя</p><div class="op-pains">{do}</div></div></section>
<section class="sv-sec" style="padding-top:0"><div class="sv-w"><h2 class="sv-h2" style="margin-bottom:22px">Поддержка, которая подходит <em>вашей задаче</em></h2><div class="su-two">
  <a class="sv-card su-opt" href="#task">{I["wrench"]}<div><b>Разовая помощь</b><span>Когда нужно решить конкретную проблему: починить форму, восстановить сайт, настроить почту или обновить PHP.</span></div><i class="sv-go">{I["arrow"]}</i></a>
  <a class="sv-card su-opt g" href="#task">{I["cal"]}<div><b>Постоянное сопровождение</b><span>Регулярные обновления, резервные копии, мониторинг и помощь с развитием сайта.</span></div><i class="sv-go">{I["arrow"]}</i></a>
</div></div></section>
<section class="sv-sec ph-when-s"><div class="sv-w su-watch"><div><h2 class="sv-h2">Следим за сайтом, <em>пока вы занимаетесь бизнесом</em></h2><p class="ph-p">Наш бот мониторинга автоматически проверяет доступность сайтов и сообщает о проблемах в Telegram.</p></div><div class="su-ms">{ms}</div></div></section>
<section class="sv-sec" id="cases"><div class="sv-w"><p class="sv-k">Примеры из нашей работы</p><div class="sv-grid">{cases}</div></div></section>
<section class="sv-sec" style="padding-top:0"><div class="sv-w"><p class="sv-k">Как начинается работа</p><ol class="sv-steps ph-steps">{steps}</ol></div></section>
<section class="sv-sec" style="padding-top:0"><div class="sv-w"><div class="ph-cta op-yours">{I["shield"]}<div><h3>Каждая правка начинается <em>с резервной копии.</em></h3><p>Сначала сохраняем файлы и базу, затем вносим изменения и проверяем ключевые страницы и формы.</p></div></div></div></section>
</div>
<span id="more"></span>'''


CSS += r"""
/* ── страница «Поддержка» ── */
.su-art{height:440px}
.su-mon{position:absolute;left:4%;right:6%;top:6%}
.su-scr{display:grid;grid-template-columns:28% 1fr 26%;gap:10px;aspect-ratio:16/9.6;padding:14px;border-radius:16px;background:#fbfcfb;border:10px solid #1b211e;box-shadow:0 34px 60px -30px rgba(0,0,0,.6);font-size:12px;overflow:hidden}
.su-side{display:flex;flex-direction:column;gap:6px;border-right:1px solid var(--line);padding-right:8px}
.su-side b{display:flex;align-items:center;gap:5px;font-size:11px;margin-bottom:8px}.su-side b svg{width:22px;height:18px;color:var(--ink)}
.su-side span{padding:5px 8px;border-radius:7px;color:var(--mute)}.su-side .on{background:var(--g);color:#fff}
.su-main p{margin:0 0 8px;font-weight:700;font-size:13px}.su-main ul{list-style:none;margin:0;padding:0;display:grid;gap:7px}
.su-main li{display:flex;align-items:center;gap:6px;padding:6px 8px;border-radius:8px;background:#f1f6f0}.su-main li svg{width:15px;height:15px;color:var(--g3);flex:none}
.su-main li span{flex:1;font-weight:600;font-size:11px}.su-main li em{font-style:normal;font-size:10px;color:var(--g);background:#dff0dc;padding:2px 6px;border-radius:6px;white-space:nowrap}
.su-beat{display:flex;flex-direction:column;justify-content:center;gap:8px}.su-beat svg{width:100%}
.su-beat svg path{stroke-dasharray:240;stroke-dashoffset:240;animation:suBeat 2.6s ease-in-out infinite}
@keyframes suBeat{60%,100%{stroke-dashoffset:0}}
.su-beat small{display:flex;gap:5px;align-items:center;font-weight:600;font-size:11px}.su-beat small svg{width:16px;color:var(--g3);flex:none}
.su-stand{width:18%;height:40px;margin:0 auto;background:linear-gradient(180deg,#c9ced1,#9ca3a7);clip-path:polygon(30% 0,70% 0,100% 100%,0 100%)}
.su-toast{position:absolute;right:0;bottom:16%;z-index:3;display:flex;gap:12px;align-items:center;padding:14px 18px;border-radius:16px;background:rgba(255,255,255,.96);box-shadow:0 22px 44px -20px rgba(0,0,0,.45);max-width:300px;animation:svFloat 6s ease-in-out infinite}
.su-toast i{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:#2aa3df;color:#fff;flex:none}.su-toast i svg{width:22px;height:22px}
.su-toast p{margin:0}.su-toast b{display:block;font-size:14.5px}.su-toast span{font-size:13px;color:var(--ink2)}
.su-two{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.su-opt{position:relative;display:flex!important;gap:18px;align-items:center;padding:24px 70px 24px 24px!important;color:var(--ink)!important;text-decoration:none!important}
.su-opt>svg{width:42px!important;height:42px!important;flex:none;margin:0!important}.su-opt b{font-size:20px!important}.su-opt.g{background:linear-gradient(120deg,#eef7ec,#fbfcfb)}
.su-opt .sv-go{top:50%;bottom:auto;transform:translateY(-50%)}
.su-watch{display:grid;grid-template-columns:.9fr 2fr;gap:30px;align-items:center}
.su-ms{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.su-m{display:flex!important;gap:14px;align-items:flex-start}.su-m>svg{width:34px!important;height:34px!important;flex:none}
.su-m b{font-size:16px!important;margin-bottom:2px!important}.su-m strong{display:block;font-size:24px;color:var(--g2);letter-spacing:-.02em;margin-top:2px}
@media (max-width:1180px){.su-watch{grid-template-columns:1fr}}
@media (max-width:1000px){.su-two{grid-template-columns:1fr}}
@media (max-width:640px){.su-art{height:300px}.su-mon{left:0;right:0}.su-scr{border-width:6px;padding:8px;font-size:10px;grid-template-columns:1fr 1.6fr}.su-beat{display:none}.su-side span{padding:3px 5px}
 .su-toast{max-width:240px;padding:10px 12px;bottom:4%}.su-toast b{font-size:13px}.su-toast span{font-size:11.5px}.su-ms{grid-template-columns:1fr}.su-opt{padding:20px 60px 20px 18px!important}}
"""
TOPS['sup'] = lambda P: sup_top(P)
