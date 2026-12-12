"""12.12.2026 (Ник, макет «Telegram-боты для бизнеса», светло-голубой, телефон с чатом бота):
верх /services/telegram-bots/ — телефон с тремя сообщениями (проверка сайта, новая заявка, запись), плашки Сайт/CRM/Сервер,
цифры бота мониторинга (около 1 000 человек, 1 500+ сайтов — те же, что в тексте услуги), 3 карточки и «Как мы работаем».
Ниже — текст из content/services/telegram-bots.md (prose_fx) и FAQ. Данные в телефоне — без настоящих имён и телефонов."""
import gen_pages as G
import svc_page as S
from svc_page import I, ic

I['users2'] = ic('<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 3.5 6"/>')
I['layers3'] = ic('<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>')
I['zap'] = ic('<path d="M13 3 5 14h6l-1 7 8-11h-6z"/>')
I['plane'] = ic('<path d="M21 4 3 11l6 2 2 6 3-4 5 4z"/><path d="m9 13 9-7"/>')
I['cal2'] = ic('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>')
I['bell2'] = ic('<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 21h4"/>')
I['bubble'] = ic('<path d="M4 5h16v11H8l-4 4z"/>')
I['nodes'] = ic('<circle cx="12" cy="5" r="2.2"/><circle cx="5" cy="19" r="2.2"/><circle cx="19" cy="19" r="2.2"/><path d="M12 7.2V12M12 12l-5.5 5M12 12l5.5 5"/>')
I['codeb'] = ic('<path d="m8 7-5 5 5 5M16 7l5 5-5 5"/>')
I['rocket'] = ic('<path d="M5 15c-1 2-1 4-1 4s2 0 4-1M9 15l-3-3c2-5 6-9 13-9 0 7-4 11-9 13z"/><circle cx="14.5" cy="9.5" r="1.6"/>')
I['win'] = ic('<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M6.5 6.5h.01M9 6.5h.01"/>')
I['dbs'] = ic('<ellipse cx="12" cy="6" rx="7" ry="2.6"/><path d="M5 6v12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V6M5 12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6"/>')
I['srv2'] = ic('<rect x="4" y="4" width="16" height="7" rx="1.5"/><rect x="4" y="13" width="16" height="7" rx="1.5"/><path d="M8 7.5h.01M8 16.5h.01"/>')
I['srch'] = ic('<circle cx="11" cy="11" r="6"/><path d="m20 20-4.5-4.5"/>')
I['note'] = ic('<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>')
I['okf'] = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="#22b35e"/><path d="m7.5 12.3 3 3 6-6" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TGL = '<svg class="tb-tgl" viewBox="0 0 24 24"><circle cx="12" cy="12" r="12" fill="#2aa3e0"/><path d="M17.6 7.3 5.8 11.8c-.8.3-.8.8 0 1l3 .9 1.1 3.5c.1.4.3.5.6.5s.4-.1.6-.3l1.5-1.4 3.1 2.3c.6.3 1 .2 1.1-.5l2-9.6c.2-.9-.3-1.3-1.2-1z" fill="#fff"/></svg>'
ARR = '<svg class="tb-ar" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

STATS = [('users2', '1 000', 'человек в боте'), ('layers3', '1 500+', 'сайтов на слежении'), ('zap', '24/7', 'мониторинг')]
MSGS = [('srch', 'Проверка сайта', 'site.ru — доступен<br>200 OK, 0,18 с', '14:02', True),
        ('note', 'Новая заявка', 'Страница: /kontakty/<br>Тема: заказ звонка', '14:10', False),
        ('cal2', 'Запись подтверждена', '12 декабря, 15:00<br>Консультация', '14:27', True)]
CARDS = [('plane', 'Боты для заявок', 'Приём обращений с сайта, проверка на спам, уведомления в Telegram и на почту, запись в журнал.'),
         ('cal2', 'Запись и поддержка клиентов', 'Онлайн-запись, выбор времени, подтверждение и напоминания, ответы на частые вопросы.'),
         ('bell2', 'Мониторинг и уведомления', 'Проверка доступности сайтов и серверов, контроль сервисов, сообщения о сбоях.')]
