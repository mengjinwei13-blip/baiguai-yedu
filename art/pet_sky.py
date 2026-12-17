from pet_brush import *

def claw(x,y,k=1,a0=0,bend=0):
    with tr(x,y,k,abs(k),rot=a0):
        strand([(0,0),(-10+bend,31),(6,69)],G,6)
        for j,ex in enumerate((-18,19,37)):
            strand([(5,68),(ex,71-j*3),(ex+3,78-j*2)],G,4.2)

def quill(x,y,mag,angle,kind=0,length=1,f=None):
    f=f or q.f
    with tr(x,y,mag*length,mag,rot=angle):
        d=['M-5 -24Q-48 13 -149 0 Q-226 -16 -228 -69 Q-198 -46 -180 -54 Q-77 -95 -5 -24Z',
           'M0 0C-79 -12 -75 56 -167 36Q-194 31 -234 -15Q-181 13 -147 -14Q-63 -77 0 0Z',
           'M2 -8Q-104 14 -245 -32L-216 -42 -248 -65Q-76 -60 2 -8Z'][kind]
        shape(d,grad(-210,-29,-34,-19,f,q.b,q.c),D,2.6)
        with clip(d):
            if kind==0:
                E(-179,-39,21,14,q.c,G,3);E(-179,-39,12,9,q.a);spark(-179,-39,9,V)
                leaf(-154,-40,-28,-14,4,V,-16)
            elif kind==1:
                L('M-230 -13Q-173 22 -141 0Q-76 -46 -3 -3',G,3)
                curl(-139,10,.87,33,q.c,3)
            else:
                L('M-234 -45L-10 -8',V,3)
                for k in range(4):leaf(-116-k*28,-35,-116-k*28,-8,10,G,4)
def beak(x,y,k=1,a0=0,f=G,shape_id=0):
    with tr(x,y,k,abs(k),a0):
        d=['M-13 -2Q34 -21 67 -3L-6 13Z','M-14 -8Q59 -23 62 37Q48 13 1 12Z','M-3 -6L125 15 -6 14Z'][shape_id]
        with pivot(0,10,18*q.h):
            shape('M-4 5L52 5 25 19 -3 18Z',mix(f,'824134',.4),D,2.3)
        shape(d,grad(0,-12,0,21,V,f),D,2.6)
        E(9,-2,3.4,1.8,D)
        
