"""Creature paintings. The same contour is used for battle and the field."""
from actors import *
from paint import *
DEX=json.loads((ROOT/'art'/'dex.json').read_text('utf8'))
# coats with separate shadow, iris trim, contrasting markings
PALETTES=[
 'efe1bc cc7741 143443 e94523','ffe6d7 b7687e 78385d 35d8c5','59bcab 20636d 173247 f6b449','ffb444 df391e 772121 45d397','9ce8e0 3275a2 1e355a fdc259','83e6cb 267577 15334c e4492e',
 'c25435 7c2d2e 3c1e27 ffe1ab','a4d377 43835a 164439 f38469','ffcf62 d17c27 752d22 3bbeb8','47bbb2 1c6e8c 1b3857 fbc561','fff4d8 ecaf96 692143 cf2f2d',
 'ffbb58 e63e1f 702029 ffec88','d4a571 835041 351e2c 85d4bc','ed7438 b7331c 461d21 fbc767','324562 182333 081923 ffbd52','71cab4 217276 162c44 f63b19',
 'ffc89f ee867f 733662 f9f277','7873a2 463263 1e1836 f47658','eeac53 c05d32 532425 fff2db','ff7948 c52d28 3e2141 ffea8f','86f9dd 398caf 174057 e7ad69',
 'efb85b b56039 672432 df3722','ab7067 714257 3e2645 69e5de','eba34c ba4f29 481e24 f5d262','f7e3c3 9d9084 352330 ff4723','f7c456 d87325 552626 42cdb8',
 'ee9972 b53533 56203b f8d565','65d2ca 365888 191e4b b5eabf','4f9ba2 314564 131b35 fbd25c','8ed584 187466 1c3542 f5c566','558ca5 364477 161c39 ff9b42',
 'fff5bc f6bd68 5f2423 e42c29','ffe6da ae4673 321b3e 55dbc8','da4230 8f1b39 321532 ffc23c','dddfe4 535672 121729 5be7d5','4d77ae 1e3b77 141d37 fd8037',
 'fffbe9 d5c9e0 71385e ff7578','f4fbff 9ccee4 53669c 4bbdec','fff1ce 77aeae 203551 ffbd4b','334863 18233a 0d1423 ff6e2a','627193 214264 0e213b 80f1d0',
 '303143 221c2a 100f19 ff5b23','b54129 682126 2a1523 ffbc43','e1cfb8 b46655 491d2b e94622','473450 332239 110e1d ff6822','df3b22 962431 361728 ffca49',
 'fffcde a7cfd3 466c8a 40b3c9','df9753 a34e38 3b2440 f8e39d','6dcc98 297273 1c3a4a fdd06a','ff9460 d44a26 7a2930 ffd66b','ffde78 d1913a 693641 1bbbb9']
iv='fff0c9';D='101c2a';gx='ffce62'
def line(d,f,o=None,w=3):P(d,f,o or D,w)
def q(d):line(d,coat)
def eye(x,y,s=1,flip=1,angry=0):
 with tr(x,y,s*flip,s,rot=-8*flip*angry):
  line('M-18 -11Q0 -24 17 -13 Q21 4 4 14 Q-16 18 -18 -11Z',iv,D,2.6)
  O(2,-3,13,ink);O(2,-2,10,grad(0,-9,0,10,B,F));E(4,-4,5.5,10,ink)
  O(9,-10,4,'fffee6');O(-2,4,1.6,cream)
  if angry:
   P('M-29 -20Q-2 -18 21 -8L19 -3Q-3 -10 -22 -10Z',D)
   L('M-19 -19Q7 -12 16 -12',F,3)
  else:P('M-26 -20Q-3 -21 16 -14Q-4 -16 -19 -9Z',D)
def horn(x,y,k,r=0,f=gx):
 with tr(x,y,k,abs(k),rot=r):
  line('M-10 2Q16 -29 11 -73Q32 -41 12 7Q-1 13 -10 2Z',grad(4,-69,0,4,iv,f,'bd6734'),D,2.5)
  for j in range(3):L([(0+j*3,-9-j*8),(16+j*2,-5-j*8)],'70452e',1.7)
def antler(x,y,k,r=0):
 with tr(x,y,k,abs(k),rot=r):
  for d in ['M0 0Q-13 -44 -39 -58Q-70 -77 -64 -102 M-31 -51Q-18 -73 -26 -99 M-45 -62Q-67 -61 -83 -79 M-10 -28Q10 -40 10 -70']:
   L(d,D,12);L(d,gx,7);L(d,iv,2)
  for x1,y1 in [(-26,-98),(-64,-102),(-83,-79),(10,-70)]:O(x1,y1,4.1,cream)
def wing(x,y,s,r=0,t=0):
 with tr(x,y,s,abs(s),rot=r):
  for i in range(8):
   with tr(i*3-1,i*2,1-i*.058,rot=-i*9):
    line('M22 16Q-32 16 -95 -34 Q-175 -87 -167 -127 Q-133 -78 -74 -77 Q-1 -68 22 16Z',grad(-147,-112,0,8,C if i%2 else B,A,B),D,2.5)
    P('M-162 -109 Q-125 -77 -87 -75 L-117 -65 -91 -62 Q-119 -57 -129 -73Z',F)
    leaf(-156,-101,-10,-17,3.4,cream,-28)
  for i in range(6):
   with tr(-8,-4,.82-i*.04,rot=-i*16):
    line('M14 -5Q-36 -8 -65 -60Q14 -61 14 -5',A,D,2.3);leaf(-8,-20,-59,-53,11,F,9)
  O(1,3,16,C,gx,3);spark(1,3,11,F)
