# Значки для карточек /services/ (демо нового дизайна). Монограммы — для движков и технологий, линейные — для остальных.
L = 'fill="none" stroke="#fff" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"'
def ln(d): return f'<svg viewBox="0 0 24 24"><path d="{d}" {L}/></svg>'
def mono(t, fs=12): return f'<b class="nx-mono" style="font-size:{fs}px">{t}</b>'
ICONS = {
  '/services/redesign/': ('#9b51e0', ln('M14.5 4.5 19.5 9.5 9 20H4v-5zM12.5 6.5l5 5')),
  '/services/site-optimization/': ('#e09b16', ln('M13 3 5 14h6l-1 7 8-11h-6z')),
  '/services/php-update/': ('#777bb3', mono('php', 12)),
  '/services/web-development/': ('#16191b', ln('m12 3 9 5-9 5-9-5zM3 13l9 5 9-5')),
  '/services/bitrix/': ('#d5232b', mono('Б', 17)),
  '/services/wordpress/': ('#21759b', mono('W', 16)),
  '/services/cms/': ('#102c53', mono('M', 16)),
  '/services/tilda-migration/': ('#ff7a59', mono('T', 16)),
  '/services/design/': ('#e0457b', ln('M12 3a9 9 0 1 0 0 18c1.4 0 2-1 1.5-2.2-.6-1.3.3-2.8 1.8-2.8H18a3 3 0 0 0 3-3c0-5-4-10-9-10zM7.5 11h.01M10 7h.01M15 7.5h.01')),
  '/services/site-migration/': ('#3b6fd8', ln('M4 7h13m-4-4 4 4-4 4M20 17H7m4-4-4 4 4 4')),
  '/servery/': ('#2c3e50', ln('M5 4h14v6H5zM5 14h14v6H5zM8 7h.01M8 17h.01')),
  '/vosstanovlenie-sajta/': ('#2f8f3a', ln('M4.5 12a7.5 7.5 0 1 0 2.2-5.3L4.5 9M4.5 4.5V9H9M9 12.3l2.2 2.2 4-4.3')),
  '/services/site-fix/': ('#0f9d8a', ln('M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z')),
  '/services/support/': ('#1f6b2a', ln('M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM5.6 5.6l3.6 3.6M14.8 14.8l3.6 3.6M18.4 5.6l-3.6 3.6M9.2 14.8l-3.6 3.6')),
  '/services/backup/': ('#3b6fd8', ln('M5 6c0-1.4 3.1-2.6 7-2.6s7 1.2 7 2.6-3.1 2.6-7 2.6S5 7.4 5 6zM5 6v12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V6M5 12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6')),
  '/services/site-security/': ('#c0392b', ln('M12 3 5 6v5.5c0 4.4 3 7.9 7 9.5 4-1.6 7-5.1 7-9.5V6zM9 12l2.2 2.2L15.5 10')),
  '/services/spam-protection/': ('#d5232b', ln('M12 3 5 6v5.5c0 4.4 3 7.9 7 9.5 4-1.6 7-5.1 7-9.5V6zM9.5 9.5l5 5m0-5-5 5')),
  '/monitoring-saitov/': ('#0f9d8a', ln('M3 12h4l2.5-6 4 12 2.5-6H21')),
  '/services/seo-audit/': ('#2f8f3a', ln('M10.5 4a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13zM15.5 15.5 20 20M8 10.5l2 2 3.5-4')),
  '/services/seo/': ('#2f8f3a', mono('SEO', 10.5)),
  '/services/automation/': ('#5d656b', ln('M12 8.5a3.5 3.5 0 1 0 0 7 3.5 3.5 0 0 0 0-7zM12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M5.3 18.7l2.1-2.1M16.6 7.4l2.1-2.1')),
  '/services/telegram-bots/': ('#2aa3df', ln('M20.5 4.5 3.5 11l6 2 2 6 3-4 4.5 3.5zM9.5 13l11-8.5')),
  '/services/ai/': ('linear-gradient(135deg,#6a4cf5,#c04cf5)', mono('AI', 13)),
}
CSS = """
/* значки карточек услуг (демо) */
html .svh-i.nx-svi{padding-left:68px;min-height:66px;display:flex;flex-direction:column;justify-content:center}
.nx-ic{position:absolute;left:14px;top:50%;width:40px;height:40px;margin-top:-20px;border-radius:12px;background:var(--c);display:grid;place-items:center;box-shadow:0 8px 18px -10px rgba(20,30,25,.55);transition:transform .25s}
.nx-ic svg{width:22px;height:22px}
.nx-mono{color:#fff;font-weight:800;letter-spacing:-.02em;font-family:"Onest",system-ui,sans-serif;line-height:1}
.svh-i.nx-svi:hover .nx-ic{transform:translateY(-2px) rotate(-4deg)}
"""
def apply(html):
    import re
    def rep(m):
        h = m.group(1)
        if h not in ICONS: return m.group(0)
        c, ic = ICONS[h]
        return f'<a class="svh-i nx-svi" href="{h}"><span class="nx-ic" style="--c:{c}">{ic}</span>'
    return re.sub(r'<a class="svh-i" href="([^"]+)">', rep, html)


