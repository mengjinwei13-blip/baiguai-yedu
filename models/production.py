"""Build the props in an isolated, factory-startup Blender process.
Run blender -b -t 4 --factory-startup --python models/production.py
"""
import bpy as b, math as m, sys
from pathlib import Path
from mathutils import Vector
from math import sin,cos,pi
root=Path(__file__).resolve().parent
out=root/'renders';out.mkdir(exist_ok=True)
print("Blender", b.app.version_string, b.data.filepath, list(b.data.objects))
if b.data.filepath or not b.app.background:raise RuntimeError('Build in a new factory-startup Blender process only')
s=b.data.scenes.new('百怪夜渡 · 建筑与器物')
b.context.window.scene=s
s.render.engine='CYCLES'
s.cycles.samples=6;s.cycles.use_denoising=False;s.cycles.max_bounces=2
s.render.resolution_percentage=100;s.render.resolution_x=s.render.resolution_y=768
s.view_settings.view_transform='Standard'
s.render.film_transparent=True
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
s.world=b.data.worlds.new('月下');s.world.color=(.15,.27,.4)
materials={}
def rgb(h):return [((int(h[k:k+2],16)/255)**2.2) for k in [0,2,4]]+[1]
for name,hex,light in [('wood','94381d',0),('red','cf3213',.11),('dark','321c25',0),('black','101f2a',0),('jade','208a7d',0),('tile','27525b',0),('bright','77b4aa',0),('gold','ef9c37',.16),('edge','ffdc80',.28),('white','feeed0',.15),('paper','ffc94b',1.4),('flame','ff6819',1.08),('stone','526073',0),('green','7bffc9',1.5),('azure','146485',.2),('sail','d99748',0)]:
 mat=materials[name]=b.data.materials.new(name);mat.diffuse_color=rgb(hex);mat.use_nodes=True
 node=mat.node_tree.nodes.get('Principled BSDF');node.inputs['Base Color'].default_value=rgb(hex)
 node.inputs['Emission Color'].default_value=rgb(hex);node.inputs['Emission Strength'].default_value=light
 node.inputs['Roughness'].default_value=.83
def link(o):C.objects.link(o);return o
def mesh(name,v,f,color,bev=0):
 me=b.data.meshes.new(name);me.from_pydata(v,[],f);me.update()
 o=link(b.data.objects.new(name,me));o.data.materials.append(materials[color])
 if bev:mod=o.modifiers.new('倒角','BEVEL');mod.width=bev;mod.segments=2
 return o
def box(name,x,y,z,w,d,h,color,bev=.015,angle=0):
 verts=[(i*w/2,j*d/2,k*h/2) for k in (-1,1) for j in (-1,1) for i in (-1,1)]
 o=mesh(name,verts,[(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6),(4,5,7,6),(2,3,1,0)],color,bev)
 o.location=(x,y,z);o.rotation_euler[1]=angle;return o
def tube(name,ps,r,c):
 d=b.data.curves.new(name,'CURVE');d.dimensions='3D';d.bevel_depth=r;d.bevel_resolution=1;d.use_fill_caps=True
 sp=d.splines.new('POLY');sp.points.add(len(ps)-1)
 for kt,pos in zip(sp.points,ps):kt.co=(*pos,1)
 o=link(b.data.objects.new(name,d));o.data.materials.append(materials[c]);return o
def lathe(name,x,y,z,profile,clr,n=16):
 verts=[(x+r*cos(j*2*pi/n),y+r*sin(j*2*pi/n),z+h) for h,r in profile for j in range(n)]
 fs=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(profile)-1) for j in range(n)]
 fs.extend([tuple(reversed(range(n))),tuple(range(len(verts)-n,len(verts)))])
 return mesh(name,verts,fs,clr)
def ball(x,y,z,r,c,a=1):return lathe('珠',x,y,z,[(r*sin(i*pi/10)*a,r*cos(i*pi/10)) for i in range(-5,6)],c)
def bell(x,y,z,k,clr='gold'):
 lathe('檐铃',x,y,z,[(-.28*k,.24*k),(-.13*k,.16*k),(.05*k,.15*k),(.09*k,.07*k)],clr,10)
 ball(x,y,z-.3*k,.06*k,'edge')
