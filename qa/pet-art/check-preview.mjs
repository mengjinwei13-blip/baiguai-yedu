import {launch} from '../browser.mjs'
import assert from 'node:assert/strict'
const {page,browser,shot,errors}=await launch({folder:'qa/pet-art',width:1290,height:800,file:'qa/pet-art/灵兽形态与动作.html'})
try{
 assert.equal(await page.locator('#list button').count(),64)
 await shot('review',160)
 await page.locator('#list button').nth(54).click()
 await page.locator('#list button').nth(3).click({button:'right'})
 await page.locator('#compare').click()
 assert.deepEqual(await page.locator('.pick b').allInnerTexts(),['左侧 · 初遇','右侧 · 三星'])
 await page.locator('#player button').nth(1).click()
 await page.waitForFunction(()=>document.querySelector('.live img').src.includes('mot54s0w'))
 await page.locator('#player button').nth(3).click()
 await page.waitForFunction(()=>document.querySelector('.live img').src.includes('mot54s0a'))
 await page.locator('#speed button').nth(0).click()
 await page.locator('#backdrop').click()
 await page.setViewportSize({width:375,height:789})
 const overflow=await page.evaluate(()=>document.documentElement.scrollWidth-window.innerWidth)
 console.log(JSON.stringify({errors,overflow}))
 assert.equal(errors.length,0)
 assert.ok(overflow<10)
} finally {await browser.close()}
