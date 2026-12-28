# Fresh Grad thumbnail pictures: blender -b --factory-startup -P blender3d/ep4_thumb.py -- outdir   then: python blender3d/ep4_thumb_design.py outdir
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ep4 import *
out=os.path.abspath(sys.argv[sys.argv.index('--')+1]); os.makedirs(out,exist_ok=True)
def go(name,build,cam,lens,tgt,wh=(1300,1600)):
    lib._m.clear(); reset(); setup(*wh,'#b9a08c',.6,4,40); s=bpy.context.scene; s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'
    area((-4,-6,8),(0,0,4.6),1100,'#ffd9a0',3); area((5,-5,5),(0,0,4.4),420,'#ff9a6a',3)
    build(); realism.hd(world=1,kuwa=1); camera(cam,tgt,lens,0,camera((0,-8,4),(0,0,4),24)); s.render.filepath=f'{out}/{name}.png'; bpy.ops.render.render(write_still=True)
def m():
    p=grad((0,0,0),0); folder(p.arm[0][2]); p.pose(lean=5,yaw=8,tilt=-7,nod=2,look=(8,6),mouth='open',mo=.9,brow=(.13,.13),blink=.05,L=(16,34,76,30),A=(40,20,96,-20))
def h():
    p=hr((0,0,0),0); st=stamp(p.arm[0][2],(0,-.1,-.75),.8); st.rotation_euler=(R(180),0,0); p.pose(lean=5,yaw=-8,tilt=5,nod=2,look=(-8,-2),mouth='open',mo=1.1,brow=(-.06,-.06),browt=14,blink=.15,L=(70,30,70,0),A=(14,40,70,20))
go('g_migz',m,(0,-10,4.6),28,(0,0,4.4)); go('g_hr',h,(0,-9.6,4.6),28,(0,0,4.4))
