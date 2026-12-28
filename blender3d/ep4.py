# Fresh Grad   blender -b --factory-startup -P blender3d/ep4.py -- outdir ids mode w h   (mode: full, or 0.3/0.8 for previews)
# Every shot uses its own clock (s = seconds from the start of the shot). ep4/times.json holds the shot lengths and line times.
import sys,os,time,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from newyear import *
from shots import s04
SH=json.load(open(os.path.join(HERE,'..','ep4','times.json'))); V={k:v[1] for k,v in SH.items()}; D={k:v[0] for k,v in SH.items()}
HRP=dict(skin='#b57a55',hair='#3a2018',shirt='#34507e',style='mom',seed=81,wide=1.0,jaw=.9)
NIGHT=(7,8,9,10,11,21)
def grad(loc=(0,0,0),rot=0,cap=True,**k):
    """Migz, or anybody else, in a toga"""
    p=Person(loc,rot,**{**dict(shirt='#1d2440'),**k})
    for x in (-1,1): box(.28,.06,1.7,paint('#e9b23a',2,.1),p.body,(.24*x,-.96,1.95),(0,R(15*x),0))
    if cap: p.cap=togacap(p.head,(0,.05,1.5))
    return p
def togacap(par,loc,rot=(0,0,0),s=1):
    c=empty('cap',par,loc,rot); c.scale=(s,)*3; m=paint('#1d2440',2,.1); box(2.4,2.4,.12,m,c,(0,0,.18),(R(-6),0,R(45))); tube([(-.26,.84,.84),(.12,.78,.78)],12,m,c); box(.06,.06,.85,paint('#e9b23a',2,.1),c,(1.3,-.5,-.25)); return c
def necktie(p,col='#2f6b8a'):
    m=paint(col,2,.08); y=-.95; obj('tie',[(-.13,y,2.86),(.13,y,2.86),(.08,y-.06,2.62),(-.08,y-.06,2.62),(.2,y-.1,1.35),(0,y-.1,1.08),(-.2,y-.1,1.35),(0,y+.12,2.0)],[(0,1,2,3),(3,2,4,5,6),(0,3,6,7),(1,2,4,7)],m,p.body)
def hr(loc=(0,0,0),rot=0):
    p=Person(loc,rot,**HRP); specs(p)
    for x in (-1,1): box(.06,.05,1.5,paint('#b5302a',2,.1),p.body,(.24*x,-.86,2.2),(R(8),R(14*x),0))
    return p
def idcard(p,l1='HR OFFICER',l2='',s=1):
    g=empty('idc',p.body,(0,-1.06,1.28)); g.scale=(s,)*3; box(.95,.05,1.2,paint('#f6eedc',2,.03),g); box(.95,.07,.3,paint('#2f6b8a',2,.05),g,(0,0,.45)); 
    if l2: text(l1,.19,paint('#b5302a',3,.03),g,(0,-.06,.02)); text(l2,.24,paint('#23304a',3,.03),g,(0,-.06,-.33))
    return g
def stamp(par=None,loc=(0,0,0),s=1):
    g=empty('stp',par,loc); g.scale=(s,)*3; w=paint('#7a4526',1.6,.15); tube([(.35,.28,.28),(.6,.2,.2),(1.3,.18,.18),(1.55,.34,.34),(1.85,.3,.3),(2.0,.12,.12)],14,w,g); box(1.9,.9,.35,w,g,(0,0,.2)); box(1.84,.84,.08,paint('#c4312a',2,.08),g,(0,0,0)); return g
def coin(par,loc,rot=(0,0,0),r=.17): return tube([(0,r,r),(.05,r,r)],14,paint('#e9b23a',2,.12,rough=.3),par,loc,rot)
def piggy(loc,s=1):
    g=empty('pgb',None,loc); g.scale=(s,)*3; m=paint('#e58a9a',1.6,.06,rough=.4); ball(.8,m,g,(0,0,.85),14,10,(1.2,1,1)); tube([(0,.26,.26),(.22,.24,.24)],10,m,g,(0,-.72,.85),(R(90),0,0))
    for x in (-1,1): ball(.07,paint('#1a1210',2,.1),g,(.3*x,-.72,1.12),7,5); obj('ear',[(-.16,0,0),(.16,0,0),(.05*x,-.1,.36)],[(0,1,2)],m,g,(.42*x,-.3,1.5)); ball(.05,paint('#a8505f',2,.1),g,(.09*x,-.95,.86),6,5)
    for x in (-.45,.45):
        for y in (-.35,.35): tube([(0,.17,.17),(.35,.2,.2)],8,m,g,(x,y,0))
    box(.5,.09,.06,paint('#5a2a34',2,.1),g,(0,0,1.64)); return g
def laptop(loc,rot=0,par=None,s=1):
    g=empty('lap',par,loc,(0,0,R(rot))); g.scale=(s,)*3; m=paint('#aab0b8',2,.05,rough=.35); box(2.2,1.5,.1,m,g); k=empty('scr',g,(0,.72,.05),(R(-14),0,0)); box(2.2,.08,1.5,m,k,(0,0,.75)); box(2.04,.03,1.34,glow('#142036',.9),k,(0,-.05,.76)); text('</>',.62,paint('#2f6b8a',2,.05),k,(0,.055,.78),(R(90),0,R(180))); q=random.Random(4); cs=['#5ad08a','#ffcf4a','#5ab8ff','#ff7a5a','#f6eedc']; z=1.3
    for i in range(8): x=-.88+.16*(i%3); w=q.uniform(.35,.95); box(w,.02,.07,glow(cs[i%5],1.6),k,(x+w/2,-.075,z)); z-=.15
    return g
def araw():
    """sunny street outside the office"""
    box(60,40,.2,paint('#9a9384',.6,.1),loc=(0,4,-1.9)); box(140,.1,90,glow('#9fd0e8',.7),loc=(0,30,20)); city(20,-3,12,-18,18,6,('#c98a5c','#b87450','#8fa3a0')); box(26,3,13,paint('#c7b48c',.7,.1),loc=(3,9.5,4.6)); box(26,.3,.5,paint('#8a6a44',1,.1),loc=(3,7.9,8.6))
    for x in (-6,-2,2,6,10): box(2.2,.1,2.6,glow('#dff0f5',.5),loc=(x,7.95,3.4)); box(2.5,.16,.16,paint('#6a4a34',2),loc=(x,7.9,2.0)); box(2.2,.1,2.4,glow('#dff0f5',.45),loc=(x,7.95,10.2))
    sun((46,0,-30),4.2,'#ffe2b0',4); area((-4,-7,7),(0,0,4),330,'#ffe0b8',4); area((5,-6,5),(0,0,4),190,'#b8d0f0',3)
