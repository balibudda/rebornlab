#!/usr/bin/env python3
"""Админка rebornlab.ru (05.12.2026, Ник: «хочу сам подправить тексты и картинки журнала и услуг»).
Правит content/journal/*.md и content/services/*.md прямо в рабочей копии сайта на ru, картинки — src/assets/journal|services,
по кнопке «Опубликовать»: git pull → запись → node build.mjs → git commit → git push (ключ /etc/rl-admin/github_key).
Тот же замок, что у rebornlab-pull (/tmp/rebornlab-pull.lock) — сборка и подтяжка не пересекаются.
Служба rl-admin, 127.0.0.1:8130, nginx location ^~ /admin/. Пароль — хэш scrypt в /etc/rl-admin/config.json (сам пароль — в sync.md Ника).
Исходник — rebornlab/drafts/rl-admin/admin.py (выкладка: scp на ru:/opt/rl-admin/admin.py + systemctl restart rl-admin)."""
import os, re, io, json, time, hmac, fcntl, base64, hashlib, secrets, subprocess, datetime, threading, html
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from email.parser import BytesParser
from email.policy import default as email_policy

SITE = '/var/www/rebornlab'
CONF = '/etc/rl-admin/config.json'
STATE = '/var/lib/rl-admin'
LOCK = '/tmp/rebornlab-pull.lock'
ORIGIN = 'https://rebornlab.ru'
TYPES = {'journal': ('content/journal', 'src/assets/journal', '/assets/journal', (1200, 630)),
         'services': ('content/services', 'src/assets/services', '/assets/services', (1200, 675))}
CATS = {'web': 'Сайты', 'seo': 'SEO', 'geo': 'GEO', 'business': 'Бизнес', 'tools': 'Инструменты', 'dev': 'Разработка',
        'cases': 'Кейсы', 'ai': 'AI', 'automation': 'Автоматизация', 'experiments': 'Эксперименты'}
SLUG = re.compile(r'^[a-z0-9][a-z0-9-]{0,79}$')
os.makedirs(STATE, exist_ok=True)
fails = {}          # ip -> [время неудачных входов]
pub_lock = threading.Lock()

def conf():
    return json.load(open(CONF))

def check_pass(p):
    c = conf(); algo, salt, h = c['pass_hash'].split('$')
    d = hashlib.scrypt(p.encode(), salt=base64.b64decode(salt), n=2 ** 14, r=8, p=1, dklen=32)
    return hmac.compare_digest(base64.b64encode(d).decode(), h)

def sessions():
    try: return json.load(open(f'{STATE}/sessions.json'))
    except Exception: return {}

def save_sessions(s):
    now = time.time(); s = {k: v for k, v in s.items() if v > now}
    tmp = f'{STATE}/sessions.json.tmp'; json.dump(s, open(tmp, 'w')); os.chmod(tmp, 0o600); os.replace(tmp, f'{STATE}/sessions.json')

def esc(s): return html.escape(str(s or ''), quote=True)

def slugify(s):
    tr = dict(zip('абвгдеёжзийклмнопрстуфхцчшщъыьэюя', ['a','b','v','g','d','e','e','zh','z','i','y','k','l','m','n','o','p','r','s','t','u','f','h','ts','ch','sh','sch','','y','','e','yu','ya']))
    s = ''.join(tr.get(c, c) for c in s.lower()); s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return s[:60].strip('-') or 'zapis'

def read_md(path):
    t = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n([\s\S]*?)\n---\n?([\s\S]*)$', t)
    if not m: return [], t
    meta = []
    for l in m.group(1).split('\n'):
        i = l.find(':')
        if i > 0: meta.append([l[:i].strip(), l[i + 1:].strip()])
        elif l.strip(): meta.append([None, l])
    return meta, m.group(2)

def write_md(path, meta, body):
    lines = [l if k is None else f'{k}: {v}' for k, v in meta]
    tmp = path + '.tmp'
    open(tmp, 'w', encoding='utf-8').write('---\n' + '\n'.join(lines) + '\n---\n' + body.replace('\r\n', '\n').rstrip() + '\n')
    os.replace(tmp, path)

def mget(meta, k):
    for kk, v in meta:
        if kk == k: return v.strip().strip('"').strip("'")
    return ''

def mset(meta, k, v):
    v = re.sub(r'[\r\n]+', ' ', str(v)).strip()
    for row in meta:
        if row[0] == k: row[1] = v; return
    meta.append([k, v])

def style_check(t, slug, meta, body):
    """06.12 гибкая проверка (drafts/svc-check.py из репо): пустые разделы, частые тире, жирные начала, служебные связки, штампы — без порогов в знаках. Возвращает список подсказок."""
    d = f'/tmp/rl-admin-check/{t}'; os.makedirs(d, exist_ok=True); fp = f'{d}/{slug}.md'
    write_md(fp, [r[:] for r in meta], body)
    try:
        out = subprocess.run(['python3', '-I', os.path.join(SITE, 'drafts/svc-check.py'), fp], capture_output=True, text=True, timeout=30).stdout
    except Exception:
        return []
    probs = []
    m = re.search(r'пустые разделы: (\d+) из (\d+)', out)
    if m: probs.append(f'разделов почти без текста (меньше 3 предложений): {m.group(1)} из {m.group(2)}')
    m = re.search(r'СТИЛЬ: (.+)$', out.strip(), re.M)
    if m: probs += [x.strip() for x in m.group(1).split(',')]
    m = re.search(r'СТОП: ([^ ].*?)  ', out)
    if m: probs.append('ИИ-штампы: ' + m.group(1))
    return probs

def run(cmd, timeout=240):
    r = subprocess.run(cmd, cwd=SITE, capture_output=True, text=True, timeout=timeout, env={**os.environ, 'HOME': '/root'})
    return r.returncode, (r.stdout + r.stderr).strip()

def msk_now(): return datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3)

