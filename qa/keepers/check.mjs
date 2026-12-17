// Run node qa/keepers/check.mjs after rebuilding actor assets.
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
import {keepers,personFrame} from '../../src/keepers.js'
import {towns,areas} from '../../src/lore.js'

const files=new Set()
let bytes=0
function verify(key){
 const data=readFileSync(new URL('../../game/images/'+key+'.webp',import.meta.url))
 assert.equal(data.toString('ascii',0,4),'RIFF',key)
 assert.equal(data.readUInt32LE(4)+8,data.length,key)
 assert.equal(data.toString('ascii',8,16),'WEBPVP8X',key)
 assert.ok(data[20]&16,key+' missing alpha')
 const width=1+data.readUIntLE(24,3),height=1+data.readUIntLE(27,3)
 assert.ok(width>140&&height>140,key+' undersized')
 const hash=createHash('sha256').update(data).digest('hex')
 assert.ok(!files.has(hash),key+' repeated frame')
 files.add(hash)
 bytes+=data.length
 return width/height
}
assert.equal(keepers.length,towns.length)
assert.equal(new Set(keepers.map(k=>k.name)).size,towns.length)
for(const t of towns){
 const k=keepers[t.id]
 assert.equal(k.team.length,3)
 assert.equal(new Set(k.team).size,3)
 assert.ok(k.team.slice(0,2).every(i=>areas[t.id].includes(i)))
 assert.equal(k.team[2],t.king)
 assert.ok([k.name,k.title,k.meet,k.relay,k.after].every(s=>s?.trim()))
 for(const role of ['keeper','villager']){
  const base=role+t.id,r=verify(base)
  for(let i=1;i<10;i++){
   const frame=personFrame(base,(i+.5)/10)
   assert.equal(frame,base+'_i'+i)
   assert.equal(personFrame(base,-1+(i+.5)/10),frame)
   assert.ok(Math.abs(verify(frame)-r)<.006,frame+' changed aspect')
  }
  assert.equal(personFrame(base,1),base)
 }
}
for(let i=0;i<5;i++){
 verify(i?'look'+i:'hero')
 const walk=i?'walk'+i+'_':'stride'
 const r=verify(walk+0)
 for(let j=1;j<12;j++)assert.equal(verify(walk+j),r)
}
assert.equal(files.size,265)
console.log('十境守灯师队伍、对话、人物帧名与宽高比通过。'+files.size+' 张独立透明图共 '+(bytes/1048576).toFixed(2)+' MiB。')
