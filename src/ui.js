import {lessons,topics} from './lessons.js'
import {keepers} from './keepers.js'
import * as A from './errands.js'
import * as P from './board.js'
import * as S from './state.js'
import * as C from './combat.js'
import {portrait,url} from './stage.js'
import {towns as zones,species as D,phases,elements as EL,colors,darkColors,traits,roleName,ids,roads,areas,secrets} from './lore.js'
const symbols={
 atlas:'M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3Zm6-3v15m6-12v15',
 book:'M12 6Q8 2 2 4v15q6-2 10 2 4-4 10-2V4q-6-2-10 2v15M5 8h4m-4 4h4m6-4h4m-4 4h4',
 bag:'M7 3h10l-3 5q10 6 6 11c-2 3-14 3-16 0Q1 14 10 8ZM6 8h12m-6 3v7m-3-4h6',
 log:'M4 4h16v16H4Zm4 0v16m4-12h5m-5 4h3M2 8h4m-4 4h4m-4 4h4',
 dial:'M12 2l9 5v10l-9 5-9-5V7Zm0 5 4.5 2.5v5L12 17l-4.5-2.5v-5ZM12 2v5m0 10v5M3 7l4.5 2.5M21 7l-4.5 2.5M3 17l4.5-2.5M21 17l-4.5-2.5',
 back:'M11 5l-7 7 7 7M4 12h10q6 0 6 6',
 close:'M5 5l14 14M5 19L19 5',
 left:'M15 4l-8 8 8 8',right:'M9 4l8 8-8 8',check:'M3 13l6 6L21 5',
 sound:'M4 9h4l6-5v16l-6-5H4Zm13-1q4 4 0 8m3-11q6 7 0 14',
 mute:'M3 9h4l6-5v16l-6-5H3Zm13 0l6 6m0-6-6 6',
 help:'M12 2a10 10 0 1 0 .01 0M9 9a3 3 0 1 1 4 3q-1 .5-1 2m0 3v.3',
 home:'M3 11l9-8 9 8M6 8v12h12V8M10 20v-6h4v6',
 camp:'M2 10l10-7 10 7H2Zm3 0v10m14-10v10M3 20h18m-12 0v-6h6v6M8 6l-4-1m12 1 4-1',
 lock:'M5 10h14v11H5Zm3 0V7a4 4 0 0 1 8 0v3m-4 4v3',
 switch:'M3 8h17l-4-4m5 12H4l4 4',
 run:'M3 12h13l-4-4m4 4-4 4M7 8V4h13v16H7v-4',
 speed:'M3 5l8 7-8 7V5Zm10 0 8 7-8 7Z',
 plus:'M4 12h16m-8-8v16',eye:'M2 12Q12 -2 22 12Q12 26 2 12ZM12 8a4 4 0 1 0 .01 0',
 aim:'M2 13l19-10-9 19-1-8-9-1Z',mouse:'M5 10V9a7 7 0 0 1 14 0v6a7 7 0 0 1-14 0Zm7-8v8m-7 0h14',
 compass:'M12 2a10 10 0 1 0 .01 0M16 5l-1.5 9L8 19l1.5-9Z',
 save:'M3 3h15l3 3v15H3Zm4 0v6h9V3M7 21v-8h10v8',
 star:'M12 2l3 7 7 3-7 3-3 7-3-7-7-3 7-3Z',
 sword:'M20 3l-1 6L9 18l-3-3L16 4ZM4 12l8 8M3 21l4-4',
 paw:'M9 12Q12 7 15 12l3 5q0 5-6 3-6 2-6-3ZM5 8a1.7 2.5 0 1 0 .01 0M10 3a1.5 2.5 0 1 0 .01 0M15 3a1.5 2.5 0 1 0 .01 0M20 8a1.5 2.5 0 1 0 .01 0'
}
export const ic=(k,size=25)=>`<svg class="ic" width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${symbols[k]}"/></svg>`
export const esc=q=>String(q).replaceAll('&','&amp;').replaceAll('"','&quot;').replaceAll('<','&lt;').replaceAll('>','&gt;')
export const pic=(n,cls='')=>`<img draggable="false" src="${url(typeof n==='number'?portrait(n):n)}" class="${cls}" alt="">`
const likeness=(g,id,cls='')=>pic(portrait(id,g.pets[id]?.star||0),cls)
export const btn=(a,t,c='',tip='',off=false)=>`<button class="${c||'btn'}" data-do="${a}" ${tip?'data-tip="'+esc(tip)+'"':''} ${off?'disabled':''}>${t}</button>`
export const elem=(n,paper=false)=>`<i class="el${n===5?' wuxiang':''}" style="--el:${n<0?(paper?'#655744':'#ffe6bd'):paper?darkColors[n]:colors[n]}">${EL[n]||'无'}</i>`
export const num=n=>String(n).padStart(2,'0')
const modes=['赏景','夜渡','问道']
export const hpbar=(n,max,cls='')=>`<div class="bar ${cls}"><i class="${n/max<.26?'warn':''}" style="width:${Math.max(0,Math.min(100,100*n/max))}%"></i></div>`
const title=(name,tag='',end='back')=>`<header><h2>${name}</h2><span>${tag}</span><div class="grow"></div>${btn(end,ic('close',27),'circle','右键返回')}</header>`
export const box=(name,tag,content,cls='')=>`<section class="box ${cls}">${title(name,tag)}${content}</section>`
export const primary=(a,t,tip='',off=false)=>btn(a,t,'btn primary',tip,off)
export const nav=(a,t)=>btn(a,t+' '+ic('right',18),'btn text')
export const row=(...items)=>`<div class="row">${items.join('')}</div>`
export const strip=a=>`<div class="strip">${a}</div>`
export const sec=n=>num(Math.floor(n/3600))+' 时 '+num(Math.floor(n/60)%60)+' 分'
const goods=[['seal','缚灵符',16,'战斗中尝试收服。先压低对方气血。'],['pots','回春散',26,'回复当前伙伴 55% 气血，战斗中占用一次行动。'],['lotus','灵露',124,'在百怪录中为伙伴增加约半级阅历与 1 点羁绊。'],['stone','灵石',198,'为伙伴升星或觉醒，强化各项能力。']]
export const ware=i=>goods[i]
const goodsImg=['seal','pots','lotusdrop','stone']
const coins=g=>`<span class="coin">${pic('coin')} ${g.money}</span>`
export function home(m){
 const c=m.slots.findLast?.(x=>x?.t===Math.max(...m.slots.map(s=>s?.t||0)))
 return `<div class="homeScreen"><div class="branding"><div class="tagline"><i></i>山海有灵　灯引归途<i></i></div>
 <div class="logo"><span>百</span><span>怪</span><span>夜</span><span>渡</span><b>归灯卷</b></div>
 <div class="homeActs">${c?primary('resume','继续夜渡　'+ic('right',21),S.place(c)+' · '+S.count(c)+' 盏灯魂'):primary('slots:new','启 程　'+ic('right',22))}
 ${c?btn('slots:new','新的旅途','titleBtn'):''}
 ${btn('slots:load','读取存档','titleBtn')}${btn('help:0','行走指南','titleBtn')}</div></div>
 <div class="corner">${btn('sound',ic(m.audio?'sound':'mute'),'circle','音乐与音效')}${btn('about','题记','titleBtn')}</div>
 <div class="mouseHint">${ic('mouse',23)} 左键确认　·　右键返回</div></div>`
}
export const teamCard=(p,a='pet:'+p.id,c='')=>{
 const d=D[p.id],s=C.stats(p)
 return btn(a,`<div class="avatar">${pic(portrait(p.id,p.star))}</div><div><strong>${d.name} <small>${p.lv} 级</small></strong>${hpbar(p.hp,s.max)}<small>${p.hp} / ${s.max}</small></div>`,'teammate '+c,d.name+' · '+EL[d.el]+'系　查看招式和成长')
}
function taskName(g,q){
 const z=g.z,t=zones[z]
 if(g.inner||g.track==='secret'&&S.openPath(g)||q.type==='portal'&&S.openPath(g)&&g.quests[z]===2)return '秘境 · '+secrets[z].title
 if(g.track==='side'||g.track==='secret'||g.track==='auto'&&g.quests[z]===1&&(g.clear[z]||S.found(g,t.want)))return '支线 · '+zones[g.sideFrom??z].npc
 if(q.type==='trials')return '归灯后 · 照影'
 return '主线 · '+t.title
}
export function guide(g,entities){
 const q=S.cue(g)
 const distance=e=>Math.hypot((e.rx??e.x)-g.x,(e.ry??e.y)-g.y)
 const e=entities.filter(e=>e.type===q.type&&(q.mon==null||q.mon===e.mon)).sort((a,b)=>distance(a)-distance(b))[0]
 return {...q,e}
}
export function worldHud(m){
 const {g,entities}=m,z=g.z,t=zones[z],q=guide(g,entities)
 return `<div class="hudCorner">
 ${btn('map',`<b class="compass">${ic('compass',52)}</b><div><strong>${S.place(g)}</strong><small>${g.inner?'秘境 · '+t.name+'　'+t.boss+' 级':'第'+phases[z]+'境　·　'+t.lo+'–'+t.hi+' 级'}</small></div>`,'location','展开十境舆图，查看各地妖怪与通路')}
 ${g.hints?btn('track',`<b class="questSeal">引</b><div><strong>${taskName(g,q)}</strong><small>${q.text}</small></div>${ic('aim',21)}`,'quest','左键沿路前往目标，右键停止行走'):''}
 </div>
 <div class="money">${coins(g)}<span>${pic('seal')} ${g.seal}</span><span>${pic('lotus')} ${S.count(g)} / 10</span>${btn('settings',ic('dial',26),'tiny','设置与存档')}</div>
 <div class="march">${S.roster(g).map(p=>teamCard(p)).join('')}${g.team.length<3?btn('team',ic('plus',24),'circle dashed','编队'):''}</div>
 <div class="dock">${[['map','atlas','舆图'],['dex','book','百怪录'],['bag','bag','行囊'],['log','log','见闻'],['inn','camp','客栈']].map(([a,i,l])=>btn(a,ic(i,31)+l,'dockBtn')).join('')}</div>
 <div class="steps">${btn('walk:left',ic('left',31),'edge','向西走，右键可停')}${btn('walk:right',ic('right',31),'edge','向东走，右键可停')}</div>
 <div class="trackline"><i id="trackpos"></i></div>
`
}
export function worldLabels(m){
 const {g,entities}=m,q=guide(g,entities)
 return entities.map(e=>{
  const kind=e.type,d=D[e.mon]
  let text=d?elem(d.el)+d.name+' <em>'+e.lv+'级</em>'+(S.found(g,d.id)?ic('check',17):''):e.title
  let tip=d?EL[d.el]+'系 · '+roleName[d.role]+' · '+d.trait+'　右键查看':''
  if(e.special&&d)tip='秘境 · '+tip
  if(kind==='portal'){
   if(!g.inner&&!S.openPath(g))text=ic('lock',17)+text
   tip=g.inner?'返回'+zones[g.z].name:S.openPath(g)?'进入秘境 · '+secrets[g.z].title:'完成'+zones[g.z].npc+'的委托后开放'
  }
  if(kind==='npc'&&g.quests[g.z]!==2)text='<b>！</b>'+text
  if(kind==='boss'){
   text='<b>'+(e.rematch?'再战':'守灯师')+'</b>'+e.title+' <em>'+e.lv+'级</em>'
   tip=keepers[g.z].title+' · '+e.team.map(n=>D[n].name).join('、')+'　右键查看阵容'
  }
  return `<button class="actor ${kind} ${e.special?'special':''} ${g.hints&&q.e===e?'target':''}" data-do="go:${e.id}" ${tip?'data-tip="'+tip+'"':''}><span>${text}</span></button>`
 }).join('')
}
export function slots(m,p){
 let fresh=p.arg==='new'
 return box(fresh?'新的旅途':'读取存档','三卷独立存档　·　自动记录',`<p class="lead">${fresh?'为这次旅途选择一册灯簿。':'选择一册灯簿，续写未完的故事。'}</p>
 <div class="slots">${m.slots.map((g,i)=>btn((fresh?'new:':'load:')+(i+1),`<span class="bookmark">卷${phases[i]}</span>${g?`<div class="slotHead" style="background-image:url('${url('sky'+g.z)}')">${likeness(g,g.team[0])}</div><strong>${S.place(g)}　${modes[g.mode]}</strong><p>灯魂 ${S.count(g)} / 10　·　百怪 ${S.owned(g).length}</p><small>${sec(g.seconds)}　${new Date(g.t).toLocaleDateString('zh-CN')}</small>`:`<div class="slotHead">${ic('plus',45)}</div><strong>空白灯簿</strong><p>${fresh?'从落灯渡启程':'暂无记录'}</p>`}`,'slot','',!fresh&&!g)).join('')}</div>
 ${row('<small>存档保存在当前浏览器。换电脑前，可在设置中导出。</small>',btn('import','导入灯簿'))}`,'wide')
}
export function difficulty(m,p){
 return box('择一盏灯','卷'+phases[p.arg-1],`<div class="options">${['轻松看故事。敌方伤害降低 22%，缚灵符成功率提高 10 个百分点。','从渡口慢慢成长。观察敌方意图，靠五行与换宠取胜。','适合熟悉回合制的抓鬼师。敌方伤害提高 16%，更考验配招。'].map((desc,i)=>btn('start:'+p.arg+':'+i,pic([3,0,15][i])+`<strong>${modes[i]}${i===1?'<em> 推荐</em>':''}</strong><p>${desc}</p>`,'option')).join('')}</div>
 <p class="lead">${m.slots[p.arg-1]?'此卷已有存档。选好难度后需再次确认覆盖。':'选好难度即刻出发。三档均可收集全部妖怪。'}</p>`,'wide')
}
export function help(p){
 const tabs=['行走十境','结契','五行与灵力','成长','存档','秘境']
 const t=Number(p.arg)||0
 const topics=[
 [['点路面，走到灯火处','左键点击地面或两侧箭头，右键停步。点击人物、妖怪和宝物会自动走近。右键点目标能先查看。'],['跟着左上角的「引」走','点击当前目标可寻路，见闻可切换主线与支线。右下舆图能前往其他境，越往后等级越高。也可以在见闻中寻找尚未收集的物品。'],['随时歇脚','客栈可免费静修，恢复气血，补足最少 3 张符、1 包药，野怪也会重新出现。']],
 [['想抓就先留血','讙的「留爪」会扑灭灼烧，给对手至少留 1 点气血。安魂铃提高下一张符的成功率，不能叠加。'],['落符在对手行动前生效','失败会消耗符，对手仍会行动。每失败一次，本场再提高 7 个百分点，最高 98%。高出全队至少 4 级时，先压到半血。'],['守灯师与重逢','守灯师带三位伙伴接力出战，无法落符。首胜后压轴妖灵主动结契，三宠都清醒另奖灵石。野外重复收服会增加羁绊并返还灵露。']],
 [['木 → 土 → 水 → 火 → 金 → 木','左克右，克制伤害 ×1.45，逆向 ×0.73。无相不克制也不受其他五行克制，招式不吃元素增伤或减伤。'],['每只伙伴保留自己的灵力','初始 2 点，上限 4 点。普通攻击可回复灵力。招式优先级相同时速度快者先手，同速我方先手。'],['观察意图','避凶先手减伤，留爪适合控血。换宠与用药会消耗一回合，伙伴倒下后的被动换宠不占行动。']],
 [['三位同行','胜利或收服可让全队获得阅历。实力相差太大时收益较低。百怪录可调整首发与队伍，伙伴最高 36 级。'],['四招取舍','点击已装备的某一招，再选已领悟的招式替换。随时免费改配。至少保留一招不耗灵力且可击败对手的攻击。'],['灵露与灵石','灵露加阅历和羁绊。灵石可升星，每星强化 3.8%。10 级且羁绊达到 6 可觉醒，再强化 5.8%。']],
 [['自动记入灯簿','移动停止、收集、养成与战斗结束时记录。战斗中关闭游戏会回到交战之前。'],['换设备或移动文件','浏览器、用户或游戏文件路径变动，有可能读不到原记录。请先在设置里导出，再从标题的读取存档导入。'],['全鼠标操作','左键选择，右键返回。停步后右键空地打开设置。战斗中右键打开规则说明。']],
 [['月门两端','先替当地人办好委托，才能进入月门。进入同一处秘境后，可以从另一端回到主路。见闻里的「秘境」能帮你找到入口。'],['两件信物与一盏莲灯','集齐信物，在莲灯前作出选择。隐世妖灵会在东侧现身，可如常交手收服。'],['心愿与加成','结缘提高本境落符成功率。另一种心愿可强化战斗或恢复，效果覆盖秘境与本境主路。在莲灯处可以改选。']]
 ]
 return box('行走指南','左键选择　·　右键返回',strip(tabs.map((s,i)=>btn('helpTab:'+i,s,'tab '+(i===t?'on':''))).join(''))+`<div class="lessons">${topics[t].map(([h,d],i)=>`<article><b>${phases[i]}</b><div><h3>${h}</h3><p>${d}</p></div></article>`).join('')}</div>`,'help')
}

