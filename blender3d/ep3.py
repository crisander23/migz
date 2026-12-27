# Episode 3: Libre Kung Kailan Matanda   blender -b --factory-startup -P blender3d/ep3.py -- outdir ids mode w h   (mode: full, or 0.3/0.8 for previews)
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import *
from shots_add import vis,pop,specs,tag
from ep2 import talk,HOLD,SIDE
import lib
LOLO=dict(skin='#9a5f3c',hair='#cfc9c0',shirt='#5f7f8f',style='extra',seed=41,wide=1.02,jaw=.95); LOLA=dict(skin='#a86f4a',hair='#d9d4cc',shirt='#8d6aa0',style='mom',seed=42,wide=1.02,jaw=.92); DOK=dict(skin='#b67a50',shirt='#f2f4f2',style='extra',seed=11,wide=1.0,jaw=1.0); CLERK=dict(skin='#a5663f',shirt='#2f6b5a',style='mom',seed=21,wide=1.0,jaw=.9); LOLO2=dict(skin='#8a5636',hair='#e4e0d8',shirt='#b0813a',style='extra',seed=44,wide=1.1,jaw=1.1)
PESO='\u20b1'
_text=text
def text(s_,*a,**k):
    # Arial Black has no peso sign, so those texts use Segoe UI Black
    if PESO in s_: k['font']='C:/Windows/Fonts/seguibl.ttf'
    return _text(s_,*a,**k)
lib.text=text
import sets; sets.text=text
def lolo(loc=(0,0,0),rot=0,hat=None,**k):
    p=Person(loc,rot,**{**LOLO,**k}); hr=paint('#cfc9c0',5,.3,rough=.7)
    for x in (-1,1): obj('mus',[(.0,-1.0,-.34),(.0,-1.0,-.50),(.32*x,-.95,-.46),(.50*x,-.80,-.66),(.42*x,-.86,-.46),(0,-.86,-.34),(0,-.86,-.50),(.46*x,-.72,-.64),(.40*x,-.74,-.44)],[(0,1,2),(0,2,4),(2,3,4),(0,4,8,5),(1,6,7,3,2),(3,7,8,4)],hr,p.head,(0,-.07,0))
    if hat: h=empty('hat',p.head,(0,.05,1.36),(R(-6),R(8),0)); tube([(0,.62,.62),(1.25,.05,.05)],10,paint('#b5302a',2,.1),h); ball(.17,paint('#f0c75c',2,.1),h,(0,0,1.3),8,6); text(hat,.42,paint('#f6eedc',3,.05),h,(0,-.54,.34),(R(66),0,0))
    return p
def home(banner=None):
    box(24,20,.2,paint('#8a5c3c',.7,.14),loc=(0,0,-1.9)); box(40,.2,40,paint('#c08a4e',.7,.08),loc=(0,7,18)); box(.2,20,40,paint('#b27d46',.7,.08),loc=(-9,0,18)); box(24,.24,3.2,paint('#7d4a30',.8,.12),loc=(0,6.95,-.3)); box(24,.3,.16,paint('#e3cfa0',2,.1),loc=(0,6.9,1.35)); fr=paint('#5a3524',2)
    box(4.0,.1,4.2,glow('#ffd9a0',.8),loc=(-4.6,6.86,5))
    for i in (-1,0,1): box(.14,.2,4.4,fr,loc=(-4.6+2*i,6.8,5)); box(4.2,.2,.14,fr,loc=(-4.6,6.8,5+2.1*i))
    for x in (-6.9,-2.3): tube([(2.2,.55,.2),(7.6,.35,.16)],7,paint('#8f2f35',1,.12),None,(x,6.5,0))
    wd=paint('#6b3a20',1.6,.2)
    for x,fk in ((3.7,0),(5.3,1)):
        box(.2,.12,2.6,wd,loc=(x,6.75,4.4)); 
        if fk: 
            box(.8,.12,.35,wd,loc=(x,6.75,5.8))
            for i in (-1,0,1): box(.14,.12,.9,wd,loc=(x+.31*i,6.75,6.35))
        else: ball(.55,wd,None,(x,6.75,6.2),10,7,(1,.25,1.35))
    if banner: box(6.6,.1,1.3,paint('#2f6b8a',1.2,.07),loc=(0,6.3,11.2),rot=(0,R(-2),0)); text(banner,.72,paint('#f0c75c',3,.05),None,(0,6.2,11.2),(R(90),R(-2),0))
def cake(loc,n=80,s=1,parent=None):
    g=empty('cake',parent,loc); g.scale=(s,)*3; tube([(0,1.75,1.35),(.06,1.75,1.35)],16,paint('#e6ddcf',2,.05),g); tube([(.06,1.6,1.2),(.62,1.56,1.17)],16,paint('#f2d9d2',1.5,.05),g); tube([(.5,1.64,1.24),(.68,1.58,1.18)],16,paint('#d86a78',2,.1),g); fl=[]
    for i in range(n):
        r=math.sqrt((i+.5)/n)*.93; a=i*2.39996; x,y=1.5*r*math.cos(a),1.1*r*math.sin(a); box(.05,.05,.34,paint(['#e9b23a','#3f9aa8','#f6eedc','#8d6aa0'][i%4],2,.05),g,(x,y,.84)); f=ball(.06,glow('#ffc04a',6),g,(x,y,1.09),5,5,(1,1,1.7)); fl.append(f)
    l=bpy.data.lights.new('cl','POINT'); l.energy=260*min(1,n/40); l.color=srgb('#ffb04a'); l.shadow_soft_size=.8; lo=bpy.data.objects.new('cl',l); bpy.context.scene.collection.objects.link(lo); lo.parent=g; lo.location=(0,-.6,2.0); E=l.energy
    def up(t,on=True):
        for i,f in enumerate(fl): f.hide_render=not on; f.scale=(1,1,1.7+.5*S(t*17+i*1.7))
        l.energy=E*(.85+.12*S(t*13)+.08*S(t*29))*(1 if on else 0)
    return g,up
def shades(p):
    m=paint('#14121a',3,.2,rough=.25)
    for x in (-1,1): box(.68,.1,.44,m,p.head,(.38*x,-1.08,.2),bev=.06)
    box(.3,.08,.08,m,p.head,(0,-1.1,.32))
def doc(loc,rot=0):
    p=Person(loc,rot,**DOK); m=paint('#2a2830',2,.1)
    for x in (-1,1): box(.07,.07,1.2,m,p.body,(.36*x,-.86,2.3),(R(12),R(18*x),0))
    tube([(0,.17,.17),(.08,.17,.17)],10,paint('#c9ced2',2,.05),p.body,(0,-1.0,1.6),(R(90),0,0)); tube([(0,.3,.3),(.07,.3,.3)],12,paint('#dfe6ea',2,.05,rough=.3),p.head,(0,-.98,1.05),(R(80),0,0)); return p