@paints(9,53)
def courier():
    r=q.r;messenger=q.id==9
    with tr(0,-48-q.s*6,rot=q.k*5-q.arc*11):
        if messenger:
            for j in range(2+r):
                quill(-64,-70,.92-j*.05,-13+j*12+q.wave(.76*j)*7,2,1-.05*j,q.a if j%2==0 else q.f)
            wing(32,-94,-.63,13-26*q.sway,q.a,q.b,4,1)
            d='M-144 -75C-28 -101 -8 -147 43 -153Q127 -170 116 -101Q89 17 -88 -41Z'
            shape(d,grad(-30,-131,2,-31,q.c,q.a,V))
            with clip(d):
                P('M-105 -35Q46 -73 42 -119L148 -143 111 -6Z',V)
                for j in range(3):leaf(68,-95,13-j*11,-68+j*17,12,q.f,-13)
            with pivot(55,-91,10*q.arc+4*q.k):
                shape('M-9 -185Q30 -176 58 -203Q128 -253 148 -157Q139 -91 42 -102L17 -82 23 -108 -24 -93 1 -116 -27 -106 11 -149Z',grad(51,-197,82,-95,q.a,q.b,q.c))
                for j in range(2+r):
                    blade(54+j*12,-176,.47+j*.06,-41+j*12,q.f,q.c,1)
                eye(100,-156,1.14,q.f,1,-6,'round')
                beak(140,-140,.74,-4,G)
                silk(20,-114,.86,6*q.s,Rb,G,2)
                jewel(54,-113,10,q.f)
                if r>=1:
                    for j in range(3):jewel(62+j*15,-173-12*sin(j),5,G)
                    if r>=2:crown(83,-199,.73,4,'5cf1c1',.93,5 if r==3 else 3)
                with tr(173,-134,.69,rot=q.k*11-4):
                    strand('M0 0L-12 36',Rb,3)
                    shape('M-49 22L39 34 28 76 -57 66Z',V,q.c,2.8)
                    L('M-47 26L-11 55 35 35',q.c,2.7);jewel(-9,53,8,Rb)
                    if r>=3:charm(-9,70,.76,Rb,q.s*11)
            wing(-18,-74,.94+.085*r,18+24*q.sway,q.a,q.b,5+r,min(2,r))
            if r>=2:charm(-19,-67,.67,Rb,q.sway*17)
        else:
            # Jingwei carries a stone between a white upper and lower beak.
            for s in SIDES:
                with tr(-47,-62,1,rot=q.sway*14+s*14):
                    shape('M3 -31Q-121 -64 -181 -33Q-67 -21 2 6Z',grad(0,-26,-135,-31,q.c,q.b))
                    leaf(-8,-23,-168,-35,4,G,-4)
                    if r>=2:quill(-14,-29,.84,9,1,1,q.f)
            with tr(-14,-84,-.79,.9,rot=9-q.sway*29):
                for j in range(4+r):blade(0,0,1.22-j*.06,-40+j*13,q.a,q.b,2)
            shape('M-105 -90Q-68 -146 22 -168Q102 -168 105 -76Q49 13 -105 -90Z',grad(-11,-168,2,-27,q.b,q.a,V))
            with pivot(49,-132,14*q.sway,dy=q.h*17):
                for j in range(3+r):
                    blade(29+j*12,-155,.52+.06*j,-37+11*j,Rb,q.c,1)
                shape('M-3 -144Q4 -224 85 -196Q170 -161 91 -106L37 -94 7 -118 -27 -114Z',grad(-20,-167,88,-132,q.c,q.b,q.a))
                shape('M20 -145Q34 -178 70 -167Q98 -174 121 -151L106 -112Q50 -100 20 -145Z',V)
                eye(76,-147,1.18,q.f,1,-7,'fierce')
                with tr(129,-134,1,rot=8*q.k-20*q.p):
                    shape('M-16 -4L66 -24 2 6Z',V)
                    shape('M-16 3L58 23 0 18Z',V)
                    with tr(47,1,1+.14*r,rot=9*q.k-13*q.p):
                        s='M-24 5L-22 -12 4 -25 21 -14 27 8 12 22 -12 23Z'
                        shape(s,grad(-9,-22,21,21,'e8bd93','92584d','653c3b'))
                        L('M-13 -2L7 -12 16 1',G,3.3)
                        if r>=2:spark(0,2,15,G)
                if r>=1:
                    strand('M22 -133L2 -94',Rb,6);charm(2,-91,.8,Rb,q.s*15)
                if r==3:antler(34,-177,.74,10,Rb,True)
            with tr(0,-54,1,rot=32+q.sway*37):
                for j in range(5+r):quill(-1,0,.94-j*.045,-j*10,2,1,q.a if j%2 else q.b)
                shape('M5 8Q-30 22 -87 -22Q-64 -47 -7 -29Z',grad(-34,-40,-28,-6,q.b,q.c))
                for j in range(3):leaf(-6,-16,-63,-29+j*14,6,V,7)
                if r>=1:jewel(-14,-10,12,q.f)
                if r>=2:blade(-29,-15,.86,-59,Rb,q.b,2)

