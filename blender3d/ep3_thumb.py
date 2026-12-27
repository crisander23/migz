# Episode 3 thumbnail pictures: blender -b --factory-startup -P blender3d/ep3_thumb.py -- outdir   then: python blender3d/ep3_thumb_design.py outdir
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ep3 import *
out=os.path.abspath(sys.argv[sys.argv.index('--')+1]); os.makedirs(out,exist_ok=True)
def go(name,build,cam,lens,tgt=(0,-.2,4.0),wh=(1300,1700)):
    lib._m.clear(); reset(); setup(*wh,'#b9a08c',.6,4,40); s=bpy.context.scene; s.render.film_transparent=True; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'
    area((-4,-6,8),(0,0,4.6),900,'#ffd9a0',3); area((5,-5,5),(0,0,4.4),330,'#ff9a6a',3); area((3,4,8),(0,0,5),700,'#ffe2b8',2)
    build(); camera(cam,tgt,lens,0,camera((0,-8,4),(0,0,4),24)); s.render.filepath=f'{out}/{name}.png'; bpy.ops.render.render(write_still=True)
def old():
    p=lolo((0,0,0),0,'80'); p.pose(lean=9,yaw=8,tilt=-7,nod=5,mouth='flat',brow=(.02,.02),browt=26,blink=.22,squint=.05,look=(6,-14),L=(20,50,96,40),A=(20,50,96,40))
def dok():
    p=doc((0,0,0)); p.pose(lean=7,yaw=-20,tilt=8,nod=2,mouth='open',mo=1.0,brow=(-.04,-.04),browt=14,blink=.1,look=(-10,-4),L=(24,66,70,-6),A=(20,16,60,30))
def food(): pig((0,0,0))
go('e3_lolo',old,(.2,-9.6,4.6),29,(0,-.2,4.5)); go('e3_dok',dok,(-.2,-9.0,4.3),27); go('e3_pig',food,(-.2,-7.5,3.6),40,(0,0,.7),(1700,1000))