def web(par,loc,s=1,sx=1):
    g=empty('web',par,loc); m=paint('#e8e6e0',2,.05,emit=.15); A=[8,30,52,74,92]
    for a in A: L=1.5*s; box(L,.02,.025,m,g,(sx*L/2*math.cos(R(a)),0,-L/2*math.sin(R(a))),(0,R(a)*sx,0))
    for r in (.45,.85,1.25):
        for a,b in zip(A,A[1:]):
            x0,z0,x1,z1=r*s*math.cos(R(a)),-r*s*math.sin(R(a)),r*s*math.cos(R(b)),-r*s*math.sin(R(b)); d=math.hypot(x1-x0,z1-z0); box(d,.02,.02,m,g,(sx*(x0+x1)/2,0,(z0+z1)/2),(0,-math.atan2(z1-z0,(x1-x0))*sx if x1!=x0 else R(90),0))
    return g
def check(par,loc=(0,-2.0,1.7),w=4.0,h=1.9,rot=(R(-10),0,0)): 
    g=paper([('PARA KAY LOLO',.2,'#23304a',0,.56),(PESO+'10,000',.78,'#2f8a4a',0,-.02),('- BOY PANGAKO -',.2,'#b5302a',0,-.68)],par,loc,rot,w,h,'#dfeedd'); box(w+.16,.02,h+.16,paint('#2f8a4a',1.5,.08),g,(0,.04,0)); return g
def papers(loc,n,w=1.5,seed=1):
    rd=random.Random(seed); g=empty('pp',None,loc)
    for i in range(n): box(w,1.1,.13,paint(['#f3ead6','#e9dcc0','#f6efe0'][i%3],3,.05),g,(rd.uniform(-.08,.08),rd.uniform(-.06,.06),.07+.14*i),(0,0,R(rd.uniform(-9,9))))
    return g
def sign(txt,loc,w,h,col,size,tc='#f6eedc',sub=None,ss=.3):
    g=empty('sg',None,loc); box(w,.14,h,paint(col,1.3,.07),g); text(txt,size,paint(tc,3,.05),g,(0,-.1,.0 if not sub else h*.16)); 
    if sub: text(sub,ss,paint('#f6eedc',3,.05),g,(0,-.1,-h*.27))
    return g
CK=(0,-2.6,1.42)
def v00():
    home('OTSENTA NA!'); warm(.55); p=lolo((0,0,0),0,'80'); table((0,-2.6,1.32),6.4,3,'#6f4226'); g,cu=cake(CK)
    def u(t,c): cu(t); p.pose(lean=4,yaw=7*S(t*2.2),tilt=5*S(t*3),nod=-3,mouth='grin',brow=(.1,.1),blink=blink(t,.35),L=(26,30,110,40),A=(26,30,110,40)); k=ez(c,0,2.1); return (lp(-.8,0,k),lp(-10.2,-8.8,k),5.3),(0,0,4.3),24,lp(-3,1,k)
    return u
def v01():
    home('OTSENTA NA!'); warm(.55); p=lolo((1.6,-.1,0),-8,'80'); m=Person((-1.75,-.3,0),10); shades(m); table((0,-2.7,1.32),7.4,3,'#6f4226'); g,cu=cake((0,-2.7,1.42))
    def u(t,c): cu(t); h=ez(t,2.2,2.5)*(1-ez(t,3.6,3.9)); p.pose(lean=3,yaw=-14,tilt=5*S(t*2.4),nod=-2,look=(-8,0),mouth='grin',brow=(.09,.1),blink=blink(t,.35,.6),**HOLD); m.pose(lean=4,yaw=10,tilt=-4+5*S(t*2.8),nod=-4,brow=(.1,.12),L=(14+128*h,20,30,10),A=(16,40,70,10),**talk(t,[(2.25,3.7),(3.95,6.2)],'grin')); k=ez(c,2.1,6.45); return (lp(.5,-.4,k),lp(-11.0,-10.0,k),5.4),(0,0,4.5),24,lp(2,-1,k)
    return u
def v02():
    home('OTSENTA NA!'); warm(.7); p=lolo((0,0,0),0,'80'); cf=confetti(70,7,5,4)
    def u(t,c): cf(c); h=bk(t,6.55,6.85); p.pose(lean=2,up=.35*abs(S(t*7))*h,yaw=6*S(t*5),tilt=6*S(t*6),nod=-8*h,brow=(.12,.12),blink=.3,L=(lp(12,152,h),0,14,0),A=(lp(12,152,h),0,14,0),**talk(t,[(6.7,7.75)],'grin')); k=ez(c,6.45,8.15); return (.2,lp(-8.6,-7.9,k),4.4),(0,0,4.5),23,-3
    return u
def screen(loc,w,h,fn):
    o=obj('screen',[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],None,None,loc); me=o.data; uv=me.uv_layers.new(); m=bpy.data.materials.new('scr'); m.use_nodes=True; n=m.node_tree.nodes; b=next(x for x in n if x.type=='BSDF_PRINCIPLED'); t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(fn)
    for l in me.loops: v=me.vertices[l.vertex_index].co; uv.data[l.index].uv=(.5-v.x/w,.5+v.z/h)   # seen from the seats, so left and right swap
    m.node_tree.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.5; b.inputs['Base Color'].default_value=(0,0,0,1); me.materials.append(m); return o
def v03():
    # free cinema, but Lolo's eyes can no longer see the film: he squints, then we see what he sees
    box(30,44,.2,paint('#2c2333',.7,.12),loc=(0,-8,-1.9)); box(50,.2,50,paint('#37293f',.6,.1),loc=(0,9,20)); box(50,.2,50,paint('#241b2e',.6,.1),loc=(0,-17,20)); rd=paint('#7d2430',1.1,.12)
    for r_,y,n in ((0,1.5,5),(1,4.0,7)):
        for i in range(n): box(2.35,.7,3.6,rd,loc=((i-(n-1)/2)*2.7,y,.4+1.1*r_),bev=.2)
    a=area((0,-9,8),(0,0,3.5),1500,'#9fbcff',5); area((-4,-6,5),(0,0,4),320,'#ffb98a',3); p=lolo((1.35,0,0),-6); specs(p); m=Person((-1.35,0,0),6); pc=empty('pc',p.body,(.1,-1.5,1.2)); tube([(0,.42,.42),(1.0,.58,.58)],8,paint('#d4472c',2,.1),pc); q=random.Random(2)
    for i in range(16): ball(.15,paint('#f3e2a8',3,.1),pc,(q.uniform(-.42,.42),q.uniform(-.42,.42),1.05+q.uniform(0,.12)),6,5)
    g=sign('LIBRE!',(0,3.2,9.2),4.6,1.5,'#2f8a4a',.95,'#f0c75c'); box(15.6,.2,9.2,paint('#0e0b12',2,.05),loc=(0,-16.4,8)); screen((0,-16.2,8),15,8.6,os.path.join(os.path.dirname(os.path.abspath(__file__)),'ep3_screen.png'))
    def u(t,c):
        a.data.energy=1500*(1+.2*S(t*7)+.15*S(t*17)); pop(g,t,8.4); z=ez(t,8.7,9.15); w=ez(t,8.95,9.2)
        p.pose(lean=lp(2,17,z),nod=lp(-2,-9,z),tilt=5*S(t*5)*z,yaw=0,mouth='grin' if t<8.7 else 'open',mo=.45,blink=lp(.15,.5,z),squint=lp(.15,.75,z),brow=(lp(.1,-.05,z),lp(.1,-.05,z)),browt=-8*z,dy=-.25*z,L=(16,44,86,46),A=(16,44,86,46)); m.pose(yaw=36*w,nod=2,tilt=-4*w,look=(12*w,0),mouth='flat',brow=(.02+.08*w,.02+.08*w),blink=blink(t,.2),**SIDE)
        if t<9.45: k=ez(c,8.15,9.45); return (lp(-.4,.4,k),lp(-10.4,-9.0,k),4.7),(.2,0,4.7),24,0
        k=ez(c,9.45,10.85); return (0,lp(7.0,6.2,k),6.6),(0,-16,6.6),24,0
    return u
