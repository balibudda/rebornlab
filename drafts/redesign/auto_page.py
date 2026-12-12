"""12.12.2026 (Ник, макет «Автоматизация, после которой заявки не теряются», тёмный неоновый город):
верх страницы /services/automation/ — тёмная сцена (небо и город нарисованы SVG/CSS, без сгенерированных картинок),
форма → куб «Автоматизация REBORN LAB» → Telegram / Почта / CRM, полоса «заявка → журнал → уведомление → CRM»,
5 карточек и «Как это работает». Ниже — обычный текст услуги из content/services/automation.md (prose_fx) и FAQ."""
import random
import gen_pages as G
import svc_page as S
from svc_page import I, ic

I['form'] = ic('<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>')
I['link2'] = ic('<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>')
I['calg'] = ic('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M8 14h.01M12 14h.01M16 14h.01M8 18h.01M12 18h.01"/>')
I['chip'] = ic('<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 9h6v6H9zM9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>')
I['pulse'] = ic('<path d="M3 12h4l2.5-6 5 12 2.5-6h4"/>')
I['user'] = ic('<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>')
I['tel'] = ic('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>')
I['msg'] = ic('<path d="M4 5h16v11H8l-4 4z"/>')
I['mail'] = ic('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>')
I['layers2'] = ic('<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>')
I['bell'] = ic('<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 21h4"/>')
I['db'] = ic('<ellipse cx="12" cy="6" rx="7" ry="2.6"/><path d="M5 6v12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V6M5 12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6"/>')
I['cursor'] = ic('<path d="m5 3 14 7-6 2-2 6z"/>')
I['funnel'] = ic('<path d="M3 5h18l-7 8v6l-4 2v-8z"/>')
I['fork3'] = ic('<circle cx="12" cy="5" r="2.2"/><circle cx="5" cy="19" r="2.2"/><circle cx="19" cy="19" r="2.2"/><path d="M12 7.2V12M12 12l-5.5 5M12 12l5.5 5"/>')
I['okc'] = ic('<circle cx="12" cy="12" r="9"/><path d="m8 12.3 2.7 2.7L16 9.5"/>')
TGF = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#2aa3e0"/><path d="M17.6 7.3 5.8 11.8c-.8.3-.8.8 0 1l3 .9 1.1 3.5c.1.4.3.5.6.5s.4-.1.6-.3l1.5-1.4 3.1 2.3c.6.3 1 .2 1.1-.5l2-9.6c.2-.9-.3-1.3-1.2-1z" fill="#fff"/></svg>'

CHECKS = ['Заявки с сайта сразу в журнал и в нужные сервисы', 'Уведомления владельцу в Telegram или на почту', 'Фильтр спама без капчи',
          'Передача заявок в CRM', 'Автоматические задачи, копии и отчёты', 'ИИ-помощники там, где нужно понимать текст']
OUT = [(TGF, 'Telegram', 'Уведомление о заявке', 'tg'), (I['mail'], 'Почта', 'Копия и отчёт', 'ml'), (I['link2'], 'CRM', 'Создание сделки', 'crm')]
FLOW = [('okc', 'Заявка принята', 'с сайта'), ('layers2', 'Запись в журнал', 'с датой и источником'), ('bell', 'Уведомление', 'отправлено'), ('db', 'CRM обновлена', 'создана сделка')]
CARDS = [('form', 'Приём заявок', 'Надёжная обработка форм, проверка на спам, запись в журнал.', 'g'),
         ('link2', 'Интеграции', 'Telegram, почта, CRM, таблицы и ваши сервисы по API.', 'g'),
         ('calg', 'Задачи по расписанию', 'Резервные копии, отчёты, обновления, проверки и другие регулярные задачи.', 'v'),
         ('chip', 'ИИ-помощники', 'Разбор текста заявок, определение темы, простые ответы и подсказки сотрудникам.', 'v'),
         ('pulse', 'Мониторинг', 'Доступность сайта, сервера и ключевых сервисов. Сообщения в Telegram.', 'g')]
STEPS = [('cursor', 'Клиент заполняет форму на сайте'), ('funnel', 'Проверка и фильтр спама'),
         ('fork3', 'Передача в нужные сервисы: Telegram, почта, CRM, таблицы'), ('okc', 'Запись в журнал и выполнение автозадач')]


