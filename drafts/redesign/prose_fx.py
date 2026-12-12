"""12.12.2026 (Ник: «с текстами поработать и их оформлением»): оформление основного текста страниц услуг.
Берёт плоский HTML из build.mjs (p, ul, ol, h2, h3, table, pre…) и раскладывает по блокам нового дизайна:
  список, где каждый пункт начинается с жирного  → карточки;
  нумерованный список с жирным началом            → шаги;
  подряд идущие абзацы «<strong>…</strong> текст» → карточки в две колонки;
  абзац целиком жирный                            → выделенная плашка;
  h3 + текст под ним (2 и больше подряд)          → карточки-разделы;
  абзац из одной ссылки                           → кнопка.
Тексты не меняются — только обёртки и классы (SEO то же)."""
import re

TAGS = ('p', 'ul', 'ol', 'h2', 'h3', 'h4', 'div', 'pre', 'nav', 'figure', 'blockquote', 'table', 'details', 'section')


def blocks(html):
    out, i, n = [], 0, len(html)
    while i < n:
        m = re.compile(r'<(' + '|'.join(TAGS) + r')\b').search(html, i)
        if not m:
            rest = html[i:].strip()
            if rest:
                out.append(rest)
            break
        if html[i:m.start()].strip():
            out.append(html[i:m.start()].strip())
        tag, depth, j = m.group(1), 0, m.start()
        pat = re.compile(r'<(/?)' + tag + r'\b[^>]*>')
        while True:
            t = pat.search(html, j)
            if not t:
                j = n
                break
            depth += -1 if t.group(1) else 1
            j = t.end()
            if depth == 0:
                break
        out.append(html[m.start():j])
        i = j
    return out


def is_bold_list(b, tag):
    if not b.startswith(f'<{tag}'):
        return False
    lis = re.findall(r'<li>(.*?)</li>', b, re.S)
    return len(lis) >= 3 and all(x.lstrip().startswith('<strong>') for x in lis)


def bold_p(b):
    return b.startswith('<p><strong>') and not re.fullmatch(r'<p><strong>.*?</strong></p>', b, re.S) and len(b) > 60


ENG = [  # значки движков (Ник 12.12: «добавь движкам логотипы и значки где можно»)
  (r'1С-Битрикс|Битрикс', '#d5232b', 'Б'), (r'WooCommerce', '#7f54b3', 'Wc'), (r'WordPress', '#21759b', 'W'),
  (r'MODX', '#102c53', 'M'), (r'Тильд|Tilda', '#ff7a59', 'T'), (r'OpenCart', '#23a8e0', 'OC'),
  (r'Webasyst|Shop-Script', '#ef8a1d', 'S'), (r'InSales', '#2f6fdb', 'In'), (r'Joomla', '#f44321', 'J'),
  (r'PHP', '#777bb3', 'php'), (r'Linux', '#16191b', '&gt;_'), (r'Telegram', '#2aa3df', 'TG')]


def badges(txt, many=False):
    out = []
    for pat, c, t in ENG:
        m = re.match(r'\s*(' + pat + ')', txt) if not many else re.search(pat, txt)
        if m and (many or True):
            out.append((m.start(), f'<i class="pr-eng" style="--c:{c}" data-t="{t}" aria-hidden="true"></i>'))
            if not many:
                break
    out.sort()
    return ''.join(b for _, b in out[:3])


def eng(html):
    # первая ячейка таблицы и заголовки h2/h3, начинающиеся с названия движка
    html = re.sub(r'(<tr><td>)([^<]{1,60})(</td>)', lambda m: m.group(1) + (f'<span class="pr-engs">{badges(m.group(2), True)}</span>' if badges(m.group(2), True) else '') + m.group(2) + m.group(3), html)
    html = re.sub(r'(<h([23]) id="[^"]*">)([^<]{1,90})(</h\2>)', lambda m: m.group(1) + (badges(m.group(3)) if (m.group(2) == '3' or ':' in m.group(3)) else '') + m.group(3) + m.group(4), html)
    return html