def lantern(x,y,z,k):
 def q(h):return z+k*h
 tube('绳',[(x,y,z),(x,y,q(-.31))],k*.016,'gold')
 ball(x,y,q(-.57),.255*k,'flame',1.4)
 for i in range(8):
  t=i*2*pi/8
  tube('骨',[(x+cos(t)*cos(a*.1)*.259*k,y+sin(t)*cos(a*.1)*.259*k,q(-.57+.36*sin(a*.1))) for a in range(-11,12)],.008*k,'red')
 for a in [-.23,-.93]:lathe('檀盖',x,y,q(a),[(-.04*k,.14*k),(.04*k,.14*k)],'gold',8)
 ball(x,y,q(-1.035),k*.063,'red')
 lathe('穗',x,y,q(-1.255),[(-.1*k,.068*k),(.16*k,.028*k)],'red')
 ball(x,y-.256*k,q(-.57),.087*k,'paper',1.54)
def roof(z,w,d,h,n):
 def pt(x,y):
  return (w*x*(.74+.26*abs(y)),y*d,z+h*(1-abs(y))**1.9 + (.48+.34*abs(y))*x**6*h*.67)
 box('檐枋',0,0,z-.05,w*1.64,d*1.43,.19,'wood')
 for x in [-.78,-.58,-.35,-.17,0,.17,.35,.58,.78]:
  for r in range(3):box('斗拱',x*w,0,z-.26+.09*r,.13+.18*r,d*(1.18+.14*r),.095,['gold','red','jade'][r])
 for a in [-1,1]:
  for i in range(-n,n):
   x=i/n;k=(i+1)/n
   verts=[pt(t,a*j/10) for j in range(11) for t in [x,k]]
   mesh('青瓦',verts,[(i,i+1,i+3,i+2) for i in range(0,20,2)],'tile' if i%2 else 'black',0)
   tube('瓦垄',[pt(x,a*j/11) for j in range(12)],w/(n*4),'tile' if i%3 else 'bright')
   X,Y,Z=pt(x,a);ball(X,Y,Z,w/n*.30,'gold' if i%3==0 else 'tile')
  for dh,clr in [(-.05,'black'),(-.135,'gold')]:
   tube('滴水',[(X,Y,Z+dh) for X,Y,Z in [pt(i/35,a) for i in range(-35,36)]],.055,clr)
  for j in [-1,1]:tube('垂脊',[pt(j,a*i/14) for i in range(15)],.069,'gold')
  x,y,z1=pt(a,-1);tube('翘角',[(x,y,z1),(x+a*.19,y,z1+.17),(x+a*.22,y,z1+.39)],.086,'tile')
  tube('坠链',[(x,y,z1-.04),(x,y,z1-.44)],.011,'gold');bell(x,y,z1-.47,.51)
  tube('鸱吻',[pt(a*.92,0),pt(a,0),(.82*a*w,0,z+h*1.59),(.80*a*w,0,z+h*1.84)],.105,'tile')
 tube('正脊',[pt(i/27,0) for i in range(-27,28)],.087,'gold')
def base(w,d):
 for j in range(3):box('须弥座',0,0,.087+j*.154,w-j*.34,d-j*.3,.18,['stone','black','stone'][j],.043)
def pillar(x,y,h):
 for z,w,hh,clr in [(.3,.63,.54,'stone'),(.56,.72,.1,'bright'),(.7,.5,.23,'black'),(h*.5+.34,.31,h-.72,'red'),(.95,.38,.11,'gold'),(h-.55,.4,.09,'gold'),(h-.4,.43,.14,'tile')]:
  lathe('丹柱',x,y,z,[(-hh/2,w*.5),(hh/2,w*.5)],clr,12)
def lattice(x,y,z,w,d,h):
 box('灯窗',x,y,z,w,d,h,'paper')
 for j in range(9):box('棂',x+w*(j/8-.5),y-d/2,z,.042,.05,h,'dark')
 for j in range(6):box('棂',x,y-d/2,z+h*(j/5-.5),w,.05,.055,'wood')
