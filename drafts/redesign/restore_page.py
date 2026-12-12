"""12.12.2026 (Ник, макет «Вернём сайт, даже если копии нет», тёплый светлый: старые выцветшие страницы → зелёная лента →
восстановленное окно site.ru, книги «Веб-архив / Копии / Выгрузки», лупа). Сцена на CSS/SVG, без сгенерированных картинок.
Ниже — текст из content/services/site-restore.md (prose_fx) и FAQ."""
import gen_pages as G
import svc_page as S
from svc_page import I, ic

I['museum'] = ic('<path d="M3 9 12 4l9 5M4 9h16M5 9v9M9 9v9M15 9v9M19 9v9M3 20h18"/>')
I['dbr'] = ic('<ellipse cx="12" cy="6" rx="7" ry="2.6"/><path d="M5 6v12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V6M5 12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6"/>')
I['stk'] = ic('<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/><path d="m3 10.5 9 5 9-5" opacity=".6"/>')
I['srch2'] = ic('<circle cx="10" cy="10" r="6"/><path d="m20 20-5.5-5.5"/>')
I['okr'] = ic('<circle cx="12" cy="12" r="9"/><path d="m8 12.3 2.7 2.7L16 9.5"/>')
I['rkt'] = ic('<path d="M5 15c-1 2-1 4-1 4s2 0 4-1M9 15l-3-3c2-5 6-9 13-9 0 7-4 11-9 13z"/><circle cx="14.5" cy="9.5" r="1.6"/>')
I['warn2'] = ic('<path d="M12 4 2.5 20h19z"/><path d="M12 10v4.5M12 17.5h.01"/>')
ARR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CARDS = [('museum', 'Веб-архив — страницы и картинки', 'Находим сохранённые версии сайта и восстанавливаем содержимое.'),
         ('dbr', 'Резервная копия — база и файлы', 'Восстанавливаем сайт из ваших копий: файлы, база данных, настройки.'),
         ('stk', 'Каталог — выгрузки 1С и YML', 'Возвращаем товары, описания и структуру каталога из выгрузок.')]
STEPS = [('srch2', 'Оценка', 'Проверяем, что сохранилось: веб-архив, копии, выгрузки.'), ('stk', 'Сборка', 'Восстанавливаем сайт, содержимое, структуру и данные.'),
         ('okr', 'Проверка', 'Тестируем работу сайта: страницы, формы, каталог.'), ('rkt', 'Запуск', 'Возвращаем сайт в работу и следим за результатом.')]
BOOKS = [('museum', 'Веб-архив', 'b1'), ('dbr', 'Копии', 'b2'), ('stk', 'Выгрузки', 'b3')]


def _old(cls, extra=''):
    return f'<div class="rs-old {cls}"><div class="rs-ob"><i></i><i></i><i></i><span></span></div><div class="rs-oc">{extra}<b></b><b></b><b class="s"></b></div></div>'


def top(P):
    cards = ''.join(f'<li>{I[i]}<div><h3>{t}</h3><p>{d}</p></div></li>' for i, t, d in CARDS)
    steps = ''.join(f'<li><em>{n}</em><div><b>{I[i]}{t}</b><p>{d}</p></div></li>' for n, (i, t, d) in enumerate(STEPS, 1))
    books = ''.join(f'<li class="{c}">{I[i]}<span>{t}</span></li>' for i, t, c in BOOKS)
    gear = '<svg class="rs-gear" viewBox="0 0 40 40"><circle cx="20" cy="20" r="9" fill="none" stroke="currentColor" stroke-width="5" stroke-dasharray="5 3.4"/><circle cx="20" cy="20" r="4" fill="currentColor"/></svg>'
    tiles = ''.join(f'<i style="left:{x}%;top:{y}%;opacity:{o}"></i>' for x, y, o in
                    ((4, 20, .5), (14, 34, .7), (8, 52, .4), (22, 46, .8), (30, 28, .6), (36, 58, .5), (44, 40, .7), (50, 22, .4), (18, 66, .35), (40, 72, .3)))
    return f'''<div class="sv rsx">
<section class="rs-hero"><div class="sv-w rs-in">
  <div class="rs-txt">{G.crumb(P)}<h1>Вернём сайт, даже если <em>копии нет</em></h1>
  <p class="rs-lead">Восстанавливаем из веб-архива, резервных копий и выгрузок. Сохраняем адреса, тексты и структуру.</p>
  <a class="rs-b1" href="#task">Проверить, что сохранилось {ARR}</a></div>
  <div class="rs-art" aria-hidden="true"><i class="rs-arch"></i>
    {_old("o1")}{_old("o2", gear)}{_old("o3")}
    <div class="rs-warn">{I["warn2"]}<span>Сайт недоступен</span></div>
    <div class="rs-tiles">{tiles}</div>
    <svg class="rs-rib" viewBox="0 0 600 300" fill="none"><path d="M40 250C180 250 220 120 330 110S470 60 560 40" stroke="url(#rsg)" stroke-width="7" stroke-linecap="round"/>
      <defs><linearGradient id="rsg" x1="0" x2="1"><stop offset="0" stop-color="#5fd38a" stop-opacity="0"/><stop offset=".4" stop-color="#3cc874"/><stop offset="1" stop-color="#bff5d4"/></linearGradient></defs></svg>
    <div class="rs-new"><div class="rs-nb"><i></i><i></i><i></i><span>🔒 site.ru</span></div>
      <div class="rs-nh"><b>Ваш сайт<br>восстановлен</b></div><div class="rs-nr"><i></i><i></i><i></i></div><em class="rs-ok">{I["check"]}</em></div>
    <div class="rs-lens"></div>
    <ul class="rs-books">{books}</ul>
  </div>
</div></section>
<section class="sv-sec rs-low"><div class="sv-w"><ul class="rs-cards">{cards}</ul>
<div class="rs-how"><h2>Как мы восстанавливаем сайт</h2><ol>{steps}</ol></div></div></section>
</div>
<span id="more"></span>'''