def fx(html):
    a = html.find('<div class="prose">')
    if a < 0:
        return html
    a += len('<div class="prose">')
    b = html.rfind('</div></div>')
    if b < a:
        return html
    bl = blocks(html[a:b])
    out, k = [], 0
    while k < len(bl):
        x = bl[k]
        if is_bold_list(x, 'ul'):
            lis = re.findall(r'<li>(.*?)</li>', x, re.S)
            out.append('<ul class="pr-cards">' + ''.join(f'<li>{li}</li>' for li in lis) + '</ul>')
        elif is_bold_list(x, 'ol'):
            out.append(x.replace('<ol>', '<ol class="pr-steps">', 1))
        elif bold_p(x) and k + 1 < len(bl) and bold_p(bl[k + 1]):
            grp = []
            while k < len(bl) and bold_p(bl[k]):
                grp.append(bl[k].replace('<p>', '<div class="pr-q"><p>', 1) + '</div>')
                k += 1
            out.append('<div class="pr-qs">' + ''.join(grp) + '</div>')
            continue
        elif re.fullmatch(r'<p><strong>.*?</strong></p>', x, re.S):
            out.append(x.replace('<p>', '<p class="pr-note">', 1))
        elif re.fullmatch(r'<p><a [^>]*>[^<]*</a></p>', x):
            out.append(x.replace('<p>', '<p class="pr-more">', 1))
        elif x.startswith('<h3'):
            grp = []
            while k < len(bl) and bl[k].startswith('<h3'):
                card = [bl[k]]
                k += 1
                while k < len(bl) and not bl[k].startswith(('<h2', '<h3', '<figure', '<nav')):
                    y = bl[k]
                    if re.fullmatch(r'<p><a [^>]*>[^<]*</a></p>', y):
                        y = y.replace('<p>', '<p class="pr-more">', 1)
                    elif re.fullmatch(r'<p><strong>.*?</strong></p>', y, re.S):
                        y = y.replace('<p>', '<p class="pr-sub">', 1)
                    card.append(y)
                    k += 1
                grp.append('<div class="pr-h3">' + '\n'.join(card) + '</div>')
            out.append(f'<div class="pr-h3s{" one" if len(grp) == 1 else ""}">' + ''.join(grp) + '</div>')
            continue
        else:
            out.append(x)
        k += 1
    return html[:a] + eng('\n'.join(out)) + html[b:]


