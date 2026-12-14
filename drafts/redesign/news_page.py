"""13.12.2026 (Ник, макет Image #88: «хочу новости теперь делать уникальными в шаблоне»).
Шаблон «новость» для статьи журнала. Включается, если есть drafts/redesign/news/<slug>.json.
Берёт собранную build.mjs страницу статьи и перестраивает её верх и раскладку:
  • герой: метка рубрики · дата · время чтения, h1 (часть после «. » — серым подзаголовком внутри h1),
    вводный абзац (первый абзац текста), автор, справа иллюстрация (ART[cfg.art] — своя под каждую новость);
  • полоса из трёх тезисов (cfg.keys);
  • две колонки: текст + справа липкая колонка «В статье» (по h2) и «Коротко» (cfg.short);
  • в тексте метки из md: <div data-nw="timeline"></div> → «Ключевые даты» (cfg.timeline),
    <div data-nw="pair"></div> → совет + карточка «Что проверяем» (cfg.note, cfg.check).
Блок «> **Коротко.**» из md в этом шаблоне не показываем (его заменяет «Коротко» справа), в md он остаётся для поиска.
Настройки JSON:
  art      — ключ иллюстрации в ART
  keys     — [[значок, текст], ×3]; значки — IC
  short    — [[подпись, текст], …]
  timeline — {"h": "Ключевые даты", "items": [[дата, текст], …]}
  note     — текст совета (строка, можно пусто)
  check    — {"h": "…", "items": [[значок, заголовок, текст], …]}"""
import os, re, json
import html as H

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'news')

_P = {
    'refresh': '<path d="M20 11a8 8 0 0 0-14.6-4.5M4 4v4h4"/><path d="M4 13a8 8 0 0 0 14.6 4.5M20 20v-4h-4"/>',
    'layers': '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/><path d="m3 17.5 9 5 9-5" opacity=".55"/>',
    'shield': '<path d="M12 3 4.5 6v6c0 4.6 3.2 8 7.5 9 4.3-1 7.5-4.4 7.5-9V6z"/><path d="m8.6 12.2 2.4 2.4 4.6-4.8"/>',
    'file': '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/>',
    'db': '<ellipse cx="12" cy="5.5" rx="7.5" ry="2.8"/><path d="M4.5 5.5v13c0 1.5 3.4 2.8 7.5 2.8s7.5-1.3 7.5-2.8v-13"/><path d="M4.5 12c0 1.5 3.4 2.8 7.5 2.8s7.5-1.3 7.5-2.8"/>',
    'log': '<rect x="3.5" y="4" width="17" height="16" rx="2"/><path d="M7.5 9h2M7.5 13h2M7.5 17h2M12 9h5M12 13h5M12 17h3"/>',
    'info': '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>',
    'check': '<circle cx="12" cy="12" r="9"/><path d="m8 12.3 2.8 2.8L16.5 9.5"/>',
    'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    'bars': '<path d="M5 20V11M12 20V5M19 20v-7"/>',
    'tick': '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    'gear': '<circle cx="12" cy="12" r="3"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M5.3 18.7l2.1-2.1M16.6 7.4l2.1-2.1"/>',
    'search': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m20 20-4.8-4.8"/>',
    'bolt': '<path d="M13 2.5 4.5 13.5H12l-1 8 8.5-11H12z"/>',
    'cal': '<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 10h17M8.5 3v4M15.5 3v4"/>',
    'stack': '<ellipse cx="12" cy="6" rx="7.5" ry="2.8"/><path d="M4.5 6v6c0 1.5 3.4 2.8 7.5 2.8s7.5-1.3 7.5-2.8V6"/><path d="M4.5 12v6c0 1.5 3.4 2.8 7.5 2.8s7.5-1.3 7.5-2.8v-6"/>',
    'x': '<path d="M6 6l12 12M18 6 6 18"/>',
    'target': '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><path d="m12 12 7-7M16 5h3v3"/>',
    'doc': '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
    'copy': '<rect x="8.5" y="8.5" width="11" height="11" rx="2"/><path d="M15.5 8.5V6a1.5 1.5 0 0 0-1.5-1.5H6A1.5 1.5 0 0 0 4.5 6v8A1.5 1.5 0 0 0 6 15.5h2.5"/>',
    'folder': '<path d="M3.5 7a2 2 0 0 1 2-2h4l2 2.5h7a2 2 0 0 1 2 2V17a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2z"/>',
}


def IC(k, cls='nw-ic'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_P[k]}</svg>'


def _menu_ic(d):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'


# ── иллюстрации героя (HTML+SVG, свои под каждую новость, без картинок со стороны) ──
def art_wp_users(cfg=None):
    menu = [('<path d="M4 11 12 4l8 7v9h-5v-6H9v6H4z"/>', 'Консоль', 0),
            ('<path d="M4 20h4L19 9l-4-4L4 16z"/>', 'Записи', 0),
            ('<path d="M6 3h9l4 4v14H6z"/>', 'Страницы', 0),
            ('<circle cx="12" cy="8" r="3.5"/><path d="M5 20c.8-3.6 3.6-5.5 7-5.5s6.2 1.9 7 5.5"/>', 'Пользователи', 1),
            ('<path d="M14.5 6.5a4 4 0 0 0-5.3 5.3L4 17l3 3 5.2-5.2a4 4 0 0 0 5.3-5.3l-2.4 2.4-2.6-.6-.6-2.6z"/>', 'Инструменты', 0),
            ('<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>', 'Настройки', 0)]
    m = ''.join(f'<li class="{"on" if on else ""}">{_menu_ic(d)}<span>{t}</span></li>' for d, t, on in menu)
    rows = [('admin', 'Администратор', ''), ('editor', 'Редактор', ''), ('wp_service', 'Администратор', 'hid'), ('manager', 'Редактор', '')]
    av = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="9" r="4" fill="currentColor"/><path d="M4 21c1-4.2 4.2-6.5 8-6.5s7 2.3 8 6.5z" fill="currentColor"/></svg>'
    av_h = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.4" stroke-dasharray="2.2 2"><circle cx="12" cy="9" r="4"/><path d="M4 21c1-4.2 4.2-6.5 8-6.5s7 2.3 8 6.5z"/></svg>'
    r = ''.join(f'<div class="wa-r {c}"><span class="wa-av">{av_h if c else av}</span><b>{n}</b><span>{role}</span></div>' for n, role, c in rows)
    lens = ('<svg class="wa-lens" viewBox="0 0 160 160" aria-hidden="true"><defs><radialGradient id="nwg" cx="45%" cy="40%" r="60%">'
            '<stop offset="0" stop-color="#bff3b9" stop-opacity=".75"/><stop offset=".7" stop-color="#4cc24f" stop-opacity=".22"/>'
            '<stop offset="1" stop-color="#2f8f3a" stop-opacity=".1"/></radialGradient></defs>'
            '<path d="M93 93 146 146" stroke="#2b2f31" stroke-width="15" stroke-linecap="round"/>'
            '<path d="M93 93 108 108" stroke="#7b8287" stroke-width="16" stroke-linecap="round"/>'
            '<circle cx="58" cy="58" r="46" fill="url(#nwg)" stroke="#3a3f42" stroke-width="9"/>'
            '<circle cx="58" cy="58" r="41" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2"/>'
            '<path d="M30 40a34 34 0 0 1 22-16" stroke="#fff" stroke-opacity=".8" stroke-width="5" stroke-linecap="round" fill="none"/></svg>')
    leaf = ('<svg class="wa-leaf" viewBox="0 0 120 160" aria-hidden="true"><g fill="#5f9b55">'
            '<path d="M60 160C58 120 50 80 30 46c18 10 30 34 34 62z" opacity=".55"/>'
            '<path d="M62 160c2-46 14-86 40-118-6 30-14 64-30 100z" opacity=".7"/>'
            '<path d="M58 160C40 130 14 112 0 104c26 0 48 16 62 44z" opacity=".45"/></g></svg>')
    return (f'<div class="wa" aria-hidden="true">{leaf}<div class="wa-win"><div class="wa-bar"><i></i><i></i><i></i></div>'
            f'<div class="wa-body"><ul class="wa-menu">{m}</ul><div class="wa-main"><p class="wa-h">Пользователи</p>'
            f'<div class="wa-t"><div class="wa-r wa-hd"><span></span><b>Имя</b><span>Роль</span></div>{r}</div></div></div></div>'
            f'<div class="wa-stand"></div>{lens}</div>')


def art_server(cfg=None):
    led = ''.join(f'<i style="top:{t}%"></i>' for t in (16, 34, 52, 70, 88))
    rack = ''.join(f'<div class="nsv-rk" style="top:{y}%"><b></b><b></b><b></b></div>' for y in (6, 30, 54, 78))
    nlogo = ('<svg class="nsv-n" viewBox="0 0 100 110" aria-hidden="true"><path d="M50 4 94 29v52L50 106 6 81V29z" fill="#0f9d3a" stroke="#7af08f" stroke-width="3"/>'
             '<path d="M35 77V33h6l20 30V33h6v44h-6L41 47v30z" fill="#fff"/></svg>')
    php = '<svg class="nsv-php" viewBox="0 0 160 84" aria-hidden="true"><ellipse cx="80" cy="42" rx="77" ry="39" fill="#7a86b8" stroke="#3f4d82" stroke-width="3"/><text x="80" y="56" text-anchor="middle" font-family="Arial,sans-serif" font-style="italic" font-weight="700" font-size="44" fill="#fff" stroke="#232a4a" stroke-width="1.5">php</text></svg>'
    term = ('<div class="nsv-term"><div class="nsv-tbar"><i></i><i></i><i></i></div><pre>'
            '<span class="c">$ nginx -v</span>\n<span>  nginx/1.24.0</span>\n\n<span class="c">$ dpkg -l nginx | tail -1</span>\n<span>  nginx  <b>1.24.0-2ubuntu7.21</b></span></pre></div>')
    badge = f'<div class="nsv-badge">{IC("shield")}<span>Исправления<br>установлены</span></div>'
    return (f'<div class="nsv" aria-hidden="true"><div class="nsv-rack">{rack}</div>{term}{badge}'
            f'<div class="nsv-box"><div class="nsv-grill"></div>{nlogo}{php}<div class="nsv-leds">{led}</div></div></div>')


def art_form(cfg):
    u = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="9" r="4" fill="currentColor"/><path d="M4 21c1-4.2 4.2-6.5 8-6.5s7 2.3 8 6.5z" fill="currentColor"/></svg>'
    ph = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h3l1.5 5-2 1.5a12 12 0 0 0 5 5l1.5-2 5 1.5v3a2 2 0 0 1-2 2A17 17 0 0 1 5 5a2 2 0 0 1 2-2z" fill="currentColor"/></svg>'
    cards = ''.join(f'<div class="fa-c"><b>{H.escape(a)}</b><span>{H.escape(b)}</span></div>' for a, b in cfg.get('art_cards', []))
    leaf = ('<svg class="fa-leaf" viewBox="0 0 120 160" aria-hidden="true"><g fill="#5f9b55">'
            '<path d="M60 160C58 120 50 80 30 46c18 10 30 34 34 62z" opacity=".55"/><path d="M62 160c2-46 14-86 40-118-6 30-14 64-30 100z" opacity=".7"/>'
            '<path d="M58 160C40 130 14 112 0 104c26 0 48 16 62 44z" opacity=".45"/></g></svg>')
    return (f'<div class="fa" aria-hidden="true">{leaf}<div class="fa-win"><div class="fa-bar"><i></i><i></i><i></i><span>🔒 site.ru</span></div>'
            f'<div class="fa-body"><p class="fa-h">Оставьте заявку</p><div class="fa-in">{u}Ваше имя</div><div class="fa-in">{ph}Телефон</div>'
            f'<div class="fa-btn">Отправить заявку</div><div class="fa-agr"><span class="fa-chk">✓</span><span>Я согласен на обработку персональных данных</span>'
            f'<span class="fa-doc">{IC("doc")}<span><u>Согласие</u><br><small>(отдельный документ)</small></span></span></div></div></div>'
            f'<div class="fa-stand"></div><div class="fa-cards">{cards}</div></div>')


