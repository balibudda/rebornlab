/* 08.11: метки антиспама для заявок (время на странице, было ли движение) */
var RL_T0 = Date.now(), RL_HUMAN = false; ['mousemove', 'touchstart', 'keydown', 'scroll'].forEach(function (ev) { window.addEventListener(ev, function () { RL_HUMAN = true; }, {once: true, passive: true}); });
// REBORN LAB — small, dependency-free interactions.
(function () {
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- hero: «idea → system → product» ----------
  // Points drift in from the left as loose ideas, link up into a network in the middle
  // and lock into an ordered grid (a product) on the right. One canvas, ~80 points.
  var cv = document.getElementById('lab');
  if (cv && cv.getContext) {
    var ctx = cv.getContext('2d'), W = 0, H = 0, dpr = Math.min(window.devicePixelRatio || 1, 2), pts = [], run = true, t0 = 0;
    var N = window.innerWidth < 760 ? 46 : 84;
    function size() {
      W = cv.clientWidth; H = cv.clientHeight;
      cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    function seed(p, start) {
      p.x = start ? Math.random() * W : -20 - Math.random() * W * 0.3;
      p.y = H * (0.12 + Math.random() * 0.76);
      p.vy = (Math.random() - 0.5) * 0.25;
      p.sp = 0.25 + Math.random() * 0.45;
      var cols = 6, rows = 5, i = Math.floor(Math.random() * cols * rows);
      p.gx = W * 0.66 + (i % cols) * (W * 0.05);           // grid target on the right
      p.gy = H * 0.26 + Math.floor(i / cols) * (H * 0.11);
    }
    function init() { size(); pts = []; for (var i = 0; i < N; i++) { var p = {}; seed(p, true); pts.push(p); } }
    function step(ts) {
      if (!run) return;
      var dt = Math.min(32, ts - (t0 || ts)); t0 = ts;
      ctx.clearRect(0, 0, W, H);
      for (var i = 0; i < pts.length; i++) {
        var p = pts[i], k = Math.max(0, (p.x - W * 0.5) / (W * 0.25)); // 0 = free, 1 = locked to grid
        k = Math.min(1, k);
        p.x += p.sp * dt * 0.06 * (1 - k * 0.85);
        p.y += p.vy * dt * 0.06 * (1 - k);
        if (k > 0) { p.x += (p.gx - p.x) * 0.02 * k; p.y += (p.gy - p.y) * 0.03 * k; }
        if (p.x > W + 30 || (k >= 1 && Math.random() < 0.0015)) seed(p, false);
        p.k = k;
      }
      // links: only in the «system» band, fade out in the ordered product zone
      for (var a = 0; a < pts.length; a++) {
        for (var b = a + 1; b < pts.length; b++) {
          var A = pts[a], B = pts[b], dx = A.x - B.x, dy = A.y - B.y, d = dx * dx + dy * dy, lim = 120 * 120;
          if (d < lim) {
            var mid = (A.x + B.x) / 2 / W, band = Math.max(0, 1 - Math.abs(mid - 0.52) / 0.32);
            var al = (1 - d / lim) * 0.35 * band;
            if (al > 0.01) { ctx.strokeStyle = 'rgba(237,235,230,' + al + ')'; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(A.x, A.y); ctx.lineTo(B.x, B.y); ctx.stroke(); }
          }
        }
      }
      for (var j = 0; j < pts.length; j++) {
        var q = pts[j], acc = q.k > 0.6;
        ctx.fillStyle = acc ? 'rgba(198,242,78,' + (0.35 + 0.55 * q.k) + ')' : 'rgba(237,235,230,0.55)';
        if (acc) { ctx.fillRect(q.x - 2.5, q.y - 2.5, 5, 5); } else { ctx.beginPath(); ctx.arc(q.x, q.y, 1.8, 0, 6.283); ctx.fill(); }
      }
      requestAnimationFrame(step);
    }
    init();
    window.addEventListener('resize', function () { init(); });
    if (reduce) { for (var s = 0; s < 400; s++) { run = true; } step(16); run = false; }
    else {
      requestAnimationFrame(step);
      if ('IntersectionObserver' in window) {
        new IntersectionObserver(function (e) { var vis = e[0].isIntersecting; if (vis && !run) { run = true; t0 = 0; requestAnimationFrame(step); } run = vis; }).observe(cv);
      }
    }
  }

  // ---------- reveal on scroll ----------
  var els = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
    els.forEach(function (e) { io.observe(e); });
  } else { els.forEach(function (e) { e.classList.add('in'); }); }

  // ---------- mobile menu ----------
  var hdr = document.querySelector('.hdr'), burger = document.querySelector('.burger');
  // 30.11 (Ник): меню закрывается по пункту, по ✕, по тапу мимо, по Esc; фон затемняется
  if (burger && hdr) {
    var veil = document.createElement('div'); veil.className = 'nav-veil'; document.body.appendChild(veil);
    var setMenu = function (o) {
      hdr.classList.toggle('open', o); document.documentElement.classList.toggle('menu-open', o);
      burger.setAttribute('aria-expanded', o); burger.setAttribute('aria-label', o ? 'Закрыть меню' : 'Меню');
    };
    burger.addEventListener('click', function () { setMenu(!hdr.classList.contains('open')); });
    veil.addEventListener('click', function () { setMenu(false); });
    hdr.querySelectorAll('.nav a').forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && hdr.classList.contains('open')) setMenu(false); });
    window.addEventListener('resize', function () { if (window.innerWidth > 1239 && hdr.classList.contains('open')) setMenu(false); });
  }

  // ---------- product system diagram ----------
  var info = document.getElementById('node-info');
  document.querySelectorAll('.node').forEach(function (n) {
    n.addEventListener('click', function () {
      document.querySelectorAll('.node').forEach(function (x) { x.classList.toggle('on', x === n); });
      if (info) info.textContent = n.getAttribute('data-info');
    });
  });

  // ---------- task form: chips + send ----------
  document.querySelectorAll('[data-chips]').forEach(function (row) {
    row.addEventListener('click', function (e) {
      var b = e.target.closest('.chip'); if (!b) return;
      b.classList.toggle('on');
    });
  });
  // 13.11 (Ник: «маркировка номера»): маска телефона и проверка контакта во всех формах
  function RL_FMT_PHONE(v) { var d = v.replace(/\D/g, ''); if (!d) return ''; if (d[0] === '8' && d.length > 1) d = '7' + d.slice(1); else if (d[0] === '9') d = '7' + d;
    if (d[0] !== '7') return '+' + d.slice(0, 15); d = d.slice(0, 11); var o = '+7'; if (d.length > 1) o += ' (' + d.slice(1, 4); if (d.length >= 4) o += ')';
    if (d.length > 4) o += ' ' + d.slice(4, 7); if (d.length > 7) o += '-' + d.slice(7, 9); if (d.length > 9) o += '-' + d.slice(9, 11); return o; }
  function RL_CONTACT_ERR(v, kind) { var d = v.replace(/\D/g, ''), ph = d.length >= 11 && d.length <= 15, em = /^[^\s@]+@[^\s@]+\.[a-zа-я]{2,}$/i.test(v), tg = /^@?[A-Za-z][A-Za-z0-9_]{4,31}$/.test(v);
    if (kind === 'WhatsApp') return ph ? '' : 'Введите номер WhatsApp полностью, например +7 (999) 123-45-67';
    if (kind === 'Telegram') return (tg || ph) ? '' : 'Укажите ник Telegram (@ivan_petrov) или номер телефона';
    if (kind === 'Почта') return em ? '' : 'Укажите почту, например name@mail.ru';
    return (em || ph || /^@[A-Za-z][A-Za-z0-9_]{4,31}$/.test(v)) ? '' : 'Укажите почту, @ник Telegram или телефон +7 (999) 123-45-67'; }
  window.RL_FMT_PHONE = RL_FMT_PHONE; window.RL_CONTACT_ERR = RL_CONTACT_ERR;
  document.querySelectorAll('form[data-lead] input[name=contact]').forEach(function (ci) {   // номер начали вводить цифрами — сразу маска
    ci.addEventListener('input', function () { var v = ci.value; if (/^[+\d8(]/.test(v) && !/[@a-zа-яё]/i.test(v)) ci.value = RL_FMT_PHONE(v); ci.classList.remove('bad'); });
  });
  document.querySelectorAll('form[data-lead]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var topics = [].map.call(f.querySelectorAll('.chip.on'), function (c) { return c.textContent; });
      var text = (f.querySelector('textarea') || {}).value || '';
      var contact = (f.querySelector('input[name=contact]') || {}).value || '';
      var ok = f.querySelector('.ok-msg'), btn = f.querySelector('button[type=submit]');
      if (text.trim().length < 5 && !topics.length) { f.querySelector('textarea').focus(); return; }
      var ci = f.querySelector('input[name=contact]'), cerr = RL_CONTACT_ERR(contact.trim(), '');
      if (cerr) { if (ci) { ci.focus(); ci.classList.add('bad'); ci.setCustomValidity(cerr); ci.reportValidity(); setTimeout(function () { ci.setCustomValidity(''); }, 3000); } return; }
      var ag = f.querySelector('input[name=agree]');
      if (ag && !ag.checked) { f.classList.add('need-agree'); ag.focus(); return; }
      f.classList.remove('need-agree');
      btn.disabled = true; btn.textContent = 'Отправляю…';
      var payload = { topics: topics, text: text.trim(), contact: contact.trim(), page: location.pathname, agree: true, hp: (f.querySelector('input[name=company]') || {}).value || '', k: RL_T0.toString(36), t: Date.now() - RL_T0, h: RL_HUMAN ? 1 : 0 };   // 08.11: метки антиспама
      fetch('/api/lead', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) })
        .then(function (r) { if (!r.ok) throw 0; ok.style.display = 'block'; f.reset(); f.querySelectorAll('.chip.on').forEach(function (c) { c.classList.remove('on'); }); if (window.ym && window.RL_METRIKA) ym(window.RL_METRIKA, 'reachGoal', 'lead'); })
        .catch(function () { window.open('https://t.me/Reborn_Lab', '_blank'); })
        .then(function () { btn.disabled = false; btn.textContent = btn.getAttribute('data-label'); });
    });
  });
  document.querySelectorAll('input[name=agree]').forEach(function (a) { a.addEventListener('change', function () { if (a.checked) a.closest('form').classList.remove('need-agree'); }); });

  // ---------- cookie: Метрика грузится сразу (16.11, Ник), плашка — только уведомление ----------
  var ck = document.getElementById('cookie'), agreed = false;
  try { agreed = localStorage.getItem('rl_cookie_ok') === '1'; } catch (e) {}
  window.RL_LOAD_METRIKA && window.RL_LOAD_METRIKA();
  if (!agreed && ck) {
    ck.hidden = false;
    // 12.11: плашка не должна закрывать кнопки форм — под неё отступ, а при заполнении формы она уезжает наверх и становится маленькой
    var ckPad = function () { document.body.style.paddingBottom = ck.hidden ? '' : (ck.offsetHeight + 32) + 'px'; };
    ckPad(); addEventListener('resize', ckPad);
    document.addEventListener('focusin', function (e) { if (!ck.hidden && e.target.closest && e.target.closest('form') && !e.target.closest('.cookie')) { ck.classList.add('mini'); ckPad(); } });
    document.getElementById('cookie-ok').addEventListener('click', function () {
      try { localStorage.setItem('rl_cookie_ok', '1'); } catch (e) {}
      ck.hidden = true; ckPad();
    });
  }

  document.querySelectorAll('[data-goal]').forEach(function (a) {
    a.addEventListener('click', function () { if (window.ym && window.RL_METRIKA) ym(window.RL_METRIKA, 'reachGoal', a.getAttribute('data-goal')); });
  });
})();

