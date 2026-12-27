# Exam-day scene with the whole cast, no name labels. blender -b --factory-startup -P blender3d/examday.py -- outdir width height
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import *
import lib
a=sys.argv[sys.argv.index('--')+1:]; out=os.path.abspath(a[0]); w,h=int(a[1]),int(a[2])
lib._m.clear(); reset(); setup(w,h,'#8a8a86',.6,4,40); office(); indoor(1.05); area((0,-9,9),(0,0,4),900,'#ffe0b8',4); area((1.5,-1,12),(1.5,4,6),500,'#ffd27a',2)
paper([('CIVIL SERVICE',.66,'#f3ead6',0,.5),('EXAM',.8,'#f0c75c',0,-.5)],None,(-2.6,6.6,12.3),(0,0,0),6.6,2.5,'#23423c')
# front desk: Lolo asleep, Migz answering, Kongreso copying
table((0,-2.3,1.5),12.4,2.6,'#7a5234')
migz=Person((-.5,0,0)); kon=Person((2.75,.1,0),-6,skin='#a5663f',shirt='#3a4258',style='extra',seed=31,wide=1.12,jaw=1.15); lolo=Person((-4.0,.1,0),6,skin='#9a5f3c',hair='#cfc9c0',shirt='#5f7f8f',style='extra',seed=41,wide=1.02,jaw=.95)
for x,r in ((-.45,5),(2.9,-6),(-4.0,8)):
    g=paper([],None,(x,-2.65,1.62),(R(-90),0,R(r)),1.6,1.8)
    if x<2 and x>-3: lines(g,7,1.25,.65)
pencil(migz.arm[1][2],(0,-.22,-.5),(R(150),R(25),0)); pencil(None,(2.6,-3.3,1.7),(0,R(90),R(20))); mug((-2.2,-3.0,1.6)); 
migz.pose(lean=12,nod=6,yaw=14,tilt=-4,look=(24,-2),mouth='flat',brow=(-.04,.14),browt=-8,blink=.2,L=(16,53,60,34),A=(14,53,62,32))
kon.pose(lean=10,sway=-13,tilt=-13,yaw=-22,nod=4,look=(-9,-5),mouth='grin',mw=.8,mo=.8,brow=(.12,.12),blink=.02,L=(10,62,72,6),A=(14,53,60,34))
lolo.pose(lean=12,nod=9,tilt=17,mouth='open',mo=.55,mw=.7,brow=(.0,.0),browt=6,blink=1,squint=.5,L=(16,53,60,34),A=(14,53,60,34),up=-.15)
# back: Boy Pangako dancing on a table, Nanay scolding, Lola laughing
table((1.7,4.0,4.9),4.4,2.4,'#8a5a34'); boy=Person((1.7,4.1,6.85),-4,**BOY); boy.pose(yaw=10,tilt=12,nod=-6,lean=4,sway=11,twist=10,mouth='grin',brow=(.18,.06),blink=.08,L=(160,0,25,0),A=(52,0,128,-34))
nanay=Person((-3.0,3.4,3.3),20,**MOM); nanay.pose(lean=6,yaw=22,tilt=-6,nod=-16,look=(12,12),mouth='open',mo=1,mw=1.05,brow=(-.06,-.06),browt=-18,blink=.08,L=(34,0,95,60),A=(122,30,12,0))
lola=Person((5.3,2.6,2.7),-18,skin='#b9794f',hair='#d9d4cc',shirt='#8d6aa0',style='mom',seed=42,wide=1.0,jaw=.88); lola.pose(yaw=-14,tilt=9,nod=-12,lean=-2,mouth='grin',mw=1.1,mo=1.1,brow=(.12,.12),blink=.8,L=(14,36,84,38),A=(14,36,84,38))
box(5,2.4,3.0,paint('#5d6f6b',1,.12),None,(-3.6,3.6,-.3)); box(3.6,2.4,2.8,paint('#5d6f6b',1,.12),None,(5.6,3.4,-.4))
before=set(bpy.data.objects); cf=confetti(60,6,10,3); cf(1.3)
for o in set(bpy.data.objects)-before: o.location.y=5.6; o.location.z=o.location.z*.75+6.5
camera((0,-18,7.8),(.5,1,6.0),39,-1.5); sc=bpy.context.scene; sc.render.filepath=out+'/examday.png'; bpy.ops.render.render(write_still=True)
