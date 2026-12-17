import fs from 'node:fs'
import {launch} from './browser.mjs'
import assert from 'node:assert/strict'
import {species} from '../src/lore.js'
import {moves} from '../src/combat.js'
import {direction} from '../src/performance.js'
const gpu=process.argv.includes('--gpu')
const folder='qa/rehearsal-'+(gpu?'webgl':'canvas')
const {browser,page,shot,right,click,wait,errors}=await launch({folder,gpu})
try{
 await page.evaluate(async()=>{
  const {m,S,arrive}=window.__night,g=S.blank()
  g.tutorial=false;g.music=true;g.audio=true;g.flags.intro=true
  await arrive(g,1)
  globalThis.samples=[]
  const start=AudioBufferSourceNode.prototype.start
  AudioBufferSourceNode.prototype.start=function(...a){
   const q=this.buffer.getChannelData(0);let max=0,rms=0
   for(let x of q){max=Math.max(max,Math.abs(x));rms+=x*x}
   samples.push({ms:Math.round(this.buffer.duration*1000),max,rms:Math.sqrt(rms/q.length),rate:this.buffer.sampleRate})
   return start.apply(this,a)
  }
 })
 const snapshot=()=>page.evaluate(()=>{const g=structuredClone(window.__night.m.g);delete g.seconds;delete g.t;return g})
 const saved=await snapshot()
 await click('pet:0');await click('demo:0:sig')
 await shot('huan',330)
 await click('slomo')
 await shot('slow',860)
 await click('demo:0:bell');await shot('bell',580)
 await right();await right()
 await click('dex')
 await click('filter:5')
 await shot('neutral')
 await click('pet:63');await shot('whale')
 await click('demo:63:sig');await shot('sky',490)
 await click('slomo');await shot('slowWhale',1000)
 for(let i of [1,2,3,0,3]){
  await click('demoStar:'+i)
  await page.waitForFunction(i=>{const p=window.__night.m.stack.at(-1);return p.star===i&&p.shown.party[0].star===i&&p.slow&&p.event?.key==='sig'},i)
  if(i===3)await shot('starWhale',1010)
 }
 await click('demo:63:blast')
 assert.equal(await page.evaluate(()=>window.__night.m.stack.at(-1).star),3)
 await right();await right();await right()
 const known=new Set(),results=[]
 for(let d of species)for(let a of Object.values(moves(d))){
  if(known.has(a.name))continue
  known.add(a.name)
  const record=await page.evaluate(async([id,key])=>{
   const {m,act,back}=window.__night
   let n=samples.length
   await act('demo:'+id+':'+key)
   let p=m.stack.at(-1)
   const {name,ms,el}=p.event
   const frames=[]
   for(let u of [.12,.4,.58,.83]){
    p.event.start=performance.now()-ms*u
    m.painter.battleFrame(1+u,p)
   }
   back()
   return {id,key,name,ms,el,played:samples[n],count:samples.length-n}
  },[d.id,a.k])
  assert.equal(record.name,a.name)
  assert.equal(record.ms,direction({caster:d.id,name:a.name,key:a.k,rare:d.rare}).ms)
  assert.equal(record.count,1)
  assert(record.played.rms>.038&&record.played.max<.96)
  results.push(record)
 }
 assert.equal(known.size,91)
 await page.evaluate(async()=>{const {act,back}=window.__night;await act('toggle:audio');const n=samples.length;await act('demo:0:hit');back();if(n!==samples.length)throw Error('静音失败');await act('toggle:audio')})
 assert.deepEqual(await snapshot(),saved)
 assert.deepEqual(errors,[])
 let data={gpu:await page.evaluate(()=>!!window.__night.m.painter.gpu),browser:browser.version(),names:known.size,errors,results}
 assert.equal(data.gpu,gpu)
 fs.writeFileSync('qa/reports/rehearsal-'+(gpu?'webgl':'canvas')+'.json',JSON.stringify(data,null,2))
 console.log('PASS rehearsal',gpu,known.size)
}finally{await browser.close()}
