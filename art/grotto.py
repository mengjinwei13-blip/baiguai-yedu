import os
os.environ['LAND']='1'
import land as l
from land import *
from paint import *
from world import *
from ferry import song
import sys
from landmarks import silhouettes
GW=2880
# Ten secluded paths in a different medium from their parent regions.
def choose_grotto(n):
 global z,deep,mid,accent,haze,edge,stone
 z=n;l.choose(n)
 deep,mid,accent,haze,edge,stone=[q.split() for q in [
 '061b31 12546a 6bffe6 8ebeba 164354 49676b',
 '082931 1c6350 ffe296 aeda73 103b33 568060',
 '381f35 81344b ffd278 f2a65e 48293b 9a5542',
 '121b40 22488c 9af8ff 998ad9 153563 657c95',
 '352232 894931 fac45e ffe7a0 804023 b97642',
 '081e36 176269 9effc4 70d5b4 162e35 37605f',
 '260f28 812549 fff2b3 f86632 4e152c 693047',
 '111a4c 345bb2 b6f5ff d7f3ff 254478 85acc3',
 '230b1e 75192b ffc936 f45722 470f21 692732',
 '2f3862 9b72a8 fff1a4 ffc691 795077 b79077'
 ]][n]
def moon_gate(x,y,s):
 with tr(x,y,s):
  cc=mix(deep,accent,.23)
  for r,k in [(334,deep),(325,edge),(316,mid),(312,edge),(283,deep),(279,accent)]:
   O(0,0,r,None,k,4 if r!=316 else 32)
  for j in range(24):
   with tr(rot=j*15):
    P('M-31 -296L0 -321 31 -296 0 -292Z',cc,deep,2)
    spark(0,-312,8,accent)
def jelly(x,y,s):
 with tr(x,y,s):
  glow(0,0,136,accent,.48)
  for j in range(-3,4):
   u=17*j
   L([(u+i*.14+11*sin(j+i*.05),i) for i in range(0,121-abs(j)*13,3)],a(accent,.54),4-abs(j)*.6)
  P('M-86 0Q-62 -99 14 -87Q72 -76 81 0 Q41 -22 0 1 Q-53 -26 -86 0Z',grad(0,-95,0,0,accent,'6cedff6c','8daef096'),accent,3)
  for u in [-57,-23,13,53]:L([(u,0),(u*.74,-44),(u*.16,-84)],a(cream,.58),2)
def ribbon(x,y,s):
 with tr(x,y,s,rot=U(-6,7)):
  P('M-2 0Q19 180 -8 248L-22 201 -21 241 -33 208 -79 237Q-41 141 -72 0Z',grad(0,0,0,250,deep,mid,edge),deep,3)
  L('M-12 6Q-3 84 -13 198 M-60 5Q-43 83 -54 191',accent,2)
  with tr(-33,91,.56,rot=45):
   R(-22,-22,44,44,accent);R(-17,-17,34,34,mid);spark(0,0,19,cream)
def statue(x,y,s):
 with tr(x,y,s):
  O(0,-156,128,grad(0,-262,0,-54,mid,edge),deep,8)
  O(0,-156,110,None,accent,2)
  for i in range(10):
   with tr(0,-156,rot=i*36):spark(0,-94,15,accent)
  P('M-95 -46L-121 -93 -103 -165 -123 -247 -54 -226 -2 -254 66 -226 117 -253 102 -171 124 -112 87 -39 38 -6 -48 -6Z',grad(-106,-286,126,-24,edge,stone,edge,deep),deep,6)
  for s1 in [-1,1]:
   with tr(0,0,s1,1):
    P('M9 -112L16 -168 82 -199 91 -139 56 -107Z',deep)
    P('M23 -145L77 -174 64 -138 33 -125Z',accent)
    glow(55,-148,52,accent,.63)
    P('M12 -86L55 -117 45 -52 81 -69 59 -28 30 -28Z',edge,deep,4)
    L('M9 -183L34 -211 66 -203 M97 -113L71 -97 63 -78',accent,3)
  spark(0,-202,29,cream)
  for j in range(3):R(-143+12*j,-9-18*j,286-24*j,16,[deep,stone,edge][j])
