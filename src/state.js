import {mainPath,innerPath,mouths} from './paths.js'
import {towns as zones, species as D, elements,roads,areas,ids,secrets} from './lore.js'
import {makePet, stats, expFor, grow, MAX, clamp, needed, moves,createBattle,createDuel} from './combat.js'
import {keepers} from './keepers.js'
import {WIDTH,INNER,center,radius,walkY} from './terrain.js'
export {WIDTH,INNER,center,radius,walkY}
export const worldWidth=g=>g.inner?INNER:WIDTH
export const place=g=>g.inner?secrets[g.z].name:zones[g.z].name
export const roster=g=>g.team.map(i=>g.pets[i])
export const owned=g=>g.pets.filter(Boolean)
export const recovered=g=>roster(g).some(p=>p.hp>0)
export const count=g=>g.clear.filter(Boolean).length
export const found=(g,id)=>!!g.pets[id]
export function blank(mode=1){
 const g={version:3,clothes:1,coat:0,records:[0,0,0,0,0],lantern:ids.map(()=>0),t:0,mode,z:0,inner:false,visited:ids.map(()=>false),wish:ids.map(()=>0),tokens:ids.map(()=>0),watched:false,x:607,y:center(607,0),money:92,seal:10,pots:4,lotus:1,stone:0,dew:0,team:[0],pets:D.map(()=>null),
 clear:ids.map(()=>false),quests:ids.map(()=>0),chests:ids.map(()=>0),runes:ids.map(()=>0),puzzle:ids.map(()=>false),
 entered:ids.map(i=>i===0),stars:ids.map(()=>0),wins:0,caught:0,lost:0,seen:[0],flags:{},gone:{},cycles:0,
 hints:true,audio:true,fast:false,low:false,beat:0,seconds:0,ending:false,day:0,log:[],track:'auto',layout:2,met:ids.map(()=>false),tales:ids.map(()=>false),withBell:[false,false],lessons:[],tutorial:true,music:true,sideFrom:null}
 g.pets[0]=makePet(0,2)
 return g
}
export const key='bgyedu-v3:'
export function usableKit(p,keys){
 const all=moves(p)
 return Array.isArray(keys)&&keys.length===4&&new Set(keys).size===4&&keys.every(k=>typeof k==='string'&&Object.hasOwn(all,k)&&all[k].lv<=p.lv)&&keys.some(k=>all[k].cost<=0&&all[k].mult>0&&k!=='paw')
}
export function readData(text){
 const g=JSON.parse(text)
 if(!g||g.version!==3||!ids.includes(g.z)||!Number.isFinite(g.x)||!Number.isFinite(g.y)||![0,1,2].includes(g.mode))throw Error('存档版本或位置无效')
 // The original v3 format had no secluded paths. Only migrate that known shape.
 if(Array.isArray(g.pets)&&g.pets.length===51&&g.inner===undefined){
  g.pets.push(...ids.map(()=>null));g.inner=false;g.visited=ids.map(()=>false)
  g.tokens=ids.map(()=>0);g.wish=ids.map(()=>0);g.watched=false
 }
 if(Array.isArray(g.pets)&&g.pets.length===61&&D.length===64)g.pets.push(null,null,null)
 // Keep old routes and earned companions. Existing visitors may always leave a locked path.
 if(g.layout===undefined){
  if(g.inner||g.x>840)g.x*=1.5
  g.layout=2
  g.gone={}
 }
 if(g.layout!==2)throw Error('地图记录无效')
 if(g.met===undefined)g.met=ids.map(z=>!!(g.clear?.[z]||g.quests?.[z]||!z&&g.flags?.start))
 if(g.tales===undefined)g.tales=ids.map(z=>!!g.clear?.[z])
 if(g.withBell===undefined){
  const rank=z=>g.log?.findIndex?.(line=>typeof line==='string'&&line.includes(zones[z].relic+' 归位'))
  g.withBell=[0,1].map(i=>!!(g.clear?.[3]&&g.clear?.[i]&&((rank(i)>=0&&rank(i)<rank(3))||!i&&Array.isArray(g.log)&&g.log.some(s=>typeof s==='string'&&s.includes('船铃还愿')))))
 }
 if(!Array.isArray(g.withBell)||g.withBell.length!==2||!g.withBell.every(v=>typeof v==='boolean'))throw Error('故事记录有误')
 if(g.lessons===undefined)g.lessons=[]
 if(g.tutorial===undefined)g.tutorial=true
 if(g.music===undefined)g.music=true
 if(g.sideFrom==null||!ids.includes(g.sideFrom)||g.quests?.[g.sideFrom]!==1)g.sideFrom=null
 if(!Array.isArray(g.lessons)||g.lessons.length>240||new Set(g.lessons).size!==g.lessons.length||!g.lessons.every(x=>typeof x==='string'&&/^[a-zA-Z0-9_-]{1,24}$/.test(x)))throw Error('指南记录无效')
 if(!['auto','main','side','secret'].includes(g.track))g.track='auto'
 if(g.clothes===undefined&&g.coat===undefined){g.clothes=1;g.coat=0}
 if(g.lantern===undefined)g.lantern=ids.map(()=>0)
 if(g.records===undefined)g.records=[0,0,0,0,0]
 if(!Number.isInteger(g.clothes)||!(g.clothes&1)||g.clothes<1||g.clothes>=32||![0,1,2,3,4].includes(g.coat)||!(g.clothes&(1<<g.coat)))throw Error('衣箱记录有误')
 if(!Array.isArray(g.records)||g.records.length!==5||!g.records.every(n=>Number.isInteger(n)&&n>=0&&n<1e8)||!g.ending&&g.records.some(Boolean))throw Error('试炼记录有误')
 if(!Array.isArray(g.pets)||g.pets.length!==D.length||!g.pets[0])throw Error('图鉴残缺')
 for(const [k,limit] of Object.entries({clear:0,entered:0,met:0,tales:0,puzzle:0,visited:0,lantern:1e7,wish:2,tokens:3,quests:2,chests:3,runes:7,stars:1e9})){
  if(!Array.isArray(g[k])||g[k].length!==zones.length||!g[k].every(q=>limit?Number.isInteger(q)&&q>=0&&q<=limit:typeof q==='boolean'))throw Error('十境记录有误')
 }
 if(!['hints','audio','fast','low','ending','watched','inner','tutorial','music'].every(k=>typeof g[k]==='boolean'))throw Error('设置记录有误')
 if(!Array.isArray(g.team)||g.team.length<1||g.team.length>3||new Set(g.team).size!==g.team.length||g.team.some(id=>!D[id]||!Number.isInteger(id)||!g.pets[id]))throw Error('队伍记录无效')
 for(let [id,p] of g.pets.entries())if(p!==null){
  if(typeof p.awake!=='boolean'||p.id!==id||!(Number.isInteger(p.lv)&&p.lv>=1&&p.lv<=MAX)||![p.star,p.xp,p.bond,p.hp].every(x=>Number.isInteger(x)&&x>=0&&x<1000000)||!usableKit(p,p.kit)||p.star>3)throw Error('伙伴成长记录无效')
  if(p.xp>=needed(p.lv)||p.lv===MAX&&p.xp||p.hp>stats(p).max)throw Error('伙伴数值无效')
 }
 if(!Number.isSafeInteger(g.t)||g.t<0||g.t>8640000000000000)throw Error('时间戳无效')
 if(!['seconds','money','seal','pots','lotus','stone','dew','cycles','wins','caught','lost','beat','day'].every(k=>(k==='seconds'?Number.isFinite(g[k]):Number.isSafeInteger(g[k]))&&g[k]>=0&&g[k]<1e10))throw Error('物品或时间无效')
 if(g.day>3||g.dew>2||!g.entered[0]||!g.entered[g.z]||g.inner&&!g.visited[g.z]||g.watched&&!g.ending||g.ending!==(count(g)===10))throw Error('行旅进度不一致')
 for(let z of ids){
  if(g.lantern[z]&&(!g.pets[zones[z].want]||g.lantern[z]<z+3))throw Error('渡灯棋记录有误')
  if(g.entered[z]&&!entry(g,z))throw Error('通行记录有误')
  if((g.clear[z]||g.visited[z]||g.puzzle[z]||g.quests[z]||g.chests[z]||g.runes[z])&&!g.entered[z])throw Error('到访记录有误')
  if(g.wish[z]&&g.tokens[z]!==3||g.tokens[z]&&!g.visited[z]||g.puzzle[z]&&g.runes[z]!==7||g.clear[z]&&!g.pets[zones[z].king]||g.stars[z]&&!g.clear[z])throw Error('灯魂记录有误')
 }
 for(let k of ['flags','gone']){
  const obj=g[k]
  if(!obj||typeof obj!=='object'||Array.isArray(obj)||Object.entries(obj).some(([n,v])=>k==='flags'?!/^(start|intro|clue[0-9])$/.test(n)||typeof v!=='boolean':!/^[0-9]-(?:in-)?(?:wild|boss|herb)-[0-9]{1,4}$/.test(n)||!Number.isFinite(v)||v<0||v>g.seconds+100))throw Error('探索记录无效')
 }
  if(!Array.isArray(g.seen)||new Set(g.seen).size!==g.seen.length||!g.seen.every(n=>Number.isInteger(n)&&!!D[n])||!Array.isArray(g.log))throw Error('缺少传闻记录')
 g.log=g.log.filter(n=>typeof n==='string').map(n=>n.slice(0,85)).slice(0,28)
 g.x=clamp(g.x,73,worldWidth(g)-73);g.y=walkY(g.x,g.y,g.z)
 if(!recovered(g))rest(g)
 reorder(g)
 return g
}
export function save(g,slot,storage){
 if(!slot||!g)return false
 const id=key+slot
 try{
  storage??=globalThis.localStorage
  const v=JSON.stringify({...g,t:Date.now()})
  const prev=storage.getItem(id)
  if(prev){try{readData(prev);storage.setItem(id+':prev',prev)}catch{}}
  storage.setItem(id,v)
  return true
 }catch{return false}
}
export function load(slot,storage){
 for(let t of ['',':prev']){
  try{storage??=globalThis.localStorage;let raw=storage.getItem(key+slot+t);if(raw)return readData(raw)}catch{}
 }
 return null
}
function reorder(g){
 const i=g.team.findIndex(k=>g.pets[k].hp>0)
 if(i>0)g.team.unshift(g.team.splice(i,1)[0])
}
export function rest(g){
 g.pets.forEach(p=>{if(p)p.hp=stats(p).max})
 g.seal=Math.max(3,g.seal);g.pots=Math.max(1,g.pots)
 g.gone={};g.cycles++;g.day=(g.day+1)%4
}
function fresh(g,x){return !g.gone[x]||g.gone[x]<=g.seconds}
export const clearedTo=g=>ids.find(i=>!g.clear[i])??10
export function log(g,msg){g.log.unshift(msg);g.log.length=Math.min(g.log.length,28)}
export function entry(g,z){
 if(!ids.includes(z))return false
 if(z<=2)return true
 if(z===3)return found(g,5)||found(g,15)
 if(z===4)return g.clear[3]||g.clear[2]
 if(z===9)return g.clear.slice(0,9).every(Boolean)
 return g.clear[z-1]||g.clear[z-2]
}
export function lock(g,z){
 if(z===3)return '结契王六郎唤舟，或请毕方点亮旧堤。'
 if(z===9)return '先收齐前九境灯魂，还缺 '+(9-count(g))+' 盏。'
 return '先寻回'+zones[z-2].name+'或'+zones[z-1].name+'的灯魂。'
}
export function travel(g,z){
 if(!ids.includes(z)||!entry(g,z))return false
 if(g.z!==z){
  const src=g.sideFrom??g.z
  if(g.track==='side'&&g.quests[src]===1&&(z===src||D[zones[src].want].zone===z)){
   g.sideFrom=z===src?null:src
  }else{g.track='auto';g.sideFrom=null}
 }
 g.z=z;g.inner=false;g.x=579;g.y=center(g.x,z);g.gone={};g.cycles++;g.day=(g.day+1)%4
 if(!g.entered[z]){g.entered[z]=true;log(g,'初抵'+zones[z].name+' · '+zones[z].style)}
 return true
}
export function xpAll(g,qty,except=-1){
 const summary=[]
 for(let p of roster(g))if(except!==p.id){
  let n=grow(p,qty)
  if(n)summary.push(D[p.id].name+' 升至 '+p.lv+' 级')
 }
 return summary
}
export function contract(g,id,lv){
 if(!g.seen.includes(id))g.seen.push(id)
 if(found(g,id)){
  const p=g.pets[id]
  p.bond+=3
  if(p.lv<lv){p.lv=lv;p.xp=0}
  p.hp=stats(p).max;g.lotus+=1
  return '重逢'+D[id].name+'，羁绊 +3 · 灵露 +1'
 }
 g.pets[id]=makePet(id,lv)
 if(g.team.length<3){g.team.push(id);return D[id].name+' 入队'}
 return D[id].name+' 入册，可在百怪录编队'
}
export function bring(g,id,slot){
 if(!found(g,id)||!Number.isInteger(slot)||slot<0||slot>2||slot>g.team.length)return false
 let i=g.team.indexOf(id),copy=[...g.team]
 if(i>=0&&i!==slot){
  if(slot>=copy.length)return false
  ;[copy[i],copy[slot]]=[copy[slot],copy[i]]
 }else copy[slot]=id
 if(!g.pets[copy[0]].hp)return false
 g.team=copy;return true
}
export function improve(g,id,what){
 const p=g.pets[id]
 if(!p)return false
 const h0=stats(p).max
 if(what==='star'&&p.star<Math.min(3,count(g)+1)&&g.stone>=p.star+1){
  g.stone-=p.star+1;p.star++
 }else if(what==='awake'&&!p.awake&&p.lv>=10&&p.bond>=6&&g.stone>=2){
  g.stone-=2;p.awake=true
 }else if(what==='train'&&g.lotus>0&&p.lv<MAX){g.lotus--;grow(p,Math.ceil(needed(p.lv)*.46));p.bond++;return true}
 else return false
 if(p.hp>0)p.hp+=stats(p).max-h0
 return true
}
export const openPath=(g,z=g.z)=>g.quests[z]===2||g.visited[z]
export function cross(g,n){
 if(n!==0&&n!==1||!g.inner&&!openPath(g))return false
 const z=g.z
 g.inner=!g.inner
 if(g.inner){g.track='secret';g.sideFrom=null}
 else if(g.track==='secret')g.track='auto'
 if(g.inner&&!g.visited[z]){
  log(g,'穿过月门 · 初探'+secrets[z].name)
  g.visited[z]=true
 }
 g.x=g.inner?(n?INNER-255:287):mouths(z)[n]
 g.y=walkY(g.x,center(g.x,z)+(g.inner?10:58),z)
 return true
}
export function wish(g,choice){
 const z=g.z,u=secrets[z]
 if(!g.inner||g.tokens[z]!==3||![1,2].includes(choice))return false
 if(!g.wish[z]){g.seal+=2;g.pots++}
 if(g.wish[z]!==choice)log(g,u.name+' · '+(choice===1?u.a:u.b))
 g.wish[z]=choice
 return true
}
export const boonNames={润泽:'胜利后额外回复 10% 气血',萌生:'全队开场多 1 点灵力',坚毅:'全队开场获得 8% 护盾',赤心:'首发开场满灵力',结缘:'落符成功率提高 8 个百分点'}
export const blessing=(g,z=g.z)=>g.wish[z]===1?'结缘':g.wish[z]===2?secrets[z].bless:''
export function sceneEntities(g){
 const z=g.z,t=zones[z],r=[]
 function add(type,x,dy,width,title,asset,extra={}){
  const y=center(x,z)+dy
  r.push({id:z+(g.inner?'-in-':'-')+type+'-'+x,type,x,y,width,title,asset,dy,...extra})
 }
 if(g.inner)innerPath(g,add)
 else mainPath(g,add,center,radius)
 r.sort((a,b)=>a.x-b.x)
 for(const e of r){
  if(['wild','boss'].includes(e.type)){
   const id=e.mon!=null?e.mon:e.type==='boss'?t.king:z===0?[3,2,1,4,2][e.n]:(z*5+[1,2,3,4,(g.cycles%3)+1][e.n])
   const lv=e.lv??(e.type==='boss'?t.boss:t.lo+[0,1,1,2,2][e.n])
   e.mon=id;e.lv=lv;e.asset='m'+String(id).padStart(2,'0');e.title=D[id].name
   if(e.type==='boss'){
    e.title=keepers[z].name;e.asset='keeper'+z;e.keeper=z;e.team=keepers[z].team
   }
   if(e.type==='boss'&&g.clear[z]){e.lv=Math.min(MAX,t.boss+2+Math.min(3,g.stars[z]));e.rematch=true}
   if(!g.inner&&z===0&&e.n===0&&found(g,3))e.lv=2
  }
 }
 return r.filter(e=>fresh(g,e.id)&&!(e.type==='rune'&&g.runes[z]&(1<<e.n))&&!(e.type==='chest'&&g.chests[z]&(1<<e.n))&&!(e.type==='clue'&&g.flags['clue'+z]))
}
export function cue(g,track=g.track){
 const z=g.z,t=zones[z],u=secrets[z],Dname=id=>D[id].name
 const pending=[u.mon,u.neutral].filter(i=>i!=null&&!found(g,i))
 const seek=(id,text)=>sceneEntities(g).some(e=>e.type==='wild'&&e.mon===id)?{text,type:'wild',mon:id}:{text:'静修，等'+Dname(id)+'现身',type:'rest'}
 const side=track==='side'||track==='secret'&&!openPath(g)||track==='auto'&&g.clear[z]&&g.quests[z]===1
 if(track==='side'&&g.sideFrom!=null&&g.quests[g.sideFrom]===1){
  const guest=zones[g.sideFrom]
  if(found(g,guest.want))return {text:'回'+guest.name+'向'+guest.npc+'交付委托',type:'map',z:g.sideFrom}
  if(!g.inner)return seek(guest.want,'为'+guest.npc+'寻找'+Dname(guest.want))
 }
 if(g.inner&&((side&&g.quests[z]!==2)||track==='main'))return {text:'回到'+t.name+'主路',type:'portal'}
 if(g.inner){
  if(g.tokens[z]!==3)return {text:'寻回'+u.token+'　'+bits(g.tokens[z])+'/2',type:'light'}
  if(!g.wish[z])return {text:'去莲灯前许愿',type:'story'}
  if(!found(g,u.mon))return seek(u.mon,'寻找'+Dname(u.mon)+' · '+t.boss+'级')
  if(u.neutral!=null&&g.quests[z]===2&&!found(g,u.neutral))return seek(u.neutral,'余音 · 寻找'+Dname(u.neutral))
  return {text:'心愿已了 · 回到'+t.name,type:'portal'}
 }
 if(side&&g.quests[z]!==2){
  if(g.quests[z]&&found(g,t.want))return {text:'向'+t.npc+'交付委托',type:'npc'}
  if(!g.quests[z])return {text:'找'+t.npc+'接下委托',type:'npc'}
  if(z===0&&!found(g,3)&&owned(g).length===1)return seek(3,'先结契灯花鬼，火克金')
  const dest=D[t.want].zone
  if(dest!==z)return {text:'去'+zones[dest].name+'找'+Dname(t.want),type:'map',z:dest}
  return seek(t.want,'结契'+Dname(t.want)+'，一起完成委托')
 }
 if(track==='secret'||side&&g.quests[z]===2){
  if(!pending.length)return {text:'心愿已了 · 回到主线',type:'main'}
  return {text:'穿过月门 · '+u.name,type:'portal'}
 }
 if(track==='auto'&&g.quests[z]===1&&found(g,t.want))return {text:'向'+t.npc+'交付委托',type:'npc'}
 if(g.ending)return {text:'重游十境 · 五行照影',type:'trials'}
 if(!g.clear[z]){
  if(!g.met[z])return {text:'找'+t.npc+'打听消息',type:'npc'}
  if(!z&&owned(g).length<2&&!found(g,3))return seek(3,'用留爪和安魂铃收服灯花鬼')
  if(!z&&owned(g).length<3){
   let id=[2,3,1,4].find(i=>!found(g,i))
   return seek(id,'结契'+Dname(id)+' · 补齐三宠小队')
  }
  if(!g.flags['clue'+z]&&!g.puzzle[z])return {text:'找到'+t.rune+'谜卷',type:'clue'}
  if(!g.puzzle[z]&&g.runes[z]===7)return {text:'三枚印记已齐，前往灯祠',type:'altar'}
  if(g.runes[z]!==7&&!g.puzzle[z])return {text:'拾取'+t.rune+'印记　'+bits(g.runes[z])+'/3',type:'rune'}
  return {text:'挑战'+keepers[z].title+keepers[z].name+' · '+t.boss+'级',type:'boss'}
 }
 const target=ids.find(i=>!g.clear[i]&&entry(g,i))
 return {text:'前往'+zones[target].name+' · '+zones[target].title,type:'map',z:target}
}
export function collect(g,e){
 let z=g.z,t=zones[z]
 e=sceneEntities(g).find(o=>e?.id===o.id)
 if(!e)return null
 if(e.type==='light'){
  g.tokens[z]|=1<<e.n
  return '寻得'+secrets[z].token+'　'+bits(g.tokens[z])+'/2'+(g.tokens[z]===3?' · 去莲灯前许愿':'')
 }
 if(e.type==='herb'){
  g.gone[e.id]=g.seconds+93;g.dew++
  if(g.dew>=3){g.dew-=3;g.pots+=2;return '灵草合药 · 回春散 +2'}
  return '拾得灵草 · '+g.dew+'/3 自动合药'
 }
 if(e.type==='clue'){
  g.flags['clue'+z]=true;g.seal++;return '读过谜卷 · 缚灵符 +1'
 }
 if(e.type==='rune'){
  g.runes[z]|=1<<e.n;g.money+=14+z*2
  return t.rune+'印记 '+bits(g.runes[z])+'/3 · 铜钱 +'+(14+z*2)
 }
 if(e.type==='chest'){
  g.chests[z]|=1<<e.n;g.money+=36+z*4;g.seal+=2;if(e.n===1)g.stone++
  return '铜钱 +'+(36+z*4)+'  ·  缚灵符 +2'+(e.n===1?'  ·  灵石 +1':'')
 }
 return null
}
export const bits=v=>(v&1)+((v>>1)&1)+((v>>2)&1)
export const orders=[[1,2,0],[2,0,1],[1,0,2],[0,2,1],[2,1,0],[0,1,2],[1,0,2],[0,2,1],[1,2,0],[2,0,1]]
export const clues=[
 '第二盏先渡，第三盏随行，第一盏回来报信。','竹梢听到三声，接着独响，末了是双声。','贰号烽台先燃，向西传到壹号，末了传至叁号。','一只小船开路，三只白鹭飞过，留下两道桨痕。','三重沙，双峰驼，独行客。','一拍呼云，两拍起风，三拍收雨。','双影开市，独灯照路，更鼓敲了三回。','先寻北辰一颗，再踏雪痕三道，最后穿过双松。','两炉熔金，三捧赤火，归于一灯。','叁为天，壹为地，贰为人。由天到地，再回人间。'
]
export function solve(g,order){
 let z=g.z
 if(g.runes[z]!==7||g.puzzle[z]||order.length!==3||!order.every((x,i)=>orders[z][i]===x))return false
 g.puzzle[z]=true;g.lotus++;g.seal++
 log(g,zones[z].name+' · 点亮灯祠')
 return true
}
export function errand(g){
 const z=g.z,t=zones[z]
 if(g.quests[z]===2||!found(g,t.want))return false
 g.quests[z]=2;g.sideFrom=null;g.track='secret';g.met[z]=true;g.money+=80+z*9;g.lotus+=2;g.stone++
 log(g,'完成委托 · '+t.npc+'为你打开了'+secrets[z].name+'的月门')
 return true
}
export function encounter(g,e){
 let team=roster(g)
 if(!team.some(p=>p.hp>0))rest(g)
 const opts={rematch:!!e.rematch,mode:g.mode,seal:g.seal,pots:g.pots}
 let b=e.type==='boss'?createDuel(team,g.z,e.lv,opts):createBattle(team,makePet(e.mon,e.lv),opts)
 if(b.rivals)for(const f of b.rivals)if(!g.seen.includes(f.id))g.seen.push(f.id)
 b.boon=blessing(g)
 if(b.boon==='赤心')b.party[b.i].mp=4
 if(b.boon==='萌生')for(const p of b.party)p.mp++
 if(b.boon==='坚毅')for(const p of b.party)p.shield+=Math.ceil(p.max*.08)
 if(g.puzzle[g.z]&&b.boss&&!b.rematch)for(const p of b.party)p.shield+=Math.ceil(p.max*.12)
 if(!g.seen.includes(e.mon))g.seen.push(e.mon)
 return b
}
export function settle(g,b,e){
 if(!b.result||b.settled)return null
 b.settled=true
 if(b.trial!=null)return scoreTrial(g,b)
 let msg=[],levels=[],won=['win','capture'].includes(b.result)
 const z=g.z,mon=D[e.mon]
 g.seal=b.seal;g.pots=b.pots
 for(const p of b.party)g.pets[p.id].hp=p.hp
 if(b.result==='loss'){
  g.lost++;rest(g);g.x=g.inner?287:544;g.y=center(g.x,z)
  return ['伙伴已在'+(g.inner?'月门':'客栈')+'恢复，没有损失铜钱。',b.boss&&!b.rematch&&!g.puzzle[z]?'解开灯祠的阵法，首胜之前，守灯师战全队会带盾。':z===0&&e.mon===1&&!found(g,3)?'先结契灯花鬼。用火系的流火破开蚌壳，再用留爪。':'试试调整首发，气血不足时换宠或用回春散。']
 }
 if(!won)reorder(g)
 if(!won)return ['已安全脱离，消耗的物品保留记录。']
 g.wins++;g.gone[e.id]=g.seconds+(b.boss?45:25)
 const money=(b.boss?80:17)+Math.round(e.lv*(b.boss?3.4:1.8))
 g.money+=money;msg.push('铜钱 +'+money)
 let val=0
 for(const p of roster(g)){
  let amt=expFor(p.lv,e.lv,b.boss)
  val=val||amt
  const prev=moves(p),l=p.lv,n=grow(p,amt);p.bond++
  if(n)levels.push(D[p.id].name+' 升至 '+p.lv+' 级'+Object.values(prev).filter(m=>m.lv>l&&m.lv<=p.lv).map(m=>' · 悟「'+m.name+'」').join(''))
  p.hp=Math.min(stats(p).max,p.hp+Math.round(stats(p).max*((b.boss?.6:.32)+(b.boon==='润泽'?.1:0))))
 }
 msg.push('首位阅历 +'+val+' · 全队共享成长')
 if(b.result==='capture'||(b.boss&&!b.rematch)){
  g.caught++;msg.push(contract(g,e.mon,e.lv))
 }
 if(b.boss){
  if(!b.rematch){
   if(z<2)g.withBell[z]=g.clear[3]
   g.clear[z]=true;g.stone+=2;g.lotus+=2;g.seal+=2;g.pots++
   msg.push(zones[z].relic+' · 灵石 +2 · 灵露 +2 · 符 +2 · 药 +1')
   if(b.party.length===3&&b.party.every(f=>f.hp>0)){g.stone++;msg.push('三宠同归 · 灵石 +1')}
   g.met[z]=true;g.tales[z]=true;g.track='auto'
   log(g,'第 '+count(g)+' 盏 · '+zones[z].relic+' 归位')
   if(count(g)===10)g.ending=true
  }else{g.stars[z]++;if(g.stars[z]<=3){g.stone++;msg.push('重试炼成功 · 灵石 +1')}else msg.push('重试炼成功')}
 }else{
  if(g.wins%3===0){g.lotus++;msg.push('灵露 +1')}
  if(g.wins%5===0){g.stone++;msg.push('灵石 +1')}
 }
 if(b.result==='capture'&&!b.boss)log(g,place(g)+' · 收服'+mon.name)
 return [...msg,...levels]
}
export function peace(g){
 if(g.z!==0||!g.clear[3]||g.clear[0])return false
 g.withBell[0]=true;g.clear[0]=g.met[0]=g.tales[0]=true;g.track='auto';contract(g,5,4);g.caught++;g.stone+=2;g.lotus+=2;g.seal+=4;g.money+=80
 log(g,'船铃还愿 · 王六郎自愿结契');return true
}

