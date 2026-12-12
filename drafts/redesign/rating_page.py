"""12.12.2026 (Ник, макет «Рейтинг хостингов 2027»): /hosting/reyting-2027/ в новом дизайне.
Цифры не вписаны руками: берутся из страницы, которую собирает drafts/mk_rating2027.py (каждую неделю) — категории, места,
% проверок без сбоя, сбойные проверки из 336, DNS, цена. Сверху: заголовок, 3 плашки, окно «панель / DNS / сайт»;
вкладки категорий → таблица; справа «Наша рекомендация» (REG.RU, партнёрская ссылка с пометкой) и полоса 48 проверок.
Ниже — прежние блоки страницы (неделя замеров, «Перед покупкой проверьте», «Как мы считаем», вопросы) как были."""
import os
import re
import html as H
from svc_page import I, ic

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
I['pulse2'] = ic('<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M6 11h3l1.5-3 3 6 1.5-3h3M9 21h6M12 17v4"/>')
I['same'] = ic('<path d="M4 7h16M4 12h16M4 17h16"/><circle cx="8" cy="7" r="1.6"/><circle cx="16" cy="12" r="1.6"/><circle cx="11" cy="17" r="1.6"/>')
I['calr'] = ic('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M7.5 14h.01M12 14h.01M16.5 14h.01M7.5 17.5h.01M12 17.5h.01"/>')
I['srvr'] = ic('<rect x="4" y="4" width="16" height="7" rx="1.5"/><rect x="4" y="13" width="16" height="7" rx="1.5"/><path d="M8 7.5h.01M8 16.5h.01M12 7.5h5M12 16.5h5"/>')
I['vpsr'] = ic('<rect x="3" y="5" width="18" height="6" rx="1.5"/><rect x="3" y="13" width="18" height="6" rx="1.5"/><path d="M7 8h.01M7 16h.01"/>')
I['cloudr'] = ic('<path d="M7 18h10a4 4 0 0 0 .6-7.95A6 6 0 0 0 6.2 9.3 4.4 4.4 0 0 0 7 18z"/>')
I['cuber'] = ic('<path d="m12 3 8 4.5v9L12 21l-8-4.5v-9z"/><path d="m4 7.5 8 4.5 8-4.5M12 12v9"/>')
I['wpr'] = ic('<circle cx="12" cy="12" r="9"/><path d="m5.5 8 4 11 2.5-7 2.5 7 4-11M4 8h4M10 8h4M16 8h4"/>')
I['cartr'] = ic('<path d="M3 4h2l2.4 11h10.4L20 7H6.2"/><circle cx="9" cy="19" r="1.4"/><circle cx="17" cy="19" r="1.4"/>')
I['info2'] = ic('<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5h.01"/>')
I['crown'] = '<svg viewBox="0 0 24 24"><path d="M3 8l4.5 4L12 5l4.5 7L21 8l-2 11H5z" fill="#f2b632"/></svg>'
I['okw'] = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="#22a052"/><path d="m7.5 12.3 3 3 6-6" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
EXT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 16 16 8M10 8h6v6"/></svg>'
TABS = {'shared': ('srvr', 'Виртуальный хостинг'), 'vps': ('vpsr', 'VPS'), 'cloud': ('cloudr', 'Облако'),
        'bitrix': ('cuber', '1С-Битрикс'), 'wordpress': ('wpr', 'WordPress'), 'shop': ('cartr', 'Интернет-магазин')}


