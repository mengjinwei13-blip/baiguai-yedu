/**
 * Node-only campaign QA. From the repository root run node qa/campaign.mjs.
 * Route tests use real state rewards, legal four-move kits, ordinary drops,
 * no invented levels or items, no shops and no browser interaction.
 */
import {readFileSync,writeFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
import assert from 'node:assert/strict'
import {isDeepStrictEqual} from 'node:util'
import * as S from '../src/state.js'
import * as C from '../src/combat.js'
import {towns, species as D, ids, areas,secrets} from '../src/lore.js'
import {mouths} from '../src/paths.js'
const url=x=>new URL('../'+x,import.meta.url)
const fingerprint=['combat','lore','state','paths'].map(n=>n+' '+createHash('sha256').update(readFileSync(url('src/'+n+'.js'))).digest('hex').slice(0,10)).join('，')
const lines=[],tests=[],history=[],say=(s='')=>lines.push(s),row=a=>say('| '+a.join(' | ')+' |')
const table=a=>{row(a);row(a.map(()=>'---'))}
const probe=(name,val,ds='')=>tests.push([name,val?'通过':'复核',ds])
const seed=20261217,storage=()=>{const m=new Map();return {getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,v)}}
const entity=(g,f)=>S.sceneEntities(g).find(f)
let saves=0,bouts=0,asserted=0,rejected=0,shrines=0
function roundTrip(g,db){
 assert(S.save(g,1,db))
 const copy=S.load(1,db)
 if(!copy){rejected++;return g}
 assert.deepEqual({...copy,t:g.t},g)
 saves++
 return copy
}
function equip(g,id,capture){
 const p=g.pets[id]
 let keys=capture?['hit','sig','paw','bell']:['hit','sig',p.lv>=4?'split':'paw',p.lv>=28?'nova':p.lv>=9?'blast':'ward']
 assert(S.usableKit(p,keys))
 p.kit=keys
}
function score(f,enemy){
 return f.atk*C.cycle(f.el,enemy.el)/C.cycle(enemy.el,f.el)*(.35+.65*f.hp/f.max)
}
const ordered=(g,id)=>{
 let list=S.roster(g).map(p=>C.fighter(p)).filter(f=>f.hp)
 return list.sort((a,b)=>score(b,D[id])-score(a,D[id]))
}
const skill=key=>({type:'skill',key})
function choose(b,cap,attemptBoss){
 const f=C.active(b),foe=b.enemy,n=C.moves(foe)[b.next],mine=C.moves(f)
 if(b.forced){
  const targets=b.party.flatMap((q,i)=>q.hp>0?[i]:[]).sort((x,y)=>score(b.party[y],foe)-score(b.party[x],foe))
  return {type:'swap',to:targets[0]}
 }
 if(cap&&!C.chance(b)&&b.seal)return skill('paw')
 if((cap||attemptBoss&&C.chance(b)>0)&&C.validAction(b,{type:'seal'})){
  if(foe.hp<=foe.max*.34||C.chance(b)>70||b.miss>0||b.boss)return {type:'seal'}
  if(foe.hp<foe.max*.68&&!b.soothe)return skill('bell')
  return skill('paw')
 }
 let opt=f.kit.map(k=>mine[k]).filter(m=>C.playable(f,m)).map(m=>{
   let ahead=C.first(f,foe,m,n)
   let v=C.damage({...f,actsFirst:ahead},{...foe,guard:n.fx==='guard'&&!ahead},m)
   if(m.fx==='mercy')v=Math.min(v,foe.hp+foe.shield-1)
   if(m.fx==='daze'&&!foe.fx.daze)v+=foe.atk*.21
   if(m.fx==='shield')v+=f.max*.11
   if(m.fx==='flame'&&!foe.fx.flame)v+=foe.max*.08
   if(m.fx==='cut'&&!foe.fx.cut)v+=f.atk*.25
   if(m.cost<0)v+=f.atk*.06
   if(m.fx==='guard'&&n.mult>1.6&&f.mp===0)v+=f.atk*.95
   if(!ahead&&C.estimate(foe,f,n,true)>=f.hp)v-=1000
   return [v,m.k]
 }).sort((a,b)=>b[0]-a[0])
 return skill(opt[0][1])
}
function bout(g,e,run,cap=false,bossSeal=false,weak=false){
 assert(e)
 if(!S.recovered(g)||S.roster(g).every(p=>p.hp<C.stats(p).max*.55)||g.seal===0&&cap)S.rest(g)
 for(const p of S.roster(g))equip(g,p.id,cap)
 const lead=ordered(g,e.team?.[0]??e.mon)[0]
 if(!weak&&lead)assert(S.bring(g,lead.id,0))
 const b=S.encounter(g,e)
 if(e.type==='boss'){
  assert.equal(b.rivals.length,3)
  assert.equal(C.chance(b),0)
 }
 let n=0
 while(!b.result&&n++<64){
  let act=choose(b,cap,bossSeal)
  assert(C.validAction(b,act))
  const events=C.perform(b,act,run.r)
  assert(events.length)
  if(act.type==='seal')run.spent++
 }
 assert(b.result)
 if(e.type==='boss'&&b.result==='win')assert.equal(b.rivals.filter(f=>f.hp<=0).length,3)
 assert(S.settle(g,b,e))
 const now=JSON.stringify(g)
 assert.equal(S.settle(g,b,e),null)
 assert.equal(JSON.stringify(g),now)
 assert([g.seal,g.lotus,g.pots,g.money,g.stone].every(x=>x>=0))
 bouts++
 return b
}
function farm(g,run,n){
 for(let j=0;j<n;j++){
  S.rest(g)
  let best=0,foe=null
  for(let e of S.sceneEntities(g).filter(x=>x.type==='wild')){
   const lead=ordered(g,e.team?.[0]??e.mon)[0],v=score(lead,D[e.mon])/C.stats(C.makePet(e.mon,e.lv)).atk
   if(v>best){best=v;foe=e}
  }
  bout(g,foe,run)
  run.extra++
 }
}
function improve(g,thorough){
 for(let i of [0,...g.team.filter(i=>i!==0)]){
  if(!g.pets[i])continue
  S.improve(g,i,'awake')
  if(g.pets[i].star<(thorough?3:1))S.improve(g,i,'star')
 }
 for(let n=0;n<(thorough?3:1);n++){
  const low=S.roster(g).sort((a,b)=>a.lv-b.lv)[0]
  S.improve(g,low.id,'train')
 }
}
function gather(g){
 for(let e of S.sceneEntities(g).filter(x=>['chest','rune','herb','clue'].includes(x.type))){
  assert(S.collect(g,e))
  const snap=JSON.stringify(g)
  assert.equal(S.collect(g,e),null)
  assert.equal(JSON.stringify(g),snap)
 }
 assert(!S.solve(g,[1,1,1]))
 assert(S.solve(g,S.orders[g.z]))
 assert(!S.solve(g,S.orders[g.z]))
 asserted++
}
function shrine(g,side){
 const z=g.z,u=secrets[z],gate=entity(g,x=>x.type==='portal'&&x.n===side)
 assert.equal(gate.x,mouths(z)[side])
 assert(!S.wish(g,1)&&S.cross(g,gate.n)&&g.inner&&g.visited[z])
 assert.equal(g.x,side?S.INNER-255:287)
 assert.equal(S.worldWidth(g),S.INNER)
 assert.equal(S.place(g),u.name)
 assert(!S.wish(g,1)&&!S.wish(g,2)&&!entity(g,x=>x.type==='wild'&&x.special))
 const lights=S.sceneEntities(g).filter(x=>x.type==='light')
 assert.equal(lights.length,2)
 if(side)lights.reverse()
 for(const [i,l] of lights.entries()){
  assert.equal(S.cue(g).type,'light')
  assert(S.collect(g,l))
  assert.equal(S.collect(g,l),null)
  if(!i)assert(!S.wish(g,1)&&!S.wish(g,2))
 }
 assert.equal(g.tokens[z],3)
 assert.equal(S.cue(g).type,'story')
 assert(entity(g,x=>x.type==='story'))
 const seals=g.seal,pots=g.pots
 assert(!S.wish(g,0)&&!S.wish(g,3))
 assert(S.wish(g,1)&&S.wish(g,2)&&S.blessing(g)===u.bless&&S.wish(g,1))
 assert.equal(g.seal,seals+2)
 assert.equal(g.pots,pots+1)
 assert.equal(S.blessing(g),'结缘')
 const hidden=entity(g,x=>x.type==='wild'&&x.special&&x.mon===u.mon)
 assert.equal(hidden.mon,u.mon)
 assert.equal(hidden.lv,towns[z].boss)
 assert.equal(S.cue(g).mon,u.mon)
 shrines++
}
function explore(g,run,db){
 const z=g.z,u=secrets[z],side=z%2
 shrine(g,side)
 g=roundTrip(g,db)
 const cost=run.spent
 let attempts=0
 const targets=[u.mon,...(g.quests[z]===2&&u.neutral!=null?[u.neutral]:[])]
 for(const target of targets)while(!S.found(g,target)&&attempts<16){
  S.rest(g)
  assert(!entity(g,x=>x.type==='light'))
  let e=entity(g,x=>x.type==='wild'&&x.special&&x.mon===target)
  assert(e,'秘境没有生成 '+D[target].name)
  let b=bout(g,e,run,true)
  assert.equal(b.boon,'结缘')
  attempts++
  if(attempts%3===0&&!S.found(g,target))farm(g,run,2)
 }
 assert(S.found(g,u.mon),u.name+' 未能收服'+D[u.mon].name)
 if(targets.length>1)assert(S.found(g,u.neutral),u.name+' 支线未能收服'+D[u.neutral].name)
 assert(targets.every(target=>S.found(g,target)))
 assert.equal(S.cue(g).type,'portal')
 g=roundTrip(g,db)
 const n=1-side
 assert(S.cross(g,entity(g,e=>e.type==='portal'&&e.n===n).n))
 assert(!g.inner&&g.x===mouths(z)[n]&&S.worldWidth(g)===S.WIDTH)
 assert(!S.wish(g,2)&&S.blessing(g)==='结缘')
 run.secrets.push([u.name,D[u.mon].name,towns[z].boss,attempts,run.spent-cost,side?'东进西出':'西进东出',u.bless])
 return g
}
function runCampaign(mode,thorough=true,branch=false,offset=0){
 const route=branch?[0,1,2,3,0,4,5,6,7,8,9]:ids
 const run={r:C.rng(seed+mode+offset),spent:0,extra:0,bossSeals:0,secrets:[]},db=storage(),stats=[]
 let g=S.blank(mode)
 for(const [j,z] of route.entries()){
  let town=towns[z]
  if(!S.travel(g,z))break
  if(branch&&z===0&&j){
   assert(S.peace(g));assert(!S.peace(g));assert(S.found(g,5));continue
  }
  assert(z===9||!S.entry(g,9))
  assert(!g.inner&&!S.blessing(g))
  gather(g)
  const nonBosses=S.sceneEntities(g).filter(e=>e.type==='wild')
  const targeted=new Set(thorough?areas[z]:[town.want,nonBosses[0].mon])
  if(!z)targeted.add(2)
  for(const e of nonBosses){
   if(!targeted.has(e.mon)||S.found(g,e.mon))continue
   for(let k=0;k<7&&!S.found(g,e.mon);k++){
    if(k||S.roster(g).some(p=>p.hp<C.stats(p).max*.55))S.rest(g)
    let mob=entity(g,x=>x.type==='wild'&&x.mon===e.mon)
    if(!mob){S.rest(g);mob=entity(g,x=>x.type==='wild'&&x.mon===e.mon)}
    if(mob)bout(g,mob,run,true)
    if(k===2)farm(g,run,2)
   }
  }
  if(S.found(g,town.want)){assert(S.errand(g));assert(!S.errand(g))}
  if(thorough)g=explore(g,run,db)
  if(branch&&!j)continue
  improve(g,thorough)
  S.rest(g)
  let att=0,b,levels=[],post=[]
  for(;att<5&&!g.clear[z];att++){
   if(att){farm(g,run,2);improve(g,true);S.rest(g)}
   levels=S.roster(g).map(p=>p.lv)
   b=bout(g,entity(g,x=>x.type==='boss'),run,false,thorough&&!att)
   if(b.result==='capture')run.bossSeals++
   post=S.roster(g).map(p=>p.lv)
  }
  if(!g.clear[z]){console.log('挑战未过',mode,z,thorough,levels,b.rivals.map(f=>f.hp));break}
  assert(S.found(g,town.king))
  assert.equal(g.ending,z===9)
  stats.push([town.name,levels.join('/'),town.boss,att,b.turn,b.result==='win'?'三阵全胜':'未胜',g.pets[0].lv,post.join('/'),[g.money,g.seal,g.pots,g.lotus,g.stone].join('/')])
  
  g=roundTrip(g,db)
 }
 const row=[branch?'陆路还愿':thorough?'全收集':'普通探索',mode,S.count(g),g.visited.filter(Boolean).length,S.owned(g).length,g.quests.filter(q=>q===2).length,g.wins,g.lost,run.extra,run.spent,run.bossSeals,g.pets[0].lv,g.ending?'通关':'未通关']
 if(!offset)history.push(row)
 return {g,run,stats}
}
const games=[]
for(const mode of [0,1,2]){
 games.push(runCampaign(mode))
 games.push(runCampaign(mode,false))
}
const special=runCampaign(1,true,true)
const complete=g=>g.ending&&S.owned(g).length===64&&g.quests.every(x=>x===2)&&g.visited.every(Boolean)&&g.tokens.every(x=>x===3)&&g.wish.every(x=>x===1)&&[61,62,63].every(i=>S.found(g,i))
probe('三种模式全收集通关',games.filter((_,i)=>!(i%2)).every(({g})=>complete(g)))
probe('三种模式普通探索通关',games.filter((_,i)=>i%2).every(({g})=>g.ending))
probe('陆路先过古烽台、芦花洲，回落灯渡还愿',complete(special.g)&&S.found(special.g,5))
probe('两向月门、光点不重领、许愿只奖首次、秘境收服',shrines===40,shrines+' 次探索，含中途存读档与静修')
probe('十境往返中存读档与反复结算',saves>0&&!rejected,saves+' 次读档校验，'+bouts+' 次战斗，'+asserted+' 次解阵')
const additional=[],campaignStart=[bouts,saves,asserted]
for(const mode of [0,1,2])for(const thorough of [true,false]){
 const runs=Array.from({length:10},(_,n)=>runCampaign(mode,thorough,false,7919*(n+1)))
 const spread=f=>{const ns=runs.map(f);return Math.min(...ns)+'–'+Math.max(...ns)}
 const finish=runs.filter(x=>x.g.ending).length
 const all=runs.filter(x=>complete(x.g)).length
 additional.push([mode,thorough?'全收集':'普通探索',finish,all,spread(x=>x.g.lost),spread(x=>x.run.spent),spread(x=>x.run.bossSeals),spread(x=>x.g.pets[0].lv)])
}
probe('另换十组收服随机种子，三模式两路线',additional.every(a=>a[2]===10&&(a[1]==='普通探索'||a[3]===10))&&!rejected,
 (bouts-campaignStart[0])+' 场战斗，'+(saves-campaignStart[1])+' 次存读，'+(asserted-campaignStart[2])+' 次解阵')
