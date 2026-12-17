// Run from project root: node qa/visualReview/scope.mjs
// Inspect the debug build's real UI and hit targets with synthetic unlocked states.
import {launch} from '../browser.mjs'
import {lessons,triggers} from '../../src/lessons.js'
import {towns,species,secrets} from '../../src/lore.js'
import {reset} from '../../src/board.js'
import * as Err from '../../src/errands.js'
import {script} from '../../src/chronicle.js'
import {createHash} from 'node:crypto'
import fs from 'node:fs'
const hashes=Object.fromEntries(['play.js','ui.css','media.js'].map(f=>[f,createHash('sha256').update(fs.readFileSync('game/lib/'+f)).digest('hex').slice(0,12)]))
const folder='qa/visualReview/inspect-'+hashes['play.js']+'-'+hashes['ui.css']
const {browser,page,shot,click,right,wait,errors}=await launch({width:1440,height:810,folder})
const report={hashes,chrome:browser.version(),errors,layout:[],captures:[]}
const save=()=>fs.writeFileSync(folder+'/scope.json',JSON.stringify(report,null,2))
try{
 const tasks=towns.map(({id:z})=>{
  const seq=[Err.begin(z)]
  for(let i of Err.solution(z,seq[0]))seq.push(Err.step(z,seq.at(-1),i))
  return seq
 })
 const fixture={tasks,towns,species,secrets,lessons,triggers,boards:towns.map((_,z)=>reset(z)),stories:towns.map((_,z)=>['arrival','memory','thanks'].map(kind=>script({clear:towns.map(()=>true),withBell:towns.map(()=>false)},kind,z)))}
 await page.evaluate(async()=>{
  const {arrive,S,C}=window.__night
  const g=S.blank(1)
  for(let i=0;i<g.pets.length;i++){
   S.contract(g,i,36)
   const q=g.pets[i];q.star=3;q.awake=true;q.bond=152;q.hp=C.stats(q).max;q.kit=['hit','sig','blast','nova']
  }
  for(const k of ['met','entered','clear','tales'])g[k].fill(true)
  g.log=Array.from({length:16},(_,i)=>'完成委托 · '+(i%2?'驼队领路人':'提灯小童')+'为你打开了残垣宫的月门')
  Object.assign(g,{team:[62,61,63],wins:70,money:50236,seal:80,stone:83,lotus:40,pots:20,tutorial:false,watched:true,ending:true,flags:{start:true,intro:true}})
  await arrive(g,1)
 })
 // Force brush fonts to load before DOM geometry sampling. No animation changes in screenshots.
 await page.evaluate(()=>document.fonts.ready)
 const style=await page.addStyleTag({content:'*{animation:none!important;transition:none!important}'})
 for(const [width,height] of [[960,540],[1280,720],[1920,820]]){
  await page.setViewportSize({width,height})
  await page.waitForFunction(([w,h])=>{
   const r=document.querySelector('#stage').getBoundingClientRect()
   return innerWidth===w&&innerHeight===h&&Math.abs(r.width-Math.min(w,h*16/9))<1
  },[width,height])
  await wait(84)
  const result=await page.evaluate(data=>{
   const {towns,lessons,triggers,species,secrets,boards,stories}=data
   const {m,S,C,UI,render,open}=window.__night
   const g=m.g,stats={width:innerWidth,height:innerHeight,checks:0,buttons:0,active:0,errors:[],warnings:[],wrapped:[],badgeChecked:0}
   const rect=n=>n.getBoundingClientRect(),stage=rect(document.querySelector('#stage')),px=stage.width/1440
   stats.stage=[stage.left,stage.top,stage.width,stage.height]
   const box=n=>[n.left-stage.left,n.top-stage.top,n.width,n.height].map(v=>Math.round(v/px))
   const outside=(r,b)=>r.left<b.left-1||r.top<b.top-1||r.right>b.right+1||r.bottom>b.bottom+1
   const extract=el=>el.dataset.do||el.getAttribute('class')||el.tagName
   const check=(label,scope='#panel')=>{
    stats.checks++
    const pane=document.querySelector(scope),sheet=pane.querySelector('.box'),sheetRect=sheet?rect(sheet):stage
    if(outside(sheetRect,stage))stats.errors.push({label,reason:'page',rect:box(sheetRect)})
    const nodes=pane.querySelectorAll('button,.folioA>*,.folioB>*,.secretSheet,.secretTrail,.secretArt,.localFauna,.pathDesc,.seek,.trailItem small,.lessons,.firstNotes,.noteGrid,.demoMoves,.mapnotes,.fighter,.commands,.round,.battleInfo,.intent,.order,.life,.actionBar,.energy,.scripted,.caption,.nameRow,.hp,.vow,.dialogue,.history,.quests,.initialBag,.lesson,.growth,.kit,.stats,.preview,.grid,.el,.aidBoard,.aidGroup,.commission,.assistMessage,.aidPal,.poem')
    for(const n of pane.querySelectorAll('.demoMove b,.demoMove small,.move b,.energy small,.energy>i,.actor small,.localPet small')){
     const range=document.createRange();range.selectNodeContents(n)
     const lines=[...range.getClientRects()].filter(r=>r.width>0)
     if(new Set(lines.map(r=>Math.round(r.top))).size>1)stats.wrapped.push([label,n.textContent])
    }
    for(const el of nodes){
     let r=rect(el)
     if(!r.width||!r.height)continue
     const btn=el.tagName==='BUTTON'
     const item=extract(el),why=[]
     if(outside(r,sheetRect)&&!el.matches('.caption,.scripted'))why.push('container')
     if(outside(r,stage))why.push('screen')
     if(btn){
      stats.buttons++
      if(!el.disabled)stats.active++
      const hit=document.elementFromPoint(r.x+r.width*.5,r.y+r.height*.5)?.closest('button')
      if(!el.disabled&&hit!==el)why.push('covered by '+hit?.dataset.do)
     }
     if(why.length)stats.errors.push({label,item,why,rect:box(r),sheet:box(sheetRect)})
     if(el.matches('.formPreview')){
      const badge=el.querySelector('small')
      if(badge&&outside(rect(badge),rect(el.closest('.folioA'))))stats.errors.push({label,item,why:['badge-outside-column']})
      stats.badgeChecked++;continue
     }
     if(el.clientHeight>1&&el.clientWidth>1&&!el.matches('.zone,.map,.mapnotes,.folioA .medal,.actor')){
      let dh=el.scrollHeight-el.clientHeight,dw=el.scrollWidth-el.clientWidth
      if(dh>4||dw>3)stats.warnings.push({label,item,overflow:[dw,dh],rect:box(r),text:el.textContent.slice(0,36)})
     }
    }
   }
   const show=(label,type,arg,extra)=>{m.stack=[];open(type,arg,extra);check(label)}
   const replay=(label,p)=>{m.stack=[p];render(false);check(label)}
   const title=(n,extra={})=>show(n,n,null,extra)
   for(const k of ['intro','settings','bag','shop','inn','wardrobe','trials','team','treat','about','finish','ferry'])title(k)
   m.slots=[g,g,g]
   for(const k of ['new','load'])show('slots-'+k,'slots',k)
   for(let i=1;i<=3;i++)show('new'+i,'new',i)
   for(let i=0;i<6;i++)show('help'+i,'help',i)
   for(let i=0;i<Math.ceil(Object.keys(lessons).length/12);i++)show('handbook'+i,'handbook',null,{page:i})
   for(const k of Object.keys(lessons))show('intro-'+k,'lesson',k,{pages:[k]})
   for(const [k,pages]of Object.entries(triggers))show('group-'+k,'lesson',null,{pages,auto:true})
   show('rare lesson','lesson',null,{pages:['meet','rare','neutral','seal'],auto:true})
   for(const p of S.trials)show('trial'+p.id,'challenge',p.id,{entity:p})
   for(let i=0;i<Math.ceil(g.pets.length/12);i++)show('dex'+i,'dex',null,{page:i})
   for(const filter of [-2,-3,0,1,2,3,4,5])show('dex-filter'+filter,'dex',null,{filter})
   for(const d of species){
    const id=d.id,q=g.pets[id]
    show('pet'+id,'pet',id)
    show('forms'+id,'showForms',id);show('evolve'+id,'evolve',id,{star:3})
    show('kit'+id,'kit',id,{slot:2,page:0});show('kitB'+id,'kit',id,{slot:3,page:1})
    g.pets[id]=null;show('wild'+id,'pet',id);g.pets[id]=q
    const spell=C.moves(q).sig
    show('rehearse'+id,'rehearsal',id,{spell,slow:false})
   }
   for(const t of towns){
    const z=t.id,prefix='z'+z+'-',u=secrets[z]
    g.z=z;g.inner=false;g.clear[z]=false;g.visited[z]=false
    g.ending=false;g.watched=false;g.quests[z]=0;g.wish[z]=0;g.tokens[z]=0;g.track='main';g.gone={}
    m.stack=[];render();check(prefix+'roadHUD','#hud')
    const boss=m.entities.find(e=>e.type==='boss')
    show(prefix+'keeper','meet',null,{entity:boss})
    show(prefix+'keeperInfo','keeper',null,{entity:boss})
    for(const p of stories[z])for(let step=0;step<p.lines.length;step++)replay(prefix+p.kind+step,{...p,step})
    show(prefix+'locked','passage',0)
    show(prefix+'map','map',z);show(prefix+'clue','clue')
    show(prefix+'shrine','shrine',null,{order:[]})
    const past=boards[z]
    for(let j=0;j<data.tasks[z].length;j++){
     const steps=data.tasks[z].slice(0,j+1)
     show(prefix+'errand-'+j,'aid',z,{steps,replay:false,hint:null,say:''})
     if(j===0)show(prefix+'revisit','aid',z,{steps,replay:true,hint:1,say:'试试发光的位置。'})
    }
    show(prefix+'board','board',z,{past})
    show(prefix+'solved','board',z,{past,first:true,solved:true,steps:12})
    for(let k=0;k<3;k++){
     g.quests[z]=k
     show(prefix+'npc'+k,'npc')
     show(prefix+'track'+k,'log',0)
    }
    for(let pg=0;pg<6;pg++)show(prefix+'journal'+pg,'log',pg)
    show(prefix+'pass','passage',0);show(prefix+'unlocked','unlocked')
    S.cross(g,0);m.stack=[];render();check(prefix+'secretHUD','#hud')
    show(prefix+'innerGate','passage',1);show(prefix+'incomplete','story')
    for(let pg=0;pg<6;pg++)show(prefix+'innerLog'+pg,'log',pg)
    for(const e of m.entities.filter(e=>e.type==='light'))S.collect(g,e)
    show(prefix+'ready','story')
    for(const choice of [1,2]){
     S.wish(g,choice);m.stack=[];render()
     show(prefix+'echo'+choice,'echo',choice,{first:choice===1});show(prefix+'vow'+choice,'story')
     show(prefix+'journal-after'+choice,'log',4)
    }
    for(const e of m.entities.filter(e=>e.type==='wild'))show(prefix+'wild-'+e.mon,'meet',null,{entity:e})
    g.inner=false;g.clear[z]=true
   }
   m.stack=[];g.ending=true;g.watched=true;render()
   for(const d of species){
    const q=g.pets[d.id],b=C.createDuel([q,...g.team.filter(n=>n!==q.id).slice(0,2).map(i=>g.pets[i])],d.zone,towns[d.zone].boss)
    b.party[0].mp=4;b.party[0].shield=51;b.party[0].fx={grip:1,flame:1,daze:1,cut:1}
    m.b=m.shown=b;m.ticker='太虚鲸 · 万灵归一 −245　·　应龙 · 翼雨破 −145 破甲　·　太虚鲸 灼烧 −12'
    m.stack=[];render(false);check('duel'+d.id,'#hud')
    show('swap'+d.id,'swap');show('inspect'+d.id,'inspect',0);show('rivals'+d.id,'rivals')
    const w=C.createBattle([q],C.makePet(62,34),{seal:80,pots:20})
    w.party[0].mp=4;m.b=m.shown=w;m.stack=[];render(false);check('field'+d.id,'#hud')
   }
   m.b=m.shown=null;m.stack=[];g.z=0;render()
   return stats
  },fixture)
  report.layout.push(result)
  console.log(width,result.checks,result.buttons,result.errors.length,result.warnings.length,result.wrapped.length,JSON.stringify(result.errors.slice(0,3)),JSON.stringify(result.warnings.slice(0,3)));save()
 }
 await style.evaluate(e=>e.remove())
 await page.setViewportSize({width:1440,height:810})

 const capture=async (name,delay=270)=>{await shot(name,delay);report.captures.push(name)}
 const show=async (name,type,arg,data)=>{await page.evaluate(([type,arg,data])=>{let {m,open}=window.__night;m.stack=[];open(type,arg,data)},[type,arg,data]);await capture(name)}
 await show('guide','handbook',0,{page:1})
 await show('handbook-all','lesson',null,{pages:triggers.bag,auto:true})
 await show('hero-primer','intro')
 await show('settings','settings')
 await show('full-dex','dex')
 await show('filtered','dex',null,{filter:5})
 await show('reading','pet',62)
 await show('companion','team')
 await show('map','map',0)
 await show('neutral-map','map',9)
 await show('tasks','log',0)
 await show('history','log',3)
 await show('all-memory','log',5)
 await show('secret-page','log',4)
 await show('found','echo',1,{first:true})
 await show('pickups','log',1)
 await show('journal','log',2)
 await show('change-kit','kit',62,{slot:1})
 await show('star','showForms',4)
 await show('river','showForms',51)
 await show('crown','showForms',63)
 await show('first-read','pet',62)
 await click('demo:62:sig');await wait(50);await click('slomo');await capture('listen',945)
 await click('demo:62:nova');await capture('long-spell',1170)
 await right();await right()
 await page.evaluate(()=>{let {m,S,C,render}=window.__night
  m.b=m.shown=C.createBattle(S.roster(m.g),C.makePet(63,32),{seal:m.g.seal,pots:m.g.pots})
  m.b.party[0].mp=4;m.b.party[0].shield=51;m.b.party[0].fx={grip:1,flame:1,daze:1,cut:1}
  m.ticker='太虚鲸 · 万灵归一 −245　·　应龙 · 翼雨破 −145 破甲　·　太虚鲸 灼烧 −12'
  m.stack=[];render()
 })
 await capture('status')
 await click('swap');await capture('swap')
 await right()
 await right()
 report.tasks=[]
 for(const {id:z,name} of towns){
  await page.evaluate(z=>{let {m,open,render}=window.__night;m.stack=[];m.b=m.shown=null;m.g.z=z;m.g.quests[z]=1;render();open('npc')},z)
  await wait(220);await click('errand');await wait(260)
  await capture('task'+z,90)
  const steps=Err.solution(z,Err.begin(z))
  await click('aidHint')
  const instruction=await page.locator('.aidTile.advisory').first().getAttribute('data-do')
  if(instruction!=='aidTap:'+steps[0])throw Error('hint '+z)
  await click(instruction);await click('aidUndo')
  for(let i of steps)await click('aidTap:'+i)
  await page.waitForSelector('[data-do="aidFinish"]')
  await capture('completed'+z,270)
  report.tasks.push({z,name,steps,hint:instruction})
  await click('aidFinish')
  if(!(await page.evaluate(z=>window.__night.m.g.quests[z]===2,z)))throw Error('commit '+z)
  await right();await right();save()
 }
 if(errors.length||report.layout.some(d=>d.errors.length))process.exitCode=1
 console.log(folder,errors)
} catch(e){report.failure=String(e.stack);console.error(e);process.exitCode=1}finally{save();await browser.close()}
