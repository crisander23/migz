# Starter for a new episode. Copy it to episode_02.py, change the shots, then run:
#   preview: blender -b --factory-startup -P blender3d/episode_02.py -- out 0,1 0.3/0.8 540 960
#   final:   blender -b --factory-startup -P blender3d/episode_02.py -- out 0 full 864 1536
# Each shot builds a scene and returns u(t,c), which poses it at time t and returns the camera:
#   (camera place), (point it looks at), lens, roll in degrees
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import *
import lib
NANAY=dict(skin='#a5663f',hair='#2a2322',shirt='#b8573d',style='mom',wide=1.05,jaw=.92,seed=8)

def shot_migz_talks():
    loft_room(); warm(); p=Person()                       # Migz is the default Person()
    def u(t,c):
        f,mo=flap(t,[(.4,2.6)])                           # mouth moves while the voice speaks
        p.pose(yaw=6*S(t*2),tilt=5*S(t*1.7),mouth='open' if f else 'grin',mo=mo,brow=(.04,.18),blink=blink(t,.15),L=(14,0,20,0),A=(14,0,20,0))
        return (.4,lp(-7.6,-7.0,ez(c,0,3)),4.5),(0,0,4.3),24,lp(3,-2,ez(c,0,3))
    return u
def shot_boy_and_nanay():
    office(); indoor(1); a=Person((-1.5,0,0),12,**NANAY); b=Person((1.5,0,0),-12,**BOY)
    def u(t,c):
        a.pose(mouth='flat',brow=(0,0),browt=-10,blink=blink(t,.2),L=(12,0,14,0),A=(12,0,14,0)); dance(b,t); k=ez(c,3,6)
        return (lp(-.5,.5,k),-10.0,4.3),(0,0,4.0),24,0
    return u
SHOTS2=[(shot_migz_talks,0,3),(shot_boy_and_nanay,3,6)]   # (shot, start second, end second)

if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; out,ids,mode,w,h=os.path.abspath(a[0]),[int(x) for x in a[1].split(',')],a[2],int(a[3]),int(a[4]); os.makedirs(out,exist_ok=True)
    for i in ids:
        f,t0,t1=SHOTS2[i]; lib._m.clear(); reset(); setup(w,h,'#8a7a78',.5,4,16 if mode!='full' else 20); u=f(); cam=camera((0,-8,4),(0,0,4),24); sc=bpy.context.scene
        fr=range(round(t0*24),round(t1*24)) if mode=='full' else [int(24*(t0+(t1-t0)*float(m))) for m in mode.split('/')]
        for n in fr:
            r=u(max((n//2*2)/24,t0),n/24); camera(r[0],r[1],r[2],r[3],cam); sc.render.filepath=f'{out}/f{n:05d}.png'; bpy.ops.render.render(write_still=True)
        print('SHOT',i,len(fr),flush=True)
