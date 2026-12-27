import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; from sets import *
S=math.sin
def cl(x): return max(0,min(1,x))
def ez(t,a,b): x=cl((t-a)/(b-a)); return x*x*(3-2*x)
def bk(t,a,b): x=cl((t-a)/(b-a))-1; return x*x*(2.7*x+1.7)+1 if t>a else 0
def lp(a,b,k): return a+(b-a)*k
def blink(t,base=.2,off=0): return 1. if ((t+off)%2.1)<.13 else base
def flap(t,ranges):
    return any(a<=t<=b for a,b in ranges), .35+.75*abs(S(t*15))
BOY=dict(skin='#b9794f',shirt='#f1e7cc',style='boy',wide=1.10,jaw=1.12,seed=5)
MOM=dict(skin='#a5663f',hair='#2a2322',shirt='#b8573d',style='mom',wide=1.05,jaw=.92,seed=8)
def warm(k=1): sun((62,0,-58),5*k); area((-4,-4,5),(0,0,4),240*k,'#ffc995',3); area((4,-6,4),(0,0,4),190*k,'#b9b4d8',3)
def indoor(k=1): sun((50,0,-35),3.4*k,'#ffd9a0'); area((-4,-5,6),(0,0,4),330*k,'#ffd2a0',3); area((5,-6,4),(0,0,4),230*k,'#a9b8d8',3)
def dance(p,t,**k):
    b=t*2*math.pi*1.1; p.pose(yaw=14*S(b/2),tilt=9*S(b),nod=-5+4*S(2*b),lean=5,sway=9*S(b),twist=12*S(b/2),dx=.45*S(b/2),up=.18*abs(S(b)),sq=.05*S(2*b),mouth='grin',brow=(.10+.08*S(b),.10-.08*S(b)),blink=blink(t,.12,.5),L=(118+30*S(b),0,10+35*S(2*b),20),A=(118-30*S(b),0,10+35*S(2*b),20),**k)
def s01():
    loft_room(); warm(); p=Person(); table((0,-2.3,1.5),6.4,2.6); bookstack(6,None,(-2.3,-2.0,1.6),1); bookstack(8,None,(2.3,-1.9,1.6),4); g=paper([],None,(.2,-2.5,1.62),(R(-90),0,R(6)),1.7,2.1); lines(g,8,1.3,.7); pc=pencil(p.arm[1][2],(.0,-.22,-.5),(R(150),R(25),0))
    def u(t,c):
        w=S(c*22); p.pose(lean=13,nod=16-14*ez(t,1.35,1.7),yaw=6-4*ez(t,1.35,1.7),tilt=3*S(t*2),look=(0,-14+20*ez(t,1.35,1.7)),blink=blink(t,.25,1.0),mouth='flat',brow=(-.06,-.06+.06*ez(t,1.5,1.7)),browt=-14,L=(14,53,60,34),A=(12+3*w,53,58+3*w,30))
        k=ez(c,0,2.8); return (lp(1.3,.3,k),lp(-7.6,-6.0,k),lp(6.0,4.7,k)),(0,-.6,lp(3.4,3.9,k)),24,lp(-5,3,k)
    return u
def s02():
    stage(); indoor(.9); p=Person(**BOY); cf=confetti(110,2,9,5); box(3.4,1.2,.9,paint('#6b3d22',1.4,.15),loc=(0,-2.0,-1.3)); a=area((0,-3,9),(0,0,4),500,'#ffd27a',2)
    def u(t,c):
        dance(p,t); cf(c); k=ez(c,2.7,5.9); return (1.4*S(c*1.3),lp(-9.6,-7.0,k),2.2),(0,0,lp(3.5,4.1,k)),22,5*S(c*2)
    return u
def s03():
    loft_room(); warm(); p=Person(); 
    def u(t,c):
        k=bk(t,5.95,6.45); p.pose(lean=6+18*k,nod=-4-8*k,yaw=-8+6*k,tilt=8*k,dy=-.5*k,mouth='grin' if t>6.05 else 'flat',mw=1.04,brow=(.02+.05*k,.02+.16*k),blink=blink(t,.2,1.3),squint=.3,L=(16,-6,10,0),A=(16,-6,10,0)); return (.3,-5.5+.35*ez(c,5.9,7.3),3.6),(0,0,4.0),21,5
    return u