def plate(loc,food=None,par=None):
    g=empty('plt',par,loc); tube([(0,.45,.45),(.08,.62,.62)],16,paint('#efe9dc',2,.03),g)
    if food=='rice': ball(.4,paint('#f8f4ea',5,.05),g,(0,0,.1),12,7,(1,1,.7)); tube([(-.35,.05,.05),(-.1,.13,.1),(.25,.1,.08),(.4,.02,.12)],9,paint('#b5702e',2,.12),g,(.1,-.2,.38),(0,R(90),0))
    return g
def pancit(loc,s=1):
    g=empty('pnc',None,loc); g.scale=(s,)*3; q=random.Random(3); tube([(0,1.2,.8),(.14,1.7,1.15)],18,paint('#c9ced2',2,.05,rough=.35),g); ball(1.35,paint('#e2b04a',5,.12),g,(0,0,.08),16,8,(1,.7,.42),half=True)
    for i in range(46): a=q.uniform(0,6.28); r=q.uniform(0,1.2); tube([(0,.035,.035),(.7,.035,.035)],5,paint(['#f0c865','#dba23c'][i%2],3,.08),g,(r*math.cos(a),.65*r*S(a),.2+.38*(1-r/1.3)),(R(q.uniform(70,100)),0,q.uniform(0,6.28)))
    for i in range(14): a=q.uniform(0,6.28); r=q.uniform(0,1.0); box(.2,.09,.06,paint(['#e9742c','#5f9a3c','#c4413a'][i%3],2,.1),g,(r*math.cos(a),.65*r*S(a),.42+.28*(1-r)),(q.uniform(-.4,.4),q.uniform(-.4,.4),q.uniform(0,3)))
    return g
def tarp(y=5.4,z=8.6,s=1):
    g=empty('tarp',None,(0,y,z)); g.scale=(s,)*3; box(9.6,.1,4.0,paint('#f3ead6',1,.05),g); box(9.6,.12,.35,paint('#b5302a',1,.06),g,(0,-.01,1.83)); box(9.6,.12,.35,paint('#2f6b8a',1,.06),g,(0,-.01,-1.83)); text('CONGRATS MIGZ!',.98,paint('#b5302a',2,.05),g,(0,-.1,.75)); text('HIRED NA!',1.35,paint('#2f8a4a',2,.05),g,(0,-.1,-.72)); return g
def gabi(tz=8.6,ty=5.4): kalye(parol=False); return tarp(3.3,tz)
def hroffice(sg='HUMAN RESOURCE',dim=1): office(sg); indoor(1.08*dim)
def desk(y=-1.9): table((0,y,1.25),6.6,2.2,'#6f5038')
def e00():   # the stamp slams: REJECTED
    hroffice(None); table((0,0,1.25),9,6,'#6f5038'); g=paper([('APPLICATION',.34,'#23304a',0,1.5),('MIGZ',.3,'#23304a',-.9,.98)],None,(0,-.2,1.42),(R(-90),0,R(4)),3.6,4.2); box(1.0,.03,1.0,paint('#d8cdb4',2,.05),g,(1.0,-.04,.75)); lines(g,6,2.8,.1,.22); rj=empty('rj',g,(0,-.07,-.55),(0,R(-10),0)); text('REJECTED',.58,paint('#c4312a',2,.05,emit=.1),rj,(0,0,0),ext=.01)
    for z in (-.44,.44): box(3.3,.02,.07,paint('#c4312a',2,.05,emit=.1),rj,(0,0,z))
    for x in (-1.62,1.62): box(.07,.02,.95,paint('#c4312a',2,.05,emit=.1),rj,(x,0,0))
    st=stamp(None,(0,0,0),1.5)
    def u(s):
        d=.16; z=lp(5.6,1.5,ez(s,0,d)**2) if s<.34 else lp(1.5,7.5,ez(s,.34,.8)); st.location=(0+1.2*ez(s,.34,.8),-.85,z); vis(rj,s>=.3); sh=.12*S(s*90)*max(0,1-(s-d)/.35) if s>d else 0; return (sh,-5.2+.3*ez(s,.3,1.3),7.7+sh),(0,-.2,1.5),26,-3
    return u
def e01():   # one foot in the air at the door
    hroffice(None); fr=paint('#5a3524',1.6,.12)
    for x in (-2.0,2.0): box(.35,.5,9.2,fr,loc=(x,1.3,2.7))
    box(4.35,.5,.4,fr,loc=(0,1.3,7.4)); box(3.7,.1,8.8,glow('#e8d9b8',.55),loc=(0,2.4,2.6)); dr=empty('dr',None,(1.85,1.3,2.7),(0,0,R(-104))); box(3.6,.16,8.8,paint('#8a5a34',1.2,.12),dr,(-1.8,0,0)); ball(.16,paint('#e9b23a',2,.1,rough=.3),dr,(-3.3,-.2,-.3),9,6); p=grad((0,0,0),0); fd=folder(p.arm[0][2]); cf=confetti(26,4,3,3)
    legs=[o for o in p.root.children if o.type=='MESH' and o.location.x>0]; L0=[(o,o.location.copy(),o.rotation_euler.copy()) for o in legs]
    def u(s):
        cf(s*.6); f=1-ez(s,2.95,3.2)*0
        for o,l,r in L0: o.location=(l.x,l.y-.75*f,l.z+.85*f); o.rotation_euler=(R(-24)*f,0,0)
        w=ez(s,.3,.6); p.pose(lean=-3+2*S(s*5)*(1-w),tilt=3*S(s*3.3),sway=3*S(s*2.6),nod=-2,look=(0,2),brow=(.12,.12),blink=1 if .95<s<1.06 else .08,L=(16,30,72,30),A=(34+6*S(s*4),10,20,0),**talk(s,V['e01'])); k=ez(s,0,D['e01']); return (lp(-.3,.3,k),lp(-9.6,-8.2,k),3.9),(0,0,3.6),24,lp(2,-2,k)
    return u