def sash(x,y,s):
 with tr(x,y,s):
  P('M0 0C-39 60 -121 -35 -169 40 Q-136 -37 -70 10 -65 0 Q-24 17 -19 -6Z',grad(-168,30,0,0,red,F,red),D,2)
  L('M-157 30 Q-135 -14 -85 6 Q-35 24 2 -4',gx,2)
  knot(0,0,1.84)
def flameHair(x,y,k,r=0):
 with tr(x,y,k,rot=r):
  line('M-11 0Q-62 -16 -79 -63 Q-59 -51 -47 -52Q-84 -93 -52 -128 Q-58 -91 -27 -87Q-40 -115 -7 -149Q-25 -91 -1 -76Q15 -54 2 -35L28 -52Q39 -15 -11 0Z',grad(0,-126,0,-11,F,'ff6327','c82e28'),D,2)
  P('M-9 -9Q-55 -29 -56 -45 Q-41 -32 -24 -31Q-47 -58 -37 -89Q-28 -59 -15 -63Q7 -50 -13 -36 L7 -42 Q3 -19 -9 -9Z','ffdd67')
  leaf(-7,-17,-25,-55,12,cream,-8)
def tails(x,y,n,k=1):
 for j in range(n):
  rot=(j-(n-1)/2)*(102/max(n-1,1))+(22 if n in [1,3] else 7)
  with tr(x,y,k*(1-.15*(j%2)),rot=rot):
   d='M0 1 Q-58 29 -111 -29 C-136 -68 -100 -115 -141 -150 Q-104 -147 -89 -127 L-92 -144 Q-37 -122 -47 -65 Q-54 -42 -32 -31 L-11 -46Z'
   line(d,grad(-51,-120,0,0,A,A,B))
   with clip(d):
    P('M-160 -103 L-98 -88 -106 -103 -76 -92 -80 -103 -22 -81 -11 -181 -177 -171Z',F if idx in [10,39] else C)
    L('M-136 -75Q-87 -66 -44 -93 M-130 -64Q-77 -53 -43 -85',F,3)
    L('M-103 -100Q-88 -131 -78 -109Q-72 -95 -86 -100 Q-92 -105 -85 -108',gx,3)
    for j2 in range(6):leaf(-86+j2*4,-38,-112+j2*5,-66,3,iv,7)
def fangMask(x,y,k,r=0):
 with tr(x,y,k,rot=r):
  for xi in [-1,1]:horn(xi*24,-23,xi*.76,6*xi)
  line('M-49 -33 Q0 -49 49 -33 L42 17 20 43 -10 46 -39 25Z',grad(0,-24,0,30,A,B,C))
  for xi in [-1,1]:
   with tr(0,0,xi,1):
    P('M36 -22L6 -9Q22 13 36 -22Z',F,D,2.5);O(22,-10,4.3,D)
    line('M14 22L37 11 29 39Z',iv,D,2)
    L('M38 -37Q22 -38 0 -21 M38 -4L26 4 36 7 22 14',gx,3)
  line('M-27 24L-6 12 27 24 13 31 0 27 -15 32Z',D)
  spark(0,-23,13,F)
def paw(x,y,k,f,kind,back=0,angle=0):
 with tr(x,y,k,abs(k),rot=angle):
  if kind in ['deer','bull','boar']:
   line('M-16 -51L7 -59 14 -21 25 -4 -11 -1 -19 -21Z',f)
   P('M-15 -17L19 -21 28 -2 -15 -3Z',C,D,2.5);ln(3,-18,11,-4,gx,2)
   L('M-17 -23L14 -26 M-19 -31L5 -34',F,3)
  else:
   line('M-17 -60L16 -45 12 -25Q36 -25 33 -4 L20 0 -12 -2Q-25 -17 -17 -60Z',f)
   P('M1 -22Q29 -28 32 -4 L19 -2 4 -2Z',iv if idx not in [41,39] else F)
   L('M22 -4L21 -12M12 -2L12 -11',D,2.5)