def s04():
    box(40,30,.2,paint('#8a7460',.6,.15),loc=(0,0,-1.9)); box(120,.1,120,glow('#f0b26a',.6),loc=(0,28,20)); city(18,-3,12,-14,14,6); warm(1)
    for i in range(5): box(3.2,.3,5.5,paint(['#5c8a86','#b86a45','#c9a35c','#7a5a78','#5f7f58'][i],.8,.12),loc=(-7+3.5*i,7,1)); 
    for i in range(5): obj('awn',[(-1.6,0,0),(1.6,0,0),(1.7,-2,-.8),(-1.7,-2,-.8)],[(0,1,2,3)],paint(['#c8482e','#e9b23a','#2f7f86','#d9cdb4','#a3352b'][i],1.4,.15),None,(-7+3.5*i,6.8,4.4))
    m=Person((1.5,.6,0),-8,**MOM); k=Person((-1.7,.2,-.35),10,beard=False,scale=.78,seed=6,shirt='#e9e2d6')
    box(9,2.2,1.9,paint('#7a5234',1,.18),loc=(0,-2.0,.1)); rd=random.Random(2)
    for i in range(4):
        x=-3.1+2.07*i; box(1.9,1.8,.45,paint('#a87a4a',1.5,.2),loc=(x,-2.2,1.2),rot=(R(14),0,0)); cc=['#d98a2b','#c5402e','#7a9a3c','#e0b83c'][i]
        for j in range(22): ball(rd.uniform(.2,.25),paint(cc,2,.2),None,(x+rd.uniform(-.75,.75),-2.2+rd.uniform(-.75,.7),1.55+rd.uniform(0,.22)),7,5)
    for i in range(10): a=R(36*i); obj('umb',[(0,0,1.0),(3.3*math.cos(a),3.3*S(a),0),(3.3*math.cos(a+R(36)),3.3*S(a+R(36)),0)],[(0,1,2)],paint('#c8482e' if i%2 else '#efe3c8',1.2,.1),None,(0,.8,7.0)); 
    tube([(-2,.07,.07),(8,.07,.07)],6,paint('#4a332a',2),None,(0,1.6,0)); bk1=bookstack(1,k.body,(0,-1.25,1.15),2,1.2); bk1.rotation_euler=(R(62),0,0)
    def u(t,c):
        m.pose(yaw=-24+5*S(t*3),tilt=5*S(t*2.2),nod=4,mouth='grin',brow=(.08,.08),blink=blink(t,.25),L=(24,34+8*S(t*4),50,10),A=(20,20,60,10)); k.pose(yaw=16*ez(t,7.9,8.4),nod=12-14*ez(t,7.9,8.4),mouth='grin' if t>8.1 else 'flat',mw=.8,brow=(.1,.1),blink=blink(t,.1,.7),L=(10,32,88,24),A=(10,32,88,24),look=(0,-12+12*ez(t,7.9,8.4)))
        q=ez(c,7.2,9.3); return (lp(-2.2,1.2,q),lp(-9.6,-8.4,q),4.6),(0,0,3.5),25,0
    return u
def s05():
    loft_room(); warm(); p=Person((-2.4,.4,0),-30)
    def u(t,c):
        q=ez(t,11.0,11.5); p.pose(nod=-7,yaw=-6+10*q,tilt=3*S(t*1.6),lean=3,mouth='flat' if t<11.2 else 'grin',mw=.92,brow=(.06+.05*q,.06+.05*q),blink=blink(t,.18,.4),look=(-4,8),L=(10,-4,12,0),A=(lp(10,16,q),lp(0,34,q),lp(12,112,q),lp(0,46,q)))
        k=ez(c,9.1,12.7); return (lp(1.9,.4,k),lp(-7.4,-6.0,k),lp(3.5,3.9,k)),(-2.3,0,3.9),24,lp(3,-2,k)
    return u
