// This test reads the running game to choose actions. All in-game input is real left/right mouse clicks.
// No fixtures, RNG manipulation, debug actions, timers or additional resources are injected.
import fs from 'node:fs'
import {createHash} from 'node:crypto'
import assert from 'node:assert/strict'
import {launch} from './browser.mjs'
import {towns,species as D,secrets,ids,areas} from '../src/lore.js'
import * as C from '../src/combat.js'
import * as A from '../src/errands.js'
import * as P from '../src/board.js'
import * as S from '../src/state.js'
const folder=process.env.TOUR_DIR||'qa/tour'
const assets=['media.js','play.js','ui.css'].map(file=>createHash('sha256').update(fs.readFileSync('game/lib/'+file)).digest('hex').slice(0,12))
fs.mkdirSync(folder+'/lib',{recursive:true})
for(const file of ['index.html','lib/media.js','lib/play.js','lib/ui.css'])fs.copyFileSync('game/'+file,folder+'/'+file)
const {browser,click,page,shot,right,wait,errors}=await launch({file:folder+'/index.html',gpu:process.argv.includes('--gpu'),folder,width:1280,height:720})
let start=Date.now(),count=0,rot=0,last='',screens=[],progress=[],selections=[]
function report(){
 fs.writeFileSync(folder+'/trace.json',JSON.stringify({assets,seconds:Math.round((Date.now()-start)/1000),clicks:count,turns:rot,progress,errors,last,screens,selections},null,1))
}
const title=async name=>{screens.push(name);await shot(name,310)}
const snapshot=()=>page.evaluate(()=>{
 const {m}=window.__night
 return {g:m.g,b:m.b,s:m.stack.map(p=>p.type),p:m.stack.at(-1)?.type,e:m.entities.map(({node,...e})=>e)}
})
const stable=()=>page.waitForFunction(()=>{let m=window.__night?.m;return m&&!m.shifting&&!m.to&&!m.busy},null,{timeout:32000})
async function cmd(...commands){
 for(const a of commands){
  last=a
  if(a==='~'){await right()}
  else{
   let scope=await page.evaluate(()=>document.querySelector('#panel.show')?'#panel':'#hud')
   const v=await page.evaluate(([scope,a])=>{
    const el=[...document.querySelectorAll(scope+' [data-do]')].find(q=>q.dataset.do===a)
    if(!el)return 'absent'
    if(el.disabled)return 'disabled'
    let r=el.getBoundingClientRect(),hit=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)
    if(hit?.closest('button')!==el)return 'covered '+(hit?.closest('button')?.dataset.do||hit?.className)
    return null
   },[scope,a])
   if(v)throw Error('按钮 '+a+' '+v)
   await click(a,scope)
  }
  count++;selections.push(a);await stable()
 }
}
async function go(type,n,mon){
 const {e}=await snapshot()
 const target=e.find(q=>q.type===type&&(n==null||q.n===n)&&(mon==null||q.mon===mon))
 assert(target,'Missing '+[type,n,mon])
 await cmd('log','journal:1','go:'+target.id)
}
async function heal(){await cmd('inn','rest')}
async function travel(z){await cmd('map','zone:'+z,'travel:'+z);assert.equal((await snapshot()).g.z,z)}
function rate(f,d){
 return f.atk*C.cycle(f.el,d.el)/C.cycle(d.el,f.el)*(.25+.75*f.hp/f.max)
}
async function setLead(id){
 const {g}=await snapshot()
 let lead=S.roster(g).map(x=>C.fighter(x)).filter(x=>x.hp).sort((a,b)=>rate(b,D[id])-rate(a,D[id]))[0]
 if(g.team[0]!==lead.id)await cmd('pet:'+lead.id,'lead:'+lead.id,'~')
}
async function setSkills(id,desired){
 const {g}=await snapshot()
 let p=g.pets[id]
 await cmd('pet:'+id)
 for(let j=desired.length-1;j>=0;j--){
  const q=(await snapshot()).g.pets[id]
  if(q.kit[j]===desired[j])continue
  await cmd('skillset:'+id+':'+j)
  const key='equip:'+desired[j]
  if(!await page.locator('#panel [data-do="'+key+'"]').count())await cmd('kitPage:1')
  await cmd(key)
 }
 await cmd('~')
 assert.deepEqual((await snapshot()).g.pets[id].kit,desired)
}
async function improve(z){
 let {g}=await snapshot()
 for(const id of g.team){
  let p=(await snapshot()).g.pets[id]
  await cmd('pet:'+id)
  const feed='improve:'+id+':train'
  if(p.lv<towns[z].boss&&((await snapshot()).g.lotus))await cmd(feed)
  for(const what of ['star','awake']){
   const k='improve:'+id+':'+what
   if(await page.locator('#panel [data-do="'+k+'"]:enabled').count()){await cmd(k);if(what==='star')await cmd('~')}
  }
  await cmd('~')
 }
}
function decide(b,cap){
 const f=C.active(b),enemy=b.enemy
 if(b.forced){
  const i=b.party.map((q,i)=>({i,v:q.hp>0?rate(q,enemy):-1})).sort((a,b)=>b.v-a.v)[0].i
  return 'swapTo:'+i
 }
 if(cap&&b.seal){
  // The first moon gate now advises a shield break before mercy skills.
  if(enemy.id===51&&enemy.shield&&enemy.hp>enemy.max*.64&&C.validAction(b,{type:'skill',key:'sig'}))return 'act:sig'
  const chance=C.chance(b)
  if(chance>=72||chance>0&&(enemy.hp<=enemy.max*.24||b.miss>=1))return 'seal'
  if(f.kit.includes('bell')&&enemy.hp<enemy.max*.62&&!b.soothe)return 'act:bell'
  if(f.kit.includes('paw'))return 'act:paw'
 }
 if(cap&&!b.seal)return 'run'
 let opts=f.kit.filter(k=>C.validAction(b,{type:'skill',key:k})).map(k=>{
  let n=structuredClone(b)
  C.perform(n,{type:'skill',key:k})
  let after=n.party[b.i]
  const before=n.rivals?.[b.index]??n.enemy
  let score=(n.result==='win'?10000:n.index!==b.index?1000:0)+enemy.hp-before.hp+(enemy.shield-before.shield)*.85+(after.hp-f.hp)*.33+(after.shield-f.shield)*.25+after.mp*1.1
  if(k==='bell')score-=35
  return {k,score}
 })
 return 'act:'+opts.sort((a,b)=>b.score-a.score)[0].k
}
async function encounter(id,boss=false){
 let tries=0
 for(;tries<9;tries++){
  let {g,e}=await snapshot()
  if(g.pets[id])return
  if(tries>0||g.seal<2||S.roster(g).some(p=>p.hp<C.stats(p).max*.74)||!e.some(x=>x.mon===id))await heal()
  if(tries>=3)await improve(g.z)
  await setLead(boss?e.find(q=>q.type==='boss').team[0]:id)
  await go(boss?'boss':'wild',null,id)
  await cmd('fight')
  if(boss||D[id].hidden)await title('duel-'+id)
  for(let j=0;j<60;j++){
   const {b}=await snapshot()
   if(!b)break
   const choice=decide(b,!boss);rot++
   if(choice==='run')await cmd('run','escape')
   else await cmd(choice)
  }
  let state=await snapshot()
  assert(!state.b)
  if(state.p==='result'){
   if(state.g.ending)await title('final-result')
   await cmd('~')
   if((await snapshot()).p==='storyline'){
    if(state.g.ending||state.g.z===3)await title('story-'+state.g.z)
    await cmd('~')
   }
   if(state.g.ending){
    assert.equal((await snapshot()).p,'storyline')
    await title('ending');await cmd('~','~')
   }
  }
  if((await snapshot()).g.pets[id])return
 }
 throw Error('连续 9 次未结契 '+D[id].name)
}
async function checkpoint(z,tag){
 const {g}=await snapshot()
 let line={z,tag,owned:S.owned(g).length,levels:S.roster(g).map(p=>p.lv),wins:g.wins,loss:g.lost,clear:S.count(g),time:Math.round(g.seconds),clicks:count}
 progress.push(line);console.log(JSON.stringify(line));report()
}
async function reload(){
 const {g}=await snapshot()
 await page.reload();await page.waitForSelector('#boot',{state:'detached',timeout:25000});await cmd('resume')
 const {g:copy}=await snapshot()
 assert.deepEqual(copy.pets,g.pets);assert.equal(copy.inner,g.inner)
 assert.equal(copy.z,g.z);assert.deepEqual(copy.tokens,g.tokens)
}
try{
 await cmd('slots:new','new:1','start:1:1')
 await title('prologue')
 await cmd('tell','rewind','~','back','settings','toggle:tutorial','toggle:fast','~','track','~','accept','~','bag','shop','buy:0','~','log','route:main:go','~')
 await cmd('track','fight')
 for(let i=0;i<22;i++){const {b}=await snapshot();if(!b)break;rot++;await cmd(decide(b,true))}
 await cmd('~')
 if(!(await snapshot()).g.pets[3]){await heal();await encounter(3)}
 await heal()
 for(const z of ids){
  if(z)await travel(z)
  const t=towns[z],u=secrets[z]
  if(z){await go('npc');if((await snapshot()).p==='storyline')await cmd('~')}
  if(z){if(await page.locator('#panel [data-do=accept]').count())await cmd('accept');await cmd('~')}
  let all=(await snapshot()).e
  const done=new Set()
  for(const e of all){
   if(e.type==='clue'){await go('clue');await cmd('~')}
   if(e.type==='rune'||e.type==='chest')await go(e.type,e.n)
   if(e.type==='wild'&&!done.has(e.mon)){
    await encounter(e.mon);done.add(e.mon)
    if(z===0&&(e.mon===2||e.mon===3))await setSkills(e.mon,['hit','sig','paw','bell'])
   }
  }
  assert(areas[z].every(i=>done.has(i)))
  await go('altar')
  await cmd(...S.orders[z].map(i=>'rune:'+i),'~')
  await checkpoint(z,'road')
  await go('npc');await cmd('errand')
  if(!z)await cmd('aidHint','aidTap:0','aidUndo','aidReset')
  await cmd(...A.solution(z,A.begin(z)).map(i=>'aidTap:'+i),'aidFinish','~','~')
  assert.equal((await snapshot()).g.quests[z],2)
  await go('portal',0);await cmd('cross:0')
  await go('light',0)
  if(z===0||z===5)await reload()
  await go('light',1);await go('story')
  if(z===0)await title('wish')
  await cmd('wish:1','~');await checkpoint(z,'wish')
  await encounter(u.mon)
  if(u.neutral!=null)await encounter(u.neutral)
  await go('portal',1);await cmd('cross:1')
  await cmd('inn','board')
  const puzzle=P.solution(P.boards[z],P.reset(z)[0])
  assert.equal(puzzle.length,3+z)
  if(!z)await cmd('slide:'+puzzle[0],'undo','suggest')
  await cmd(...puzzle.map(dir=>'slide:'+dir))
  assert.equal((await snapshot()).g.lantern[z],puzzle.length)
  if(!z)await title('puzzle')
  await cmd('~','~')
  if(z===3){await cmd('inn','wardrobe','dress:1','tailor:1','~','~');assert.equal((await snapshot()).g.coat,1)}
  await improve(z);await heal();await encounter(t.king,true)
  if(z===2||z===6)await reload()
  await checkpoint(z,'cleared')
 }
 const {g}=await snapshot()
 assert(g.ending&&g.watched&&S.count(g)===10)
 assert.equal(S.owned(g).length,64)
 assert(g.wish.every(Boolean)&&g.quests.every(q=>q===2))
 await reload()
 await cmd('log','journal:2');await title('lamps')
 await cmd('finish','~','~','dex');await title('full-dex');await cmd('~')
 await cmd('log','journal:4');await title('all-wishes');await cmd('~','inn','trials','test:0','fight')
 await cmd('run','escape')
 await cmd('settings')
 const data=page.waitForEvent('download')
 await cmd('export')
 await (await data).saveAs(folder+'/complete.json')
 await cmd('~')
 assert.deepEqual(errors,[]);await checkpoint(9,'complete')
}catch(e){
 report();await title('failed');console.error(last,await page.evaluate(()=>document.body.innerText));throw e
}finally{report();await browser.close()}