// 09.11: живые цифры в блоке «Ситуация с Бегет» на главной
(function () {
  var p = document.getElementById('bnow-p'); if (!p || !window.fetch) return;
  fetch('https://api.rebornlab.ru/beget.json', { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (d) {
    if (!d || !d.sites_total || d.sites_up == null || !d.ips_total_all) return;
    p.innerHTML = 'По нашим замерам отвечает <b>' + d.hosting_up_all + ' из ' + d.ips_total_all + '</b> адресов серверов, открывается <b>' + d.sites_up + ' из ' + d.sites_total + '</b> сайтов выборки.';
  }).catch(function () {});
})();

/*SEARCH-CORE:START*/
// 05.12 (Ник: «умный поиск… прогони как можно сильней»): раскладка (зрз → php), опечатки, латиница, синонимы, начало слова, полный текст (search-x.json)
var RLS = (function () {
  var EN = "qwertyuiop[]asdfghjkl;'zxcvbnm,.`", RU = 'йцукенгшщзхъфывапролджэячсмитьбюё';
  function swap(s) { var lat = /[a-z]/.test(s), a = lat ? EN : RU, b = lat ? RU : EN, o = ''; for (var i = 0; i < s.length; i++) { var j = a.indexOf(s[i]); o += j >= 0 ? b[j] : s[i]; } return o.replace(/ё/g, 'е'); }
  var TR = [['shch', 'щ'], ['sch', 'щ'], ['yo', 'е'], ['zh', 'ж'], ['kh', 'х'], ['ts', 'ц'], ['ch', 'ч'], ['sh', 'ш'], ['yu', 'ю'], ['ya', 'я'], ['iy', 'ий'], ['yy', 'ый'], ['a', 'а'], ['b', 'б'], ['v', 'в'], ['g', 'г'], ['d', 'д'], ['e', 'е'], ['z', 'з'], ['i', 'и'], ['j', 'й'], ['y', 'ы'], ['k', 'к'], ['l', 'л'], ['m', 'м'], ['n', 'н'], ['o', 'о'], ['p', 'п'], ['r', 'р'], ['s', 'с'], ['t', 'т'], ['u', 'у'], ['f', 'ф'], ['h', 'х'], ['c', 'к'], ['w', 'в'], ['x', 'кс'], ['q', 'к']];
  function translit(s) { var o = '', i = 0; while (i < s.length) { var ok = 0; for (var k = 0; k < TR.length; k++) if (s.substr(i, TR[k][0].length) === TR[k][0]) { o += TR[k][1]; i += TR[k][0].length; ok = 1; break; } if (!ok) { o += s[i]; i++; } } return o; }
  var SYN = [['php', 'пхп'], ['wordpress', 'вордпресс', 'вордпрес', 'wp', 'вп'], ['битрикс', 'bitrix', 'битрих'], ['бегет', 'beget', 'багет'], ['хостинг', 'hosting', 'хостер'], ['vps', 'впс', 'vds', 'впс', 'виртуальный сервер'], ['ssl', 'ссл', 'сертификат', 'https'], ['dns', 'днс'], ['seo', 'сео', 'продвижение', 'раскрутка'], ['cms', 'цмс', 'движок'],
    ['ozon', 'озон'], ['wildberries', 'вайлдберриз', 'вайлдбериз', 'валберис', 'валдберис', 'вб', 'wb'], ['маркетплейс', 'маркетплейсы', 'marketplace', 'мп'], ['яндекс', 'yandex', 'ya'], ['маркет', 'market'], ['нейросеть', 'нейросети', 'ии', 'ai', 'gpt', 'чатгпт', 'chatgpt', 'искусственный интеллект'],
    ['claude', 'клод', 'клауд'], ['юнит', 'unit'], ['экономика', 'economics', 'economy'], ['timeweb', 'таймвеб', 'тайм веб'], ['regru', 'reg', 'регру', 'рег'], ['sprinthost', 'спринтхост'], ['всплывающие', 'попап', 'popup', 'поп-ап', 'попапы'], ['reels', 'рилс', 'рилсы', 'shorts', 'шортс', 'клипы'], ['macbook', 'макбук', 'мак', 'mac'], ['programmatic', 'программатик'], ['поддержка', 'техподдержка', 'сопровождение', 'обслуживание'], ['разработчик', 'фрилансер', 'программист', 'подрядчик', 'вебмастер'], ['оплата', 'платежи', 'платеж', 'payment', 'эквайринг'], ['архив', 'archive', 'wayback', 'webarchive'], ['вайбкодинг', 'vibe', 'вайб'], ['промпт', 'промт', 'prompt', 'запрос'], ['фз', 'закон'], ['ozon', 'озон'], ['ндс', 'vat', 'налог'], ['усн', 'упрощенка', 'упрощенке'], ['gemini', 'гемини', 'джемини'], ['yandexgpt', 'яндексгпт', 'алиса'], ['telegram', 'телеграм', 'телеграмм', 'тг', 'tg'], ['modx', 'модх', 'модикс'], ['joomla', 'джумла'], ['tilda', 'тильда'], ['домен', 'domain'], ['почта', 'mail', 'email', 'емейл', 'имейл'],
    ['копия', 'бэкап', 'бекап', 'backup', 'резервная'], ['vpn', 'впн'], ['api', 'апи'], ['сайт', 'site', 'сайты'], ['ошибка', 'error', 'ошибки'], ['лендинг', 'landing', 'одностраничник'], ['магазин', 'shop', 'интернет-магазин'], ['woocommerce', 'вукоммерс'], ['git', 'гит', 'github', 'гитхаб'],
    ['взлом', 'взломали', 'хакеры', 'вирус', 'троян'], ['цена', 'стоимость', 'сколько стоит', 'цены', 'прайс'], ['метрика', 'metrika', 'аналитика'], ['nginx', 'нджинкс', 'энджинкс'], ['docker', 'докер'], ['node', 'нода', 'nodejs'], ['react', 'реакт'], ['next', 'nextjs'], ['python', 'питон'], ['1с', '1c']];
  var SYNMAP = {}; SYN.forEach(function (g) { g.forEach(function (w) { SYNMAP[w] = g; SYNMAP[stem(w)] = g; }); });
  var STOP = ' что как где когда почему зачем делать сделать мой моя мое мои ваш наш это этот эта есть ли или и в на с со к по о об от до у за из для не нет же бы то так уже ещё еще можно нужно надо мне меня я вы мы он она они если чтобы какой какая какое какие каким каком будет был была быть свой своя свое свои своих также тоже очень все весь вся его ее их там тут вот ну да про при через лучше the a an of to for and is are how what ';
  function norm(s) { return String(s || '').toLowerCase().replace(/ё/g, 'е').replace(/beget|багет|бегете|бегета|бегету|бегетом/g, 'бегет'); }
  function stem(x) { if (!/[а-я]/.test(x) || x.length < 4) return x; var r = x.length > 4 ? x.replace(/(ами|ями|ого|его|ому|ему|ыми|ими|ах|ях|ов|ев|ей|ий|ый|ой|ая|яя|ое|ее|ые|ие|ую|юю|ом|ем|ам|ям|а|я|о|е|ы|и|у|ю|ь|й)$/, '') : x.replace(/[аяоеыиуюьй]$/, ''); return r.length >= 3 ? r : x; }
  function loose(x) { if (!/[а-я]/.test(x)) return x; var n = x.length >= 9 ? x.length - 3 : x.length >= 7 ? x.length - 2 : x.length; return x.slice(0, Math.max(5, n)); }   // раскрутка ↔ раскрутить, восстановить ↔ восстановление
  var C2L = { а: 'a', б: 'b', в: 'v', г: 'g', д: 'd', е: 'e', ж: 'zh', з: 'z', и: 'i', й: 'j', к: 'k', л: 'l', м: 'm', н: 'n', о: 'o', п: 'p', р: 'r', с: 's', т: 't', у: 'u', ф: 'f', х: 'h', ц: 'c', ч: 'ch', ш: 'sh', щ: 'shch', ъ: '', ы: 'y', ь: '', э: 'e', ю: 'yu', я: 'ya' };
  function c2l(x) { return x.replace(/[а-я]/g, function (c) { return C2L[c]; }); }   // как у нас пишутся адреса страниц
  function words(s) { return norm(s).split(/[^a-zа-я0-9+#]+/).filter(Boolean); }
  function dl(a, b, max) {   // расстояние Дамерау — Левенштейна с ранним выходом
    if (Math.abs(a.length - b.length) > max) return max + 1;
    var p2 = null, p = [], i, j; for (j = 0; j <= b.length; j++) p[j] = j;
    for (i = 1; i <= a.length; i++) { var c = [i], mn = i; for (j = 1; j <= b.length; j++) { var v = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); if (p2 && i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) v = Math.min(v, p2[j - 2] + 1); c[j] = v; if (v < mn) mn = v; } if (mn > max) return max + 1; p2 = p; p = c; }
    return p[b.length];
  }
  var idx = null;
  function prep(data, X) {
    var docs = data.map(function (x) { return { x: x, t: words(x.t + ' ' + (x.h || '')), tc: words(x.t).filter(function (w) { return STOP.indexOf(' ' + w + ' ') < 0; }).join(' '), d: words((x.d || '') + ' ' + (x.w || '') + ' ' + (x.k || '')), tn: norm(x.t), sl: x.u.split('?')[0].split('/').filter(Boolean).pop() ? x.u.split('?')[0].split('/').filter(Boolean).pop().split('-') : [] }; });
    var V = {}, VT = {}; docs.forEach(function (o) { o.t.concat(o.d).forEach(function (w) { if (w.length >= 3) { V[w] = (V[w] || 0) + 1; VT[w] = 1; } }); });
    var xv = X && X.v ? X.v.split(' ') : [], xp = X && X.p ? X.p : [], cache = {};
    xv.forEach(function (w, i) { if (!(w in V)) V[w] = xp[i].split('.').length; }); SYN.forEach(function (g) { g.forEach(function (w) { if (w.indexOf(' ') < 0 && w.length >= 3 && !(w in V)) V[w] = 1; }); });
    return { docs: docs, V: V, VT: VT, VL: Object.keys(V), xv: xv, xp: xp, cache: cache, hasX: !!xv.length };
  }
  function xdocs(I, i) { if (I.cache[i]) return I.cache[i]; var o = {}, prev = -1; I.xp[i].split('.').forEach(function (d) { prev += parseInt(d, 36) + 1; o[prev] = 1; }); return (I.cache[i] = o); }
  function xhit(I, tk) {   // документы, в тексте которых есть слово с началом tk
    if (!I.hasX || tk.length < 3) return null; var k = tk.slice(0, 7), lo = 0, hi = I.xv.length, o = {}, n = 0;
    while (lo < hi) { var m = (lo + hi) >> 1; if (I.xv[m] < k) lo = m + 1; else hi = m; }
    for (var i = lo; i < I.xv.length && I.xv[i].indexOf(k) === 0 && n < 400; i++, n++) { var d = xdocs(I, i); for (var key in d) o[key] = 1; }
    return o;
  }
  function has(arr, tk) { var exact = tk.length <= 2 || /^\d+$/.test(tk), r = 0; for (var i = 0; i < arr.length; i++) { if (exact ? arr[i] === tk : arr[i].indexOf(tk) === 0) return 1; if (!exact && tk.length >= 6 && arr[i].indexOf(tk) > 0) r = 0.8; } return r; }   // 0.8 — внутри слова: поддержка ↔ техподдержка
  function known(I, tk) { if (I.V[tk]) return true; var k = tk.slice(0, 7); for (var i = 0; i < I.VL.length; i++) { var w = I.VL[i]; if ((w.length === 7 && w === k) || (tk.length >= 3 && w.indexOf(tk) === 0)) return true; } return false; }
  function fuzzy(I, tk) {
    var max = tk.length <= 3 ? 0 : tk.length <= 5 ? 1 : 2; if (!max) return [];
    var best = [], bd = max + 1, k = tk.slice(0, 7);
    for (var i = 0; i < I.VL.length; i++) { var w = I.VL[i], cmp = w.length === 7 && tk.length > 7 ? k : tk; if (Math.abs(w.length - cmp.length) > bd) continue; var d = dl(cmp, w, bd); if (d < bd) { bd = d; best = [w]; } else if (d === bd && d <= max) best.push(w); }
    return bd <= max ? best.sort(function (a, b) { return I.V[b] - I.V[a]; }).slice(0, 3) : [];
  }
  // варианты одного слова: [{w, k: вес}]
  function alts(I, raw) {
    var out = [], seen = {}, fixed = null;
    function add(w, k) { if (!w || seen[w]) return; seen[w] = 1; var st = stem(w); out.push({ w: st, k: k }); var lo = loose(st); if (lo !== st) out.push({ w: lo, k: k * 0.7 }); var g = SYNMAP[w] || SYNMAP[st]; if (g) g.forEach(function (s) { if (!seen[s]) { seen[s] = 1; s.split(' ').length === 1 && out.push({ w: stem(s), k: k * 0.9 }); } }); }
    add(raw, 1);
    if (raw.length >= 3 && !SYNMAP[raw]) { var np = 0; for (var sk in SYNMAP) if (sk.length > raw.length && sk.indexOf(raw) === 0 && sk.indexOf(' ') < 0 && np++ < 3) add(sk, 0.85); }   // недонабранное: вордп → вордпресс
    if (!known(I, stem(raw)) && !SYNMAP[raw] && !SYNMAP[stem(raw)]) {
      var sw = swap(raw); if (sw !== raw && (known(I, stem(sw)) || SYNMAP[sw])) { add(sw, 1); fixed = sw; }
      if (!fixed && /^[a-z]+$/.test(raw)) { var tr = translit(raw); if (known(I, stem(tr))) { add(tr, 0.9); fixed = tr; } }
      if (!fixed) { var fz = fuzzy(I, raw); if (!fz.length && sw !== raw) fz = fuzzy(I, sw); fz.forEach(function (f, i) { add(f, 0.75 - i * 0.05); }); if (fz.length) fixed = fz[0]; }
    }
    return { a: out, fixed: fixed };
  }
  var BOOST = [[/^бегет$/, '/beget/'], [/статус|мониторинг бегет|ситуаци|что с бегет|очеред/, '/beget/'], [/\bip\b|айпи|ping|пинг|работает ли сервер|сервер бегет/, '/beget/server/'], [/восстанов|вернуть сайт|пропал сайт|веб.?архив|вебархив/, '/beget/vosstanovit/'], [/бот\b|уведом|сообщит|оповещ/, 'https://t.me/rebornlab_bot']];
  function search(data, X, rawQ) {
    if (!idx || idx.data !== data || idx.X !== X) { idx = prep(data, X); idx.data = data; idx.X = X; }
    var I = idx, q = norm(rawQ).trim(), layout = '';
    if (/[a-z]/.test(q) && /[a-z,.;'\[\]`]{2,}/.test(q)) {   // вся фраза в английской раскладке: ,trfg → бекап, ghbdtn → привет
      var sq = swap(q), wq = q.split(/\s+/), ws = sq.split(/\s+/), good = 0, bad = 0;
      ws.forEach(function (w, i) { var c = w.replace(/[^а-я0-9]/g, ''), o = wq[i].replace(/[^a-z0-9]/g, ''); var kc = c.length > 1 && (known(I, stem(c)) || SYNMAP[c] || SYNMAP[stem(c)]), ko = o.length > 1 && (I.V[o] || SYNMAP[o]); if (kc && !ko) good++; else if (!kc && o.length > 1) bad++; });
      if (good && good >= bad) { q = sq; layout = sq; }
    }
    var toks = q.replace(/[^a-zа-я0-9+#\s.-]/g, ' ').split(/[\s.\-]+/).filter(function (x, i, a) { return x.length > 1 && STOP.indexOf(' ' + x + ' ') < 0 && a.indexOf(x) === i; });
    var multi = []; SYN.forEach(function (g) { g.forEach(function (s) { if (s.indexOf(' ') > 0 && q.indexOf(s) >= 0) multi.push(g); }); });
    if (!toks.length) return { list: [], fixed: '' };
    toks = [].concat.apply([], toks.map(function (t) {   // слитно набранное: вебархив → веб архив
      if (t.length < 7 || SYNMAP[t] || SYNMAP[stem(t)]) return [t]; var st = stem(t); for (var w in I.VT) if (w.indexOf(st) === 0) return [t];
      for (var i = 3; i <= t.length - 3; i++) { var a = t.slice(0, i), b = t.slice(i); if ((I.VT[a] || SYNMAP[a]) && (I.VT[b] || I.VT[stem(b)] || SYNMAP[b] || Object.keys(I.VT).some(function (w) { return w.indexOf(stem(b)) === 0; }))) return [a, b]; }
      return [t]; }));
    var groups = toks.map(function (t) { return alts(I, t.replace(/-/g, '') === t ? t : t); });
    var fixedQ = layout && !groups.some(function (g) { return g.fixed; }) ? toks.join(' ') : groups.some(function (g) { return g.fixed; }) ? groups.map(function (g, i) { return g.fixed || toks[i]; }).join(' ') : '';
    var xh = groups.map(function (g) { return g.a.map(function (a) { return xhit(I, a.w); }); });
    var qq = fixedQ || q, res = [], N = I.docs.length;
    var M = I.docs.map(function (o, di) { return groups.map(function (g, gi) { var best = 0; g.a.forEach(function (a, ai) {
      var v = 0, h1 = has(o.t, a.w), h2; if (h1) v = 10 * h1; else if ((h2 = has(o.d, a.w))) v = 4 * h2; else if (xh[gi][ai] && xh[gi][ai][di]) v = 1.5; v *= a.k; if (v > best) best = v; }); return best; }); });
    var idf = groups.map(function (g, gi) { var df = 0; M.forEach(function (m) { if (m[gi] >= 3) df++; }); return 0.35 + Math.log(1 + N / (df + 1)) / Math.log(1 + N); });   // редкое слово весит больше, «сайт» — меньше
    I.docs.forEach(function (o, di) {
      var s = 0, hit = 0, tHit = 0;
      groups.forEach(function (g, gi) { var best = M[di][gi]; if (best) { s += best * idf[gi]; hit++; if (best >= 7) tHit++;
        if (o.sl.length && g.a.some(function (a) { var l = c2l(a.w); if (l.length < 3) return false; var p = l.slice(0, Math.max(3, l.length - 1)); return o.sl.some(function (w) { return w.indexOf(p) === 0; }); })) s += 4 * idf[gi]; } });   // слово есть в адресе страницы
      if (!hit) return;
      s += hit === groups.length ? 25 + (tHit === groups.length ? 10 : 0) : hit * 6;
      var qj = toks.join(' '), fj = fixedQ ? groups.map(function (g, i) { return g.fixed || toks[i]; }).join(' ') : qj; if (o.tc.indexOf(fj) === 0 || o.tc.indexOf(qj) === 0) s += 8; else if (o.tc.indexOf(fj) > 0 || o.tc.indexOf(qj) > 0) s += 5; else if (toks.length > 1 && o.tn.replace(/[\s-]/g, '').indexOf(fj.replace(/\s/g, '')) >= 0) s += 5;
      if (o.x.k === 'Вопрос') s -= 2; if (tHit) s += 4 * tHit / Math.max(3, o.t.length);
      res.push({ x: o.x, s: s, all: hit === groups.length });
    });
    BOOST.forEach(function (b) { if (b[0].test(q) || b[0].test(qq)) { var r = res.filter(function (r) { return r.x.u === b[1]; })[0]; if (r) r.s += 30; else { var d = data.filter(function (x) { return x.u === b[1]; })[0]; if (d) res.push({ x: d, s: 30, all: false }); } } });
    if (res.some(function (r) { return r.all; }) && groups.length > 1) res = res.filter(function (r) { return r.all || r.s >= 30; });
    res.sort(function (a, b) { return b.s - a.s; }); var nq = 0, nh = 0, hq = /хостинг|hosting|мониторинг|vps|впс|vds/.test(qq); res = res.filter(function (r) { if (r.x.k === 'Вопрос') return ++nq <= 2; if (r.x.k === 'Хостинги' && !hq) return ++nh <= 2; return true; });
    return { list: res.slice(0, 10).map(function (r) { return r.x; }), fixed: fixedQ, scores: res.slice(0, 10).map(function (r) { return Math.round(r.s); }) };
  }
  return { search: search, swap: swap, translit: translit };
})();
/*SEARCH-CORE:END*/

// 09.11: поиск по всему сайту (кнопка-лупа в шапке, индекс /search.json грузится при первом открытии)
(function () {
  var btn = document.querySelector('[data-search]'); if (!btn) return;
  var box = document.createElement('div'); box.className = 'srch'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-label', 'Поиск по сайту');
  box.innerHTML = '<div class="srch-box"><div class="srch-top"><input type="search" placeholder="Что ищете: почта, сервер, 502, копия…" aria-label="Поиск по сайту" autocomplete="off"><button class="srch-x" type="button" aria-label="Закрыть">×</button></div><div class="srch-r"></div></div>';
  document.body.appendChild(box);
  var input = box.querySelector('input'), res = box.querySelector('.srch-r'), data = null, X = null, sel = -1;
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function row(x) { return '<a href="' + esc(x.u) + '"><i>' + esc(x.k) + '</i><b>' + esc(x.t) + '</b>' + (x.d ? '<span>' + esc(x.d) + '</span>' : '') + '</a>'; }
  function hint() { res.innerHTML = '<div class="srch-e">Введите слово, адрес сайта или IP сервера.</div>'; }
  function run() {
    sel = -1;
    var raw = input.value.trim(); if (!raw) return hint();
    var out = '', v = raw.replace(/^https?:\/\//i, '').replace(/^www\./i, '').split('/')[0];
    if (/^\d{1,3}(\.\d{1,3}){3}$/.test(v) || /^[a-zа-яё0-9-]+(\.[a-zа-яё0-9-]+)+$/i.test(v)) out = row({ u: '/beget/server/#' + encodeURIComponent(v), k: 'Проверка', t: 'Проверить сервер: ' + v, d: 'Покажем, включён ли сервер' });
    if (!data) { res.innerHTML = out || '<div class="srch-e">Загружаем…</div>'; return; }
    var r = RLS.search(data, X, raw), list = r.list.slice(0, 8);   // 05.12: движок RLS выше — раскладка, опечатки, синонимы, полный текст
    if (r.fixed && list.length) out = '<div class="srch-f">Показаны результаты для «<span class="srch-fq">' + esc(r.fixed) + '</span>»</div>' + out;
    out += list.map(row).join('');
    if (!list.length && !/href/.test(out)) {   // ничего не совпало — показываем самое нужное, а не тупик
      out = '<div class="srch-e">Точного ответа не нашли. Возможно, поможет это:</div>' + [
        { u: '/beget/voprosy/', k: 'Ответы', t: 'Сайт не работает: вопросы и ответы', d: 'Что делать с сайтом, почтой, доменом' },
        { u: '/monitoring-saitov/', k: 'Проверка', t: 'Проверка сайта: открывается ли он у всех', d: 'Хостинг, сертификат, домен, почта' },
        { u: '/journal/', k: 'Журнал', t: 'Все статьи журнала', d: 'Разборы, кейсы и инструкции' },
        { u: '/services/', k: 'Услуги', t: 'Все услуги', d: 'Сайты, перенос, серверы, поддержка, SEO' }
      ].map(row).join('') + '<div class="srch-e">Не нашли ответ? Напишите <a href="https://t.me/Reborn_Lab" target="_blank" rel="noopener">@Reborn_Lab</a></div>';
    }
    res.innerHTML = out;
    logQ(raw, list.length);
  }
  // 10.11 Ник: история поиска — анонимно (без IP и адресов сайтов), чтобы видеть, что ищут, и улучшать ответы. Счёт: ssh id rl-search-stats
  var lastQ = '', qTimer = null;
  function logQ(raw, n) {
    clearTimeout(qTimer);
    qTimer = setTimeout(function () {
      var v = String(raw || '').replace(/\S+@\S+/g, '[почта]').replace(/\+?\d[\d\s()-]{6,}\d/g, '[номер]').replace(/^https?:\/\//i, '').trim().slice(0, 120);
      if (v.length < 3 || v === lastQ) return; lastQ = v;
      if (/^\d{1,3}(\.\d{1,3}){3}$/.test(v) || /^[a-zа-яё0-9-]+(\.[a-zа-яё0-9-]+)+$/i.test(v)) v = '[адрес сайта или IP]';
      try { (new Image()).src = 'https://api.rebornlab.ru/q?ip=-&k=' + (n ? 's' : 'n') + '&v=' + encodeURIComponent(v) + '&p=' + encodeURIComponent(location.pathname); } catch (e) {}
    }, 1500);
  }
  function open(q) { if (typeof q === 'string') input.value = q; box.classList.add('on'); document.body.classList.add('srch-lock'); run(); setTimeout(function () { input.focus(); }, 30);
    if (!data) fetch('/search.json').then(function (r) { return r.json(); }).then(function (d) { data = d; run();
      fetch('/search-x.json').then(function (r) { return r.json(); }).then(function (x) { X = x; if (box.classList.contains('on')) run(); }).catch(function () {}); }).catch(function () { data = []; }); }   // полный текст страниц — в фоне
  function close() { box.classList.remove('on'); document.body.classList.remove('srch-lock'); btn.focus(); }
  btn.addEventListener('click', function () { open(); });
  window.RL_SEARCH = open;
  box.querySelector('.srch-x').addEventListener('click', close);
  box.addEventListener('click', function (e) { if (e.target === box) close(); });
  input.addEventListener('input', run);
  document.addEventListener('keydown', function (e) {
    if (!box.classList.contains('on')) { if (e.key === '/' && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) { e.preventDefault(); open(); } return; }
    if (e.key === 'Escape') return close();
    var a = res.querySelectorAll('a'); if (!a.length) return;
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); sel = (sel + (e.key === 'ArrowDown' ? 1 : a.length - 1 + (sel < 0 ? 1 : 0))) % a.length; a.forEach(function (x, i) { x.classList.toggle('sel', i === sel); }); }
    if (e.key === 'Enter') { e.preventDefault(); location.href = (a[sel < 0 ? 0 : sel]).href; }
  });
  // переход из поиска к вопросу на /beget/voprosy/?q=…
  var q = new URLSearchParams(location.search).get('q'), qs = document.getElementById('qs');
  if (q && qs) { qs.value = q; qs.dispatchEvent(new Event('input', { bubbles: true })); var d = document.querySelector('details.qa:not([style*="none"])'); if (d) { d.open = true; d.scrollIntoView({ block: 'center' }); } }
})();


// 10.11.2026: поиск в блоке «Ситуация с Бегет» на главной — IP или адрес сайта сразу на проверку сервера, остальное — в поиск по сайту
(function () {
  var f = document.querySelector('[data-bnow-s]'); if (!f) return;
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var raw = f.q.value.trim(); if (!raw) return f.q.focus();
    var v = raw.replace(/^https?:\/\//i, '').replace(/^www\./i, '').split('/')[0];
    if (/^\d{1,3}(\.\d{1,3}){3}$/.test(v) || /^[a-zа-яё0-9-]+(\.[a-zа-яё0-9-]+)+$/i.test(v)) { location.href = '/beget/server/#' + encodeURIComponent(v); return; }
    if (window.RL_SEARCH) window.RL_SEARCH(raw); else location.href = '/beget/voprosy/';
  });
})();

// 05.12.2026 (Ник): «голова из будущего» вместо иконки чата — живая, без three.js (2D canvas, ~1 200 точек).
// С 05.12 вечера — у всех (Ник: «делай на боевой версии»). ?golos=0 — выключить в этой вкладке.
var RL_GOLOS = (function () {
  try { var q = location.search.match(/[?&]golos=([01])/); if (q) sessionStorage.setItem('rl_golos', q[1]); if (sessionStorage.getItem('rl_golos') === '0') return null; } catch (e) {}
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function ell(px, py, pz, cx, cy, cz, rx, ry, rz) { var x = (px - cx) / rx, y = (py - cy) / ry, z = (pz - cz) / rz, k0 = Math.sqrt(x * x + y * y + z * z), k1 = Math.sqrt(x * x / (rx * rx) + y * y / (ry * ry) + z * z / (rz * rz)); return k1 === 0 ? -1 : k0 * (k0 - 1) / k1; }
  function smin(a, b, k) { var h = Math.max(k - Math.abs(a - b), 0) / k; return Math.min(a, b) - h * h * k * .25; }
  function smax(a, b, k) { return -smin(-a, -b, k); }
  function sdf(x, y, z) {
    var d = ell(x, y, z, 0, .28, -.06, .78, .86, .9);
    d = smin(d, ell(x, y, z, 0, -.12, .17, .58, .7, .68), .22); d = smin(d, ell(x, y, z, 0, -.58, .22, .34, .24, .4), .14);
    d = smin(d, ell(x, y, z, .36, -.2, .42, .24, .22, .27), .15); d = smin(d, ell(x, y, z, -.36, -.2, .42, .24, .22, .27), .15);
    d = smin(d, ell(x, y, z, 0, .17, .6, .48, .1, .2), .12); d = smin(d, ell(x, y, z, 0, -.12, .84, .1, .22, .15), .08);
    d = smin(d, ell(x, y, z, 0, -.44, .71, .2, .055, .09), .05); d = smin(d, ell(x, y, z, 0, -.53, .69, .18, .06, .09), .05);
    d = smin(d, ell(x, y, z, .79, 0, -.06, .07, .19, .13), .06); d = smin(d, ell(x, y, z, -.79, 0, -.06, .07, .19, .13), .06);
    d = smin(d, ell(x, y, z, 0, -1.02, -.14, .26, .48, .26), .1); d = smin(d, ell(x, y, z, 0, -1.62, -.12, .95, .22, .42), .18);
    d = smax(d, -ell(x, y, z, .25, .02, .74, .15, .085, .13), .06); d = smax(d, -ell(x, y, z, -.25, .02, .74, .15, .085, .13), .06);
    d = smin(d, ell(x, y, z, .25, .02, .66, .085, .065, .06), .02); d = smin(d, ell(x, y, z, -.25, .02, .66, .085, .065, .06), .02);
    return Math.max(d, -1.66 - y);
  }
  var PTS = null;
  function points() {
    if (PTS) return PTS; var n = 1300, P = [], tries = 0, e = .002;
    while (P.length < n && tries++ < n * 8) {
      var x = (Math.random() - .5) * 2.2, y = Math.random() * 3 - 1.7, z = (Math.random() - .5) * 2.2, ok = false;
      for (var i = 0; i < 7; i++) { var d = sdf(x, y, z), gx = (sdf(x + e, y, z) - d) / e, gy = (sdf(x, y + e, z) - d) / e, gz = (sdf(x, y, z + e) - d) / e, gl = gx * gx + gy * gy + gz * gz || 1; x -= d * gx / gl; y -= d * gy / gl; z -= d * gz / gl; if (Math.abs(d) < .004) { ok = true; break; } }
      if (!ok || y < -1.6 || (z < -.2 && Math.random() < .6)) continue;
      var md = Math.sqrt(x * x / .0676 + (y + .49) * (y + .49) / .0144 + (z - .7) * (z - .7) / .0625);
      P.push([x, y, z, Math.random(), Math.max(0, 1 - md) * (y < -.49 ? 1 : .35)]);
    }
    return (PTS = P);
  }
  function hh(n) { var s = Math.sin(n) * 43758.5453; return s - Math.floor(s); }
  var all = [], raf = 0, last = 0;
  function make(cv, opt) {
    var ctx = cv.getContext('2d'), st = { cv: cv, ctx: ctx, amp: 0, ampT: 0, listen: 0, listenT: 0, think: 0, speakTo: 0, mx: 0, my: 0, zoom: opt && opt.zoom || 1, live: true };
    function fit() { var r = cv.getBoundingClientRect(), k = Math.min(devicePixelRatio || 1, 2); cv.width = Math.max(1, Math.round(r.width * k)); cv.height = Math.max(1, Math.round(r.height * k)); }
    fit(); addEventListener('resize', fit); st.fit = fit; all.push(st); loop();
    return {
      speak: function (ms) { st.speakTo = performance.now() + (ms || 2500); },
      stop: function () { st.speakTo = 0; },
      think: function (on) { st.think = on ? 1 : 0; },
      listen: function (v) { st.listenT = v; },
      show: function (on) { st.live = on; if (on) { fit(); loop(); } }
    };
  }
  function draw(st, t) {
    var cw = st.cv.clientWidth, kd = Math.min(devicePixelRatio || 1, 2); if (cw && Math.abs(cw * kd - st.cv.width) > 1) st.fit();
    var ctx = st.ctx, W = st.cv.width, H = st.cv.height, P = points(), now = performance.now();
    if (!W || !H) return;
    if (now < st.speakTo) st.ampT = Math.max(st.ampT * .9, .25 + .6 * Math.abs(Math.sin(t * 13) * Math.sin(t * 5.3))); else st.ampT *= .85;
    st.amp += (st.ampT - st.amp) * .35; st.listen += (st.listenT - st.listen) * .1; st.listenT *= .97;
    var glitch = .3 + st.amp * .6 + st.think * .9 + (Math.sin(t * .7) > .96 ? 1.2 : 0);
    var ay = Math.sin(t * .35) * .45 + (st.think ? Math.sin(t * 2.2) * .25 : 0), ax = Math.sin(t * .5) * .05, ca = Math.cos(ay), sa = Math.sin(ay), cx = Math.cos(ax), sx = Math.sin(ax);
    var sc = H / 2.25 * st.zoom, ox = W / 2, oy = H * .5 + .02 * sc + Math.sin(t * .8) * .02 * sc, cam = 4.2, k = Math.min(devicePixelRatio || 1, 2);
    ctx.clearRect(0, 0, W, H); ctx.globalCompositeOperation = 'lighter';
    var tick = Math.floor(t * 7), ft = Math.floor(t * 12), pass = [['143,232,255', 0, .78], ['255,61,139', 1, .22], ['198,242,78', -1, .18]];
    for (var pi = 0; pi < 3; pi++) {
      var col = pass[pi][0], shift = pass[pi][1] * k * (1 + st.amp * 1.5), al = pass[pi][2];
      for (var i = 0; i < P.length; i++) {
        var p = P[i], x = p[0], y = p[1] - p[4] * st.amp * .11, z = p[2] + p[4] * st.amp * .02, sd = p[3];
        var band = Math.floor((y + t * .35) * 9); if (hh(band + tick) > .9 - glitch * .08) x += (hh(band * 3.1 + t) - .5) * .32 * glitch;
        if (st.listen > .01) { var w = Math.sin(y * 11 - t * 6) * .02 * st.listen; x += x * w; z += z * w; }
        var X = x * ca + z * sa, Z = -x * sa + z * ca, Y = y * cx - Z * sx; Z = y * sx + Z * cx;
        var per = cam / (cam - Z), px = ox + X * sc * per + shift, py = oy - Y * sc * per;
        var a = al * (.55 + .45 * hh(sd * 91 + ft)) * (.62 + .38 * Math.sin(py * 1.3 + t * 24)) * (.2 + .8 * Math.min(1, Math.max(0, (Z + .7) / 1.5)));
        var s = (.55 + sd * .6 + st.amp * p[4] * 1.6) * per * k * Math.max(1, sc / k / 26);
        ctx.fillStyle = 'rgba(' + col + ',' + a.toFixed(3) + ')'; ctx.fillRect(px - s / 2, py - s / 2, s, s);
      }
    }
    ctx.globalCompositeOperation = 'source-over';
  }
  function loop() {
    if (raf) return;
    raf = requestAnimationFrame(function f(ts) {
      raf = 0; if (document.hidden) return;
      var any = false;
      if (ts - last > 33 || reduce) { last = ts; all.forEach(function (st) { if (st.live && st.cv.offsetParent !== null) { any = true; draw(st, reduce ? 1.3 : ts / 1000); } }); } else any = true;
      if (any && !reduce) raf = requestAnimationFrame(f);
      else if (!any) setTimeout(loop, 700);   // кнопка спрятана (плашка cookie, открыт чат) — проверяем, когда снова появится
    });
  }
  document.addEventListener('visibilitychange', function () { if (!document.hidden) loop(); });
  return { make: make, kick: loop };
})();

// 10.11.2026: ИИ-консультант (окошко на всех страницах). Сервер — api.rebornlab.ru/chat (id, служба rl-chat).
// Включается переключателем CHAT_ON ниже (на всех страницах) или тестовой ссылкой ?chat=1.
(function () {
  var CHAT_ON = true;   // 10.11 включено (ChatGPT gpt-5-mini, Claude — когда пополним). Было: включить, когда на id заработает ключ (/etc/rl-chat.env); до этого — только ?chat=1
  var on = CHAT_ON || /[?&]chat=1/.test(location.search);
  if (!on) return;
  var API = '/api/chat', LEAD = '/api/lead';
  var sid = ''; try { sid = sessionStorage.getItem('rl_chat_sid') || ''; } catch (e) {}
  if (!sid) { sid = Math.random().toString(36).slice(2) + Date.now().toString(36); try { sessionStorage.setItem('rl_chat_sid', sid); } catch (e) {} }
  var hist = []; try { hist = JSON.parse(sessionStorage.getItem('rl_chat_hist') || '[]'); } catch (e) {}
  var est = null;
  function save() { try { sessionStorage.setItem('rl_chat_hist', JSON.stringify(hist.slice(-20))); } catch (e) {} }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function fmt(s) { return esc(s).replace(/(https?:\/\/[^\s<]+[^\s<.,;:!?)»])/g, '<a href="$1" target="_blank" rel="nofollow noopener">$1</a>').replace(/@rebornlab_bot\b/g, '<a href="https://t.me/rebornlab_bot" target="_blank" rel="noopener">@rebornlab_bot</a>').replace(/\binfo@rebornlab\.ru\b/g, '<a href="mailto:info@rebornlab.ru">info@rebornlab.ru</a>').replace(/@Reborn_Lab/g, '<a href="https://t.me/Reborn_Lab" target="_blank" rel="noopener">@Reborn_Lab</a>').replace(/\n/g, '<br>'); }
  var btn = document.createElement('button'); btn.className = 'rlc-btn'; btn.type = 'button'; btn.setAttribute('aria-label', 'Николя Аи — ИИ-помощник REBORN LAB');
  btn.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" d="M4 5h16v11H9l-5 4z"/></svg><span>Николя Аи</span>';
  var box = document.createElement('div'); box.className = 'rlc'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', 'Николя Аи — помощник REBORN LAB');
  box.innerHTML = '<div class="rlc-hd"><div><b>Николя Аи</b><span>ИИ-помощник · <a href="/nikolya-ai/">поговорить голосом →</a></span></div><button type="button" class="rlc-x" aria-label="Закрыть">×</button></div>' +
    '<div class="rlc-log" aria-live="polite"></div>' +
    '<div class="rlc-chips"><button type="button">Нужен новый сайт</button><button type="button">Сайт не открывается</button><button type="button">ИИ или бот для бизнеса</button><button type="button" data-lead="1">Связаться с Николаем</button></div>' +
    '<div class="rlc-lead" hidden><div class="rlc-lh"><b>Написать Николаю</b><button type="button" class="rlc-back">← к чату</button></div><input type="text" name="site" placeholder="Адрес сайта, если есть" autocomplete="off"><textarea name="q" rows="3" placeholder="Ваш вопрос или задача"></textarea><div class="rlc-ct"><select name="ct" aria-label="Как связаться"><option>Почта</option><option>Telegram</option><option>WhatsApp</option></select><input type="text" name="c" placeholder="name@mail.ru" autocomplete="off"></div><label><input type="checkbox" name="a"> Согласен на <a href="/consent/" target="_blank">обработку данных</a></label><div class="rlc-bt"><button type="button" class="btn btn-acc rlc-send-lead">Отправить Николаю</button></div><span class="rlc-note">Мы не звоним — Николай посмотрит сайт и напишет на почту, в Telegram или WhatsApp.</span></div>' +
    '<form class="rlc-in"><input type="text" placeholder="Адрес сайта и вопрос" maxlength="1000" aria-label="Ваш вопрос"><button type="submit" class="btn btn-acc" aria-label="Отправить">→</button></form>' +
    '<div class="rlc-ft">Хотите, чтобы ответил человек? <button type="button" class="rlc-lead-btn">Написать Николаю</button></div>';
  document.body.appendChild(btn); document.body.appendChild(box);
  var log = box.querySelector('.rlc-log'), form = box.querySelector('.rlc-in'), inp = form.querySelector('input'), busy = false;
  var G = null, GH = null, voiceOn = false, SRc = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (RL_GOLOS) {
    btn.classList.add('rlc-g'); btn.title = 'Николя Аи — спросить'; btn.innerHTML = '<span class="rlc-face"><canvas></canvas></span><span class="rlc-gt">Николя Аи</span>';
    G = RL_GOLOS.make(btn.querySelector('canvas'), { zoom: .95 });
    try { if (!sessionStorage.getItem('rl_golos_intro')) { sessionStorage.setItem('rl_golos_intro', '1'); setTimeout(function () { btn.classList.add('intro'); setTimeout(function () { btn.classList.remove('intro'); }, 4500); }, 2500); } } catch (e) {}
    var hd = box.querySelector('.rlc-hd > div'); hd.insertAdjacentHTML('beforebegin', '<span class="rlc-face big"><canvas></canvas></span>'); box.querySelector('.rlc-hd').classList.add('g');
    GH = RL_GOLOS.make(box.querySelector('.rlc-hd canvas'), { zoom: .95 });
        try { voiceOn = sessionStorage.getItem('rl_golos_voice') === '1'; } catch (e) {}
    var vb = document.createElement('button'); vb.type = 'button'; vb.className = 'rlc-v'; vb.setAttribute('aria-label', 'Озвучивать ответы');
    function vbSet() { vb.classList.toggle('on', voiceOn); vb.title = voiceOn ? 'Голос включён' : 'Включить голос'; vb.innerHTML = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9v6h4l5 4V5L8 9z"/>' + (voiceOn ? '<path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/>' : '<path d="M17 9l5 6M22 9l-5 6"/>') + '</svg>'; }
    vbSet(); box.querySelector('.rlc-x').insertAdjacentElement('beforebegin', vb);
    vb.addEventListener('click', function () { voiceOn = !voiceOn; if (voiceOn) unlock(); else if (au) au.pause(); try { sessionStorage.setItem('rl_golos_voice', voiceOn ? '1' : '0'); } catch (e) {} if (!voiceOn && window.speechSynthesis) speechSynthesis.cancel(); vbSet(); });
    if (SRc) {
      var mb = document.createElement('button'); mb.type = 'button'; mb.className = 'rlc-mic'; mb.setAttribute('aria-label', 'Сказать голосом');
      mb.innerHTML = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>';
      form.insertBefore(mb, form.querySelector('button[type=submit]'));
      var rec = null;
      mb.addEventListener('click', function () {
        if (rec) { rec.stop(); return; }
        unlock();
        if (window.speechSynthesis) speechSynthesis.cancel();
        rec = new SRc(); rec.lang = 'ru-RU'; rec.interimResults = true; var fin = '';
        rec.onstart = function () { mb.classList.add('on'); inp.placeholder = 'Говорите…'; };
        rec.onresult = function (e) { var s = ''; for (var i = 0; i < e.results.length; i++) { s += e.results[i][0].transcript; if (e.results[i].isFinal) fin = s; } inp.value = s; GH.listen(1); };
        rec.onerror = function () {};
        rec.onend = function () { mb.classList.remove('on'); inp.placeholder = 'Адрес сайта и вопрос'; rec = null; if (fin.trim()) { if (!voiceOn) { voiceOn = true; vbSet(); } form.requestSubmit ? form.requestSubmit() : form.dispatchEvent(new Event('submit', { cancelable: true })); } };
        rec.start();
      });
    }
    inp.addEventListener('input', function () { GH.listen(.8); });
  }
  // 05.12: голос Николя Аи — ElevenLabs через rebornlab.ru/api/tts (служба rl-tts на sites); не вышло — голос браузера
  var au = null, SILENT = 'data:audio/mpeg;base64,SUQzBAAAAAAAI1RTU0UAAAAPAAADTGF2ZjU2LjM2LjEwMAAAAAAAAAAAAAAA//OEAAAAAAAAAAAAAAAAAAAAAAAASW5mbwAAAA8AAAAEAAABIADAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDV1dXV1dXV1dXV1dXV1dXV1dXV1dXV1dXV6urq6urq6urq6urq6urq6urq6urq6urq6v////////////////////////////////8AAAAATGF2YzU2LjQxAAAAAAAAAAAAAAAAJAAAAAAAAAAAASDs90hvAAAAAAAAAAAAAAAAAAAA//MUZAAAAAGkAAAAAAAAA0gAAAAATEFN//MUZAMAAAGkAAAAAAAAA0gAAAAARTMu//MUZAYAAAGkAAAAAAAAA0gAAAAAOTku//MUZAkAAAGkAAAAAAAAA0gAAAAANVVV';
  function unlock() { if (!GH) return; if (!au) { au = new Audio(); au.preload = 'auto'; } if (!au.src || au.paused) { au.src = SILENT; var pr = au.play(); if (pr && pr.catch) pr.catch(function () {}); } }
  function sayBrowser(plain) {
    if (!window.speechSynthesis) { GH.speak(Math.min(5000, 900 + plain.length * 18)); return; }
    speechSynthesis.cancel(); var parts = plain.match(/[^.!?]+[.!?]*/g) || [plain];
    if (parts.length > 3) { parts = parts.slice(0, 3); parts.push('Остальное в чате.'); }
    var vs = speechSynthesis.getVoices().filter(function (x) { return /^ru/i.test(x.lang); }), v = vs.filter(function (x) { return /milena|yuri|google|irina|pavel|svetlana|dmitry/i.test(x.name); })[0] || vs[0];
    parts.forEach(function (p, i) { var u = new SpeechSynthesisUtterance(p.trim()); u.lang = 'ru-RU'; if (v) u.voice = v; u.rate = 1.03; u.pitch = .92;
      u.onstart = function () { GH.speak(60000); }; u.onend = function () { if (i === parts.length - 1) GH.stop(); }; speechSynthesis.speak(u); });
  }
  function gSay(t) {
    if (!GH) return;
    var plain = String(t).replace(/\*\*/g, '').replace(/\[([^\]]+)\]\([^)]+\)/g, '$1').replace(/\n+/g, ' ');
    if (!voiceOn) { GH.speak(Math.min(5000, 900 + plain.length * 18)); return; }
    if (window.speechSynthesis) speechSynthesis.cancel();
    if (!au) au = new Audio();
    var done = false, fb = function () { if (done) return; done = true; sayBrowser(plain); };
    au.onplaying = function () { done = true; GH.speak(120000); };
    au.onended = function () { GH.stop(); };
    au.onerror = fb;
    au.src = '/api/tts?t=' + encodeURIComponent(plain.slice(0, 700));
    var pr = au.play(); if (pr && pr.catch) pr.catch(fb);
    setTimeout(function () { if (!done && au.paused) { au.pause(); fb(); } }, 8000);
  }
  function add(role, text) { var d = document.createElement('div'); d.className = 'rlc-m ' + (role === 'user' ? 'u' : 'a'); d.innerHTML = fmt(text); log.appendChild(d); log.scrollTop = log.scrollHeight; return d; }
  function render() { log.innerHTML = ''; if (!hist.length) add('assistant', 'Здравствуйте! Я Николя Аи, ИИ-помощник REBORN LAB. Расскажу, как мы можем помочь: новый сайт или редизайн, доработка на Битриксе и WordPress, перенос и восстановление, защита и продвижение, ИИ-помощники, автоматизация и Telegram-боты. Напишите, какая у вас задача. Удобнее с человеком — Николай в Telegram @Reborn_Lab или на почте info@rebornlab.ru.'); hist.forEach(function (m) { add(m.role, m.content); }); }
  function ask(text) {
    if (busy || !text.trim()) return; busy = true;
    hist.push({ role: 'user', content: text.trim() }); save(); add('user', text.trim());
    var w = add('assistant', '…'); w.classList.add('wait');
    if (GH) GH.think(true);
    box.querySelector('.rlc-chips').hidden = true;
    fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ sid: sid, messages: hist.slice(-16), page: location.pathname }) })
      .then(function (r) { return r.json(); })
      .then(function (d) { w.classList.remove('wait'); var t = d.reply || 'Не получилось ответить — напишите админу @Reborn_Lab.'; w.innerHTML = fmt(t); if (GH) { GH.think(false); gSay(t); } hist.push({ role: 'assistant', content: t }); save();
        if (d.lead && !log.querySelector('.rlc-cta')) { var cb = document.createElement('button'); cb.type = 'button'; cb.className = 'btn btn-acc rlc-cta'; cb.textContent = 'Написать Николаю'; cb.addEventListener('click', openLead); w.appendChild(cb); } })
      .catch(function () { w.classList.remove('wait'); if (GH) GH.think(false); w.innerHTML = fmt('Нет связи. Напишите админу @Reborn_Lab.'); })
      .then(function () { busy = false; log.scrollTop = log.scrollHeight; });
  }
  function openLead() {
    var l = box.querySelector('.rlc-lead'), sf = l.querySelector('input[name=site]'), qf = l.querySelector('textarea[name=q]');
    if (!sf.value) hist.forEach(function (m) { if (m.role === 'user') { var x = m.content.match(/([a-zа-яё0-9-]+\.)+(ru|рф|com|net|org|su|info|pro|online|site|shop|store|biz|me|io|by|kz|ua)\b/i); if (x) sf.value = x[0]; } });
    if (!qf.value) { var us = hist.filter(function (m) { return m.role === 'user' && !/^(Восстановить сайт|Сайт не открывается|Нужен новый сайт|ИИ или бот для бизнеса)$/.test(m.content); }).map(function (m) { return m.content; }); qf.value = us.slice(-2).join('\n'); }
    l.hidden = false; form.hidden = true; box.querySelector('.rlc-ft').hidden = true; box.querySelector('.rlc-chips').hidden = true;
    setTimeout(function () { (sf.value ? (qf.value ? ctIn : qf) : sf).focus(); }, 30);
  }
  function closeLead() { box.querySelector('.rlc-lead').hidden = true; form.hidden = false; box.querySelector('.rlc-ft').hidden = false; setTimeout(function () { inp.focus(); }, 30); }
  form.addEventListener('submit', function (e) {
    e.preventDefault(); var t = inp.value.trim(); if (!t) return;
    if (voiceOn) unlock();
    var em = t.match(/[^\s@]+@[^\s@]+\.[a-zа-я]{2,}/i), tg = t.match(/(?:^|\s)@([a-z0-9_]{4,32})\b/i) || t.match(/t\.me\/([a-z0-9_]{4,32})/i), ph = t.match(/(?:\+7|\b8|\b7)[\s(-]*\d{3}[\s)-]*\d{3}[\s-]*\d{2}[\s-]*\d{2}\b/);   // только телефон РФ, не IP
    if (em || tg || ph) {   // 11.11: контакт не отправляем в ИИ — в форму, где есть согласие
      inp.value = '';
      if (em) { ctSel.value = 'Почта'; ctIn.value = em[0]; } else if (tg) { ctSel.value = 'Telegram'; ctIn.value = '@' + tg[1]; } else { ctSel.value = 'WhatsApp'; ctIn.value = ph[0].trim(); }
      add('assistant', 'Спасибо! Контакт перенесли в форму — отметьте согласие на обработку данных и нажмите «Отправить Николаю», он напишет вам лично.');
      openLead(); return;
    }
    inp.value = ''; ask(t);
  });
  box.querySelectorAll('.rlc-chips button').forEach(function (b) { b.addEventListener('click', function () { if (b.dataset.lead) { openLead(); } else { if (voiceOn) unlock(); ask(b.textContent); } }); });
  box.querySelector('.rlc-lead-btn').addEventListener('click', openLead);
  box.querySelector('.rlc-back').addEventListener('click', closeLead);
  var ctSel = box.querySelector('select[name=ct]'), ctIn = box.querySelector('input[name=c]');
  var PH = { 'Почта': 'name@mail.ru', 'Telegram': '@ваш_ник или телефон', 'WhatsApp': '+7 (999) 123-45-67' };
  ctSel.addEventListener('change', function () { ctIn.placeholder = PH[ctSel.value]; ctIn.focus(); });
  ctIn.addEventListener('input', function () { var v = ctIn.value; if (ctSel.value === 'WhatsApp' || (ctSel.value === 'Telegram' && /^[+\d8(]/.test(v) && !/@/.test(v))) ctIn.value = RL_FMT_PHONE(v); ctIn.classList.remove('bad'); });
  function leadData() {
    var l = box.querySelector('.rlc-lead'), c = ctIn.value.trim(), a = l.querySelector('input[name=a]');
    if (c.length < 3) { ctIn.focus(); return null; }
    var cE = RL_CONTACT_ERR(c, ctSel.value); if (cE) { ctIn.focus(); ctIn.classList.add('bad'); ctIn.setCustomValidity(cE); ctIn.reportValidity(); setTimeout(function () { ctIn.setCustomValidity(''); }, 3000); return null; }
    ctIn.classList.remove('bad');
    if (!a.checked) { l.classList.add('need'); return null; }
    var site = ''; hist.forEach(function (m) { if (m.role === 'user') { var x = m.content.match(/([a-zа-яё0-9-]+\.)+(ru|рф|com|net|org|su|info|pro|online|site|shop|store|biz|me|io|by|kz|ua)\b/i); if (x) site = x[0]; } });
    var sv = l.querySelector('input[name=site]').value.trim(), qv = l.querySelector('textarea[name=q]').value.trim(); if (sv) site = sv;
    if (!sv && !qv && !hist.length) { l.querySelector('textarea[name=q]').focus(); return null; }
    var text = ((sv ? 'Сайт: ' + sv + '\n' : '') + (qv ? 'Вопрос: ' + qv + '\n' : '') + (hist.length ? '\nИз чата на сайте:\n' + hist.slice(-12).map(function (m) { return (m.role === 'user' ? '👤 ' : '🤖 ') + m.content; }).join('\n') : '')).replace(/https?:\/\/\S+/g, '[ссылка]');   // антиспам заявок режет >2 ссылок
    return { l: l, contact: ctSel.value + ': ' + c, text: text.slice(0, 3500), site: site };
  }
  function fail(l, msg) { l.insertAdjacentHTML('beforeend', '<p class="rlc-err">' + (msg || 'Не отправилось') + ' — или напишите <a href="https://t.me/Reborn_Lab" target="_blank" rel="noopener">@Reborn_Lab</a>.</p>'); }
  box.querySelector('.rlc-send-lead').addEventListener('click', function () {
    var sb = this; if (sb.disabled) return;   // 13.11: заявки из чата приходили дважды — пока шла отправка, кнопку нажимали снова
    var d = leadData(); if (!d) return;
    sb.disabled = true; var sbt = sb.textContent; sb.textContent = 'Отправляем…';
    fetch(LEAD, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ topics: ['ИИ-консультант'], text: d.text, contact: d.contact, page: location.pathname, agree: true, hp: '', k: RL_T0.toString(36), t: Date.now() - RL_T0, h: RL_HUMAN ? 1 : 0 }) })
      .then(function (r) { if (r.ok) { d.l.innerHTML = '<p>✅ Готово! Николай напишет вам (' + esc(d.contact) + ').</p><button type="button" class="rlc-lead-btn">← вернуться к чату</button>'; d.l.querySelector('button').addEventListener('click', function () { d.l.hidden = true; form.hidden = false; box.querySelector('.rlc-ft').hidden = false; }); try { if (window.ym && window.RL_METRIKA) ym(window.RL_METRIKA, 'reachGoal', 'chat_lead'); } catch (e) {} } else { sb.disabled = false; sb.textContent = sbt; fail(d.l); } })
      .catch(function () { sb.disabled = false; sb.textContent = sbt; fail(d.l); });
  });
  function open() { box.classList.add('on'); btn.classList.add('hide'); if (GH) { RL_GOLOS.kick(); GH.speak(1800); } if (!log.children.length) render(); setTimeout(function () { inp.focus(); }, 50); try { if (window.ym && window.RL_METRIKA) ym(window.RL_METRIKA, 'reachGoal', 'chat_open'); } catch (e) {} }
  btn.addEventListener('click', open);
  box.querySelector('.rlc-x').addEventListener('click', function () { box.classList.remove('on'); btn.classList.remove('hide'); if (window.speechSynthesis && GH) speechSynthesis.cancel(); if (au) au.pause(); if (G) RL_GOLOS.kick(); });
  window.RL_CHAT = function (q) { open(); if (q) ask(q); };
  document.querySelectorAll('[data-open-chat]').forEach(function (b) { b.addEventListener('click', function () { open(); }); });   // 09.12: кнопка «Спросить Николя Аи» в блоке контактов (вместо формы)
  var pm = location.search.match(/[?&]oplata=([a-f0-9]{6,12})/);   // возврат из ЮKassa
  if (pm) {
    open();
    var pw = add('assistant', 'Проверяю оплату…'), tries = 0;
    (function chk() {
      fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ action: 'paystatus', pid: pm[1] }) }).then(function (r) { return r.json(); }).then(function (x) {
        if (x.status === 'paid') { pw.innerHTML = fmt('✅ Оплата получена, спасибо! Админ напишет вам в ближайшее время и покажет демо' + (x.site ? ' сайта ' + x.site : '') + '. Если удобнее — напишите сами @Reborn_Lab.'); try { if (window.ym && window.RL_METRIKA) ym(window.RL_METRIKA, 'reachGoal', 'chat_paid'); } catch (e) {} }
        else if (x.status === 'canceled') pw.innerHTML = fmt('Оплата не прошла или отменена. Можно попробовать ещё раз кнопкой «Оставить заявку» или написать @Reborn_Lab.');
        else if (++tries < 12) setTimeout(chk, 5000);
        else pw.innerHTML = fmt('Оплата пока в обработке. Как только она пройдёт, админ получит уведомление и напишет вам.');
      }).catch(function () { pw.innerHTML = fmt('Не получилось проверить оплату — напишите @Reborn_Lab.'); });
    })();
    try { history.replaceState(null, '', location.pathname); } catch (e) {}
  }
})();