STEPS = [('bubble', 'Задача', 'Обсуждаем, что нужно автоматизировать.'), ('nodes', 'Сценарий', 'Проектируем логику, команды и интеграции.'),
         ('codeb', 'Разработка', 'Пишем бота, подключаем нужные сервисы и тестируем.'), ('rocket', 'Запуск', 'Запускаем, передаём инструкцию и сопровождаем.')]


def top(P):
    st = ''.join(f'<li>{I[i]}<p><b>{n}</b><span>{t}</span></p></li>' for i, n, t in STATS)
    msgs = ''.join(f'<li><i>{I[i]}</i><div><b>{t}</b><p>{d}</p></div>{I["okf"] if ok else ""}<time>{tm}</time></li>' for i, t, d, tm, ok in MSGS)
    cards = ''.join(f'<li><a href="#more"><i>{I[i]}</i><div><h3>{t}</h3><p>{d}</p></div>{ARR}</a></li>' for i, t, d in CARDS)
    steps = ''.join(f'<li><em>{n}</em><div><b>{I[i]}{t}</b><p>{d}</p></div></li>' for n, (i, t, d) in enumerate(STEPS, 1))
    return f'''<div class="sv tb">
<section class="tb-hero"><div class="sv-w tb-in">
  <div class="tb-txt">{G.crumb(P)}<h1>Telegram-боты для бизнеса {TGL}</h1>
  <p class="tb-lead">Заявки, запись, уведомления и сервисы, которые работают круглосуточно.</p>
  <p class="tb-sub">Разрабатываем и сопровождаем ботов. Свой бот мониторинга следит больше чем за 1 500 сайтами.</p>
  <ul class="tb-st">{st}</ul>
  <div class="tb-btns"><a class="tb-b1" href="#task">Заказать Telegram-бота <span aria-hidden="true">→</span></a><a class="tb-b2" href="#more">Примеры из работы</a></div></div>
  <div class="tb-art" aria-hidden="true">
    <i class="tb-glow"></i><i class="tb-base"></i>
    <svg class="tb-wires" viewBox="0 0 640 520" fill="none"><path d="M118 230c40 0 30 50 70 56"/><path d="M450 230c40 0 40-110 92-110"/><path d="M450 300c40 0 40 40 82 40"/></svg>
    <div class="tb-chip c1">{I["win"]}<b>Сайт</b></div><div class="tb-chip c2">{I["dbs"]}<b>CRM</b></div><div class="tb-chip c3">{I["srv2"]}<b>Сервер</b></div>
    <div class="tb-phone"><div class="tb-scr">
      <div class="tb-bar"><span>14:30</span><i></i></div>
      <div class="tb-head">{TGL}<p><b>REBORN LAB Bot</b><span>бот</span></p></div>
      <ul class="tb-msgs">{msgs}</ul>
      <div class="tb-inp"><span>Сообщение…</span></div></div></div>
  </div>
</div></section>
<section class="sv-sec tb-low"><div class="sv-w"><ul class="tb-cards">{cards}</ul>
<div class="tb-how"><div><h2>Как мы работаем</h2><p>От вашей задачи до готового бота, который работает на бизнес.</p></div><ol>{steps}</ol></div></div></section>
</div>
<span id="more"></span>'''


G.reg('services/telegram-bots', {'crumb': 'Telegram-боты', 'about': 'Telegram-ботами', 'art': '', 'blocks': [], 'h1': '', 'lead': '',
       'consult': ('Какую задачу <em>должен решать бот?</em>', 'Расскажите — предложим сценарий, нужные интеграции и оценим разработку.')})
S.TOPS['services/telegram-bots'] = top