def s06():
    loft_room(True); area((-3,-1.4,5.2),(0,-1.5,2),260,'#ffb45a',.8); area((4,-6,5),(0,0,4),170,'#7f8fd8',3); area((-1.5,-4.5,2.6),(0,0,4.3),110,'#ffb868',1.5); area((-6,4,8),(0,0,4),350,'#5f78d8',3)
    p=Person(); table((0,-2.3,1.5),6.6,2.6); st=[bookstack(3,None,(-2.4,-1.9,1.6),1),bookstack(4,None,(2.4,-1.8,1.6),4),bookstack(4,None,(-2.4,-1.9,2.4),7),bookstack(5,None,(2.4,-1.8,2.7),2)]
    ms=[mug((-1.2,-3.0,1.6)),mug((1.5,-3.1,1.6)),mug((.9,-2.7,1.6))]; hm=mug((0,-.3,-.62),p.arm[0][2]); ob=paper([],None,(.1,-2.6,1.64),(R(-90),0,0),2.3,1.6); lines(ob,6,1.8,.5); g=empty('lamp',None,(-3.0,-1.6,1.6)); tube([(0,.35,.35),(.1,.3,.3)],9,paint('#23414a',2),g); tube([(0,.05,.05),(2.6,.05,.05)],6,paint('#23414a',2),g); tube([(2.2,.6,.6),(2.9,.2,.2)],10,paint('#2f7f86',2,.1,emit=.3),g); pencil(p.arm[1][2],(.0,-.22,-.5),(R(150),R(25),0))
    def show(o,v):
        o.hide_render=not v
        for c in o.children: show(c,v)
    def u(t,c):
        n=0 if t<13.9 else 1 if t<14.8 else 2 if t<15.55 else 3
        for i,o in enumerate(st): show(o,i<=n+0)
        for i,o in enumerate(ms): show(o,i<n)
        kp=14.75<t<15.5; show(hm,kp); dz=S(t*1.5); p.pose(lean=14,nod=-8 if kp else 17+5*S(t*2.4),yaw=-14*S(t*1.7) if not kp else 0,tilt=4*dz,look=(0,-14 if not kp else 0),blink=blink(t,.42+.08*n,.2),squint=.4,mouth='flat',brow=(-.04,-.04),browt=8,L=(8,60,130,40) if kp else (14,53,60,30),A=(12+3*S(c*22),53,58+3*S(c*22),30)); k=ez(c,12.5,16.6); return (lp(-1.5,1.3,k),-7.2,lp(5.1,4.6,k)),(0,-.6,3.6),24,lp(-3,3,k)
    return u
def held(p,g): g.parent=p.body
def s07():
    loft_room(True); area((-3,-5,5),(0,0,3),330,'#ffc58a',3); area((4,-5,5),(0,0,3),260,'#8fa4e8',3); area((-6,4,8),(0,0,4),400,'#5f78d8',3); p=Person(); g=paper([('EXAM RESULT',.24,'#2a2a3a',0,1.0)],p.body,(0,-2.0,1.75),(R(-12),0,R(0)),2.5,2.6); lines(g,3,1.8,.68,.15); st=text('BAGSAK',.50,paint('#b81a12',3,.08),g,(0,-.09,-.42),(R(90),R(-10),0),.04)
    def u(t,c):
        q=ez(t,18.15,18.45); sc=lp(3,1,bk(t,18.1,18.3)); st.hide_render=t<18.12; st.scale=(sc,)*3; p.pose(lean=6+6*q,nod=lp(6,14,q),tilt=lp(0,-9,q),yaw=0,look=(0,-12),blink=lp(.05,.5,q) if t%2.1>.13 else 1,mouth='open' if 18.1<t<18.45 else 'flat',mo=.6,brow=(lp(.12,.02,q),lp(.12,.02,q)),browt=lp(4,22,q),L=(12,44,76,22),A=(12,44,76,22),up=-.12*q)
        k=ez(c,16.6,19.1); return (.2,lp(-7.4,-6.4,k),4.1),(0,0,2.9),24,lp(0,-5,k)
    return u
def s08():
    loft_room(); warm(); p=Person(); g=paper([('CIVIL SERVICE',.27,'#23304a',0,1.0),('ELIGIBLE',.27,'#23304a',0,.62)],p.body,(0,-2.0,1.75),(R(-10),0,0),2.7,2.7); st=text('PASADO!',.54,paint('#2f8a4a',3,.1),g,(0,-.09,-.45),(R(90),R(-8),0),.04); cf=confetti(120,4,8,4)
    def u(t,c):
        q=bk(t,20.25,20.6); on=t>20.25; st.hide_render=not on; sc=lp(3,1,bk(t,20.2,20.45)); st.scale=(sc,)*3; cf(c,on); hop=abs(S((t-20.25)*6.2))*.45*(on)*max(.25,1-(t-20.25)/3); p.pose(lean=6,nod=8-16*q,tilt=8*S(t*5)*on,yaw=6*S(t*3)*on,up=hop,sq=.06*S(t*12)*on,look=(0,-10+12*q),blink=blink(t,.05),mouth='grin' if on else 'flat',mw=lp(.9,1.06,q),brow=(.04+.12*q,.04+.12*q),browt=lp(10,0,q),L=(12,44,76,22),A=(12,44,76,22)); k=ez(c,19.0,23.4); return (lp(-.9,.7,k),lp(-7.7,-6.9,k),3.7),(0,0,3.1),23,lp(4,-4,k)
    return u
