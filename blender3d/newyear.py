# New Year special: Bilang ng Daliri   blender -b --factory-startup -P blender3d/newyear.py -- outdir ids mode w h   (mode: full, or 0.3/0.8 for previews)
# Every shot uses its own clock (s = seconds from the start of the shot). TIMES holds the length of each shot and when each line is said in it.
import sys,os,time,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ep3 import *
import realism
HERE=os.path.dirname(os.path.abspath(__file__))
TITO=dict(skin='#96593a',hair='#1a1512',shirt='#d06a2c',style='extra',seed=61,wide=1.12,jaw=1.15); TITA=dict(skin='#b0744e',hair='#5a2a1c',shirt='#c23f6d',style='mom',seed=62,wide=1.1,jaw=1.0)
# (name, length, [(start,end) of each spoken line])
SH=json.load(open(os.path.join(HERE,'..','newyear','times.json')))
V={k:v[1] for k,v in SH.items()}; D={k:v[0] for k,v in SH.items()}
def tito(loc=(0,0,0),rot=0,cool=True,**k):
    p=Person(loc,rot,**{**TITO,**k}); hr=paint('#1a1512',5,.3,rough=.7)
    for x in (-1,1): obj('mus',[(.0,-1.0,-.34),(.0,-1.0,-.48),(.32*x,-.95,-.44),(.50*x,-.80,-.62),(.42*x,-.86,-.44),(0,-.86,-.34),(0,-.86,-.48),(.46*x,-.72,-.60),(.40*x,-.74,-.42)],[(0,1,2),(0,2,4),(2,3,4),(0,4,8,5),(1,6,7,3,2),(3,7,8,4)],hr,p.head,(0,-.07,0))
    if cool: shades(p)
    g=paint('#e9b23a',2,.1,rough=.3)
    for i in range(11): a=R(-75+15*i); ball(.075,g,p.body,(.62*S(a),-.70-.10*math.cos(a),2.72-.42*math.cos(a)),7,5)
    q=random.Random(5)
    for x,z in ((-.7,1.9),(.55,2.1),(-.15,1.35),(.8,1.1),(-.75,.8),(.2,.55)): 
        for j in range(5): a=R(72*j); ball(.12,paint('#f2e2b8',2,.1),p.body,(x+.13*math.cos(a),-.93+.12*abs(x),z+.13*S(a)),6,4,(1,.35,1))
    # bandaged hand: two fingers are gone, so 5 + 3 = 8
    ha=p.arm[0][2]; w=paint('#f4efe4',3,.06); fx=[o for o in ha.children if o.name.startswith('box')]; fx.sort(key=lambda o:o.location.x)
    F_=[o for o in fx if o.location.z<-.45]
    for o in F_[:0]+F_[2:]: bpy.data.objects.remove(o)
    for i in range(4): tube([(-.13,.27,.18),(.0,.30,.21),(.13,.27,.18)],9,w,ha,(0,0,-.02-.13*i),(R(6*(-1)**i),R(9*(-1)**i),0))
    for o in fx:
        if o not in F_: o.location=(o.location.x*1.28,o.location.y-.05,o.location.z-.06)   # thumb clear of the bandage
    return p
def bomb(par,loc=(0,0,0),rot=(0,0,0),s=1):
    g=empty('bomb',par,loc,rot); g.scale=(s,)*3; tube([(-.85,.42,.42),(.85,.42,.42)],14,paint('#c22f2a',1.6,.1),g); tube([(-.93,.44,.44),(-.78,.44,.44)],14,paint('#e9b23a',2,.1),g); tube([(.78,.44,.44),(.93,.44,.44)],14,paint('#e9b23a',2,.1),g); tube([(.9,.035,.035),(1.25,.03,.03,.08,0)],6,paint('#e6dcc4',3,.1),g)
    text('SUPER',.27,paint('#f6eedc',3,.05),g,(0,-.44,.22)); text('TITO',.36,paint('#f0c75c',3,.05),g,(0,-.44,-.18)); return g