const marks=[[123,502],[185,306],[370,177],[350,508],[542,340],[551,118],[734,251],[873,109],[874,429],[686,518]]
export function atlas(m,p){
 const g=m.g,z=p.arg===undefined?g.z:+p.arg,t=zones[z],open=S.entry(g,z),d=D[t.king]
 const routes=[[0,1],[1,2],[2,4],[3,4],[4,5],[5,6],[6,7],[7,8],[8,9],[0,3],[2,3]]
 const path=routes.map(([a,b],i)=>{let [x,y]=marks[a],[u,v]=marks[b]
 return `<path d="M${x} ${y} Q${(x+u)/2+39} ${(y+v)/2+(i===9?40:-31)} ${u} ${v}" stroke="${['#98352a','#6ff8e1','#ffce5d'][Math.max(0,i-8)]}" stroke-width="4" stroke-dasharray="${i>8?'5 9':'13 5'}" fill="none"/>`}).join('')
 const nodes=marks.map(([x,y],i)=>`<div class="node" style="left:${x/10}%;top:${y/6.6}%">${btn('zone:'+i,`${pic('keeper'+i,'guard')}<span>${!S.entry(g,i)?ic('lock',18):g.clear[i]?ic('check',19):g.z===i?'◆ ':''}${zones[i].name}</span>`,'zone '+(i===z?'chosen ':'')+(S.entry(g,i)?'':'closed ')+(g.z===i?'here':''),zones[i].lo+'–'+zones[i].hi+' 级 · '+zones[i].style)}</div>`).join('')
 return box('夜渡舆图','灯魂 '+S.count(g)+' / 10　·　点击地点查看',`<div class="mapflex"><div class="map"><svg viewBox="0 0 1000 660" preserveAspectRatio="none">${path}</svg>${nodes}<div class="legend"><b>◆ 身在此地</b>　赤线 陆路　青线 水路　金线 旧堤</div></div>
 <div class="mapnotes"><div class="postcard" style="background-image:url('${url('sky'+z)}')"><span>第${phases[z]}境</span><h2>${t.name}</h2></div>
 <h3>${t.title}　<em>${t.lo}–${t.hi} 级</em></h3>
 <div class="localFauna">${[...areas[z],t.king,secrets[z].mon,...(secrets[z].neutral==null?[]:[secrets[z].neutral])].map(n=>btn('pet:'+n,likeness(g,n)+'<small>'+D[n].name+'</small>','localPet '+(S.found(g,n)?'have':''))).join('')}</div>
 <p>${g.clear[z]?'已得「'+t.relic+'」':('守灯师　'+keepers[z].name+'　·　三宠最高 '+t.boss+' 级')}</p>
 <p>古匣 ${S.bits(g.chests[z])}/2　印记 ${S.bits(g.runes[z])}/3　灯祠${g.puzzle[z]?'已亮':'未亮'}　委托${g.quests[z]===2?'已了':'未了'}</p>
 ${btn(z===g.z?'log:4':'pet:'+secrets[z].mon,pic('door'+z)+'秘境　'+secrets[z].name+'　·　'+(g.wish[z]?'已许愿':g.visited[z]?'已到过':S.openPath(g,z)?'已开放':'需完成委托')+ic('right',18),'secretLink')}
 <div class="pathDesc">${open?(g.clear[z]?t.hint:t.style+' · '+t.npc+'正等你来访。'):S.lock(g,z)}</div>
 ${primary('travel:'+z,z===g.z?'返回本境路口':open?'前往'+t.name:'尚未通行','',!open)}</div></div>`,'atlasBox')
}
export function journal(m,p){
 const g=m.g,z=g.z,t=zones[z],q=guide(g,m.entities),i=Number(p.arg)||0
 const tabs=strip(['本境异闻','拾遗寻踪','十盏灯魂','旅途记录','秘境','回忆'].map((k,j)=>btn('journal:'+j,k,'tab '+(i===j?'on':''))).join(''))
 const away=g.track==='side'&&g.sideFrom!=null&&g.quests[g.sideFrom]===1
 const quest=`${away?btn('track','异地委托　·　'+q.text+' '+ic('aim',20),'abroad'):''}<div class="quests"><div><strong>主线　·　${t.title}</strong><p>${g.clear[z]?t.end:t.hello}</p>${nav('route:main:go',S.cue(g,'main').text)}</div>
 <div><strong>支线　·　${t.npc}　·　${g.quests[z]===2?'委托已了':g.quests[z]?'已接委托':'等候相见'}</strong><p>${t.errand}　${D[t.want].name}出没于${zones[D[t.want].zone].name}，结契后一起回来完成「${A.tasks[z][0]}」。</p>
 ${nav('route:side:go',g.quests[z]===2?(g.inner?'追踪秘境':'已开 · '+secrets[z].name):S.cue({...g,sideFrom:null},'side').text)}</div>
 <div><strong>${t.rune}谜卷　·　印记 ${S.bits(g.runes[z])} / 3</strong><p>${g.flags['clue'+z]?S.clues[z]:'沿路拾取谜卷与三枚印记，点亮灯祠。首战守灯师时，全队可获得护盾。'}</p>${g.puzzle[z]?'灯祠长明':nav('find:'+(!g.flags['clue'+z]?'clue':g.runes[z]===7?'altar':'rune'),'前往寻访')}</div></div>`
 const find=`<div class="seek">${m.entities.map(e=>btn('go:'+e.id,pic(e.asset)+`<span>${e.title}<small>${e.type==='boss'?'守灯师 · '+e.lv+'级':e.mon!=null?e.lv+' 级 · '+EL[D[e.mon].el]+'系':e.x<g.x?'向西':'向东'}</small></span>`,'seekBtn')).join('')}</div><p class="lead">点击沿路前往。静修可使野怪重新出现。</p>`
 const lamps=`<div class="lamps">${zones.map((o,j)=>btn('map:'+j,pic(g.clear[j]?'lotus':'flame')+`<strong>${o.name}</strong><small>${g.clear[j]?o.relic:'尚未寻回'}</small>`,'lampCard '+(!g.clear[j]?'dim':''),g.clear[j]?o.end:'点击查看舆图')).join('')}</div><p class="lead">已经寻回 ${S.count(g)} 盏　·　已胜 ${g.wins} 场　·　收录 ${S.owned(g).length} 种妖怪${g.ending?btn('finish','重看结局','btn text'):''}</p>`
 const history=`<div class="history">${g.log.slice(0,16).map((q,j)=>'<p><em>'+num(g.log.length-j)+'</em>'+esc(q)+'</p>').join('')||'<p>第一盏灯，等你来点。</p>'}</div>`
 return box('夜渡见闻',S.place(g)+'　·　'+sec(g.seconds),tabs+[quest,find,lamps,history,secretPage(m),recollections(g)][i],'wide journal')
}
export function bag(m,p){
 const {g}=m,shop=p.type==='shop'
 return box(shop?'游商货架':'随身行囊',coins(g),`<div class="inventory">${goods.map(([k,name,price,desc],i)=>`<article>${pic(goodsImg[i])}<div><strong>${name}　<em>× ${g[k]}</em></strong><p>${desc}</p></div>${shop?btn('buy:'+i,price+' 钱购入','btn','',g.money<price):i===1?btn('treat','用药','btn','',!g.pots):i>1?btn('team','养成'):btn('help:1','用法')}</article>`).join('')}</div>
 ${row('<span>灵草 '+g.dew+' / 3　·　集齐自动制成两包回春散</span>',shop?btn('bag','查看行囊'):primary('shop','去买东西'))}`,'bagBox')
}
export function settings(m){
 const g=m.g
 return box('夜行设置','卷'+phases[m.slot-1]+'　·　'+modes[g.mode]+'　·　'+sec(g.seconds),`<div class="settings">
 ${[['audio','声音总开关','控制所有音乐与音效'],['music','背景乐','关闭后仍可听到招式声'],['tutorial','初见教学','首次接触时显示用法'],['fast','加速战斗','缩短出招与落符动画'],['hints','寻路指引','显示左上角目标与路标'],['low','省电模式','降低分辨率、粒子数与帧率']].map(([k,n,s])=>btn('toggle:'+k,`<div><strong>${n}</strong><small>${s}</small></div><i>${g[k]?'开':'关'}</i>`,'setting '+(g[k]?'on':''))).join('')}</div>
 <p class="lead">${m.saveFail?'当前环境无法保存进度，请先导出灯簿。':'进度自动保存　·　'+(m.painter.gpu?'Three.js 场景':'二维兼容模式')}</p>
 ${row(btn('help:0','指南'),btn('handbook','初见手册'),btn('manual',ic('save',22)+' 写入存档'),btn('export','导出灯簿'),btn('quit','返回标题'))}`,'settingBox')
}
export function inn(m){
 const g=m.g
 return box(zones[g.z].name+' · 客栈','夜路再长，也得歇脚。',`<div class="innPicture" style="background-image:url('${url('title')}')">${pic('burner')}</div>
 <p class="lead">静修可恢复所有伙伴，补足至少 3 张缚灵符与 1 包回春散。<br>野怪和灵草会重新出现，宝匣与印记不会重置。</p>
 ${row(btn('shop','游商'),btn('wardrobe','衣箱'),btn('board','渡灯棋'),btn('team','编队'),btn('trials','五行照影','十盏灯魂归位后可挑战',!g.ending),primary('rest','免费静修'))}`,'innBox')
}
export function shrine(m,p){
 const {g}=m,z=g.z,t=zones[z],seq=p.order||[],ok=g.runes[z]===7,done=g.puzzle[z]
 return box(t.rune+'灯祠',done?'阵已解':'印记 '+S.bits(g.runes[z])+' / 3',`<div class="runes">${[0,1,2].map(i=>btn('rune:'+i,pic('charm')+'<b>'+['壹','贰','叁'][i]+'</b><small>'+(done?'已归位':seq.includes(i)?'第 '+(seq.indexOf(i)+1)+' 位':g.runes[z]&(1<<i)?'已拾取':'待寻找')+'</small>','runeBtn '+(seq.includes(i)||done?'lit':''),'',!ok||done||seq.includes(i))).join('')}</div>
 <p class="lead">${done?'灯火守护同行伙伴。首次挑战本境守灯师，入阵时额外获得 12% 气血的护盾。':g.flags['clue'+z]?S.clues[z]:'还未拾到谜卷。沿路搜寻，或凭直觉试一试。'}</p>
 ${row(btn('back','离开'),done?primary('find:boss','去见守灯师'):!ok?primary('find:rune','找下一枚印记'):!g.flags['clue'+z]?primary('find:clue','寻找谜卷'):btn('resetRune','重置顺序'))}`,'shrine')
}
export function npc(m){
 const g=m.g,z=g.z,t=zones[z],progress=g.quests[z],can=S.found(g,t.want),finished=progress===2
 const opening=z===0&&progress===1&&!can&&!S.found(g,3)&&S.owned(g).length===1
 return dialogue('villager'+z,t.npc,opening?'蚌壳属金，你的讙属木，硬碰会吃亏。先去请灯花鬼帮忙吧。火能克金，它肯定有法子。':finished?'月门已开。'+t.hint:(progress&&can?'这脚步声我认得，是'+D[t.want].name+'！':progress?t.errand:t.hello),finished?'秘境　'+secrets[z].name+'　·　'+D[secrets[z].mon].name:'支线　'+(progress?'与'+D[t.want].name+'结契，一起完成「'+A.tasks[z][0]+'」。':t.errand)+'　·　'+zones[D[t.want].zone].name+'　·　完成后开启月门',[btn('back','告辞'),btn('shop','游商'),btn('board','渡灯棋'),finished?btn('remind','重温委托'):'',finished?primary('route:secret:go','追踪秘境'):!progress?primary('accept','接下委托'):can?primary('errand',A.tasks[z][0]):primary('route:side:go','去找'+D[opening?3:t.want].name)])

}
export function dialogue(n,name,words,sub,buttons){
 return `<section class="dialogue">${pic(n,'portrait')}<div><h2>${name}</h2><p>${words}</p><small>${sub}</small>${row(...buttons)}</div></section>`
}
export function approach(m,p){
 const e=p.entity,d=D[e.mon],t=zones[m.g.z],boss=e.type==='boss',again=e.rematch
 const strong=d.el===5?'':EL[(d.el+4)%5],lead=S.roster(m.g).find(q=>q.hp>0)
 if(boss)return keeperPanel(m,p)
 const {g}=m,roster=S.roster(g),low=lead.hp<=C.stats(lead).max*.5
 const match=strong&&EL[D[lead.id].el]!==strong&&roster.filter(q=>q.hp>0&&EL[D[q.id].el]===strong).sort((a,b)=>b.lv-a.lv||b.hp-a.hp)[0]
 const opening=e.mon===1&&!S.found(g,1)&&!S.found(g,3)&&S.owned(g).length===1
 let words=d.lore,note=traits[d.trait]+'。'
 if(e.mon===51&&!S.found(g,51))note='河伯开场有盾。先用绝技破盾，再压低气血、尝试落符。'
 else if(e.lv>=Math.max(...roster.map(p=>p.lv))+C.HIGH_GAP)note='对手高出全队至少四级。先压到半血或更低，才能落符。'
 else if(opening)note='蚌精的金系招式克制木系讙。先找灯花鬼结契，换它用火系招式破壳。'
 else if(e.mon===1&&!S.found(g,1)&&roster.some(q=>q.id===3&&q.hp))note='让灯花鬼用流火破壳，蚌精气血变少后，改用留爪控血，再落符。'
 else if(e.mon===3&&!S.found(g,3)&&lead.id===0&&lead.kit.includes('paw')&&lead.kit.includes('bell'))note='试试用留爪把气血压到红色，摇一次安魂铃，再点右下角落符。摇铃时对手会出招。'
 else if(g.wins===0)note=lead.kit.includes('paw')?'留爪能压低气血。落符失败后，对手仍会出招。':'给首发装上留爪来控制气血，安魂铃能提高下一张符的成功率。'
 if(low)note='首发气血只剩 '+lead.hp+' 点。可先到客栈免费静修，或更换首发。'
 const prep=opening?btn('locate:3','先找灯花鬼'):match?btn('lead:'+match.id,D[match.id].name+'首发'):''
 return box(e.title,elem(d.el)+'　'+e.lv+' 级　·　'+roleName[d.role]+'　·　'+d.trait,`<div class="preview"><div class="medal">${pic(e.mon)}</div><div><p>${words}</p><p>${note}</p><p class="accent">${d.el===5?'无相不参与五行克制':g.wins===0&&e.mon===3&&lead.id===0?'先用留爪':match||EL[D[lead.id].el]===strong?'推荐'+strong+'系':strong+'克'+EL[d.el]}　·　当前首发 ${EL[D[lead.id].el]}系${D[lead.id].name} ${lead.lv}级</p></div></div>
 ${row(btn('back','离开'),btn('team','编队'),low?btn('inn','先去静修'):'',prep,primary('fight','开始交手'))}`,'meet')
}
export function result(m,p){
 const {g}=m,e=p.entity,k=p.result,t=zones[g.z],main=e.type==='boss'&&!e.rematch&&k!=='loss'
 if(e.type==='trial')return box(k==='win'?'照影得印':'照影未成',e.name+' · '+e.title,`<div class="preview"><div class="medal">${pic(e.mon)}</div><div class="outcome">${p.lines.map(x=>'<p>'+x+'</p>').join('')}</div></div>${row(btn('back','离开'),btn('team','编队'),primary('trials','再入照影'))}`,'meet')
 const text=k==='loss'?'灯火暂歇':k==='capture'?'结契成功':main?'灯魂归位':'战斗胜利'
 return box(text,main?t.relic:e.title+'　·　'+e.lv+' 级',`<div class="preview"><div class="medal">${k==='loss'?pic(g.coat?'look'+g.coat:'hero'):likeness(g,e.mon)}</div><div class="outcome">
 ${main?'<p>'+t.end+'</p>':''}${p.lines.map(x=>'<div>'+x+'</div>').join('')}
 ${k==='capture'&&g.tutorial&&!g.lessons.includes('team')?'<p class="accent">队伍可带三只伙伴。首位跟着你走，也会率先出战。</p>':''}</div></div>
 ${row(k==='loss'?btn('team','调整队伍'):btn('pet:'+e.mon,'查看图鉴'),k==='capture'?btn('team','编队'):'',primary('back',main?'听他们说':'继续行走'))}`,'meet')
}


