// Build an offline listening companion. Uses the exact game synthesizer
// with an isolated gain bus and no ambient music, room echo, or stereo panning.
import fs from 'node:fs'
import {build} from 'esbuild'
const pictures=Object.fromEntries(['sky0',...Array.from({length:64},(_,i)=>'m'+String(i).padStart(2,'0'))].map(k=>[k,'data:image/webp;base64,'+fs.readFileSync('game/images/'+k+'.webp').toString('base64')]))
const template=`<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>百怪夜渡 · 百声谱</title>
<style>
:root{color-scheme:dark;--ink:#061b27;--paper:#ffe6b2;--jade:#a6ebd4;--edge:#bfa77857;--blue:#133441;--fine:#a4c6c6;--font:"KaiTi","STKaiti","Noto Serif SC",serif}*{box-sizing:border-box}body{margin:0;background:#061a26;color:#ffeac3;font:16px/1.5 "Microsoft YaHei UI",sans-serif}main{width:min(1240px,94vw);margin:0 auto 2em}h1,h2,p{margin:0}h1,h2{font-family:var(--font);line-height:1.22}h1{font-size:54px;letter-spacing:.11em}h2{font-size:29px}header,section{position:relative}header{padding:3rem 0 1.4rem;color:var(--paper)}header p{color:var(--fine);margin-top:9px}.brand{display:flex;align-items:center;gap:20px}.brand strong{font-family:var(--font);font-size:20px;line-height:1.24;width:58px;display:block;color:#ffdcb0;background:#912e20;border:1px solid #fca56f;box-shadow:0 0 0 3px #8f2c1e;text-align:center;padding:.1em}button{font:inherit;color:inherit;background:#102f3c;border:1px solid var(--edge);cursor:pointer;border-radius:6px;transition:background .14s,border-color .14s}button:hover,button:focus-visible{background:#214855;border-color:var(--jade)}button:focus-visible{outline:2px solid #9ae6d5}button.on{background:#7a3421;border-color:#fcbd79;color:#ffe1a6}button:disabled{cursor:default;opacity:.4}b{font-weight:500}small{font-size:14px;color:var(--fine)}
.dock{position:sticky;top:0;z-index:4;background:var(--ink);box-shadow:0 14px 20px -13px #000b}.record{display:grid;grid-template-columns:155px 1fr 388px;align-items:center;gap:22px;padding:21px 25px;min-height:190px;border:1px solid #ab885b;background:linear-gradient(90deg,#0a3239b5,#062735f8 30%,#06212fef),url("${pictures.sky0}") center 48%/cover;border-radius:8px}#actor{width:100%;height:145px;object-fit:contain;filter:drop-shadow(2px 4px 5px #00141bc4)}#info{color:var(--jade);font-size:15px}#readout{font-size:16px;margin-top:8px}#wave{width:100%;height:62px;display:block;margin:8px 0 3px}#timing{font-size:13px;color:var(--fine);display:flex;justify-content:space-between}.controls{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.controls button{min-height:44px;padding:7px 12px;font-size:16px}.controls .play{grid-column:1/3;background:#096052;border-color:#6eb79c;letter-spacing:.07em}.controls .play:hover{background:#187260}.controls .vol{display:flex;align-items:center;gap:10px;grid-column:1/4;margin:2px 0 0}.vol input{width:100%;accent-color:#95dec6}.vol small{white-space:nowrap}.tabs{display:flex;justify-content:space-between;gap:8px;align-items:center;padding:14px 0}.tabs button{padding:8px 20px;font-size:16px}.tabs span{margin-left:auto;font-size:14px;color:var(--fine)}.tabs .pink{color:#d9c1ff}.tabs .on{color:#fee4b0}
.pairs{padding:20px 0 25px;display:flex;align-items:center;gap:12px;flex-wrap:wrap}.pairs h2{font-size:22px}.pairs button{padding:6px 16px;background:#031521;border-radius:30px}.pairs button:hover{border-color:#fdb875;background:#153848}.pairs small{padding-left:4px}.tracks{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:11px}.track{border-radius:6px;display:flex;align-items:center;gap:11px;padding:14px;text-align:left;min-height:83px}.track em{font:20px var(--font);display:grid;place-items:center;border:1px solid currentColor;border-radius:50%;width:44px;height:44px;flex-shrink:0}.track strong{font:bold 24px var(--font);display:block;margin-bottom:4px}.track small{display:block;white-space:nowrap;font-size:13px}.track.on small{color:#fbdebd}.track.on em{background:#061a26}.track i{font-size:13px;margin-left:auto;color:var(--jade)}#sideName{color:var(--paper)}footer{border-top:1px solid var(--edge);margin-top:34px;padding:16px 0 10px;color:var(--fine);font-size:14px}.subtle{color:#f4b16b}
@media(max-width:1120px){.tracks{grid-template-columns:repeat(4,minmax(0,1fr))}.record{grid-template-columns:116px 1fr 330px;gap:15px}.tabs button{padding:8px 13px}}
@media(max-width:920px){.tracks{grid-template-columns:repeat(3,minmax(0,1fr))}.record{grid-template-columns:1fr 320px}.record img,.tabs span{display:none}.tabs{justify-content:flex-start;flex-wrap:wrap}.dock{position:static}}
@media(max-width:680px){header{padding-top:1.6rem}h1{font-size:42px}.record{grid-template-columns:1fr;padding:16px}.controls{gap:8px}.tracks{grid-template-columns:repeat(2,minmax(0,1fr))}.track{padding:9px;gap:8px}.track em{font-size:17px;width:36px;height:36px}.track strong{font-size:22px}.track small{white-space:normal}.track i{display:none}.pairs{padding:8px 0 20px;gap:8px}.pairs button{padding:6px 9px}.tabs button{padding:6px 9px}.tabs{gap:6px}}
</style></head><body><main><header><div class="brand"><strong>百怪<br>夜渡</strong><h1>百声谱</h1></div><p>点招式听原声，或选一组对听。曲线上的金线标出命中时刻。</p></header>
<div class="dock"><section class="record"><img id="actor" alt=""><div><div id="info"></div><h2 id="name"></h2><canvas width="960" height="124" id="wave"></canvas><div id="timing"><span id="sideName"></span><span id="time"></span></div></div>
<div class="controls"><button id="play" class="play">▶　播放</button><button id="stop">停止</button><button data-mode="0">常速</button><button data-mode="1">快进</button><button data-mode="2">慢放</button><label class="vol"><small>音量</small><input id="volume" type="range" value="36" min="0" max="100" step="1" aria-label="音量"><small id="level">36%</small></label></div></section><div class="tabs" id="tabs"></div></div>
<section class="pairs"><h2>对听</h2><div id="pairs" style="display:contents"></div><small>先后播放两招，右键停播。</small></section>
<section class="tracks" id="tracks"></section><footer>收录 64 个专属和 27 个共用招式，按招式名归类。试听使用游戏内的合成音源，保留出招和命中的节奏，关闭场景音乐与混响。完整演出请在游戏的百怪录里查看。</footer></main>
<script>window.art=${JSON.stringify({...pictures,sky0:undefined})};</script><script>_CODE_</script></body></html>`