def art_webmaster(cfg):
    menu = [('<path d="M4 11 12 4l8 7v9h-5v-6H9v6H4z"/>', 'Сводка', 0), ('<rect x="5" y="4" width="14" height="16" rx="2"/><path d="M9 9h6M9 13h6"/>', 'Индексирование', 1),
            ('<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/>', 'Sitemap', 0),
            ('<path d="M20 11a8 8 0 0 0-14.6-4.5M4 4v4h4"/><path d="M4 13a8 8 0 0 0 14.6 4.5M20 20v-4h-4"/>', 'Переобход', 0),
            ('<path d="M12 3 4.5 6v6c0 4.6 3.2 8 7.5 9 4.3-1 7.5-4.4 7.5-9V6z"/>', 'Состояние сайта', 0)]
    m = ''.join(f'<li class="{"on" if on else ""}">{_menu_ic(d)}<span>{t}</span></li>' for d, t, on in menu)
    st = [('ok', 'Анализ robots.txt', 'работает'), ('ok', 'Проверка индексирования', 'работает'), ('i', 'Sitemap', 'только для чтения'), ('w', 'Переобход страниц', 'ограничен')]
    mark = {'ok': '<span class="wm-s ok">✓</span>', 'i': '<span class="wm-s i">i</span>', 'w': f'<span class="wm-s w">{IC("clock")}</span>'}
    rows = ''.join(f'<div class="wm-r">{mark[k]}<b>{t}</b><span class="wm-v {k}">{v}</span></div>' for k, t, v in st)
    return (f'<div class="wm" aria-hidden="true"><div class="wm-scr"><div class="wm-top"><span class="wm-ya">Я</span><b>Яндекс Вебмастер</b></div>'
            f'<div class="wm-body"><ul class="wm-menu">{m}</ul><div class="wm-card"><p>Состояние сервисов</p>{rows}</div></div></div>'
            f'<div class="wm-base"></div></div>')


def art_php(cfg):
    return ('<div class="npx" aria-hidden="true"><div class="npx-win"><div class="fa-bar"><i></i><i></i><i></i></div>'
            '<pre><span>&lt;?php</span>\n<span>echo PHP_VERSION;</span>\n<span class="npx-c">// 8.4 — оптимально для 2027</span></pre></div>'
            '<div class="npx-tile"><b>PHP</b><i></i></div><div class="npx-stand"></div></div>')


def _nx_scr(title, body, cls=''):
    return (f'<div class="nxa-scr {cls}"><div class="nxa-bar"><i></i><i></i><i></i><span>{title}</span></div>{body}</div>')


def art_mobile(cfg):
    lap = _nx_scr('ваш-сайт.ru', '<div class="nxa-page"><b></b><i></i><i></i><i class="s"></i><div class="nxa-blk"></div></div>', 'nxa-lap')
    phone = ('<div class="nxa-ph"><div class="nxa-ph-st"><b>МТС</b><span>4G</span><em><i style="height:4px"></i><i style="height:7px"></i><i style="height:10px"></i><i style="height:13px"></i></em></div>'
             '<div class="nxa-ph-err"><span class="nxa-x">✕</span><b>Не удаётся открыть сайт</b><small>Время ожидания истекло</small></div></div>')
    chips = ('<div class="nxa-chip ok"><span>✓</span>Wi-Fi: открывается</div>'
             '<div class="nxa-chip bad"><span>✕</span>Мобильный: нет ответа</div>')
    return f'<div class="nxa nxa-mob" aria-hidden="true">{lap}{phone}<div class="nxa-chips">{chips}</div></div>'


def art_outbound(cfg):
    rows = [('Let\'s Encrypt', 'ok', 'отвечает'), ('Google', 'ok', 'отвечает'), ('Cloudflare', 'ok', 'отвечает'), ('Telegram', 'bad', 'нет соединения'), ('Облако Mail', 'ok', 'отвечает')]
    svc = ''.join(f'<div class="nxa-svc {k}"><span class="nxa-dot">{"✓" if k == "ok" else "✕"}</span><b>{t}</b><em>{v}</em></div>' for t, k, v in rows)
    srv = ('<div class="nxa-srv"><div class="nxa-srv-h">Сервер · Россия</div>' + ''.join('<div class="nxa-srv-u"><i></i><i></i><b></b></div>' for _ in range(3)) + '</div>')
    return (f'<div class="nxa nxa-out" aria-hidden="true">{srv}<svg class="nxa-lines" viewBox="0 0 100 100" preserveAspectRatio="none">'
            + ''.join(f'<path d="M0 50 C40 50 40 {y} 100 {y}" class="{c}"/>' for y, c in ((10, 'ok'), (30, 'ok'), (50, 'ok'), (70, 'bad'), (90, 'ok')))
            + f'</svg><div class="nxa-svcs"><p>Исходящие соединения · 13.12</p>{svc}</div></div>')


def art_backup(cfg):
    host = ('<div class="nxa-host"><div class="nxa-srv-h">Хостинг</div>' + ''.join('<div class="nxa-srv-u off"><i></i><i></i><b></b></div>' for _ in range(3))
            + '<div class="nxa-down">✕ недоступен</div></div>')
    days = ''.join(f'<li class="{"on" if i < 4 else ""}"><b>{d}</b><span>{"копия" if i < 4 else ""}</span></li>' for i, d in enumerate(['пн', 'вт', 'ср', 'чт', 'пт']))
    cloud = ('<div class="nxa-cloud"><svg viewBox="0 0 120 70"><path d="M30 62h62a20 20 0 0 0 2-40A28 28 0 0 0 40 18a22 22 0 0 0-10 44z"/></svg>'
             f'<b>Облако · 4 копии</b><ul>{days}</ul></div>')
    pc = '<div class="nxa-pc"><div class="nxa-pc-s"><span>✓</span>копия у вас</div><div class="nxa-pc-b"></div></div>'
    return f'<div class="nxa nxa-bk" aria-hidden="true">{host}<div class="nxa-arr">→</div>{cloud}{pc}</div>'


def art_metrika(cfg):
    a = [62, 70, 66, 78, 74, 86, 82]; b = [40, 36, 30, 28, 22, 20, 18]
    bars = lambda v, c: ''.join(f'<i class="{c}" style="height:{x}%"></i>' for x in v)
    return ('<div class="nxa nxa-mv" aria-hidden="true">'
            + _nx_scr('Клики из поиска', f'<div class="nxa-ch"><div class="nxa-bars">{bars(a, "w")}</div><div class="nxa-lg"><span class="w"></span>Вебмастер: клики</div></div>', 'nxa-c1')
            + _nx_scr('Визиты', f'<div class="nxa-ch"><div class="nxa-bars">{bars(b, "m")}</div><div class="nxa-lg"><span class="m"></span>Метрика: визиты</div></div>', 'nxa-c2')
            + '<div class="nxa-gap"><b>в разы меньше</b><span>страница не загрузилась, счётчик не сработал</span></div></div>')


def art_indexnow(cfg):
    row = lambda d, n, k, t, w, c: (f'<div class="nxa-ix {c}"><div class="nxa-ix-h"><b>{d}</b><span>{n} адресов</span></div>'
                                   f'<div class="nxa-ix-bar"><i style="width:{w}%"></i></div><div class="nxa-ix-f"><b>{k}</b> открыл робот · {t}</div></div>')
    bot = ('<div class="nxa-bot"><svg viewBox="0 0 64 64"><rect x="10" y="18" width="44" height="34" rx="12"/><circle cx="25" cy="34" r="5" class="e"/><circle cx="39" cy="34" r="5" class="e"/>'
           '<path d="M32 18V8"/><circle cx="32" cy="7" r="3"/></svg><span>YandexBot</span></div>')
    return ('<div class="nxa nxa-in" aria-hidden="true">' + _nx_scr('IndexNow → Яндекс',
            row('12 декабря', 105, '2', '~20 часов', 2, 'slow') + row('13 декабря', 5, '5', '~10 минут', 100, 'fast')) + bot + '</div>')


def _quotes(q):
    it = ''.join(f'<figure class="nwq-c"><blockquote>«{H.escape(t)}»</blockquote><figcaption>{H.escape(w)}</figcaption></figure>' for t, w in q)
    return f'<div class="nwq" style="--n:{len(q)}">{it}</div>'


# ── 13.12: типовые сцены для обложек и героя старых статей (cfg.art = 'g', cfg.g = {...}) ──
_NXG_IC = {'ok': '✓', 'bad': '✕', 'warn': '!', 'info': 'i'}


_NXG_SVG = {'ok': '<path d="M5 12.5l4.2 4L19 7"/>', 'bad': '<path d="M7 7l10 10M17 7L7 17"/>',
            'warn': '<path d="M12 6v8M12 18v.5"/>', 'info': '<path d="M12 11v7M12 6.5v.5"/>'}


def _nxg_dot(k):
    return (f'<span class="nxg-d {H.escape(k)}"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" '
            f'stroke-linecap="round" stroke-linejoin="round">{_NXG_SVG.get(k, _NXG_SVG["ok"])}</svg></span>')


def _nxg_num(v):
    # 47000 → «47 000», 3.5 → «3,5»
    if isinstance(v, (int, float)):
        t = f'{v:,.2f}'.rstrip('0').rstrip('.') if isinstance(v, float) else f'{v:,}'
        return t.replace(',', ' ').replace('.', ',')
    return str(v)


def _nxg_body(g):
    k = g.get('kind', 'panel'); e = H.escape
    if k == 'panel':
        return '<div class="nxg-rows">' + ''.join(f'<div class="nxg-row">{_nxg_dot(st)}<b>{e(t)}</b><em class="{e(st)}">{e(v)}</em></div>' for st, t, v in g['rows']) + '</div>'
    if k == 'bars':
        m = max(float(x[1]) for x in g['bars']) or 1
        u = e(g.get('unit', ''))
        return ('<div class="nxg-bars">' + ''.join(
            f'<div class="nxg-bar{" hl" if len(x) > 2 and x[2] else ""}"><span>{e(x[0])}</span><i><s style="width:{max(3, float(x[1]) / m * 100):.0f}%"></s></i><b>{e(_nxg_num(x[1]))}{u}</b></div>'
            for x in g['bars']) + '</div>')
    if k == 'terminal':
        return '<pre class="nxg-term">' + '\n'.join(
            (f'<span class="c">{e(l)}</span>' if l.startswith('$') else f'<span class="ok">{e(l[1:].strip())}</span>' if l.startswith('+') else f'<span class="bad">{e(l[1:].strip())}</span>' if l.startswith('-') else e(l))
            for l in g['lines']) + '</pre>'
    if k == 'stats':
        return '<div class="nxg-stats" style="--n:%d">' % len(g['items']) + ''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in g['items']) + '</div>'
    if k == 'compare':
        side = lambda x, c: f'<div class="nxg-cmp {c}"><p>{_nxg_dot("bad" if c == "a" else "ok")}{e(x["t"])}</p>' + ''.join(f'<span>{e(r)}</span>' for r in x['rows']) + '</div>'
        return '<div class="nxg-cmps">' + side(g['a'], 'a') + side(g['b'], 'b') + '</div>'
    if k == 'steps':
        return '<ol class="nxg-steps">' + ''.join(f'<li><i>{n + 1}</i><div><b>{e(t)}</b>' + (f'<span>{e(d)}</span>' if d else '') + '</div></li>' for n, (t, d) in enumerate(g['items'])) + '</ol>'
    if k == 'browser':
        st = g.get('status', 'ok')
        return (f'<div class="nxg-site"><b></b><i></i><i></i><i class="s"></i><div class="nxg-hero"></div>'
                f'<div class="nxg-msg {e(st)}">{_nxg_dot(st)}<span>{e(g.get("msg", ""))}</span></div></div>')
    return ''


def art_g(cfg):
    g = cfg['g']; e = H.escape
    win = (f'<div class="nxg-win"><div class="nxa-bar"><i></i><i></i><i></i><span>{e(g.get("title", ""))}</span></div>'
           f'<div class="nxg-body">{_nxg_body(g)}</div></div>')
    badge = ''
    if g.get('badge'):
        st, t = g['badge'][0], g['badge'][1]; sub = g['badge'][2] if len(g['badge']) > 2 else ''
        badge = f'<div class="nxg-badge {e(st)}">{_nxg_dot(st)}<div><b>{e(t)}</b>' + (f'<span>{e(sub)}</span>' if sub else '') + '</div></div>'
    chips = ''.join(f'<div class="nxa-chip {"ok" if st == "ok" else "bad"}"><span>{"✓" if st == "ok" else "✕"}</span>{e(t)}</div>' for st, t in g.get('chips', [])[:2])
    return f'<div class="nxa nxg nxg-k-{e(g.get("kind", "panel"))}" aria-hidden="true">{win}{badge}' + (f'<div class="nxg-chips">{chips}</div>' if chips else '') + '</div>'


