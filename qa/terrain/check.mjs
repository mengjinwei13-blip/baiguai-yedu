// Run with node qa/terrain/check.mjs from the project root.
// Covers generated art, walkable bands, patrol clearance, quest states and both
// routes through the ten moon gates. No changes to player saves or release files.
import assert from 'node:assert/strict'
import fs from 'node:fs'
import {WIDTH,INNER,center,radius,walkY,drawWeather} from '../../src/terrain.js'
import {mouths} from '../../src/paths.js'
import {ids,secrets,species,towns} from '../../src/lore.js'
import * as S from '../../src/state.js'

const readFrame=name=>fs.readFileSync('game/images/'+name+'.webp')
function dimensions(name){
 const a=readFrame(name)
 assert.equal(a.toString('ascii',0,4),'RIFF')
 assert.equal(a.toString('ascii',8,12),'WEBP')
 assert.equal(a.readUInt32LE(4)+8,a.length)
 const codec=a.toString('ascii',12,16)
 if(codec==='VP8X')return [a.readUIntLE(24,3)+1,a.readUIntLE(27,3)+1]
 if(codec==='VP8 ')return [a.readUInt16LE(26)&0x3fff,a.readUInt16LE(28)&0x3fff]
 if(codec==='VP8L')return [(a.readUInt32LE(21)&0x3fff)+1,((a.readUInt32LE(21)>>14)&0x3fff)+1]
 throw new Error(name+' unknown WebP codec '+codec)
}
const artwork=new Set(),report=[],frames=new Set()
const checkFrame=(name,w,h)=>{
 assert.deepEqual(dimensions(name),[w,h],name)
 artwork.add(name)
}
function clearance(g,arr){
 let margin=Infinity
 const extent=e=>e.width/2+(e.roam??0)
 for(const [i,e] of arr.entries()){
  assert.ok(e.x>extent(e)&&e.x+extent(e)<S.worldWidth(g),e.id+' x')
  assert.equal(walkY(e.x,e.y,g.z),e.y,e.id+' y')
  if(e.type==='wild')assert.ok(e.roam>=90&&e.roam<=145,e.id+' patrol')
  if(!i)continue
  const prev=arr[i-1]
  const gap=e.x-prev.x-extent(e)-extent(prev)
  margin=Math.min(gap,margin)
  assert.ok(gap>=40,prev.id+' overlaps '+e.id+' at full patrol')
 }
 return margin
}
function bounds(g){
 let min=Infinity,max=-Infinity,west=0,east=0
 const end=S.worldWidth(g)
 for(let x=0;x<=end;x++){
  const y=center(x,g.z)
  const top=walkY(x,0,g.z),bottom=walkY(x,810,g.z)
  assert.equal(walkY(x,y,g.z),y)
  assert.ok(top>230&&bottom<770)
  assert.ok(Math.abs(bottom-top-2*(radius(x,g.z)-7))<1e-7)
  if(x){
   // A horizontal pixel always has a walkable neighbour on both sides.
   assert.ok(Math.abs(top-west)<1&&Math.abs(bottom-east)<1)
  }
  west=top
  east=bottom
  min=Math.min(min,bottom-top)
  max=Math.max(max,bottom-top)
 }
 assert.ok(min>=340&&max<=408)
 return [Math.round(min),Math.round(max)]
}
let weatherFrames=0
function motion(g,low){
 let cost=0,max=0
 const stage={
  put(n,x,y,w,h,opacity=1,angle=0){
   frames.add(n)
   assert.ok([x,y,w,h,opacity,angle].every(Number.isFinite))
   assert.ok(opacity>=0&&opacity<=1&&w!==0&&h>0)
   cost++
  },
  halo(x,y,w,tone,opacity,scale){
   this.put('orb',x,y,w,w*(scale??1),opacity)
  }
 }
 for(let i=0;i<=468;i++){
  cost=0
  drawWeather(stage,i*.079,g.z,(S.worldWidth(g)-1440)*i/468,g.inner,low)
  max=Math.max(max,cost)
  weatherFrames++
 }
 assert.ok(max>0&&max<=(low?4:24),g.z+' weather budget '+max)
 return max
}
for(let z of ids){
 const g=S.blank(),t=towns[z],secret=secrets[z]
 g.z=z
 checkFrame('sky'+z,2688,810)
 for(let i=0;i<3;i++){
  checkFrame('land'+z+'_'+i,2304,810)
  checkFrame('leaf'+z+'_'+i,2304,810)
 }
 checkFrame('inner'+z,1440,270)
 for(let i=0;i<2;i++)checkFrame('inner'+z+'_'+i,2160,810)
 assert.equal(S.worldWidth(g),WIDTH)
 const route=S.sceneEntities(g),of=k=>route.filter(e=>e.type===k)
 assert.equal(of('well').length,2)
 assert.equal(of('npc')[0].title,t.npc)
 assert.equal(of('boss')[0].team.length,3)
 assert.equal(of('boss')[0].asset,'keeper'+z)
 assert.equal(of('boss')[0].x,6287)
 assert.equal(of('exit')[0].x,6699)
 assert.equal(of('rune').length,3)
 assert.equal(of('wild').length,5)
 assert.equal(of('altar').length,1)
 assert.equal(of('ferry')[0]?.x,({0:3628,3:3873})[z])
 assert.deepEqual(of('portal').map(e=>e.x),mouths(z))
 assert.ok(mouths(z)[1]-mouths(z)[0]>1100)
 if(!z)assert.equal(of('wild')[0].x,907)
 const row={zone:t.name,main:route.length,travel:bounds(g),spacing:clearance(g,route),doors:mouths(z),weather:[motion(g,false),motion(g,true)]}
 for(let stage of [0,1]){
  g.quests[z]=stage
  assert.equal(S.openPath(g),false)
  for(let door of [0,1])assert.equal(S.cross(g,door),false)
 }
 g.quests[z]=2
 assert.equal(S.openPath(g),true)
 assert.ok(S.cross(g,0)&&g.inner&&g.visited[z])
 assert.equal(g.x,287)
 assert.equal(S.worldWidth(g),INNER)
 const first=S.sceneEntities(g)
 assert.equal(first.filter(e=>e.type==='light').length,2)
 assert.equal(first.filter(e=>e.special&&e.type==='wild').length,0)
 assert.deepEqual(first.filter(e=>e.type==='portal').map(e=>e.x),[130,4185])
 assert.equal(S.wish(g,1),false)
 g.tokens[z]=1
 assert.equal(S.sceneEntities(g).filter(e=>e.type==='light').length,1)
 assert.equal(S.wish(g,2),false)
 g.tokens[z]=3
 assert.equal(S.wish(g,1),true)
 const second=S.sceneEntities(g),special=second.filter(e=>e.special&&e.type==='wild')
 assert.equal(second.some(e=>e.type==='light'),false)
 assert.equal(special.find(e=>e.mon===secret.mon).x,3720)
 assert.deepEqual(special.map(e=>e.mon).sort((a,b)=>a-b),[secret.mon,secret.neutral].filter(e=>e!=null))
 const fixed=arr=>arr.filter(e=>e.type!=='light'&&!(e.type==='wild'&&e.special)).map(e=>[e.type,e.x,e.y])
 assert.deepEqual(fixed(first),fixed(second),'landmarks shifted after token collection')
 Object.assign(row,{secret:secret.name,innerBefore:first.length,innerAfter:second.length,secretTravel:bounds(g),
  secretSpacing:Math.min(clearance(g,first),clearance(g,second)),companions:special.map(e=>species[e.mon].name),innerWeather:[motion(g,false),motion(g,true)]})
 assert.ok(S.cross(g,1)&&!g.inner)
 assert.equal(g.x,mouths(z)[1])
 assert.ok(S.cross(g,1)&&g.inner)
 assert.equal(g.x,INNER-255)
 assert.ok(S.cross(g,0)&&!g.inner)
 assert.equal(g.x,mouths(z)[0])
 report.push(row)
}
for(let name of frames)assert.ok(dimensions(name)[0]>0)
assert.equal(artwork.size,100)
assert.equal([...frames].filter(k=>k.startsWith('air')).length,35)
const summary={
  lengths:[WIDTH,INNER],regions:report.length,
  totalLength:(WIDTH+INNER)*report.length,
  maps:artwork.size,ambientImages:[...frames].filter(n=>n.startsWith('air')).length,
  samples:weatherFrames,minimumMainGap:Math.min(...report.map(x=>x.spacing)),
  minimumInnerGap:Math.min(...report.map(x=>x.secretSpacing)),worldPixels:(WIDTH+INNER+2)*report.length,
  maxLowCost:Math.max(...report.flatMap(x=>[x.weather[1],x.innerWeather[1]])),
  maxCost:Math.max(...report.flatMap(x=>[x.weather[0],x.innerWeather[0]]))
}
console.log(summary)
fs.writeFileSync(new URL('check.json',import.meta.url),JSON.stringify({summary,report},null,2)+'\n')