def _city():
    """Силуэт неонового города: башни разной высоты с окнами-точками (детерминированно)."""
    r = random.Random(7)
    far, near, win = [], [], []
    x = 0
    while x < 1600:
        w = r.randint(26, 60); h = r.randint(90, 260)
        far.append(f'<rect x="{x}" y="{420 - h}" width="{w}" height="{h}"/>')
        x += w + r.randint(2, 10)
    x = -10
    while x < 1600:
        w = r.randint(34, 80); h = r.randint(60, 200) if not (380 < x < 1150) else r.randint(40, 120)
        near.append(f'<rect x="{x}" y="{440 - h}" width="{w}" height="{h}" rx="2"/>')
        for _ in range(int(h / 22)):
            if r.random() < .55:
                win.append(f'<rect x="{x + r.randint(4, max(5, w - 8))}" y="{440 - h + r.randint(8, max(9, h - 10))}" width="3" height="5"/>')
        x += w + r.randint(4, 16)
    spires = ''.join(f'<path d="M{sx} {sy}v-{sl}" />' for sx, sy, sl in ((210, 170, 60), (1330, 160, 70), (1480, 200, 50)))
    return (f'<svg class="au-city" viewBox="0 0 1600 440" preserveAspectRatio="xMidYMax slice" aria-hidden="true">'
            f'<g fill="#16253a" opacity=".85">{"".join(far)}</g><g stroke="#3fe0a8" stroke-width="2" opacity=".5">{spires}</g>'
            f'<g fill="#0d1726">{"".join(near)}</g><g fill="#7af3c6" opacity=".55">{"".join(win)}</g>'
            f'<path class="au-ribbon" d="M-20 330C260 250 520 360 820 300S1300 200 1620 260" fill="none" stroke="url(#au-rb)" stroke-width="3"/>'
            f'<defs><linearGradient id="au-rb" x1="0" x2="1"><stop offset="0" stop-color="#3fe0a8" stop-opacity="0"/><stop offset=".4" stop-color="#3fe0a8"/><stop offset="1" stop-color="#5aa8ff" stop-opacity=".2"/></linearGradient></defs></svg>')


def top(P):
    chk = ''.join(f'<li>{I["check"]}<span>{t}</span></li>' for t in CHECKS)
    outs = ''.join(f'<li class="au-o {c}"><i>{ico}</i><p><b>{t}</b><span>{d}</span></p><em>{I["okc"]}</em></li>' for ico, t, d, c in OUT)
    flow = ''.join(f'<li>{I[i]}<p><b>{t}</b><span>{d}</span></p></li>' for i, t, d in FLOW)
    cards = ''.join(f'<li class="{c}">{I[i]}<h3>{t}</h3><p>{d}</p></li>' for i, t, d, c in CARDS)
    steps = ''.join(f'<li><em>{n}</em>{I[i]}<span>{t}</span></li>' for n, (i, t) in enumerate(STEPS, 1))
    fields = ''.join(f'<span>{I[i]}{t}</span>' for i, t in (('user', 'Имя'), ('tel', 'Телефон'), ('msg', 'Сообщение')))
    return f'''<div class="sv au">
<section class="au-hero"><div class="au-sky" aria-hidden="true"><i class="au-moon"></i></div>{_city()}
<div class="sv-w au-in">
  <div class="au-txt">{G.crumb(P)}<h1>Автоматизация, после которой <em>заявки не теряются</em></h1>
  <p class="au-lead">Сайт, почта, Telegram и CRM работают как одна система.</p>
  <ul class="au-chk">{chk}</ul>
  <div class="au-btns"><a class="au-b1" href="#task">Настроить автоматизацию <span aria-hidden="true">→</span></a><a class="au-b2" href="#more">Примеры из работы</a></div></div>
  <div class="au-art" aria-hidden="true">
    <div class="au-form"><b>Форма на сайте</b>{fields}<i>Отправить</i></div>
    <svg class="au-wires" viewBox="0 0 600 300" fill="none"><path d="M175 118C215 118 215 150 245 150M175 170C215 170 215 150 245 150"/><path d="M355 150C395 150 395 52 440 52M355 150H440M355 150C395 150 395 248 440 248"/></svg>
    <div class="au-cube"><div class="au-cube-f"><i class="au-sl"></i><b>Автоматизация<br>REBORN LAB</b></div><i class="au-pad"></i></div>
    <ul class="au-outs">{outs}</ul>
  </div>
</div>
<div class="sv-w"><ul class="au-flow">{flow}</ul></div>
<div class="sv-w"><ul class="au-cards">{cards}</ul>
<div class="au-how"><div><h2>Как это работает</h2><p>От заявки на сайте до готовой задачи или сделки в CRM без ручных действий.</p></div><ol>{steps}</ol></div></div>
</section>
</div>
<span id="more"></span>'''


G.reg('services/automation', {'crumb': 'Автоматизация', 'about': 'автоматизацией', 'art': '', 'blocks': [], 'h1': '', 'lead': '',
       'consult': ('Где у вас теряются <em>заявки или время?</em>', 'Расскажите, какая задача отнимает больше всего времени, — разберём процесс и предложим схему.')})
S.TOPS['services/automation'] = top

