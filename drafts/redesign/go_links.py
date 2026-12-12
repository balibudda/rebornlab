"""12.12.2026 (Ник: «на всех страницах мониторинга добавить ссылки партнёрские — одну на каждый сервис, где она есть»).
Хаб /hosting/ и /monitoring-saitov/ — блок «Сайты хостингов» (по одной ссылке на каждого партнёра); /beget/* — одна ссылка на Beget.
Страницы /hosting/<хостинг>/ уже имеют свою кнопку «Сайт …» (tools-mk_proverka.py, HOST_LINKS) — их не трогаем.
Новая партнёрка: строка в PARTNERS + location /go/h-<имя> в se /etc/nginx/snippets/rl-go-hosting.conf."""

PARTNERS = [('REG.RU', 'regru'), ('Beget', 'beget'), ('Timeweb', 'timeweb'), ('SpaceWeb', 'spaceweb'), ('Sprinthost', 'sprinthost'),
            ('Джино', 'jino'), ('Majordomo', 'majordomo'), ('Макхост', 'mchost'), ('IHC', 'ihc'), ('RuWeb', 'ruweb'), ('NetAngels', 'netangels'),
            ('Fornex', 'fornex'), ('FirstVDS', 'firstvds'), ('AdminVPS', 'adminvps'), ('VDSina', 'vdsina')]
REL = 'target="_blank" rel="sponsored nofollow noopener"'
NOTE = 'Ссылки партнёрские: если купить по ним, хостинг заплатит нам процент. На статусы и места в рейтинге это не влияет. Сами пользуемся REG.RU.'


def block():
    a = ''.join(f'<a href="/go/h-{k}" {REL}><img src="/assets/hosting-logos/{k}.{"svg" if k in ("timeweb", "majordomo") else "png"}" alt="" width="20" height="20" loading="lazy">{n}</a>' for n, k in PARTNERS)
    return f'<section class="gl-box"><h2>Сайты хостингов</h2><div class="gl-list">{a}</div><p class="gl-note">{NOTE}</p></section>'


def beget():
    return (f'<p class="gl-one"><a href="/go/h-beget" {REL}><img src="/assets/hosting-logos/beget.png" alt="" width="20" height="20">Сайт Beget →</a>'
            f'<span>партнёрская ссылка: если купить по ней, Beget заплатит нам процент; на наши замеры это не влияет</span></p>')


def apply(rel, s):
    if 'class="gl-box"' in s or 'class="gl-one"' in s or '</main>' not in s:
        return s
    if rel in ('hosting', 'monitoring-saitov'):
        return s.replace('</main>', '<div class="wrap">' + block() + '</div>\n</main>', 1)
    if rel == 'beget' or rel.startswith('beget/'):
        return s.replace('</main>', '<div class="wrap">' + beget() + '</div>\n</main>', 1)
    return s


CSS = r"""
/* ── партнёрские ссылки на страницах мониторинга (12.12) ── */
.gl-box{margin:26px 0 10px;padding:22px 24px;border-radius:18px;background:#fff;border:1px solid #e3e7e5}
.gl-box h2{margin:0 0 14px;font-size:22px}
.gl-list{display:flex;flex-wrap:wrap;gap:10px}
.gl-list a,.gl-one a{display:inline-flex;align-items:center;gap:8px;padding:9px 14px;border-radius:11px;border:1px solid #e1e5e3;background:#f8faf9;color:#16201a;font-weight:600;font-size:15px;text-decoration:none}
.gl-list a:hover,.gl-one a:hover{border-color:#9fcf98;color:#1f7a2e}
.gl-list img,.gl-one img{width:20px;height:20px;border-radius:5px;object-fit:contain;background:#fff}
.gl-note{margin:14px 0 0;font-size:13.5px;color:#5c6762;line-height:1.5}
.gl-one{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin:22px 0 10px}.gl-one span{font-size:13.5px;color:#5c6762}

/* 12.12 Ник: «выдели все кнопки, не видно» — кнопка «Сайт <хостинг> →» на /hosting/<хостинг>/ (tools-mk_proverka.py) */
main a.btn[href^="/go/h-"]{display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:0 24px;border-radius:999px;background:#2f8a3a;border:1px solid #2f8a3a;color:#fff!important;font-weight:700;font-size:16px;text-decoration:none;box-shadow:0 8px 24px rgba(47,138,58,.28);transition:background .2s,box-shadow .2s,transform .2s}
main a.btn[href^="/go/h-"]:hover{background:#246e2e;border-color:#246e2e;box-shadow:0 10px 28px rgba(47,138,58,.38);transform:translateY(-1px)}
.gl-one a{background:#2f8a3a;border-color:#2f8a3a;color:#fff;font-weight:700;padding:11px 20px;border-radius:999px;box-shadow:0 8px 24px rgba(47,138,58,.28)}.gl-one a:hover{background:#246e2e;border-color:#246e2e;color:#fff}
"""
