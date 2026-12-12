"""12.12 Ник (макет Image #83): /services/ — блок «Как мы работаем · От задачи до результата»
вместо списка «Как организована работа». Иллюстрации — свои SVG, без картинок со стороны."""
import re

_G = '<defs><linearGradient id="fwg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fc865"/><stop offset="1" stop-color="#1f7a2c"/></linearGradient></defs>'

ART = [
    # 1. лист с галочками и лупа
    '<svg viewBox="0 0 220 150" aria-hidden="true">' + _G +
    '<g transform="rotate(-8 95 75)"><rect x="52" y="22" width="96" height="112" rx="10" fill="#fff" stroke="#dfe5e0" stroke-width="2"/>'
    + ''.join(f'<circle cx="74" cy="{y}" r="8" fill="url(#fwg)"/><path d="M70 {y} l3 3 l6 -6" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="88" y="{y-4}" width="{w}" height="7" rx="3.5" fill="#cfd6d1"/>' for y, w in ((50, 44), (78, 38), (106, 42)))
    + '</g><circle cx="150" cy="92" r="22" fill="rgba(255,255,255,.55)" stroke="#2b3a32" stroke-width="7"/><path d="M166 108 l20 20" stroke="#2b3a32" stroke-width="10" stroke-linecap="round"/></svg>',
    # 2. ноутбук с макетом страницы
    '<svg viewBox="0 0 220 150" aria-hidden="true">' + _G +
    '<rect x="46" y="22" width="128" height="86" rx="8" fill="#3a403c"/><rect x="53" y="29" width="114" height="72" rx="3" fill="#f5f7f5"/>'
    '<rect x="60" y="36" width="20" height="5" rx="2.5" fill="#8fd28f"/><rect x="60" y="47" width="46" height="34" rx="3" fill="#cfeacd"/><path d="M62 79 l14 -16 l10 10 l7 -6 l12 12z" fill="#5fbf62"/>'
    '<rect x="112" y="48" width="46" height="5" rx="2.5" fill="#d6dcd8"/><rect x="112" y="58" width="40" height="5" rx="2.5" fill="#d6dcd8"/><rect x="112" y="68" width="44" height="5" rx="2.5" fill="#d6dcd8"/>'
    '<rect x="60" y="88" width="92" height="5" rx="2.5" fill="#e0e5e1"/><path d="M30 110 h160 l-8 10 h-144z" fill="#c9ced2"/><rect x="96" y="110" width="28" height="3" rx="1.5" fill="#9aa0a5"/></svg>',
    # 3. окно с кодом и шестерёнка
    '<svg viewBox="0 0 220 150" aria-hidden="true">' + _G +
    '<rect x="40" y="24" width="124" height="92" rx="10" fill="#2f4a3a"/><circle cx="54" cy="36" r="3" fill="#cfd8d2"/><circle cx="64" cy="36" r="3" fill="#cfd8d2"/><circle cx="74" cy="36" r="3" fill="#cfd8d2"/>'
    '<path d="M84 62 l-14 12 l14 12 M118 62 l14 12 l-14 12" stroke="#7ddb7f" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M108 58 l-12 34" stroke="#e8efe9" stroke-width="6" stroke-linecap="round"/>'
    '<g transform="translate(160 104)"><g fill="#c3c9c6">' + ''.join(f'<rect x="-6" y="-31" width="12" height="14" rx="3" transform="rotate({a})"/>' for a in range(0, 360, 45)) +
    '</g><circle r="22" fill="#d5dad7"/><circle r="9" fill="#8b938e"/></g></svg>',
    # 4. галочка на подставке
    '<svg viewBox="0 0 220 150" aria-hidden="true">' + _G +
    '<ellipse cx="110" cy="124" rx="50" ry="10" fill="#c7cdca"/><rect x="60" y="112" width="100" height="12" fill="#d9dedb"/><ellipse cx="110" cy="112" rx="50" ry="10" fill="#e9ecea"/>'
    '<circle cx="110" cy="66" r="42" fill="#e6ebe7"/><circle cx="110" cy="66" r="35" fill="url(#fwg)"/><path d="M93 66 l12 12 l22 -24" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    '<path d="M156 20 l-4 14 M170 30 l-10 10 M176 48 l-13 3" stroke="#2f8f3a" stroke-width="5" stroke-linecap="round"/></svg>',
]

