// Deterministic arrival checks for ten roads, ten secret paths before and after wishing.
// Run node qa/visualReview/landmarks.mjs in the workspace root. No game file is modified.
import {launch} from '../browser.mjs'
import {createHash} from 'node:crypto'
import fs from 'node:fs'
const hashes=Object.fromEntries(['play.js','ui.css','media.js'].map(f=>[f,createHash('sha256').update(fs.readFileSync('game/lib/'+f)).digest('hex').slice(0,12)]))
const folder='qa/visualReview/inspect-'+hashes['play.js']+'-'+hashes['ui.css']
const {browser,page,shot,click,right,wait,errors}=await launch({width:1280,height:720,folder})
const report={hashes,chrome:browser.version(),errors,samples:[],near:[],blocked:[],controls:[]}
const save=()=>fs.writeFileSync(folder+'/landmarks.json',JSON.stringify(report,null,2))
const seed=async(z,mode,side=0)=>page.evaluate(async([z,mode,side])=>{
 const {m,S,arrive}=window.__night,g=S.blank(1)
 g.z=z;g.entered.fill(true);g.quests.fill(2);g.met.fill(true)
 g.wins=30;g.tutorial=false;g.flags.start=true;g.audio=false
 if(mode){
  S.cross(g,side)
  if(mode===2){
   for(const e of S.sceneEntities(g).filter(x=>x.type==='light'))S.collect(g,e)
   S.wish(g,1)
  }
 }
 g.x=side?S.worldWidth(g)-150:250;g.y=S.center(g.x,z)
 await arrive(g,1)
 document.querySelector('#notice').className=''
},[z,mode,side])
try {
 // Capture several ordinary mouse journeys before switching to a deterministic clock.
 for(const [z,mode,type,side,n]of [[0,0,'npc',1,0],[0,0,'ferry',0,0],[1,2,'story',1,0],[3,0,'well',0,1],[4,2,'portal',0,1],[9,0,'boss',0,0],[0,0,'rune',1,1],[8,0,'chest',0,1]]){
  await seed(z,mode,side)
  const id=await page.evaluate(([type,n])=>{
   const {m}=window.__night
   return m.entities.filter(e=>e.type===type)[n].id
  },[type,n])
  await click('log');await click('journal:1')
  await click('go:'+id)
  await page.waitForFunction(id=>{const {m}=window.__night;return !m.to&&(m.stack.length>0||!m.entities.some(e=>e.id===id))},id,{timeout:24000})
  if(await page.evaluate(()=>!!window.__night.m.stack.length))await right()
  await shot('visit-'+id,520)
  report.controls.push(await page.evaluate(id=>{
   const {m}=window.__night,g=m.g,e=m.entities.find(e=>e.id===id)
   return {id,stack:m.stack.map(k=>k.type),player:[g.x,g.y],focus:e?[e.x,e.y]:null,pet:[m.petX,m.petY]}
  },id));save()
 }
 console.log('journeys',report.controls.length)
 await page.evaluate(()=>{window.requestAnimationFrame=()=>1;window.qaNow=performance.now()+2000})
 await wait(120)
 for(let z=0;z<10;z++){
  for(const mode of [0,1,2]){
   await seed(z,mode)
   const result=await page.evaluate(mode=>{
    const {m,S,C,render,sync,follow,loop}=window.__night,g=m.g
    const rows=[],near=[],blocked=[]
    const test=(subject,x,y,w,h,facing)=>{
     for(const o of m.entities){
      const otherX=o.rx??o.x,otherY=o.ry??o.y
      if(Math.abs(x-otherX)>170)continue
      const dx=Math.round(x-otherX),dy=Math.round(y-otherY)
      const ow=o.w??o.width,oh=o.h??o.width
      // Center boxes intentionally exclude broad halos, shadow, hems and headdresses.
      const xo=Math.min(x+w*.5,otherX+ow*.35)-Math.max(x-w*.5,otherX-ow*.35)
      const yo=Math.min(y-6,otherY-7)-Math.max(y-h,otherY-oh*.94)
      const ratio=Math.round(100*Math.max(0,xo)*Math.max(0,yo)/Math.min(w*(h-6),ow*.7*(oh*.94-7)))
      if(ratio>=36)near.push({subject,other:o.id,dx,dy,ratio,...facing})
     }
    }
    const round=Math.round
    for(const side of [0,1]){
     g.x=side?S.worldWidth(g)-73:73;g.y=S.center(g.x,g.z)
     sync();render()
     const ids=m.entities.filter(e=>e.type!=='wild').map(e=>e.id)
     for(const id of ids){
      g.x=side?S.worldWidth(g)-73:73;g.y=S.center(g.x,g.z);m.cx=C.clamp(g.x-677,0,S.worldWidth(g)-1440)
      m.stack=[];m.to=null
      for(const e of m.entities)if(e.type==='wild')e.clock=e.x*.013+e.mon
      m.painter.lastWorld=0
      m.painter.worldFrame(0,m)
      const e=m.entities.find(e=>e.id===id)
      follow(e)
      const goal=m.to
      // Place the player at the exact computed stopping point. Allow 8 ticks
      // of the actual follower logic to settle, holding scenery at the sampled pose.
      m.to=null;m.face=goal.dir;g.x=goal.x;g.y=goal.y;m.cx=C.clamp(g.x-677,0,S.worldWidth(g)-1440)
      m.petX=g.x-m.face*114;m.petY=g.y+34
      const paint=m.painter.worldFrame
      m.painter.worldFrame=()=>{}
      for(let i=0;i<8;i++)loop(window.qaNow+=114)
      m.painter.worldFrame=paint;m.painter.lastWorld=0
      paint.call(m.painter,0,m)
      m.painter.worldFrame=()=>{};loop(window.qaNow+=114);m.painter.worldFrame=paint
      const info={id,mode,side}
      const left=[round(g.x),round(g.y)],right=[round(m.petX),round(m.petY)]
      rows.push({...info,target:[round(e.x),round(e.y)],hero:left,pet:right})
      test('hero',g.x,g.y,82,149,info)
      test('pet',m.petX,m.petY,68,65,info)
      for(const [tag,node]of[['body',e.node],['caption',e.node.firstElementChild]]){
       const r=node.getBoundingClientRect()
       if(!r.width||!r.height||node.hidden)continue
       const x=r.x+r.width*.5,y=r.y+r.height*.5
       const hit=document.elementFromPoint(x,y)?.closest('button')?.dataset?.do
       if(hit!=='go:'+id)blocked.push({...info,tag,hit,x:round(x),y:round(y)})
      }
     }
    }
    return {rows,near,blocked}
   },mode)
   report.samples.push(...result.rows);report.near.push(...result.near);report.blocked.push(...result.blocked)
  }
  console.log(z,report.samples.length,report.near.length,report.blocked.length);save()
 }
 console.log(folder,report.near.slice(0,4),report.blocked.slice(0,4))
}catch(e){report.failure=String(e.stack);console.error(e);process.exitCode=1}finally{save();await browser.close()}

