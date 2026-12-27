import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import *
def vis(o,v):
    o.hide_render=not v
    for c in o.children: vis(c,v)
def pop(o,t,a,d=.28): e=bk(t,a,a+d); o.scale=(max(.001,e),)*3
def specs(p):
    m=paint('#1c1a20',4,.2)
    for x in (-1,1):
        for dz,dx,w,h in ((.27,0,.66,.07),(-.27,0,.66,.07),(0,.30,.07,.6),(0,-.30,.07,.6)): box(w,.07,h,m,p.head,(.38*x+dx,-1.06,.2+dz))
    box(.2,.07,.07,m,p.head,(0,-1.1,.24))
def tag(p,s,col): box(1.9,.1,.55,paint(col,2,.06),p.body,(0,-1.02,1.75)); text(s,.30,paint('#f6eedc',3,.05),p.body,(0,-1.09,1.75))
def a1():
    office(); indoor(1); area((0,-5,11),(0,1,9),380,'#ffe2b8',3); p=Person((0,-.6,0),0); specs(p); b=empty('bd',None,(0,1.2,9.55)); box(5.6,.16,5.5,paint('#23423c',.9,.08),b); box(5.9,.1,5.8,paint('#8a5a34',1.2,.15),b,(0,.08,0)); text('CIVIL SERVICE EXAM',.40,paint('#f0c75c',3,.06),b,(0,-.12,2.25))
    n=empty('n',b,(0,-.14,.75)); text('80',1.9,paint('#f3ead6',2,.05),n,(-.25,0,0)); text('PASSING',.30,paint('#8fd6a0',3,.05),n,(1.75,0,.25)); text('SCORE',.30,paint('#8fd6a0',3,.05),n,(1.75,0,-.2))
    r1=empty('r1',b,(0,-.14,-.95)); box(4.9,.08,.8,paint('#b5302a',1.5,.08),r1); text('PROFESSIONAL',.44,paint('#f6eedc',3,.05),r1,(0,-.07,0)); r2=empty('r2',b,(0,-.14,-1.95)); box(4.9,.08,.8,paint('#2f6b8a',1.5,.08),r2); text('SUBPROFESSIONAL',.40,paint('#f6eedc',3,.05),r2,(0,-.07,0))
    st=empty('stk',p.arm[1][2],(0,-.05,-.45),(R(180),0,0)); tube([(0,.05,.05),(1.7,.035,.035)],6,paint('#e2a62e',3,.1),st)
    def u(t,c):
        pop(n,t,1.3); pop(r1,t,4.2); pop(r2,t,5.08); h=max(bk(t,a,a+.2)*(1-ez(t,a+.3,a+.7)) for a in (1.2,4.1,5.0)); p.pose(yaw=10*S(t*2.2),tilt=6*S(t*2.7),nod=-6,mouth='grin' if S(t*9)>-.2 else 'open',mo=.6,brow=(.04+.1*h,.1+.1*h),blink=blink(t,.12),up=.22*h,L=(26,20,95,-40),A=(28+60*h,10,40+70*h,-20)); k=ez(c,0,6.5); return (lp(.4,-.4,k),lp(-8.6,-8.0,k),5.6),(0,0,6.75),24,lp(1.5,-1.5,k)
    return u