def publish(t, slug, title):
    """Сборка и выкладка. Возвращает (ok, журнал)."""
    log = []
    with pub_lock, open(LOCK, 'w') as lf:
        for _ in range(120):   # ждём, пока закончит подтяжка (до 2 мин)
            try: fcntl.flock(lf, fcntl.LOCK_EX | fcntl.LOCK_NB); break
            except BlockingIOError: time.sleep(1)
        else: return False, 'Сайт сейчас обновляется — попробуйте через минуту.'
        code, out = run(['git', 'pull', '-q', '--rebase', '--autostash'], 120); log.append(f'Обновление из GitHub: {"ок" if code == 0 else out[-300:]}')
        code, out = run(['node', 'build.mjs'], 300)
        if code: return False, '\n'.join(log + ['Сборка не удалась:', out[-1500:]])
        log.append(out.split('\n')[0])
        d_content, d_src, _, _ = TYPES[t]
        page_dir = 'journal' if t == 'journal' else 'services'
        add = [f'{d_content}/{slug}.md', f'{page_dir}/{slug}']          # исходник и готовая страница
        for base in (d_src, d_src.replace('src/', '', 1)):               # картинки записи: src/assets/… и собранные assets/…
            full = os.path.join(SITE, base)
            if os.path.isdir(full): add += [f'{base}/{f}' for f in os.listdir(full) if f == f'{slug}.jpg' or f.startswith(slug + '-')]
        run(['git', 'add', '--'] + [a for a in add if os.path.exists(os.path.join(SITE, a))])
        run(['git', 'add', '-u'])
        code, out = run(['git', 'diff', '--cached', '--quiet'])
        if code == 0: return True, '\n'.join(log + ['Изменений нет — на сайте уже так.'])
        run(['git', 'commit', '-q', '-m', f'Админка: «{title[:80]}» ({t}/{slug})'])
        for i in range(3):
            code, out = run(['git', 'push', '-q'], 90)
            if code == 0: log.append('Отправлено в GitHub ✓'); break
            run(['git', 'pull', '-q', '--rebase'], 120); time.sleep(3)
        else: return False, '\n'.join(log + ['Не удалось отправить в GitHub (сайт уже обновлён на сервере, отправка повторится при следующей публикации):', out[-500:]])
    return True, '\n'.join(log)

def save_image(t, slug, kind, data, target=''):
    from PIL import Image, ImageOps
    d_content, d_src, url_base, cover = TYPES[t]
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(data))).convert('RGB')
    os.makedirs(os.path.join(SITE, d_src), exist_ok=True)
    if kind == 'cover':
        im = ImageOps.fit(im, cover, Image.LANCZOS, centering=(0.5, 0.4)); name = f'{slug}.jpg'
    else:
        if im.width > 1600: im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
        if kind == 'replace' and re.match(r'^' + re.escape(slug) + r'[a-z0-9.-]*\.(jpg|jpeg|png|webp)$', target):
            name = target
        else:
            n = 1
            while os.path.exists(os.path.join(SITE, d_src, f'{slug}-{n}.jpg')): n += 1
            name = f'{slug}-{n}.jpg'
    p = os.path.join(SITE, d_src, name)
    if name.endswith('.png'): im.save(p, optimize=True)
    elif name.endswith('.webp'): im.save(p, quality=86)
    else: im.save(p, quality=86, optimize=True, progressive=True)
    return name, f'{url_base}/{name}'