def _rows(sec):
    out = []
    for m in re.finditer(r'<div class="(?:pd p\d|it)">(.*?)</div>(?=<div class="(?:pd|it)|</div>)', sec, re.S):
        x = m.group(1)
        num = re.search(r'class="(?:pl|n)">(\d+)<', x)
        logo = re.search(r'<img src="([^"]+)" alt="([^"]*)"', x)
        st = re.search(r'class="st">([^<]*)', x)
        price = re.search(r'class="(?:pbtn|ip)"[^>]*>([^<]*)', x)
        go = re.search(r'href="(/go/[^"]+)"', x)
        if not (num and logo and st):
            continue
        t = st.group(1)
        pct = re.search(r'([\d,]+)%', t)
        fails = 0 if 'ни одного сбоя' in t else int((re.search(r'сбойных проверок: (\d+)', t) or [0, 0])[1])
        dns = re.search(r'DNS (\d+) мс', t)
        pr = (price.group(1) if price else '').replace('/мес', '').replace('→', '').strip()
        slug = os.path.splitext(os.path.basename(logo.group(1)))[0]
        out.append(dict(n=int(num.group(1)), logo=logo.group(1), name=logo.group(2), pct=pct.group(1) if pct else '—', fails=fails,
                        dns=dns.group(1) + ' мс' if dns else '—', price=pr if pr.startswith('от') else '—', go=go.group(1) if go else '',
                        page=f'/hosting/{slug}/' if os.path.isdir(os.path.join(ROOT, 'hosting', slug)) else ''))
    return out