def a2():
    office(); indoor(1); cf=confetti(80,8,8,3); g=Person((-1.75,-.4,0),12,skin='#a5663f',shirt='#23304a',style='mom',wide=1.02,jaw=.92,seed=21); d=Person((1.75,-.4,0),-12,skin='#8f5533',shirt='#e6e2da',style='extra',seed=22,wide=1.1); m=Person((0,3.6,.2),0); table((0,2.0,1.5),5,1.6); bookstack(7,None,(-1.7,2.0,1.6),2); bookstack(8,None,(1.7,2.0,1.6),5)
    cp=empty('cap',g.head,(0,.05,1.62)); box(2.5,2.5,.12,paint('#1d2136',2,.1),cp,(0,0,.16),(R(-6),0,R(45))); tube([(-.3,.86,.86),(.1,.8,.8)],9,paint('#1d2136',2,.1),cp); box(.06,.06,.9,paint('#e9b23a',2,.1),cp,(1.35,-.55,-.3)); 
    for x in (-1,1): box(.28,.06,1.5,paint('#e9b23a',2,.1),g.body,(.22*x,-.98,2.0),(0,R(16*x),0))
    tube([(0,.36,.36),(.08,.36,.36)],10,paint('#e9b23a',2,.1,emit=.15),g.body,(0,-.98,1.1),(R(90),0,0))
    hh=ball(1.12,paint('#e9b23a',1.5,.1),d.head,(0,.08,.72),10,6,half=True); hh.scale=(1.12,1.12,1.02); box(2.1,1.1,.1,paint('#e9b23a',1.5,.1),d.head,(0,-.85,.80)); lic=paper([('LICENSE',.24,'#2f8a4a',0,.0)],d.body,(0,-1.7,1.15),(R(-10),0,0),1.7,.9)
    s_=empty('sg',None,(0,.6,9.6)); box(6.0,.14,1.7,paint('#2f8a4a',1.2,.08),s_); text('NO EXAM NEEDED*',.52,paint('#f6eedc',3,.05),s_,(0,-.1,.0))
    def u(t,c):
        e1=bk(t,6.65,6.95); e2=bk(t,8.0,8.3); q=t>10.3; cf(c,q); s_.location.z=lp(15,9.6,bk(t,10.3,10.7)); b=t*2*math.pi*1.1
        g.pose(dy=0,dx=lp(-5,0,e1),tilt=(8*S(b) if q else 3*S(t*3)),up=.2*abs(S(b))*q,yaw=8*S(t*2),mouth='grin',brow=(.1,.1),blink=blink(t,.15),L=(lp(12,120,q),0,40,0),A=(lp(12,40,q),0,60,-30)); d.pose(dx=lp(5,0,e2),tilt=(-8*S(b) if q else 3*S(t*3+1)),up=.2*abs(S(b+1.5))*q,yaw=-8*S(t*2),mouth='grin',brow=(.1,.1),blink=blink(t,.15,.7),L=(12,42,78,20),A=(12,42,78,20))
        m.pose(yaw=lp(0,-22 if t<8 else 22,ez(t,6.9,7.3)) if t<10.3 else 0,mouth='flat' if not q else 'open',mo=.7,brow=(.03+.09*q,.03+.09*q),browt=12,blink=blink(t,.3,.2) if not q else 0,L=(14,50,60,30),A=(14,50,60,30)); k=ez(c,6.4,12.2); return (lp(-.7,.5,k),lp(-9.7,-8.9,k),4.6),(0,0,5.0),24,lp(-2,2,k)
    return u
def a3():
    loft_room(True); area((-3,-3,5.2),(0,-1,3),260,'#ffb45a',1); area((4,-6,5),(0,0,4),200,'#7f8fd8',3); area((-6,4,8),(0,0,4),350,'#5f78d8',3); area((0,-5,2.5),(0,0,4.3),110,'#ffc58a',1.5); p=Person(); table((0,-2.3,1.5),7,2.6); 
    for i,(x,y,n) in enumerate([(-2.3,-2.0,10),(2.3,-2.0,11)]): bookstack(n,None,(x,y,1.6),i+1)
    tr=ball(.09,glow('#a8dcee',.7),p.head,(0,0,0),6,5,(1,.7,1.6))
    def u(t,c):
        f,mo=flap(t,[(12.77,13.8)]); z=ez(t,12.5,14.2); tr.location=(-.42,-.92,.0-.75*z); p.pose(lean=14,nod=-6-3*z,tilt=-8*z,look=(0,4),mouth='open' if f else 'flat',mo=mo*.45,brow=(.02,.02),browt=20,blink=blink(t,.32,1.0),L=(14,53,60,34),A=(14,53,60,34),up=-.1*bk(t,12.3,12.6)); k=ez(c,12.1,14.5); return (.2,lp(-6.6,-5.7,k),3.9),(0,-.4,3.75),23,lp(0,4,k)
    return u
