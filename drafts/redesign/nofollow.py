"""12.12 Ник: «закрой все внешние ссылки на сайте в nofollow».
Внешняя ссылка = http(s):// или // не на rebornlab.ru и его поддомены, плюс наши /go/ (уводят наружу).
Внутри <script>/<style> не трогаем."""
import re

_A = re.compile(r'<a\b[^>]*>', re.I)
_HREF = re.compile(r'''\shref\s*=\s*(["'])(.*?)\1''', re.I | re.S)
_REL = re.compile(r'''\srel\s*=\s*(["'])(.*?)\1''', re.I | re.S)
_SKIP = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>)', re.I | re.S)


def _external(h):
    h = h.strip()
    if h.startswith('/go/'):
        return True
    m = re.match(r'(?:https?:)?//([^/?#:]+)', h, re.I)
    if not m:
        return False
    host = m.group(1).lower().rstrip('.')
    return not (host == 'rebornlab.ru' or host.endswith('.rebornlab.ru'))


def _tag(m):
    t = m.group(0)
    h = _HREF.search(t)
    if not h or not _external(h.group(2)):
        return t
    r = _REL.search(t)
    if r:
        vals = r.group(2).split()
        if 'nofollow' in (v.lower() for v in vals):
            return t
        q = r.group(1)
        return t[:r.start()] + ' rel=' + q + ' '.join(vals + ['nofollow']) + q + t[r.end():]
    return t[:2] + ' rel="nofollow"' + t[2:]


def apply(s):
    parts = _SKIP.split(s)
    return ''.join(p if i % 2 else _A.sub(_tag, p) for i, p in enumerate(parts))


# 12.12 Ник: «внешние передают сайту вес, сайт выглядит как спам… оставь текстовую передачу без ссылки».
# Ссылки на чужие сайты → просто текст (источник называется словами). Остаются: наши контакты, /go/, свои адреса.
_OURS = re.compile(r'(?:https?:)?//(?:t\.me/(?:Reborn_Lab|rebornlab_bot|reborncontrol_bot)\b|wa\.me/79680306779\b|(?:[a-z0-9-]+\.)?(?:rebornlab|blajen)\.ru\b)', re.I)
_AFULL = re.compile(r'<a\b([^>]*)>(.*?)</a>', re.I | re.S)
log = []


def _unlink(m):
    attrs, inner = m.group(1), m.group(2)
    h = _HREF.search(' ' + attrs)
    if not h:
        return m.group(0)
    url = h.group(2).strip()
    if not re.match(r'(?:https?:)?//', url, re.I) or _OURS.match(url):
        return m.group(0)
    # 22.12 Ник: «сделай активную ссылку на клиента» — строка «Сайт» в карточке кейса остаётся ссылкой (nofollow ставит apply)
    if 'data-goal="case_open"' in attrs and not re.match(r'^\s*(Открыть|Перейти)', re.sub(r'<[^>]+>', '', inner)):
        return m.group(0)
    txt = re.sub(r'<[^>]+>', '', inner).strip()
    log.append((url, txt))
    if re.match(r'^(Открыть сайт|Перейти на сайт)', txt):   # кнопка без адреса не нужна
        return ''
    return re.sub(r'\s*↗\s*$', '', inner)


def unlink(s):
    parts = _SKIP.split(s)
    s = ''.join(p if i % 2 else _AFULL.sub(_unlink, p) for i, p in enumerate(parts))
    return s.replace('<p style="margin-top:30px"></p>', '')   # абзац, где стояла кнопка «Открыть сайт»


# 12.12 Ник: «ссылки в журналах удали все» — в тексте статей журнала ни одной ссылки наружу,
# даже на наш бот и /go/ (называем словами). Внутренние ссылки на страницы rebornlab.ru остаются.
def _unlink_all(m):
    h = _HREF.search(' ' + m.group(1))
    if not h:
        return m.group(0)
    url = h.group(2).strip()
    if url.startswith('/go/') or (re.match(r'(?:https?:)?//', url, re.I) and not re.match(r'(?:https?:)?//(?:www\.)?rebornlab\.ru\b', url, re.I)):
        log.append((url, re.sub(r'<[^>]+>', '', m.group(2)).strip()))
        return re.sub(r'\s*↗\s*$', '', m.group(2))
    return m.group(0)


def journal_body(s):
    a = s.find('class="prose')
    if a < 0:
        return s
    b = s.find('</article>', a)
    if b < 0:
        return s
    return s[:a] + unlink_all_part(s[a:b]) + s[b:]


def unlink_all_part(p):
    parts = _SKIP.split(p)
    return ''.join(x if i % 2 else _AFULL.sub(_unlink_all, x) for i, x in enumerate(parts))
