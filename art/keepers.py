"""Actor rigs for the 10 regional keepers and 10 quest givers.

Each actor has an independent silhouette in local design units, feet at y=0.
A single union trim over every pose preserves a constant ground pivot. Draw in
sRGB at 2.8x, prefilter to the actual scene density. Rebuild after fauna.py, stride.py and outfit.py.
Usage: python art/keepers.py keepers [0 1 ...] or python art/keepers.py all
"""
from paint import *
from actors import knot, bell, tag, fish, flame
QA=ROOT/'qa'/'keepers'
QA.mkdir(parents=True,exist_ok=True)

# Local line colours, highlights, and materials
I0='101e2c'; I1='223849'; I2='4c6767'; S0='713526'; S2='ffce91'; P0='fffad8'
Y='ffcb63'; G='ac5527'; A='8ff9dc'; verm='ec422f'; warm='ff974a'; W='fff4ce'; snow='dff9f4'
def b(d,cl,edge=I0,w=3):P(d,cl,edge,w)
def goldbar(d,w=6,cl=Y):
    L(d,I0,w+3);L(d,cl,w);L(d,ivory,max(1,w*.28))
def band(x,y,rot=0,s=1,cl=verm,n=5):
    with tr(x,y,s,rot=rot):
        for j in range(n):ln(-6,j*4,6,j*4-2,cl,3)
def disk(x,y,s=1,cl='16766d',rim=Y):
    with tr(x,y,s):
        O(0,0,13,grad(0,-12,0,13,P0,rim,G),I0,2.3);O(0,0,9,cl,I0,1.4)
        # Regional seals are carved rather than printed on the keeper's clothing.
        if sigil==0:
            P('M-7 0Q-4 -6 3 -1L7 -4 6 0 7 4 2 1Q-5 6 -7 0',P0)
            O(-4,-1,1,I0)
        elif sigil==1:
            b('M-4 5Q-7 -3 6 -6Q4 5 -4 5Z',P0,None)
            leaf(-5,6,3,-3,1.75,cl,-1.5)
        elif sigil in [2,8]:
            P('M-1 7Q-8 4 -4 -4L-3 -1Q-1 -5 -1 -7Q7 -1 5 4L7 1Q6 6 -1 7Z',P0)
            P('M0 7L0 0Q5 5 0 7Z',cl)
        elif sigil in [3,4]:
            P('M-6 0L0 -7 6 0 0 7Z',P0)
            P('M-3 0L0 -4 3 0 0 4Z',cl)
        elif sigil==5:
            P('M-3 -7L3 -7 0 -1 6 -3 -3 7 0 1 -5 2Z',P0)
        elif sigil==6:
            O(-1,0,6,P0);O(2,-2,5,cl)
        elif sigil==9:
            for i in [-58,0,58]:
                with tr(0,3,1,rot=i):leaf(0,0,0,-8,3.6,P0)
        else:
            spark(0,0,7,P0);O(-4,-6,1.5,P0)
def daisy(x,y,s=1,cl='e54420',tip=W,r=0):
    with tr(x,y,s,rot=r):
        for j in range(6):
            with tr(rot=60*j):
                b('M0 0 Q-13 -13 0 -21 Q13 -13 0 0Z',grad(-2,-18,0,0,tip,cl,cl),I0,1.2)
                leaf(0,-6,0,-15,1.2,W)
        O(0,0,5,Y,I0,1.5);O(-1,-1,1.9,P0)
def tassel(x,y,s=1,rot=0,cl=verm,gem=Y):
    with tr(x,y,s,rot=rot):
        ln(0,-2,0,17,I0,3);ln(0,-2,0,17,gem,1.5)
        O(0,5,4.2,gem,I0,1.5);O(-1,4,1.2,P0)
        b('M0 15 Q6 17 5 31 L10 56 6 54 5 59 -2 55 -8 57 Q-5 13 0 15Z',grad(-4,25,5,46,'fe9d51',cl,'8d2426'),I0,1.6)
        L('M-4 22L4 22 M-5 25L5 25',gem,1.8)
        L('M-1 30L-3 53 M1 31L3 52','fff3bd72',1.4)
def metal(d,x,y,w,h,cl='617974'):
    b(d,grad(x,y,x+w,y+h,mix(cl,W,.8),cl,mix(cl,I0,.67),cl),I0,3)
def silk(d,x,y,w,h,cl='388d82',dark=None):
    b(d,grad(x,y,x+w,y+h,mix(cl,W,.34),cl,dark if dark else mix(cl,I0,.75)),I0,3)
def shoe(x,y,s=1,r=0,cl=I1,flip=1):
    with tr(x,y,s*flip,s,rot=r):
        b('M-13 -33 L13 -34 16 -15 17 -3 Q-4 2 -36 -2 L-39 -7 -37 -15 Q-22 -11 -13 -21Z',grad(0,-32,2,-2,cl,I0))
        L('M-36 -6 Q-6 -3 15 -7',gold,2.5);P('M-34 -13L-23 -12 -17 -20 -14 -15 -24 -10Z',W)
        L('M-12 -24L10 -26 M-12 -29L9 -31',mix(cl,W,.53),1.8)
def fist(x,y,s=1,r=0,skin=S2,flip=1):
    with tr(x,y,s*flip,s,rot=r):
        b('M14 -3 L9 -12 0 -14 -8 -10 -11 -4 -8 6 -2 10 8 8 12 3Z',grad(-5,-13,3,5,mix(skin,P0,.5),skin,mix(skin,S0,.51)),I0,2)
        L('M-9 -3L-1 -1 M-8 1L0 3 M-5 6L-1 7',S0,1.4)
        b('M8 -10L2 -15 -7 -12 Q-11 -9 -6 -7 L0 -8 0 -4 6 0',skin,S0,1.3)
def palm(x,y,s=1,r=0,skin=S2,flip=1):
    with tr(x,y,s*flip,s,rot=r):
        b('M13 -5L-2 -3 -16 -10 Q-25 -10 -18 -5 L-13 -1 -27 -4 Q-31 -3 -28 1 L-12 8 -1 10 15 6Z',grad(-3,-9,2,10,mix(skin,P0,.65),skin,mix(skin,S0,.52)),I0,2)
        L('M-15 -2L-8 1 M-20 2L-9 6 M-1 2L4 -1',S0,1.2)
def face(comp='alert',skin=S2,hair=I0,eye='9e4621',woman=False,old=False,square=False):
    # Left-facing three-quarter head, centred on the nearer eye.
    x=0;light=mix(skin,'fff6c5',.67);shadow=mix(skin,'9d2024',.57)
    b('M-12 24 L-14 56 Q0 66 18 46 L17 14Z',grad(0,23,4,61,shadow,skin),I0,2.1)
    E(3,-12,48,51,hair,I0,2.8)
    contour=('M-38 -18 L-40 0 -45 8 -40 11 -37 30 -19 38 8 33 29 18 38 -23 14 -44Z' if square else 'M-40 -18 Q-40 -11 -39 1 L-44 7 -39 10 Q-39 25 -19 35 Q-4 38 21 20 L35 4 31 -21 9 -46Z')
    b(contour,grad(7,-40,-26,31,shadow,skin,light),I0,2.3)
    with clip(contour):
        P('M-46 -13 Q-30 -19 -26 -17 L-29 -9 -16 -17 Q8 -8 11 4 L11 -8 31 13 33 -33 2 -46 -41 -38Z',a(shadow,.62))
        P('M-38 22 Q-24 38 17 18 L19 35 -33 49Z',a(shadow,.64))
        E(5,10,9,3.8,'f661484d')
        E(-37,8,6,3,'f6614851')
    b('M21 -5 Q29 -16 35 -4 Q38 8 24 12 L20 8',skin,I0,1.7)
    L('M26 3Q32 -7 32 -1 L29 6 M-28 5 L-30 9 -27 9',shadow,1.55)
    for sg in [1,-1]:
        with tr(-6 if sg==1 else -34,0,1 if sg==1 else -.53,.92 if sg==1 else .77):
            if blink or comp=='peace':
                L('M-11 -1 Q-4 4 10 -2 L14 -5',I0,2.9)
            else:
                high=comp in ('joy','curious')
                d='M-12 1 Q-9 -10 11 -6 Q9 7 -3 7Z' if high else 'M-12 2 Q-7 -5 10 -5 Q6 7 -2 6Z'
                b(d,W,I0,1.6)
                with clip(d):
                    E(-4,.8,6.6,7.7,eye,I0,1.3);O(-5,-1,4.4,I0);O(-2,-2,2,P0);O(-6,3,.86,Y)
                L('M-11 0Q-8 -6 11 -7L14 -9' if high else 'M-12 2Q-8 -3 11 -6L14 -8',I0,3)
            if woman:
                P('M6 -5L16 -10 11 -4 14 -5 9 -1Z',I0)
                L('M10 6L14 5 M8 8L13 8',a(red,.68),1.35)
            if comp in ('firm','fierce'):
                P('M-12 -6L-13 -10 3 -17 14 -16 5 -14Z',hair,I0,.8)
            else:
                L('M-13 -11 Q0 -18 11 -13',hair,2.2 if woman else 3.1)
            if old:
                L('M8 6L16 4 M9 8L16 8 M9 10L15 13',a(S0,.69),1.35)
    if comp=='joy':
        b('M-29 18 Q-21 20 -13 15 Q-19 28 -29 18',red,I0,1.6)
        L('M-25 20L-18 19',P0,1.45)
    elif comp=='curious':
        E(-23,19,3.2,2.4,red,S0,1.25)
    elif comp in ('firm','fierce'):
        L('M-29 18 L-18 18 -15 20',S0,2)
    else:
        L('M-28 18 Q-18 21 -13 16',S0,2)
    if woman:leaf(-27,21,-16,20,2.2,'c74733',1)
    if old:L('M-35 15 Q-29 17 -30 24 M-12 13Q-6 17 -7 21 M-12 24Q-18 28 -23 26',a(S0,.69),1.45)
def haircap(cl=I0,wind=0,part=0):
    shine=mix(cl,'97c7ce',.34)
    if part==0:
        d='M-45 -9 Q-51 -51 -18 -60 Q14 -73 37 -44 Q56 -17 40 19 L39 -4 31 -12 Q19 -9 22 19 L12 5 11 -17 3 -28 Q-19 -14 -26 -9 L-19 -24 Q-38 -12 -46 -13Z'
    elif part==1:
        d='M-46 -12 Q-51 -76 8 -63 Q57 -56 46 -1 L40 21 34 -5 29 -12 Q19 -10 17 5 L19 21 Q6 5 11 -17 L-5 -28 -17 -19 -16 -31 -33 -19 -30 -29Z'
    else:
        d='M-42 -18 Q-46 -64 -4 -64 Q53 -65 47 -1 L42 22 33 -12 17 -8 13 11 Q-1 -7 -12 -37 Q-26 -23 -42 -18Z'
    b(d,cl,I0,2)
    with clip(d):
        L('M-40 -21 Q-12 -57 13 -45 M-45 -25 Q-21 -59 -1 -50 M14 -49 Q41 -28 42 -9',shine,2.3)
        leaf(-36,-29,-10,-48,3.6,shine,5)
        leaf(6,-40,28,-21,3.6,shine,-6)
        L('M18 -54 Q40 -38 43 -21 M-16 -29 Q-31 -15 -51 -16',shine,1.3)
def bun(x,y,s=1,r=0,cl=I0):
    with tr(x,y,s,rot=r):
        E(0,0,27,24,grad(-14,-20,18,19,mix(cl,W,.31),cl,cl),I0,2.9)
        L('M-18 -7 Q-3 -24 15 -11 M-9 -6 Q4 -15 14 -4 M-10 15 Q9 22 18 6',mix(cl,'a9d3cf',.49),1.8)
def plume(x,y,s,r,c1,c2):
    with tr(x,y,s,rot=r):
        b('M-2 4 Q-33 -65 14 -112 Q6 -88 11 -76 L22 -84 Q23 -57 13 -41 L22 -55 Q21 -17 3 4Z',grad(0,-120,0,0,c1,c2,I0),I0,2)
        L('M0 7Q-6 -77 12 -106',Y,2)
        for i in range(5):
            leaf(1,-14-i*11,15,-33-11*i,2.5,c1,-2)
def strands(x,y,s=1,cl=I0,angle=0):
    with tr(x,y,s,rot=angle):
        d='M-17 -2 C-23 44 19 18 33 83 Q36 128 84 135 Q56 129 67 101 Q91 125 106 110 C56 95 109 16 26 5Z'
        b(d,grad(17,15,77,130,cl,mix(cl,'7894a1',.37),cl),I0,2.3)
        L('M-5 5 C-7 41 45 21 45 74 Q48 104 59 108 M24 14 Q74 43 59 89 M45 45 Q79 82 63 92',mix(cl,'b6dbe0',.28),2.3)
        L('M5 7 Q86 13 84 55 Q87 101 125 94',cl,2.8)
def ripple(x,y,s=1,cl=W):
    with tr(x,y,s):
        L('M-30 4 Q-11 3 -10 -8 Q-8 -19 4 -16 Q13 -14 9 -6 Q5 0 1 -4 Q-1 -8 3 -9 M-5 5 Q8 7 14 -4 Q19 -12 28 -5',cl,2.2)
def keeper_lantern(x,y,s,rot,c1='ef4c28',c2=Y):
    with tr(x,y,s,rot=rot):
        glow(0,6,62,c1,.37)
        L('M0 -30L0 -18',I0,3)
        E(0,0,21,22,radial(-5,-5,28,P0,c2,c1),I0,2.6)
        for i in (-1,1):
            with tr(0,0,i,1):
                L('M5 -21Q19 0 5 21 M0 -20L0 20','88342a9c',1.6)
        for j in (-23,20):
            R(-12,j,24,6,I0);ln(-10,j+3,10,j+3,Y,1.35)
        tassel(0,24,.56,-rot*.6,c1,c2)
        glow(-3,-1,16,c2,.28);spark(-4,-1,6,P0)


