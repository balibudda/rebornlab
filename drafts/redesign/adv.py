# 12.12.2026 (Ник): наши преимущества на каждой услуге — быстро (первый результат через 2–3 часа), гарантия 100 %,
# оплата после работы, любые тесты. На каждой странице свой вид блока и свой порядок, чтобы не было одинаково.
import re
from svc_page import I, ic

I['wallet'] = ic('<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M16 14.5h2"/>')
I['flask'] = ic('<path d="M9 3h6M10 3v6L4.5 19a1.4 1.4 0 0 0 1.2 2h12.6a1.4 1.4 0 0 0 1.2-2L14 9V3"/><path d="M7 15h10"/>')
I['clock'] = ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>')
I['copy'] = ic('<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>')

FAST = {
  'services/ai': 'Первый рабочий сценарий на ваших данных',
  'services/automation': 'Первая автоматизация: заявки в Telegram или выгрузка',
  'services/backup': 'Первая полная копия сайта и базы',
  'services/bitrix': 'Осмотр ядра и модулей с письменным разбором',
  'services/cms': 'Осмотр движка и список, что чинить первым',
  'services/design': 'Первый экран в новом дизайне на ваших текстах',
  'services/php-update': 'Проверка сайта под новой версией и список ошибок',
  'services/redesign': 'Первый экран нового дизайна на ваших текстах и фото',
  'services/seo': 'Первые найденные ошибки индексации',
  'services/seo-audit': 'Первые исправленные ошибки, а не отчёт через месяц',
  'services/site-fix': 'Найдённая причина поломки',
  'services/site-migration': 'Копия сайта на новом месте для проверки',
  'services/site-optimization': 'Замер скорости и первые ускорения',
  'services/site-restore': 'Оценка: что можно вернуть и откуда',
  'services/site-security': 'Проверка на взлом и закрытые дыры',
  'services/spam-protection': 'Невидимая защита форм уже работает',
  'services/support': 'Ответ и первые действия по задаче',
  'services/telegram-bots': 'Первая рабочая версия бота',
  'services/tilda-migration': 'Первая страница без конструктора на ваших текстах',
  'services/web-development': 'Первый экран сайта на ваших текстах и фото',
  'services/wordpress': 'Первый экран на ваших текстах и фото',
  'servery': 'Осмотр сервера и первые закрытые дыры',
  'vosstanovlenie-sajta': 'Оценка: что можно вернуть и откуда',
  'monitoring-saitov': 'Слежение за сайтом уже работает',
}

ITEMS = {
  'fast': ('bolt', 'Результат через 2–3 часа', None),
  'guar': ('shield', 'Гарантия 100%', 'Делаем, пока результат не совпадёт с тем, о чём договорились до начала.'),
  'pay':  ('wallet', 'Оплата после работы', 'Платите, когда приняли результат и проверили его сами. Большие проекты — с авансом, по этапам.'),
  'test': ('flask', 'Любые тесты', 'Проверяйте как хотите: скорость, формы, страницы, админку.'),
  'copy': ('copy', 'Копия перед каждой правкой', 'Что-то пошло не так — вернём сайт за минуты.'),
  'doc':  ('page', 'Условия письменно', 'Что делаем, сроки и цена — в письме до начала работ.'),
}
ORDERS = [['fast', 'guar', 'pay', 'test'], ['fast', 'pay', 'test', 'guar'], ['fast', 'test', 'guar', 'copy'],
          ['fast', 'guar', 'pay', 'doc'], ['fast', 'pay', 'guar', 'copy']]


def _items(key, n):
    order = ORDERS[sum(map(ord, key)) % len(ORDERS)]
    out = []
    for k in order[:n]:
        i, t, d = ITEMS[k]
        if k == 'fast':
            d = FAST.get(key, 'Первый результат') + ' — через 2–3 часа, а не через месяц.'
        out.append((k, i, t, d))
    return out


def block(key, variant):
    it = _items(key, 4)
    fast = FAST.get(key, 'Первый результат')
    if variant == 0:   # полоса-плашки под кнопками
        return '<ul class="ad ad-pills">' + ''.join(f'<li class="ad-{k}">{I[i]}<b>{t}</b></li>' for k, i, t, d in it) + '</ul>'
    if variant == 1:   # зелёная полоса: большое «2–3 часа» + три гарантии
        rest = ''.join(f'<li>{I[i]}<p><b>{t}</b><span>{d}</span></p></li>' for k, i, t, d in it if k != 'fast')
        return (f'<div class="ad ad-band"><div class="ad-big">{I["clock"]}<p><small>Первый результат</small><b>через 2–3 часа</b>'
                f'<span>{fast}</span></p></div><ul>{rest}</ul></div>')
    if variant == 2:   # четыре карточки с цветной плиткой
        return '<div class="ad ad-cards">' + ''.join(f'<div class="ad-{k}"><i>{I[i]}</i><b>{t}</b><span>{d}</span></div>' for k, i, t, d in it) + '</div>'
    # 3: тёмная карточка-«договор»
    li = ''.join(f'<li>{I["check"]}<b>{t}.</b> {d}</li>' for k, i, t, d in it if k != 'fast')
    return (f'<div class="ad ad-deal"><div><p class="ad-deal-k">{I["bolt"]} Не ждите месяцами</p><h3>{fast} — <em>через 2–3 часа.</em></h3></div><ul>{li}</ul></div>')


