"""Drawing and key-pose primitives for the Yedu familiars.

All bodies are redrawn as articulated vectors at each key pose. Origins are
on the ground, positive x points to the opponent and negative y points up.
"""
from base import *
from actors import bell, tag, knot, lamp, flame, fish
import fauna as legacy

D='122033'; G='ffcb6d'; V='fff4d8'; M='abf9d5'; K='132432'; Rb='e5392c'
SIDES=(-1,1)
artists={}
def paints(*ids):
    def add(fn):
        for i in ids:
            if i in artists:raise ValueError('duplicate species '+str(i))
            artists[i]=fn
        return fn
    return add

class Brush:
    def set(self,i,star,key,phase):
        self.id=i; self.r=star
        self.a,self.b,self.c,self.f=legacy.PALETTES[i].split()
        self.evo=star/3
        self.walk=key=='w'
        self.t=phase*2*pi if self.walk else 0
        self.p=phase if key=='p' else 0
        self.h=phase if key=='a' else 0
        self.s=self.wave()
        self.k=self.wave(pi/2)
        self.arc=self.h-self.p
        self.flare=math.sin(pi*.7*self.h)+self.p*.36
        self.gait=self.k+.52*self.s
        self.sway=self.s+1.18*self.h-1.04*self.p
        self.breath=(1-cos(self.t*2))*.5
        self.eyes=1-.46*self.p+.055*self.h
        # Keep the random sequence local to each species, identical across poses.
        seed(9000+i)
        legacy.idx=i;legacy.A=self.a;legacy.B=self.b;legacy.C=self.c;legacy.F=self.f
        legacy.coat=grad(-112,-128,80,-15,self.a,self.a,self.b)
    def wave(self,offset=0,freq=1):
        return sin(self.t*freq+offset) if self.walk else 0
q=Brush()

@contextmanager
def pivot(x,y,rot=0,sx=1,sy=None,dx=0,dy=0):
    """Rotate the drawing around one anatomical joint, in local coordinates."""
    with tr(x+dx,y+dy,sx,sy,rot):
        c.translate(-x,-y)
        yield

def shape(d,f,b=D,w=3.1):
    P(d,f,b,w)
def strand(d,f=G,w=7,edge=D):
    L(d,edge,w+4);L(d,f,w)
def drop(x,y,r=10,f=M,angle=0):
    with tr(x,y,r/17,rot=angle):
        shape('M0 -33Q-4 -25 -12 -12C-34 22 31 27 13 -10Z',grad(0,-23,4,13,V,f,q.b),D,2.5)
        leaf(-7,-6,-2,-16,4,V,-1)
def jewel(x,y,r=10,f=G,edge=D):
    b=mix(f,D,.3)
    O(x,y,r,radial(x-.34*r,y-.48*r,r*1.56,V,f,b),edge,2.3)
    O(x-r*.25,y-r*.39,r*.27,V)
    with tr(x,y,r/10):
        leaf(5,6,8,-2,1.55,V,-1.2)
def orb(x,y,r=17,f=M,halo=.37):
    glow(x,y,r*2.1,f,halo)
    O(x,y,r,radial(x-r*.28,y-r*.42,1.45*r,'ffffff',f,a(f,.24),q.b),V,2)
    spark(x-r*.27,y-r*.4,r*.53,V)
    O(x+r*.42,y+r*.34,r*.10,V)
def charm(x,y,size=1,hue=Rb,angle=0,n=4):
    with tr(x,y,size,rot=angle):
        for z in range(n):
            O(0,6*z,3.7,G,D,1.3)
        with tr(0,n*6):
            shape('M0 -5Q-17 13 -10 31L-6 25 -3 34 4 29 9 33Q14 17 0 -5Z',grad(0,1,0,31,G,hue,hue),D,2)
            L('M-2 4L-5 26 M1 7L3 29',G,1.6)
            jewel(0,0,6.5,hue)