CSS = r"""
/* ── Telegram-боты по макету (12.12) ── */
.tb-hero{position:relative;overflow:hidden;background:radial-gradient(60% 80% at 75% 40%,#dcebff 0,#eef5ff 45%,#f7faff 75%,#fbfcfe 100%);padding:22px 0 30px}
.tb-in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:30px;align-items:center}
.tb-txt h1{margin:18px 0 14px;font-size:clamp(38px,4.4vw,64px);line-height:1.04;letter-spacing:-.03em}
.tb-tgl{width:.8em;height:.8em;vertical-align:-.06em;filter:drop-shadow(0 8px 14px rgba(42,163,224,.35))}
.tb-lead{margin:0 0 14px;font-size:clamp(19px,1.6vw,24px);line-height:1.35;color:#3d4b5c;max-width:520px}
.tb-sub{margin:0 0 22px;font-size:17px;line-height:1.5;color:#3d4b5c;max-width:520px}
.tb-st{list-style:none;margin:0 0 26px;padding:0;display:flex;flex-wrap:wrap;gap:0}
.tb-st li{display:flex;gap:12px;align-items:center;padding:0 24px}.tb-st li:first-child{padding-left:0}.tb-st li+li{border-left:1px solid #d6e2f0}
.tb-st svg{width:34px;height:34px;color:#1a8bd6}.tb-st p{margin:0}.tb-st b{display:block;font-size:26px;line-height:1.1;letter-spacing:-.01em}.tb-st span{font-size:14.5px;color:#56657a}
.tb-btns{display:flex;gap:12px;flex-wrap:wrap}
.tb-b1,.tb-b2{display:inline-flex;align-items:center;gap:8px;padding:15px 26px;border-radius:12px;font-size:16.5px;font-weight:600;text-decoration:none}
.tb-b1{background:linear-gradient(180deg,#2aa3f0,#1681d6);color:#fff;box-shadow:0 14px 26px -14px rgba(22,129,214,.8)}.tb-b2{background:#fff;border:1px solid #d6e2f0;color:#16202c}
.tb-b1:hover{filter:brightness(1.06)}.tb-b2:hover{border-color:#1a8bd6}
.tb-art{position:relative;height:520px}
.tb-glow{position:absolute;left:10%;right:0;top:12%;bottom:10%;background:linear-gradient(135deg,rgba(150,195,255,.55),rgba(200,225,255,.2));clip-path:polygon(0 55%,60% 8%,100% 30%,100% 80%,45% 100%);filter:blur(2px)}
.tb-base{position:absolute;left:30%;width:48%;bottom:24px;height:90px;border-radius:18px;background:linear-gradient(180deg,#f3f8ff,#d9e7fb);transform:skewX(-14deg);box-shadow:0 30px 50px -30px rgba(40,90,170,.5)}
.tb-wires{position:absolute;inset:0;width:100%;height:100%;stroke:#4aa3e8;stroke-width:2}
.tb-phone{position:absolute;left:30%;top:6px;width:40%;max-width:300px;aspect-ratio:.52;border-radius:40px;padding:10px;background:linear-gradient(160deg,#e9f2ff,#b8d2f5);box-shadow:0 40px 60px -30px rgba(30,80,160,.6),inset 0 0 0 2px #fff;transform:rotate(4deg)}
.tb-scr{height:100%;border-radius:32px;background:#f2f6fb;overflow:hidden;display:flex;flex-direction:column}
.tb-bar{display:flex;justify-content:space-between;padding:12px 20px 4px;font-size:12px;font-weight:600}.tb-bar i{width:34px;height:9px;border-radius:3px;background:#16202c;opacity:.75}
.tb-head{display:flex;gap:10px;align-items:center;padding:8px 14px 10px;background:#fff;border-bottom:1px solid #e3eaf3}.tb-head .tb-tgl{width:30px;height:30px}.tb-head p{margin:0}.tb-head b{display:block;font-size:14px}.tb-head span{font-size:11.5px;color:#7a889a}
.tb-msgs{list-style:none;margin:0;padding:10px;display:grid;gap:9px;flex:1;align-content:start}
.tb-msgs li{position:relative;display:flex;gap:9px;padding:10px 10px 16px;border-radius:14px;background:#fff;box-shadow:0 6px 14px -10px rgba(30,60,120,.4)}
.tb-msgs i svg{width:22px;height:22px;color:#1a8bd6}.tb-msgs div{flex:1;min-width:0}.tb-msgs b{font-size:12.5px}.tb-msgs p{margin:3px 0 0;font-size:11.5px;line-height:1.35;color:#3d4b5c}
.tb-msgs li>svg{width:16px;height:16px;flex:none}.tb-msgs time{position:absolute;right:10px;bottom:4px;font-size:10px;color:#8a97a8}
.tb-inp{margin:0 10px 12px;padding:9px 14px;border-radius:20px;background:#fff;border:1px solid #e3eaf3;font-size:12px;color:#8a97a8}
.tb-chip{position:absolute;display:flex;flex-direction:column;align-items:center;gap:8px;padding:16px 18px;border-radius:18px;background:#fff;box-shadow:0 20px 34px -20px rgba(30,70,140,.45);min-width:96px}
.tb-chip svg{width:38px;height:38px;color:#1a8bd6}.tb-chip b{font-size:17px}
.tb-chip.c1{left:2%;top:190px}.tb-chip.c2{right:2%;top:50px}.tb-chip.c3{right:5%;top:280px}
.tb-low{padding-top:10px}
.tb-cards{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.tb-cards a{display:flex;gap:16px;padding:20px 20px;border-radius:16px;background:#fff;border:1px solid #dfe8f3;color:inherit;text-decoration:none;height:100%;box-sizing:border-box;transition:box-shadow .2s,transform .2s}
.tb-cards a:hover{transform:translateY(-2px);box-shadow:0 20px 34px -24px rgba(30,70,140,.5)}
.tb-cards i{display:grid;place-items:center;width:62px;height:62px;flex:none;border-radius:14px;background:#eaf3fe}.tb-cards i svg{width:32px;height:32px;color:#1a8bd6}
.tb-cards div{flex:1;min-width:0}.tb-cards h3{margin:4px 0 6px;font-size:19px}.tb-cards p{margin:0;font-size:15px;line-height:1.5;color:#3d4b5c}.tb-ar{width:22px;height:22px;flex:none;color:#1a8bd6}
.tb-how{margin-top:40px;display:grid;grid-template-columns:300px 1fr;gap:24px;align-items:center}
.tb-how h2{margin:0 0 8px;font-size:clamp(26px,2.4vw,34px)}.tb-how>div>p{margin:0;font-size:16px;line-height:1.5;color:#3d4b5c}
.tb-how ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px}
.tb-how ol li{position:relative;padding:18px 16px;border-radius:14px;background:#f4f8fd;border:1px solid #e3ebf5}
.tb-how ol li+li::before{content:"→";position:absolute;left:-17px;top:40%;color:#1a8bd6}
.tb-how em{position:absolute;left:-8px;top:-10px;display:grid;place-items:center;width:26px;height:26px;border-radius:50%;background:#1a8bd6;color:#fff;font-style:normal;font-size:13px;font-weight:700}
.tb-how b{display:flex;gap:8px;align-items:center;font-size:16px}.tb-how b svg{width:26px;height:26px;color:#1a8bd6}.tb-how ol p{margin:8px 0 0;font-size:14px;line-height:1.45;color:#3d4b5c}
@media (max-width:1180px){.tb-in{grid-template-columns:1fr}.tb-art{max-width:640px;width:100%;margin:0 auto}.tb-how{grid-template-columns:1fr}.tb-cards{grid-template-columns:1fr}}
@media (max-width:760px){.tb-art{height:470px}.tb-phone{left:18%;width:64%}.tb-chip{display:none}.tb-wires{display:none}.tb-how ol{grid-template-columns:1fr 1fr}.tb-how ol li+li::before{display:none}
 .tb-st li{padding:0 14px}.tb-st b{font-size:21px}.tb-txt h1{font-size:38px}}
@media (max-width:480px){.tb-how ol{grid-template-columns:1fr}.tb-st{gap:12px}.tb-st li{padding:0;border:0!important}.tb-art{height:440px}.tb-phone{left:12%;width:76%}}
"""
