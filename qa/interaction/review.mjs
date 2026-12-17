import {launch} from '../browser.mjs'
import {latest} from './current.mjs'
import assert from 'node:assert/strict'
import {readFile,writeFile} from 'node:fs/promises'
const {browser,page,context,click,right,wait,shot,errors}=await launch({file:await latest(),folder:'qa/interaction'})
const log=[],failures=[]
const pass=(...msg)=>{log.push(['OK',...msg]);console.log(...msg)}
const fail=(...msg)=>{failures.push(msg);console.warn(...msg)}
const view=()=>page.evaluate(()=>{
 let {m}=window.__night
 let {g,b,stack,slot}=m
 return {g,b,stack:stack.map(i=>i.type),p:stack.at(-1)?.type??'',entity:stack.at(-1)?.entity?.title,slot,hud:document.getElementById('hud').innerText,notice:document.getElementById('notice').innerText,panel:document.getElementById('panel').innerText}
})
async function stable(){
 await page.waitForFunction(()=>{let {m}=window.__night;return !m.busy&&!m.shifting&&!m.to&&!document.querySelector('#curtain.active')},null,{timeout:16000})
}
async function steps(...seq){
 for(let k of seq){
  if(k==='~')await right()
  else if(k.startsWith('!'))await click(k.slice(1),'','right')
  else if(typeof k==='string')await click(k,(await view()).p?'#panel':k.startsWith('go:')?'#labels':'#hud')
  else await wait(k)
  await stable()
 }
}
const expectPane=async p=>assert.equal((await view()).p,p)
const entityID=(kind,n)=>page.evaluate(([kind,n])=>{
 const e=window.__night.m.entities.find(e=>e.type===kind&&(n==null||e.n===n))
 if(!e)throw Error('Missing '+kind+' '+n)
 return 'go:'+e.id
},[kind,n])
const reload=async()=>{await page.reload();await page.waitForSelector('#boot',{state:'detached',timeout:20000});await stable()}
const fixture=async type=>{
 await page.evaluate(async type=>{
  const {m,C,S,arrive}=window.__night,g=S.blank(1)
  g.fast=true;g.tutorial=false;g.flags.intro=true;g.met[0]=true
  if(type==='team'){
   for(let id of [2,3,5])S.contract(g,id,4)
   g.pets[3].hp=0
   g.pets[0].hp=1
  }else if(type==='end'){
   g.clear.fill(true);g.clear[9]=false;g.entered.fill(true);g.z=9
   for(let n=5;n<50;n+=5){g.pets[n]=C.makePet(n,15);g.seen.push(n)}
   g.pets[0]=C.makePet(0,36)
   for(let id of [49,44])S.contract(g,id,36)
   g.pets[49].star=3;g.pets[49].awake=true;g.pets[49].hp=C.stats(g.pets[49]).max
   S.bring(g,49,0);g.puzzle[9]=true;g.runes[9]=7
   g.x=S.WIDTH-690;g.y=S.center(g.x,g.z)
  }else if(type==='peace'){
   g.clear[3]=g.entered[3]=true;g.clear[2]=g.entered[2]=true;S.contract(g,15,10);S.contract(g,20,13);g.x=S.WIDTH-690;g.y=S.center(g.x,g.z)
  }else if(type==='quest'){
   S.contract(g,1,3);g.quests[0]=1
  }else if(type==='shrine'){g.runes[0]=7;g.x=S.sceneEntities(g).find(e=>e.type==='altar').x;g.y=S.center(g.x,g.z)}
  else if(type==='lose'){g.pets[0].hp=1}
  await arrive(g,3)
 },type)
 await stable()
}
const run=async(title,test)=>{
 try{const n=failures.length;await test();if(failures.length===n)pass(title)}
 catch(e){
  const v=await view();fail(title,e.message,v.stack,v.panel,v.notice)
  await shot('error-'+failures.length)
 }
}
try{
 await run('new, NPC, right-click, bag, toggle and manual save',async()=>{
  await steps('slots:new','new:1','start:1:1','~','find:npc','~','noLesson','accept','~')
  await steps('!'+await entityID('wild',0));await expectPane('pet');await steps('~','bag','shop','buy:0','~','settings','toggle:fast','manual','~')
  let v=await view();assert.equal(v.g.quests[0],1);assert.equal(v.g.money,76);assert.equal(v.g.seal,11)
  assert.equal(v.g.fast,true);assert.equal(v.p,'')
 })
 await run('battle right click, return, victory',async()=>{
  await steps(await entityID('wild',0),'fight','~')
  await expectPane('help')
  await steps('~','run','~','act:sig')
  for(let i=0;i<5&&(await view()).b;i++)await steps('act:hit')
  await expectPane('result')
  let v=await view();assert.equal(v.g.wins,1)
  await steps('~')
  v=await view()
  if(v.hud.includes('灯花鬼')){
   await steps('track')
   let v2=await view()
   if(v2.entity!=='灯花鬼'&&!(v2.p==='inn'&&v.hud.includes('静修')))fail('Prompt asks 灯花鬼, guided to',v2.entity,v2.panel)
   await steps('~')
  }
 })
 await run('rest, controlled capture, formation',async()=>{
  await steps('inn','rest');await steps(await entityID('wild',0),'fight','act:paw','act:paw','act:bell')
  await page.evaluate(()=>{window.__rng=Math.random;Math.random=()=>0.5})
  await steps('seal')
  await page.evaluate(()=>{Math.random=window.__rng})
  let v=await view();assert.equal(v.g.caught,1);assert.deepEqual(v.g.team,[0,3]);assert.equal(v.p,'result')
  await steps('pet:3','lead:3','~','~')
  v=await view();assert.deepEqual(v.g.team,[3,0]);assert.equal(v.p,'')
 })
 let exportData
 await run('download, reload and reimport',async()=>{
  await steps('settings')
  const dl=page.waitForEvent('download');await click('export');const d=await dl
  const path=await d.path()
  const contents=await readFile(path)
  exportData=JSON.parse(contents)
  await reload();await steps('resume')
  let after=(await view()).g
  for(let k of ['pets','money','seal','team','x','y','z','fast','gone','quests','wins','caught'])assert.deepEqual(after[k],exportData[k])
  await steps('settings','quit','home','slots:load')
  const file=page.waitForEvent('filechooser');await click('import')
  await (await file).setFiles({name:'review.json',mimeType:'application/json',buffer:contents})
  await steps('restore:2')
  let v=await view();assert.equal(v.slot,2)
  for(let k of ['pets','money','seal','team','x','y','z','fast','gone','quests','wins','caught'])assert.deepEqual(v.g[k],exportData[k])
 })
 await run('withdraw/reload mid-battle/backup',async()=>{
  await steps('inn','rest');await steps(await entityID('wild',0),'fight')
  let v=await view();assert.ok(v.b)
  await steps('act:hit');await reload();await steps('resume')
  let after=await view();assert.equal(after.b,null)
  for(let k of ['pets','money','seal','team','x','y','z','fast','quests','wins','caught'])assert.deepEqual(after.g[k],v.g[k])
  await steps('settings','manual')
  await page.evaluate(()=>{const {m,S}=window.__night; localStorage.setItem(S.key+m.slot,'corrupt');m.slot=0})
  await reload();await steps('slots:load','load:2')
  assert.deepEqual((await view()).g.team,v.g.team)
 })
 await run('quest delivery and reset',async()=>{
  await fixture('quest')
  await steps(await entityID('npc'),'errand','aidTap:0','aidTap:2','aidFinish','~','~',await entityID('npc'))
  const v=await view();assert.equal(v.g.quests[0],2);assert.equal(v.g.money,172)
  assert.equal(await page.locator('#panel [data-do="errand"]').count(),0)
 })
 await run('shrine wrong order retry and clear',async()=>{
  await fixture('shrine')
  await steps(await entityID('altar'),'rune:0','rune:2','rune:1','rune:1','rune:2','rune:0')
  let v=await view();assert.equal(v.g.puzzle[0],true)
  await steps('~',await entityID('altar'))
  assert.equal((await view()).g.lotus,v.g.lotus)
 })
 await run('loss reload',async()=>{
  await fixture('lose')
  await steps(await entityID('wild',0),'fight','act:bell')
  const v=await view();assert.equal(v.p,'result');assert.equal(v.g.lost,1);assert.equal(v.g.pets[0].hp,63)
  await reload();await steps('slots:load','load:3')
  assert.equal((await view()).g.lost,1)
 })
 await run('forced swap, right-click, retreat',async()=>{
  await fixture('team')
  await steps(await entityID('wild',0),'fight','act:bell','~')
  await expectPane('swap')
  assert.equal(await page.locator('#panel [data-do="swapTo:2"]').isDisabled(),true)
  await steps('swapTo:1','run','escape')
  const v=await view();assert.equal(v.b,null);assert.equal(v.g.pets[0].hp,0);assert.equal(v.g.pets[2].hp,102)
  if(!v.g.pets[v.g.team[0]].hp)fail('Retreat after forced swap leaves downed pet in slot 1',v.g.team)
 })
 await run('formation and initial party consistency',async()=>{
  await fixture('team');await steps('dex','pet:3','lead:3')
  let v=await view();assert.equal(v.g.team[0],0)
  await steps('~','pet:0','form:0')
  if(!await page.locator('#panel [data-do="place:2"]').isDisabled())await steps('place:2')
  v=await view();if(v.g.team[0]===3)fail('Dead follower can be swapped into first slot despite lead guard',v.g.team)
 })
 await run('peaceful branch and rematch',async()=>{
  await fixture('peace')
  await steps(await entityID('boss'),'peace')
  const v=await view();assert.equal(v.g.clear[0],true);assert.equal(v.g.pets[5].lv,4)
  await steps('~','~',await entityID('boss'))
  assert.equal(await page.locator('[data-do="peace"]').count(),0)
 })
 await run('ending and postgame',async()=>{
  await fixture('end')
  await steps(await entityID('boss'),'fight')
  for(let i=0;i<16;i++){
   let v=await view();if(!v.b)break
   if(v.b.forced){let n=v.b.party.findIndex(p=>p.hp>0);await steps('swapTo:'+n);continue}
   await steps(v.b.party[v.b.i].mp>=2?'act:sig':'act:hit')
  }
  let v=await view();assert.equal(v.g.ending,true);assert.equal(v.p,'result')
  await steps('~','~','~');await expectPane('finish')
  await steps('travel:0');assert.equal((await view()).g.z,0)
 })
 await run('navigation loop team & dex',async()=>{
  await fixture('quest')
  await steps('dex','team','dex','team','dex','team')
  let v=await view()
  if(v.stack.length>3)fail('repeated dex <-> team grows modal stack',v.stack)
 })
 await run('travel lock and mouse-only inspection',async()=>{
  await fixture('quest')
  await steps('map','zone:3')
  assert.ok(await page.locator('#panel [data-do="travel:3"]').isDisabled())
  await steps('zone:1','travel:1')
  assert.equal((await view()).g.z,1)
  await steps('map','zone:0','travel:0')
  assert.equal((await view()).g.z,0)
  await click('walk:right');await wait(270);await right()
  let before=await view()
  await wait(220)
  let after=await view()
  assert.equal(before.g.x,after.g.x)
  assert.equal(before.p,'')
  await steps('!'+await entityID('wild',0))
  await expectPane('pet')
 })
 await run('ability loadout and price validation',async()=>{
  await fixture('quest')
  await steps('dex','pet:0','skillset:0:0')
  assert.equal(await page.locator('#panel [data-do="equip:ward"]').isDisabled(),true)
  await steps('~','skillset:0:2','equip:ward','~','~')
  assert.equal((await view()).g.pets[0].kit[2],'ward')
  await steps('bag','shop')
  assert.equal(await page.locator('#panel [data-do="buy:3"]').isDisabled(),true)
  for(let i=0;i<5;i++)await steps('buy:0')
  assert.equal((await view()).g.money,12)
  assert.equal(await page.locator('#panel [data-do="buy:0"]').isDisabled(),true)
 })
 await run('bad import and cancel overwrite',async()=>{
  await fixture('quest')
  await steps('settings','quit','home','slots:load')
  const dialog=page.waitForEvent('filechooser')
  await click('import')
  await (await dialog).setFiles({name:'invalid.json',mimeType:'application/json',buffer:Buffer.from('{"version":3}')})
  await wait(180)
  await expectPane('slots')
  assert.match((await view()).notice,/无法读取/)
  await steps('~','slots:new','new:3','start:3:2')
  await expectPane('confirm')
  await steps('~','~','~','slots:load','load:3')
  assert.equal((await view()).g.mode,1)
  assert.equal((await view()).g.quests[0],1)
 })
 await run('side path, reloaded shrine, hidden spirit, opposite exit',async()=>{
  await fixture('quest')
  await steps('log','journal:1')
  let first=await entityID('portal',0)
  if(!await page.locator('#panel [data-do="'+first+'"]').count()){
   throw Error('West moon gate missing from journal')
  }
  await steps(first)
  assert.equal(await page.locator('#panel [data-do="cross:0"]').count(),0)
  await steps('route:side:go','errand','aidTap:0','aidTap:2','aidFinish','~','~','track','cross:0')
  assert.equal((await view()).g.inner,true)
  await steps('track','track','track')
  await expectPane('story')
  await steps('wish:1','~')
  const wished=(await view()).g
  assert.equal(wished.wish[0],1)
  await reload();await steps('slots:load','load:3')
  let v=await view();assert.equal(v.g.inner,true);assert.equal(v.g.tokens[0],3);assert.equal(v.g.wish[0],1)
  await steps('track');v=await view();assert.equal(v.p,'meet');assert.equal(v.entity,'河伯')
  await steps('~','log','journal:1',await entityID('portal',1),'cross:1')
  v=await view();assert.equal(v.g.inner,false);assert.ok(v.g.x>3000)
 })
 await run('finish modal survives reload and can be replayed',async()=>{
  await fixture('end')
  await steps(await entityID('boss'),'fight')
  for(let i=0;i<16;i++){
   let v=await view();if(!v.b)break
   if(v.b.forced){let n=v.b.party.findIndex(p=>p.hp>0);await steps('swapTo:'+n);continue}
   await steps(v.b.party[v.b.i].mp>=2?'act:sig':'act:hit')
  }
  const v=await view()
  assert.equal(v.p,'result');assert.equal(v.g.ending,true);assert.equal(v.g.watched,false)
  assert.equal(await page.locator('#panel [data-do="map"]').count(),0)
  assert.match(v.panel,/听他们说/)
  await reload();await steps('slots:load','load:3')
  await expectPane('storyline')
  await steps('~');await expectPane('finish');await steps('~')
  assert.equal((await view()).g.watched,true);await expectPane('')
  await reload();await steps('slots:load','load:3');await expectPane('')
  await steps('log','journal:2','finish');await expectPane('storyline')
  await steps('~');await expectPane('log');await steps('~','map','zone:0','travel:0');assert.equal((await view()).g.z,0)
 })
}finally{
 await writeFile('qa/interaction/findings.json',JSON.stringify({log,failures,errors},null,2))
 console.log({errors,failures})
 await browser.close()
}
if(failures.length||errors.length)process.exitCode=1