def jiang_zhao():
    # Fisherman's split jacket, cork float, bundled rush cape, steering oar.
    sea='247b83';warm='f06028';skin='d79157'
    shoe(-46,-2,1,4);shoe(54,-6,1,-12,'24403e',-1)
    silk('M-41 -147L29 -142 74 -69 63 -48 60 -18 36 -21 28 -50 7 -66 -12 -82 -32 -68 -29 -60 -41 -20 -62 -22 -72 -68Z',-34,-134,48,95,'334d58')
    P('M-54 -61L-6 -115 -13 -75 -28 -63 -35 -48Z M20 -91L55 -65 43 -52 64 -48 38 -43Z',I0)
    for side in [-1,1]:
        with tr(side*47,-22,side,1,rot=side*12):
            b('M-13 0L11 0 17 -29 -12 -32Z','d59e5b')
            L('M-12 -24L14 -16 M-11 -14L11 -7 M-12 -18L12 -25 M-11 -6L14 -16',I0,2.5)
    with tr(0,2*breath):
        with tr(30,-207,1,rot=4*wind):
            # Split rain cape. Loose ends lead behind the shoulders.
            cape='M-27 -32 Q64 -25 91 47 L98 45 116 115 84 100 86 112 38 105 -35 68Z'
            silk(cape,3,-37,63,134,'b96e37')
            with clip(cape):
                for i in range(46):
                    x=U(-35,89);y=-38+max(0,x)*.8
                    leaf(x,y,x+U(18,77),135,U(2,7),ch(['874423','ffbf52','602d22','d19043']),-8)
                L('M-15 -2Q48 -9 111 55 M-20 13Q69 18 129 102',I0,3)
        silk('M-38 -230L-63 -202 -103 -197 -93 -134Q-64 -123 -13 -148L15 -204Z',-88,-193,42,47,sea)
        b('M-108 -206L-85 -201 -78 -149 -100 -142Z',I1);L('M-96 -200L-90 -145',Y,3)
        silk('M-30 -233Q0 -249 42 -223L25 -154 69 -99Q-13 -49 -70 -89L-49 -150Z',-15,-235,3,139,sea,'0c3244')
        b('M-50 -212L-22 -160 26 -219 13 -232 -21 -194 -41 -230Z',W,I0,2.5)
        L('M-43 -216L-22 -176 21 -224 M-58 -93Q-21 -65 59 -106',Y,3)
        P('M-40 -151L-26 -142 -14 -91 -8 -148Z M1 -142L24 -150 53 -110 25 -128Z',I0)
        b('M-51 -166Q-10 -148 36 -172L38 -149Q-7 -135 -55 -147Z','ae3823')
        L('M-50 -160 Q-7 -145 33 -166',warm,4);disk(-23,-153,.88,sea)
        ripple(-35,-106,.62,Y);ripple(21,-112,.61,Y)
        # paddle projects to left; left hand grasps it at shoulder height
        with tr(-110,-200,rot=9+2.6*wind):
            L('M0 -144L0 115',I0,14);L('M0 -142L0 114','a86129',9);L('M-2 -142L-3 113',Y,1.8)
            b('M-8 82 L-18 105 -21 167 -1 190 17 172 14 107 4 82Z',grad(-18,116,14,112,'fcbb5e','a75424','542720'))
            L('M-1 91L-4 180 M-13 120L-1 138 10 122',Y,2.6)
            band(0,82,0,.96);band(0,-136,0,1,verm,4)
            disk(0,-149,.65,sea)
            L('M2 -116Q-30 -129 -42 -106 M2 -118L-42 -105',I0,3.6)
            keeper_lantern(-42,-84,.81,wind*6-6,warm)
        fist(-109,-200,1.12,-11,skin)
        with tr(-6,-268,1.04,rot=-3+breath*2):
            bun(25,-53,.94,-13)
            face('alert',skin,square=True);haircap(part=2)
            b('M-40 7Q-38 29 -20 34Q1 28 12 10L18 11 12 35 5 31 -6 46 -10 40 -16 54 -27 42 -32 44 -42 22Z',I0)
            P('M-30 13Q-24 11 -19 14L-14 12 -6 17 -14 17 -20 15 -31 17 -40 14Z',I0)
            L('M-32 32L-24 40 M-4 35L5 27',I2,2.7)
            b('M-50 -21Q-29 -38 -6 -33L36 -43 42 -28 27 -18 3 -21 -49 -10Z',verm)
            L('M-46 -17 Q-19 -25 35 -31',Y,2);disk(26,-28,.69)
            with tr(45,-29,.85,rot=wind*8):
                b('M-7 -4Q21 -24 68 -7L89 -12 76 0 93 12Q29 0 8 6L22 21 47 35 14 27Z',warm,I0,2.4)
        b('M-46 -232Q-20 -203 44 -235L58 -212Q17 -184 -23 -197Z',grad(0,-228,7,-192,Y,warm,'a3331e'))
        L('M-19 -207Q16 -200 51 -224',W,2)
        # Front shoulder and coil of rope.
        silk('M27 -225Q67 -223 77 -163L57 -125 31 -135 18 -166 -2 -182Z',16,-220,39,81,sea)
        P('M9 -187Q24 -198 55 -193L63 -179 29 -184 44 -172 31 -168Z','7eddb2')
        b('M26 -162L68 -173 75 -134 54 -124 32 -133Z',I1)
        L('M31 -156L68 -167 M32 -151L70 -161',Y,2.3)
        fist(34,-133,1,27,skin)
        for j in range(3):
            E(59+j*6,-108,29,34,None,I0,8);E(59+j*6,-108,29,34,None,'ebab54',4.5)
        band(63,-143,-87,.82,red,4);tassel(53,-137,.86,-7*wind)
        fish(28,-95,.83,15+wind*7,'d2eea7')
        L('M40 -97L51 -136',Y,1.5);O(30,-96,1.2,I0)

def ye_yao():
    # Light step, double buns, leaf cape, long bamboo flute with a jade pendant.
    leafg='349956';tea='0f5646';moss='c3ed7c';jade='76e9b9'
    shoe(-10,-2,.93,1,tea);shoe(65,-22,.85,-30,tea,-1)
    b('M-30 -137 L20 -137 62 -77 84 -34 61 -22 27 -58 6 -73 -3 -18 -27 -17 -35 -84Z',grad(-10,-129,20,-18,'599b70',tea,I0))
    b('M-34 -58L-4 -59 -5 -24 -30 -23Z',cream);b('M30 -61L59 -75 79 -40 58 -27Z',cream)
    L('M-32 -52L-6 -42 -27 -34 -4 -29 M35 -59L63 -56 51 -40 72 -43',tea,3.5)
    with tr(0,breath*2.6):
        with tr(17,-235,1,rot=wind*5-3):
            strands(16,-26,1.19,I0,-6+wind*9)
            d='M0 -24 Q137 -14 143 73 L152 116 106 105 119 145 Q26 94 0 11Z'
            silk(d,18,-17,106,103,'41944e',tea)
            with clip(d):
                L('M11 -14 Q107 59 115 143 M11 -14Q115 18 143 109 M20 4Q93 75 102 130',moss,2.4)
                for x,y,u,v in [(62,32,119,36),(78,52,147,67),(91,74,123,80),(97,93,132,98)]:
                    leaf(x,y,u,v,9,moss,-6)
            tassel(115,112,.74,-8*wind,'3aaa79')
        silk('M-28 -238Q2 -248 31 -219L23 -153Q69 -97 92 -86Q17 -57 -72 -91L-26 -153 -50 -216Z',-19,-214,34,134,'7ad275',tea)
        b('M-43 -214L-11 -172 23 -221 8 -235 -13 -193 -38 -233Z',ivory)
        P('M8 -201 L-28 -156 -46 -107 -29 -114 -19 -146Z M17 -142L31 -108 44 -98 57 -99Z',tea)
        d='M-34 -156L21 -157 36 -93 -1 -57 -52 -88Z'
        silk(d,-20,-156,25,64,'3fa662')
        L('M-38 -121L-45 -92 0 -67 30 -94 19 -127 M-39 -90L-2 -73 22 -91',Y,2.2)
        for r in [-55,-22,12,49]:
            with tr(-7,-84,.72,rot=r):
                leaf(0,0,0,-57,12,moss,8)
                leaf(1,-4,-4,-38,2,W,2)
        b('M-38 -163L24 -164 31 -144 -38 -141Z',verm);L('M-36 -158L24 -157',Y,3)
        disk(6,-151,1,tea);tassel(13,-148,.94,-wind*11-12)
        silk('M-38 -222L-82 -185 -99 -192 -112 -177 -90 -130Q-30 -139 -18 -195Z',-82,-199,43,72,leafg)
        b('M-95 -207Q-116 -199 -110 -133L-78 -131 -80 -161 -87 -205Z',tea)
        L('M-102 -195L-101 -151 -89 -140 M-92 -196L-88 -156',moss,3)
        with tr(-8,-268,1.05,rot=breath*2-1):
            bun(-33,-46,.75,0);bun(38,-50,.95,12)
            face('joy','ffc983',eye='349d71',woman=True);haircap(part=1)
            b('M-49 -33L-24 -45Q-5 -38 10 -31L30 -42 43 -33Q13 -15 -12 -29L-42 -24Z','218362',I0,2)
            for r in [18,45,70]:
                with tr(28,-41,.91,rot=r+wind*3):
                    b('M-3 0 Q-32 -32 10 -62 Q7 -50 16 -30 L8 -34 9 -9Z',grad(-16,-58,17,-31,moss,'55a956',tea),I0,1.8)
                    L('M0 0Q-8 -35 8 -54',Y,1.4)
            daisy(26,-35,.8,'f58131',P0);disk(-21,-35,.49,tea)
            L('M-13 -24L-18 -16 -21 -24',verm,2)
            tassel(30,-1,.75,-9+wind*9,leafg)
            L('M-28 12Q-22 17 -16 12',I0,1.5)
        silk('M27 -224Q45 -219 57 -184Q55 -131 2 -123L-26 -187 -32 -205Z',3,-221,20,85,leafg)
        b('M-26 -209L-45 -183 -6 -124 20 -153 10 -192Z',tea)
        L('M-24 -200L-35 -180 0 -133 M-20 -194L-27 -181 -3 -148',Y,2.8)
        b('M-39 -191 L-55 -233 -39 -241 -15 -207Z',W)
        L('M-50 -219 L-33 -227 M-47 -213 L-29 -221',tea,2.3)
        b('M-107 -194 L-119 -205 -105 -214 -91 -202Z',W,I0,1.9)
        # Hands move with the flute at the lip, opposite the long silk tails.
        with tr(-30,-249,1,rot=-22+wind*3):
            goldbar('M-168 0L49 0',10,'488246');ln(-166,-4,46,-4,moss,1.4)
            for i in range(10):O(-25-i*11,1,1.95,I0)
            for i in (-163,-158,-66,-61,10,38,43):ln(i,-5,i,5,Y,3)
            disk(-170,0,.51,'489576')
            tassel(-143,6,1,20-wind*8,verm)
            with tr(-88,9,.84,rot=18):
                palm(1,3,1,13)
                for i in range(3):
                    ln(-12+i*7,-10-(i%2)*2,-14+i*7,3,I0,7.5);ln(-12+i*7,-10-(i%2)*2,-14+i*7,4,S2,5)
            with tr(-18,4,.96,rot=11):
                palm(1,6,1,6)
                for i in range(3):
                    ln(-12+i*7,-10-(i%2)*3,-14+i*7,5,I0,7.5);ln(-12+i*7,-10-(i%2)*3,-14+i*7,6,S2,5)
        daisy(36,-196,.6,'f8b737',W)
        for j,(x,y) in enumerate([(79,-214),(108,-169),(-114,-118)]):
            leaf(x,y+wind*7,x+23,y-7+wind*7,8,moss,(-1)**j*5)

def qi_hongying():
    # Layered lamellar armour, winged helm, tall spear and split pennon.
    crimson='c12e2e';crims_dark='772129';iron='3e5363';shine='a1d2ce'
    with tr(28,-236,1,rot=6*wind):
        d='M-10 -9 Q55 -53 106 15 C141 71 96 126 175 132L133 149 165 155Q125 188 58 164L62 177Q-11 143 -17 101Z'
        silk(d,144,41,20,98,'e94222',crims_dark)
        with clip(d):
            P('M-4 -21Q115 -14 101 94Q99 118 136 135Q79 133 66 78Q90 128 74 151L-14 100Z',crims_dark)
            L('M26 124Q82 184 159 145 M17 127Q77 196 151 163',Y,3.1)
            ripple(108,144,.72,Y)
    shoe(-66,-1,1,3,iron);shoe(68,-1,1,-4,iron,-1)
    b('M-19 -147L29 -149 73 -100 86 -34 49 -23 24 -72 1 -84 -33 -69 -45 -29 -83 -33 -82 -79Z',I1)
    for sign in [-1,1]:
        with tr(sign*61,-57,sign,.93,rot=-sign*15):
            metal('M-25 -32L6 -41 25 -29 21 38 -13 39Z',-27,-25,52,13,iron)
            L('M-21 -21L5 -12 25 -23 M-17 -8L5 1 24 -11 M3 1L5 36 M-16 23L4 29 21 23',Y,2.7)
            disk(5,-26,.82,crimson)
    with tr(0,breath*2):
        with tr(-1,-190,rot=wind*1.4):
            # broad steel spear, triangular signal flag
            b('M-121 -132L-97 -136Q-104 -92 -36 -95L-48 -85 -37 -75 -52 -76 -31 -60Q-113 -66 -107 -112Z',crimson)
            L('M-106 -116Q-96 -80 -61 -85 M-99 -97L-77 -78',Y,2)
            L('M-93 176L-119 -158',I0,14);L('M-93 176L-119 -158','6a3433',9);L('M-96 176L-122 -158',Y,2)
            metal('M-119 -131L-136 -141 -134 -162 -124 -210 -106 -161 -105 -142Z',-137,-166,34,6,shine)
            P('M-124 -196L-124 -150 -132 -157Z',P0);L('M-124 -194L-120 -146',I0,2)
            band(-116,-129,-6,1.14,verm,5);tassel(-132,-128,.95,-10-wind*8,verm)
            disk(-116,-138,.83,crimson)
        b('M-35 -232L-73 -195 -112 -209 -117 -180 -70 -148 -29 -172Z',iron)
        L('M-105 -195L-71 -180 -54 -194 M-90 -200L-98 -172 M-80 -198L-88 -165',Y,3)
        fist(-108,-201,1.17,14)
        b('M-46 -156L27 -159 84 -92 47 -65 -6 -79 -63 -57 -86 -91Z',crims_dark)
        for x,y,rot in [(-55,-117,14),(39,-119,-14),(-4,-120,5)]:
            with tr(x,y,1,rot=rot):
                metal('M-20 -29L20 -28 28 37 1 53 -24 40Z',-14,-21,24,52,iron)
                for j in range(4):
                    L([(-22,-14+j*13),(0,-8+j*13),(21,-14+j*13)],Y,1.9)
                    for a0 in [-12,11]:O(a0,-17+j*13,1.8,Y)
        metal('M-58 -230Q0 -253 46 -226L36 -145Q1 -132 -47 -149Z',-67,-235,114,49,iron)
        b('M-49 -211L-13 -177 44 -209 39 -183 -11 -158 -45 -179Z',crimson)
        L('M-51 -208L-14 -173 34 -206 M-50 -188L-13 -161 35 -184',Y,3)
        metal('M-51 -168Q-4 -151 42 -166L43 -144Q-17 -131 -55 -146Z',-12,-171,5,29,G)
        disk(-16,-149,1.23,crimson)
        strands(11,-306,1.16,I0,-45+wind*9)
        with tr(-7,-274,1,rot=-3+breath):
            face('firm','ffbf7d',woman=True);haircap(part=1)
            metal('M-50 -15Q-44 -75 1 -74Q55 -76 57 -1L41 5 23 -11 20 -22 -38 -10Z',-42,-47,107,27,iron)
            for j in range(3):
                L([(-43,-21-j*8),(-2,-31-j*12),(52,-21-j*7)],a(shine,.66),2.4)
            L('M-47 -17L15 -29 50 -12 M-3 -72L1 -29',Y,3.3)
            metal('M22 -19L61 -28 72 3 53 -5 67 16 58 15 58 31 28 33Z',27,-17,27,38,G)
            P('M24 -22L53 -47 91 -50 61 -32 70 -33 52 -20 60 -21 27 -7Z',Y,I0,2)
            disk(30,-15,.83,crimson);tassel(36,1,.77,-12+wind*7,verm)
            with tr(3,-66,1,rot=wind*3):
                d='M-10 -1Q-3 -66 97 -26Q140 -10 174 -29Q157 -5 125 -4L147 -3Q115 16 78 -3L93 8Q60 7 39 -10L48 4Q20 -10 7 1Z'
                silk(d,19,-39,7,49,'ec4b2c',crims_dark)
                L('M-1 -12 Q22 -43 85 -20Q123 -4 163 -19 M24 -16L79 -11',Y,2.6)
            disk(2,-69,.83,crimson)
        b('M-53 -237L-6 -216 49 -245 59 -217 -12 -199 -53 -217Z',crimson)
        L('M-48 -231L-9 -209 46 -229',Y,2)
        b('M41 -221Q85 -208 88 -145L61 -111 32 -124 49 -151 18 -193Z',I1)
        for j in reversed(range(3)):
            with tr(50+j*7,-220+j*15,1-j*.11,rot=-6):
                metal('M-33 3 Q7 -28 39 9L41 16 18 15 0 18 -23 15Z',-13,-21,32,37,iron)
                L('M-26 8 Q7 16 39 11',Y,2.5)
        disk(56,-221,.78,crimson);fist(43,-124,1.03,24)
        L('M44 -145L62 -167 85 -158',Y,2.2)