def pig(loc):
    g=empty('pig',None,loc); sk=paint('#9c4a1e',1.8,.25,rough=.35); lf=paint('#4d7a35',2,.3); box(5.4,2.4,.12,paint('#c9b07a',1.5,.1),g,(0,0,.06))
    for i in range(16): a=i/16*6.283; obj('lf',[(0,0,0),(-.3,.7,.12),(.3,.7,.12),(0,1.0,.02)],[(0,1,3),(0,3,2)],lf,g,(2.1*math.cos(a),.75*math.sin(a),.14),(0,0,a-1.57))
    tube([(-2.0,.15,.15),(-1.7,.55,.55),(-.6,.78,.74),(.7,.74,.7),(1.5,.5,.5),(1.75,.42,.42)],11,sk,g,(0,0,.85),(0,R(90),0)); tube([(0,.55,.55),(.45,.5,.5),(.8,.27,.27),(1.05,.27,.27)],9,sk,g,(-1.75,0,1.0),(0,R(-90),0)); ball(.24,paint('#c4312a',2,.1,rough=.3),g,(-2.95,0,.95),8,6)
    for y in (-.32,.32): obj('ear',[(-.16,0,0),(.16,0,0),(-.1,y*.5,.5)],[(0,1,2)],sk,g,(-1.95,y,1.42)); ball(.05,paint('#1a1210',2,.1),g,(-2.35,y*1.15,1.15),6,5)
    for x in (-1.0,1.0): 
        for y in (-.5,.5): tube([(0,.17,.17),(.7,.13,.13)],6,sk,g,(x,y,.25),(0,R(-60 if x<0 else 60),0))
    return g
def meds(loc,s=1):
    # maintenance medicine, on every senior's table
    g=empty('md',None,loc); g.scale=(s,)*3
    for x,y,c in ((-.75,.1,'#d9822b'),(0,.25,'#e9e4d8'),(.7,.05,'#d9822b')): tube([(0,.3,.3),(.8,.3,.3)],10,paint(c,2,.08),g,(x,y,0)); tube([(.8,.33,.33),(1.02,.33,.33)],10,paint('#f6f2e8',2,.05),g,(x,y,0))
    paper([('MAINTENANCE',.25,'#b5302a',0,0)],g,(0,-.42,.36),(R(-10),0,0),2.3,.5); return g
def v04():
    home(); warm(.9); meds((1.55,-3.95,1.42),.75); p=lolo((-1.5,0,0),6); d=doc((1.9,.1,0),-14); table((0,-2.7,1.32),7.6,3.2,'#6f4226'); pig((-.1,-2.75,1.42)); g=sign('DISCOUNT!',(-1.6,1.4,8.7),4.4,1.3,'#2f8a4a',.62,'#f0c75c'); b=sign('BAWAL',(1.8,1.2,8.7),3.4,1.3,'#b5302a',.8)
    fk=empty('fk',p.arm[0][2],(0,-.05,-.5),(R(180),0,0)); box(.07,.07,.9,paint('#d8dde0',2,.05),fk,(0,0,.3)); box(.34,.07,.1,paint('#d8dde0',2,.05),fk,(0,0,.78))
    for i in (-1,0,1): box(.06,.07,.34,paint('#d8dde0',2,.05),fk,(.13*i,0,.96))
    def u(t,c): s=ez(t,13.0,13.4); q=bk(t,12.45,12.8); pop(g,t,11.1); pop(b,t,12.8); d.pose(dx=lp(6,0,q),yaw=-22,lean=5,nod=4,brow=(-.03,-.03),browt=14,blink=blink(t,.2),L=(14,82,26+10*S(t*11),-4),A=(12,20,40,20),**talk(t,[(12.75,13.7),(13.9,14.45)])); p.pose(lean=lp(10,2,s),yaw=lp(0,18,s),nod=lp(4,10,s),tilt=lp(5*S(t*5),-8,s),look=(8*s,-8),mouth='grin' if t<12.9 else 'flat',brow=(.12-.12*s,.12-.12*s),browt=20*s,blink=blink(t,lp(.15,.45,s)),L=(18,lp(62,30,s),lp(70,40,s),10),A=(14,lp(50,20,s),60,20)); k=ez(c,10.85,14.9); return (lp(-.6,.4,k),lp(-10.8,-10.0,k),5.2),(0,0,4.7),24,lp(-2,1,k)
    return u
def v05():
    home(); warm(.75); meds((-1.7,-4.05,1.42),.6); p=lolo((-1.5,0,0),6); d=doc((1.9,.1,0),-14); table((0,-2.7,1.32),7.6,3.2,'#6f4226'); g,cu=cake((-1.2,-2.7,1.42),24,.82); b=sign('BAWAL DIN',(1.6,1.2,8.7),4.4,1.3,'#b5302a',.66)
    def u(t,c): cu(t); s=ez(t,16.9,17.3); tk=ez(t,17.2,18.2); g.location=(lp(-1.2,1.5,tk),-2.7,1.42+.25*S(math.pi*tk)); pop(b,t,16.3); d.pose(yaw=-20,lean=6,nod=4,brow=(-.03,-.03),browt=14,blink=blink(t,.2),L=(24-10*tk,62,30,lp(-10,10,tk)),A=(12,40*tk,40,20),**talk(t,[(16.25,17.2),(17.45,18.3)])); p.pose(lean=lp(9,4,s),yaw=lp(0,24,tk),nod=lp(3,9,s),tilt=lp(5*S(t*5),-9,s),look=(14*tk,-8),mouth='grin' if t<16.5 else 'flat',brow=(.12-.12*s,.12-.12*s),browt=22*s,blink=blink(t,lp(.15,.4,s)),L=(18,lp(56,70,tk),70,20),A=(18,lp(56,78,tk),lp(70,20,tk),10)); k=ez(c,14.9,18.7); return (lp(.5,-.3,k),lp(-10.6,-9.9,k),5.2),(0,0,4.7),24,lp(1,-1,k)
    return u
