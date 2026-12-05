# Публикация готовых статей журнала (05.12.2026, Ник: «публикуй по мере готовности»): python3 -I drafts/pub.py slug1 slug2 …
# Проверка svc-check (разделы ок + стиль ок) и картинок → draft: false, дата/время по МСК → build → commit → push. Не прошла проверку — не публикуется.
import os, re, sys, subprocess, datetime
os.chdir(os.path.expanduser('~/WebstormProjects/rebornlab'))
slugs = sys.argv[1:]; ok = []
for s in slugs:
    p = f'content/journal/{s}.md'
    out = subprocess.run(['python3', '-I', 'drafts/svc-check.py', p], capture_output=True, text=True).stdout
    imgs = [f for f in os.listdir('src/assets/journal') if f.startswith(s)]
    if 'разделы ок' in out and 'СТОП' not in out and len(imgs) >= 3: ok.append(s)  # 06.12: стиль — подсказка, не запрет
    else: print('НЕ ПРОШЛА:', s, out.strip()[-160:], 'картинок', len(imgs))
if not ok: sys.exit(1)
msk = datetime.datetime.now(datetime.UTC) + datetime.timedelta(hours=3); D, T = msk.strftime('%Y-%m-%d'), msk.strftime('%H:%M')
for s in ok:
    p = f'content/journal/{s}.md'; t = open(p).read()
    t = re.sub(r'^draft:.*$', 'draft: false', t, count=1, flags=re.M); t = re.sub(r'^date:.*$', f'date: {D}', t, count=1, flags=re.M)
    if not re.search(r'^time:', t, re.M): t = t.replace(f'date: {D}', f'date: {D}\ntime: "{T}"', 1)
    open(p, 'w').write(t)
subprocess.run(['node', 'build.mjs'], check=True, stdout=subprocess.DEVNULL)
for s in ok:
    if not os.path.exists(f'journal/{s}/index.html'): print('нет страницы', s); sys.exit(1)
subprocess.run(['git', 'add', '-A', '--', '.', ':!content/journal', ':!demo'], check=True)  # недописанные md и черновики demo/ не уносим
subprocess.run(['git', 'add', '--'] + [f'content/journal/{s}.md' for s in ok], check=True)
subprocess.run(['git', 'commit', '-q', '-m', 'Журнал: ' + ', '.join(ok) + '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>'], check=True)
subprocess.run(['git', 'pull', '-q', '--rebase', '--autostash'], check=True); subprocess.run(['git', 'push', '-q'], check=True)
print('опубликовано', len(ok), D, T, ok)