def drawset(prefix,index,draw):
    global breath, wind, blink, swing, theta, sigil
    sigil=index
    # Retina-sized still, compact animation frames for the field and battle.
    poses=[];boxes=[]
    for frame in range(10):
        theta=frame*pi/5
        breath=sin(theta);wind=sin(theta+.61);swing=sin(theta-.62)
        blink=frame==((2+index*3)%7+2)
        seed(716+index);blank(1620,1430,2.8)
        with tr(288,466):
            draw()
        im=picture(1620,1430)
        box=im.getchannel('A').point(lambda a: 255 if a>34 else 0).getbbox()
        if not box or min(box[0],box[1],1620-box[2],1430-box[3])<7:raise ValueError((prefix,index,frame,box))
        boxes.append(box);poses.append(im)
    l=min(b[0] for b in boxes);t=min(b[1] for b in boxes);r=max(b[2] for b in boxes);u=max(b[3] for b in boxes)
    # Reserve a soft edge for gold glints. All body poses share the same crop.
    crop=(max(0,l-12),max(0,t-12),min(1620,r+12),min(1430,u+7))
    sizes=[]
    for n,im in enumerate(poses):
        name=prefix+str(index)+('_i'+str(n) if n else '')
        dim=((312 if n else 498) if prefix=='keeper' else (195 if n else 356))
        sizes.append(dump(im.crop(crop),name,dim,0 if n else 1.8,89 if n else 94,False))
    print(prefix,index,sizes[0],sizes[1],flush=True)