def v06():
    home(); warm(.95); m=Person((-1.55,-.2,0),6); p=lolo((1.55,-.1,0),-6); bw=empty('bw',p.body,(0,-1.75,1.8)); tube([(0,.3,.3),(.42,.62,.62)],10,paint('#3f7f9a',2,.08),bw); tube([(.36,.55,.55),(.4,.55,.55)],10,paint('#efe6d2',2,.05),bw); sg=paper([('LUGAW',.34,'#b5302a',0,.12),('WALANG ASIN',.17,'#23304a',0,-.25)],bw,(0,-.66,-.6),(R(-6),0,0),1.7,.85)
    def u(t,c): m.pose(lean=5,yaw=lp(20,0,ez(t,20.2,20.5)),tilt=-4+3*S(t*2),nod=-2,look=(lp(10,0,ez(t,20.2,20.5)),0),brow=(.03,.08),blink=blink(t,.32,.4),**SIDE,**talk(t,[(19.05,20.2),(20.4,22.0)])); p.pose(lean=3,yaw=-4,nod=8,tilt=7,look=(0,-12),mouth='flat',brow=(.02,.02),browt=20,blink=blink(t,.4),**HOLD); k=ez(c,18.7,22.8); return (lp(-.4,.3,k),lp(-9.8,-8.9,k),4.6),(0,0,4.1),24,0
    return u
def v07():
    home(); warm(.8); indoor(.4); sign('SALAMAT,',(0,5.6,10.4),10.4,3.0,'#23407a',1.0,'#f0c75c','BOY PANGAKO!',.95); b=Person((0,.2,0),0,**BOY); check(b.body); p=lolo((-3.0,1.6,0),20); m=Person((3.0,1.6,0),-20); cf=confetti(120,8,7,8); f=area((3,-8,6),(0,0,4),0,'#ffffff',3)
    def u(t,c): cf(c); a=ez(t,22.85,23.3); s=2*math.pi*1.1*t; f.data.energy=2600*(max(0,1-abs(t-24.3)*9)+max(0,1-abs(t-25.2)*9)); b.pose(dx=lp(-6,0,a)+.3*S(s/2),up=.2*abs(S(s)),sway=7*S(s),tilt=8*S(s),yaw=8*S(s/2),nod=-5,brow=(.12,.08),blink=blink(t,.1),L=(20,44,76,-8),A=(20,44,76,-8),**talk(t,[(23.25,24.6),(24.7,25.4)],'grin')); p.pose(yaw=10,mouth='grin',brow=(.12,.12),tilt=4*S(t*4),blink=blink(t,.2),L=(20,40,120,30),A=(20,40,120,30)); m.pose(yaw=-10,mouth='flat',brow=(.0,.08),blink=blink(t,.4,.5),**SIDE); k=ez(c,22.8,25.9); return (lp(-.8,.5,k),lp(-11.8,-10.6,k),4.9),(0,0,4.4),24,lp(-3,2,k)
    return u
def v08():
    home(); warm(.95); p=lolo((-1.75,-.4,0),10); ck=check(p.body,(0,-1.9,1.5),3.3,1.6); b=Person((2.1,.3,0),-14,**BOY); g=sign('PINOPROSESO',(1.5,1.6,8.7),5.2,1.8,'#5d6470',.55,'#f6eedc','BALIK PO KAYO BUKAS',.3); sw=[ball(.09,glow('#a8dcee',.6),b.head,(0,0,0),6,5,(1,.7,1.5)) for i in range(3)]
    def u(t,c):
        n=ez(t,27.6,27.9)
        for i,o in enumerate(sw): z=((t*.8+i*.33)%1); o.location=((-1,1,1)[i]*(.62+.11*i),-.92+.1*i,1.0-1.3*z); o.hide_render=t<27.6
        pop(g,t,28.1); p.pose(lean=5,yaw=20,nod=-2,tilt=4*S(t*1.6),look=(12,2),brow=(.0,.12),blink=blink(t,.25),L=(16,44,76,-4),A=(16,44,76,-4),**talk(t,[(26.1,27.3)])); b.pose(yaw=lp(-22,14,n),tilt=8*n,nod=-4,look=(lp(-8,14,n),lp(0,10,n)),brow=(.1,.14),browt=8*n,blink=blink(t,.12),L=(12,0,20,0),A=(20,42,132,30),**talk(t,[(28.05,28.8),(28.9,29.25)],'grin')); k=ez(c,25.9,29.5); return (lp(.4,-.2,k),lp(-10.2,-9.4,k),4.5),(.1,0,4.2),24,lp(2,-1,k)
    return u
MO=['ENE','PEB','MAR','ABR','MAY','HUN','HUL','AGO','SET','OKT','NOB','DIS']
def v09(a=29.5,b=32.9):
    home(); warm(.7); s_=area((-6,-5,8),(0,0,4),300,'#ffd2a0',3); p=lolo((-1.6,-.2,0),6); check(p.body,(0,-1.9,1.5),3.2,1.55); m=Person((1.75,-.1,0),-6); W=[web(m.head,(.55,-.75,1.2),1.0,1),web(m.body,(-1.5,-.8,3.1),1.1,1),web(m.body,(1.6,-.7,2.9),.9,-1),web(p.body,(1.5,-.8,3.0),.8,-1)]; cb=empty('cal',None,(0,1.6,8.5)); box(3.2,.14,2.3,paint('#f3ead6',1.2,.05),cb); box(3.2,.18,.55,paint('#b5302a',1.2,.06),cb,(0,-.02,.95)); T=[]
    for s0 in MO: T.append(text(s0,1.0,paint('#23304a',3,.05),cb,(0,-.1,-.25)))
    def u(t,c):
        q=cl((t-a)/(b-a-.35)); i=min(11,int(q*12)); cb.rotation_euler=(R(8*abs(S(q*12*math.pi))),0,0); s_.data.energy=300*(1+.9*S(q*12*math.pi))
        for j,o in enumerate(T): o.hide_render=j!=i
        for j,w in enumerate(W): pop(w,t,a+.7+.6*j,.4)
        p.pose(lean=2,nod=3,tilt=3,mouth='flat',brow=(0,0),blink=blink(t,.35),L=(16,44,76,-4),A=(16,44,76,-4)); m.pose(lean=2,nod=4+6*q,tilt=-6*q,mouth='flat',brow=(-.02,-.02),blink=blink(t,.3+.3*q,.7),**SIDE); return (0,-10.4,5.0),(0,0,4.9),24,0
    return u
