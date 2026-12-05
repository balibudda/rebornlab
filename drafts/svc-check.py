# Проверка md-страниц услуг (05.12.2026): объём текста, число вопросов, стоп-фразы ИИ-штампов.
import re, sys, glob, os
BAN = ['комплексный подход','индивидуальный подход','под ключ','команда профессионалов','надёжный партнёр','надежный партнер',
 'в современном мире','в наше время','не просто','играет ключевую роль','важно отметить','стоит отметить','следует отметить','давайте',
 'уникальное решение','широкий спектр','высококвалифицированн','максимальн','гарантируем','лучшие специалисты','в кратчайшие сроки',
 'на высшем уровне','инновацион','синерги','экосистем','погрузимся','разберёмся вместе','безупречн','бесшовн','в эпоху','ключевой фактор',
 'беспрецедент','бесплатн','впн','vpn','—это','лидер','№1','индивидуальный','профессиональн']
files = sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(__file__), '..', 'content', 'services', '*.md')))
for f in files:
    t = open(f, encoding='utf-8').read()
    m = re.match(r'^---\n([\s\S]*?)\n---\n([\s\S]*)$', t); fm, body = (m.group(1), m.group(2)) if m else ('', t)
    parts = re.split(r'\n## Частые вопросы\s*\n', body)
    main = parts[0]; faq = parts[1] if len(parts) > 1 else ''
    clean = lambda s: re.sub(r'```[\s\S]*?```|!\[[^\]]*\]\([^)]*\)|[#*>|`\-]', '', s)
    qs = re.findall(r'^### (.+)$', faq, re.M)
    ans = [len(clean(a).strip()) for a in re.split(r'^### .+$', faq, flags=re.M)[1:]]
    meta = dict(l.split(':', 1) for l in fm.split('\n') if ':' in l)
    low = t.lower()
    bad = [b for b in BAN if b in low]
    # 05.12 ПРАВИЛО Ника: между заголовками минимум 2000 знаков (живые блоки и код не считаются текстом)
    segs = re.split(r'^#{2,3} .*$', main, flags=re.M)[1:]   # основной текст до «Частые вопросы»
    short = [len(clean(re.sub(r'<div[\s\S]*?</div>\s*$', '', x, flags=re.M)).strip()) for x in segs]
    sh = [n for n in short if n < 2000]
    rule = f"разделы<2000: {len(sh)} из {len(short)} (мин {min(short) if short else 0})" if sh else "разделы ок"
    print(f"{os.path.basename(f):28} текст {len(clean(main).strip()):6}  вопросов {len(qs):2}  ответы {min(ans) if ans else 0}-{max(ans) if ans else 0} (сумма {sum(ans)})  title {len(meta.get('title','').strip())}  desc {len(meta.get('description','').strip())}  {'СТОП: '+', '.join(bad) if bad else 'ok'}  {rule}")
