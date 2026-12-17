from pet_brush import *

def foot(x,y,k=1,col=V,angle=0,hoof=False):
    with tr(x,y,k,abs(k),angle):
        if hoof:
            shape('M-10 -18L6 -19 16 -8 16 0 -15 0Z',grad(-14,-10,10,-9,col,D,q.b),D,2.6)
            L('M-12 -15L9 -17 M7 -12L9 0',G,2.1)
        else:
            shape('M-10 -16Q11 -20 18 -12Q29 -1 15 0L-9 0Q-16 -4 -10 -16Z',col,D,2.6)
            L('M4 -1Q1 -9 5 -11 M14 -1Q11 -8 14 -10',D,1.9)

def legs(hips=((-61,-81),(55,-82)),behind=True,col=None,large=1,hoof=False,sock=V,pace=1,sprint=1):
    # Diagonal pairs are half a stride out of phase. Backs fold the hock first.
    col=col or q.a
    for j,(x,y) in enumerate(hips):
        front=bool(j);opp=1 if behind else -1
        sign=(1 if j else -1)*opp
        x+=17*large if behind else 0
        stride=sign*q.s*pace
        high=max(0,sign*q.k)*pace
        push=(q.h*sprint*(.67 if behind else 1) if front else 0)
        dx=(stride*23+push*45+q.p*8*sign)*large
        dy=(-high*16-push*44)*large
        f=x+dx+large*(2 if front else -7)
        g=(-6 if behind else -1)+dy
        knee=.5*(f+x)+(8 if front else -5)*large+high*9
        bend=.5*(g+y)-9*high
        if front:knee-=4*q.p
        else:knee-=push*9
        thick=(18 if hoof else 23)*large
        joint=[(x,y),(knee,bend),(f,g-9*large)]
        strand(joint,col,thick)
        if hoof:
            strand([(knee,bend+5),(f,g-14*large)],sock,thick*.76)
            for z in (.42,.64):
                u=knee+z*(f-knee);v=bend+z*(g-14*large-bend)
                ln(u-6*large,v,u+7*large,v-2,G,2.5)
        else:
            leaf(knee+4,bend+2,f+6,g-8,large*7,sock,3)
        foot(f,g,large*(.93 if behind else 1),sock,7*stride-22*push,hoof)
        if not behind and q.r and q.id in (13,25,39,41,55):
            with tr(knee,bend,large,rot=degrees(atan2(knee-f,g-bend))):
                shape('M-16 -9L16 -12 21 4 -13 9Z',q.c,G,2.6)
                if q.r>=2:jewel(5,-3,6,q.f)

def face_huan(r):
    ginger='d58949';fur='ffefc4';indigo='193341'
    if r>=2:
        for side in SIDES:
            with tr(16+side*43,-102,side*(.62+.07*r),.65+.08*r,rot=side*9):
                blade(0,0,.52,27,'6acdc0',indigo,1)
                blade(1,0,.47,53,G,ginger)
    d='M-32 -105 Q-57 -132 -39 -166 L-33 -156 -28 -166 -3 -143 Q16 -152 34 -142 Q45 -166 73 -171 L70 -158 81 -162 Q86 -132 66 -110 L79 -104 71 -98 81 -93 Q64 -67 24 -67 Q-16 -67 -47 -87L-37 -91 -50 -99Z'
    shape(d,grad(-15,-144,20,-70,ginger,'ffd686',fur),D,3)
    with clip(d):
        P('M-56 -191L10 -161 -15 -137 -38 -110 -60 -114Z M39 -133 L45 -173 83 -182 92 -125 69 -114Z',indigo)
        P('M-40 -146Q-19 -134 -12 -130L-25 -118Z M67 -151Q50 -139 46 -128L60 -122Z','f56d42')
        P('M-52 -118L-21 -115 -38 -108 -16 -102 -34 -98Z M77 -119L58 -110 70 -109 59 -101 86 -98Z',Rb)
        P('M-51 -77L-23 -91 -29 -99 0 -87 18 -94 44 -86 62 -96 58 -87 85 -85 62 -60 -32 -57Z',fur)
    with pivot(20,-111,0,1,q.eyes):
        P('M-15 -113 Q11 -147 52 -116 L58 -120 Q51 -88 19 -90 Q-2 -91 -15 -113',D)
        E(20,-111,23,18,'fff8cc');O(21,-111,17,'fda322',D,2);O(23,-113,12,D);O(29,-117,5,'ffffeb');O(20,-103,2.7,V)
        if r>=1:
            O(23,-113,11.5,None,'8cd9d1',1.6);spark(25,-115,7+4*q.h,'baffff')
    P('M6 -145L14 -136 20 -150 28 -137 36 -143 23 -129Z',Rb)
    P('M16 -85 Q22 -88 27 -85 Q22 -78 16 -85',D)
    if q.h>.5:
        E(23,-77,9,7,'af3424',D,1.8);E(24,-74,5,2,'ff8562')
    else:L('M12 -81Q17 -76 22 -82 Q27 -77 31 -82',D,1.6)
    for z in SIDES:
        with tr(19,-92,z,1):
            for i in range(3):leaf(32,i*4,77-i*4,i*8-5,1.5,V,-7+i)
    if r>=1:
        for s in SIDES:
            with tr(17+s*42,-143,s,1):
                L('M-4 3L8 -10 16 -11',G,3);jewel(11,-8,5,'63f4da')
                if r>=2:charm(9,36,.36,'f03c26',-18+5*q.k)
    if r>=2:
        crown(17,-139,.67,0,'7fd6c9',.76+(r-2)*.24,3 if r==2 else 5)
    if r==3:flame(18,-184,1.32,M)

