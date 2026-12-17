from pet_brush import *

def palm(x,y,k=1,angle=0,f='ffd6a4',down=False):
    with tr(x,y,k,-abs(k) if down else abs(k),angle):
        shape('M-15 -9L6 -12Q20 -21 26 -18Q30 -15 20 -10Q32 -10 45 -20Q51 -18 46 -13Q59 -17 57 -11Q36 8 20 9L-11 11Z',f,D,2.4)
        L('M23 -5L41 -13 M31 -2L48 -11',a(D,.7),1.7)

def lotus(x,y,k,f=Rb,n=5,start=0.0,angle=0):
    with tr(x,y,k,rot=angle):
        for j in range(n):
            with tr(rot=start+j*360/n):
                shape('M0 6Q-17 -3 -14 -20L0 -44Q26 -17 9 -4Z',grad(0,-39,4,-5,V,f,mix(f,D,.45)),D,2.4)
                leaf(2,-9,1,-34,3,G,3)
        jewel(0,0,12,G)

@paints(3)
def lantern_spirit():
    """A living wick seated in a lotus-shaped brass oil lamp."""
    r=q.r;dark='662432';red='ee4023';f='ffcd52'
    with tr(0,-5-q.s*8,rot=q.k*3-q.arc*6):
        # The full circle of a metal handle opens into a sun wheel.
        if r:
            with tr(0,-181,1+.06*r,rot=q.sway*12):
                O(0,0,117,None,D,14);O(0,0,117,None,G,9)
                if r>=2:
                    O(0,0,127,None,G,3)
                    for j in range(12):
                        with tr(rot=30*j+q.flare*26):
                            if j%3==0:lotus(0,-123,.58,red)
                            else:jewel(0,-122,8 if j%2 else 5,red if j%2 else q.f)
                if r==3:
                    for s in SIDES:
                        with tr(0,0,s,1):
                            for j in range(3):blaze(74+j*23,-84+j*33,.66+q.flare*.14,34+j*9+q.wave(j)*14)
        # Wind pulls the top of the flame away while the wick stays put.
        with pivot(0,-124,8*q.sway-6*q.k,1+.08*q.p,1-.17*q.p+.13*q.h):
            d='M-78 -132Q-143 -191 -100 -265L-89 -220Q-72 -240 -78 -277Q-91 -327 -5 -367Q-32 -319 10 -298Q43 -281 37 -248Q70 -273 65 -301Q103 -271 81 -225L105 -250Q143 -181 74 -134Q6 -86 -78 -132Z'
            shape(d,grad(0,-360,13,-117,'ffef92','ff7626',red,dark),D,3.3)
            P('M-62 -156Q-112 -195 -75 -228L-70 -210Q-40 -234 -48 -264Q-34 -263 -27 -239Q0 -266 -17 -305Q49 -262 33 -227Q53 -237 51 -253Q69 -242 63 -216L81 -228Q97 -163 58 -137Z',f)
            E(2,-182,78,53,radial(-12,-200,90,'fffbd7','ffde67',f))
            for s in SIDES:
                eye(8+s*40,-185,1.08,'27d1af',-s,6*s,'round')
                E(9+s*55,-162,13,6,'fd8654')
            shape('M-9 -164Q11 -158 29 -167Q14 -131 -9 -164Z',dark,D,2.4)
            leaf(1,-156,22,-158,5,red,3)
            if r:drop(7,-222,11,q.f)
            if r>=2:lotus(-63,-253,.8,'f65728',7,21,q.s*16)
            if r==3:blaze(2,-244,.79+q.flare*.32,-5,G,red)
        for s in SIDES:
            with tr(80*s,-119,s,1):
                with pivot(0,0,7+12*q.wave(s)-18*q.h+22*q.p):
                    strand('M-6 -3Q75 20 67 -26Q58 -51 39 -28Q33 -15 50 -16',G,8.6)
                    jewel(54,-38,10,q.f)
                    if r:charm(59,-31,.87,Rb,-14+q.sway*18)
                    if r>=2:
                        with tr(62,-64,1+.32*q.flare,rot=7*q.s):
                            blaze(0,4,.55,0,'fffbe0',q.f,'187684')
                            E(-15,-18,3,6,D);E(2,-18,3,6,D)
        charm(0,-58,1.16,Rb,16*q.sway,3)
        shape('M-124 -139Q-83 -122 0 -133Q91 -146 119 -139Q91 -71 13 -67Q47 -58 49 -44L-57 -44Q-55 -64 -20 -67Q-97 -69 -124 -139Z',grad(0,-141,0,-43,'fff5b3',G,'bc5531',G))
        L('M-112 -124Q-3 -105 110 -129 M-49 -49Q0 -56 41 -49',dark,3.6)
        for j in range(-2,3):
            with tr(35*j,-81-j*j*4,1,rot=j*23):
                shape('M0 12Q-34 -6 0 -49Q32 -9 0 12Z',grad(0,-42,0,8,V,red,dark),D,2.4)
                leaf(0,2,0,-39,5,G,5)
        jewel(0,-83,14,q.f)
        if r==3:spangles(0,-202,222,138,12,G,q.sway*.36,11)

