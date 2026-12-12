// Туманные горы для фона → site/img/mountains.svg (детерминированный шум)
import fs from 'fs'
let s=7;const rnd=()=>(s=(s*16807)%2147483647)/2147483647
const W=1600,H=420
function ridge(base,amp,peaks,jag){const pts=[];const n=160;const P=Array.from({length:peaks},()=>[rnd()*W,amp*(.45+rnd()*.55),120+rnd()*260])
 for(let i=0;i<=n;i++){const x=i/n*W;let y=0;for(const[px,h,w]of P){y=Math.max(y,h*Math.max(0,1-Math.abs(x-px)/w)**1.25)}y+=(rnd()-.5)*jag;pts.push([x,base-y])}
 return `M0 ${H} `+pts.map(([x,y])=>`L${x.toFixed(0)} ${y.toFixed(0)}`).join(' ')+` L${W} ${H}Z`}
const layers=[[250,230,7,14,'#c9d6d3',.55],[300,170,8,12,'#a9bfb4',.6],[350,120,9,10,'#7f9f86',.55],[395,70,10,8,'#5f8a62',.5]]
let out=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}"><defs><linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset=".55" stop-color="#f4f6f5" stop-opacity="0"/><stop offset="1" stop-color="#f4f6f5"/></linearGradient></defs>`
for(const[b,a,p,j,c,o]of layers)out+=`<path d="${ridge(b,a,p,j)}" fill="${c}" opacity="${o}"/>`
out+=`<rect width="${W}" height="${H}" fill="url(#f)"/></svg>`
fs.writeFileSync(process.argv[2],out);console.log(fs.statSync(process.argv[2]).size)
