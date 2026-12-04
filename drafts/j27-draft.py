# Черновики статей журнала на /demo/draft-<slug>/ (05.12.2026): python3 -I drafts/j27-draft.py slug1 slug2 … [--push]
# md и картинки статьи — в .gitignore до «публикуй». Сборка: draft:false → build → копия journal/<slug>/ в demo/ (noindex, картинки рядом) → draft:true → build.
import os, re, sys, shutil, subprocess
ROOT = os.path.expanduser('~/WebstormProjects/rebornlab'); os.chdir(ROOT)
slugs = [a for a in sys.argv[1:] if not a.startswith('--')]; push = '--push' in sys.argv
gi = open('.gitignore').read()
for s in slugs:
    for line in (f'content/journal/{s}.md', f'src/assets/journal/{s}*', f'assets/journal/{s}*'):
        if line not in gi.split('\n'): gi += ('' if gi.endswith('\n') else '\n') + line + '\n'
open('.gitignore', 'w').write(gi)
import datetime
MSK = (datetime.datetime.utcnow() + datetime.timedelta(hours=3)).strftime('%Y-%m-%d')
DATES = {}
def flip(s, v):
    p = f'content/journal/{s}.md'; t = open(p).read()
    # дата статьи не позже сегодняшней по Москве (иначе сайт её прячет); после сборки возвращаем как было
    if v == 'false':
        m = re.search(r'^date:\s*(\S+)', t, re.M)
        if m and m.group(1) > MSK: DATES[s] = m.group(1); t = t.replace(m.group(0), 'date: ' + MSK, 1)
    elif s in DATES: t = re.sub(r'^date:\s*\S+', 'date: ' + DATES[s], t, count=1, flags=re.M)
    t = re.sub(r'^draft:.*$', f'draft: {v}', t, count=1, flags=re.M) if re.search(r'^draft:', t, re.M) else t.replace('\n---\n', f'\ndraft: {v}\n---\n', 1)
    open(p, 'w').write(t)
for s in slugs: flip(s, 'false')
try:
    subprocess.run(['node', 'build.mjs'], check=True, stdout=subprocess.DEVNULL)
    for s in slugs:
        d = f'demo/draft-{s}'; os.makedirs(d, exist_ok=True)
        h = open(f'journal/{s}/index.html').read()
        files = sorted(set(re.findall(r'/assets/journal/(' + re.escape(s) + r'[^"?\s)]*)', h)))
        for f in files: shutil.copy(f'src/assets/journal/{f}', f'{d}/{f}')
        h = re.sub(r'/assets/journal/(' + re.escape(s) + r'[^"?\s)]*)(\?v=[0-9a-f]+)?', rf'/demo/draft-{s}/\1', h)
        h = h.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
        open(f'{d}/index.html', 'w').write(h); print('черновик', d, 'картинок', len(files))
finally:
    for s in slugs: flip(s, 'true')
    subprocess.run(['node', 'build.mjs'], check=True, stdout=subprocess.DEVNULL)
    for s in slugs: shutil.rmtree(f'journal/{s}', ignore_errors=True)   # build старые папки статей не чистит — черновик не должен остаться в журнале
gi = open('.gitignore').read()
for s in slugs:
    if f'demo/draft-{s}/' not in gi: gi += f'demo/draft-{s}/\n'
open('.gitignore', 'w').write(gi)
if push:
    for s in slugs:
        subprocess.run(['ssh', 'ru', f'mkdir -p /var/www/rebornlab/demo/draft-{s}'], check=True)
        subprocess.run(['scp', '-q', '-r'] + [f'demo/draft-{s}/{f}' for f in os.listdir(f'demo/draft-{s}')] + [f'ru:/var/www/rebornlab/demo/draft-{s}/'], check=True)
        print('выложено https://rebornlab.ru/demo/draft-' + s + '/')