def v10():
    home(); warm(.85); p=lolo((-.7,-.3,0),4); check(p.body,(0,-1.9,1.35),3.2,1.55); m=Person((2.2,1.0,0),-16); web(m.head,(.55,-.75,1.2)); web(m.body,(-1.5,-.8,3.1),1.1); web(p.body,(1.5,-.8,3.0),.8,-1)
    def u(t,c): s=ez(t,33.9,34.3); p.pose(lean=5,yaw=lp(24,0,s),nod=-1,tilt=5*s,look=(lp(10,0,s),0),brow=(.03,.05),browt=14,blink=blink(t,.38,.2),L=(16,44,76,-4),A=(16,44,76,-4),**talk(t,[(33.1,33.9),(34.35,36.2)])); w=ez(t,33.4,33.7); m.pose(yaw=-20*w,nod=2,tilt=-4,look=(-10*w,0),mouth='flat',brow=(.0+.1*w,.0+.1*w),blink=blink(t,.45-.25*w,.5),**SIDE); k=ez(c,32.9,36.5); return (.2,lp(-7.8,-6.8,k),4.3),(.25,0,4.1),23,lp(-1,2,k)
    return u
def v11():
    home(); warm(.8); indoor(.4); b=Person((0,0,0),0,**BOY); g=sign('SUSUNOD: 85',(0,1.4,8.7),5.2,1.35,'#2f8a4a',.72,'#f0c75c'); cf=confetti(60,7,5,4)
    def u(t,c): cf(c,t>36.8); q=bk(t,36.5,36.85); pop(g,t,38.9); b.pose(up=lp(-6,0,q)+.12*abs(S(t*8)),yaw=6*S(t*4),tilt=8*S(t*4),nod=-6,brow=(.12,.1),blink=blink(t,.1),L=(26,44,118,10),A=(26,44,118,10),**talk(t,[(36.75,37.6),(37.8,38.95),(39.1,39.9)],'grin')); k=ez(c,36.5,40.1); return (.2,lp(-8.8,-7.9,k),4.8),(0,0,4.9),23,lp(-4,3,k)
    return u
def v12():
    home(); warm(.9); p=lolo((-1.3,-.3,0),3); m=Person((1.35,-.3,0),-3); web(m.body,(1.5,-.8,3.0),.9,-1)
    def u(t,c): a=ez(t,40.5,41.0); b=ez(t,41.2,41.7); p.pose(lean=5,mouth='flat',yaw=3,brow=(-.05,-.05+.22*a),blink=lp(.4,.25,a),squint=.35,tilt=4*a,**SIDE); m.pose(lean=5,mouth='flat',yaw=-3,brow=(-.05,-.05+.22*b),blink=lp(.4,.25,b),squint=.35,tilt=4*b,**SIDE); k=ez(c,40.1,42.3); return (0,lp(-7.6,-6.4,k),4.3),(0,0,4.25),23,0
    return u
def v13():
    home(); warm(.95); m=Person((-.9,-.9,0),4); p=lolo((2.0,1.0,0),-8); check(p.body,(0,-1.9,1.5),3.0,1.45)
    def u(t,c): h=ez(t,43.6,43.9); m.pose(lean=5,yaw=lp(0,16,ez(t,45.0,45.3)),nod=-3,tilt=4*S(t*2.3),brow=(-.02,.08),browt=8,blink=blink(t,.15,.2),L=(14,24*h,50,10),A=(lp(12,58,h),20*h,lp(20,46,h),-18*h),**talk(t,[(42.55,43.4),(43.7,45.0),(45.1,46.3)])); p.pose(yaw=-10,nod=5,tilt=5,mouth='flat',brow=(.02,.02),browt=16,blink=blink(t,.35,.8),L=(16,44,76,-4),A=(16,44,76,-4)); k=ez(c,42.3,46.6); return (lp(-.4,.4,k),lp(-9.4,-8.5,k),4.5),(.4,0,4.2),24,lp(-2,1,k)
    return u