@paints(5)
def six():
    """Wang Liulang rescues drifting lotus lamps, accompanied by a shoal of carp."""
    r=q.r;dark='0b3244';green='157476';f='8ffbe6';pale='e1ffda';red='ef4834'
    for j in range(3):
        E(0,-5+j*5,126+23*j,17+j*6,None,a(f,.88-.26*j),2)
    with tr(0,-12-q.s*7,rot=-q.k*2):
        if r>=2:
            for j in range(2):
                with tr(-32+j*43,-3,1-j*.21,rot=7*q.k):
                    d='M-66 0Q-173 5 -211 -54L-190 -42Q-237 -96 -195 -177Q-203 -121 -175 -123Q-159 -127 -171 -147Q-131 -112 -169 -104Q-194 -107 -195 -119Q-183 -61 -133 -58L-166 -54Q-142 -11 -66 0Z'
                    shape(d,grad(-181,-135,-139,-5,pale,'67e6cc','27778994'),dark,2)
                    L('M-130 -11Q-202 -34 -212 -95',pale,2.4)
        with pivot(-14,-125,-8*q.k-9*q.arc):
            shape('M-52 -179C-85 -128 -139 -113 -110 -70L-91 -96Q-90 -64 -45 -59Q-142 -48 -157 -17Q-89 -36 12 -11Q89 8 153 -23Q88 -17 63 -56Q78 -28 119 -47Q37 -59 47 -131L35 -174Z',grad(0,-167,0,-11,dark,green,'48cfbd','aaffd794'),f,2.6)
            L('M-18 -131Q-64 -53 69 -33Q-21 -48 -90 -35 M-67 -121Q-93 -52 5 -52',f,2.2)
            if r>=1:
                for j in range(4):scales(-48+19*j,-120,2,2,.64,-13,G,2)
        with pivot(-9,-142,-6*q.p+10*q.h+q.s*2):
            with pivot(-36,-212,12*q.k-15*q.h):
                shape('M-29 -215Q-95 -231 -148 -185Q-178 -155 -194 -178Q-192 -119 -137 -113L-144 -132Q-131 -121 -87 -125Q-33 -129 -23 -166Z',grad(-179,-156,-63,-193,'51c6a9',dark),f,2.6)
                L('M-175 -167Q-167 -145 -134 -131 M-161 -170Q-155 -152 -122 -140',G,2.1)
            with pivot(-20,-252,10*q.sway):
                shape('M-34 -284C-111 -269 -136 -355 -189 -292Q-207 -276 -232 -304Q-218 -259 -179 -277Q-155 -288 -117 -267Q-163 -229 -197 -250Q-177 -211 -114 -232L-137 -203Q-95 -216 -45 -203L5 -266Z',grad(-59,-239,-169,-276,dark,'155d71',green),f,2.6)
                L('M-48 -257Q-107 -228 -138 -269Q-165 -292 -190 -279 M-100 -256Q-155 -223 -179 -244',f,2)
                if r:silk(-47,-262,.84,12+q.s*6,red,G,1)
            shape('M-61 -227L26 -237L63 -191L29 -134L-46 -127L-77 -204Z',grad(-60,-227,29,-143,green,dark),D,3)
            L('M-56 -221L6 -191 45 -214 M6 -191L-29 -144',pale,10)
            strand('M-50 -144L36 -158',red,13);knot(21,-150,1.48)
            if r>=2:charm(-22,-139,1,G,15*q.sway)
            with pivot(-4,-229,-8*q.k+9*q.arc):
                shape('M-54 -287Q-28 -357 28 -320Q64 -307 60 -270L69 -255L58 -252L54 -237Q49 -220 12 -222L-23 -239Z',grad(9,-312,30,-232,'48a99c',pale,'a7efd0'))
                shape('M-58 -221Q-93 -296 -55 -325Q-29 -354 14 -334Q55 -354 76 -297L53 -308Q24 -277 -17 -281Q-26 -252 -5 -230Q-34 -237 -37 -267Q-40 -241 -58 -221Z',grad(-60,-303,9,-244,green,dark),f,2.8)
                shape('M-52 -317Q-105 -376 -49 -371Q-12 -381 -8 -336Z',dark,f,2.7)
                L('M-60 -338L-19 -351 M-62 -344L-24 -356',red,4)
                strand('M-94 -330L17 -360',G,4);jewel(-94,-330,7,G)
                L('M-64 -304Q-42 -333 -10 -323 M-21 -294Q33 -293 43 -315',f,2.2)
                eye(28,-263,.91,'14aba9',1,-8,'almond')
                L('M45 -240L52 -242 M19 -244L23 -238 M25 -246L28 -243',red,2.4)
                jewel(-25,-252,6,G)
                if r:lotus(-53,-329,.63,red,6)
                if r>=2:charm(-59,-323,.78,red,12*q.sway)
                if r==3:
                    for j in range(3):blade(-11+j*15,-329,.56+j*.13,19*j-6,M,green,0)
                    jewel(-4,-335,12,G)
            with pivot(23,-201,9*q.s+17*q.p-26*q.h):
                shape('M7 -211Q53 -188 117 -201L146 -174Q138 -118 109 -84L110 -104L85 -76L94 -100Q18 -71 -20 -107L36 -121Q-64 -142 -71 -213Q-45 -233 7 -211Z',grad(-15,-208,36,-105,'4ab8ac',green,dark,'38ae9f'),f,2.9)
                shape('M92 -192Q124 -206 146 -173Q145 -135 119 -113Q94 -132 92 -192Z',dark,f,2.4)
                L('M84 -186Q87 -132 114 -107 M74 -185Q77 -131 105 -107',G,2.4)
                L('M-36 -183Q22 -125 67 -152L52 -133',green,4)
                palm(128,-179,.94,-8,pale)
                with tr(161,-215-q.k*4-q.flare*12,1+.22*q.flare,rot=-q.s*5):
                    for j in range(-1,2):
                        with tr(8*j,14,.83,rot=j*38):
                            shape('M0 4Q-22 -2 0 -32Q21 -10 0 4Z',grad(0,-27,0,3,'fff6c2',red),D,2.6)
                    flame(0,-10,1.45+.34*r,G,True)
                    if r>=1:
                        spangles(3,-22,34,33,6,G,q.s,7)
                        glow(0,-27,42,G,.48)
        for j in range(3+r):
            t=(j/(2+r))*.92*pi+.06+q.sway*.1
            fish(164*cos(t),-28-38*sin(t)+5*q.wave(j),.71+j*.1,13*cos(t)+q.s*14,red if j%2 else G)
        if r==3:
            for j in range(3):fish(-205+j*15,-122-j*37-q.s*13,1.57-j*.14,-71+q.arc*34,G if j%2 else red)
            spangles(-96,-155,144,174,11,G,q.k*.39,9)

def fist(x,y,k=1,angle=0,f=V):
    with tr(x,y,k,abs(k),angle):
        shape('M-17 -19Q7 -40 32 -22L41 10Q33 36 -1 28Q-24 21 -17 -19Z',grad(-2,-26,14,27,f,mix(f,D,.33)))
        L('M10 -21L16 7 M21 -20L27 0 M-12 4Q10 -5 18 12L6 23',D,2.6)

def straw_shoe(x,y,k=1,angle=0):
    with tr(x,y,k,abs(k),angle):
        shape('M-13 -70L13 -76 12 -22Q46 -23 46 5L-25 6Z',grad(0,-78,18,6,q.b,q.c))
        shape('M-29 -3Q-19 -19 1 -18L48 -16Q70 14 39 17L-20 13Z',grad(0,-13,2,16,'fff2a7','bb6c2e'))
        for j in range(7):ln(-22+12*j,-6,-15+12*j,9,q.c,2.8)
        strand('M-19 -27L15 -50 M-18 -48L14 -29',G,6)

@paints(6)
def mandrill():
    """Shanxiao's straw shoes, stone cairn and shaggy rust-red chin."""
    r=q.r;char='422036';russet='af4025';orange='ec8348'
    for s in SIDES:
        with tr(4+s*44,-69,1,rot=q.gait*28*s-9*q.h):
            straw_shoe(0,55-max(0,q.s*s)*14,1.04,s*4)
    with tr(0,-112-6*q.breath+q.p*9,rot=q.k*5+q.arc*6):
        with tr(-49,-47,rot=11*q.k+18*q.arc):
            shape('M25 21Q-15 -9 -54 21L-69 -6 -81 10 -88 -31Q-71 -88 -16 -62Z',grad(-65,-91,-56,-6,orange,russet,char))
            fist(-79,-36,-.91,11,'ef9368')
            for j in range(2+r):
                with tr(-87-j*7,-71-j*25,1-.105*j,rot=(-1)**j*11):
                    shape('M-41 -8L-21 -27 32 -22 45 2 16 14 -39 8Z',grad(-20,-24,7,14,'bdaca5','685e62',char))
                    L('M-31 -9L-18 -19 17 -15',G,2.5)
        shape('M-56 54Q-125 3 -69 -92L63 -71Q92 -10 67 52L41 42 28 61 7 49 -23 61 -39 41Z',grad(-55,-71,12,56,orange,russet,char))
        for j in range(4):
            leaf(-58+j*29,12,-39+j*29,47,15,'bd623a',4)
        with pivot(53,-51,16*q.k+24*q.p-41*q.h):
            shape('M1 -20Q62 -19 51 61L24 88Q-3 76 -9 5Z',grad(12,-18,28,72,orange,russet,char))
            strand('M14 47L53 37',G,10)
            fist(46,70,1.16,9,'dc8765')
            if r:charm(32,56,.72,Rb,q.s*16)
        with tr(18,-102,rot=-7*q.sway):
            for s in SIDES:
                with tr(0,0,s,1):
                    shape('M59 -66Q128 -83 139 -40Q134 14 79 8Z',grad(129,-49,77,4,orange,russet,char))
                    L('M89 -42Q117 -59 119 -32Q117 -16 99 -14',G,4)
                    if r>=2:jewel(108,0,10,G)
            d='M-85 14L-100 -46Q-71 -105 9 -82Q83 -96 95 -37L95 24 72 13 71 42 44 30 26 64 -1 40 -28 63 -44 32 -69 40 -65 14Z'
            shape(d,grad(9,-87,-7,51,orange,russet,char))
            shape('M-58 -26Q-55 -72 4 -54Q73 -74 68 -15Q62 31 4 30Q-59 26 -58 -26Z',grad(0,-47,0,30,'402635',char,'734d4d'))
            for s in SIDES:
                eye(6+s*35,-22,.89,'feed88',-s,9*s,'round')
                with tr(6,0,s,1):
                    P('M4 -17Q36 -76 85 -52L35 -47Z',V)
                    shape('M16 19L42 13 48 -10Q62 27 33 38Z',V,D,2.3)
            shape('M-8 -38Q7 -51 18 -37L29 4Q7 20 -14 3Z',grad(-8,-26,21,7,'ffa15a',Rb))
            L('M-6 23Q7 29 23 23',G,3.4)
            for j in range(2+r):
                blade(-17+16*j,-71,.43+.04*j,-29+j*21,'b9d586','287956',0)
            if r:
                strand('M-79 -37Q9 -76 89 -35',G,5)
                jewel(7,-56,10,'13c1aa')
            if r==3:
                for s in SIDES:
                    antler(61*s,-52,-.59*s,14*s,G)
                    charm(111*s,0,.84,Rb,q.k*18)

