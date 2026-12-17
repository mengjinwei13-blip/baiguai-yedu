// Focused guide and save audit. Use a fresh offline Chrome profile for every run.
// The fixtures only set starting locations, obtained companions and completed chapters.
import fs from 'node:fs'
import assert from 'node:assert/strict'
import {createHash} from 'node:crypto'
import path from 'node:path'
import {latest} from './interaction/current.mjs'
import {launch,select} from './browser.mjs'
import * as S from '../src/state.js'
import * as A from '../src/errands.js'
import {towns as towns,species as dex,ids,secrets} from '../src/lore.js'
import {topics,lessons} from '../src/lessons.js'
import {keepers} from '../src/keepers.js'
import {script} from '../src/chronicle.js'
import {guide} from '../src/ui.js'
const base=await latest(),folder='qa/interaction/journey'
const hash=f=>createHash('sha256').update(fs.readFileSync(f)).digest('hex').slice(0,16)
const stats={browserJS:hash(base.endsWith('current.html')?base:path.join(path.dirname(base),'lib/play.js')),modules:Object.fromEntries(['state','chronicle','main','ui','lessons','errands'].map(x=>[x,hash('src/'+x+'.js')])),turns:0,guides:0,restores:0,lessons:0,boards:0,errands:[],tests:[],failures:[]}
const checks=async(name,fn)=>{
 let outcome={name}
 try{await fn();outcome.result='通过'}catch(e){outcome.result='待修复';stats.failures.push([name,e.message]);console.error(name,e)}
 stats.tests.push(outcome);console.log(outcome.result,name)
}
function round(g){
 const snap=S.readData(JSON.stringify(g))
 assert.deepEqual(snap,g)
 ++stats.restores
 return snap
}
function start(z=0){
 const g=S.blank(1)
 for(const j of ids.slice(0,z)){
  assert.ok(S.travel(g,j));g.met[j]=g.clear[j]=g.tales[j]=true;S.contract(g,towns[j].king,towns[j].boss)
 }
 assert.ok(S.travel(g,z));g.flags.intro=true;g.tutorial=false
 return g
}
function nearer(g,type,mon){
 const entities=S.sceneEntities(g),q=guide(g,entities)
 assert.equal(q.type,type,q.text);stats.guides++
 if(['map','main','trials','rest'].includes(type)){if(type==='map')assert(S.entry(g,q.z));return q}
 assert.ok(q.e,q.text);assert.equal(q.e.type,type)
 if(mon!=null)assert.equal(q.e.mon,mon)
 return q.e
}
await checks('十境主线按实际引导推进，每境验证谜卷、印记、灯祠和三位对手',()=>{
 for(const z of ids){
  const g=start(z),t=towns[z]
  g.track='main';nearer(g,'npc');g.met[z]=true
  if(!z){
   const target=nearer(g,'wild',3)
   g.gone[target.id]=g.seconds+25;nearer(g,'rest');S.rest(g)
   for(const j of [3,2]){const e=nearer(g,'wild',j);S.contract(g,j,e.lv)}
  }
  assert(S.collect(g,nearer(g,'clue')))
  for(let i=0;i<3;i++)assert(S.collect(g,nearer(g,'rune')))
  nearer(g,'altar');assert(S.solve(g,S.orders[z]))
  const e=nearer(g,'boss',t.king),b=S.encounter(g,e)
  assert.equal(e.keeper,z);assert.equal(e.title,keepers[z].name)
  assert.deepEqual(b.rivals.map(f=>f.id),keepers[z].team);assert.equal(new Set(e.team).size,3)
  assert(b.party.every(f=>f.shield>0));round(g)
 }
})
await checks('十境月门均须交付委托，许愿后按故事妖灵、无相妖灵顺序追踪',()=>{
 for(const z of ids){
  const g=start(z),t=towns[z],u=secrets[z]
  assert(!S.cross(g,0));assert(!S.cross(g,1));g.track='side'
  nearer(g,'npc');g.quests[z]=1;g.met[z]=true
  if(z===0){const lamp=nearer(g,'wild',3);S.contract(g,3,lamp.lv);round(g);assert.equal(g.track,'side')}
  const dest=dex[t.want].zone
  if(dest!==z){assert.equal(nearer(g,'map').z,dest);assert(S.travel(g,dest));round(g)}
  const e=nearer(g,'wild',t.want)
  S.contract(g,t.want,e.lv);round(g)
  if(dest!==z){assert.equal(nearer(g,'map').z,z);assert(S.travel(g,z))}
  nearer(g,'npc');assert(!S.cross(g,0))
  const copy=structuredClone(g.pets[t.want])
  assert(S.errand(g));assert(!S.errand(g))
  assert.deepEqual(g.pets[t.want],copy);round(g)
  const m=nearer(g,'portal')
  assert(S.cross(g,m.n));round(g)
  for(let n=0;n<2;n++){
   assert(!S.wish(g,1))
   assert(!S.sceneEntities(g).some(e=>e.special&&e.type==='wild'))
   const light=nearer(g,'light')
   assert(S.collect(g,light));assert(!S.collect(g,light));round(g)
  }
  nearer(g,'story');assert(S.wish(g,2));round(g)
  const after=[g.seal,g.pots];assert(S.wish(g,1));assert.deepEqual([g.seal,g.pots],after)
  for(const id of [u.mon,u.neutral].filter(n=>n!=null)){
   const e=nearer(g,'wild',id)
   assert(e.special);assert.equal(e.lv,t.boss+(dex[id].el===5?1:0))
   g.gone[e.id]=g.seconds+25;nearer(g,'rest');S.rest(g)
   nearer(g,'wild',id);S.contract(g,id,e.lv);round(g)
  }
  nearer(g,'portal');assert(S.cross(g,1-m.n));round(g)
 }
})
function old(z,count){
 const g=start(z);g.pets.length=count;g.x=1980;g.y=505;g.gone={'0-wild-907':24}
 for(const k of ['layout','met','tales','lessons','tutorial','music','sideFrom','track','withBell'])delete g[k]
 if(count===51)for(const k of ['inner','visited','tokens','wish','watched','clothes','records','coat','lantern'])delete g[k]
 return g
}
function heritage(z){
 const g=old(z,61);g.visited[z]=g.inner=true;g.wish[z]=1;g.tokens[z]=3
 S.contract(g,secrets[z].mon,towns[z].boss)
 return g
}
await checks('十种委托逐局验证提示可达终点，越界与通关后的输入无效',()=>{
 for(const z of ids){
  const board=A.begin(z),queue=[board],seen=new Set([board.join()]),shortest=A.solution(z,board).length
  assert(shortest>0)
  for(const v of queue){
   const path=A.solution(z,v)
   assert(Array.isArray(path),A.tasks[z][0]+' 在 '+v.join()+' 没有解')
   let current=v
   for(const index of path){
    assert(!A.done(z,current))
    current=A.step(z,current,index)
    assert(current)
   }
   assert(A.done(z,current))
   for(const bad of [NaN,-1,0.2,A.choices(z)])assert.equal(A.step(z,v,bad),null)
   for(let i=0;i<A.choices(z);i++){
    const u=A.step(z,v,i)
    if(A.done(z,v))assert.equal(u,null)
    if(!u||seen.has(u.join()))continue
    seen.add(u.join());queue.push(u)
   }
  }
  stats.errands.push({z,name:A.tasks[z][0],boards:seen.size,shortest})
  stats.boards+=seen.size
 }
})
await checks('旧版 51、61 格档保留进度并扩展到 64 格，地图坐标只迁移一次',()=>{
 for(const z of ids)for(const len of [51,61]){
  let raw=len===51?old(z,len):heritage(z)
  const g=S.readData(JSON.stringify(raw))
  assert.equal(g.x,raw.x*1.5);assert.equal(g.pets.length,64);assert.equal(g.layout,2);assert.deepEqual(g.gone,{})
  for(const f of ['clear','entered','team','mode','money','seal','pots','stone','lotus','wins','caught','lost','z','log'])assert.deepEqual(g[f],raw[f])
  assert.deepEqual(g.pets.slice(0,len),raw.pets)
  assert(g.pets.slice(len).every(p=>!p));assert(g.tutorial);assert.deepEqual(g.lessons,[])
  round(g)
  if(len===61){
   assert(S.cross(g,0));assert(S.cross(g,1))
   assert.equal(g.wish[z],1);assert(!S.sceneEntities(g).some(e=>e.type==='wild'&&e.mon>=61))
  }else assert(!S.cross(g,0))
 }
})
await checks('和平路线在归还船铃后只领取一次奖励',()=>{
 const g=S.blank();assert(!S.peace(g))
 assert(S.travel(g,2));S.contract(g,15,10);g.clear[2]=true;g.met[2]=true
 assert(S.travel(g,3));S.contract(g,20,13);g.clear[3]=true;g.met[3]=true
 assert(S.travel(g,0));const before=structuredClone(g)
 assert(S.peace(g));assert(g.pets[5]);assert.equal(g.clear[0],true);assert.equal(g.money,before.money+80)
 assert.equal(g.wins,before.wins);assert.equal(g.caught,before.caught+1)
 const copy=round(g);assert(!S.peace(g));assert.deepEqual(g,copy)
 assert.match(script(g,'memory',0).lines.map(x=>x.words).join(''),/船铃|上岸/)
 assert(S.sceneEntities(g).find(e=>e.type==='boss').rematch)
})
await checks('支线答谢、初见和守灯师回忆逐境完整，通关后保持当时的对白',()=>{
 for(const z of ids){
  const g=start(z),t=towns[z]
  for(let [kind,who] of [['arrival',t.npc],['thanks',t.npc],['memory',keepers[z].name]]){
   const {lines}=script(g,kind,z)
   assert(lines.length>=3);assert.equal(lines[0].name,who)
   for(const l of lines)assert(l.key!=null&&l.name&&l.words)
  }
 }
 const g=start(2),scenes=[0,1].map(z=>script(g,'memory',z).lines)
 for(const i of [2,3]){S.travel(g,i);g.met[i]=g.clear[i]=g.tales[i]=true;S.contract(g,towns[i].king,towns[i].boss)}
 for(const z of [0,1])assert.deepEqual(script(round(g),'memory',z).lines,scenes[z])
})

