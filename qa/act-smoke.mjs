import {launch} from './browser.mjs'
import assert from 'node:assert/strict'
const {browser,page,shot,right,click,errors,wait}=await launch({folder:'qa/review',gpu:process.argv.includes('--gpu')})
try{
 await page.evaluate(async()=>{
 const {S,arrive}=window.__night,g=S.blank(1)
 g.tutorial=false;g.stone=10;g.flags.intro=true;g.met[0]=true
 S.contract(g,4,5);S.contract(g,51,4)
 await arrive(g,1)
 })
 await shot('bank',1050)
 await click('pet:0')
 await shot('folio')
 await click('showForms:0')
 await shot('forms')
 await right()
 await click('improve:0:star')
 await shot('star',1350)
 await right();await right()
 await page.evaluate(()=>{let {m,open}=window.__night;open('meet',0,{entity:m.entities.find(e=>e.type==='boss')})})
 await shot('keeper')
 await click('fight')
 await shot('duel',600)
 await click('rivals')
 await shot('rivals')
 await right()
 await click('act:sig')
 await shot('casting',355)
 await wait(2400)
 await shot('next',300)
 console.log('checked',await page.evaluate(()=>[window.__night.m.b.turn,!!window.__night.m.painter.gpu]))
 assert.deepEqual(errors,[])
}finally{await browser.close()}