@paints(0)
def huan():
    """Preserve the starter's eye and three fire-tipped tails."""
    r=q.r;fur='ffedbe';ging='d58949';edge='142632';jet='173341'
    with tr(0,-q.breath*3+5*q.p-6*q.h):
        # Counterbalance the movement of the head with three separately driven tails.
        for j,(tx,ty,ang,sc) in enumerate([(-50,-48,-28,.92),(-45,-37,6,1),(-17,-55,17,1.04)]):
            with tr(tx,ty,sc*(1+.05*r),rot=ang+q.wave(j*.71)*10-11*q.p+9*q.h):
                d='M4 -1 C-86 20 -135 -51 -108 -104 Q-109 -82 -99 -84 Q-97 -102 -72 -123 Q-80 -96 -65 -74 L-73 -76 C-49 -42 -69 -20 11 -14Z'
                shape(d,grad(-75,-115,-52,0,jet,'2f5360',ging,fur),edge,2.5)
                with clip(d):
                    P('M-125 -55L-89 -64 -94 -53 -69 -71 -48 -59 -47 -13 16 -25 17 5 -126 9Z',grad(-103,-57,-69,10,fur,'f5c579',ging))
                    L('M-116 -41Q-86 -48 -65 -61 M-112 -36Q-87 -39 -50 -57',Rb,3)
                    P('M-113 -80Q-106 -59 -100 -60Q-102 -85 -76 -114L-107 -121Z','4f8987')
                    if r:
                        P('M-116 -87L-94 -47 -77 -59 -47 -35 -37 -123Z','125966')
                        L('M-108 -39L-96 -31 -79 -44 -56 -39',G,3)
                L('M-93 -85 Q-83 -98 -81 -81 Q-82 -75 -88 -76 Q-94 -79 -88 -84',G,2)
                if r>=1:bell(-81,-62,.49)
                if r==3:
                    with tr(-84,-110,.38,rot=-5*q.sway):blaze(0,0,.97,0,V,'71efde','1a9388')
                else:flame(-82,-125,.9+.24*r+q.flare,'61feec')
        hips=((-56,-47),(25,-53))
        legs(hips,True,ging,.81,sock='daa562',pace=1.1,sprint=.67)
        shape('M-69 -66Q-24 -94 37 -69 L41 -39Q36 -20 -10 -29L-47 -33 Q-82 -13 -74 -57Z',grad(0,-78,0,-15,'d27b34','f2b05b',fur),edge,2.7)
        legs(hips,False,'f6cb83',.87,sock=fur,pace=1.1,sprint=.78)
        P('M-67 -59Q-26 -75 38 -66L29 -42 -65 -38Z',grad(-22,-78,-20,-26,'d57c39','ffdd98'))
        P('M-62 -66L-56 -42 -50 -68 -36 -48 -35 -73Z',jet)
        P('M-7 -79Q-15 -38 5 -22 L6 -32 17 -19 22 -33 35 -23 49 -59Z',fur,edge,1.6)
        if r:
            silk(-21,-64,.50+.11*r,-7+6*q.sway,Rb,G,2)
            if r>=2:silk(-15,-64,.59,-3-q.k*8,'f67536',G,0)
            if r==3:
                wing(-8,-62,.44,-9+10*q.sway,M,'2c7585',4,1)
        shape('M-17 -83 L54 -74 48 -57 3 -50 -36 -69Z',Rb,edge,2);L('M-20 -71 Q9 -50 49 -64','ffad55',2)
        bell(15,-48,.8);knot(-22,-65,1.1)
        with pivot(12,-71,-8*q.arc+q.k*4,dx=11*q.h,dy=3*q.p):face_huan(r)


def brush_tail(x,y,a0=0,k=1,tone=None,stripes=0,tip=None,glitter=False,two=False):
    """Jointed brush tail, oriented to the left."""
    tone=tone or q.a;tip=tip or q.f
    with tr(x,y,k,rot=a0):
        d='M7 0Q-51 31 -117 -24C-164 -75 -99 -127 -157 -181Q-118 -180 -90 -151L-92 -165Q-39 -144 -44 -84Q-53 -33 -24 -29L-8 -52Z'
        shape(d,grad(-64,-162,0,-3,V,tone,tone,q.b))
        with clip(d):
            P('M-179 -113 L-106 -95 -118 -119 -72 -91 -85 -116 -24 -91 -7 -203 -183 -190Z',tip)
            L('M-141 -97Q-94 -59 -31 -101',G,2.9)
            if two:
                P('M-165 -43Q-91 -11 -22 -103Q-12 11 -81 18Z',q.b)
            for n in range(stripes):
                with tr(-62+n*7,-38-n*24,1,rot=-21-n*10):P('M-66 0Q-13 15 18 -11L14 9Q-26 31 -67 7Z',q.c)
            if glitter:
                curl(-89,-111,.8,-11,V,3.2);spark(-97,-148,14,G)
                leaf(-96,-47,-118,-90,5,V,7)
def foxface(snout=0,thick=False,brow=0,tuft=False):
    # Different snout depths, forehead markings, cheek tufts and eye shapes.
    fox=q.id in [8,10];tiger=q.id in [13,25,55]
    dark=q.id in [39,41]
    for s in SIDES:
        with tr(15+s*40,-29,s,1,rot=s*(5+q.k*2)):
            if fox:
                shape('M-15 12Q-20 -44 31 -91Q50 -46 17 18Z',grad(0,-80,8,12,q.c,q.b,q.a))
                leaf(8,-8,29,-74,24,q.f,9);leaf(11,-18,26,-61,10,V,6)
                if q.r>=1:jewel(12,-11,5,G)
            elif tiger:
                E(3,-5,26,29,q.c,D,3);E(4,-4,16,18,q.f,D,2)
            elif q.id==41:
                shape('M-19 -13Q16 -61 36 -41Q74 27 43 40L5 17Z',grad(10,-35,22,22,q.a,q.b,q.c))
                leaf(40,26,17,-30,8,q.f,-11)
            else:
                shape('M-12 11L-2 -47 30 -89 34 -41 21 4Z',grad(12,-44,2,6,q.b,q.c))
                leaf(13,-3,24,-68,19,q.f,8)
    d='M-66 4Q-70 -58 9 -60Q72 -61 74 -7L86 6L71 12 77 18Q52 54 6 57Q-33 57 -67 30L-55 23 -84 15Z'
    if thick:d='M-77 6Q-89 -59 -9 -66Q78 -78 79 -11Q105 1 85 39L47 63 -45 58Q-85 54 -77 6Z'
    if q.id==41:d='M-44 -6Q-44 -42 -2 -60Q62 -70 71 -16L79 22Q70 55 43 51L-19 42Q-52 24 -44 -6Z'
    shape(d,grad(-54,-62,43,36,q.b,q.a,q.a))
    with clip(d):
        P('M-100 13L-40 13 -50 2 -10 19Q25 -3 50 10 L76 3 108 29 56 76 -48 65Z',mix(q.a,V,.84) if not dark else mix(q.a,'fd9c56',.36))
        for s in SIDES:
            with tr(12,0,s,1):
                P('M34 10L88 -4 73 9 46 16 72 18 47 26Z',q.f)
                if tiger:P('M-7 -68L3 -30 13 -63 19 -59 17 -35 39 -66Z M38 -39L93 -14 41 -25Z',q.c)
            if dark:leaf(19,-22,57,-33,11,q.f,-8)
        if q.id==41:
            P('M7 -61L38 -72 31 -39 42 -45 21 -6 11 -33 3 -32Z','f36837')
            leaf(26,-22,19,-57,5,G,5)
    for s,x in [(-1,-16),(1,52)]:
        eye(x,-1,1 if s==-1 else .87,q.f,-s,s*5,'fierce' if tiger or q.id==39 else 'almond' if q.id==10 else 'soft')
    if snout:
        with tr(13,1,snout,1):
            shape('M5 17Q39 4 92 19Q89 48 71 49L18 48Q-9 40 5 17Z',V if not dark else 'd1774b',D,2.4)
            E(77,22,17,10,D);leaf(66,20,82,15,3,G)
            L('M28 33Q35 42 69 37Q77 36 78 29',q.c,2.5)
            P('M39 39L51 39 46 53Z',V,D,2)
    else:
        shape('M9 16Q19 11 30 16Q23 28 19 25Z',q.c,D,2)
        if q.h>.5 or tiger:
            P('M2 29Q20 32 34 27Q23 58 2 29Z','b53024',D,2)
            P('M7 29L15 30 13 41Z',V,D,1.6)
        else:L('M6 28Q15 36 19 24Q25 35 33 27',D,2.4)
        for n in (0,1):
            for s in SIDES:leaf(19+32*s,20+6*n,19+76*s,12+17*n,1.9,V,4)
    if not tiger:
        if q.id==10:
            P('M2 -46L11 -39 16 -57 22 -40 34 -49 17 -25Z',q.f)
            for s in SIDES:leaf(16+s*12,-18,16+s*29,-34,5,q.f,3)
        elif q.id==39:O(16,-36,12,G);O(21,-41,10,q.c)
        elif q.id!=41:spark(19,-34,15,q.f)
    if q.r>=1 and q.id in [13,25,55]:
        for sign in SIDES:
            with tr(10,0,sign,1,rot=4*sign):
                P('M16 -32L67 -51 65 -39 73 -36 44 -27Z',q.f,D,1.8)
        jewel(11,-43,10,q.f)
    if tuft:
        for s in SIDES:
            with tr(s*57,9,s,1,rot=s*8):
                shape('M-3 -6L37 -22 21 6 41 3 22 24 34 26 -1 47Z',grad(-3,3,29,22,q.a,q.b),D,2.6)
                leaf(3,22,30,-10,7,q.f,8)

