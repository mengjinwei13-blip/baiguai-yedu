"""Animated hand-folded river lantern. Render in a new factory Blender, not in the user's scene."""
from pathlib import Path
import bpy as b
from math import sin,cos,pi
from mathutils import Vector
root=Path(__file__).resolve().parent
if b.data.filepath or not b.app.background:raise RuntimeError('Run in isolated Blender')
# Reuse the model library's colour handling and geometric helpers, without touching its scene file.
lib=(root/'production.py').read_text('utf8')
exec(compile(lib[:lib.index('sets=[')],str(root/'production.py'),'exec'))
s.name='百怪夜渡 · 莲灯归舟'
C=b.data.collections.new('河灯 · 铜丝与彩纸')
s.collection.children.link(C)
s.render.resolution_x=508;s.render.resolution_y=508;s.render.resolution_percentage=100
s.cycles.samples=24;s.cycles.use_denoising=True;s.cycles.max_bounces=2
s.render.threads_mode='FIXED';s.render.threads=4
s.render.fps=16
s.frame_start=1;s.frame_end=48
s.world.color=(.11,.16,.26)
s.view_settings.view_transform='AgX';s.view_settings.exposure=-.52
def pigment(name,color,light=.12):
 mat=materials[name]=b.data.materials.new(name)
 mat.diffuse_color=rgb(color);mat.use_nodes=True
 node=mat.node_tree.nodes.get('Principled BSDF')
 node.inputs['Base Color'].default_value=rgb(color)
 node.inputs['Emission Color'].default_value=rgb(color)
 node.inputs['Emission Strength'].default_value=light
 node.inputs['Roughness'].default_value=.64
for n,h,k in [('coral','ff7240',.44),('rouge','c42c39',.43),('pink','ffbb7b',.43),('cell','ffd689',1.5),('lime','ffffbe',4.5),('rim','ffe397',1.5),('deep','122d38',.08)]:pigment(n,h,k)
plate=link(b.data.objects.new('随波 · 灯托',None))
def parented(o,p=plate):o.parent=p;return o
def ring(h,r,w,color):
 return parented(tube('灯环',[(r*cos(k*pi/32),r*sin(k*pi/32),h) for k in range(65)],w,color))
holder=parented(lathe('漆木舟',0,0,.02,[(0,.45),(.07,.66),(.17,.97),(.23,1.07),(.26,1.05),(.24,.46)],'deep',40))
for h,r,w,k in [(.13,.8,.023,'gold'),(.22,1.06,.035,'edge'),(.26,1.03,.01,'rim'),(.38,.62,.028,'gold'),(.51,.41,.039,'rim')]:ring(h,r,w,k)
for j in range(20):
 a=j*pi/10
 parented(ball(.92*cos(a),.92*sin(a),.178,.045,'rim',.77))
def petal(r,angle,index):
 hinge=parented(link(b.data.objects.new('折扇 · 瓣根',None)))
 hinge.rotation_euler.z=angle
 hinge.location=(r*cos(angle),r*sin(angle),.27+.048*index)
 length=[1.12,1.23,1.34][index]
 width=[.47,.49,.52][index]
 def pt(t,u):
  # Longitudinal creases, receding side edges, upturned point.
  f=sin(pi*(.87*t+.13))**.76
  return (t*length-.13*abs(u)*f,u*f*width,.19*t**3+.125*abs(u)*f-.11*sin(pi*t))
 verts=[pt(i/18,j/4) for i in range(19) for j in range(-4,5)]
 faces=[(a,a+9,a+10,a+1) for i in range(18) for j in range(8) for a in [i*9+j]]
 o=parented(mesh('绢纸',verts,faces,'rouge'),hinge)
 for k in ['coral','pink','cell','rim']:o.data.materials.append(materials[k])
 for i,p in enumerate(o.data.polygons):
  t,j=divmod(i,8);p.material_index=min(4,(index>0)+(t<11)+(t<5)+(j in (3,4)))
 for j in [-1,0,1]:
  parented(tube('描金', [pt(i/18,j) for i in range(19)],.011 if j else .006,'rim' if j else 'edge'),hinge)
 for m in [-1,1]:
  parented(tube('折痕',[pt(i/18,m*sin(pi*i/19)*.57) for i in range(16)],.007,'gold'),hinge)
 for f,opening in [(1,0),(7+index*3,0),(31+index*5,1),(48,1)]:
  hinge.rotation_euler.y=-(1.38-index*.036-opening*(1.27-.264*index))
  hinge.keyframe_insert(data_path='rotation_euler',frame=f)
for i in range(3):
 for j in range(8):petal(.76-.192*i,pi/4*(j+i*.5),i)
parented(lathe('烛',0,0,.3,[(0,.21),(.42,.2),(.52,.18)],'cell',18))
parented(tube('芯',[(0,0,.77),(.03,0,.95)],.029,'deep'))
flame=parented(lathe('灯芯 · 火光',0,0,0,[(0,.014),(.08,.134),(.23,.155),(.48,.088),(.76,.006)],'lime',16))
for v in flame.data.vertices:v.co.x+=.13*v.co.z**2+.074*sin(v.co.z*7)
for j in range(8):
 a=j*pi/4
 parented(tube('蕊',[(.29*cos(a),.29*sin(a),.38),(.328*cos(a),.328*sin(a),.95)],.008,'edge'))
 parented(ball(.328*cos(a),.328*sin(a),.95,.039,'paper'))
glow=b.data.lights.new('烛照','POINT');glow.energy=58;glow.shadow_soft_size=.34;glow.color=(1,.24,.038)
light=parented(link(b.data.objects.new('灯光',glow)))
light.location=(0,0,1.13)
for f in range(1,50,2):
 t=(f-1)/47
 plate.rotation_euler=(.055*cos(t*6.28),.072*sin(t*6.28),t*2.35-.83)
 plate.keyframe_insert(data_path='rotation_euler',frame=f)
 flame.location=(0,0,.86+.028*cos(t*43))
 flame.scale=(1+.14*cos(t*21),1,.89+.12*cos(t*41)+t*.29)
 flame.rotation_euler=(.06*cos(t*17),.21*sin(t*13),0)
 for d in ['location','scale','rotation_euler']:flame.keyframe_insert(data_path=d,frame=f)
 glow.energy=24+48*t+10*sin(35*t)
 glow.keyframe_insert(data_path='energy',frame=f)
ca.ortho_scale=4.4
camera.location=(.4,-10,5.8)
camera.rotation_euler=(Vector((0,0,.64))-camera.location).to_track_quat('-Z','Y').to_euler()
s.frame_set(32)
s.render.filepath='//bloom/lit'
s.render.use_persistent_data=True
b.context.preferences.filepaths.save_version=0
b.context.view_layer.update()
b.ops.wm.save_as_mainfile(filepath=str(root/'莲灯归舟.blend'),compress=True)
b.ops.render.render(animation=True,scene=s.name)
