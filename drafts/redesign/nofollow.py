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