CSS = '''*{box-sizing:border-box}body{margin:0;font:15px/1.5 -apple-system,"Segoe UI",Roboto,Arial,sans-serif;background:#f4f3ef;color:#16181b}
a{color:#3a6b00}header{display:flex;gap:18px;align-items:center;padding:14px 22px;background:#101113;color:#edebe6}header b{font-weight:800;letter-spacing:.08em}header b i{color:#c6f24e;font-style:normal}header a{color:#edebe6;text-decoration:none;opacity:.8}header a:hover{opacity:1}header .sp{flex:1}
main{max-width:1240px;margin:0 auto;padding:24px 22px 60px}.tabs{display:flex;gap:8px;margin-bottom:14px}.tabs a{padding:8px 16px;border-radius:20px;border:1px solid #d9d7cf;text-decoration:none;color:#16181b;background:#fff}.tabs a.on{background:#16181b;color:#fff}
.row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}input[type=text],input[type=password],input[type=date],select,textarea{font:inherit;width:100%;padding:10px 12px;border:1px solid #d9d7cf;border-radius:10px;background:#fff;color:#16181b}
textarea{font:14px/1.6 ui-monospace,Menlo,monospace;min-height:560px;resize:vertical}label{display:block;font-size:13px;color:#6b6a64;margin:12px 0 5px}
.btn{display:inline-flex;align-items:center;gap:8px;padding:10px 16px;border-radius:10px;border:1px solid #16181b;background:#16181b;color:#fff;font:inherit;font-weight:600;cursor:pointer;text-decoration:none}.btn.g{background:#fff;color:#16181b}.btn.acc{background:#c6f24e;border-color:#9ac21c;color:#111}
table{width:100%;border-collapse:collapse;background:#fff;border-radius:14px;overflow:hidden}td,th{padding:10px 12px;border-bottom:1px solid #eceae3;text-align:left;vertical-align:top}th{font-size:12px;color:#6b6a64;text-transform:uppercase;letter-spacing:.06em}tr:hover td{background:#fafaf6}
.dr{font-size:12px;padding:2px 8px;border-radius:8px;background:#fde7c2;color:#7a4b00;margin-left:6px}.mut{color:#6b6a64;font-size:13px}
.ed{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:22px;align-items:start}.card{background:#fff;border:1px solid #e3e1d9;border-radius:14px;padding:16px}
.tb{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0}.tb button{font:inherit;font-size:13px;padding:6px 10px;border-radius:8px;border:1px solid #d9d7cf;background:#fff;cursor:pointer}
.ed.one{grid-template-columns:1fr}.seg{display:inline-flex;border:1px solid #d9d7cf;border-radius:9px;overflow:hidden;margin-left:12px}.seg button{font:inherit;font-size:13px;padding:5px 12px;border:0;background:#fff;cursor:pointer}.seg button.on{background:#16181b;color:#fff}.vis{min-height:560px;max-height:75vh;overflow:auto;padding:14px 18px;border:1px solid #d9d7cf;border-radius:10px;background:#fff;font-size:16px;line-height:1.65;outline:none}.vis:focus{border-color:#9ac21c;box-shadow:0 0 0 3px rgba(198,242,78,.25)}.vis h2{font-size:24px;margin:24px 0 8px}.vis h3{font-size:19px;margin:18px 0 6px}.vis h2::before,.vis h3::before,.hb{display:inline-block;font:700 11px/1 ui-monospace,Menlo,monospace;padding:4px 6px;border-radius:6px;margin-right:8px;vertical-align:4px;background:#16181b;color:#c6f24e}.vis h2::before{content:'H2'}.vis h3::before{content:'H3';background:#5b5a55;color:#fff}.hb{vertical-align:1px}.secw{color:#b3261e;font-weight:600}.vis p{margin:0 0 12px}.vis blockquote{margin:12px 0;padding:8px 14px;border-left:3px solid #9ac21c;background:#f7f9ee}.vis blockquote p{margin:0}.vis a{color:#3a6b00;text-decoration:underline}.vis .imgp{text-align:center;cursor:pointer}.vis .imgp img{max-width:100%;max-height:340px;border-radius:10px;display:block;margin:0 auto}.vis .cap{display:block;font-size:13px;color:#6b6a64;margin-top:4px}.raw{margin:12px 0;padding:10px 12px;border:1px dashed #b7b4a8;border-radius:10px;background:#f4f3ef;font-size:13px;color:#6b6a64;user-select:none}.raw .rawl{display:block;font-weight:600;color:#3a6b00;margin-bottom:6px}.raw table{font-size:12px;width:100%}.raw pre{background:#111;color:#c6f24e;padding:8px;border-radius:8px;overflow:auto;font-size:12px}.pv{position:sticky;top:12px;max-height:calc(100vh - 24px);overflow:auto}.pv h2{font-size:22px;margin:22px 0 8px}.pv h3{font-size:18px;margin:18px 0 6px}.pv img{max-width:100%;border-radius:10px}.pv blockquote{margin:12px 0;padding:8px 14px;border-left:3px solid #9ac21c;background:#f7f9ee}.pv pre{background:#111;color:#c6f24e;padding:12px;border-radius:10px;overflow:auto;font-size:13px}.pv table{font-size:13px}.pv .w{padding:10px;border:1px dashed #9ac21c;border-radius:10px;color:#3a6b00;font-size:13px;margin:12px 0}
.imgs{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;margin-top:8px}.imgs div{border:1px solid #e3e1d9;border-radius:10px;overflow:hidden;background:#fafaf6;font-size:12px}.imgs img{display:block;width:100%;height:90px;object-fit:cover}.imgs span{display:block;padding:5px 7px;word-break:break-all}.imgs button{margin:0 7px 7px;font-size:12px;padding:4px 8px;border-radius:6px;border:1px solid #d9d7cf;background:#fff;cursor:pointer}
#log{white-space:pre-wrap;font:13px/1.5 ui-monospace,Menlo,monospace;background:#101113;color:#c6f24e;border-radius:10px;padding:12px;display:none;margin-top:12px}
.login{max-width:380px;margin:12vh auto;background:#fff;padding:28px;border-radius:16px;border:1px solid #e3e1d9}.err{color:#b3261e;margin:8px 0}
@media(max-width:900px){.ed{grid-template-columns:1fr}.pv{position:static;max-height:none}}'''

def page(title, body, auth=True):
    hdr = '<header><b>REBORN <i>LAB</i></b><span>админка</span><span class="sp"></span><a href="/admin/">Записи</a><a href="/" target="_blank">Сайт ↗</a><a href="/admin/logout">Выйти</a></header>' if auth else ''
    return f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{esc(title)} — админка</title><style>{CSS}</style></head><body>{hdr}<main>{body}</main></body></html>'

def list_items(t):
    d = os.path.join(SITE, TYPES[t][0]); out = []
    for f in sorted(os.listdir(d)):
        if not f.endswith('.md'): continue
        meta, _ = read_md(os.path.join(d, f)); s = f[:-3]
        out.append({'s': s, 'title': mget(meta, 'title') or s, 'date': mget(meta, 'date'), 'draft': mget(meta, 'draft') == 'true',
                    'mt': os.path.getmtime(os.path.join(d, f))})
    out.sort(key=lambda x: (x['date'], x['mt']), reverse=True)
    return out

