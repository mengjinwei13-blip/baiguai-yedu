"""Compile independent, animated Chinese bestiary designs to the game sprite set.

Run with the art environment from the project root:
    python art/pet_forms.py              # all 64 species, four stages
    python art/pet_forms.py 4 51         # only two species
    python art/pet_forms.py 4 --proof    # preview, leave the game unchanged
"""
from pet_brush import *
from PIL import ImageDraw, ImageFont
import argparse, json
from concurrent.futures import ProcessPoolExecutor
import pet_water, pet_earth, pet_sky, pet_spirit, pet_flame, pet_rare

def poses(i):
    fancy=i==0 or i>=51 or i%5 in (0,4)
    walk=8 if fancy else 6
    yield '',0,0
    for n in range(walk):yield 'w',n,n/walk
    for n,t in enumerate([.48,1]):yield 'p',n,t
    for n,t in enumerate([.33,.71,1] if fancy else [.49,1]):yield 'a',n,t

def paint(i,r,pose,box=None):
    # Record resolution-independent drawing commands before the final export.
    key,n,t=pose
    q.set(i,r,key,t)
    c.resetMatrix()
    c.clear(0)
    if box is None:
        mult=.72
        size=(round(1300*mult),round(1125*mult))
        c.scale(mult,mult);c.translate(650,815)
    else:
        left,top,w,h=box
        mult=min(3.15,1440/max(w,h))
        if key=='w':mult=min(mult,680/max(w,h))
        size=(round(w*mult),round(h*mult))
        c.scale(mult,mult);c.translate(-left,-top)
    with tr():
        artists[i]()
    pix=slab.makeImageSnapshot(sk.IRect.MakeWH(*size)).toarray(
        colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kUnpremul_AlphaType)
    im=Image.fromarray(pix)
    if box is not None:return im
    l,t,r1,b=im.getchannel('A').point(lambda x:255 if x>33 else 0).getbbox()
    if min(l,t,size[0]-r1,size[1]-b)<5:raise ValueError(f"check silhouette {i=} {r=} {pose=} {(l,t,r1,b)}")
    return (math.floor(l/mult)-650,math.floor(t/mult)-815,math.ceil(r1/mult)-650,math.ceil(b/mult)-815)

def clipbox(i,rank):
    # A single frame of reference for all poses. Without this, an animated wing
    # changes the apparent size of the whole animal and the contact point slides.
    bounds=[paint(i,rank,v) for v in poses(i)]
    l,t,r,b=zip(*bounds)
    return [min(l)-4,min(t)-4,max(r)-min(l)+8,max(b)-min(t)+8]

def name(i,r,pose):
    key,n,t=pose
    if not key:return f'm{i:02}'+(f's{r}' if r else '')
    return f'mot{i:02}s{r}{key}{n}'

def render(args):
    i,test,path=args
    results=[]
    for r in range(4):
        box=clipbox(i,r)
        row=dict(id=i,star=r,box=box,files=[])
        for v in poses(i):
            key,n,t=v
            if test and not (key=='' or r in (0,3) and (key=='a' and t==1 or key=='p' and t==1 or key=='w' and n in (1,4))):continue
            im=paint(i,r,v,box)
            w,h=(box[2],box[3])
            dimension,quality={'w':(176,78),'p':(320,81),'a':(320,81),'':(476,89)}[key]
            if w>h:target=(dimension,round(dimension*h/w))
            else:target=(round(dimension*w/h),dimension)
            im=im.resize(target,Image.Resampling.LANCZOS)
            # Keep anti-aliased outlines, discard almost-transparent filter ringing.
            trim,quant=(8,8) if key=='w' else (5,4)
            im.putalpha(im.getchannel('A').point(lambda x:0 if x<trim else 255 if x>255-trim else round(x/quant)*quant))
            dst=path/(name(i,r,v)+'.webp')
            tmp=dst.with_suffix('.tmp')
            im.save(tmp,'WEBP',quality=quality,method=4)
            tmp.replace(dst)
            row['files'].append((dst.name,dst.stat().st_size))
        results.append(row)
    return results

def proof(ids,src,dst,action=False,cell=292):
    rows=len(ids)
    col=5 if action else 4
    w=cell*col;h=rows*cell
    sheet=Image.new('RGB',(w,h),'#192f39');d=ImageDraw.Draw(sheet)
    ft=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',18)
    for y,i in enumerate(ids):
        for x in range(col):
            d.rectangle((x*cell+1,y*cell+1,(x+1)*cell-1,(y+1)*cell-1),fill='#112734' if (x+y)%2 else '#1b3542')
            r=3 if action else x
            if action:
                k=['','w','w','p','a'][x]
                idx=[0,1,4,1,None][x]
                frame=[p for p in poses(i) if p[0]==k and (idx is None or idx==p[1])][-1]
            else:frame=('',0,0)
            n=name(i,r,frame)
            im=Image.open(src/(n+'.webp')).convert('RGBA')
            f=min((cell-10)/im.width,(cell-30)/im.height)
            im=im.resize((round(im.width*f),round(im.height*f)),Image.Resampling.LANCZOS)
            sheet.paste(im,(x*cell+(cell-im.width)//2,y*cell+24+(cell-27-im.height)//2),im)
            d.text((x*cell+8,y*cell+4),str(i)+' '+legacy.DEX[i]['name']+' '+(n if action else str(r)),font=ft,fill='#ffda8a')
    sheet.save(dst,quality=92,subsampling=0)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('ids',nargs='*',type=int)
    p.add_argument('--proof',action='store_true')
    p.add_argument('--sheet',default='species')
    p.add_argument('--jobs',type=int,default=3)
    p.add_argument('--view',action='store_true')
    p.add_argument('--cell',type=int,default=320)
    a=p.parse_args()
    ids=a.ids or list(range(64))
    qc=ROOT/'qa'/'pet-art';qc.mkdir(exist_ok=True,parents=True)
    output=qc/'proof' if a.proof else OUT
    output.mkdir(exist_ok=True,parents=True)
    if not a.view:
        batch=[(i,a.proof,output) for i in ids]
        if a.jobs>1 and len(ids)>1:
            with ProcessPoolExecutor(a.jobs) as executor:
                sets=[]
                for row in executor.map(render,batch):
                    sets.append(row)
                    print(row[0]['id'],sum(n for r in row for key,n in r['files']),flush=True)
        else:sets=[render(arg) for arg in batch]
        total=sum(n for s in sets for r in s for key,n in r['files'])
        print(f'{len(ids)} species {total:,} bytes')
        (qc/(a.sheet+'.json')).write_text(json.dumps(sets),encoding='utf8')
    if a.sheet!='skip':
        for j in range(0,len(ids),6):
            part=ids[j:j+6]
            sub=('-'+str(j//6+1)) if len(ids)>6 else ''
            for action in (False,True):
                proof(part,output,qc/(a.sheet+sub+('-poses' if action else '')+'.jpg'),action,a.cell)


