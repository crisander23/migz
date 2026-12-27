# Episode 2: Bakit Migz?   blender -b --factory-startup -P blender3d/ep2.py -- outdir ids mode w h   (mode: full, or 0.3/0.8 for previews)
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import *
from shots_add import vis,pop,specs,tag
import lib
EX1=dict(skin='#8f5533',shirt='#7a8a4a',style='extra',seed=13,wide=.95,jaw=.9); EX2=dict(skin='#b67a50',shirt='#5f7f8f',style='extra',seed=11,wide=1.12,jaw=1.2); EX3=dict(skin='#a5663f',shirt='#8d6aa0',style='mom',seed=21,wide=1.0,jaw=.9)
HOLD=dict(L=(12,44,76,22),A=(12,44,76,22)); SIDE=dict(L=(10,0,12,0),A=(10,0,12,0))
def talk(t,R_,rest='flat'): f,m=flap(t,R_); return dict(mouth='open' if f else rest,mo=m)
def q00():
    loft_room(); warm(); p=Person()
    def u(t,c):
        s=S(t*1.9); p.pose(lean=2,yaw=13*s,nod=-2,tilt=3*S(t*1.2),look=(14*s,0),mouth='flat',brow=(.02,.06),blink=blink(t,.18,.6),**SIDE); k=ez(c,0,4.9); return (lp(-1.6,.2,k),lp(-9.6,-7.2,k),4.1),(0,0,3.3),24,0
    return u
def q01():
    loft_room(); warm(); p=Person()
    def u(t,c):
        r=ez(t,4.95,5.4)*(1-ez(t,7.0,7.4)); lis=ez(t,7.1,7.4)*(1-ez(t,9.0,9.3)); p.pose(lean=6,yaw=3*S(t*2),tilt=5*S(t*1.7),nod=-4-7*lis,look=(8*lis,14*lis),brow=(.03+.05*lis,.05+.13*lis),blink=blink(t,.16,.3),L=(10,0,12,0),A=(lp(10,24,r),lp(0,30,r),lp(12,128,r),lp(0,-4,r)),**talk(t,[(5.0,5.8),(6.05,6.7),(9.4,9.8),(10.15,11.3)])); k=ez(c,4.9,11.7); return (.3,lp(-6.3,-5.5,k),3.8),(0,0,3.75),22,lp(-2,2,k)
    return u
def q02():
    loft_room(); warm(); p=Person(); g=paper([('BIRTH CERTIFICATE',.21,'#23304a',0,.72),('MIGUEL',.62,'#b5302a',0,.05)],p.body,(0,-2.0,1.75),(R(-10),0,0),2.7,2.1); lines(g,3,1.9,-.5,.17)
    def u(t,c): p.pose(lean=5,tilt=-5,nod=3,yaw=3*S(t*3),look=(0,2),brow=(.05,.1),blink=blink(t,.15),**HOLD,**talk(t,[(12.05,13.55)])); return (.2,lp(-7.2,-6.5,ez(c,11.7,13.75)),4.0),(0,0,3.35),24,3
    return u
def q03():
    office(); indoor(1.1); p=Person((0,-.4,0)); a=Person((-2.35,.4,0),14,**EX1); b=Person((2.35,.4,0),-14,**EX2); g=paper([('MIGZ!',.9,'#f0c75c',0,0)],None,(0,1.6,7.0),(0,0,0),3.6,1.5,'#b5302a')
    def u(t,c):
        pop(g,t,13.85); h=.25*abs(S(t*7)); p.pose(up=h,tilt=5*S(t*5),nod=-5,brow=(.1,.1),blink=.1,L=(10,0,12,0),A=(10,0,12,0),**talk(t,[(13.9,14.9)],'grin'))
        for o,s in((a,1),(b,-1)): o.pose(up=.2*abs(S(t*7+1)),yaw=16*s,tilt=6*s,mouth='grin',brow=(.12,.12),blink=.12,L=(150,0,20,0) if s>0 else (8,0,10,0),A=(8,0,10,0) if s>0 else (150,0,20,0))
        return (.2,lp(-9.4,-8.7,ez(c,13.75,15.1)),4.6),(0,0,4.4),24,-3
    return u
