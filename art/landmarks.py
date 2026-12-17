"""Landmark illustrations for optional paths. Uses the palette of the current path."""
from paint import *
from actors import flame
def silhouettes(z,deep,mid,accent,haze,edge,stone):
 def cauldron(x,y,s):
  with tr(x,y,s):
   glow(0,-157,275,'ff9711',.86)
   for i in range(26):
    u=U(-114,114);flame(u,-159,U(2,7.7)*(1-.45*abs(u)/114),'ff9525',True)
   for k in [-1,1]:
    with tr(0,0,k,1):
     P('M42 -64L77 0 115 0 103 -83Z',edge,deep,7)
     P('M110 -118C185 -174 99 -261 74 -215L80 -179Q114 -216 115 -157Z',stone,deep,9)
     L('M98 -177Q113 -205 117 -151',accent,3)
   P('M-132 -167L-117 -53Q0 -1 117 -53L132 -167Z',grad(0,-169,0,-41,deep,stone,edge),deep,8)
   E(0,-167,148,24,mid,deep,13);E(0,-166,124,17,'fff190',haze,5)
   for k in [-1,1]:
    with tr(0,0,k,1):
     P('M4 -73L6 -122 77 -113 49 -87 28 -93 28 -105 39 -103 43 -95 55 -104 17 -113 21 -71Z',deep,accent,2)
     O(39,-101,6,accent)
   for v in [-132,-70]:
    L([(-119,v),(0,v+19),(119,v)],deep,9)
    L([(-118,v),(0,v+18),(118,v)],accent,2)
   spark(0,-106,17,cream)
 def long_chain(x,y,rot):
  with tr(x,y,rot=rot):
   for j in range(16):
    E(0,j*29,9 if j%2==0 else 4,21,None,deep,9)
    L([(0,j*29-16),(-6,j*29-12),(-7,j*29+6)],stone,2)
 if z==8:
  for j,(x,s) in enumerate([(214,.7),(861,1.15),(1491,.84),(2066,.94),(2640,1.02)]):
   for sign in [-1,1]:long_chain(x+185*sign,-120,sign*12)
   cauldron(x,376,s)
   for i in range(55):
    x0=x+U(-184,184);y=U(1,245);leaf(x0,y,x0+4,y-U(5,24),U(1,6),ch([haze,'ffe378','ee5522']))
 if z==2:
  # Wind-carved cliff and swallow marks in the wall above a lake.
  for x,w,h in [(71,453,242),(524,167,119),(691,203,84),(1262,378,188),(1640,279,118),(2289,203,162),(2492,422,226)]:
   with tr(x,369):
    R(-22,-h,w+22,h,grad(0,-h,0,1,mix(edge,haze,.48),mid,edge))
    for j in range(0,w,51):
     R(j,-h-29,31,30,stone)
     R(j-4,-h-29,39,7,accent)
    for j in range(0,h,28):
     for v in range(j%63-30,w-54,63):
      R(v,j-h,61,26,a(ch([stone,deep,mid,haze]),.27))
    R(-21,-h+5,w+21,7,deep)
    R(-18,-h+18,w+17,2,accent)
    for j in range(19):
     u=U(5,w);y=U(-h,0)
     P([(u,y),(u+U(12,52),y),(u+18,y-11)],a(deep,.4))
    if h>128:
     O(w*.55,-h*.44,h*.343,deep,stone,12);O(w*.55,-h*.44,h*.34,None,accent,3)
     for j in range(8):L([(w*.55-41,-h*.31+4*j),(w*.55+47,-h*.31+4*j)],a(accent,U(.12,.56)),2)
     spark(w*.55,-h*.51,32,accent)
  for i in range(59):
   with tr(U(72,2812),U(56,241),U(.15,.85),rot=U(-21,18)):
    P('M-61 -22Q-15 -16 -4 -4Q7 -43 68 -42Q23 -31 2 12L-7 9Q-23 -9 -61 -22Z',deep)
    L('M-5 0L-25 14 -3 4',accent,2)
 if z==4:
  for x in [170,990,1745,2647]:
   with tr(x,376,U(.83,1.09)):
    for sign in (-1,1):
     with tr(0,0,sign,1):
      P('M87 0L111 -226 199 -255 260 0Z',grad(0,-240,0,0,stone,edge),deep,6)
      for i in range(6):
       u=-i*41
       L([(106,u),(207,u-4)],deep,6)
       L([(106,u-5),(172,u-10)],accent,2)
      R(100,-253,113,32,deep);R(107,-237,94,3,gold)
      P('M131 -209L173 -206 150 -105Z',deep)
    P('M-242 -261L201 -281 241 -237 69 -207 -223 -238Z',edge,deep,9)
    O(0,-251,51,deep,accent,4)
    O(0,-250,29,None,accent,3);spark(0,-251,31,accent)
    for j in range(8):
     with tr(0,-251,rot=j*45):O(0,-41,4,cream)
    for j in range(4):L([(-81,-289+j*11),(167,-295+j*7)],deep,3)
    for j in range(8):
     with tr(U(-253,236),U(-38,4),rot=U(-45,49)):
      R(-41,-26,82,58,stone);R(-33,-26,6,58,accent)
  for j in range(70):
   u=U(0,2930);y=U(281,357)
   L([(u,y),(u+U(71,366),y-U(5,27))],a(haze,.29),U(.4,3))
 if z==7:
  for x in (370,1180,1837,2544):
   with tr(x,376,U(.78,1.12)):
    O(0,-119,132,grad(0,-259,18,-28,cream,'fbb365',haze),accent,7)
    O(0,-119,147,None,accent,2)
    glow(0,-134,245,'ffce74',.46)
    for side in (1,-1):
     with tr(0,0,side,1):
      q=[(184,11),(177,-35),(122,-73),(176,-124),(163,-190),(232,-232),(253,-303)]
      for j in range(len(q)-1):
       L(q[j:j+2],deep,32-j*4)
       L([(u,v-8) for u,v in q[j:j+2]],haze,6)
       x0,y0=q[j];vx=U(32,132)*(-1 if j%2==0 else 1)
       for k in range(4):
        u=x0+vx*U(.51,1.1);v=y0-U(36,142)
        L([(x0,y0),((x0+u)*.5,v+24),(u,v)],deep,6)
        for m in range(17):
         x1=u+U(-33,33);y1=v+U(-20,20)
         O(x1,y1,U(1,8),ch([cream,'ffd141','e89023','fff8c1']))
        E(u,v-12,22,4,haze)
    E(0,-11,129,8,'fff3be');E(0,-2,84,5,'f5d096')
 if z==3:
  for u in [306,1610,2448]:
   O(u,228,136,a('1fb7cf',.42),accent,4);O(u,228,130,None,haze,2)
   for x in range(10):
    with tr(u+U(-122,122),U(130,310),U(.36,1.21),rot=U(-17,17)):
     P('M-19 0Q-4 -17 27 0Q-4 17 -19 0L-34 -10 -34 12Z',a(cream,.61))
     O(12,-1,3,deep)
  for j in range(112):
   x=U(-20,2900);v=U(0,362);r=U(1,15)
   O(x,v,r,None,a(accent,.46),1.6);O(x-r*.4,v-r*.6,r*.24,a(cream,.61))