def s09():
    office('APPLICATIONS'); indoor(); sh=['#5f7f8f','#b8573d','#7a8a4a']; ex=[Person((-3.9,3.0,0),16,skin=['#9c5f3a','#b67a50','#8f5533'][0],shirt=sh[0],style='extra',seed=11,wide=1.12,jaw=1.2),Person((-1.7,4.0,0),4,shirt=sh[1],style='mom',seed=12,skin='#b67a50'),Person((3.9,3.2,0),-16,shirt=sh[2],style='extra',seed=13,skin='#8f5533',wide=.92,jaw=.85)]; p=Person((.3,0,0),0); g=paper([('RESUME',.34,'#23304a',0,.8)],p.body,(0,-2.0,1.7),(R(-12),0,0),2.0,2.3); lines(g,6,1.4,.4); h=paper([('TANGGAP!',.46,'#f6eedc',0,0)],p.body,(0,-2.2,2.0),(R(-10),0,0),3.0,1.1,'#2f8a4a'); 
    def u(t,c):
        q=t>26.45; e=bk(t,26.45,26.8); 
        for o in [g]+list(g.children): o.hide_render=q
        for o in h.children: o.hide_render=not q
        h.scale=(max(.01,e),)*3; f,mo=flap(t,[(25.4,26.2)]); p.pose(lean=5,yaw=0 if q else 10*S(t*1.7),nod=-3-6*e,tilt=6*e*S(t*4),up=.3*abs(S((t-26.45)*6))*q,mouth='grin' if q else 'open' if f else 'flat',mo=mo,brow=(.04+.1*e,.04+.1*e),blink=blink(t,.15),L=(12,44,76,22),A=(12,44,76,22))
        for i,o in enumerate(ex): o.pose(yaw=(12*S(t*1.2+i*2)),tilt=5*S(t+i),mouth='open' if (q and i!=1) else 'flat',mo=.6,brow=(.08*q,.08*q),blink=blink(t,.3,i*.7),L=(8,30*(i==0),70*(i==0),30),A=(8,0,10,0))
        k=ez(c,23.3,26.4); return (lp(5.4,.6,k),lp(-9.6,-7.0,k),4.0),(lp(-.6,.2,k),0,3.3),24,0
    return u
def desk_props(): 
    table((0,-2.5,1.4),6.6,2.4,'#6f5038'); bookstack(4,None,(-2.4,-2.2,1.5),3); mug((1.6,-3.0,1.5)); box(1.9,.3,.5,paint('#23304a',2,.1),loc=(.0,-3.5,1.75)); text('MIGZ',.32,paint('#f0c75c',3,.08),None,(0,-3.67,1.75))
def s10():
    office(); indoor(.8); p=Person(); desk_props(); box(3.4,.1,7.2,glow('#ffe2a0',3),loc=(2.2,6.86,1.7)); dr=empty('door',None,(.5,6.7,-1.8)); box(3.4,.16,7.0,paint('#7a4a2c',1,.15),dr,(1.7,0,3.5)); lt=area((2.2,6.0,3),(0,0,3.5),0,'#ffd27a',3); g=paper([],None,(.1,-2.7,1.54),(R(-90),0,0),1.6,1.5); lines(g,6,1.2,.5)
    def u(t,c):
        q=ez(t,29.15,29.7); dr.rotation_euler=(0,0,R(100*q)); lt.data.energy=2600*q; p.pose(lean=lp(12,3,q),nod=lp(10,-3,q),yaw=lp(-4,44,ez(t,29.35,29.75)),look=(14*q,-10+10*q),mouth='grin' if t<29.2 else 'open' if t>29.5 else 'flat',mo=.8,mw=.9,brow=(.02+.16*q,.02+.16*q),blink=blink(t,.2) if q<.5 else .0,L=(14,53,60,30),A=(14,53,60+4*S(t*16)*(1-q),30)); k=ez(c,27.4,30.6); return (lp(-1.8,-.9,k),lp(-7.6,-6.9,k),4.6),(.5,0,3.9),23,lp(0,5,q)
    return u
