# Family portrait of the whole cast. blender -b --factory-startup -P blender3d/cast.py -- outdir width height
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import *
from shots_add import tag
from bpy_extras.object_utils import world_to_camera_view as wv
import lib,json
a=sys.argv[sys.argv.index('--')+1:]; out=os.path.abspath(a[0]); w,h=int(a[1]),int(a[2])
lib._m.clear(); reset(); setup(w,h,'#8a7a78',.55,4,40); loft_room(); warm(1.1); area((0,-9,7),(0,0,4),700,'#ffe0b8',4)
migz=Person((0,-1.2,0)); nanay=Person((-2.35,-.3,0),10,**MOM); boy=Person((2.55,-.5,0),-14,**BOY)
lolo=Person((-3.1,2.6,4.05),8,skin='#9a5f3c',hair='#cfc9c0',shirt='#5f7f8f',style='extra',seed=41,wide=1.02,jaw=.95)
lola=Person((-.1,2.7,4.1),0,skin='#b9794f',hair='#d9d4cc',shirt='#8d6aa0',style='mom',seed=42,wide=1.0,jaw=.88)
kon=Person((3.0,2.8,4.0),-10,skin='#a5663f',shirt='#3a4258',style='extra',seed=31,wide=1.12,jaw=1.15); box(9.4,2.2,3.9,paint('#6f5038',1,.15),None,(0,2.8,.2))
migz.pose(lean=3,tilt=5,nod=-3,mouth='grin',brow=(.04,.22),blink=.1,L=(12,0,14,0),A=(12,0,14,0))
nanay.pose(lean=2,tilt=6,yaw=-4,mouth='grin',brow=(.08,.08),blink=.25,L=(10,0,12,0),A=(10,0,12,0))
boy.pose(lean=5,tilt=-10,nod=-6,sway=-5,mouth='grin',brow=(.18,.08),blink=.05,L=(14,0,20,0),A=(158,0,24,0))
lolo.pose(tilt=-4,mouth='grin',brow=(.06,.06),blink=.35,L=(10,0,12,0),A=(10,0,12,0)); lola.pose(tilt=5,mouth='grin',brow=(.1,.1),blink=.3,L=(10,0,12,0),A=(10,0,12,0)); kon.pose(tilt=9,yaw=-8,mouth='open',mo=.8,mw=.9,brow=(.0,.16),blink=.1,L=(10,0,12,0),A=(10,0,12,0))
cam=camera((0,-16.4,5.6),(0,0,5.35),40,0); sc=bpy.context.scene; bpy.context.view_layer.update()
P={}
for n,p in dict(migz=migz,nanay=nanay,boy=boy,lolo=lolo,lola=lola,kongreso=kon).items():
    v=wv(sc,cam,p.head.matrix_world.translation); P[n]=(v.x*w,(1-v.y)*h)
json.dump(P,open(out+'/cast.json','w')); sc.render.filepath=out+'/cast.png'; bpy.ops.render.render(write_still=True)