CSS = r"""
/* ── автоматизация по макету (12.12): тёмная неоновая сцена ── */
.au-hero{position:relative;overflow:hidden;background:radial-gradient(120% 70% at 70% 0,#2a2350 0,#141b33 38%,#0a121c 70%,#081017 100%);color:#e8f1ec;padding:22px 0 46px;isolation:isolate}
.au-sky{position:absolute;inset:0;z-index:-2;background:radial-gradient(40% 30% at 82% 18%,rgba(255,150,120,.22),transparent 70%),radial-gradient(30% 24% at 20% 10%,rgba(120,90,255,.18),transparent 70%)}
.au-moon{position:absolute;right:16%;top:40px;width:70px;height:70px;border-radius:50%;background:radial-gradient(circle at 40% 40%,#ffe6d2,#f3a98c 60%,transparent 62%);opacity:.5;filter:blur(1px)}
.au-city{position:absolute;left:0;right:0;top:120px;width:100%;height:440px;z-index:-1;opacity:.9}
.au-ribbon{filter:drop-shadow(0 0 6px #3fe0a8)}
.au-in{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.25fr);gap:30px;align-items:center;position:relative}
.au-hero .sv-crumb,.au-hero .sv-crumb a{color:#b9c8c0}.au-hero .sv-crumb svg{color:#b9c8c0}
.au-txt h1{margin:14px 0 12px;font-size:clamp(34px,3.7vw,54px);line-height:1.05;letter-spacing:-.03em;color:#fff}
.au-txt h1 em{font-style:normal;color:#3fe0a8;text-shadow:0 0 24px rgba(63,224,168,.45)}
.au-lead{margin:0 0 16px;font-size:20px;line-height:1.4;color:#dfe9e4;max-width:440px}
.au-chk{list-style:none;margin:0 0 22px;padding:0;display:grid;gap:9px}.au-chk li{display:flex;gap:10px;align-items:center;font-size:16px;color:#dfe9e4}.au-chk svg{width:20px;height:20px;flex:none;color:#3fe0a8}
.au-btns{display:flex;gap:12px;flex-wrap:wrap}
.au-b1,.au-b2{display:inline-flex;align-items:center;gap:8px;padding:14px 22px;border-radius:12px;font-weight:700;font-size:15.5px;text-decoration:none}
.au-b1{background:linear-gradient(180deg,#4ff0b4,#22c98c);color:#06251a;box-shadow:0 0 26px -4px rgba(63,224,168,.7)}.au-b2{border:1px solid rgba(255,255,255,.22);color:#fff;background:rgba(255,255,255,.04)}
.au-b1:hover{filter:brightness(1.08)}.au-b2:hover{border-color:#3fe0a8}
.au-art{position:relative;height:330px}
.au-form{position:absolute;left:0;top:30px;width:31%;padding:16px 14px;border-radius:16px;background:rgba(20,32,48,.82);border:1px solid rgba(120,150,255,.35);box-shadow:0 0 30px -10px rgba(110,130,255,.6);display:grid;gap:8px;backdrop-filter:blur(4px)}
.au-form b{font-size:14.5px;color:#fff;margin:0 0 4px}.au-form span{display:flex;gap:8px;align-items:center;padding:8px 10px;border-radius:8px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.08);font-size:13.5px;color:#c9d6cf}
.au-form span svg{width:16px;height:16px;color:#9fb0ff}.au-form i{font-style:normal;text-align:center;padding:9px;border-radius:8px;background:linear-gradient(180deg,#4ff0b4,#22c98c);color:#06251a;font-weight:700;font-size:13.5px;box-shadow:0 0 16px -2px rgba(63,224,168,.6)}
.au-wires{position:absolute;left:0;top:0;width:100%;height:100%;stroke:#3fe0a8;stroke-width:2.2;filter:drop-shadow(0 0 4px #3fe0a8)}
.au-cube{position:absolute;left:41%;top:78px;width:19%;aspect-ratio:1}
.au-cube-f{position:relative;z-index:1;height:100%;border-radius:18px;background:linear-gradient(160deg,#1e4a3c,#0b2a22);border:1.5px solid #3fe0a8;box-shadow:0 0 40px -6px rgba(63,224,168,.8),inset 0 0 30px rgba(63,224,168,.25);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;text-align:center}
.au-cube-f b{font-size:12.5px;line-height:1.25;color:#e8fff4}.au-sl{width:12px;height:36px;background:#3fe0a8;transform:skewX(-18deg);border-radius:2px;box-shadow:0 0 14px #3fe0a8}
.au-pad{position:absolute;left:-20%;right:-20%;bottom:-26%;height:30%;border-radius:50%;background:radial-gradient(closest-side,rgba(63,224,168,.55),rgba(63,224,168,.12) 60%,transparent);filter:blur(2px)}
.au-outs{list-style:none;margin:0;padding:0;position:absolute;right:0;top:0;width:33%;display:grid;gap:14px}
.au-o{display:flex;gap:10px;align-items:center;padding:12px 12px;border-radius:14px;background:rgba(14,28,40,.86);border:1px solid rgba(63,224,168,.45);box-shadow:0 0 20px -8px rgba(63,224,168,.7)}
.au-o i{display:grid;place-items:center;width:34px;height:34px;flex:none}.au-o i svg{width:30px;height:30px}.au-o.ml i svg{color:#c9a4ff}.au-o.crm i svg{color:#7fd9ff}
.au-o p{margin:0;flex:1;min-width:0}.au-o b{display:block;font-size:15px;color:#fff}.au-o span{font-size:12.5px;color:#b9c8c0}
.au-o em svg{width:22px;height:22px;color:#06251a;background:#3fe0a8;border-radius:50%;stroke-width:2.4}
.au-flow{list-style:none;margin:28px 0 0 auto;padding:14px 20px;width:min(100%,920px);display:grid;grid-template-columns:repeat(4,1fr);gap:16px;border-radius:16px;background:rgba(12,22,34,.78);border:1px solid rgba(255,255,255,.1);backdrop-filter:blur(4px)}
.au-flow li{display:flex;gap:10px;align-items:center;position:relative}.au-flow li+li::before{content:"→";position:absolute;left:-14px;color:#3fe0a8}
.au-flow svg{width:28px;height:28px;flex:none;color:#3fe0a8}.au-flow p{margin:0}.au-flow b{display:block;font-size:14px;color:#fff}.au-flow span{font-size:13px;color:#b9c8c0}
.au-cards{list-style:none;margin:36px 0 0;padding:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px}
.au-cards li{padding:20px 18px;border-radius:16px;background:linear-gradient(170deg,rgba(28,52,46,.75),rgba(12,22,30,.9));border:1px solid rgba(63,224,168,.4);box-shadow:inset 0 0 22px rgba(63,224,168,.06)}
.au-cards li.v{border-color:rgba(160,130,255,.45);background:linear-gradient(170deg,rgba(40,34,70,.75),rgba(12,18,30,.9))}
.au-cards svg{width:34px;height:34px;color:#3fe0a8}.au-cards li.v svg{color:#3fe0a8}
.au-cards h3{margin:12px 0 6px;font-size:18px;color:#fff}.au-cards p{margin:0;font-size:14.5px;line-height:1.5;color:#c9d6cf}
.au-how{margin-top:18px;display:grid;grid-template-columns:300px 1fr;gap:24px;align-items:center;padding:22px 26px;border-radius:18px;background:rgba(12,22,32,.85);border:1px solid rgba(255,255,255,.1)}
.au-how h2{margin:0 0 8px;font-size:26px;color:#fff}.au-how p{margin:0;font-size:15px;line-height:1.5;color:#c9d6cf}
.au-how ol{list-style:none;margin:0;padding:16px 18px;display:grid;grid-template-columns:repeat(4,1fr);gap:18px;border-radius:14px;border:1px solid rgba(255,255,255,.08)}
.au-how ol li{display:grid;grid-template-columns:auto auto;grid-template-rows:auto 1fr;gap:6px 10px;align-items:start;position:relative}
.au-how ol li+li::before{content:"→";position:absolute;left:-15px;top:30px;color:#3fe0a8}
.au-how ol em{grid-column:1;font-style:normal;display:grid;place-items:center;width:26px;height:26px;border-radius:50%;border:1.5px solid #3fe0a8;color:#3fe0a8;font-size:13px;font-weight:700;box-shadow:0 0 10px -2px #3fe0a8}
.au-how ol svg{grid-column:2;width:30px;height:30px;color:#3fe0a8}.au-how ol span{grid-column:1/3;font-size:14px;line-height:1.4;color:#dfe9e4}
@media (max-width:1180px){.au-in{grid-template-columns:1fr}.au-art{max-width:720px;width:100%}.au-cards{grid-template-columns:repeat(3,minmax(0,1fr))}.au-how{grid-template-columns:1fr}}
@media (max-width:760px){.au-art{height:auto;display:grid;gap:14px}.au-form,.au-outs,.au-cube{position:static;width:auto}.au-wires,.au-cube{display:none}
 .au-flow{grid-template-columns:1fr 1fr;margin-left:0}.au-flow li+li::before{display:none}.au-cards{grid-template-columns:1fr 1fr}.au-how ol{grid-template-columns:1fr 1fr}.au-how ol li+li::before{display:none}.au-txt h1{font-size:34px}}
@media (max-width:480px){.au-cards{grid-template-columns:1fr}.au-flow{grid-template-columns:1fr}.au-how ol{grid-template-columns:1fr}}
"""
