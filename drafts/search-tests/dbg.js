const fs=require('fs'); const src=fs.readFileSync(process.argv[2],'utf8'); let core=src.slice(src.indexOf('/*SEARCH-CORE:START*/'),src.indexOf('/*SEARCH-CORE:END*/'));
core=core.replace("return { list: res.slice(0, 10)","global.DBG={groups:groups,idf:idf,res:res.slice(0,6).map(r=>[Math.round(r.s),r.x.u,M[I.docs.findIndex(o=>o.x===r.x)].map(v=>+v.toFixed(1))])}; return { list: res.slice(0, 10)");
eval(core.replace('var RLS','global.RLS'));
const R=require('path').join(__dirname,'../../')+'/'; const data=JSON.parse(fs.readFileSync(R+'search.json')), X=JSON.parse(fs.readFileSync(R+'search-x.json'));
for (const q of process.argv.slice(3)){ RLS.search(data,X,q); console.log('##',q, JSON.stringify(DBG.groups.map(g=>g.a.map(a=>a.w+':'+a.k.toFixed(2)))), DBG.idf.map(v=>v.toFixed(2))); DBG.res.forEach(r=>console.log('  ',r.join(' '))); }
const k=data.find(x=>x.u.includes('komissii')); console.log(JSON.stringify(k).slice(0,600));