def eye(x,y,s=1,f=None,side=1,tilt=-3,mood='soft',sx=1):
    """Glossy eyes with movable lids and directional pupils."""
    hue=f or q.f
    with tr(x,y,s*side*sx,s*q.eyes,tilt):
        if mood=='closed':
            L('M-18 1Q1 15 18 -2',D,4);L('M-15 3L-20 0M-13 5L-18 5',D,2);return
        if mood=='fierce':
            rim='M-23 -13Q-6 -5 19 -8Q13 14 -4 13Q-20 12 -23 -13Z'
            lash='M-31 -25Q-14 -12 22 -12L18 -5Q-10 -3 -23 -11Z'
        elif mood=='round':
            rim='M-19 -6Q-17 -20 1 -20Q19 -19 19 -1Q18 18 1 18Q-18 17 -19 -6Z'
            lash='M-26 -14L-21 -13Q-13 -30 10 -19Q-11 -23 -19 -7Z'
        elif mood=='almond':
            rim='M-22 -12Q-8 -12 1 -10Q15 -10 21 0Q10 11 -5 10Q-19 7 -22 -12Z'
            lash='M-31 -19L-23 -15 -25 -21Q-20 -13 4 -13Q16 -12 21 0Q13 -7 -8 -8L-19 -8Z'
        else:
            rim='M-19 -10Q-6 -25 11 -15Q21 -9 16 4Q11 17 -3 16Q-18 13 -19 -10Z'
            lash='M-27 -18L-19 -15 -22 -25Q-18 -16 -11 -18Q10 -26 18 -9Q4 -23 -18 -8Z'
        shape(rim,'fff9dd',D,2.6)
        dx=2.5*side
        with clip(rim):
            O(dx,-2,14.8,D);O(dx,-1,12.5,grad(0,-9,0,13,D,mix(hue,D,.26),hue))
            E(dx+1*side,-5,7.7 if mood!='fierce' else 4,12,D)
            leaf(dx-6,8,dx+9,6,4,hue,5)
            O(dx-4.5,-7.5,4.9,'ffffff');O(dx+5,-2,1.9,V);O(dx-4,8,1.7,V)
        P(lash,D)

def scales(x,y,cols,rows,s=1,angle=0,f=G,w=1.8):
    with tr(x,y,s,rot=angle):
        for j in range(rows):
            for i in range(cols):
                with tr(21*i+(j%2)*10,12*j):
                    P('M-11 -6Q-9 3 0 7Q10 3 11 -6Q0 1 -11 -6Z',a(D,.24))
                    L('M-10 -4Q-8 4 0 7Q9 3 10 -4',f,w)
def blade(x,y,scale=1,angle=0,f=M,col=None,mode=0):
    """A ribbed fin, plume or leaf. The attachment point is at its narrow root."""
    with tr(x,y,scale,abs(scale),angle):
        b=col or q.b
        d=['M0 0Q-54 -39 -37 -122Q-15 -91 9 -76Q28 -45 0 0Z',
           'M-3 0Q-31 -21 -38 -63L-23 -55Q-50 -94 -20 -138Q-17 -104 1 -82L17 -104Q26 -46 0 -1Z',
           'M0 0L-19 -32 -32 -91 -18 -140 11 -88 18 -50Z',
           'M-3 1Q-18 -61 -75 -111Q-12 -105 2 -75Q-8 -120 14 -137Q44 -59 -3 1Z'][mode]
        shape(d,grad(0,-131,12,-10,V,f,b))
        with clip(d):
            P('M-51 -101Q-16 -41 26 -66L36 -48Q-15 -15 -51 -101Z',a(f,.84))
            L('M-46 -73Q-12 -34 27 -55 M-50 -82Q-12 -43 25 -62',G,2.4)
            leaf(-2,-4,-18,-133,3,V,6)
def wing(x,y,s=1,angle=0,f=None,b=None,n=6,tipped=0,span=1):
    """Fan of overlapping flight feathers with a separate thumb and knuckle."""
    f=f or q.a;b=b or q.b
    with tr(x,y,s*span,abs(s),angle):
        for j in range(n):
            with tr(-3*j,1.5*j,1-j*.06,rot=-j*9.6):
                d='M7 8Q-36 18 -104 -30Q-166 -71 -172 -136Q-145 -108 -96 -91Q-30 -69 7 8Z'
                shape(d,grad(-165,-109,0,0,V if tipped else f,f if tipped else b,b,q.c),D,2.9)
                with clip(d):
                    P('M-201 -152L-82 -119 -118 -70 -125 -93 -149 -72Z',q.f if j%2 else f)
                    L('M-169 -126Q-92 -37 -11 -8',G,2.3)
                    if tipped==2:
                        E(-113,-72,15,11,q.c,G,2.4);jewel(-114,-74,6.2,q.f)
        for j in range(4):
            with tr(-10,-7,.86-j*.07,rot=-17*j):
                shape('M15 11Q-49 19 -75 -63Q-8 -63 15 11Z',grad(-55,-54,14,2,f,b),D,2.4)
                leaf(2,-4,-62,-51,8,G,-6)
        shape('M20 10Q-9 30 -43 -6Q-15 -9 -26 -23Q14 -23 20 10Z',f)
        L('M-29 -5Q-3 13 5 5Q12 -6 1 -8Q-6 -6 1 -1',b,3)
