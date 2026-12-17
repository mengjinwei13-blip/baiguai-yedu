import {chromium} from 'playwright-core'
import {chromePath,gameURL} from '../browser.mjs'
import assert from 'node:assert/strict'
import fs from 'node:fs'
const browser=await chromium.launch({executablePath:chromePath,args:['--mute-audio'],headless:true})
const page=await browser.newPage({viewport:{width:1440,height:920},offline:true})
const errors=[]
page.on('pageerror',e=>{errors.push(String(e));console.error(e)})
try{
 await page.goto(gameURL('qa/sound-audit/百怪夜渡·百声谱.html'))
 await page.screenshot({path:'qa/sound-audit/preview.jpg',quality:93,type:'jpeg'})
 await page.evaluate(()=>{
  const play=AudioBufferSourceNode.prototype.start
  globalThis.records=[]
  AudioBufferSourceNode.prototype.start=function(...a){
   const q=this.buffer?.getChannelData(0)
   let peak=0
   for(let v of q)peak=Math.max(peak,Math.abs(v))
   records.push({peak,name:document.getElementById('name').textContent,ms:this.buffer.duration*1000,img:document.getElementById('actor').alt})
   return play.apply(this,a)
  }
 })
 const all=page.locator('[data-track]')
 const count=await all.count()
 assert.equal(count,91)
 const tabs=[]
 for(const i of [1,2,3,4,0]){
  await page.locator('[data-group="'+i+'"]').click()
  tabs.push(await all.count())
 }
 assert.deepEqual(tabs,[64,27,33,6,91])
 await page.locator('[data-pair="0"]').click()
 await page.waitForFunction(()=>records.length===2)
 assert.deepEqual(await page.evaluate(()=>records.map(q=>q.name)),['泪成珠','漩涡印'])
 await page.mouse.click(660,300,{button:'right'})
 const mobile=[]
 for(let w of [1440,1170,1080,960,880,768,684,570,430,393,360]){
   await page.setViewportSize({width:w,height:850})
   mobile.push([w,await page.evaluate(()=>document.body.scrollWidth-innerWidth)])
   if(w===393)await page.screenshot({path:'qa/sound-audit/mobile.jpg',quality:90,type:'jpeg'})
 }
 await page.setViewportSize({width:1440,height:950})
 const data=await page.evaluate(async()=>{
  const out=[]
  for(const mode of [0,1,2]){
   document.querySelector('[data-mode="'+mode+'"]').click()
   await new Promise(r=>setTimeout(r,50))
   records.length=0
   for(const t of document.querySelectorAll('[data-track]')){
    t.click()
    await new Promise(r=>setTimeout(r,6))
    const photo=document.getElementById('actor')
    await photo.decode()
    if(!photo.naturalWidth)throw Error('Image '+photo.alt)
   }
   out.push(records.slice())
  }
  return out
 })
 for(let i=0;i<3;i++){
  assert.equal(data[i].length,91)
  assert(data[i].every(q=>q.peak<=.95&&q.peak>.2))
  assert.equal(new Set(data[i].map(v=>v.name)).size,91)
 }
 assert(data[0].every((q,i)=>q.ms>data[1][i].ms&&q.ms<data[2][i].ms))
 assert.deepEqual(errors,[])
 const results={browser:browser.version(),count,tabs,tests:data.map(q=>q.length),mobile,errors}
 fs.writeFileSync('qa/sound-audit/listen-test.json',JSON.stringify(results,null,2))
 console.log(results)
}finally{await browser.close()}
