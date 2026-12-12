// Точечная карта мира из world-atlas land-110m (открытые данные Natural Earth) → img/map.svg
import fs from 'fs'
const topo = JSON.parse(fs.readFileSync(process.argv[2]))
const {scale:[sx,sy],translate:[tx,ty]} = topo.transform
const arcs = topo.arcs.map(a=>{let x=0,y=0;return a.map(([dx,dy])=>{x+=dx;y+=dy;return [x*sx+tx,y*sy+ty]})})
const arc = i => i>=0 ? arcs[i] : arcs[~i].slice().reverse()
const polys=[]
const land = topo.objects.land
for (const g of land.geometries) {
  const ps = g.type==='Polygon'?[g.arcs]:g.arcs
  for (const p of ps) polys.push(p.map(ring=>ring.flatMap(arc)))
}
const inRing=(x,y,r)=>{let c=false;for(let i=0,j=r.length-1;i<r.length;j=i++){const[xi,yi]=r[i],[xj,yj]=r[j];if((yi>y)!=(yj>y)&&x<(xj-xi)*(y-yi)/(yj-yi)+xi)c=!c}return c}
const inLand=(x,y)=>polys.some(p=>inRing(x,y,p[0])&&!p.slice(1).some(h=>inRing(x,y,h)))
const W=1000, lat0=78, lat1=-56, step=2.1
const H=Math.round(W*(lat0-lat1)/360)
let out=''
for(let lat=lat0;lat>lat1;lat-=step) for(let lon=-180;lon<180;lon+=step){
  if(inLand(lon+step/2,lat-step/2)){const X=((lon+180)/360*W).toFixed(1),Y=((lat0-lat)/(lat0-lat1)*H).toFixed(1);out+=`M${X} ${Y}h0`}
}
fs.writeFileSync(process.argv[3],`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}"><path d="${out}" stroke="#7d9a86" stroke-width="3.4" stroke-linecap="round" opacity=".55"/></svg>`)
console.log('H',H,'bytes',fs.statSync(process.argv[3]).size)
