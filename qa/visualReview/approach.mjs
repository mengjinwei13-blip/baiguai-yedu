import {launch} from '../browser.mjs'
import {createHash} from 'node:crypto'
import fs from 'node:fs'
const hashes=Object.fromEntries(['play.js','ui.css','media.js'].map(f=>[f,createHash('sha256').update(fs.readFileSync('game/lib/'+f)).digest('hex').slice(0,12)]))
const folder='qa/visualReview/inspect-'+hashes['play.js']+'-'+hashes['ui.css']
const {browser,page,shot,click,right,wait,errors}=await launch({width:1280,height:720,folder})
const report={hashes,chrome:browser.version(),errors,samples:[],near:[]}
const save=()=>fs.writeFileSync(folder+'/approach.json',JSON.stringify(report,null,2))
const seed=async(z,inside,side=0)=>await page.evaluate(async([z,inside,side])=>{
 const {m,S,arrive}=window.__night,g=S.blank(1)
 g.z=z;g.entered.fill(true);g.quests.fill(2);g.wins=30;g.tutorial=false;g.flags.start=true;g.audio=false
 if(inside){
  S.cross(g,side)
  for(const e of S.sceneEntities(g).filter(x=>x.type==='light'))S.collect(g,e)
  S.wish(g,1)
 }
 g.x=side?S.worldWidth(g)-150:250;g.y=S.center(g.x,z)
 await arrive(g,1)
},[z,inside,side])
try{
 for(const z of [0,1,2,3,4,5,6,7,8,9]){
  for(const inside of [false,true]){
   await seed(z,inside)
   const samples=await page.evaluate(()=>{
    const {m,S,render,sync,follow,C}=window.__night,g=m.g
    const rows=[]
    for(const side of [0,1]){
     for(const id of m.entities.filter(e=>e.type==='wild').map(e=>e.id)){
      g.x=side?S.worldWidth(g)-150:250;g.y=S.center(g.x,g.z)
      sync();render();m.painter.worldFrame(0,m)
      const e=m.entities.find(e=>e.id===id)
      const known=e.rx!=null
      const x0=g.x
      follow(e)
      g.x=m.to.x;g.y=m.to.y;m.cx=C.clamp(g.x-677,0,S.worldWidth(g)-1440)
      m.painter.worldFrame(0,m)
      rows.push({z:g.z,inside:g.inner,side,id:e.id,mon:e.mon,known,dx:Math.round(g.x-e.rx),dy:Math.round(g.y-e.ry),goal:[Math.round(g.x),Math.round(g.y)],actual:[Math.round(e.rx),Math.round(e.ry)],start:Math.round(x0)})
     }
    }
    return rows
   })
   report.samples.push(...samples);save()
  }
 }
 report.near=report.samples.filter(x=>Math.abs(x.dx)<68&&Math.abs(x.dy)<82)
 console.log('candidates',report.near.length,report.samples.length,JSON.stringify(report.near.slice(0,4)))
 const controls=['0-wild-3081:0','0-in-wild-3228:0','0-in-wild-981:1','1-wild-2497:1','1-in-wild-608:1']
 report.controls=report.samples.filter(x=>controls.includes(x.id+':'+x.side))
 for(const r of [...new Set([...report.controls,...report.near.slice(0,4)])]){
  await seed(r.z,r.inside,r.side)
  await click('log');await click('journal:1');await click('go:'+r.id)
  await page.waitForFunction(()=>window.__night.m.stack.at(-1)?.type==='meet',null,{timeout:24000})
  await right();await shot('approach-'+r.id+'-'+r.side,200)
  r.after=await page.evaluate(id=>{
   const {m}=window.__night,g=m.g,e=m.entities.find(e=>e.id===id)
   return {hero:[g.x,g.y],foe:[e.rx,e.ry],pet:[m.petX,m.petY]}
  },r.id)
  save()
 }
 console.log(folder)
}catch(e){report.failure=String(e);console.error(e);process.exitCode=1}finally{save();await browser.close()}