EDIT_JS = r'''
// 05.12: визуальный редактор (как в Word/WordPress) + режим «Код» (markdown). Источник правды — textarea#body, перед сохранением заполняется из визуального.
const ta=document.getElementById('body'),vis=document.getElementById('vis'),pv=document.getElementById('pv'),T=document.body.dataset.t,S=document.body.dataset.s;
let mode='vis';
function e(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;')}
const asrc=u=>u.replace(/^\/assets\/(journal|services|cases)\//,'/admin/img?p=$1/');
function il(s){return e(s).replace(/`([^`]+)`/g,'<code>$1</code>').replace(/\*\*([^*]+)\*\*/g,'<b>$1</b>').replace(/(^|[\s(«])\*([^*\n]+)\*/g,'$1<i>$2</i>').replace(/\[([^\]]+)\]\(([^)\s]+)\)/g,'<a href="$2">$1</a>')}
function raw(b,label,inner){return '<div class="raw" contenteditable="false" data-md="'+encodeURIComponent(b)+'"><span class="rawl">'+label+'</span>'+(inner||'')+'</div>'}
function md(src){return src.replace(/\r/g,'').trim().split(/\n\s*\n/).map(b=>{const L=b.split('\n');
 if(/^```/.test(b))return raw(b,'Код (правится в режиме «Код»)','<pre>'+e(L.filter(l=>!/^```/.test(l)).join('\n'))+'</pre>');
 if(/```/.test(b))return raw(b,'Текст с кодом внутри (правится в режиме «Код»)','<p>'+il(L.filter(l=>!/^```/.test(l)).join(' ')).slice(0,400)+'…</p>');
 if(/^<(div|section|figure|details|aside)\b/.test(b.trim()))return raw(b,'⚡ Живой блок — график, тест или калькулятор. На сайте работает, правится в режиме «Код»');
 if(L.length>1&&L.every(l=>/^\s*\|/.test(l))){const c=l=>l.trim().replace(/^\||\|$/g,'').split('|');const R=L.filter(l=>!/^\s*\|?\s*:?-{2,}/.test(l));return raw(b,'Таблица (правится в режиме «Код»)','<table><tr>'+c(R[0]).map(x=>'<th>'+il(x.trim())+'</th>').join('')+'</tr>'+R.slice(1).map(r=>'<tr>'+c(r).map(x=>'<td>'+il(x.trim())+'</td>').join('')+'</tr>').join('')+'</table>')}
 const im=b.trim().match(/^!\[([^\]]*)\]\(([^)\s]+)\)$/);if(im)return '<p class="imgp"><img src="'+asrc(im[2])+'" data-src="'+e(im[2])+'" alt="'+e(im[1])+'"><span class="cap">'+e(im[1]||'без подписи')+'</span></p>';
 if(/^#{2,3} /.test(b)){const n=b.match(/^#+/)[0].length;return '<h'+n+'>'+il(b.replace(/^#+ /,'').replace(/\n/g,' '))+'</h'+n+'>'}
 if(L.every(l=>/^\s*[-*] /.test(l)))return '<ul>'+L.map(l=>'<li>'+il(l.replace(/^\s*[-*] /,''))+'</li>').join('')+'</ul>';
 if(L.every(l=>/^\s*\d+\. /.test(l)))return '<ol start="'+parseInt(L[0])+'">'+L.map(l=>'<li>'+il(l.replace(/^\s*\d+\. /,''))+'</li>').join('')+'</ol>';
 if(L.every(l=>/^> ?/.test(l)))return '<blockquote><p>'+il(L.map(l=>l.replace(/^> ?/,'')).join(' '))+'</p></blockquote>';
 return '<p>'+il(L.join(' '))+'</p>'}).join('')}
// обратно: визуальный → markdown
function inl(n){let o='';n.childNodes.forEach(c=>{if(c.nodeType===3){o+=c.textContent.replace(/\s+/g,' ');return}if(c.nodeType!==1)return;const t=c.tagName;const x=inl(c);
 if(t==='B'||t==='STRONG')o+=x.trim()?'**'+x.trim()+'**'+(/\s$/.test(x)?' ':''):x;else if(t==='I'||t==='EM')o+=x.trim()?'*'+x.trim()+'*'+(/\s$/.test(x)?' ':''):x;
 else if(t==='A')o+='['+x.trim()+']('+(c.getAttribute('href')||'')+')';else if(t==='CODE')o+='`'+c.textContent+'`';else if(t==='BR')o+=' ';else if(t==='IMG'||(c.classList&&c.classList.contains('cap')))return;else o+=x});return o.replace(/\*\*\*\*/g,'')}
function toMd(root){const out=[];root.childNodes.forEach(n=>{if(n.nodeType===3){if(n.textContent.trim())out.push(n.textContent.trim());return}if(n.nodeType!==1)return;const t=n.tagName;
 if(n.classList.contains('raw')){out.push(decodeURIComponent(n.dataset.md));return}
 const imgs=n.querySelectorAll?[...n.querySelectorAll('img')]:[];
 if(t==='H1'||t==='H2'){const x=inl(n).trim();if(x)out.push('## '+x);return}
 if(/^H[3-6]$/.test(t)){const x=inl(n).trim();if(x)out.push('### '+x);return}
 if(t==='UL'||t==='OL'){const li=[...n.querySelectorAll('li')].map(l=>inl(l).trim()).filter(Boolean);if(li.length)out.push(li.map((x,i)=>(t==='UL'?'- ':(i+(parseInt(n.getAttribute('start'))||1))+'. ')+x).join('\n'));return}
 if(t==='BLOCKQUOTE'){const x=inl(n).trim();if(x)out.push('> '+x);return}
 imgs.forEach(im=>out.push('!['+(im.getAttribute('alt')||'').replace(/[\[\]]/g,'')+']('+(im.dataset.src||im.getAttribute('src'))+')'));
 const x=inl(n).trim();if(x)out.push(x)});return out.join('\n\n')}
function cnt(){const clean=x=>x.replace(/```[\s\S]*?```|<[^>]+>|[#*>|`\-]/g,'').replace(/\s+/g,' ').trim().length;const main=ta.value.split(/\n## Частые вопросы\s*\n/)[0];const segs=main.split(/^#{2,3} .*$/m).slice(1).map(clean);const sh=main.split(/^#{2,3} .*$/m).slice(1).filter(s=>s.replace(/<div[\s\S]*?<\/div>/g,' ').split(/(?<=[.!?…])\s+/).filter(x=>x.replace(/[#*>|`\-\s]/g,'').length>2).length<3).length;
 const plain=main.replace(/```[\s\S]*?```|<div[\s\S]*?<\/div>/g,' ');const dash=(plain.match(/\s—\s/g)||[]).length,dmax=Math.max(1,Math.floor(clean(plain)/1500)),leads=(plain.match(/^\*\*[^*\n]{2,80}\*\*/gm)||[]).length;const sents=plain.split(/\n\s*\n/).filter(p=>p.trim()&&!/^\s*(#|-|>|1\.|\||!\[)/.test(p)).flatMap(p=>p.replace(/[*`]/g,'').split(/(?<=[.!?…])\s+/)).filter(x=>x.trim().length>1);const shortp=Math.round(100*sents.filter(x=>(x.toLowerCase().match(/[а-яёa-z0-9]+/g)||[]).length<=5).length/Math.max(1,sents.length));
 const w=(ok,t)=>ok?t:'<span class="secw">'+t+'</span>';
 document.getElementById('cnt').innerHTML=clean(ta.value)+' знаков · заголовков: '+segs.length+' · '+w(!sh,sh?'пустых разделов: '+sh:'разделы ок')+' · '+w(dash<=Math.max(2,sents.length*0.2),'тире '+dash+' на '+sents.length+' предл.')+' · '+w(leads<=4,'жирных начал '+leads)+' · '+w(sents.length<30||shortp>=5,'коротких фраз '+shortp+'%')}
function syncFromVis(){ta.value=toMd(vis);cnt()}
function render(){vis.innerHTML=md(ta.value)||'<p><br></p>';pv.innerHTML=md(ta.value);cnt()}
document.execCommand('defaultParagraphSeparator',false,'p');
vis.addEventListener('input',syncFromVis);
vis.addEventListener('paste',ev=>{ev.preventDefault();const t=(ev.clipboardData||window.clipboardData).getData('text/plain');document.execCommand('insertText',false,t)});
ta.addEventListener('input',()=>{pv.innerHTML=md(ta.value);cnt()});
function setMode(m){mode=m;if(m==='vis'){render()}else{syncFromVis();pv.innerHTML=md(ta.value)}
 document.getElementById('wv').hidden=m!=='vis';document.getElementById('wc').hidden=m==='vis';document.querySelector('.pv').hidden=m==='vis';document.querySelector('.ed').classList.toggle('one',m==='vis');
 document.querySelectorAll('[data-m]').forEach(b=>b.classList.toggle('on',b.dataset.m===m))}
document.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>setMode(b.dataset.m));
// кнопки: в визуальном — как в Word, в «Коде» — вставляют разметку
function wrap(a,b,ph){const s=ta.selectionStart,en=ta.selectionEnd,sel=ta.value.slice(s,en)||ph;ta.setRangeText(a+sel+b,s,en,'select');ta.focus();pv.innerHTML=md(ta.value)}
function line(p){const s=ta.selectionStart;const ls=ta.value.lastIndexOf('\n',s-1)+1;ta.setRangeText(p,ls,ls,'end');ta.focus();pv.innerHTML=md(ta.value)}
function fmt(tag){vis.focus();document.execCommand('formatBlock',false,tag);syncFromVis()}
document.querySelectorAll('[data-a]').forEach(b=>b.onmousedown=ev=>ev.preventDefault());
document.querySelectorAll('[data-a]').forEach(b=>b.onclick=()=>{const a=b.dataset.a;
 if(a==='img'){up('image');return}
 if(mode==='vis'){vis.focus();
  if(a==='h2')fmt('H2');if(a==='h3')fmt('H3');if(a==='p')fmt('P');if(a==='q')fmt('BLOCKQUOTE');
  if(a==='b')document.execCommand('bold');if(a==='i')document.execCommand('italic');
  if(a==='ul')document.execCommand('insertUnorderedList');if(a==='ol')document.execCommand('insertOrderedList');
  if(a==='a'){const u=prompt('Адрес ссылки (например /services/bitrix/ или https://…). Сначала выделите слова.');if(u)document.execCommand('createLink',false,u)}
  if(a==='un')document.execCommand('unlink');
  syncFromVis();return}
 if(a==='b')wrap('**','**','жирный');if(a==='i')wrap('*','*','курсив');if(a==='h2')line('## ');if(a==='h3')line('### ');if(a==='ul')line('- ');if(a==='ol')line('1. ');if(a==='q')line('> ');
 if(a==='a'){const u=prompt('Адрес ссылки');if(u)wrap('[','](' + u + ')','текст ссылки')}});
const log=document.getElementById('log');
function say(t){log.style.display='block';log.textContent=t}
function insImg(url,cap){if(mode==='vis'){vis.focus();document.execCommand('insertHTML',false,'<p class="imgp"><img src="'+asrc(url)+'" data-src="'+e(url)+'" alt="'+e(cap)+'"><span class="cap">'+e(cap||'без подписи')+'</span></p><p><br></p>');syncFromVis()}
 else{const s=ta.selectionStart;ta.setRangeText('\n\n!['+cap+']('+url+')\n\n',s,s,'end');pv.innerHTML=md(ta.value)}}
async function up(kind,target){const f=document.createElement('input');f.type='file';f.accept='image/*';f.onchange=async()=>{if(!f.files[0])return;const fd=new FormData();fd.append('t',T);fd.append('s',document.getElementById('slug').value);fd.append('kind',kind);fd.append('target',target||'');fd.append('file',f.files[0]);say('Загружаю картинку…');
 const r=await fetch('/admin/upload',{method:'POST',body:fd});const j=await r.json();if(!j.ok){say('Ошибка: '+j.error);return}
 if(kind==='image'){const cap=prompt('Подпись к картинке (что на ней):','')||'';insImg(j.url,cap)}
 else{document.querySelectorAll('img').forEach(i=>{if(i.src.includes(j.name))i.src=i.src.split('&v=')[0]+'&v='+Date.now()})}
 say('Картинка сохранена: '+j.name+'. Нажмите «Сохранить и опубликовать», чтобы она появилась на сайте.');loadImgs()};f.click()}
document.getElementById('cov').onclick=ev=>{ev.preventDefault();up('cover')};
async function loadImgs(){if(mode==='vis')syncFromVis();const r=await fetch('/admin/imgs?t='+T+'&s='+encodeURIComponent(document.getElementById('slug').value)+'&body='+encodeURIComponent((ta.value.match(/\/assets\/[a-z]+\/[^)\s"]+/g)||[]).join(',')));const j=await r.json();
 document.getElementById('imgs').innerHTML=j.items.map(x=>'<div><img src="'+x.thumb+'&v='+Date.now()+'" loading="lazy"><span>'+x.name+(x.cover?' · обложка':'')+'</span>'+(x.can?'<button type="button" data-r="'+x.name+'">Заменить</button>':'<span class="mut">картинка кейса</span>')+'</div>').join('')||'<span class="mut">Картинок пока нет</span>';
 document.querySelectorAll('[data-r]').forEach(b=>b.onclick=()=>up(b.dataset.r===S+'.jpg'?'cover':'replace',b.dataset.r))}
// подпись картинки — по клику
vis.addEventListener('click',ev=>{const p=ev.target.closest('.imgp');if(!p||ev.target.tagName==='A')return;const im=p.querySelector('img');const c=prompt('Подпись к картинке (пусто — оставить; «-» — удалить картинку):',im.getAttribute('alt')||'');if(c===null)return;if(c==='-'){p.remove()}else if(c){im.setAttribute('alt',c);p.querySelector('.cap').textContent=c}syncFromVis()});
render();setMode('vis');loadImgs();
document.getElementById('f').onsubmit=async ev=>{ev.preventDefault();if(mode==='vis')syncFromVis();const btn=document.getElementById('go');btn.disabled=true;say('Сохраняю, собираю сайт и отправляю… это 30–90 секунд.');
 const fd=new FormData(ev.target);if(window.FORCE){fd.append('force','1');window.FORCE=false}const r=await fetch('/admin/save',{method:'POST',body:new URLSearchParams(fd)});const j=await r.json();btn.disabled=false;
 if(j.check){say('⚠ '+j.error);const b=document.createElement('button');b.type='button';b.className='btn g';b.style.marginTop='10px';b.textContent='Опубликовать всё равно';b.onclick=()=>{window.FORCE=true;document.getElementById('go').click()};log.appendChild(document.createElement('br'));log.appendChild(b);return}
 say((j.ok?'✓ Готово. ':'✗ ')+(j.log||j.error||'')+(j.url?'\n\nНа сайте через 1–2 минуты: '+location.origin+j.url:''));if(j.ok&&j.slug&&j.slug!==S)location.href='/admin/edit?t='+T+'&s='+j.slug};
'''