def gate():
 for a in [-1,1]:
  pillar(a*1.65,0,3.9)
  for j in [-1,1]:tube('斜撑',[(a*1.65,0,2.1),(a*1.65+j*.78,0,3.29)],.081,'wood')
  lantern(2.16*a,-.45,3.43,1.19)
 for z,w,d,h,c in [(3.24,5.81,.41,.16,'red'),(3.57,5.4,.38,.49,'jade'),(3.3,5.89,.45,.06,'gold'),(3.73,5.94,.45,.14,'red')]:box('横梁',0,0,z,w,d,h,c)
 for i in range(-7,8):box('菱花',i*.34,-.208,3.53,.19,.037,.19,'gold',angle=.785)
 roof(4.05,3.38,1.03,.8,19)
 for w,d,h,c in [(1.85,.23,.92,'gold'),(1.76,.33,.8,'black'),(1.6,.36,.75,'tile')]:box('匾',0,-.85,3.67,w,d,h,c)
 for j in range(-2,3):box('祥云',j*.29,-1.05,3.67,.17,.038,.17,'edge',angle=.785)
def temple():
 base(4.79,3.9)
 for a in (-1,1):
  for y in (-1.1,1.1):pillar(a*1.69,y,3.34)
  lattice(a*1.15,-.77,1.99,.79,.1,1.31)
  lantern(a*1.84,-1.71,3.25,1.06)
  box('幡',a*.755,-1.02,1.92,.28,.1,1.85,'red')
  for j in range(6):box('咒',a*.755,-1.08,1.29+j*.27,.11,.018,.12,'gold',angle=.78)
 box('祠台',0,0,1.77,3.29,1.5,2.64,'dark')
 box('门额',0,-.81,2.99,3.16,.19,.23,'red')
 box('殿门',0,-.87,1.64,1.25,.12,2.32,'wood')
 for j in range(-2,3):box('棂',j*.24,-.97,1.7,.053,.12,2.19,'dark')
 for z in [1,2.59]:box('横梁',0,-1.03,z,1.34,.12,.16,'gold')
 box('菱',0,-1.09,1.89,.71,.12,.71,'gold',angle=.785)
 box('青玉',0,-1.16,1.89,.6,.12,.6,'tile',angle=.785)
 ball(0,-1.28,1.89,.21,'green')
 roof(3.57,2.73,1.965,1.29,16)
 lathe('宝顶',0,0,4.86,[(0,.31),(.3,.11),(.44,.2),(.76,.0)],'gold',12)
def post():
 base(1.48,1.38)
 lathe('灯柱',0,0,0,[(.45,.39),(.65,.22),(1.39,.17),(1.58,.44)],'tile',8)
 box('底',0,0,1.57,1.12,1.08,.12,'gold')
 box('灯',0,0,2.11,.86,.83,1.04,'paper')
 for a in (-1,1):
  for t in (-1,1):box('骨',a*.45,t*.45,2.11,.09,.09,1.12,'red')
 for j in range(7):box('棂',0,0,1.73+.14*j,.92,.92,.027,'wood')
 roof(2.84,.967,.79,.58,7)
 ball(0,0,3.46,.146,'edge')
def chest():
 box('宝匣',0,0,.43,2.1,1.34,.86,'red',.07)
 for j in range(-3,4):box('贴金',j*.25,-.68,.41,.14,.08,.14,'gold',angle=.785)
 for j in range(10):
  a=(j+.5)*pi/10
  t=box('盖',0,.64*cos(a),.86+.54*sin(a),2.11,.23,.09,'red' if j%2 else 'wood');t.rotation_euler[0]=a-pi/2
 for a in (-.9,.9):
  box('箍',a,0,.41,.19,1.39,.84,'gold')
  tube('箍',[(a,.69*cos(j*pi/18),.86+.6*sin(j*pi/18)) for j in range(19)],.105,'gold')
 for z in [.09,.81,.93]:box('金边',0,0,z,2.16,1.45,.09,'gold')
 box('锁',0,-.77,.79,.42,.08,.42,'black',angle=.785)
 ball(0,-.836,.79,.18,'edge')