def animal(kind):
 tall=kind=='deer';stub=kind in ['mouse','bunny','boar'];bull=kind=='bull'
 k=1 if not stub else .84
 with tr(-11 if tall else 9,-6,k):
  if idx==39:
   O(-91,-151,92,'ffbf5b',D,2)
   O(-52,-166,82,'1c2846');glow(-160,-178,58,'ffb541',.4)
   for i in range(13):spark(U(-190,-41),U(-195,-96),U(2,6),iv)
  if kind in ['fox','cat']:
   tails(-67,-55,{10:9,13:5,39:1}.get(idx,1),.86 if idx!=10 else .87)
  elif kind in ['mouse','boar']:
   L('M-60 -33Q-170 -32 -167 -123Q-164 -176 -124 -147 Q-103 -124 -133 -113 Q-152 -107 -151 -130',D,11)
   L('M-60 -33Q-170 -32 -167 -123Q-164 -176 -124 -147 Q-103 -124 -133 -113 Q-152 -107 -151 -130',B,6)
  elif tall or bull:
   line('M-63 -98Q-131 -161 -178 -120 Q-137 -123 -155 -83 Q-165 -55 -189 -72Q-170 -25 -143 -48 Q-123 -51 -112 -95 Q-102 -95 -70 -60Z',grad(-161,-74,-87,-103,C,F,A))
   L('M-167 -116 Q-124 -123 -138 -86 Q-149 -52 -169 -61',gx,2.3)
  if idx in [11,41,42]:flameHair(-123,-80,.86,-33)
  if idx in (25,47):wing(-46,-122,-.59,25)
  if idx not in [28]:
   paw(-47,-9,.85,C,kind,1,16);paw(81,-10,.84,B,kind,1,-16)
  if tall:
   line('M-79 -98Q-29 -125 22 -107Q48 -156 74 -210L115 -194L69 -64Q57 -34 -27 -49L-76 -33Q-108 -57 -79 -98Z',coat)
  else:
   line('M-88 -34Q-124 -100 -49 -126L10 -112Q94 -140 86 -57L45 -25 -48 -41 -66 -26Z',coat)
  for j in range(5):
   p=-80+j*19
   leaf(p,-97-U(0,11),p+9,-65-U(0,16),U(8,15),C,-8)
   O(p+4,-62,3,iv)
  if idx!=28:
   paw(-78,2,1,A,kind,0,-7);paw(35,1,1.12,A,kind,0,6)
  else:paw(-4,2,1.32,A,kind)
  if idx in [25,47]:wing(-26,-119,.86 if idx==25 else .95,1)
  if idx in [36,12]:E(-91,-69,36,28,iv,D,3)
  if idx==14 or idx==48:
   for i in range(6):
    for j in range(2):E(-75+15*i+j*5,-95+16*j,9,10,F if j==0 else B,C,1.5)
  with tr(71 if tall else 65,-193 if tall else -131, .82 if tall else 1.14 if stub else 1):
   if idx in [18,24,47,48,38,14,41,39,42,28,25]:
    line('M26 -34Q-63 -95 -112 -64 Q-98 -66 -78 -52 Q-132 -48 -145 2Q-130 -18 -99 -9 L-125 31 -98 23 Q-96 61 -127 78 Q-74 79 -52 57 L-49 83 -6 61Z',grad(-99,-39,-22,58,F,B,C))
    for i in range(6):leaf(-72,i*19-49,-111,i*21-38,8,F,9)
   if idx in [38,46,48]:
    antler(23,-51,-.88,3);antler(-34,-51,1.04,-8)
    if idx==46:antler(45,-39,-.64,24);antler(-49,-35,.61,-18)
   elif bull and idx!=14:
    for side in (-1,1):
     with tr(0,0,side,1):
      line('M18 -38Q75 -37 91 -96Q104 -28 35 -7Z',grad(0,-99,0,-9,iv,gx,B))
      L('M47 -21L45 -36 M58 -25L56 -40',D,3)
   elif idx in [14,13,24,8]:horn(19 if idx!=8 else -67,-46,1.34 if idx!=8 else 1,14 if idx!=8 else -48)
   for side in [-1,1]:
    with tr(0,0,side if side==1 else -1,1):
     if kind=='bunny':
      with tr(37,-29,1,rot=31 if side>0 else 4):
       line('M-15 29Q-55 -91 -10 -129 Q36 -151 15 19Z',coat);leaf(-3,0,-7,-115,22,F,-7)
     elif idx==41:
      with tr(0,0,1):
       line('M20 -31L48 -83Q85 -74 87 -12L71 -2Z',B)
       leaf(55,-64,74,-12,14,F)
     elif kind=='mouse':
      z=38 if idx==11 else 58;O(51,-42,z,B,D,3);O(52,-42,z-10,'ff9c6a',C,2);spark(49,-45,17,iv)
     elif (tall or bull or kind=='boar'):
      line('M35 -30Q60 -72 104 -58Q77 -11 42 -15Z',A);leaf(52,-23,96,-55,19,F,0)
     else:
      line('M17 -43L65 -92Q78 -64 58 -8Z',C);P('M28 -33L58 -73 53 -26Z',F);L('M56 -39L61 -35',iv,2)
   d='M-66 4Q-70 -58 12 -60Q68 -58 69 -7L82 6L67 13 75 19Q54 55 5 54 Q-40 53 -64 30L-55 25 -83 15Z'
   line(d,grad(-50,-43,56,24,B,A,A))
   with clip(d):
    P('M-79 17L-32 21 -44 5 -11 19Q22 -5 42 9 L66 6 95 29 58 65 -31 61Z',iv)
    for ss in (-1,1):
     with tr(12,0,ss,1):
      P('M36 10L79 -2 70 8 46 16 66 18 49 24Z',F)
      if idx in [13,25,18,39,41,42]:P('M-7 -64L3 -28 8 -60 16 -59 18 -39 34 -65Z',C)
   if tall:
    line('M22 9 Q70 0 108 20 Q116 41 95 48 L44 46 Q10 40 5 26',iv,D,2.5)
    E(92,25,16,10,D);ln(91,28,88,37,D,2.3)
    eye(7,-7,1.14,1,idx==24)
   else:
    for side,x in [(-1,-14),(1,50)]:eye(x,-4,.93 if side==-1 else .74,-side,kind in ['cat','bull'])
    if bull or kind=='boar':
     E(24,23,34,20,'ec9a73' if not bull else B,D,2.2)
     for x in (11,40):E(x,23,4,8,D)
     if kind=='boar':horn(-5,37,-.76,-38);horn(57,34,.64,6)
     else:O(25,40,10,None,gx,4)
    else:
     line('M9 15Q18 11 30 15Q23 28 18 25Z',C,D,2)
     L('M6 29Q15 36 19 24Q24 34 34 27',D,2)
     for i in range(2):
      for m in [-1,1]:leaf(18+31*m,19+6*i,18+74*m,13+13*i,1.9,iv,4)
     if idx in [13,25,39,41]:P('M7 30L15 31 12 41Z',iv,D,1.5)
   if not idx in (13,24,14):spark(16,-36,16,F);O(16,-36,3,gx)
   else:L('M-22 -32L-1 -23 6 -36',gx,3.4)
   if not tall:
    L('M-35 46Q-2 72 45 48',C,11);L('M-35 46Q-2 72 45 48',red,6.6);bell(13,61,.85)
   if idx in [36,47,38]:sash(-57,49,.82)
   if idx==10:
    for j in range(5):flame(-213+j*33,-49-50*sin(j*.72),.8,'ff914a',True)
  if idx==12:wing(-36,-84,.58,-20)
  if idx==8:
   horn(-43,-112,-.85,-20);sash(6,-89,.72)
  if idx==36:
   with tr(127,-79,1,rot=16):
    ln(0,-65,0,61,D,13);ln(0,-65,0,61,gx,8);E(0,-59,15,27,F,D,3);knot(0,-25,1.5)
  if idx==28:
   for j in range(5):
    with tr(-74+j*21,-168+sin(j)*22,.6,rot=-53):
     P('M5 -50L-17 -3 -2 -6 -4 36 20 -14 6 -12Z',gx)



