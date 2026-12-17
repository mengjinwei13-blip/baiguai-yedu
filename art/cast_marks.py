"""Vector brush ornaments for the spell compositor, and the 3D lantern plates."""
from paint import *
from PIL import ImageEnhance
def shape(name):
 blank(600,600,2)
 with tr(150,150):
  f=grad(-30,-125,50,125,'fff9db','ffdd86','db802f')
  jade=grad(-100,-80,80,90,'ffffff','8fffe0','229089')
  fire=grad(0,-124,0,124,'fff2b0','ffa030','e53920')
  sea=grad(-60,-110,82,100,'ffffff','88f7ff','2670c5')
  if name=='thorn':
   P('M-20 105 Q40 56 -32 17 Q-93 -30 57 -130 Q-30 -30 18 4 Q81 53 -20 105',jade,cream,3)
   P('M-19 -14L-111 -48Q-34 -53 -23 -39 M30 59 L105 -4Q33 8 17 23','b6ef94',cream,2)
   L('M-34 -21Q-40 -52 12 -83 M3 19Q39 58 8 75',cream,3)
  elif name=='shard':
   P('M-110 42 L-94 -65 -9 -123 77 -62 106 28 49 103 -58 91Z',f,cream,4)
   P('M-110 42L-9 -17 -9 -123 -94 -65Z','c28239')
   P('M-9 -17L77 -62 106 28 49 103Z','9f5525')
   L('M-109 42L-9 -17 -9 -123 M77 -62L-9 -17 49 103 M-36 -99L-74 -63 -76 -44',cream,5)
  elif name in ['drop','pearl']:
   if name=='drop':P('M0 -134 C-20 -75 -88 -34 -81 32 C-71 139 64 125 75 38 Q80 -14 0 -134',radial(-31,0,125,cream,'87eaff','1462bd'),cream,5)
   else:
    O(0,0,91,radial(-35,-36,131,'fffffd','acfff6','77b3d2','b99ff0'),cream,5)
    E(0,0,132,46,None,'ffefb4',3)
   E(-39,-7,11,26,'ffffff')
   L('M-23 67 Q33 84 59 34','edffff',4)
   spark(70,-60,36,cream)
  elif name=='flame':
   P('M0 -128Q62 -52 42 -7L85 -42C114 32 82 111 0 118C-97 106 -116 26 -72 -33L-52 -4Q-72 -48 -44 -75Q-49 -37 -30 -32Q8 -87 0 -128',fire,'ffd790',4)
   P('M21 -44Q38 2 23 27L52 10Q76 80 -3 107Q-84 80 -40 4 Q-37 30 -20 40Q5 19 21 -44','fff1a5')
   P('M3 36 Q46 87 -4 103Q-31 84 3 36','ffffff')
  elif name in ['blade','spear','fang','claw']:
   if name in ['blade','spear']:
    P('M0 -141 L32 -40 18 58 -18 58 -32 -40Z',sea if name=='spear' else f,cream,4)
    P('M0 -141 L0 54 -16 54 -31 -40Z',cream)
    P('M-57 28Q-11 66 0 30 Q10 65 57 28 L43 70 7 77 7 128 -7 128 -7 77 -43 70Z',f,cream,4)
    O(0,60,12,'1a7779',cream,4)
   else:
    for i in ([-1,0,1] if name=='claw' else [0]):
     with tr(i*46,i*9,1-.11*abs(i),rot=9*i):
      P('M-45 -120Q64 -69 4 116Q56 -12 -45 -120',grad(0,-120,0,116,'fffffff1','f8efdb','ffd99033'),cream,3)
      L('M-45 -120Q60 -72 4 116',cream,11 if name=='claw' else 23)
  elif name=='comet':
   for i in range(-2,3):
    leaf(0,77,i*32,-111+16*abs(i),26-5*abs(i),grad(0,77,0,-106,cream,'c6b3fc00'))
   spark(0,60,68,cream);O(0,60,16,'ffffff')
  elif name=='bell':
   P('M-93 52Q-47 5 -56 -38Q-45 -88 0 -88 Q55 -79 56 -39Q51 4 93 52Z',f,cream,3)
   E(0,52,94,21,'903627',cream,5);O(0,64,27,f,cream,4)
   O(0,-91,19,None,cream,7)
   L('M-64 15Q0 -8 63 15 M-56 -25L-24 -4 0 -36 28 -4 55 -25','af5f25',7)
   O(0,-32,11,'69dcbe',cream,4)
  elif name in ['jade','shell','snow','sun','moon','chime']:
   if name=='moon':
    O(0,0,98,radial(-17,-27,123,'fffff1','ffde9e','e5b064'),cream,5)
    L('M-64 9Q-3 -5 30 23Q2 5 22 -10 Q55 -34 63 -8 Q98 -16 111 19 M-89 38Q-47 21 -11 38 L74 38',cream,6)
   elif name=='sun':
    for j in range(12):
     with tr(rot=j*30):P('M0 -138L24 -72 -24 -72Z',f,cream,2)
    O(0,0,84,radial(0,0,90,'fffff0','ffd069','f06925'),cream,6)
    O(0,0,64,None,cream,2)
   elif name in ['snow','shell']:
    for j in range(6):
     with tr(rot=j*60):
      if name=='snow':
       L('M0 0L0 -112 M-32 -91L0 -57 32 -91',cream,8)
       P('M0 -133L-10 -99 0 -93 10 -99Z',sea,cream,3)
      else:P('M-26 -51L-51 -97 0 -120 51 -97 26 -51Z',jade,cream,4)
    P('M-45 0L-23 -39 23 -39 45 0 23 39 -23 39Z',sea if name=='snow' else jade,cream,5)
   else:
    for r,w in [(116,3),(96,9),(83,2),(52,5)]:O(0,0,r,None,cream,w)
    for j in range(8):
     with tr(rot=j*45):
      if name=='jade':P('M0 -138L19 -98 0 -65 -19 -98Z',jade,cream,2)
      else:L('M-31 -71L-21 -54 21 -54 31 -71',cream,4)
    spark(0,0,45,cream)
  elif name in ['leaf','petal','feather']:
   q='M-16 113Q-147 6 22 -124Q126 -14 -16 113' if name!='feather' else 'M-68 119Q-122 -33 93 -124L64 -62 80 -69 56 -4 40 -11 Q21 87 -68 119'
   P(q,{'leaf':jade,'petal':grad(0,-121,0,101,'fde5e3','ff9192','ed6157'),'feather':f}[name],cream,4)
   if name=='feather':L('M-90 140L73 -97 M-44 66L1 45 M-18 33L-27 -7',cream,5)
   else:L('M-16 117Q-55 34 21 -96 M-16 -24L-45 -33 M-37 21L39 -17',cream,3)
  elif name in ['gust','wave']:
   P('M-137 52Q-55 75 -31 -41C9 -170 166 -98 98 -44Q60 -16 44 -66 Q28 -20 82 4 Q47 20 21 -4 Q30 44 112 59Q54 97 -99 78Z',sea if name=='wave' else jade,cream,4)
   L('M-137 52Q-49 52 -29 -47Q0 -118 79 -92 M-78 87Q60 118 132 47 M-92 25Q-60 2 -61 -33',cream,5)
   for x,y in [(-80,-53),(-36,-92),(107,-7),(126,-82)]:O(x,y,8,cream)
  elif name=='sand':
   for j in range(18):
    x,y,r=U(-87,90),U(-100,90),U(8,26)
    P([(x,y-r),(x+r,y-2),(x,y+r),(x-r*.8,y+2),(x,y-r)],f,cream,2)
  elif name=='letter':
   P('M-96 -77L94 -77 94 72 -96 72Z',f,cream,5)
   L('M-94 -63 L0 16 94 -63 M-90 68L-22 6 M87 68L22 5','bb6e23',6)
   O(0,12,26,'bd432d',cream,4);spark(0,12,17,cream)
  elif name=='boat':
   P('M-137 6Q-51 63 135 7L83 79 -92 79Z',f,cream,4)
   P('M-5 -127 L-5 9 -102 9 Q-63 -71 -5 -127 M7 -87Q52 -37 77 4L7 4Z',cream,'86eadd',3)
   L('M-106 93Q-58 115 0 92 Q58 113 118 86',cream,6)
  elif name=='bolt':
   P('M10 -136L84 -136 15 -30 81 -30 -49 134 -15 24 -87 24Z',f,cream,6)
   P('M10 -136L41 -136 -37 -5 -4 -5 -49 134 -15 24 -87 24Z',cream)
  elif name=='mask':
   P('M-97 -103L-34 -81 0 -98 36 -81 97 -103 77 44 0 121 -77 44Z',cream,'ec7144',4)
   for i in [-1,1]:
    with tr(0,0,i,1):
     P('M12 18L71 -26Q61 41 12 18','9a2828')
     L('M22 -19L59 -70 M17 47L41 59',fire,6)
  elif name=='chain':
   for i in range(-1,2):
    E(0,i*67,31,56,None,cream,15)
    E(0,i*67,35,57,None,'e6945c',3)
  else:raise KeyError(name)
 dump(picture(600,600),'ink_'+name,240,0,93,False)
def print_frame():
 full=Image.new('RGB',(1120,640),'#102a36')
 for n,s in enumerate(items):
  shape(s)
  k=Image.open(OUT/('ink_'+s+'.webp')).resize((150,150))
  full.paste(k,(n%7*160,n//7*160),k)
 full.save(ROOT/'qa'/'cast-marks.jpg',quality=93)
def lights():
 files=sorted((ROOT/'models'/'bloom').glob('lit*.png'))
 assert len(files)==48
 for i,file in enumerate(files):
  pix=Image.open(file).convert('RGBA')
  pix=ImageEnhance.Color(pix).enhance(1.26)
  pix=ImageEnhance.Contrast(pix).enhance(1.09)
  dump(pix,'bloom'+str(i),374,0,90,False)
items='thorn shard drop flame blade comet claw bell jade sand moon petal wave chime sun fang pearl shell gust letter leaf feather boat bolt mask chain spear snow'.split()
if __name__=='__main__':
 seed(5721)
 print_frame()
 lights()