def ent(): office(); indoor(1); cf=confetti(120,6,9,5); g=paper([('BOY PANGAKO',.72,'#f6eedc',0,0)],None,(0,3.6,9.0),(0,0,0),6.6,1.5,'#b5302a'); return cf,g
def s11():
    cf,g=ent(); p=Person(**BOY)
    def u(t,c):
        g.location.z=lp(14,9.0,bk(t,30.65,31.1)); cf(c); k=bk(t,30.62,31.0); dance(p,t,dy=lp(3,0,k)); q=ez(c,30.6,32.95); return (lp(-1.4,.8,q),lp(-10,-7.8,q),2.6),(0,0,4.1),21,lp(-6,4,q)
    return u
def s11b():
    cf,g=ent(); p=Person(**BOY); g.location.z=9.0
    def u(t,c):
        cf(c); a=t>34.3; e=bk(t,34.3,34.6)
        if not a: dance(p,t)
        else: p.pose(lean=10*e,tilt=9*e,nod=-6,yaw=-6,mouth='grin',mw=1.06,brow=(.04,.2),blink=.95 if 34.8<t<35.1 else .15,L=(30,0,20,0),A=(26,60*e,70,20),dy=-.5*e)
        q=ez(c,32.9,35.7); return (lp(1.6,-.4,q),lp(-6.6,-5.6,q),lp(2.7,3.7,q)),(0,0,4.15),20,lp(7,-5,q)
    return u
def s12():
    office(); indoor(); p=Person((0,0,0),8); b=Person((2.4,-2.4,0),208,**BOY)
    def u(t,c):
        f,mo=flap(t,[(37.05,37.45),(37.72,39.7)]); q=ez(t,36.95,37.3); b.pose(mouth='grin',tilt=3*S(t*2)); p.pose(yaw=10+4*S(t*2),nod=-5+3*S(t*5)*f,tilt=5*S(t*2.3),lean=5+4*q,mouth='open' if f else 'flat',mo=mo,brow=(.02+.05*q,.02+.14*q),blink=blink(t,.2,.3),look=(8,3),L=(10,0,12,0),A=(18,lp(0,32,q),lp(10,122,q),4)); k=ez(c,35.7,39.9); return (lp(-1.3,-.7,k),lp(-7.0,-5.9,k),3.9),(.55,0,4.0),24,0
    return u
def s13():
    office(); indoor(); p=Person(**BOY); sw=[ball(.09,glow('#a8dcee',.6),p.head,(0,0,0),6,5,(1,.7,1.5)) for i in range(3)]
    def u(t,c):
        f,mo=flap(t,[(40.12,40.55),(41.1,41.78)]); q=ez(t,40.1,40.3)
        for i,o in enumerate(sw): z=((t*.7+i*.33)%1); o.location=((-1,1,1)[i]*(.60+.12*i),-.92+.12*i,1.0-1.3*z); o.hide_render=t<40.3
        p.pose(lean=12+3*S(t*3),yaw=-10*S((t-40)*3.2)*q,tilt=lp(0,-10,q),nod=-5,mouth='open' if f else ('flat' if t>40.1 else 'grin'),mo=mo,brow=(-.02,.22*q),browt=5,look=(18*S(t*6)*q,0),blink=blink(t,.05,.1),dy=-.4,L=(26,0,40,0),A=(30,40*q,115*q,-10)); k=ez(c,39.9,42.0); return (.1,lp(-5.7,-4.9,k),3.7),(0,0,4.05),19,lp(-6,-10,k)
    return u