def star(loc,s,cols=('#ffcf4a','#e0453a')):
    g=empty('parol',None,loc); g.scale=(s,)*3
    for i in range(5):
        a=R(90+72*i); P=lambda r,b,y: (r*math.cos(b),y,r*math.sin(b))
        obj('ray',[P(1,a,0),P(.42,a+R(36),0),(0,-.28,0),P(.42,a-R(36),0)],[(0,1,2),(0,2,3)],glow(cols[i%2],1.6),g)
    for i in range(16): a=R(22.5*i); ball(.06,glow('#fff0b8',4),g,(1.12*math.cos(a),0,1.12*math.sin(a)),5,4)
    for x in (-.5,.5): box(.08,.04,.9,glow('#e85a8a',1.2),g,(x,0,-1.35))
    return g
def bursts(L,seed=1):
    """fireworks far behind the houses: (x,z,start,size,colour)"""
    q=random.Random(seed); A=[]
    for x,z,t0,r,col in L:
        for ringn,(n,k) in enumerate(((22,1),(13,.6))):
            for i in range(n):
                a=2*math.pi*i/n+q.uniform(-.06,.06); o=box(.13,.05,.55,glow(col if ringn==0 else '#fff0c8',7),None,(x,16.5,z),(0,math.pi/2-a,0)); A.append((o,x,z,t0,r*k*q.uniform(.92,1.05),a))
    def up(s,loop=2.4):
        for o,x,z,t0,r,a in A:
            f=((s-t0)%loop)/1.5 if s>t0 else 9; on=0<f<1; o.hide_render=not on
            if on: e=1-(1-f)**3; o.location=(x+r*e*math.cos(a),16.5,z+r*e*math.sin(a)-1.2*f*f); o.scale=(1-f*.7,1,max(.05,(1-f)**1.2))
    return up
BL=[(-5,13.5,0,3.0,'#ff6a4a'),(4.5,15,.7,3.4,'#ffd04a'),(-1,17.5,1.4,2.6,'#5ad0e8'),(7.5,11.5,1.9,2.4,'#e85aa8')]
def kalye(sky='#141b46',parol=True,lamp=1):
    """night street with small houses, lit windows, parols and string lights"""
    box(60,34,.2,paint('#3d3f4c',.6,.12,rough=.55),loc=(0,2,-1.9)); box(60,3,.35,paint('#6a6672',.8,.1),loc=(0,6.2,-1.75)); box(140,.1,90,glow(sky,.55),loc=(0,26,20))
    cs=['#4f7f86','#a8574a','#b98a45','#6b5a86','#5d8060']; rd=random.Random(12)
    for i in range(5):
        x=-10.4+5.2*i; h=[6.2,7.6,5.6,7.2,6.4][i]; box(5.0,3,h,paint(cs[i],.8,.12),loc=(x,9.2,-1.8+h/2)); obj('roof',[(-2.8,-2,0),(2.8,-2,0),(2.8,1.6,1.5),(-2.8,1.6,1.5)],[(0,1,2,3)],paint(['#7a3a30','#4a4a58','#8a4a34','#3f5a58','#6a3a40'][i],1.2,.15),None,(x,9.2,-1.8+h)); fr=paint('#2c2226',2)
        for wx in (-1.25,1.25):
            box(1.5,.1,1.5,glow('#ffc970',1.1),loc=(x+wx,7.66,2.0)); 
            for d in (-.75,0,.75): box(.1,.14,1.6,fr,loc=(x+wx+d,7.6,2.0)); box(1.6,.14,.1,fr,loc=(x+wx,7.6,2.0+d))
        box(1.2,.1,2.6,paint('#4a2e22',1.4,.12),loc=(x,7.66,-.4))
    city(18,-3,12,-20,20,4,('#232a55','#2a3160','#1f2548'))
    for i in range(46): box(.22,.05,.3,glow('#ffc65c',3),loc=(rd.uniform(-18,18),16.6,rd.uniform(1,6.5)))
    LC=['#ff5a4a','#ffd04a','#5ad08a','#5ab8ff']
    for r,(y,z0) in enumerate(((5.2,9.6),(3.6,11.2))):
        for i in range(27): u=(i%9)/8; ball(.12,glow(LC[(i+r)%4],5),None,(-11+22*i/26,y,z0-1.1*S(math.pi*u)),6,4)
    if parol: star((-4.2,5.6,7.3),1.15); star((4.4,5.6,7.6),1.3,('#5ad08a','#ffcf4a'))
    sun((48,0,28),1.0,'#8fa8ff',6); area((-5,-5,8),(0,0,4),900*lamp,'#ffc07a',3); area((5,-6,5),(0,0,4),380*lamp,'#9ab0ff',3)