def waterling(kind):
 if kind=='shell':
  for i in range(11):
   with tr(0,-59,1,rot=(i-5)*13):
    line('M-10 -1Q-61 -139 -22 -184Q4 -203 22 -179Q43 -149 10 -1Z',grad(-14,-110,25,-141,A,B,C),D,2.4)
    L('M-7 -51 Q-29 -154 -13 -181',iv,3)
  E(0,-56,162,49,C,D,3)
  glow(0,-84,142,F,.5)
  O(0,-102,66,radial(-23,-126,107,iv,A,F),iv,3.4)
  eye(-20,-108,.9,-1);eye(27,-108,.9)
  L('M-10 -84Q2 -73 14 -84',C,3)
  for i in range(-3,4):O(48*i,-42-i*i*2,12,F,D,2);O(48*i+5,-49-i*i*2,4,iv)
  line('M-161 -63Q-27 -28 161 -63Q157 -12 27 0Q-132 -6 -161 -63',grad(0,-63,0,-1,B,A,B))
  for i in range(-7,8):leaf(i*20,-32-(i*i/3),i*13,-9-(i*i/4),5,iv,i*1.5)
  for i in range(9):spark(U(-153,157),U(-194,-86),U(3,11),iv)
 elif kind=='turtle':
  for x in [-78,37]:
   paw(x,-2,1.26,B,'cat')
  if idx==40:
   curve='M-93 -69 C-205 -87 -202 -176 -147 -201 C-60 -239 -104 -309 -159 -292 C-213 -268 -194 -219 -127 -235'
   for cl,w in [(D,46),(B,41),(F,10)]:L(curve,cl,w)
   line('M-147 -249Q-110 -281 -76 -247L-44 -224Q-113 -200 -139 -221Z',A)
   eye(-95,-238,.68);L('M-48 -224L-15 -216 -8 -221 M-15 -216L-8 -210',red,2)
  else:
   L('M-78 -63Q-181 -14 -175 -94Q-183 -129 -208 -99',D,25);L('M-78 -63Q-181 -14 -175 -94Q-183 -129 -208 -99',F,17)
  E(-29,-52,118,47,B,D,3)
  line('M-145 -61Q-135 -177 -20 -177Q70 -180 95 -59Z',grad(0,-177,0,-51,A,C,B))
  for j in range(-2,3):
   with tr(-25+43*j,-108+5*j*j,.9,rot=10*j):
    line('M-21 17L-26 -23 1 -42 24 -22 18 15 0 27Z',C,gx,2.8)
    P('M-14 -16 L0 -29 13 -13 3 9Z',B);spark(0,-8,11,F)
  L('M-156 -51Q-29 -88 98 -51',D,16);L('M-156 -51Q-29 -88 98 -51',gx,9)
  line('M57 -70Q102 -88 86 -135Q84 -183 137 -174Q214 -150 157 -77Q134 -61 126 -34Q78 -29 57 -70Z',grad(123,-161,145,-39,A,A,C))
  if idx==2:line('M144 -116L199 -100 211 -72 135 -92Z',gx);L('M163 -101L206 -80',C,1.8)
  else:horn(146,-154,.8,-10);horn(100,-148,-1,-13);L('M142 -83Q163 -89 174 -102',D,2.5)
  eye(130,-124,1.05,1,1)
  L('M84 -145Q96 -131 112 -133 M77 -132Q93 -119 108 -123',F,5)
 elif kind=='fish':
  for i in range(3):
   with tr(-90,-72,.81,rot=-30+i*37):
    line('M4 -1Q-76 12 -117 -47Q-55 -36 -37 -39 Q-6 -29 4 -1Z',grad(-106,-40,-13,-7,A,F,B));leaf(-99,-39,-16,-10,5,iv)
  line('M-45 -131Q-34 -215 79 -203Q51 -182 57 -155Z',B)
  line('M-126 -78Q-41 -141 55 -173 Q124 -189 166 -115 Q185 -78 125 -44 Q51 -2 -126 -78Z',grad(0,-164,0,-29,B,A,iv))
  for j in range(4):
   for i in range(3-j//2):
    with tr(j*25-70,-94+i*18-j*7):
     L('M2 -11Q-14 0 2 10',C,1.8);L('M5 -5Q-3 0 5 5',iv,1.4)
  line('M73 -135Q36 -70 83 -39L46 -47Q19 -63 34 -115Z',F)
  eye(115,-112,1.39)
  L('M137 -81 Q148 -73 163 -94 M82 -107L79 -94 96 -85',C,3)
  if idx==16:wing(-3,-95,.88,18)
  else:flameHair(-43,-128,.77,-32);horn(75,-174,.66,-15)
  line('M26 -67Q-66 -75 -90 -7 Q-10 -9 26 -67',grad(-20,-69,-20,-12,B,A))
  for t in range(3):leaf(-1,-58,-76+t*23,-16,4,F,11)
  for j in range(12):O(U(-173,184),U(-165,0),U(2,7),None,mint,1.7)
def scaled(kind):
 dragon=kind=='dragon'
 if idx in [22,50]:
  wing(0,-95,-.78,17)
  wing(-60,-86,.86,9)
 if idx==45:flameHair(-134,-101,1.5,-23)
 paths=['M-98 -74 C-204 -12 -246 -127 -196 -163 C-171 -180 -148 -165 -166 -150','M106 -195 C-6 -234 0 -137 50 -100 C127 -25 1 -7 -97 -41 C-210 -90 -116 -167 -32 -96 C58 -36 95 -132 -14 -145']
 if idx==26:paths.append('M-71 -45C-241 -33 -232 -65 -240 -162')
 for p in paths:
  for cl,w in [(D,59),(B,53),(A,43),(iv,25),(A,16)]:L(p,cl,w)
  pp=sk.PathMeasure(path(p),False,1)
  for i in range(18,int(pp.getLength()),21):
   (x,y),(u,v)=pp.getPosTan(i)
   with tr(x,y,1,rot=degrees(atan2(v,u))):
    P('M-12 -3L1 -19 10 -3 0 8Z',C)
    P('M-8 -4L1 -15 6 -3Z',F)
    if dragon:line('M-8 -24 L-13 -44 9 -24',F,D,1.6)
 if idx in [22,50]:
  wing(-41,-120,1.2 if idx==50 else .82,15)
  if idx==22:wing(-80,-103,.62,-9)
 if idx==29:
  line('M84 -232Q37 -304 4 -271Q-22 -241 50 -173Z',B)
  for i in range(3):L([(12+i*6,-267),(40+i*4,-212)],F,4)
 if idx==26:horn(68,-208,-1,-21);horn(109,-227,.81,5)
 if dragon:
  antler(78,-221,.83,-34);antler(134,-225,.8,-1)
  line('M91 -207Q27 -304 -59 -254Q1 -263 10 -225L-29 -223Q4 -214 8 -192L-32 -187Q3 -171 40 -149L40 -119 86 -151Z',grad(82,-201,-10,-217,F,B,C))
  for j in range(5):leaf(44,-159-j*16,2,-182-j*17,8,gx,-7)
 line('M31 -184Q32 -252 117 -249Q166 -254 182 -212 L202 -191 Q216 -140 155 -134Q58 -113 31 -184Z',grad(72,-248,107,-115,A,B,A))
 line('M91 -163Q142 -172 157 -197Q200 -204 219 -184L222 -158Q197 -109 118 -139Z',iv)
 E(199,-179,19,11,C,D,2);O(203,-181,5,F);eye(125,-205,1.29,1,1)
 L('M125 -147 Q181 -132 218 -156',D,4)
 line('M140 -141 L151 -124 156 -139Z',iv,D,2)
 if dragon:
  P('M112 -149Q111 -121 170 -104Q132 -108 164 -84Q86 -103 95 -148Z',F,D,2)
  for cl,w in [(C,6),(gx,2.5)]:
   L('M187 -166C92 -50 -7 -268 -148 -210 Q-202 -182 -155 -151 Q-142 -145 -137 -164 M210 -174 Q277 -139 242 -91 Q222 -72 213 -102',cl,w)
 else:L('M217 -151L256 -127 266 -143 M254 -130L264 -117',red,3.5)
 if idx==45:
  for i in range(3):flame(-124+i*50,-189-U(8,61),.92,'ff7e25',True)
 if idx==20:glow(226,-85,85,F,.4);O(226,-85,20,radial(221,-91,26,iv,F,B),iv,2)
def avian(kind):
 if idx==33:
  for j in range(8):
   with tr(-23,-121,1,rot=-72+j*20):
    h=130+(j%2)*36
    ln(0,-7,0,-h,D,26);ln(0,-7,0,-h,B,20)
    O(0,-h,25,A,D,2);eye(4,-h,.57);line([(14,-h+2),(40,-h+7),(18,-h+12)],gx,D,2)
 if idx in [49,44]:
  for i in range(6):
   with tr(-54,-89,1,rot=-26+i*19):
    line('M-5 -24Q-48 13 -149 0 Q-226 -16 -228 -69 Q-198 -46 -180 -54 Q-77 -95 -5 -24Z',grad(-210,-29,-34,-19,F,B,C))
    E(-179,-39,21,14,C,gx,3);E(-179,-39,12,9,A);spark(-179,-39,9,iv)
    leaf(-154,-40,-28,-14,4,iv,-16)
 else:
  for i in range(4):leaf(-23,-117,-207,-68-i*27,26,B if i%2 else A,27)
 wing(25,-123,-.61,21)
 for x in [-39,27]:
  ln(x,-65,x-4,-15,D,11);ln(x,-65,x-4,-15,gx,6)
  for i in range(3):line([(x-13,-19),(x+19,-12-3*i),(x+30-9*i,-3),(x-9,-7)],gx,D,1.8)
 line('M-92 -130Q-25 -122 12 -186 C68 -198 96 -165 93 -122 Q65 -9 -28 -49 Q-76 -63 -92 -130Z',grad(-9,-159,16,-44,B,A,iv))
 wing(-18,-113,.94,11)
 if idx==17:horn(60,-215,1.25,-21)
 if idx==49:flameHair(52,-175,.96,-40)
 else:
  for j in range(3):leaf(87,-178,12+j*21,-243-j*8,25,F,-26)
 line('M10 -180Q-2 -220 53 -225Q126 -237 132 -176Q141 -132 82 -130 L16 -106 40 -137 8 -122 23 -149 -11 -135Z',grad(38,-211,107,-128,A,B,C))
 line('M109 -178Q176 -183 182 -146Q150 -158 115 -141Z',grad(110,-170,182,-141,iv,gx),D,3)
 eye(91,-180,1.15,1,idx in [17,44])
 for j in range(2):leaf(79,-163+j*7,28,-151+14*j,6,F)
 spark(75,-212,11,gx)
 if idx==9:sash(46,-130,.94);tag(159,-158,.83,15)


def humanoid(kind):
 light=kind in ('mer','lady','mask')
 if kind=='thunder':wing(-57,-174,.96,13);wing(26,-198,-.81,24)
 if idx==34:
  L('M-34 -237 Q-221 -176 -142 -64Q-113 -24 -126 -4',D,9)
  for i in range(17):O(-124-31*sin(i/17*pi),-203+11*i,11,None,gx,3)
 if idx==35:
  horn(-68,-186,-1.56,-16);horn(62,-193,1.19,13)
  ln(88,-5,158,-274,D,14);ln(88,-5,158,-274,gx,7)
  line('M126 -295L156 -262 145 -324 176 -267 194 -293Q193 -219 150 -236Q126 -244 126 -295Z',F)
 if kind=='lamp':
  flameHair(-30,-180,.94,4)
  for i in range(3):flame(103+i*18,-145+i*42,.8,'ff8722',True)
 if kind=='paper':
  for j in (-1,1):
   with tr(0,0,j,1):
    line('M13 -120L59 -136Q141 -182 147 -113L126 -62 104 -92 77 -75 65 -35 53 -38 55 -13 16 -9Z',A)
    line('M17 -79L48 -83 56 -19 27 -11Z',F)
    line('M16 -32L44 -42 64 -16 51 -9 14 -16Z',C)
    L('M59 -119L96 -83 139 -120',red,4)
 else:
  if kind=='ape':
   for j in [-1,1]:
    with tr(0,0,j,1):
     paw(35,0,1.32,B,'cat')
     line('M2 -131L74 -126Q153 -114 154 -39Q154 -3 95 -18L69 -28 54 -79 0 -40Z',coat)
     for v in range(3):L([(143-v*17,-43),(150-v*19,-21)],C,3)
     line('M89 -74L146 -94 153 -59 98 -46Z',C,gx,3)
  elif kind=='tree':
   line('M-40 -71L-104 1 -53 -23 -73 -3 -8 -18 13 -3 22 -28 98 -7 55 -59Z',B,D,3)
   for j in range(6):
    x=U(-190,180);y=U(-276,-190)
    L([(0,-79),(x*.68,-120),(x*.6,-170),(x,y)],C,14)
    for k in range(50):
     u,v=x+U(-37,27),y+U(-31,23);leaf(u,v,u+U(-19,19),v-U(10,27),16,ch([A,B,C,F]))
    if j%3==0:flame(x+3,y-23,1.65,F)
  else:
   line('M-44 -146Q-156 -105 -132 -47L-108 -58Q-129 -11 -166 -31Q-124 16 -26 -17Q-49 8 -104 2 Q-21 32 18 -13Q120 -64 87 -141Z',grad(-33,-126,11,-7,A,B,C))
   for j in range(3):
    L([(-131,-29-j*7),(-65,-18-j*7),(6,-55-j*7)],F,2.6)
   if kind=='mer':
    line('M-90 -17Q-211 -3 -232 -92 Q-194 -78 -178 -59 Q-195 -117 -125 -126Q-157 -74 -90 -17Z',A,D)
    for j in range(6):leaf(-120,-34,-168-j*8,-87,4,iv,-8)
   for j in [-1,1]:
    with tr(0,0,j,1):
     line('M40 -127 Q90 -117 118 -150 Q156 -89 126 -35 Q67 -58 41 -87Z',grad(34,-119,146,-52,A,B,C))
     L('M107 -133 Q133 -85 115 -43 M101 -122Q126 -89 107 -51',gx,2)
  line('M-33 -151L-73 -124 -49 -65 46 -60 64 -119 32 -155Z',coat)
  L('M-47 -136 L10 -98 57 -138 M5 -98L-34 -68',iv,9)
  L('M-52 -80Q-5 -72 51 -81',F,12);knot(0,-77,1.7);bell(0,-61,.95)
 if light:
  line('M-73 -161Q-104 -270 -43 -274 Q74 -316 84 -232Q-3 -142 -62 -130Q-117 -143 -125 -108Q-174 -168 -222 -144Q-161 -206 -68 -165Z',C)
  L('M-71 -235Q-54 -233 -84 -182 Q-127 -139 -173 -177 M-155 -173 Q-201 -207 -232 -143',F,2)
  O(-44,-260,35,B,D,3);L('M-108 -235L43 -274',gx,4);O(-103,-237,9,red,gx,3)
 if idx==3:
  for i in range(9):
   E(0,-177,104-11*i,103,grad(0,-257,0,-101,F,'fc7525','ffc746'),C,1.7)
  R(-46,-287,92,20,C);R(-30,-291,60,5,gx)
  glow(0,-175,146,'ff7620',.52)
 if idx in [6,43,30]:
  for j in (-1,1):O(j*81,-190,31,F,D,4);O(j*81,-191,18,B)
  flameHair(-72,-204,.63,-25)
  line('M-89 -133L-107 -165 -91 -169 -104 -231 -56 -246 -75 -266 2 -274 -17 -299 41 -273 65 -258 92 -263 101 -186 84 -137Z',A)
 if idx in [30,21,27,34]:
  line('M-95 -169 Q-111 -283 -26 -300L31 -344 10 -304Q108 -284 88 -161L103 -99 66 -134 -32 -161 -89 -82Z',grad(-86,-224,63,-200,A,B,C))
  if idx==34:
   line('M-94 -217L-57 -349 -31 -357 45 -353 86 -232Z',C)
   tag(0,-341,2.95,4);line('M-121 -237L117 -248 99 -221 -107 -211Z',A)
 if kind in ('mask','yaksha','thunder'):
  fangMask(10,-192,1.78)
  if idx==32:fangMask(-128,-159,.94,-22)
 elif kind=='paper':
  line('M-83 -228L29 -260 88 -232 86 -150 0 -123 -82 -150Z',A)
  L('M-64 -176L-46 -197 -28 -176 M24 -176L42 -197 60 -176 M-9 -156L0 -148 12 -157',C,4)
  for j in (-1,1):
   O(j*52,-159,10,red);P([(j*44,-241),(j*114,-277),(j*92,-215)],red)
  tag(1,-266,.99)
 else:
  E(6,-186,80,66,iv if light else C if idx in [3,21,27,34] else A,D,3)
  if light:
   P('M-72 -185Q-91 -266 -9 -263 Q70 -275 85 -207L112 -195Q31 -189 25 -237Q-3 -189 -41 -194L-58 -155Z',C)
   for i in range(6):O(-71+i*9,-210-6*sin(i*.64),4,gx)
   knot(-58,-229,1.44)
  for j in [-1,1]:
   if idx in [3,21,27,34]:E(8+j*33,-181,13,21,F);E(12+j*32,-187,4,7,iv)
   else:eye(12+j*33,-184,.95,-j,idx in [6,43])
   leaf(3+j*51,-162,1+j*67,-172,8,F if not light else red)
  L('M-1 -148Q9 -140 26 -151',red if light else F,3)
  spark(17,-219,14,F)
 if idx in [21,27,34,37]:
  for j in range(4):
   u,v=-148+96*j,-102-94*sin(j*1.05)
   if j==0 or j==3:flame(u,v,1.5,F)
 if idx in [6,43]:
  E(12,-153,52,27,iv if idx==6 else F,C,3);E(12,-160,19,9,C);L('M-17 -146Q19 -133 41 -151',D,2.5)
  if idx==43:
   ln(86,-5,168,-244,D,17);ln(86,-5,168,-244,'d2873d',9);fangMask(172,-258,.81,12)
 if idx==7:
  for j in range(5):
   x=-128+j*63
   L([(x*.3,-215),(x*.6,-241),(x,-280)],C,12)
   for k in range(59):
    u,v=x+U(-36,36),-277+U(-23,16);leaf(u,v,u+U(-22,24),v+U(-15,20),13,ch([A,B,C,F]))
  for x in (-72,98):leaf(x,-244,x*1.7,-154,34,A,22);bell(x,-120,.81)
 if idx==30:
  for i in range(-2,3):O(i*55,-63+i**2*5,24,red,D,2);O(i*55,-63+i**2*5,18,iv,C,2);spark(i*55,-63+i**2*5,9,C)
 if idx==37:
  for j in range(6):
   with tr(170,-220,.74,rot=60*j):L('M0 -52L0 0 M-14 -37L0 -29 14 -37',iv,4)
 if idx==3:glow(0,-175,90,'ff9944',.38)
 if idx==21:
  with tr(1,-227,.78):line('M-140 0L-24 -81 27 -87 155 -17Q-20 27 -140 0',B);L('M-126 0Q0 -12 146 -17',gx,5)
 if idx==31:tag(115,-145,1.35,3)
def merchant(j):
 seed(j+782)
 with tr(337,515,1.72):
  cc=['983421','25664c','7a2a22','794a82','a95928','1d6973','663366','506c8c','70372b','858285'][j]
  hair='eee4bf' if j in [0,2,7] else '142333'
  O(-29,-146,20,hair,D,3);knot(-43,-156,1.3)
  for m in [-1,1]:
   with tr(0,0,m,1):
    E(20,-7,16,7,D)
    line('M11 -113L48 -78 70 -50 53 -24 21 -34Z',cc);ln(52,-29,64,-48,gold,4)
  line('M-35 -103L29 -102 50 -10Q0 7 -52 -8Z',grad(-31,-36,37,-23,cc,C,cc))
  L('M-23 -97L10 -70 29 -96 M14 -72L-14 -41 M-40 -14Q-6 -8 42 -15',iv,6)
  R(-34,-53,72,11,gx);R(-34,-50,72,5,red);knot(-31,-47,1)
  E(0,-123,38,40,'fcbb80',D,2)
  line('M-40 -105 Q-54 -167 -5 -171Q35 -173 46 -133 Q16 -136 2 -153 Q-3 -128 -27 -121L-24 -104Z',hair)
  for x in [-6,25]:
   E(x,-122,3.7,6,D);O(x+2,-124,1.6,iv)
  L('M6 -104Q14 -99 20 -107',D,2)
  if j in [2,4,7,8]:line('M-18 -111 Q9 -91 36 -111L12 -61 8 -76 -8 -63Z',hair)
  if j in [2,4,5,8]:
   line('M-52 -130L-29 -188 25 -188 52 -134Z',cc);L('M-48 -142Q0 -155 49 -141',gx,5)
  if j in [1,3,9]:O(35,-162,16,hair,D,1.6);knot(29,-156,1.2)
  E(53,-72,8,7,'f6be75',D,2);lamp(66,-57,.85)
PALETTES.extend(['79ebe8 257da4 0b3349 f65b32','fff9d2 99a78d 203b44 f2863d','faf1dd 32628f 182334 ed4824','5fddc3 196987 182246 ffb148','ffcc70 c17138 441e26 37e1d0','c3e999 2f8368 153542 f9d86d','fb7624 e23422 5a1434 24e5ce','c2e695 618758 163e49 f68796','33558e 193351 131425 f97c22','92ebf8 4b97b2 173455 f2c463','e9e4ff b4a6e8 4a476f fff0b2','d8e8c7 63857c 263d53 ffe3a1','d1d5ff 7777bb 222d50 ffe5ae'])
from pathlib import Path
exec((Path(__file__).with_name('secret_impl.py')).read_text('utf-8'))
def export(idxs=None):
 global idx,A,B,C,F,coat
 for mon in DEX:
  idx=mon['id']
  if idxs and idx not in idxs:continue
  seed(151+idx);A,B,C,F=PALETTES[idx].split()
  coat=grad(-104,-124,66,-12,A,A,B);kind=mon['shape']
  blank(1370,1240,2)
  with tr(360,560):
   if idx>=51:guest(kind)
   elif idx==0:huan(0,0,1)
   elif idx==5:ghost(0,0,1)
   elif idx==15:bifang(0,0,1,-1)
   elif kind in ('turtle','shell','fish'):waterling(kind)
   elif kind in ('dragon','snake'):scaled(kind)
   elif kind=='bird':avian(kind)
   elif kind in ('cat','bull','fox','deer','boar','mouse','bunny'):animal(kind)
   else:humanoid(kind)
  im=picture(1370,1240);bbox=im.getchannel('A').point(lambda i:255 if i>24 else 0).getbbox()
  if any([bbox[0]<8,bbox[1]<8,bbox[2]>1362,bbox[3]>1232]):print('CHECK',idx,bbox)
  dump(im,'m%02d'%idx,520,2,95)
 if not idxs:
  for j in range(10):
   blank(1370,1240,2);merchant(j);dump(picture(1370,1240),'villager'+str(j),295,2,91)
  blank(1370,1240,2);hunter(355,550,1.4);dump(picture(1370,1240),'hero',630,2,94)
if __name__=='__main__':export(list(map(int,sys.argv[1:])))