def hub():
    li = ''.join(f'<li>{I[i]}<b>{t}</b><span>{d}</span></li>' for k, i, t, d in
                 [('guar',) + ITEMS['guar'], ('pay',) + ITEMS['pay'], ('test',) + ITEMS['test'], ('copy',) + ITEMS['copy']])
    return (f'<div class="wrap"><div class="ad ad-hub"><div class="ad-hub-l"><div class="ad-clock">{I["clock"]}</div><p><small>Всё, что здесь есть, делаем быстро</small>'
            f'<b>Первый результат — <em>через 2–3 часа,</em> а не через месяц.</b><span>Не надо ждать годы: в тот же день видите, как будет выглядеть и работать ваш сайт.</span></p></div><ul>{li}</ul></div></div>')


def _after_page_hd(html, ins):
    a = html.find('<div class="wrap page-hd">')
    if a < 0:
        return None
    depth, i = 0, a
    for m in re.finditer(r'<(/?)div\b', html[a:]):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            e = html.find('>', a + m.start()) + 1
            return html[:e] + ins + html[e:]
    return None


def apply(html, key, idx):
    """key — путь страницы без слешей по краям; idx — номер страницы (для смены вида)."""
    if key == 'services':
        r = _after_page_hd(html, hub())
        return r or html
    if 'class="sv-btns"' in html:   # страницы в новом шаблоне: плашки под кнопками + полоса ниже
        html = re.sub(r'(<div class="sv-btns">.*?</div>)', lambda m: m.group(1) + block(key, 0), html, count=1, flags=re.S)
        band = f'<section class="sv-sec" style="padding-top:0"><div class="sv-w">{block(key, 1 if idx % 2 else 3)}</div></section>'
        k = html.find('<section class="sv sv-more">')
        return html[:k] + band + html[k:] if k > 0 else html
    v = [1, 2, 3, 0][idx % 4]
    ins = f'<div class="wrap ad-wrap">{block(key, v)}</div>'
    if v == 0:  # плашки — прямо в шапку страницы, под кнопками
        r = re.sub(r'(<div class="wrap page-hd">.*?</a></p>)', lambda m: m.group(1) + block(key, 0), html, count=1, flags=re.S)
        if r != html:
            return r
    r = _after_page_hd(html, ins)
    if r:
        return r
    m = html.find('<main')
    e = html.find('</section>', m) if m >= 0 else -1
    if e < 0:
        return html
    e += len('</section>')
    return html[:e] + f'<div class="wrap ad-wrap" style="margin-top:26px">{block(key, 2 if v == 0 else v)}</div>' + html[e:]