def q04():
    office(); indoor(.95); p=Person(); table((0,-2.5,1.4),6.6,2.4,'#6f5038'); bookstack(4,None,(-2.4,-2.2,1.5),3); mug((1.9,-3.0,1.5)); box(2.1,.3,.72,paint('#23304a',2,.1),loc=(0,-3.5,1.86)); text('HOY',.5,paint('#f0c75c',3,.08),None,(0,-3.67,1.86)); o=Person((3.1,1.4,0),-18,**EX2)
    def u(t,c):
        q=bk(t,16.3,16.6); j=ez(t,16.45,16.55)*(1-ez(t,16.6,17.1)); d=ez(t,17.1,17.4); o.pose(dx=lp(5,0,q),yaw=-20,lean=8,brow=(.12,.12),blink=.1,L=(60,30,110,30),A=(20,0,30,0),**talk(t,[(16.45,16.85)],'grin'))
        p.pose(lean=5,up=.35*j,yaw=0,nod=lp(0,8,d),tilt=-7*d,look=(0,0),brow=(.03+.12*j,.03+.12*j),browt=16*d,blink=0 if j>.2 else lp(.15,.5,d),L=(14,53,60,30),A=(14,53,60,30),**talk(t,[(15.2,16.3),(17.38,17.75)])); k=ez(c,15.1,18.3); return (lp(-.8,.3,k),lp(-8.0,-7.2,k),4.7),(.35,0,3.75),24,0
    return u
def q05():
    office(); indoor(1.1); box(4.2,12,.05,paint('#a8262a',1,.1),None,(0.6,-.5,-1.77)); b=Person((.8,2.6,2.5),**BOY); box(4.0,2.4,2.5,paint('#6b3d22',1.4,.15),None,(.8,2.6,-.55)); ex=[Person((-2.9,2.6,0),52,**EX1),Person((3.7,.6,0),-52,**EX3),Person((4.3,3.6,0),-60,**EX2)]; m=Person((-2.1,-1.5,0),10); cf=confetti(120,6,9,5); rd=random.Random(4)
    pile=[box(.2,.04,.28,paint(['#e9b23a','#d4472c','#3f9aa8','#f0e6d0','#5c9a56'][i%5],2,.1),m.head,(rd.uniform(-.7,.7),rd.uniform(-.75,.5),1.5+rd.uniform(0,.35)),(rd.uniform(-1,1),rd.uniform(-1,1),rd.uniform(0,3))) for i in range(26)]
    def u(t,c):
        cf(c); dance(b,t,dy=lp(3,0,bk(t,18.6,19.2))); w=ez(t,20.4,20.75)
        for i,o in enumerate(ex): o.pose(lean=6+34*w,nod=10*w,mouth='open' if 20.5<t<21.7 else 'grin',mo=.6,brow=(.1,.1),blink=.2+.6*w,L=(12,20,40,30),A=(12,20,40,30))
        for i,o in enumerate(pile): o.hide_render=t<19.2+i*.07
        m.pose(yaw=lp(24,-4,ez(t,21.0,21.4)),nod=3,tilt=-4,mouth='flat',brow=(0,.0),browt=6,blink=blink(t,.42,.3),look=(8,4) if t<21 else (0,0),**SIDE); k=ez(c,18.3,22.2); return (lp(-1.4,.2,k),lp(-13.0,-11.6,k),5.6),(.4,0,4.9),24,lp(-3,2,k)
    return u
def q06():
    office(); indoor(); p=Person((-2.35,-.6,0),26); b=Person((1.95,.4,.3),-20,**BOY)
    def u(t,c): b.pose(lean=9,yaw=-22,nod=8,tilt=5*S(t*3),look=(-8,-8),brow=(.02,.16),blink=blink(t,.12),L=(44,46,14+6*S(t*9),0),A=(34,0,100,60),**talk(t,[(22.55,22.95),(23.2,24.4)],'grin')); p.pose(yaw=24,nod=-8,tilt=-3,look=(10,8),mouth='flat',brow=(.04,.04),blink=blink(t,.2,.7),**SIDE); k=ez(c,22.2,24.6); return (-.3,lp(-9.9,-9.2,k),4.4),(-.1,0,3.9),24,2
    return u
