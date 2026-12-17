// Offline repeat-play test for scene disposal, rotating the entire bestiary.
import assert from 'node:assert/strict'
import fs from 'node:fs'
import {createHash} from 'node:crypto'
import {launch} from './browser.mjs'
const gpu=process.argv.includes('--gpu'),mode=gpu?'webgl':'canvas'
const saved=JSON.parse(fs.readFileSync('qa/tour/complete.json'))
const {browser,page,context,errors}=await launch({gpu,folder:'qa/stress',width:1280,height:720})
const cdp=await context.newCDPSession(page)
const samples=[]
const capture=async phase=>{
 await page.evaluate(async()=>{
  const {m}=window.__night
  m.ready=false
  await document.fonts.ready
  await Promise.all(Array.from(document.images,img=>img.decode().catch(()=>{})))
  await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))
 })
 await cdp.send('HeapProfiler.collectGarbage')
 await page.waitForTimeout(180)
 await cdp.send('HeapProfiler.collectGarbage')
 const {usedSize,embedderHeapUsedSize,backingStorageSize}=await cdp.send('Runtime.getHeapUsage')
 const dom=await cdp.send('Memory.getDOMCounters')
 const draw=await page.evaluate(()=>{
  const {m}=window.__night
  const pinned=m.painter.list.filter(o=>!o.visible&&o.material.map).length
  m.ready=true
  return {pinned,visibleNodes:document.querySelectorAll('*').length,remaining:Object.keys(window.paintings).length,textures:m.painter.gpu?.info.memory.textures||0,draws:m.painter.gpu?.info.render.calls||0,display:m.painter.gpu?'webgl':'canvas',canvas:document.querySelectorAll('canvas').length}
 })
 const mb=b=>Math.round(b/10485.76)/100
 const row={phase,heap:mb(usedSize),embedder:mb(embedderHeapUsedSize||0),external:mb(backingStorageSize||0),...dom,...draw}
 samples.push(row)
 fs.writeFileSync('qa/stress/'+mode+'-last.json',JSON.stringify(samples,null,2))
 assert.equal(draw.display,mode)
 assert.equal(draw.canvas,1)
 console.log(JSON.stringify(row))
}
try{
 await capture('title')
 const count=await page.evaluate(async save=>{
   const {S,arrive}=window.__night
   const g=S.readData(JSON.stringify(save));g.tutorial=false;g.audio=false
   await arrive(g,1)
   return S.owned(g).length
 },saved)
 assert.equal(count,64)
 await capture('journey')
 for(let round=1;round<=2;round++){
  for(let z=0;z<10;z++){
   await page.evaluate(async z=>{
    const {m,S,arrive}=window.__night
    let g=structuredClone(m.g)
    if(!S.travel(g,z))throw Error('travel '+z)
    await arrive(g,1)
    for(let x of [680,2230,4300,6510]){m.cx=Math.max(0,Math.min(S.worldWidth(g)-1440,x-676));g.x=x;g.y=S.center(x,z);m.painter.worldFrame(1,m)}
    g=structuredClone(g)
    if(!S.cross(g,0))throw Error('cross '+z)
    await arrive(g,1)
    for(let x of [680,2450,3610]){m.cx=Math.max(0,Math.min(S.worldWidth(g)-1440,x-676));g.x=x;g.y=S.center(x,z);m.painter.worldFrame(2,m)}
   },z)
  }
  await capture('maps'+round)
  for(let id=0;id<64;id++){
   await page.evaluate(async id=>{
    const {m,act,back}=window.__night
    await act('demo:'+id+':sig')
    for(let rank=0;rank<4;rank++){
     await act('demoStar:'+rank)
     const p=m.stack.at(-1)
     if(!p?.event||p.star!==rank)throw Error('no pose '+id+' '+rank)
     for(let t of [.22,.61]){p.event.start=performance.now()-t*p.event.ms;m.painter.battleFrame(2,p)}
    }
    back()
   },id)
  }
  await page.waitForTimeout(440)
  await capture('dex'+round)
 }
 const a=samples.find(q=>q.phase==='dex1'),b=samples.at(-1)
 assert.equal(a.remaining,b.remaining)
 assert(Math.abs(a.textures-b.textures)<6)
 assert(b.heap<a.heap+24)
 assert(b.nodes<a.nodes+35)
 assert.deepEqual(errors,[])
 const digest=f=>createHash('sha256').update(fs.readFileSync(f)).digest('hex').slice(0,16)
 fs.writeFileSync('qa/reports/stress-'+mode+'.json',JSON.stringify({samples,errors,game:digest('game/lib/play.js'),media:digest('game/lib/media.js'),renderer:mode,browser:browser.version()},null,2))
}finally{await browser.close()}
