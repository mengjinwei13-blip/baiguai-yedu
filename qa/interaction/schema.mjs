import {towns} from '../../src/lore.js'
import * as S from '../../src/state.js'
import assert from 'node:assert/strict'
import fs from 'node:fs/promises'
const check=value=>S.readData(JSON.stringify(value))
const issues=[]
for(const [key,value] of Object.entries({cycles:1.5,seal:.25,day:4,dew:3,flags:[],gone:[]})){
 const g=S.blank(1);g.z=1;g.entered[1]=true;g[key]=value
 let copy
 try{copy=check(g)}catch{continue}
 const issue={field:key,accepted:true}
 try{S.sceneEntities(copy)}catch(e){issue.renderError=e.message}
 issues.push(issue)
}
const g=S.blank(1)
g.seconds=12.375;g.day=3;g.dew=2
assert.equal(check(g).seconds,12.375)
const legacy=structuredClone(g)
legacy.pets.length=51
for(const k of ['inner','visited','tokens','wish','watched'])delete legacy[k]
assert.deepEqual(check(legacy),g)
for(let z=0;z<10;z++){
 const test=S.blank(1)
 for(let prev=0;prev<z;prev++){
  assert.ok(S.travel(test,prev))
  S.contract(test,(prev+1)*5,4)
  test.clear[prev]=true
 }
 assert.ok(S.travel(test,z))
 assert.ok(!S.cross(test,0))
 test.met[z]=true;test.quests[z]=1
 S.contract(test,towns[z].want,towns[z].hi);assert.ok(S.errand(test));assert.ok(S.cross(test,0))
 let side=check(test)
 const lights=S.sceneEntities(side).filter(e=>e.type==='light')
 assert.equal(lights.length,2)
 for(const e of lights){
  assert.ok(S.collect(side,e))
  side=check(side)
  assert.ok(!S.collect(side,e))
 }
 assert.ok(S.wish(side,1))
 side=check(side)
 const first=[side.seal,side.pots]
 assert.ok(S.wish(side,2))
 assert.deepEqual([side.seal,side.pots],first)
 assert.equal(S.sceneEntities(side).filter(e=>e.mon===51+z).length,1)
 const herb=S.sceneEntities(side).find(e=>e.type==='herb')
 assert.ok(S.collect(side,herb))
 side=check(side)
 assert.ok(!S.collect(side,herb))
 assert.ok(S.cross(side,1))
 side=check(side)
 assert.ok(!side.inner)
 assert.ok(S.cross(side,1))
 side=check(side)
 assert.equal(side.wish[z],2)
 assert.equal(side.tokens[z],3)
}
await fs.writeFile('qa/interaction/schema-result.json',JSON.stringify(issues,null,2))
console.log(issues)
if(issues.length)process.exitCode=1