def flash(col='#ffb060',e=700):
    a=area((0,6,14),(0,0,4),0,col,4)
    def up(s): a.data.energy=e*max(0,1-((s%.8)/.5))
    return up
def bandhide(p): return dict(L=(14,-46,38,0))
def dog(loc,rot=0,col='#b98a55',s=1):
    g=empty('dog',None,loc,(0,0,R(rot))); g.scale=(s,)*3; m=paint(col,2,.15); d=paint('#1d1614',3,.2); b=empty('db',g,(0,0,.95))
    tube([(-.85,.30,.34),(-.4,.42,.44),(.4,.36,.40),(.8,.30,.32)],10,m,b,(0,0,0),(0,R(90),0)); h=empty('dh',b,(1.0,0,.5)); ball(.42,m,h,(0,0,0),10,7); tube([(0,.24,.2),(.5,.15,.13)],8,m,h,(.25,0,-.1),(0,R(90),0)); ball(.09,d,h,(.78,0,-.05),6,5)
    for y in (-1,1): obj('dear',[(-.1,.12*y,.3),(.16,.12*y,.34),(.02,.34*y,.72),(.02,.30*y,.28)],[(0,1,2),(1,3,2),(3,0,2),(0,3,1)],d,h); ball(.06,d,h,(.34,.2*y,.12),6,5)
    lg=[]
    for x in (-.6,.6):
        for y in (-.2,.2): e=empty('dl',b,(x,y,-.15)); tube([(0,.12,.12),(-.8,.09,.09)],7,m,e); lg.append(e)
    tl=empty('dt',b,(-.85,0,.2)); tube([(0,.09,.09),(.7,.04,.04,-.25,0)],7,m,tl); return g,b,h,lg,tl
def horn(par,loc,rot,s=1):
    g=empty('horn',par,loc,rot); g.scale=(s,)*3; 
    for i in range(6): r=lambda k:.07+.075*k; tube([(.36*i,r(i),r(i)),(.36*(i+1),r(i+1),r(i+1))],12,paint(['#e0453a','#ffcf4a'][i%2],2,.06),g)
    return g
def big(txt,size,col,loc,sub=None,par=None): return text(txt,size,paint(col,3,.05),par,loc)
def n00():   # Tito enters: Tabi! Expert ako d'yan!
    kalye(); fb=bursts(BL); p=tito((0,0,0),0); b=bomb(p.body,(.75,-1.75,1.5),(R(-8),R(22),0),1.25)
    def u(s):
        k=ez(s,0,.55); fb(s+.6); w=S(s*7)*(1-k); p.pose(dx=lp(-5.5,0,bk(s,0,.55)),up=.2*abs(w),lean=6,yaw=6*S(s*2.2),tilt=lp(10,-7,k),nod=-6,brow=(.1,.1),L=(26,-30,60,0),A=(20,44,72,26),**talk(s,V['n00'],'grin')); z=ez(s,0,D['n00']); return (lp(.8,.1,z),lp(-9.4,-7.6,z),3.3),(0,0,4.1),24,lp(-6,3,z)
    return u
def n01():   # Migz deadpan, Tito hides the bandage
    kalye(); fb=bursts(BL,2); m=Person((-1.0,-.6,0),6); p=tito((2.2,.7,0),-14)
    def u(s):
        fb(s+2); h=bk(s,.55,.95); m.pose(yaw=14,tilt=5,nod=-1,look=(16,0),brow=(-.02,-.02+.2*ez(s,.25,.5)),blink=blink(s,.32,.9),**SIDE,**talk(s,V['n01'])); p.pose(yaw=-18,tilt=-5,mouth='grin',mw=1.04,brow=(.12,.12),L=(lp(20,14,h),lp(60,-52,h),lp(100,30,h),0),A=(12,0,14,0)); z=ez(s,0,D['n01']); return (lp(.3,-.1,z),lp(-8.4,-7.4,z),4.0),(.2,0,4.1),24,2
    return u
def crowd():
    A=[lolo((-3.0,.4,0),14),Person((3.0,.4,0),-12,**TITA),Person((-1.05,1.0,0),4)]; return A