def burner():
 for j in range(3):
  a=j*2*pi/3-pi/2
  tube('兽足',[(.61*cos(a),.61*sin(a),.54),(.68*cos(a),.68*sin(a),.22),(.73*cos(a),.73*sin(a),.08)],.113,'gold')
 lathe('鼎',0,0,.28,[(0,.58),(.08,.8),(.49,1.02),(.71,.97),(.89,.85),(.97,1.08),(1.12,1.07)],'tile',24)
 for h,r in [(.44,.84),(.71,1.015),(1.2,1.08),(1.37,1.075)]:
  lathe('云雷纹',0,0,h,[(-.04,r),(.04,r)],'gold',36)
 for j in range(16):
  a=j*pi/8;ball(.974*cos(a),.974*sin(a),.94,.115,'gold',1.32)
 for a in [-1,1]:tube('耳',[(a*.9,0,1.24),(a*1.34,0,1.34),(a*1.33,0,1.89),(a*.85,0,1.71),(a*.84,0,1.31)],.083,'gold')
 lathe('灵泉',0,0,1.38,[(0,.97),(.04,.95)],'green')
 for j in range(-1,2):
  t=box('香',.32*j,0,1.85,.049,.049,1.35,'red',angle=j*.19)
  ball(.446*j,0,2.5,.063,'paper')
def boat():
 def p(i,j,k):
  return (i*3.46,j*(1-i*i*.928)*(.72+.034*k),.126*k+i**4*.835)
 for j in [-1,1]:
  for h in range(8):
   verts=[p(i/16,j,k) for i in range(-16,17) for k in [h,h+1]]
   mesh('舷板',verts,[(i,i+1,i+3,i+2) for i in range(0,64,2)],['dark','wood','wood','red','red','wood','gold','dark'][h])
   tube('镶边',[p(i/16,j,h) for i in range(-16,17)],.03,'gold' if h in (7,2) else 'wood')
 for i in range(-16,16):
  mesh('船板',[p(x/16,d,6) for x,d in [(i,-1),(i,1),(i+1,1),(i+1,-1)]],[(0,1,2,3)],'wood')
 for j in range(23):
  a=j*pi/22;box('篷',-.98,cos(a)*.97,sin(a)*1.36+1.1,2,.161,.161,'sail' if j%2 else 'wood')
 for i in range(-2,3):
  tube('箍',[(-.98+i*.52,cos(j*pi/46),sin(j*pi/46)*1.43+1.1) for j in range(47)],.053,'dark')
 tube('挑杆',[(-2.61,0,1.1),(-2.65,0,2.94),(-3.1,0,3.15)],.047,'black')
 lantern(-3,0,3.066,.81)
 tube('桨',[(-1.4,-.81,1.31),(-3.48,-1.23,.11)],.05,'gold')
def lens(name,kind,location,energy,color,size):
 data=b.data.lights.new(name,kind);o=b.data.objects.new(name,data);s.collection.objects.link(o)
 o.location=location;o.rotation_euler=(-Vector(location)).to_track_quat('-Z','Y').to_euler();data.energy=energy;data.color=color
 data.size=size
lens('灯','AREA',(-4,-6,8),899,(1,.754,.51),5)
lens('清辉','AREA',(3,2,7),1100,(.52,.91,1),4)
ca=b.data.cameras.new('正交');camera=b.data.objects.new('正交',ca);s.collection.objects.link(camera);s.camera=camera;ca.type='ORTHO'
sets=[(gate,2.83,8.6),(temple,2.67,7.12),(post,1.87,4.54),(chest,.73,2.8),(burner,1.26,3.56),(boat,1.45,8.02)]
collections=[]
for i,(fn,z,scale) in enumerate(sets):
 C=b.data.collections.new(fn.__name__);collections.append(C);s.collection.children.link(C);fn()
 if i>0:C.hide_render=True;C.hide_viewport=True
def focus(i,z,scale):
 ca.ortho_scale=scale;v=Vector((4 if i not in [0,5] else -1.7,-19,6.8 if i!=0 else 3))
 camera.location=Vector((0,0,z))+v;camera.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
focus(0,*sets[0][1:])
b.context.view_layer.update()
s.render.filepath='//renders/'
s.render.threads_mode='FIXED';s.render.threads=4
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'渡口器物.blend'),compress=True)
for i,(fn,z,scale) in enumerate(sets):
 for j,collection in enumerate(collections):
  collection.hide_render=j!=i;collection.hide_viewport=j!=i
 focus(i,z,scale)
 s.render.filepath=str(out/(fn.__name__+'.png'))
 b.context.view_layer.update();b.ops.render.render(write_still=True,scene=s.name)
print('baked',len(sets),'models')