def q07():
    office(); indoor(); p=Person(); g=paper([('Z',1.5,'#b5302a',0,0)],p.body,(0,-2.0,1.6),(R(-10),0,0),2.3,2.0)
    def u(t,c): z=bk(t,25.6,25.9); g.scale=(max(.01,z),)*3; p.pose(lean=5,yaw=8,nod=-6,tilt=4*S(t*2),look=(8,6),brow=(.05,.08),blink=blink(t,.15),L=(12,44*z,lp(12,76,z),22*z),A=(12,44*z,lp(12,76,z),22*z),**talk(t,[(24.8,25.6),(25.9,26.4)],'grin' if t>26 else 'flat')); return (.3,lp(-7.2,-6.6,ez(c,24.6,26.5)),3.9),(0,0,3.4),23,-2
    return u
def q08():
    office(); indoor(); b=Person(**BOY)
    def u(t,c): b.pose(lean=8,yaw=-8,tilt=11,nod=-3,look=(-6,0),brow=(-.02,.2),browt=4,blink=blink(t,.08,1),L=(10,0,12,0),A=(20,42,132,30),**talk(t,[(26.75,27.6)])); return (-.2,lp(-5.6,-5.2,ez(c,26.5,27.75)),3.9),(0,0,3.95),20,-4
    return u
def q09():
    loft_room(); warm(); p=Person((0,-.3,0)); W=[('MAY',28.0,-1.55,7.9,.62,'#f6eedc'),('ISIP',28.3,.55,7.9,.85,'#f0c75c'),('ANG',28.65,-2.0,6.9,.5,'#f6eedc'),('GEN Z',28.85,.55,6.85,.85,'#f0c75c')]; box(6.0,.14,2.7,paint('#23304a',1,.08),None,(-.1,.9,7.4)); L=[]
    for s_,a,x,z,sz,cl_ in W: e=empty('w',None,(x,.75,z-.05)); text(s_,sz,paint(cl_,3,.05),e,(0,0,0)); L.append((e,a))
    def u(t,c):
        for e,a in L: pop(e,t,a)
        p.pose(lean=-1,yaw=5,nod=-8,tilt=3*S(t*1.5),look=(0,3),brow=(.05,.12),blink=blink(t,.28,.4),L=(34,30,118,60),A=(34,30,118,60),**talk(t,[(27.95,29.6)],'grin')); k=ez(c,27.75,30.5); return (.2,lp(-9.6,-9.0,k),4.8),(0,0,4.75),24,0
    return u
def q10():
    office(); indoor(); b=Person(**BOY); m=empty('qm',None,(1.75,-.3,6.5)); text('?',2.0,paint('#f0c75c',2,.05,emit=.25),m,(0,0,0),ext=.09); sw=[ball(.09,glow('#a8dcee',.6),b.head,(0,0,0),6,5,(1,.7,1.5)) for i in range(3)]
    def u(t,c):
        for i,o in enumerate(sw): z=((t*.8+i*.33)%1); o.location=((-1,1,1)[i]*(.62+.11*i),-.92+.1*i,1.0-1.3*z)
        pop(m,t,30.7); m.rotation_euler=(0,R(12*S(t*5)),R(10*S(t*2))); a=t>32.0; b.pose(lean=6,yaw=-6 if a else 10*S(t*2.2),nod=-4 if a else -14,tilt=9,look=(0,0) if a else (12*S(t*2.2),16),brow=(.16,.16) if a else (-.02,.18),browt=10,blink=blink(t,.05,.3),L=(10,0,12,0),A=(18,44,140,34) if not a else (12,40,130,-6),**talk(t,[(31.05,31.8),(32.1,32.4),(32.75,33.15)])); k=ez(c,30.5,33.5); return (.2,lp(-7.0,-6.3,k),4.2),(.25,0,4.25),22,lp(3,-2,k)
    return u
def q11():
    office(); indoor(); p=Person(); n=Person((1.75,1.5,0),-8,**MOM)
    def u(t,c):
        e=ez(t,33.8,34.9); q=bk(t,36.8,37.15); n.pose(up=lp(-7.5,.25,q),yaw=-6,tilt=8+4*S(t*4),mouth='grin',mw=1.08,brow=(.13,.13),blink=.55,L=(40,0,95,70),A=(40,0,95,70)); vis(n.root,t>36.75)
        p.pose(lean=6,yaw=-3,nod=-2,tilt=4*e,brow=(-.03,-.03+.17*e),blink=lp(.32,.24,e),squint=.35,**SIDE,**talk(t,[(35.25,36.5)],'flat' if t<37.2 else 'grin')); k=ez(c,33.5,36.6); z=ez(c,36.7,37.2); return (lp(.1,.4,z),lp(lp(-5.6,-4.5,k),-6.8,z),lp(3.9,4.1,z)),(lp(0,.7,z),0,lp(4.0,3.95,z)),21,0
    return u