const client=`
import {species as D, elements, colors} from './src/lore.js'
import {moves} from './src/combat.js'
import {synthesize} from './src/voices.js'
import {direction} from './src/performance.js'
const names={water:'水滴',bamboo:'竹节',fire:'火星',drum:'鼓面',steel:'金刃',skin:'皮鼓',bell:'铃音',gong:'锣音',wind:'风声',flute:'笛音',glass:'琉璃'}
const $=id=>document.getElementById(id)
const by=new Map(),clips=new Map()
for(const d of D)for(const a of Object.values(moves(d))){
 if(by.has(a.name))continue
 const ev={name:a.name,key:a.k,caster:d.id,el:a.el,power:a.mult,rare:d.rare,shape:d.shape,fx:a.fx}
 const sc=direction(ev)
 by.set(a.name,{d,a,ev,sc,name:a.name,owner:a.k==='sig'?d.name:'共用招式',voice:names[sc.voice]})
}
const list=Array.from(by.values()).sort((a,b)=>Number(b.sc.featured)-Number(a.sc.featured)||Number(b.a.k==='sig')-Number(a.a.k==='sig')||a.d.id-b.d.id)
const tabs=[['全部',()=>true],['专属',a=>a.a.k==='sig'],['共用',a=>a.a.k!=='sig'],['稀有与压轴',a=>a.sc.featured],['无相伙伴',a=>a.d.id>60]]
const pairings=[['泪成珠','漩涡印'],['空桑回响','天游'],['涅槃炎','翼雨破'],['旱火','燎原'],['驰风','游圃']]
let active=by.get('天游'),tab=0,mode=0,ctx,bus,head,started,serial=0,raf=0,wave,timeout=0
const art=id=>'m'+String(id).padStart(2,'0')
const sample=q=>{
 const key=q.name+'|'+mode
 if(!clips.has(key)){
  const ms=Math.round(q.sc.ms*[1,.39,2][mode])
  const pcm=synthesize({...q.ev,ms},24000,mode===1)
  const peak=Array.from({length:480},(_,i)=>{
   let v=0
   for(let j=Math.floor(i*pcm.length/480);j<(i+1)*pcm.length/480;j++)v=Math.max(v,Math.abs(pcm[j]))
   return v
  })
  if(clips.size>45)clips.delete(clips.keys().next().value)
  clips.set(key,{pcm,ms,peak,beat:ms*q.sc.beat})
 }
 return clips.get(key)
}
function bar(ratio){
 const c=$('wave').getContext('2d')
 c.clearRect(0,0,960,124)
 c.fillStyle='#548187';c.fillRect(0,61,960,2)
 wave.peak.forEach((q,i)=>{
   c.fillStyle=i<480*ratio?'#fff0c3':'#78dcc3'
   c.fillRect(i*2,62-62*q,1.5,124*q)
 })
 const x=wave.beat*24/wave.pcm.length*960
 c.fillStyle='#ffbe62';c.fillRect(x,3,3,118);c.fillRect(x-4,3,11,5)
 if(ratio>0){c.fillStyle='#fff2de';c.fillRect(960*ratio,3,2,118)}
}
function draw(q,index=''){
 active=q;wave=sample(q)
 $('actor').src=artMap(q.d.id)
 $('actor').alt=q.d.name
 $('info').textContent=index+q.owner+'　·　'+q.voice
 $('name').textContent=q.name
 $('time').textContent='命中 '+Math.round(wave.beat)+' 毫秒'
 $('sideName').textContent='音长 '+(wave.pcm.length/24000).toFixed(2)+' 秒'
 for(const el of document.querySelectorAll('[data-track]'))el.classList.toggle('on',el.dataset.track===q.name)
 for(const el of document.querySelectorAll('[data-mode]'))el.classList.toggle('on',+el.dataset.mode===mode)
 bar(0)
}
function artMap(id){return window.art[art(id)]||window.art.m00}
function listing(){
 const rows=list.filter(tabs[tab][1])
 $('tabs').innerHTML=tabs.map(([title],i)=>'<button data-group="'+i+'" class="'+(i===tab?'on':i===4?'pink':'')+'">'+title+'</button>').join('')+'<span>共 '+rows.length+' 招</span>'
 $('tracks').innerHTML=rows.map(q=>'<button class="track '+(active===q?'on':'')+'" data-track="'+q.name+'"><em style="color:'+(colors[q.a.el]||'#ffe3b0')+'">'+(elements[q.a.el]||'无')+'</em><div><strong>'+q.name+'</strong><small>'+q.owner+' · '+q.voice+'</small></div><i>▶</i></button>').join('')
}
function stop(){
 serial++;clearTimeout(timeout);cancelAnimationFrame(raf)
 if(head){head.onended=null;try{head.stop()}catch{} head.disconnect();head=null}
 $('play').textContent='▶　播放'
 if(wave)bar(0)
}
async function play(items){
 stop()
 const id=serial
 if(!ctx){
   ctx=new AudioContext();bus=ctx.createGain();bus.connect(ctx.destination)
   bus.gain.value=+$('volume').value*.01
 }
 if(ctx.state!=='running')await ctx.resume()
 if(id!==serial)return
 function go(i){
  if(id!==serial)return
  draw(items[i],items.length>1?(i===0?'甲 · ':'乙 · '):'')
  const sample=ctx.createBuffer(1,wave.pcm.length,24000)
  sample.copyToChannel(wave.pcm,0)
  const src=ctx.createBufferSource();src.buffer=sample;src.connect(bus)
  head=src
  started=ctx.currentTime;src.start(started)
  $('play').textContent='↻　再听一遍'
  const update=()=>{
   if(id!==serial||head!==src)return
   bar(Math.min(1,(ctx.currentTime-started)/sample.duration))
   raf=requestAnimationFrame(update)
  }
  update()
  src.onended=()=>{
   if(id!==serial||head!==src)return
   cancelAnimationFrame(raf);src.disconnect();head=null;bar(1)
   if(i+1<items.length)timeout=setTimeout(()=>go(i+1),330)
  }
 }
 go(0)
}
$('volume').oninput=()=>{
 $('level').textContent=$('volume').value+'%'
 if(bus)bus.gain.setTargetAtTime(+$('volume').value*.01,ctx.currentTime,.02)
}
$('pairs').innerHTML=pairings.map(([a,b],i)=>'<button data-pair="'+i+'">'+a+'　/　'+b+'</button>').join('')
document.addEventListener('click',e=>{
 const b=e.target.closest('button')
 if(!b)return
 const {group,track,pair,mode:option}=b.dataset
 if(group!=null){tab=+group;listing();return}
 if(track){play([by.get(track)]);return}
 if(pair!=null){play(pairings[+pair].map(v=>by.get(v)));return}
 if(option!=null){mode=+option;play([active]);return}
 if(b.id==='stop')stop()
 if(b.id==='play')play([active])
})
document.addEventListener('contextmenu',e=>{e.preventDefault();stop()})
document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()})
listing();draw(active)
`
const js=(await build({stdin:{contents:client,resolveDir:process.cwd(),loader:'js'},write:false,bundle:true,minify:true,target:'chrome105'})).outputFiles[0].text
const file='qa/sound-audit/百怪夜渡·百声谱.html'
fs.writeFileSync(file,template.replace('_CODE_',()=>js))
console.log(file,fs.statSync(file).size)

