import assert from 'node:assert/strict'
import * as S from '../src/state.js'
import * as C from '../src/combat.js'
import {species as D,towns,ids,areas,secrets} from '../src/lore.js'
import {prediction,ware} from '../src/ui.js'
import fs from 'node:fs'
let comparisons=0
const roundtrip=g=>{
 let copy=S.readData(JSON.stringify(g))
 assert.deepEqual(copy,g)
 return copy
}
const rejects=(fn)=>{let g=S.blank();fn(g);assert.throws(()=>S.readData(JSON.stringify(g)))}
const exists=k=>assert(fs.existsSync('game/images/'+k+'.webp'),k)
assert.equal(new Set(D.map(d=>d.name)).size,64)
assert.equal(new Set(D.map(d=>d.sig)).size,64)
assert.deepEqual(D.slice(61).map(d=>[d.name,d.el,d.zone,d.hidden]),[['无相灵',5,0,true],['空桑客',5,4,true],['太虚鲸',5,9,true]])
for(let i=0;i<6;i++){assert.equal(C.cycle(5,i),1);assert.equal(C.cycle(i,5),1)}
assert.equal(C.cycle(5,5),1)
for(const k of ['coin','stone','seal','burner','temple','chest','gate','post','boat','lotus','hero','title','pots','atlas'])exists(k)
for(let i=0;i<5;i++){
 if(i)exists('look'+i)
 for(let j=0;j<12;j++)exists(i?'walk'+i+'_'+j:'stride'+j)
}
for(const d of D){
 exists('m'+String(d.id).padStart(2,'0'))
 const p=C.makePet(d.id,1)
 assert.equal(Object.keys(C.moves(p)).length,13)
 assert(S.usableKit(p,p.kit))
 assert.equal(C.grow(p,1e7),35)
 assert.equal(p.hp,C.stats(p).max)
}
for(const t of towns){
 for(const k of ['sky','inner','door','token','villager'])exists(k+t.id)
 for(const k of ['land','leaf'])for(const i of [0,1])exists(k+t.id+'_'+i)
 assert.equal(t.hi,t.lo+2)
 assert.equal(t.boss,t.hi+1)
 assert.equal(t.king,(t.id+1)*5)
 assert.equal(secrets[t.id].mon,51+t.id)
 for(const j of areas[t.id])assert.equal(D[j].zone,t.id)
}
for(let i=0;i<5;i++){
 assert.equal(C.cycle(i,(i+1)%5),1.45)
 assert.equal(C.cycle(i,(i+4)%5),.73)
 assert.equal(C.cycle(i,i),1)
 assert.equal(C.cycle(-1,i),1)
}
for(const mutate of [
 g=>g.seal=1.5,g=>g.x=null,g=>g.day=4,g=>g.dew=3,g=>g.cycles=1.5,g=>g.inner=true,g=>g.ending=true,g=>g.entered[9]=true,
 g=>g.team.push(0),g=>g.team=[1],g=>g.pets[0].kit[0]='nova',g=>g.pets[0].kit[0]='ward',g=>g.pets[0].kit[1]='toString',
 g=>g.seen=[0,0],g=>g.gone=[],g=>g.gone={'0-herb-001':101},g=>g.flags=[],g=>g.flags.clue0='yes',g=>g.tokens[4]=2,g=>g.wish[0]=1,
 g=>g.watched=true,g=>g.coat=1,g=>g.records[1]=1,g=>g.records.pop(),g=>g.clothes=32,g=>g.entered[0]=false,g=>g.pets[0].xp=100
])rejects(mutate)
const old=S.blank()
old.pets.length=51
for(let k of ['visited','inner','wish','tokens','watched','clothes','records','coat'])delete old[k]
assert.deepEqual(S.readData(JSON.stringify(old)),S.blank())
let g=S.blank()
assert.equal(S.trialBattle(g,0),null)
assert(!S.dress(g,1))
assert(!S.travel(g,9))
for(const z of ids){
 assert(S.travel(g,z));assert.equal(S.worldWidth(g),6912)
 assert.equal(g.z,z)
 let road=S.sceneEntities(g)
 for(let e of road)exists(e.asset)
 assert.equal(new Set(road.map(e=>e.id)).size,road.length)
 assert.equal(road.filter(e=>e.type==='portal').length,2)
 assert.equal(road.filter(e=>e.type==='wild').length,5)
 assert.equal(road.filter(e=>e.type==='boss').length,1)
 let cash=g.money
 for(let e of road.filter(e=>['clue','chest','rune','herb'].includes(e.type))){
  assert(S.collect(g,e));assert.equal(S.collect(g,e),null)
 }
 assert(g.money>cash);assert.equal(g.runes[z],7)
 assert(!S.solve(g,[0,0,0]));assert(S.solve(g,S.orders[z]))
 assert.equal(S.cross(g,0),false)
 S.contract(g,towns[z].want,towns[z].hi)
 assert(S.errand(g));assert(!S.errand(g))
 assert(S.cross(g,0));assert.equal(S.worldWidth(g),4320)
 assert(!S.wish(g,1))
 assert(!S.sceneEntities(g).some(e=>e.special&&e.mon!=null))
 for(let e of S.sceneEntities(g).filter(e=>e.type==='light')){
  assert(S.collect(g,e));assert(!S.collect(g,e));roundtrip(g)
 }
 assert(S.wish(g,1));let satchel=[g.seal,g.pots]
 assert(S.wish(g,2));assert(S.wish(g,1));assert.deepEqual([g.seal,g.pots],satchel)
 assert(S.sceneEntities(g).some(e=>e.special&&e.mon===51+z))
 for(let e of S.sceneEntities(g))exists(e.asset)
 assert(S.cross(g,1));assert.equal(g.x,road.filter(e=>e.type==='portal')[1].x)
 for(let i of [...areas[z],towns[z].king,51+z])S.contract(g,i,towns[z].hi)
 g.clear[z]=true
 if(z===9)g.ending=true
 if(secrets[z].neutral!=null)S.contract(g,secrets[z].neutral,towns[z].boss+1)
 g=roundtrip(g)
}
assert.equal(S.owned(g).length,64)
assert(!S.canDress(g,4))
g.money=9999
for(let id=1;id<=3;id++){
 let before=g.money
 assert(S.dress(g,id));assert.equal(g.money,before-S.outfits[id][2])
 assert(S.dress(g,0));assert(S.dress(g,id));assert.equal(g.money,before-S.outfits[id][2])
}
assert.equal(ware(0)[0],'seal')
assert(ware(1)[2]>0)
const records=[]
for(let m=0;m<3;m++){
 g.mode=m;g.records.fill(0)
 for(let k=0;k<5;k++){
  const e=S.trials[k]
  g.team=D.filter(d=>C.cycle(d.el,D[e.mon].el)>1).sort((a,b)=>Number(b.role==='攻')-Number(a.role==='攻')).slice(0,3).map(d=>d.id)
  for(let id of g.team){
   let p=g.pets[id]=C.makePet(id,36)
   p.awake=true;p.star=3;p.kit=['hit','sig','blast','nova'];p.hp=1
  }
  const items=[g.seal,g.pots,g.money],copy=structuredClone(g.pets)
  const q=S.trialBattle(g,k)
  assert(q.party.every(p=>p.hp===p.max)&&q.seal===0&&q.pots===0&&C.chance(q)===0)
  assert(!C.validAction(q,{type:'pot'}));C.perform(q,{type:'run'});S.settle(g,q,e)
  assert.equal(g.records[k],0)
  for(let n=0;n<2;n++){
   const b=S.trialBattle(g,k),prev=g.stone
   for(let j=0;j<90&&!b.result;j++){
    if(b.forced){C.perform(b,{type:'swap',to:b.party.findIndex(p=>p.hp>0)});continue}
    const picks=C.active(b).kit.filter(key=>C.validAction(b,{type:'skill',key})).map(key=>({key,...prediction(b,key)}))
    const act=picks.sort((a,b)=>b.dealt-a.dealt)[0]
    let before=b.enemy.hp
    C.perform(b,{type:'skill',key:act.key})
    assert(before-b.enemy.hp>=(act.dealt??0)||b.enemy.trait==='归息')
    comparisons++
   }
   assert.equal(b.result,'win',e.name+' mode '+m)
   assert(S.settle(g,b,e))
   assert.equal(S.settle(g,b,e),null)
   assert.equal(g.stone,prev+(n?0:2))
   assert.equal(g.records[k],b.turn)
   assert.deepEqual(g.pets,copy)
   assert.deepEqual([g.seal,g.pots,g.money],items)
  }
 }
 records.push([...g.records])
}
assert(S.dress(g,4));roundtrip(g)
console.log(JSON.stringify({passed:true,species:D.length,worlds:ids.length*2,comparisons,trials:records}))

import * as P from '../src/board.js'
let positions=0
for(const h of P.boards){
 let pending=P.reset(h.z),seen=new Set()
 for(let st of pending){
  let k=st.pos+st.bits*32
  if(seen.has(k))continue
  seen.add(k)
  const sol=P.solution(h,st)
  assert(sol)
  if(st===pending[0])assert.equal(sol.length,h.z+3)
  assert(P.solved(h,sol.reduce((s,d)=>P.slide(h,s,d),st)))
  positions++
  for(let d of P.moves){
   let next=P.slide(h,st,d)
   if(next)pending.push(next)
  }
 }
}
console.log(JSON.stringify({boards:10,positions}))