def v14():
    office(); indoor(1); area((0,-5,11),(0,1,9),380,'#ffe2b8',3); p=Person((0,-.6,0)); specs(p); b=empty('bd',None,(0,1.2,9.7)); box(6.0,.16,5.9,paint('#23423c',.9,.08),b); box(6.3,.1,6.2,paint('#8a5a34',1.2,.15),b,(0,.08,0)); text('QUICK LESSON',.46,paint('#f0c75c',3,.06),b,(0,-.12,2.4)); L=[]
    for i,(s_,a) in enumerate([('80',51.85),('85',52.65),('90',53.7),('95',54.6)]):
        r=empty('r',b,(-1.42+2.84*(i%2),-.14,1.15-1.35*(i//2))); box(2.6,.08,1.15,paint(['#b5302a','#2f6b8a','#8a5a9a','#c07a24'][i],1.5,.08),r); text(s_,.62,paint('#f6eedc',3,.05),r,(0,-.07,.2)); text(PESO+'10,000',.3,paint('#f0e2b0',3,.05),r,(0,-.07,-.32)); L.append((r,a))
    r=empty('r',b,(0,-.14,-1.75)); box(5.45,.08,1.25,paint('#2f8a4a',1.5,.08),r); text('100',.74,paint('#f6eedc',3,.05),r,(-1.45,-.07,0)); text(PESO+'100,000',.52,paint('#f0c75c',3,.05),r,(1.05,-.07,0)); L.append((r,55.8)); st=empty('stk',p.arm[1][2],(0,-.05,-.45),(R(180),0,0)); tube([(0,.05,.05),(1.7,.035,.035)],6,paint('#e2a62e',3,.1),st)
    big=text(PESO+'10,000',1.15,paint('#f0c75c',3,.05),b,(0,-.14,.3)); no=text('SA MGA UMABOT NG...',.36,paint('#f6eedc',3,.05),b,(0,-.14,-.75))
    def u(t,c):
        h=0; q=bk(t,48.8,49.1)*(1-ez(t,51.5,51.8))
        for o in (big,no): o.scale=(max(.001,q),)*3
        for r,a in L: pop(r,t,a); h=max(h,bk(t,a-.1,a+.1)*(1-ez(t,a+.3,a+.7)))
        p.pose(yaw=9*S(t*2.2),tilt=6*S(t*2.7),nod=-6,mouth='grin',brow=(.04+.1*h,.1+.1*h),blink=blink(t,.12),up=.22*h,L=(26,20,95,-40),A=(28+60*h,10,40+70*h,-20)); k=ez(c,46.6,58.6); return (lp(.5,-.5,k),lp(-9.2,-8.5,k),5.7),(0,0,6.8),24,lp(1.5,-1.5,k)
    return u
def v15():
    office(); indoor(1.05); A=[lolo((-2.75,.2,0),12),Person((0,-.3,0),0,**LOLA),Person((2.75,.2,0),-12,**LOLO2)]; G=[paper([(s1,.29,'#b5302a',0,.2),(s2,.29,'#23304a',0,-.26)],p.body,(0,-1.95,1.6),(R(-10),0,0),1.8,1.15) for p,(s1,s2) in zip(A,(('NASAAN','NA PO?'),('80 NA','PO AKO'),('KAILAN','PO?')))]; g=sign('AGOSTO 2026',(0,2.4,9.0),5.4,1.3,'#23304a',.62,'#f0c75c')
    def u(t,c):
        pop(g,t,59.3)
        for i,(p,q) in enumerate(zip(A,G)): z=bk(t,60.4+.35*i,60.75+.35*i); p.pose(lean=4,yaw=(1-i)*8,tilt=4*S(t*1.8+i),nod=2*S(t*2+i),mouth='flat' if (int(t*1.6)+i)%3 else 'open',mo=.6,brow=(.02,.04),browt=14,blink=blink(t,.28,.6*i),up=.08*abs(S(t*3+i)),L=(14,44,lp(70,78,z),12),A=(14,44,lp(70,78,z),12))
        k=ez(c,58.6,64.3); return (lp(-.7,.6,k),lp(-12.4,-11.2,k),5.0),(0,0,4.7),24,lp(-1.5,1.5,k)
    return u
def v16():
    office(); indoor(1.05); table((0,-1.4,1.3),7.4,3,'#6f5038'); papers((-2.6,-1.5,1.4),17,1.6,3); papers((2.6,-1.4,1.4),13,1.6,5); g=paper([('UTOS',.5,'#23304a',0,1.5)],None,(0,-1.0,4.6),(R(-6),0,0),3.6,4.4); lines(g,6,2.8,.85,.26); s=empty('st',g,(.1,-.1,-1.1),(0,R(-10),0)); r=paint('#c4312a',2,.08)
    for z in (-.62,.62): box(3.1,.04,.09,r,s,(0,0,z))
    for x in (-1.5,1.5): box(.09,.04,1.3,r,s,(x,0,0))
    text('AYUSIN',.5,r,s,(0,-.02,.26)); text('AGAD!',.5,r,s,(0,-.02,-.3))
    def u(t,c): q=bk(t,65.35,65.55); s.scale=(lp(3,1,q) if t>65.35 else .001,)*3; j=.12*S(t*60)*max(0,1-abs(t-65.6)*7); k=ez(c,64.3,67.1); return (lp(-.5,.4,k)+j,lp(-9.4,-8.4,k),5.0),(0,0,4.4),24,lp(-3,1,k)
    return u
def v17():
    office(); indoor(1.1); box(7.4,1.6,2.9,paint('#6f5038',1.1,.18),None,(.6,1.6,-.35)); box(7.8,2.0,.18,paint('#8a5a34',1.2,.2),None,(.6,1.6,1.2)); sign('OSCA',(0,3.9,9.6),9.0,2.3,'#2f6b8a',1.05,'#f0c75c','OFFICE FOR SENIOR CITIZENS AFFAIRS',.35); k_=Person((1.2,3.3,1.2),-4,**CLERK); m=Person((-2.4,-.8,0),14); l=Person((2.6,-.8,0),-20,**LOLA); f=paper([('FORM',.3,'#23304a',0,.42)],l.body,(0,-1.9,1.5),(R(-10),0,0),1.5,1.3); lines(f,3,1.1,.1,.2)
    def u(t,c): h=ez(t,69.0,69.3); m.pose(lean=5,yaw=0,nod=-3,tilt=4*S(t*2),brow=(.05,.12),blink=blink(t,.15),L=(lp(14,140,h),lp(20,14,h),lp(50,18,h),0),A=(14,30,60,10),**talk(t,[(67.35,68.9),(69.05,70.65)],'grin')); l.pose(yaw=-4,mouth='grin',tilt=4*S(t*2.2),brow=(.08,.08),blink=blink(t,.3,.6),**HOLD); k_.pose(yaw=10*S(t*1.5),lean=6,mouth='grin',brow=(.1,.1),blink=blink(t,.2,.9),L=(24,40,70,0),A=(24,40,70,0)); k=ez(c,67.1,71.0); return (lp(-.5,.4,k),lp(-12.4,-11.6,k),5.2),(0,0,5.1),24,0
    return u
def v18():
    office(); indoor(1.05); sign('MAY PHOTOCOPY',(0,2.4,9.2),6.4,2.2,'#23304a',.6,'#f0c75c','PO BA?',.55); q=Person((0,0,0),0,**CLERK); specs(q); table((0,-2.4,1.3),7.4,2.8,'#6f5038'); P=[papers((-2.35,-2.4,1.4),20,1.7,3),papers((2.35,-2.4,1.4),20,1.7,6)]; f=paper([('PAPELES',.3,'#b5302a',0,.5)],q.body,(-.35,-1.8,1.9),(R(-14),0,0),1.6,1.5); lines(f,4,1.2,.2,.2); mg=empty('mg',q.arm[1][2],(0,-.1,-.5),(R(180),0,0)); box(.12,.12,.9,paint('#4a332a',2,.1),mg,(0,0,.4)); tube([(0,.5,.5),(.08,.5,.5)],14,paint('#c9a13a',2,.1),mg,(0,0,1.3),(R(90),0,0)); tube([(-.01,.42,.42),(.1,.42,.42)],14,glow('#cfe6ee',.5),mg,(0,0,1.3),(R(90),0,0))
    def u(t,c):
        for i,pp in enumerate(P): pp.scale.z=lp(.35,1,ez(t,71.2+.5*i,75.5+.5*i))
        s=S(t*2.4); q.pose(lean=9,nod=9,yaw=6*s,tilt=6*s,look=(6*s,-10),mouth='flat' if int(t*2)%4 else 'open',mo=.4,brow=(-.01,.08),browt=-8,blink=blink(t,.2),L=(12,46,84,18),A=(22,40,96+8*s,34)); k=ez(c,71.0,76.9); return (lp(.7,-.5,k),lp(-10.0,-9.0,k),5.2),(0,0,4.1),24,lp(2,-1,k)
    return u
def v19():
    # the real queue: numbers 387 to 389, and the board is still at 12
    office(); indoor(1.05); A=[lolo((-2.75,.1,0),10),Person((0,-.3,0),0,**LOLA),Person((2.75,.1,0),-10,**LOLO2)]; ck=empty('ck',None,(-2.4,1.6,9.6)); tube([(0,1.3,1.3),(.16,1.3,1.3)],24,paint('#6b3a20',1.6,.1),ck,(0,0,0),(R(90),0,0)); tube([(0,1.12,1.12),(.2,1.12,1.12)],24,paint('#f6eedc',1.5,.04),ck,(0,0,0),(R(90),0,0)); H=[]
    for i in range(12): a=R(30*i); box(.08,.05,.22,paint('#23304a',2,.05),ck,(.92*math.sin(a),-.24,.92*math.cos(a)),(0,a,0))
    for L_,w in ((.86,.08),(.56,.13)): h=empty('h',ck,(0,-.28,0)); box(w,.05,L_,paint('#b5302a' if w<.1 else '#23304a',2,.05),h,(0,0,L_/2-.08)); H.append(h)
    g=empty('ns',None,(1.8,1.6,9.6)); box(4.2,.16,2.6,paint('#15171f',1.5,.05),g); text('NOW SERVING',.36,paint('#f6eedc',3,.05),g,(0,-.12,.8)); text('12',1.25,glow('#ff5a3a',1.6),g,(0,-.12,-.3))
    for p,n in zip(A,('387','388','389')): paper([(n,.6,'#b5302a',0,0)],p.body,(0,-1.95,1.55),(R(-10),0,0),1.8,1.0)
    def u(t,c):
        H[0].rotation_euler=(0,(t-76.9)*7,0); H[1].rotation_euler=(0,1+(t-76.9)*1.2,0)
        for i,p in enumerate(A): z=ez(t,78.3,78.7); p.pose(lean=3,yaw=(1-i)*6,nod=lp(-14,0,z),tilt=4*S(t*2+i),look=(0,lp(14,0,z)),brow=(.03,.05),browt=12,blink=blink(t,.3,.5*i),L=(14,44,72,12),A=(14,44,72,12),**(talk(t,[(78.8,80.3)]) if i==1 else dict(mouth='flat')))
        k=ez(c,76.9,80.8); return (lp(-.5,.4,k),lp(-12.4,-11.2,k),5.0),(0,0,5.2),24,0
    return u
def v20():
    home(); warm(.95); p=lolo((-.5,-.2,0),2); table((0,-2.6,1.2),7,2.6,'#6f4226'); papers((2.65,-2.1,1.3),12,1.6,4)
    def u(t,c): h=ez(t,81.2,81.6)*(1-ez(t,83.6,84.0)); g=ez(t,83.9,84.2); p.pose(lean=6,yaw=lp(0,12,h),nod=lp(-1,3,h),tilt=3*S(t*1.4),look=(12*h,-6*h),brow=(.0,.03+.08*g),browt=8,blink=blink(t,.32,.4),L=(14,lp(20,40,g),lp(60,124,g),lp(10,44,g)),A=(lp(14,34,h),lp(20,52,h),lp(50,22,h),0),**talk(t,[(81.05,82.2),(82.4,83.5),(84.05,84.75),(84.95,85.3)])); k=ez(c,81.0,86.2); return (.2,lp(-7.4,-6.0,k),4.4),(.2,0,4.15),23,lp(2,-1,k)
    return u
def v21():
    home(); warm(.95); p=Person((-.6,-.4,0),2); l=lolo((2.0,.7,0),-8)
    def u(t,c): k=bk(t,89.55,89.95); q=ez(t,90.45,90.8); q2=ez(t,90.9,91.25); p.pose(lean=6+12*k,nod=-7,tilt=6*k+3*S(t*2),yaw=2,dy=-.4*k,squint=.3,brow=(.02,.06+.16*max(k*.4,q)),blink=blink(t,.2,.9),L=(16,-6,10,0),A=(24,lp(0,40,k),lp(10,122,k),6),**talk(t,[(86.45,88.1),(88.15,89.15),(89.85,90.35)],'flat' if t<90.4 else 'grin')); l.pose(lean=5+6*q2,yaw=-6,tilt=lp(-3,5,q2),nod=-3,mouth='flat' if t<91 else 'grin',brow=(.0,.0+.2*q2),blink=blink(t,.3,.3),**SIDE); z=ez(c,86.2,92.2); return (.4,lp(-7.6,-6.5,z),4.1),(.35,0,4.2),22,lp(3,-2,z)
    return u
def v22():
    home('OTSENTA NA!'); warm(.6); p=lolo((1.6,-.1,0),-8,'80'); m=Person((-1.75,-.3,0),10); table((0,-2.7,1.32),7.4,3,'#6f4226'); g,cu=cake((0,-2.7,1.42))
    def u(t,c): cu(t); h=ez(t,92.5,92.8); p.pose(lean=5,yaw=-26,tilt=5*S(t*1.6),nod=-1,look=(-12,0),brow=(.08,.12),blink=blink(t,.3,.6),L=(lp(14,44,h),lp(30,54,h),40,0),A=(14,30,70,10),**talk(t,[(92.6,93.5),(93.7,95.65)],'grin')); m.pose(yaw=lp(0,22,h),tilt=-5*h,nod=-2,look=(10*h,0),mouth='flat',brow=(.04,.08),blink=blink(t,.2,.1),**HOLD); k=ez(c,92.2,95.9); return (lp(-.5,.4,k),lp(-10.8,-9.8,k),5.3),(0,0,4.5),24,lp(-1,1,k)
    return u
def v23():
    home(); warm(.9); p=Person(); g=sign('5 YEARS EXPERIENCE',(0,1.6,8.4),6.0,1.2,'#b5302a',.46)
    def u(t,c): d=ez(t,96.2,96.9); pop(g,t,99.6); e=ez(t,100.4,100.8); p.pose(lean=5,nod=lp(-4,6,d)-8*e,tilt=lp(4,-7,d),look=(0,-8*d*(1-e)),brow=(.04-.04*d,.05-.05*d+.18*e),browt=18*d*(1-e),blink=blink(t,lp(.12,.4,d*(1-e)),.8),up=-.1*d,L=(12,0,16,0),A=(lp(12,40,ez(t,98.0,98.3)),20,lp(14,60,ez(t,98.0,98.3)),-10),**talk(t,[(96.75,98.0),(98.1,99.4),(99.6,100.95)],'flat')); k=ez(c,95.9,101.3); return (.2,lp(-8.2,-7.4,k),4.4),(0,0,4.6),23,lp(0,-2,k)
    return u
def v24():
    home('OTSENTA NA!'); W=[sun((62,0,-58),3),area((-4,-4,5),(0,0,4),144,'#ffc995',3),area((4,-6,4),(0,0,4),114,'#b9b4d8',3)]; E=[o.data.energy for o in W]; p=lolo((0,0,0),0,'80'); table((0,-2.6,1.32),6.4,3,'#6f4226'); g,cu=cake(CK); m=Person((-3.0,.8,0),24); sm=[ball(.22,paint('#cfcac4',1,.05),None,(0,0,0),7,5) for i in range(9)]
    def u(t,c):
        on=t<103.75; cu(t,on); d=1 if on else .36
        for o,e in zip(W,E): o.data.energy=e*d
        for i,o in enumerate(sm): f=(t-103.75)*(.7+.06*i); o.hide_render=on; o.location=(-1.3+.33*i+.2*S(f*4+i),-2.6+.3*(i%3-1),2.6+1.5*f); o.scale=(max(.01,min(1,f*3)*(1.2-.4*f)),)*3
        l=t<103.4; b=ez(t,103.3,103.55)*(1-ez(t,103.95,104.3)); a=abs(S(t*13)); p.pose(lean=lp(-3,24,b),nod=lp(-12+6*a,8,b) if on else -2,tilt=4*S(t*6)*l,up=.12*a*l,mouth='open' if t<104.0 else 'grin',mo=lp(.7+.5*a,.45,b),brow=(.12,.12) if l else (.05,.12),blink=.7 if l else blink(t,.2),L=(16,34,96,40),A=(16,34,96,40)); m.pose(yaw=6,mouth='flat',tilt=-4,brow=(.0,.0+.16*ez(t,104.4,104.8)),blink=blink(t,.35,.4),**SIDE); k=ez(c,101.3,105.6); return (lp(.5,-.3,k),lp(-10.2,-9.2,k),5.2),(-.3,0,4.3),24,lp(2,-1,k)
    return u
# Extra shot, added later: it plays between v02 and v03 and is numbered from 200 s so no finished frame changes.
# XD = its length, XA/XB = when Lolo says each half of the line (seconds from the start of the shot)
XD=8.0; XA=(.28,4.85); XB=(5.16,7.85)
def v25():
    box(30,24,.2,paint('#5a2f35',.7,.14),loc=(0,0,-1.9)); box(50,.2,50,paint('#7a2c38',.6,.09),loc=(0,6,20)); box(30,.24,3.0,paint('#3a1a22',.8,.1),loc=(0,5.9,-.4)); box(30,.3,.16,paint('#e3b65a',2,.1),loc=(0,5.85,1.15)); warm(.7); indoor(.45); area((0,-3,12),(0,5,8.4),420,'#ffe0a8',4)
    b=empty('mq',None,(0,4.6,11.25)); box(7.6,.2,1.5,paint('#e9e0cc',1.2,.05),b); text('MMFF 2026',.86,paint('#b5302a',3,.05),b,(0,-.14,0)); BL=[ball(.13,glow('#ffd36a',4),b,(-3.9+.6*i,-.1,.92*z),6,5) for i in range(14) for z in (-1,1)]
    P=[]
    for x,col,L in ((-3.3,'#2f6b5a',[('BALIK',.5,.75),('BUKAS',.5,.15),('PART 12',.36,-.75)]),(0,'#23407a',[('THE',.32,1.15),('GREATEST',.42,.5),('SHOWDOWN',.4,-.15)]),(3.3,'#5a3a6a',[('PINO-',.5,.75),('PROSESO',.44,.15),('HORROR',.36,-.75)])):
        g=empty('po',None,(x,5.0,8.2)); box(3.0,.14,4.2,paint('#e3b65a',2,.1),g,(0,.06,0)); box(2.75,.14,3.95,paint(col,1.2,.08),g)
        for w,z_,zz in L: text(w,z_,paint('#f6eedc' if w not in('PART 12','HORROR','THE') else '#f0c75c',3,.05),g,(0,-.1,zz))
        P.append(g)
    for k in range(5): a=R(90+72*k); obj('star',[(0,0,0),(.42*math.cos(a),0,.42*math.sin(a)),(.17*math.cos(a+R(36)),0,.17*math.sin(a+R(36))),(.17*math.cos(a-R(36)),0,.17*math.sin(a-R(36)))],[(0,1,2),(0,3,1)],paint('#f0c75c',3,.05,emit=.3),P[1],(0,-.1,-1.15))
    p=lolo((-1.2,-.3,0),6); m=Person((1.9,.2,0),-10); pc=empty('pc',m.body,(0,-1.5,1.2)); tube([(0,.42,.42),(1.0,.58,.58)],8,paint('#d4472c',2,.1),pc); q=random.Random(2)
    for i in range(16): ball(.15,paint('#f3e2a8',3,.1),pc,(q.uniform(-.42,.42),q.uniform(-.42,.42),1.05+q.uniform(0,.12)),6,5)
    def u(t,c):
        s=t-200; h=ez(s,XB[0]-.1,XB[0]+.25); w=(1-h)*S(s*2.1)
        for i,o in enumerate(BL): o.scale=(1.25 if (int(s*6)+i)%2 else .7,)*3
        e=1+.13*h*(1+.35*S(s*9)); P[1].scale=(e,)*3; P[1].location.y=5.0-.5*h
        p.pose(lean=lp(1,3,h),up=.18*abs(S(s*8))*h,yaw=24*w+6*h,nod=lp(-13,-9,h),tilt=lp(6,3,h),look=(14*w,16),brow=(.05+.07*h,.1+.03*h),blink=blink(t,.18),L=(lp(12,150,h),lp(24,10,h),lp(60,16,h),lp(30,0,h)),A=(16,40,lp(118,96,h),44),**talk(s,[XA,XB],'grin'))
        n=ez(s,1.2,1.5); m.pose(yaw=-24*n,nod=-2-7*h,tilt=4*n,look=(-10*n,10*h),mouth='flat' if not h else 'grin',brow=(.02+.08*h,.08),blink=blink(t,.28,.7),L=(16,44,86,46),A=(16,44,86,46)); k=ez(c-200,0,XD); return (lp(-.5,.4,k),lp(-10.6,-9.8,k),5.0),(0,0,5.9),24,lp(-2,1,k)
    return u
def v26():
    # 2 more seconds of the blurry screen, for Lolo's added line; it continues the end of v03 and is numbered from 300 s
    u0=v03()
    def u(t,c): P,T_,l,r=u0(t-300+10.83,10.85); k=ez(c,300,302); return (P[0],lp(6.2,5.8,k),P[2]),T_,l,r
    return u
EP=[(v00,0,2.1),(v01,2.1,6.45),(v02,6.45,8.15),(v03,8.15,10.85),(v04,10.85,14.9),(v05,14.9,18.7),(v06,18.7,22.8),(v07,22.8,25.9),(v08,25.9,29.5),(v09,29.5,32.9),(v10,32.9,36.5),(v11,36.5,40.1),(v12,40.1,42.3),(v13,42.3,46.6),(v14,46.6,58.6),(v15,58.6,64.3),(v16,64.3,67.1),(v17,67.1,71.0),(v18,71.0,76.9),(v19,76.9,80.8),(v20,80.8,86.2),(v21,86.2,92.2),(v22,92.2,95.9),(v23,95.9,101.3),(v24,101.3,105.6),(v25,200,200+XD),(v26,300,302)]
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; out,ids,mode,w,h=os.path.abspath(a[0]),[int(x) for x in a[1].split(',')],a[2],int(a[3]),int(a[4]); os.makedirs(out,exist_ok=True)
    for i in ids:
        try:
            f,t0,t1=EP[i]; lib._m.clear(); reset(); setup(w,h,'#8a7a78' if f not in (v03,v26) else '#4a4a78',.5,4,16 if mode!='full' else 20); u=f(); cam=camera((0,-8,4),(0,0,4),24); sc=bpy.context.scene; T0=time.time()
            fr=range(round(t0*24),round(t1*24)) if mode=='full' else [int(24*(t0+(t1-t0)*float(m))) for m in mode.split('/')]
            if os.environ.get('HALF'): fr=fr[int(os.environ['HALF'])::2]   # HALF=0 and HALF=1 share one long shot between two renders
            for j,n in enumerate(fr):
                fn=f'{out}/f{n:05d}.png' if mode=='full' else f'{out}/q{i:02d}_{j}.png'
                if mode=='full' and os.path.exists(fn) and os.path.getsize(fn)>1000: continue
                c=n/24; t=max((n//2*2)/24,t0); r=u(t,c); camera(r[0],r[1],r[2],r[3],cam); sc.render.filepath=fn; bpy.ops.render.render(write_still=True)
            print('SHOT',i,len(fr),round(time.time()-T0,1),flush=True)
        except Exception as e:
            import traceback; traceback.print_exc(); print('FAIL',i,e,flush=True)