// 12.11.2026 (Ник): «Поделиться страницей» в подвале всех страниц. Ссылка — api.rebornlab.ru/s/<путь>: там роботы Telegram/VK/WhatsApp
// получают превью (до нашего российского сервера Telegram не достаёт), а человек по ссылке сразу попадает на оригинал rebornlab.ru (301).
;(function () {
  var box = document.querySelector('[data-pageshare]'); if (!box) return
  var p = location.pathname
  if (document.querySelector('.share') || /^\/demo\//.test(p) || location.hostname !== 'rebornlab.ru') { box.remove(); return }   // у статей свой блок
  var url = 'https://api.rebornlab.ru/s' + p, u = encodeURIComponent(url), t = encodeURIComponent(document.title.replace(/\s+—\s+REBORN LAB$/, ''))
  var H = {tg: 'https://t.me/share/url?url=' + u + '&text=' + t, vk: 'https://vk.com/share.php?url=' + u + '&title=' + t, wa: 'https://wa.me/?text=' + t + '%20' + u, ok: 'https://connect.ok.ru/offer?url=' + u + '&title=' + t}
  box.querySelectorAll('[data-sh]').forEach(function (a) {
    var k = a.getAttribute('data-sh')
    if (H[k]) a.href = H[k]
    else if (k === 'copy') a.onclick = function () { try { navigator.clipboard.writeText(url) } catch (e) {} a.textContent = 'Ссылка скопирована' }
  })
})()

// 12.11.2026 (Ник): «Добавить в мониторинг» — любой сайт, IP или подсеть; сразу на мониторинг (rebornlab.ru/api/check?watch=…, служба hostcheck),
// потом мягко — подписка в боте. Лента «только что добавили» — ?feed=1 (адреса частично скрыты). Один блок на /monitoring-saitov/, /hosting/*, главной.
;(function () {
  var boxes = document.querySelectorAll('[data-watch]'); if (!boxes.length) return
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c] }) }
  function b64(v) { return btoa(unescape(encodeURIComponent(v))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '').slice(0, 62) }
  function ago(t) { var m = Math.max(0, Math.round((Date.now() / 1000 - t) / 60)); return m < 1 ? 'только что' : m < 60 ? m + ' мин' : m < 1440 ? Math.round(m / 60) + ' ч' : Math.round(m / 1440) + ' дн' }
  var KIND = {site: 'сайт', ip: 'сервер', net: 'подсеть'}
  function feed() {   // лента — из бота: последние 27 подписок, адреса скрыты (bos•••••s.ru) — как в ленте проверок
    fetch('https://api.rebornlab.ru/watch-feed.json', {cache: 'no-store'}).then(function (r) { return r.json() }).then(function (f) {
      var html = (f.items || []).slice(0, 27).map(function (x) {
        var c = x.up === true ? 'ok' : x.up === false ? 'bad' : 'wait'
        return '<li><i class="' + c + '"></i><b>' + esc(x.a || KIND[x.k]) + '</b> <span>' + (x.a ? KIND[x.k] + ' · ' : '') + (x.h ? esc(x.h) + ' · ' : '') + ago(x.t) + '</span></li>'
      }).join('') || '<li class="wbx-e">Пока пусто — добавьте первым</li>'
      boxes.forEach(function (b) { var u = b.querySelector('[data-wfeed]'); if (u) u.innerHTML = html; var t = b.querySelector('[data-wtot]'); if (t && f.total) t.textContent = '· всего на слежении ' + Number(f.total).toLocaleString('ru-RU') })
    }).catch(function () {})
  }
  var STATE = {ok: ['ok', 'открывается'], shield: ['ok', 'открывается (за защитой от ботов)'], unlinked: ['warn', 'заглушка «домен не прилинкован»'], stub: ['warn', 'вместо сайта заглушка'],
               broken: ['warn', 'открывается с ошибкой PHP'], dberror: ['warn', 'ошибка базы данных'], http_error: ['bad', 'сервер отвечает ошибкой'], down: ['bad', 'не отвечает'], timeout: ['bad', 'не дождались ответа']}
  function add(a, box) {
    var r = box.querySelector('.wbx-r'); r.hidden = false; r.className = 'wbx-r'; r.innerHTML = '<span class="wbx-spin"></span> Проверяем ' + esc(a) + '…'
    try { if (window.ym && window.RL_METRIKA) ym(window.RL_METRIKA, 'reachGoal', 'watch_site') } catch (e) {}
    fetch('/api/check?watch=' + encodeURIComponent(a), {cache: 'no-store'}).then(function (x) { return x.json() }).then(function (j) {
      if (j.ok) {
        var n = j.now || {}, st, cls
        if (j.kind === 'site') { var s0 = STATE[n.kind] || ['bad', 'не открывается']; cls = s0[0]; st = s0[1] + (n.code ? ' · код ' + n.code : '') + (n.ms ? ' · ' + (n.ms / 1000).toFixed(n.ms < 1000 ? 2 : 1).replace('.', ',') + ' с' : '') + (n.cert_bad ? ' · сертификат недействителен' : '') }
        else if (j.kind === 'ip') { cls = n.up ? 'ok' : 'bad'; st = n.up ? 'сервер отвечает (порты 443/80)' : 'сервер не отвечает на портах 443/80' }
        else { cls = n.up ? (n.up >= n.of / 2 ? 'ok' : 'warn') : 'bad'; st = 'отвечают ' + n.up + ' из ' + n.of + ' первых серверов подсети' }
        var ic = cls === 'ok' ? '🟢' : cls === 'warn' ? '🟠' : '🔴', hl = j.hm_level === 'ok' ? 'работает' : j.hm_level === 'warn' ? 'частичные сбои' : j.hm_level === 'down' ? 'сбой' : ''
        var hostLink = j.key === 'beget' ? '<a href="/beget/server/">мониторинг Beget →</a>' : j.key ? '<a href="/hosting/' + esc(j.key) + '/">статус ' + esc(j.hoster) + (hl ? ': ' + hl : '') + ' →</a>' : ''
        var bot = 'https://t.me/rebornlab_bot?start=w_' + b64(j.addr)
        r.className = 'wbx-r ' + (cls === 'ok' ? 'ok' : 'bad')
        r.innerHTML = '<div class="wbx-now">' + ic + ' <b>' + esc(j.addr) + '</b> — ' + st + '</div>' +
          '<div class="wbx-meta">' + (j.hoster ? 'Хостинг: ' + esc(j.hoster) : 'Хостинг не определили') + (hostLink ? ' · ' + hostLink : '') +
          (j.kind === 'site' ? ' · <a href="/monitoring-saitov/#' + encodeURIComponent(j.addr) + '">подробная проверка →</a>' : '') + '</div>' +
          '<div class="wbx-bot"><span><b>Чтобы следить постоянно</b> — откройте бота: адрес сразу будет в вашем списке, проверка каждые 10 минут, сообщение в Telegram при сбое и восстановлении. Бесплатно, до 10 адресов.</span>' +
          '<a class="btn btn-acc" href="' + bot + '" target="_blank" rel="noopener" data-goal="watch_bot">🔔 Следить в боте</a></div>'
      } else {
        r.className = 'wbx-r bad'
        r.innerHTML = j.error === 'blocked' ? '⛔ Это хостинг ' + esc(j.hoster) + ': он закрывает наши проверки, поэтому следить за ним мы не можем.' :
          j.error === 'nodns' ? 'Не нашли такой домен в DNS — проверьте адрес.' : j.error === 'private' ? 'Это внутренний адрес — проверяем только сайты и серверы в интернете.' :
          j.error === 'limit' ? 'Слишком много проверок подряд — подождите несколько минут.' : 'Не похоже на адрес сайта, IP или подсеть. Пример: mysite.ru, 45.130.41.12 или 45.130.41.0/24.'
      }
    }).catch(function () { r.className = 'wbx-r bad'; r.textContent = 'Не получилось — попробуйте через минуту.' })
  }
  window.RL_WATCH_ADD = function (a) { var b = boxes[0]; if (b) { b.querySelector('input[name=a]').value = a; add(a, b); b.scrollIntoView({behavior: 'smooth', block: 'center'}) } }
  boxes.forEach(function (box) {
    var f = box.querySelector('.wbx-f'), h = box.getAttribute('data-host')
    if (h) f.querySelector('input').placeholder = 'Сайт на ' + h + ' или IP сервера'
    f.addEventListener('submit', function (e) {   // 12.11: исправляем опечатки сами — «site..com», пробелы, http://, путь
      e.preventDefault(); var inp = f.querySelector('input')
      var v = inp.value.trim().toLowerCase().replace(/^[a-z]+:\/\//, '').replace(/\s+/g, '').replace(/,/g, '.').replace(/\.{2,}/g, '.')
      if (!/\/\d+$/.test(v)) v = v.split('/')[0]
      v = v.replace(/^\.+|\.+$/g, ''); inp.value = v; if (v) add(v, box)
    })
  })
  feed(); setInterval(feed, 120000)
})()

