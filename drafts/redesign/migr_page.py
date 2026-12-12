"""12.12.2026 (Ник, макет «Перенос сайта на другой хостинг без простоя»): страница /services/site-migration/.
Весь текст страницы — в блоках макета (текст тот же, что в content/services/site-migration.md), поэтому prose второй раз не выводится.
Цифры — только из src/cases.mjs и статей журнала."""
import gen_pages as G
from svc_page import I, ic

I['info'] = ic('<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5h.01"/>')
I['ext'] = ic('<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>')

CHK = I['check']


def rack(cls):
    u = ''.join('<div class="mx-u"><i></i><i></i><i></i></div>' for _ in range(3))
    return f'<div class="mx-rack {cls}">{u}</div>'


ART = f'''<div class="mx-art">
  <span class="mx-tag">Старый хостинг</span><span class="mx-tag n">Новый хостинг</span>
  <svg class="mx-arr" viewBox="0 0 200 60" fill="none"><path d="M8 50C60 6 140 6 186 30" stroke="currentColor" stroke-width="7" stroke-linecap="round"/><path d="m168 14 22 18-26 8" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>
  {rack("o")}{rack("n")}
  <div class="mx-win"><div class="mx-bar"><i></i><i></i><i></i></div><div class="mx-body"><div class="mx-pic">{I["img"]}</div><div class="mx-lines"><i></i><i></i><i></i><i></i></div></div><span class="mx-ok">{CHK}</span></div>
</div>'''

STEPS = [('folder', 'Снимаем копию', 'Файлы, база, cron, настройки PHP, перенаправления, почта'),
         ('server', 'Готовим сервер', 'Совместимая версия PHP, база, права на файлы и службы'),
         ('monitor', 'Проверяем сайт', 'Открываем под настоящим доменом только у себя: страницы, формы, админка'),
         ('globe', 'Готовим DNS', 'Заранее снижаем TTL записей'),
         ('swap', 'Переключаем домен', 'Меняем DNS, выпускаем SSL, проверяем почту'),
         ('chart', 'Наблюдаем', 'Неделю следим за 404/500 и визитами робота Яндекса')]

CODE1 = '''<span class="c"># файлы сайта</span>
rsync -az --info=progress2 \\
  user@старый-сервер:~/site.ru/public_html/ ./site/
<span class="c"># копия базы</span>
ssh user@старый-сервер \\
  "mysqldump --single-transaction -u USER -p DB | gzip" &gt; db.sql.gz'''
CODE2 = '''<span class="c"># запрос к новому серверу под настоящим доменом</span>
curl -sI --resolve site.ru:443:НОВЫЙ_IP https://site.ru/ | head -3
<span class="c"># что отдаёт DNS</span>
dig +noall +answer site.ru A'''

GET = ['Сайт на новом месте с проверенной версией PHP', 'SSL-сертификат с автопродлением, которое настраиваем и проверяем',
       'Единый адрес: перенаправление с http и www', 'Отдельный пользователь для сайта и закрытые служебные папки',
       'Журналы посещений и ошибок', 'Ночные копии файлов и базы вне основного сервера',
       'Инструкция: где лежат сайт и база, какие записи DNS стоят и что делать при сбое']

RISKS = [('PHP', 'Версия PHP', 'Старый сайт работает на прежнем хостинге, а на новом PHP перестаёт открываться. Подбираем совместимое окружение: иногда даём сайту отдельную версию PHP 7.4, пока готовится обновление кода.'),
         ('DNS', 'DNS и IPv6', 'Однажды сайт после переезда открывался из 11 стран из 12, но не у владельца: осталась старая запись AAAA, которая вела на прежний сервер. Подробно — в статье <a href="/journal/timeweb-perenos-opyt/">про перенос на Timeweb</a>: копирование заняло 15 минут, запуск по домену — ещё 7 часов.'),
         ('mail', 'Почта', 'Если записи MX указывают на старый хостинг, после его отключения письма перестанут приходить. Заранее выясняем, где работает почта, и оставляем её у прежнего провайдера или переносим отдельно — по согласованию с вами.'),
         ('link', 'Адреса страниц', 'Если вместе с хостингом меняется движок или структура, проверяем все адреса. На <a href="/cases/electricbrakes/">Электротормозах</a> из 315 старых адресов 311 открываются как раньше, 4 ведут на новые через 301.')]


