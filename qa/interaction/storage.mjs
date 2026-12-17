import {launch} from '../browser.mjs'
import {latest} from './current.mjs'
import fs from 'node:fs/promises'
const {browser,page,context,click,wait,errors}=await launch({file:await latest(),folder:'qa/interaction'})
const out={}
try{
 await page.addInitScript(()=>Object.defineProperty(window,'localStorage',{configurable:true,get(){throw new DOMException('Saving disabled by tester','SecurityError')}}))
 await page.reload()
 await page.waitForSelector('#boot',{state:'detached',timeout:12000})
 for(const a of ['slots:new','new:1','start:1:1'])await click(a)
 await wait(610)
 out.start=await page.evaluate(()=>({saveFailed:window.__night.m.saveFail,title:document.querySelector('#notice').textContent}))
 await click('back');await wait(190);await click('back','#panel');await wait(220)
 await click(await page.evaluate(()=>'go:'+window.__night.m.entities.find(e=>e.mon===3).id));await page.waitForFunction(()=>window.__night.m.stack.at(-1)?.type==='lesson');await click('noLesson')
 if(await page.locator('[data-do="fight"]').count())await click('fight')
 await wait(440)
 out.afterFight=await page.evaluate(()=>({modal:document.querySelector('#panel').textContent,combat:!!window.__night.m.b}))
 if(out.afterFight.combat){
  await click('run')
  await click('escape')
  await page.waitForSelector('[data-do="settings"]');await page.waitForFunction(()=>!window.__night.m.busy)
  await click('settings')
  const dl=page.waitForEvent('download')
  await click('export')
  const file=await dl
  out.exportedSlot=JSON.parse(await fs.readFile(await file.path(),'utf8')).z===0
  await click('quit');await click('home');await click('discard')
  out.home=!!await page.locator('[data-do="slots:new"]').count()
 }
 out.errors=errors
 console.log(out)
 if(!out.afterFight.combat||!out.start.saveFailed||!out.start.title.includes('自动存档不可用')||!out.exportedSlot||!out.home||errors.length)process.exitCode=1
}finally{
 await browser.close()
 await fs.writeFile('qa/interaction/storage-result.json',JSON.stringify(out,null,2))
}