@paints(8,10)
def foxes():
    r=q.r
    if q.id==10:
        # Nine flowering tails fan around the face of the seated fox.
        for j in range(9):
            h=j-4
            with tr(-27,-62,1,rot=h*(24-r*.7)+q.wave(h*.74)*6+q.arc*h*2):
                with tr(0,2,(1-.047*abs(h))*(1+.076*r),rot=3):
                    x=6*sin(j*4)
                    shape('M1 2Q-65 -53 -38 -132 Q-18 -203 -6 -204L-14 -188Q13 -220 10 -251Q62 -174 42 -113L37 -140Q24 -44 1 2Z',grad(-21,-225,2,-35,V,q.a,q.b))
                    P('M-37 -132Q-30 -186 -6 -204L-14 -188Q13 -220 10 -249Q49 -197 44 -148L24 -171 17 -130 5 -154 -13 -121 -14 -156Z',q.f)
                    L('M-26 -119Q-5 -94 9 -121Q25 -100 37 -139 M-33 -125Q-14 -118 -15 -104',G,3.5)
                    if r:
                        curl(19,-159,.94,-5,G,3.4)
                        if j%2==0:flame(10,-242,1.26,'ff964f',True)
                    if r>=2:
                        jewel(0,-112,10,'65c4be')
                        if r==3:blade(12,-214,.44,-1,M,q.f,1)
        # Short folded legs and two forepaws.
        for s in SIDES:
            with tr(s*39,-54,s,1,rot=q.s*11*s):
                E(9,3,52,44,q.a,q.c,3)
                foot(34,41,1.13,V,5)
        E(3,-104,62,85,grad(0,-156,2,-31,q.b,q.a,V),D,3)
        for s in SIDES:
            with tr(9+s*25,-96,1,rot=q.h*(-28 if s>0 else 9)+q.s*14*s):
                strand('M0 0L-2 37 7 73',q.a,25)
                foot(4,84,1.1,q.a)
        if r>=2:
            for s in SIDES:silk(8,-94,s*.69,s*(3+7*q.s),q.f,G,0)
        with pivot(12,-138,-5*q.sway,dy=q.k*5-12*q.arc):
            with tr(16,-176,1.1,1.05):
                foxface(tuft=True)
                strand('M-28 59Q11 77 52 56',q.f,9)
                if r>=1:
                    for x in (-24,24):charm(x,67,.78,'62afa9',6*q.s)
                    if r>=2:crown(12,-54,.72,-4,'61daca',1.13,3 if r==2 else 5)
                if r==3:orb(11,-106,16,'e34852')
    else:
        hips=((-64,-75),(31,-73))
        legs(hips,True,q.b,1,pace=1.24)
        with tr(0,-q.breath*4+7*q.p-5*q.h):
            brush_tail(-64,-54,-7+13*q.sway,.97+.086*r,tip='89362c',glitter=r>0)
            if r==3:
                silk(-75,-76,1,-9+8*q.k,q.f,V,2)
                silk(-78,-76,1,-17+11*q.s,'b74723',G,0)
            shape('M-89 -90Q-85 -122 -21 -118Q43 -110 86 -128L74 -50Q14 -35 -51 -52L-81 -40Q-101 -46 -89 -90Z',grad(-74,-113,65,-36,q.b,q.a,V))
            horn(-48,-103,-1.13-r*.16,-22,G)
            if r>=1:horn(-30,-107,-.76-r*.08,-12,q.f,2)
            for j in range(5):leaf(-63+j*17,-97,-56+j*17,-71,10,q.c,4)
        legs(hips,False,q.a,1.08,pace=1.24)
        with pivot(42,-106,-13*q.arc+5*q.k,dx=10*q.h,dy=q.s*4):
            silk(41,-92,.78,-8+6*q.k,Rb,G,2)
            if r>=2:wing(13,-101,.71,-17+22*q.sway,'ffda78','d15c33',4,1)
            with tr(61,-146):
                foxface()
                bell(15,61,1.08)
                if r>=1:
                    strand('M-51 -37Q9 -21 68 -43',q.c,7)
                    jewel(16,-32,10,q.f)
                if r>=2:
                    for s in SIDES:blade(16+s*43,-51,s*.54,s*36,q.f,q.c,1)