def folder(par,loc=(0,-.25,-.5),rot=(R(20),0,0)): g=empty('fld',par,loc,rot); box(1.5,.12,1.9,paint('#d9a441',1.6,.08),g); text('RESUME',.27,paint('#4a2e12',3,.05),g,(0,-.09,.2)); return g
def e02():   # the poster unrolls: 5 YEARS' EXPERIENCE
    hroffice(None); p=grad((-1.9,-.8,-1.1),14); cf=confetti(26,5,3,6); g=empty('ps',None,(.55,2.0,10.6)); box(7.0,.12,3.4,paint('#f3ead6',1,.04),g); box(7.2,.3,.3,paint('#7a4526',1.6,.12),g,(0,0,1.8)); text('JUNIOR SOFTWARE',.56,paint('#23304a',2,.05),g,(0,-.1,1.05)); text('DEVELOPER',.56,paint('#23304a',2,.05),g,(0,-.1,.4)); text('ENTRY LEVEL',.92,paint('#2f8a4a',2,.05),g,(0,-.1,-.75)); r=empty('rl',g,(0,0,-1.7)); sh=box(7.0,.1,2.7,paint('#f3ead6',1,.04),r,(0,.03,-1.35)); tx=[text("5 YEARS'",.98,paint('#b5302a',2,.05),r,(0,-.1,-.75)),text('EXPERIENCE',.86,paint('#b5302a',2,.05),r,(0,-.1,-1.85))]; rod=tube([(-3.6,.17,.17),(3.6,.17,.17)],10,paint('#7a4526',1.6,.12),g,(0,-.05,-1.7),(0,R(90),0)); d0=1.62
    def u(s):
        cf(s*.6); k=bk(s,d0,d0+.3); r.scale=(1,1,max(.01,k)); rod.location.z=-1.7-2.7*k; q=ez(s,d0,d0+.25)
        for t in tx: t.hide_render=k<.5
        p.pose(yaw=lp(18,22,q),tilt=lp(4,-6,q),nod=lp(-9,-3,q),look=(8,lp(12,4,q)),brow=(lp(.08,.13,q),lp(.08,.13,q)),blink=.05 if d0<s<d0+.5 else blink(s,.15),L=(12,0,14,0),A=(lp(40,24,q),lp(30,46,q),lp(96,92,q),-20),**talk(s,V['e02'],'grin' if s<d0 else 'flat')); z=ez(s,0,D['e02']); j=.08*S(s*70)*max(0,1-(s-d0-.1)/.3) if s>d0+.1 else 0; return (lp(.5,-.2,z)+j,lp(-12.2,-11.4,z),5.0),(0,0,5.9+j),24,lp(-2,2,z)
    return u
def e03():   # get experience first. Where? At a job!
    hroffice(); desk(); h=hr((1.75,.4,0),-14); idcard(h); p=grad((-1.8,.3,0),14); bookstack(3,None,(2.4,-1.7,1.35),4,1.3); st=stamp(h.arm[1][2],(0,-.1,-.75),.55); st.rotation_euler=(R(180),0,0)
    def u(s):
        a=V['e03']; f=flap(s,[a[0],a[2]]); g=flap(s,[a[1]]); b=ez(s,3.05,3.2); h.pose(yaw=-22,lean=3+6*b,nod=3*S(s*8)*f[0],tilt=3,look=(-8,0),mouth='open' if f[0] else 'flat',mo=f[1]*(1+.4*b),brow=(-.05,-.05),browt=12,blink=blink(s,.2),L=(12,58+10*S(s*7),52,8),A=(16,44+22*b,94-40*b,10)); q=ez(s,2.0,2.2)-ez(s,3.1,3.3); p.pose(yaw=22,tilt=lp(3,12,q),nod=1,look=(12,0),mouth='open' if g[0] else 'flat',mo=g[1],brow=(.02,.02+.17*q),blink=blink(s,.18,.7),L=(12,0,14,0),A=(12+12*q,46*q,14+92*q,-14*q)); k=ez(s,0,D['e03']); return (lp(-.4,.4,k),lp(-10.8,-9.9,k),4.6),(0,0,4.8),24,lp(-1,1,k)
    return u
def e04():   # the revolving door throws him out
    araw(); d=empty('rv',None,(-1.2,2.2,0)); fr=paint('#6a4a34',1.6,.1); gl=paint('#a8d4de',1,.03,rough=.15)
    for i in range(4):
        w=empty('wg',d,(0,0,0),(0,0,R(90*i))); box(2.7,.07,8.4,gl,w,(1.4,0,2.4)); box(.16,.2,8.6,fr,w,(2.75,0,2.4)); 
        for z in (-1.7,2.6,6.6): box(2.8,.16,.18,fr,w,(1.4,0,z))
    tube([(6.75,3.1,3.1),(7.5,3.1,3.1)],28,fr,None,(-1.2,2.2,0)); text('EXIT',.55,paint('#f0c75c',2,.05),None,(-1.2,-1.0,7.12)); p=grad((0,0,0),0); pp=[box(.8,.03,1.0,paint('#f3ead6',2,.03)) for _ in range(5)]
    def u(s):
        t0=.85; d.rotation_euler=(0,0,R(-900*min(s,1.2)-120*max(0,s-1.2))); a=R(-900*s); f=max(0,s-t0)
        p.pose(mouth='open',mo=1.1,brow=(.13,.13),blink=.05,L=(120,0,20,0),A=(120,0,20,0),dx=-1.2+1.35*math.cos(a) if not f else -.6+7.5*f,dy=2.2+1.35*S(a) if not f else .2-2.2*f,up=.1 if not f else 5.4*f-7.5*f*f,tilt=10*S(s*20)); p.root.rotation_euler=(0,R(330*f),a+R(90)) if f else (0,0,a+R(90))
        for i,o in enumerate(pp): o.hide_render=not f; o.location=(-.6+(4+i)*f,-.5-.8*i*f,3+(4+i*.8)*f-5*f*f); o.rotation_euler=(s*9+i,s*7+i,s*5)
        return (.9,-11.6,4.2),(.6,0,3.7),24,lp(-5,5,s/1.6)
    return u
