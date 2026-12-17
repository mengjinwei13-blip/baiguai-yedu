import assert from 'node:assert/strict'
import fs from 'node:fs'
import {createHash} from 'node:crypto'
import {moves,cycle} from '../src/combat.js'
import {species as D,elements as EL} from '../src/lore.js'
import {direction,gesture,spellScores} from '../src/performance.js'
import {vision} from '../src/vision.js'
import {playEffect} from '../src/effects.js'
import {synthesize} from '../src/voices.js'
import {motionKeys} from '../src/forms.js'
const hash=a=>createHash('sha256').update(a).digest('hex')
const report={spells:{},missing:[],samples:0,casts:0,picturedFrames:0,neutral:0,dupes:[],motion:0}
const kit=new Map(),signatures=new Set()
for(const d of D){
 for(const a of Object.values(moves(d))){
  let e={name:a.name,key:a.k,caster:d.id,el:a.el,power:a.mult,rare:d.rare,shape:d.shape,fx:a.fx}
  assert(spellScores.has(a.name),'missing '+a.name)
  if(a.k==='sig')signatures.add(a.name)
  if(!kit.has(a.name))kit.set(a.name,e)
  report.casts++
  const s=direction(e)
  assert.equal(s.name,a.name)
  if(d.rare&&a.k==='sig')assert(s.featured&&s.ms>=1000)
  for(let t=0;t<=40;t++){
   let f=gesture(s,t/40)
   assert(Object.values(f).every(x=>typeof x!=='number'||Number.isFinite(x)))
   assert(f.amount>=0&&f.amount<=1)
  }
 }
}
assert.equal(D.length,64);assert.equal(kit.size,91);assert.equal(signatures.size,64)
for(const a of EL.keys())for(const b of EL.keys()){
 const v=cycle(a,b)
 if(a===5||b===5)assert.equal(v,1)
 else assert.equal(v,(a+1)%5===b?1.45:(b+1)%5===a?.73:1)
 report.neutral++
}
const file=k=>'game/images/'+k+'.webp'
const spellAssets=new Set(),clips=new Set(),gestures=new Map(),effects=new Map()
for(const [name,e] of kit){
 const s=direction(e)
 const track=Array.from({length:41},(_,i)=>gesture(s,i/40))
 const gHash=hash(JSON.stringify(track)),sequence=[]
 if(gestures.has(gHash))report.dupes.push([name,gestures.get(gHash)])
 gestures.set(gHash,name)
 const stage={put(k,...q){assert(!q.some(v=>typeof v==='number'&&!Number.isFinite(v)),name);spellAssets.add(k);sequence.push([k,...q])},halo(...q){this.put('orb',...q)}}
 for(const actor of [0,1])for(const low of [false,true])for(let i=0;i<=30;i++){vision(stage,{...e,actor},i/30,s,low);playEffect(stage,{...e,actor},i/30,s,low)}
 if(s.featured){
  const marks=[]
  const probe={put(k,...args){if(args[4]>.02)marks.push(k)},halo(...args){this.put('orb',...args)}}
  for(let u of [.3,.6,.85])vision(probe,{...e,actor:0},u,s,false)
  assert(marks.some(k=>k!=='shadow'&&k!=='orb'),name+' 缺少专属背景演出')
 }
 const fHash=hash(JSON.stringify(sequence))
 if(effects.has(fHash))report.dupes.push([name,effects.get(fHash),'effect'])
 effects.set(fHash,name)
 const result={pose:s.pose,path:s.path,glyph:s.glyph,voice:s.voice,beat:s.beat,ms:s.ms,featured:s.featured,gesture:gHash.slice(0,12),effect:fHash.slice(0,12)}
 for(const [mode,factor] of [['standard',1],['fast',.39],['study',2]]){
  let ms=Math.round(s.ms*factor)
  let pcm=synthesize({...e,ms},24000,mode==='fast')
  let peak=0,rms=0
  for(let v of pcm){assert(Number.isFinite(v));peak=Math.max(peak,Math.abs(v));rms+=v*v}
  rms=Math.sqrt(rms/pcm.length)
  const sig=hash(pcm)
  assert(peak<=.95&&rms>.038&&pcm.length>=ms*24,JSON.stringify({name,peak,rms,ms,size:pcm.length}))
  assert(!clips.has(sig),'重复音频 '+name+' '+mode)
  clips.add(sig)
  report.samples++
  result[mode]={pcm:sig.slice(0,16),peak:+peak.toFixed(4),rms:+rms.toFixed(4)}
 }
 report.spells[name]=result
}
for(let k of spellAssets)assert(fs.existsSync(file(k)),'missing '+k)
const names=new Set()
for(let d of D)for(let s=0;s<4;s++){
 let forms=motionKeys(d.id,s,'all')
 assert(forms.length>10)
 const digests=new Set()
 for(let k of forms){
  assert(!names.has(k),k);names.add(k)
  if(!fs.existsSync(file(k))){report.missing.push(k);continue}
  let bytes=fs.readFileSync(file(k))
  assert.equal(bytes.toString('ascii',8,12),'WEBP')
  let sig=hash(bytes)
  if(digests.has(sig))report.dupes.push([k,'sprite'])
  digests.add(sig);report.picturedFrames++
 }
}
report.motion=names.size
report.summary={species:D.length,skills:kit.size,signatures:signatures.size,motion:gestures.size,effects:effects.size,pcm:clips.size,featured:[...kit.values()].filter(e=>direction(e).featured).length,files:report.picturedFrames,expected:names.size,missing:report.missing.length,dupes:report.dupes.length}
fs.mkdirSync('qa/reports',{recursive:true})
fs.writeFileSync('qa/reports/skills.json',JSON.stringify(report,null,2))
console.log(report.summary,report.dupes.slice(0,16))
if(!process.argv.includes('--draft'))assert.equal(report.missing.length,0)
assert.equal(gestures.size,kit.size);assert.equal(effects.size,kit.size)