def foliage(x,y,k=1,angle=0,mood=0):
    with tr(x,y,k,rot=angle):
        d='M-81 7Q-99 -25 -59 -42Q-43 -78 -1 -66Q31 -82 47 -48Q106 -44 77 12Q52 33 29 21Q-2 54 -36 18Q-59 32 -81 7Z'
        shape(d,grad(-35,-62,6,35,'d2f090','5eaa63','176456'))
        with clip(d):
            for j in range(10):
                u=-78+17*j;v=4+sin(j)*16
                leaf(u,v,u+17,v-31,11,'a8de72' if j%2 else '3a9458',7)
        if mood:lotus(-24,-17,.56,'f17c73',5,19)

@paints(7)
def guide_tree():
    r=q.r;bark='8c5241';pine='195947';mint='b1e793';red='f4726e'
    for s in SIDES:
        with tr(41*s,-39,s,1,rot=q.gait*s*16):
            shape('M-28 -28L18 -31Q21 8 73 32L36 35 13 27 18 37 -34 36Q-15 28 -28 -28Z',grad(0,-16,0,34,bark,'563536'))
            L('M-8 17L9 25 M6 11L29 22',G,2)
    with tr(0,-134-6*q.breath,rot=2*q.k):
        for s in SIDES:
            with tr(55*s,-9,s,1):
                with pivot(0,0,14*q.wave(s)-17*q.h):
                    strand('M0 19Q81 3 96 -60M76 -16L65 -50',bark,16)
                    for j in range(2+r):
                        u=56+j*15;v=-43-13*(j%2)
                        leaf(u,v,u+29,v-42,25,mint,5)
                        if r>=1:lotus(u,v,.52,red,5,j*17)
                    if r>=2:charm(92,-40,.9,red,q.sway*12)
        with pivot(0,-31,q.s*5+11*q.arc):
            d='M-91 83Q-58 56 -70 9L-86 -70 -57 -111 66 -107 88 -72Q62 35 89 83Q20 111 -6 83Q-53 107 -91 83Z'
            shape(d,grad(-75,-124,51,55,'674434','d49966',bark))
            L('M-61 -29Q-58 69 -76 67 M59 -28Q53 31 71 67 M-9 32Q-3 69 -23 80','4c3835',4)
            for j in range(5):leaf(-48+j*21,16,-34+j*21,52,7,'f5c387',7)
            E(3,-19,55,44,grad(4,-63,-4,22,'a46341','f9dd93'),D,2.7)
            for s in SIDES:eye(7+30*s,-21,.79,pine,-s,-3,'round')
            L('M-4 -2Q9 7 22 -3',D,2.6)
            for j in range(6):
                blade(-64+22*j,32,.54,-111-j*23,mint,pine,0)
            jewel(5,40,14,red)
            if r:charm(5,55,.64,red,11*q.sway)
            with tr(0,-101,rot=-6*q.sway):
                foliage(-77,21,.92,-12,r>=1)
                foliage(80,12,1.01,18,r>=1)
                foliage(19,-29,1.34,-2,r>=2)
                if r>=1:
                    for j in range(2+r):
                        lotus(-116+j*47,-26+16*sin(j*3.6),.68,red,5,j*13)
                # Small nest and its chirping guide.
                with tr(-21,-110,rot=4*q.k+q.h*8):
                    for j in range(1+int(r>=2)):
                        with tr(32*j,-15*q.h,1-j*.2):
                            E(0,-4,20,25,'68c7d6',D,2.5)
                            O(9,-10,5,D);O(11,-12,2,V)
                            shape('M16 -8L34 -3 16 1Z',G,D,2.3)
                    shape('M-41 1Q0 11 58 3Q39 54 -23 32Z',grad(0,0,0,44,G,bark))
                    L('M-33 14L42 29 M-19 31L51 6',bark,4)
                if r==3:
                    for s in SIDES:
                        antler(72*s,-54,-.78*s,10*s,G,True)
                        lamp(137*s,-24,.88)
                    spangles(0,-24,149,104,13,V,q.arc*.27,12)

@paints(43)
def war_ape():
    """White-headed Zhu Yan advances on giant red fists."""
    r=q.r;red='de3b22';dark='75212b';pale='fff0d2';steel='28394a'
    for s in SIDES:
        with tr(68*s,-69,s,1,rot=q.gait*15*s):
            shape('M-42 -29L14 -48 34 22Q72 29 67 64L-23 64Z',grad(0,-23,13,55,dark,red))
            for j in range(3):E(14+j*22,51,14,17,red,D,2.6)
    with tr(0,-119-q.breath*8,rot=q.k*3):
        shape('M-104 -67Q-54 -111 60 -95L134 -60 109 36 37 66 -73 54 -113 -6Z',grad(0,-84,0,57,pale,'b09582','6f3c38'))
        L('M-65 -1L1 24 59 1 M-9 20L1 46 16 22',dark,6)
        if r:
            strand('M-69 39Q-4 65 81 36',steel,16)
            jewel(8,52,15,G)
        for s in SIDES:
            with tr(82*s,-57,s,1):
                with tr(rot=-14+q.gait*13*s-19*q.p-(67 if s==1 else 28)*q.h):
                    shape('M-26 11Q-4 -67 55 -42Q99 -14 86 31L101 49 84 68 92 94 23 111 -9 63Z',grad(13,-21,70,98,pale,'b29a8b','8e5344'))
                    if r:
                        shape('M-25 13Q-15 -77 60 -51Q97 -29 101 4L72 21 41 17 21 39Z',grad(11,-51,61,31,'6a7283',steel),G,3.8)
                        if r>=2:
                            for j in range(2+r):horn(14+18*j,-31+7*j,.51+.04*j,j*13,G,2)
                    strand('M8 84L93 64',steel,17)
                    for j in range(4):jewel(16+j*23,84-j*6,6,G)
                    fist(43,113,1.83,17,red)
                    if r==3:
                        blaze(83,67,.84+q.flare*.21,52+q.s*9)
                        charm(13,81,.83,red,15*q.sway)
        with tr(11,-67+q.p*18,rot=q.k*8+q.arc*14):
            for j in range(8+r):
                with tr(0,0,rot=33*j-92):
                    shape('M-41 -36L-49 -91 -22 -74 -19 -122 8 -97 34 -113 31 -55Z',grad(0,-110,20,-37,pale,'d2c4ac'))
            shape('M-78 -35Q-48 -84 0 -59Q47 -81 82 -32L70 32Q37 76 -28 53Q-84 39 -78 -35Z',grad(0,-53,0,47,dark,red,dark))
            for s in SIDES:
                eye(6+s*44,-18,1.09,G,-s,10*s,'fierce')
                with tr(6,0,s,1):
                    shape('M12 -28Q49 -71 93 -75L76 -51 102 -59Q63 -14 12 -28Z',pale)
                    shape('M38 39L63 1Q72 33 58 51Z',pale)
            shape('M-24 3L9 -12 40 4 33 14Q5 21 -23 14Z',dark)
            L('M-27 33Q6 24 38 32',D,4)
            if r>=2:
                strand('M-60 -46L11 -61 78 -51',steel,10)
                jewel(11,-61,13,G)
            if r==3:
                for j in range(3):blaze(-19+j*27,-66,.53+.08*(j%2),j*21-9)

def sword(x,y,k=1,angle=0,hue='85eccd'):
    with tr(x,y,k,rot=angle):
        strand('M-37 0L22 0','842d27',10)
        shape('M8 -12L191 -11 246 -1 189 12 8 9Z',grad(0,-13,0,13,'d2ffff',hue,'166672',V))
        L('M12 0L214 0',V,2.2)
        shape('M16 -36Q27 -21 26 0L20 35 5 19 7 -20Z',G)
        jewel(17,0,8,hue)
        charm(-36,0,.83,Rb,19*q.sway)