@paints(13,25,39,41,55)
def felines():
    i=q.id;r=q.r
    if i==13:
        hips=((-89,-58),(49,-64));hx,hy,mag=90,-115,1.00
        for j in range(5):
            with tr(-79,-70,.66+(j%2)*.12,rot=(j-2)*28+q.wave(j*1.3)*10+q.h*7):
                shape('M5 6Q-56 20 -93 -84C-111 -146 -179 -112 -180 -172C-151 -133 -144 -162 -101 -138Q-69 -122 -52 -68Q-33 -15 5 -18Z',grad(-121,-157,-43,-47,q.a,q.b,q.a))
                for k in range(3):L([(-119+15*k,-135+19*k),(-114+15*k,-108+15*k)],q.c,6)
                if r:
                    blade(-149,-140,.35+.08*r,-50,G,q.b,2)
                    jewel(-133,-122,9,q.f)
    elif i==25:
        hips=((-79,-78),(41,-71));hx,hy,mag=78,-132,1.05
        brush_tail(-63,-75,-12+q.sway*11,.84,q.a,3)
        wing(0,-96,-.84,24-q.sway*11,q.a,q.c,5)
    elif i==39:
        hips=((-42,-109),(47,-102));hx,hy,mag=55,-186,1.03
        with tr(-86,-156,1+.06*r,rot=q.s*5):
            O(0,0,103,grad(-68,-67,48,82,V,G,'dc6631'),D,4)
            O(21,-18,87,q.c,G,2)
            spangles(18,-12,77,69,12,V,q.arc*.43)
            if r>=1:
                for k in range(11):
                    with tr(rot=-17*k-17):blade(0,-92,.29+r*.063,3,G,q.b,2)
        brush_tail(-56,-84,-27+q.sway*14,.91,q.b,0,'ef7034',True)
    elif i==41:
        hips=((-105,-64),(63,-65));hx,hy,mag=99,-129,1.03
        with tr(-85,-69,1,rot=q.sway*16):
            strand('M-6 -14Q-107 -3 -104 -72Q-94 -111 -121 -115',q.c,22)
            blaze(-113,-81,.95+r*.18,-23+q.k*9,G,'fb4429')
    else:
        hips=((-94,-101),(55,-99));hx,hy,mag=52,-191,1.26
        for j in range(9):
            with tr(-74,-89,.89-.05*(j%2),rot=-34+j*16.5+q.wave(j*.46)*5+7*q.arc):
                d='M0 0Q-159 13 -231 -78 Q-236 -108 -218 -107 Q-98 -44 -2 -45Z'
                shape(d,grad(-206,-80,-62,-2,V,q.a,q.b))
                with clip(d):
                    for m in range(3):P([(-228+37*m,-120),(-218+37*m,-133),(-159+31*m,19),(-174+31*m,22)],q.c)
                if r:
                    jewel(-203,-85,10,q.f)
                    if r>=2:blade(-212,-88,.36+.08*r,-61,q.f,q.c,2)
    bulge={13:1.02,25:1.26,39:.97,41:.9,55:1.46}[i]
    legs(hips,True,q.b,bulge,pace=1.04,sprint=.79)
    with pivot(-18,-73,2*q.k+5*q.p-4*q.h,dy=q.breath*-4):
        if i in (39,55):
            d='M-104 -68Q-116 -138 3 -158L79 -185Q121 -121 73 -63L21 -77 -58 -72Z'
        elif i==41:
            d='M-124 -68Q-135 -117 -88 -112L76 -126 98 -67 38 -47Q-33 -63 -106 -46Z'
        elif i==13:
            d='M-106 -58C-131 -139 -27 -108 34 -120Q103 -124 91 -57L48 -34Q-14 -57 -72 -41Z'
        else:d='M-93 -74Q-119 -161 -41 -152L59 -157 88 -78 23 -48 -87 -43Z'
        shape(d,grad(-48,-129,23,-49,q.b,q.a,q.a))
        with clip(d):
            for j in range(8):
                x=-104+j*25
                if i==41:leaf(x,-108,x+36,-58,11,q.f,-15)
                else:
                    P([(x,-162),(x+11,-140),(x+27,-78-j%2*17)],q.c)
                    leaf(x+11,-105,x+15,-59,7,q.c,8)
                    O(x+1,-70,4,q.f)
        if i==25:
            wing(-10,-94,1.17+.1*r,5+25*q.sway,q.f,q.b,5+r,r if r<3 else 2)
            if r:blade(-14,-99,.81,-43+q.k*12,G,q.b,2)
        if i in (39,41):
            for k in range(3+r):blaze(16-k*17,-116-q.s*4,.52+k*.033,-46+6*q.k,G if i==41 else 'ff9963',q.f,q.b)
            if r>=2:
                silk(-17,-99,.87,-11+9*q.sway,q.f,G,2)
                if r==3:silk(-15,-109,1.17,-2+6*q.k,'ffb942',V,1)
        if i==13 and r>=2:
            for j in range(5):blade(-33+j*23,-89+q.s*3,.56,-24+j*4,q.f,q.c,1)
    legs(hips,False,q.a,bulge,sock=G if i==55 else V if i!=41 else 'ca3b2b',sprint=.85)
    with pivot(hx-25,hy+37,-11*q.arc+4*q.k,dx=17*q.h,dy=-8*q.breath+7*q.p):
        with tr(hx,hy,mag):
            if i==55:
                for j in range(9):
                    with tr(8,-4,1,rot=-117+j*29):
                        blade(0,-37,.69,0,q.a,q.c,1)
            if i in (39,41):
                for j in range(4):blade(-24,-2+j*14,.64,-61-j*16,'f26f3e' if i==39 else 'de4324',q.b,1)
            if i==55:mountain_warden()
            elif i==25:winged_tiger()
            else:foxface(.93 if i==41 else .79 if i==39 else 0,False,tuft=i==13)
            if i==13:
                horn(32,-43,1.03+r*.12,12,G)
                if r==3:
                    for n in range(4):jewel(36+7*n,-68-n*19,8,q.f)
                    silk(10,50,.89,-3+q.k*6,'e84633',G,2)
            if i==25:
                if r>=1:
                    for s in SIDES:horn(2+s*43,-33,s*(.65+r*.1),s*16,G,1)
                if r==3:crown(9,-62,.86,-5,q.f,1,3)
            if i==55:
                legacy.fangMask(12,-84,.69+.1*r,-4)
                if r>=2:
                    for s in SIDES:charm(5+s*55,45,.98,q.f,q.s*7)
                if r==3:
                    for s in SIDES:antler(11+s*25,-60,-s*.76,8*s,G)
            if i in (39,41):
                strand('M-41 38Q-5 65 59 48',q.f,11)
                if i==39:bell(12,65,1.12)
                else:
                    for j in range(3):horn(-23+j*25,51,-.35,158,G)
                if r:
                    for s in SIDES:horn(15+s*31,-45,s*(.48+.15*r),11*s,G if i==39 else q.f,2 if i==39 else 1)
                if r==3 and i==39:blaze(21,-48,.71,-4,G,q.f)
                if r==3 and i==41:
                    for sign in SIDES:
                        blade(9+sign*38,-11,sign*.67,75*sign,'ffb44a',q.f,1)