def q12():
    office(); indoor(1.1); p=Person((0,-1.6,0)); b=Person((-2.75,1.3,.4),14,**BOY); n=Person((2.75,1.1,0),-14,**MOM); box(3.3,3.4,.45,paint('#a8262a',1,.1),None,(-2.75,1.3,-1.6)); s1=empty('s1',None,(-2.45,.3,8.1)); box(2.7,.12,1.35,paint('#d9a52e',1.3,.07),s1); text('"SIR"',.8,paint('#2a1a14',3,.05),s1,(0,-.09,0)); s2=empty('s2',None,(2.45,.3,8.1)); box(2.7,.12,1.35,paint('#5d6470',1.3,.07),s2); text('"HOY"',.72,paint('#f6eedc',3,.05),s2,(0,-.09,0))
    def u(t,c):
        pop(s1,t,40.6); pop(s2,t,42.5); a=39.7<t<41.1; h=t>41.1; b.pose(yaw=12,tilt=6*S(t*3),nod=-8,mouth='grin',brow=(.1,.14),blink=blink(t,.3),L=(150,0,25+8*S(t*7),0) if a else (34,0,100,60),A=(34,0,100,60)); n.pose(yaw=-12,nod=8 if t>42.6 else 2,tilt=-5,mouth='flat',brow=(-.02,-.02),browt=16,blink=blink(t,.3,.8),L=(12,40,80,30),A=(12,40,80,30))
        p.pose(lean=5,nod=-4,yaw=lp(0,-20,ez(t,39.6,39.9)) if not h else lp(-20,20,ez(t,41.1,41.5)),tilt=4*S(t*2),look=(-10 if a else 10 if h else 0,0),brow=(-.02,.12),browt=6,blink=blink(t,.15,.2),L=(62 if a else 14,20,50,-20) if not h else (12,0,20,0),A=(12,0,20,0) if not h else (62,20,50,-20),**talk(t,[(38.55,39.25),(39.7,41.0),(41.2,43.0)])); k=ez(c,38.4,43.2); return (lp(-.5,.5,k),lp(-12.6,-11.8,k),5.0),(0,0,4.6),25,0
    return u
def q13():
    office(); indoor(1); area((0,-5,11),(0,1,9),380,'#ffe2b8',3); p=Person((0,-.6,0)); specs(p); b=empty('bd',None,(0,1.2,9.55)); box(5.6,.16,5.5,paint('#23423c',.9,.08),b); box(5.9,.1,5.8,paint('#8a5a34',1.2,.15),b,(0,.08,0)); text('QUICK LESSON',.46,paint('#f0c75c',3,.06),b,(0,-.12,2.15)); text('Serbisyo ng gobyerno:',.31,paint('#f3ead6',3,.05),b,(0,-.12,1.35)); L=[]
    for i,(s_,a) in enumerate([('MABILIS',45.85),('MAGALANG',46.7),('SAPAT',47.65)]):
        r=empty('r',b,(0,-.14,.45-1.0*i)); box(4.2,.08,.82,paint(['#b5302a','#2f6b8a','#2f8a4a'][i],1.5,.08),r); text(s_,.52,paint('#f6eedc',3,.05),r,(0,-.07,0)); L.append((r,a))
    st=empty('stk',p.arm[1][2],(0,-.05,-.45),(R(180),0,0)); tube([(0,.05,.05),(1.7,.035,.035)],6,paint('#e2a62e',3,.1),st)
    def u(t,c):
        h=0
        for r,a in L: pop(r,t,a); h=max(h,bk(t,a-.1,a+.1)*(1-ez(t,a+.3,a+.7)))
        p.pose(yaw=9*S(t*2.2),tilt=6*S(t*2.7),nod=-6,mouth='grin',brow=(.04+.1*h,.1+.1*h),blink=blink(t,.12),up=.22*h,L=(26,20,95,-40),A=(28+60*h,10,40+70*h,-20)); k=ez(c,43.2,50.4); return (lp(.4,-.4,k),lp(-8.8,-8.2,k),5.6),(0,0,6.7),24,lp(1.5,-1.5,k)
    return u
