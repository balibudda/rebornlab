const fs=require('fs'); const src=fs.readFileSync(process.argv[2],'utf8'); const core=src.slice(src.indexOf('/*SEARCH-CORE:START*/'),src.indexOf('/*SEARCH-CORE:END*/'));
eval(core.replace('var RLS','global.RLS'));
const R=require('path').join(__dirname,'../../')+'/'; const data=JSON.parse(fs.readFileSync(R+'search.json')), X=JSON.parse(fs.readFileSync(R+'search-x.json'));
const T=[
// раскладка
['ьфклуездфсу','marketpl|komissii|yunit|s-market'],['jgkfnf yf cfqnt','priem-platezhej|oplat'],['ctj','seo'],['cfqn yt jnrhsdftncz','ne-otkryvaetsya|monitoring'],['ljvty','domen'],['gjxnf','pochta|spam'],[',trfg','bekap|backup|kopii'],['ыущ','seo'],['цщкв','wordpress'],['вщьфшт','domen'],
// опечатки
['вордпрес','wordpress'],['ворпресс','wordpress'],['битркис','bitrix'],['маркетплейсс','marketpl|komissii|yunit|s-market'],['комисии','komissii'],['нейросить','nejroset|claude|ii'],['хостиг','hosting|ostatsya|esli-hosting'],['домеен','domen'],['сертефикат','sertif|ssl|monitoring|voprosy|https'],['востановление','vosstanov|restore'],['перенес сайта','perenos|migration|pereez'],['оптимизацыя','uskorit|seo|optim'],['калькулятр','kalkulyator'],['апгрейд','.'],
// латиница/транслит
['sajt ne rabotaet','ne-otkryvaetsya|site-fix|beget-ne-rabotaet|monitoring|voprosy'],['komissii','komissii'],['marketplejs','marketpl|komissii|yunit|s-market'],['nejroset','nejroset|ii|claude'],
// длинные фразы
['что делать если сайт не открывается','ne-otkryvaetsya|monitoring|site-fix|voprosy'],['как перенести сайт с бегета на другой хостинг','pereez|ostatsya|perenos|migration|beget'],['сколько стоит сделать интернет магазин','skolko-stoit|magazin'],['почему письма с сайта попадают в спам','spam'],['как защитить сайт от взлома','zashchit|cifrovaya|troyan|servery|security'],['какую версию php выбрать для битрикса','php|bitrix'],['где взять клиентов для малого бизнеса','gde-brat-klientov|lokalnyj|klient'],['нужно ли платить ндс на усн в 2027','komissii|yunit'],['как продавать на озоне без комиссии','komissii|s-marketplejsa|yunit|svoj-internet'],
// бренды/цифры
['404','404|.'],['500 ошибка','500|502|oshibk|voprosy|slomalsya'],['2027','2027'],['1с битрикс','bitrix'],['reg.ru','reg|hosting|domen'],['яндекс маркет','komissii|kartochka|marketpl'],['wb','komissii|marketpl|s-marketplejsa|yunit'],['ии','ii|nejroset|claude'],
];
let ok=0,bad=[];
for (const [q,exp] of T){ const r=RLS.search(data,X,q); const top=r.list.slice(0,3).map(x=>x.u); const pass=top.some(u=>new RegExp(exp).test(u)); if(pass) ok++; else bad.push([q,exp,r.fixed,r.list.slice(0,3).map(x=>x.u)]); }
console.log(`ok ${ok}/${T.length}`); bad.forEach(b=>console.log('✗',JSON.stringify(b[0]),'ждали',b[1],b[2]?'(испр: '+b[2]+')':'','→',b[3].join(' | ')));
// мусор и крайние случаи: не падать, быстро
const junk=['','   ','?','<script>alert(1)</script>','c++','(',')','*','\\','[[[',"'; drop table",'ё','йййййййййййййййййййййййййййййй','a'.repeat(300),'сайт '.repeat(40),'😀 сайт','!!!','.','-','https://rebornlab.ru/journal/','8.8.8.8','192.168.0.1','пример.рф','ОЧЕНЬ ГРОМКИЙ ЗАПРОС ПРО SEO','  php  '];
let worst=0; for (const q of junk){ const t=Date.now(); try{ const r=RLS.search(data,X,q); const ms=Date.now()-t; worst=Math.max(worst,ms); console.log('ok',JSON.stringify(q.slice(0,30)),ms+'мс',r.list.length,'рез.',r.fixed?'испр:'+r.fixed:'', r.list[0]?r.list[0].u:''); }catch(e){ console.log('ПАДЕНИЕ',JSON.stringify(q),e.message); } }
console.log('худшее время',worst,'мс');