def n02():   # Countdown na!
    kalye(); fb=bursts(BL,3); cf=confetti(120,5,10,5); A=crowd(); p=tito((1.0,-.7,0),-4); sg=empty('sg',None,(0,3.0,10.2)); box(6.6,.2,2.3,paint('#1c2040',1.2,.08),sg); text('11:59',1.5,glow('#ffcf4a',2.5),sg,(0,-.14,0)); box(6.9,.1,2.6,paint('#e0453a',1.2,.08),sg,(0,.1,0))
    def u(s):
        fb(s+1); cf(s+2)
        for i,o in enumerate(A+[p]): b=s*8+i*1.3; o.pose(up=.28*abs(S(b)),tilt=6*S(b),nod=-8,yaw=8*S(s*3+i),mouth='open' if S(s*13+i)>-.3 else 'grin',mo=.9,brow=(.1,.1),blink=.15,L=(130+14*S(b),10,24,0),A=(130-14*S(b),10,24,0))
        z=ez(s,0,D['n02']); return (0,lp(-12.4,-11.2,z),4.6),(0,0,5.7),24,lp(-3,3,z)
    return u
def n03():   # Walo! Pito! Anim!
    kalye(); fb=bursts(BL,4); p=tito((0,0,0),0); N=[]
    for w,c in (('8','#ffcf4a'),('7','#ff7a4a'),('6','#5ad0e8')): N.append(text(w,3.4,glow(c,1.8),None,(0,3.2,10.6),ext=.2))
    def u(s):
        fb(s); T_=[a for a,_ in V['n03']]+[99]
        for i,o in enumerate(N): on=T_[i]-.05<=s<T_[i+1]-.05; o.hide_render=not on; e=max(.01,bk(s,T_[i]-.05,T_[i]+.2)); o.scale=(e,)*3
        b=S(s*9); p.pose(lean=8,up=.15*abs(b),nod=-7,tilt=6*b,brow=(.12,.12),L=(16,-42,30,0),A=(118+22*b,16,38,0),**talk(s,V['n03'],'grin')); z=ez(s,0,D['n03']); return (-.3,lp(-10.4,-9.2,z),3.2),(0,0,5.6),24,lp(4,-4,z)
    return u
def n04():   # Tito... bakit po walo agad?
    kalye(); fb=bursts(BL,5); m=Person((0,0,0),4)
    def u(s):
        fb(s+1.1); q=ez(s,.7,1.0); m.pose(yaw=12,tilt=lp(0,11,q),nod=2,look=(14,4),brow=(.0,.02+.18*q),blink=blink(s,.2,.5),L=(10,0,12,0),A=(lp(10,22,q),lp(0,50,q),lp(12,110,q),lp(0,10,q)),**talk(s,V['n04'])); z=ez(s,0,D['n04']); return (.4,lp(-7.0,-6.2,z),4.0),(0,0,4.0),23,-2
    return u
def n05():   # both hands go up: eight fingers
    kalye(); m=Person((-8,0,0),0); p=tito((0,0,0),0); a0=V['n05'][0][0]; cut=V['n05'][-1][1]+.35
    for _,_,ha in p.arm: ha.scale=(1.45,)*3
    def u(s):
        h=ez(s,.35,1.15); d=ez(s,a0+1.6,a0+2.1); p.pose(tilt=lp(0,-7,h),nod=lp(0,5,h),yaw=-5*h,brow=(.12,.12),L=(lp(12,122,h),lp(0,8,h),lp(14,42,h),-50*h),A=(lp(12,122,h),lp(0,8,h),lp(14,42,h),-50*h),**talk(s,V['n05'],'flat')); m.pose(yaw=6,look=(4,0),tilt=-3,brow=(-.05,-.05+.24*ez(s,cut+.25,cut+.5)),blink=blink(s,.3,.2),mouth='flat',**SIDE); z=ez(s,0,D['n05']); return ((lp(-.1,.1,z),lp(-9.8,-8.6,z),4.4),(0,0,4.75),24,0) if s<cut else ((-7.8,-5.6,4.1),(-8,0,4.15),23,3)
    return u