def q14():
    office(); indoor(1.1); box(7.4,1.6,2.9,paint('#6f5038',1.1,.18),None,(.4,1.2,-.35)); box(7.8,2.0,.18,paint('#8a5a34',1.2,.2),None,(.4,1.2,1.2)); g=paper([('BAWAL',.72,'#f0c75c',0,.42),('MAG-DISCRIMINATE',.46,'#f6eedc',0,-.42)],None,(0,3.9,9.7),(0,0,0),5.8,2.0,'#b5302a'); k_=Person((.2,3.0,1.35),0,**EX3); n=Person((-2.75,-.9,0),26,**MOM); l=Person((3.0,-.9,0),-24,skin='#9a5f3c',hair='#cfc9c0',shirt='#5f7f8f',style='extra',seed=41,wide=1.02,jaw=.95)
    def u(t,c): pop(g,t,50.7); k_.pose(yaw=-22*S(t*1.6),lean=10+4*S(t*4),nod=2,tilt=4*S(t*3),mouth='grin',brow=(.12,.12),blink=blink(t,.15),L=(30,46,60,-10),A=(12,40,70,20)); n.pose(yaw=12,tilt=5*S(t*2.5),nod=-3,mouth='grin',brow=(.09,.09),blink=blink(t,.25,.5),L=(12,38,90,30),A=(12,38,90,30)); l.pose(yaw=-14,tilt=-5,mouth='grin',brow=(.09,.09),blink=blink(t,.35,1),**SIDE); q=ez(c,50.45,53.5); return (lp(-.6,.4,q),lp(-12.4,-11.6,q),5.2),(.1,0,4.7),24,0
    return u
def q15():
    loft_room(); warm(); p=Person((0,-.2,0)); e=empty('env',p.body,(0,-2.0,1.75),(R(-10),0,0)); box(2.5,.1,1.6,paint('#efe3c8',1.5,.06),e); obj('flp',[(-1.25,-.08,.8),(1.25,-.08,.8),(0,-.1,-.15)],[(0,1,2)],paint('#d9c59c',1.5,.08),e); ball(.2,paint('#b5302a',2,.1),e,(0,-.1,-.12),8,6); cb=empty('cal',None,(0,1.0,7.6)); box(4.3,.16,2.9,paint('#f3ead6',1.2,.05),cb); box(4.3,.2,.6,paint('#b5302a',1.2,.06),cb,(0,-.02,1.2)); text('SUMAGOT SA LOOB NG',.24,paint('#f6eedc',3,.05),cb,(0,-.14,1.2)); text('15',1.45,paint('#b5302a',2,.05),cb,(0,-.12,.12)); text('WORKING DAYS',.40,paint('#23304a',3,.05),cb,(0,-.12,-1.05))
    def u(t,c): pop(cb,t,56.4); p.pose(lean=5,yaw=4*S(t*2),tilt=4*S(t*2.4),nod=-3,brow=(.05,.1),blink=blink(t,.15,.2),**HOLD,**talk(t,[(53.75,55.1),(55.25,58.1)])); k=ez(c,53.5,58.4); return (lp(-.5,.4,k),lp(-9.6,-8.8,k),4.8),(0,0,4.7),24,0
    return u