export function dex(m,p){
 const g=m.g,i=p.page||0,f=p.filter??-1,filters=[-1,-2,-3,...EL.map((_,j)=>j)],all=D.filter(d=>f===-1||f===-2&&S.found(g,d.id)||f===-3&&!S.found(g,d.id)||f===d.el)
 const pages=Math.max(1,Math.ceil(all.length/12))
 return box('百怪录','已结契 '+S.owned(g).length+' / '+D.length+'　·　曾照面 '+g.seen.length,`<div class="dexnav">${strip(['全部','已结契','待寻',...EL].map((s,j)=>btn('filter:'+filters[j],s,'tab '+(f===filters[j]?'on':''))).join(''))}${primary('team','管理队伍')}</div>
 <div class="grid">${all.slice(i*12,i*12+12).map(d=>{
  const q=g.pets[d.id],seen=g.seen.includes(d.id),a=g.team.indexOf(d.id)
  return btn('pet:'+d.id,`<small>${num(d.id+1)}　${q?(a>=0?'同行 · ':'')+q.lv+' 级':seen?'曾遇见':d.hidden?secrets[d.zone].name:zones[d.zone].name}</small>${likeness(g,d.id)}<span>${elem(d.el,true)}${d.name}${q?ic('check',19):''}</span>`,'dexTile '+(q?'owned':seen?'seen':'unseen'),d.king?'守灯师伙伴 · '+zones[d.zone].name:d.lore)
 }).join('')||'<h3>百怪已齐</h3>'}</div>${pages>1?pager('dexPage',i,pages):''}`,'wide dex')
}
export const pager=(k,i,n)=>`<div class="pages">${btn(k+':'+((i+n-1)%n),ic('left',22),'circle')} 第 ${i+1} / ${n} 页 ${btn(k+':'+((i+1)%n),ic('right',22),'circle')}</div>`
const mpdesc=n=>n>0?'耗 '+n:n<0?'回 '+(-n):'无耗'
const moveText=m=>m.name+'　'+(EL[m.el]||'无')+'系　'+mpdesc(m.cost)+' 灵力　'+m.desc
export function pet(m,p){
 let g=m.g,n=+p.arg,d=D[n],q=g.pets[n],i=g.team.indexOf(n),t=zones[d.zone],s=q?C.stats(q):null
 let hint=['可用灵露 '+g.lotus+'，每滴约半级阅历与 1 点羁绊','每星提升 3.8% 属性，需要 '+(q?.star+1)+' 灵石','10 级、6 羁绊、2 灵石，属性提升 5.8%']
 return box('百怪录','第 '+num(n+1)+' 记　·　'+t.name+'　/　'+roleName[d.role]+(d.king?'　·　守灯师伙伴':d.hidden?'　·　'+secrets[d.zone].name:''),`<div class="folio"><div class="folioA">
 <div class="nameRow"><h2>${d.name}</h2>${elem(d.el,true)}<span>${q?q.lv+' 级　'+'◆'.repeat(q.star)+'◇'.repeat(3-q.star):'待结契'}</span></div>
 <div class="medal ${q?.awake?'lit':''}">${btn('showForms:'+n,likeness(g,n)+'<small>四阶形态 '+ic('eye',18)+'</small>','formPreview','查看升星后的外形')}</div>
 <p class="lore">${d.lore}</p>
 <div class="trait"><b>${d.trait}</b>　${traits[d.trait]}</div>
 ${q?`<div class="stats"><b>气血 ${q.hp}/${s.max}</b><b>攻击 ${Math.round(s.atk)}</b><b>速度 ${s.speed}</b></div>
 <div class="stats">羁绊 ${q.bond}　<span>${q.lv>=C.MAX?'已满级':'阅历 '+q.xp+' / '+C.needed(q.lv)}</span></div>${hpbar(q.lv>=C.MAX?1:q.xp,q.lv>=C.MAX?1:C.needed(q.lv),'xp')}`:''}</div>
 <div class="folioB">${q?`<h3>随行招式　<small>点击替换 · 已携带 4 / 4</small></h3>
 <div class="kit">${q.kit.map((k,j)=>{
 let a=C.moves(q)[k]
 return btn('skillset:'+n+':'+j,`${elem(a.el,true)}<strong>${a.name}</strong><span>${a.desc}</span><em>${mpdesc(a.cost)}</em>`,'skillRow',moveText(a))
 }).join('')}</div>
 <div class="growHead">灵露 ${g.lotus}　·　灵石 ${g.stone}　·　${q.awake?'已觉醒':'觉醒需 10 级 / 羁绊 6'}</div>
 <div class="growth">${btn('improve:'+n+':train','喂灵露','btn',hint[0],!g.lotus||q.lv>=C.MAX)}
 ${btn('improve:'+n+':star',q.star>=3?'已满星':q.star>S.count(g)?'再得灯魂':'升星 · '+(q.star+1)+' 石','btn',q.star>S.count(g)?'寻回更多灯魂后可再升星':hint[1],q.star>=3||q.star>S.count(g)||g.stone<q.star+1)}
 ${btn('improve:'+n+':awake',q.awake?'已觉醒':'觉醒 · 2 石','btn',hint[2],q.awake||g.stone<2||q.lv<10||q.bond<6)}</div>
 ${row(btn('demo:'+n+':sig','演武台'),btn('team','队伍'),i>0?primary('lead:'+n,'设为首发'):i===0?btn('form:'+n,'调整站位'):primary('form:'+n,'加入队伍'))}`:
 `<div class="unowned"><h3>相遇之地　·　${n===0?'落灯渡':t.name}</h3>
 <p>${d.king?'首次战胜守灯师'+keepers[d.zone].name+'后，这位压轴伙伴将主动结契。':d.hidden?'完成'+t.npc+'的委托，进入'+secrets[d.zone].name+'，集齐两件信物后，向莲灯许愿。':d.rare?'行至本境深处可见。':'行走在'+t.style+'之间，静修后会重新出现。'}</p>
 <p>绝技　${d.sig}　·　${C.moves({id:n}).sig.desc}</p>
 <p>${d.el===5?'无相　不克制也不受五行克制，伤害始终按正常倍率结算。':`五行　${EL[d.el]}克${EL[(d.el+1)%5]}，受${EL[(d.el+4)%5]}克制。`}</p>
 ${btn('demo:'+n+':sig','试演招式')} ${d.zone===g.z?primary('locate:'+n,d.hidden&&(!S.openPath(g)||d.el===5&&g.quests[d.zone]!==2)?'追踪入境委托':d.hidden&&!g.inner?'寻找秘境月门':d.hidden&&!g.wish[g.z]?'追索信物与心愿':'前去寻找'):primary('map:'+d.zone,'查看舆图')}</div>`}</div></div>`,'wide pet')
}
export function kit(m,p){
 let q=m.g.pets[p.arg],all=C.moves(q),options=Object.entries(all).filter(([k])=>!q.kit.includes(k)).sort((a,b)=>a[1].lv-b[1].lv)
 let i=p.page||0
 return box('更替招式',D[q.id].name+'　·　换下「'+all[q.kit[p.slot]].name+'」',`<p class="lead">保留一招不耗灵力且可击败对手的攻击。换下的招式可随时装回。</p>
 <div class="choices">${options.slice(i*5,i*5+5).map(([k,a])=>{
  let kit=[...q.kit];kit[p.slot]=k
  let ok=S.usableKit(q,kit)
  return btn('equip:'+k,`${elem(a.el,true)}<strong>${a.name}</strong><span>${a.desc}</span><em>${mpdesc(a.cost)}</em><b>${ok?'换上':a.lv>q.lv?a.lv+' 级':'需普攻'}</b>`,'skillRow',moveText(a),!ok)
 }).join('')}</div>${pager('kitPage',i,Math.ceil(options.length/5))}`,'help')
}
export function team(m,p){
 let g=m.g,id=p.arg!=null?+p.arg:null,form=p.type==='form',treat=p.type==='treat',swap=p.type==='swap',b=m.b
 let all=swap?b.party:S.roster(g)
 let words=form?'为'+D[id].name+'选择位置，原有队员回到图鉴。':treat?'回春散 × '+g.pots+'　·　选择一位伙伴，恢复 55% 气血。':swap?b.forced?'选择一位清醒的伙伴继续战斗。':'替换占用一次行动，对方仍会出招。':'首位优先出战，点画像查看招式与养成。'
 return box(swap?'换宠出战':treat?'使用回春散':'随行伙伴',swap?'第 '+b.turn+' 回合':'三位同行　·　一位出战',`<p class="lead">${words}</p>
 <div class="lineup">${[0,1,2].map(i=>{
 let q=all[i],s=q?(swap?q:C.stats(q)):null
 let act=form?'place:'+i:treat?'use:'+i:swap?'swapTo:'+i:q?'pet:'+q.id:'dex'
 let swapTip=''
 if(swap&&C.validAction(b,{type:'swap',to:i})){
  if(b.forced)swapTip='免费接替'
  else{
   const sim=structuredClone(b)
   C.perform(sim,{type:'swap',to:i})
   const harm=q.hp-sim.party[i].hp
   swapTip=harm>=q.hp?'换入后倒下':harm?'预计承伤 '+harm:'本回合无伤'
  }
 }
 let off=swap?!C.validAction(b,{type:'swap',to:i}):form?i>all.length||!q&&g.team.includes(id):treat?!q||q.hp>=s.max||g.pots<=0:false
 return `<div>${btn(act,q?`<small>${swap?(b.i===i?'在场':q.hp>0?'候场':'倒下'):i?'第 '+(i+1)+' 位':'首发'}</small>${likeness(g,q.id)}<strong>${elem(D[q.id].el,true)} ${D[q.id].name} ${q.lv} 级</strong>${hpbar(q.hp,s.max)}<small>${q.hp} / ${s.max}</small>${swapTip?'<em class="swapHint">'+swapTip+'</em>':''}`:ic('plus',40)+'空位','mate','',off)}
 ${!form&&!swap&&!treat&&q&&i?btn('lead:'+q.id,'设为首发','btn text'):''}</div>`
 }).join('')}</div>${row(...(swap?[btn('back',b.forced?'请先换宠':'返回','btn','',b.forced)]:[btn('back','返回'),!form&&!treat?primary('dex','从百怪录选择伙伴'):'']))}`,'lineupBox')
}