def n06():   # Bakit ganito?
    kalye(lamp=.9); m=Person(); 
    def u(s):
        q=ez(s,.1,.5); m.pose(lean=5,yaw=5*S(s*1.6),tilt=4*S(s*1.3),nod=1+3*S(s*3),look=(0,2),brow=(-.05,.12*q),browt=-8,blink=blink(s,.18,.4),L=(lp(10,28,q),30*q,lp(12,72,q),-30*q),A=(lp(10,28,q),30*q,lp(12,72,q),-30*q),**talk(s,V['n06'])); z=ez(s,0,D['n06']); return (lp(-.5,.3,z),lp(-7.8,-6.4,z),4.1),(0,0,3.9),24,lp(-2,2,z)
    return u
def board(h=6.4,w=8.0,z=7.6):
    g=empty('brd',None,(0,2.2,z)); box(w,.2,h,paint('#17324a',.9,.06),g); box(w+.35,.14,h+.35,paint('#e9b23a',1.2,.08),g,(0,.08,0)); return g
def n07():   # Dec 21 to 28: 150
    office(); indoor(1.05); g=board(); m=Person((-2.5,-.2,-.5),10); text('DISYEMBRE 21 - 28',.56,paint('#f6eedc',3,.05),g,(0,-.14,2.2)); n=empty('n',g,(0,-.16,.2)); t_=text('150',2.9,paint('#ffcf4a',2,.05),n); q_=text('NASUGATAN',.8,paint('#ff7a5a',3,.05),g,(.75,-.16,-2.1)); T_=V['n07']; st=empty('stk',m.arm[1][2],(0,-.05,-.45),(R(180),0,0)); tube([(0,.05,.05),(1.7,.035,.035)],6,paint('#e2a62e',3,.1),st)
    def u(s):
        a=T_[0][0]; c_=cl((s-a+2.2)/3.1)**1.6; t_.data.body=str(int(150*c_)); pop(n,s,a-2.3); pop(q_,s,T_[1][0]-.05); m.pose(yaw=16,tilt=4*S(s*2),nod=-7,look=(8,10),mouth='flat',brow=(.04,.08),blink=blink(s,.15),L=SIDE['L'],A=(48,22,62,-28)); z=ez(s,0,D['n07']); return (lp(.4,-.3,z),lp(-10.6,-9.6,z),5.2),(0,0,5.9),24,lp(1.5,-1,z)
    return u
def n08():   # ages 10 to 14, and one in three only watches
    office(); indoor(1.05); g=board(4.6,8.6,9.0); a_=empty('a',g,(0,-.16,0)); text('EDAD',.6,paint('#f6eedc',3,.05),a_,(0,0,1.35)); text('10 - 14',1.9,paint('#ffcf4a',2,.05),a_,(0,0,-.35)); c_=empty('c',g,(0,-.16,0)); text('MAHIGIT',.8,paint('#f6eedc',2,.05),c_,(0,0,1.25)); text('1 SA 3',1.9,paint('#ffcf4a',2,.05),c_,(0,0,-.4)); b_=empty('b',g,(0,-.16,0)); text('NANONOOD',1.05,paint('#ff7a5a',2,.05),b_,(0,0,.75)); text('LANG!',1.4,paint('#ffcf4a',2,.05),b_,(0,0,-.85))
    K=[Person((x,.0,-.6),r,beard=False,style='migs' if i!=1 else 'mom',scale=.74,seed=70+i,shirt=c,skin=k) for i,(x,r,c,k) in enumerate(((-2.7,8,'#d8b23a','#a8623a'),(0,0,'#c9607e','#b8794f'),(2.7,-8,'#4f8fb0','#8a5233')))]
    sp=area((2.7,-3,9),(2.7,0,2.5),0,'#fff0c8',1.2); hn=horn(K[2].arm[1][2],(0,-.2,-.5),(R(100),0,0),.55); T_=V['n08'][1][0]; T2=V['n08'][2][0]
    def u(s):
        q=ez(s,T_-.1,T_+.25); vis(a_,s<T_); vis(c_,T_<=s<T2); vis(b_,s>=T2); pop(a_,s,V['n08'][0][0]); pop(c_,s,T_); pop(b_,s,T2); sp.data.energy=1300*q
        for i,o in enumerate(K): f=q if i==2 else 0; o.pose(yaw=5*S(s*2+i),tilt=5*S(s*1.7+i),nod=-3,up=.16*abs(S(s*6+i))*(1-q)+.12*f,mouth='flat' if q>.5 else 'grin',mw=.85,brow=(.02+.12*f,.02+.12*f),blink=blink(s,.12,.5*i),look=(-14*q if i==1 else 0,4),L=(12,0,14,0),A=(lp(12,20,f),40*f,lp(14,70,f),10*f) if i==2 else (12,0,14,0))
        z=ez(s,0,D['n08']); return (lp(-.4,.4,z),lp(-11.4,-10.4,z),4.9),(0,0,5.5),24,0
    return u