def sheet(prefix,offset=0,count=10,cols=5,sz=340,frame=0,key='sheet',shade='#efdbaa'):
    rows=(count+cols-1)//cols
    out=Image.new('RGB',(cols*sz,rows*sz),shade)
    for j in range(count):
        p=OUT/(prefix+str(offset+j)+('_i'+str(frame) if frame else '')+'.webp')
        if not p.exists():continue
        inked=Image.open(p);inked.thumbnail((sz-12,sz-10),Image.Resampling.LANCZOS)
        out.paste(inked,(int((j%cols+.5)*sz-inked.width/2),(1+j//cols)*sz-inked.height-5),inked)
    out.save(QA/(prefix+'-'+key+'.jpg'),quality=95,subsampling=0)


def ge_popo():
    # Seated grandmother, pearl spindle, carp shuttle and reedwork stool.
    purple='704484';orchid='bc80bc';jade='5fc4b2';snowhair='dedfcf';skin='dd986a'
    shoe(-62,-2,.86);shoe(8,-6,.9)
    with tr(32,-59):
        for i in [-1,1]:
            L([(i*39,-25),(i*61,52)],I0,17);L([(i*39,-25),(i*61,52)],'935537',11)
        E(0,-7,85,34,'744937',I0,3);E(0,-18,85,31,'ce984f',I0,3)
        L('M49 -5Q74 8 81 -13 M-63 4Q-21 18 33 10',Y,2.7)
        for j in range(6):L([(55+j*4,0-j*2),(58+j*4,10-j*3)],I0,2)
    silk('M-12 -133Q-108 -125 -112 -74L-102 -23Q-34 -3 54 -32L71 -127Z',-65,-121,27,93,orchid,purple)
    d='M-7 -145 Q48 -124 77 -97Q43 -62 -15 -72L23 -37Q-43 -10 -98 -40L-103 -85 -76 -104Z'
    silk(d,-77,-126,7,102,purple)
    with clip(d):
        P('M-80 -109Q-119 -54 -47 -39L-68 -66 -25 -53 -5 -80Z',a(I0,.39))
        ripple(-58,-54,.76,Y)
        L('M-110 -63Q-51 -26 22 -61 M-115 -70 Q-56 -37 19 -67',jade,3.9)
    with tr(0,breath*1.85):
        # rear cloud spool and looping thread
        with tr(70,-165,.9,rot=wind*5+20):
            O(13,0,73,I1,I0,4)
            O(8,0,70,'965b3a',I0,3);O(8,0,62,'488995',W,2.2)
            with tr(8):
                for j in range(12):
                    with tr(rot=j*30):
                        b('M-3 0L-5 -59 4 -59 3 0Z','f0b568',I0,1.4)
                        E(1,-52,5,7,purple,W,1)
            O(8,0,39,'abeece',I0,2.2)
            disk(8,0,1.54,purple)
        silk('M-44 -193Q-60 -141 -117 -166L-138 -153 -124 -78Q-56 -69 -17 -121Z',-96,-166,56,79,orchid,purple)
        b('M-134 -168L-105 -165 -98 -97 -123 -82Z',purple)
        L('M-120 -159L-111 -106 M-115 -158L-105 -109',Y,2.5)
        palm(-133,-164,1,0,skin)
        silk('M-44 -192 Q0 -223 47 -182L81 -98Q43 -72 -26 -105L-63 -146Z',-24,-212,41,111,jade,'164752')
        b('M-62 -183L-13 -134 19 -181 -8 -199Z',W)
        b('M-42 -119Q17 -86 69 -118L72 -99Q34 -74 -37 -103Z',purple)
        L('M-28 -116Q15 -96 51 -110',Y,3.2)
        with tr(-39,-224,1.02,rot=breath*2.4-6):
            bun(42,-41,1.17,7,snowhair)
            face('joy',skin,'5c3e35',old=True,woman=True)
            haircap(snowhair,part=2)
            L('M-39 -29Q-28 -31 -22 -39 M3 -49Q13 -33 15 -18 M10 -50Q24 -35 24 -16',W,2.7)
            L('M-27 1L-20 2 M3 1L24 -5',I0,2.8)
            for x,r in [(-37,10),(-6,13)]:
                O(x,2,r,'6dcfff38',I0,3)
                leaf(x+3,0,x+5,-6,1.7,P0,1);O(x+7,-2,1,P0)
            L('M11 -45L81 -71',I0,5);L('M12 -45L81 -71',Y,2.5)
            daisy(40,-55,.95,purple,ivory);O(80,-71,5,jade,I0,2);tassel(60,-62,.87,-wind*12,purple,A)
            bell(29,8,.41)
        b('M-73 -193Q-39 -171 -6 -193 L40 -178Q30 -149 11 -150L8 -144Q-39 -155 -73 -193Z',grad(0,-191,0,-151,orchid,purple))
        L('M-47 -178Q-3 -157 22 -170',Y,2.7)
        disk(-4,-165,.84,'206764')
        with tr(18,-151,1,rot=swing*4):
            silk('M15 -28Q63 -5 73 57Q8 93 -43 64L-62 18Z',47,-18,-44,83,orchid,purple)
            b('M-61 11 Q-42 12 -32 34L-44 64Q-71 49 -72 21Z','413254')
            L('M-49 13Q-24 18 -37 70 M-38 11Q-10 36 -24 67',Y,2.5)
            ripple(16,44,.76,jade)
            palm(-65,18,1,4,skin)
        # Fine thread spun between finger and spindle.
        L('M-164 -170Q-100 -97 -51 -134 Q-103 -99 -146 -137Q-228 -214 -135 -218',a(jade,.73),2)
        L('M-143 -183Q-126 -144 -74 -132Q-11 -106 49 -157',Y,1.9)
        with tr(-148,-211+7*wind,1.17,rot=-13+wind*5):
            glow(-2,-2,54,A,.41)
            b('M-42 2L-23 -8 12 -11 37 -3 19 6 -26 10Z',grad(0,-13,7,8,Y,'b3482d','90343a'))
            b('M-26 -1Q-2 -13 24 -1Q4 10 -26 -1Z',A,I0,1.7)
            disk(0,-1,.43,purple)
            L('M15 3 Q29 8 39 1Q58 -20 40 -25Q28 -27 31 -17',A,1.6)
            for j in range(3):
                spark(-31+j*28,-18-8*(j%2)+swing*4,5+j,W)

def xi_shi():
    # Rider, wind-torn head wrap, document tube, long folded travel papers.
    blue='22788a';bronze='c07b34';skin='b26e4c';sand='fead4a';cherry='a03a2a'
    shoe(-42,-4,1.07,4);shoe(49,-2,1,-6,blue,-1)
    b('M-31 -160L42 -141 85 -86 65 -52 60 -23 37 -20 25 -56 4 -75 -22 -38 -36 -16 -62 -21 -67 -102Z','3a343e')
    for s in (-1,1):
        with tr(s*48,-45,.91*s,1,rot=10*s):
            b('M-20 -24L17 -24 9 28 -12 29Z','84422b')
            L('M-19 -19L17 -21 M-15 -6L12 -11 M-13 8L11 1',Y,3)
    with tr(0,breath*2):
        with tr(25,-232,1,rot=wind*5-2):
            d='M-12 10 Q88 -26 134 -6L162 -26 153 -4 181 -15 Q139 20 117 13L147 20 Q43 17 32 53 Q87 32 153 51 L138 60 162 72Q96 54 -4 111Z'
            silk(d,87,-7,-57,87,'128f9c','114255')
            L('M2 28 Q54 3 104 6 M11 80 Q51 48 107 48',Y,2.7)
        # Rigid scroll tubes on the back
        for j in range(2):
            with tr(67+j*27,-197+j*17,1,rot=15+j*11):
                b('M-14 -107L15 -107 15 80 -13 81Z',grad(-10,0,13,0,'e7bc67','643324'))
                for y in (-103,-92,-31,28):
                    R(-16,y,32,8,I0);R(-14,y+1,28,4,Y)
                E(0,-105,15,5,ivory,I0,2)
                E(0,-105,8,3,'734329',I0,1.3)
        silk('M-48 -225Q-9 -251 33 -232L47 -177 103 -106 48 -95 65 -79 -13 -51 -76 -80 -44 -152Z',-40,-222,56,152,bronze,'593328')
        b('M-28 -198L-39 -146 -56 -76 -17 -65 40 -125 22 -211Z',blue)
        L('M9 -179L-44 -73 M17 -184L-36 -70 M29 -170L-5 -77 64 -108',Y,3)
        b('M-51 -166Q15 -145 51 -175L57 -149 Q0 -121 -55 -143Z',cherry)
        L('M-49 -159Q14 -139 53 -168',sand,2.8)
        disk(-33,-145,1.05,blue)
        with tr(-10,-275,1.04,rot=breath*2):
            face('firm',skin,I0,'176369',square=True);haircap(part=0)
            b('M-51 -16Q-61 -72 12 -78Q57 -81 60 -30 L46 -9Q25 -34 -15 -16Z',grad(-13,-76,16,-10,ivory,sand,bronze))
            L('M-50 -27Q3 -28 43 -54 M-37 -53 Q-19 -33 26 -30 M-16 -68Q31 -43 54 -37',I0,3.4)
            L('M-39 -43 Q-22 -28 31 -24 M10 -66L49 -40',W,2.6)
            b('M-55 -12L-57 -30Q-17 -35 12 -53L25 -29Z',blue)
            disk(22,-38,.92,blue)
            plume(27,-41,.62,29+5*wind,ivory,'cb623a')
            b('M-44 16Q-26 1 6 13 L53 -16 56 39 9 83 -34 53Z',grad(4,-2,16,67,'3ba496',blue,'102841'))
            L('M-39 20Q11 23 46 1 M-31 30Q-6 43 29 23',jade0,2.4)
            for x in range(-28,32,11):
                O(x,18-x*.28,2.2,Y)
            bell(38,-6,.55)
        # Open travel permit clenched in left hand
        with tr(-55,-190,1,rot=-4+breath*3.2):
            b('M44 -8 L-38 1 -61 -21 -84 3 -58 61Q-24 60 7 42Z',bronze)
            b('M-62 -28L-41 -8 -63 33 -83 6Z',blue)
            L('M-66 -17 L-54 -5 -71 15 M-58 -20L-47 -9',Y,2.4)
            with tr(-76,-16,1.01,rot=-13):
                b('M-34 -53 L27 -49 22 43 -38 47Z',grad(-39,-32,22,4,'d38d49',ivory,'f5c475'))
                goldbar('M-41 -53L35 -50 M-42 47L28 44',6,bronze)
                L('M-28 -44 L20 -42 16 36 -30 38Z',G,1.6)
                for j in range(6):
                    ln(-18+j*5,-30,-18+j*5,U(-8,15),'a96231',1.6)
                R(-9,20,19,13,'af3322');R(-6,23,10,7,sand)
            fist(-49,-8,1.24,-12,skin)
        silk('M25 -216Q64 -224 82 -185L95 -142 66 -110 19 -129 41 -161Z',48,-212,32,85,blue,'152d40')
        b('M27 -209Q47 -245 68 -212 L88 -178 34 -193Z',sand)
        L('M29 -199L86 -183 M83 -153L62 -123 43 -129',Y,3)
        fist(36,-127,1.19,6,skin)
        tassel(55,-124,1.1,-9+wind*8)
        with tr(10,-137,1,rot=-7+wind*1.4):
            b('M0 0Q4 112 115 75L89 72 97 59Q22 88 17 0Z',sand)
            L('M5 2 Q18 103 91 74',bronze,3)
            b('M0 0L-8 -16 1 -15 -8 -27 9 -22 25 -24 17 -14 19 0Z',Y);O(5,-16,3,blue)

jade0='6de9ca'
def drum(x,y,s=1,r=0,cl='246976'):
    with tr(x,y,s,rot=r):
        E(0,7,64,61,cl,I0,3.2)
        for t in range(-5,6):
            x0=11*t;y0=54*sqrt(1-(x0/60)**2)
            ln(x0,y0-8,x0-6,y0+5,I0,2.2)
        O(0,-6,59,grad(-40,-41,37,38,'e8be6e','c06b3b','713d23',Y),I0,4)
        O(0,-6,52,cl,Y,2.3)
        O(0,-6,43,None,Y,4);O(0,-6,39,None,ivory,1.7)
        for j in range(16):
            with tr(0,-6,1,rot=j*22.5):
                O(0,-47,2.2,ivory)
                P('M0 -37L8 -12 -5 -14Z',Y)
        O(0,-6,18,sand0,I0,2);O(0,-6,10,'985134',Y,2.6);O(-3,-10,2.8,W)
sand0='fdba4a'
def a_lan():
    # High silver headdress, layered embroidered pleats, raised right hand keeps time.
    ind='233968';blue='2b9bae';silver='d8f7f7';bronze='bd7335';skin='e8a265';plum='b53252'
    shoe(-58,-1,1,4,ind);shoe(51,-2,1,-9,ind,-1)
    for s in [-1,1]:
        with tr(s*51,-54,s,1,rot=s*15):
            b('M-19 -31L16 -27 12 35 -14 31Z',ind)
            for j in range(3):ln(-13,2+j*8,13,-2+j*8,silver,4)
    silk('M-23 -169Q-77 -111 -117 -91Q-37 -28 113 -93Q67 -118 23 -178Z',-23,-151,24,98,'84cdcb',ind)
    skirt='M-28 -170Q-56 -127 -105 -96 Q-64 -60 16 -67L103 -87 93 -106 67 -124 35 -172Z'
    silk(skirt,-14,-167,3,96,ind,'172939')
    with clip(skirt):
        for i in range(-10,11):
            b([(i*2,-174),(i*13,-56),(i*11-4,-56)],blue,I0,1.8)
        L('M-101 -115Q-8 -57 103 -111 M-111 -110Q-6 -43 120 -106',plum,7)
        L('M-111 -115Q-6 -49 120 -111 M-101 -123Q-8 -65 103 -119',silver,2)
    with tr(0,breath*2.8):
        with tr(7,-226,1,rot=-9+wind*8):
            strands(13,-64,1.3,I0,-19+wind*3)
            for i in range(3):
                b([(23,2+i*10),(128-i*14,-6+i*27),(151-i*17,21+i*25),(146-i*17,14+i*24),(138-i*17,27+i*26),(26,14+i*10)],(plum,blue,ivory)[i],I0,1.7)
        silk('M-28 -229 Q2 -242 43 -220L43 -145 60 -121 -4 -98 -44 -125 -34 -166 -62 -207Z',-14,-233,13,99,blue,ind)
        b('M-41 -227L-11 -183 31 -231 22 -236 -11 -204 -36 -231Z',plum)
        with tr(-8,-262,.96,rot=-6+breath*2):
            bun(18,-55);face('joy',skin,I0,'5c2e24',woman=True)
            haircap(part=2)
            # A silver ox-horn crown made of crescent boughs and small bells
            for sg in [-1,1]:
                with tr(4,-55,sg,.94):
                    d='M0 -19Q68 6 111 -53Q109 7 15 27Z'
                    metal(d,59,-31,7,56,'86bdc3')
                    L('M35 7Q86 2 104 -36 M25 -10Q85 1 103 -32',silver,2.8)
                    for j in range(3):
                        x=52+j*13;y=17-j*6
                        ln(x,y-6,x+wind*2,y+11+2*j,silver,2.3)
                        O(x+wind*2,y+15+2*j,5.2,silver,I0,1.6)
                    daisy(44,-4,.76,blue,silver,wind*4)
                    if sg==1:
                        E(29,64,9,15,None,I0,8);E(29,64,9,15,None,silver,4.8)
            metal('M-42 -21L-48 -56Q1 -73 48 -46L49 -17Q-10 -43 -42 -21Z',-8,-63,5,51,'8ab5c1')
            for j in range(7):O(-36+12*j,-34-7*sin(j*pi/6),5,plum if j%2 else ind,I0,1.8)
            daisy(0,-69,1.18,plum,silver,wind*4)
            disk(0,-37,.81,blue)
            for x in [-24,-12,0,12,24]:O(x,-22+abs(x)*.2,3.4,silver,I0,1.3)
        # silver collar
        L('M-43 -223Q-19 -187 32 -222 M-47 -218Q-18 -169 39 -218',I0,10)
        L('M-43 -223Q-19 -187 32 -222 M-47 -218Q-18 -169 39 -218',silver,5.8)
        disk(-10,-190,.82,plum,silver)
        with tr(-44,-198,1,rot=-7+9*swing):
            silk('M15 2L-28 16 -60 -45 -88 -25 -67 42Q-29 71 24 45Z',-60,-25,26,71,blue,ind)
            b('M-58 -61L-39 -27 -79 -10 -91 -42Z',plum)
            L('M-84 -33L-48 -49 M-80 -21L-43 -37',silver,3.5)
            goldbar('M-59 -14L-121 -119',6,bronze);O(-125,-124,12,verm,I0,2.8);O(-129,-129,4,Y)
            tassel(-109,-101,.71,11*wind,plum)
            fist(-77,-51,1.23,12,skin)
        drum(-21,-121,.98,5,ind);tassel(3,-61,.9,-10+wind*9,plum)
        with tr(55,-197,1,rot=8*wind):
            silk('M-20 -21Q6 -30 33 8L56 59Q20 85 -20 42L-10 18Z',-6,-8,37,79,blue,ind)
            b('M-16 12L7 -2 31 41 3 60 -21 49Z',plum)
            L('M-8 13L12 55 M-1 10L19 49',silver,3.9)
            goldbar('M35 51L-88 -3',6,bronze);O(-89,-4,11,verm,I0,2.5);O(-92,-8,3.3,Y)
            fist(-15,26,1.24,29,skin)


def lu_xiao():
    # A shadow-puppeteer in opera dress, a jointed hare manipulated by three rods.
    berry='b53261';rose='f5788a';plum='4a243e';cyan='39c3b7'
    shoe(-29,-1,.86,-2,berry);shoe(23,-9,.88,3,berry)
    with tr(25,-205,1,rot=wind*6):
        for j in range(3):
            with tr(0,-3*j,1,rot=19*j):
                b('M0 0L114 -55 103 -32 156 -51 144 -28 176 -21 58 37Z',grad(26,21,164,-33,'301e3f',berry,verm))
                L('M40 8L96 -38 82 -20 135 -39 126 -25 159 -24 106 -5',Y,2)
                daisy(112,-16,.49,berry,Y)
    silk('M-15 -164L36 -168 57 -87 113 -37Q30 -10 -61 -30L-53 -101Z',-36,-125,93,78,plum,I0)
    d='M-32 -178L36 -153 Q41 -98 67 -51Q12 -20 -53 -48Z'
    silk(d,-27,-153,64,96,rose,berry)
    with clip(d):
        P('M1 -147L-3 -62 7 -73 23 -53 24 -120Z M-28 -103L-40 -56 -17 -81Z',a(plum,.74))
        L('M-46 -78Q-2 -50 64 -90 M-56 -65Q23 -37 66 -75',Y,4)
        for j in range(5):daisy(-32+j*18,-63+4*sin(j),.41,plum,Y)
    with tr(0,breath*1.68):
        strands(11,-295,1.47,'2b1631',wind*6-9)
        with tr(-44,-212,1,rot=swing*4):
            silk('M30 12Q-3 -19 -32 -4L-77 -30 -86 22Q-47 61 9 49Z',-33,-19,13,56,berry,plum)
            b('M-72 -28L-92 -22 -113 72Q-117 105 -138 101Q-99 136 -88 97L-55 -3Z',grad(-76,-18,-102,108,W,'f1969c',W))
            L('M-88 -8Q-108 118 -127 106 M-67 -4L-96 85',rose,2)
            palm(-93,-23,.86,0,'ffc49e')
            # Three bamboo rods and jointed rabbit puppet
            point=lambda x,y:list(c.getTotalMatrix().mapXY(x,y))
            hand=point(-101,-23)
            tips=[]
            with tr(-101,-31,.84,rot=-9+wind*6):
                with tr(-14,-77,rot=wind*8):
                    spine=point(0,11)
                    b('M-16 -16L13 -19 30 25 -26 16Z',verm)
                    L('M-22 8L17 19 M-10 -10L2 8 8 -13',Y,2.9)
                    b('M-13 -12 Q-53 -22 -39 -39Q-38 -49 -13 -52 Q-29 -85 -7 -100Q12 -94 3 -55Q38 -98 41 -76 Q39 -58 17 -46Q34 -31 8 -17Z',I0,verm,3.7)
                    L('M-8 -90Q-4 -78 -5 -62 M35 -73L16 -56',Y,4)
                    O(-21,-33,7,W);O(-24,-33,4,verm);O(-32,-28,1.9,Y)
                    for sg in (-1,1):
                        with tr(14*sg,-8,sg,1,rot=(-20+wind*13)*sg):
                            L('M0 0L19 13 41 4',I0,12);L('M0 0L19 13 41 4',verm,6);O(19,13,4,Y,I0,1.6)
                            tips.append(point(41,4))
        silk('M-48 -230 Q3 -240 34 -230L46 -152 5 -119 -35 -143 -49 -203Z',-20,-220,45,70,berry,plum)
        b('M-51 -225L-14 -181 20 -225 -17 -205Z',W)
        b('M-39 -166Q-7 -143 34 -171L42 -139Q2 -126 -39 -145Z',cyan)
        L('M-37 -153Q0 -135 38 -157',Y,2.4)
        disk(-3,-145,1.18,berry);tassel(6,-137,1.04,wind*8-8,cyan)
        with tr(-7,-269,1,rot=-1+breath*2.1):
            bun(20,-51,1.15,-6)
            face('alert','ffe8c7',I0,'c83442',True)
            haircap(part=1)
            for x in [-37,-6]:
                with tr(x,0,1 if x>-30 else .53,1):
                    P('M-11 -3Q6 -6 17 -15 L11 -5 16 -6 6 -1Z',berry)
                    leaf(-10,-10,13,-14,2.4,I0,-3)
            b('M-52 -36Q-43 -71 -24 -65L-6 -73 -3 -89 9 -73 30 -81 30 -63 49 -71 47 -32 12 -20 -6 -13 -29 -23Z',grad(-29,-66,19,-24,berry,plum))
            for j in range(5):
                x=-37+j*18;y=-45-13*sin(j*pi/4)
                daisy(x,y,.62,verm,ivory,j*25)
                O(x,-28-5*sin(j),5.3,cyan,Y,1.9)
            for j in (0,1):
                with tr(-3+j*27,-62,.96,rot=-13+j*21+wind*3):
                    curve='M0 0 C36 -81 93 -77 126 -39 Q175 22 236 -28'
                    L(curve,I0,11);L(curve,Y,5)
                    for k1 in range(8):
                        p=k1/8
                        x=130*p;y=-145*p*(1-p)-42*p
                        leaf(x,y,x-4,y-15,4,cyan)
                    daisy(2,-2,.82,berry,Y)
            for x,y in [(37,-26),(49,-37),(58,-21),(42,-6)]:O(x,y,8.8,verm,I0,1.9);O(x-3,y-3,2.3,W)
            tassel(49,-16,1.07,wind*11,verm)
            tassel(29,3,.8,-5-wind*7,cyan)
        b('M-47 -236L-9 -214 35 -236 59 -211 38 -191 22 -193 -8 -182 -50 -213Z',plum)
        L('M-44 -224L-6 -194 52 -211',Y,3.1);daisy(15,-200,.66,verm,Y)
        with tr(31,-205,1,rot=wind*3):
            silk('M0 -14Q51 -3 57 68L29 126Q-27 148 -63 74L-77 50 -74 21Z',29,-10,-45,112,berry,plum)
            b('M-84 15L-46 16Q-23 109 25 116Q107 133 131 79Q113 153 41 153Q-52 153 -84 15Z',grad(-54,24,6,128,W,'f9afb9',W))
            L('M-59 19Q-28 125 36 134 Q90 147 123 108',berry,2.5)
            L('M-53 0 Q17 9 18 64 M-65 8Q-19 8 -11 48',Y,2.2)
            daisy(13,38,.91,verm,ivory)
            palm(-77,21,1,-18,'ffc49e')
            other=point(-84,24)
            c.save();c.resetMatrix()
            for start,end in [(hand,tips[0]),(hand,spine),(other,tips[1])]:
                L([start,end],I0,8);L([start,end],Y,3.3)
                O(*end,7,Y,I0,2.7)
            c.restore()

def quadrant(x,y,s=1,r=0,dark='183244'):
    with tr(x,y,s,rot=r):
        glow(0,0,106,'7cd8ed',.42)
        O(0,0,62,'19425ad4',I0,3.4)
        O(0,0,56,None,Y,4);O(0,0,47,None,W,1.5)
        for j in range(24):
            with tr(rot=j*15):
                ln(0,-54,0,-44 if j%3==0 else -49,Y,2.3)
                if j%6==0:spark(0,-58,10,P0)
        L('M-30 -16L-15 -9 -12 8 6 24 19 20 32 2 19 -9 6 24',snow,1.7)
        for p in [(-30,-16),(-15,-9),(-12,8),(6,24),(19,20),(32,2),(19,-9)]:
            glow(*p,13,A,.68);O(*p,3.3,W)
        E(0,0,79,20,None,I0,5.7);E(0,0,79,20,None,Y,3.4)
        disk(-77,1,.52,'216ea1');disk(77,-1,.52,'216ea1')
        spark(5,-26,12,W)

def bai_yanqiu():
    # Frost, long beard braided with a star, suspended armillary dial.
    mist='bedce8';blue='28628b';deep='19324d';silver='daebf3';smoke='a7bcd3'
    shoe(-38,-3,.91,4);shoe(42,-1,.9,-5,blue,-1)
    with tr(31,-237,1,rot=wind*3):
        strands(7,-52,1.31,smoke,-13+wind*7)
        d='M-31 29Q65 -53 102 -8Q145 38 112 80Q91 142 176 174L135 172 151 186 Q39 202 -16 114Z'
        silk(d,79,-28,17,145,mist,blue)
        P('M54 -10Q111 61 75 80L65 54 35 13Z',deep)
        L('M113 13Q143 46 100 109Q95 142 134 158 M123 144 Q101 152 132 165',W,3.8)
    d='M-28 -208 L39 -205Q42 -111 106 -30 Q38 -13 13 -29L-7 -18 -86 -21 -61 -106Z'
    silk(d,-49,-167,109,112,blue,deep)
    with clip(d):
        P('M-24 -144L-78 -33 -28 -34 -10 -72 -7 -41 12 -33 29 -60 69 -34 48 -115Z',I1)
        L('M-80 -41L-41 -41 -23 -58 -2 -41 61 -36 91 -44 M-69 -27L-30 -30 -13 -35 -7 -29 50 -22',Y,2.2)
        for i in range(11):
            spark(U(-55,44),U(-127,-52),U(2.3,6.8),silver)
    b('M-27 -164L24 -157 32 -47 -3 -24 -38 -42Z',grad(-15,-155,19,-31,mist,blue,deep))
    L('M-27 -139L-25 -50 -6 -34 24 -49 19 -123 M-6 -113L-6 -62',Y,2.6)
    with tr(0,breath*1.6):
        with tr(-48,-208,1,rot=wind*2):
            silk('M37 -14 L-34 3 -78 -8 -76 89 Q-18 107 35 64Z',-27,-8,20,93,'6591b7',deep)
            b('M-69 -15L-47 -3 -49 71 -70 101Q-97 21 -69 -15Z',I1)
            L('M-54 -3L-50 43 -70 90 M-45 -1L-41 45 -61 94',W,3)
            palm(-79,-8,1.16,-2)
            quadrant(-96,-93+8*breath,.96,wind*15-17)
        silk('M-45 -229Q12 -245 63 -224L45 -157 -27 -129 -56 -165Z',-46,-209,96,43,blue,deep)
        b('M-34 -233L-20 -199 -41 -156 19 -187 43 -234Z',W)
        b('M-40 -166Q8 -149 52 -176L53 -151Q-6 -129 -48 -142Z',deep)
        L('M-40 -160Q11 -147 53 -170 M-46 -146Q12 -138 51 -156',Y,2.7)
        disk(-15,-148,1.05,deep)
        with tr(-8,-274,1.01,rot=wind*1.8):
            bun(4,-61,1.15,-2,silver)
            face('peace','f3b67d','544e50',old=True)
            haircap(smoke,part=2)
            metal('M-30 -52L-25 -97 -8 -90 7 -108 20 -91 32 -98 34 -53Z',-25,-91,42,50,blue)
            L('M-25 -86L-12 -77 7 -100 21 -70 28 -83 M-32 -60L34 -66',Y,3)
            disk(7,-72,.85,blue)
            goldbar('M-42 -63L64 -80',4,Y);tassel(58,-80,.85,-9+wind*13,blue,silver)
            P('M-38 13Q-37 26 -15 32Q7 27 18 8L22 15 13 35 -6 55 -21 54 -35 41Z',smoke,I0,2)
            b('M-41 11Q-32 7 -22 16Q-11 7 3 17L16 20 -11 22 -21 18Q-31 25 -48 19Z',silver,I0,1.7)
            with tr(-17,30,1,rot=wind*4):
                d='M-19 -5 Q-32 40 -6 58L-12 50Q-2 79 -41 88Q0 87 14 61 L11 82Q48 53 29 -9Z'
                silk(d,3,-4,5,82,silver,'638099')
                L('M-10 1Q-24 26 -2 52 M14 2Q25 28 15 48 M-3 12Q-11 30 6 50',W,2.7)
                disk(4,54,.6,deep)
        # thick white mantle, star-shaped brooch, horsetail whisk.
        b('M24 -244 Q62 -269 92 -231 L82 -234 104 -205 90 -207 90 -188 74 -196 69 -180 55 -191 38 -181 39 -200 12 -188Z',grad(31,-239,59,-181,W,silver,'6992b0'))
        with tr(43,-189,1,rot=-4+wind*2.7):
            silk('M-10 -17Q53 -41 61 67Q37 120 -27 105Q-66 53 -47 37L-24 21Z',37,-14,-13,112,mist,blue)
            b('M-52 36Q-16 45 -12 61L-33 107 Q-68 95 -64 47Z',deep)
            L('M-43 33Q5 60 -17 96 M-34 26Q19 52 -7 95',Y,2.8)
            ripple(24,52,.88,W)
            disk(5,-15,1,deep)
            with tr(-50,53,1,rot=-24+wind*6):
                goldbar('M0 -37L0 54',6,blue)
                b('M0 33Q-32 54 -9 91Q6 108 -16 128Q33 123 27 77L34 92Q25 52 5 32Z',grad(-5,37,13,128,silver,'839eaf',W))
                L('M-4 51Q18 81 5 112 M5 56Q22 80 17 101',snow,2.6)
                disk(0,36,.65,blue)
            fist(-54,45,.96,32)


def tie_jiu():
    # Furnace smith, glove of riveted brass, iron hammer and ventilated brazier.
    skin='dc8249';ember='f7531f';brown='8f3f2a';iron='4e5360';slate='192431'
    shoe(-68,-3,1.16,1);shoe(70,-1,1.17,-5,iron,-1)
    silk('M-58 -143 L33 -146 107 -84 78 -29 49 -24 10 -70 -37 -34 -82 -15 -105 -53Z',50,-128,-28,80,'6b4a42',slate)
    for s in [-1,1]:
        with tr(s*67,-44,s,1,rot=-9*s):
            b('M-30 -27 L22 -37 23 10 -19 19Z',brown)
            L('M-26 -20L20 -27 M-22 5L19 -3',Y,3)
            disk(-3,-11,.76,ember)
    with tr(0,breath*2.67):
        # Embers lift from a three-legged portable furnace
        with tr(77,-155,.91):
            b('M-42 -50L-22 -93 56 -95 85 -34 69 54 6 51Z',grad(-12,-70,53,23,ember,iron,slate))
            E(19,-98,48,19,I0,Y,4)
            for j in range(3):
                with tr(-6+j*27,-97,1.75+sin(theta+j)*.21,rot=5*wind-8*j):
                    flame(0,0,1.06+j*.31,ember,True)
            for j in range(3):
                b([(-7+j*23,-51),(6+j*23,-52),(12+j*23,-17),(-1+j*23,-11)],ember)
            goldbar('M-22 -73Q24 -56 71 -79 M-5 10L72 2',6,brown)
            for i in range(8):
                glow(33+U(-39,77),-121+U(-34,64)-18*wind,6,Y,.73)
        b('M-76 -217 Q-3 -271 57 -221L88 -141 25 -85 -58 -124Z',grad(-37,-224,43,-156,skin,'a54c2d'))
        b('M-36 -211 Q-19 -176 29 -217 L63 -211 47 -177 78 -74Q-8 -27 -88 -78L-49 -154 -60 -210Z',grad(-51,-212,8,-60,'9e4629','5d3225',slate))
        L('M-50 -214Q-42 -145 -15 -159L46 -203 M-35 -217Q-12 -160 32 -207',Y,3)
        b('M-67 -148Q-8 -132 55 -149L66 -122 Q-1 -105 -74 -127Z',iron)
        L('M-63 -139Q3 -127 54 -138 M-79 -83 Q13 -49 74 -85',Y,3.9)
        disk(-21,-128,1.5,ember)
        for i in range(3):
            with tr(25+i*17,-121,.91,rot=4*wind-11*i):
                b('M-6 -15L8 -14 11 25 -8 31Z',brown)
                O(1,-5,2.7,Y,I0,1);O(1,18,3,Y,I0,1)
        with tr(-62,-200,1.12,rot=-3+swing*3.6):
            b('M19 -12Q-18 -42 -39 -12L-60 -24 -80 -2 -35 36Q-12 44 19 17Z',grad(-41,-12,-14,28,skin,'a94a2b'))
            b('M-39 -19L-75 -47 -100 -20 -54 25Z',iron)
            L('M-72 -34L-91 -13 M-62 -22L-80 -4 M-49 -20L-67 8',Y,2.6)
            with tr(-76,-30,.86,rot=-22+wind*3):
                goldbar('M0 99L0 -105',13,brown)
                band(0,63,0,1.54,verm,6)
                metal('M-53 -138L43 -145 73 -126 71 -88 32 -72 -55 -78 -68 -105Z',-40,-149,7,72,iron)
                b('M-52 -130L-40 -125 -37 -86 -54 -80 -66 -107Z',ember)
                P('M-42 -130L38 -137 67 -122 21 -114Z','94b1b1')
                L('M27 -139L28 -81 M31 -138L34 -83 M-27 -130L-22 -79',Y,2.7)
                disk(2,-108,1.33,ember)
                for j in [-1,0,1]:
                    leaf(-39,-107+j*12,-13,-111+j*13,3.4,Y,3)
                glow(-46,-101,41,ember,.46)
                for i in range(4):spark(-54+14*i,-138+sin(theta+i)*7,4+cos(theta+i),W)
            fist(-74,-28,1.55,-12,skin)
        with tr(-12,-257,1.13,rot=-6+wind*2):
            b('M-46 -29 L-50 -62 -31 -55 -32 -79 -14 -68 -6 -98 13 -73 30 -80 31 -66 56 -75 44 -50 65 -55 38 -3Z',grad(-4,-89,5,-36,ember,'723327',I0))
            face('fierce',skin,'231923','f38727',square=True)
            b('M-45 -28L-36 -45 -20 -40 -13 -53 4 -36 25 -55 32 -21 44 -31 46 4 34 -11 21 -3 11 -26 -9 -15 -7 -24 -25 -19 -22 -29Z',I0)
            b('M-39 12 L-26 18 -18 15 -4 16 14 4 16 -8 28 -11 21 30 8 18 0 42 -8 34 -17 57 -25 42 -33 48 -41 30Z',grad(-11,8,-15,55,I0,'51252a',brown))
            L('M-37 21L-33 31 M-14 23L-19 40 M2 15L-1 28',iron,2.2)
            L('M-9 -22L2 17 -1 22',a(Y,.66),2)
            for x in [-23,15]:
                O(x,-40,19,I0,Y,3.6);O(x,-40,13,grad(x,-54,x,-22,'ffa12c',red,'4b1e23'))
                leaf(x-8,-38,x+6,-49,4.5,W,-3)
            bell(35,13,.54)
        b('M41 -229 Q74 -274 112 -229Q140 -194 114 -154L73 -128 45 -157 58 -203Z',grad(96,-244,103,-162,skin,'823623'))
        silk('M52 -235Q81 -256 110 -230L130 -194 71 -190 43 -211Z',88,-245,18,53,iron,slate)
        L('M46 -226L85 -202 123 -202 M55 -234L88 -210 117 -211',Y,3.2)
        disk(74,-229,.92,ember)
        with tr(77,-172,1,rot=2+3*wind):
            metal('M19 -18L63 12 31 74 -7 65 -22 39Z',44,-11,-4,61,iron)
            b('M-8 12L51 36 47 52 -16 31Z',brown)
            L('M-9 13L50 38 M-15 31L46 49 M6 1L30 10 38 23',Y,2.8)
            for j in range(4):O(-3+13*j,24+5*j,3,Y,I0,1)
            fist(4,64,1.52,-15,skin)
        for j in range(5):
            x=59+j*19
            leaf(x,-63+sin(theta+j)*18,x+6,-77+sin(theta+j)*17,4,Y,-2)

def si_heng():
    # Heaven's registrar. Flying ribbons, ritual tablet, gilt court hat and lotus wick.
    iris='733f86';jade='3ba89f';jade2='277e82';dusk='233559';sil='fffae3'
    with tr(12,-264,1,rot=wind*8):
        glow(0,0,144,Y,.28)
        O(0,0,136,None,I0,5.5);O(0,0,136,None,Y,3.7)
        O(0,0,129,None,Y,1.7)
        for j in range(10):
            with tr(rot=j*36):
                b('M-9 -132L0 -149 9 -132 0 -117Z',Y,I0,2.2)
                spark(0,-133,9,dusk)
                leaf(11,-130,45,-124,2,W,-5)
    with tr(0,breath*3):
        strands(18,-337,1.28,dusk,-22+wind*6)
        with tr(41,-250,1,rot=wind*6):
            d='M-11 -6C83 104 149 -27 145 29 Q150 69 93 79 C9 108 123 144 164 115L151 137 170 138Q102 163 63 119Q33 91 115 64Q137 53 125 42 Q44 101 -11 19Z'
            silk(d,17,47,97,77,jade,dusk)
            L('M16 21 C107 81 131 -6 140 33Q143 59 113 71',Y,2.4)
        d='M-15 -195Q87 -173 107 -67 L179 -23Q106 -5 35 -16L13 -4 -4 -13 -92 -8 Q-49 -73 -56 -173Z'
        silk(d,-42,-178,131,161,'ffebb8',jade2)
        with clip(d):
            P('M0 -169L-29 -21 -4 -47 13 -17 47 -65 85 -24 71 -97Z',dusk)
            L('M-75 -33Q-23 -24 2 -57L42 -29Q86 -12 162 -29 M-76 -26Q-33 -17 2 -50L54 -19 147 -14',Y,3)
            for j in range(3):
                ripple(66+28*j,-42+5*j,.6,W)
        b('M-21 -172L29 -186 60 -43 11 -12 -42 -59Z',grad(-40,-165,26,-43,iris,dusk))
        L('M-18 -158L-28 -65 10 -25 46 -51 30 -134 M8 -132L9 -34',Y,2.4)
        for j in range(4):spark(7,-64-j*20,11-j*1.8,W)
        silk('M-47 -262L36 -263 75 -196 28 -171 40 -154 -48 -143 -63 -204Z',-16,-269,45,105,ivory,jade)
        b('M-44 -233 L-18 -193 28 -260 -18 -249Z',dusk)
        L('M-47 -241L-22 -189 10 -163 M33 -251L-16 -188',Y,3.6)
        b('M-52 -173 Q-5 -153 54 -180L44 -158Q7 -131 -52 -148Z',dusk)
        L('M-46 -166Q-6 -138 44 -168 M-48 -158Q-9 -134 42 -161',Y,2.7)
        disk(-13,-154,1.24,jade)
        tassel(19,-151,1.34,-7+wind*11,verm)
        with tr(-6,-303,1,rot=-2+wind*1.5):
            bun(12,-54,1.13,-3,dusk)
            face('alert','ffd49f',dusk,'228883',True)
            haircap(dusk,part=2)
            # Gilt crown with pendant pearls, crane wings spread to the back.
            with tr(26,-41,1,rot=-2+wind*2):
                for j in range(4):
                    plume(0,0,.83-j*.085,42+j*14,Y,sil)
            b('M-38 -27L-30 -76 -11 -58 4 -106 21 -61 41 -87 39 -29 13 -18Z',grad(7,-90,13,-29,W,'d69735',dusk))
            b('M-20 -34L-14 -63 3 -48 8 -78 26 -51 22 -31Z',dusk,I0,2.3)
            disk(4,-42,1.12,jade)
            L('M-51 -22Q-17 -35 46 -31',Y,5)
            P('M-20 -20L-14 -15 -20 -9 -26 -15Z',verm)
            for j in range(4):
                x=33+9*j;y=-24-4*j
                with tr(x,y,.83,rot=-7+wind*7):
                    ln(0,0,0,69+j*6,Y,2)
                    for k1 in range(4+j):O(0,k1*11+4,3.6,sil,I0,1.1)
                    O(0,66+j*6,5.3,jade,Y,2.1)
        with tr(-43,-216,1,rot=2*wind):
            d='M1 -14L-67 5 -86 -23 -104 90Q-74 168 -16 153L-21 141Q-8 145 21 125Q-17 82 5 39Z'
            silk(d,-94,-12,41,142,W,jade2)
            b('M-98 -29Q-107 47 -102 58 L-85 91 -69 -22Z',dusk)
            L('M-82 -7L-89 67 -66 99 M-73 -8L-81 55 -55 91 M-94 90Q-49 137 -8 123',Y,3.1)
            ripple(-35,98,.57,W)
            palm(-99,-25,1.18,7)
            with tr(-157,-47+wind*6,1.1):
                glow(0,-12,72,Y,.6)
                for i in (-2,-1,0,1,2):
                    with tr(rot=31*i):
                        b('M0 0Q-20 -23 0 -37Q20 -23 0 0Z',grad(-4,-32,9,-1,W,verm,'872b43'),I0,1.9)
                E(0,1,28,6,jade,Y,3)
                flame(0,-26,1.44+wind*.22,Y,True)
                spark(17,-49+6*breath,7,snow)
                spark(-22,-59+8*swing,4,sil)
        with tr(37,-216,1,rot=swing*3):
            d='M-6 -18Q62 -12 79 55 Q80 93 117 131 Q93 145 66 123L75 142Q-7 140 -35 33Z'
            silk(d,1,-3,24,131,W,jade2)
            b('M-15 5L-9 59 -27 46 -51 12Z',dusk)
            L('M-11 7Q-18 124 96 120 M-2 -5Q-1 108 103 119',Y,2.7)
            ripple(38,74,.67,W)
            daisy(19,25,.68,jade,Y)
            with tr(-29,9,1,rot=-25):
                b('M-10 -74 L13 -77 8 39 -8 37Z',grad(-11,-35,8,-31,sil,Y))
                L('M-4 -53L4 -55 -1 -44 4 -41 2 -33 2 -23 M-4 -25L5 -29',iris,2.4)
                tassel(1,39,.61,-8+wind*8,iris)
            fist(-29,13,1.04,16)

ACTORS=[jiang_zhao,ye_yao,qi_hongying,ge_popo,xi_shi,a_lan,lu_xiao,bai_yanqiu,tie_jiu,si_heng]


# Villagers use a smaller field silhouette, much freer bob in the hair and hands.
# Right-facing characters make eye contact with a player at the start of the road.
def apron(x,y,cl,edge=Y,motif=''):
    with tr(x,y):
        silk('M-39 -6L33 -5 45 56 0 82 -46 53Z',-19,1,8,63,cl)
        L('M-33 3L-38 51 -2 72 38 53 27 2 M-29 50L-1 65 29 51',edge,2.6)
        if motif=='flower':daisy(0,30,1.17,cl,W)
        elif motif=='water':ripple(0,34,1.15,W)
        else:disk(0,34,1.14,cl)
def sash(x,y,w,cl,gem):
    with tr(x,y,w/100,1):
        b('M-48 -10Q-11 -2 49 -15 L51 3Q-8 18 -53 8Z',cl)
        L('M-45 -2Q-3 5 48 -6',gold,2.6);disk(-10,4,.73,gem)
def beard(x,y,cl='95adc0',s=1,split=False):
    with tr(x,y,s,rot=swing*4):
        d='M-38 16Q-15 25 16 5 Q16 34 -1 59L-3 36 -21 63 -31 41 -39 46Z' if split else 'M-41 13Q-21 26 13 7Q23 41 -25 78 L-25 60 -39 69 Q-30 39 -41 13Z'
        silk(d,-26,17,7,53,cl)
        L('M-28 29Q-24 39 -27 47 M-11 26Q-6 33 -12 44',mix(cl,W,.61),2.4)
        b('M-43 15 Q-35 7 -23 16 Q-16 9 -7 14L3 18 -11 17 -22 20 -38 18Z',mix(cl,W,.59),I0,1.6)
def staff(x,y,rot,l=151,head=-123,cl='a15b30'):
    with tr(x,y,1,rot=rot):
        L([(0,head),(0,l)],I0,14)
        L([(0,head),(0,l)],cl,9)
        L([(-2,head),(-2,l)],Y,1.8)
        band(0,l-27);band(0,head+8,0,.87)
        disk(0,head,.83)
def start_npc():
    # Mirroring is confined to export. In game these sprites face to the right.
    c.scale(-1,1)

def lamp_ma():
    start_npc()
    amber='bc4026';brown='773327';grey='ddd6b8';skin='efab75'
    shoe(-34,-1,.88,1,brown);shoe(23,-1,.85,1,brown)
    silk('M-27 -133L30 -128 77 -29Q9 -9 -65 -26Z',-54,-126,80,93,'8c3826')
    with tr(0,breath*1.7):
        silk('M-49 -169 Q-5 -211 50 -163L77 -77Q10 -43 -64 -58L-64 -116Z',6,-182,-6,127,'d05b2c','702426')
        apron(-2,-112,amber,ivory,'flower')
        L('M-64 -79L-43 -81 M47 -88L67 -93',Y,5)
        b('M-38 -171L-7 -138 20 -177 -3 -182Z',ivory)
        L('M-42 -173L-9 -137 18 -173 M-8 -137L-27 -115',Y,3.6)
        sash(0,-116,110,'8e3523',amber)
        with tr(-7,-208,1.16,rot=-4+2.6*breath):
            bun(43,-43,.91,3,grey)
            face('joy',skin,'683525',old=True)
            haircap(grey,part=2)
            L('M-28 -47Q-6 -61 15 -50 M-8 -39Q-1 -17 13 -14',P0,2.3)
            goldbar('M18 -28L67 -51',3,verm);daisy(38,-32,.76,verm,Y)
            bell(31,11,.46)
            E(-34,11,5.3,2.9,'dd643c48')
            leaf(-11,8,6,9,6,'dd643c5e')
        b('M-52 -175Q-25 -147 34 -184 L50 -176 -12 -149Z',W)
        with tr(-49,-143,1,rot=-2+wind*5):
            silk('M16 -17Q-7 -41 -36 -6L-55 -10 -62 18 -41 47Q8 35 22 18Z',5,-29,-21,68,amber)
            b('M-63 -20L-43 -19 -43 20 -54 39 -69 24Z',brown)
            L('M-58 -15L-56 29',Y,3)
            fist(-70,-16,.95,-2,skin)
            with tr(-78,-10,.95,rot=-8+wind*11):
                L('M0 -1Q-48 10 -13 32L26 34Q40 1 0 -1',I0,4)
                keeper_lantern(1,51,1.65,0,'f86322')
        silk('M34 -156Q57 -184 78 -139 L73 -67Q27 -65 26 -104Z',52,-167,-17,80,amber)
        b('M26 -118L52 -107 39 -79 14 -87Z',brown)
        L('M29 -114L17 -90 M30 -112L43 -105',Y,2)
        fist(20,-98,1.05,-18,skin)
        with tr(48,-91,.88,rot=6):
            b('M-33 2L29 2 21 50 -26 52Z','8a562e')
            for j in range(5):ln(-29+j,9+j*8,26-j,9+j*8,'ffc85b',3)
            for j in range(3):ln(-15+j*16,4,-17+j*16,50,brown,2.8)
            for j in range(2):flame(-9+j*14,4,.75+wind*.1,'f47b33',True)
            L('M-31 3Q-1 -55 28 4 M-34 2L28 2',I0,4.4)
def sprout(x,y,s=1,r=0):
    with tr(x,y,s,rot=r):
        d='M-14 0Q-21 -24 1 -56Q21 -24 14 0Z'
        silk(d,-9,-47,8,39,'a8d76e','38733e')
        L('M-13 -6Q-2 -28 16 -13 M-12 -18 Q-2 -33 12 -23 M-5 -40L4 -33',Y,2.3)
        leaf(1,-52,19,-64,7,'427e3f',7)
def bamboo_boy():
    start_npc()
    bgr='2a8160';deep='174335';lem='dbd668';skin='ffba78'
    shoe(-29,-1,.84,-4,bgr);shoe(33,-7,.74,-18,bgr,-1)
    b('M-37 -103L24 -92 59 -42 42 -22 2 -43 -13 -18 -48 -20 -60 -43Z',deep)
    L('M-47 -37L-16 -30 M28 -31L51 -50',lem,4.5)
    with tr(0,breath*3):
        with tr(52,-114,1,rot=10+wind*5):
            for j in range(3):sprout(-10+j*23,-25-j*6,1.02+j*.13,-12+j*17)
            d='M-34 -36L53 -42 44 33 -20 48Z'
            silk(d,-25,-12,67,8,'c79e47','824a25')
            with clip(d):
                for k in range(-5,7):
                    l=k*12
                    L([(l,-47),(l+26,46)],'794534',4)
                    L([(l,-47),(l-26,46)],Y,2.1)
            L('M-29 -32L51 -37 M-13 42L46 28',I0,6)
        silk('M-40 -159Q-14 -177 27 -157L44 -111 57 -65Q-7 -42 -65 -62Z',-20,-158,14,99,'68b353',deep)
        b('M-39 -155L-17 -130 16 -158 -4 -162Z',W)
        L('M-43 -137L-26 -119 -1 -139 M-12 -137L-45 -69 M-61 -71Q-25 -57 47 -74',lem,3.5)
        sash(-3,-101,92,'9f5131',deep);tassel(13,-95,.54,wind*5)
        silk('M-45 -142Q-74 -147 -94 -116L-56 -80 -22 -127Z',-66,-149,27,57,bgr)
        fist(-83,-135,.97,-6,skin)
        with tr(-5,-188,1.14,rot=-8+3*wind):
            bun(32,-44,.74,-4)
            face('curious',skin,eye='513622');haircap(part=1)
            for i in range(3):
                with tr(24,-42,1,rot=wind*9+26+i*31):leaf(0,0,-4,-58,16,'3d863e',11)
            band(18,-49,73,1.3,verm,3)
            knot(29,-41,1.14);bell(35,-25,.39)
            P('M-39 -33L-33 -8 -20 -22 -22 -11 5 -41Z',I0)
        silk('M21 -140Q58 -147 47 -99L36 -86 5 -115Z',28,-129,16,45,bgr)
        L('M21 -136L8 -114 M29 -129L16 -109',lem,2.6)
        fist(14,-136,1,13,skin)
        L('M18 -131L44 -94',I0,8);L('M18 -131L44 -94',Y,4.3)
        with tr(-86,-137,1,rot=-25+9*wind):
            sprout(0,-5,1.06)
            goldbar('M-10 4L13 4',4,lem)
            fist(0,12,.76,-3,skin)
def tower_veteran():
    start_npc()
    iron='5d6f70';aub='983324';hair='c1b699';skin='c77c4c'
    shoe(-33,-3,.93,0,iron);shoe(43,-1,.93,-2,iron,-1)
    b('M-35 -129L47 -133 70 -66 58 -25 34 -21 -5 -54 -18 -20 -53 -19 -63 -73Z',I1)
    L('M-48 -44L-23 -37 M30 -35L60 -42',Y,3)
    with tr(0,1.7*breath):
        # Garrison pennants
        with tr(35,-190,.96,rot=12+wind*3):
            goldbar('M0 114L0 -134',6,'85422a')
            d='M0 -131Q48 -157 96 -120L74 -108 88 -89 53 -95 56 -78 0 -85Z'
            silk(d,7,-130,15,51,'ea6234',aub)
            L('M6 -126Q41 -138 82 -122 M8 -96L43 -90',Y,2)
            disk(28,-110,.99,aub)
        silk('M-57 -188Q-21 -209 33 -200L68 -157 74 -72Q6 -37 -65 -62L-55 -126Z',-38,-186,58,106,iron,I0)
        for j in range(6):
            x=j*18-45
            metal([(x-11,-119),(x+12,-119),(x+13,-61),(x,-52),(x-11,-64)],x-4,-110,8,62,iron)
            for k in range(3):
                ln(x-9,-89+k*10,x+11,-92+k*10,Y,1.5)
        sash(4,-116,121,aub,iron)
        with tr(-8,-235,1.09,rot=-6+2*wind):
            face('firm',skin,hair,old=True,square=True)
            metal('M-52 -17Q-43 -75 5 -71Q55 -70 56 -25L58 11 32 14 25 -27Z',-43,-63,66,45,iron)
            b('M-57 -18L-55 -31 17 -35 41 -17 25 -13 -5 -20Z',aub)
            L('M-48 -25L-5 -26 25 -20 M-12 -66L-13 -37',Y,2.9)
            disk(-12,-32,.79,aub)
            with tr(-7,-70,.8,rot=-2+7*wind):
                b('M0 0Q10 -56 63 -28L40 -23 55 -12 31 -17 38 -8 22 -16Z',verm)
            beard(0,-1,'dbd4bb',.91,True)
        silk('M-32 -176L-74 -144 -96 -154 -110 -119 -71 -92 -37 -102Z',-82,-142,42,54,aub)
        staff(-105,-155,-2,149,-126)
        flame(-102,-293,1.33+wind*.17,'ff993f',True)
        fist(-105,-157,1.21,-7,skin)
        metal('M27 -184Q75 -213 93 -122L70 -77 33 -93 49 -143Z',31,-172,47,76,iron)
        L('M33 -171L85 -157 M37 -160L87 -149 M48 -128 L83 -116',Y,2.6)
        fist(40,-86,1.09,37,skin)
        b('M-39 -188L-3 -166 31 -186 40 -171 -3 -153 -44 -176Z',aub)
def boat_girl():
    start_npc()
    lilac='a677ac';deep='613157';green='39958a';skin='ffc58b'
    shoe(-24,-3,.76,-3,deep);shoe(35,-1,.86,3,deep,-1)
    b('M-17 -98L34 -82 55 -30 24 -21 -4 -42 -20 -19 -42 -19 -51 -65Z',I1)
    silk('M-43 -137L24 -130 57 -54Q6 -28 -65 -55Z',-34,-115,28,70,lilac,deep)
    with tr(0,breath*2):
        d='M-40 -149 Q8 -173 39 -133L54 -66Q1 -43 -62 -67Z'
        silk(d,12,-153,-25,78,lilac,deep)
        b('M-36 -139L-7 -113 21 -139 -8 -155Z',ivory)
        sash(-4,-87,114,green,lilac)
        ripple(-7,-68,.58,W)
        with tr(3,-178,1.1,rot=wind*3-4):
            bun(-35,-42,.62,-8);bun(43,-32,.7,13)
            face('joy',skin,I0,'5f4c80',True)
            haircap(part=2)
            b('M25 -9Q68 -32 68 32L72 22 74 39 44 41 31 27Z',I0)
            daisy(-39,-43,.51,lilac,W);daisy(37,-38,.77,lilac,W)
            with tr(51,-31,.82,rot=wind*8):
                b('M-3 -7L17 -8Q56 73 34 92L29 78 14 82Q17 32 -4 0Z',verm)
                L('M10 1Q41 54 32 77',Y,2.6)
        silk('M-31 -128L-65 -109 -81 -124 -92 -99 -69 -69 -18 -96Z',-63,-116,23,41,green)
        fist(-86,-124,.97,7,skin)
        silk('M19 -125Q50 -156 70 -87L54 -56 -17 -65 -24 -97Z',17,-128,11,55,green)
        L('M-12 -102L-6 -65 M-1 -108L5 -62',Y,3.3)
        with tr(-38,-109,1,rot=-37+wind*2.3):
            goldbar('M0 -138L0 96',8,'b05a29')
            b('M-6 -114L-23 -138 -17 -178 0 -196 22 -181 28 -149 9 -112Z',grad(-21,-158,24,-153,'edb04f','8d4a2d'))
            L('M0 -181L0 -115',Y,3)
            band(-1,-118,1,1.14,verm,4)
        fist(-24,-91,.94,6,skin)
        with tr(-81,-111,.88,rot=wind*15):
            L('M0 -3L0 21',Y,4);bell(0,37,1.34);tassel(0,53,.67,0,verm)
        for i in (-1,1):
            with tr(i*35,-42,.62,rot=-12.3):
                leaf(-18,4,19,-3,7,ivory,-4)


def caravan():
    start_npc()
    rose='cb5434';leather='844731';skin='c8844d';canvas='f4d59e';sea='30817d'
    shoe(-24,-3,.94,-2,leather);shoe(44,-1,.9,-4,leather,-1)
    b('M-38 -108L41 -120 68 -75 57 -21 27 -25 2 -70 -9 -26 -49 -22 -68 -68Z',I1)
    L('M-46 -39L-20 -42 M28 -39L54 -36',Y,4)
    with tr(0,breath*2):
        with tr(62,-183,.89,rot=10+wind*3):
            b('M-41 -29 L37 -41 57 75 -45 91Z',grad(-5,-23,19,89,rose,leather))
            L('M-36 -6L36 -17 M-39 20L45 10 M-37 43L48 36',Y,3)
            for x in [12,31]:
                ln(x,-17,x+11,81,I0,5.3)
            with tr(-7,-38,1,rot=-12):
                b('M-65 -23L14 -28 77 -24 80 13 1 22 -65 16Z',canvas)
                E(64,-6,18,21,canvas,I0,3.3)
                L('M67 -10Q48 -15 61 8Q74 14 77 -4 M-17 -17L-14 17',leather,2.7)
                ln(39,-23,36,17,rose,6.3)
            keeper_lantern(63,39,.81,-15+wind*8)
        silk('M-43 -201L19 -222 57 -138 66 -76 11 -53 -12 -68 -63 -65 -55 -149Z',11,-194,19,138,sea,I1)
        L('M32 -190L-19 -106 -38 -72 M23 -187L-20 -127 M22 -140L52 -88 15 -63',Y,3)
        sash(-2,-126,109,leather,sea)
        with tr(-8,-239,1.02,rot=-6+wind*1.8):
            face('alert',skin,I0,'603124',square=True)
            haircap(part=1)
            b('M-51 -33Q-48 -67 -6 -72Q56 -76 50 -21L25 -21 -6 -37Z',canvas)
            b('M-49 -13Q-27 -24 19 -26L49 -18 52 -35 -1 -45 -49 -28Z',grad(-22,-36,14,-13,rose,leather))
            L('M-42 -21Q-1 -42 47 -30 M-19 -65Q11 -48 34 -53',Y,2.6)
            disk(27,-27,.75,sea)
            with tr(36,-20,1,rot=9*wind):
                b('M-4 -4L69 16 45 23 73 42 10 31Z',rose)
            beard(0,1,'55342d',.91,True)
        silk('M-29 -179L-60 -158 -77 -162 -87 -119 -45 -84 -13 -115Z',-48,-169,9,72,rose)
        b('M-83 -174L-64 -155 -68 -109 -105 -129Z',leather)
        L('M-90 -155 L-75 -145 M-96 -145L-75 -134',Y,2.6)
        fist(-89,-159,1.16,23,skin)
        with tr(-95,-162,1,rot=wind*3):
            L('M0 0C-25 -40 -47 39 -15 71Q27 112 22 33Q29 4 -6 17',I0,7)
            L('M0 0C-25 -40 -47 39 -15 71Q27 112 22 33Q29 4 -6 17',Y,3.8)
            bell(-23,70,1.33);tassel(-23,86,.75,-wind*4,sea)
        silk('M19 -174Q63 -204 72 -115L60 -98 -14 -111 -10 -139Z',17,-173,37,63,rose)
        b('M-11 -139L8 -144 22 -106 -18 -111Z',leather)
        L('M-7 -134L-2 -111 M1 -134L10 -109',Y,2.7)
        with tr(-26,-161,.83,rot=-20+wind*3):
            b('M-30 -18L29 -23 14 33 -39 25Z',canvas)
            L('M-23 -2Q-8 17 -1 3 Q18 1 9 -16',sea,2.6)
            O(-19,-5,3.5,red)
        fist(-24,-125,1.02,-3,skin)
def weaver():
    start_npc()
    blue='235374';vio='724184';sil='aae6eb';skin='efaa77'
    shoe(-32,-3,.92,4,blue);shoe(43,-4,.86,-4,blue,-1)
    silk('M-34 -119L24 -124 76 -37Q37 -13 -61 -26Z',-6,-115,37,87,'379b96',blue)
    with clip('M-34 -119L24 -124 76 -37Q37 -13 -61 -26Z'):
        for i in range(-6,8):
            L([(i*5,-115),(i*11,-13)],sil if i%2 else violet0,3.3)
        L('M-68 -38Q18 -33 82 -50 M-62 -55Q0 -50 69 -60',W,3.1)
    with tr(0,breath*1.85):
        with tr(25,-214,1,rot=-8+wind*9):
            for j in range(6):
                with tr(11+j*5,12+j*21,.85,rot=-29):
                    E(0,0,15,24,I0,I1,3);L('M-7 -9L7 11',I2,3)
            daisy(41,144,.8,verm,W);tassel(46,155,.9,9,verm)
        silk('M-43 -193Q-10 -211 38 -187L52 -126 63 -84 -49 -78 -55 -154Z',-12,-192,24,91,blue,I1)
        sash(0,-94,107,vio,blue)
        with tr(-4,-232,1.01,rot=wind*3.7-1):
            face('joy',skin,I0,'175b66',True)
            haircap(part=2)
            b('M-49 -46Q-44 -81 48 -76L56 -42 43 -17 9 -30 -49 -20Z',grad(0,-71,0,-24,blue,vio))
            b('M-48 -25Q-15 -57 53 -44L51 -26 42 -23 1 -29Z',sil)
            for j in range(6):
                x=-32+j*14;y=-39-11*sin(j*.6)
                O(x,y,5.4,sil,I0,1.8);O(x,y,2,W)
            goldbar('M-37 -29Q0 -44 44 -31',3,ivory)
            for x,y in [(31,-33),(49,-48),(51,-26)]:
                daisy(x,y,.61,vio,sil)
            with tr(31,8,.92,rot=8*wind):
                E(0,3,9,16,None,I0,7);E(0,3,9,16,None,sil,4);O(1,25,4,W,I0,1.8)
        L('M-40 -182Q-3 -152 33 -188 M-43 -171Q-7 -136 37 -183',sil,4)
        disk(-8,-161,.77,vio,sil)
        silk('M-31 -179Q-61 -176 -81 -120L-47 -98 -27 -119Z',-42,-164,-21,65,blue,I1)
        with tr(-38,-133,.89,rot=wind*4-12):
            O(0,8,68,'aa6133',I0,4);O(0,8,61,'d9b45b',Y,4)
            O(0,8,56,grad(-8,-43,19,59,'bad9d5','1b706f',blue),I0,2.9)
            ripple(-5,39,1.47,A)
            daisy(-4,4,1.43,vio,W)
            leaf(-12,14,-36,1,10,A,8)
            leaf(8,13,35,0,10,A,-6)
            L('M6 7Q24 8 37 -18L80 -19',Y,2.6)
        fist(-91,-129,.94,0,skin)
        silk('M17 -169Q55 -194 76 -118L57 -97 -5 -112 13 -138Z',26,-159,18,43,vio,blue)
        b('M13 -143L32 -137 11 -106 -7 -113Z',blue)
        L('M13 -138L-1 -114 M23 -137L6 -112',sil,2.4)
        with tr(8,-149,1,rot=26+wind*8):
            goldbar('M-6 -22L10 27',3,sil)
            fist(-1,-2,.85,0,skin)
violet0='964d84'
def paper_lady():
    start_npc()
    red0='cc3631';plum='6c315e';pink='ff8d7e';skin='ffd197'
    shoe(-23,-1,.91,1,plum);shoe(36,-3,.94,-6,plum,-1)
    silk('M-29 -140L33 -138 72 -30Q18 -13 -55 -19Z',6,-114,4,103,plum,I0)
    for j in range(4):
        daisy(-22+j*23,-35,.37,pink,Y)
    with tr(0,breath*2):
        with tr(29,-221,1,rot=12+wind*8):
            strands(0,-14,1.17,I0,16)
        silk('M-26 -196Q20 -221 33 -173L56 -92 61 -68 12 -45 -62 -69 -59 -132Z',23,-189,8,123,red0,plum)
        apron(1,-125,plum,pink,'flower')
        L('M-29 -186L-1 -147 33 -191 -23 -123',ivory,4)
        sash(-3,-127,104,plum,red0)
        with tr(-7,-231,1.09,rot=wind*1.8+2):
            bun(22,-55,1.15,7)
            face('alert',skin,I0,'812526',True)
            haircap(part=1)
            goldbar('M-6 -50L74 -70',3.3,red0)
            daisy(28,-48,1.02,verm,pink)
            daisy(49,-52,.73,plum,W)
            tassel(62,-66,.94,-9+swing*7,verm)
            bell(31,10,.47)
            P('M-19 -18L-22 -13 -18 -10 -16 -15Z',red0)
        with tr(-43,-165,1,rot=wind*4):
            silk('M16 4L-21 22 -50 -21 -73 4 -62 77 0 62Z',-23,3,6,62,plum,red0)
            b('M-56 -30L-30 14 -51 27 -86 -9Z',I1)
            L('M-75 -1L-47 -19 M-68 10L-41 -11',Y,2.7)
            with tr(-69,-31,1,rot=swing*6):
                for sg in [-1,1]:
                    with tr(0,0,sg,1):
                        # Red paper window cut-out
                        d='M0 -41 L45 -2 0 39Z'
                        b(d,red0,I0,1.9)
                        P('M10 -17L23 -5 12 -2 5 -7Z M29 -2L20 11 7 12 12 5Z M6 16L15 18 3 27Z',W)
                        L('M2 -33 L37 -2 0 35',Y,1.5)
                spark(0,-1,9,Y)
            fist(-62,-7,.93,0,skin)
        silk('M22 -173Q40 -208 69 -151L57 -63 -10 -88 3 -123Z',26,-169,19,90,plum,I0)
        L('M-1 -109Q-5 -82 47 -81 M7 -117 Q11 -91 59 -90',pink,3)
        daisy(43,-126,.64,red0,Y)
        with tr(13,-130,.96,rot=swing*10-26):
            for i in [-1,1]:
                with tr(0,0,i,1,rot=22*i+wind*6*i):
                    E(0,12,9,14,None,I0,8);E(0,12,9,14,None,Y,3.3)
                    b('M-4 -4L-7 -48 8 -31 3 -4Z',W,I0,2.4)
            O(0,-4,5.5,Y,I0,1.8)
            fist(-2,16,.86,-3,skin)
def mountain_monk():
    start_npc()
    cl='355f78';sky='70bce2';hair='eef0dc';skin='da9162'
    shoe(-35,-2,.91,-3,cl);shoe(25,-2,.93,0,cl,-1)
    silk('M-36 -186L28 -177 68 -33Q15 -10 -71 -29Z',30,-145,31,117,'659eae',cl)
    L('M-19 -112L-44 -22 M-8 -120L-9 -23 12 -37 M26 -119L40 -53',W,2.8)
    with tr(0,breath*2.1):
        with tr(22,-253,.89,rot=5+wind*6):
            strands(0,0,1.4,hair,9)
        silk('M-49 -184 Q9 -219 39 -186L55 -123 -58 -91Z',-13,-180,26,51,sky,cl)
        sash(6,-119,100,cl,sky);tassel(26,-117,1.17,-8+wind*7,sky)
        with tr(-7,-243,1.04,rot=-2+wind*2):
            face('joy',skin,'6c5651',old=True)
            bun(15,-62,.92,0,hair)
            haircap(hair,part=2)
            b('M-38 -54L-38 -99 5 -110 40 -109 44 -56 17 -42Z',grad(0,-105,28,-57,sky,cl,I0))
            P('M-49 -43L47 -48 45 -64 -38 -60Z',cl,I0,2.1)
            L('M-32 -84L-10 -95 11 -85 21 -75 M-34 -50L27 -55',Y,2.7)
            for j0 in [(-32,-85),(-10,-96),(10,-86),(21,-75)]:
                spark(*j0,6,W)
            beard(-2,1,hair,1.24)
        silk('M-27 -179L-61 -149 -78 -175 -110 -164 -88 -80 -24 -113Z',-57,-155,13,78,cl,I1)
        L('M-99 -163L-84 -96 M-92 -166L-75 -88',W,3)
        staff(-98,-159,1,155,-136)
        with tr(-98,-294,.8,rot=wind*5):
            O(0,0,27,None,I0,11);O(0,0,27,None,Y,6.8);spark(0,0,19,A)
            bell(-29,27,.74);bell(29,27,.74)
        fist(-97,-160,1.14,12,skin)
        silk('M28 -184Q84 -190 80 -99L39 -64 -32 -131 -16 -158Z',23,-174,27,87,sky,cl)
        b('M-11 -171L10 -162 11 -111 -41 -124Z',cl)
        L('M-4 -169L-5 -120 M6 -163L7 -120',W,3)
        with tr(-39,-156,1,rot=-8+wind*2.9):
            b('M-22 -29 L15 -36 17 39 -17 42Z',W)
            goldbar('M-29 -29 L23 -35 M-25 43L22 39',5,sky)
            L('M-16 -10L-3 -3 7 -14 M-16 14L4 13 M-15 23L3 22',cl,2)
            O(-13,-9,3,verm);O(6,-14,3,verm)
            fist(16,17,.95,21,skin)


def casting_smith():
    start_npc()
    brick='b33e2a';rust='88482b';iron='4e6067';skin='b6714a';silver='afc7c7'
    shoe(-31,-3,.98,3);shoe(41,-3,1.05,-5,iron,-1)
    b('M-50 -125 L51 -106 79 -59 56 -29 28 -23 7 -57 -12 -28 -55 -20 -77 -65Z',I1)
    L('M-48 -33 L-31 -39 M37 -38L58 -48',Y,3.5)
    with tr(0,breath*2.1):
        silk('M-56 -204L29 -219Q68 -185 64 -85L18 -62 -54 -75Z',1,-204,12,109,brick,rust)
        with tr(-6,-235,1.05,rot=3+wind*1.6):
            face('firm',skin,I0,'874428',square=True)
            haircap(part=2)
            metal('M-38 -48Q-19 -76 6 -71 Q44 -74 50 -43L45 -16 15 -26 -44 -27Z',-13,-70,42,56,iron)
            b('M-50 -17L-47 -35 51 -35 49 -18 15 -22Z',brick)
            for j in range(6):O(-40+16*j,-28,3.5,Y,I0,1.3)
            disk(7,-32,.77,rust)
            beard(-3,-1,'1e2e34',1,True)
            L('M-9 -10 Q-4 -8 4 -14 M-11 -8L-5 -4 M-10 6L-7 10',Y,1.2)
            bell(31,10,.48)
        apron(3,-146,rust,Y)
        L('M-37 -181L-21 -149 17 -151 44 -195',I0,13);L('M-37 -181L-21 -149 17 -151 44 -195','d98b37',7)
        sash(2,-127,142,rust,brick)
        # brass lampsmith tongs and a fresh casting
        with tr(-42,-172,1,rot=-2.8+swing*5):
            b('M13 -13 Q-41 -44 -56 13Q-46 46 -24 60L14 53Z',skin)
            b('M-66 8L-26 3 0 42 -35 57Z',iron)
            L('M-60 15L-20 11 M-49 29L-16 20 M-38 45L-7 32',Y,3.6)
            with tr(-55,45,.89,rot=-12):
                L('M8 4L-58 -9 -77 -2 M11 -13L-60 9 -74 6',I0,9)
                L('M8 4L-58 -9 -77 -2 M11 -13L-60 9 -74 6',silver,3)
                O(-37,0,4.3,Y)
                fist(4,0,1.21,8,skin)
                keeper_lantern(-86,-7,1.19,7,verm)
        silk('M47 -189Q100 -144 75 -102L35 -96 20 -155Z',46,-176,14,63,'8e8170',I0)
        L('M28 -137L79 -150 M29 -129L78 -143',Y,3.6)
        with tr(49,-113,.94,rot=13+wind*4):
            goldbar('M0 89L0 -57',11,rust)
            metal('M-38 -84L16 -83 36 -57 -40 -46Z',-12,-79,11,32,iron)
            L('M-19 -80L-18 -54 M-7 -81L-5 -58',Y,4)
            fist(0,1,1.32,0,skin)
def little_lamplighter():
    start_npc()
    green='3b9b89';coral='e55a41';skin='ffbd79';blue='226474'
    shoe(-23,-3,.77,2,blue);shoe(31,-4,.82,-4,blue,-1)
    b('M-29 -97 L21 -82 52 -28 26 -15 -1 -37 -10 -17 -37 -22Z',green)
    L('M-35 -32L-16 -26 M17 -33L44 -41',W,3)
    with tr(0,breath*2.4):
        with tr(9,-168,1,rot=wind*6):
            # Wind ribbon, with the same colours as the heavenly registrar.
            d='M14 -22Q130 -6 93 32Q55 75 120 58L114 71 120 79Q36 89 58 25Q78 0 52 1L17 -1Z'
            silk(d,66,-3,9,81,green,blue)
            L('M42 -8Q88 -5 83 15Q55 64 99 70',Y,2.2)
        silk('M-34 -157 Q4 -181 28 -141 L47 -91 66 -61 -4 -37 -49 -55 -43 -127Z',17,-153,-13,91,W,'6dbfab')
        b('M-31 -137L-10 -108 25 -147 -7 -154Z',coral)
        L('M-29 -139L-10 -115 18 -149',Y,3.4)
        sash(1,-96,100,coral,green)
        tassel(19,-93,.63,-7+swing*6,verm)
        with tr(-5,-191,1.14,rot=3*wind):
            bun(37,-48,.79,5);bun(-31,-56,.74,-5)
            face('joy',skin,I0,'428c7e',True)
            haircap(part=0)
            for j in (-1,1):
                daisy(38*j,-41,.73,green,W)
                knot(39*j,-31,1)
                with tr(36*j,-51,.72,rot=wind*5+j*17):
                    for i in range(3):
                        with tr(rot=32*i-24):leaf(0,0,0,-40,13,Y,-2)
            disk(4,-39,.79,green)
            bell(28,10,.54)
            P('M-19 -19L-14 -12 -19 -10 -22 -12Z',verm)
        silk('M-24 -130L-51 -109 -86 -122 -98 -87 -23 -59Z',-34,-121,-4,61,green,blue)
        L('M-75 -116L-86 -84 M-66 -107L-71 -77',Y,3.2)
        fist(-88,-120,.88,0,skin)
        silk('M22 -138Q47 -154 61 -105L27 -67 -9 -85 -9 -102Z',34,-126,16,40,green,blue)
        L('M5 -104L25 -77 M11 -106L34 -86',Y,3)
        with tr(-32,-122,.96,rot=-10+wind*2.6):
            goldbar('M50 38L-104 -29',7,'964336')
            spark(-106,-28,12,Y)
            L('M-103 -29L-103 -7',gold,3.3)
            keeper_lantern(-107,30,1.44,10+swing*9,verm)
        fist(-8,-99,.88,28,skin)

VILLAGERS=[lamp_ma,bamboo_boy,tower_veteran,boat_girl,caravan,weaver,paper_lady,mountain_monk,casting_smith,little_lamplighter]


# Shen Deng's shoulder, hands, lantern, knees and cloth are jointed separately.
LOOKS=[
  # cloth, shade, edge, scarf, trim enamel, lamp, hat
  ('2b6770','142e3f','90d5bf','ec4725','b92e1f','ff9832','bf7437'),
  ('549e76','154d45','d1e996','f9ba44','9e6523','93ebac','5d9965'),
  ('e4472e','791f31','ffcf7b','ffb83b','b23123','ff652b','b6332b'),
  ('e0f5f1','335892','d3fbff','497dce','276983','80e8ff','7499af'),
  ('9a528f','321f4d','ffd294','ff5274','8c284d','ff91bc','653363')
]
def travel_boot(hip,foot,bend,cl,tint,front):
    hx,hy=hip
    x,y=foot
    # Free knee moves forward on the return, with shin line always ending at ankle.
    kx=hx+(x-hx)*.42-15-24*bend
    ky=hy+(y-21-hy)*.47-7*bend
    for co,th in [(I0,37),(cl if front else I1,31)]:
        L([(hx,hy),(kx,ky),(x,y-19)],co,th)
    L([(kx,ky+5),(x,y-20)],'f5d9a3' if front else '948f78',22)
    theta0=atan2(y-20-ky,x-kx)
    for i in range(4):
        t=.10+.21*i
        a0=kx+(x-kx)*t;v=ky+(y-20-ky)*t
        ln(a0-11*sin(theta0),v+10*cos(theta0)-3,a0+11*sin(theta0),v-10*cos(theta0)+3,I1,3.4)
    shoe(x,y,.95,-23*bend+10*max(0,(-x-8)/67),cl,1)
    disk(x-3,y-24,.38,tint)
def travelling_hat(k,v,w,motion,cl,sh,ed,sc,cu,ht):
    # Reed weave is deterministic over the entire gait. Pendant moves independently.
    with tr(-1,-45,1.02,rot=7+1.8*v):
        E(0,0,111,17,'472721',I0,3.1)
        for i in range(-102,101,11):
            ln(i*.66,-12,i,13*(1-(i/109)**2),'885335',2)
        brim='M-114 -3 Q-66 -14 -19 -55 Q-3 -64 15 -58Q72 -19 114 -3Q69 9 -114 -3Z'
        b(brim,grad(-90,-46,72,-3,mix(ht,W,.42),ht,mix(ht,'2c1927',.78)),I0,3.4)
        with clip(brim):
            for i in range(-28,29):
                xx=i*4.25
                ln(xx*.08,-60,xx,3,'ffe9986d' if i%2 else '481a1894',1.18+abs(i%3)*.2)
            for i in range(7):
                y=i*7-47
                L([(-120,y-7),(-45,y),(27,y+2),(120,y-3)],'58212668',1.12)
        b('M-38 -40L-16 -57Q-8 -68 14 -58L42 -39Q0 -34 -38 -40Z',sh)
        L('M-106 -3Q-6 3 107 -4 M-32 -44Q-3 -39 34 -44',Y,2.7)
        L('M-93 4Q-34 18 102 4',ht,1.65)
        disk(0,-56,.76,cu)
        for i in range(6):ln(74+i*4,4,74+i*4,7+((i+2)*3)%7,gold,1.25)
        if k==0:
            with tr(68,1,.84,rot=-9+9*motion):
                knot(0,0,1.28);tag(5,3,1.23,-6);tag(0,3,1.31,8)
                bell(-9,7,.47)
        elif k==1:
            with tr(48,-25,.68,rot=14+wind*3):
                for ang in [24,54,82,111,131]:
                    with tr(rot=ang):
                        b('M0 0 Q-28 -52 4 -79Q31 -42 0 0Z',grad(-7,-64,11,-9,ed,cl,sh),I0,1.8)
                        leaf(0,0,5,-72,2.7,Y,4)
                daisy(1,-1,1.01,ed,W)
            tassel(76,6,.72,8*motion,cl,Y)
        elif k==2:
            with tr(54,-17,.8,rot=wind*5):
                for i in range(3):
                    plume(0,1,.76-.1*i,46+28*i,'ffcc52',cl)
                disk(1,0,.93,sc);tassel(24,25,.76,16*motion,verm)
        elif k==3:
            with tr(47,-24,.82):
                for i in range(3):
                    daisy(i*17,-17+i*8,.82-i*.12,cl,snow)
                for i in range(3):
                    x=13+i*12;y=23
                    with tr(x,y,.87,rot=wind*6):
                        ln(0,0,0,35-i*6,ivory,2);O(0,34-i*6,6,ed,I0,1.8);O(-2,32-i*6,1.8,W)
        elif k==4:
            with tr(25,-24,1,rot=wind*3):
                for i in range(4):
                    plume(i*3,3,.94-i*.11,55+22*i,'ffe59c',sc)
                daisy(17,3,.88,sc,ivory)
                tassel(47,35,.97,motion*12,sh)
        if k!=0:bell(50,13,.48)

def shen(k,step):
    global breath,wind,swing,blink,theta,sigil
    sigil=[0,1,2,7,9][k]
    c.scale(-1,1)
    cl,sh,ed,sc,cu,lan,ht=LOOKS[k]
    theta=0 if step is None else step
    stationary=step is None
    basis=0 if stationary else cos(theta)
    lift=0 if stationary else sin(theta)
    phase=0 if stationary else sin(2*theta-.21)
    breath=phase*.72;wind=sin(theta+.16) if not stationary else .25
    swing=sin(theta-.46) if not stationary else .05
    blink=False
    for side in [-1,1]:
        if stationary:
            fx=-44 if side<0 else 49
            fy=-5 if side<0 else -2
            bend=0 if side<0 else .1
        else:
            fx=side*9+side*basis*63
            bend=max(0,side*lift)
            fy=-4+min(0,side*4)-27*bend
        travel_boot((side*13,-106),(fx,fy),bend,sh,sc,side<0)
    with tr(-2 if stationary else -8,-2*phase):
        # Tails lead the free hand and trailing hem. Bend follows the calf at half speed.
        with tr(15,-146,1,rot=wind*3.7+phase*1.5):
            base='M-59 17Q-8 12 12 -12 Q56 48 134 64 L113 67 140 86 91 80 113 94Q23 96 -46 65L-71 74Z'
            silk(base,97,33,-33,51,cl,sh)
            with clip(base):
                P('M-61 40L-19 8 62 60 35 44 108 80 47 65 -4 44 -56 71Z',a(I0,.67))
                L('M-13 14Q47 78 124 79 M-45 23 Q-6 70 109 88',Y,2.65)
                if k==1:
                    for j in range(4):
                        leaf(22+j*10,21+j*12,49+j*16,25+j*13,11,ed,4)
                if k==2:
                    P('M38 56L89 58 60 62 97 70 75 69 122 77Q67 78 38 56Z',ed)
                if k==3:
                    for j in range(3):
                        daisy(32+j*21,27+j*16,.54,cl,W)
                if k==4:
                    for j in range(2):ripple(37+j*26,44+j*14,.87,Y)
            silk('M-55 -18L-18 -28 15 -8 21 31 -5 62 -34 52 -77 73Z',-6,-24,-6,76,cl,sh)
            L('M-54 -6L-66 60 -36 42 -12 52 4 33',ed,2.95)
        # Waist and layered collar.
        silk('M-44 -209 Q-5 -239 33 -212L53 -179 35 -139 -41 -136 -55 -177Z',16,-224,-10,89,cl,sh)
        b('M-46 -200L-14 -166 32 -212 -7 -218Z',ivory)
        b('M-44 -215L-14 -177 21 -220 31 -210 -22 -149Z',sh,I0,2)
        L('M-36 -199L-18 -166 27 -213',ed,2.3)
        b('M-47 -171Q6 -156 39 -166L40 -143 -40 -141Z',cu)
        L('M-41 -165Q2 -153 34 -163 M-41 -148L34 -148',sc,3.2)
        disk(-15,-155,.91,sh)
        # Staff arm and lamp. The staff pivots around a planted wrist and lifts on swing.
        with tr(-40,-203,1,rot=basis*4.4):
            silk('M10 -3L-28 9 -53 -15 -67 -2 -59 68Q-32 89 7 57Z',-6,1,-24,70,cl,sh)
            P('M-6 8L-26 15 -51 -8 -33 33 -2 16Z',ed)
            b('M-53 -14L-69 -3 -79 55 -52 69 -37 44Z',sh)
            L('M-56 -9L-46 43 -53 61 M-50 -12L-39 41',Y,2.7)
            b('M-47 -9L-77 -29 -92 -23 -58 9Z',ivory)
            L('M-53 -14L-65 1 M-57 -19L-71 -5 M-62 -25L-76 -9',I0,1.7)
            with tr(-76,-24,1,rot=-5-basis*4.2+phase*1.3):
                goldbar('M0 211L0 -79 -12 -89 -53 -89 -59 -96',6,'a45d2a')
                disk(0,-80,.74,sc)
                band(0,-67,0,.97,sc,5)
                band(0,183,0,.73,cu,3)
                with tr(-45,-89,1,rot=8-swing*13+phase*3):
                    glow(0,52,83,lan,.52)
                    L('M-18 21Q1 -13 17 21',I0,3)
                    b('M-25 18L25 18 20 60 1 66 -18 63Z',grad(-14,63,6,19,mix(lan,cu,.33),lan,W))
                    L('M8 20L5 65 M-22 58L6 62 20 57',cu,1.9)
                    P('M-32 20L-12 14 -4 10 7 10 31 21 8 19 -4 22Z',sh,I0,2.1)
                    P('M-21 60L4 63 23 59 20 67 2 69 -19 66Z',sh,I0,1.65)
                    L('M-27 20L3 18 29 20 M-17 64L5 67 19 64',Y,1.8)
                    L('M-2 29L-4 36 -13 36 -6 41 -11 48 -3 50 1 45 -5 39 -4 56',cu,2.3)
                    tassel(3,68,.69,swing*17,sc)
                    glow(-5,41,35,lan,.29)
                fist(0,0,1.05,-4,'ffc180')
        # Windswept hair, two rhythmically offset scarf tails.
        with tr(27,-261,1,rot=wind*4):
            strands(9,-17,.81,I0,-49+phase*5)
        with tr(15,-224,1,rot=wind*4.1+basis*1.4):
            tail1='M-29 8C34 19 53 -37 108 -26 Q150 -17 176 -36 Q164 -4 111 -7 C60 -10 39 43 -20 21Z'
            silk(tail1,82,-28,-4,58,sc,cu)
            L('M-8 17C36 24 61 -24 117 -20 Q156 -15 168 -28',ed,1.65)
            with tr(rot=phase*3.9):
                tail2='M-9 20Q33 6 73 27Q141 60 171 22L164 44 179 51Q149 85 78 46 Q34 23 -13 30Z'
                silk(tail2,52,19,21,54,sc,cu)
                L('M-9 26Q32 14 88 45Q150 70 166 42',Y,1.75)
            if k==4:
                goldbar('M14 21Q120 94 157 74',3,Y)
                tassel(156,75,.61,-wind*15,sc)
        with tr(-6,-268,1,rot=-5+phase*1.9):
            face('alert','ffa961',I0,'924325')
            haircap(part=0)
            P('M15 -17L33 -29 30 18 19 34 20 18 11 12Z',I0)
            L('M8 7L-3 14 M11 11L3 16',verm,2.5)
            bell(27,9,.48)
            travelling_hat(k,phase,wind,basis,cl,sh,ed,sc,cu,ht)
        b('M-46 -230L-10 -222Q29 -216 43 -237L47 -219 5 -198 -29 -192Z',grad(-2,-227,13,-196,sc,cu))
        L('M-41 -224Q-5 -205 34 -222',mix(sc,W,.56),2.9)
        # Windward sleeve, paper seal and belt gourd.
        with tr(30,-193,1,rot=basis*7.2+phase*1.3):
            silk('M-4 -13Q33 -30 50 10L84 67 36 71 -4 56 -32 26Z',30,-18,6,78,cl,sh)
            P('M7 -9L40 -3 67 49 42 25 30 7Z',ed)
            P('M17 -2L47 60 -8 52 -17 31Z',a(I0,.71))
            L('M65 58Q34 63 2 37 M57 51L20 39',Y,2.5)
            b('M-24 -5L-4 4 2 38 -14 44 -40 14Z',sh)
            L('M-30 -3L-4 35 M-35 5L-13 36',ed,1.9)
            with tr(-26,0,.95,rot=-14-basis*5):
                tag(0,-18,1.22,-5);fist(-7,13,.88,4)
        with tr(34,-142,.91,rot=-5+swing*17):
            d='M-5 -10 L4 -12 6 0 Q24 10 13 24C51 44 17 90 -16 66 Q-44 43 -14 24Q-23 11 -6 1Z'
            b(d,grad(-23,16,14,63,'ffbb55','a54824','5c2820'))
            L('M-11 19L12 19 M-11 25L12 25 M-6 -3L7 -3',Y,3.1)
            knot(8,22,1.1);disk(6,46,.87,sh)
            leaf(-17,48,-6,31,3.9,W,-5)


def shen_pose(k,step):
    seed(24)
    blank(1600,1440,3)
    with tr(815/3,425):
        shen(k,step)
    return picture(1600,1440)


def hero_set(k):
    still=shen_pose(k,None)
    crop=(128,60,1504,1284)
    name='hero' if k==0 else 'look'+str(k)
    dump(still.crop(crop),name,620 if not k else 534,1.45,94,False)
    for frame in range(12):
        # Step troughs are synchronised to the in-game displacement clock.
        step=frame*pi/6
        im=shen_pose(k,step)
        crop=(150,41,1540,1293)
        r=im.getchannel('A').point(lambda a:255 if a>120 else 0).getbbox()
        if any([crop[0]>=r[0],crop[1]>=r[1],r[2]>=crop[2],r[3]>=crop[3]]):
            print('outside',k,frame,r,crop)
        key='stride' if not k else 'walk'+str(k)+'_'
        dump(im.crop(crop),key+str(frame),407 if k==0 else 366,0,90,False)
    print('hero',k,flush=True)

def hero_sheet():
    cloth=Image.new('RGB',(1510,283),'#e7ddb5')
    for i in range(5):
        portrait=Image.open(OUT/(('look'+str(i) if i else 'hero')+'.webp'))
        portrait.thumbnail((299,273),Image.Resampling.LANCZOS)
        cloth.paste(portrait,(i*302+2,278-portrait.height),portrait)
    cloth.save(QA/'outfits.jpg',quality=95,subsampling=0)
    sheet('stride',count=12,cols=4,sz=270,key='action',shade='#183245')
def reconstruction():
    # Compare by the same constraints used by Stage.stamp in the field.
    for n in ('keeper','villager'):
        sheet(n,sz=340 if n=='keeper' else 280)
        sheet(n,cols=5,sz=210 if n=='keeper' else 129,shade='#0f2033',key='mini')
    hero_sheet()
if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('part',choices=('keepers','villagers','hero','all','sheets'),default='all',nargs='?')
    parser.add_argument('ids',nargs='*',type=int)
    args=parser.parse_args()
    if args.part in ('all','keepers'):
        for i in args.ids or range(10):drawset('keeper',i,ACTORS[i])
    if args.part in ('all','villagers'):
        for i in args.ids or range(10):drawset('villager',i,VILLAGERS[i])
    if args.part in ('all','hero'):
        for i in args.ids or range(5):hero_set(i)
    reconstruction()

