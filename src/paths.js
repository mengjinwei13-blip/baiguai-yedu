// Fixed regional landmarks. The two doors join corresponding ends of each side path.
import {secrets,towns} from './lore.js'
import {WIDTH,INNER,center as mid} from './terrain.js'
const patterns=[
 'w0 h0 c b0 w1 r0 m0 w2 h1 r1 a w4 b1 r2 w3 m1',
 'w0 h0 r0 c b0 w1 h1 w2 m0 r1 b1 w3 r2 w4 a m1',
 'b0 c w0 h0 w1 r0 m0 r1 w2 a w4 h1 r2 m1 b1 w3',
 'h0 r0 c w0 m0 b0 w1 w2 r1 h1 w4 r2 w3 b1 m1 a',
 'w0 c m0 r0 w2 h0 b0 w1 r1 b1 h1 w4 a m1 w3 r2',
 'c h0 w1 w0 b0 m0 r0 w4 r1 h1 w2 b1 r2 a w3 m1',
 'r0 b0 w0 c m0 h0 w1 r1 w2 b1 w3 h1 m1 w4 r2 a',
 'h0 w0 b0 r0 c w1 a m0 r1 w4 w2 r2 b1 h1 m1 w3',
 'w0 c r0 h0 m0 w1 b0 w2 r1 w4 a b1 m1 w3 h1 r2',
 'c r0 w0 b0 w2 h0 m0 w1 w3 r1 h1 m1 r2 b1 w4 a'
]
const links=[[3,13,8],[3,12],[2,10],[4,13,9],[1,11],[3,12],[6,13],[4,10],[2,13],[3,11]]
// Leave a full patrol on either side of each animal, including next to another one.
// A portal or pier gets its own stretch of riverbank and a clear path from both ends.
const spacing=k=>({w:186,m:90,a:105,b:80,d:92,f:127,h:65,r:66,c:71})[k[0]]
const layouts=patterns.map((path,z)=>{
 const route=path.split(' ').flatMap((k,i)=>{
  const n=links[z].indexOf(i)
  return n<0?[k]:[k,n===2?'f':'d'+n]
 })
 const s=route.map((k,i)=>i?spacing(k)+spacing(route[i-1])+12:0)
 const free=WIDTH-1020-907-s.reduce((a,b)=>a+b,0)
 const drift=s.map((_,i)=>i?1+.42*Math.sin(i*1.73+z*3.21):0)
 const weight=free/drift.reduce((a,b)=>a+b,0)
 let x=907
 return Object.fromEntries(route.map((k,i)=>[k,Math.round(x+=s[i]+weight*drift[i])]))
})
export const mouths=z=>[layouts[z].d0,layouts[z].d1]
export function mainPath(g,add,center,radius){
 const z=g.z,t=towns[z],v=layouts[z],doors=mouths(z)
 add('sign',133,46,109,'舆图','post')
 add('npc',z?352+z%3*27:360,z?[-23,53,-11][z%3]:-34,129,t.npc,'villager'+z)
 const slot=(code,type,dy,width,title,asset,n)=>{
  const x=v[code],base=center(x,z)
  const offset=Math.round(dy+Math.sin(z*2.3+x*.0024)*31)
  const floor=({altar:472,well:410,wild:496})[type]||379
  dy=Math.round(Math.min(type==='wild'?606:659,Math.max(floor,base+offset))-base)
  const extra=type==='wild'?{n,roam:90+(z*11+n*7)%21}:{n}
  add(type,x,dy,width,title,asset,extra)
 }
 slot('h0','herb',114,65,'灵草','herb',0)
 slot('c','clue',-104,90,'灯谜','scroll')
 slot('b0','chest',77,105,'宝匣','chest',0)
 slot('b1','chest',-97,103,'宝匣','chest',1)
 for(let i=0;i<3;i++)slot('r'+i,'rune',[121,-102,94][i],80,t.rune+' · '+['壹','贰','叁'][i],'charm',i)
 for(let i=0;i<5;i++)slot('w'+i,'wild',[16,-30,82,-25,73][i],[123,142,146,160,139][i],'','',i)
 slot('m0','well',-93,124,'静修','burner',0)
 slot('m1','well',96,115,'静修','burner',1)
 slot('h1','herb',-121,65,'灵草','herb',1)
 slot('a','altar',-63,182,'解阵','temple')
 add('boss',WIDTH-625,26+Math.round(26*Math.cos(z)),207,'','',{n:5})
 add('exit',WIDTH-213,11,258,'出境','gate')
 if(v.f)add('ferry',v.f,379-center(v.f,z),206,'渡船','boat')
 doors.forEach((x,n)=>add('portal',x,Math.max(383-center(x,z),34-radius(x,z)),112,secrets[z].name,'door'+z,{n}))
}
const caves=[
 'k0 w0 h0 k1 s m w3','w0 k0 s h0 w3 k1 m','k0 m w3 s w0 h0 k1','w3 k0 w0 k1 m s h0',
 'w3 s k0 m h0 k1 w0','k0 h0 w0 m k1 w3 s','m w3 k0 h0 s w0 k1','w0 k0 w3 h0 m k1 s',
 'h0 w0 s k0 m w3 k1','k0 w3 m k1 w0 s h0'
]
export function innerPath(g,add){
 const z=g.z,u=secrets[z],t=towns[z]
 add('portal',130,-33,128,'回到西口','door'+z,{n:0})
 const arr=caves[z].split(' ')
 // Keep a clearing for the extra beast even before completing the commission.
 // Landmarks never move when the player returns to a secluded path.
 if(u.neutral!=null)arr.splice(({0:3,4:4,9:3})[z],0,'n')
 for(let i=0;i<arr.length;i++){
  let k=arr[i],n=Number(k[1]),x=Math.round(582+i*2618/(arr.length-1)+28*Math.sin(1.2*z+i*2))
  const base=mid(x,z),wild=k[0]==='w'||k==='n',wave=Math.cos(z*1.35+i*2.2)
  const dy=Math.round(Math.min(wild?608:656,Math.max(wild?496:408,base+(wild?42+77*wave:129*wave)))-base)
  if(k==='n'&&g.wish[z]&&g.quests[z]===2)add('wild',x,dy,162,'','',{n:8,special:true,mon:u.neutral,lv:t.boss+1,roam:129})
  if(k[0]==='k'&&!(g.tokens[z]&(1<<n)))add('light',x,dy,81,u.token,'token'+z,{n})
  if(k[0]==='w')add('wild',x,dy,141,'','',{n,mon:z*5+n+1,lv:t.hi,roam:124+(i*3+z)%21})
  if(k[0]==='h')add('herb',x,dy,67,'灵草','herb')
  if(k==='m')add('well',x,dy,120,'静修','burner')
  if(k==='s')add('story',x,dy,117,g.wish[z]?'再许愿':u.title,'lotus',{special:true})
 }
 if(g.wish[z])add('wild',INNER-600,39,176,'','',{n:6,special:true,mon:u.mon,lv:t.boss,roam:145})
 add('portal',INNER-135,51,131,'回到东口','door'+z,{n:1})
}

