"""12.12.2026 (Ник, макет «Сайт должен работать. Везде.», тёплый светлый, окно браузера: слева трещины и загрузка, справа целое):
верх /services/site-fix/ — сцена на CSS/SVG (без сгенерированных картинок), 3 карточки и «Как работаем».
Ниже — текст из content/services/site-fix.md (prose_fx) и FAQ."""
import gen_pages as G
import svc_page as S
from svc_page import I, ic

I['signal'] = ic('<circle cx="12" cy="12" r="1.6"/><path d="M8.5 8.5a5 5 0 0 0 0 7M15.5 8.5a5 5 0 0 1 0 7M5.5 5.5a9.2 9.2 0 0 0 0 13M18.5 5.5a9.2 9.2 0 0 1 0 13"/>')
I['gauge'] = ic('<path d="M4 17a8 8 0 1 1 16 0"/><path d="m12 15 4-5"/><circle cx="12" cy="15" r="1.2"/>')
I['stack2'] = ic('<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/><path d="m3 10.5 9 5 9-5" opacity=".6"/>')
ARR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CARDS = [('signal', 'Доступность', 'Проверяем, открывается ли сайт в России и у разных провайдеров.'),
         ('gauge', 'Скорость', 'Находим, что тормозит сайт, и ускоряем загрузку страниц.'),
         ('stack2', 'Документы и данные', '152-ФЗ, согласие на cookie, корректная передача данных во внешние сервисы.')]
STEPS = [('Проверяем', 'Доступность, скорость, настройки и сервисы.'), ('Находим причину', 'Разбираем ошибки и узкие места по факту, а не на глаз.'),
         ('Исправляем', 'Настраиваем, оптимизируем и устраняем проблемы.'), ('Проверяем снова', 'Убеждаемся, что всё работает стабильно и без ошибок.')]
CRACKS = ('<svg class="fx-cr" viewBox="0 0 300 300" fill="none" preserveAspectRatio="none"><g stroke="#e9c46a" stroke-width="2.2" stroke-linecap="round" filter="url(#fxg)">'
          '<path d="M300 0 250 60 268 120 220 170 245 230 205 300"/><path d="M250 60 170 40 110 90 40 70 0 110"/><path d="M268 120 190 130 140 190 60 175 0 220"/>'
          '<path d="M220 170 170 250 90 260 30 300"/><path d="M110 90 125 150 140 190"/></g>'
          '<defs><filter id="fxg"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs></svg>')


def top(P):
    cards = ''.join(f'<li>{I[i]}<div><h3>{t}</h3><p>{d}</p></div></li>' for i, t, d in CARDS)
    steps = ''.join(f'<li class="{"ok" if n == 4 else ""}"><em>{n}</em><b>{t}</b><p>{d}</p></li>' for n, (t, d) in enumerate(STEPS, 1))
    spin = ''.join(f'<i style="transform:rotate({k * 30}deg);opacity:{.25 + k * .06:.2f}"></i>' for k in range(12))
    return f'''<div class="sv fxp">
<section class="fx-hero"><div class="sv-w fx-in">
  <div class="fx-txt">{G.crumb(P)}<h1>Сайт должен работать. <em>Везде.</em></h1>
  <p class="fx-lead">Проверяем и приводим в порядок: доступность в России, скорость, 152-ФЗ, согласие на cookie и работу внешних сервисов.</p>
  <a class="fx-b1" href="#task">Проверить сайт {ARR}</a></div>
  <div class="fx-art" aria-hidden="true"><i class="fx-arch"></i><i class="fx-sun"></i>
    <div class="fx-win"><div class="fx-bar"><i></i><i></i><i></i><span></span></div>
      <div class="fx-body"><div class="fx-bad">{CRACKS}<div class="fx-spin">{spin}</div><i class="fx-sh s1"></i><i class="fx-sh s2"></i><i class="fx-sh s3"></i></div>
      <div class="fx-good"><div class="fx-pic"><svg viewBox="0 0 200 110" preserveAspectRatio="none"><path d="M0 110V70l40-30 30 22 45-45 40 35 45-20v78z" fill="#7f97b3"/><path d="M0 110V85l50-20 40 18 50-28 60 25v30z" fill="#5b7594"/></svg></div>
        <i class="fx-l w1"></i><i class="fx-l w2"></i><i class="fx-l w3"></i><b class="fx-ok">{I["check"]}</b></div></div></div>
    <div class="fx-stone"><span>РАБОТАЕТ ВЕЗДЕ</span></div>
  </div>
</div></section>
<section class="sv-sec fx-low"><div class="sv-w"><ul class="fx-cards">{cards}</ul>
<div class="fx-how"><div><h2>Как работаем</h2><p>От проверки до стабильной работы.</p></div><ol>{steps}</ol></div></div></section>
</div>
<span id="more"></span>'''


