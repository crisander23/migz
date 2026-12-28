# New Year thumbnail pictures: blender -b --factory-startup -P blender3d/newyear_thumb.py -- outdir   then: python blender3d/newyear_thumb_design.py outdir
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from newyear import *
out=os.path.abspath(sys.argv[sys.argv.index('--')+1]); os.makedirs(out,exist_ok=True)
def go(name,build,cam,lens,tgt,wh=(1500,1500)):
    lib._m.clear(); reset(); setup(*wh,'#b9a08c',.6,4,40); s=bpy.context.scene; s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'
    area((-4,-6,8),(0,0,4.6),1100,'#ffd9a0',3); area((5,-5,5),(0,0,4.4),420,'#ff9a6a',3)
    build(); realism.hd(world=1,kuwa=1); camera(cam,tgt,lens,0,camera((0,-8,4),(0,0,4),24)); s.render.filepath=f'{out}/{name}.png'; bpy.ops.render.render(write_still=True)
def t():
    p=tito((0,0,0),0)
    for _,_,ha in p.arm: ha.scale=(1.6,)*3
    p.pose(tilt=-6,nod=4,yaw=-4,mouth='grin',mw=1.05,brow=(.12,.12),L=(122,8,42,-50),A=(122,8,42,-50))
def m():
    p=Person((0,0,0),0); p.pose(yaw=-12,tilt=-6,nod=2,look=(-14,6),mouth='flat',brow=(-.05,.2),blink=.3,**SIDE)
go('ny_tito',t,(0,-10.4,4.6),26,(0,0,4.7)); go('ny_migz',m,(0,-9,4.4),30,(0,0,4.4),(1000,1500))