function fighter(f,side,b){
 const effects={flame:'灼烧',cut:'破甲',grip:'迟缓',daze:'虚弱'}
 const bad=Object.entries(f.fx).filter(x=>x[1]).map(([k,n])=>'<i>'+effects[k]+n+'</i>').join('')
 const mp=Array.from({length:4},(_,i)=>'<i class="'+(i<f.mp?'on':'')+'"></i>').join('')
 return btn('inspect:'+side,`<div class="fighterSeal">${elem(f.el)}</div><div class="life"><div class="nameRow"><strong>${f.name}</strong><span>${f.lv} 级</span><em>${f.hp} / ${f.max}</em></div>
 ${hpbar(f.hp,f.max)}<div class="energy"><span class="mp">${mp}</span><small>${f.shield?'盾 '+f.shield+'　':''}${f.trait}</small>${bad}</div></div>`,'fighter f'+side,'速度 '+C.speed(f)+'　'+traits[f.trait]+'。点击查看状态')
}
export function prediction(b,key){
 let copy=structuredClone(b)
 const list=C.perform(copy,{type:'skill',key},()=>.5)
 const a=list.find(e=>e.actor===0&&e.type==='cast'),d=list.find(e=>e.actor===1&&e.type==='cast')
 return {first:list[0]?.actor===0,dealt:a?.dealt??null,absorbed:a?.absorbed??0,incoming:d?.dealt??0,blocked:d?.absorbed??0,heal:a?.restored||0,loss:copy.party[b.i].hp===0,lethal:copy.enemy.hp===0||copy.index!==b.index}
}
const fxText={guard:'减伤 64%',bell:'收服率上升',shift:'护佑换宠',heal:'回气 32%'}
export function battle(m){
 let b=m.shown,f=C.active(b),enemy=b.enemy,ev=m.event,lock=m.busy||b.forced||b.result
 let foe=C.moves(enemy)[b.next],seal=C.chance(b)
 let info=ev?ev.landed?ev.text:(ev.actor?enemy:f).name+' · '+ev.name:m.ticker||'选择本回合的行动'
 let actions=f.kit.map(k=>{
  let a=C.moves(f)[k],enough=C.validAction(b,{type:'skill',key:k}),q=enough&&!lock?prediction(b,k):null,ratio=C.cycle(a.el,enemy.el)
  let coef=ratio>1?'克制':ratio<1?'微弱':''
  const effect=q?.absorbed?'盾 −'+q.absorbed+(q.dealt?'　气血 −'+q.dealt:''):q?.dealt===0&&a.mult?'已留 1 点气血':(coef?coef+' ':'')+'−'+q?.dealt
  let line=!enough?k==='bell'?'仅供野外结契':'灵力不足':fxText[a.fx]||(q?(q.dealt===null?'出招前倒下':effect):'　')
  let expect=q?(q.first?'我方先手':'敌方先手')+(q.absorbed?'　削盾 '+q.absorbed:'')+'　直伤 '+(q.dealt??0)+(q.blocked?'　己方盾吸收 '+q.blocked:'')+'　承受 '+q.incoming+(q.heal?'　回复 '+q.heal:''):''
  let tip=moveText(a)+(expect?'\n'+expect:'')+(q?.loss?'　伙伴将倒下':'')
  return btn('act:'+k,`<div>${elem(a.el)}<b>${a.name}</b><em>${mpdesc(a.cost)}</em></div><small class="${ratio>1?'good':ratio<1?'bad':''}">${line}</small>`,'move',tip,!enough||lock)
 }).join('')
 const attempt=f.kit.includes('paw')?(f.kit.includes('bell')?'留爪至少留一点气血，安魂铃可提高落符率':'留爪压低气血，再尝试落符'):b.party.some(q=>q.hp&&q.kit.includes('paw'))?'可以换上带留爪的伙伴控制气血':'先压低气血，再尝试落符'
 let advice=''
 if(!m.g.z&&!b.rivals&&b.trial==null&&m.g.tutorial&&!S.found(m.g,enemy.id)){
  const reserve=b.party.some(q=>q!==f&&q.hp>0)
  const recover=b.pots?(reserve?'气血偏低 · 可先用药或换宠':'气血告急 · 可以用药或撤离'):(reserve?'气血偏低 · 可先换宠或撤离':'气血告急 · 可撤离后到客栈静修')
  if(!b.seal)advice='没有缚灵符了 · 可撤离后免费静修补给'
  else if(b.soothe&&seal)advice='安魂已生效 · 点右下角落符 '+seal+'%'
  else if(enemy.id===3&&f.id===0&&f.kit.includes('paw')){
   if(seal>=68)advice=f.kit.includes('bell')&&f.hp>f.max*.3?'先摇一次安魂铃，再点落符':'现在可以落符 · 留意自己的气血'
   else advice=f.hp<=f.max*.3?recover:f.kit.includes('bell')?'试试留爪 · 压低气血再摇铃落符':'试试留爪 · 压低气血再落符'
  }else if(enemy.id===1&&f.id===3){
   advice=f.hp<=f.max*.32?recover:seal>=55?'已可尝试落符 · 失败后对手会出招':enemy.hp>enemy.max*.5&&f.kit.includes('hit')?'用流火克制金系，击破蚌壳':f.kit.includes('paw')?'改用留爪 · 至少留下 1 点气血':'气血越低，越容易落符'
  }
 }
 const status=advice|| (b.trial!=null?'照影切磋 · 不可用药或落符':b.keeper!=null?keepers[b.keeper].name+'　·　第 '+(b.index+1)+' / 3 位出战　·　禁止落符':!seal?'高出全队至少 4 级 · 降至半血即可落符':b.soothe?'安魂已生效 · 落符率 '+seal+'%':b.miss?'失败补正已计入 · 落符率 '+seal+'%':attempt)
 return `<div class="battleHud">${fighter(f,0,b)}${fighter(enemy,1,b)}
 <div class="round"><b>第 ${num(b.turn)} 回合</b><div>${btn('help:2','五行','glass')}${btn('toggle:fast',ic('speed',17)+(m.g.fast?'快':'常'),'glass','切换动画速度')}</div></div>
 <div class="intent">${elem(foe.el)} 敌方意图　<strong>${foe.name}</strong>　${foe.fx==='guard'?'先手减伤':foe.pri>0?'抢先':'速度 '+C.speed(enemy)}</div>
 <div class="order">${m.busy?'交手中':C.speed(f)>=C.speed(enemy)?'同优先级 · 我方先手':'同优先级 · 对方先手'}　·　速度 ${C.speed(f)}</div>
 ${ev?`<div class="impact side${ev.actor}">${ev.type==='relay'?enemy.name+' · 接战':ev.name||ev.text}</div>${ev.landed&&ev.dealt?'<div class="dmg side'+(1-ev.actor)+'">−'+ev.dealt+'</div>':''}${ev.landed&&ev.absorbed?'<div class="dmg block side'+(1-ev.actor)+(ev.dealt?' extra':'')+'">盾 −'+ev.absorbed+'</div>':''}${ev.landed&&ev.restored?'<div class="dmg mend side'+ev.actor+'">+'+ev.restored+'</div>':''}`:''}
 <div class="commands"><div class="battleInfo"><b>${info}</b><span>${status}</span></div>
 <div class="actionBar">${actions}<div class="subActions">
 ${btn('swap',ic('switch',23)+' 换宠','sub','换宠后对方仍可行动。',lock||b.party.filter(x=>x.hp).length<2)}
 ${btn('pot',pic('pots')+' 用药 '+b.pots,'sub','恢复当前伙伴 55% 气血，之后对方行动。',lock||!C.validAction(b,{type:'pot'}))}
 ${btn('run',ic('run',23)+' 撤离','sub','可以安全离开，已用符和药不退还。',lock)}</div>
 ${b.rivals?btn('rivals',`<b>${keepers[b.keeper].name}　·　阵容</b><span>${b.rivals.map((q,j)=>pic(q.id,(j===b.index?'active ':'')+(q.hp<=0?'out':''))).join('')}</span>`,'enemyTeam','查看对手三位伙伴的气血和属性',lock):btn('seal',pic('seal')+`<div><b>落符　${b.seal}</b><strong>${b.rematch?'不可':seal+'%'}</strong></div>`,'catch','消耗一张缚灵符，本回合优先尝试收服。',lock||!C.validAction(b,{type:'seal'}))}</div></div></div>`
}
export function inspect(m,p){
 const b=m.b,x=+p.arg?b.enemy:C.active(b),next=C.moves(b.enemy)[b.next]
 return box(x.name,elem(x.el)+'　'+x.lv+' 级　·　'+x.trait,`<p class="lead">${traits[x.trait]}　·　速度 ${C.speed(x)}　·　灵力 ${x.mp} / 4</p>
 <div class="lessons"><article><div><h3>敌方意图　${next.name}</h3><p>${next.desc}　${EL[next.el]||'无'}系</p></div></article>
 <article><div><h3>临时状态</h3><p>灼烧每回合损失 5% 气血，迟缓令速度减半。破甲使受到的伤害增加 24%，虚弱使造成的伤害降低 22%。盾优先抵扣伤害。</p></div></article></div>
 ${row(btn('help:2','五行说明'),primary('back','回到战斗'))}`,'help')
}
export function modal(m,p){
 let g=m.g,z=g?.z,t=zones[z]
 switch(p.type){
  case 'keeper':case 'rivals':return keeperPanel(m,p)
  case 'showForms':case 'evolve':return metamorph(m,p)
  case 'rehearsal':return performancePage(m,p)
  case 'aid':return aid(m,p)
  case 'storyline':return film(m,p)
  case 'unlocked':return box('月门已开',t.npc+'的委托　·　已完成',`<div class="secretSheet"><div class="secretArt" style="background-image:url('${url('inner'+z)}')">${pic(secrets[z].mon)}<strong>${secrets[z].name}</strong></div><div><h3>${secrets[z].title}</h3>
  <p>${secrets[z].story}</p><p class="accent">铜钱 +${80+z*9}　·　灵露 +2　·　灵石 +1</p>
  ${row(btn('route:main:go','回到主线'),primary('route:secret:go','前往秘境'))}</div></div>`,'wide gateBox')
  case 'board':return lanternPuzzle(m,p)
  case 'wardrobe':case 'trials':case 'challenge':return extras(m,p)
  case 'slots':return slots(m,p)
  case 'new':return difficulty(m,p)
  case 'map':return atlas(m,p)
  case 'bag':case 'shop':return bag(m,p)
  case 'log':return journal(m,p)
  case 'help':return help(p)
  case 'inn':return inn(m)
  case 'settings':return settings(m)
  case 'npc':return npc(m)
  case 'passage':case 'echo':case 'story':return encounterStory(m,p)
  case 'shrine':return shrine(m,p)
  case 'meet':return approach(m,p)
  case 'result':return result(m,p)
  case 'dex':return dex(m,p)
  case 'pet':return pet(m,p)
  case 'kit':return kit(m,p)
  case 'inspect':return inspect(m,p)
  case 'team':case 'form':case 'treat':case 'swap':return team(m,p)
  case 'intro':return box('出发前','全程使用鼠标左右键',`<div class="primer"><div>${pic('hero')}${pic(0)}</div>
   <div><h3>先去灯铺问问阿婆</h3><p>左键点地面，上下左右走。点人或物，我会自动靠近。右键可停步、查看或返回。</p><p>点左上角的任务自动寻路。打开见闻可以切换主线和支线。</p></div></div>
   <div class="initialBag">${[['seal','缚灵符','对方气血越低，越容易结契'],['pots','回春散','回复伙伴 55% 气血'],['lotusdrop','灵露','喂给伙伴，增加阅历和羁绊'],['coin','铜钱','在行囊里购买符、药和灵石']].map(([a,b,c])=>'<div>'+pic(a)+'<span><b>'+b+'</b><small>'+c+'</small></span></div>').join('')}</div>
   ${row('<small>自动存档。移动文件前请从设置导出灯簿。</small>',btn('back','自行探索'),primary('find:npc','去找阿婆'))}`,'wide firstWalk')
  case 'lesson':return lessonPage(m,p)
  case 'handbook':return handbook(m,p)
  case 'info':return box(p.head,'',`<p class="lead">${p.words}</p>${row(btn('back','返回'),p.action?primary(p.action,p.label):'')}`,'smallBox')
  case 'confirm':return box(p.head,'',`<p class="lead">${p.words}</p>${row(btn('back','取消'),primary(p.action,p.label||'确认'))}`,'smallBox')
  case 'clue':return box(t.rune+'谜卷','见闻已记下',`<div class="scrollPic">${pic('scroll')}</div><p class="lead">${S.clues[z]}</p><p class="lead">找齐三枚${t.rune}印记，在灯祠依次点亮。解阵会让首次镇守战更容易。</p>${row(btn('back','收好谜卷'),primary('find:'+(g.runes[z]===7?'altar':'rune'),g.runes[z]===7?'前往灯祠':'寻找印记'))}`,'smallBox')
  case 'ferry':return dialogue('boat','夜渡 · 水路',z===3?'桨声响，往渡口去。':S.entry(g,3)?'逆水灯前，一条小船划开雾气。芦花洲就在对岸。':'船下的水纹像一只手。先结契王六郎，或请毕方点亮旧堤。','水陆两线，都能救下那对母女。',[btn('back','稍后'),primary(z===3?'travel:0':S.entry(g,3)?'travel:3':'map:3',z===3?'回落灯渡':S.entry(g,3)?'渡往芦花洲':'查看舆图')])
  case 'finish':return dialogue(0,'万灯归海','十盏灯顺流而下。最后那盏，写着「沈灯」。讙在怀里学了一声船铃，天亮了。','客栈已开启五行照影　·　结契 '+S.owned(g).length+' 种　·　完成 '+g.quests.filter(x=>x===2).length+' 则委托　·　'+sec(g.seconds),[btn('back','再游十境'),primary('travel:0','回落灯渡')])
  case 'about':return box('百怪夜渡','归灯卷',`<p class="lead">河灯逆流，百怪同行。<br>取材于《山海经》《聊斋志异》等志怪传说，<br>人物、妖怪形象、对白与故事为本作改编创作。</p><p class="lead">场景与器物　Blender · Three.js<br>字形　马善政毛笔楷书 · 志莽行书<br>本地单人游玩　·　存档保存在当前浏览器</p>${row(primary('back','返回'))}`,'smallBox')
  default:throw Error('未知界面 '+p.type)
 }
}
function secretPage(m){
 const g=m.g,z=g.z,t=zones[z],u=secrets[z],wish=g.wish[z],boon=S.blessing(g)
 const q=guide(g,m.entities),caught=S.found(g,u.mon)
 return `<div class="secretSheet"><div class="secretArt" style="background-image:url('${url('inner'+z)}')">${likeness(g,u.mon)}<strong>${u.name}</strong></div>
 <div><h3>${u.title}　${elem(u.el,true)} ${D[u.mon].name} · ${zones[z].boss} 级</h3>
 <p>${wish?wish===1?u.endA:u.endB:u.story}</p>
 <p class="accent">${wish?'「'+boon+'」'+S.boonNames[boon]:'信物 · '+u.token+'　'+S.bits(g.tokens[z])+' / 2　·　集齐后去莲灯前许愿'}</p>
 ${row(btn('pet:'+u.mon,caught?'已结契':'查看妖灵'),u.neutral!=null?btn('pet:'+u.neutral,'无相 · '+D[u.neutral].name,g.quests[z]===2?'btn':'btn text',g.quests[z]===2?'':t.npc+'的委托完成后才会现身'):'',!g.inner?primary(S.openPath(g)?'find:portal':'route:side:go',S.openPath(g)?'寻找月门':'追踪入境委托'):wish&&caught&&(u.neutral==null||S.found(g,u.neutral))?primary('find:story','重访莲灯'):primary('route:secret:go','追踪秘境'))}</div></div>
 <div class="secretTrail">${secrets.map((k,i)=>btn('map:'+i,pic('token'+i)+'<small>'+k.name+'</small><b>'+(g.wish[i]?S.found(g,k.mon)?'已结契':'已许愿':g.visited[i]?S.bits(g.tokens[i])+' / 2':'未访')+'</b>','trailItem '+(i===z?'here ':'')+(g.visited[i]?'':'faint'),zones[i].name+' · '+k.title)).join('')}</div>`
}
function encounterStory(m,p){
 const g=m.g,z=g.z,t=zones[z],u=secrets[z],mine=g.wish[z],d=D[u.mon],ready=g.tokens[z]===3
 const postcard=`<div class="secretArt" style="background-image:url('${url('inner'+z)}')">${likeness(g,u.mon)}<strong>${u.name}</strong></div>`
 if(p.type==='passage'){
  let side=p.arg===0?'西':'东'
  const name=g.inner?t.name:u.name
  if(!g.inner&&!S.openPath(g))return box('月门未启',u.title,`<div class="secretSheet">${postcard}<div><h3>${t.npc}的委托</h3><p>${t.errand}</p><p>先与${t.npc}说话，与${D[t.want].name}结契，一起回来完成「${A.tasks[z][0]}」。月门内的${d.name}${u.neutral!=null?'和'+D[u.neutral].name:''}正等你来访。</p>${row(btn('back','稍后'),primary('route:side:go','追踪委托'))}</div></div>`,'wide gateBox')
  return box('月门 · '+side+'口',g.inner?'通往'+t.name+'主路':u.title,`<div class="secretSheet">${postcard}<div>
  <h3>${g.inner?'回到'+t.name+' · '+side+'口':'秘境　'+d.name+'　'+t.boss+' 级'}</h3>
  <p>${g.inner?'月门外传来熟悉的脚步声。秘境里的进度会保留，随时可以回来。':u.story}</p>
  <p class="accent">${mine?'本境心愿　'+S.blessing(g)+'　·　'+S.boonNames[S.blessing(g)]:'在秘境中寻找两件信物「'+u.token+'」，向莲灯许愿。'}</p>
  ${row(btn('back','稍后'),primary('cross:'+p.arg,'去'+name))}</div></div>`,'wide gateBox')
 }
 if(p.type==='echo'){
  return box(u.title,'心愿已定　·　可再访莲灯改选',`<div class="secretSheet">${postcard}<div>
   <h3>${d.name}现身于${u.name}</h3><p>${mine===1?u.endA:u.endB}</p>
   <p class="accent">${S.blessing(g)} · ${S.boonNames[S.blessing(g)]}${p.first?'<br>缚灵符 +2　回春散 +1':''}</p>
   ${row(btn('back','留在此处'),u.neutral!=null&&g.quests[z]===2?btn('locate:'+u.neutral,'无相 · '+D[u.neutral].name):'',primary('locate:'+u.mon,'去见'+d.name))}</div></div>`,'wide gateBox')
 }
 return box(u.title,'信物 · '+u.token+'　'+S.bits(g.tokens[z])+' / 2',`<div class="vow"><div>${pic('token'+z)}<p>${u.story}</p></div>
 ${ready?'<p>选一份心愿，唤来'+d.name+'。加成在本境主路和秘境生效。</p>'+[u.a,u.b].map((a,i)=>{
  const effect=i?u.bless:'结缘'
  return btn('wish:'+(i+1),'<b>'+a+'</b><span>'+effect+' · '+S.boonNames[effect]+'</span>'+ic(mine===i+1?'check':'right',22),'vowBtn '+(mine===i+1?'on':''))
 }).join(''):'<p>灯火太微弱。再寻回 '+(2-S.bits(g.tokens[z]))+' 件信物，便能许愿。</p>'+row(btn('back','回来再说'),primary('find:light','前去寻找'))}</div>`,'vowBox')
}