ART = {'wp-users': art_wp_users, 'server': art_server, 'form': art_form, 'webmaster': art_webmaster, 'php': art_php, 'mobile': art_mobile, 'outbound': art_outbound, 'backup': art_backup, 'metrika': art_metrika, 'indexnow': art_indexnow, 'g': art_g}


def _cfg(slug):
    p = os.path.join(DIR, slug + '.json')
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else None


def slug_of(rel):
    if rel.startswith('journal/'):
        return rel[8:].strip('/')
    if rel.startswith('demo/draft-'):
        return re.sub(r'-upd$', '', rel[11:].strip('/'))
    return ''


def has(rel):
    s = slug_of(rel)
    if not s or '/' in s:
        return False
    # 13.12 (Ник): все статьи журнала — в шаблоне; без своего json — обложка справа и «Коротко» плашкой
    return rel.startswith('journal/') or os.path.exists(os.path.join(DIR, s + '.json'))


DEFAULT = {'art': 'cover', 'keep_short': True}


def _timeline(t):
    if t.get('v'):   # вертикальная лента: дата слева, текст справа (для длинных описаний)
        it = ''.join(f'<li><span class="nw-dot"></span><b class="nw-date">{H.escape(d)}</b><p>{H.escape(x)}</p></li>' for d, x in t['items'])
        return f'<div class="nw-tl nw-tlv"><p class="nw-tl-h">{H.escape(t.get("h", "Ключевые даты"))}</p><ol>{it}</ol></div>'
    it = ''.join(f'<li><span class="nw-dot"></span><b class="nw-date">{H.escape(d)}</b><p>{H.escape(x)}</p></li>' for d, x in t['items'])
    return f'<div class="nw-tl"><p class="nw-tl-h">{H.escape(t.get("h", "Ключевые даты"))}</p><ol style="--n:{len(t["items"])}">{it}</ol></div>'


def _pair(cfg):
    note = cfg.get('note') or ''
    ch = cfg.get('check') or {}
    left = f'<div class="nw-note">{IC("info")}<p>{H.escape(note)}</p></div>' if note else ''
    rows = ''.join(f'<li>{IC(k)}<b>{H.escape(t)}</b><span>{H.escape(x)}</span></li>' for k, t, x in ch.get('items', []))
    right = f'<div class="nw-chk"><p class="nw-chk-h">{IC("check")}{H.escape(ch.get("h", ""))}</p><ul>{rows}</ul></div>' if rows else ''
    return f'<div class="nw-pair">{left}{right}</div>'


def _tabs(t):
    """Вкладки с командами: {"items": [{"t": название, "code": [строки], "ok": [пункты, можно <code>]}]}"""
    its = t['items']
    btn = ''.join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-i="{i}">{H.escape(x["t"])}</button>' for i, x in enumerate(its))
    pan = ''
    for i, x in enumerate(its):
        code = ''.join(f'<span>{H.escape(l)}</span>' for l in x.get('code', []))
        ok = ''.join(f'<li>{IC("check")}<span>{o}</span></li>' for o in x.get('ok', []))
        cb = (f'<div class="nw-code"><pre><code>{code}</code></pre><button type="button" class="nw-cp" aria-label="Скопировать команды">{IC("copy")}</button></div>') if code else ''
        pan += (f'<div class="nw-tp" role="tabpanel"{"" if i == 0 else " hidden"}>{cb}' + (f'<ul class="nw-ok">{ok}</ul>' if ok else '') + '</div>')
    return f'<div class="nw-tabs"><div class="nw-tb" role="tablist">{btn}</div>{pan}</div>'


def _stats(t):
    it = ''.join(f'<div><b>{re.sub(r"(?<=\d) (?=\d)", "\u00a0", H.escape(a))}</b><span>{H.escape(b)}</span></div>' for a, b in t['items'])
    note = f'<p class="nw-st-n">{IC("check")}<span>{H.escape(t["note"])}</span></p>' if t.get('note') else ''
    return f'<div class="nw-stats"><div class="nw-st">{it}</div>{note}</div>'


def _side(c):
    if c.get('type') == 'links':
        li = ''.join(f'<li><a href="{H.escape(u)}">{H.escape(t)}<span aria-hidden="true">→</span></a></li>' for t, u in c['items'])
        body = f'<ul class="nw-sc nw-lk">{li}</ul>'
    elif c.get('type') == 'steps':
        li = ''.join(f'<li><span class="nw-sn">{i + 1}</span><span>{H.escape(x)}</span></li>' for i, x in enumerate(c['items']))
        body = f'<ol class="nw-sc nw-sc-n">{li}</ol>'
    else:
        li = ''.join(f'<li>{IC("tick", "nw-ic nw-tk")}<span>{H.escape(x)}</span></li>' for x in c['items'])
        body = f'<ul class="nw-sc">{li}</ul>'
    return f'<div class="nw-short"><p class="nw-side-h">{IC(c.get("ic", "check"))}{H.escape(c["h"])}</p>{body}</div>'


def _versions(v):
    it = ''.join(f'<li class="nv-{H.escape(c)}"><span class="nw-dot"></span><div><b>{H.escape(n)}</b><em>{H.escape(st)}</em><span>{H.escape(d)}</span></div></li>' for n, st, d, c in v['items'])
    return f'<div class="nw-card nw-ver"><p class="nw-card-h">{IC("cal")}{H.escape(v["h"])}</p><ol style="--n:{len(v["items"])}">{it}</ol></div>'


def _donut(d):
    tot = sum(x[1] for x in d['items']); acc = 0; stops = []
    for lbl, n, col in d['items']:
        a = acc / tot * 100; acc += n; b = acc / tot * 100
        stops.append(f'{col} {a:.2f}% {b:.2f}%')
    leg = ''.join(f'<li><i style="background:{c}"></i><span>{H.escape(l)}</span><b>{n}</b><em>{round(n / tot * 100)} %</em></li>' for l, n, c in d['items'])
    return (f'<div class="nw-card nw-don"><p class="nw-card-h">{IC("bars")}{H.escape(d["h"])}</p><div class="nw-don-in">'
            f'<div class="nw-ring" style="background:conic-gradient({", ".join(stops)})"><div><b>{tot}</b><span>{H.escape(d["c"])}</span></div></div>'
            f'<ul>{leg}</ul></div></div>')


def _steps(t):
    it = ''.join(f'<li><span class="nw-sn">{i + 1}</span><p><b>{H.escape(a)}</b><span>{H.escape(b)}</span></p></li>' for i, (a, b) in enumerate(t))
    return f'<ol class="nw-steps">{it}</ol>'


def _myths(t):
    x = IC('x'); ok = IC('check')
    return '<div class="nw-myths">' + ''.join(
        f'<div class="nw-my"><p class="nw-m">{x}<b>Миф:</b> {H.escape(m)}</p><p class="nw-f">{ok}<b>Факт:</b> {H.escape(f)}</p></div>' for m, f in t) + '</div>'


def _checklist(prose, h):
    def rep(m):
        items = re.findall(r'<li>(.*?)</li>', m.group(1), re.S)
        li = ''.join(f'<li><label><input type="checkbox"><span class="nw-box"></span><span>{x}</span></label></li>' for x in items)
        return f'<div class="nw-cl"><p class="nw-cl-h">{IC("check")}{H.escape(h)}</p><ul>{li}</ul></div>'
    return re.sub(r'<div data-nw="checklist"></div>\s*<ol>(.*?)</ol>', rep, prose, count=1, flags=re.S)