STEPS = [
    ('Разбираем задачу', 'Изучаем ваш сайт или проект, уточняем цель и выбираем оптимальный способ решения.'),
    ('Показываем план', 'Предлагаем решение, сроки и стоимость. При необходимости делаем демо или прототип.'),
    ('Реализуем проект', 'Берём в работу, регулярно показываем результат и согласуем ключевые этапы.'),
    ('Запускаем и поддерживаем', 'Сдаём готовый результат, объясняем, как с ним работать, и при желании остаёмся на сопровождении.'),
]

ARROW = '<span class="fw-ar" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 12h13M13 6l6 6-6 6" stroke="currentColor" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'


def html():
    cards = ''.join(
        f'<li class="fw-c">{ARROW if i else ""}<div class="fw-art">{ART[i]}</div>'
        f'<div class="fw-t"><span class="fw-n">{i + 1}</span><h3>{t}</h3></div><p>{d}</p></li>'
        for i, (t, d) in enumerate(STEPS))
    return ('<section class="sec fw" style="padding-top:0"><div class="wrap"><div class="fw-hd rv"><div>'
            '<div class="fw-k">Как мы работаем</div><h2>От задачи до <span>результата<svg viewBox="0 0 280 16" preserveAspectRatio="none" aria-hidden="true"><path d="M4 12 C80 2 200 2 276 9" stroke="#3ea545" stroke-width="4" fill="none" stroke-linecap="round"/></svg></span></h2></div>'
            '<p>Простой и понятный процесс, в котором вы всегда знаете, на каком этапе проект и что происходит дальше.</p></div>'
            f'<ol class="fw-g rv">{cards}</ol></div></section>')


def apply(s):
    return re.sub(r'<section class="sec" style="padding-top:0"><div class="wrap"><div class="sv-flow rv">.*?</section>', lambda m: html(), s, count=1, flags=re.S)


CSS = r"""
.fw-hd{display:flex;align-items:center;gap:44px;margin-bottom:34px}
.fw-hd>div{flex:none}
.fw-k{margin:0 0 10px;font-size:14px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--g-2,#2f8f3a)}
.fw-hd h2{margin:0;font-size:clamp(32px,4.2vw,52px);line-height:1.08;letter-spacing:-.02em;font-weight:800;color:var(--ink,#16191b)}
.fw-hd h2 span{position:relative;display:inline-block}
.fw-hd h2 svg{position:absolute;left:14%;right:0;bottom:-14px;width:80%;height:14px}
.fw-hd p{margin:0;padding-left:44px;border-left:1px solid var(--line-2,rgba(22,25,27,.16));max-width:520px;font-size:17px;line-height:1.55;color:var(--ink-2,#3b4146)}
.fw-g{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:28px}
.fw-c{position:relative;min-width:0;padding:22px 26px 30px;border:1px solid var(--line,rgba(22,25,27,.08));border-radius:22px;background:#fff;box-shadow:0 1px 2px rgba(20,30,25,.04),0 22px 44px -30px rgba(20,40,30,.3)}
.fw-art{position:relative;height:150px;margin:0 -6px 14px;display:flex;justify-content:center}
.fw-art:before{content:"";position:absolute;left:12%;right:12%;top:18px;bottom:8px;border-radius:50%;background:radial-gradient(closest-side,#dff0dc,rgba(223,240,220,0))}
.fw-art svg{position:relative;width:100%;max-width:230px;height:150px}
.fw-t{display:flex;align-items:center;gap:12px;margin-bottom:12px}
.fw-n{flex:none;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;background:var(--g,#1f6b2a);color:#fff;font-weight:700;font-size:17px}
.fw-t h3{margin:0;font-size:20px;line-height:1.2;font-weight:700;color:var(--ink,#16191b)}
.fw-c p{margin:0;font-size:16px;line-height:1.55;color:var(--ink-2,#3b4146)}
.fw-ar{position:absolute;left:-14px;top:206px;transform:translate(-50%,-50%);width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:#eef6ec;color:var(--g,#1f6b2a);box-shadow:0 0 0 6px var(--bg,#f6f7f6);z-index:1}
.fw-ar svg{width:22px;height:22px}
@media (max-width:1180px){.fw-g{grid-template-columns:repeat(2,minmax(0,1fr))}.fw-c:nth-child(3) .fw-ar{display:none}}
@media (max-width:900px){.fw-hd{flex-direction:column;align-items:flex-start;gap:22px}.fw-hd p{padding-left:0;border-left:0}}
@media (max-width:640px){.fw-g{grid-template-columns:minmax(0,1fr);gap:18px}.fw-ar{display:none}.fw-c{padding:18px 20px 24px}.fw-art{height:128px}.fw-art svg{height:128px}}
"""
