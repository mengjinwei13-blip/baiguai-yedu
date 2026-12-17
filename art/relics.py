from paint import *
from actors import bell,flame
palette=['3de5e2','9bf86a','ff9441','4ec4ff','ffc04c','90fcd2','ff674a','9ca6ff','fc4d12','ffe08f']
def door(i):
 f=palette[i];d=mix(f,'08132b',.77);l=mix(f,'ffffdd',.45)
 O(0,0,121,grad(0,-113,0,100,ink,d,f),ink,10)
 O(0,0,110,None,gold,5);O(0,0,99,None,l,4)
 for r in [123,91]:O(0,0,r,None,ink,4)
 for j in range(16):
  with tr(rot=j*22.5):
   P('M-18 -110L0 -121 18 -110 0 -101Z',d,gold,2)
   O(0,-110,4,l)
 p=sk.Path();p.addCircle(0,0,91)
 with clip(p):
  O(-13,-22,49,grad(0,-72,0,18,cream,f))
  O(1,-33,43,d)
  for j in range(34):
   x=U(-112,109);y=U(-102,82)
   spark(x,y,U(2,8),l)
  for j in [0,1]:
   q=[(x,43+33*j+19*sin(.047*x+i)-19*cos(x*.021+i*.25)+U(-8,9)) for x in range(-111,114,7)]
   P(q+[(111,95),(-111,95)],mix(d,ink,j*.6),l,2)
  glow(7,66,99,f,.72)
 for j in range(3):
  w=82+18*j;y=89+j*16
  R(-w,y,w*2,16,ink);R(-w,y,w*2,5,gold);R(-w+4,y+6,2*w-8,6,d)
 for sign in [-1,1]:
  with tr(0,0,sign,1):
   R(88,36,20,70,d);L('M86 58L110 58 M87 81L110 81',gold,3)
   flame(97,44,1.65,f,True)
def token(i):
 if i==0:
  P('M-53 -17L-120 -63 -103 -7 -123 55 -56 23',grad(-126,0,-52,0,'df2f26',gold),ink,4)
  E(18,1,85,67,grad(-53,-68,33,75,'d83124','fa9734','ffe280'),ink,5)
  for x in [-20,8,32,55]:
   L([(x-14*cos(v*pi/139),v) for v in range(-56,57,4)],'a23821',3)
  L('M-11 -66Q-1 -143 54 -79',gold,5)
  O(57,-69,21,cream,ink,4)
  O(64,-7,19,cream,ink,3);O(67,-6,13,ink);O(71,-12,4,cream)
  L('M14 71L12 90',red,5);bell(12,96,1.02)
 elif i==1:
  with tr(rot=29):
   for j in [-1,0,1]:
    v=j*69
    R(-36,v-34,72,68,grad(-36,0,36,0,'164842','8fbe4d','304a1a'))
    E(0,v-32,39,9,mint,ink,4)
   L('M-36 -100L-36 100 M36 -100L36 100',ink,3)
   for s in [-1,1]:
    with tr(23,18,s,1):leaf(0,0,82,-107,36,'78b54e',21);leaf(0,0,112,-43,37,'255e3b',6)
 elif i==2:
  P('M-103 24L-49 -75 5 -94 62 -68 100 36 56 94 -53 82Z','a5261b',ink,6)
  P('M-103 24L-49 -75 5 -94 62 -68 -8 -29Z','ffbe5e')
  P('M-103 24L-8 -29 22 36 -57 82Z','ed5420')
  P('M-8 -29L62 -68 100 36 22 36Z','c73d14')
  L('M-59 55 L-8 -29 15 -43 15 7 74 -52',cream,7)
 elif i==3:
  P('M0 -129C-14 -86 -96 -42 -83 39 C-67 142 69 142 83 39 C96 -42 14 -86 0 -129',grad(-31,-98,21,107,'94fff9','3469cc','92ffff'),ink,5)
  E(-32,-1,15,29,'fdfdda')
  L('M-59 27Q-32 105 42 73',cream,6);spark(33,34,34,cream)
 elif i==4:
  with tr(rot=24):
   for j in range(6):
    x=-85+j*30
    P([(x,-84),(x+17,-103+j*7),(x+28,-85),(x+28,90),(x+1,90)],grad(x,-86,x+20,86,'f9df91','b27634'),ink,4)
    L([(x+13,u) for u in [-35,-14,22,33]],'823519',3)
    L([(x+11,-7),(x+19,5),(x+7,14)],'823519',4)
   for u in [49,-48]:L([(-101,u),(102,u)],red,10)
   bell(-62,62,1.63)
 elif i==5:
  O(0,-82,32,None,ink,19);O(0,-82,32,None,gold,8)
  bell(0,12,6.46)
  P('M0 -74Q-128 -35 -117 -85L-86 -65 -116 -113 Q-72 -113 0 -74 M0 -74Q99 -140 126 -78L87 -85 100 -63 Q45 -91 0 -74',red,ink,4)
 elif i==6:
  P('M0 -127L125 0 0 127 -125 0Z',grad(0,-100,0,100,'f9632f','af1015'),ink,6)
  P('M0 -106L106 0 0 106 -106 0Z',None,gold,4)
  T(0,42,'春',116,cream,'ma','m')
 elif i==7:
  L('M-86 104Q-59 -2 97 -77 M-31 16L-53 -83 M17 -29L111 -37','491d26',12)
  for x,y in [(-34,-26),(38,-33),(50,26)]:
   leaf(x,y,x+67,y-81,30,'387b4b',12);leaf(x,y,x-96,y-42,35,'a7c346',8)
  for x,y in [(-47,-88),(98,-45),(-71,28),(20,-31),(57,33)]:
   with tr(x,y):
    for p in range(5):
     with tr(rot=p*72):E(0,-14,13,18,'ffca4c',ink,2)
    O(0,0,8,red,ink,3)
 elif i==8:
  flame(0,72,6.98,'ff4e17',True)
  E(0,73,77,21,'411f26',ink,6)
  for x in range(-67,77,20):O(x,71,11,gold,red,4)
  P('M-73 80L-44 116 43 116 76 80 0 96Z',red,ink,5)
 else:
  P('M-97 -39L90 -39 90 90 -97 90Z','ffd88a',ink,6)
  P('M-96 -39L-3 43 90 -39Z',cream,ink,5)
  O(-7,38,20,red,ink,3);spark(-7,38,16,gold)
  P('M-34 4Q-36 -97 113 -116L91 -75 70 -68 78 -63 34 -19Z',grad(-49,0,112,-122,'277e9b','d6feff'),ink,5)
  L('M-47 18L93 -98',ink,4)
 spark(-63,-55,19,'ffffca')
def bake():
 for i in range(10):
  for name,fn in [('door',door),('token',token)]:
   seed(212+i);blank(650,650,2)
   with tr(162,162):fn(i)
   dump(picture(650,650),name+str(i),292,2,94)
if __name__=='__main__':bake()

