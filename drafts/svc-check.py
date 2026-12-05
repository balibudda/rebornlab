# Проверка md-страниц (услуги и журнал): стоп-фразы, пустые разделы, подсказки по стилю (06.12 — гибко, без порогов в знаках).
# «разделы ок» и отсутствие «СТОП» — обязательны; «СТИЛЬ: …» — подсказки, публикацию не блокируют.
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
    # 06.12 Ник: «норму сделай гибкой и удобной, не привязывайся к количеству знаков». Никаких порогов в знаках:
    # ловим только явные узоры, а не длину. Разделы: плохо, если под заголовком почти пусто (меньше 3 предложений).
    nosent = lambda s: [x for x in re.split(r'(?<=[.!?…])\s+', clean(re.sub(r'<div[\s\S]*?</div>', ' ', s))) if len(x.strip()) > 2]
    segs = re.split(r'^#{2,3} .*$', main, flags=re.M)[1:]
    thin = [k for k, x in enumerate(segs) if len(nosent(x)) < 3]
    rule = f"пустые разделы: {len(thin)} из {len(segs)}" if thin else "разделы ок"
    # Стиль — подсказки, а не запрет: доли от числа предложений/абзацев, без привязки к знакам.
    txt = re.sub(r'```[\s\S]*?```|<div[\s\S]*?</div>|^\|.*$|^!\[.*$', ' ', main, flags=re.M)
    paras = [x for x in re.split(r'\n\s*\n', txt) if x.strip() and not x.lstrip().startswith(('#', '-', '>', '1.', '|'))]
    sents = [x for pp in paras for x in re.split(r'(?<=[.!?…])\s+', re.sub(r'[*`]', '', pp)) if len(x.strip()) > 1]
    ns = max(1, len(sents))
    dashes = len(re.findall(r'\s—\s', txt))
    leads = len(re.findall(r'(?m)^\*\*[^*\n]{2,80}\*\*', txt))
    short = sum(1 for x in sents if len(re.findall(r'[а-яёa-z0-9]+', x.lower())) <= 5) / ns
    lens = [len(re.findall(r'[а-яёa-z0-9]+', x.lower())) for x in sents]
    avg = sum(lens) / ns; sd = (sum((l - avg) ** 2 for l in lens) / ns) ** .5 if lens else 0
    honest = len(re.findall(r'(?i)честн', body))
    LINKS = ['начнём с того', 'теперь о ', 'отдельно про', 'что из этого следует', 'таким образом', 'ниже разбираем', 'причин несколько',
             'разберём по', 'и последнее', 'где тогда', 'парадоксально', 'самое важное собрано', 'подведём итог', 'в заключение']
    starts = [x.strip().lower() for x in sents]   # связки ищем только в начале предложения
    links = [w.strip() for w in LINKS if any(s.startswith(w) for s in starts)]
    is_svc = '/services/' in f
    st = []
    if dashes / ns > 0.2: st.append(f'тире часто: {dashes} на {len(sents)} предложений')
    if leads > 4 and leads / max(1, len(paras)) > 0.2: st.append(f'жирные начала у {leads} абзацев из {len(paras)}')
    if len(sents) > 30 and short < 0.05: st.append(f'почти нет коротких фраз ({short:.0%})')
    if len(sents) > 30 and sd < 4: st.append('предложения одной длины')
    if qs and not 3 <= len(qs) <= 10: st.append(f'вопросов в конце {len(qs)}')
    if is_svc and re.search(r'^>\s*\*\*Коротко', main.lstrip(), re.M): st.append('«Коротко» на услуге')
    if honest > 3: st.append(f'«честно» {honest} раз')
    if links: st.append('служебные связки: ' + '; '.join(links))
    style = 'стиль ок' if not st else 'СТИЛЬ: ' + ', '.join(st)
    print(f"{os.path.basename(f):28} текст {len(clean(main).strip()):6}  вопросов {len(qs):2}  ответы {min(ans) if ans else 0}-{max(ans) if ans else 0} (сумма {sum(ans)})  title {len(meta.get('title','').strip())}  desc {len(meta.get('description','').strip())}  {'СТОП: '+', '.join(bad) if bad else 'ok'}  {rule}  {style}")