def s14():
    stage(); indoor(1); p=Person((0,-.6,0),0,**BOY); b=empty('bd',None,(0,1.2,9.55)); box(5.6,.16,5.5,paint('#23423c',.9,.08),b); box(5.9,.1,5.8,paint('#8a5a34',1.2,.15),b,(0,.08,0)); text('PARA TUMAKBO',.52,paint('#f0c75c',3,.06),b,(0,-.12,2.2)); it=[('Mamamayan',43.45),('Tamang edad',43.8),('Residente',44.15),('Rehistradong botante',44.5),('Marunong magbasa',44.85),('Civil service exam',45.5)]; L=[]
    for i,(s_,a) in enumerate(it):
        r=empty('r',b,(0,-.12,1.45-.72*i)); bad=i==5; text(s_,.36,paint('#f3ead6' if not bad else '#ff8a72',3,.05),r,(-1.75,0,0),align='LEFT'); m=empty('m',r,(-2.25,0,0))
        if bad: box(.6,.05,.13,paint('#e5402e',2,.05,emit=.4),m,rot=(0,R(45),0)); box(.6,.05,.13,paint('#e5402e',2,.05,emit=.4),m,rot=(0,R(-45),0))
        else: box(.26,.05,.13,paint('#6fce7f',2,.05,emit=.3),m,(-.12,0,-.08),(0,R(45),0)); box(.52,.05,.13,paint('#6fce7f',2,.05,emit=.3),m,(.12,0,.03),(0,R(-50),0))
        L.append((r,m,a))
    area((0,-5,11),(0,1,9),350,'#ffe2b8',3)
    def u(t,c):
        for r,m,a in L: e=bk(t,a,a+.25); m.scale=(max(.001,e),)*3; g=cl((t-a+.1)*6); r.scale=(max(.001,g),)*3
        q=bk(t,45.5,45.8); p.pose(yaw=8*S(t*2),tilt=6*S(t*3),nod=-10+6*q,sway=4*S(t*4),mouth='grin',brow=(.08+.08*q,.08+.08*q),blink=blink(t,.15),look=(0,16*(1-min(1,q))),L=(lp(20,34,q),lp(0,20,q),lp(20,95,q),-50*q),A=(lp(20,34,q),lp(0,20,q),lp(20,95,q),-50*q),up=.08*abs(S(t*5))+.12*q); k=ez(c,42,47.3); return (lp(-.4,.4,k),lp(-8.6,-8.0,k),5.6),(0,0,6.75),24,lp(-1.5,1.5,k)
    return u
def s15():
    loft_room(); warm(.9); p=Person(); table((0,-2.3,1.5),7,2.6)
    for i,(x,y,n) in enumerate([(-2.5,-2.0,9),(2.5,-2.0,10),(-1.35,-3.0,3),(1.35,-3.0,4)]): bookstack(n,None,(x,y,1.6),i+1)
    def u(t,c):
        q=ez(t,48.85,49.1); p.pose(lean=12,nod=lp(8,-5,q),tilt=-6*q,look=(0,-10+10*q),mouth='flat',brow=(.0,.0),browt=16,blink=blink(t,.45,.1),squint=.4,L=(14,53,60,34),A=(14,53,60,34),up=-.25); k=ez(c,47.3,50.0); return (lp(-.9,.2,k),lp(-7.6,-6.3,k),4.5),(0,-.5,3.6),24,0
    return u
def s15b():
    stage(); indoor(1); p=Person((0,0,0),0,**BOY); gd=paint('#d9a52e',1.6,.15,rough=.4); box(4.2,.5,8,paint('#8f2f35',1,.12),loc=(0,1.7,2.4)); 
    for x in (-1,1): box(.5,.8,8.6,gd,loc=(2.2*x,1.6,2.5)); ball(.45,gd,None,(2.2*x,1.6,7.1),8,6); box(.6,3.0,.5,gd,loc=(2.2*x,.2,1.6))
    cr=empty('cr',p.head,(0,-.05,2.0)); cr.scale=(1.25,)*3; 
    for i in range(9): a=R(40*i); obj('sp',[(-.24,0,-.2),(.24,0,-.2),(.24,0,.2),(0,0,.62),(-.24,0,.2)],[(0,1,2,3,4)],gd,cr,(.64*math.cos(a),.64*S(a),0),(0,0,a+R(90)))
    def u(t,c):
        q=bk(t,51.3,51.6); p.pose(lean=-3,tilt=8*S(t*2.4),nod=-4,yaw=6*S(t*2),mouth='grin',brow=(.06+.14*q,.06+.14*q),blink=blink(t,.3),L=(22+20*q,10,60*q,-35*q),A=(22+20*q,10,60*q,-35*q),up=.14*q); k=ez(c,50.0,52.0); return (lp(.8,-.3,k),lp(-9.8,-8.2,k),2.5),(0,0,4.2),22,lp(4,-3,k)
    return u