def crystal(x,y,s):
 with tr(x,y,s,rot=U(-22,22)):
  P('M-64 0L-41 -180 3 -255 59 -194 49 0Z',grad(-55,0,62,-222,edge,mid,accent),deep,4)
  P('M-41 -179L3 -255 59 -194 6 -154Z',accent)
  P('M-64 0L-41 -180 6 -154 10 -1Z',a(haze,.46))
  L('M-54 -26L-41 -180 6 -154 12 -24 M7 -154L59 -194',a(cream,.67),3)
  for j in range(9):
   x=U(-44,28);v=U(-151,0)
   leaf(x,v,x+U(-6,13),v-29,U(2,8),a(cream,.39))
def arch(x,y,s):
 with tr(x,y,s):
  for side in [-1,1]:
   with tr(0,0,side,1):
    R(161,-260,37,260,grad(162,0,199,0,deep,mid,deep))
    for v in [-53,-101,-178,-229]:R(153,v,53,11,edge);R(151,v+3,57,3,accent)
    lantern(127,-143,1.06,52);ribbon(172,-257,.68)
  R(-193,-251,370,46,edge);R(-194,-251,376,8,mid)
  roof(0,-248,.97)
  P('M-36 -240L0 -271 36 -240 0 -203Z',deep,accent,3);spark(0,-238,26,accent)
def backdrop():
 R(0,0,GW,H,grad(0,0,0,464,deep,mid,haze))
 for x in ([714,2285] if z in (0,1,3,6) else [1392] if z!=9 else [671,2251]):
  y=U(110,210);h=119
  glow(x,y,433,accent,.41)
  O(x,y,h,grad(x,y-h,x,y+h,accent,haze,mid))
  if z in (0,1,3,6):
   O(x+35,y-31,h-8,mid);glow(x-72,y+68,183,accent,.27)
  if z in (4,7,8):
   O(x,y,94,deep);spark(x,y,87,accent)
  if z==9:
   for i in range(36):
    with tr(x,y,rot=i*10):leaf(0,-128,0,U(-163,-209),10,a(cream,.62))
 for i in range(762):
  x=U(-11,GW);y=U(-8,328)
  if i%22==0:spark(x,y,U(4,9),accent)
  else:O(x,y,U(.25,2.1),a(cream,U(.23,.72)))
 if z in (0,2,4,6,9):
  for j in range(2):
   for x in range(-69,GW+200,145):
    v=318+j*13;ss=U(.18,.87)*(1-j*.32)
    if z in (0,6,9):pagoda(x,v,ss,mix(edge,haze,.14+j*.1))
    else:mountain(x,v,U(172,477),ss*246,(mix(edge,haze,.2),mix(mid,haze,.3)))
 if z in (1,5):
  for j in range(145):
   x=U(-120,GW+100)
   l.bamboo(x,362,U(.19,1.13),j%2)
  for j in range(44):song(U(-72,GW),366,U(.39,1.13))
 if z in (3,8):
  for x in range(-92,GW+226,73):
   crystal(x,351,U(.31,1.36))
 if z in (3,7,9):
  for j in range(36):
   x=U(-51,GW);s=U(.19,1.75)
   with tr(x,-92,s,rot=U(-22,31)):
    R(0,0,U(35,106),657,grad(0,0,0,617,a(accent,.28),a(haze,.015)))
 R(0,313,GW,505,grad(0,312,0,757,mid,edge,deep))
 for j in range(3464):
  x=U(-19,GW);v=U(317,810)
  leaf(x,v,x+U(12,106),v+U(-5,4),U(.65,3.3),a(ch([accent,haze,deep]),U(.05,.32)))
 for x in range(80,GW+61,109):
  if z in (0,3,6,9):
   for i in range(4):lotus(x+U(-55,55),U(329,805),U(.31,.93))
  elif z in (2,8):
   glow(x,350,213,haze,.35,.4)
   for i in range(5):flame(x+U(-48,51),U(314,396),U(.7,2.4),haze,True)
  else:
   l.cloud(x,348,U(.24,1.2),haze)
 if z==3:
  for x in range(59,GW,206):jelly(x,U(66,345),U(.28,.68))
 if z==0:
  bridge(1327,352,.65);bridge(2477,386,.54)
  for x,y in [(189,345),(1833,361),(2740,381)]:maple(x,y,.59)
 if z in (0,1,5,6,9):
  for x in [656,1840,2610]:
   if z==1:moon_gate(x,279,.77)
   elif z==5:statue(x,378,1.02)
   else:arch(x,387,.82)
 silhouettes(z,deep,mid,accent,haze,edge,stone)
 if z==6:
  for i in range(0,3120,293):
   L([(i+j*29.3,7+42*sin(j*.314)) for j in range(11)],deep,6)
   for j in [1,3,5,7,9]:lantern(i+j*29.3,93+49*sin(j*.314),U(.6,1.05),49)
 if z in (2,4,5):
  for x in range(47,GW,196):
   ribbon(x,-43,U(.51,1.06))