// 21.11.2026 (Ник: «где мониторинг хостингов — добавь им партнёрские ссылки»): карточка хостинга в мониторинге → + «сайт ↗» (партнёрская, nofollow).
// Карточки собирают страницы /hosting/ и /monitoring-saitov/ (tools-mk_proverka.py): (window.rlhp || …)(slug, html)
window.rlhp = function (k, s) {
  var GO = {regru: 1, timeweb: 1, sprinthost: 1, mchost: 1, majordomo: 1, ihc: 1, jino: 1, ruweb: 1, netangels: 1, spaceweb: 1, fornex: 1, vdsina: 1, adminvps: 1, firstvds: 1};
  if (!GO[k] || s.indexOf('<a class="h hl"') !== 0) return s;
  return '<div class="h hl hp">' + s.replace('<a class="h hl"', '<a class="hp-in"') +
    '<a class="hp-go" href="/go/h-' + k + '" target="_blank" rel="sponsored nofollow noopener" title="Сайт хостинга — партнёрская ссылка">сайт ↗</a></div>';
};

// 21.11.2026 (Ник): переключатель фона — светлый / тёмный, запоминается в браузере
document.addEventListener('click', (e) => {
  const b = e.target.closest('[data-theme-toggle]'); if (!b) return
  const light = document.documentElement.getAttribute('data-theme') !== 'light'
  if (light) document.documentElement.setAttribute('data-theme', 'light'); else document.documentElement.removeAttribute('data-theme')
  try { localStorage.setItem('rl_theme', light ? 'light' : 'dark') } catch (_) {}
  try { window.ym && ym(window.RL_METRIKA, 'reachGoal', light ? 'theme_light' : 'theme_dark') } catch (_) {}
})