function extras(m,p){
 const g=m.g
 if(p.type==='wardrobe'){
  const closet=S.outfits.map(([nm,need,cost],id)=>{
   const ok=S.canDress(g,id),owned=g.clothes&(1<<id),on=id===g.coat
   return btn('dress:'+id,pic(id?'look'+id:'hero')+'<strong>'+nm+'</strong><small>'+(owned?'已入衣箱':need)+'</small><b>'+(on?'穿戴中':owned?'换穿':cost?pic('coin')+cost:'通关领取')+'</b>','robe '+(on?'active':''),!ok?need+'　·　'+cost+' 钱':'仅改变外观',!ok||on)
  }).join('')
  return box('沈灯的衣箱',coins(g),`<div class="robeline">${closet}</div><p class="lead">行装只改变外观。已拥有的衣装可在各境客栈免费换穿。</p>`,'wide')
 }
 if(p.type==='challenge'){
  const e=p.entity,d=D[e.mon]
  return box(e.name+'照影',e.title+'　'+e.lv+' 级　'+elem(d.el,true),`<div class="preview"><div class="medal">${pic(e.mon)}</div>
  <div><p>${e.lore}</p><p class="accent">${e.rule}</p><p>${EL[(d.el+4)%5]}克${EL[d.el]} · ${g.records[e.id]?'最佳 '+g.records[e.id]+' 回合':'首胜灵露 +3 · 灵石 +2'}</p></div></div>
  ${row(btn('back','稍后'),btn('team','编队'),primary('fight','应战'))}`,'meet')
 }
 return box('五行照影','已集 '+g.records.filter(Boolean).length+' / 5 枚照影印',`<div class="robeline">${S.trials.map((e,k)=>btn('test:'+k,pic(e.mon)+'<strong>'+e.name+'</strong><small>'+e.title+' · '+e.lv+' 级</small><b>'+elem(k,true)+(g.records[k]?'最佳 '+g.records[k]+' 回合':'未得印')+'</b>','robe '+(g.records[k]?'active':''),'照影规则 · '+e.rule)).join('')}</div>
 <p class="lead">全队满血入场，不带符、药或地域加成。离场后气血如初。收齐五印可在衣箱领取「长明」。</p>`,'wide')
}
function lanternPuzzle(m,p){
 const {g}=m,z=g.z,t=zones[z],b=P.boards[z],v=p.past.at(-1),pet=D[t.want],progress=p.past.length-1
 if(!S.found(g,t.want))return box('渡灯棋',t.name+'　·　'+P.lore[z][0],`<div class="preview"><div class="medal">${likeness(g,t.want)}</div><div><p>每境都有一局渡灯棋，只有认识水路的伙伴能带回散落的灯。</p>
 <p class="accent">先去${zones[pet.zone].name}和${pet.name}结契，回来便能下棋。</p></div></div>${row(btn('back','稍后'),primary('locate:'+t.want,'寻找'+pet.name))}`,'meet')
 const ends=P.moves.map(dir=>P.slide(b,v,dir)?.pos)
 const tiles=Array.from({length:25},(_,n)=>{
  const i=ends.indexOf(n),j=b.fires.indexOf(n),here=n===v.pos,home=n===b.end,fire=j>=0&&!(v.bits&(1<<j)),rock=b.rocks.includes(n)
  let img=here?likeness(g,t.want):home?pic('door'+z):rock?pic('stone'):fire?pic('lotus'):''
  let disable=i===-1||p.solved
  let tag=!disable?'<b>'+P.arrows[i]+'</b>':''
  return btn('slide:'+(P.moves[i]||0),img+tag,'square '+(rock?'stone ':here?'mover ':home?'dest ':'')+(p.hint===P.moves[i]&&i!==-1?'marked':''),here?pet.name:rock?'礁石':home?'月门 · 在此停下':fire?'途经即可点亮':'',disable)
 }).join('')
 let tips=p.hint?'下一步向'+['上','右','下','左'][P.moves.indexOf(p.hint)]+'，点金色格子。':'途中经过莲灯即可点亮。最后停在月门上。'
 const done=p.solved
 return box('渡灯棋',t.name+'　·　'+P.lore[z][0]+'　　已解 '+g.lantern.filter(Boolean).length+' / 10 局',`<div class="chess"><div class="squares" style="background-image:linear-gradient(#062739aa,#051c2dec),url('${url('inner'+z)}')">${tiles}</div><div>
 <div class="chessCap">${likeness(g,t.want)}<div><h2>${done?'灯归月门':pet.name+'引路'}</h2><p>已走 ${progress} 步　·　最佳 ${g.lantern[z]?g.lantern[z]+' 步':'暂无'}</p></div></div>
 ${done?'<p class="chessLore">'+P.lore[z][1]+'</p><p class="accent">'+(p.first?'初次解局 · '+pet.name+'羁绊 +4':'本局 '+progress+' 步 · 最短 '+(3+z)+' 步')+'</p>'+row(btn('retry','再来一局'),primary('back','收棋')):
 '<p>点带箭头的格子，让伙伴沿直线滑行，遇到礁石或边缘才停下。</p><p>'+tips+'</p><p class="accent">莲灯 '+S.bits(v.bits)+' / '+b.fires.length+'　·　首解可获 4 点羁绊</p>'+row(btn('undo','悔棋','',!progress),btn('retry','重置'),primary('suggest','提示'))}
 </div></div>`,'wide board')
}

