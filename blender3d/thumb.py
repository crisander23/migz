# Still pictures for the thumbnail (transparent background)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import *
import lib
out=os.path.abspath(sys.argv[sys.argv.index('--')+1])
def go(name,build,cam,lens):
    lib._m.clear(); reset(); setup(1300,1700,'#b9a08c',.6,4,40); s=bpy.context.scene; s.render.film_transparent=True; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'
    area((-4,-6,8),(0,0,4.6),900,'#ffd9a0',3); area((5,-5,5),(0,0,4.4),330,'#ff9a6a',3); area((3,4,8),(0,0,5),700,'#ffe2b8',2)
    build(); camera(cam,(0,-.2,3.7),lens,0,camera((0,-8,4),(0,0,4),24)); s.render.filepath=f'{out}/{name}.png'; bpy.ops.render.render(write_still=True)
def migz():
    p=Person(); paper([('CIVIL SERVICE',.27,'#23304a',0,.52),('EXAM',.27,'#23304a',0,.18),('80%',.62,'#2f8a4a',0,-.42)],p.body,(0,-1.75,1.15),(R(-10),0,0),2.3,1.8)
    p.pose(lean=5,yaw=20,tilt=-7,nod=-2,mouth='flat',brow=(.02,.22),browt=10,blink=.12,look=(16,2),L=(12,44,76,22),A=(12,44,76,22))
def boy():
    p=Person(**BOY); p.pose(lean=4,yaw=-12,tilt=11,nod=-7,sway=8,twist=8,mouth='grin',brow=(.18,.08),blink=.1,L=(163,0,22,0),A=(70,10,70,-30))
if '--boy' not in sys.argv: go('t_migz',migz,(.3,-8.6,4.3),32)
go('t_boy',boy,(-.2,-8.8,4.2),26)
