import os
os.environ['LAND']='yes'
from world import *
from ferry import song
from paint import *
import sys
SKY=2688
GROUND=4608
H=810
def choose(i):
 global z,sky0,sky1,haze,far,near,water1,dirt,edge,trim,moon
 z=i
 sky0,sky1,haze,far,near,water1,dirt,edge,trim,moon=[q.split() for q in [
 '081c36 2e697b 9fd3b8 28596a 112f42 1a6571 78715b 234745 ec5629 ffdf92',
 '0a3543 3e9180 daefae 2b7564 0e433c 218686 638065 224e3e bcee77 fffccd',
 '492239 d45e3e ffc866 9b453a 4a2940 863a33 a95a3c 452930 ffa234 fff9af',
 '4d3b72 ba7793 ffd9b1 705586 3a3457 756f99 927375 4b3755 f4c592 fff5c7',
 '254875 d6965e ffd480 ac6742 743b31 bc7048 c58a50 8b492d ffdc72 fff5b3',
 '12253c 36696f a0c299 224858 122b35 2a5458 496368 213c3e f0a439 bbf7cd',
 '120e2a 54265c ff7981 502143 28142c 481d49 735060 341734 ed2923 f67663',
 '132d5c 3a81bd c4f6ed 3c6f96 203a61 35638a b6d8da 527399 b6f8ff fbfbd2',
 '1a122c 611735 f96428 5a1f35 221931 e5471a 724145 271930 ff681c e93115',
 '254989 649fd0 ffe2af 4967a1 29426a 719dc6 d6b889 6b5570 f9cb67 fffed0'
 ]][z]
def center(x):return 543+sin(x/470+z*1.1)*37+sin(x/159-z*1.33)*18
def dist(x):return 120+sin(x/312+z*.33)*22
def top(x):return center(x)-dist(x)
def bottom(x):return center(x)+dist(x)
def cloud(x,y,s,p):
 with tr(x,y,s):
  for i in range(3):
   with tr(4*i,-i*5,1-i*.15):
    P('M-206 10Q-202 2 -128 -2Q-153 -39 -83 -32 Q-23 -81 8 -42 Q54 -54 76 -17 Q116 -6 182 -3Q235 -2 267 8Z',a(p,.22))
    L('M-187 8Q-152 3 -66 0 Q-98 -26 -57 -29 Q-32 -28 -34 -15 Q-40 -7 -58 -13 M-104 -5Q-113 -34 -81 -30Q-53 -66 11 -37 Q47 -46 66 -22Q72 -11 154 -7',a(p,.49),1.1)
def profile(x,y,s):
 with tr(x,y,s):
  P('M-200 16 L-190 -74 -129 -94 -96 -117 -85 -167 -71 -171 -68 -251 -60 -278 -32 -296 69 -295 82 -278 78 -204 90 -194 96 -89 159 -68 217 -17 218 23Z',grad(0,-300,0,4,near,far,edge))
  P('M-71 -182 L-62 -275 -34 -290 9 -285 34 -240 -5 -139 10 -101 -34 -119 -57 -90Z',mix(far,trim,.29))
  for i in range(48):
   u=U(-66,70);v=U(-270,-30)
   leaf(u,v,u+U(-13,8),v+U(7,58),U(1,5),a(ch([near,trim,sky1]),.31))
  for i in range(12):
   u=U(-54,60);v=U(-280,-58)
   leaf(u-18,v,u+U(2,54),v,U(1,4),a(trim,.26))
def bamboo(x,y,s,dark=0):
 with tr(x,y,s,rot=U(-12,12)):
  cc=[near,edge,'0b3834','092129'][dark]
  for i in range(12):
   v=-i*68
   P([(-10,v),(10,v),(8,v-65),(-9,v-65)],grad(-10,v,10,v,cc,mix(cc,'90bc5e',.37),cc))
   R(-12,v-68,24,5,cc);ln(-10,v-66,10,v-67,'94c471',1.1)
   if i%2==0:
    with tr(0,v-67,ch([1,-1]),1):
     L('M0 0Q44 -27 47 -44 L104 -58 M27 -14L128 -6',cc,2)
     for j in range(22):
      u=U(26,103);vv=U(-43,5)
      leaf(u,vv,u+U(16,74),vv+U(-57,47),U(6,17),ch([cc,mix(cc,'8bbc55',.36),mix(cc,'81d88e',.21)]),U(-17,12))