@paints(15)
def signal_crane():
    """One long leg, curved neck and a fire signal carried in a raised crest."""
    r=q.r;red='eb3824';grey='156571'
    with tr(0,-5-q.s*6,rot=-q.k*1.5):
        with tr(-17,-148,rot=4+q.gait*10-18*q.arc):
            strand('M0 -11L-34 71 0 144',G,8)
            jewel(-34,71,6.8,red)
            for j in range(3):
                strand([(0,144),(36-j*31,144+j*3),(41-j*32,148+j*4)],G,4.7)
            if r:charm(-34,71,.72,red,36+q.gait*16)
        for j in range(2+r):
            with tr(-34,-157,1-.1*j,rot=-27+j*10+q.wave(j*.8)*6):
                shape('M-6 8C-67 -63 -128 0 -196 -62C-198 -8 -151 14 -123 10L-153 17Q-88 47 -6 8Z',grad(-193,-49,-19,-2,G,red,q.c,q.a),D,2.6)
                L('M-24 0Q-168 8 -187 -38',G,2.5)
        wing(-24,-185,.82,56+q.sway*31,q.a,q.c,4,1)
        with pivot(-12,-165,7*q.s+23*q.h-16*q.p):
            d='M-112 -185Q-49 -218 3 -184C134 -156 14 -258 65 -315L99 -293C73 -265 153 -177 70 -125Q-28 -59 -112 -185Z'
            shape(d,grad(-13,-222,24,-100,q.a,grey,q.c))
            with clip(d):
                for j in range(5):leaf(18+j*8,-131-j*29,103,j*-31-161,16,red,25)
                P('M-22 -91Q134 -130 70 -247Q60 -269 81 -301L122 -320 159 -125Z',V)
            with pivot(77,-277,-8+7*q.sway+9*q.h):
                for j in range(2+r):
                    blade(77,-327,.71+.1*j,-74+j*19,red,q.c,1)
                shape('M42 -307Q39 -365 103 -344Q149 -324 137 -292L100 -275 69 -299Z',grad(91,-344,66,-280,q.a,grey,q.c))
                shape('M61 -327Q91 -317 126 -325L145 -309Q92 -288 61 -327Z',red,D,2)
                eye(103,-311,.86,G,1,2,'fierce')
                beak(135,-308,1.13,18-q.arc*13,V,2)
                if r:jewel(114,-336,10,G)
                if r>=2:blaze(89,-324,.65+.105*r+.18*q.flare,-6+q.k*10)
            if r>=2:
                strand('M46 -250Q62 -245 91 -263',G,7)
                charm(83,-255,.77,red,q.s*9)
        with tr(22,-151,1,rot=5+26*q.sway):
            for j in range(6+r):
                with tr(0,0,1-.055*j,rot=10-j*11):
                    d='M0 0Q-79 12 -151 -55Q-216 -114 -200 -168Q-188 -131 -117 -127Q-38 -124 0 0Z'
                    shape(d,grad(-191,-157,-23,-17,V,q.a,q.b,q.c),D,3)
                    P('M-198 -154Q-176 -123 -109 -120L-132 -103 -110 -94 -167 -80Z',red)
                    leaf(-10,-12,-183,-130,4.4,V,-26)
            for j in range(6):blade(-j*3,-1,.94-j*.061,-32-j*12,G if j%2 else q.a,q.b,1)
            jewel(-8,-13,14,red)
            if r==3:
                for j in range(3):blaze(-46-j*34,-3-j*22,.67-j*.05+q.flare*.14,-14-9*j)
        if r==3:spangles(-76,-226,174,139,11,G,q.arc,12)

@paints(49)
def phoenix_bird():
    r=q.r
    with tr(0,-20,rot=-2*q.s):
        for j in range(7+r):
            h=j-(6+r)/2
            with tr(-15,-91,1,rot=18*h+q.wave(.58*j)*8):
                quill(-9,-2,1.16-.074*abs(h),0,0,1.12,q.f if j%2 else q.a)
                if r>=1 and j%2:blaze(-225,-57,.46,-41,q.f,q.b)
        for sign in SIDES:claw(-10+32*sign,-86,.82,sign*12+8*q.sway)
        wing(8,-157,-.76,4-q.sway*20,q.a,q.b,6,1)
        shape('M-121 -166C-70 -220 35 -203 53 -243Q72 -339 114 -278C135 -211 149 -155 91 -107Q-14 -24 -121 -166Z',grad(-48,-208,49,-76,q.c,q.b,q.a,V))
        for j in range(4):leaf(58+j*9,-249,22+j*18,-135,7+2*j,q.f,-20)
        if r>=1:
            for j in range(7):jewel(16+j*14,-158+10*sin(j*.5),5+j*.33,G)
            charm(94,-142,.86,q.f,12*q.k)
        with pivot(73,-237,8*q.k+22*q.h-15*q.p,dx=14*q.h):
            for j in range(4+r):
                silk(83,-281,.54+j*.049,13+j*5+q.k*4,'eb4521' if j%2 else q.f,G,0)
            shape('M61 -244Q55 -282 20 -326Q93 -300 96 -315Q175 -319 161 -257L121 -231 92 -226 102 -249Z',grad(34,-313,119,-228,q.c,q.b,q.a))
            P('M68 -295Q101 -285 136 -290L112 -268 94 -272Z',G)
            eye(126,-270,.94,q.f,1,-5,'almond')
            beak(157,-260,.86,4,G,1)
            flame(104,-288,1.54+q.flare,G,True)
            if r:crown(113,-309,.85+.085*r,-3,'3be4bd',.74+.17*r,5 if r>=2 else 3)
            if r>=2:charm(73,-246,.69,q.f,9*q.s)
        with tr(14,-144,1,rot=18+25*q.sway):
            n=7+r
            for j in range(n):
                with tr(-j*6,4*j,1.24-j*.054,rot=9-j*8.6):
                    quill(-8,0,1,24,0 if j%2 else 2,.94,q.f if j%2 else q.a)
            for j in range(5+r):blade(2-j*10,8+j*3,1.1-.046*j,-8-j*11,q.f if j%2 else G,q.b,1)
            for j in range(6):blade(6-j*7,6+j*3,.68,-22-j*13,q.a,q.c,0)
            shape('M13 20Q-48 12 -53 -41Q-11 -18 1 -39Q17 -23 13 20Z',q.f)
            curl(9,8,.82,-13,G,3.5)
            if r>=2:jewel(-4,-14,13,'40ddc3')
            if r==3:
                for j in range(4):blade(10,-24,.95+j*.12,-11-j*14,G,q.b,2)
        if r>=2:
            for j in range(3+r):flame(-151-19*j,-266+j*31+10*q.sway,1.03+q.flare,q.f,True)
            
