import {launch,select} from './browser.mjs'
import fs from 'node:fs'
import assert from 'node:assert/strict'
import * as S from '../src/state.js'
import * as C from '../src/combat.js'
import {species as D,towns} from '../src/lore.js'
const file='qa/验包/百怪夜渡.html'
const {browser,click,page,shot,wait,right,errors}=await launch({file,gpu:true,folder:'实机截图'})
const cmd=async(...seq)=>{for(const a of seq){
 if(typeof a==='number')await wait(a)
 else if(a[0]==='!')await shot(a.slice(1),310)
 else if(a==='~')await right()
 else if(a[0]==='?')await page.locator('#panel '+select(a.slice(1))).last().waitFor({timeout:15000})
 else {
   if(a==='run'||a.startsWith('act:'))await page.locator('#hud '+select(a)+':enabled').waitFor({timeout:18000})
   await click(a,await page.locator('#panel.show').count()?'#panel':'#hud')
  }
}}
const importSave=async (save,n)=>{
 await cmd('slots:load')
 const chooser=page.waitForEvent('filechooser')
 await click('import')
 await (await chooser).setFiles(save)
 await cmd('?restore:'+n,'restore:'+n,3020)
}
const read=async n=>S.readData(await page.evaluate(k=>localStorage.getItem(k),S.key+n))
const a='qa/tour/complete.json'
let report={}
try{
 await importSave(a,1)
 let g=await read(1)
 assert.equal(S.owned(g).length,64)
 assert(g.watched&&g.ending&&g.quests.every(q=>q===2)&&g.lantern.every(Boolean))
 await cmd('!10-云中阙','log','journal:4','!11-十处心愿','~','inn','trials','!12-五行照影','test:2','!13-鲲鹏','fight','!14-北冥照影','run','escape',720,'inn','board','suggest',2620,'!15-渡灯棋','~','~')
 await cmd('map','zone:7','travel:7',3180,'!16-霜华岭','map','zone:6','travel:6',3180,'!17-不夜坊','map','zone:8','travel:8',3120,'!18-赤熔渊')
 await cmd('log','journal:4','find:portal','?cross:0','cross:0',3210,'!19-日坠炉')
 report.imported=64
 await cmd('settings','quit','home')
 // Separate controlled fixture to inspect the scored victory, clothing award and re-entry.
 let f=structuredClone(g)
 f.team=[25,13,22];f.fast=true;f.records=[0,6,6,7,8]
 for(let i of f.team){
  let p=f.pets[i]=C.makePet(i,36)
  p.star=3;p.awake=true;p.bond=10;p.hp=C.stats(p).max
 }
 fs.writeFileSync('qa/award-test.json',JSON.stringify(f))
 await importSave('qa/award-test.json',2)
 await cmd('inn','trials','test:0','fight',310)
 for(let j=0;j<24;j++){
  if(await page.locator('#panel.show .outcome').count())break
  const swap=page.locator('#panel.show [data-do^="swapTo:"]:enabled')
  if(await swap.count()){await click(await swap.first().getAttribute('data-do'));await wait(445);continue}
  const key=await page.locator('#hud [data-do="act:sig"]:enabled').count()?'sig':'hit'
  await cmd('act:'+key)
  await page.waitForSelector('#hud [data-do="act:sig"]:enabled,#hud [data-do="act:hit"]:enabled,#panel.show [data-do^="swapTo:"]:enabled,#panel.show .outcome',{timeout:15000})
 }
 let test=await read(2)
 assert(test.records.every(Boolean))
 assert.deepEqual(test.pets,f.pets);assert.equal(f.stone+2,test.stone)
 await cmd('~','inn','wardrobe','dress:4','~','~')
 assert.equal((await read(2)).coat,4)
 await page.reload();await page.waitForSelector('#boot',{state:'detached',timeout:25000})
 await cmd('resume',820,'inn','wardrobe')
 assert.match(await page.locator('#panel [data-do="dress:4"]').innerText(),/穿戴中/)
 report.fixtureWin=test.records[0]
 report.errors=errors
 assert.deepEqual(errors,[])
 fs.writeFileSync('qa/reports/postgame.json',JSON.stringify(report,null,2))
 console.log('OK',report)
}catch(e){await shot('post-fail');console.error(await page.locator('#panel').innerText());throw e}finally{await browser.close()}