def n09():   # go to the hospital, ask about anti-tetanus
    office(); indoor(1.1); c_=empty('cr',None,(0,6.7,10.6)); box(2.0,.12,.62,paint('#d23c34',1.5,.05),c_); box(.62,.12,2.0,paint('#d23c34',1.5,.05),c_); d=doc((-1.6,-.3,0),10); p=tito((1.9,.1,0),-14,cool=False); sg=board(2.6,8.4,9.2); sg.location.y=4.0; text('DOH 1555',.95,paint('#ffcf4a',2,.05),sg,(0,-.16,.55)); text('EMERGENCY 911',.66,paint('#f6eedc',2,.05),sg,(0,-.16,-.6))
    sy=empty('sy',d.body,(.95,-1.95,2.05),(0,R(14),0)); tube([(-.6,.2,.2),(.7,.2,.2)],12,paint('#bfe3ea',2,.05,rough=.25),sy); tube([(.7,.02,.02),(1.4,.012,.012)],6,paint('#dfe6ea',2,.05,rough=.25),sy); tube([(-1.1,.05,.05),(-.6,.05,.05)],6,paint('#dfe6ea',2,.05),sy); tube([(-1.16,.2,.2),(-1.08,.2,.2)],10,paint('#dfe6ea',2,.05),sy); T_=V['n09'][1][0]
    def u(s):
        q=ez(s,T_-.1,T_+.4); vis(sy,q>.02); d.pose(yaw=14,tilt=4*S(s*2),mouth='grin',brow=(.08,.08),blink=blink(s,.15),L=SIDE['L'],A=(lp(12,16,q),lp(0,50,q),lp(14,78,q),lp(0,18,q))); sh=S(s*34)*.05*q; p.pose(dx=sh,yaw=-16,tilt=-6-6*q,nod=3,look=(-14*q,-4),mouth='open' if q>.5 else 'flat',mo=.7+.3*abs(S(s*18)),brow=(.04+.12*q,.04+.12*q),browt=18,blink=.1,L=(26,58,84,18),A=(12,0,14,0)); z=ez(s,0,D['n09']); return (lp(-.5,.3,z),lp(-10.6,-9.6,z),4.6),(0,0,5.4),24,lp(1,-2,z)
    return u
def fruits(loc):
    g=empty('fr',None,loc); q=random.Random(8); tube([(0,1.0,.8),(.3,1.6,1.2)],14,paint('#8a5a34',1.5,.12),g)
    for i in range(30): r=1.25*math.sqrt(q.random()); a=q.uniform(0,6.3); ball(q.uniform(.24,.36),paint(['#e98a2b','#d23c34','#7aa43c','#8a4a8a','#e9c03a'][i%5],2,.1),g,(r*math.cos(a),.8*r*S(a),.42+.42*(1.25-r)),9,7)
    return g
def n10():   # tradition and luck: everyone jumps, round fruits, polka dots
    home('2027'); warm(.6); indoor(.5); table((0,-2.3,1.25),7.0,2.6,'#6f4226'); fruits((0,-2.3,1.35)); L_=lolo((-2.5,0,0),10); n=Person((2.5,0,0),-10,**MOM); m=Person((0,.5,0),0); cf=confetti(70,9,9,3)
    for p_ in (L_,n):
        for i,(x,z) in enumerate(((-.6,2.2),(.1,1.7),(.65,2.3),(-.7,1.3),(.7,1.4))): tube([(0,.17,.17),(.05,.17,.17)],12,paint('#f6eedc',2,.05),p_.body,(x,-.97+.14*abs(x),z),(R(90),0,0))
    def u(s):
        cf(s+2)
        for i,o in enumerate((L_,m,n)): b=abs(S(s*5.2+i*.9)); o.pose(up=(1.5 if o is m else .5)*b,sq=.05*(1-b),nod=-8*b,tilt=5*S(s*5+i),mouth='open' if b>.4 else 'grin',mo=.8,brow=(.1,.1),blink=blink(s,.12,i),L=(110+30*b,0,30,0),A=(110+30*b,0,30,0))
        z=ez(s,0,D['n10']); return (lp(-.6,.5,z),lp(-11.4,-10.4,z),4.9),(0,0,5.3),24,lp(-2,2,z)
    return u