def e05():   # a long line of graduates
    araw(); q=random.Random(6); G=[]; SK=['#a8623a','#b8794f','#8a5233','#96593a','#b57a55']
    for i in range(9): G.append(grad(((1.9,-3.3,3.7,.5,-1.7,2.6,-3.9,-.4,4.6)[i],.6+1.15*i,.12*i),-10+q.uniform(-6,6),skin=SK[i%5],style=['extra','mom'][i%2],seed=90+i,wide=1.02+.03*(i%3)))
    p=grad((-1.35,-1.3,0),8); g=empty('sg',None,(0,7.0,11.0)); box(9.4,.2,3.0,paint('#23304a',1,.06),g); text('HALOS 1 MILYON',.98,paint('#ffcf4a',2,.05),g,(0,-.14,.62)); text('KABATAANG WALANG TRABAHO',.5,paint('#f6eedc',2,.05),g,(0,-.14,-.68)); T_=V['e05'][1][0]+1.1
    def u(s):
        l=bk(s,0,.4); pop(g,s,T_)
        for i,o in enumerate(G): o.pose(yaw=(-24 if i<3 else 6)*ez(s,.3+.1*i,.6+.1*i)+4*S(s*1.6+i),tilt=5*S(s*1.3+i),nod=4,look=(-10 if i<3 else 0,-2),mouth='flat',brow=(.0,.0),browt=16,blink=blink(s,.35,i*.4),L=(12,0,14,0),A=(12,40,70,20))
        p.pose(dx=lp(-3.5,0,l),up=.8*S(math.pi*min(1,s/.4)) if s<.4 else 0,yaw=lp(24,30*S(s*.9)+8,ez(s,.6,1)),tilt=-6,nod=2,look=(10,2),mouth='flat',brow=(.03,.10),browt=12,blink=blink(s,.25,.3),L=(12,0,14,0),A=(14,24,50,10)); k=ez(s,0,D['e05']); return (lp(-1.0,.2,k),lp(-9.2,-12.0,k),lp(4.4,5.6,k)),(.4,0,lp(4.0,5.6,k)),24,lp(-2,1,k)
    return u
def e06():   # Nanay on the phone
    home(); warm(.7); indoor(.45); n=Person((0,0,0),0,**MOM); box(.4,.14,.8,paint('#1d1a22',2,.1,rough=.3),n.arm[1][2],(0,-.16,-.42)); l=empty('ld',n.arm[0][2],(0,-.1,-.5),(R(165),0,0)); tube([(0,.05,.05),(1.5,.05,.05)],7,paint('#c9ced2',2,.05,rough=.3),l); ball(.3,paint('#c9ced2',2,.05,rough=.3),l,(0,0,1.6),10,6,(1,1,.6)); table((0,-2.6,1.2),7,2.4,'#6f4226'); pancit((-.2,-2.7,1.3),.95)
    def u(s): b=abs(S(s*7)); n.pose(up=.14*b,yaw=-10+5*S(s*3),tilt=9,nod=-3,brow=(.11,.11),blink=blink(s,.15),L=(46+10*S(s*8),20,92,-10),A=(20,42,136,42),**talk(s,V['e06'],'grin')); k=ez(s,0,D['e06']); return (lp(.6,-.2,k),lp(-9.6,-8.4,k),4.9),(0,0,4.3),24,lp(-3,2,k)
    return u
def handaan(y=1.0):
    """neighbours behind a long table of pancit"""
    A=[lolo((-3.1,y,0),12),Person((-1.05,y+.3,0),4,**MOM),tito((1.1,y+.2,0),-4),Person((3.1,y,0),-12,**TITA)]; table((0,y-2.2,1.2),9.5,2.0,'#6f4226'); pancit((0,y-2.3,1.3),1.0)
    for x in (-3.2,-2.2,2.2,3.2): plate((x,y-2.6,1.3),'rice')
    return A
def e07():   # the whole street celebrates
    g=gabi(9.7,5.0); A=handaan(); cf=confetti(100,4,10,5)
    def u(s):
        cf(s+2)
        for i,o in enumerate(A): b=S(s*8+i*1.4); o.pose(up=.2*abs(b),tilt=6*b,yaw=6*S(s*3+i),nod=-5,mouth='open' if S(s*12+i)>0 else 'grin',mo=.8,brow=(.1,.1),blink=.15,L=(128+16*b,8,26,0),A=(128-16*b,8,26,0))
        k=ez(s,0,D['e07']); return (0,lp(-9.4,-13.4,k),lp(8.6,5.6,k)),(0,2,lp(9.6,6.2,k)),24,lp(-3,0,k)
    return u
def lumpia(par,loc=(0,0,0),rot=(0,0,0),s=1): o=tube([(-.6,.14,.14),(-.5,.19,.19),(.5,.19,.19),(.6,.14,.14)],11,paint('#c98a3a',3,.25,rough=.45),par,loc,rot); o.scale=(s,)*3; return o
def e08():   # how much is your salary?
    gabi(9.7,5.6); t=Person((.4,0,0),-4,**TITA); L_=lolo((-2.9,2.2,0),14); T2=tito((3.2,2.4,0),-14); ear=[ball(.13,paint('#e9b23a',2,.1),t.head,(1.06*x,-.02,-.36),8,6) for x in (-1,1)]; lumpia(t.arm[1][2],(0,-.2,-.6),(0,R(90),0),1)
    def u(s): f=ez(s,1.2,1.5); t.pose(lean=6+8*f,yaw=-8,tilt=lp(5*S(s*3),-10,f),nod=-2,look=(-6,0),brow=(.13,.05+.1*f),blink=blink(s,.2),L=(20,50,80,-14),A=(30,56+8*S(s*8),96,10),**talk(s,V['e08'],'grin')); L_.pose(yaw=18,mouth='grin',brow=(.1,.1),blink=.2,L=(12,30,80,20),A=(12,30,80,20)); T2.pose(yaw=-18,mouth='grin',L=(12,30,80,20),A=(12,30,80,20)); k=ez(s,0,D['e08']); return (lp(-.6,.2,k),lp(-8.8,-7.2,k),4.3),(.2,0,4.3),24,lp(3,-3,k)
    return u