@paints(11,12,36)
def small_mammals():
    r=q.r;i=q.id
    # Fire mouse's running stance, ear mouse's gliding posture and hare's
    # pestle swing have unrelated centres of gravity.
    if i==36:
        with tr(-47,-104,1+.1*r,rot=-2*q.k):
            if r>=1:
                O(0,0,102,grad(-56,-74,59,66,'fff7c6','f5ca62','e0813c'),D,3)
                O(0,0,96,None,V,2.8)
                for k in range(7):
                    with tr(rot=k*23-155):spark(0,-89,11,V)
            if r==3:
                for j in range(5):
                    with tr(rot=20*j):blade(-91,35,.62,-64,q.f,q.c,0)
        E(-63,-66,32,32,V,D,3)
        E(-19,-76,76,68,grad(-63,-118,0,-30,q.b,q.a,V),D,3)
        for s in SIDES:
            with tr(-29+s*30,-32,1,rot=q.sway*11*s):
                E(-17,-24,35,43,q.a,D,3);E(5,17,42,13,V,D,3)
        with pivot(10,-107,6*q.k+7*q.arc,dy=q.s*8):
            E(12,-119,57,76,q.a,D,3);E(8,-109,45,58,V)
            for s in SIDES:
                with tr(14+39*s,-212,s,1,rot=s*(16-5*q.arc)+q.s*10):
                    shape('M-15 29Q-55 -91 -10 -129Q36 -151 15 19Z',q.a)
                    leaf(-3,0,-7,-115,22,q.f,-7)
                    if r>=2:
                        L('M-23 -34Q0 -24 15 -32 M-25 -43Q0 -30 18 -40',G,4)
                        jewel(-4,-35,7,q.c)
            shape('M-63 -164Q-68 -227 -2 -236Q84 -237 96 -158Q72 -119 17 -124Q-46 -125 -63 -164Z',grad(11,-244,-1,-132,q.b,q.a,V))
            eye(-4,-172,1,'eb6283');eye(62,-172,.86,'eb6283',-1)
            E(28,-154,6,4,q.f);L('M19 -147Q24 -143 28 -150Q32 -144 36 -147',q.c,2.4)
            if r:
                silk(-12,-118,.61+r*.063,9*q.k,'e46171',G,2)
                if r>=2:
                    for s in SIDES:
                        for k in range(3):blade(21+s*53,-126,(-s)*.37,s*(-38+k*24),q.f,q.c,0)
                    jewel(13,-121,11,G)
                if r==3:crown(21,-228,.76,-7,q.f,1.1,5)
            with pivot(81,-91,-18*q.p+17*q.h+6*q.s):
                strand('M7 -105L84 -91',q.a,25)
                strand('M86 -35L114 -186',G,15)
                E(115,-181,20,27,q.f,D,3)
                if r:
                    for l in range(2+r):blade(114,-183,.31,-42+l*25,'9adfc7','407f76',0)
                knot(104,-146,1.9)
                E(93,-93,18,15,V,D,3)
        shape('M60 -66L161 -59 142 -6 79 -3Z',grad(66,-25,139,-28,'3a7578',M,'478387'))
        E(110,-61,52,13,'22516b',D,3);L('M77 -30L140 -32',G,3)
        if r>=1:drop(110,-35,9,q.f)
        return
    fly=i==12
    with tr(0,-27 if fly else -4,1,rot=q.arc*4):
        with pivot(-63,-63,12*q.sway):
            strand('M-50 -41Q-191 -44 -162 -140Q-152 -171 -126 -146Q-109 -125 -136 -115Q-151 -111 -151 -126',q.b,8)
            if fly:
                for j in range(2+r):blade(-146,-123,.44,-130+j*25,q.f,q.b,0)
            else:
                blaze(-149,-128,.63+.10*r,-37-q.k*6,q.f,q.b)
                if r>=2:
                    for j in range(2):blaze(-95-j*25,-50-j*9,.49,-41+q.s*7,q.f,q.b)
        if fly:
            with tr(0,-92,1,rot=-q.s*9):
                for s in SIDES:
                    with tr(s*25,-54,s,1,rot=s*10):
                        wing(0,4,.91+.06*r,1+q.sway*24,q.f,q.b,5+r,min(2,r))
            for s in SIDES:
                with tr(-62,-35,s,1,rot=11*q.sway):foot(14,9,1.18,q.a)
            shape('M-109 -42Q-145 -81 -67 -135L41 -166 103 -94Q23 -31 -87 -19Z',grad(-62,-112,28,-36,q.b,q.a,V))
        else:
            legs(((-59,-40),(36,-43)),True,q.b,.78)
            E(-8,-68,87,60,grad(13,-118,5,-18,q.b,q.a,V),D,3.5)
            legs(((-59,-40),(36,-43)),False,q.a,.84)
            for j in range(3+r):blaze(-47+j*17,-84+j*5,.36+.05*r,-9+11*q.sway,q.f,q.b)
        with pivot(51,-85,-8*q.arc+5*q.k,dx=q.h*14,dy=q.s*5):
            with tr(47,-134 if fly else -94,.93 if fly else .86):
                for s in SIDES:
                    with tr(s*48,-41,s,1,rot=s*8*q.sway):
                        if fly:
                            E(0,-21,55,71,q.a,D,4);E(0,-25,45,53,'ce8b78',q.c,2.3)
                            curl(6,-9,1.53,51,V,2.3)
                            if r>=1:
                                for j in range(2+r):blade(1,-55,.55+j*.04,-9+j*14,q.f,q.c,j%2)
                        else:
                            O(0,0,38,q.b,D,3);O(0,0,27,'ff9764',q.c,2);spark(0,-2,13,q.f)
                            if r>=2:blade(13,-16,.46,32,q.f,q.b,1)
                if fly:
                    shape('M-76 -8Q-80 -72 -7 -72Q65 -68 74 -22L91 16Q80 66 0 69Q-78 67 -76 -8Z',grad(-55,-32,37,49,q.b,q.a,V))
                    eye(-25,-6,1.17,q.f,1,-10,'soft');eye(49,-9,1.02,q.f,-1,6,'soft')
                    E(27,14,10,7,'55363d');O(30,11,3,V)
                    for j in range(3):leaf(-16,31+j*5,-94,14+j*13,2,V,8)
                    L('M15 28Q26 39 29 20Q39 30 48 23',D,2.4)
                    jewel(-50,17,7,G)
                else:
                    shape('M-68 -2Q-66 -58 -5 -55Q42 -67 69 -17L112 19Q61 74 -11 61Q-67 41 -68 -2Z',grad(-55,-32,37,49,q.b,q.a,V))
                    eye(-4,-1,1.16,q.f,1,0,'round');eye(59,-3,.75,q.f,-1,0,'round')
                    E(97,14,18,11,D);O(102,10,4,V)
                    for j in range(2):leaf(34,26+j*7,-47,16+j*14,2,V,8)
                    L('M61 33Q69 42 83 33',D,2.6)
                    shape('M68 36L80 36 78 47 69 47Z',V,D,1.8)
                if r>=1 and not fly:blaze(14,-45,.53+.07*r,-7,G,q.b)
                if r==3:
                    strand('M-58 -37Q-3 -30 63 -42',q.c,10)
                    jewel(23,-37,11,q.f)
                if r>=2:
                    silk(-20,47,.7,-7+9*q.k,q.f if fly else Rb,G,2);bell(17,61,.87)
        if fly:
            with pivot(-25,-79,-13*q.p-22*q.h+16*q.s):
                shape('M-20 -81Q-51 -132 -125 -102Q-112 -24 -58 -23Q-18 -32 -20 -81Z',grad(-60,-107,-43,-33,q.c,q.f,q.b))
                for j in range(4):leaf(-32,-74,-112+j*15,-95+j*19,6,V,10)
                if r>=2:jewel(-38,-72,9,q.f)
        if not fly and r==3:
            for x in (-66,-31,4):blade(x,-51,.48,-40,q.f,q.b,2)

