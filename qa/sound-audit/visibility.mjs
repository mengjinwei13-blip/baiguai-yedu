// Quantify coverage of the fighting sprite by solid battle HUD panels.
// Real offscreen game Canvas, 1/3 alpha-mask sample and actual HUD rectangles.
// Does not treat lettering, effects or transparent glow as opaque panels.
import fs from 'node:fs'
import assert from 'node:assert/strict'
import {createHash} from 'node:crypto'
import {launch} from '../browser.mjs'
import {species} from '../../src/lore.js'
const folder='qa/sound-audit/visibility'
const game=createHash('sha256').update(fs.readFileSync('game/lib/play.js')).digest('hex').slice(0,16)
const {browser,page,shot,wait,errors}=await launch({folder})
const picks=[...species.filter(d=>d.id!==0),...[10,55,60,45,50].map(id=>({...species[id],trial:true}))]
const results=[]
const stamp={media:createHash('sha256').update(fs.readFileSync('game/lib/media.js')).digest('hex').slice(0,16),css:createHash('sha256').update(fs.readFileSync('game/lib/ui.css')).digest('hex').slice(0,16)}
const auditFractions={49:18/34,15:18/34,61:19/34,60:14/34,45:21/34,10:18/34,55:17/34,50:17/34}
try{
 await page.evaluate(async()=>{
  const {S,m,arrive}=window.__night,g=S.blank(1)
  g.tutorial=false;g.flags.intro=true;g.audio=false;g.music=false
  S.contract(g,0,22)
  await arrive(g,1)
  const ctx=m.painter.cpu
  const put=m.painter.put.bind(m.painter),draw=ctx.drawImage.bind(ctx),frame=m.painter.battleFrame.bind(m.painter)
  m.painter.battleFrame=function(t,s){
    if(window.__freeze){
     if(m.event)m.event.start=performance.now()-m.event.ms*window.__fraction
     return frame(0,s)
    }
    return frame(t,s)
  }
  const c=document.createElement('canvas')
  c.width=480;c.height=270
  const q=c.getContext('2d',{willReadFrequently:true})
  function measure(r){
   q.resetTransform();q.clearRect(0,0,c.width,c.height)
   const {img,x,y,w,h,a}=r
   let r1=w<0?-1:1
   q.scale(1/3,1/3)
   q.translate(x,y);q.rotate(a||0);q.scale(r1,1)
   q.drawImage(img,-Math.abs(w)/2,-h/2,Math.abs(w),h)
   let area=0,blocked=0
   const mask=q.getImageData(0,0,c.width,c.height).data
   for(let y=0;y<270;y++)for(let x=0;x<480;x++){
    const alpha=mask[(y*480+x)*4+3]
    if(alpha<160)continue
    area++;if(hudMask[y*480+x])blocked++
   }
   return {area,blocked,ratio:area?Math.round(blocked/area*10000)/100:0}
  }
  let key='';const hudMask=new Uint8Array(480*270)
  window.__mask=()=>{
   hudMask.fill(0)
   for(const node of document.querySelectorAll('.fighter,.intent,.order,.round,.commands')){
    const rect=node.getBoundingClientRect()
    for(let y=Math.ceil(rect.top/3);y<rect.bottom/3;y++)for(let x=Math.ceil(rect.left/3);x<rect.right/3;x++)hudMask[y*480+x]=1
   }
  }
  let rt
  m.painter.put=function(name,x,y,w,h,opacity=1,a,...rest){
    if(!window.__blind)return put(name,x,y,w,h,opacity,a,...rest)
    if(name.startsWith(key)&&opacity>.70){
     rt={x,y,w,h,a,key:name}
     put(name,x,y,w,h,opacity,a,...rest)
    }
  }
  ctx.drawImage=function(img,...a){
    if(!window.__blind)return draw(img,...a)
    if(rt)rt.img=img
  }
  window.__draw=async(id,index,foe,trial)=>{
   const {m,C,S,open,act,render}=window.__night,g=m.g
   window.__freeze=false
   m.b=null;m.shown=null;m.stack=[];m.event=null;m.busy=false
   g.ending=!!trial
   if(trial)g.pets[0]=C.makePet(0,36)
   render()
   if(trial)open('challenge',null,{entity:S.trials.find(q=>q.mon===id)})
   else open('meet',null,{entity:{type:'wild',mon:id,lv:22,id:'0-wild-1',title:foe}})
   await act('fight');m.b.next='sig';m.shown.next='sig'
   const list=C.perform(structuredClone(m.b),{type:'skill',key:'sig'})
   const ev=list.find(q=>q.actor===1)
   if(!ev)throw Error('No animation '+id)
   await new Promise(done=>setTimeout(done,118))
   window.__freeze=true
   m.busy=true;m.event={...ev,ms:1500,start:0,landed:false};window.__fraction=index||0
   render(false)
   if(index!=null)return
   window.__mask()
   key='mot'+String(id).padStart(2,'0')+'s0'
   window.__blind=true
   const rows=[]
   try{
    for(let i=0;i<=30;i++){
     rt=null;window.__fraction=(i+1)/34
     m.painter.battleFrame(0,m)
     if(rt?.img)rows.push({fraction:window.__fraction,key:rt.key,...measure(rt)})
    }
   }finally{window.__blind=false}
   return rows
  }
 })
 for(const d of picks){
  let rows=await page.evaluate(([id,n,t])=>__draw(id,null,n,t),[d.id,d.name,!!d.trial])
  if(rows.length<31)rows=await page.evaluate(([id,n,t])=>__draw(id,null,n,t),[d.id,d.name,!!d.trial])
  if(!rows.length){results.push({id:d.id,name:d.name,missing:true});continue}
  const worst=rows.sort((a,b)=>b.ratio-a.ratio)[0]
  const avg=rows.reduce((sum,item)=>sum+item.ratio,0)/rows.length
  results.push({id:d.id,name:d.name,trial:!!d.trial,skill:d.sig,count:rows.length,max:worst.ratio,avg:+avg.toFixed(2),frac:worst.fraction,key:worst.key})
 }
 results.sort((a,b)=>b.max-a.max)
 console.table(results.slice(0,10))
 for(const item of results.filter(n=>[49,15,61].includes(n.id)||n.trial)){
  if(item.missing)continue
  await page.evaluate(([id,frac,n,t])=>__draw(id,frac,n,t),[item.id,auditFractions[item.id]||item.frac,item.name,item.trial])
  await shot((item.trial?'trial-':'enemy-')+item.id,230)
 }
 assert.deepEqual(errors,[])
 if(!process.argv.includes('--draft'))assert.deepEqual(results.filter(q=>q.missing||q.count<31),[])
}finally{
 fs.writeFileSync('qa/sound-audit/visibility.json',JSON.stringify({game,...stamp,results,errors},null,2))
 await browser.close()
}
