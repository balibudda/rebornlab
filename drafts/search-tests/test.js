const fs=require('fs'); const src=fs.readFileSync(process.argv[2],'utf8'); const core=src.slice(src.indexOf('/*SEARCH-CORE:START*/'),src.indexOf('/*SEARCH-CORE:END*/'));
eval(core.replace('var RLS','global.RLS'));
const R=require('path').join(__dirname,'../../')+'/'; const data=JSON.parse(fs.readFileSync(R+'search.json')), X=JSON.parse(fs.readFileSync(R+'search-x.json'));
// [запрос, ожидаемая часть адреса в топ-3]
const T=[
['зрз','php-2027'],['php','php-2027'],['пхп','php-2027'],['php 8.5','php-2027'],['какую версию php','php-2027'],['версия пхп','php-2027'],
['вордпресс','wordpress'],['wordpress','wordpress'],['цщквзкуыы','wordpress'],['обновления плагинов','wordpress-obnovleniya'],['плагины вп','wordpress-obnovleniya'],['WP Rocket','wordpress-obnovleniya'],
['битрикс','bitrix'],['битрих','bitrix'],['bitrix','bitrix'],[',bnhbrc','bitrix'],['троян','troyan'],['вирус на сайте','troyan'],['взломали сайт','slomalsya'],
['бегет','/beget/'],['beget','/beget/'],[',tutn','/beget/'],['багет не работает','beget'],['502','502'],['ошибка 502','502'],['бегет 502','502'],
['комиссии маркетплейсов','komissii'],['комиссия озон','komissii'],['комиссии вб','komissii'],['валберис','komissii|marketpl|yunit'],['вайлдберриз штраф','s-marketplejsa|komissii'],['юнит экономика','yunit'],['юнит-экономика','yunit'],['unit economics','yunit'],['ютиn','yunit'],['юнит эконмика','yunit'],
['ндс 22','komissii'],['порог усн','komissii|yunit'],['с маркетплейса на сайт','s-marketplejsa'],
['сколько стоит сайт','skolko-stoit'],['цена сайта','skolko-stoit'],['стоимость сайта','skolko-stoit'],['скольео стоит сайт','skolko-stoit'],
['восстановить сайт','vosstanov'],['восстановление сайта','vosstanov'],['востановить сайт','vosstanov'],['веб архив','arhiv'],['вебархив','arhiv'],['восст','vosstanov'],
['хостинг упал','hosting'],['переезд на другой хостинг','pereez|ostatsya'],['таймвеб','timeweb'],['timeweb','timeweb'],
['спам письма','spam'],['письма в спам','spam'],['spf dkim','spam'],['dkim','spam'],['почта не приходит','spam|pochta'],
['ssl','ssl|sertif|monitoring|https|voprosy'],['сертификат','sertif|ssl|monitoring|proverk'],
['домен','domen'],['продлить домен','domen'],['домен на подрядчике','podryadchike'],['домен госуслуги','gosuslugi'],
['нейросеть врёт','nejroset-vret'],['алиса старые цены','nejroset-vret'],['ии агент бюджет','ii-agent-szheg'],['лимиты api','ii-agent-szheg'],
['claude code','claude-code'],['клод','claude'],['chatgpt или claude','claude-chatgpt'],['какую нейросеть выбрать','claude-chatgpt'],['гемини','claude-chatgpt'],
['промпт','kak-stavit-zadachu'],['как писать промпт','kak-stavit-zadachu'],['задача нейросети','kak-stavit-zadachu'],
['rag','baza-znanij'],['база знаний','baza-znanij'],['ии помощник','baza-znanij|ii-'],
['калькулятор на сайт','kalkulyatory'],['виджеты','kalkulyatory'],['умный поиск','umnyj-poisk'],['поиск с опечатками','umnyj-poisk'],
['мобильная версия','mobilnaya'],['заявки с телефона','mobilnaya'],['всплывающие окна','calm-web'],['попап','calm-web'],
['короткие видео','korotkie-video'],['reels','korotkie-video'],['шортс','korotkie-video'],
['оплата на сайте','priem-platezhej'],['эквайринг','priem-platezhej'],['подписки','ustalost|priem'],['закрытый клуб','zakrytyj-klub'],['платный доступ','zakrytyj-klub'],
['редизайн','redizajn'],['устаревший сайт','priznaki-ustarevshego'],['тренды дизайна','trendy-veb-dizajna'],
['seo 2027','seo-2027'],['сео','seo'],['продвижение сайта','raskrut|seo'],['раскрутка','raskrut'],['llms.txt','popast-v-otvety|geo-ai|nejroset-vret'],['ответы нейросетей','popast-v-otvety'],
['мифы','mify'],['пузыри','mify|.'],['агентная торговля','agentnaya'],['ии агенты','agent'],
['бэкап','bekap|backup|kopii'],['бекап','bekap|backup|kopii'],['резервная копия','bekap|kopii|backup'],['мониторинг сайта','monitoring'],
['сайт не открывается','ne-otkryvaetsya|monitoring'],['впн','ne-otkryvaetsya|vpn|monitoring'],['блокировки','blokirovki|ne-otkryvaetsya'],
['vps','vps|servery'],['впс','vps|servery'],['рейтинг vps','reyting-vps'],['сервер','server'],['настройка сервера','servery'],
['сайт за день','srochno'],['срочно сайт','srochno'],['конструктор','konstruktor'],['тильда','konstruktor|cms'],['cms','cms'],['какую cms','kakuyu-cms'],['modx','cms|modx'],
['интернет магазин','magazin'],['карточка товара','kartochka'],['фид','kartochka'],['яндекс товары','kartochka'],
['клиенты','klient'],['где брать клиентов','gde-brat-klientov'],['телеграм','telegram|klient'],['бот','rebornlab_bot|bot'],
['фишинг','fishing'],['клон сайта','klon'],['парсеры','boty-parsery'],['боты нагрузка','boty-parsery'],['ускорить сайт','uskorit'],['тяжелый сайт','uskorit'],['тормозит сайт','uskorit'],
['шрифты','shrifty'],['google fonts','shrifty'],['cdn','shrifty|cdn'],['вход через google','vhod-cherez'],['apple id','vhod-cherez'],
['macbook','macbook'],['макбук','macbook'],['проверка макбука','macbook'],
['кейсы','/cases/'],['омматех','ommatech'],['электротормоза','electric|torm'],['контакты','/contact/'],['о студии','/about/'],['услуги','/services/'],
['разработка сайтов','web-development|services'],['перенос сайта','perenos|pereez|migration'],['поддержка сайта','support|podderzh'],
['ip сервера','/beget/server/'],['проверить сервер','server'],['статус бегет','/beget/'],
['трафик упал','trafik-upal'],['позиции на месте','trafik-upal'],['аналитика врет','dark-social'],['тёмный трафик','dark-social'],['utm','dark-social'],
['152-фз','reglament|claude-chatgpt|152|trebovaniya'],['персональные данные','reglament|152|calm'],['галочка согласия','calm-web'],
['human made','human-made'],['написал человек','human-made'],['ии тексты','human-made|kak-stavit|nejroset|claude'],
['программатик сео','programmatic'],['тысяча страниц','programmatic|mify'],['справочник','spravochnik'],
['сайт от нейросети','sajt-ot-nejroseti'],['вайбкодинг','sajt-ot-nejroseti'],['вайб-кодинг','sajt-ot-nejroseti'],
['разработчик пропал','kinul-razrabotchik'],['кинул разработчик','kinul-razrabotchik'],['фрилансер пропал','kinul-razrabotchik'],
['лента новостей телеграм','telegram-lenta'],['локальный бизнес','lokalnyj'],['яндекс карты','lokalnyj'],['нужен ли сайт','nuzhen-li-sajt'],
];
let ok=0, bad=[]; const t0=Date.now();
for (const [q,exp] of T){ const r=RLS.search(data,X,q); const top=r.list.slice(0,3).map(x=>x.u); const re=new RegExp(exp); const pass=top.some(u=>re.test(u)); if(pass) ok++; else bad.push([q,exp,r.fixed,r.list.slice(0,3).map(x=>x.u+' '+x.t.slice(0,40))]); }
console.log(`ok ${ok}/${T.length}  ${(Date.now()-t0)/T.length|0} мс на запрос`);
for (const b of bad) console.log('✗',JSON.stringify(b[0]),'→ ждали',b[1],b[2]?'(испр: '+b[2]+')':'','\n   ',b[3].join('\n    '));
