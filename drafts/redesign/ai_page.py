"""12.12.2026 (Ник, макет «ИИ, который знает, что ему можно», светлый, стеклянная сфера):
верх /services/ai/ — сфера (CSS-градиенты, без картинок) и четыре источника: материалы, каталог, проверка сайта, человек;
3 карточки и «Как мы запускаем ИИ-помощника». Ниже — текст из content/services/ai.md (prose_fx) и FAQ."""
import gen_pages as G
import svc_page as S
from svc_page import I, ic

I['doc2'] = ic('<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>')
I['stack'] = ic('<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/><path d="m3 10.5 9 5 9-5" opacity=".6"/>')
I['lens'] = ic('<circle cx="10" cy="10" r="6"/><path d="m20 20-5.5-5.5"/>')
I['person'] = ic('<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>')
I['book'] = ic('<path d="M3 5.5C6 4 9 4 12 6c3-2 6-2 9-.5V19c-3-1.5-6-1.5-9 .5-3-2-6-2-9-.5z"/><path d="M12 6v13.5"/>')
ARR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

NODES = [('doc2', 'Материалы<br>компании', 'n1'), ('stack', 'Каталог', 'n2'), ('lens', 'Проверка<br>сайта', 'n3'), ('person', 'Человек', 'n4')]
CARDS = [('book', 'Ответы по вашим материалам', 'Сайт, документы, инструкции, база знаний — без выдуманных фактов и цен.'),
         ('stack', 'Поиск по каталогу', 'Подбор товаров и оборудования даже в большом каталоге на десятки тысяч позиций.'),
         ('person', 'Передача человеку', 'Если вопрос сложный, ИИ собирает суть обращения и передаёт её сотруднику.')]
STEPS = [('Материалы', 'Изучаем ваши документы, каталог, ответы на вопросы и правила работы.'),
         ('Инструменты', 'Подключаем проверку сайта, поиск по каталогу и другие нужные источники.'),
         ('Проверка', 'Настраиваем ограничения, убираем лишние данные (телефоны, почту) и тестируем.'),
         ('Запуск', 'Размещаем на сайте, следим за работой и улучшаем по результатам.')]


def top(P):
    nodes = ''.join(f'<div class="ai-n {c}">{I[i]}<b>{t}</b></div>' for i, t, c in NODES)
    cards = ''.join(f'<li>{I[i]}<div><h3>{t}</h3><p>{d}</p></div></li>' for i, t, d in CARDS)
    steps = ''.join(f'<li><em>{n}</em><b>{t}</b><p>{d}</p></li>' for n, (t, d) in enumerate(STEPS, 1))
    return f'''<div class="sv aix">
<section class="ai-hero"><div class="sv-w ai-in">
  <div class="ai-txt">{G.crumb(P)}<h1>ИИ, который знает, <em>что ему можно</em></h1>
  <p class="ai-lead">Помощники для сайта, каталога и документов. С проверкой ответов и передачей сложных вопросов человеку.</p>
  <a class="ai-b1" href="#task">Обсудить задачу {ARR}</a></div>
  <div class="ai-art" aria-hidden="true">
    <svg class="ai-wires" viewBox="0 0 640 400" fill="none"><path d="M200 90C250 90 250 150 290 170"/><path d="M180 255C240 255 250 220 290 215"/><path d="M450 90C410 90 400 150 365 170"/><path d="M470 255C410 255 400 220 365 215"/></svg>
    <div class="ai-orb"><i class="ai-wave"></i><i class="ai-hl"></i></div><i class="ai-shadow"></i>
    {nodes}
  </div>
</div></section>
<section class="sv-sec ai-low"><div class="sv-w"><ul class="ai-cards">{cards}</ul>
<div class="ai-how"><div><h2>Как мы запускаем ИИ-помощника</h2><p>От ваших материалов и задач до готового решения на сайте.</p></div><ol>{steps}</ol></div></div></section>
</div>
<span id="more"></span>'''


G.reg('services/ai', {'crumb': 'ИИ-помощники', 'about': 'ИИ-помощниками', 'art': '', 'blocks': [], 'h1': '', 'lead': '',
       'consult': ('Где ИИ <em>правда сэкономит время?</em>', 'Расскажите о задаче — скажем, нужна ли нейросеть или хватит обычного программирования.')})
S.TOPS['services/ai'] = top

