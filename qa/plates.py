"""Assemble a spoiler-marked monster guide and a montage of uncropped release frames."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance
from functools import lru_cache
from subprocess import check_output
import json, sys, os

ROOT=Path(__file__).resolve().parents[1]
os.chdir(ROOT)
art=Path('game/images')
shots=Path('实机截图')
ink='#102b32'
cream='#ffedc6'
gold='#e7bd77'
red='#ac3224'
jade='#215b55'
fonts={'brush':'art/fonts/ma.ttf','dry':'art/fonts/zhi.ttf','sans':'C:/Windows/Fonts/msyh.ttc','bold':'C:/Windows/Fonts/msyhbd.ttc','kai':'C:/Windows/Fonts/simkai.ttf','digits':'C:/Windows/Fonts/georgia.ttf'}
@lru_cache(None)
def font(k,n):
    return ImageFont.truetype(fonts[k],n)
@lru_cache(None)
def glyphs(k):
    from fontTools.ttLib import TTFont
    return set(TTFont(fonts[k],fontNumber=0).getBestCmap())
def write(draw,xy,txt,n,color=ink,face='sans',anchor='mm',sh=0):
    if not all(ord(ch) in glyphs(face) or ch.isspace() for ch in txt):face='kai'
    assert all(ord(ch) in glyphs(face) or ch.isspace() for ch in txt),txt
    f=font(face,n)
    if sh:draw.text((xy[0]+2,xy[1]+sh),txt,'#091b21',f,anchor=anchor)
    draw.text(xy,txt,color,f,anchor=anchor)
def im(k):
    return Image.open(art/(k+'.webp'))
def place(base,item,x,y,w,h):
    img=im(item).convert('RGBA')
    img.thumbnail((w,h),Image.Resampling.LANCZOS)
    base.paste(img,(x-img.width//2,y-img.height//2),img)
def diamond(draw,x,y,r,color):
    draw.polygon([(x-r,y),(x,y-r),(x+r,y),(x,y+r)],color)
def lineup():
    source=check_output(['node','--input-type=module','-e',"import {towns,species,secrets,elements,darkColors} from './src/lore.js';import {keepers} from './src/keepers.js';console.log(JSON.stringify({towns,species,secrets,elements,darkColors,keepers}))"])
    book=json.loads(source.decode('utf8'))
    mons=book['species'];zones=book['towns'];side=book['secrets']
    W,H=2352,4000
    out=Image.new('RGB',(W,H),ink)
    paper=im('paper').resize((W-80,1296),Image.Resampling.LANCZOS)
    for y in (410,1706,3002):out.paste(paper,(40,y))
    cut=ImageOps.fit(im('sky0'),(W-80,375),centering=(.46,.28))
    cut=ImageEnhance.Brightness(cut).enhance(.67)
    out.paste(cut,(40,35))
    d=ImageDraw.Draw(out,'RGBA')
    d.rectangle((40,35,2312,410),'#00253140')
    d.rectangle((40,410,2312,489),ink)
    d.rectangle((40,3427,2312,4000),ink)
    d.rectangle((0,3965,2352,4000),ink)
    def rule(y,l=72,r=2280,c='#92723f9f',w=2):
        d.line((l,y,r,y),c,w)
    def frame(l,t,r,b,c=gold,w=2):
        d.rectangle((l,t,r,b),outline=c,width=w)
    frame(26,22,W-26,H-22,'#b78b51',2)
    frame(39,34,W-39,H-34,'#dcaf68',2)
    for x in [39,W-39]:
        for y in [34,H-34]:diamond(d,x,y,10,gold)
    write(d,(115,90),'归 灯 卷    /    十 境 行 记',34,gold,'bold','lm',2)
    write(d,(87,222),'百怪夜渡',203,cream,'dry','lm',4)
    write(d,(981,223),'寻妖图谱',88,cream,'brush','mm',4)
    write(d,(116,348),'六十四种妖灵的出没地、属性与绝技',38,'#ffde9f','kai','lm',2)
    place(out,'hero',1470,217,390,334)
    place(out,'m00',1802,276,236,198)
    write(d,(2094,169),'讙',101,cream,'brush','mm',3)
    write(d,(2094,264),'初始伙伴  ·  木',36,cream,'bold','mm',3)
    write(d,(2094,325),'01   /   百声啸',31,gold,'sans','mm',2)
    write(d,(285,446),'主 境   /   秘 境',33,cream,'bold')
    rule(447,552,875,'#ccaa69af');rule(447,1374,1686,'#ccaa69af')
    write(d,(1124,446),'沿 途 妖 灵',37,cream,'brush')
    write(d,(1851,446),'压  轴',37,'#ffc59e','brush')
    write(d,(2140,446),'隐  世',37,'#99e8cf','brush')
    for i,z in enumerate(zones):
        y=489+i*293
        if i%2:d.rectangle((41,y,2310,y+292),'#aa742212')
        if i:rule(y)
        for j,c in [(4,'#b6371d0d'),(5,'#0a776b12')]:
            x=546+j*290
            d.rectangle((x,y+1,x+289,y+291),c)
            d.line((x,y+4,x,y+289),'#b0855377',2)
            diamond(d,x,y+147,7,'#a37848')
        sky=im('sky'+str(i))
        cx=(.41,.6,.38,.41,.68,.69,.38,.46,.37,.5)[i]
        part=ImageOps.fit(sky,(440,243),centering=(cx,.44))
        part=ImageEnhance.Brightness(part).enhance(.56)
        out.paste(part,(74,y+25))
        frame(74,y+25,514,y+268,'#77522c',3)
        frame(81,y+32,507,y+261,'#f7dca788',2)
        d.rounded_rectangle((99,y+48,165,y+105),6,red)
        write(d,(132,y+75),str(i+1).zfill(2),32,cream,'digits')
        write(d,(188,y+81),z['name'],57,cream,'brush','lm',3)
        write(d,(106,y+160),f"{z['lo']}–{z['hi']} 级  ·  {book['keepers'][i]['name']} {z['boss']} 级",29,cream,'bold','lm',2)
        write(d,(106,y+218),f"秘境   {side[i]['name']}   {z['boss']} 级",31,'#b8f6ea','sans','lm',2)
        for j,k in enumerate([i*5+v for v in range(1,6)]+[51+i]):
            mon=mons[k]
            x=691+290*j
            place(out,'m%02d'%k,x,y+104,222,160)
            color=book['darkColors'][mon['el']]
            name=mon['name']
            n=len(name)
            l=x-(n*43+54)//2
            d.ellipse((l,y+190,l+42,y+232),fill=color)
            write(d,(l+21,y+210),book['elements'][mon['el']],32,cream,'brush')
            write(d,(l+54,y+213),name,43,ink,'brush','lm')
            write(d,(x,y+255),f"{k+1:02d}    {mon['sig']}",27,'#71502c','sans')
    write(d,(98,3490),'无 相',53,'#e6d7ff','brush','lm')
    write(d,(316,3494),'不克制五行，亦不受五行克制。',37,cream,'kai','lm')
    write(d,(2255,3494),'完成当地委托，穿过月门，寻齐两件信物，向莲灯许愿。',34,'#b6e0da','kai','rm')
    for j,i in enumerate((0,4,9)):
        k=side[i]['neutral'];z=zones[i];mon=mons[k]
        l=82+j*735
        d.rounded_rectangle((l,3565,l+707,3848),20,fill='#20394b',outline='#c9b89980',width=2)
        place(out,'m%02d'%k,l+157,3705,268,231)
        write(d,(l+326,3635),mon['name'],54,cream,'brush','lm')
        write(d,(l+326,3712),f"{side[i]['name']}  ·  {z['boss']+1} 级",33,'#d4bdf6','bold','lm')
        write(d,(l+326,3784),f"{k+1:02d}    {mon['sig']}",31,gold,'sans','lm')
    write(d,(98,3906),'木克土　　土克水　　水克火　　火克金　　金克木',36,cream,'brush','lm')
    write(d,(2253,3906),'每位守灯师携三名伙伴。初胜后，压轴伙伴自愿与你结契。',33,'#aee2d4','kai','rm')
    out.save('docs/十境寻妖图谱.jpg',quality=95,subsampling=0,optimize=True)
    out.thumbnail((1176,2000));out.save('qa/guide-preview.jpg',quality=93)
def montage():
    w,h=1152,648
    pad,gap=27,16
    W,H=2*w+gap+pad*2,3*h+gap*2+pad*2
    out=Image.new('RGB',(W,H),'#0b1b22')
    d=ImageDraw.Draw(out)
    d.rectangle((11,11,W-12,H-12),outline='#98754c',width=2)
    for i,n in enumerate([2,14,17,16,3,19]):
        p=next(shots.glob('%02d-*.jpg'%n))
        img=Image.open(p)
        assert img.width*9==img.height*16
        x,y=pad+i%2*(w+gap),pad+i//2*(h+gap)
        d.rectangle((x-1,y-1,x+w,y+h),outline='#ae854d')
        out.paste(img.resize((w,h),Image.Resampling.LANCZOS),(x,y))
    for y in [pad+h+gap//2,pad+h*2+gap*3//2]:diamond(d,W//2,y,10,gold)
    out.save(shots/'游戏实机总览.jpg',quality=94,subsampling=0,optimize=True)
    out.thumbnail((1190,1015));out.save('qa/gallery-preview.jpg',quality=92)
if __name__=='__main__':
    if '--screens' not in sys.argv:lineup()
    if '--guide' not in sys.argv:montage()