# ── страницы услуг: большой значок у заголовка + метки технологий в тексте (первое упоминание каждой на странице) ──
TECH = [
  (r'1С-Битрикс|Битрикс[а-я]*', '#d5232b', 'Б'),
  (r'WooCommerce', '#7f54b3', 'Wc'),
  (r'WordPress', '#21759b', 'W'),
  (r'MODX', '#102c53', 'M'),
  (r'Tilda|Тильд[а-я]*', '#ff7a59', 'T'),
  (r'OpenCart', '#23a8e0', 'OC'),
  (r'Shop-Script|Webasyst', '#ef8a1d', 'W'),
  (r'InSales', '#2f6fdb', 'In'),
  (r'PHP(?:\xa0| )?\d\.\d|PHP', '#777bb3', 'php'),
  (r'nginx', '#009639', 'N'),
  (r'Linux', '#16191b', '&gt;_'),
  (r'Telegram', '#2aa3df', 'TG'),
]
SKIP = {'a', 'h1', 'h2', 'h3', 'h4', 'code', 'pre', 'script', 'style', 'button', 'summary', 'svg', 'title', 'b', 'strong', 'label', 'option', 'textarea'}
CSS += """
.nx-hero-ic{display:inline-grid;place-items:center;width:58px;height:58px;border-radius:17px;background:var(--c);margin:18px 0 -4px;box-shadow:0 14px 30px -14px rgba(20,30,25,.6)}
.nx-hero-ic svg{width:30px;height:30px}.nx-hero-ic .nx-mono{font-size:1.45em!important}
.nx-t{white-space:nowrap}
.nx-t i{display:inline-grid;place-items:center;min-width:1.25em;height:1.25em;padding:0 .22em;margin-right:.28em;border-radius:.35em;background:var(--c);color:#fff;font-style:normal;font-weight:800;font-size:.72em;letter-spacing:-.02em;vertical-align:.12em;font-family:"Onest",system-ui,sans-serif;line-height:1}
"""
def service_page(html, path):
    import re
    key = '/' + path.strip('/') + '/'
    if key in ICONS:
        c, ic = ICONS[key]
        html = re.sub(r'(<div class="kicker"[^>]*>[^<]*</div>)(<h1)', lambda m: m.group(1) + f'<span class="nx-hero-ic" style="--c:{c}">{ic}</span><br>' + m.group(2), html, count=1)
    a, b = html.find('<main'), html.find('</main>')
    if a < 0 or b < 0:
        return html
    body = html[a:b]
    # 12.12: скрипты и стили не трогаем — в строках JS есть теги, разметка значков ломала скрипт (/monitoring-saitov/)
    keep = []
    body = re.sub(r'<(script|style)\b.*?</\1>', lambda m: keep.append(m.group(0)) or f'\x00{len(keep)-1}\x00', body, flags=re.S)
    done = set()
    parts = re.split(r'(<[^>]+>)', body)
    stack = []
    for i, p in enumerate(parts):
        if p.startswith('<'):
            m = re.match(r'<(/?)([a-zA-Z0-9]+)', p)
            if m and not p.endswith('/>'):
                t = m.group(2).lower()
                if t in ('br', 'img', 'input', 'meta', 'link', 'hr', 'source', 'path', 'circle', 'rect'):
                    continue
                if m.group(1):
                    if t in stack:
                        while stack and stack.pop() != t:
                            pass
                else:
                    stack.append(t)
            continue
        if not p.strip() or any(t in SKIP for t in stack):
            continue
        for k, (pat, c, mono) in enumerate(TECH):
            if k in done:
                continue
            mm = re.search(r'(?<![\w-])(' + pat + r')(?![\w])', p)
            if mm:
                p = p[:mm.start()] + f'<span class="nx-t"><i style="--c:{c}">{mono}</i>{mm.group(1)}</span>' + p[mm.end():]
                done.add(k)
                if k == 0: done.add(k)
        parts[i] = p
    out = re.sub('\x00(\\d+)\x00', lambda m: keep[int(m.group(1))], ''.join(parts))
    return html[:a] + out + html[b:]