function keeperPanel(m,p){
 const g=m.g,z=g.z,b=m.b,e=p.entity,k=keepers[z],preview=p.type==='keeper'
 const team=b?b.rivals:C.keeperTeam(z,e.lv)
 const tip=b?'三位伙伴各自保留气血与灵力。倒下一位，下一位在下一回合出招。':e.rematch?'再次切磋。本境前三次再胜各得一颗灵石。':'不可落符。首胜后'+D[team[2].id].name+'自愿结契，三宠全员清醒可多得一颗灵石。'
 const peace=z===0&&!g.clear[0]&&g.clear[3]
 const line=b?k.relay:e.rematch?'上回那场切磋，我还记得。让我瞧瞧你的新招式。':peace?'船铃响了！她们已经上岸了么？六郎，来接你的铃。':k.meet
 return box(k.name,k.title+'　·　'+zones[z].name+'守灯师',`<div class="invitation"><div class="keeperStamp">${pic('keeper'+z)}</div><div>
 <p class="keeperSays">「${line}」</p>
 <div class="relayTeam">${team.map((f,i)=>`<article class="${b?.index===i?'active':f.hp?'':'out'}"><small>${b?.index===i?'出战中':!f.hp?'已退场':['首发','接力','压轴'][i]}</small>${pic(f.id)}<strong>${elem(D[f.id].el,true)} ${D[f.id].name}</strong>
 <small>${f.lv} 级 · ${D[f.id].trait}</small>${b?hpbar(f.hp,f.max)+'<small>'+f.hp+' / '+f.max+'</small>':''}</article>`).join('')}</div><p class="keeperRules">${tip}</p></div></div>
 ${row(btn('back',b?'回到战斗':'离开'),b?'':btn('team','编队'),!b&&!preview&&peace?primary('peace','交还船铃'):'',b?'':preview?primary('go:'+e.id,'前往相见'):primary('fight','应战'))}`,'wide keeperPanel')
}
function metamorph(m,p){
 const id=+p.arg,q=m.g.pets[id],up=p.type==='evolve',steps=up?[p.star-1,p.star]:[0,1,2,3]
 const stage=['初遇','一星','二星','三星']
 const f=j=>`<article class="${q?.star===j?'now':''}"><div class="medal">${pic(portrait(id,j))}</div><strong>${stage[j]}</strong><small>${q?.star===j?'当前形态':j?'成长加成 '+(j*3.8).toFixed(1)+'%':'原初形态'}</small></article>`
 const compare=k=>C.stats({...q,star:p.star})[k]-C.stats({...q,star:p.star-1})[k]
 const detail=up?'气血上限 +'+compare('max')+'　·　攻击 +'+compare('atk').toFixed(1)+'　·　速度 +'+compare('speed'):'每次升星都将改变形态。图鉴、战斗与跟随会一起更新。'
 return box(D[id].name,up?'星辉入契　·　'+stage[p.star]:'形态图卷',`<div class="forms ${up?'ascending':''}">${steps.map(f).join(up?ic('right',40):'')}</div><p class="lead">${detail}</p>${row(btn('demo:'+id+':sig','试演绝技'),primary('back',up?'收下星辉':'返回'))}`,'wide')
}