def reeds(x,y,s):
 with tr(x,y,s):
  for j in range(13):
   x=U(-110,89);h=U(33,136)
   cc=ch([far,near,edge,'9f775c'])
   ln(x,0,x+30,-h,cc,2)
   for j1 in range(4):leaf(x+6,-9,x+U(-42,53),-U(26,99),U(2,8),cc,U(-19,33))
   leaf(x+29,-h+8,x+58,-h-32,13,'ffdaad',-7)
   for k in range(8):
    i=U(-4,21);leaf(x+30+i,-h-i,x+29+i+U(2,14),-h-i-14,2.5,cream,-7)
def flag(x,y,s):
 with tr(x,y,s):
  ln(0,0,0,-197,ink,5);hornflag='M0 -208L11 -184 0 -177 -9 -184Z';P(hornflag,gold,ink,1.4)
  P('M1 -179 Q31 -198 95 -172L75 -148 92 -138Q25 -155 3 -131Z',grad(0,0,97,1,'b92517','f24718','98171b'),ink,1.6)
  spark(26,-163,19,cream)
  L('M5 -126Q50 -143 121 -123 M3 -121Q27 -138 66 -116',red,2)
def fortress(x,y,s):
 with tr(x,y,s):
  P('M-90 0L-61 -144 64 -144 94 0Z',grad(-97,0,94,0,far,near))
  R(-73,-156,146,20,near)
  for i in range(8):R(-69+i*18,-169,13,16,near)
  for i in range(9):R(-29+25*(i%3),-110+i//3*36,8,21,ch([ink,trim]))
  for j in range(26):
   u=U(-42,33);v=U(-161,-150)
   flame(u,v,U(.7,3),'ff831c',True)
  glow(0,-179,92,'ff6718',.66)
  flag(-64,-143,.5)
def snowy(x,y,s):
 with tr(x,y,s):
  R(-6,-211,12,212,near)
  for j in range(12):
   v=-42-j*18;w=(13-j)*6
   for k in [-1,1]:
    with tr(0,v,k,1):
     P([(0,-67),(w*.62,-9),(w,0),(w*.95,5),(w*.6,3),(w*.74,9),(0,11)],near)
     P([(0,-65),(w*.64,-7),(w,0),(w*.54,-3),(w*.62,1),(w*.16,-6)],ch(['e6f8ed','a3d2e2','a8dce6']))
def townscape(y,i):
 for k in range(-1,i):
  x=U(0,SKY);v=y+U(-16,13)
  with tr(x,v,U(.32,.86)):
   c1=ch([far,near]);w=U(39,82);h=U(57,149)
   R(-w,-h,w*2,h,c1)
   P([(-w*1.52,-h-27),(-w*.84,-h-19),(0,-h-41),(w*.92,-h-18),(w*1.41,-h-30),(w,-h+2),(-w,-h+2)],c1)
   for j in range(-2,3):
    R(j*24-5,-h+19,10,24,ch([trim,gold,'ffaa53']))
    glow(j*24,-h+29,34,'ff7412',.33)
def skyart():
 w=SKY;m=931 if z!=3 else 1050;r=[90,63,119,93,67,48,117,81,121,117][z]
 y=[139,99,179,160,110,135,174,140,187,133][z];h=340
 R(0,0,w,H,grad(0,0,0,h+6,sky0,sky1,haze))
 for i in range(540):
  x,v=U(0,w),U(0,h*.76)
  O(x,v,U(.2,1.4),a(cream,U(.22,.8)))
  if i%38==0:spark(x,v,4,cream)
 glow(m,y,4.1*r,moon,.47)
 O(m,y,r,grad(m,y-r,m,y+r,cream,moon,trim))
 if z==8:
  O(m,y,r-6,'380e23');glow(m+47,y-112,136,'ff4a1d',.64)
 for i in range(120):
  q=U(0,6.28);k=U(0,r*.95);E(m+k*cos(q),y+k*sin(q),U(2,11),U(.4,5),'d8964621')
 if z==7:
  for i in range(12):
   p=[(i*270-270,0),(i*270+525,152),(i*270+324,121),(i*270-153,11)]
   P(p,grad(0,0,0,160,'74ffcf4a','73f8ee00'))
 if z in [9,7,4,2,3]:
  for i in range(11):cloud(U(0,w),U(80,222),U(.4,1.34),haze)
 if z==5:
  for u in [673,1701,2448]:
   path1=[(u,0),(u-69,87),(u-19,91),(u-101,219),(u-72,206),(u-112,291)]
   for j in [13,6,2]:L(path1,a('cbfff1',1.6/j),j)
 if z in [0,1,4,3,7,9]:
  for i in range(10):
   with tr(m+12+i*22,y-25+abs(4.5-i)*7+U(-10,10),U(.57,.97),rot=U(-17,23)):
    P('M-22 -5Q-4 -7 0 0Q6 -7 19 -7Q7 -3 0 6Q-9 -3 -22 -5',near)
 for j in range(3):
  for x in range(-104,w+220,179):
   hh=(min(1.0,abs(m-x)/448)*.54+.37)*h*U(.65,1.25)*(1-j*.15)
   if z==4:
    u=U(-120,w);v=U(183,335)+j*21
    P([(u-690,h+39),(u-160,v+35),(u,v),(u+280,v+45),(u+630,h+60)],grad(u,v,u,h+12,mix(far,haze,.53-j*.22),sky1))
    leaf(u-468,v+57,u+2,v,7,trim,13)
   else:
    mountain(x,h,U(230,387),hh,(mix(far,haze,.49-j*.24),mix(near,haze,.78-j*.21)))
  for q in range(51):
   u=U(-266,w);v=U(222,351)
   leaf(u,v,u+U(62,515),v-6,U(3,26),a(haze,U(.13,.44)),U(-16,9))
 if z in [0,6,9]:
  for x in [410,562,641,1522,1624,1787,2250]:pagoda(x,h-23,U(.46,.91),near)
  townscape(h,134)
  if z==6:
   for j in range(56):lantern(U(-28,w),U(22,282),U(.14,.56),0)
  if z==9:
   for i in range(14):cloud(i*218,323+U(-24,35),U(.5,1.4),ivory)
 if z==1:
  for i in range(65):
   u=U(0,w)
   if abs(u-m)>146:bamboo(u,365,U(.29,.64),0)
  for x in [213,648,1710,2500]:song(x,377,.75)
 if z in [2,4,8]:
  for j in range(9):
   x=j*341-74
   if abs(x-m)>179:profile(x,h,U(.21,1.18))
  if z==2:
   for i in [674,1094,1649,2131]:fortress(i,351,U(.61,1.09))
  if z==4:
   for i in [471,545,1218,1297,1971,2188]:
    pagoda(i,h+3,U(.36,.72),near)
   for i in range(14):flag(1212+80*i,335,.55)
 if z==3:
  pagoda(631,h-4,.86,near)
  for j in range(19):reeds(j*157,h+18,U(.21,.79))
 if z==5:
  for i in range(7):pagoda(278+i*438,h,U(.76,1.18),near)
  townscape(h,104)
 if z==7:
  pagoda(723,h,.8,near)
  for i in range(65):snowy(U(0,w),h+13,U(.09,.72))
 R(0,258,w,123,grad(0,260,0,380,a(haze,0),a(haze,.55)))
 R(0,h,w,H-h,grad(0,h,0,H,water1,mix(near,water1,.41),near))
 if z in [4,2,8,9]:
  for j in range(58):
   u=U(-80,w);v=U(341,740)
   if z==9:cloud(u,v,U(.6,2.1),ivory)
   else:
    leaf(u-200,v,u+308,v-27,U(5,99),a(ch([near,sky1,haze]),.33),-45)
    if z==8:glow(u,v,195,'ff520b',.48,.21)
 for i in range(3757):
  x=U(-25,w);v=U(h,H);sz=U(4,106)
  leaf(x,v,x+sz,v+U(-2,2),U(.6,3.1),a(ch([sky0,near,haze,moon,water1]),U(.07,.33)))
 for ii in range(660):
  v=U(h,785);u=m+random.gauss(0,22+(v-h)*.31)
  leaf(u,v,u+U(5,77),v+1,U(.6,3.3),a(moon,U(.21,.68)))
 if z in [0,3,6,5]:
  for i in range(52):reflection(U(0,w),h,U(.13,.65))
  for i in range(86):lotus(U(0,w),U(371,749),U(.23,.78))
 if z in [0,1,5,6]:bridge(1326,389,.85);bridge(2333,386,.71)
 if z==0:
  for x,v in [(-27,383),(2012,370),(2754,408)]:maple(x,v,.73)
 if z==9:glow(962,418,384,'ffc480',.49,.58)
def landform():
 # A continuous curved path. Collision uses the very same center and width in state.js.
 w=GROUND
 rp=list(range(-30,GROUND+100,10))
 def bank(offset=0):
  return [(x,top(x)-17+U(-4,6)+offset) for x in rp]+[(x,bottom(x)+18+U(-5,5)+offset) for x in reversed(rp)]
 bottomPath=bank(28);main=bank(0)
 P(bottomPath,near,ink,4)
 with clip(bottomPath):
  for x in range(-33,w,46):
   v=bottom(x);P([(x,v),(x+43,v),(x+47,v+64),(x+3,v+62)],mix(near,edge,.34),ink,2)
 P(main,dirt,near,3)
 with clip(main):
  for x in range(-45,w+30,70):
   y0=top(x);y1=bottom(x)
   for j in range(10):
    y=y0+(y1-y0)*j/10;xx=x+U(-31,32)
    E(xx,y,U(34,140),U(14,46),a(ch([edge,dirt,trim,far]),.21))
  if z in [0,2,5,6,9]:
   for j in range(-5,6):
    for k in range(-2,52):
     x=k*101+(j%2)*48+U(-9,9);v=center(x)+j*36+U(-3,3)
     a1=U(89,109);y1=v+center(x+a1)-center(x);g=U(27,40)
     path1=[(x,v+9),(x+8,v),(x+a1-11,y1+1),(x+a1,y1+9),(x+a1-2,y1+g-5),(x+a1-9,y1+g-2),(x+7,v+g),(x+1,v+g-6)]
     P(path1,mix(dirt,ch([haze,near,edge]),U(.015,.32)),mix(dirt,near,.53),1.7)
     ln(x+6,v+1,x+a1-11,y1+2,a(haze,.45),1)
     if k%2==1:L([(x+21,v+32),(x+37,v+17),(x+34,v+13),(x+53,v+7)],a(near,.34),1.3)
  if z in [1,3,5,7]:
   for i in range(43):
    x=i*121+U(-40,40);v=center(x)+U(-63,53);E(x,v,U(42,98),U(16,49),a(water1,.33))
    for j in range(4):
     u=x+U(-23,21);leaf(u,v-j*6,u+U(22,65),v-j*6,U(1,4),a(haze,.31))
  if z in [8,2]:
   for i in range(36):
    x=U(-23,w);v=bottom(x)+7
    pts=[(x+U(-48,48),v-j*22) for j in range(8)]
    L(pts,near,6)
    if z==8:L(pts,trim,2);glow(x,v-11,136,'ff3812',.43)
  for i in range(4433):
   x=U(-52,w);y=U(291,796)
   leaf(x,y,x+U(3,32),y+U(-5,5),U(.6,4.2),a(ch([haze,water1,near,edge,trim]),U(.15,.53)))
  for j in [-1,1]:
   for i in range(471):
    x=U(-31,w+11);y=center(x)+j*dist(x)+U(-8,14)
    E(x,y,U(33,84),U(9,39),a(edge,.25))
  for i in range(20):
   x=U(-34,w);y=center(x)
   glow(x,y,171,trim,.09,.4)
  R(0,230,w,552,grad(0,314,0,772,a(near,.36),'131b230b','08203227',a(near,.58)))
 for j in range(154):
  x=U(-20,w+15);y=top(x)+U(-21,4)
  if (z in [0,3,6] and int(x/280)%2==1) or z==9:continue
  with tr(x,y,U(.29,.9)):rock(0,0,1,1)
  if z not in (4,8):grass(x,y,U(.48,1.22),ch([None,edge,near]),I(0,10)==1)
 for x in range(29,w,92):
  v=bottom(x)+U(16,64)
  rock(x,v,U(.44,1.29))
  if z not in (4,8):grass(x,v,U(.84,1.7),ch([edge,near,None]),I(0,8)==1)
def decor():
 w=GROUND
 if z in [0,6]:
  for x,v in [(194,.8),(2125,.67),(3688,.72)]:inn(x,top(x)+6,v)
  for x,k in [(-55,1.12),(1408,.69),(2446,.92),(3104,.65),(4592,1.12)]:
   maple(x,top(x),k,0,1 if x<4100 else -1)
  if z==6:
   for x in range(-11,w,370):
    v=top(x);R(x-6,39,10,v-41,ink)
    L([(x+k*37,38+66*sin(k*pi/10)) for k in range(11)],ink,4)
    for j in range(1,9,2):lantern(x+37*j,94+66*sin(j*pi/10),.69,34)
  else:
   for x in [1165,2038,2813,3856]:
    v=top(x);ln(x,v,x,v-125,ink,6);ln(x,v-125,x+47,v-131,ink,5);lantern(x+40,v-78,.61,61)
 if z==1:
  for x in [-62,35,371,456,1229,1350,1726,2064,2139,2407,2919,3200,3442,3601,4291,4631]:
   for j in range(3):bamboo(x+j*26,top(x),U(.52,.97),1)
   if I(0,2):lantern(x,top(x)-172,.73,70)
  for x in range(0,w,311):
   song(x,top(x),U(.32,.82))
 elif z in [2,4,8]:
  for x in [-26,1485,2284,3705,4699]:
   profile(x,top(x),U(.63,1.33))
   if z==8:
    v=top(x);L([(x-15,v-189),(x-21,v-134),(x-82,v-114),(x-45,v-81),(x-62,v-11)],trim,4);glow(x-44,v-69,128,'ff3530',.53)
   else:fortress(x-17,top(x)-63,.96)
  for x in range(230,w,575):
   if z==8:
    for i in range(6):flame(x+U(-63,63),top(x),U(.9,3.1),'ff4109',True)
   else:flag(x,top(x),.94)
 elif z==3:
  for x in range(-12,w,367):
   reeds(x,top(x)+9,U(.4,1.1));reeds(x+116,bottom(x)+32,U(.54,.98))
  for j in [117,1404,2266,3489,4582]:song(j,top(j),1.03)
 elif z==5:
  for x in [-16,270,1467,2189,3563,4568]:
   roof(x,top(x)-128,.68);R(x-97,top(x)-122,22,122,near);R(x+79,top(x)-122,22,122,near)
   for v in [-1,1]:lantern(x+144*v,top(x)-94,.54,35)
   for t in range(7):bamboo(x-132+t*32,top(x),U(.27,.55))
 elif z==7:
  for j in range(35):
   x=U(-45,w);s=U(.41,1.18)
   if abs((x%1250)-710)<300:s*=.49
   snowy(x,top(x),s)
  for j in range(172):
   x=U(0,w);v=ch([top(x),bottom(x)])
   E(x,v+13,U(20,67),U(7,19),'eafaff86')
 elif z==9:
  for x in [94,428,1542,2014,2374,3486,4511]:
   y=top(x);R(x-12,0,24,y,grad(x-12,0,x+12,0,'af713f','ffe8a1','bb382d'))
   for i in range(4):R(x-22,y-15*i-11,44,12,ch([gold,red,'e0cd8f']))
   cloud(x,y-234,1.7,ivory)
   song(x+34,y,U(.39,1))
def fg():
 for x in range(-31,GROUND+170,106):
  v=U(787,887);s=U(.98,2.11)
  rock(x,v,s*1.15)
  if z in [1,3,7,9]:grass(x,v,s*1.26,near)
  if z in [0,6,2]:
   fol(x,v,171,81,[mix(trim,near,.25),mix(trim,near,.53),near,ink],185)
  if z==7:E(x,v-52,68,23,'bce0ed')
  if z==8:glow(x,v,134,'ff6b24',.41)
  if z==4:flag(x,v,.31)
 if z in [0,6,1,3,5,7]:
  for x in [-39,73,113,1108,1371,1505,2149,2575,3424,3490,4587]:
   fol(x,0,191,76,[ink,near,mix(trim,near,.62),mix(trim,near,.29)],212)
 for j in range(165):
  x=U(0,GROUND);v=U(619,817)
  leaf(x,v,x+U(-17,19),v+U(-4,14),U(1,6),a(trim,.75))
def build(n):
 choose(n);seed(n+251);blank(0,0,1)
 skyart();dump(picture(SKY,H).convert('RGB'),f'sky{n}',None,4,92,False)
 blank(0,0,1);landform();decor()
 g=picture(GROUND,H)
 for i in range(2):
  dump(g.crop((2304*i,0,2304*(i+1),H)),f'land{n}_{i}',None,4,90,False)
 blank(0,0,1);fg();f=picture(GROUND,H)
 for i in range(2):dump(f.crop((2304*i,0,2304*(i+1),H)),f'leaf{n}_{i}',None,3,88,False)
 sky=Image.open(OUT/f'sky{n}.webp').convert('RGBA')
 temp=Image.alpha_composite(Image.alpha_composite(sky.crop((0,0,1440,H)),g.crop((0,0,1440,H))),f.crop((0,0,1440,H)))
 temp.convert('RGB').save(ROOT/f'qa/land{n}.jpg',quality=91)
 print('baked',n,flush=True)
if __name__=='__main__':
 if len(sys.argv)>1:
  for i in sys.argv[1:]:build(int(i))
 else:
  from multiprocessing import Pool
  with Pool(4) as p:p.map(build,range(10))