def q16():
    stage(); indoor(1); area((0,-7,8),(0,0,5),420,'#ffe2b8',3); pl=empty('pl',None,(0,.3,-.2)); box(7.4,1.9,.3,paint('#b8793f',1.2,.12),pl); obj('ful',[(-1.0,-.7,0),(1.0,-.7,0),(1.0,1.2,0),(-1.0,1.2,0),(0,-.7,1.5),(0,1.2,1.5)],[(0,1,2,3),(0,1,4),(3,2,5),(0,3,5,4),(1,2,5,4)],paint('#2f6b8a',1.2,.1),None,(0,0,-1.8)); sc=.74
    a=Person((-2.15,.3,0),12,scale=sc,**EX2); b=Person((2.15,.3,0),-12,scale=sc,**MOM); m=Person((0,3.6,0),0,scale=.86)
    def sg(x,l1,l2,col): s=empty('s',None,(x,-.8,7.2)); box(3.0,.12,1.6,paint(col,1.3,.07),s); text(l1,.40,paint('#f6eedc',3,.05),s,(0,-.09,.34)); text(l2,.44,paint('#f0c75c',3,.05),s,(0,-.09,-.3)); return s
    s1=sg(-1.62,'RESPETO','SA BOSS','#b5302a'); s2=sg(1.62,'RESPETO','SA LAHAT','#2f8a4a')
    def u(t,c):
        pop(s1,t,60.3); pop(s2,t,64.0); A=-ez(t,58.9,59.6)+2*ez(t,62.4,63.1)-ez(t,66.0,66.6)+.12*S(t*5); an=-A*9; pl.rotation_euler=(0,R(-an),0); fa,ma=flap(t,[(58.7,59.8),(60.05,62.0)]); fb,mb=flap(t,[(62.4,63.7),(63.8,64.8),(65.0,66.8)]); h=S(R(an))*2.15; one=t<62.3
        for p,f,mo,sd in((a,fa,ma,-1),(b,fb,mb,1)): f=f and (one if sd<0 else not one); z=sd*h+1.25; p.pose(up=z,tilt=5*S(t*3+sd),nod=-3,yaw=-sd*14,mouth='open' if f else 'flat',mo=mo,brow=(.1,.1) if f else (-.02,-.02),browt=0 if f else -12,blink=blink(t,.18,sd*.4+.5),L=(lp(12,50,f),lp(0,20,f),lp(20,90,f),-30*f),A=(lp(12,50,f),lp(0,20,f),lp(20,90,f),-30*f))
        m.pose(yaw=lp(-26,26,ez(t,62.3,62.7)),tilt=5*S(t*2),nod=4,mouth='flat',brow=(.05,.12),blink=blink(t,.12,.9),up=.25,**SIDE); k=ez(c,58.4,67.0); return (lp(-.6,.6,k),lp(-9.9,-9.5,k),4.2),(0,0,3.9),24,lp(-2,2,k)
    return u
def q17():
    office(); indoor(1.05); p=Person((-1.6,-.5,0),8); b=Person((1.85,.4,0),-10,**BOY); tag(b,'SIR','#d9a52e'); g=paper([('MIGZ',.72,'#f0c75c',0,0)],p.body,(0,-2.0,1.75),(R(-10),0,0),2.5,1.15,'#23304a')
    def u(t,c): z=bk(t,69.5,69.8); g.scale=(max(.01,z),)*3; y=ez(t,68.3,68.6)*(1-ez(t,69.3,69.6)); p.pose(lean=5,yaw=lp(0,22,y),tilt=4*S(t*2),nod=-3,look=(12*y,0),brow=(.04,.1),blink=blink(t,.15,.4),L=(12,44*z,lp(12,76,z),22*z),A=(lp(12,58,y),lp(20*y,44,z),lp(lp(12,50,y),76,z),lp(-20*y,22,z)),**talk(t,[(67.15,68.1),(68.5,69.2),(69.4,70.65)],'grin' if t>69.5 else 'flat')); b.pose(yaw=-14 if t<69.5 else -24,tilt=6*S(t*2.2),nod=-6 if t<69.5 else 4,mouth='grin',brow=(.08,.14),blink=blink(t,.2),L=(12,0,20,0),A=(34,0,100,60)); k=ez(c,67.0,71.1); return (lp(-.5,.2,k),lp(-10.0,-9.4,k),4.3),(0,0,3.9),24,0
    return u
def q18():
    loft_room(); warm(); p=Person()
    def u(t,c): k=bk(t,73.55,74.0); q=ez(t,74.6,74.9); p.pose(lean=8+15*k,nod=-10,tilt=7*k+3*S(t*2),yaw=-4,dy=-.45*k,squint=.3,brow=(.02,.06+.14*max(k,q)),blink=blink(t,.2,.9),L=(16,-6,10,0),A=(24,lp(0,40,k),lp(10,122,k),6),**talk(t,[(71.4,73.1),(73.75,74.3)],'flat' if t<74.3 else 'grin')); z=ez(c,71.1,76.0); return (.35,lp(-6.2,-5.3,z),3.6),(0,0,4.0),21,lp(5,3,z)
    return u
