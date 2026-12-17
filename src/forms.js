// Sprite names are mirrored by art/pet_forms.py. Keep numbers stable across saves.
const pad=id=>String(id).padStart(2,'0')
const rank=star=>Math.max(0,Math.min(3,star|0))
const ornate=id=>id===0||id>=51||id%5===4||id%5===0
const loopLength=id=>ornate(id)?8:6
const code={walk:'w',windup:'p',attack:'a'}
const frames=(id,pose)=>pose==='walk'?loopLength(id):pose==='attack'&&ornate(id)?3:2

export function formKey(id,star=0){
 const s=rank(star)
 return 'm'+pad(id)+(s?'s'+s:'')
}

export function motionKey(id,star=0,pose='walk',phase=0){
 if(!Object.hasOwn(code,pose))return formKey(id,star)
 const n=frames(id,pose)
 const f=pose==='walk'?phase-Math.floor(phase):Math.max(0,Math.min(1,phase))
 const i=Math.min(n-1,Math.floor((f||0)*n))
 return 'mot'+pad(id)+'s'+rank(star)+code[pose]+i
}

export function motionKeys(id,star=0,kind='all'){
 const list=[formKey(id,star)]
 for(const pose of Object.keys(code)){
  if(kind==='walk'&&pose!=='walk'||kind==='battle'&&pose==='walk')continue
  for(let i=0,n=frames(id,pose);i<n;i++)list.push(motionKey(id,star,pose,(i+.5)/n))
 }
 return list
}