@paints(17,44,59)
def raptors():
    r=q.r;i=q.id
    # Horned owl, diving raven, and three-legged solar messenger.
    if i==59:
        with tr(-28,-194,1+.044*r,rot=9*q.arc+q.s*3):
            O(0,0,161,grad(0,-151,0,168,'fff6a3','fcad37','dd441e'),D,4)
            O(0,0,138,None,V,4)
            for j in range(18):
                with tr(rot=20*j):
                    spark(0,-149,19,G if j%2 else V)
                    if r and j%2==0:blade(0,-155,.25+.079*r,8,'ffdd58',Rb,2)
            if r>=2:
                L('M-142 11Q-209 42 -225 -23Q-228 -58 -190 -44Q-169 -21 -191 -15',G,7)
    with tr(-5,-8-q.s*8,rot=4*q.k):
        if i==59:
            for j in [-1,0,1]:claw(18+43*j,-101,1.17,19*(-j)+q.s*9*(-1 if j==0 else 1))
            for j in range(3+r):quill(-21,-123,.75,5+j*18+q.wave(j*.73)*7,1,.95,q.f if j%2==0 else q.b)
            wing(48,-163,-.76,1-q.sway*19,q.b,q.c,5,1)
            shape('M-123 -164Q-66 -178 -11 -255Q56 -286 102 -208Q151 -103 45 -76Q-55 -59 -123 -164Z',grad(-29,-220,72,-110,q.c,q.b,q.a))
            wing(-12,-144,1.1+.066*r,21+q.sway*28,q.a,q.b,5+r,min(2,r))
            if r>=2:
                for j in range(3+r):blaze(-112+j*21,-145+j*9,.68,-37,q.f,Rb)
            with pivot(37,-173,14*q.arc):
                shape('M-14 -205Q-6 -252 -49 -288L0 -267Q-10 -292 -18 -303Q64 -285 108 -242L101 -197 48 -168Z',grad(-24,-298,29,-187,q.a,q.b,q.c))
                beak(96,-226,.98,6,G,1);eye(58,-226,1.14,G,1,-8,'fierce')
                if r>=1:flame(49,-263,1.3+.4*r,'ffa544',True)
                if r==3:crown(25,-276,.87,6,Rb,1.23,5)
                for j in range(3):leaf(67,-202+j*6,6,-177+j*8,7,q.f,-6)
        if i==17:
            for s in SIDES:claw(36*s,-71,.89,s*9-12*q.s*s)
            E(1,-126,104,95,grad(-14,-215,-11,-45,q.c,q.a,q.b),D,4)
            for s in SIDES:
                with tr(72*s,-164,s,1,rot=s*(9*q.s+33*q.h-6*q.p)):
                    for j in range(4+r):blade(0,0,.98-.05*j,132+j*10,q.a,q.c,2)
            for j in range(3):
                for n in range(3-j):leaf(-41+n*40+j*16,-125+j*21,-20+n*40+j*16,-102+j*21,16,G if n%2 else q.c,7)
            with pivot(0,-196,-11*q.sway,dy=8*q.p-9*q.h):
                for s in SIDES:blade(s*62,-216,s*.81,33*s,q.f,q.c,1)
                shape('M-116 -267Q-57 -228 -21 -269Q33 -286 121 -284L92 -238Q129 -128 0 -135Q-123 -131 -104 -230Z',grad(-42,-259,0,-122,q.c,q.b,q.a))
                for s in SIDES:
                    with tr(49*s,-208,s,1):
                        O(0,0,43,q.c,G,4)
                        eye(-3,1,1.98,q.f,-1,-3,'fierce')
                        P('M-37 -17L-23 -31 68 -58 42 -39 57 -32Z',V if r>=2 else q.a,D,2)
                shape('M-18 -190L-1 -211 21 -189 -4 -159Z',G)
                horn(-3,-251,1.07+.12*r,11,G)
                if r:
                    for j in range(3):jewel(-17+j*17,-243-j%2*9,6,q.f)
                    if r>=2:
                        for s in SIDES:charm(96*s,-178,.93,q.f,6*q.k)
                    if r==3:
                        for s in SIDES:antler(41*s,-245,-s*.67,19*s,q.f)
        if i==44:
            with tr(0,-97,rot=q.s*4-q.h*17):
                for j in range(3+r):
                    quill(-80,-34,.77-j*.04,17*j-16+q.wave(j)*8,2,1.1,q.f)
                    if j%2:blaze(-148,-45-j*16,.66,-17,G,q.f)
                wing(24,-61,-.8,9-q.sway*26,q.a,q.c,5)
                shape('M-137 -53Q-82 -106 19 -111L103 -103 126 -24Q-19 44 -137 -53Z',grad(-18,-116,8,8,q.c,q.b,q.a))
                with pivot(91,-67,-11*q.p+13*q.h):
                    shape('M35 -74L2 -148 47 -122Q111 -154 149 -93L140 -48 61 -12Z',grad(120,-130,80,-27,q.f,q.c,q.b))
                    beak(141,-77,.93,-5,G,2);eye(97,-85,1.08,G,1,-8,'fierce')
                    for j in range(3):leaf(107,-64+j*8,39,-52+j*14,8,j%2 and G or q.f,9)
                    if r:blaze(82,-109,.61+.08*r,-7,G,q.f)
                    if r>=2:horn(103,-109,.64,24,G)
                with tr(-2,-61,1,rot=32+q.sway*32):
                    for j in range(6+r):
                        quill(-11,-4,1.06-j*.05,25-j*11,2,1.03+.067*r,q.f if j%2 else G)
                    for j in range(3+r):
                        blade(0,-1,.74,-39-j*19,q.a,q.c,2)
                    if r>=2:blaze(-9,-7,.66,-34,G,q.f)
                    if r==3:jewel(-16,-14,21,G)