def build(html):
    a = html.find('<main'); a = html.find('>', a) + 1; b = html.find('</main>')
    main = html[a:b]
    secs = list(re.finditer(r'<section class="cat" id="(\w+)"><h2>(.*?)</h2><p class="ctx">(.*?)</p>(.*?)</section>', main, re.S))
    if not secs:
        return html
    rec = re.search(r'<div style="font-size:15px;color:#cfd3cf;line-height:1.45">(.*?)</div>', main, re.S)
    rec_t = rec.group(1).strip() if rec else 'На нём работают наши проекты и сайты наших клиентов.'
    cats = []
    for m in secs:
        cid, h2, ctx, body = m.group(1), m.group(2), m.group(3), m.group(4)
        rows = _rows(body)
        if rows:
            # 12.12 Ник: Бегет (партнёрка) — в списке сразу после REG.RU; в наш недельный замер он не входит, цифр не придумываем
            k = next((i for i, r in enumerate(rows) if r['name'] == 'REG.RU'), None)
            if k is not None and not any(r['name'] == 'Beget' for r in rows):
                rows.insert(k + 1, dict(n=0, logo='/assets/hosting-logos/beget.png', name='Beget', pct='', fails=None, dns='—', price='—', go='/go/h-beget', page='/beget/'))
            cats.append((cid, h2, ctx, rows))
    tabs = ''.join(f'<button type="button" role="tab" data-t="{cid}" class="{"on" if k == 0 else ""}">{I[TABS.get(cid, ("srvr", ""))[0]]}{TABS.get(cid, ("", H.escape(h2)))[1]}</button>'
                   for k, (cid, h2, ctx, rows) in enumerate(cats))

    def tr(r):
        own = r['name'] == 'REG.RU'
        # 12.12 Ник: партнёрская ссылка — на названии компании (где она у нас есть), одна пометка под таблицей
        nm = (f'<a class="rt-nm" href="{r["go"]}" target="_blank" rel="sponsored nofollow noopener">{r["name"]}</a>' if r['go'] else f'<b>{r["name"]}</b>') + ('<em class="rt-own">Пользуемся сами</em>' if own else '')
        btn = (f'<a class="rt-go on" href="{r["go"]}" target="_blank" rel="sponsored nofollow noopener">Перейти {EXT}</a>' if own and r['go'] else
               f'<a class="rt-go" href="{r["page"]}">Подробнее {EXT}</a>' if r['page'] else '')
        good = r['fails'] == 0
        if r['fails'] is None:   # вне замера (Бегет)
            return (f'<tr class="nm"><td><span class="rt-n">·</span></td><td><span class="rt-h"><img src="{r["logo"]}" alt="" width="26" height="26" loading="lazy">{nm}</span></td>'
                    f'<td colspan="4" class="rt-off">в замерах с 12.12 — место появится после первой полной недели</td><td>{btn}</td></tr>')
        return (f'<tr class="{"own" if own else ""}"><td><span class="rt-n">{r["n"]}</span></td><td><span class="rt-h"><img src="{r["logo"]}" alt="" width="26" height="26" loading="lazy">{nm}</span></td>'
                f'<td class="{"g" if good else ""}">{r["pct"]} %</td><td>{r["fails"]}</td><td>{r["dns"]}</td><td>{r["price"]}</td><td>{btn}</td></tr>')

    tables = ''.join(f'''<div class="rt-pane" data-p="{cid}"{"" if k == 0 else " hidden"}><h2 class="rt-h2">{h2}</h2><p class="rt-ctx">{ctx}</p>
<div class="rt-tw"><table class="rt-t"><thead><tr><th>#</th><th>Хостинг</th><th>Без сбоя<small>за неделю</small></th><th>Сбоев<small>из 336</small></th><th>DNS<small>среднее</small></th><th>Цена<small>в месяц</small></th><th></th></tr></thead>
<tbody>{"".join(tr(r) for r in rows)}</tbody></table></div></div>''' for k, (cid, h2, ctx, rows) in enumerate(cats))
    first = cats[0][3]
    reg = next((r for r in first if r['name'] == 'REG.RU'), None)
    bars = ''
    if reg and reg['fails'] == 0:
        bars = f'''<div class="rt-mon"><div class="rt-mon-h">{I["chart"] if "chart" in I else ""}<b>Как выглядит мониторинг</b><span>Проверка каждые 30 минут</span></div>
<div class="rt-mon-b"><div><div class="rt-bars">{"<i></i>" * 48}</div><div class="rt-ax"><span>00:00</span><span>06:00</span><span>12:00</span><span>18:00</span><span>24:00</span></div>
<p class="rt-lg"><i class="ok"></i>Доступен <i class="bad"></i>Сбой</p></div><ul><li><small>За сутки</small><b>48</b><small>проверок</small></li><li><small>За неделю</small><b>336</b></li></ul></div>
<p class="rt-mon-n">Сутки REG.RU по нашим замерам: за неделю {reg["pct"]} % проверок без сбоя.</p></div>'''
    hero = f'''<div class="sv rtx">
<section class="rt-hero"><div class="sv-w rt-in"><div>
  <nav class="sv-crumb" aria-label="Хлебные крошки"><a href="/" aria-label="Главная">{I["home"]}</a>›<a href="/">Главная</a>›<a href="/hosting/">Хостинг</a>›<span>Рейтинг хостингов 2027</span></nav>
  <h1>Рейтинг хостингов 2027</h1>
  <p class="rt-lead">Не отзывы и обещания. Еженедельные замеры панели и DNS.</p>
  <ul class="rt-badges"><li>{I["pulse2"]}<p><b>48 проверок в сутки</b>каждые 30 минут</p></li><li>{I["same"]}<p><b>Одна методика</b>для всех хостингов</p></li><li>{I["calr"]}<p><b>Обновление</b>каждый понедельник</p></li></ul></div>
  <div class="rt-art" aria-hidden="true"><i class="rt-gh g1"></i><i class="rt-gh g2"></i><div class="rt-win"><div class="rt-wb"><i></i><i></i><i></i></div>
    <div class="rt-wc"><ul><li>{I["okw"]}<span>Панель управления</span><b>ok</b></li><li>{I["okw"]}<span>DNS (A/AAAA)</span><b>ok</b></li><li>{I["okw"]}<span>Доступность сайта</span><b>ok</b></li></ul>
    <svg viewBox="0 0 160 90" fill="none"><path d="M4 80c10-8 16-30 26-20s14 10 22-6 14-10 22 0 12-22 22-26 10 10 18-8 12-30 22-34 12 0 20-4" stroke="#22a052" stroke-width="3.2" stroke-linecap="round"/></svg></div></div></div>
</div></section>
<section class="sv-sec rt-main"><div class="sv-w">
  <div class="rt-tabs" role="tablist" aria-label="Категории">{tabs}</div>
  <div class="rt-grid"><div class="rt-left">{tables}
    <div class="rt-note">{I["info2"]}<p><b>% без сбоя и число сбоев — это наши замеры за неделю</b>, а не гарантия качества для всех тарифов и случаев. Ссылки на названиях хостингов партнёрские: если купить по ним, мы получим процент. На места в рейтинге это не влияет.</p></div></div>
  <aside class="rt-side"><div class="rt-rec"><p class="rt-rec-k">{I["crown"]}<b>Наша рекомендация</b></p><p class="rt-rec-n">REG.RU <em>Пользуемся сами</em></p>
    <p>Единственный хостинг, который рекомендуем сейчас; остальные — по результатам замеров.</p><p class="rt-rec-d">{rec_t}</p>
    <a class="rt-rec-b" href="/go/h-regru" target="_blank" rel="sponsored nofollow noopener" data-goal="regru_pick">Перейти на REG.RU {EXT}</a>
    <p class="rt-rec-ad">Ссылка партнёрская: если купить по ней, мы получим процент. На место в рейтинге это не влияет.</p></div>{bars}</aside></div>
  <div class="rt-steps"><h2>Как мы считаем</h2><p>Рейтинг основан на наших замерах доступности панели управления и времени ответа DNS. Партнёрские ссылки на места не влияют.</p>
  <ol><li><em>1</em><b>Собираем данные</b><p>Проверяем панели и DNS хостингов каждые 30 минут — 48 раз в сутки.</p></li>
  <li><em>2</em><b>Считаем рейтинг</b><p>Сначала число сбоев, затем самый долгий сбой, затем среднее время ответа DNS.</p></li>
  <li><em>3</em><b>Обновляем результат</b><p>Пересчёт каждый понедельник по данным прошедшей недели.</p></li></ol></div>
</div></section>
</div>
<script>(()=>{{const b=document.querySelectorAll('.rt-tabs button'),p=document.querySelectorAll('.rt-pane');b.forEach(x=>x.onclick=()=>{{b.forEach(y=>y.classList.toggle('on',y===x));p.forEach(q=>q.hidden=q.dataset.p!==x.dataset.t)}})}})()</script>'''
    # убираем старый верх (метка «live», h1, lead, карточка про ссылки, вкладки) и категории; остальное оставляем
    last = secs[-1].end()
    rest = main[last:]
    main2 = '\n' + hero + '\n<div class="pw r27 rt-rest">' + rest + '</div>\n'
    s = html[:a] + main2 + html[b:]
    s = s.replace('<main class="pw r27">', '<main>', 1)
    return s