const g0=S.blank(1),db=storage()
const backup=S.save(g0,1,db)&&S.save({...g0,money:g0.money+30},1,db)&&S.save({...g0,money:199},2,db)
db.setItem(S.key+1,'{')
probe('主档损坏后取上一份完整档，区分存档槽',backup&&S.load(1,db)?.money===g0.money&&S.load(2,db)?.money===199)
probe('写入失败时明确返回失败',!S.save(g0,1,{getItem:()=>null,setItem:()=>{throw Error('无法写入')}}))
function accepts(transform){
 const g=S.blank();transform(g)
 try{S.readData(JSON.stringify(g));return true}catch{return false}
}
probe('损坏队伍和未解锁技能拒读',!accepts(g=>g.team.push(0))&&!accepts(g=>g.pets[0].kit[1]='nova')&&!accepts(g=>g.team=[23]))
probe('异常进度与字段校验',!accepts(g=>g.runes[0]=8)&&!accepts(g=>g.quests[1]=4)&&!accepts(g=>g.clear[8]=90),'依次为印记 8、委托 4、通关值 90')
probe('截断图鉴与异常许愿记录拒读',!accepts(g=>g.pets.length=51)&&!accepts(g=>g.wish[0]=1)&&!accepts(g=>g.tokens[0]=4)&&!accepts(g=>g.tokens[0]=1)&&!accepts(g=>g.wish[0]=3)&&!accepts(g=>g.watched=true))
const legacy=structuredClone(games[3].g)
legacy.pets.length=51
for(const k of ['inner','visited','tokens','wish','watched'])delete legacy[k]
const migrated=S.readData(JSON.stringify(legacy))
probe('旧版 51 槽通关档迁移为 64 槽',migrated.pets.length===64&&isDeepStrictEqual(migrated,games[3].g),'用普通探索通关档构造旧格式，校验原有字段和新进度默认值')
const later=structuredClone(games[3].g)
later.pets.length=61
for(const key of ['layout','met','tales','lessons','tutorial'])delete later[key]
later.x=1800
const oldread=S.readData(JSON.stringify(later))
probe('旧版 61 槽迁移到扩展地图与无相图鉴',oldread.pets.length===64&&oldread.ending&&oldread.x===2700&&oldread.team.join()===later.team.join())
const before=structuredClone(migrated)
assert(S.travel(migrated,0));shrine(migrated,0)
probe('迁移后可再访、进秘境、许愿和读档',before.ending&&roundTrip(migrated,storage()).wish[0]===1)
let tampered=false
try{
 const bad=S.blank();bad.entered[9]=true
 const loaded=S.readData(JSON.stringify(bad))
 tampered=S.travel(loaded,9)
}catch{}
probe('仅伪造终境到访记录不能绕过九盏灯',!tampered,'对新档单独修改 entered[9]。此项只检查外部改档，不属于正常游玩')
let revived=S.blank()
assert(S.travel(revived,2)&&!S.cross(revived,1))
S.contract(revived,towns[2].want,1)
assert(S.errand(revived)&&S.cross(revived,1))
const challenged=entity(revived,e=>e.type==='wild'&&e.n===3)
const fall=bout(revived,challenged,{r:C.rng(seed),spent:0})
revived=roundTrip(revived,storage())
const canReturn=fall.result==='loss'&&revived.inner&&revived.x===287&&S.recovered(revived)&&!!entity(revived,x=>x.id===challenged.id)
probe('秘境战败可存读档、从西口恢复并返回大路',canReturn&&S.cross(revived,0)&&!revived.inner&&revived.x===mouths(2)[0])
const boons=new Set()
for(let z of ids){
 const base=structuredClone(games[2].g)
 assert(S.travel(base,z)&&S.cross(base,0))
 const e=entity(base,e=>e.type==='wild'&&!e.special)
 for(const p of S.roster(base))p.hp=Math.ceil(C.stats(p).max*.1)
 const bonus=structuredClone(base),plain=structuredClone(base)
 plain.wish[z]=0
 assert(S.wish(bonus,2))
 const normal=S.encounter(plain,e),bond=S.encounter(base,e),b=S.encounter(bonus,e)
 assert.equal(b.boon,secrets[z].bless)
 assert.equal(C.chance(bond),Math.min(C.chance(normal)+8,98))
 boons.add(b.boon)
 boons.add(bond.boon)
 for(let i=0;i<b.party.length;i++){
  const p=b.party[i],old=normal.party[i]
  assert.equal(p.mp,b.boon==='赤心'&&i===b.i?4:old.mp+(b.boon==='萌生'?1:0))
  assert.equal(p.shield,old.shield+(b.boon==='坚毅'?Math.ceil(old.max*.08):0))
 }
 for(const [g,btl] of [[bonus,b],[plain,normal]]){
  C.perform(btl,{type:'seal'},()=>0)
  assert.equal(btl.result,'capture')
  assert(S.settle(g,btl,e))
 }
 for(const p of S.roster(bonus)){
  let max=C.stats(p).max
  assert.equal(p.hp-plain.pets[p.id].hp,b.boon==='润泽'?Math.round(max*.42)-Math.round(max*.32):0)
 }
 assert(S.travel(bonus,(z+1)%10)&&!bonus.inner&&S.blessing(bonus)==='结缘')
}
probe('全区祝福作用、地域范围和离开秘境',boons.size===5,Array.from(boons).join('、')+'。用通关档副本控制对照组，固定首次落符成功')
let a=structuredClone(games[2].g)
const teamPre=[...a.team],reorder=S.bring(a,teamPre[1],2)&&a.team[2]===teamPre[1]&&a.team[1]===teamPre[2]
probe('满队换位与从图鉴替换，拒绝非法槽位',reorder&&S.bring(a,50,1)&&a.team[1]===50&&!S.bring(a,50,4)&&a.team.length===3)
const u=a.pets[0]
probe('防止四招全耗灵、重复技能和留爪单独回灵',!S.usableKit(u,['sig','blast','nova','heal'])&&!S.usableKit(u,['hit','hit','sig','paw'])&&!S.usableKit(u,['sig','paw','blast','nova'])&&S.usableKit(u,['sig','hit','blast','nova']))
let invalid=S.blank()
invalid.pets[0].hp=0;invalid.money=invalid.seal=invalid.pots=0
const restored=S.readData(JSON.stringify(invalid))
probe('零资源倒地后可免费恢复',!!restored.seal&&S.recovered(restored)&&!!restored.pots)
let lock=S.blank(),ok=[3,4,5,6,7,8,9].every(i=>!S.travel(lock,i))
probe('新档不能直接跳到第四境及以后',ok&&lock.z===0&&!S.peace(lock))
let spree=S.blank(),initial=spree.pets[0].lv,visited=[]
for(let i of ids)if(S.travel(spree,i)){visited.push(i);gather(spree)}
let freeze=[spree.seal,spree.stone,spree.lotus,spree.money]
for(let z of visited){
 S.travel(spree,z);S.rest(spree)
 assert(!S.sceneEntities(spree).find(x=>['chest','clue','rune'].includes(x.type)))
}
probe('切图和静修不重置宝箱、谜卷、印记',JSON.stringify(freeze)===JSON.stringify([spree.seal,spree.stone,spree.lotus,spree.money]))
for(const z of visited){assert(S.travel(spree,z));assert(!S.cross(spree,z%2))}
let added=spree.seal-freeze[0]
while(S.improve(spree,0,'train')){}
while(S.improve(spree,0,'star')){}
let early=[visited.length,initial,spree.pets[0].lv,spree.pets[0].star,...freeze]
probe('零战斗开放前三境，委托完成前月门关闭，升星上限一星',!spree.wins&&early[0]===3&&early[3]===1&&added===0)
let herb=S.blank(),h0=herb.pots
for(let i=0;i<6;i++){
 const h=entity(herb,x=>x.type==='herb')
 if(h)S.collect(herb,h)
 S.rest(herb)
}
const harvest=herb.pots-h0
let rem=structuredClone(games[2].g),r0=[rem.money,rem.stone,rem.caught,rem.lotus]
S.travel(rem,0)
for(let i=0;i<6;i++){
 S.rest(rem)
 let e=entity(rem,x=>x.type==='boss')
 if(!e)break
 assert(e.rematch)
 let test=S.encounter(rem,e)
 assert.equal(C.chance(test),0)
 bout(rem,e,{r:C.rng(seed),spent:0})
}
let remDrop=[rem.money,rem.stone,rem.caught,rem.lotus].map((x,i)=>x-r0[i])
probe('重试炼仅前三次发灵石，不重发契约和首通灵露',rem.stars[0]===6&&remDrop[1]===3&&!remDrop[2]&&!remDrop[3]&&S.count(rem)===10)
let maxS=structuredClone(rem);maxS.stars[0]=1000
let dbS=storage()
probe('长期重试炼 1000 次仍可读档',S.save(maxS,1,dbS)&&!!S.load(1,dbS),'通过构造该边界验证读写一致性')
let p=S.blank()
if(!S.travel(p,2))S.travel(p,1)
let y=entity(p,e=>e.type==='wild'&&e.n===3),s=S.encounter(p,y)
const full=C.chance(s)
let bypass=C.rng(seed),hits=0
for(let j=0;j<500;j++){
 let z=structuredClone(s)
 assert.equal(C.perform(z,{type:'seal'},bypass).length,0)
 assert.equal(z.seal,s.seal)
 if(z.result==='capture')hits++
}
probe('越级六级以上满血不能耗符或收服',full===0&&hits===0)
let rush=0
const earlyMob=entity(p,e=>e.type==='wild'&&e.n===0),startRate=C.chance(S.encounter(p,earlyMob))
if(startRate)for(let n=1;n<=1000;n++){
 const g=S.blank(),r=C.rng(n*1234567)
 assert(S.travel(g,2))
 let used=0
 while(!S.found(g,earlyMob.mon)&&used<10){
  const e=entity(g,e=>e.id===earlyMob.id),b=S.encounter(g,e)
  while(!b.result&&used<10&&C.validAction(b,{type:'seal'})){
   C.perform(b,{type:'seal'},r)
   used++
  }
  if(!b.result)C.perform(b,{type:'run'},r)
  assert(S.settle(g,b,e))
  if(!g.seal)S.rest(g)
 }
 if(S.found(g,earlyMob.mon))rush++
}
let dead=S.blank(),d=entity(dead,e=>e.type==='boss'),r=C.rng(23)
const loss=bout(dead,d,{r,spent:0},false,false)
probe('开局挑战首领战败可恢复且不记首通',loss.result==='loss'&&!S.count(dead)&&S.recovered(dead)&&!!entity(dead,e=>e.type==='boss'))
const k=S.blank(),wild=entity(k,e=>e.type==='wild')
const modal=S.encounter(k,wild)
C.perform(modal,{type:'run'})
S.settle(k,modal,wild)
probe('逃跑不发首胜或奖励',k.money===g0.money&&k.wins===0&&!!entity(k,e=>e.type==='wild'))
const initialKit=S.blank(),ld=entity(initialKit,e=>e.type==='wild'&&e.mon===3)
let first=S.encounter(initialKit,ld)
const capStart=C.chance(first)
for(let i=0;i<2;i++)C.perform(first,skill('paw'))
C.perform(first,skill('bell'))
const capEnd=C.chance(first)
const gt=games[2].g
say('# 首周目进度与经济联调')
say()
say('运行 `node qa/campaign.mjs`。源码摘要为 '+fingerprint+'。固定种子为 '+seed+' 加难度编号。测试使用内存存储和原始游戏函数，无界面操作。角色从新档起步，未修改战斗数据，不买道具，也不使用药品。重复拾取、重复结算、解阵和任务重复交付均有断言。')
say()
say('## 三种难度与支线')
say()
say('全收集路线每境收集四种普通妖、解阵、入秘境并选择结缘，守灯师战禁用落符，逐一击败其三只伙伴。普通探索略过秘境，优先首只野怪和委托，压轴伙伴首胜后结契。两条路线均保留初期组成的三宠队伍，按克制调首发，用留爪和安魂辅助收服，首领前静修并消耗实际所得材料。首领战失败后额外练两战，最多重试四次。陆路还愿从古烽台进入芦花洲，再回落灯渡还愿。结果证明这些策略能通关，无法预测玩家的成功率。')
say()
table(['路线','模式','境数','秘境','图鉴','委托','胜','败','加练','用符','落符首领','讙等级','结果'])
history.forEach(row)
say()
say('另测十组种子，每组在对应难度的基准种子上增加 7919 × 序号（1 至 10）。各组使用相同选招策略，仅改变落符判定的随机序列。')
say()
table(['模式','路线','通关 / 10','全收集 / 10','战败范围','用符范围','对守灯师落符','讙终局等级'])
additional.forEach(row)
say()
say('## 标准模式全收集逐境结果')
say()
table(['地区','开战等级','首领等级','尝试','回合','处理','讙等级','战后等级','铜钱/符/药/灵露/灵石'])
games[2].stats.forEach(row)
say()
table(['秘境','隐藏种','等级','尝试','用符','入口','备选祝福'])
games[2].run.secrets.forEach(row)
say()
say('## 成长对照')
say()
say('每格为该境首领战后讙等级。全收集和普通探索分别每境最多喂三次和一次灵露，均优先照顾最低等级队员。')
say()
table(['地区','全收集 0','普通 0','全收集 1','普通 1','全收集 2','普通 2'])
for(const z of ids)row([towns[z].name,...games.map(x=>x.stats[z]?.[6]??'未到达')])
say()
say('## 复测检查')
say()
table(['场景','结论','观察'])
tests.forEach(row)
say()
say('## 经济和引导风险')
say()
say('- 起始灯花鬼满血收服率 '+capStart+'%，讙留爪两次后安魂为 '+capEnd+'%。此时讙剩 '+C.active(first).hp+' 气血。')
say('- 未战斗即可到达 '+early[0]+' 境。拾取主路奖励并解阵后，含初始资源共有 '+early[4]+' 张符、'+early[5]+' 灵石、'+early[6]+' 灵露、'+early[7]+' 铜钱。秘境首次许愿再给 '+added+' 张符。集中培养讙，可从 '+early[1]+' 级到 '+early[2]+' 级 '+early[3]+' 星。')
say('- 2 级讙可在'+towns[p.z].name+'直接面对 '+y.lv+' 级'+y.title+'。满血落符率 '+full+'%，500 次满血落符请求均被拒绝，不消耗符。')
say('- 同区最低级的 '+earlyMob.lv+' 级'+earlyMob.title+'，初始满血落符率为 '+startRate+'%。'+(startRate?'标准模式 1,000 个新档仅落符、战败后回去重试，'+rush+' 个在 10 张符以内收服。测试种子为序号乘 1234567。此策略可加快前期成长。':'满血无法靠反复落符提前收服。'))
say('- 就近重复拾草与静修六轮增加 '+harvest+' 份药。通关队伍返首境重复静修与重试炼六轮得到 '+remDrop[0]+' 铜钱、'+remDrop[1]+' 灵石。')
say('- 标准全收集路线最终有 '+gt.money+' 铜钱、'+gt.seal+' 符、'+gt.pots+' 药、'+gt.lotus+' 灵露、'+gt.stone+' 灵石。补给没有形成约束。可把部分材料移到后期委托，鼓励培养新捕伙伴，避免费用妨碍新手。')
say('- 云中阙委托需要霜华岭的白泽，跳过这只妖的普通路线还须回访。')
say()
say('所有首周目进度测试只验证存档、战斗、奖励和地图规则。未覆盖鼠标交互、引导路径、真实耗时与商店。异常数据校验和 1000 次重试炼均单独构造，未计入正常流程。')
const body=lines.join('\n')+'\n'
writeFileSync(url('qa/reports/campaign.md'),body)
console.log(body)
if(rejected||tests.some(t=>t[1]!=='通过')||!games.every(x=>x.g.ending)||!special.g.ending)process.exitCode=1