function film(m,p){
 const part=p.lines[p.step],last=p.step===p.lines.length-1
 const face=part.key==='hero'&&m.g.coat?'look'+m.g.coat:part.key
 return `<div class="caption"><div><small>${p.tag}</small><h2>${p.title}</h2></div>${btn('back',p.replay?'退出回忆':'跳过本段 '+ic('speed',17),'glass','右键跳过当前对话')}</div>
 <section class="storyText">
 <div class="speaker">${typeof face==='number'?likeness(m.g,face):pic(face)}</div>
 <div class="scripted"><h2>${part.name}</h2><p>${part.words}</p>
 <div class="chapterSteps">${btn('rewind',ic('left',17)+' 上句','glass','',!p.step)}
 <span>${p.lines.map((_,i)=>'<i class="'+(i<=p.step?'lit':'')+'"></i>').join('')}</span>
 ${btn('tell',(last?p.replay?'合卷':'收下这段记忆':'下一句')+ic('right',18),'glass','左键点击画面继续')}</div></div></section>`
}
function recollections(g){
 const names=['相遇','灯魂','委托']
 const item=(kind,z,ok,title)=>btn('replay:'+kind+':'+z,ok?ic('eye',18)+title:ic('lock',16)+title,'memoryBtn','',!ok)
 return `<div class="theatre">${zones.map((t,z)=>`<article><strong>${t.name}</strong>${item('arrival',z,g.met[z],names[0])}${item('memory',z,g.tales[z],names[1])}${item('thanks',z,g.quests[z]===2,names[2])}</article>`).join('')}</div>${row(btn('replay:prologue:0','序章 · 第三声铃'),btn('replay:ending:9','终章 · 万灯归海','btn','十盏灯魂归位后开启',!g.ending))}`
}