CSS = r"""
/* ── ИИ-помощники по макету (12.12) ── */
.ai-hero{background:radial-gradient(50% 70% at 70% 45%,#eef3f8 0,#f7f8f9 60%,#fafafa 100%);padding:22px 0 20px}
.ai-in{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:24px;align-items:center}
.ai-txt h1{margin:26px 0 20px;font-size:clamp(38px,4.3vw,62px);line-height:1.06;letter-spacing:-.03em}
.ai-txt h1 em{font-style:normal}
.ai-lead{margin:0 0 30px;font-size:clamp(18px,1.5vw,22px);line-height:1.45;color:#3f4a45;max-width:540px}
.ai-b1{display:inline-flex;align-items:center;gap:10px;padding:16px 30px;border-radius:12px;background:linear-gradient(180deg,#22c55e,#16a34a);color:#fff;font-weight:600;font-size:17px;text-decoration:none;box-shadow:0 16px 28px -14px rgba(22,163,74,.8)}
.ai-b1 svg{width:20px;height:20px}.ai-b1:hover{filter:brightness(1.06)}
.ai-art{position:relative;height:400px}
.ai-wires{position:absolute;inset:0;width:100%;height:100%;stroke:#9ccff3;stroke-width:2;filter:drop-shadow(0 0 4px #9ccff3)}
.ai-orb{position:absolute;left:50%;top:44%;width:min(46%,300px);aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;overflow:hidden;
 background:radial-gradient(circle at 32% 28%,rgba(255,255,255,.95) 0,rgba(255,255,255,.35) 18%,transparent 34%),radial-gradient(circle at 70% 78%,rgba(255,220,180,.55) 0,transparent 30%),radial-gradient(circle at 50% 50%,rgba(225,236,248,.25) 0,rgba(170,200,232,.55) 70%,rgba(120,160,210,.85) 100%);
 box-shadow:inset -18px -26px 50px rgba(90,130,190,.35),inset 14px 18px 40px rgba(255,255,255,.8),0 40px 60px -30px rgba(60,100,160,.45)}
.ai-wave{position:absolute;left:-10%;right:-10%;top:42%;height:40%;border-radius:50%;border-top:10px solid rgba(255,255,255,.8);transform:rotate(-14deg);filter:blur(3px);animation:ai-w 7s ease-in-out infinite}
.ai-hl{position:absolute;left:18%;top:12%;width:30%;height:16%;border-radius:50%;background:rgba(255,255,255,.9);filter:blur(6px)}
@keyframes ai-w{50%{transform:rotate(-4deg) translateY(-6%)}}
@media (prefers-reduced-motion:reduce){.ai-wave{animation:none}}
.ai-shadow{position:absolute;left:50%;top:82%;width:34%;height:30px;transform:translateX(-50%);border-radius:50%;background:radial-gradient(closest-side,rgba(255,190,120,.45),rgba(150,180,220,.2) 60%,transparent)}
.ai-n{position:absolute;display:flex;gap:14px;align-items:center;padding:20px 24px;border-radius:18px;background:#fff;box-shadow:0 20px 40px -24px rgba(30,50,80,.35);font-size:16px;line-height:1.25}
.ai-n svg{width:34px;height:34px;color:#16201a;flex:none}
.ai-n.n1{left:2%;top:40px}.ai-n.n2{right:0;top:40px}.ai-n.n3{left:0;top:215px}.ai-n.n4{right:0;top:215px}
.ai-low{padding-top:16px}
.ai-cards{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.ai-cards li{display:flex;gap:18px;padding:24px 22px;border-radius:16px;background:#fff;border:1px solid #e8ebe9;box-shadow:0 14px 28px -24px rgba(20,40,30,.4)}
.ai-cards svg{width:38px;height:38px;flex:none;color:#16201a}.ai-cards h3{margin:0 0 6px;font-size:19px}.ai-cards p{margin:0;font-size:15px;line-height:1.5;color:#4a5650}
.ai-how{margin-top:46px;display:grid;grid-template-columns:330px 1fr;gap:30px;align-items:start}
.ai-how>div{padding-right:28px;border-right:1px solid #e3e7e5}.ai-how h2{margin:0 0 12px;font-size:clamp(26px,2.4vw,34px);line-height:1.15}.ai-how>div>p{margin:0;font-size:16px;line-height:1.5;color:#4a5650}
.ai-how ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:30px}
.ai-how li{position:relative}.ai-how li+li::before{content:"→";position:absolute;left:-24px;top:46px;font-size:20px;color:#16201a}
.ai-how em{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#eef0ef;font-style:normal;font-weight:600;margin-bottom:10px}
.ai-how b{display:block;font-size:19px;margin-bottom:6px}.ai-how li p{margin:0;font-size:15px;line-height:1.5;color:#4a5650}
@media (max-width:1180px){.ai-in{grid-template-columns:1fr}.ai-art{max-width:760px;width:100%;margin:0 auto}.ai-orb{width:min(36%,260px)}.ai-cards{grid-template-columns:1fr}.ai-how{grid-template-columns:1fr}.ai-how>div{border:0;padding:0}}
@media (max-width:700px){.ai-art{height:auto;display:grid;grid-template-columns:1fr 1fr;gap:12px;padding-top:250px}.ai-n{position:static;padding:14px}.ai-n svg{width:26px;height:26px}.ai-wires{display:none}
 .ai-orb{top:120px;width:220px}.ai-shadow{top:225px}.ai-how ol{grid-template-columns:1fr 1fr}.ai-how li+li::before{display:none}.ai-txt h1{font-size:38px}}
@media (max-width:440px){.ai-how ol{grid-template-columns:1fr}.ai-n{font-size:14.5px}}
"""