export const outfits=[
 ['归灯','初行夜渡',0],
 ['听竹','寻回一盏灯魂',520],
 ['丹霞','完成三则委托',980],
 ['照雪','结契三十种妖灵',1380],
 ['长明','集齐五枚照影印',0]
]
export function canDress(g,id){
 if(!Number.isInteger(id)||!outfits[id])return false
 return !!(g.clothes&(1<<id))||g.money>=outfits[id][2]&&[true,count(g)>=1,g.quests.filter(v=>v===2).length>=3,owned(g).length>=30,g.records.every(Boolean)][id]
}
export function dress(g,id){
 if(!canDress(g,id)||g.coat===id)return false
 if(!(g.clothes&(1<<id))){g.money-=outfits[id][2];g.clothes|=1<<id;log(g,'收进衣箱 · '+outfits[id][0])}
 g.coat=id
 return true
}
export const trials=[
 ['青丘',10,'狐火指路，九个脚印却只留下一个影子。','速度提高 28%，气血提高 35%'],
 ['昆仑',55,'九道门一同落下，门后是坚如磐石的身影。','初始护盾为气血的 24%'],
 ['北冥',60,'大海一口气涌上了云端，暗潮在双翼下翻覆。','开场满灵力'],
 ['昼夜',45,'一息成昼，一息入夜。烛火照出另一个你。','攻击提高 12%'],
 ['天门',50,'照影最后一关。飞龙振翅，雨声里响起船铃。','气血提高 10%，开场满灵力']
].map(([name,mon,lore,rule],id)=>({name,mon,lore,rule,id,lv:32+id,title:D[mon].name,type:'trial',rematch:true}))
export function trialBattle(g,k){
 if(!g.ending||!Number.isInteger(k)||!trials[k])return null
 const e=trials[k],team=roster(g).map(p=>({...p,hp:stats(p).max}))
 const b=createBattle(team,makePet(e.mon,e.lv),{boss:true,rematch:true,mode:g.mode,seal:0,pots:0})
 const f=b.enemy
 b.trial=k
 if(k===0){f.speed=Math.round(f.speed*1.28);f.hp=f.max=Math.round(f.max*1.35)}
 if(k===1)f.shield=Math.round(f.max*.24)
 if(k===2||k===4)f.mp=4
 if(k===3)f.atk*=1.12
 if(k===4)f.hp=f.max=Math.round(f.max*1.10)
 return b
}
function scoreTrial(g,b){
 const n=b.trial,old=g.records[n],e=trials[n]
 if(b.result!=='win')return ['照影散去，伙伴气血、物品与战绩维持原样。','可在客栈调整阵容后再次尝试。']
 const best=!old||b.turn<old
 if(best){g.records[n]=b.turn;log(g,'照影 · '+e.name+'　'+b.turn+' 回合')}
 const lines=[e.name+'照影 · '+b.turn+' 回合',best?'创下最佳记录':'最佳记录 · '+old+' 回合']
 if(!old){
  g.lotus+=3;g.stone+=2
  lines.push('首胜 · 灵露 +3 · 灵石 +2')
  if(g.records.every(Boolean))lines.push('五印已齐 · 可在客栈衣箱领取「长明」')
 }
 return lines
}