def e09():   # silence, and one whole lumpia
    gabi(10.4,5.6); p=grad((0,-1.2,0),0,cap=False); A=[lolo((-3.0,2.4,0),16),Person((-1.35,3.2,0),6,**MOM),tito((1.35,3.2,0),-6),Person((3.0,2.4,0),-16,**TITA)]; lm=lumpia(None,(0,0,0),(R(90),0,0),1.15)
    def u(s):
        a=ez(s,.9,2.1); i_=ez(s,2.1,2.75); ch=s>2.75
        for i,o in enumerate(A): o.pose(yaw=[14,5,-5,-14][i],nod=2,look=([8,4,-4,-8][i],0),mouth='flat',brow=(.13,.13),blink=blink(s,.05,.5*i),L=(12,30,84,24),A=(12,30,84,24))
        p.pose(yaw=0,nod=0,tilt=0,look=(16*S(s*3.2)*(1-a),0),mouth='open' if a>.3 and not ch else 'flat',mo=.75,mw=1+(.25*abs(S(s*9)) if ch else 0),brow=(.12,.12),blink=.06 if s<3.2 else .3,L=(12,0,14,0),A=(18,lp(20,66,a),lp(60,112,a),lp(0,34,a)))
        w=max(.02,1-i_); lm.scale=(1.15,1.15,1.15*w); lm.rotation_euler=(0,R(lp(60,97,a)),0); lm.location=(lp(1.5,.69*w+.02,a),-1.2-lp(1.7,1.14,a),lp(2.4,3.74-.08*w,a)); lm.hide_render=i_>.97; k=ez(s,0,D['e09']); return (0,lp(-9.6,-7.4,k),4.4),(0,0,4.35),24,0
    return u
def kusina():
    home(); warm(.38); area((0,-2.6,9.4),(0,-1.5,1.2),700,'#ffc27a',1.6); area((-5,-5,6),(0,0,4),120,'#8fa8e0',3); tube([(0,.9,.9),(.7,.2,.2)],14,paint('#3f6b5a',1.5,.08),None,(0,-1.2,9.2)); tube([(.7,.03,.03),(12,.03,.03)],5,paint('#1d1a22',2),None,(0,-1.2,9.2)); ball(.3,glow('#ffe0a0',5),None,(0,-1.2,9.15),9,6); table((0,-2.3,1.2),6.8,2.6,'#6f4226')
def e10():   # Nanay's savings
    kusina(); n=Person((-1.75,.1,0),14,**MOM); p=grad((1.8,.1,0),-14,cap=False); piggy((-2.35,-2.2,1.3),.8); q=random.Random(5); C=[coin(None,(0,0,0),(q.uniform(-.2,.2),q.uniform(-.2,.2),0)) for _ in range(34)]; P0=[(q.gauss(0,.42),q.gauss(0,.24),q.uniform(0,.22)) for _ in C]
    def u(s):
        k=ez(s,.4,1.7); cx=lp(-1.0,.75,k)
        for o,(x,y,z) in zip(C,P0): o.location=(cx+x,-2.75+y,1.31+max(0,z*(1-abs(x))))
        a=V['e10']; f=flap(s,a[:1]); g=flap(s,a[1:]); n.pose(yaw=22,lean=5*k,nod=4,tilt=5,look=(8,-4),mouth='open' if f[0] else 'grin',mo=f[1]*.7,mw=.85,brow=(.05,.05),browt=12,blink=blink(s,.3),L=(12,40,50,10),A=(14,lp(48,70,k),lp(60,28,k),lp(20,-14,k))); w=ez(s,2.0,2.4); p.pose(yaw=-22,nod=lp(9,1,w),tilt=-5,look=(-10,lp(-12,0,w)),mouth='open' if g[0] else 'flat',mo=g[1]*.75,brow=(.04,.04),browt=20,blink=blink(s,.28,.6),L=(12,30,40,10),A=(12,30,40,10)); z=ez(s,0,D['e10']); return (lp(-.4,.4,z),lp(-10.4,-9.2,z),4.7),(0,0,4.0),24,0
    return u
def e11():   # I am full (the stomach disagrees)
    kusina(); n=Person((-1.0,-.1,0),6,**MOM); p=grad((2.5,.9,0),-20,cap=False); X=[plate((x,y,1.3)) for x,y in ((-1.6,-2.6),(.3,-2.9),(1.9,-2.4))]; G0=2.65; q=random.Random(5); [coin(None,(1.0+q.gauss(0,.35),-2.2+q.gauss(0,.15),1.31+.05*(i%4)),(0,0,0)) for i in range(18)]
    def u(s):
        g=ez(s,G0,G0+.1)*(1-ez(s,G0+1.0,G0+1.2)); j=g*S(s*70)
        for i,o in enumerate(X): o.location.z=1.3+.13*g*abs(S(s*40+i)); o.rotation_euler=(.12*j,.12*g*S(s*63+i),0)
        d=ez(s,G0+.15,G0+.35); n.pose(yaw=lp(20,16,d),nod=lp(-2,3,d),tilt=5*(1-d),dx=.05*j,look=(lp(8,14,d),0),brow=(.1,.1),blink=.05 if d and s<G0+1.4 else blink(s,.35),L=(12,lp(8,40,d),lp(20,84,d),lp(0,40,d)),A=(lp(26+8*S(s*8),12,d),lp(20,40,d),lp(84,84,d),lp(-20,40,d)),**(talk(s,V['e11'],'grin') if s<G0 else dict(mouth='flat')))
        w=ez(s,G0+.5,G0+.8); p.pose(yaw=-26,tilt=-5*w,nod=2,look=(-14,-6*w),mouth='flat',brow=(.04,.04+.16*w),browt=10*(1-w),blink=blink(s,.25,.8),L=(12,30,40,10),A=(12,30,40,10)); z=ez(s,0,D['e11']); return (lp(-.3,.1,z)+.05*j,lp(-9.4,-8.3,z),4.5),(.1,0,4.2+.03*j),24,0
    return u