def build(html, rel):
    cfg = _cfg(slug_of(rel)) or (dict(DEFAULT) if rel.startswith('journal/') else None)
    if not cfg:
        return html
    a = html.find('<article><div class="wrap page-hd">')
    b = html.find('<div class="wrap"><div class="prose">', a)
    e = html.find('</article>', b)
    if a < 0 or b < 0 or e < 0:
        return html
    hd = html[a + len('<article><div class="wrap page-hd">'):b]
    prose = html[b + len('<div class="wrap"><div class="prose">'):e]
    prose = re.sub(r'</div></div>\s*$', '', prose.rstrip())
    crumb = re.search(r'<nav class="sv-crumb.*?</nav>', hd, re.S)
    kick = re.search(r'<div class="kicker"[^>]*>(.*?)</div>', hd, re.S)
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', hd, re.S)
    author = re.search(r'<p style="margin:12px 0 0;font-size:14px[^"]*">(.*?)</p>', hd, re.S)
    if not (h1 and kick):
        return html
    cat, _, rest = kick.group(1).partition(' · ')
    cat = cfg.get('cat') or cat
    date, _, mins = rest.partition(' · ')
    date = re.sub(r'\s*г\.$', '', date.strip())
    # h1: «Главное. Подзаголовок» → подзаголовок серым внутри h1 (текст h1 для поиска тот же)
    h = h1.group(1)
    k = h.rfind('. ')
    if k > 0 and '<' not in h[k:]:
        h = h[:k] + '<span class="nw-h1s">' + h[k + 2:] + '</span>'
    # вводный абзац — первый абзац текста; «Коротко» из md убираем (оно справа)
    lead = ''
    m = re.match(r'\s*<p>(.*?)</p>\s*', prose, re.S)
    if m:
        lead, prose = m.group(1), prose[m.end():]
    if cfg.get('keep_short'):   # «Коротко» остаётся в тексте зелёной плашкой
        prose = re.sub(r'<blockquote><p><strong>Коротко\.</strong>\s*(.*?)</p></blockquote>', lambda m: f'<div class="nw-kor"><p class="nw-kor-h">{IC("info")}Коротко</p><p>{m.group(1)}</p></div>', prose, count=1, flags=re.S)
    else:
        prose = re.sub(r'<blockquote><p><strong>Коротко\.</strong>.*?</blockquote>\s*', '', prose, count=1, flags=re.S)
    prose = re.sub(r'<div data-nw="hide"></div>\s*<div class="tbl">.*?</table></div>', '', prose, flags=re.S)   # таблица уже показана блоком сверху
    def put(mark, block, drop):   # drop: таблица сразу после блока повторяет его — на странице прячем (в md остаётся для поиска)
        pat = re.escape(f'<div data-nw="{mark}"></div>') + (r'\s*<div class="tbl">.*?</table></div>' if drop else '')
        return re.sub(pat, lambda m: block, prose, count=1, flags=re.S)
    if cfg.get('timeline'):
        prose = put('timeline', _timeline(cfg['timeline']), cfg['timeline'].get('drop_table'))
    prose = prose.replace('<div data-nw="pair"></div>', _pair(cfg))
    if cfg.get('stats'):
        prose = put('stats', _stats(cfg['stats']), cfg['stats'].get('drop_table'))
    if cfg.get('steps'):
        prose = prose.replace('<div data-nw="steps"></div>', _steps(cfg['steps']))
    if cfg.get('myths'):
        prose = prose.replace('<div data-nw="myths"></div>', _myths(cfg['myths']))
    prose = _checklist(prose, cfg.get('checklist_h', 'Чек-лист'))
    if cfg.get('tabs'):
        prose = prose.replace('<div data-nw="tabs"></div>', _tabs(cfg['tabs']))
        # блок кода в тексте, целиком повторённый во вкладках, на странице не показываем (в md остаётся)
        tl = {re.sub(r'\s+', ' ', l).strip() for x in cfg['tabs']['items'] for l in x.get('code', [])}
        def _dup(m):
            body = H.unescape(re.sub(r'<[^>]+>', '', m.group(0)))
            ls = [re.sub(r'\s+', ' ', l).strip() for l in body.split('\n') if l.strip()]
            return '' if ls and all(l in tl for l in ls) else m.group(0)
        prose = re.sub(r'<pre>(?:(?!</pre>).)*</pre>', _dup, prose, flags=re.S)
    prose = re.sub(r'<p>\s*<div data-nw="[^"]*"></div>\s*</p>', '', prose)
    # оглавление по h2
    toc = ''.join(f'<li><a href="#{i}">{re.sub(r"<[^>]+>", "", t)}</a></li>' for i, t in re.findall(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', prose, re.S))
    short = ''.join(f'<div><dt>{H.escape(x)}:</dt><dd>{H.escape(y)}</dd></div>' for x, y in cfg.get('short', []))
    if cfg.get('art') == 'cover':
        og = re.search(r'<meta property="og:image" content="([^"]+)"', html)
        src = re.sub(r'^https?://[^/]+', '', og.group(1)) if og else ''
        art = f'<div class="nxa-cov"><img src="{H.escape(src)}" alt="" width="1200" height="630" fetchpriority="high"></div>' if src else ''
    else:
        art = ART.get(cfg.get('art'), lambda c: '')(cfg)
    nkeys = len(cfg.get('keys', []))
    keys = ''.join(f'<div class="nw-key">{IC(x[0])}<p><b>{H.escape(x[1])}</b>' + (f'<span>{H.escape(x[2])}</span>' if len(x) > 2 else '') + '</p></div>' for x in cfg.get('keys', []))
    meta = (f'<div class="nw-meta"><span class="nw-cat">{cat.strip()}</span><span class="nw-sep">•</span><span>{date}</span>'
            + (f'<span class="nw-min">{IC("clock")}{mins.strip()}</span>' if mins else '') + '</div>')
    hero = (f'<div class="wrap nw-top">{crumb.group(0) if crumb else ""}<div class="nw-hero"><div class="nw-hl">{meta}'
            f'<h1>{h}</h1>' + (f'<p class="nw-lead">{lead}</p>' if lead else '') +
            (f'<p class="nw-by">{author.group(1)}</p>' if author else '') +
            f'</div><div class="nw-art">{art}</div></div>' + (f'<div class="nw-keys" style="--k:{nkeys}">{keys}</div>' if keys else '') + (_quotes(cfg['quotes']) if cfg.get('quotes') else '') + '</div>')
    aside = (f'<aside class="nw-side"><nav class="nw-toc" aria-label="В статье"><p class="nw-side-h">В статье</p><ol>{toc}</ol></nav>'
             + ''.join(_side(c) for c in cfg.get('side', []))
             + (f'<div class="nw-short"><p class="nw-side-h">{IC(cfg.get("short_ic", "folder"))}{H.escape(cfg.get("short_h", "Коротко"))}</p><dl>{short}</dl></div>' if short else '') + '</aside>')
    top = ''
    if cfg.get('banner'):
        b = cfg['banner']
        top += f'<div class="wrap"><div class="nw-ban">{IC("shield")}<p><b>{H.escape(b["t"])}</b></p><span>{H.escape(b["s"])}</span></div></div>'
    row = (_versions(cfg['versions']) if cfg.get('versions') else '') + (_donut(cfg['donut']) if cfg.get('donut') else '')
    if row:
        top += f'<div class="wrap nw-row">{row}</div>'
    body = top + f'<div class="wrap nw-grid">{aside}<div class="prose nw-prose">{prose}</div></div>'
    js = ('<script>(function(){var l=[].slice.call(document.querySelectorAll(".nw-toc a"));if(!l.length||!("IntersectionObserver"in window))return;'
          'var m={};l.forEach(function(a){m[a.getAttribute("href").slice(1)]=a});var io=new IntersectionObserver(function(es){es.forEach(function(e){'
          'if(e.isIntersecting){l.forEach(function(a){a.classList.remove("on")});var a=m[e.target.id];a&&a.classList.add("on")}})},{rootMargin:"-20% 0px -70% 0px"});'
          'Object.keys(m).forEach(function(i){var h=document.getElementById(i);h&&io.observe(h)})})();'
          '[].forEach.call(document.querySelectorAll(".nw-tabs"),function(w){var b=w.querySelectorAll(".nw-tb button"),p=w.querySelectorAll(".nw-tp");'
          '[].forEach.call(b,function(x){x.addEventListener("click",function(){var k=+x.dataset.i;[].forEach.call(b,function(y,j){y.setAttribute("aria-selected",j===k)});'
          '[].forEach.call(p,function(y,j){y.hidden=j!==k})})})});'
          '[].forEach.call(document.querySelectorAll(".nw-cp"),function(c){c.addEventListener("click",function(){var t=[].map.call(c.parentNode.querySelectorAll("code span"),function(s){return s.textContent}).join("\\n");'
          'navigator.clipboard&&navigator.clipboard.writeText(t).then(function(){c.classList.add("ok");setTimeout(function(){c.classList.remove("ok")},1500)})})});</script>')
    out = html[:a] + '<article class="nw">' + hero + body + '</article>' + js + html[e + len('</article>'):]
    return out.replace('<body', '<body data-nw="1"', 1)


CSS = r'''
/* 13.12 шаблон «новость» (news_page.py) */
.nw{--nwg:var(--g,#1f6b2a);--nwg2:var(--g-2,#2f8f3a);--nws:var(--g-soft,#e4efe3)}
.nw-top{padding-top:18px}
.nw-hero{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,.92fr);gap:28px;align-items:center;margin-top:14px}
.nw-meta{display:flex;align-items:center;gap:10px;flex-wrap:wrap;font-size:14.5px;color:var(--ink-2,#3b4146)}
.nw-cat{background:var(--nws);color:var(--nwg);font-weight:700;padding:5px 14px;border-radius:999px;font-size:14px}
.nw-sep{color:var(--nwg2)}
.nw-min{display:inline-flex;align-items:center;gap:6px}.nw-min .nw-ic{width:17px;height:17px}
.nw h1{font-size:clamp(34px,4.4vw,58px);line-height:1.06;letter-spacing:-.025em;margin:18px 0 0;max-width:none}
.nw-h1s{display:block;font-size:clamp(18px,1.7vw,23px);font-weight:500;letter-spacing:0;color:var(--mute,#5d656b);margin-top:14px;line-height:1.3}
.nw-lead{font-size:17.5px;line-height:1.6;color:var(--ink-2,#3b4146);margin:18px 0 0;max-width:60ch}
.nw-by{font-size:13.5px;color:var(--mute,#5d656b);margin:14px 0 0}
.nw-keys{display:grid;grid-template-columns:repeat(var(--k,3),1fr);background:#fff;border:1px solid var(--line,rgba(22,25,27,.1));border-radius:20px;box-shadow:var(--sh);margin:30px 0 8px;padding:6px 0}
.nw-key{display:flex;align-items:center;gap:18px;padding:20px 30px}
.nw-key+.nw-key{border-left:1px solid var(--line,rgba(22,25,27,.1))}
.nw-key .nw-ic{width:44px;height:44px;flex:none;color:var(--nwg2);stroke-width:1.6}
.nw-key p{margin:0}.nw-key b{display:block;font-size:17px;line-height:1.3;font-weight:700;color:var(--ink,#16191b)}
.nw-key span{display:block;font-size:15px;line-height:1.4;color:var(--ink-2,#3b4146);margin-top:3px}
.nw-grid{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:44px;align-items:start;margin-top:36px}
.nw-grid>.nw-prose{grid-column:1;grid-row:1;max-width:760px;margin:0;background:none!important;border:0!important;box-shadow:none!important;padding:0!important}
.nw-grid>.nw-prose>h2:first-child{margin-top:0}
.nw-side{grid-column:2;grid-row:1;position:sticky;top:96px;display:flex;flex-direction:column;gap:18px}
.nw-toc,.nw-short{background:#fff;border:1px solid var(--line,rgba(22,25,27,.1));border-radius:18px;padding:22px 20px;box-shadow:var(--sh)}
.nw-side-h{display:flex;align-items:center;gap:10px;font-size:21px;font-weight:700;margin:0 0 14px;color:var(--ink,#16191b)}
.nw-toc .nw-side-h{border-left:4px solid var(--nwg2);padding-left:14px}
.nw-side-h .nw-ic{width:28px;height:28px;color:var(--nwg2)}
.nw-toc ol{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:2px}
.nw .nw-toc a{display:block;padding:9px 12px 9px 30px;border-radius:10px;color:var(--ink-2,#3b4146);text-decoration:none;font-size:15px;line-height:1.35;position:relative}
.nw .nw-toc a:hover{background:var(--card-2,#eef1ef)}
.nw .nw-toc a.on{background:var(--nws);color:var(--ink,#16191b);font-weight:600}
.nw-toc a.on::before{content:"";position:absolute;left:12px;top:50%;width:8px;height:8px;margin-top:-4px;border-radius:50%;background:var(--nwg2)}
.nw-short dl{margin:0}
.nw-short dl>div{display:grid;grid-template-columns:86px 1fr;gap:10px;padding:10px 0;border-top:1px solid var(--line,rgba(22,25,27,.1))}
.nw-short dl>div:first-child{border-top:0;padding-top:0}
.nw-short dt{font-size:13px;color:var(--mute,#5d656b)}.nw-short dd{margin:0;font-size:14.5px;line-height:1.4;color:var(--ink,#16191b)}
.nw-prose h2{scroll-margin-top:90px}
.nw-prose p strong,.nw-prose li strong{font-weight:650;color:var(--ink,#16191b);background:linear-gradient(180deg,transparent 58%,#dcecd5 58%,#dcecd5 92%,transparent 92%);padding:0 .12em;-webkit-box-decoration-break:clone;box-decoration-break:clone}   /* 14.12 Ник: важное в тексте — жирным с мягким маркером */
.nw-tl{background:linear-gradient(180deg,#eef6ec,#f6faf5);border:1px solid #dcebd8;border-radius:20px;padding:22px 22px 24px;margin:22px 0 26px}
.nw .nw-tl-h{font-size:24px;font-weight:700;margin:0 0 20px;color:var(--ink,#16191b);line-height:1.2}
.nw-tl ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:18px;position:relative}
.nw-tl ol::before{content:"";position:absolute;left:calc(100%/var(--n)/2);right:calc(100%/var(--n)/2);top:9px;height:2px;background:var(--nwg2)}
.nw-tl li{position:relative;text-align:center;padding:0;margin:0}
.nw-dot{display:block;width:20px;height:20px;margin:0 auto 14px;border-radius:50%;background:#fff;border:3px solid var(--nwg2);position:relative;z-index:1;box-shadow:0 0 0 4px #eef6ec}
.nw-tl li:nth-child(odd) .nw-dot{background:radial-gradient(circle,var(--nwg2) 0 4px,#fff 5px)}
.nw-date{display:inline-block;background:#d8ebd3;color:var(--ink,#16191b);font-size:15px;font-weight:700;padding:5px 14px;border-radius:9px}
.nw .nw-tl li p{font-size:14.5px;line-height:1.45;margin:10px 0 0;color:var(--ink-2,#3b4146);text-align:left}
.nw-pair{display:grid;grid-template-columns:1fr 1.15fr;gap:20px;align-items:start;margin:20px 0 26px}
.nw-note{display:flex;gap:14px;background:#eef6ec;border:1px solid #dcebd8;border-radius:16px;padding:18px 18px}
.nw-note .nw-ic{width:26px;height:26px;flex:none;color:var(--nwg2);margin-top:1px}
.nw-note p{margin:0!important;font-size:15px;line-height:1.5}
.nw-chk{background:#fff;border:1px solid var(--line,rgba(22,25,27,.1));border-radius:18px;padding:18px 20px;box-shadow:var(--sh)}
.nw-chk-h{display:flex;align-items:center;gap:10px;font-weight:700;font-size:18px;margin:0 0 6px!important;color:var(--ink,#16191b)}
.nw-chk-h .nw-ic{width:26px;height:26px;color:var(--nwg2)}
.nw-chk ul{list-style:none;margin:0!important;padding:0!important}
.nw-chk li{display:grid;grid-template-columns:30px 96px 1fr;gap:10px;align-items:start;padding:13px 0;border-top:1px solid var(--line,rgba(22,25,27,.1));margin:0!important}
.nw-chk li::before{display:none!important}
.nw-chk li .nw-ic{width:24px;height:24px;color:var(--nwg2)}
.nw-chk li b{font-size:15px}.nw-chk li span{font-size:14px;line-height:1.45;color:var(--ink-2,#3b4146)}
/* иллюстрация: окно админки WordPress с лупой */
.nw-art{position:relative;min-height:330px}
.wa{position:relative;width:100%;max-width:560px;margin-left:auto;aspect-ratio:560/400}
.wa-leaf{position:absolute;right:-6px;top:4%;width:20%;opacity:.9}
.wa-win{position:absolute;left:4%;top:3%;width:86%;background:#fbfcfb;border-radius:18px;border:1px solid #e3e7e4;box-shadow:0 30px 60px -28px rgba(20,40,30,.45),0 2px 6px rgba(20,30,25,.06);overflow:hidden;transform:perspective(1400px) rotateY(-9deg) rotateX(2deg);transform-origin:left center}
.wa-bar{display:flex;gap:7px;padding:12px 16px;border-bottom:1px solid #eceeed}.wa-bar i{width:11px;height:11px;border-radius:50%;background:#ff5f57}.wa-bar i:nth-child(2){background:#febc2e}.wa-bar i:nth-child(3){background:#28c840}
.wa-body{display:grid;grid-template-columns:34% 1fr}
.wa-menu{list-style:none;margin:0;padding:12px 8px;background:#2f3437;color:#dfe3e1}
.wa-menu li{display:flex;align-items:center;gap:8px;padding:8px 9px;border-radius:8px;font-size:clamp(9px,1vw,13px);margin:0}
.wa-menu li::before{display:none}
.wa-menu svg{width:15px;height:15px;flex:none;opacity:.85}
.wa-menu li.on{background:#2f8f3a;color:#fff}
.wa-main{padding:14px 14px 18px}
.wa-h{font-size:clamp(13px,1.5vw,19px);font-weight:600;margin:0 0 10px;color:#16191b}
.wa-t{border:1px solid #e6e9e7;border-radius:10px;overflow:hidden;background:#fff}
.wa-r{display:grid;grid-template-columns:26px 1fr 1fr;gap:8px;align-items:center;padding:8px 10px;border-top:1px solid #eef0ef;font-size:clamp(9px,.95vw,12.5px);color:#3b4146}
.wa-r b{font-weight:600;color:#16191b}
.wa-hd{border-top:0;color:#8a9196;font-size:clamp(8px,.85vw,11px)}.wa-hd b{font-weight:500;color:#8a9196}
.wa-av{width:22px;height:22px;border-radius:50%;background:#eceeed;color:#6c7479;display:grid;place-items:center}.wa-av svg{width:16px;height:16px}
.wa-r.hid{background:linear-gradient(90deg,rgba(76,194,79,.14),rgba(76,194,79,.3));box-shadow:inset 0 0 0 1px rgba(47,143,58,.35)}
.wa-r.hid .wa-av{background:#fff;color:#2f8f3a}
.wa-stand{position:absolute;left:22%;right:8%;bottom:0;height:10%;background:linear-gradient(180deg,#e9ebe8,#d9dcd8);border-radius:8px;box-shadow:0 18px 30px -18px rgba(0,0,0,.35)}
.wa-lens{position:absolute;width:30%;left:60%;top:42%;filter:drop-shadow(0 14px 18px rgba(20,40,30,.25))}
@media (max-width:1100px){.nw-grid{grid-template-columns:minmax(0,1fr) 280px;gap:30px}.nw-key{padding:18px 20px}}
@media (max-width:900px){
.nw-hero{grid-template-columns:1fr}.nw-art{min-height:0;max-width:520px}
.nw-keys{grid-template-columns:1fr;padding:0 18px}.nw-key{padding:16px 0}.nw-key+.nw-key{border-left:0;border-top:1px solid var(--line,rgba(22,25,27,.1))}
.nw-key .nw-ic{width:36px;height:36px}.nw-key b{font-size:16px}
.nw-grid{display:grid;grid-template-columns:minmax(0,1fr);margin-top:24px}.nw-grid>*{grid-column:1;grid-row:1;min-width:0}.nw-grid>.nw-side{grid-row:2;position:static;margin:34px 0 0}.nw-toc{display:none}
.nw-tl ol{grid-template-columns:1fr;gap:16px;padding-left:32px}
.nw-tl ol::before{left:9px;right:auto;top:6px;bottom:6px;width:2px;height:auto}
.nw-tl li{text-align:left}.nw-dot{position:absolute;left:-32px;top:2px;margin:0}
.nw-pair{grid-template-columns:1fr}
.wa{aspect-ratio:auto;max-width:440px;margin:0 auto;padding-bottom:6px}.wa-win{position:relative;left:0;top:0;width:100%;transform:none}.wa-stand,.wa-leaf{display:none}.wa-lens{width:28%;left:62%;top:46%}
.nsv{max-width:440px;margin:0 auto}
}
@media (max-width:640px){.nw h1{font-size:clamp(30px,8.6vw,40px)}.nw-lead{font-size:16.5px}.nw-chk li{grid-template-columns:26px 1fr}.nw-chk li span{grid-column:2}.nw-short dl>div{grid-template-columns:80px 1fr}}
/* вкладки с командами */
.nw-tabs{margin:20px 0 28px}
.nw-tb{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:14px}
.nw .nw-tb button{font:inherit;font-size:15.5px;font-weight:600;padding:11px 22px;border-radius:12px;border:1px solid var(--line,rgba(22,25,27,.1));background:#f1f3f1;color:var(--ink,#16191b);cursor:pointer}
.nw .nw-tb button[aria-selected="true"]{background:var(--nwg);border-color:var(--nwg);color:#fff}
.nw-code{position:relative}
.nw .nw-code pre{margin:0!important;background:#fff!important;border:1px solid var(--line,rgba(22,25,27,.1));border-radius:14px;padding:16px 56px 16px 16px!important;box-shadow:var(--sh)}
.nw-code code{counter-reset:ln;display:block;font-size:14px;line-height:1.75;background:none!important;padding:0!important;white-space:pre}
.nw-code code span{display:block}.nw-code code span::before{counter-increment:ln;content:counter(ln);display:inline-block;width:2.2em;color:#9aa1a6;user-select:none}
.nw-cp{position:absolute;right:12px;top:12px;width:36px;height:36px;border-radius:10px;border:1px solid var(--line,rgba(22,25,27,.1));background:#fff;color:#6c7479;cursor:pointer;display:grid;place-items:center}
.nw-cp .nw-ic{width:20px;height:20px}.nw-cp.ok{color:var(--nwg2);border-color:var(--nwg2)}
.nw .nw-ok{list-style:none;margin:16px 0 0!important;padding:0!important;display:flex;flex-direction:column;gap:10px}
.nw .nw-ok li{display:flex;gap:10px;align-items:flex-start;margin:0!important;padding:0!important;font-size:15.5px;line-height:1.45}
.nw .nw-ok li::before{display:none!important}.nw-ok .nw-ic{width:24px;height:24px;flex:none;color:var(--nwg2)}
/* иллюстрация «сервер» */
.nsv{position:relative;width:100%;max-width:560px;margin-left:auto;aspect-ratio:560/430}
.nsv-rack{position:absolute;inset:0 0 18% 30%;border-radius:18px;background:linear-gradient(90deg,#e9ecea,#f7f8f7);overflow:hidden;opacity:.85}
.nsv-rk{position:absolute;left:8%;right:8%;height:18%;border-radius:6px;background:linear-gradient(180deg,#dfe3e0,#cfd4d1);display:flex;justify-content:flex-end;align-items:center;gap:6%;padding-right:8%}
.nsv-rk b{width:7px;height:7px;border-radius:50%;background:#5fe26f;box-shadow:0 0 8px #5fe26f}
.nsv-term{position:absolute;left:12%;top:12%;width:68%;background:#25292b;border-radius:14px;box-shadow:0 26px 50px -24px rgba(0,0,0,.6);border:1px solid #3a3f42;z-index:2}
.nsv-tbar{display:flex;gap:7px;padding:11px 14px}.nsv-tbar i{width:11px;height:11px;border-radius:50%;background:#ff5f57}.nsv-tbar i:nth-child(2){background:#febc2e}.nsv-tbar i:nth-child(3){background:#28c840}
.nw .nsv-term pre{margin:0!important;padding:4px 18px 18px!important;background:none!important;border:0!important;color:#e9ecea;font-size:clamp(10px,1.25vw,16px);line-height:1.5;white-space:pre;overflow:hidden}
.nsv-term .c{color:#fff}.nsv-term b{color:#7af08f;font-weight:600}
.nsv-badge{position:absolute;right:0;top:4%;z-index:3;display:flex;align-items:center;gap:10px;background:linear-gradient(180deg,#2f9a3c,#1f7a2c);color:#fff;font-weight:700;font-size:clamp(12px,1.3vw,17px);line-height:1.2;padding:12px 18px;border-radius:14px;box-shadow:0 14px 30px -12px rgba(31,107,42,.7);border:2px solid #b9f0b4}
.nsv-badge .nw-ic{width:34px;height:34px;stroke-width:1.8}
.nsv-badge::after{content:"";position:absolute;left:30px;bottom:-10px;width:18px;height:18px;background:#1f7a2c;transform:rotate(45deg);border-right:2px solid #b9f0b4;border-bottom:2px solid #b9f0b4}
.nsv-box{position:absolute;left:2%;right:2%;top:54%;height:34%;border-radius:12px;background:linear-gradient(180deg,#5b6064,#2c3033 30%,#1d2023);box-shadow:0 30px 50px -26px rgba(0,0,0,.6);display:flex;align-items:center;gap:6%;padding:0 6%;z-index:1}
.nsv-grill{width:26%;height:62%;border-radius:6px;background-color:#15181a;background-image:radial-gradient(#3b4044 1.6px,transparent 1.8px);background-size:7px 7px}
.nsv-n{width:13%;filter:drop-shadow(0 0 14px rgba(76,194,79,.8))}
.nsv-php{width:22%}
.nsv-leds{position:relative;margin-left:auto;width:12px;height:70%}.nsv-leds i{position:absolute;left:0;width:10px;height:10px;border-radius:50%;background:#5fe26f;box-shadow:0 0 10px #5fe26f}
@media (max-width:900px){.nsv{max-width:460px;margin:0 auto}}
.nw .nw-toc a,.nw .nw-toc a:visited{color:var(--ink-2,#3b4146)!important;text-decoration:none!important}
.nw .nw-toc a.on{color:var(--ink,#16191b)!important}
.nw-side-h{font-size:20px!important}
/* шаги */
.nw .nw-steps{list-style:none;margin:18px 0 26px!important;padding:0!important;display:grid;gap:14px}
.nw .nw-steps li{display:flex;gap:16px;align-items:flex-start;margin:0!important;padding:0!important}
.nw .nw-steps li::before{display:none!important}
.nw-sn{flex:none;width:40px;height:40px;border-radius:50%;background:var(--nws);color:var(--nwg);font-weight:800;font-size:17px;display:grid;place-items:center}
.nw .nw-steps p{margin:0!important}.nw-steps b{display:block;font-size:17px}.nw-steps p>span{display:block;font-size:15px;line-height:1.45;color:var(--ink-2,#3b4146)}
/* мифы */
.nw-myths{display:grid;gap:12px;margin:18px 0 24px}
.nw-my{display:grid;grid-template-columns:.85fr 1.15fr;gap:12px}
.nw .nw-my p{margin:0!important;display:flex;gap:10px;align-items:flex-start;padding:14px 16px;border-radius:14px;font-size:15px;line-height:1.45}
.nw-my .nw-ic{width:22px;height:22px;flex:none;margin-top:1px;stroke-width:2.2}
.nw-m{background:#fbeeee;border:1px solid #f3d6d6}.nw-m .nw-ic{color:#c43c3c}.nw-m b{color:#b23434}
.nw-f{background:#fff;border:1px solid var(--line,rgba(22,25,27,.1));box-shadow:var(--sh)}.nw-f .nw-ic{color:var(--nwg2)}
.nw-my b{margin-right:4px}
/* чек-лист */
.nw-cl{background:linear-gradient(180deg,#eef6ec,#f6faf5);border:1px solid #dcebd8;border-radius:20px;padding:20px 22px;margin:18px 0 24px}
.nw .nw-cl-h{display:flex;align-items:center;gap:10px;font-size:21px;font-weight:700;margin:0 0 10px!important}
.nw-cl-h .nw-ic{width:28px;height:28px;color:var(--nwg2)}
.nw .nw-cl ul{list-style:none;margin:0!important;padding:0!important}
.nw .nw-cl li{margin:0!important;padding:0!important;border-top:1px solid #dcebd8}.nw .nw-cl li:first-child{border-top:0}
.nw .nw-cl li::before{display:none!important}
.nw-cl label{display:flex;gap:14px;align-items:flex-start;padding:12px 0;cursor:pointer;font-size:15.5px;line-height:1.5}
.nw-cl input{position:absolute;opacity:0;pointer-events:none}
.nw-box{flex:none;width:22px;height:22px;border-radius:6px;border:2px solid #8fb489;background:#fff;margin-top:1px;display:grid;place-items:center}
.nw-cl input:checked+.nw-box{background:var(--nwg2);border-color:var(--nwg2)}
.nw-cl input:checked+.nw-box::after{content:"";width:6px;height:11px;border:solid #fff;border-width:0 2.5px 2.5px 0;transform:rotate(45deg) translate(-1px,-1px)}
.nw-cl input:focus-visible+.nw-box{outline:2px solid var(--nwg2);outline-offset:2px}
/* иллюстрация «форма» */
.fa{position:relative;width:100%;max-width:600px;margin-left:auto;aspect-ratio:600/420}
.fa-leaf{position:absolute;left:0;top:6%;width:20%;opacity:.85}
.fa-win{position:absolute;left:8%;top:4%;width:58%;background:#fbfcfb;border:1px solid #e3e7e4;border-radius:18px;box-shadow:0 30px 60px -28px rgba(20,40,30,.45);transform:perspective(1400px) rotateY(-10deg) rotateX(3deg);transform-origin:left center;overflow:hidden;z-index:2}
.fa-bar{display:flex;gap:7px;align-items:center;padding:11px 14px;border-bottom:1px solid #eceeed}.fa-bar i{width:10px;height:10px;border-radius:50%;background:#ff5f57}.fa-bar i:nth-child(2){background:#febc2e}.fa-bar i:nth-child(3){background:#28c840}
.fa-bar span{margin-left:10px;flex:1;background:#eef0ef;border-radius:8px;padding:3px 10px;font-size:clamp(8px,.9vw,12px);color:#3b4146}
.fa-body{padding:14px 18px 18px}
.fa-h{font-size:clamp(13px,1.5vw,19px);font-weight:600;margin:0 0 10px!important;color:#16191b}
.fa-in{display:flex;align-items:center;gap:8px;border:1px solid #dfe3e0;background:#f4f6f5;border-radius:8px;padding:7px 10px;margin-bottom:8px;font-size:clamp(8px,.9vw,12px);color:#7b8287}
.fa-in svg{width:13px;height:13px;color:#8a9196}
.fa-btn{background:linear-gradient(180deg,#2f9a3c,#1f7a2c);color:#fff;text-align:center;font-weight:600;border-radius:9px;padding:8px;font-size:clamp(9px,1vw,13px);margin:4px 0 10px}
.fa-agr{display:flex;gap:7px;align-items:flex-start;font-size:clamp(7px,.75vw,10.5px);line-height:1.3;color:#3b4146}
.fa-chk{flex:none;width:14px;height:14px;border-radius:3px;background:#2f8f3a;color:#fff;font-size:10px;display:grid;place-items:center}
.fa-doc{display:flex;gap:4px;align-items:flex-start;margin-left:auto;color:#2f8f3a}.fa-doc .nw-ic{width:16px;height:16px}.fa-doc small{color:#7b8287}
.fa-stand{position:absolute;left:2%;width:66%;bottom:6%;height:12%;border-radius:50%;background:radial-gradient(ellipse at center,#e3e0d9,#d2cdc3 60%,transparent 72%);opacity:.9}
.fa-cards{position:absolute;right:0;top:0;width:36%;display:flex;flex-direction:column;gap:10px;z-index:3}
.fa-c{background:#fff;border:1px solid #e6e9e7;border-radius:14px;padding:12px 14px;box-shadow:0 14px 30px -18px rgba(20,40,30,.45)}
.fa-c b{display:block;color:var(--nwg2);font-size:clamp(15px,1.9vw,25px);font-weight:800;letter-spacing:-.01em;line-height:1.15}
.fa-c span{display:block;font-size:clamp(9px,.95vw,13px);line-height:1.3;color:#3b4146;margin-top:3px}
@media (max-width:900px){.fa{max-width:520px;margin:0 auto}.nw-keys{grid-template-columns:1fr}.nw-my{grid-template-columns:1fr}}
@media (max-width:640px){.fa{aspect-ratio:auto;display:flex;flex-direction:column;gap:12px}.fa-win{position:relative;left:0;top:0;width:100%;transform:none}.fa-leaf,.fa-stand{display:none}
.fa-cards{position:static;width:100%;flex-direction:row}.fa-c{flex:1;padding:10px}.fa-c b{font-size:15px}.fa-c span{font-size:11px}
.fa-in,.fa-bar span{font-size:12px}.fa-h{font-size:17px}.fa-btn{font-size:13px}.fa-agr{font-size:11px}}
.fa-c b{white-space:nowrap;font-size:clamp(14px,1.6vw,22px)!important}
/* вертикальная лента */
.nw .nw-tlv ol{display:block;padding-left:0;--n:1}
.nw .nw-tlv ol::before{left:9px;right:auto;top:14px;bottom:14px;width:2px;height:auto}
.nw .nw-tlv li{display:grid;grid-template-columns:20px 130px 1fr;gap:14px;align-items:start;text-align:left;padding:12px 0;border-top:1px solid #dcebd8}
.nw .nw-tlv li:first-child{border-top:0}
.nw .nw-tlv .nw-dot{margin:2px 0 0}
.nw .nw-tlv .nw-date{justify-self:start}
.nw .nw-tlv li p{margin:2px 0 0!important}
/* цифры */
.nw-stats{margin:18px 0 24px}
.nw-st{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));background:#fff;border:1px solid var(--line,rgba(22,25,27,.1));border-radius:18px;box-shadow:var(--sh)}
.nw-st>div{padding:18px 22px}.nw-st>div+div{border-left:1px solid var(--line,rgba(22,25,27,.1))}
.nw-st b{display:block;font-size:clamp(34px,4vw,46px);font-weight:800;color:var(--nwg2);line-height:1;letter-spacing:-.02em}
.nw-st span{display:block;font-size:14.5px;color:var(--ink-2,#3b4146);margin-top:8px;line-height:1.35}
.nw .nw-st-n{display:flex;gap:12px;align-items:flex-start;background:#eef6ec;border:1px solid #dcebd8;border-radius:14px;padding:14px 16px;margin:12px 0 0!important;font-size:15px;line-height:1.45}
.nw-st-n .nw-ic{width:24px;height:24px;flex:none;color:var(--nwg2)}
/* карточки справа */
.nw .nw-sc{list-style:none;margin:0!important;padding:0!important;display:flex;flex-direction:column;gap:12px}
.nw .nw-sc li{display:flex;gap:12px;align-items:flex-start;margin:0!important;padding:0!important;font-size:15px;line-height:1.4;color:var(--ink,#16191b)}
.nw .nw-sc li::before{display:none!important}
.nw-tk{width:22px!important;height:22px!important;flex:none;color:var(--nwg2);stroke-width:2.4!important}
.nw-sc-n .nw-sn{width:30px;height:30px;font-size:14px;background:var(--nwg2);color:#fff}
/* иллюстрация «Вебмастер» */
.wm{position:relative;width:100%;max-width:580px;margin-left:auto;aspect-ratio:580/390}
.wm-scr{position:absolute;left:6%;top:0;width:88%;height:84%;background:#1d2124;border:10px solid #2b2f32;border-radius:18px 18px 8px 8px;box-shadow:0 30px 60px -26px rgba(0,0,0,.55);overflow:hidden;transform:perspective(1400px) rotateY(-8deg);transform-origin:left center}
.wm-top{display:flex;align-items:center;gap:10px;padding:12px 16px;color:#fff;font-size:clamp(12px,1.5vw,19px)}
.wm-ya{width:clamp(20px,2.4vw,30px);height:clamp(20px,2.4vw,30px);border-radius:50%;background:#fc3f1d;color:#fff;font-weight:800;display:grid;place-items:center}
.wm-body{display:grid;grid-template-columns:36% 1fr;gap:10px;padding:0 12px 12px}
.wm-menu{list-style:none;margin:0;padding:0}
.wm-menu li{display:flex;align-items:center;gap:8px;padding:8px 10px;border-radius:8px;color:#dfe3e1;font-size:clamp(9px,1.05vw,13.5px);margin:0}
.wm-menu li::before{display:none}.wm-menu svg{width:15px;height:15px;flex:none}
.wm-menu li.on{background:#2f8f3a;color:#fff}
.wm-card{background:#fbfcfb;border-radius:10px;padding:10px 12px}
.nw .wm-card p{margin:0 0 6px!important;font-size:clamp(11px,1.25vw,16px);font-weight:600;color:#16191b}
.wm-r{display:grid;grid-template-columns:20px 1fr auto;gap:8px;align-items:center;padding:7px 0;border-top:1px solid #eceeed;font-size:clamp(8px,.9vw,12px)}
.wm-r b{font-weight:500;color:#16191b}
.wm-s{width:18px;height:18px;border-radius:50%;display:grid;place-items:center;font-size:11px;font-weight:700;color:#fff}
.wm-s.ok{background:#2f8f3a}.wm-s.i{background:#3d6fd1}.wm-s.w{background:none;color:#6c7479}.wm-s.w .nw-ic{width:18px;height:18px}
.wm-v{font-size:clamp(7px,.8vw,11px);color:#6c7479}.wm-v.ok{color:#2f8f3a;font-weight:600}
.wm-base{position:absolute;left:0;right:0;bottom:4%;height:9%;background:linear-gradient(180deg,#d9dcda,#b9bdbb);border-radius:4px 4px 22px 22px;box-shadow:0 18px 30px -16px rgba(0,0,0,.4)}
@media (max-width:900px){.wm{max-width:480px;margin:0 auto}}
@media (max-width:640px){.nw .nw-tlv li{grid-template-columns:20px 1fr;gap:6px 12px}.nw .nw-tlv li p{grid-column:2}.nw .nw-tlv .nw-dot{position:static;grid-row:1}.nw .nw-tlv .nw-date{grid-column:2;grid-row:1}.nw .nw-tlv li p{grid-row:2}
.nw-st{grid-template-columns:1fr 1fr}.nw-st b{font-size:30px!important}.nw-st>div{padding:14px 12px}.nw-st span{font-size:12.5px}
.wm{aspect-ratio:auto}.wm-scr{position:relative;left:0;width:100%;height:auto;transform:none;border-width:7px}.wm-base{display:none}
.wm-menu li,.wm-r{font-size:11px}.wm-v{font-size:10px}.wm-body{grid-template-columns:1fr}.wm-menu{display:none}}
.nw-pair>:only-child{grid-column:1/-1}
/* полоса-вывод */
.nw-ban{display:grid;grid-template-columns:auto auto 1fr;align-items:center;gap:22px;background:linear-gradient(90deg,#1f6b2a,#2a8a37);color:#fff;border-radius:16px;padding:16px 28px;margin:26px 0 0;box-shadow:0 18px 36px -22px rgba(31,107,42,.8)}
.nw-ban .nw-ic{width:44px;height:44px;stroke-width:1.6}
.nw .nw-ban p{margin:0!important;font-size:clamp(18px,1.9vw,25px);line-height:1.2;padding-right:22px;border-right:1px solid rgba(255,255,255,.35)}
.nw-ban span{font-size:15px;line-height:1.4;opacity:.95}
/* верхний ряд: сроки + диаграмма */
.nw-row{display:grid;grid-template-columns:1.6fr 1fr;gap:18px;margin-top:18px}
.nw-card{background:#fff;border:1px solid var(--line,rgba(22,25,27,.1));border-radius:18px;padding:18px 20px;box-shadow:var(--sh)}
.nw .nw-card-h{display:flex;align-items:center;gap:10px;font-size:19px;font-weight:700;margin:0 0 14px!important;color:var(--ink,#16191b)}
.nw-card-h .nw-ic{width:26px;height:26px;color:var(--nwg2)}
.nw .nw-ver ol{list-style:none;margin:0!important;padding:0!important;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:10px;position:relative}
.nw .nw-ver ol::before{content:"";position:absolute;left:10%;right:10%;top:9px;height:2px;background:linear-gradient(90deg,#d65c5c,#e3b23c 25%,var(--nwg2) 45%)}
.nw .nw-ver li{margin:0!important;padding:0!important;text-align:center;position:relative}.nw .nw-ver li::before{display:none!important}
.nw-ver .nw-dot{margin:0 auto 10px}
.nw-ver li>div{border-radius:12px;padding:12px 6px;background:#f4f8f3;height:calc(100% - 30px)}
.nw-ver b{display:block;font-size:17px}
.nw .nw-ver em{display:inline-block;font-style:normal;font-family:inherit;font-size:12px;font-weight:700;padding:3px 8px;border-radius:7px;margin:6px 0;background:#dcebd8;color:var(--nwg)}
.nw-ver li>div>span{display:block;font-size:13px;line-height:1.35;color:var(--ink-2,#3b4146)}
.nv-end li>div,.nw-ver .nv-end>div{background:#fdf1f0}.nw-ver .nv-end em{background:#f6d5d2;color:#b23434}.nw-ver .nv-end .nw-dot{border-color:#d65c5c;background:#fbe3e1}
.nw-ver .nv-last>div{background:#fdf7ea}.nw-ver .nv-last em{background:#f5e6c4;color:#8a6412}.nw-ver .nv-last .nw-dot{border-color:#e3b23c;background:#fff}
.nw-ver .nv-best>div{background:#e7f3e4;box-shadow:inset 0 0 0 2px #9fd39b}.nw-ver .nv-best em{background:var(--nwg2);color:#fff}
.nw-don-in{display:grid;grid-template-columns:150px 1fr;gap:18px;align-items:center}
.nw-ring{width:150px;height:150px;border-radius:50%;display:grid;place-items:center}
.nw-ring>div{width:104px;height:104px;border-radius:50%;background:#fff;display:grid;place-content:center;text-align:center}
.nw-ring b{font-size:30px;font-weight:800;line-height:1}.nw-ring span{font-size:11px;color:var(--ink-2,#3b4146);line-height:1.25;margin-top:4px;padding:0 8px}
.nw .nw-don ul{list-style:none;margin:0!important;padding:0!important;display:flex;flex-direction:column;gap:9px}
.nw .nw-don li{display:grid;grid-template-columns:12px 1fr auto 44px;gap:8px;align-items:center;margin:0!important;padding:0!important;font-size:14px}
.nw .nw-don li::before{display:none!important}
.nw-don li i{width:12px;height:12px;border-radius:50%}.nw .nw-don li em{font-style:normal;font-family:inherit;color:var(--ink-2,#3b4146);text-align:right;font-weight:500}
/* «Коротко» в тексте */
.nw-kor{display:grid;grid-template-columns:auto 1fr;gap:20px;align-items:center;background:#eef6ec;border:1px solid #dcebd8;border-radius:16px;padding:18px 22px;margin:4px 0 26px}
.nw .nw-kor-h{display:flex;align-items:center;gap:10px;margin:0!important;font-weight:700;font-size:19px;padding-right:20px;border-right:1px solid #cfe3ca}
.nw-kor-h .nw-ic{width:26px;height:26px;color:var(--nwg2)}
.nw .nw-kor>p:last-child{margin:0!important;font-size:15px;line-height:1.5}
/* ссылки справа */
.nw .nw-lk a{display:flex;justify-content:space-between;gap:12px;align-items:center;color:var(--ink,#16191b)!important;text-decoration:none!important;font-size:15px;line-height:1.4}
.nw .nw-lk a span{color:var(--nwg2);font-size:20px}.nw .nw-lk a:hover{color:var(--nwg)!important}
/* иллюстрация «PHP» */
.npx{position:relative;width:100%;max-width:560px;margin-left:auto;aspect-ratio:560/360}
.npx-win{position:absolute;left:2%;top:4%;width:70%;background:#25292b;border:1px solid #3a3f42;border-radius:16px;box-shadow:0 30px 60px -26px rgba(0,0,0,.6);transform:perspective(1400px) rotateY(-10deg) rotateX(4deg);transform-origin:left center;overflow:hidden;z-index:2}
.npx-win .fa-bar{border-bottom:0}
.nw .npx-win pre{margin:0!important;padding:10px 26px 30px!important;background:none!important;border:0!important;color:#eef0ef;font-size:clamp(12px,1.3vw,17px);line-height:1.7;font-style:italic;white-space:pre;overflow:hidden}
.npx-c{color:#7af08f}
.npx-tile{position:absolute;right:0;top:12%;width:30%;aspect-ratio:1;background:linear-gradient(160deg,#fff,#eef0ef);border-radius:22%;box-shadow:0 24px 40px -18px rgba(0,0,0,.35);display:grid;place-content:center;justify-items:center;z-index:3;transform:rotate(4deg)}
.npx-tile b{font-size:clamp(28px,3.6vw,48px);font-weight:900;font-style:italic;letter-spacing:-.02em;color:#16191b;line-height:1}
.npx-tile i{display:block;width:70%;height:6px;border-radius:6px;background:var(--nwg2);margin-top:6px;transform:rotate(-4deg)}
.npx-stand{position:absolute;left:10%;right:10%;bottom:6%;height:16%;border-radius:50%;background:radial-gradient(ellipse at center,#e3e0d9,#d2cdc3 60%,transparent 72%)}
@media (max-width:1100px){.nw-row{grid-template-columns:1fr}}
@media (max-width:900px){.npx{max-width:460px;margin:0 auto}.nw-ban{grid-template-columns:auto 1fr;gap:14px}.nw .nw-ban p{border:0;padding:0}.nw-ban span{grid-column:1/-1}}
@media (max-width:640px){.nw .nw-ver ol{grid-template-columns:1fr 1fr;gap:10px}.nw .nw-ver ol::before{display:none}.nw-ver .nw-dot{display:none}.nw-ver li>div{height:auto}
.nw-don-in{grid-template-columns:1fr;justify-items:center}.nw .nw-don ul{width:100%}
.nw-kor{grid-template-columns:1fr;gap:8px}.nw .nw-kor-h{border:0;padding:0}
.npx{aspect-ratio:auto;display:flex;flex-direction:column;align-items:center}.npx-win{position:relative;left:0;top:0;width:100%;transform:none}.npx-tile{display:none}.npx-stand{display:none}}
/* цитаты на первом экране */
.nwq{display:grid;grid-template-columns:repeat(var(--n),1fr);gap:14px;margin-top:22px}
.nwq-c{margin:0;background:#fff;border:1px solid var(--line,rgba(22,25,27,.1));border-left:4px solid var(--nwg2);border-radius:14px;padding:16px 18px;box-shadow:var(--sh)}
.nw .nwq-c blockquote{margin:0!important;padding:0!important;border:0!important;background:none!important;font-size:15.5px;line-height:1.45;color:var(--ink,#16191b);font-style:normal}
.nwq-c figcaption{margin-top:10px;font-size:12.5px;color:var(--ink-2,#5b6267)}
/* иллюстрации новостей nxa-* (светлые, чёткие) */
.nxa{position:relative;width:100%;max-width:580px;margin-left:auto;aspect-ratio:580/400;font-family:inherit}
.nxa-scr{position:absolute;background:#fff;border:1px solid #dfe3e1;border-radius:16px;box-shadow:0 28px 50px -26px rgba(20,40,30,.45);overflow:hidden}
.nxa-bar{display:flex;align-items:center;gap:6px;padding:10px 14px;background:#f3f5f4;border-bottom:1px solid #e6e9e7}
.nxa .nxa-bar i,.nxa-bar i{width:10px;height:10px;flex:none;border-radius:50%;background:#e66b5b;margin:0;padding:0}.nxa-bar i:nth-child(2){background:#e8b847}.nxa-bar i:nth-child(3){background:#58b85f}
.nxa-bar span{margin-left:10px;font-size:13px;color:#5b6267;background:#fff;border-radius:7px;padding:3px 12px;border:1px solid #e3e6e4}
.nxa-chip{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:600;padding:9px 14px;border-radius:999px;background:#fff;box-shadow:0 12px 26px -14px rgba(0,0,0,.35);white-space:nowrap}
.nxa-chip span{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;color:#fff;font-size:11px}
.nxa-chip.ok span{background:#2f8f3a}.nxa-chip.bad span{background:#d64545}
/* 1. телефон и ноутбук */
.nxa-lap{left:0;top:4%;width:74%;height:70%}
.nxa-page{padding:18px}.nxa-page b{display:block;height:16px;width:55%;background:#16191b;border-radius:5px;margin-bottom:12px}
.nxa-page i{display:block;height:9px;width:85%;background:#e3e7e5;border-radius:5px;margin-bottom:8px}.nxa-page i.s{width:60%}
.nxa-blk{margin-top:14px;height:70px;border-radius:12px;background:linear-gradient(120deg,#dcefd8,#b9dfb3)}
.nxa-ph{position:absolute;right:4%;top:14%;width:34%;height:80%;background:#16191b;border-radius:30px;padding:10px;box-shadow:0 30px 50px -20px rgba(0,0,0,.55)}
.nxa-ph-st{display:flex;gap:8px;align-items:center;color:#fff;font-size:12px;padding:4px 10px}.nxa-ph-st em{margin-left:auto;display:flex;align-items:flex-end;gap:2px}.nxa-ph-st em i{width:3px;background:#fff;border-radius:1px}
.nxa-ph-err{background:#fff;border-radius:22px;height:calc(100% - 30px);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:14px;gap:8px}
.nxa-x{width:46px;height:46px;border-radius:50%;background:#fde8e6;color:#d64545;display:grid;place-items:center;font-size:20px;font-weight:700}
.nxa-ph-err b{font-size:14px;line-height:1.25;color:#16191b}.nxa-ph-err small{font-size:11.5px;color:#6c7479}
.nxa-chips{position:absolute;left:4%;bottom:2%;display:flex;flex-direction:column;gap:8px}
/* 2. исходящие соединения */
.nxa-srv,.nxa-host{position:absolute;left:0;top:14%;width:30%;height:72%;background:linear-gradient(180deg,#2a2f33,#1b1f22);border-radius:16px;padding:12px;box-shadow:0 26px 46px -22px rgba(0,0,0,.6)}
.nxa-srv-h{color:#cfd5d2;font-size:12.5px;margin:2px 2px 10px}
.nxa-srv-u{display:flex;align-items:center;gap:6px;background:#353b3f;border-radius:8px;height:22%;padding:0 10px;margin-bottom:8px}
.nxa-srv-u i{width:7px;height:7px;border-radius:50%;background:#5fdc6f;box-shadow:0 0 8px #5fdc6f}.nxa-srv-u b{margin-left:auto;width:40%;height:5px;background:#4a5156;border-radius:3px}
.nxa-srv-u.off i{background:#d64545;box-shadow:0 0 8px #d64545}
.nxa-lines{position:absolute;left:30%;top:10%;width:20%;height:80%;overflow:visible}
.nxa-lines path{fill:none;stroke-width:1.6;vector-effect:non-scaling-stroke}.nxa-lines .ok{stroke:#5bb865}.nxa-lines .bad{stroke:#d64545;stroke-dasharray:5 5}
.nxa-svcs{position:absolute;right:0;top:4%;width:50%;height:92%;background:#fff;border:1px solid #dfe3e1;border-radius:16px;padding:12px 14px;box-shadow:0 28px 50px -26px rgba(20,40,30,.45);display:flex;flex-direction:column;justify-content:space-between}
.nw .nxa-svcs p{margin:0!important;font-size:12px;white-space:nowrap;color:#5b6267;font-weight:600}
.nxa-svc{display:grid;grid-template-columns:22px 1fr auto;gap:8px;align-items:center;font-size:14px;padding:7px 0;border-top:1px solid #eef0ef}
.nxa-dot{width:22px;height:22px;border-radius:50%;display:grid;place-items:center;color:#fff;font-size:11px;font-weight:700;background:#2f8f3a}
.nxa-svc.bad .nxa-dot{background:#d64545}.nxa-svc em{font-style:normal;font-size:12px;color:#2f8f3a}.nxa-svc.bad em{color:#d64545}
/* 3. копии */
.nxa-host{top:18%;width:28%;height:64%}
.nxa-down{position:absolute;left:50%;bottom:-14px;transform:translateX(-50%);background:#d64545;color:#fff;font-size:12.5px;font-weight:600;border-radius:999px;padding:5px 12px;white-space:nowrap}
.nxa-arr{position:absolute;left:30%;top:44%;font-size:30px;color:#9aa39f}
.nxa-cloud{position:absolute;left:38%;top:0;width:62%;background:#fff;border:1px solid #dfe3e1;border-radius:16px;padding:14px 16px;box-shadow:0 28px 50px -26px rgba(20,40,30,.45)}
.nxa-cloud svg{width:56px;height:34px;fill:#e2efe0;stroke:#2f8f3a;stroke-width:3}
.nxa-cloud>b{display:block;font-size:16px;margin:4px 0 10px;color:#16191b}
.nxa .nxa-cloud ul{list-style:none;margin:0!important;padding:0!important;display:grid;grid-template-columns:repeat(5,1fr);gap:6px}
.nxa .nxa-cloud li{margin:0!important;padding:8px 2px!important;border-radius:9px;background:#f2f4f3;text-align:center;font-size:12px}.nxa .nxa-cloud li::before{display:none!important}
.nxa-cloud li.on{background:#e2f0df}.nxa-cloud li b{display:block;color:#16191b}.nxa-cloud li span{color:#2f8f3a;font-size:10.5px}
.nxa-pc{position:absolute;left:50%;bottom:2%;width:44%}
.nxa-pc-s{display:flex;align-items:center;gap:8px;background:#fff;border:1px solid #dfe3e1;border-radius:12px 12px 4px 4px;padding:16px 14px;font-size:14px;font-weight:600;color:#16191b;box-shadow:0 20px 40px -24px rgba(0,0,0,.45)}
.nxa-pc-s span{width:22px;height:22px;border-radius:50%;background:#2f8f3a;color:#fff;display:grid;place-items:center;font-size:12px}
.nxa-pc-b{height:12px;margin:0 -8%;background:linear-gradient(180deg,#d9dcda,#b9bdbb);border-radius:2px 2px 12px 12px}
/* 4. Метрика и Вебмастер */
.nxa-c1{left:0;top:0;width:60%;height:60%}.nxa-c2{right:0;bottom:6%;width:60%;height:60%;z-index:2}
.nxa-ch{padding:12px 16px;height:calc(100% - 40px);display:flex;flex-direction:column}
.nxa-bars{flex:1;display:flex;align-items:flex-end;gap:7%;padding:0 4px;border-bottom:1px solid #e3e6e4}
.nxa-bars i{flex:1;border-radius:6px 6px 0 0}.nxa-bars i.w{background:linear-gradient(180deg,#6ab6ff,#3d7fd1)}.nxa-bars i.m{background:linear-gradient(180deg,#ffb36b,#ef7d2f)}
.nxa-lg{display:flex;align-items:center;gap:8px;font-size:12.5px;color:#3b4146;margin-top:8px}.nxa-lg span{width:12px;height:12px;border-radius:3px}
.nxa-lg span.w{background:#3d7fd1}.nxa-lg span.m{background:#ef7d2f}
.nxa-gap{position:absolute;left:2%;bottom:4%;width:34%;background:#fff;border:1px solid #f1d2cf;border-left:4px solid #d64545;border-radius:12px;padding:10px 12px;box-shadow:0 18px 34px -20px rgba(0,0,0,.4)}
.nxa-gap b{display:block;font-size:15px;color:#d64545;margin-bottom:3px}.nxa-gap span{display:block;font-size:12px;color:#3b4146;line-height:1.3}
/* 5. IndexNow */
.nxa-in .nxa-scr{left:0;top:3%;width:74%;height:94%}
.nxa-ix{padding:13px 16px;border-bottom:1px solid #eef0ef}.nxa-ix:last-child{border-bottom:0}
.nxa-ix-h{display:flex;justify-content:space-between;font-size:15px}.nxa-ix-h span{color:#5b6267}
.nxa-ix-bar{height:12px;border-radius:7px;background:#eef1ef;margin:9px 0 6px;overflow:hidden}.nxa-ix-bar i{display:block;height:100%;border-radius:7px;min-width:8px}
.nxa-ix.slow .nxa-ix-bar i{background:#ef7d2f}.nxa-ix.fast .nxa-ix-bar i{background:linear-gradient(90deg,#58b85f,#2f8f3a)}
.nxa-ix-f{font-size:13px;color:#3b4146}.nxa-ix-f b{font-size:18px;color:#16191b}
.nxa-bot{position:absolute;right:0;bottom:30%;width:24%;background:#fff;border:1px solid #dfe3e1;border-radius:16px;padding:12px;text-align:center;box-shadow:0 24px 44px -22px rgba(0,0,0,.45)}
.nxa-bot svg{width:64%;fill:#eef6ec;stroke:#2f8f3a;stroke-width:2.5}.nxa-bot svg .e{fill:#2f8f3a;stroke:none}.nxa-bot span{display:block;font-size:12.5px;color:#3b4146;margin-top:4px}
@media (max-width:900px){.nwq{grid-template-columns:1fr}.nxa{max-width:480px;margin:0 auto}}
@media (max-width:640px){.nxa-chip{font-size:12px;padding:7px 10px}.nxa-svc{font-size:12px}.nxa-bar span{font-size:11px}.nxa-ix-h{font-size:13px}.nxa-cloud>b{font-size:14px}.nxa-pc-s{font-size:12px;padding:10px}.nxa-gap b{font-size:13px}}
/* обложка статьи справа в герое (статьи без своей картинки) */
.nxa-cov{width:100%;max-width:600px;margin-left:auto}
.nxa-cov img{display:block;width:100%;height:auto;border-radius:18px;box-shadow:0 30px 60px -30px rgba(20,40,30,.45)}
/* типовые сцены nxg-* */
.nxg-win{position:absolute;left:0;top:21%;width:84%;height:77%;background:#fff;border:1px solid #dfe3e1;border-radius:16px;box-shadow:0 28px 50px -26px rgba(20,40,30,.45);overflow:hidden;display:flex;flex-direction:column}
.nxg-body{flex:1;overflow:hidden;padding:10px 18px;display:flex;flex-direction:column;justify-content:center;min-height:0}
.nxg-d{flex:none;width:22px;height:22px;border-radius:50%;display:inline-grid;place-items:center;color:#fff;font-size:11px;font-weight:700;background:#2f8f3a}
.nxg-win .nxa-bar span{max-width:60%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.nxg-d svg{width:13px;height:13px;display:block}.nxg-d.bad{background:#d64545}.nxg-d.warn{background:#e0a325}.nxg-d.info{background:#3d6fd1}
.nxg-row{display:grid;grid-template-columns:22px 1fr auto;gap:10px;align-items:center;padding:6px 0;border-top:1px solid #eef0ef;font-size:13.5px}.nxg-row:first-child{border-top:0}
.nxg-row b{font-weight:600;color:#16191b}.nxg-row em{font-style:normal;font-size:12.5px;color:#2f8f3a;text-align:right}.nxg-row em.bad{color:#d64545}.nxg-row em.warn{color:#b07a10}.nxg-row em.info{color:#3d6fd1}
.nxg-bars{display:flex;flex-direction:column;gap:11px}
.nxg-bar{display:grid;grid-template-columns:34% 1fr auto;gap:10px;align-items:center;font-size:13.5px;color:#3b4146}
.nxg-bar i{height:14px;border-radius:7px;background:#eef1ef;overflow:hidden}.nxg-bar s{display:block;height:100%;border-radius:7px;background:#b8c2bd;text-decoration:none}
.nxg-bar.hl s{background:linear-gradient(90deg,#58b85f,#2f8f3a)}.nxg-bar b{white-space:nowrap;min-width:44px;text-align:right;color:#16191b;font-variant-numeric:tabular-nums}.nxg-bar.hl span{color:#2f8f3a;font-weight:600}
.nw .nxg-term{margin:0!important;padding:0!important;background:none!important;border:0!important;font:14px/1.75 ui-monospace,Menlo,monospace;color:#3b4146;white-space:pre-wrap}
.nxg-term .c{color:#16191b;font-weight:600}.nxg-term .ok{color:#2f8f3a}.nxg-term .bad{color:#d64545}
.nxg-stats{display:grid;grid-template-columns:repeat(var(--n),1fr);gap:12px}
.nxg-stats div{background:#f4f8f3;border-radius:14px;padding:14px 12px}.nxg-stats b{display:block;white-space:nowrap;font-size:clamp(20px,2.3vw,30px);font-weight:800;color:#2f8f3a;line-height:1.05;letter-spacing:-.02em}
.nxg-stats span{display:block;font-size:12.5px;color:#3b4146;margin-top:6px;line-height:1.3}
.nxg-cmps{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.nxg-cmp{border-radius:14px;padding:12px 14px;background:#fdf1f0}.nxg-cmp.b{background:#eef6ec}
.nw .nxg-cmp p{display:flex;gap:8px;align-items:center;margin:0 0 8px!important;font-size:14px;font-weight:700;color:#16191b}
.nxg-cmp>span{display:block;font-size:12.5px;color:#3b4146;padding:6px 0;border-top:1px solid rgba(0,0,0,.06);line-height:1.3}
.nw .nxg-steps{list-style:none;margin:0!important;padding:0!important;display:flex;flex-direction:column;gap:6px}
.nw .nxg-steps li{display:grid;grid-template-columns:32px 1fr;gap:12px;align-items:center;margin:0!important;padding:0!important}.nw .nxg-steps li::before{display:none!important}
.nxg-steps i{width:28px;height:28px;font-size:13px;border-radius:50%;background:#e2f0df;color:#2f8f3a;font-style:normal;font-weight:800;display:grid;place-items:center}
.nxg-steps b{display:block;font-size:13.5px;line-height:1.25;color:#16191b}.nxg-steps span{display:block;font-size:12.5px;color:#5b6267;line-height:1.3}
.nxg-site{position:relative;height:100%}.nxg-site b{display:block;height:16px;width:50%;background:#16191b;border-radius:5px;margin-bottom:12px}
.nxg-site i{display:block;height:9px;width:85%;background:#e3e7e5;border-radius:5px;margin-bottom:8px}.nxg-site i.s{width:60%}
.nxg-hero{margin-top:14px;height:42%;border-radius:12px;background:linear-gradient(120deg,#dcefd8,#b9dfb3)}
.nxg-msg{position:absolute;left:50%;top:50%;transform:translate(-50%,-30%);display:flex;align-items:center;gap:10px;background:#fff;border:1px solid #dfe3e1;border-radius:14px;padding:12px 16px;box-shadow:0 18px 40px -20px rgba(0,0,0,.4);font-size:14.5px;font-weight:600;color:#16191b;white-space:nowrap}
.nxg-msg.bad{border-color:#f1d2cf}
.nxg-badge{position:absolute;right:0;top:0;min-width:0;display:flex;gap:10px;align-items:center;background:#fff;border:1px solid #dfe3e1;border-radius:16px;padding:12px 16px;box-shadow:0 22px 44px -22px rgba(0,0,0,.45);max-width:52%;z-index:2}
.nxg-badge b{display:block;font-size:15px;color:#16191b;line-height:1.2}.nxg-badge>div>span{display:block;font-size:12px;color:#5b6267;margin-top:2px;line-height:1.25}
.nxg-badge.bad{border-left:4px solid #d64545}.nxg-badge.ok{border-left:4px solid #2f8f3a}.nxg-badge.warn{border-left:4px solid #e0a325}.nxg-badge.info{border-left:4px solid #3d6fd1}
.nxg-chips{position:absolute;right:0;bottom:0;display:flex;flex-direction:column;gap:8px;align-items:flex-end;z-index:2}
@media (max-width:640px){.nxg-row{font-size:12.5px}.nxg-bar{font-size:11.5px;grid-template-columns:36% 1fr auto}.nw .nxg-term{font-size:11.5px}.nxg-badge b{font-size:13px}.nxg-steps b{font-size:12.5px}.nxg-cmp span{font-size:11px}.nxg-msg{font-size:12.5px}}
'''