def b1():
    stage(); indoor(1); area((0,-6,8),(0,0,5),420,'#ffe2b8',3); p=Person((2.55,.7,0),-16,**BOY); bk_=empty('book',None,(-.75,0,0)); cv=paint('#23407a',1,.08); box(4.4,1.3,6.2,cv,bk_,bev=.08); box(4.1,1.34,5.9,paint('#efe3c8',4,.08),bk_,(.2,.0,0)); box(4.4,.2,6.2,cv,bk_,(0,-.68,0),bev=.05); gd=paint('#f0c75c',3,.06)
    text('1987',.95,gd,bk_,(0,-.80,1.75)); text('KONSTITUSYON',.42,gd,bk_,(0,-.80,.85)); text('NG PILIPINAS',.34,gd,bk_,(0,-.80,.3)); box(3.2,.04,.07,gd,bk_,(0,-.8,-.1))
    c1=empty('c1',bk_,(0,-.95,-.85)); box(3.5,.1,.75,paint('#b5302a',1.5,.06),c1); text('PRESIDENTE',.40,paint('#f6eedc',3,.05),c1,(0,-.08,0)); c2=empty('c2',bk_,(0,-.95,-1.8)); box(3.5,.1,.75,paint('#2f8a4a',1.5,.06),c2); text('MGA SENADOR',.38,paint('#f6eedc',3,.05),c2,(0,-.08,0))
    def u(t,c):
        x=cl((t-1.15)/.35); z=lp(16,1.35,x*x); bo=.35*S((t-1.5)*9)*math.exp(-(t-1.5)*6) if t>1.5 else 0; bk_.location.z=z+abs(bo); bk_.rotation_euler=(0,R(lp(12,0,x)+bo*6),R(5)); pop(c1,t,3.95); pop(c2,t,5.0); j=t-1.5; hop=max(0,.9*S(j*7))*(0<j<.45); sh=t<1.5
        p.pose(up=hop,lean=3,yaw=(8*S(t*3) if sh else -20),nod=(lp(-3,-22,ez(t,.95,1.3)) if sh else -4),tilt=0 if sh else 6*S(t*2),mouth='grin' if t<1.1 else 'open' if t<2.3 else 'flat',mo=1,brow=(.12,.12) if t>1.1 else (.05,.05),browt=0 if t<2.3 else 16,blink=blink(t,.05),look=(-14,0) if not sh else (0,10),L=(lp(12,60,t>1.3)*(1 if t<2.4 else .5),0,30,0),A=(lp(12,80,t>1.3)*(1 if t<2.4 else .3),0,40,0)); k=ez(c,0,6.2); sk=.12*S(c*60)*math.exp(-(c-1.5)*7) if c>1.5 else 0; return (lp(.5,-.5,k)+sk,lp(-10.6,-9.2,k),4.0+sk),(0,0,4.1),24,lp(3,-2,k)
    return u
def b2():
    stage(); indoor(1); area((0,-6,8),(0,0,5),420,'#ffe2b8',3); bk_=empty('book',None,(-1.35,.6,1.35),(0,0,R(8))); cv=paint('#23407a',1,.08); box(4.0,1.3,6.2,cv,bk_,bev=.08); gd=paint('#f0c75c',3,.06); text('1987',.85,gd,bk_,(0,-.70,2.1)); text('KONSTITUSYON',.38,gd,bk_,(0,-.70,1.35)); p=Person((1.75,.2,0),-24,skin='#a5663f',shirt='#3a4258',style='extra',seed=31,wide=1.12,jaw=1.15); tag(p,'KONGRESO','#b5302a'); s_=paper([('+ DAGDAG',.30,'#23304a',0,.18),('RULE',.36,'#c2281e',0,-.28)],None,(0,0,0),(0,0,0),1.9,1.25,'#f7dd6a')
    def u(t,c):
        q=ez(t,6.9,7.8); b=t>8.25; j=max(0,t-8.25); s_.location=(lp(.9,-.75,q),-1.25,lp(3.0,3.35,q)) if not b else (-.75+3.1*j,-1.25-1.2*j,3.35+4.2*j-7.5*j*j); s_.rotation_euler=(0,R(8*S(t*8)*(not b)+420*j),0)
        p.pose(lean=6,dx=lp(0,-.35,q)*(1-ez(t,8.25,8.5)),yaw=lp(-16,-30,q) if t<8.9 else 14,nod=-3,tilt=6*S(t*4),mouth='grin' if t<8.25 else 'open',mw=.9,mo=.9,brow=(.0,.14) if not b else (.12,.12),browt=0 if not b else 18,blink=blink(t,.15,.4),look=(-12,2) if t<8.9 else (4,0),L=(lp(16,34,q) if not b else 60,lp(40,66,q) if not b else 0,lp(60,30,q),0),A=(14 if not b else 60,0,20 if not b else 70,-20)); k=ez(c,6.2,9.55); return (lp(-.5,.5,k),lp(-9.0,-8.3,k),3.9),(.1,0,3.9),24,lp(-3,2,k)
    return u
