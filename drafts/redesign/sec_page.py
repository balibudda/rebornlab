"""12.12.2026 (Ник, макет «Удалить вирус мало, нужно закрыть дверь»): страница /services/site-security/.
Весь текст — из content/services/site-security.md (старый SEO-текст сохранён целиком), разложен по блокам макета;
prose второй раз не выводится. Цифры — из разбора трояна (журнал) и src/cases.mjs."""
import gen_pages as G
import svc_page as S
from svc_page import I, ic

I['info'] = I.get('info') or ic('<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5h.01"/>')
I['ext'] = I.get('ext') or ic('<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>')
I['users'] = ic('<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 3.5 6"/>')
I['fork'] = ic('<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="19" r="2.5"/><circle cx="19" cy="19" r="2.5"/><path d="M12 7.5V12M12 12l-5.5 5M12 12l5.5 5"/>')
I['wall'] = ic('<rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="M3 10h18M3 15h18M9 5v5M15 10v5M9 15v4"/>')
I['doc'] = ic('<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>')
I['tgp'] = ic('<path d="M21 4 3 11l6 2 2 6 3-4 5 4z"/><path d="m9 13 9-7"/>')
I['cal'] = I.get('cal')
CHK = I['check']

FILES = [('/www', ''), ('/wp-content', ''), ('/templates', ''), ('backdoor.php', 'bad'), ('forum.php', '')]
fl = ''.join(f'<li class="{c}">{I["warn"] if c else I["folder"]}<span>{n}</span></li>' for n, c in FILES)
ART = f'''<div class="vx-art">
  <div class="vx-srv"><i></i><i></i><i></i></div>
  <div class="vx-win"><div class="mx-bar"><i></i><i></i><i></i></div><ul>{fl}</ul></div>
  <div class="vx-lens">{I["search"]}</div>
  <div class="vx-shield">{I["code"]}<b>Изолирован</b></div>
  <svg class="vx-ar" viewBox="0 0 120 60" fill="none"><path d="M6 54C30 18 70 10 108 14" stroke="currentColor" stroke-width="6" stroke-linecap="round"/><path d="m94 4 16 10-14 12" stroke="currentColor" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>
  <div class="vx-card a"><div class="mx-bar"><i></i><i></i><i></i></div><span class="vx-ok">{CHK}</span><b>Уязвимость закрыта</b></div>
  <div class="vx-card b"><div class="mx-bar"><i></i><i></i><i></i></div><svg class="vx-spark" viewBox="0 0 100 30"><path d="M2 26 18 20l12 4 14-12 12 6 14-10 12 4 14-12" fill="none" stroke="#3fb34a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg><b><span class="vx-ok s">{CHK}</span>Мониторинг включён</b></div>
</div>'''

SIGNS = ['Хостинг присылает письма «найден вредоносный файл» или блокирует аккаунт.',
         'В журнале посещений сотни запросов к одному странному <code>.php</code> с разных адресов.',
         'Сайт рассылает письма на чужие адреса, домен попадает в спам-списки.',
         'В поиске под сайтом появляются чужие заголовки или страницы, которых вы не делали.',
         'В админке есть пользователи, которых никто не заводил.']

STATS = [('doc', '10', 'файлов шаблона с уязвимым <code>unserialize()</code>'), ('code', '1', 'файл, пускавший в админку без пароля'),
         ('mail', '973', 'фальшивые подписки, через которые слали спам'), ('users', '3', 'администратора, не заходивших больше полугода'),
         ('fork', '332', 'обращения бота к трояну за 10 дней, с 38 IP')]

FIND = '''<span class="c"># PHP-файлы, изменённые за последние 14 дней (кэш не смотрим)</span>
find ~/www -name '*.php' -mtime -14 -not -path '*/cache/*' -printf '%TY-%Tm-%Td %p\\n' | sort

<span class="c"># имена из случайных символов: 932152f1caff.php и похожие</span>
find ~/www -type f -regextype posix-extended -regex '.*/[0-9a-f]{8,}\\.php'

<span class="c"># PHP в папке загрузок WordPress быть не должно вообще</span>
find ~/www/wp-content/uploads -name '*.php'

<span class="c"># опасные конструкции: выполнение присланного кода</span>
grep -rlE 'eval[[:space:]]*\\([[:space:]]*(base64_decode|gzinflate|str_rot13)' --include='*.php' ~/www'''