// 26.11.2026 рилс на главной: грузим видео при прокрутке, звук по кнопке, перемотка по пунктам
;(()=>{const s=document.getElementById('reel');if(!s)return;const v=s.querySelector('video'),snd=s.querySelector('.reel-snd'),bar=s.querySelector('.reel-prog i'),bs=[...s.querySelectorAll('.reel-list button')];
let loaded=false;const load=()=>{if(!loaded){v.src=v.dataset.src;loaded=true}};
new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){load();v.play().catch(()=>{})}else v.pause()}),{threshold:.35}).observe(v);
v.addEventListener('timeupdate',()=>{bar.style.width=(v.currentTime/v.duration*100||0)+'%';let k=-1;bs.forEach((b,i)=>{if(v.currentTime>=+b.dataset.t)k=i});bs.forEach((b,i)=>b.classList.toggle('on',i===k))});
snd.addEventListener('click',()=>{load();v.muted=!v.muted;if(!v.muted){v.currentTime=0;v.play()}snd.classList.toggle('on',!v.muted);snd.textContent=v.muted?'🔈 Со звуком':'🔇 Без звука';try{window.ym&&ym(window.RL_METRIKA,'reachGoal','reel_sound')}catch(e){}});
bs.forEach(b=>b.addEventListener('click',()=>{load();v.currentTime=+b.dataset.t;v.play().catch(()=>{})}));
v.addEventListener('click',()=>v.paused?v.play():v.pause());
})();
;(function(){ // 30.11: кнопка «Скопировать» у команды проверки Мака в статье
  var blocks=document.querySelectorAll('.prose pre');
  for(var i=0;i<blocks.length;i++){(function(pre){
    var code=pre.querySelector('code'); if(!code) return;
    if(!/rebornlab\.ru\/dl\/mac\.sh/.test(code.textContent)) return;
    if(pre.dataset.cp) return; pre.dataset.cp='1';
    var b=document.createElement('button'); b.type='button'; b.className='pre-copy'; b.textContent='Скопировать';
    b.addEventListener('click',function(){
      var t=code.textContent.trim();
      function ok(){b.textContent='Скопировано ✓'; setTimeout(function(){b.textContent='Скопировать'},2000);}
      function fb(){var ta=document.createElement('textarea'); ta.value=t; document.body.appendChild(ta); ta.select(); try{document.execCommand('copy'); ok();}catch(e){} ta.remove();}
      if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(t).then(ok,fb);}else{fb();}
    });
    pre.appendChild(b);
  })(blocks[i]);}
})();
;// 05.12.2026: живые блоки в статьях журнала — графики, чек-листы, подбор, фильтр таблицы, бегущие цифры, калькулятор
(function(){
  var seen=function(el,fn){if(!('IntersectionObserver' in window)){fn();return}var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){io.disconnect();fn()}},{threshold:.25});io.observe(el)};
  var fmt=function(n){return String(n).replace(/\B(?=(\d{3})+(?!\d))/g,' ')};
  document.querySelectorAll('[data-w="bars"]').forEach(function(w){var max=+w.dataset.max||Math.max.apply(null,[].map.call(w.querySelectorAll('[data-v]'),function(i){return +i.dataset.v}));
    w.querySelectorAll('[data-v]').forEach(function(i){var v=+i.dataset.v;i.innerHTML='<span class="wb-l">'+i.dataset.l+'</span><span class="wb-t"><em style="width:0"></em></span><b>'+(i.dataset.s||v+(w.dataset.unit||''))+'</b>';if(i.dataset.hl)i.classList.add('hl')});
    seen(w,function(){w.querySelectorAll('[data-v]').forEach(function(i,k){setTimeout(function(){i.querySelector('em').style.width=(Math.max(1.5,+i.dataset.v/max*100))+'%'},k*90)})})});
  document.querySelectorAll('[data-w="count"] [data-to]').forEach(function(b){var to=+b.dataset.to,dec=(b.dataset.to.split('.')[1]||'').length;b.textContent='0';seen(b,function(){var t0=null;function f(ts){if(!t0)t0=ts;var k=Math.min(1,(ts-t0)/1300),e=1-Math.pow(1-k,3);b.textContent=fmt((to*e).toFixed(dec)).replace('.',',')+(b.dataset.u||'');if(k<1)requestAnimationFrame(f)}requestAnimationFrame(f)})});
  document.querySelectorAll('[data-w="check"]').forEach(function(w,wi){var key='rlck:'+location.pathname+':'+wi,st={};try{st=JSON.parse(localStorage.getItem(key)||'{}')}catch(e){}
    var bx=w.querySelectorAll('input[type=checkbox]'),bar=document.createElement('div');bar.className='wc-bar';bar.innerHTML='<span></span><i><em></em></i>';w.insertBefore(bar,w.firstChild);
    function upd(){var n=0;bx.forEach(function(c){if(c.checked)n++});bar.querySelector('span').textContent='Готово '+n+' из '+bx.length+(n===bx.length?' — отлично':'');bar.querySelector('em').style.width=(n/bx.length*100)+'%';w.classList.toggle('done',n===bx.length)}
    bx.forEach(function(c,i){c.checked=!!st[i];c.addEventListener('change',function(){st[i]=c.checked;try{localStorage.setItem(key,JSON.stringify(st))}catch(e){}upd()})});upd()});
  document.querySelectorAll('[data-w="quiz"]').forEach(function(w){var cfg;try{cfg=JSON.parse(w.querySelector('script').textContent)}catch(e){return}var i=0,sc={};
    function draw(){if(i<cfg.q.length){var q=cfg.q[i];w.innerHTML='<div class="wq-n">Вопрос '+(i+1)+' из '+cfg.q.length+'</div><div class="wq-q">'+q.t+'</div><div class="wq-a">'+q.a.map(function(a,k){return '<button type="button" data-k="'+k+'">'+a.t+'</button>'}).join('')+'</div>';
      w.querySelectorAll('[data-k]').forEach(function(b){b.onclick=function(){var s=q.a[+b.dataset.k].s||{};for(var k in s)sc[k]=(sc[k]||0)+s[k];i++;draw()}})}
      else{var best=Object.keys(cfg.r).sort(function(a,b){return (sc[b]||0)-(sc[a]||0)})[0],r=cfg.r[best];w.innerHTML='<div class="wq-n">Результат</div><div class="wq-q">'+r.t+'</div><p class="wq-d">'+r.d+'</p>'+(r.u?'<a class="btn btn-acc" href="'+r.u+'">'+(r.b||'Подробнее')+' <span class="arrow">→</span></a> ':'')+'<button type="button" class="btn wq-re">Пройти ещё раз</button>';w.querySelector('.wq-re').onclick=function(){i=0;sc={};draw()};try{window.ym&&ym(window.RL_METRIKA,'reachGoal','quiz_done')}catch(e){}}}
    draw()});
  document.querySelectorAll('[data-w="filter"]').forEach(function(w){var bs=w.querySelectorAll('[data-f]'),rows=w.querySelectorAll('tbody tr'),cnt=w.querySelector('[data-cnt]');
    function apply(f){var n=0;rows.forEach(function(r){var ok=f==='all'||(' '+(r.dataset.tags||'')+' ').indexOf(' '+f+' ')>=0;r.hidden=!ok;if(ok)n++});bs.forEach(function(b){b.classList.toggle('on',b.dataset.f===f)});if(cnt)cnt.textContent=n}
    bs.forEach(function(b){b.onclick=function(){apply(b.dataset.f)}});apply('all')});
  document.querySelectorAll('[data-w="calc"]').forEach(function(w){var ins=w.querySelectorAll('input,select'),outs=w.querySelectorAll('[data-f]');
    function run(){var v={};ins.forEach(function(x){v[x.name]=parseFloat(String(x.value).replace(',','.'))||0});outs.forEach(function(o){try{var r=Function.apply(null,Object.keys(v).concat('return ('+o.dataset.f+')')).apply(null,Object.keys(v).map(function(k){return v[k]}));var d=+(o.dataset.d||0);o.textContent=isFinite(r)?fmt(r.toFixed(d)).replace('.',','):'—'}catch(e){o.textContent='—'}})}
    ins.forEach(function(x){x.addEventListener('input',run)});run()});
})();

// 05.12.2026 (Ник): журнал — первые 15 статей, дальше кнопка «Показать ещё» (+15). Без JS видны все — ссылки для поиска остаются в HTML.
(function () {
  var box = document.getElementById('jr-posts'), btn = document.getElementById('jr-more');
  if (!box || !btn) return;
  var step = +box.getAttribute('data-step') || 15, items = Array.prototype.slice.call(box.children), shown = step;
  function show() {
    items.forEach(function (el, i) { el.style.display = i < shown ? '' : 'none'; });
    var left = items.length - shown;
    if (left <= 0) btn.parentNode.style.display = 'none';
    else btn.firstChild.nodeValue = 'Показать ещё ' + Math.min(step, left) + ' из ' + left + ' ';
  }
  btn.addEventListener('click', function () { shown += step; show(); });
  show();
})();