def n11():   # torotot, kaldero
    kalye(); fb=bursts(BL,6); m=Person((-1.2,-.2,0),0); L_=lolo((2.2,.2,0),-10); h=horn(m.head,(0,-1.0,-.62),(R(84),0,0),1.0); k=empty('kal',L_.arm[0][2],(0,-.55,-.55),(R(-60),0,0)); tube([(-.5,.62,.62),(.4,.78,.78)],16,paint('#aeb4b8',1.6,.08,rough=.3),k); tube([(.38,.84,.84),(.5,.84,.84)],16,paint('#c9ced2',1.6,.08,rough=.3),k); st=empty('sp',L_.arm[1][2],(0,-.05,-.4),(R(150),0,0)); tube([(0,.05,.05),(1.3,.05,.05)],7,paint('#8a5a34',2,.1),st); ball(.24,paint('#8a5a34',2,.1),st,(0,0,1.4),9,6,(1,.4,1.3)); T_=V['n11'][1][0]
    def u(s):
        fb(s+.5); q=ez(s,T_-.15,T_+.1); b=S(s*20); h.scale=(1.05*(1+.05*b),)*3; m.pose(nod=-5+3*S(s*9),tilt=4*S(s*5),yaw=-52+4*S(s*4),mouth='open',mo=.4,brow=(.12,.12),blink=.45,L=(16,58,86,38),A=(12,0,14,0)); L_.pose(up=.12*abs(b)*q,yaw=-6,tilt=5*S(s*10)*q,mouth='grin',brow=(.12,.12),blink=.18,L=(12,46,62,24),A=(30,58+26*b*q,70,34)); z=ez(s,0,D['n11']); return (lp(.5,-.3,z),lp(-10,-9.2,z),4.0),(0,0,4.5),24,lp(3,-3,z)
    return u
def n12():   # Tita on the videoke; every dog leaves
    kalye(); fb=bursts(BL,7); p=Person((-1.9,.2,0),16,**TITA); mc=empty('mc',p.arm[1][2],(0,-.22,-.45),(R(150),0,0)); tube([(-.3,.09,.09),(.45,.12,.12)],9,paint('#22222a',2,.1),mc); ball(.2,paint('#c9ced2',4,.2,rough=.3),mc,(0,0,.6),10,7); ear=[ball(.13,paint('#e9b23a',2,.1),p.head,(.98*x,-.02,-.36),8,6) for x in (-1,1)]
    v=empty('vk',None,(2.2,2.6,0)); box(3.4,1.5,6.2,paint('#7a2c5a',1,.08),v,(0,0,1.3)); box(2.9,.1,2.0,glow('#1d2f7a',1.0),v,(0,-.78,3.0)); sc=empty('sc',v,(0,-.86,3.0)); text('SCORE',.42,glow('#f6eedc',1.6),sc,(0,0,.55)); text('100',1.05,glow('#ffcf4a',2.6),sc,(0,0,-.25))
    for x in (-.8,.8): tube([(0,.62,.62),(.12,.62,.62)],18,paint('#1d1a22',2,.1),v,(x,-.74,.6),(R(90),0,0)); tube([(0,.3,.3),(.18,.24,.24)],14,paint('#c9ced2',2,.1,rough=.3),v,(x,-.76,.6),(R(90),0,0))
    G=[dog((x,y,-1.8),0,c,sz) for x,y,c,sz in ((.2,-2.2,'#c08a4e',1.05),(2.3,-1.7,'#4a3a34',.9),(4.0,-2.4,'#d9cdb4',1.0))]; T_=V['n12'][0][0]; hi=T_+1.0; rg=[]
    for i in range(3): o=tube([(0,.5+.35*i,.5+.35*i),(.03,.5+.35*i,.5+.35*i)],20,glow('#ffcf4a',2),p.head,(0,-1.4-.5*i,-.5),(R(90),0,0)); o.hide_render=True
    def u(s):
        fb(s+.9); q=ez(s,hi,hi+.25); p.pose(nod=lp(-4,-24,q),lean=-6*q,tilt=lp(5*S(s*3),7,q)+2*S(s*30)*q,yaw=lp(8,12,q),mouth='open',mo=lp(.6+.4*abs(S(s*8)),1.75,q),mw=lp(1,1.15,q),brow=(.12,.12),blink=lp(.2,.8,q),L=(lp(14,120,q),0,lp(20,28,q),0),A=(18,64,104,44)); pop(sc,s,hi+.75)
        for i,(g,b,h,lg,tl) in enumerate(G):
            r=ez(s,hi+.2+.1*i,hi+.45+.1*i); f=max(0,s-hi-.3-.1*i); g.location.x=(.2,2.3,4.0)[i]+9*f; g.location.z=-1.8+.28*abs(S(s*22+i))*r; h.rotation_euler=(0,R(lp(6*S(s*3+i),-22,r)),R(lp(-60,0,r))); tl.rotation_euler=(0,R(lp(0,40,r)),R(30*S(s*14)*(1-r)))
            for j,e in enumerate(lg): e.rotation_euler=(0,R(48*S(s*24+j*1.6)*r),0)
        z=ez(s,0,D['n12']); sh=.05*q*S(s*50); return (lp(-.3,.5,z)+sh,lp(-11.0,-10.2,z),3.7+sh),(.3,0,3.9),24,lp(0,-3,q)
    return u