@paints(52)
def sword_ape():
    """A light-footed white gibbon about to draw a moonlit sword."""
    r=q.r;white='fff9df';fur='b1c5b3';pine='19504a';rust='ef5739'
    for s in SIDES:
        with tr(23*s,-96,1,rot=-s*14+q.gait*24*s+q.arc*9):
            d='M-27 -2Q-35 39 -15 66L-17 98Q11 117 43 95Q41 79 15 85L18 46 27 12Z'
            shape(d,grad(-22,8,26,88,white,fur,pine))
            strand('M-15 71L19 70',rust,8)
            L('M10 92L31 91',G,3)
    with tr(4,-129-8*q.breath-13*q.h,rot=q.k*2+6*q.arc):
        if r>=2:
            O(-82,-81,86,radial(-72,-133,117,V,'ffe798','eb944b'),D,3.1)
            O(-82,-81,77,None,V,2.4)
            for j in range(4):
                with tr(-124,-96+j*27,1,rot=8*j):
                    L('M-41 0L38 -4',pine,4)
                    for k in range(3):leaf(-37+20*k,-3,-22+k*20,-25,8,pine,3)
        with pivot(-54,-58,15*q.gait-22*q.arc):
            shape('M-30 -84Q-91 -25 -163 -109L-171 -84 -177 -108 -202 -95Q-179 -2 -42 -12Z',grad(-167,-101,-73,8,white,fur,pine))
            fist(-184,-95,-.86,-11,'f2d0a1')
            if r:charm(-165,-73,.94,rust,16*q.sway)
        shape('M-46 -92Q-99 -41 -47 26L-23 17 6 39 53 13Q45 -11 75 -69L33 -107Z',grad(-53,-75,19,36,white,fur,pine))
        strand('M-56 2Q3 14 59 -12',rust,12)
        if r>=1:
            silk(-24,6,1.02,-12+q.k*6,rust,G,1)
            charm(-36,6,.89,rust,18*q.sway)
        with pivot(0,-72,-6*q.s+11*q.arc):
            for s in SIDES:
                with tr(2,0,s,1):
                    E(60,-121,32,39,white,D,2.7)
                    E(62,-117,21,27,'c1815a',D,2.5)
            shape('M-62 -149Q-18 -203 44 -167Q87 -146 67 -87L88 -96Q70 -69 34 -62L42 -51 1 -59 -15 -48 -65 -71 -49 -77Q-98 -91 -62 -149Z',grad(-32,-165,19,-64,white,fur))
            shape('M-45 -123Q-36 -155 8 -134Q57 -151 61 -114Q67 -74 10 -68Q-54 -77 -45 -123Z',grad(-31,-146,25,-77,'f9d69e','f1bd8a'))
            for s in SIDES:eye(11+s*32,-115,.94,pine,-s,6*s,'almond')
            L('M7 -96L14 -93 20 -97 M-2 -85Q13 -77 28 -86',D,2.4)
            for j in range(2+r):
                blade(-19+14*j,-159,.53+.05*j,-37+j*13,white,fur,1)
            if r:
                strand('M-53 -129Q-1 -153 65 -128',rust,8)
                jewel(7,-143,11,G)
            if r==3:
                for s in SIDES:antler(49*s,-151,-s*.59,s*20,pine,True)
                charm(-58,-89,.64,rust,13*q.k)
        with pivot(30,-57,12*q.k+23*q.p-22*q.h):
            shape('M2 -74Q38 -98 67 -36Q85 -9 134 -9L124 26Q26 49 -14 -42Z',grad(73,-66,74,29,white,fur,pine))
            strand('M95 -18L88 32',rust,11)
            with tr(121,6,rot=-28+q.k*7-42*q.p+54*q.h):
                sword(0,0,.8+.08*r,0,'77ebd7')
                if r>=2:
                    L('M29 -16Q112 -34 199 -13 M32 14Q90 31 178 18',M,2.6)
                    spark(190,-13,14+q.flare*12,V)
                if r==3:spangles(109,-7,115,34,10,M,q.arc*.25,10)
            fist(119,0,.8,9,'f7ca98')
        if r==3:silk(-38,-57,.83,14+q.s*6,'21a08c',G,1)


@paints(21)
def dune_scout():
    """The forgotten footprints of caravan travellers become a veiled guide."""
    r=q.r;red='c33624';ivory='ffe2a1';black='2f1c39';sand='d8964d'
    with tr(0,-100-7*q.s,rot=q.k*3):
        for j in range(4):
            with tr(-11+16*sin(j+q.s),73-24*j,.72+.14*j,rot=8*(-1)**j):
                shape('M-89 13Q43 12 73 -22Q91 23 -76 36L-35 20Z',grad(0,-17,0,39,ivory,sand,'914332'))
                L('M-42 25Q26 18 57 1',V,2.6)
        with pivot(-7,-18,q.s*5+7*q.arc):
            silk(-4,-109,.83+.1*r,1+q.k*12,red,G,1)
            if r>=2:silk(8,-121,.89,-38+q.k*6,'d08b4c',V,2)
            shape('M-45 -137Q-59 -51 -112 5Q-53 30 11 12L61 22 99 -1Q70 -64 65 -136Z',grad(-100,-103,72,2,'7d3227',red,'7e2334',black))
            L('M-92 -1Q-23 12 23 -2L67 7 82 -4 M-27 -87L12 -48 49 -83',G,4)
            for j in range(5):
                with tr(-62+j*29,-18-3*(j%2),rot=-6*j):
                    shape('M-10 -4L0 -20 9 -2 0 6Z',gold,D,2.5)
            with tr(11,-161,rot=-4*q.k+q.arc*8):
                shape('M-73 -21Q-39 -101 44 -72Q115 -58 86 16Q76 70 11 70Q-68 68 -73 -21Z',grad(-59,-55,38,38,'733431',black))
                for s in SIDES:eye(10+s*40,-1,1.05,G,-s,6*s,'almond')
                d='M-76 -6Q-124 -69 -36 -94Q49 -123 89 -54L100 -13Q13 -32 -76 -6Z'
                shape(d,grad(-40,-96,5,-14,V,ivory,sand))
                L('M-83 -34Q8 -88 94 -40 M-72 -69Q-34 -43 22 -38L81 -59','af6438',4)
                shape('M-83 3Q-29 40 93 13Q78 120 5 95Q-16 114 -66 76Z',grad(-66,2,71,77,ivory,sand,'ad5231'))
                L('M-66 34Q10 58 72 27 M-57 47Q1 74 57 42',V,3.4)
                jewel(-30,-41,15,red)
                if r:
                    for j in range(1+r):blade(-45+j*13,-54,.47+.071*j,-32+21*j,red,black,0)
                    charm(-72,17,.94,red,15*q.sway)
                if r==3:
                    for j in range(6):jewel(-17+j*16,-33-11*sin(j*.67),5,G)
                    crown(28,-86,.82,12,red,.85,3)
            with pivot(69,-75,9*q.gait-22*q.h+11*q.p):
                strand('M46 -68Q78 -9 126 -47',sand,21)
                with tr(131,-44,rot=q.s*12-19*q.p+28*q.h):
                    strand('M0 120L0 -120',G,8)
                    O(0,-126,23,red,G,4)
                    spark(0,-126,14,V)
                    if r:
                        O(0,-126,39,None,G,5)
                        for j in range(6):
                            with tr(0,-126,rot=j*60+q.arc*32):jewel(0,-39,6,G)
                        if r>=2:
                            silk(0,-89,-.53,7+q.s*6,red,G,2)
                            charm(27,-112,.93,red,11*q.sway)
                    if r==3:spangles(0,-126,69,70,9,G,q.sway*.55,9)
                fist(128,-43,.62,4,black)
        for j in range(26):
            h=j*2.41+.38*q.sway
            O((132+4*(j%3))*cos(h),46*sin(h)+33,2+j%4,ivory if j%2 else sand)