def q19():
    office(); indoor(); p=Person((-1.3,-.3,0),4); o=Person((1.75,-.2,0),-14,**EX2)
    def u(t,c): h=ez(t,76.35,76.6); p.pose(yaw=lp(-6,24,h),nod=-3,tilt=6*h,lean=4,look=(10*h,0),mouth='grin' if t>76.6 else 'flat',mw=1.05,brow=(.03+.12*h,.03+.12*h),blink=blink(t,.12,.6),**SIDE); o.pose(dx=lp(4,0,bk(t,76.0,76.3)),yaw=-22,tilt=-5*S(t*3),nod=-3,lean=5,brow=(.1,.1),blink=blink(t,.15),L=(8,0,10,0),A=(150,0,20+16*S(t*9),0),**talk(t,[(76.25,76.95),(77.2,78.45)],'grin')); k=ez(c,76.0,78.7); return (-.2,lp(-9.0,-8.2,k),4.2),(.15,0,3.9),24,-1
    return u
def q20():
    loft_room(); warm(); p=Person(); g=paper([('HIRING!',.42,'#b5302a',0,.95),('ENTRY LEVEL',.33,'#23304a',0,.42),('5 YEARS',.52,'#b5302a',0,-.22),('EXPERIENCE',.34,'#b5302a',0,-.78)],p.body,(0,-2.0,1.65),(R(-10),0,0),2.7,2.6)
    def u(t,c): d=ez(t,78.8,79.4); z=bk(t,80.2,80.55); g.scale=(max(.01,z),)*3; e=ez(t,83.2,83.6); p.pose(lean=5,nod=lp(-4,7,d)-9*e,tilt=lp(4,-8,d),yaw=0,look=(0,-8*d*(1-e)),brow=(.04-.04*d,.05-.05*d+.18*e),browt=18*d*(1-e),blink=blink(t,lp(.12,.42,d*(1-e)),.8),up=-.1*d,L=(12,44*z,lp(12,76,z),22*z),A=(12,44*z,lp(12,76,z),22*z),**talk(t,[(79.4,80.1),(80.35,81.3),(81.7,83.1)],'grin' if t<79 else 'flat')); k=ez(c,78.7,84.5); return (.2,lp(-7.2,-6.4,k),4.0),(0,0,3.45),24,lp(0,-3,k)
    return u
EP=[(q00,0,4.9),(q01,4.9,11.7),(q02,11.7,13.75),(q03,13.75,15.1),(q04,15.1,18.3),(q05,18.3,22.2),(q06,22.2,24.6),(q07,24.6,26.5),(q08,26.5,27.75),(q09,27.75,30.5),(q10,30.5,33.5),(q11,33.5,38.4),(q12,38.4,43.2),(q13,43.2,50.45),(q14,50.45,53.5),(q15,53.5,58.4),(q16,58.4,67.0),(q17,67.0,71.1),(q18,71.1,76.0),(q19,76.0,78.7),(q20,78.7,84.5)]
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; out,ids,mode,w,h=os.path.abspath(a[0]),[int(x) for x in a[1].split(',')],a[2],int(a[3]),int(a[4]); os.makedirs(out,exist_ok=True)
    for i in ids:
        try:
            f,t0,t1=EP[i]; lib._m.clear(); reset(); setup(w,h,'#8a7a78',.5,4,16 if mode!='full' else 20); u=f(); cam=camera((0,-8,4),(0,0,4),24); sc=bpy.context.scene; T0=time.time()
            fr=range(round(t0*24),round(t1*24)) if mode=='full' else [int(24*(t0+(t1-t0)*float(m))) for m in mode.split('/')]
            for j,n in enumerate(fr):
                fn=f'{out}/f{n:05d}.png' if mode=='full' else f'{out}/q{i:02d}_{j}.png'
                if mode=='full' and os.path.exists(fn) and os.path.getsize(fn)>1000: continue
                c=n/24; t=max((n//2*2)/24,t0); r=u(t,c); camera(r[0],r[1],r[2],r[3],cam); sc.render.filepath=fn; bpy.ops.render.render(write_still=True)
            print('SHOT',i,len(fr),round(time.time()-T0,1),flush=True)
        except Exception as e:
            import traceback; traceback.print_exc(); print('FAIL',i,e,flush=True)