def pathart():
 xx=range(-22,2930,10)
 a1=[(x,l.top(x)-3) for x in xx];a2=[(x,l.bottom(x)+8) for x in reversed(xx)]
 d=a1+a2
 with tr(0,28):P(d,deep,ink,5)
 P(d,grad(0,378,0,692,edge,stone,mix(stone,edge,.38),deep),edge,6)
 with clip(d):
  for i in range(450):
   x=U(-61,GW);v=U(314,764)
   E(x,v,U(25,141),U(4,49),a(ch([edge,mid,accent,deep]),.16))
  if z in (0,1,5,6):
   for x in range(-25,GW+62,58):
    v=l.center(x)
    with tr(x,v,rot=U(-6,7)):
     R(-30,-188,60,376,a(ch([stone,haze,deep]),.13))
     L('M-29 -189L-29 178',a(deep,.57),3)
     for i in range(9):
      xx1=U(-27,25);yy=U(-133,120)
      leaf(xx1,yy,xx1+1,yy+U(9,110),U(1,6),a(ch([accent,deep,edge]),.24),U(-7,7))
     for f in [-1,1]:O(0,94*f,5,edge,deep,2)
  else:
   for j in range(5):
    for x in range(-140+(j%2)*92,GW+95,174):
     y=l.center(x)+(j-2)*68
     P([(x,y-27),(x+15,y-32),(x+167,y-32),(x+175,y+21),(x+162,y+35),(x,y+32)],a(ch([stone,haze,mid,edge]),.24),a(deep,.48),1.9)
  for i in range(8):
   x=247+i*381;v=l.center(x)
   with tr(x,v,1,.52):
    for r in (93,101,119):O(0,0,r,None,a(accent,.44),2)
    for j in range(12):
     with tr(rot=j*30):
      P('M0 -94Q-56 -40 0 -4 Q51 -48 0 -94Z',a(accent,.067),a(accent,.4),2)
 for r in (0,7):
  with tr(0,r):L(a2,edge if not r else accent,8 if not r else 2)
 if z in (0,1,5,6):
  for u in [a1,a2]:
   for i in range(7,len(u)-1,29):
    x,y=u[i];R(x-14,y-41,28,52,edge);E(x,y-43,16,8,stone,deep,2)
    for k in range(3):R(x-15,y-27+k*4,30,2,accent)
    if i%2==1:lantern(x,y-72,.52,-28)
 for x in range(-75,GW+90,79):
  v=l.bottom(x)+U(65,152)
  rock(x,v,U(.74,1.67))
  if z in (7,3,8):crystal(x,v+33,U(.18,.54))
  elif z in (1,5,6,0):grass(x,v,1.62,edge,True)
 for x in range(-75,GW+90,167):
  v=U(774,862)
  if z in (1,5,6,0,9):
   fol(x,v,178,88,[deep,edge,mid,mix(edge,stone,.84)],152)
   if z!=6:fol(x,-38,189,101,[deep,deep,edge,mid],166)
  elif z in (7,3):
   with tr(x,0,1,-1):crystal(0,-7,U(.13,.49))
 R(0,0,GW,810,grad(0,0,0,810,'05142670','06132800','04111100','001228b3'))
def bake(n):
 choose_grotto(n);seed(1128+n);blank(0,0,1)
 backdrop();pathart()
 im=picture(GW,810).convert('RGB');dump(im,'inner'+str(n),None,3,91,False)
 im.thumbnail((672,189));im.save(ROOT/f'qa/inner{n}.jpg',quality=90)
 print('done',n,flush=True)
if __name__=='__main__':
 if len(sys.argv)>1:
  for n in sys.argv[1:]:bake(int(n))
 else:
  from multiprocessing import Pool
  with Pool(3) as p:p.map(bake,range(10))
  im=Image.new('RGB',(1344,945))
  for i in range(10):im.paste(Image.open(ROOT/f'qa/inner{i}.jpg'),(672*(i%2),189*(i//2)))
  im.save(ROOT/'qa/inners.jpg',quality=92)