PUT = [('layers', 'Закрываем источник', 'Обновляем или правим уязвимый шаблон и плагины, удаляем выключенные плагины — они тоже лежат на диске, и уязвимость в них никуда не девается, убираем служебные скрипты, тестовые копии и консоли разработчика.'),
       ('code', 'Ограничиваем запуск PHP', 'В папках вроде <code>/ajax/</code> и <code>/upload/</code> открываются только рабочие файлы по списку. Подброшенный файл не запустится, даже если его снова удастся записать.'),
       ('wall', 'Фильтр ботов на nginx', 'Сканеры, копировщики сайтов и HTTP-библиотеки получают 403, Яндекс и Google проходят. Сканеры, которые ищут <code>.env</code> и <code>.git</code>, fail2ban блокирует на неделю.'),
       ('doc', 'Журнал посещений всегда включён', 'Без него атаку не разобрать.'),
       ('shield', 'Ночная проверка файлов', 'Антивирусной базой ClamAV. Полный круг по сотням тысяч файлов не нужен: смотрим всё, что изменилось на диске за двое суток, — через админку, FTP или иначе.'),
       ('mail', 'Письма с SPF и DKIM', 'Отправка от домена сайта, формы с защитой от ботов без капчи.'),
       ('cloud', 'Копии вне хостинга', 'Чтобы было куда откатиться. Подробнее — на странице <a href="/services/backup/">резервного копирования</a>.')]

LIMITS = [('refresh', 'Иногда безопаснее чистая установка.', 'Вылечить сайт без чистой копии можно не всегда. Если заражены ядро и шаблон, иногда быстрее поставить движок с нуля и перенести только данные. Так мы сделали с одним магазином на Webasyst: со старого хостинга не взяли ни одного PHP-файла.'),
          ('doc', 'История атаки ограничена журналами.', 'Восстановить её целиком получается редко: хостинги хранят журналы около 10 дней.'),
          ('shield', 'Полной гарантии нет.', 'Мы не обещаем, что сайт больше никогда не взломают. Обещаем закрыть найденное и сообщить, если появится новое.'),
          ('wallet', 'Стоимость — после разбора.', 'Объём зависит от размера сайта и глубины заражения.')]