G.reg('services/site-fix', {'crumb': 'Привести сайт в порядок', 'about': 'исправлением сайта', 'art': '', 'blocks': [], 'h1': '', 'lead': '',
       'consult': ('Сайт тормозит <em>или открывается не у всех?</em>', 'Пришлите адрес и опишите, что происходит, — проверим и предложим план исправлений.')})
S.TOPS['services/site-fix'] = top

CSS = r"""
/* ── «Сайт должен работать. Везде.» по макету (12.12) ── */
.fx-hero{background:radial-gradient(60% 80% at 70% 30%,#fbf6ee 0,#f6f0e6 55%,#f3efe8 100%);padding:22px 0 26px;overflow:hidden}
.fx-in{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:20px;align-items:center}
.fx-txt h1{margin:26px 0 18px;font-size:clamp(40px,4.6vw,68px);line-height:1.04;letter-spacing:-.03em}
.fx-txt h1 em{color:#1f8a3c}
.fx-lead{margin:0 0 30px;font-size:clamp(18px,1.45vw,21px);line-height:1.45;color:#4a4f4a;max-width:540px}
.fx-b1{display:inline-flex;align-items:center;gap:10px;padding:16px 32px;border-radius:999px;background:linear-gradient(180deg,#25a04a,#1a7f37);color:#fff;font-weight:600;font-size:18px;text-decoration:none;box-shadow:0 16px 28px -14px rgba(26,127,55,.8)}
.fx-b1 svg{width:20px;height:20px}.fx-b1:hover{filter:brightness(1.06)}
.fx-art{position:relative;height:440px}
.fx-arch{position:absolute;left:14%;top:0;width:58%;height:96%;border-radius:50% 50% 0 0/38% 38% 0 0;background:linear-gradient(180deg,#efe3cf,#e8dcc6);border:2px solid #d8c08c;opacity:.75}
.fx-sun{position:absolute;right:4%;top:-10%;width:50%;height:70%;background:radial-gradient(closest-side,rgba(255,236,200,.9),transparent);pointer-events:none}
.fx-win{position:absolute;left:8%;right:2%;top:40px;height:300px;border-radius:18px;background:rgba(255,255,255,.72);border:1px solid rgba(255,255,255,.9);box-shadow:0 40px 60px -30px rgba(80,60,30,.45),inset 0 0 0 1px rgba(210,200,180,.4);backdrop-filter:blur(6px);transform:perspective(1200px) rotateY(-8deg);overflow:hidden}
.fx-bar{display:flex;gap:7px;align-items:center;padding:12px 16px;border-bottom:1px solid #ece6da}.fx-bar i{width:11px;height:11px;border-radius:50%;background:#ef5b4b}.fx-bar i:nth-child(2){background:#f2b53a}.fx-bar i:nth-child(3){background:#3cba54}
.fx-bar span{flex:1;height:14px;margin-left:12px;border-radius:7px;background:#f0ebe1}
.fx-body{position:relative;display:grid;grid-template-columns:42% 58%;height:calc(100% - 40px)}
.fx-bad{position:relative;background:linear-gradient(135deg,rgba(225,232,240,.7),rgba(245,247,250,.4));overflow:hidden}
.fx-cr{position:absolute;inset:0;width:100%;height:100%}
.fx-spin{position:absolute;left:50%;top:45%;width:46px;height:46px;transform:translate(-50%,-50%);animation:fx-r 1.2s steps(12) infinite}
.fx-spin i{position:absolute;left:21px;top:0;width:4px;height:13px;border-radius:2px;background:#2b2f2c;transform-origin:2px 23px}
@keyframes fx-r{to{transform:translate(-50%,-50%) rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.fx-spin{animation:none}}
.fx-sh{position:absolute;left:-6%;height:12px;border-radius:2px;background:linear-gradient(90deg,rgba(180,200,225,.9),rgba(255,255,255,.4));box-shadow:0 0 10px rgba(160,190,230,.6)}
.fx-sh.s1{top:30%;width:40%}.fx-sh.s2{top:58%;width:52%}.fx-sh.s3{top:78%;width:34%}
.fx-good{position:relative;padding:18px 18px;display:grid;gap:10px;align-content:start}
.fx-pic{height:120px;border-radius:10px;overflow:hidden;background:linear-gradient(180deg,#c9d8ea,#eef3f8)}.fx-pic svg{width:100%;height:100%;display:block}
.fx-l{display:block;height:10px;border-radius:5px;background:#e5e1d8}.fx-l.w1{width:70%}.fx-l.w2{width:88%}.fx-l.w3{width:54%}
.fx-ok{position:absolute;right:14px;top:10px;display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:#1f8a3c;box-shadow:0 0 0 5px rgba(255,255,255,.85),0 8px 16px -6px rgba(31,138,60,.6)}.fx-ok svg{width:24px;height:24px;color:#fff}
.fx-stone{position:absolute;left:20%;right:8%;bottom:10px;height:74px;border-radius:12px;background:linear-gradient(180deg,#efe7da,#d9ccb6);box-shadow:0 26px 40px -24px rgba(80,60,30,.6);display:grid;place-items:center}
.fx-stone span{padding:8px 22px;border-radius:4px;background:linear-gradient(180deg,#d8b674,#b08a45);color:#3b2a10;font-size:12.5px;letter-spacing:.28em;font-weight:600;box-shadow:inset 0 1px 0 rgba(255,255,255,.5)}
.fx-low{padding-top:16px}
.fx-cards{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.fx-cards li{display:flex;gap:20px;align-items:center;padding:24px 24px;border-radius:16px;background:rgba(255,255,255,.8);border:1px solid #ece6da;box-shadow:0 16px 30px -24px rgba(80,60,30,.45)}
.fx-cards svg{width:52px;height:52px;flex:none;color:#2b2f2c;padding-right:20px;border-right:1px solid #ece6da;box-sizing:content-box}.fx-cards li:nth-child(2) svg{color:#1f8a3c}.fx-cards li:nth-child(3) svg{color:#1f8a3c}
.fx-cards h3{margin:0 0 6px;font-size:22px}.fx-cards p{margin:0;font-size:15px;line-height:1.5;color:#4a4f4a}
.fx-how{margin-top:46px;display:grid;grid-template-columns:300px 1fr;gap:30px;align-items:start}
.fx-how>div{padding-right:28px;border-right:1px solid #e3ddd0}.fx-how h2{margin:0 0 10px;font-size:clamp(28px,2.6vw,36px)}.fx-how>div>p{margin:0;font-size:16px;color:#4a4f4a}
.fx-how ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:30px}
.fx-how li{position:relative;display:grid;grid-template-columns:auto 1fr;gap:4px 14px}.fx-how li+li::before{content:"→";position:absolute;left:-24px;top:10px;font-size:20px}
.fx-how em{grid-row:1/3;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#ece6da;font-style:normal;font-weight:600}.fx-how li.ok em{background:#3cba54;color:#fff}
.fx-how b{font-size:18px}.fx-how li p{margin:0;font-size:14.5px;line-height:1.5;color:#4a4f4a}
@media (max-width:1180px){.fx-in{grid-template-columns:1fr}.fx-art{max-width:720px;width:100%;margin:0 auto}.fx-cards{grid-template-columns:1fr}.fx-how{grid-template-columns:1fr}.fx-how>div{border:0;padding:0}}
@media (max-width:700px){.fx-art{height:330px}.fx-win{height:215px;left:2%;right:2%;transform:none}.fx-pic{height:80px}.fx-arch{display:none}.fx-stone{left:10%;right:10%;height:56px}
 .fx-how ol{grid-template-columns:1fr 1fr}.fx-how li+li::before{display:none}.fx-txt h1{font-size:40px}}
@media (max-width:440px){.fx-how ol{grid-template-columns:1fr}.fx-cards li{padding:18px}.fx-cards svg{width:40px;height:40px;padding-right:14px}}
"""