CSS = r"""
/* ── рейтинг хостингов 2027 по макету (12.12) ── */
.rt-hero{background:linear-gradient(180deg,#f7f8fb,#fbfcfd);padding:22px 0 18px;overflow:hidden}
.rt-in{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:30px;align-items:center}
.rt-in h1{margin:22px 0 10px;font-size:clamp(38px,4.4vw,64px);line-height:1.04;letter-spacing:-.03em}
.rt-lead{margin:0 0 22px;font-size:clamp(17px,1.4vw,21px);color:#4a5650}
.rt-badges{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap}
.rt-badges li{display:flex;gap:12px;align-items:center;padding:0 22px}.rt-badges li:first-child{padding-left:0}.rt-badges li+li{border-left:1px solid #e1e5e3}
.rt-badges svg{width:34px;height:34px;color:#1f8a3c;flex:none}.rt-badges p{margin:0;font-size:14.5px;color:#4a5650;line-height:1.35}.rt-badges b{display:block;font-size:16px;color:#16201a}
.rt-art{position:relative;height:230px}
.rt-gh{position:absolute;border-radius:16px;background:#eceffa;border:1px solid #e1e5f3}.rt-gh.g1{left:0;top:50px;width:40%;height:150px}.rt-gh.g2{right:0;top:40px;width:40%;height:160px}
.rt-win{position:absolute;left:10%;right:10%;top:0;border-radius:18px;background:#fff;border:1px solid #e1e3f0;box-shadow:0 30px 50px -28px rgba(70,70,140,.45);overflow:hidden}
.rt-wb{display:flex;gap:6px;padding:11px 14px;background:linear-gradient(180deg,#e7e6fb,#dcdaf6)}.rt-wb i{width:10px;height:10px;border-radius:50%;background:#9b94e6}
.rt-wc{display:grid;grid-template-columns:1.3fr 1fr;gap:10px;align-items:center;padding:16px 18px}
.rt-wc ul{list-style:none;margin:0;padding:0;display:grid;gap:12px}.rt-wc li{display:flex;gap:10px;align-items:center;font-size:14px}.rt-wc li svg{width:22px;height:22px;flex:none}.rt-wc li span{flex:1}.rt-wc li b{color:#22a052}
.rt-wc>svg{width:100%;border-left:1px solid #eee;padding-left:10px}
.rt-main{padding-top:14px}
.rt-tabs{display:flex;flex-wrap:wrap;gap:12px;margin-bottom:20px}
.rt-tabs button{display:flex;gap:10px;align-items:center;padding:13px 22px;border-radius:12px;border:1px solid #e1e5e3;background:#fff;font:inherit;font-size:16.5px;font-weight:600;color:#16201a;cursor:pointer}
.rt-tabs button svg{width:24px;height:24px}.rt-tabs button:hover{border-color:#9fcf98}.rt-tabs button.on{background:#1f7a2e;border-color:#1f7a2e;color:#fff}
.rt-grid{display:grid;grid-template-columns:minmax(0,1fr) 380px;gap:24px;align-items:start}
.rt-left,.rt-side,.rt-grid>*{min-width:0}.rt-tabs{max-width:100%}
.rt-h2{margin:0 0 6px;font-size:22px}.rt-ctx{margin:0 0 14px;font-size:15px;line-height:1.55;color:#4a5650}
.rt-tw{border-radius:16px;border:1px solid #e6e9e7;background:#fff;overflow-x:auto}
.rt-t{width:100%;border-collapse:collapse;font-size:15.5px}
.rt-t th{padding:12px 12px;background:#f6f7f9;text-align:left;font-size:13.5px;font-weight:600;color:#4a5650;white-space:nowrap}.rt-t th small{display:block;font-weight:400}
.rt-t td{padding:10px 12px;border-top:1px solid #eef0ef;white-space:nowrap}
.rt-t tr.own td{background:#eef8ef}
.rt-n{display:grid;place-items:center;width:30px;height:30px;border-radius:8px;background:#f2f4f3;font-weight:600}
.rt-h{display:flex;gap:10px;align-items:center}.rt-nm{font-size:16px;font-weight:700;color:#16201a;text-decoration:underline;text-decoration-color:#c9d3ce;text-underline-offset:3px}.rt-nm:hover{color:#1f8a3c;text-decoration-color:#1f8a3c}
.rt-h img{width:26px;height:26px;border-radius:6px;object-fit:contain;background:#fff}.rt-h b{font-size:16px}
.rt-own{font-style:normal;padding:3px 9px;border-radius:7px;background:#1f8a3c;color:#fff;font-size:12px;font-weight:600}
.rt-off{color:#5c6762;font-size:14px}
.rt-t td.g{color:#1f8a3c;font-weight:700}
.rt-go{display:inline-flex;gap:4px;align-items:center;padding:7px 12px;border-radius:9px;background:#efeefd;color:#4b44c9;font-size:14px;font-weight:600;text-decoration:none}.rt-go svg{width:15px;height:15px}
.rt-go.on{background:#1f8a3c;color:#fff}
.rt-note{display:flex;gap:12px;align-items:center;margin-top:14px;padding:14px 18px;border-radius:14px;background:#f1f0fd}.rt-note svg{width:24px;height:24px;flex:none;color:#4b44c9}.rt-note p{margin:0;font-size:14.5px;color:#4a5650}.rt-note b{color:#4b44c9}
.rt-rec{padding:22px 22px;border-radius:18px;background:linear-gradient(150deg,#e8f6e9,#f7fbf7);border:1px solid #d4e9d3}
.rt-rec-k{display:flex;gap:8px;align-items:center;margin:0 0 6px;font-size:16px}.rt-rec-k svg{width:22px;height:22px}
.rt-rec-n{margin:0 0 10px;font-size:34px;font-weight:800;letter-spacing:-.02em;display:flex;gap:12px;align-items:center;flex-wrap:wrap}.rt-rec-n em{font-style:normal;padding:5px 12px;border-radius:8px;background:#1f8a3c;color:#fff;font-size:13.5px;font-weight:600}
.rt-rec p{margin:0 0 10px;font-size:15px;line-height:1.5}.rt-rec-d{color:#4a5650}
.rt-rec-b{display:inline-flex;gap:6px;align-items:center;margin-top:4px;padding:12px 18px;border-radius:11px;background:#1f8a3c;color:#fff;font-weight:600;text-decoration:none}.rt-rec-b svg{width:16px;height:16px}
.rt-rec-ad{margin:10px 0 0!important;font-size:13.5px!important;color:#5c6762}
.rt-mon{margin-top:16px;padding:18px 18px;border-radius:18px;background:#fff;border:1px solid #e6e9e7}
.rt-mon-h{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-bottom:12px}.rt-mon-h b{font-size:17px}.rt-mon-h span{margin-left:auto;padding:4px 10px;border-radius:8px;background:#efeefd;color:#4b44c9;font-size:13px}
.rt-mon-b{display:grid;grid-template-columns:1fr 92px;gap:12px;align-items:start}
.rt-bars{display:grid;grid-template-columns:repeat(48,1fr);gap:2px;height:40px}.rt-bars i{border-radius:2px;background:#2fb35c}
.rt-ax{display:flex;justify-content:space-between;margin-top:6px;font-size:12px;color:#5c6762}
.rt-lg{display:flex;gap:8px;align-items:center;margin:10px 0 0;font-size:13.5px}.rt-lg i{width:12px;height:12px;border-radius:3px}.rt-lg i.ok{background:#2fb35c}.rt-lg i.bad{background:#cfcaf5;margin-left:10px}
.rt-mon ul{list-style:none;margin:0;padding:10px;border-radius:12px;background:#f4f4fb;display:grid;gap:8px}.rt-mon li small{display:block;font-size:12px;color:#5c6762}.rt-mon li b{font-size:24px}
.rt-mon-n{margin:12px 0 0;font-size:13.5px;color:#5c6762}
.rt-steps{margin-top:36px;display:grid;grid-template-columns:330px 1fr;gap:28px;align-items:start}
.rt-steps h2{margin:0 0 8px;font-size:clamp(26px,2.4vw,34px)}.rt-steps>p{grid-column:1;margin:0;font-size:15.5px;line-height:1.55;color:#4a5650}
.rt-steps ol{grid-column:2;grid-row:1/3;list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.rt-steps li{position:relative;padding:20px 18px;border-radius:16px;background:#f4f4fb}.rt-steps em{position:absolute;left:-8px;top:-10px;display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:#d9d5fb;color:#3f38b8;font-style:normal;font-weight:700}
.rt-steps b{display:block;font-size:17px;margin-bottom:6px}.rt-steps li p{margin:0;font-size:14.5px;line-height:1.5;color:#4a5650}
.rt-rest{margin-top:10px}
@media (max-width:1180px){.rt-in{grid-template-columns:1fr}.rt-art{max-width:560px}.rt-grid{grid-template-columns:1fr}.rt-steps{grid-template-columns:1fr}.rt-steps ol{grid-column:1;grid-row:auto}}
@media (max-width:700px){.rt-badges{gap:12px}.rt-badges li{padding:0;border:0!important}.rt-tabs{flex-wrap:nowrap;overflow-x:auto;padding-bottom:4px}.rt-tabs button{flex:none;padding:10px 14px;font-size:15px}
 .rt-steps ol{grid-template-columns:1fr}.rt-art{height:200px}.rt-wc{grid-template-columns:1fr}.rt-wc>svg{display:none}.rt-in h1{font-size:38px}}
"""