def n13():   # Payag ka ba?
    kalye(); fb=bursts(BL,8); cf=confetti(80,3,10,3); m=Person((-1.2,-1.0,0),8); p=tito((2.55,1.5,0),-6); h=horn(m.arm[0][2],(0,-.15,-.5),(R(110),0,0),.7); e0=V['n13'][-1][0]
    def u(s):
        fb(s); cf(s+3); k=ez(s,e0-.15,e0+.25); w=S(s*7); p.pose(yaw=-12,tilt=6*S(s*3),mouth='grin',mw=1.05,brow=(.12,.12),L=(158+14*w,4,10+12*w,0),A=(12,0,14,0)); m.pose(lean=5+7*k,yaw=4-4*k,nod=-2-5*k,tilt=3+4*k,look=(0,2),brow=(-.02+.04*k,.02+.17*k),blink=blink(s,.2,.8),L=(18,44,66,10),A=(10,0,12,0),**talk(s,V['n13'],'grin' if s>V['n13'][-1][1] else 'flat')); z=ez(s,0,D['n13']); return (lp(.6,.2,z),lp(-9.3,-8.4,z),4.1),(lp(.6,.4,z),0,4.45),24,lp(-2,3,z)
    return u
N=[n00,n01,n02,n03,n04,n05,n06,n07,n08,n09,n10,n11,n12,n13]
ST=[0]
for f in N: ST.append(ST[-1]+D[f.__name__])
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; out,ids,mode,w,h=os.path.abspath(a[0]),[int(x) for x in a[1].split(',')],a[2],int(a[3]),int(a[4]); os.makedirs(out,exist_ok=True)
    for i in ids:
        try:
            f=N[i]; night=i in (0,1,2,3,4,5,6,11,12,13); lib._m.clear(); reset(); setup(w,h,'#3a4478' if night else '#8a7a78',.55 if night else .5,4,20); u=f(); realism.hd(world=1 if night else .75); cam=camera((0,-8,4),(0,0,4),24); sc=bpy.context.scene; T0=time.time(); t0,t1=ST[i],ST[i+1]
            fr=range(round(t0*24),round(t1*24)) if mode=='full' else [round(24*(t0+(t1-t0)*float(m))) for m in mode.split('/')]
            if os.environ.get('HALF'): fr=fr[int(os.environ['HALF'])::2]
            for j,n in enumerate(fr):
                fn=f'{out}/f{n:05d}.png' if mode=='full' else f'{out}/q{i:02d}_{j}.png'
                if mode=='full' and os.path.exists(fn) and os.path.getsize(fn)>1000: continue
                c=n/24-t0; s=max((n//2*2)/24-t0,0); r=u(s); camera(r[0],r[1],r[2],r[3],cam); realism.focus(cam,r); sc.render.filepath=fn; bpy.ops.render.render(write_still=True)
            print('SHOT',i,len(fr),round(time.time()-T0,1),flush=True)
        except Exception as e:
            import traceback; traceback.print_exc(); print('FAIL',i,e,flush=True)