@paints(18,24,46,47)
def equines():
    i=q.id;r=q.r
    # Deer-like body is slender with a long rising neck. Bo is cat-footed,
    # long-maned, with a deep chest. Yingzhao has a human face.
    hips=((-85,-94),(36,-86)) if i!=24 else ((-95,-64),(50,-72))
    legs(hips,True,q.b,1.04,i!=24,q.c,pace=1.44)
    with pivot(-87,-103,19*q.sway):
        if i==18:
            for j in range(3+r):
                silk(-87,-96,.77+.06*j,-26+j*6+q.wave(j*.63)*4,'e84c39' if j%2 else 'a82929',G,j%3)
        elif i==46:
            for j in range(3+r):blade(-82,-105,.91,-74-j*11,'e1f6fc',q.b)
            for j in range(r):drop(-170-j*13,-117+15*j,9,M)
        else:
            for j in range(3+r):
                with tr(-81,-93,.91+j*.05,rot=7*(j-2)):
                    shape('M4 8Q-77 -7 -96 54Q-142 45 -128 -42Q-118 -15 -103 -31Q-61 -55 4 -23Z',q.c if i==24 else q.b,D,2.5)
                    L('M-105 -13Q-102 26 -41 -11',G,2)
    with tr(0,-q.breath*6+5*q.p-4*q.h):
        if i==24:
            shape('M-108 -54Q-127 -116 -73 -134L-2 -137Q52 -202 104 -167Q113 -133 90 -66L64 -33 -42 -58 -89 -38Z',grad(-39,-136,-33,-57,q.c,q.a,V))
        else:
            shape('M-106 -74Q-116 -119 -73 -136L-6 -118Q31 -134 64 -218L111 -194 64 -72Q47 -36 -27 -59L-82 -51Z',grad(-85,-145,65,-79,q.b,q.a,V if i==46 else q.a))
        for j in range(5):
            x=-94+j*22
            if i in [18,47]:P([(x,-123+8*sin(j)),(x+25,-113),(x+22,-71+j*2),(x+16,-94)],q.c)
            elif i==24:leaf(x,-110,x+16,-59,11,q.b,6)
            else:drop(x+4,-92+9*sin(j),5,q.f)
        if i==47:
            with tr(4,-121,-.76,.69,rot=-16-13*q.sway):
                for j in range(4):blade(0,0,.95+j*.05,24+j*9,q.a,q.b,0)
            wing(-7,-116,1.08+.086*r,15+23*q.sway,q.f,q.b,5+r,min(2,r))
        if i==46 and r>=1:
            for j in range(3+r):blade(-78+j*22,-108,.42+r*.1,-22+j*3,q.f,q.b,0)
        if i==24:
            for j in range(5):blade(58,-130+j*14,.9,-48-j*12,'d44534',q.c,1)
            if r>=1:
                for j in range(3+r):blade(-93+j*21,-98,.55+r*.08,-25,q.f,q.c,2)
        if i==18 and r>=2:
            shape('M-66 -118L8 -113 -3 -60 -50 -49Z','7c3025',G,3)
            curl(-16,-70,.99,-8,G,4);charm(-33,-52,.76,Rb,13*q.k)
    legs(hips,False,q.a,1.07,i!=24,q.c if i in (24,47) else V,pace=1.32)
    with pivot(56,-120,-9*q.arc+3*q.k,dx=7*q.h,dy=-5*q.breath):
        with tr(78 if i!=24 else 91,-204 if i!=24 else -141,.86 if i!=24 else 1.04):
            if i in (18,24):
                for j in range(5):
                    with tr(-44,-33+j*16,.9-j*.068,rot=10*q.k):
                        blade(1,0,.7,-62-j*18,V if i==18 else 'f95c3b',q.c,1)
            if i==46:
                for n in range(2):
                    for sign in SIDES:
                        antler(19+sign*(26+n*11),-32+n*9,(-sign)*(.96-.28*n)*(1+.07*r),sign*(n*36-10),q.f if n else G,r>=2 and not n)
            if i==24:
                horn(21,-34,1.2+.14*r,9,G)
                if r>=2:
                    for sign in SIDES:blade(3+sign*52,8,sign*.59,sign*83,q.f,q.c,1)
            if i==47:
                for k in range(4):silk(-27,-42,.57,-18+k*12+q.k*11,q.c,G,1)
                shape('M-49 -32Q-56 -84 11 -86Q96 -82 80 11L43 43 -23 32Z',q.c)
                shape('M-33 -37Q2 -19 44 -63Q66 -41 72 -16L86 -5 75 -3Q68 38 36 44Q-19 42 -33 -37Z',grad(8,-66,64,31,'f4ad6b',V))
                eye(36,-9,.84,q.f,1,-7,'almond')
                L('M50 18Q63 22 68 16 M8 -4L16 10 M1 2L9 15',Rb,3)
                jewel(-11,3,8,q.f);charm(-11,9,.7,Rb,13*q.s)
                crown(15,-74,.64+.15*r,-3,q.f,1.08,5 if r>=2 else 3)
            else:
                for s in SIDES:
                    with tr(13+37*s,-21,s,1,rot=9*s+6*q.s):
                        shape('M-8 -1Q31 -51 73 -26Q42 14 6 14Z',q.a)
                        leaf(11,3,61,-22,12,q.f,7)
                shape('M-72 -1Q-76 -51 -10 -60Q58 -65 70 -13L96 5Q92 56 49 55L-40 47Z',grad(-47,-46,42,34,q.b,V,q.a))
                shape('M21 14Q64 -3 110 19Q121 46 96 53L44 46Q10 40 5 26',V,D,2.5)
                E(97,25,14,9,q.c)
                eye(14,-7,1.26,q.f,1,-6,'fierce' if i==24 else 'round')
                L('M71 35Q86 45 96 36',D,2.2)
                if i==24:
                    for k in (32,62):shape([(k,40),(k+16,43),(k+6,67)],V,D,2.1)
                if i==18:
                    for n in range(3):leaf(-19,-28+n*20,-60,-40+n*22,11,q.c,-7)
                    if r>=1:
                        for j in range(2+r):blade(-8+j*17,-51,.51+j*.06,-5+j*7,'e55b3d',q.c,1)
                if i==46:drop(47,-37,8,q.f)
            if r:
                silk(-24,41,.91,-5+8*q.s,q.f if i!=18 else Rb,G,0)
                jewel(23,51,11,G)
                if r>=2:
                    charm(17,57,.89,'4fa4a4' if i==46 else Rb,6*q.k)
                    if r==3:
                        for s in SIDES:blade(-5+s*54,-42,s*.72,s*37,'abede1' if i==46 else G,q.b,2)


def jade_harness(x,y,kind=0,n=4):
    with tr(x,y):
        for j in range(n):
            with tr(-23*j,5*sin(j),rot=6*j):
                shape('M-15 -15L12 -12 15 10 -3 26 -17 8Z',grad(0,-15,0,20,V,q.f,q.c),D,2.4)
                L('M-11 7L-4 17 10 6',G,2.6)
                if kind:drop(-4,-1,6,q.b)