def top(P):
    feats = ''.join(f'<li>{I[i]}<span>{t}</span></li>' for i, t in (('bolt', 'Удаляем<br>вредоносный код'), ('shield', 'Закрываем<br>уязвимость'), ('chart', 'Следим<br>и предупреждаем')))
    feats += f'<li class="vx-tg"><a href="https://t.me/Reborn_Lab" rel="noopener">{I["tgp"]}<span>Написать в Telegram<br><b>@Reborn_Lab</b></span></a></li>'
    signs = ''.join(f'<li>{CHK}<span>{x}</span></li>' for x in SIGNS)
    stats = ''.join(f'<li>{I[i]}<b>{n}</b><span>{t}</span></li>' for i, n, t in STATS)
    put = ''.join(f'<li>{I[i]}<h3>{t}</h3><p>{d}</p></li>' for i, t, d in PUT)
    lim = ''.join(f'<li>{I[i]}<p><b>{t}</b> {d}</p></li>' for i, t, d in LIMITS)
    return f'''<div class="sv mx vx">
<section class="sv-hero mx-hero"><div class="sv-w sv-hero-in">
  <div>{G.crumb(P)}<h1>Удалить вирус мало, нужно <em>закрыть дверь</em>, через которую он зашёл</h1>
  <p class="sv-lead">Чистим сайт от троянов, ищем уязвимость, через которую их подбрасывали, и ставим защиту, которая сообщит, если кто-то попробует снова.</p>
  <ul class="mx-feats">{feats}</ul></div>
  <div class="sv-art gn-art" aria-hidden="true">{ART}</div>
</div></section>

<section class="sv-sec" style="padding-top:10px"><div class="sv-w"><div class="vx-band">{I["cal"]}<p class="vx-band-h">Троян возвращался <em>год и девять месяцев</em></p>
  <p>На одном сайте клиент жил с возвращающимся трояном год и девять месяцев. Антивирус хостинга удалял заражённые файлы, но не закрывал точку входа: дыра была в устаревшем шаблоне. Пока её не закрыли, удаление файлов ничего не давало.</p></div></div></section>

<section class="sv-sec"><div class="sv-w"><h2 class="mx-h2">Как выглядит заражение сайта и как мы его ищем</h2>
<div class="vx-3">
  <div><h3 class="vx-h">Типичные признаки, что сайт заражён</h3><p class="mx-p">Сайт открывается, заявки приходят, снаружи всё нормально. Признаки заражения видны в другом месте:</p><ul class="mx-chk">{signs}</ul><p class="mx-p">Один признак ещё не доказывает взлом, поэтому сопоставляем журналы, файлы, права доступа и изменения в коде.</p></div>
  <div class="vx-inc"><div><h3 class="vx-h">Пример инцидента: реальные данные</h3><ul class="vx-stats">{stats}</ul></div>
    <div><div class="mx-note">{I["info"]}<p><b>Уязвимость была в шаблоне, не в ядре Битрикса.</b> Шаблон не обновлялся с апреля 2023 года.</p></div>
    <p class="mx-p" style="margin-top:14px">На хостинге промышленной компании с февраля 2025 года антивирус четыре раза удалял один и тот же троян, а тот возвращался. Вместо трояна мы поставили ловушку: она отвечает боту так же, но ничего не выполняет и записывает команды. Бот приходил ровно раз в 10–12 минут, с одного IP, каждый раз «новым браузером» вроде Internet Explorer 8. Подробности — в журнале: <a href="/journal/kejs-troyan-v-bitrikse-zashchita-sajta/">«Сайт работал, а внутри жил троян»</a>.</p></div></div>
</div>
<div class="vx-find"><div><h3 class="vx-h">Как ищем изнутри</h3>
  <p class="mx-p">Начинаем с журнала посещений и списка недавно изменённых файлов. Подброшенный скрипт обычно выдаёт себя именем из случайных символов или папкой, где PHP быть не должно. Сами по себе такие проверки заражение не доказывают: у файла может быть нормальное назначение, поэтому каждую находку смотрим отдельно.</p>
  <p class="mx-p">Затем проверяем пользователей админки и права. В WordPress лишний администратор находится одним запросом к базе, в Битриксе он виден в группе «Администраторы». Каждого, кого вы не узнаёте, отключаем до выяснения.</p>
  <p class="mx-p">Когда находки собраны в один список, видно, откуда пришло заражение и через какую дыру. От этого зависит, что закрываем первым: шаблон, плагин, забытый служебный скрипт или лишнего администратора.</p></div>
  <pre class="mx-code">{FIND}</pre></div>
</div></section>

<section class="sv-sec"><div class="sv-w"><h2 class="mx-h2">Что ставим после чистки</h2><ul class="vx-put">{put}</ul></div></section>

<section class="sv-sec"><div class="sv-w"><div class="vx-learn"><div class="vx-learn-h">{I["info"]}<h2 class="mx-h3">Что мы изменили в собственной практике</h2></div>
  <div class="vx-learn-b">
  <p>Ошибались и мы — это тоже часть работы. В том же разборе в первом отчёте мы написали, что на одном из сайтов нет Яндекс Метрики: страница при первой проверке пришла без счётчика, и мы не перепроверили. Метрика там была. Исправили отчёт и заодно нашли настоящую проблему: цели второго сайта уходили в чужой счётчик.</p>
  <p>Второй случай: проверяя форму подписки, мы отправили подписку на несуществующий адрес, и возврат «не доставлено» пришёл клиенту на почту. С тех пор формы с письмами проверяем только по журналам почтового сервера, без тестовых писем.</p>
  <p>И вывод из практики: через час после выпуска сертификата для нового домена на сайт пришёл сканер. Он нашёл адрес в открытом журнале сертификатов и за две минуты сделал 2 021 запрос в поисках <code>.env</code>, <code>.git</code>, ключей и бэкапов. Поэтому защиту ставим до запуска сайта, а не после первого взлома.</p></div></div></div></section>

<section class="sv-sec"><div class="sv-w"><h2 class="mx-h2">Примеры из нашей работы</h2><div class="vx-cases">
  <a href="/cases/progressive-economy/"><img src="/assets/cases/progressive.jpg" alt="Сайт научного журнала" loading="lazy"><div><h3>Научный журнал {I["ext"]}</h3><p>Ночная копия и проверка новых файлов на трояны: изменения на сайте контролируются автоматически, о находках приходит сообщение.</p></div></a>
  <a href="/cases/komnatyspb/"><img src="/assets/cases/komnatyspb.jpg" alt="Сайт мини-отеля «Комнаты»" loading="lazy"><div><h3>Мини-отель «Комнаты» {I["ext"]}</h3><p>Фильтр ботов, журнал посещений, fail2ban и кэш стоят с первого дня: подозрительные запросы отсекаются, вход в админку защищён от перебора паролей.</p></div></a>
</div></div></section>

<section class="sv-sec"><div class="sv-w"><h2 class="mx-h2">Честные ограничения</h2><ul class="vx-lim">{lim}</ul></div></section>
</div>'''