CSS = r"""
/* ── оформление основного текста услуг (prose_fx, 12.12) ── */
.sv-more .prose{font-size:17px;line-height:1.65}
.sv-more .prose>p,.sv-more .prose>ul:not(.pr-cards),.sv-more .prose>ol:not(.pr-steps){max-width:860px}
.sv-more .prose h2{font-size:clamp(26px,2.6vw,36px);letter-spacing:-.02em;line-height:1.15;margin:56px 0 18px;padding-top:24px;border-top:1px solid var(--line)}
.sv-more .svc-toc{display:block;margin:0 0 34px;padding:18px 22px;border-radius:18px;background:#fbfcfb;border:1px solid var(--line)}
.sv-more .svc-toc b{display:block;font-size:13px;text-transform:uppercase;letter-spacing:.08em;color:var(--g);margin-bottom:10px}
.sv-more .svc-toc ol{display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0;list-style:none;counter-reset:t}
.sv-more .svc-toc li{margin:0}.sv-more .svc-toc a{display:inline-flex;gap:6px;padding:7px 14px;border-radius:999px;background:#fff;border:1px solid var(--line);font-size:14px;color:var(--ink);text-decoration:none}
.sv-more .svc-toc a:hover{border-color:var(--g2);color:var(--g)}
.pr-note{margin:22px 0;padding:18px 22px;border-left:4px solid var(--g2);border-radius:0 14px 14px 0;background:linear-gradient(90deg,#eef7ec,#fbfcfb);font-size:18px;max-width:none!important}
.pr-cards{list-style:none!important;margin:20px 0!important;padding:0!important;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;max-width:none!important}
.pr-cards li{margin:0!important;padding:18px 20px;border-radius:16px;background:#fbfcfb;border:1px solid var(--line);box-shadow:0 16px 30px -26px rgba(20,40,30,.45);font-size:15px;line-height:1.5;color:var(--ink2)}
.pr-cards li::before{display:none!important}.pr-cards li strong{display:block;margin-bottom:6px;font-size:16.5px;color:var(--ink)}
.pr-steps{list-style:none!important;margin:20px 0!important;padding:0!important;display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;counter-reset:st;max-width:none!important}
.pr-steps li{position:relative;margin:0!important;padding:52px 18px 18px;border-radius:16px;background:#fbfcfb;border:1px solid var(--line);font-size:14.5px;line-height:1.5;color:var(--ink2);counter-increment:st}
.pr-steps li::before{content:counter(st);position:absolute;left:18px;top:16px;width:28px;height:28px;border-radius:50%;background:var(--g2);color:#fff;display:grid;place-items:center;font-weight:700;font-size:14px}
.pr-steps li strong{display:block;margin-bottom:4px;font-size:16px;color:var(--ink)}
.pr-qs{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:20px 0}
.pr-q{padding:20px 22px;border-radius:16px;background:#fbfcfb;border:1px solid var(--line)}.pr-q p{margin:0;font-size:15.5px;line-height:1.55;color:var(--ink2)}.pr-q strong{display:block;margin-bottom:6px;font-size:17px;color:var(--ink)}
.pr-h3s{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:20px 0}.pr-h3s.one{grid-template-columns:1fr}
.pr-h3{padding:24px 26px;border-radius:18px;background:#fbfcfb;border:1px solid var(--line);box-shadow:0 20px 40px -30px rgba(20,40,30,.45)}
.pr-h3 h3{margin:0 0 12px!important;font-size:20px;line-height:1.25;padding-left:14px;border-left:3px solid var(--g2)}
.pr-h3 p{font-size:15.5px;line-height:1.6;margin:0 0 10px}.pr-h3 ul{margin:6px 0 12px;font-size:15px}.pr-h3 li{margin:3px 0}
.pr-sub{margin:14px 0 4px!important;font-size:13px!important;text-transform:uppercase;letter-spacing:.06em;color:var(--g)}
.pr-h3 pre{margin:10px 0}
.sv-more .prose pre,.pr-h3 pre{padding:14px 18px;border-radius:12px;background:#16201a!important;border-color:#16201a!important;color:#d9f2dc;font-size:13.5px;overflow-x:auto}
.sv-more .prose pre code,.pr-h3 pre code{color:#d9f2dc!important;background:none!important}
.sv-more .prose :not(pre)>code{padding:1px 6px;border-radius:6px;background:#eef2ef;font-size:.88em;color:#1f6a2a}
.pr-more{margin:12px 0 0!important}.pr-more a{display:inline-flex;align-items:center;gap:6px;padding:9px 18px;border-radius:999px;border:1px solid var(--g2);color:var(--g)!important;font-weight:600;font-size:14.5px;text-decoration:none!important}
.pr-more a::after{content:"→"}.pr-more a:hover{background:var(--g2);color:#fff!important}
.sv-more .prose .tbl{margin:20px 0;border-radius:16px;border:1px solid var(--line);overflow:auto;background:#fbfcfb}
.sv-more .prose table{width:100%;border-collapse:collapse;font-size:15px}
.sv-more .prose th{background:#eef7ec;text-align:left;padding:12px 16px;font-size:13px;text-transform:uppercase;letter-spacing:.05em;color:var(--g)}
.sv-more .prose td{padding:13px 16px;border-top:1px solid var(--line);vertical-align:top;line-height:1.5}
.sv-more .prose td:first-child{font-weight:600;color:var(--ink);width:30%}
.sv-more .prose tr:nth-child(even) td{background:#f6f8f6}
.pr-h3,.pr-q,.pr-cards li,.pr-steps li{min-width:0}.pr-h3 pre,.sv-more .prose pre{max-width:100%;white-space:pre}
.sv-more .prose,.sv-more .prose>*{min-width:0;max-width:100%}
.pr-eng{display:inline-grid;place-items:center;min-width:1.5em;height:1.5em;padding:0 .3em;margin-right:.45em;border-radius:.4em;background:var(--c);color:#fff;font-style:normal;font-weight:800;font-size:.62em;letter-spacing:-.02em;vertical-align:.2em;font-family:Onest,sans-serif}
.pr-eng::before{content:attr(data-t)}
.pr-engs{display:inline-flex;gap:2px;margin-right:2px}.pr-engs .pr-eng{font-size:11px;margin-right:4px;vertical-align:1px}
@media (max-width:800px){.pr-qs,.pr-h3s{grid-template-columns:1fr}.pr-h3{padding:20px}.sv-more .prose{font-size:16px}}
"""