def b3():
    office(); indoor(); p=Person(**BOY); table((0,-2.3,1.5),4.6,2.4); g=paper([],None,(.2,-2.5,1.62),(R(-90),0,0),1.7,1.9); lines(g,7,1.3,.7); pencil(p.arm[1][2],(.0,-.22,-.5),(R(150),R(25),0)); s_=paper([('SINO ANG',.62,'#f3ead6',0,.45),('EXAMINER?',.66,'#f0c75c',0,-.45)],None,(0,6.6,9.8),(0,0,0),6.6,2.6,'#23423c'); sw=[ball(.09,glow('#a8dcee',.6),p.head,(0,0,0),6,5,(1,.7,1.5)) for i in range(4)]
    def u(t,c):
        for i,o in enumerate(sw): z=((t*1.1+i*.27)%1); o.location=((-1,1,1,-1)[i]*(.62+.09*i),-.95+.1*i,1.0-1.4*z)
        p.pose(lean=12,nod=lp(10,-6,ez(t,10.6,10.9)),yaw=22*S((t-9.7)*3.6),tilt=5*S(t*3),look=(16*S((t-9.7)*3.6),0),mouth='flat' if t<11.4 else 'open',mo=.5,brow=(.1,.1),browt=18,blink=blink(t,.02),L=(20,60,128,10),A=(12+3*S(c*26),53,58+3*S(c*26),30)); k=ez(c,9.55,12.5); return (lp(-1.2,.3,k),lp(-8.6,-6.9,k),4.6),(0,0,4.4),23,lp(3,-4,k)
    return u
def b4():
    loft_room(); warm(); p=Person((0,.2,0)); bx=empty('bx',None,(0,-2.4,1.55)); bm=paint('#2f6b8a',1.2,.08); box(2.9,1.7,2.1,bm,bx,(0,0,0),bev=.06); box(3.1,1.9,.22,paint('#23304a',1.5,.08),bx,(0,0,1.12)); box(1.5,.24,.06,paint('#0c0c12',4),bx,(0,-.2,1.24)); text('HALALAN',.52,paint('#f6eedc',3,.05),bx,(0,-.90,.1)); v=paper([('BOTO MO',.30,'#b5302a',0,.12)],None,(0,-2.6,4),(0,0,0),1.35,1.0); table((0,-2.4,.45),7,2.8)
    def u(t,c):
        y=t>12.55; d=ez(t,13.4,13.85); v.location=(.0,-2.62,lp(3.45,2.15,d)); p.pose(lean=8+4*bk(t,12.55,12.8),nod=-6,tilt=8*bk(t,12.55,12.8),yaw=-3,mouth='grin' if t>12.6 else 'open',brow=(.03,.18) if y else (.05,.05),blink=blink(t,.18,.5),squint=.3,L=(16,10,30,0),A=(4,lp(74,60,d),lp(46,40,d),24)); k=ez(c,12.45,14.6); return (.3,lp(-7.4,-6.7,k),4.3),(0,-.6,3.65),23,lp(5,2,k)
    return u