def s16():
    office(); indoor(); b=paper([('CIVIL SERVICE',.62,'#f3ead6',0,.45),('EXAM',.62,'#f0c75c',0,-.45)],None,(0,6.6,10.0),(0,0,0),6.6,2.6,'#23423c'); p=Person(**BOY); m=Person((2.9,2.6,0),-14); table((0,-2.3,1.5),4.6,2.4); g=paper([],None,(.2,-2.5,1.62),(R(-90),0,0),1.7,1.9); lines(g,7,1.3,.7); pencil(p.arm[1][2],(.0,-.22,-.5),(R(150),R(25),0)); sw=[ball(.09,glow('#a8dcee',.6),p.head,(0,0,0),6,5,(1,.7,1.5)) for i in range(4)]
    def u(t,c):
        for i,o in enumerate(sw): z=((t*.9+i*.27)%1); o.location=((-1,1,1,-1)[i]*(.62+.09*i),-.9+.1*i,1.0-1.4*z)
        up=53.6<t<54.4; p.pose(lean=14,nod=-4 if up else 14,yaw=0 if up else 12*S(t*3.4),tilt=5*S(t*4),look=(10*S(t*5),-8),mouth='open' if up else 'flat',mo=.55,brow=(.08,.08),browt=20,blink=blink(t,.05),L=(20,60,128,10),A=(12+4*S(c*24),53,58+4*S(c*24),30)); m.pose(yaw=-16,nod=4,mouth='grin',mw=.9,brow=(-.02,.14),blink=blink(t,.35,.6),L=(16,30,104,62),A=(16,34,100,62)); k=ez(c,51.9,54.8); return (lp(1.5,-.3,k),lp(-8.2,-7.4,k),4.5),(.5,0,4.3),23,lp(-3,3,k)
    return u
def s17():
    loft_room(); warm(); p=Person()
    def u(t,c):
        f,mo=flap(t,[(55.0,55.55)]); k=bk(t,54.85,55.3); q=t>55.6; p.pose(lean=8+15*k,nod=-10,tilt=7*k+3*S(t*2),yaw=-4,dy=-.45*k,mouth='open' if f else 'grin',mo=mo*.8,brow=(.02,.06+.20*ez(t,55.6,55.8)),squint=.3,blink=blink(t,.2,1.2),L=(16,-6,10,0),A=(24,lp(0,40,k),lp(10,122,k),6)); z=ez(c,54.8,57.6); return (.35,lp(-5.9,-5.3,z),3.6),(0,0,4.0),21,lp(6,3,z)
    return u
SHOTS=[(s01,0,2.76),(s02,2.76,5.9),(s03,5.9,7.25),(s04,7.25,9.17),(s05,9.17,12.55),(s06,12.55,16.6),(s07,16.6,19.07),(s08,19.07,23.45),(s09,23.45,27.4),(s10,27.4,30.62),(s11,30.62,32.95),(s11b,32.95,35.7),(s12,35.7,39.92),(s13,39.92,42.0),(s14,42.0,47.3),(s15,47.3,50.0),(s15b,50.0,51.95),(s16,51.95,54.8),(s17,54.8,57.6)]
def run(out,idx,mode,w,h):
    out=os.path.abspath(out)
    for i in idx:
        import lib; lib._m.clear(); reset(); setup(w,h,'#8a7a78' if i not in(5,6) else '#4a5488',.5,4 if w>=1000 else 4,16 if mode!='full' else 20)
        f,a,b=SHOTS[i]; u=f(); cam=camera((0,-8,4),(0,0,4),24); sc=bpy.context.scene
        fr=range(round(a*24),round(b*24)) if mode=='full' else [int(24*(a+(b-a)*float(mode)))]
        t0=time.time()
        for n in fr:
            fn=f'{out}/f{n:05d}.png' if mode=='full' else f'{out}/p{i:02d}_{mode}.png'
            if mode=='full' and os.path.exists(fn) and os.path.getsize(fn)>1000: continue
            c=n/24; t=(n//2*2)/24; r=u(max(t,a),c); camera(r[0],r[1],r[2],r[3],cam); sc.render.filepath=fn; bpy.ops.render.render(write_still=True)
        print('SHOT',i,f.__name__,len(fr),round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; os.makedirs(a[0],exist_ok=True); run(a[0],[int(x) for x in a[1].split(',')],a[2],int(a[3]),int(a[4]))