CSS = r"""
/* ── преимущества (adv.py) ── */
.ad{--g:#1f6b2a;--g2:#2f8f3a;--g3:#4cc24f;--gs:#e4efe3;--ink:#16191b;--ink2:#3b4146;--line:rgba(22,25,27,.1);font-family:"Onest",system-ui,sans-serif;color:var(--ink)}
.ad svg{display:block;fill:none;stroke:currentColor}
.ad-wrap{margin-top:8px;margin-bottom:34px}
.ad-pills{list-style:none;margin:22px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.ad-pills li{display:flex;align-items:center;gap:8px;height:38px;padding:0 14px 0 10px;border-radius:999px;background:rgba(255,255,255,.75);border:1px solid var(--line);font-size:14px;box-shadow:0 6px 16px -12px rgba(20,40,30,.4)}
.ad-pills svg{width:20px;height:20px;color:var(--g)}.ad-pills b{font-weight:600}
.ad-pills .ad-fast{background:var(--g);border-color:var(--g);color:#fff}.ad-pills .ad-fast svg{color:#b9f5b4}
.ad-band{display:grid;grid-template-columns:auto 1fr;gap:34px;align-items:center;padding:26px 30px;border-radius:22px;background:linear-gradient(120deg,#1f6b2a,#2f8f3a 60%,#3da344);color:#fff;box-shadow:0 26px 50px -30px rgba(31,107,42,.8);position:relative;overflow:hidden}
.ad-band::after{content:"";position:absolute;right:-80px;top:-80px;width:260px;height:260px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,255,255,.18),transparent)}
.ad-big{display:flex;align-items:center;gap:16px;padding-right:30px;border-right:1px solid rgba(255,255,255,.25)}
.ad-big svg{width:52px;height:52px;color:#c9f7c4}.ad-big p{margin:0}.ad-big small{display:block;font-size:13px;text-transform:uppercase;letter-spacing:.08em;opacity:.8}
.ad-big b{display:block;font-size:30px;letter-spacing:-.02em;line-height:1.1}.ad-big span{display:block;font-size:13.5px;opacity:.85;max-width:260px;margin-top:4px}
.ad-band ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:22px;position:relative;z-index:1}
.ad-band li{display:flex;gap:12px}.ad-band li svg{width:28px;height:28px;color:#c9f7c4;flex:none}.ad-band li p{margin:0}
.ad-band li b{display:block;font-size:16.5px}.ad-band li span{display:block;font-size:13.5px;opacity:.85;line-height:1.4;margin-top:3px}
.ad-cards{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.ad-cards>div{padding:20px;border-radius:16px;background:#fbfcfb;border:1px solid var(--line);box-shadow:0 14px 30px -24px rgba(20,40,30,.45)}
.ad-cards i{display:grid;place-items:center;width:46px;height:46px;border-radius:13px;background:var(--gs);color:var(--g);margin-bottom:14px}
.ad-cards i svg{width:24px;height:24px}.ad-cards b{display:block;font-size:17px;margin-bottom:6px}.ad-cards span{display:block;font-size:14px;color:var(--ink2);line-height:1.45}
.ad-cards .ad-fast{background:linear-gradient(150deg,#eef8ec,#fbfcfb)}.ad-cards .ad-fast i{background:var(--g);color:#fff}
.ad-deal{display:grid;grid-template-columns:1fr 1.1fr;gap:34px;align-items:center;padding:30px 34px;border-radius:22px;background:linear-gradient(135deg,#1c2621,#121815);color:#eef4f0;box-shadow:0 30px 50px -32px rgba(0,0,0,.6)}
.ad-deal-k{display:flex;align-items:center;gap:8px;margin:0 0 10px;font-size:13px;text-transform:uppercase;letter-spacing:.08em;color:#8fe58a}.ad-deal-k svg{width:18px;height:18px}
.ad-deal h3{margin:0;font-size:clamp(22px,2.3vw,30px);line-height:1.15;font-weight:600;letter-spacing:-.02em}
.ad-deal h3 em{font-family:"Cormorant",Georgia,serif;font-style:italic;color:#8fe58a;font-size:1.12em}
.ad-deal ul{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.ad-deal li{display:flex;gap:10px;font-size:14.5px;line-height:1.45;color:#c9d4ce}.ad-deal li b{color:#fff;font-weight:600}.ad-deal li svg{width:22px;height:22px;color:#5fd65a;flex:none}
.ad-hub{display:grid;grid-template-columns:1.1fr 1fr;gap:30px;align-items:center;margin:6px 0 40px;padding:30px 34px;border-radius:24px;background:linear-gradient(120deg,#f0f8ee,#fbfcfb 55%);border:1px solid var(--line);box-shadow:0 24px 46px -30px rgba(20,40,30,.45)}
.ad-hub-l{display:flex;gap:22px;align-items:center}
.ad-clock{display:grid;place-items:center;width:84px;height:84px;border-radius:50%;background:var(--g);color:#fff;flex:none;box-shadow:0 0 0 8px rgba(76,194,79,.16)}.ad-clock svg{width:44px;height:44px}
.ad-hub-l p{margin:0}.ad-hub-l small{display:block;font-size:13px;text-transform:uppercase;letter-spacing:.08em;color:var(--g);font-weight:600}
.ad-hub-l b{display:block;font-size:clamp(22px,2.4vw,32px);line-height:1.12;letter-spacing:-.02em;margin:6px 0 8px;font-weight:600}
.ad-hub-l em{font-family:"Cormorant",Georgia,serif;font-style:italic;color:var(--g);font-size:1.12em}
.ad-hub-l span{display:block;font-size:15px;color:var(--ink2)}
.ad-hub ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:16px 22px}
.ad-hub li{display:grid;grid-template-columns:30px 1fr;column-gap:10px}.ad-hub li svg{width:26px;height:26px;color:var(--g);grid-row:span 2}
.ad-hub li b{font-size:15.5px}.ad-hub li span{font-size:13.5px;color:var(--ink2);line-height:1.4}
@media (max-width:1100px){.ad-band{grid-template-columns:1fr}.ad-big{border:0;padding:0}.ad-cards{grid-template-columns:1fr 1fr}.ad-deal,.ad-hub{grid-template-columns:1fr}}
@media (max-width:640px){.ad-band ul{grid-template-columns:1fr;gap:14px}.ad-band,.ad-deal,.ad-hub{padding:22px 20px}.ad-big b{font-size:24px}.ad-cards{grid-template-columns:1fr}.ad-hub ul{grid-template-columns:1fr}.ad-hub-l{flex-direction:column;align-items:flex-start}.ad-pills li{font-size:13px;height:34px}}
"""