def c1():
    stage(); indoor(1); area((0,-7,8),(0,0,5),420,'#ffe2b8',3); pl=empty('pl',None,(0,.3,-.2)); box(7.4,1.9,.3,paint('#b8793f',1.2,.12),pl); obj('ful',[(-1.0,-.7,0),(1.0,-.7,0),(1.0,1.2,0),(-1.0,1.2,0),(0,-.7,1.5),(0,1.2,1.5)],[(0,1,2,3),(0,1,4),(3,2,5),(0,3,5,4),(1,2,5,4)],paint('#2f6b8a',1.2,.1),None,(0,0,-1.8)); sc=.74
    a=Person((-2.15,.3,0),12,scale=sc,skin='#a5663f',shirt='#b8573d',style='mom',wide=1.05,jaw=.92,seed=8); b=Person((2.15,.3,0),-12,scale=sc,skin='#8f5533',shirt='#7a8a4a',style='extra',seed=13,wide=.95,jaw=.9); m=Person((0,3.6,0),0,scale=.86)
    s1=empty('s1',None,(-1.62,-.8,7.2)); box(3.0,.12,1.6,paint('#b5302a',1.3,.07),s1); text('BOTANTE',.42,paint('#f6eedc',3,.05),s1,(0,-.09,.34)); text('ANG HUSGA',.34,paint('#f0c75c',3,.05),s1,(0,-.09,-.3)); s2=empty('s2',None,(1.62,-.8,7.2)); box(3.0,.12,1.6,paint('#2f8a4a',1.3,.07),s2); text('DAPAT MAY',.34,paint('#f6eedc',3,.05),s2,(0,-.09,.34)); text('STANDARD',.42,paint('#f0c75c',3,.05),s2,(0,-.09,-.3))
    def u(t,c):
        pop(s1,t,1.2); pop(s2,t,6.55); A=-1*ez(t,.8,1.5)+2*ez(t,5.0,5.7)-1*ez(t,8.6,9.2)+.12*S(t*5); an=-A*9; pl.rotation_euler=(0,R(-an),0); fa,ma=flap(t,[(.1,.9),(1.25,4.5)]); fb,mb=flap(t,[(5.1,6.2),(6.65,8.3)]); e=t>8.65; h=S(R(an))*2.15
        for p,f,mo,sd,on in ((a,fa,ma,-1,t<5),(b,fb,mb,1,t>=5)):
            z=.0+(-1)*sd*(-h)+1.28-.03; p.pose(up=z,sway=0,tilt=5*S(t*3+sd),nod=-3,yaw=-sd*14*(not e),mouth='grin' if e else 'open' if f else 'flat',mo=mo,brow=(.1,.1) if f or e else (-.02,-.02),browt=0 if f or e else -12,blink=blink(t,.18,sd*.4+.5),L=(lp(12,50,f or e),lp(0,20,f),lp(20,90,f or e),-30*(f or e)),A=(lp(12,50,f or e),lp(0,20,f),lp(20,90,f or e),-30*(f or e)))
        m.pose(yaw=lp(-26,26,ez(t,4.9,5.3)) if not e else 0,tilt=5*S(t*2),nod=4,mouth='grin' if e else 'flat',brow=(.05,.12),blink=blink(t,.12,.9),up=.25,L=(10,0,12,0),A=(10,0,12,0) if not e else (30,20,100,-30)); k=ez(c,0,11.8); return (lp(-.6,.6,k),lp(-9.9,-9.5,k),4.2),(0,0,3.9),24,lp(-2,2,k)
    return u
ADD=[('A',a1,0,6.45),('A',a2,6.45,12.1),('A',a3,12.1,349/24),('B',b1,0,6.2),('B',b2,6.2,9.55),('B',b3,9.55,12.45),('B',b4,12.45,349/24),('C',c1,0,284/24)]
if __name__=='__main__':
    import lib; a=sys.argv[sys.argv.index('--')+1:]; out,ids,mode,w,h=os.path.abspath(a[0]),[int(x) for x in a[1].split(',')],a[2],int(a[3]),int(a[4]); os.makedirs(out,exist_ok=True)
    for i in ids:
        S0,f,t0,t1=ADD[i]; lib._m.clear(); reset(); setup(w,h,'#8a7a78' if f is not a3 else '#4a5488',.5,4,16 if mode!='full' else 20); u=f(); cam=camera((0,-8,4),(0,0,4),24); sc=bpy.context.scene
        fr=range(round(t0*24),round(t1*24)) if mode=='full' else [int(24*(t0+(t1-t0)*float(m))) for m in mode.split('/')]
        for j,n in enumerate(fr):
            fn=f'{out}/{S0}{n:05d}.png' if mode=='full' else f'{out}/q{i}_{j}.png'; c=n/24; t=(n//2*2)/24; r=u(max(t,t0),c); camera(r[0],r[1],r[2],r[3],cam); sc.render.filepath=fn; bpy.ops.render.render(write_still=True)
        print('SHOT',i,len(fr),flush=True)