@paints(33)
def ghostcrow():
    r=q.r
    for j in range(8):
        n=j-3.5
        with tr(-32,-109,1,rot=n*21+q.wave(j*.75)*5+q.arc*n):
            h=169-(j%2)*26+r*8
            strand([(0,-21),(-8,-112),(0,-h)],q.b,18)
            with tr(0,-h,1,rot=-n*14+q.wave(j)*7):
                E(0,0,28,24,q.a,D,3)
                eye(6,-3,.61,G,1,-9,'fierce')
                beak(19,5,.43,8,G)
                if r:blade(-9,-14,.29,-18,q.f,q.c,2)
    E(-19,-93,101,76,grad(3,-171,8,-23,q.a,q.b,q.c),D,3)
    for j in range(3+r):quill(-76,-77,.68-j*.045,-19+j*14+q.s*7,1,.83,q.f if j%2 else q.c)
    for s in SIDES:
        with tr(21+s*69,-88,-s*.73,.79,rot=s*(17*q.sway-35)):
            wing(0,0,.89+.07*r,7,q.a,q.c,4+r,min(2,r))
    with pivot(61,-97,9*q.arc,dy=7*q.s):
        shape('M4 -98Q-9 -188 51 -187Q124 -202 128 -128Q119 -69 32 -72Z',grad(55,-199,23,-72,q.a,q.b,q.c))
        beak(115,-126,.87,1,G,1)
        eye(83,-143,1.07,q.f,1,-8,'fierce')
        if r:crown(65,-185,.78,-4,q.f,.7+.09*r,3)
        if r>=2:
            for s in SIDES:charm(47+35*s,-84,.78,q.f,11*q.s)
        if r==3:blaze(6,-122,.79,-18,G,q.f)
