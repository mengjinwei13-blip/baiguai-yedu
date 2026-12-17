import {keepers} from './keepers.js'
import {species as dex, elements as EL,effects} from './lore.js'
export const MAX=36
export const HIGH_GAP=4
// Scale each guardian separately to account for innate armour and the counter types found locally.
const guardianLife=[1.38,1.48,1.65,1.52,2.16,1.91,2.00,1.70,2.25,2.47]
const guardianPower=[1,1.015,1.03,1.036,1.07,1.07,1.085,1.096,1.145,1.20]
export const clamp=(x,l,h)=>Math.max(l,Math.min(x,h))
export function rng(seed=1) {
 let x=seed>>>0
 return ()=>{x=(Math.imul(x,1664525)+1013904223)>>>0;return x/4294967296}
}
export function cycle(a,b){
 if(a==null||a<0||b<0)return 1
 if(a>=5||b>=5)return 1
 return (a+1)%5===b?1.45:(b+1)%5===a?.73:1
}
const roleMod={守:[1.16,.95,.76],攻:[.94,1.13,.95],迅:[.92,1.01,1.26],衡:[1.03,1,1]}
export function stats(p){
 let d=dex[p.id],m=roleMod[d.role],L=p.lv
 let star=1+clamp(p.star||0,0,3)*.038+(p.awake?.058:0)
 return {max:Math.round((48+L*10)*m[0]*star),atk:(13+L*3.05)*m[1]*star,speed:Math.round((19+L*2.15)*m[2]*star)}
}
export const needed=lv=>Math.floor(51+lv*5)
export function makePet(id,lv=1){
 let p={id,lv,xp:0,star:0,bond:0,kit:['hit','sig','paw','bell'],awake:false}
 if(id!==0){p.kit[2]='ward';p.kit[3]=lv>=4?'split':'paw'}
 p.hp=stats(p).max;return p
}
export function grow(p,amt){
 if(p.lv>=MAX)return 0
 const hp=stats(p).max,start=p.lv
 p.xp+=Math.max(0,Math.round(amt))
 while(p.lv<MAX&&p.xp>=needed(p.lv)){p.xp-=needed(p.lv);p.lv++}
 if(p.lv===MAX)p.xp=0
 if(p.hp>0)p.hp+=stats(p).max-hp
 return p.lv-start
}
const power={drain:1.17,grip:1.32,flame:1.24,shield:1.15,cut:1.27,daze:1.23,tide:1.44,rush:1.45,strike:1.64,soul:1.24}
export function moves(p){
 let d=dex[p.id],el=d.el,sub=(el+2)%5
 let defs=[
 ['hit',['藤刺','碎岩','涌泉','流火','飞刃','素光'][el],1,el,-1,1.0,'回复一点灵力，稳定的本系攻击。'],
 ['sig',d.sig,1,el,2,power[d.fx],effects[d.fx],d.fx],
 ['paw','留爪',1,-1,-1,.73,'至少给敌方留 1 点气血，并扑灭灼烧。','mercy'],
 ['bell','安魂铃',1,-1,-2,0,'提高下一张缚灵符成功率，不叠加。','bell'],
 ['ward','避凶',1,-1,-2,0,'先手抵御本回合 64% 伤害，恢复 2 灵力。','guard'],
 ['split',['细雨','萤火','破阵','惊枝','流沙','映月'][el],4,el===5?5:sub,0,1.02,el===5?'借月光折射一击，无相伤害，不耗灵力。':'借另一种五行出招，可化解不利对位。'],
 ['heal','回春',6,-1,2,0,'回复自身上限 32% 的气血。','heal'],
 ['blast',['万木生','地崩','沧浪','燎原','千锋','空明'][el],9,el,3,1.92,'消耗三点灵力施展强攻。'],
 ['trance','断念',12,el,1,1.03,'对手伤害降低 22%，持续两回合。','daze'],
 ['shift','护铃',15,-1,-1,0,'先手获得护盾，下次换宠时保护新上场的伙伴。','shift'],
 ['swift','破晓',19,-1,2,1.38,'无视五行，抢在对方之前出招。','rush'],
 ['sunder','蚀骨',23,el,2,1.46,'破甲两回合，后续伤害提升。','cut'],
 ['nova','万灵归一',28,el,4,2.48,'倾尽四点灵力，发动最强一击。']
 ]
 return Object.fromEntries(defs.map(([k,name,lv,element,cost,mult,desc,fx='none'])=>[k,{k,name,lv,el:element,cost,mult,desc,fx,pri:['guard','shift'].includes(fx)?2:fx==='rush'?1:0}]))
}
export function fighter(p,boss=false,difficulty=1){
 const d=dex[p.id],t=stats(p)
 const max=boss?Math.round(t.max*guardianLife[d.zone]):t.max
 const f={id:p.id,lv:p.lv,star:p.star||0,awake:!!p.awake,max,hp:boss?max:clamp(p.hp,0,max),el:d.el,name:d.name,trait:d.trait,atk:t.atk*difficulty,speed:t.speed,
   kit:[...p.kit],mp:2,shield:0,guard:false,safe:false,used:false,fx:{flame:0,cut:0,grip:0,daze:0},boss}
 if(f.trait==='静心')f.shield=Math.round(max*.12)
 return f
}
export const active=b=>b.party[b.i]
export const playable=(p,m)=>p&&p.hp>0&&p.mp>=m.cost&&p.lv>=m.lv
export function chooseEnemy(b){
 const f=b.enemy,m=moves(f),turn=b.turn-(b.arrival||1)
 let patterns=[
 ['hit','sig','hit','ward','sig','hit'],
 ['sig','hit','hit','sig','hit','ward'],
 ['hit','hit','sig','hit','sig','ward'],
 ['hit','sig','ward','sig','hit','hit']
 ]
 let key=patterns[f.id%4][turn%6]
 if(f.boss){
  const seq=[['hit','sig','hit','ward','sig','hit'],['sig','hit','hit','sig','ward','sig'],['hit','sig','hit','hit','blast','ward','sig'],['sig','hit','hit','sig','hit','hit','hit','blast']][dex[f.id].zone%4]
  key=seq[turn%seq.length]
  if(f.id===50){
   const loop=['sig','hit','hit','sig','hit','hit','hit','blast','ward','nova']
   key=loop[turn%loop.length]
   if(f.hp<f.max*.53&&f.mp>=3)key=f.mp===4?'nova':'blast'
  }
  if(f.lv>=10 && turn%6===2&&cycle(f.el,active(b).el)<1)key='split'
  if(f.hp<=f.max*.35&&f.mp>=2&&key==='ward')key='sig'
 }
 return playable(f,m[key])?key:'hit'
}
export function createBattle(team,enemy,options={}){
 const {boss=false,rematch=false,mode=1,seal=10,pots=2}=options
 const party=team.map(p=>fighter(p)),i=party.findIndex(p=>p.hp>0)
 if(i<0)throw new Error('须至少有一位清醒伙伴')
 const difficulty=[.78,1,1.16][mode]*(boss?guardianPower[dex[enemy.id].zone]:(enemy.lv<=2?.59:.77+Math.min(.17,enemy.lv*.006)))
 const b={party,i,enemy:fighter(enemy,boss,difficulty),boss,rematch,turn:1,result:null,forced:false,soothe:0,miss:0,seal,pots,shift:false,mode}
 b.next=chooseEnemy(b);return b
}
// A keeper commands a full relay. Shares a single turn clock with the player's
// team. Each partner keeps its own HP, ability, energy and temporary states.
export function keeperTeam(z,lv){
 return keepers[z].team.map((id,j)=>makePet(id,Math.max(1,lv-2+j)))
}
const training=[
 [.57,.62,.91,.78], [.70,.76,.98,.81], [.73,.80,1.01,.84], [.75,.82,1.00,.86],
 [.79,.84,1.07,.89], [.81,.87,1.08,.92], [.84,.88,1.12,.925], [.87,.91,1.11,.98],
 [.91,.94,1.16,1.02],[.96,1,1.22,1.05]
]
export function createDuel(team,z,lv,opts={}){
 const pets=keeperTeam(z,lv)
 const b=createBattle(team,pets[0],{...opts,boss:true})
 const data=training[z]
 b.keeper=z;b.index=0;b.arrival=1
 b.rivals=pets.map((p,i)=>{
  const f=fighter(p,false,[.78,1,1.16][b.mode]*data[3]*(i===2?1:.92))
  f.max=f.hp=Math.round(f.max*data[i])
  if(f.trait==='静心')f.shield=Math.round(f.max*.12)
  f.boss=i===2
  return f
 })
 b.enemy=b.rivals[0]
 b.next=chooseEnemy(b)
 return b
}
export function chance(b){
 if(b.keeper!=null||b.rematch||b.result)return 0
 const g=b.enemy,t=g.hp/g.max,d=dex[g.id]
 if(b.boss&&t>.32||g.lv>=Math.max(...b.party.map(x=>x.lv))+HIGH_GAP&&t>.5)return 0
 const lvl=Math.max(0,g.lv-active(b).lv)
 let base=.15+.67*(1-t)**1.38+(g.hp===1?.075:0)-(d.rare?.085:0)-(b.boss?.09:0)-Math.min(.21,lvl*.035)
 return clamp(Math.round(100*base)+b.soothe+b.miss*7+(b.boon==='结缘'?8:0)+(b.mode===0?10:0),5,98)
}
export const speed=p=>p.speed*(p.fx.grip?.5:1)
export function first(a,b,ma,mb){return ma.pri!==mb.pri?ma.pri>mb.pri:speed(a)>=speed(b)}
export function damage(a,b,m){
 if(!m.mult)return 0
 let k=m.mult*cycle(m.el,b.el)*clamp(1+.018*(a.lv-b.lv),.83,1.17)
 if(a.fx.daze)k*=.78
 if(b.fx.cut)k*=1.24
 if(b.guard)k*=.36
 if(a.trait==='刚锋'&&a.hp>a.max*.5)k*=1.1
 if(a.trait==='逆焰'&&a.hp<=a.max*.5)k*=1.22
 if(a.trait==='乘势'&&Object.values(b.fx).some(i=>i>0))k*=1.18
 if(a.trait==='灵巧'&&(a.actsFirst??speed(a)>=speed(b)))k*=1.09
 if(a.trait==='蛰伏'&&!(a.actsFirst??speed(a)>=speed(b)))k*=1.14
 if(b.trait==='柔甲'&&b.hp>b.max*.5)k*=.88
 if(a.boss&&a.hp<a.max*.34)k*=1.12
 return Math.max(1,Math.round(a.atk*k))
}
export function estimate(a,b,m,isFirst=true){
 let value=damage({...a,actsFirst:isFirst},b,m)-b.shield
 return Math.max(0,Math.min(b.hp-((m.fx==='mercy'||(!b.used&&b.trait==='不屈'))?1:0),value))
}
export function validAction(b,act){
 if(!act||b.result)return false
 let f=active(b)
 if(act.type==='swap')return Number.isInteger(act.to)&&act.to!==b.i&&b.party[act.to]?.hp>0
 if(b.forced)return false
 switch(act.type){
  case 'skill':return f.kit.includes(act.key)&&playable(f,moves(f)[act.key])&&!(act.key==='bell'&&(b.keeper!=null||b.trial!=null))
  case 'seal':return b.seal>0&&chance(b)>0
  case 'pot':return b.pots>0&&f.hp<f.max
  case 'run':return true
 }
 return false
}
const cleanse=p=>{for(const k in p.fx)p.fx[k]=0}
function heal(p,n){let old=p.hp;p.hp=Math.min(p.max,old+Math.round(n));return p.hp-old}
export function perform(b,act,random=Math.random){
 if(!validAction(b,act))return []
 const list=[],enemy=b.enemy,tick=new Map()
 const note=(type,actor,text,extra={})=>list.push({type,actor,text,...extra,snapshot:structuredClone(b)})
 const allies=p=>p!==enemy
 const decay=p=>{for(const k in p.fx)if(p.fx[k]&&tick.get(p)?.[k]!==true)p.fx[k]--}
 function impact(p,n,save=false){
  const old=p.hp,w=Math.min(p.shield,n)
  p.shield-=w
  p.hp=Math.max(save?1:0,old-(n-w))
  if(!p.hp&&p.trait==='不屈'&&!p.used){p.hp=1;p.used=true}
  return old-p.hp
 }
 function use(actor,target,m){
  if(actor.hp<=0||target.hp<=0)return
  if(actor.fx.daze&&tick.get(actor)?.daze)tick.get(actor).daze=false
  actor.mp=clamp(actor.mp-m.cost,0,4)
  const n=damage(actor,target,m),absorbed=Math.min(n,target.shield)
  if(m.fx==='mercy')target.fx.flame=0
  const dealt=n?impact(target,n,m.fx==='mercy'):0
  const pre=actor.hp
  let label='',weak=cycle(m.el,target.el)
  if(m.fx==='heal'){heal(actor,actor.max*.32);label='回气'}
  if(m.fx==='drain')heal(actor,dealt*.35)
  if(m.fx==='tide'){cleanse(actor);label='涤净'}
  if(m.fx==='guard'){actor.guard=true;label='减伤 64%'}
  if(m.fx==='bell'){b.soothe=actor.trait==='知音'?30:25;label='安魂 · 落符 '+chance(b)+'%'}
  if(m.fx==='shift'){b.shift=true;actor.shield=Math.min(Math.round(actor.max*.4),actor.shield+Math.round(actor.max*.14));label='护铃待命'}
  if(m.fx==='shield'){actor.shield=Math.min(Math.round(actor.max*.4),actor.shield+Math.round(actor.max*.18));label='起盾'}
  if(actor.trait==='归息'&&m.k==='sig')heal(actor,actor.max*.1)
  if(Object.hasOwn(target.fx,m.fx)&&target.hp>0){
   target.fx[m.fx]=2;tick.set(target,{...tick.get(target),[m.fx]:true})
   label=({flame:'灼烧',daze:'虚弱',cut:'破甲',grip:'迟缓'})[m.fx]
  }
   note('cast',allies(actor)?0:1,actor.name+' · '+m.name+(absorbed?'   盾 −'+absorbed:'')+(dealt?(absorbed?'   气血 −':'   −')+dealt:'')+(label?'   '+label:''),{name:m.name,key:m.k,caster:actor.id,el:m.el,dealt,absorbed,restored:actor.hp-pre,label,weak,fx:m.fx,power:m.mult,rare:dex[actor.id].rare,shape:dex[actor.id].shape})
 }
 if(act.type==='run'){b.result='run';note('run',0,'已退回安全处');return list}
 if(act.type==='swap'){
  const forced=b.forced
  b.i=act.to;b.forced=false
  if(b.shift){active(b).shield=Math.min(Math.round(active(b).max*.6),active(b).shield+Math.round(active(b).max*.26));b.shift=false}
  note('swap',0,active(b).name+' 接替出战')
  if(forced)return list
 }
 let a=active(b),n=moves(enemy)[b.next]
 if(act.type==='skill'){
  let m=moves(a)[act.key];a.actsFirst=first(a,enemy,m,n);enemy.actsFirst=!a.actsFirst
  if(a.actsFirst){use(a,enemy,m);use(enemy,a,n)}else{use(enemy,a,n);use(a,enemy,m)}
 }else{
  if(act.type==='pot'){
   b.pots--;let restored=heal(a,a.max*.55)
   note('pot',0,'回春散   +'+restored,{restored})
  }
  if(act.type==='seal'){
   let pc=chance(b),soothed=!!b.soothe;b.seal--;b.soothe=0
   if(random()*100<pc){b.result='capture';note('capture',0,'符印合拢 · 结契成功',{pc});return list}
   b.miss++;note('miss',0,(soothed?'安魂已耗':'符印被冲开')+' · 失败补正 +'+b.miss*7+' 个百分点',{pc,soothed})
  }
  enemy.actsFirst=false;use(enemy,a,n)
 }
 delete a.actsFirst;delete enemy.actsFirst
 for(let p of [enemy,a]){
  p.guard=false
  if(a.hp&&enemy.hp&&p.fx.flame&&!tick.get(p)?.flame){
   const n=Math.max(1,Math.round(p.max*.05)),absorbed=Math.min(p.shield,n),dealt=impact(p,n)
   note('burn',p===enemy?0:1,p.name+' 灼烧'+(absorbed?'   盾 −'+absorbed:'')+(dealt?(absorbed?'   气血 −':'   −')+dealt:''),{dealt,absorbed})
  }
  decay(p)
 }
 const relay=enemy.hp<=0&&b.rivals&&b.index+1<b.rivals.length
 if(enemy.hp<=0&&!relay)b.result='win'
 else if(!b.party.some(p=>p.hp>0))b.result='loss'
 else{
  b.turn++
  b.forced=a.hp<=0
  if(relay){
   b.enemy=b.rivals[++b.index]
   b.arrival=b.turn
   b.soothe=b.miss=0
  }
  b.next=chooseEnemy(b)
  if(relay){
   const k=keepers[b.keeper]
   note('relay',1,k.name+' · '+(b.index===2?k.relay:'换你上场，'+b.enemy.name+'！'),{previous:enemy.id,el:b.enemy.el})
  }
 }
 return list
}
export function expFor(lvl,enemy,boss=false){
 const step=enemy-lvl
 return Math.max(3,Math.round((23+1.75*enemy)*(boss?2.24:1)*clamp(1+step*.18,.21,2.4)))
}