await checks('旧档按旅途记录恢复和平分支和先后顺序',()=>{
 const g=old(4,61)
 g.log=['船铃还愿 · 王六郎自愿结契','第 3 盏 · 竹叶哨 归位','第 2 盏 · 船铃 归位','第 1 盏 · 火羽 归位']
 const copy=S.readData(JSON.stringify(g))
 assert.deepEqual(copy.withBell,[true,true]);round(copy)
 g.log=['第 4 盏 · 船铃 归位','第 3 盏 · 火羽 归位','第 2 盏 · 竹叶哨 归位','第 1 盏 · 逆流灯 归位']
 assert.deepEqual(S.readData(JSON.stringify(g)).withBell,[false,false])
})
const {browser,page,click,right,errors,shot}=await launch({file:base,folder,width:1280,height:720,gpu:process.argv.includes('--gpu')})
stats.browser=browser.version()
stats.gpu=await page.evaluate(()=>!!window.__night.m.painter.gpu)
stats.offline=await page.evaluate(()=>!navigator.onLine)
const ready=()=>page.waitForFunction(()=>{let {m}=window.__night;return !m.busy&&!m.shifting&&!m.to},null,{timeout:28000})
const state=()=>page.evaluate(()=>{
 const {m,S}=window.__night,p=m.stack.at(-1)
 return {g:m.g,slot:m.slot,type:p?.type||'',story:p?.kind,pages:p?.pages||[],entity:p?.entity?.mon,cue:m.g?S.cue(m.g):null,contents:document.querySelector('#panel').innerText}
})
async function act(...steps){
 for(const key of steps){
  if(key==='~')await right()
  else{
   const scope=await page.evaluate(()=>document.querySelector('#panel.show')?'#panel':'#hud')
   const selector=select(key,scope),button=page.locator(selector).last()
   await button.waitFor({state:'visible',timeout:3600})
   await button.evaluate(el=>{const r=el.getBoundingClientRect();if(el.disabled||document.elementFromPoint(r.x+r.width*.5,r.y+r.height*.5)?.closest('button')!==el)throw Error('无法点到按钮 '+el.dataset.do)})
   await click(key,scope)
  }
  await ready();stats.turns++
 }
}
const runFixture=async g=>{
 await page.evaluate(async raw=>{const {S,arrive}=window.__night;await arrive(S.readData(JSON.stringify(raw)),3)},g);await ready()
}
const resume=async slot=>{
 await page.reload();await page.waitForSelector('#boot',{state:'detached',timeout:36000})
 await act('slots:load','load:'+slot)
}
const book=async keys=>{
 const q=await state()
 assert.equal(q.type,'lesson',q.contents)
 for(const key of keys){assert(q.pages.includes(key),key+' '+q.pages.join());assert(q.g.lessons.includes(key))}
 assert.equal(new Set(q.g.lessons).size,q.g.lessons.length)
 await act('~')
}
try{
 await checks('新档序章、回退、初见、接受委托、首次界面教学、关闭和重开教学',async()=>{
  await act('slots:new','new:1','start:1:1')
  assert.equal((await state()).story,'prologue')
  await act('tell','rewind','~')
  assert.equal((await state()).type,'intro')
  await act('find:npc');assert.equal((await state()).story,'arrival')
  await act('~');await book(['npc']);await act('accept','~')
  const q=await state();assert.equal(q.g.quests[0],1);assert.equal(q.cue.mon,3)
  await act('map');await book(['map']);await act('~','map');assert.equal((await state()).type,'map')
  await act('~','log');await book(['log']);await act('~','inn')
  assert.equal((await state()).type,'lesson')
  await act('noLesson','~','dex');assert.equal((await state()).type,'dex')
  await act('~','settings','toggle:tutorial','~','dex');await book(['dex']);await act('~')
  const prior=(await state()).g
  await resume(1)
  assert.deepEqual((await state()).g.lessons,prior.lessons)
  await act('dex');assert.equal((await state()).type,'dex');await act('~')
 })
 await checks('手册每一条可读、左右键可返回，并且不改变首次接触标记',async()=>{
  const g=start(0);g.tutorial=true
  await runFixture(g);await act('settings','handbook')
  const before=(await state()).g.lessons
  for(let j=0;j<topics.length;j++){
   if(j&&j%12===0)await act('learnPage:'+Math.floor(j/12))
   const topic=topics[j]
   await act('lookup:'+topic)
   const s=await state()
   assert(s.contents.includes(lessons[topic][1]),s.contents)
   const bounds=await page.locator('#panel section').first().boundingBox()
   assert(bounds&&bounds.y>=0&&bounds.y+bounds.height<=721,topic)
   await act(j%2?'~':'back');++stats.lessons
  }
  assert.deepEqual((await state()).g.lessons,before)
  await act('~','~')
 })
 await checks('跨境寻找白泽，追踪和见闻同向，结契后读档仍能回云中阙',async()=>{
  const g=start(9);g.met[9]=true;g.quests[9]=1;g.track='side'
  await runFixture(g);await act('track','travel:7','log')
  assert.match(await page.locator(select('route:side:go','#panel')).innerText(),/观星道人|玉兔/)
  assert.match(await page.locator(select('track','#panel')).innerText(),/白泽/)
  await shot('abroad')
  await act('track');assert.equal((await state()).entity,towns[9].want)
  await act('~');await resume(3)
  assert.equal((await state()).cue.mon,towns[9].want)
  // Isolate quest tracking from the probability of a successful throw.
  await page.evaluate(id=>{const {m,S,render}=window.__night;S.contract(m.g,id,24);render()},towns[9].want)
  await act('settings','manual','~');await resume(3)
  await act('track','travel:9','track')
  assert.equal((await state()).type,'npc')
  assert.equal(await page.locator(select('errand','#panel')).count(),1)
 })
 await checks('旧 61 格档在三处已开放的秘境追查无相，指引均返回主路去交委托',async()=>{
  for(const z of [0,4,9]){
   const raw=heritage(z),u=secrets[z]
   raw.tutorial=false
   await runFixture(raw)
   await act('log','journal:4','pet:'+u.neutral)
   const find='locate:'+u.neutral
   assert.match(await page.locator(select(find,'#panel')).innerText(),/委托/)
   await act(find)
   const q=await state()
   assert.equal(q.type,'passage',q.contents);assert.equal(q.g.track,'side')
   const cross=await page.locator('#panel [data-do^="cross:"]').first().getAttribute('data-do')
   await act(cross);assert.equal((await state()).g.inner,false)
   assert.equal((await state()).cue.type,'npc')
   await act('track')
   assert(['storyline','npc'].includes((await state()).type))
  }
 })
 await checks('首见无相妖灵显示稀有、无相和战斗教学，撤离后不重复',async()=>{
  const raw=heritage(0)
  raw.quests[0]=2;raw.tutorial=true;raw.fast=true
  S.contract(raw,towns[0].want,3)
  await runFixture(raw)
  await act('track');await book(['meet','rare','neutral'])
  await act('fight');await book(['fight','cycle'])
  await act('run','escape')
  assert(!(await state()).type)
  await resume(3);await act('track')
  assert.equal((await state()).type,'meet')
  await act('fight');assert.equal((await state()).type,'')
  await act('run','escape')
 })
 await checks('点未开启的月门显示委托，完成前没有进入选项',async()=>{
  const g=start(0);g.met[0]=true
  await runFixture(g);await act('log','journal:1')
  const id=await page.locator('#panel [data-do^="go:0-portal-"]').first().getAttribute('data-do')
  await act(id);const q=await state()
  assert.match(q.contents,/委托/);assert.equal(await page.locator('#panel [data-do^="cross:"]').count(),0)
  await act('route:side:go');assert.equal((await state()).type,'npc')
  await act('accept','~','track');assert.equal((await state()).entity,3)
  await act('~')
  await page.evaluate(()=>{const {m,S,render}=window.__night;S.contract(m.g,3,1);render()})
  await act('track');assert.equal((await state()).entity,towns[0].want)
  await act('lead:3');assert.equal((await state()).g.team[0],3)
  assert.match((await state()).contents,/当前首发 火系灯花鬼/)
 })
 for(const z of ids)await checks(towns[z].name+' · '+A.tasks[z][0]+' 的提示、撤销、重置、暂离、交付和重温',async()=>{
  const g=start(z),t=towns[z]
  g.met[z]=true;g.quests[z]=1;g.track='side';S.contract(g,t.want,t.hi)
  const stash=s=>[s.quests[z],s.money,s.lotus,s.stone,S.openPath(s)]
  const v=A.begin(z),actions=A.solution(z,v).map(i=>'aidTap:'+i)
  await runFixture(g);await act('track','errand')
  let q=await state()
  assert.equal(q.type,'aid',q.contents);assert(q.contents.includes(A.tasks[z][1]))
  assert.equal(await page.locator(select('aidFinish','#panel')).count(),0)
  assert(await page.locator(select('aidUndo','#panel')).isDisabled())
  await act('aidHint')
  assert.equal(await page.locator('#panel .advisory').getAttribute('data-do'),actions[0])
  await shot('errand-'+(z+1))
  await act(actions[0],'aidUndo',actions[0],'aidReset')
  assert(await page.locator(select('aidUndo','#panel')).isDisabled())
  assert.equal(await page.locator('#panel .advisory').count(),0)
  if(z===5)await act('drums','aidTap:1')
  if(z===9)await act('aidTap:0')
  if(z===5||z===9)assert(await page.locator(select('aidUndo','#panel')).isDisabled())
  await act(actions[0],'~');q=await state()
  assert.equal(q.type,'npc');assert.deepEqual(stash(q.g),stash(g))
  await act('errand',...actions)
  assert.deepEqual(stash((await state()).g),stash(g))
  assert.equal(await page.locator('#panel [data-do^="aidTap:"]:enabled').count(),0)
  await act('aidFinish');q=await state()
  assert.equal(q.type,'storyline');assert.equal(q.story,'thanks')
  assert.deepEqual(stash(q.g),[2,g.money+80+9*z,g.lotus+2,g.stone+1,true])
  await act('~','~');assert.equal((await state()).cue.type,'portal')
  await act('log','journal:1')
  const id=S.sceneEntities(g).find(e=>e.type==='npc').id
  await act('go:'+id,'remind',...actions,'aidFinish')
  const after=await state()
  assert.equal(after.type,'npc');assert.deepEqual(stash(after.g),stash(q.g))
  assert.deepEqual(after.g.pets,g.pets)
  await act('~')
 })
}finally{
 stats.errors=errors;await browser.close()
 const result=stats.tests.filter(x=>x.result==='通过').length
 fs.mkdirSync('qa/reports',{recursive:true})
 fs.writeFileSync('qa/reports/journey.json',JSON.stringify(stats,null,2))
 const summary=['# 百怪夜渡 · 引导、秘境与旧档复查','',
 '独立复测 '+result+' / '+stats.tests.length+' 组通过。浏览器脚本错误 '+errors.length+' 条。共校验 '+stats.guides+' 个任务状态、'+stats.restores+' 次存档往返、'+stats.lessons+' 条手册入口。','',
 '## 覆盖结果','',
 '| 检查项 | 结果 |','| --- | --- |',...stats.tests.map(x=>'| '+x.name+' | '+x.result+' |'),'',
 '## 委托解法','',
 '从初始状态出发逐层枚举所有合法选择。包含已完成局面，共 '+stats.boards+' 个。对每个局面重新计算提示，按给出的每一步验证直到达成目标。','',
 '| 委托 | 可达局面 | 初始最少步数 |','| --- | ---: | ---: |',...stats.errands.map(x=>'| '+x.name+' | '+x.boards+' | '+x.shortest+' |'),'',
 '## 范围和方法','',
 '状态层直接调用正式函数，每次复核当前任务能否找到对应实体。旧档从两代数据结构构造，包含旧地图坐标、已收录妖灵和已到访的秘境。未读写玩家自己的浏览器数据。','',
 '交互层在离线 Chromium '+stats.browser+' 的独立配置内运行，共 '+stats.turns+' 次鼠标操作，画面为 1280 × 720，使用 '+(stats.gpu?'WebGL':'二维兼容')+' 渲染。中后期关卡使用预设进度。白泽的结契在测试中直接授予，以隔离落符概率对追踪检查的影响。此项检验覆盖状态和操作，不评价通关节奏。','',
 '本轮复查针对旧档追踪无相、跨境任务误导、回看故事台词变化三个问题。修正后应分别引导至委托、保留外地追踪，并按当时是否已取得船铃播放对应对白。','',
 '运行 `node qa/journey-review.mjs`，开发脚本 SHA-256 前 16 位为 `'+stats.browserJS+'`。详细结果见[原始记录](journey.json)。','']
 fs.writeFileSync('qa/reports/journey.md',summary.join('\n'))
 console.log(result+'/'+stats.tests.length,stats.guides,stats.restores,stats.lessons,stats.turns,errors)
 if(stats.failures.length||errors.length)process.exitCode=1
}