def blaze(x,y,scale=1,angle=0,tip='ffea81',body='ef3922',shade='98222a'):
    with tr(x,y,scale,abs(scale),angle):
        shape('M-4 0Q-64 -7 -72 -79L-48 -62Q-85 -108 -31 -157Q-42 -110 -18 -96L-4 -124Q-10 -92 19 -69L24 -89Q40 -36 -4 0Z',grad(0,-145,-14,-4,tip,body,shade),D,2.6)
        P('M-7 -7Q-45 -21 -49 -57L-24 -40Q-53 -79 -33 -112Q-32 -79 -6 -62L4 -81Q24 -52 -7 -7Z',tip)
        leaf(-8,-16,-15,-52,11,V,-10)
def crown(x,y,k=1,angle=0,hue=None,height=1,n=3):
    hue=hue or q.f
    with tr(x,y,k,k*height,angle):
        for j in range(n):
            with tr((j-(n-1)/2)*16,0,1-abs(j-(n-1)/2)*.1,rot=(j-(n-1)/2)*19):
                shape('M0 7L-13 -13 -8 -34 0 -57 9 -30 14 -13Z',grad(-10,-18,9,-16,'cc6c33',V,G),D,2.5)
                P('M0 -8L-6 -21 0 -46 6 -21Z',hue)
        shape('M-35 -12Q0 -5 35 -12L32 5Q0 15 -34 5Z',grad(0,-11,0,8,V,G,'c05e36'),D,2.8)
        jewel(0,-5,11,hue)
def silk(x,y,scale=1,angle=0,hue=Rb,edge=G,form=0):
    with tr(x,y,scale,abs(scale),angle):
        d=['M0 -9C-89 18 -84 -70 -167 -41Q-196 -32 -213 -9Q-159 -35 -122 -13Q-50 35 2 6Z',
           'M-7 -12C-74 -5 -91 -94 -169 -82Q-238 -69 -220 -102Q-253 -57 -181 -56Q-140 -54 -131 -38L-146 -37Q-72 20 -4 7Z',
           'M-2 -12C-49 6 -86 -34 -124 -14Q-167 11 -209 -2Q-167 49 -108 19Q-70 5 -30 17L1 8Z'][form]
        shape(d,grad(-217,-43,0,11,mix(hue,G,.34),hue,mix(hue,D,.44),hue),D,2.4)
        with clip(d):
            L(['M-207 -14C-120 -87 -90 38 5 -4','M-223 -97C-249 -44 -165 -93 -120 -50Q-48 -1 -3 -7','M-217 -9C-144 52 -100 -36 -56 -8L-2 -2'][form],edge,2.7)

def curl(x,y,k=1,a0=0,colour=G,w=3):
    with tr(x,y,k,abs(k),a0):L('M0 0C-38 -1 -38 -37 -14 -32C3 -28 -5 -11 -17 -16Q-22 -18 -18 -23',colour,w)
def spangles(x,y,rx,ry,n,tint=G,angle=0,maxsize=9):
    for j in range(n):
        h=j*2.39996+angle
        spark(x+cos(h)*rx*(j%3*.12+.75),y+sin(h)*ry*(1-j%2*.21),maxsize*(.43+j%4*.2),tint)
def horn(x,y,k=1,r=0,f=G,kind=0):
    with tr(x,y,k,abs(k),r):
        d=['M-14 4Q8 -28 10 -106Q52 -59 18 1Q4 10 -14 4Z',
           'M-14 0Q70 -35 39 -95Q110 -63 50 -9Q13 16 -14 0Z',
           'M-21 4L0 -37 -11 -43 17 -105 25 -58 36 -62 17 2Q-2 12 -21 4Z'][kind]
        shape(d,grad(23,-96,3,8,V,f,'b76641'))
        with clip(d):
            for j in range(4):
                with tr(0,-9-j*9,rot=15+10*kind):L('M-19 -4Q30 8 76 -7',D if j!=3 else V,2.6)
            leaf(1,0,32,-96,6,V,-6)
def antler(x,y,k=1,r=0,f=G,flowers=False):
    with tr(x,y,k,abs(k),r):
        d='M0 0Q-10 -42 -43 -54Q-73 -68 -65 -110 M-29 -45Q-14 -69 -25 -94 M-47 -55Q-84 -57 -89 -84 M-17 -31Q8 -44 9 -69'
        L(d,D,14);L(d,f,9);L(d,V,2.5)
        for u,v in ((-25,-94),(-65,-110),(-89,-84),(9,-69)):
            if flowers:
                for t in range(5):
                    with tr(u,v,1,rot=t*72):E(0,-6,5,7,q.f,D,1.5)
            jewel(u,v,4.5,f)