def counter(): box(9,1.5,3.1,paint('#6f5038',1.1,.12),None,(0,-1.3,-.25)); box(9.4,1.9,.18,paint('#8a5a34',1.2,.14),None,(0,-1.3,1.4))
def e12():   # first-time jobseeker? it is free
    office('PUBLIC SERVICE'); indoor(1.08); counter(); k_=Person((1.7,.9,.35),-10,**CLERK); p=grad((-2.0,.4,.0),18,cap=False); T_=V['e12'][1][0]; g=empty('lb',None,(1.1,.4,8.3)); box(4.4,.16,1.9,paint('#2f8a4a',1.2,.06),g); text('LIBRE!',1.15,paint('#ffcf4a',2,.05),g,(0,-.12,0)); q=random.Random(7); C=[(coin(None,(0,0,0)),q.uniform(-.7,.7),q.uniform(-.3,.3),i*.075) for i in range(30)]; cp=togacap(p.body,(1.25,-1.5,1.75),(R(200),R(24),0),.62)
    def u(s):
        pop(g,s,T_)
        for o,x,y,d in C: f=max(0,s-d); h=max(0,3.6-7*f*f); o.location=(-.3+x*min(1,f*2),-1.6+y,1.52+h+.04*(d*13%4)); o.hide_render=s<d; o.rotation_euler=(f*9,f*7,0) if h else (0,0,0)
        w=ez(s,T_,T_+.3); k_.pose(yaw=-18,lean=4,tilt=5*S(s*3),nod=-2,brow=(.09,.09),blink=blink(s,.15),L=(12,50,72,14),A=(lp(14,96,w),lp(40,10,w),lp(70,40,w),0),**talk(s,V['e12'],'grin')); p.pose(yaw=22,nod=lp(8,-3,w),tilt=-4,look=(10,-10*(1-w)),mouth='open' if w>.5 else 'flat',mo=.6,brow=(.02+.11*w,.02+.11*w),blink=.05 if w>.3 else blink(s,.25),L=(12,0,14,0),A=(18,62,74+6*S(s*18)*(1-w),0)); z=ez(s,0,D['e12']); return (lp(-.5,.3,z),lp(-11.0,-10.0,z),4.9),(0,0,5.0),24,lp(-2,2,z)
    return u
def e13():   # the list of free papers
    office(); indoor(1.05); g=board(7.0,8.4,7.9); text('LIBRE PARA SA FIRST-TIME',.42,paint('#f6eedc',3,.05),g,(0,-.14,2.95)); text('JOBSEEKER',.42,paint('#f6eedc',3,.05),g,(0,-.14,2.4)); T_=(.25,1.05,1.6,2.55); R_=[]
    for i,w in enumerate(('NBI CLEARANCE','POLICE CLEARANCE','BARANGAY CLEARANCE','BIRTH CERTIFICATE')): r=empty('rw',g,(0,-.15,1.55-.85*i)); text(w,.52,paint('#ffcf4a',2,.05),r,(.45,0,0)); box(.52,.08,.52,paint('#2f8a4a',2,.05),r,(-3.45,0,0)); box(.12,.06,.3,paint('#f6eedc',2,.03),r,(-3.56,-.07,-.05),(0,R(-40),0)); box(.12,.06,.44,paint('#f6eedc',2,.03),r,(-3.38,-.07,.02),(0,R(35),0)); R_.append(r)
    a,b=V['e13'][1][0],V['e13'][2][0]; c1=empty('c1',g,(0,-.3,-2.55)); box(7.6,.1,1.3,paint('#2f6b8a',1.3,.06),c1); text('BARANGAY CERTIFICATION',.4,paint('#f6eedc',2,.05),c1,(0,-.08,.26)); text('na first-time jobseeker ka',.32,paint('#ffcf4a',2,.05),c1,(0,-.08,-.32)); c2=empty('c2',g,(0,-.4,-2.55)); box(7.6,.1,1.3,paint('#b5302a',1.3,.06),c2); text('ISANG BESES LANG!',.62,paint('#f6eedc',2,.05),c2,(0,-.08,0)); k_=Person((-2.7,-.6,-1.9),12,**CLERK)
    def u(s):
        for r,t in zip(R_,T_): pop(r,s,t)
        pop(c1,s,a); vis(c1,a<=s<b); pop(c2,s,b); vis(c2,s>=b); w=ez(s,b+.7,b+.9); k_.pose(yaw=10,tilt=5*S(s*2.2),nod=2*S(s*7),brow=(.08,.08+.1*w),blink=blink(s,.15),L=(12,0,14,0),A=(lp(48+5*S(s*4),16,w),lp(22,40,w),lp(66,118,w),lp(-28,6,w)),**talk(s,V['e13'],'grin')); z=ez(s,0,D['e13']); return (lp(.4,-.3,z),lp(-11.6,-10.6,z),5.2),(0,0,5.6),24,lp(1,-1,z)
    return u
def e14():   # Nanay finally eats
    home(); warm(.8); indoor(.4); n=Person((-1.3,0,0),8,**MOM); p=grad((1.9,.2,0),-14,cap=False); table((0,-2.4,1.2),7,2.4,'#6f4226'); pancit((1.6,-2.4,1.3),.8); P=[plate((-1.4,-2.5,1.3+.16*i),'rice' if i==3 else None) for i in range(4)]; sp=empty('sp',n.arm[1][2],(0,-.1,-.5),(R(160),0,0)); tube([(0,.04,.04),(.7,.04,.04)],7,paint('#c9ced2',2,.05,rough=.3),sp); ball(.17,paint('#c9ced2',2,.05,rough=.3),sp,(0,0,.82),9,6,(.8,.4,1.2)); cp=togacap(None,(3.0,-2.4,1.62),(R(180),0,0),.62); q=random.Random(3); [coin(None,(3.0+q.uniform(-.35,.35),-2.4+q.uniform(-.3,.3),1.72+.05*(i%4)),(q.uniform(-.5,.5),q.uniform(-.5,.5),0)) for i in range(24)]
    def u(s): b=.5+.5*S(s*9); n.pose(yaw=6,nod=4+5*b,tilt=4*S(s*4),mouth='open' if b>.6 else 'grin',mo=.8,mw=.9,brow=(.1,.1),blink=.75 if b<.5 else .25,L=(12,42,62,16),A=(16,lp(46,66,b),lp(70,112,b),lp(20,30,b))); p.pose(yaw=-22,tilt=-7,nod=1,look=(-12,0),mouth='grin',brow=(.07,.07),browt=10,blink=blink(s,.3),L=(12,44,86,44),A=(12,44,86,44)); k=ez(s,0,D['e14']); return (lp(.6,-.2,k),lp(-10.4,-9.2,k),4.9),(.1,0,4.2),24,lp(2,-1,k)
    return u