G.reg('services/site-security', {'crumb': 'Лечение от вирусов', 'about': 'лечением от вирусов', 'noprose': True, 'art': '', 'blocks': [], 'h1': '', 'lead': '',
       'consult': ('Сайт заражён <em>или хостинг его заблокировал?</em>', 'Пришлите адрес — посмотрим журнал и файлы и скажем, откуда пришло заражение.')})
S.TOPS['services/site-security'] = top

CSS = r"""
/* ── лечение от вирусов по макету (12.12) ── */
.vx-art{position:absolute;inset:0}
.vx-srv{position:absolute;left:0;top:70px;width:16%;height:220px;border-radius:12px;background:linear-gradient(160deg,#6d757d,#3f464d);display:grid;gap:10px;padding:16px 10px;box-shadow:0 20px 30px -18px rgba(0,0,0,.6)}
.vx-srv i{border-radius:6px;background:rgba(255,255,255,.12);position:relative}.vx-srv i::after{content:"";position:absolute;left:8px;top:50%;width:7px;height:7px;margin-top:-3.5px;border-radius:50%;background:#8cf08a;box-shadow:0 0 6px #8cf08a}
.vx-win{position:absolute;left:9%;top:30px;width:44%;border-radius:16px;background:#fff;border:1px solid var(--line);box-shadow:0 30px 50px -24px rgba(20,40,30,.5)}
.vx-win ul{list-style:none;margin:0;padding:12px 16px 18px;display:grid;gap:8px}.vx-win li{display:flex;gap:10px;align-items:center;font-size:13.5px;padding:6px 8px;border-radius:8px;font-family:ui-monospace,monospace}
.vx-win li svg{width:20px;height:20px;color:#8a9a90}.vx-win li.bad{background:#fde8e8;color:#b3261e}.vx-win li.bad svg{color:#d93025}
.vx-lens{position:absolute;left:38%;top:190px;width:86px;height:86px;border-radius:50%;display:grid;place-items:center}.vx-lens svg{width:86px;height:86px;color:#2b3530;stroke-width:2.4}
.vx-shield{position:absolute;left:55%;top:110px;width:19%;aspect-ratio:.85;clip-path:polygon(50% 0,100% 15%,100% 55%,50% 100%,0 55%,0 15%);background:linear-gradient(160deg,#5fbf63,#2c7a36);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;color:#fff}
.vx-shield svg{width:44px;height:44px;padding:8px;border-radius:10px;background:#fde3e3;color:#d93025}.vx-shield b{font-size:13px}
.vx-ar{position:absolute;left:64%;top:40px;width:14%;color:#7cb27a}
.vx-card{position:absolute;right:0;width:24%;border-radius:14px;background:#fff;border:1px solid var(--line);box-shadow:0 20px 40px -22px rgba(20,40,30,.5);text-align:center;padding-bottom:14px}
.vx-card.a{top:20px}.vx-card.b{top:190px}.vx-card b{display:flex;gap:6px;justify-content:center;align-items:center;font-size:13px;padding:0 8px}
.vx-ok{display:grid;place-items:center;width:34px;height:34px;margin:10px auto 6px;border-radius:50%;background:var(--g2)}.vx-ok svg{width:20px;height:20px;color:#fff}.vx-ok.s{width:20px;height:20px;margin:0}.vx-ok.s svg{width:12px;height:12px}
.vx-spark{display:block;width:80%;margin:10px auto 6px}
.vx-tg a{display:flex;align-items:center;gap:12px;color:var(--ink);text-decoration:none;padding-left:22px;border-left:1px solid var(--line)}.vx-tg b{color:var(--g)}
.vx-band{display:grid;grid-template-columns:auto auto 1fr;gap:26px;align-items:center;padding:24px 30px;border-radius:18px;background:linear-gradient(120deg,#eef7ec,#fbfcfb);border:1px solid #d6e8d2}
.vx-band>svg{width:40px;height:40px;color:var(--g)}.vx-band-h{margin:0;font-size:24px;font-weight:700;line-height:1.2;letter-spacing:-.01em;padding-right:26px;border-right:1px solid #cfe2ca;max-width:330px}
.vx-band p:last-child{margin:0;font-size:15px;line-height:1.55;color:var(--ink2)}
.vx-3{display:grid;grid-template-columns:1fr 1.7fr;gap:30px;align-items:start}.vx-3>*{min-width:0}
.vx-h{font-size:18px;margin:0 0 12px}
.vx-inc{display:grid;grid-template-columns:1fr 1fr;gap:24px;padding:22px;border-radius:18px;background:#f6f8fb;border:1px solid var(--line)}.vx-inc>*{min-width:0}
.vx-stats{list-style:none;margin:0;padding:0;display:grid;gap:12px}.vx-stats li{display:grid;grid-template-columns:24px 52px 1fr;gap:10px;align-items:center}
.vx-stats svg{width:22px;height:22px;color:var(--ink2)}.vx-stats b{font-size:22px;letter-spacing:-.02em}.vx-stats span{font-size:13.5px;line-height:1.35;color:var(--ink2)}
.vx-find{display:grid;grid-template-columns:1fr 1.25fr;gap:30px;margin-top:30px;align-items:start}.vx-find>*{min-width:0}
.vx code,.mx-chk code{padding:1px 5px;border-radius:5px;background:#eef2ef;font-size:.9em;color:#1f6a2a}
.vx-put{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(7,1fr);gap:12px}
.vx-put li{padding:18px 14px;border-radius:16px;background:#fbfcfb;border:1px solid var(--line);min-width:0}.vx-put svg{width:30px;height:30px;color:var(--g);margin-bottom:10px}
.vx-put h3{font-size:15px;margin:0 0 6px;line-height:1.25}.vx-put p{margin:0;font-size:13px;line-height:1.45;color:var(--ink2)}.vx-put a{color:var(--g)}
.vx-learn{display:grid;grid-template-columns:300px 1fr;gap:30px;padding:26px 30px;border-radius:18px;background:#f6f8fb;border:1px solid var(--line)}
.vx-learn-h{display:flex;gap:14px;align-items:flex-start;padding-right:26px;border-right:1px solid var(--line)}.vx-learn-h svg{width:30px;height:30px;flex:none;color:var(--g)}.vx-learn-h h2{margin:0}
.vx-learn-b p{margin:0 0 10px;font-size:14.5px;line-height:1.55;color:var(--ink2)}
.vx-cases{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.vx-cases a{display:grid;grid-template-columns:1.1fr 1fr;gap:20px;padding:16px;border-radius:18px;background:#fbfcfb;border:1px solid var(--line);color:var(--ink);text-decoration:none;align-items:center}
.vx-cases img{width:100%;aspect-ratio:16/10;object-fit:cover;object-position:top;border-radius:10px;box-shadow:0 16px 30px -20px rgba(0,0,0,.5)}
.vx-cases h3{display:flex;gap:8px;align-items:center;font-size:18px;margin:0 0 8px}.vx-cases h3 svg{width:16px;height:16px;color:var(--g)}.vx-cases p{margin:0;font-size:14px;line-height:1.5;color:var(--ink2)}
.vx-lim{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:16px 30px}.vx-lim li{display:flex;gap:14px}.vx-lim svg{width:26px;height:26px;flex:none;color:var(--g)}
.vx-lim p{margin:0;font-size:14.5px;line-height:1.5;color:var(--ink2)}.vx-lim b{display:block;color:var(--ink);font-size:15.5px;margin-bottom:2px}
@media (max-width:1180px){.vx-put{grid-template-columns:repeat(4,1fr)}.vx-3{grid-template-columns:1fr}.vx-cases a{grid-template-columns:1fr}}
@media (max-width:800px){.vx-band,.vx-learn{grid-template-columns:1fr;gap:14px}.vx-band-h,.vx-learn-h{border:0;padding:0}.vx-inc,.vx-find,.vx-cases,.vx-lim{grid-template-columns:1fr}.vx-put{grid-template-columns:1fr 1fr}
 .vx-tg a{border:0;padding:0}.vx-win li{font-size:10.5px;padding:3px 5px;gap:6px}.vx-win li svg{width:14px;height:14px}.vx-win ul{padding:8px;gap:3px}.vx-lens{top:150px}.vx-lens svg{width:56px;height:56px}
 .vx-srv{height:150px;top:60px}.vx-card b{font-size:10.5px}.vx-card.b{top:150px}.vx-shield b{font-size:10px}.vx-shield svg{width:30px;height:30px;padding:5px}}
"""
