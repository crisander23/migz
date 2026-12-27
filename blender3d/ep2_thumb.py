# Episode 2 thumbnail pictures: blender -b --factory-startup -P blender3d/ep2_thumb.py -- outdir   then: python blender3d/ep2_thumb_design.py outdir
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import *
import lib
out=os.path.abspath(sys.argv[sys.argv.index('--')+1]); os.makedirs(out,exist_ok=True)
def go(name,build,cam,lens):
    lib._m.clear(); reset(); setup(1300,1700,'#b9a08c',.6,4,40); s=bpy.context.scene; s.render.film_transparent=True; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'
    area((-4,-6,8),(0,0,4.6),900,'#ffd9a0',3); area((5,-5,5),(0,0,4.4),330,'#ff9a6a',3); area((3,4,8),(0,0,5),700,'#ffe2b8',2)
    build(); camera(cam,(0,-.2,3.7),lens,0,camera((0,-8,4),(0,0,4),24)); s.render.filepath=f'{out}/{name}.png'; bpy.ops.render.render(write_still=True)
def migz():
    p=Person(); paper([('MIGZ',.8,'#f0c75c',0,0)],p.body,(0,-1.95,2.2),(R(-10),0,0),2.7,1.15,'#23304a')
    p.pose(lean=5,yaw=5,tilt=-5,nod=-3,mouth='flat',brow=(-.07,.40),browt=4,blink=.18,squint=.2,look=(4,0),L=(12,50,82,22),A=(12,50,82,22))
def boy():
    p=Person(**BOY); p.pose(lean=6,yaw=-20,tilt=9,nod=-3,mouth='open',mo=1.0,brow=(.05,.18),blink=.05,look=(-10,-4),L=(62,42,12,0),A=(34,0,100,60))
go('e2_migz',migz,(.2,-8.6,4.3),32); go('e2_boy',boy,(-.2,-8.8,4.2),26)