def chair(loc): m=paint('#4a332a',1.6,.12); g=empty('ch',None,loc); box(2.4,.25,3.4,m,g,(0,.9,1.4),bev=.1); box(2.4,1.9,.25,m,g,(0,0,-.3)); return g
def e15():   # back at HR, stamp in the air, but this time he sits
    hroffice(); desk(); chair((-1.8,.9,0)); h=hr((1.75,.4,0),-14); idcard(h); st=stamp(h.arm[1][2],(0,-.1,-.75),.6); st.rotation_euler=(R(180),0,0); p=Person((-1.8,.2,-.45),14); necktie(p); lp_=laptop((-1.7,-1.9,1.42),-6,None,.62)
    def u(s): k=bk(s,.0,.45); f=ez(s,2.2,2.4); h.pose(yaw=-22,lean=4,nod=2,tilt=-3,look=(-8,-2),brow=(-.05,-.05+.12*f),browt=10,blink=blink(s,.2),L=(12,54,52+6*S(s*6),8),A=(38,60,82+5*S(s*4),4),**talk(s,V['e15'])); p.pose(up=.7*(1-k),yaw=20,nod=lp(-2,1,k),look=(12,2),mouth='flat',brow=(.02,.06),blink=blink(s,.18,.9),L=(12,40,60,26),A=(12,40,60,26)); z=ez(s,0,D['e15']); return (lp(.4,-.4,z),lp(-10.8,-9.8,z),4.6),(0,0,4.7),24,lp(1,-1,z)
    return u
def e16():   # Grade 5, selling at the market with Nanay
    u0=s04()
    def u(s): return u0(6.9+.72*s,6.9+.72*s)
    return u
def e17():   # 500 pesos for five people
    home(); warm(.7); indoor(.5); A=[lolo((-3.05,.9,0),12,),Person((-1.55,.2,-.7),8,beard=False,style='extra',scale=.74,seed=71,shirt='#d8b23a'),Person((0,.6,0),0),Person((1.55,.2,-.7),-8,beard=False,style='mom',scale=.74,seed=72,shirt='#c9607e',skin='#b8794f'),Person((3.05,.9,0),-12,**MOM)]; table((0,-2.0,1.2),9.4,2.2,'#6f4226'); X=[plate((-3.2+1.6*i,-2.1,1.3),'rice') for i in range(5)]; g=empty('bl',None,(0,-.9,8.6)); W=[]
    for i in range(5): w=empty('w',g,(0,0,0)); box(1.16,.06,2.3,paint('#d9c06a',1.4,.08),w); box(1.0,.08,.12,paint('#8a7430',2,.05),w,(0,0,.95)); box(1.0,.08,.12,paint('#8a7430',2,.05),w,(0,0,-.95)); W.append(w)
    tx=text(PESO+'500',1.5,paint('#6a4a14',2,.05),g,(0,-.12,0)); T_=1.35; c5=[text(PESO+'100',.42,paint('#6a4a14',2,.05),w,(0,-.1,0)) for w in W]
    def u(s):
        k=bk(s,T_,T_+.35); tx.hide_render=s>T_; e=max(.01,bk(s,.0,.3)); g.scale=(e,)*3
        for i,w in enumerate(W): w.location=((i-2)*lp(1.15,1.75,k),0,-.35*abs(i-2)*k*.5); w.rotation_euler=(0,R((i-2)*5*k),0); c5[i].hide_render=s<=T_
        for i,o in enumerate(A): b=ez(s,T_+.1,T_+.3); o.pose(yaw=[14,8,0,-8,-14][i]*(1-b),nod=-7,look=(0,10),tilt=5*S(s*3+i),up=.12*abs(S(s*8+i))*b,mouth='grin' if b>.5 else 'flat',mw=.9,brow=(.09,.09),blink=blink(s,.12,.4*i),L=(12,30,84,24),A=(12,30,84,24))
        z=ez(s,0,D['e17']); return (lp(-.3,.3,z),lp(-13.0,-12.2,z),5.0),(0,0,5.2),24,0
    return u
def e18():   # the group project: only one is working
    loft_room(True); area((0,-5,7),(0,0,3.6),750,'#ffcf9a',2.5); area((-5,-4,7),(0,0,4),520,'#8fa8ff',3); area((0,2,11),(0,5,5),300,'#ffb87a',3); table((0,-1.8,1.2),8.2,2.4,'#6f4226'); p=Person((0,.5,0),0); L_=laptop((0,-1.7,1.35),180,None,1.0); area((0,-1.9,2.5),(0,.4,4.6),70,'#9fd8ff',1); Z_=[Person((x,.7,-.35),r,beard=False,style=st,seed=95+i,shirt=c,skin=k) for i,(x,r,st,c,k) in enumerate(((-3.1,12,'extra','#5c8a86','#a8623a'),(3.1,-12,'mom','#c9607e','#b8794f')))]; zz=[text('Z',.55+.18*i,paint('#f6eedc',2,.03,emit=.5),None,(0,0,0)) for i in range(6)]; sg=empty('sg',None,(0,3.5,9.4)); box(6.8,.16,1.5,paint('#23304a',1.1,.06),sg); text('GROUP PROJECT',.7,paint('#ffcf4a',2,.05),sg,(0,-.12,0)); mug((1.55,-2.0,1.3)); T_=1.62
    def u(s):
        q=ez(s,T_,T_+.25)
        for i,o in enumerate(Z_): b=S(s*2.2+i*2); o.pose(lean=9,nod=24+4*b,tilt=(12 if i else -12)+2*b,mouth='open',mo=.35+.25*b,blink=.98,brow=(.0,.0),L=(12,46,66,40),A=(12,46,66,40))
        for i,o in enumerate(zz): f=(s*.55+i*.33)%1; sd=-1 if i%2 else 1; o.location=(sd*(2.5-.5*f),-.4,5.6+2.2*f); o.scale=(.3+f,)*3; o.rotation_euler=(R(90),R(12*S(s*3+i)),0)
        p.pose(lean=lp(9,3,q),nod=lp(12,0,q),yaw=0,tilt=lp(2*S(s*9),-4,q),look=(0,lp(-16,2,q)),mouth='flat',brow=(-.03+.03*q,-.03+.2*q),blink=blink(s,.42),L=(10,46+3*S(s*26)*(1-q),66,26),A=(10,46+3*S(s*26+2)*(1-q),66,26)); z=ez(s,0,D['e18']); return (lp(.5,0,z),lp(-11.2,-9.6,z),5.0),(0,0,4.8),24,lp(-2,1,z)
    return u
