from pathlib import Path as File
import numpy as np, skia as sk, random, math, re, os, sys
from PIL import Image
from math import sin,cos,pi,sqrt,atan2,degrees
from contextlib import contextmanager
from functools import lru_cache
ROOT=File(__file__).resolve().parent.parent
OUT=ROOT/'game'/'images'
OUT.mkdir(parents=True,exist_ok=True)
W,H=1600,900
S=1.6
slab=sk.Surface(5632 if os.getenv("LAND") else round(W*S),round(H*S))
c=slab.getCanvas()
c.scale(S,S)
U=random.uniform
I=random.randint
ch=random.choice
def seed(n):random.seed(n)
ink='0d222b'; black='091923';cream='fff2ca';gold='f2c579';red='d23e26';mint='94dbc3';ivory='f5e5bb'
def col(v):
 if type(v)!=str:return v
 v=v.lstrip('#')
 return int(v[6:8]+v[:6],16) if len(v)==8 else int('FF'+v,16)
def a(h,t):return h[:6]+('%02x'%min(255,max(0,round(t*255))))
def mix(s,t,f):return ''.join('%02x'%int(int(s[i:i+2],16)*(1-f)+int(t[i:i+2],16)*f) for i in [0,2,4])
def grad(x,y,u,v,*cc):
 return sk.GradientShader.MakeLinear([(x,y),(u,v)],[col(q) for q in cc])
def radial(x,y,r,*cc):
 return sk.GradientShader.MakeRadial((x,y),r,[col(q) for q in cc])
def paint(cl,w=0,add=False):
 p=sk.Paint(AntiAlias=True)
 if isinstance(cl,sk.Shader):p.setShader(cl)
 else:p.setColor(col(cl))
 if w:p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(sk.Paint.kRound_Cap);p.setStrokeJoin(sk.Paint.kRound_Join)
 if add:p.setBlendMode(sk.BlendMode.kPlus)
 return p
def path(s):
 if isinstance(s,sk.Path):return s
 p=sk.Path()
 if not isinstance(s,str):
  p.moveTo(*s[0])
  for i,j in s[1:]:p.lineTo(i,j)
  return p
 it=iter(re.findall(r'[MLCQZ]|-?\d*\.?\d+',s))
 for op in it:
  if op=='Z':p.close();continue
  if op not in 'MLQC':p.lineTo(float(op),float(next(it)));continue
  args=[float(next(it)) for _ in range(dict(M=2,L=2,Q=4,C=6)[op])]
  {'M':p.moveTo,'L':p.lineTo,'C':p.cubicTo,'Q':p.quadTo}[op](*args)
 return p
def P(d,f=None,o=None,w=1):
 p=path(d)
 if f is not None:c.drawPath(p,paint(f))
 if o is not None:c.drawPath(p,paint(o,w))
def L(d,f,w=1):P(d,None,f,w)
def ln(x,y,u,v,f,w=1):c.drawLine(x,y,u,v,paint(f,w))
def E(x,y,rx,ry,f=None,o=None,w=1):
 r=sk.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry)
 if f is not None:c.drawOval(r,paint(f))
 if o is not None:c.drawOval(r,paint(o,w))
def O(x,y,r,f=None,o=None,w=1):E(x,y,r,r,f,o,w)
def glow(x,y,r,f,t=.4,stretch=1):
 with tr(x,y,1,stretch):
  c.drawCircle(0,0,r,paint(radial(0,0,r,a(f,t),a(f,t*.43),a(f,t*.1),a(f,0)),add=True))
def R(x,y,w,h,f):c.drawRect(sk.Rect.MakeXYWH(x,y,w,h),paint(f))
@contextmanager
def tr(x=0,y=0,s=1,sy=None,rot=0):
 c.save();c.translate(x,y)
 if rot:c.rotate(rot)
 c.scale(s,s if sy is None else sy)
 try:yield
 finally:c.restore()
@contextmanager
def clip(d):
 c.save();c.clipPath(path(d),True)
 try:yield
 finally:c.restore()
def leaf(x,y,u,v,th,f,bend=0):
 k=atan2(v-y,u-x);dx,dy=(u-x)/2,(v-y)/2
 nx,ny=-sin(k),cos(k)
 p=sk.Path();p.moveTo(x,y);p.quadTo(x+dx+(th+bend)*nx,y+dy+(th+bend)*ny,u,v);p.quadTo(x+dx+(bend-th)*nx,y+dy+(bend-th)*ny,x,y)
 P(p,f)
def spark(x,y,r,f):
 leaf(x,y-r,x,y+r,r*.26,f);leaf(x-r*.8,y,x+r*.8,y,r*.26,f);O(x,y,r*.21,f)
fontpaths={'ma':'ma.ttf','zhi':'zhi.ttf','ui':'msyh.ttc','uiB':'msyhbd.ttc','kai':'simkai.ttf','song':'NotoSerifSC-VF.ttf','num':'georgia.ttf','b':'georgiab.ttf','sans':'Dengb.ttf'}
faces={k:sk.Typeface.MakeFromFile(str(ROOT/'art'/'fonts'/v) if k in ('ma','zhi') else 'C:/Windows/Fonts/'+v) for k,v in fontpaths.items()}
@lru_cache(None)
def font(k,t):
 ft=sk.Font(faces[k],t);ft.setSubpixel(True);ft.setHinting(sk.FontHinting.kNone);ft.setEdging(sk.Font.Edging.kAntiAlias);return ft
def T(x,y,msg,n,f=cream,k='ui',al='l',sp=0,shadow=0):
 ft=font(k,n)
 if 0 in ft.textToGlyphs(msg):
  ft=font('uiB' if k in ('ma','zhi') else 'ui',n)
  if 0 in ft.textToGlyphs(msg):print('MISSING',msg)
 width=ft.measureText(msg)+sp*(len(msg)-1)
 x-=width*{'l':0,'m':.5,'r':1}[al]
 if shadow:T(x+1,y+2,msg,n,'08111beb',k,'l',sp)
 if not sp:c.drawString(msg,x,y,ft,paint(f))
 else:
  for i in msg:
   c.drawString(i,x,y,ft,paint(f));x+=ft.measureText(i)+sp
def vt(x,y,msg,n,f=cream,k='ma',gap=0):
 for j,q in enumerate(msg):T(x,y+j*(n+gap),q,n,f,k,'m')
def seal(x,y,t='夜渡',size=42):
 with tr(x,y,size/42,rot=-5):
  h=40*len(t)
  d=[(0,0),(39,1),(41,h-3),(37,h),(1,h-1),(0,0)]
  P(d,'b9321d',red,2);vt(20,33,t,33,'fff1c2','ma',6)
  for i in range(120):O(U(0,40),U(0,h),U(.2,1.6),ch(['ffc69654','ac281789','fff1c244']))