def risk_ic(x):
    return f'<b class="mx-mono">{x}</b>' if x in ('PHP', 'DNS') else I[x]


def top(P):
    feats = ''.join(f'<li>{I[i]}<span>{t}</span></li>' for i, t in (('bolt', 'Без простоя<br>и потери заявок'), ('shield', 'С теми же<br>адресами страниц'), ('server', 'С проверкой<br>до переключения')))
    steps = ''.join(f'<li><span class="mx-n">{n}</span>{I[i]}<h3>{t}</h3><p>{d}</p></li>' for n, (i, t, d) in enumerate(STEPS, 1))
    get = ''.join(f'<li>{CHK}<span>{x}</span></li>' for x in GET)
    risks = ''.join(f'<li><span class="mx-ri">{risk_ic(i)}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, t, d in RISKS)
    return f'''<div class="sv mx">
<section class="sv-hero mx-hero"><div class="sv-w sv-hero-in">
  <div>{G.crumb(P)}<h1>Перенос сайта на другой хостинг <em>без простоя</em></h1>
  <p class="sv-lead">Сам перенос файлов и базы обычно занимает минуты. Основное время уходит на подготовку нового места: PHP, база, почта, SSL-сертификат, DNS и панель управления. Сначала запускаем и проверяем сайт на новом сервере — и только потом переключаем домен.</p>
  <ul class="mx-feats">{feats}</ul></div>
  <div class="sv-art gn-art" aria-hidden="true">{ART}</div>
</div></section>

<section class="sv-sec mx-intro"><div class="sv-w"><div class="mx-2c">
  <p>В ноябре 2026 года у многих владельцев сайтов на Бегете плановый переезд стал срочным: по данным нашего бота мониторинга, <b>из 1 190 сайтов на Бегете за месяц переехали 120</b>.</p>
  <div><p>Куда переезжали и когда смена хостинга действительно оправдана, мы разобрали в статье <a href="/journal/beget-ostatsya-ili-pereekhat-kuda/">«остаться или переехать»</a>.</p>
  <p>Есть и другие причины: виртуального хостинга стало мало, Битриксу нужен VPS, данные должны храниться в России или надоело платить за панель, которой не пользуетесь. Мы и сами несколько раз переносили rebornlab.ru между серверами — порядок проверен на себе.</p></div>
</div></div></section>

<section class="sv-sec"><div class="sv-w"><h2 class="mx-h2">Как проходит перенос</h2><ol class="mx-steps">{steps}</ol></div></section>

<section class="sv-sec mx-3"><div class="sv-w mx-3c">
  <div><h2 class="mx-h3">Что понадобится от владельца</h2>
    <ul class="mx-chk"><li>{CHK}Доступ к панели старого хостинга или к админке сайта</li><li>{CHK}Доступ к новому хостингу</li><li>{CHK}Доступ к регистратору или панели управления доменом</li></ul>
    <p class="mx-p">Если нового хостинга ещё нет, поможем выбрать провайдера и оформить сервер на ваше имя. Не помните, где зарегистрирован домен, — найдём регистратора по открытым данным. Доступы используем только на время работы, после переноса советуем сменить пароли.</p>
    <div class="mx-note">{I["info"]}<p><b>Хостинг, сервер и домен оформляются на вас.</b> Мы не размещаем клиентские сайты на своих аккаунтах и не привязываем их к своей инфраструктуре: вы сами управляете ресурсами и в любой момент можете сменить подрядчика.</p></div></div>
  <div><h2 class="mx-h3">Техническая сторона переноса</h2>
    <p class="mx-p">Если на старом хостинге есть SSH, файлы и базу копируем напрямую:</p><pre class="mx-code">{CODE1}</pre>
    <p class="mx-p">Новый сервер проверяем ещё до переключения домена:</p><pre class="mx-code">{CODE2}</pre>
    <p class="mx-p">Если SSH нет, работаем через панель хостинга или инструменты самой CMS. Так мы однажды сняли копию сайта на Битриксе: 2 ГБ файлов и база на 503 таблицы.</p></div>
  <div class="mx-get"><h2 class="mx-h3">Что вы получаете после переезда</h2><ul>{get}</ul><a class="mx-more" href="/services/backup/">Подробнее о копиях {I["arrow"]}</a></div>
</div></section>

<section class="sv-sec"><div class="sv-w"><h2 class="mx-h2">Что может пойти не так</h2><div class="mx-risk">
  <ul class="mx-rl">{risks}</ul>
  <div class="mx-shots">
    <a href="/cases/ommatech/"><img src="/assets/cases/ommatech.jpg" alt="Каталог ОММАТЕХ после переноса" loading="lazy"><p>Каталог ОММАТЕХ после переноса: 98% адресов из Яндекса открываются как раньше {I["ext"]}</p></a>
    <a href="/cases/svoimirzvetov/"><img src="/assets/cases/svoimirzvetov.jpg" alt="Магазин растений на новом хостинге" loading="lazy"><p>Магазин растений, собранный из снимков веб-архива и запущенный на новом хостинге {I["ext"]}</p></a>
  </div>
  <div class="mx-warn"><h2 class="mx-h3">{I["warn"]}Когда обычного переноса мало</h2><ul>
    <li><b>На сайте вирус.</b> При копировании заражённые файлы переедут вместе с сайтом. Сначала проверяем файлы, а если найдём угрозы — предложим <a href="/services/site-security/">лечение и защиту</a>.</li>
    <li><b>Базу нельзя выгрузить на ходу.</b> Ненадолго закрываем сайт на запись, снимаем финальную копию и переключаемся. Пауза обычно — несколько минут.</li>
    <li><b>Нет доступа ни к хостингу, ни к копии.</b> Это уже <a href="/vosstanovlenie-sajta/">восстановление сайта</a>, а не перенос.</li></ul></div>
</div></div></section>

<section class="sv-sec"><div class="sv-w mx-end">
  <div class="mx-where"><div class="mx-mini" aria-hidden="true">{rack("n")}</div><div><h2 class="mx-h2" style="margin-bottom:12px">Куда переносить сайт</h2>
    <p class="mx-p">Выбрать хостинг поможет наш <a href="/hosting/reyting/">рейтинг хостингов</a> — в нём собственные замеры доступности панелей и DNS за неделю.</p>
    <p class="mx-p">Если проекту нужен отдельный сервер, настроим VPS у выбранного вами провайдера — подробнее в разделе <a href="/servery/">серверы и защита</a>.</p></div></div>
  <div class="mx-cta"><h2 class="mx-h3">Чтобы оценить перенос, пришлите адрес сайта</h2><p>Проверим текущий хостинг, движок, версию PHP и нужные настройки, назовём стоимость и согласуем порядок работ.</p>
    <a class="sv-btn" href="#task">{I["mail"]} Отправить адрес сайта</a></div>
</div></section>
</div>'''


G.reg('services/site-migration', {'crumb': 'Перенос сайта на другой хостинг', 'about': 'переносом сайта', 'noprose': True, 'art': '', 'blocks': [], 'h1': '', 'lead': '',
       'consult': ('Расскажите, <em>куда нужно переехать.</em>', 'Оценим проект, подготовим план переноса и подскажем подходящий вариант.')})
import svc_page as S
S.TOPS['services/site-migration'] = top
S.PAGES['services/site-migration']['noprose'] = True

CSS = r"""
/* ── перенос сайта по макету (12.12) ── */
.mx-hero .sv-lead{max-width:600px}
.mx-feats{list-style:none;margin:26px 0 0;padding:0;display:flex;gap:28px;flex-wrap:wrap}
.mx-feats li{display:flex;align-items:center;gap:12px;font-size:14.5px;line-height:1.35;color:var(--ink)}
.mx-feats svg{width:30px;height:30px;color:var(--g);flex:none}
.mx-art{position:absolute;inset:0}
.mx-tag{position:absolute;top:24px;left:4%;padding:8px 16px;border-radius:12px;background:#fff;border:1px solid var(--line);font-size:14px;font-weight:600;box-shadow:0 10px 24px -16px rgba(0,0,0,.4)}
.mx-tag.n{left:auto;right:4%;background:#e6f3e3;color:var(--g);border-color:#bfe0b8}
.mx-arr{position:absolute;top:56px;left:32%;width:36%;color:var(--g2)}
.mx-rack{position:absolute;bottom:70px;width:28%;display:grid;gap:8px}
.mx-rack.o{left:2%}.mx-rack.n{right:2%}
.mx-u{height:64px;border-radius:12px;background:linear-gradient(160deg,#8a9199,#5b626a);box-shadow:inset 0 2px 0 rgba(255,255,255,.35),0 16px 26px -16px rgba(0,0,0,.55);display:flex;align-items:center;gap:8px;padding-left:18px}
.mx-rack.n .mx-u{background:linear-gradient(160deg,#5f8f68,#2f5a37)}
.mx-u i{width:9px;height:9px;border-radius:50%;background:#8cf08a;box-shadow:0 0 8px #8cf08a}.mx-rack.o .mx-u i:nth-child(2){background:#ffcc5c;box-shadow:0 0 8px #ffcc5c}
.mx-win{position:absolute;left:27%;right:27%;bottom:40px;border-radius:16px;background:#fff;border:1px solid var(--line);box-shadow:0 30px 50px -24px rgba(20,40,30,.5);overflow:visible}
.mx-bar{display:flex;gap:6px;padding:10px 14px;border-bottom:1px solid var(--line);background:#f2f6f3;border-radius:16px 16px 0 0}.mx-bar i{width:9px;height:9px;border-radius:50%;background:var(--g3,#8fbf88)}
.mx-body{display:grid;grid-template-columns:1fr 1.2fr;gap:14px;padding:16px}.mx-pic{aspect-ratio:4/3;border-radius:10px;background:#eef3f0;display:grid;place-items:center}.mx-pic svg{width:46%;height:46%;color:#9fb3a6}
.mx-lines{display:grid;gap:9px;align-content:start;padding-top:6px}.mx-lines i{height:9px;border-radius:5px;background:#e3e9e5}.mx-lines i:nth-child(1){width:80%;background:#cfdcd3}.mx-lines i:nth-child(4){width:55%}
.mx-ok{position:absolute;right:-14px;bottom:-14px;width:44px;height:44px;border-radius:50%;background:var(--g2);display:grid;place-items:center;box-shadow:0 10px 20px -8px rgba(0,0,0,.4)}.mx-ok svg{width:24px;height:24px;color:#fff}
.mx-intro{padding:30px 0!important;background:#fbfcfb;border-block:1px solid var(--line)}
.mx-2c{display:grid;grid-template-columns:1fr 1.15fr;gap:40px}.mx-2c>*:first-child{padding-right:40px;border-right:1px solid var(--line)}
.mx-2c p{margin:0 0 10px;font-size:16px;line-height:1.6;color:var(--ink2)}
.mx-h2{font-size:clamp(26px,2.6vw,34px);letter-spacing:-.02em;margin:0 0 22px;line-height:1.15}
.mx-h3{font-size:21px;letter-spacing:-.01em;margin:0 0 14px;line-height:1.2}
.mx-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(6,1fr);gap:26px}
.mx-steps li{position:relative;padding:34px 16px 18px;border-radius:16px;background:#fbfcfb;border:1px solid var(--line);text-align:center;min-width:0}
.mx-steps li+li::before{content:"→";position:absolute;left:-22px;top:50%;transform:translateY(-50%);color:var(--g2);font-size:18px}
.mx-n{position:absolute;top:-14px;left:16px;width:28px;height:28px;border-radius:50%;background:#e6f3e3;color:var(--g);font-weight:700;display:grid;place-items:center;font-size:14px}
.mx-steps svg{width:36px;height:36px;color:var(--g);margin:0 auto 10px;display:block}
.mx-steps h3{font-size:16px;margin:0 0 6px}.mx-steps p{margin:0;font-size:13.5px;line-height:1.45;color:var(--ink2)}
.mx-3c{display:grid;grid-template-columns:1fr 1.25fr 1fr;gap:30px;align-items:start;padding-top:28px;border-top:1px solid var(--line)}.mx-3c>*{min-width:0}
.mx-chk,.mx-get ul{list-style:none;margin:0 0 14px;padding:0;display:grid;gap:9px}
.mx-chk li,.mx-get li{display:flex;gap:10px;font-size:14.5px;line-height:1.45}.mx-chk svg,.mx-get li svg{width:18px;height:18px;flex:none;margin-top:2px;color:var(--g2)}
.mx-p{font-size:14.5px;line-height:1.55;color:var(--ink2);margin:0 0 12px}.mx-p a,.mx-rl a,.mx-warn a,.mx-2c a{color:var(--g)}
.mx-note{display:flex;gap:12px;padding:16px 18px;border-radius:14px;background:#f1f5f2;border:1px solid var(--line)}.mx-note svg{width:22px;height:22px;flex:none;color:var(--g)}.mx-note p{margin:0;font-size:13.5px;line-height:1.5;color:var(--ink2)}.mx-note b{display:block;color:var(--ink);margin-bottom:3px}
.mx-code{margin:0 0 12px;padding:14px 16px;border-radius:12px;background:#16201a;color:#d9f2dc;font-size:12.5px;line-height:1.6;overflow-x:auto;white-space:pre}.mx-code .c{color:#7f9a86}
.mx-get{padding:24px 24px 20px;border-radius:18px;background:linear-gradient(160deg,#eef7ec,#f7faf6);border:1px solid #d6e8d2}
.mx-more{display:inline-flex;align-items:center;gap:6px;color:var(--g);font-weight:600;font-size:14px}.mx-more svg{width:16px;height:16px}
.mx-risk{display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:26px;align-items:start}.mx-risk>*{min-width:0}
.mx-rl{list-style:none;margin:0;padding:0}.mx-rl li{display:flex;gap:16px;padding:14px 0;border-bottom:1px solid var(--line)}.mx-rl li:first-child{padding-top:0}
.mx-ri{flex:none;width:46px;height:46px;border-radius:12px;background:#eef4ef;display:grid;place-items:center;color:var(--g)}.mx-ri svg{width:24px;height:24px}.mx-mono{font-size:13px;font-weight:800;letter-spacing:.02em}
.mx-rl h3{font-size:16px;margin:2px 0 4px}.mx-rl p{margin:0;font-size:14px;line-height:1.5;color:var(--ink2)}
.mx-shots{display:grid;gap:16px}.mx-shots a{display:block;padding:10px;border-radius:16px;background:#fbfcfb;border:1px solid var(--line);color:var(--ink);text-decoration:none}
.mx-shots img{width:100%;aspect-ratio:16/9;object-fit:cover;object-position:top;border-radius:10px;display:block}.mx-shots p{display:flex;gap:10px;margin:10px 4px 2px;font-size:13.5px;line-height:1.45}.mx-shots p svg{width:16px;height:16px;flex:none;color:var(--g)}
.mx-warn{padding:24px;border-radius:18px;background:#fff8ef;border:1px solid #f4dfc0}.mx-warn h2{display:flex;gap:10px;align-items:flex-start}.mx-warn h2 svg{width:26px;height:26px;flex:none;color:#e08a1e}
.mx-warn ul{margin:0;padding-left:18px;display:grid;gap:14px}.mx-warn li{font-size:14px;line-height:1.5;color:var(--ink2)}.mx-warn li::marker{color:#e08a1e}.mx-warn b{color:var(--ink)}
.mx-end{display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:center}
.mx-where{display:grid;grid-template-columns:150px 1fr;gap:24px;align-items:center}.mx-mini{position:relative;height:190px}.mx-mini .mx-rack{position:absolute;inset:auto 0 0 0;width:100%;bottom:0}.mx-mini .mx-u{height:52px}
.mx-cta{padding:30px;border-radius:20px;background:linear-gradient(120deg,#eef7ec,#fbfcfb);border:1px solid #d6e8d2}.mx-cta p{font-size:15px;line-height:1.55;color:var(--ink2);margin:0 0 18px}.mx-cta .sv-btn svg{width:18px;height:18px}
@media (max-width:1180px){.mx-steps{grid-template-columns:repeat(3,1fr);row-gap:30px}.mx-steps li:nth-child(4)::before{display:none}.mx-3c{grid-template-columns:1fr 1fr}.mx-get{grid-column:span 2}.mx-risk{grid-template-columns:1fr 1fr}.mx-rl{grid-column:span 2}}
@media (max-width:800px){.mx-2c,.mx-end{grid-template-columns:1fr}.mx-2c>*:first-child{padding:0 0 16px;border:0;border-bottom:1px solid var(--line)}.mx-3c,.mx-risk{grid-template-columns:1fr}.mx-get,.mx-rl{grid-column:auto}
 .mx-steps{grid-template-columns:1fr 1fr;gap:22px 14px}.mx-steps li::before{display:none}.mx-where{grid-template-columns:1fr}.mx-mini{display:none}
 .mx-tag{font-size:12px;padding:6px 10px;top:8px}.mx-u{height:40px;padding-left:10px;gap:5px}.mx-u i{width:6px;height:6px}.mx-rack{bottom:40px}.mx-win{bottom:20px;left:24%;right:24%}.mx-body{padding:10px;gap:8px}.mx-arr{top:44px}.mx-feats{gap:16px}}
"""
