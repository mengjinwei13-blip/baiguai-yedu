// Capture successive frames from the game's own rehearsal stage offline.
// A deterministic clock allows the game to show identical animation timing on slow hosts.
import {launch} from './browser.mjs'
import {synthesize} from '../src/voices.js'
import {species,towns,secrets} from '../src/lore.js'
import {direction} from '../src/performance.js'
import fs from 'node:fs'
import path from 'node:path'
import {createHash} from 'node:crypto'
import {execFileSync} from 'node:child_process'
import assert from 'node:assert/strict'
const temp='qa/reel',out='实机截图/百怪夜渡-招式与无相.mp4',fps=30,sr=24000
const clips=[
 [0,0,0,0,'paw',false],[0,0,0,0,'bell',false],[0,0,0,3,'sig',true],
 [0,0,4,0,'sig',true],[0,1,51,3,'sig',true],
 [1,0,10,2,'sig',false],[8,0,45,3,'sig',true],[9,0,50,3,'sig',true],
 [0,1,61,0,'sig',true],[4,1,62,1,'sig',true],[9,1,63,0,'blast',true],[9,1,63,3,'sig',true]
]
fs.mkdirSync(temp,{recursive:true});fs.mkdirSync('实机截图',{recursive:true})
const {browser,page,errors,wait}=await launch({folder:temp})
const hash=f=>createHash('sha256').update(fs.readFileSync(f)).digest('hex')
const master=JSON.parse(fs.readFileSync('qa/tour/complete.json'))
assert.equal(master.pets.filter(Boolean).length,64)
const log={assets:Object.fromEntries(['ui.css','play.js','media.js'].map(n=>[n,hash('game/lib/'+n)])),clips:[]},audio=[]
let count=0
try{
 await page.addStyleTag({content:'*{transition:none!important} #notice,#hover,#curtain{visibility:hidden!important}'})
 await page.mouse.move(10,10)
 for(const [z,inside,id,star,key,slow] of clips){
  const ev=await page.evaluate(async({save,z,inside,id,star,key,slow})=>{
   const {m,S,arrive,act}=window.__night
   m.ready=true
   const g=S.readData(JSON.stringify(save));g.z=z;g.inner=!!inside;g.low=false;g.coat=0;g.audio=true;g.tutorial=false
   g.x=inside?1190+(z*121)%1770:1290+z*431;g.y=S.center(g.x,z)
   await arrive(g,1)
   await act('demo:'+id+':'+key)
   await act('demoStar:'+star)
   if(slow)await act('slomo')
   m.ready=false
   const p=m.stack.at(-1)
   if(!p.event||p.star!==star||p.shown.party[0].star!==star||p.spell.k!==key)throw Error('Rehearsal not ready')
   window.reel=structuredClone(p.event)
   await document.fonts.ready
   return window.reel
  },{save:master,z,inside,id,star,key,slow})
  const pre=11,frames=pre+Math.ceil(ev.ms*fps/1000)+14
  const wave=synthesize(ev,sr,false),stereo=new Float32Array(2*sr*frames/fps)
  assert(stereo.length>=2*(wave.length+sr*pre/fps))
  for(let i=0;i<wave.length;i++){
   const angle=(1-.36+Math.min(1,2*i/wave.length)*(ev.power>0?.66:.1))*Math.PI/4
   const k=2*(sr*pre/fps+i)
   stereo[k]=wave[i]*Math.cos(angle);stereo[k+1]=wave[i]*Math.sin(angle)
  }
  audio.push(Buffer.from(stereo.buffer))
  const entry={start:count/fps,ms:ev.ms,place:(inside?secrets:towns)[z].name,pet:species[id].name,star,move:ev.name,slow,beat:(count+pre)/fps+ev.ms*direction(ev).beat/1000,frames}
  log.clips.push(entry)
  console.log(count,entry.place,entry.pet,entry.move)
  for(let j=0;j<frames;j++){
   await page.evaluate(({t,elapsed})=>{
    const {m}=window.__night,p=m.stack.at(-1),e=window.reel
    p.event=elapsed<0||elapsed>e.ms?null:{...e,start:performance.now()-elapsed}
    m.painter.battleFrame(t,p)
   },{t:(count+3)/fps,elapsed:1000*(j-pre)/fps})
   const jpg=await page.screenshot({type:'jpeg',quality:96,timeout:21000})
   fs.writeFileSync(path.join(temp,String(count).padStart(5,'0')+'.jpg'),jpg)
   count++
  }
 }
 assert.deepEqual(errors,[])
}finally{await browser.close()}
fs.writeFileSync(temp+'/samples.f32',Buffer.concat(audio))
const ff=(bin,...args)=>execFileSync(bin,args,{encoding:'utf8',windowsHide:true,timeout:300000})
ff('ffmpeg','-hide_banner','-loglevel','error','-y','-framerate',''+fps,'-i',temp+'/%05d.jpg','-f','f32le','-ar',''+sr,'-ac','2','-i',temp+'/samples.f32','-frames:v',''+count,'-c:v','libx264','-preset','medium','-threads','4','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','192k','-movflags','+faststart','-metadata','title=百怪夜渡 · 招式与无相',out)
const streams=JSON.parse(ff('ffprobe','-v','error','-show_entries','stream=codec_name,duration,width,height,nb_frames','-of','json',out)).streams
assert.equal(+streams[0].nb_frames,count)
assert.equal(streams[0].width,1440);assert.equal(streams[0].height,810)
assert(Math.abs(+streams[1].duration-count/fps)<.09)
ff('ffmpeg','-loglevel','error','-i',out,'-f','null','-')
Object.assign(log,{fps,streams,hash:hash(out),bytes:fs.statSync(out).size})
fs.writeFileSync('qa/reports/showreel.json',JSON.stringify(log,null,2))
console.log('Verified',out,streams)