class H(BaseHTTPRequestHandler):
    server_version = 'rl-admin'
    def log_message(self, *a): pass
    def ip(self): return self.headers.get('X-Real-IP') or self.client_address[0]
    def send(self, code, body, ctype='text/html; charset=utf-8', extra=None):
        b = body if isinstance(body, bytes) else body.encode()
        self.send_response(code); self.send_header('Content-Type', ctype); self.send_header('Content-Length', str(len(b)))
        self.send_header('X-Robots-Tag', 'noindex, nofollow'); self.send_header('Cache-Control', 'no-store'); self.send_header('X-Frame-Options', 'DENY')
        for k, v in (extra or {}).items(): self.send_header(k, v)
        self.end_headers(); self.wfile.write(b)
    def json(self, obj, code=200): self.send(code, json.dumps(obj, ensure_ascii=False), 'application/json; charset=utf-8')
    def redirect(self, to, extra=None): self.send(303, '', extra={'Location': to, **(extra or {})})
    def token(self):
        m = re.search(r'(?:^|;\s*)rl_adm=([A-Za-z0-9_-]{20,})', self.headers.get('Cookie', ''))
        return m.group(1) if m else ''
    def authed(self):
        t = self.token(); return bool(t) and sessions().get(t, 0) > time.time()
    def body_bytes(self, limit=16 * 1024 * 1024):
        n = int(self.headers.get('Content-Length') or 0)
        if n > limit: raise ValueError('Слишком большой файл (до 15 МБ)')
        return self.rfile.read(n)
    def form(self):
        return {k: v[0] for k, v in parse_qs(self.body_bytes().decode('utf-8', 'replace'), keep_blank_values=True).items()}

    def do_GET(self):
        u = urlparse(self.path); q = {k: v[0] for k, v in parse_qs(u.query).items()}
        if u.path == '/admin/logout':
            s = sessions(); s.pop(self.token(), None); save_sessions(s)
            return self.redirect('/admin/', {'Set-Cookie': 'rl_adm=; Path=/admin/; Max-Age=0; Secure; HttpOnly; SameSite=Strict'})
        if not self.authed():
            return self.send(200, page('Вход', '<form class="login" method="post" action="/admin/login"><h2 style="margin-top:0">Админка REBORN LAB</h2><label>Пароль</label><input type="password" name="p" autofocus autocomplete="current-password"><p><button class="btn acc">Войти</button></p></form>', False))
        if u.path in ('/admin', '/admin/'):
            t = q.get('t', 'journal'); t = t if t in TYPES else 'journal'; items = list_items(t)
            rows = ''.join(f'<tr><td><a href="/admin/edit?t={t}&s={x["s"]}"><b>{esc(x["title"])}</b></a>{"<span class=dr>черновик</span>" if x["draft"] else ""}<div class="mut">/{"journal" if t == "journal" else "services"}/{x["s"]}/</div></td><td class="mut">{esc(x["date"])}</td><td><a href="/{"journal" if t == "journal" else "services"}/{x["s"]}/" target="_blank">открыть ↗</a></td></tr>' for x in items)
            new = '<a class="btn acc" href="/admin/edit?t=journal&s=">+ Новая запись</a>' if t == 'journal' else ''
            body = f'<div class="row" style="justify-content:space-between;margin-bottom:14px"><div class="tabs"><a class="{"on" if t == "journal" else ""}" href="/admin/?t=journal">Журнал</a><a class="{"on" if t == "services" else ""}" href="/admin/?t=services">Услуги</a></div>{new}</div><input type="text" placeholder="Поиск по заголовку…" oninput="for(const r of document.querySelectorAll(\'tbody tr\'))r.hidden=!r.textContent.toLowerCase().includes(this.value.toLowerCase())" style="margin-bottom:12px"><table><thead><tr><th>Заголовок</th><th>Дата</th><th></th></tr></thead><tbody>{rows}</tbody></table>'
            return self.send(200, page('Записи', body))
        if u.path == '/admin/edit':
            t = q.get('t'); s = q.get('s', '')
            if t not in TYPES or (s and not SLUG.match(s)): return self.send(404, page('Нет', '<p>Нет такой записи.</p>'))
            path = os.path.join(SITE, TYPES[t][0], s + '.md')
            if s and not os.path.exists(path): return self.send(404, page('Нет', '<p>Нет такой записи.</p>'))
            meta, body = read_md(path) if s else ([], '> **Коротко.** \n\n## Первый раздел\n\nТекст.')
            g = lambda k: esc(mget(meta, k))
            date = mget(meta, 'date') or msk_now().strftime('%Y-%m-%d')
            if t == 'journal':
                cat = mget(meta, 'category') or 'web'
                extra = f'''<div class="row"><div style="flex:1"><label>Дата</label><input type="date" name="date" value="{esc(date)}"></div><div style="flex:1"><label>Рубрика</label><select name="category">{''.join(f'<option value="{k}"{" selected" if k == cat else ""}>{v}</option>' for k, v in CATS.items())}</select></div>
                <div style="flex:1"><label>&nbsp;</label><label style="color:#16181b;font-size:15px"><input type="checkbox" name="draft" value="1"{" checked" if mget(meta, "draft") == "true" or not s else ""}> черновик (не показывать на сайте)</label></div></div>'''
            else:
                extra = f'<label>Подзаголовок под H1 (lead)</label><input type="text" name="lead" value="{g("lead")}"><label>Короткое имя (крошки, меню)</label><input type="text" name="crumb" value="{g("crumb")}">'
            url = f'/{"journal" if t == "journal" else "services"}/{s}/'
            body_html = f'''<form id="f"><input type="hidden" name="t" value="{t}"><input type="hidden" id="slug" name="s" value="{esc(s)}">
            <div class="row" style="justify-content:space-between"><h2 style="margin:0">{esc(mget(meta, "title")) or "Новая запись"}</h2><div class="row">{f'<a class="btn g" href="{url}" target="_blank">Открыть на сайте ↗</a>' if s else ''}<button class="btn acc" id="go">Сохранить и опубликовать</button></div></div>
            <div id="log"></div>
            <div class="ed" style="margin-top:14px"><div>
            <div class="card"><label>Заголовок для поиска (title, до 70 знаков)</label><input type="text" name="title" value="{g("title")}" required maxlength="140">
            <label><b class="hb">H1</b> Главный заголовок страницы (он один, крупный вверху) — слова в *звёздочках* выделяются цветом</label><input type="text" name="h1" value="{g("h1")}">
            <label>Описание (description, до 160 знаков)</label><input type="text" name="description" value="{g("description")}" maxlength="300">{extra}</div>
            <div class="card" style="margin-top:14px"><div class="row" style="justify-content:space-between"><div class="row"><b>Текст</b><span class="seg"><button type="button" data-m="vis" class="on">Визуально</button><button type="button" data-m="code">Код</button></span></div><span class="mut" id="cnt"></span></div>
            <div class="tb"><button type="button" data-a="h2" title="Заголовок раздела — H2">Заголовок H2</button><button type="button" data-a="h3" title="Подзаголовок внутри раздела — H3">Подзаголовок H3</button><button type="button" data-a="p">Обычный текст</button><button type="button" data-a="b"><b>Ж</b></button><button type="button" data-a="i"><i>К</i></button><button type="button" data-a="ul">• Список</button><button type="button" data-a="ol">1. Список</button><button type="button" data-a="q">❝ Цитата</button><button type="button" data-a="a">🔗 Ссылка</button><button type="button" data-a="un">Убрать ссылку</button><button type="button" data-a="img">🖼 Картинка в текст</button></div>
            <div id="wv"><div id="vis" class="vis" contenteditable="true" spellcheck="true"></div><p class="mut">Пишите как в Word: выделите слова и нажмите кнопку. Клик по картинке — поменять подпись или удалить её (напишите «-»). Серые блоки — живые графики, тесты и таблицы: здесь они защищены от случайной правки, менять их можно в режиме «Код».</p></div>
            <div id="wc" hidden><textarea id="body" name="body" spellcheck="true">{esc(body)}</textarea><p class="mut">Режим для тонкой правки: пустая строка — новый абзац, **жирный**, *курсив*, «## » — заголовок, «- » — список.</p></div></div>
            <div class="card" style="margin-top:14px"><div class="row" style="justify-content:space-between"><b>Картинки</b><button class="btn g" id="cov">Загрузить обложку</button></div><p class="mut">Обложка обрезается до {TYPES[t][3][0]}×{TYPES[t][3][1]}. Картинки в текст — до 1600 px по ширине.</p><div class="imgs" id="imgs"></div></div>
            </div><div class="card pv"><b>Предпросмотр</b><div id="pv"></div></div></div></form><script>{EDIT_JS}</script>'''
            return self.send(200, page(mget(meta, 'title') or 'Новая запись', body_html.replace('<body>', '')).replace('<body>', f'<body data-t="{t}" data-s="{esc(s)}">', 1))
        if u.path == '/admin/img':
            p = q.get('p', '')
            if not re.match(r'^(journal|services|cases)/[a-z0-9._-]+\.(jpg|jpeg|png|webp)$', p): return self.send(404, 'нет')
            f = os.path.join(SITE, 'src/assets', p)
            if not os.path.exists(f): return self.send(404, 'нет')
            return self.send(200, open(f, 'rb').read(), 'image/' + ('jpeg' if p.endswith(('jpg', 'jpeg')) else p.rsplit('.', 1)[1]))
        if u.path == '/admin/imgs':
            t = q.get('t'); s = q.get('s', '')
            if t not in TYPES or (s and not SLUG.match(s)): return self.json({'items': []})
            d_src = TYPES[t][1]; names = []
            if s and os.path.isdir(os.path.join(SITE, d_src)):
                names += sorted(f for f in os.listdir(os.path.join(SITE, d_src)) if f.startswith(s) and re.match(r'^[a-z0-9._-]+\.(jpg|jpeg|png|webp)$', f))
            items = [{'name': n, 'thumb': f'/admin/img?p={d_src.split("/")[-1]}/{n}', 'can': True, 'cover': n == s + '.jpg'} for n in names]
            for ref in (q.get('body') or '').split(','):
                m = re.match(r'^/assets/(journal|services|cases)/([a-z0-9._-]+)', ref)
                if m and m.group(2) not in names:
                    items.append({'name': m.group(2), 'thumb': f'/admin/img?p={m.group(1)}/{m.group(2)}', 'can': False, 'cover': False}); names.append(m.group(2))
            return self.json({'items': items})
        self.send(404, page('Нет', '<p>Нет такой страницы.</p>'))

    def do_POST(self):
        u = urlparse(self.path); ip = self.ip()
        if self.headers.get('Origin', ORIGIN) != ORIGIN: return self.send(403, 'Неверный источник запроса')
        if u.path == '/admin/login':
            now = time.time(); fl = [x for x in fails.get(ip, []) if now - x < 900]; fails[ip] = fl
            if len(fl) >= 5: return self.send(200, page('Вход', '<div class="login"><p class="err">Слишком много попыток. Подождите 15 минут.</p></div>', False))
            p = self.form().get('p', '')
            if p and check_pass(p):
                fails.pop(ip, None); tok = secrets.token_urlsafe(32); s = sessions(); s[tok] = time.time() + 30 * 86400; save_sessions(s)
                return self.redirect('/admin/', {'Set-Cookie': f'rl_adm={tok}; Path=/admin/; Max-Age={30 * 86400}; Secure; HttpOnly; SameSite=Strict'})
            fails[ip] = fl + [now]; time.sleep(1)
            return self.send(200, page('Вход', '<form class="login" method="post" action="/admin/login"><h2 style="margin-top:0">Админка REBORN LAB</h2><p class="err">Неверный пароль.</p><label>Пароль</label><input type="password" name="p" autofocus><p><button class="btn acc">Войти</button></p></form>', False))
        if not self.authed(): return self.json({'ok': False, 'error': 'Сессия закончилась — войдите заново.'}, 401)
        try:
            if u.path == '/admin/upload':
                raw = self.body_bytes()
                msg = BytesParser(policy=email_policy).parsebytes(b'Content-Type: ' + self.headers.get('Content-Type', '').encode() + b'\r\n\r\n' + raw)
                f = {}; data = b''
                for part in msg.iter_parts():
                    n = part.get_param('name', header='content-disposition')
                    if part.get_filename(): data = part.get_payload(decode=True)
                    else: f[n] = part.get_content().strip()
                t, s = f.get('t'), f.get('s', '')
                if t not in TYPES: return self.json({'ok': False, 'error': 'Неизвестный раздел'})
                if not s: return self.json({'ok': False, 'error': 'Сначала сохраните запись (кнопка «Сохранить и опубликовать»), потом добавляйте картинки.'})
                if not SLUG.match(s) or not data: return self.json({'ok': False, 'error': 'Нет файла'})
                name, url = save_image(t, s, f.get('kind', 'image'), data, f.get('target', ''))
                return self.json({'ok': True, 'name': name, 'url': url})
            if u.path == '/admin/save':
                f = self.form(); t = f.get('t'); s = f.get('s', '')
                if t not in TYPES: return self.json({'ok': False, 'error': 'Неизвестный раздел'})
                title = (f.get('title') or '').strip()
                if not title: return self.json({'ok': False, 'error': 'Нужен заголовок'})
                d = os.path.join(SITE, TYPES[t][0])
                if not s:
                    if t != 'journal': return self.json({'ok': False, 'error': 'Новые услуги добавляет Claude'})
                    base = slugify(title); s = base; n = 2
                    while os.path.exists(os.path.join(d, s + '.md')): s = f'{base}-{n}'; n += 1
                    meta = [['title', title], ['h1', ''], ['description', ''], ['date', ''], ['category', 'web'], ['draft', 'true']]
                else:
                    if not SLUG.match(s) or not os.path.exists(os.path.join(d, s + '.md')): return self.json({'ok': False, 'error': 'Нет такой записи'})
                    meta, _ = read_md(os.path.join(d, s + '.md'))
                mset(meta, 'title', title)
                for k in ('h1', 'description') + (('lead', 'crumb') if t == 'services' else ()):
                    if k in f: mset(meta, k, f[k])
                if t == 'journal':
                    if re.match(r'^\d{4}-\d{2}-\d{2}$', f.get('date', '')): mset(meta, 'date', f['date'])
                    if f.get('category') in CATS: mset(meta, 'category', f['category'])
                    mset(meta, 'draft', 'true' if f.get('draft') else 'false')
                    if not mget(meta, 'time') and f.get('draft') != '1': mset(meta, 'time', '"' + msk_now().strftime('%H:%M') + '"')
                is_draft = t == 'journal' and mget(meta, 'draft') == 'true'
                if not is_draft and f.get('force') != '1':
                    probs = style_check(t, s, meta, f.get('body', ''))
                    if probs:
                        return self.json({'ok': False, 'check': True, 'error': 'Подсказки перед публикацией (не запрет — посмотрите, нет ли машинного узора: пустые разделы, частые тире, жирные начала, служебные связки, штампы):\n• ' + '\n• '.join(probs) + '\n\nИсправьте или нажмите «Опубликовать всё равно».'})
                write_md(os.path.join(d, s + '.md'), meta, f.get('body', ''))
                ok, log = publish(t, s, title)
                url = f'/{"journal" if t == "journal" else "services"}/{s}/'
                draft = t == 'journal' and mget(meta, 'draft') == 'true'
                return self.json({'ok': ok, 'log': log + ('\n\nЗапись — черновик: на сайте её не видно, пока не снимете галочку.' if draft else ''), 'url': None if draft else url, 'slug': s})
        except Exception as e:
            return self.json({'ok': False, 'error': f'{type(e).__name__}: {e}'})
        self.send(404, 'нет')

if __name__ == '__main__':
    ThreadingHTTPServer(('127.0.0.1', 8130), H).serve_forever()