@paints(27)
def rain_child():
    """A cloak of river pearls under a leaf umbrella."""
    r=q.r;dark='203265';water='64d5d3';azure='3162a0';pearl='dcffed'
    for j in range(2):
        E(3,-11+j*9,70+j*24+8*q.s,12+6*j,None,a(water,.8-j*.2),2)
    with tr(0,-85+5*q.s,rot=3*q.k):
        for s in SIDES:
            with tr(34*s,14,1,rot=-5*s+q.gait*23*s):
                shape('M-16 -44L13 -52 11 15Q47 26 33 46L-18 47Z',grad(0,-31,10,39,azure,dark))
                strand('M-21 32L26 27',pearl,7)
        with pivot(0,-38,q.k*4+9*q.arc):
            with tr(-91,-53,rot=-11+q.s*7+q.p*21-15*q.h):
                strand('M-5 17L73 -174',G,8)
                with tr(73,-173,rot=11+q.k*4):
                    shape('M-178 2Q-23 -90 164 -30Q76 36 -12 20Q-122 50 -178 2Z',grad(0,-45,2,34,'a9ef8b','209983','145a69'))
                    for j in range(6):
                        L([(j*57-145,5-4*j),(-9,-32)],M,2)
                    jewel(-2,-41,9,V)
                    if r:
                        lotus(-49,-49,.91,'fc9894',7,0,q.k*16)
                        for j in range(r+1):
                            drop(93+j*21,-7-j*7,7+2*j,water)
                    if r==3:
                        for s in SIDES:
                            with tr(126*s,-10,rot=9*q.sway):
                                for j in range(6):jewel(0,9*j,5.4,pearl)
                                drop(0,57,9,water)
            shape('M-58 -79Q-74 -15 -98 18Q-19 67 92 19L59 -72Z',grad(14,-84,-8,52,water,azure,dark))
            for j in range(8+r):
                with tr((j-(7+r)/2)*13,-54,rot=(4-j)*3+8*q.wave(j)):
                    for m in range(5+j%2):
                        jewel(0,14*m,6.6,pearl if m%2 else water)
                    drop(0,61+14*(j%2),6.4,pearl)
            with tr(11,-122,rot=q.s*7+q.arc*9):
                shape('M-72 29Q-116 -79 -21 -90Q78 -110 95 -5Q120 55 33 69Q-42 80 -72 29Z',grad(-31,-74,8,61,water,azure,dark))
                E(8,6,70,55,grad(-7,-42,14,57,pearl,'c0efe1',water),D,3)
                for s in SIDES:
                    eye(9+37*s,3,1.06,azure,-s,5*s,'round')
                    E(9+44*s,26,13,6,'fd9782')
                L('M0 32Q12 40 23 27',dark,3)
                for j in range(3+r):
                    with tr(-45+j*19,-54,.77,rot=11*j-21):drop(0,6,17,water)
                if r>=2:
                    for s in SIDES:
                        lotus(74*s,-23,.58,'ffa99c',5,22,q.k*9)
                        charm(83*s,-5,.71,water,9*q.sway)
            with pivot(51,-57,12*q.k+18*q.p-23*q.h):
                strand('M38 -49Q90 18 115 -38',azure,21)
                palm(118,-36,.66,-9,pearl)
                orb(136,-69,13+3*r+q.flare*11,water)
                if r>=2:spangles(136,-69,45,46,7,pearl,q.sway*.43,9)
            fist(-95,-40,.73,6,pearl)
            if r==3:
                for j in range(2):
                    fish(-91+j*37,13+q.s*12,1.2-j*.1,13*j,'fb9363')


def drum(x,y,k,angle=0):
    with tr(x,y,k,rot=angle):
        shape('M-47 -20L12 -38 44 14 -17 41Q-53 35 -47 -20Z',grad(-35,-9,-15,37,'e8442b','792634'))
        O(12,-6,41,'df4425',D,3);O(12,-6,34,'ffd78a',D,2.7)
        for j in range(10):
            with tr(12,-6,1,rot=j*36):O(0,-37,3,V)
        P('M5 -31L31 -26 14 -8 29 -8 2 19 10 0 -4 0Z',Rb)
        if q.flare>.24:O(13,-6,39+18*q.flare,None,a(G,.91),2.7)

@paints(30)
def thunder():
    """A muscular bird-headed Lei Gong beats the ring of thunder drums."""
    r=q.r;blue='2c5686';ink='18204b';gold='ffba48';scarlet='d33928'
    with tr(0,-162-8*q.s,rot=q.k*3):
        for s in SIDES:
            with tr(0,0,s,1):
                with tr(53,-38,1,rot=-3+24*q.sway):
                    for j in range(5+r):
                        with tr(0,0,1-j*.046,rot=13*j):
                            shape('M0 17Q23 -118 139 -177L121 -125 166 -132Q136 -55 69 -34L112 -47Q58 -3 0 17Z',grad(128,-166,14,-2,gold,blue,ink))
                            leaf(0,13,140,-142,6,G,3)
                with tr(30,62,1,rot=-10-13*q.gait*s):
                    strand('M-4 -24L18 15 7 62',G,14)
                    for j in range(3):
                        strand([(7,58),(j*28-9,71),(j*28-7,83)],gold,6)
        with tr(0,-10+8*q.p,rot=5*q.arc):
            shape('M-106 -28Q-105 -104 4 -74Q115 -102 119 -22L67 37 28 99 -48 78 -70 33Z',grad(-97,-41,41,77,'739ec4',blue,ink))
            L('M-76 -29L-39 3 3 -6 51 3 89 -31 M3 -6L2 46',G,4)
            for s in SIDES:
                with tr(81*s,-39,s,1):
                    with tr(rot=9*s*q.k-20*q.p+45*q.h):
                        shape('M-16 -11Q25 -72 74 -23L90 -40 106 7Q90 55 36 49Z',grad(31,-49,68,43,'839eb6',blue,ink))
                        strand('M63 -17L79 27',gold,10)
                        with tr(90,-10,rot=19*q.h):
                            strand('M-4 38L-21 -91',gold,11)
                            shape('M-68 -126L20 -136 43 -79 -60 -71Z',grad(-43,-120,-40,-73,gold,scarlet,ink))
                            L('M-55 -120L-50 -78 M8 -129L23 -83',G,5.3)
                            jewel(-15,-104,14,gold)
                            fist(0,0,1.01,6,'658ebd')
            with tr(0,-108,rot=7*q.k+13*q.arc):
                for j in range(4+r):blade(-55+j*18,-24,.63+j*.04,-44+j*13,gold if j%2 else '7fdcff',blue,2)
                shape('M-87 -21Q-75 -75 -4 -62Q53 -72 82 -27L68 25 23 51 6 39 -6 58 -24 44 -50 51 -69 21 -86 17Z',grad(-23,-61,16,34,blue,ink))
                for s in SIDES:
                    eye(4+44*s,-5,1.25,gold,-s,14*s,'fierce')
                    with tr(0,0,s,1):
                        P('M8 -12L36 -44 84 -55 50 -24Z',G)
                        if r:charm(77,12,.78,gold,11*q.k)
                shape('M-19 10L4 -11Q47 -4 42 54Q26 37 3 41Z',grad(-11,6,23,51,V,gold,'c55c2a'))
                if r>=2:
                    for s in SIDES:horn(52*s,-44,.68*s,23*s,G,2)
                if r==3:crown(1,-65,1.01,1,scarlet,1.07,3)
        for j in range(3+r):
            u=(j-(2+r)/2)
            drum(80*u,64-16*u*u+q.wave(j)*6,1.09-.071*abs(u),u*15)
            if r==3 and q.flare:
                with tr(80*u,64-16*u*u,1,rot=21*u):
                    shape('M0 28L17 6 12 44 36 36 4 96 11 63 -8 77Z',G,V,2)