@paints(14,23,28,38,42,48)
def guardians():
    i=q.id;r=q.r
    # Four radically different gaits: staggered hooves, single-legged hops,
    # a standing guardian's advance and Bai-ze's long ceremonial stride.
    hips={14:((-86,-90),(39,-98)),23:((-81,-56),(51,-53)),
          38:((-97,-104),(49,-111)),48:((-68,-111),(51,-117))}.get(i)
    if hips:
        legs(hips,True,q.b,1.34 if i==14 else 1.03,True,q.c,1.2)
        with pivot(-70,-102,14*q.sway):
            if i==23:
                strand('M-76 -85C-166 -92 -151 -180 -113 -150Q-103 -118 -135 -135',q.b,11)
                if r:blade(-128,-141,.54,-26,'e2e487','3c703e',0)
            if i==14:
                brush_tail(-80,-87,-19,.75,q.b,2,G)
                if r>=2:blade(-138,-142,.77,-37,G,q.c,2)
            if i==38:
                for j in range(3+r):
                    silk(-76,-108,.56+.087*j,-14+8*j+q.wave(j)*4,q.b if j%2==0 else q.f,G,1)
            if i==48:
                for j in range(3+r):
                    blaze(-67-j*8,-107,.72,-17-15*j,q.f,'ff7a2e','bf3131')
        with tr(0,q.p*8-q.h*7-q.breath*4):
            torso={
             14:'M-108 -98L-83 -155 32 -192Q94 -197 112 -125L67 -59 14 -66Q-85 -42 -108 -98Z',
             23:'M-111 -54C-155 -118 -70 -158 24 -150Q135 -133 97 -58Q85 -15 10 -16Q-74 -17 -111 -54Z',
             38:'M-111 -71Q-151 -147 -83 -156L17 -175Q71 -230 104 -144Q146 -38 -5 -53Z',
             48:'M-88 -81Q-122 -168 -19 -148Q33 -130 58 -219L111 -197Q93 -62 40 -56L-20 -74Z'}[i]
            shape(torso,grad(-57,-177,11,-51,q.b,q.a,q.b))
            with clip(torso):
                if i==48:scales(-101,-184,12,8,.99,-4,'a6e2a1',2.9)
                if i==23:
                    for j in range(4):leaf(-105+26*j,-160,-75+24*j,-81,17,q.c,13)
                    for j in range(4):O(-80+j*19,-71+j*.2,5,V)
                if i==38:
                    for j in range(4):curl(-2-j*23,-82-j*4,.84,11-j*7,q.b,3)
                if i==14:
                    jade_harness(12,-124,r>0,5);L('M-95 -88Q-42 -65 4 -87',G,3)
            if i==38:
                # Eye-marked cloak, nine corporeal eyes at full rank.
                shape('M-112 -149Q-53 -182 37 -159L11 -84 -46 -67 -120 -89Z',grad(-99,-121,34,-106,'5db6c0',q.c,q.b),G,3)
                for j in range(1+r*2):
                    eye(-92+j%4*28,-128+j//4*22,.53,G,1,0,'almond')
                if r>=2:
                    for j in range(3+r):blade(-104+j*17,-140,.75,-17,q.a,q.b,0)
            if i==23:
                # Tusks and ears do not share the same pivot as the bundle of rice.
                if r:
                    for j in range(3+r*2):
                        with tr(-69,-132,1,rot=-53+10*j+q.s*6):
                            strand('M0 0L-13 -69','d6be55',3)
                            for a0 in range(4):
                                for s in SIDES:E(-13+s*6,-71+11*a0,5,9,'ffde77',D,1.7)
                    knot(-71,-127,2.4)
                if r==3:
                    shape('M-132 -155L-32 -136 -25 -78 -81 -58 -119 -87Z',grad(-88,-147,-73,-74,Rb,'8b3023'),G,3)
                    curl(-55,-90,1.15,-6,G,4)
            if i==48:
                for j in range(3+r):blade(-56+23*j,-119,.63+.056*r,-23-j*5,q.f,q.c,1)
                if r>=2:jade_harness(14,-106,1,4)
            if i==14 and r:
                for j in range(3+r):blade(-66+17*j,-134,.55+.1*r,-14+j*5,G,q.c,2)
                if r==3:
                    with tr(-54,-145,.94,rot=6*q.s):
                        strand('M0 0L7 -116',G,8);silk(4,-97,.76,-6+8*q.k,'c44b26',G,2);jewel(8,-114,12,q.f)
        legs(hips,False,q.a,1.36 if i==14 else 1.13,True,q.c,1.23,sprint=.8)
    # One foot strikes the ground like a drum.
    if i==28:
        with tr(0,-abs(q.s)*19-q.h*15,rot=4*q.sway):
            strand('M0 -91L-18 -56 12 -12',q.b,49)
            foot(9,1,2.38,q.c,5,True)
            E(-4,-146,113,107,grad(2,-235,11,-57,q.a,q.b,q.c),D,4.6)
            for sign in SIDES:
                with tr(sign*89,-142,sign,1,rot=6*q.sway):
                    E(14,0,35,69,q.c,G,6)
                    for j in range(4):
                        with tr(12+8*sin(j),-49+j*36,.6):
                            shape('M0 -29L-16 2 1 2 -8 33 26 -6 9 -6Z',G)
            E(-2,-97,77,40,q.b,D,4)
            for j in range(2+r):
                with tr(-58+j*34,-97,rot=8*q.k):
                    curl(18,14,.98,-17,q.f,5)
            if r:
                for s in SIDES:
                    with tr(125*s,-115,s,1,rot=15*q.k):
                        blade(0,0,.62+.14*r,46,G,q.c,2)
                        if r>=2:blade(-1,0,.71,81,q.f,q.c,2)
                        if r==3:blade(5,-10,.89,111,q.f,q.c,2)
    if i==42:
        # A hunched guardian of the stone gate. Broken shackles swing from its arms.
        for sign in SIDES:
            with tr(sign*43,-96,sign,1,rot=14*sign*q.s):
                strand('M0 0L14 28 -1 78',q.b,46)
                foot(0,91,1.84,q.c,0,True)
        shape('M-86 -79Q-130 -165 -64 -211Q19 -274 82 -174L64 -58Z',grad(-82,-180,42,-53,q.b,q.a,q.c))
        if r:
            for j in range(3+r):blaze(-54+j*18,-177,.65+.068*r,-26+j*11,G,q.a,q.c)
        for sign in SIDES:
            with tr(65*sign,-155,sign,1,rot=sign*(17*q.s-23*q.h+5*q.p)):
                shape('M-14 -7Q39 -40 66 26Q91 104 38 131L7 117 -4 54Z',grad(0,-6,17,121,q.a,q.b,q.c))
                shape('M17 79L72 71 73 97 19 107Z',q.c,G,3)
                for k in range(3):horn(20+k*17,117,-.28,154,V)
                for k in range(2+r):
                    with tr(67+k*15,78+11*sin(k*.8+q.s),1,rot=9*k):
                        E(0,0,12,8,None,D,8);E(0,0,12,8,None,G,4)
                if r>=2:
                    for j in range(2):blade(36,19+j*18,.58,51+j*29,q.f,q.c,1)
    # Heads, masks and species-specific mane.
    hx,hy,k={14:(69,-154,1.03),23:(62,-92,.93),28:(10,-187,1.24),38:(73,-187,1.03),42:(8,-185,1.04),48:(83,-201,.93)}[i]
    with tr(hx+17*q.h,hy+q.s*5+q.p*12-11*q.h,k,rot=q.k*5+q.arc*(13 if i==14 else -8)):
        if i in (14,38,48,42):
            for j in range(6):
                blade(-35,-36+j*16,.68+.04*r,-21-j*24, G if i==14 else q.f if i!=38 else V, q.c if i!=48 else 'd25c26',1)
        for s in SIDES:
            with tr(s*52,-25,s,1,rot=s*(q.k*8+5)):
                if i==23:
                    shape('M-10 1L59 -50Q73 -18 33 5Z',q.a)
                    leaf(3,-3,55,-35,10,q.f,5)
                else:
                    shape('M-8 -6Q11 -32 73 -16Q59 15 -1 5Z',q.a)
                    leaf(5,-4,66,-12,13,q.f,2)
            if i==28:
                with tr(s*44,-41,s,1,rot=7*s):
                    shape('M-4 7Q36 0 82 -28L68 -36 115 -67Q121 -4 24 39Z',grad(-6,0,80,6,q.b,G,V))
                    if r:curl(80,-12,.69,-65,q.c,3.3)
            if i==38:antler(s*40,-31,-s*(.76+.1*r),11*s,G,r>=3)
            if i==42:horn(s*52,-34,s*(1.15+r*.12),29*s,G,1)
            if i==48:
                antler(6+s*29,-39,-s*(.8+.08*r),-17*s,G)
                if r>=1:blade(2+s*41,-47,s*.67,27*s,q.f,q.b,1)
        if i==14:horn(27,-52,1.5+.27*r,24+8*q.arc,G)
        if i==48:horn(47,-40,.73+.15*r,14,q.f)
        d={14:'M-74 8L-72 -48 -31 -76 37 -60 81 -38 86 18 47 68 -42 50Z',
           23:'M-80 -7Q-78 -57 -16 -60Q52 -71 75 -9Q122 56 39 66Q-63 82 -80 -7Z',
           28:'M-77 14Q-102 -75 -4 -76Q87 -73 81 14Q76 75 0 71Q-62 71 -77 14Z',
           38:'M-74 5Q-65 -76 3 -65Q68 -63 81 14L99 40Q59 55 -18 54L-80 29 -66 24Z',
           42:'M-73 -2L-61 -52 -17 -68 54 -51 75 5 62 44 9 91 -48 58Z',
           48:'M-57 7Q-68 -61 7 -63Q70 -56 78 -11L111 14 96 52 11 51 -64 32Z'}[i]
        shape(d,grad(-33,-67,41,64,q.b,q.a,V if i in (38,23) else q.b))
        if i==14:
            shape('M-68 -47L-7 -71 58 -46 77 -12 18 -24 -60 -3Z','263653',G,3)
            L('M-44 -18L-26 -4 M45 -29L71 -12 M-37 9L-19 17',G,3)
            jewel(6,-42,12,M if r>=1 else G)
            if r>=2:
                for s in SIDES:blade(s*55,-7,s*.55,70*s,G,q.c,2)
        if i==48:
            shape('M-6 20Q54 -14 113 9Q127 51 69 49L15 43Z',V)
            E(97,19,13,8,q.c);L('M73 36L99 33',D,2)
            eye(21,-7,1.47,q.f,1,-7,'almond')
            scales(-55,-38,2,4,.78,11,G,2)
            strand('M53 31C62 78 137 71 128 39',G,3)
            if r>=2:strand('M60 41Q45 68 73 80L49 102',q.f,6)
            if r==3:
                for s in SIDES:blade(0,-23,s*.85,19*s,q.f,q.b,2)
        else:
            for s in SIDES:
                x=(5 if i in (28,42) else 17)+s*(43 if i in (28,42) else 32)
                eye(x,-4,1.1 if s<0 or i in (42,28) else .92,q.f,-s,-s*4,'fierce' if i in (14,42,28) else 'round' if i==23 else 'almond')
            if i==23:
                E(44,29,45,29,'f69173',D,3)
                for s in SIDES:
                    E(44+s*19,27,5,10,q.c)
                    horn(41+s*39,45,s*(.49+r*.085),s*12,V,1)
                    if r>=2:charm(-5+s*50,50,.73,'c13d29',12*q.k)
            elif i==38:
                E(26,21,11,6,q.b);L('M8 30Q23 37 26 24Q38 37 49 27',D,2.6)
                eye(9,-42,.64,q.f,1,-8,'almond')
                if r>=1:charm(17,52,.96,'38918d',7*q.s)
            else:
                x=9 if i!=14 else 32
                E(x,31,48,28,'495e82' if i==14 else q.b,D,3)
                for s in SIDES:E(x+s*17,27,7,9,D)
                if i==28:
                    O(x,49,17,None,D,10);O(x,49,17,None,G,5)
                    if r>=1:drop(2,-42,12,G)
                    if r==3:blaze(-6,-47,.72,-15,G,q.a,q.c)
                if i==42:
                    for s in SIDES:
                        horn(42*s,44,s*(.44+r*.07),163,V)
                    if r>=1:eye(1,-42,.7,G,1,13,'fierce')
                    if r==3:legacy.fangMask(2,-77,.87,-3)
                if i==14:
                    if r:charm(21,56,.87,q.f,8*q.k)


def mountain_warden():
    """Lu Wu, the human-faced guardian, framed by a tiger's ruff."""
    r=q.r
    for s in SIDES:
        with tr(0,0,s,1):
            E(59,-29,21,22,G,D,3)
            E(59,-29,12,13,q.c)
    d='M-56 -21Q-42 -64 8 -60Q63 -60 67 -4Q71 37 13 56Q-47 43 -56 -21Z'
    shape(d,grad(-31,-42,21,54,'d78653','ffe2b3',V))
    for s in SIDES:
        eye(8+s*29,-2,.86,q.f,-s,s*5,'almond')
        with tr(8,0,s,1):
            shape('M10 -17L39 -38 59 -33 39 -28Z',q.c,D,1.3)
            L('M28 15L48 7 M29 21L43 19',Rb,2.6)
            if r:
                blade(50,-4,.58,86,G,q.c,2)
    L('M9 6L5 14 12 14 M-3 28Q7 25 21 28',q.c,2.6)
    P('M-7 43L8 53 19 43 8 70Z',q.c)
    drop(8,-25,8,q.f)
    shape('M-62 -8Q-67 -73 4 -75Q75 -81 69 -13Q29 -34 6 -36L-44 -23 -49 -2Z',grad(0,-70,2,-24,q.b,q.c))
    L('M-52 -33Q11 -51 66 -25',G,4)

def winged_tiger():
    """Qiongqi's broad-striped brow and hinged saber teeth."""
    for s in SIDES:
        with tr(2,0,s,1):
            O(60,-46,29,q.a,D,3)
            O(61,-45,19,q.c)
            leaf(53,-28,75,-53,13,q.f,3)
    d='M-79 -20Q-72 -76 6 -61Q77 -70 84 -24L94 4 76 2 83 30 43 43 7 58 -38 49 -76 32 -64 12 -88 15Z'
    shape(d,grad(-33,-50,46,47,q.a,q.b,q.a))
    with clip(d):
        for s in SIDES:
            with tr(6,0,s,1):
                P('M92 -37L36 -28 96 -14 M94 -7L55 3 84 19 M84 27L37 17 71 40Z',q.c)
                leaf(10,-21,63,-36,16,V,5)
        P('M-4 -72L22 -71 6 -19Z M-23 -52L31 -54 5 -43Z M-13 -38L25 -42 6 -31Z',q.c)
    with tr(9,36,1,1+.63*q.h):
        E(0,0,35,22,q.c,D,2.5)
        E(0,7,22,9,Rb)
        for s in SIDES:
            with tr(0,0,s,1):
                shape('M19 -7Q18 18 31 37L39 -8Z',V)
    for s in SIDES:
        eye(9+s*35,-7,1.0,q.f,-s,10*s,'fierce')
        with tr(8,0,s,1):
            E(20,22,24,14,V,D,2)
            for j in range(3):O(20+j*5,20+j%2*6,1.6,q.c)
            L('M34 17L85 13 M37 25L81 36',V,2)
    shape('M-5 10L20 9 8 23Z',q.c)