function lessonPage(m,p){
 const n=p.pages.length
 return box(p.auto?'初见手札':'初见手册',p.note||'设置中的初见手册可随时查阅',`<div class="firstNotes ${n>2?'compact':''}">${p.pages.map(key=>{
  let [img,name,copy]=lessons[key]
  if(key==='light')img='token'+m.g.z
  if(key==='npc')img='villager'+m.g.z
  if(key==='keeper')img='keeper'+m.g.z
  return `<article>${pic(img,['gatefx','flame'].includes(img)?'emblem':'')}<div><h3>${name}</h3><p>${copy}</p></div></article>`
 }).join('')}</div>${row(p.auto?btn('noLesson','关闭后续教学','btn text','在设置里可以重新开启'):'',primary('back',p.auto?'记住了':'返回手册'))}`,'notebook '+(n>2?'wide':''))
}
function handbook(m,p){
 const pg=p.page||0
 return box('初见手册','共 '+topics.length+' 则　·　点击查阅用法',`<div class="noteGrid">${topics.slice(pg*12,pg*12+12).map(k=>{
 const [img,name]=lessons[k]
 return btn('lookup:'+k,pic(img,['gatefx','flame'].includes(img)?'emblem':'')+'<strong>'+name+'</strong>'+(m.g.lessons.includes(k)?ic('check',17):''),'noteItem')
 }).join('')}</div>${pager('learnPage',pg,Math.ceil(topics.length/12))}`,'wide')
}

function performancePage(m,p){
 const id=p.arg,d=D[id],sp=p.spell,kit=Object.values(C.moves({id})),q=m.g.pets[id],name=d.name+' · '+(q?'已结契':'待结契')+' · '+['初遇','一星','二星','三星'][p.star]+'试演'
 return `<div class="rehearsalTop"><div><small>演武台　·　${name}</small><h2>${sp.name} ${elem(sp.el)}</h2>
 <p>${sp.desc}</p></div>
 <div class="studyControls">${btn('slomo',ic('speed',20)+(p.slow?' 慢放中':' 正常速度'),'glass','在常速和半速间切换')}
 ${btn('demo:'+id+':'+sp.k,ic('back',20)+' 再看一次','glass')}${btn('back',ic('close',20)+' 返回','glass')}</div></div>
 <div class="demoMoves"><div><strong>选择招式试演</strong><small>${m.g.audio?'已暂时停下背景乐，可单独试听招式':'已静音，可在设置中开启声音'}　·　不消耗道具或改变星级</small>
 <div class="studyRanks"><small>试演外形</small>${['初遇','一星','二星','三星'].map((title,i)=>btn('demoStar:'+i,title,'demoStar'+(p.star===i?' current':''),'切换外形并重播当前招式')).join('')}</div></div>
 <section>${kit.map(a=>btn('demo:'+id+':'+a.k,elem(a.el)+'<b>'+a.name+'</b><small>'+(a.k==='sig'?'专属':a.lv+' 级')+'</small>','demoMove '+(sp.k===a.k?'playing':''),a.desc)).join('')}</section></div>`
}

function aid(m,p){
 const g=m.g,z=g.z,t=zones[z],d=D[t.want],v=p.steps.at(-1),[a,b,c]=v,ready=A.done(z,v)
 const [title,goal,after]=A.tasks[z]
 const card=(i,content,cls='',off=false,tip='')=>btn('aidTap:'+i,content,'aidTile '+cls+(p.hint===i?' advisory':''),tip,off||ready)
 const items=(n,fn)=>Array.from({length:n},(_,i)=>fn(i)).join('')
 const group=(cls,children)=>'<div class="aidGroup '+cls+'">'+children+'</div>'
 const meter=(n,max)=>'<div class="liquid"><i style="height:'+Math.min(100,n/max*100)+'%"></i><b>'+n+' / '+max+'</b></div>'
 let board='',msg='',extra=''
 switch(z){
  case 0:{
   const n=A.sum(v)
   msg=n===6?'灯芯已稳':n>6?'太重了，取下一颗试试。':'还差 '+(6-n)+' 钱，再放几颗。'
   board=`<div class="wick">${pic('lotus')}<div><strong>${n} 钱</strong><small>目标　六钱</small></div></div>`+
    group('pearlSet',items(4,i=>card(i,'<i style="width:'+(39+i*9)+'px;height:'+(39+i*9)+'px"></i><b>'+A.pearls[i]+' 钱</b>',a&(1<<i)?'chosen':'')))
   break
  }
  case 1:
   msg=b?'已叼起竹简，飞向右下角的家门。':'先到右上角叼起竹简。'
   board=group('bird',items(12,i=>{
    const block=A.reeds.includes(i)
    let image=a===i?likeness(g,t.want):block?pic('token1'):i===3&&!b?pic('scroll'):i===11?pic('door1'):ic('star',17)
    return card(i,image+(a===i&&b?'<em>信</em>':''),a===i?'current':block?'block':'',!A.step(z,v,i))
   }));break
  case 2:
   msg='还有 '+a.toString(2).replaceAll('0','').length+' 团火星'
   board=group('embers',items(9,i=>card(i,a&(1<<i)?pic('flame'):aidIcon(2),a&(1<<i)?'burning':'')))
   break
  case 3:
   msg='已渡过 '+(a%5)+' / 4 片雾'
   board=group('river',items(15,i=>'<span class="'+(i===a?'here':'')+'">'+(i===a?pic('boat'):i===9?pic('token5'):A.rocks.includes(i)?aidIcon(3):i%5===4?'岸':'﹏')+'</span>'))+group('helm',['↗ 向上','→ 直行','↘ 向下'].map((x,i)=>card(i,x,'',!A.step(z,v,i))).join(''))
   break
  case 4:
   msg=c>=0?'声音不同，点另一枚沙印继续。':'已配对 '+(a.toString(2).replaceAll('0','').length/2)+' / 3'
   board=group('chimes',items(6,i=>{
    const k=A.bells[i],paired=!!(a&(1<<i)),face=paired||b===i||c===i
    return card(i,face?pic(['ink_moon','ink_sun','ink_leaf'][k])+'<b>'+['月','日','叶'][k]+'</b>':pic('token4'),paired?'lockIn':face?'turned':'',paired||c<0&&i===b)
   }))
   break
  case 5:{
   const names=['咚','嗒','当']
   msg='合奏 '+a+' / '+A.score.length+' 拍'
   board=group('drumNotes',A.score.map((n,i)=>'<b class="'+(a>i?'beat':a===i?'current':'')+'">'+names[n]+'</b>').join(''))+group('rhythm',items(3,i=>card(i,'<span>'+names[i]+'</span>','drum drum'+i)))
   extra=btn('drums',ic('sound',18)+' 听鼓谱','btn')
   break
  }
  case 6:
   msg='拼好的纸片 '+v.filter(x=>!x).length+' / 4'
   board=group('cutout',items(4,i=>card(i,`<span style="transform:rotate(${v[i]*90}deg);background-image:url('${url(portrait(t.want,g.pets[t.want].star))}');background-position:${i%2*100}% ${Math.floor(i/2)*100}%"></span>`,v[i]===0?'straight':'')))
   break
  case 7:
   msg='大壶还需量准四盏　·　现在有 '+b+' 盏'
   board=group('pour',meter(a,3)+meter(b,5))+group('waterActions',['装满小杯','装满大壶','小杯倒入壶','大壶倒入杯','倒空小杯','倒空大壶'].map((x,i)=>card(i,x,'',!A.step(z,v,i))).join(''))
   break
  case 8:
   msg='每座炉子都应有三粒火种。'
   board=group('ovens',items(3,i=>card(i,'<span class="cinders">'+items(v[i],()=>pic('flame'))+'</span>'+pic('burner')+'<b>'+v[i]+' 粒</b>','',v[i]<2)))
   break
  case 9:{
   const poem=A.poems[Math.min(a,3)]
   msg='题名 '+a+' / 4'
   board='<p class="poem">'+poem[0]+'</p>'+group('names',items(3,i=>card(i,pic(poem[1][i])+'<b>'+D[poem[1][i]].name+'</b>',ready&&poem[1][i]===poem[2]?'chosen':'')))
   break
  }
 }
 return box(title,'支线　·　'+t.name+'　·　'+t.npc+(p.replay?'　·　重温':''),`<div class="commission"><div><div class="aidPal" style="background-image:url('${url('sky'+z)}')">${likeness(g,t.want)}<b>${d.name}</b></div>
 <p>${goal}</p><small>${p.replay?'重温不重复获得奖励':'完成后开启'+secrets[z].name+'的月门'}</small></div>
 <section class="aidBoard">${board}<span class="assistMessage ${p.say?'advice':''}">${ready?after:p.say||msg}</span></section></div>
 ${row(btn('back','稍后'),extra,ready?primary('aidFinish',p.replay?'收起回忆':'交付委托'):btn('aidUndo','退一步','','',p.steps.length<2)+btn('aidReset','重来')+primary('aidHint','提示'))}`,'wide assistance')
}

// Charcoal and submerged limestone have distinct silhouettes, so a spent
// ember and an obstacle are never confused with a collectible spirit stone.
function aidIcon(z){
 return '<svg width="85" height="64" viewBox="0 0 96 72" fill="none" aria-hidden="true">'+(z===2?
 '<ellipse cx="46" cy="56" rx="39" ry="9" fill="#071b29"/><path d="m10 52 14-19 28-3 13 14 5 12-42 2z" fill="#334454" stroke="#969b93" stroke-width="1.6"/><path d="m15 49 13-8 15 5 14 7H26z" fill="#6f8080"/><path d="m33 40 9-15 24-7 12 7 6 16-19 12-13-4z" fill="#2e333d" stroke="#969b93" stroke-width="1.6"/><path d="m42 26 22-6 11 6-20 6-5 10-13-4z" fill="#72767a"/><path d="m58 34 8-5 5 8-7 4-5 8m-37 5 6-6 6 4" stroke="#191d2c" stroke-width="3"/><path d="M34 30q-10-8 2-14t-3-10m17 11q7-5 2-11" stroke="#91b0ba" stroke-width="2.3" stroke-linecap="round"/>':
 '<ellipse cx="48" cy="55" rx="44" ry="9" fill="#103449"/><path d="m6 54 14-20 9-4 8-13 4 7L53 6l7 5 6 27 9-10 13 25-36 5z" fill="#334452" stroke="#a8bdc5" stroke-width="1.6"/><path d="m50 54 4-45-16 27-2 16zM9 53l12-17 8-4-2 15zm52 0 13-22 2 16z" fill="#7d95a0"/><path d="m57 20 6 19-9 11 4-17m-25 8 5-11-4 17" fill="#152937"/><path d="M5 51q4-4 11 0t15 1m-13 5h12m5 3q10-4 17-1t13-2m2-5q6-3 12-1t13-2" stroke="#83d4dc" stroke-width="2.2" stroke-linecap="round"/>')+'</svg>'
}