@paints(31)
def paper_cut():
    """A jointed paper apprentice with open-cut sleeves and a folding headpiece."""
    r=q.r;paper='fff1bb';red='dc3225';rust='8d2527'
    for s in SIDES:
        with tr(s*34,-66,s,1,rot=-11*s+24*q.gait*s):
            shape('M-14 -14L16 -14 18 37 57 33 45 60 -21 62Z',paper,rust,3)
            P('M-20 45L50 38 45 60 -21 62Z',red)
            L('M-16 21L12 21 M-16 14L12 14',red,4)
    with tr(0,-130+8*q.s,rot=q.k*7+q.arc*6):
        for s in SIDES:
            with tr(35*s,-34,s,1):
                with tr(rot=-12+q.gait*28*s-33*q.h+21*q.p):
                    shape('M-8 -21L64 -20 69 -29 105 -27 110 -50 126 -42 130 -2 101 7 114 29 43 22 -6 37Z',paper,rust,3.4)
                    shape('M-13 -23L73 -37 102 42 34 28 7 18Z',red,rust,3.3)
                    P('M13 -6L32 -18 49 3 32 15Z M51 -21L69 -23 73 21 61 22Z',paper)
                    if r>=2:
                        with tr(115,-18,.63,rot=q.s*16):
                            shape('M0 0L41 -52 79 -21 57 -4 71 35Z',red,rust)
                            P('M23 -8L46 -35 59 -20 43 -19 41 -2Z',paper)
                            if r==3:
                                for j in range(2):silk(53,8,-.59,j*21+q.k*9,red,G,2)
        shape('M-53 -64L44 -64 60 -4 93 68 -1 49 -78 62 -56 -3Z',red,rust)
        P('M-45 -54L9 -24 40 -46 42 -29 -6 17 -20 17 1 -11 -43 -38Z',paper)
        L('M-53 8L51 8 M-61 48L8 34 73 49',G,6)
        for j in range(-2,3):O(23*j,24,6,paper)
        with tr(0,-112,1,rot=8*q.sway):
            if r:
                for s in SIDES:
                    with tr(0,0,s,1):
                        shape('M44 -37L107 -83 105 -49 137 -22 86 -19 105 11 62 8Z',red,rust)
                        P('M69 -32L94 -59 86 -29 108 -25 72 -22Z',paper)
                        if r>=2:charm(94,0,.71,red,12*q.sway)
            shape('M-73 -52L-33 -84 53 -71 81 -37 70 19 44 46 -21 51 -69 24Z',paper,rust,3.3)
            P('M-73 -52L-33 -84 53 -71 81 -37 36 -52 19 -39 -8 -58 -39 -37Z',red)
            for s in SIDES:
                with tr(s*38,-9,1,rot=9*s):
                    E(0,0,10,18*q.eyes,D);O(3,-6,4,V);O(5*s,23,11,red)
            P('M-15 11L25 11 9 30 -2 30Z',red)
            jewel(2,-30,8,red)
            if r>=1:
                for j in range(1+r):
                    with tr(22*(j-r/2),-63,1,rot=(j-r/2)*26+q.k*5):
                        shape('M0 8L-16 -21 0 -61 14 -24Z',red,rust,2.6)
                        P('M0 -6L-7 -22 0 -42 6 -23Z',paper)
            if r==3:lotus(0,-64,.72,G,8,5,q.k*12)

@paints(32)
def painted_face():
    """A furled painting weaving masks in front of its own ink-black reflection."""
    r=q.r;purple='5d2349';rose='d14b73';jade='43d0aa';paper='ffe8ce'
    def mask(x,y,k=1,angle=0,f=paper):
        with tr(x,y,k,rot=angle):
            d='M-38 -13L-41 -69 -13 -44Q0 -51 18 -41L51 -77 42 -16Q34 22 0 37Q-35 18 -38 -13Z'
            shape(d,grad(-30,-47,33,26,V,f,'d5796b'))
            for s in SIDES:
                with tr(0,0,s,1):
                    shape('M9 -8L36 -23Q22 4 9 -8Z',purple,D,1.8)
                    L('M3 -19L25 -36 M16 8L32 -3 M12 13L24 7',Rb,3.5)
            P('M-6 12L6 12 0 22Z',D)
            jewel(0,-29,6,jade)
    with tr(0,-107-q.s*7,rot=q.k*4):
        for j in range(2+r):
            with tr(-3,27,1,rot=-14+17*j+7*q.wave(j)):
                d='M-7 -62C-77 -47 -124 38 -183 -12Q-160 36 -117 22Q-183 45 -201 27Q-111 115 4 12Z'
                shape(d,grad(-199,-13,-5,42,rose,purple,D))
                L('M-178 41Q-97 72 -45 0',G,2.4)
        if r:
            for j in range(r):mask(-133-j*11,-65-j*79+7*q.wave(j),.78,10-21*j,jade if j%2 else paper)
        with pivot(0,-35,-7*q.k+q.arc*11):
            shape('M-57 -93Q-27 22 -65 69Q-17 111 70 70Q13 41 75 -95Z',grad(-51,-78,33,66,rose,purple,D))
            L('M-41 -70L17 -34 64 -73 M18 -35L-16 1 M-29 55Q4 78 45 49',G,4)
            if r>=1:charm(-8,9,.97,jade,12*q.sway)
            with tr(6,-145,rot=7*q.k+q.arc*7):
                shape('M-53 77Q-108 48 -84 -11Q-83 -103 -9 -84Q73 -110 95 -14Q96 19 74 69L59 48Q32 79 21 71L29 52Q-15 75 -53 77Z',grad(-47,-82,55,67,purple,D,'201627'))
                eye(37,-3,1.1,jade,-1,1,'almond')
                L('M6 26Q32 39 52 19',rose,3.4)
                for j in range(4):leaf(-32+j*11,-84,-67+j*39,-131-8*(j%2),12,G,8)
                lotus(-60,-64,.74,rose,7)
                mask(-16+q.h*33,-2,1.31,8*q.sway-13)
                if r>=2:
                    for j in range(2+r):lotus(-46+j*23,-81+sin(j*1.3)*12,.57,jade if j%2 else rose,6,19,q.k*8)
                if r==3:
                    antler(-38,-80,.71,-16,G,True)
                    antler(34,-79,-.66,17,G,True)
            with pivot(46,-67,12*q.k-30*q.h+17*q.p):
                shape('M39 -78Q79 -46 118 -72Q154 -34 126 33Q33 44 15 -29Z',grad(17,-68,75,21,rose,purple,D))
                L('M96 -60L115 20 78 21 M108 -69L130 -11',G,3)
                with tr(131,-67,rot=q.k*13+38*q.arc):
                    strand('M-5 61L15 -95','ba6739',11)
                    shape('M4 -86Q-17 -112 28 -157Q15 -133 27 -114L21 -88Z',grad(9,-144,21,-88,D,rose,paper))
                    if r>=2:
                        charm(19,-96,.75,jade,7*q.sway)
                        if q.flare:spangles(21,-136,42,39,7,jade,q.sway*.31,8)
                palm(111,-57,.72,-16,paper)


def chain(x,y,k=1,angle=0,links=9):
    with tr(x,y,k,rot=angle):
        for j in range(links):
            with tr(rot=4+q.s*2):
                E(0,0,9 if j%2==0 else 5,14,None,D,8)
                E(0,0,9 if j%2==0 else 5,14,None,'c0ddea',4)
            c.translate(3.1*sin(j*.63+q.k),20)
            c.rotate(-5-q.flare*1.7)
        shape('M-13 -14Q-49 16 -12 51Q30 67 41 -6Q8 31 3 12L7 -9Z',grad(-29,4,36,44,'deeaf3','66859a',q.c))
        jewel(-4,-2,8,q.f)

