import {launch} from './browser.mjs'
import assert from 'node:assert/strict'
const {browser,page,shot,right,click,errors,wait}=await launch({folder:'qa/review',gpu:process.argv.includes('--gpu')})
try{
 const step=async(...actions)=>{for(const a of actions){if(a==='~')await right();else await click(a);await wait(130)}}
 await step('slots:new','new:1','start:1:1')
 await wait(500)
 await shot('intro',1250)
 await step('tell','rewind','tell','tell','tell','tell','tell')
 await shot('howto')
 await step('find:npc')
 await wait(650);await shot('elder')
 await step('~');await shot('firstLesson');await step('back');await shot('npc')
 await page.evaluate(()=>{const {m,S,render}=window.__night;m.g.tutorial=false;m.stack=[];m.g.quests[0]=1;S.contract(m.g,1,3);render();window.__night.open('npc')})
 await click('errand');await step('aidTap:0','aidTap:2','aidFinish')
 await shot('thanks',1150)
 await step('~');await shot('unlock')
 await step('~')
 await step('log','journal:5')
 await shot('album')
 await step('replay:thanks:0','~')
 await page.evaluate(()=>window.__night.act('replay:ending:9'))
 await shot('endScene',1600)
 await step('~')
 assert.deepEqual(errors,[])
 console.log('done')
} finally {await browser.close()}