def e19():   # HR wipes a tear, the stamp goes down
    hroffice(None); desk(); h=hr((0,.3,0),0); idcard(h); st=stamp(None,(1.9,-1.7,3.6),.75); tr=[ball(.09,glow('#a8dcee',.8),h.head,(0,0,0),7,5,(1,1,1.4)) for _ in range(2)]
    def u(s): d=ez(s,.1,1.0); st.location=(1.9,-1.8,lp(4.2,1.42,d)); w=ez(s,.5,.9)*(1-ez(s,1.15,1.3)); h.pose(lean=5,yaw=-6,tilt=lp(0,7,d),nod=2,look=(-3,0),brow=(.06,.06),browt=22,blink=blink(s,.3),L=(12,40,54,20),A=(lp(16,18,d),lp(70,52,d),lp(60,lp(60,122,w),d),lp(10,lp(10,30,w),d)),**talk(s,V['e19'],'flat' if s<2.75 else 'grin'));
        # tears roll down both cheeks
    def v(s):
        u(s)
        for i,o in enumerate(tr): f=max(0,s-.35-.4*i)%1.5/1.5; o.hide_render=s<.35+.4*i; o.location=((-.42 if i else .42),-.92-.02*f,.0-.75*f)
        z=ez(s,0,D['e19']); return (lp(-.3,.2,z),lp(-8.8,-7.2,z),4.3),(0,0,4.3),24,lp(1,-2,z)
    return v
def e20():   # her ID says TRAINEE, DAY 1
    hroffice(None); h=hr((1.6,.3,0),-10); idcard(h,'TRAINEE','DAY 1',1.35); p=Person((-1.9,.3,0),14); necktie(p); c0=1.05
    def u(s):
        q=ez(s,2.55,2.85); g=ez(s,1.1,1.3); h.pose(yaw=-14*(1-g),tilt=9*g,nod=5*g,look=(-8*(1-g),-4*g),brow=(.08,.08),browt=16,blink=blink(s,.25),L=(12,42,86,44),A=(12,42,86,44) if 0 else (14,20,104,34),**talk(s,V['e20'],'grin')); p.pose(yaw=lp(20,0,q),nod=2,tilt=-3,look=(lp(12,0,q),lp(-8,2,q)),mouth='flat',brow=(-.03,-.03+.21*q),blink=blink(s,.3,.4),**SIDE)
        if s<c0: k=ez(s,0,.8); return (1.45,lp(-5.2,-4.2,k),2.4),(1.45,0,lp(2.6,1.75,k)),26,-3
        z=ez(s,c0,D['e20']); return (lp(.2,-.3,z),lp(-9.8,-8.8,z),4.5),(-.1,0,4.4),24,lp(-1,2,z)
    return u
def e21():   # Payag ka ba?
    g=gabi(10.6,4.6); cf=confetti(70,8,10,4); p=Person((-1.0,-1.0,-.4),6); necktie(p); n=Person((2.6,2.0,0),-10,**MOM); t=empty('tn',g,(1.7,-.35,-2.35),(0,R(-7),0)); box(4.6,.06,1.25,paint('#ffcf4a',1.3,.05),t); text('TOTOO NA!',.78,paint('#b5302a',2,.05),t,(0,-.08,0)); lap=laptop((0,0,0),180,None,.6); lap.parent=p.arm[0][2]; lap.location=(0,-.3,-.55); lap.rotation_euler=(R(-60),0,R(180)); a=V['e21'][2][0]
    def u(s):
        cf(s+3); pop(t,s,1.0); k=ez(s,a-.2,a+.25); n.pose(yaw=-10,tilt=6*S(s*3),up=.12*abs(S(s*5)),mouth='grin',brow=(.1,.1),blink=blink(s,.3,.5),L=(lp(150,60,ez(s,1.4,1.9)),10,lp(10,96,ez(s,1.4,1.9)),0),A=(60,20,96,0)); p.pose(lean=4+8*k,yaw=4-4*k,nod=-2-5*k,tilt=3+4*k,look=(0,2),brow=(.02,.04+.15*k),blink=blink(s,.2,.8),L=(12,30,70,14),A=(lp(18+8*S(s*4),12,k),lp(40,10,k),lp(84,16,k),0),**talk(s,V['e21'],'grin' if s>V['e21'][2][1] else 'flat')); z=ez(s,0,D['e21']); return (lp(.6,.1,z),lp(-11.0,-9.4,z),4.4),(lp(.4,.1,z),0,lp(5.5,5.2,z)),24,lp(-2,3,k)
    return u
E4=[globals()[f'e{i:02d}'] for i in range(22)]
ST=[0]
for f in E4: ST.append(round(ST[-1]+D[f.__name__],3))
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; out,ids,mode,w,h=os.path.abspath(a[0]),[int(x) for x in a[1].split(',')],a[2],int(a[3]),int(a[4]); os.makedirs(out,exist_ok=True)
    for i in ids:
        try:
            f=E4[i]; night=i in (7,8,9,21); lib._m.clear(); reset(); setup(w,h,'#3a4478' if night else '#8a7a78',.55 if night else .5,4,20); u=f(); realism.hd(world=1 if night else .75); bpy.context.scene.render.compositor_device=os.environ.get('COMP','GPU'); cam=camera((0,-8,4),(0,0,4),24); sc=bpy.context.scene; T0=time.time(); t0,t1=ST[i],ST[i+1]
            fr=range(round(t0*24),round(t1*24)) if mode=='full' else [round(24*(t0+(t1-t0)*float(m))) for m in mode.split('/')]
            if os.environ.get('HALF'): fr=fr[int(os.environ['HALF'])::2]
            for j,n in enumerate(fr):
                fn=f'{out}/f{n:05d}.png' if mode=='full' else f'{out}/q{i:02d}_{j}.png'
                if mode=='full' and os.path.exists(fn) and os.path.getsize(fn)>1000: continue
                s=max((n//2*2)/24-t0,0); r=u(s); camera(r[0],r[1],r[2],r[3],cam); realism.focus(cam,r); sc.render.filepath=fn; bpy.ops.render.render(write_still=True)
            print('SHOT',i,len(fr),round(time.time()-T0,1),flush=True)
        except Exception as e:
            import traceback; traceback.print_exc(); print('FAIL',i,e,flush=True)