@paints(34)
def impermanence():
    """A two-toned guide in a high court hat with a ring of keys and chains."""
    r=q.r;black='182337';white='f2e6cc';teal='56dec7';grey='536483'
    with tr(0,-97+6*q.s,rot=q.k*3):
        if r:
            silk(7,-101,.92,-11+q.k*9,grey,V,1)
            if r>=2:silk(32,-131,-.79,9+q.k*8,white,teal,1)
        with pivot(0,-12,9*q.s+q.arc*8):
            d='M-57 -114Q-94 -36 -111 45L-64 35 -55 65 -28 49 -6 77Q11 68 27 42L61 60 66 38 94 41Q43 -48 68 -103Z'
            shape(d,grad(-52,-73,73,3,black,grey))
            with clip(d):
                P('M-10 -101Q24 -30 -23 95L114 73 78 -109Z',white)
                L('M-73 -94L0 -52 76 -102 M2 -49L-59 56 M-102 18L-78 11 -58 39 -12 23 25 17 74 23',G,4)
            strand('M-77 -12L73 -27',Rb,10)
            jewel(-1,-19,13,teal)
            if r>=2:
                for j in range(3):charm(-28+j*27,-13,.72,teal,9*q.sway)
        with tr(4,-141,rot=q.k*5-7*q.arc):
            d='M-73 -31Q-28 -93 56 -53Q106 -15 75 20L57 53 15 65Q-78 67 -73 -31Z'
            shape(d,grad(-8,-64,8,53,'c6d4d6',white))
            with clip(d):
                P('M8 -67Q28 1 1 71L100 52 97 -71Z',black)
            eye(-27,0,1.03,teal,1,3,'almond')
            with tr(48,0,-1,1):
                shape('M-23 -11Q-2 -11 24 1Q-12 25 -23 -11Z',teal,V,2.4)
                E(-2,2,5,8*q.eyes,black)
            L('M-12 31Q2 42 27 28',Rb,3.5)
            shape('M-55 -42L-42 -149 46 -157 64 -47Z',grad(-56,-53,55,-68,black,grey,black))
            shape('M-13 -51L-22 -145 26 -148 32 -56Z',white)
            T(5,-107,'引',32,D,'ma','m');T(6,-76,'渡',32,D,'ma','m')
            shape('M-95 -48L89 -61 83 -34 -94 -24Z',black,G,3)
            jewel(4,-41,12,teal)
            if r:
                for s in SIDES:
                    charm(83*s,-42,.93,teal,11*q.sway)
                    if r>=2:blade(34*s,-133,.68*s,24*s,white,black,2)
            if r==3:
                crown(0,-154,.92,-3,teal,1,5)
                for j in range(5):jewel(-34+j*16,-140,4,G)
        with pivot(-49,-77,12*q.gait):
            shape('M-25 -81L-107 -111 -155 -74 -137 -9 -87 -10Z',grad(-131,-86,-82,-15,grey,black))
            L('M-116 -93L-110 -21 M-127 -91L-122 -18',G,3)
            lamp(-153,-58,1.4+.12*r)
            if r>=2:
                flame(-151,-92,1.34+q.flare,teal)
                spangles(-149,-43,42,54,7,teal,.24*q.sway,8)
        with pivot(63,-66,8*q.k+21*q.p-28*q.h):
            shape('M35 -101Q112 -106 124 -71L124 -4Q54 -9 35 -61Z',grad(52,-100,69,-8,white,'b8c6d7'))
            L('M96 -82L92 -14 M106 -86L106 -10',black,4)
            with tr(132,-69,rot=11*q.sway-37*q.h):
                chain(0,0,.89,3,5+r)
                if r==3:chain(-3,0,.65,-19,7)
            fist(124,-68,.83,0,black)

@paints(35)
def gate_keeper():
    """A squat, armoured, three-eyed marine sentinel with a hinged trident."""
    r=q.r;navy='232549';blue='2670a8';coral='f5672d';teal='3db5c2'
    for s in SIDES:
        with tr(59*s,-69,s,1,rot=q.gait*17*s):
            shape('M-34 -24L22 -36 29 25 58 46 58 61 -43 61Z',grad(3,-26,24,43,blue,navy))
            strand('M-30 30L39 25',G,8)
            for j in range(3):shape([(-8+j*20,61),(3+j*20,41),(14+j*20,61)],V)
    with tr(0,-131-q.breath*6,rot=q.k*2+7*q.arc):
        if r:
            silk(-77,-54,.77,-22+q.k*9,coral,G,2)
            if r==3:silk(-68,-71,.83,2+q.s*8,teal,G,1)
        shape('M-99 -46Q-111 -114 0 -86Q101 -116 115 -25L64 42 84 81 4 65 -77 82 -61 41Z',grad(-54,-65,87,62,blue,navy))
        for j in range(3):
            with tr(4,-39+j*18,1-j*.07):
                shape('M-73 -12L1 6 76 -10 57 12 7 23 -61 9Z',grad(0,-12,0,24,teal,navy),G,2.8)
        strand('M-66 48L73 47',coral,12)
        jewel(10,45,18,G)
        if r:charm(1,49,.73,coral,8*q.s)
        for s in SIDES:
            with tr(78*s,-42,s,1):
                with tr(rot=10*q.gait*s-13*q.arc):
                    shape('M-13 -26L53 -42 71 37 40 68 -7 40Z',grad(31,-29,55,41,blue,navy))
                    if r>=2:
                        for j in range(3):horn(19+j*18,-31+j*6,.53+j*.03,19*j,G,2)
                    shape('M-29 -19L0 -46 64 -27 80 15 12 -3 -11 34Z',teal,G,3.4)
                    if s<0:fist(43,68,1.04,-8,blue)
                    else:
                        with tr(57,28,rot=6*q.k-22*q.p+42*q.h):
                            strand('M0 115L18 -190',G,11)
                            with tr(18,-189):
                                for j in range(-1,2):
                                    with tr(30*j,0,1-.38*abs(j),rot=j*12):
                                        shape('M-12 4L-23 -32 -11 -27 0 -95 16 -29 23 -33 11 3Z',grad(-16,-21,14,-10,V,teal,navy))
                                strand('M-39 0Q0 25 41 0',G,8)
                                jewel(0,7,14,coral)
                                if r:
                                    charm(-22,6,.93,coral,17*q.s)
                                    if r==3:
                                        orb(0,-80,11+9*q.flare,teal)
                                        spangles(0,-65,56,58,9,M,q.arc*.4,11)
                        fist(57,28,.94,-14,blue)
        with tr(1,-126,rot=q.k*6+q.arc*9):
            for s in SIDES:
                with tr(0,0,s,1):
                    horn(67,-39,.91,29,G,1)
                    for j in range(3):blade(61,-14+j*10,.48+j*.089,74+j*18,coral,blue,2)
            for j in range(3+r):blaze(-33+j*16,-42,.55+.06*j,-24+j*11)
            shape('M-81 -21Q-55 -92 -4 -66Q65 -83 92 -18L71 32Q28 77 -38 48Q-80 41 -81 -21Z',grad(-41,-53,26,49,teal,blue,navy))
            for s in SIDES:
                eye(3+s*39,-4,1.11,G,-s,9*s,'fierce')
                with tr(0,0,s,1):
                    L('M14 -23L52 -46 85 -38 M50 16L77 9',G,4)
                    shape('M25 33L38 8 49 37Z',V)
            with tr(5,-42,rot=90):eye(0,0,.68,coral,1,0,'almond')
            L('M-24 30L1 24 29 32',V,4)
            if r:drop(3,57,8,coral)
            if r==3:crown(9,-74,.93,0,teal,1.04,5)


def snowstar(x,y,k=1,angle=0):
    with tr(x,y,k,rot=angle):
        for j in range(6):
            with tr(rot=j*60):
                L('M0 0L0 -44 M-11 -38L0 -23 11 -38','8ad8fd',6)
                L('M0 0L0 -44 M-11 -38L0 -23 11 -38',V,2.5)
        jewel(0,0,8,'6fcfff')

