import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import *
out=os.path.abspath(sys.argv[sys.argv.index('--')+1])
reset(); setup(2000,2000,'#b9a08c',.6,4,48); bpy.context.scene.render.film_transparent=True
sc=bpy.context.scene; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
sun(*[]) if False else None
area((-4,-6,8),(0,0,4.6),900,'#ffd9a0',3); area((5,-5,5),(0,0,4.4),320,'#ff9a6a',3); area((3,4,8),(0,0,5),700,'#ffe2b8',2)
p=Person()
cam=camera((0,-8,4),(0,0,4),24)
for i,(yaw,tilt,mouth,c,l) in enumerate([(-14,9,'grin',(.5,-6.4,4.3),30),(12,-8,'flat',(-.3,-6.4,4.3),30)]):
    p.pose(lean=6,yaw=yaw,tilt=tilt,nod=-3,mouth=mouth,brow=(.0,.24),browt=0,blink=0,squint=.12,look=(0,0),L=(12,0,12,0),A=(12,0,12,0))
    camera(c,(0,-.2,4.55),44,0,cam); sc.render.filepath=f'{out}/logo{i}.png'; bpy.ops.render.render(write_still=True)