G.reg('services/site-restore', {'crumb': 'Восстановление сайта', 'about': 'восстановлением сайтов', 'art': '', 'blocks': [], 'h1': '', 'lead': '',
       'consult': ('Сайт пропал? <em>Проверим, что можно вернуть</em>', 'Пришлите старый адрес и всё, что осталось: архив файлов, выгрузку каталога, старую копию базы.')})
S.TOPS['services/site-restore'] = top

CSS = r"""
/* ── «Вернём сайт, даже если копии нет» по макету (12.12) ── */
.rs-hero{background:radial-gradient(70% 90% at 75% 30%,#fbf5ea 0,#f6efe2 55%,#f3eee6 100%);padding:22px 0 24px;overflow:hidden}
.rs-in{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:20px;align-items:center}
.rs-txt h1{margin:26px 0 18px;font-size:clamp(40px,4.6vw,68px);line-height:1.04;letter-spacing:-.03em}.rs-txt h1 em{color:#1f8a3c}
.rs-lead{margin:0 0 30px;font-size:clamp(18px,1.45vw,21px);line-height:1.45;color:#4a4f4a;max-width:500px}
.rs-b1{display:inline-flex;align-items:center;gap:10px;padding:16px 30px;border-radius:14px;background:linear-gradient(180deg,#25a04a,#1a7f37);color:#fff;font-weight:600;font-size:17px;text-decoration:none;box-shadow:0 16px 28px -14px rgba(26,127,55,.8)}
.rs-b1 svg{width:20px;height:20px}.rs-b1:hover{filter:brightness(1.06)}
.rs-art{position:relative;height:460px}
.rs-arch{position:absolute;left:16%;top:-4%;width:46%;height:80%;border-radius:50% 50% 0 0/40% 40% 0 0;border:22px solid #e6dccb;border-bottom:0;opacity:.8}
.rs-old{position:absolute;width:30%;border-radius:6px;background:#efe9de;box-shadow:0 14px 26px -16px rgba(80,60,30,.55);filter:sepia(.35) grayscale(.6);transform:rotate(-4deg)}
.rs-old.o1{left:4%;top:30px}.rs-old.o2{left:2%;top:150px;transform:rotate(3deg)}.rs-old.o3{left:8%;top:290px;transform:rotate(-2deg)}
.rs-ob{display:flex;gap:4px;align-items:center;padding:6px 8px;border-bottom:1px solid #ddd3c2}.rs-ob i{width:6px;height:6px;border-radius:50%;background:#b9ab95}.rs-ob span{flex:1;height:6px;margin-left:6px;border-radius:3px;background:#ddd3c2}
.rs-oc{position:relative;padding:10px 10px 12px;display:grid;gap:6px}.rs-oc b{display:block;height:7px;border-radius:3px;background:#d7ccba}.rs-oc b.s{width:60%}
.rs-gear{width:38px;height:38px;color:#6f6556;justify-self:end;margin-bottom:-6px}
.rs-warn{position:absolute;left:5%;top:118px;display:flex;gap:8px;align-items:center;padding:8px 14px;border-radius:6px;background:#f3ede2;box-shadow:0 10px 20px -12px rgba(80,60,30,.6);font-size:14px;color:#3b3328;transform:rotate(-3deg);z-index:2}
.rs-warn svg{width:20px;height:20px}
.rs-tiles{position:absolute;left:24%;top:60px;width:26%;height:300px}.rs-tiles i{position:absolute;width:26px;height:26px;border-radius:3px;background:linear-gradient(135deg,#dfe8de,#9fcfb0);box-shadow:0 0 8px rgba(80,200,130,.25)}
.rs-rib{position:absolute;left:14%;top:30px;width:62%;height:330px;filter:drop-shadow(0 0 8px rgba(80,210,130,.8))}
.rs-new{position:absolute;right:1%;top:0;width:47%;border-radius:16px;background:rgba(255,255,255,.88);border:1px solid #fff;box-shadow:0 40px 60px -30px rgba(60,60,40,.45);transform:perspective(1200px) rotateY(-10deg) rotate(-3deg);overflow:hidden}
.rs-nb{display:flex;gap:6px;align-items:center;padding:10px 14px;border-bottom:1px solid #eee7da}.rs-nb i{width:10px;height:10px;border-radius:50%;background:#ef5b4b}.rs-nb i:nth-child(2){background:#f2b53a}.rs-nb i:nth-child(3){background:#3cba54}
.rs-nb span{margin-left:10px;padding:3px 12px;border-radius:12px;background:#f3efe7;font-size:12.5px;color:#3b3328}
.rs-nh{margin:12px;height:130px;border-radius:10px;background:linear-gradient(160deg,#5f7f73,#2f4b48 60%,#1d3533);display:flex;align-items:center;justify-content:center;text-align:center}
.rs-nh b{color:#fff;font-size:22px;font-style:italic;line-height:1.15;transform:rotate(-4deg)}
.rs-nr{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;padding:0 12px 16px}.rs-nr i{height:46px;border-radius:8px;background:#e9e4da}.rs-nr i:nth-child(2){background:#c9d2cf}
.rs-ok{position:absolute;right:12px;top:44px;display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:#1f8a3c;box-shadow:0 0 0 5px rgba(255,255,255,.9)}.rs-ok svg{width:24px;height:24px;color:#fff}
.rs-lens{position:absolute;left:44%;top:300px;width:78px;height:78px;border-radius:50%;border:7px solid #b8893f;background:radial-gradient(circle at 35% 35%,rgba(255,255,255,.9),rgba(200,225,240,.35));box-shadow:0 14px 24px -12px rgba(80,60,30,.6)}
.rs-lens::after{content:"";position:absolute;left:66px;top:66px;width:62px;height:14px;border-radius:7px;background:linear-gradient(180deg,#6b4423,#3f2612);transform:rotate(38deg);transform-origin:0 50%}
.rs-books{list-style:none;margin:0;padding:0;position:absolute;right:0;bottom:-6px;width:36%;display:grid;gap:4px}
.rs-books li{display:flex;gap:12px;align-items:center;padding:12px 18px;border-radius:6px;background:linear-gradient(180deg,#2f5b3c,#1f4229);color:#f0dca8;font-family:Georgia,'Times New Roman',serif;font-size:21px;box-shadow:inset 0 2px 0 rgba(255,255,255,.12),0 10px 16px -10px rgba(40,30,10,.8)}
.rs-books li.b2{background:linear-gradient(180deg,#7a4a26,#5a3216);margin-left:-6%}.rs-books li.b3{background:linear-gradient(180deg,#3a4f2e,#283a1f);margin-left:-3%}
.rs-books svg{width:24px;height:24px;color:#f0dca8}
.rs-low{padding-top:16px}
.rs-cards{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.rs-cards li{display:flex;gap:22px;align-items:flex-start;padding:26px 26px;border-radius:16px;background:rgba(255,255,255,.85);border:1px solid #ece6da;box-shadow:0 16px 30px -24px rgba(80,60,30,.45)}
.rs-cards svg{width:48px;height:48px;flex:none;color:#1f8a3c}.rs-cards h3{margin:0 0 6px;font-size:20px}.rs-cards p{margin:0;font-size:15px;line-height:1.5;color:#4a4f4a}
.rs-how{margin-top:44px;display:grid;grid-template-columns:300px 1fr;gap:30px;align-items:start}
.rs-how h2{margin:0;padding-right:28px;border-right:1px solid #e3ddd0;font-size:clamp(26px,2.5vw,34px);line-height:1.15}
.rs-how ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:30px}
.rs-how li{position:relative;display:grid;grid-template-columns:auto 1fr;gap:12px}.rs-how li+li::before{content:"→";position:absolute;left:-24px;top:26px;font-size:20px}
.rs-how em{display:grid;place-items:center;width:32px;height:32px;border-radius:50%;background:#e4efe2;font-style:normal;font-weight:600}
.rs-how b{display:flex;gap:8px;align-items:center;font-size:18px}.rs-how b svg{width:24px;height:24px;color:#1f8a3c}.rs-how li p{margin:8px 0 0;font-size:14.5px;line-height:1.5;color:#4a4f4a}
@media (max-width:1180px){.rs-in{grid-template-columns:1fr}.rs-art{max-width:760px;width:100%;margin:0 auto}.rs-cards{grid-template-columns:1fr}.rs-how{grid-template-columns:1fr}.rs-how h2{border:0;padding:0}}
@media (max-width:700px){.rs-art{height:330px}.rs-arch,.rs-tiles,.rs-old.o3,.rs-lens{display:none}.rs-old{width:38%}.rs-old.o2{top:120px}.rs-warn{top:88px;font-size:12.5px}
 .rs-new{width:60%;top:10px}.rs-nh{height:80px}.rs-nh b{font-size:16px}.rs-books{width:56%}.rs-books li{font-size:16px;padding:8px 12px}.rs-rib{top:0;height:240px}
 .rs-how ol{grid-template-columns:1fr 1fr}.rs-how li+li::before{display:none}.rs-txt h1{font-size:40px}.rs-nr{display:none}.rs-books{bottom:-24px}}
@media (max-width:440px){.rs-how ol{grid-template-columns:1fr}.rs-cards li{padding:18px}}
"""