@paints(37)
def snow_maiden():
    """A frost dancer in a pleated dress with a crystal fan."""
    r=q.r;dark='4a5c99';ice='99d8ff';white='f6ffff';blue='408acd'
    with tr(-5,-92-q.s*10,rot=q.k*3):
        with pivot(-12,-121,-5*q.sway):
            d='M-18 -211Q-101 -221 -133 -89Q-177 -7 -228 -40Q-216 12 -122 -16L-170 19Q-95 41 -52 3L-53 21 13 -18Z'
            shape(d,grad(-48,-179,-142,18,white,ice,dark))
            L('M-62 -158Q-129 -33 -186 -34 M-104 2Q-37 -58 -44 -113',V,3.1)
            if r:
                for j in range(2+r):snowstar(-113-21*j,-54+16*sin(j),.33+.045*j,j*19+q.k*14)
        with pivot(0,-68,-6*q.k+q.arc*11):
            for j in range(-3,4):
                with tr(0,-35,1,rot=j*16+q.wave(j)*4):
                    shape('M-13 -36Q-44 16 -24 66L0 113 31 65 16 -30Z',grad(-5,-13,13,112,dark,blue,ice,white))
                    L('M-21 49L0 72 18 56 M-17 62L0 84 19 64',V,2.5)
            with pivot(-31,-81,7*q.k-9*q.h):
                shape('M-18 -107Q-52 -83 -119 -101Q-143 -19 -91 19Q-19 -22 4 -57Z',grad(-42,-67,-123,7,blue,ice,white))
                palm(-122,-89,-.73,19,white)
                if r>=2:snowstar(-160,-133,.62+q.flare*.31,25*q.sway)
            shape('M-43 -118L54 -119 52 -34 66 7Q4 24 -55 2L-38 -36Z',grad(-37,-97,29,7,blue,dark,ice))
            L('M-40 -103L15 -62 45 -98 M17 -65L-17 -32',V,8)
            strand('M-39 -31Q0 -18 58 -35',G,11)
            jewel(10,-27,13,ice)
            if r:charm(8,-12,.86,ice,13*q.sway)
            with tr(7,-159,rot=5*q.k+7*q.arc):
                shape('M-79 -33Q-76 -98 -6 -91Q66 -102 87 -21Q110 33 65 79L4 69 -72 72Z',grad(-27,-86,14,63,white,ice,dark))
                E(9,-6,66,61,grad(0,-61,13,51,'efd4ce','fff8e7'),D,2.7)
                for s in SIDES:
                    eye(14+s*35,4,.92,blue,-s,-5*s,'almond' if q.p<.5 else 'closed')
                    E(13+s*41,21,12,5,'f1b8b4')
                L('M6 31Q15 37 24 31','c57072',2.7)
                shape('M-73 48Q-93 -49 -61 -66Q-7 -126 72 -58Q94 -28 79 21Q41 -3 32 -48Q25 -24 -5 -18L9 -39Q-34 -27 -39 -17L-40 9 -59 -7Z',grad(-43,-83,12,0,white,'dff6ff',ice))
                drop(14,-18,7,blue)
                snowstar(-64,-21,.64,9*q.s)
                if r:
                    for j in range(2+r):
                        blade(-43+21*j,-67,.5+.11*(j%2),j*16-23,ice,dark,2)
                    drop(-68,26,10,ice)
                if r>=2:
                    for s in SIDES:
                        antler(52*s,-43,-s*(.42+.06*r),20*s,ice)
                        snowstar(63*s,-39,.49,6)
            with pivot(37,-89,12*q.k+21*q.p-27*q.h):
                shape('M29 -89Q68 -65 99 -87Q153 -25 105 41Q16 23 14 -15L39 -26Z',grad(31,-48,127,19,dark,blue,ice,white))
                L('M89 -74Q125 -25 105 22',V,5)
                palm(106,-74,.77,-7,white)
                with tr(132,-78,rot=18*q.arc+9*q.s):
                    for j in range(4+r):
                        h=j-(3+r)/2
                        with tr(rot=h*(17+6*q.h-6*q.p)+19):
                            shape('M-3 4L-27 -89 0 -120 21 -86 8 1Z',grad(-7,-117,8,-5,V,ice,blue))
                            leaf(0,0,0,-103,4,V,4)
                            if r>=2:drop(0,-88,6,blue)
                    jewel(0,0,11,G)
                    if r==3:snowstar(51,-81,.93+q.flare*.18,q.arc*56)
        if r==3:
            for j in range(5):
                u=1.13*j+q.s*.14
                snowstar(176*cos(u),-82+157*sin(u),.49+.07*(j%2),q.sway*26+j*14)

@paints(56)
def master_of_winds():
    """A bearded traveller opens a wind sack, caught on the verge of losing his hat."""
    r=q.r;pine='166254';leafgreen='85c46c';cream='ffdfa0';jade='6cf9ca'
    with tr(0,-114-10*q.s,rot=q.k*3-3*q.arc):
        for j in range(2+r):
            with tr(-34+j*25,51+j*8,1-.06*j,rot=q.k*3):
                d='M-134 11C-199 -8 -195 -64 -147 -59Q-118 -57 -130 -34Q-143 -22 -153 -39Q-170 -11 -106 -21Q-77 -87 -17 -41Q42 -91 87 -35Q153 -44 158 -9Q162 28 8 27Q-84 48 -134 11Z'
                shape(d,grad(0,-47,0,35,V,'bde7b5','#3b9b91'))
                curl(-5,6,1.1,-24,pine,3)
        with pivot(-43,-82,-13*q.p+q.h*9+q.s*6):
            d='M-51 -22Q-191 35 -210 -64Q-243 -163 -160 -196Q-110 -221 -73 -164L-37 -111Z'
            shape(d,grad(-173,-194,-112,-14,'c8ea78','47926d',pine))
            L('M-175 -174Q-225 -109 -166 -52Q-136 -25 -115 -65Q-101 -104 -141 -103Q-174 -108 -161 -77Q-151 -63 -143 -80',G,5)
            if r:charm(-171,-72,.89,'ef6c35',17*q.sway)
            with tr(-143,-173,rot=9*q.k-8*q.h):
                shape('M-19 14L-76 -20 -39 -37 -9 -34 13 -57 49 -39 15 14Z',grad(-41,-36,14,7,G,leafgreen,pine))
                strand('M-35 -2L27 6','d7592f',10)
                if r>=2:
                    silk(-25,0,.73,4+q.s*8,'ef7636',G,2)
                    if r==3:
                        for j in range(3):blade(-34+j*22,-22,.77,j*29-40,jade,pine,0)
        with pivot(-4,-22,q.k*4+11*q.arc):
            for s in SIDES:
                with tr(46*s,4,s,1,rot=q.gait*14*s):
                    shape('M-30 -13L26 0 38 15Q85 13 58 38L-23 41Z',grad(6,6,22,43,'c25e34',D))
                    L('M-20 28L53 25',G,4)
            shape('M-83 -121Q-154 -62 -86 8L-44 36Q87 48 93 -3Q112 -83 41 -126Z',grad(-81,-115,65,25,leafgreen,pine,D))
            L('M-71 -73Q1 -34 62 -89 M-99 -17Q-36 24 75 -4',G,6)
            if r:charm(-27,-8,.93,'ff9144',14*q.sway)
            with tr(-2,-144,rot=6*q.k+8*q.arc):
                shape('M-74 -55Q-91 3 -63 41Q-45 64 0 47Q46 66 85 17Q108 -48 36 -66Z',grad(-59,-24,37,44,'d48449',cream))
                for s in SIDES:
                    with tr(0,0,s,1):
                        eye(36,-4,.92,pine,-1,9,'closed' if q.h<.4 else 'round')
                        shape('M14 -20Q47 -49 87 -35Q56 -14 14 -20Z',V,D,2.4)
                        E(56,13,18,8,'de815a')
                with pivot(-19,25,19*q.sway):
                    d='M31 17Q11 56 -46 52Q-101 46 -186 107Q-103 96 -66 108L-85 126Q33 108 58 48Z'
                    shape(d,grad(-37,26,-91,123,V,'e1efb4','75afa7'))
                    L('M-10 56Q-48 96 -117 95 M-22 82L-71 87',V,3.8)
                for s in SIDES:
                    with tr(13,18,s,1,rot=9*q.s):
                        shape('M0 0Q20 -14 74 8L61 13 97 28Q40 37 0 0Z',V)
                E(13,11,21,14,'faac70',D,2.6)
                with tr(9,-60-27*q.h,rot=q.s*8-19*q.h):
                    shape('M-135 10Q-81 -24 -17 -86Q22 -109 55 -52L129 3Q4 -23 -135 10Z',grad(0,-78,0,14,cream,G,'ba6b34'))
                    for j in range(-3,4):L([(2,-80),(31*j,-10)],'9a5e34',2.6)
                    strand('M-123 8Q0 -21 125 1',pine,9)
                    if r:
                        for j in range(2+r):blade(-24+18*j,-73,.66+j*.055,-38+j*17,leafgreen,pine,0)
                        jewel(1,-75,12,'e44c2b')
                    if r>=2:charm(103,0,.94,'e44c2b',11*q.sway)
                    if r==3:crown(3,-84,1.02,-4,jade,1,5)
            with pivot(82,-65,8*q.k+17*q.p-23*q.h):
                shape('M59 -82Q112 -39 131 -66L159 1Q54 37 29 -5Z',grad(42,-72,143,-5,pine,leafgreen))
                L('M116 -52L134 9 M127 -54L145 2',G,4)
                with tr(140,-43,rot=9*q.k+13*q.h):
                    strand('M-73 -28L1 -41 56 -12',pine,38)
                    strand('M39 -30L28 4','e1592e',8)
                    shape('M49 -24L76 -46Q113 -21 86 16L50 -2Z',grad(64,-39,58,12,leafgreen,pine))
                    E(80,-14,16,31,pine,G,4)
                    if q.flare or r>=1:
                        for j in range(1+r):
                            with tr(94,-10+j*8,.53+.29*q.flare,rot=-37+j*24):
                                L('M0 0Q138 15 92 -32Q69 -47 58 -29Q56 -11 76 -17',jade,5)
                                leaf(49,-21,98,-53,15,leafgreen,3)
                fist(138,-42,.72,-6,cream)

