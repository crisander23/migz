from lib import *
def bookstack(n,parent=None,loc=(0,0,0),seed=1,w=1.5,label=True):
    rd=random.Random(seed); z=0; cols=['#a3352b','#2f6b5a','#c98a2b','#34507e','#7a3f66','#b5562c']; g=empty('bk',parent,loc)
    for i in range(n):
        h=rd.uniform(.22,.34); a=R(rd.uniform(-14,14)); c=paint(cols[(i+seed)%6],2,.2); o=empty('b',g,(rd.uniform(-.06,.06),rd.uniform(-.05,.05),z+h/2),(0,0,a))
        box(w,1.05,h,c,o); box(w*.96,1.0,h*.74,paint('#efe3c8',4,.1),o,(.06,-.05,0))
        z+=h
    return g
def plant(loc,s=1,seed=2):
    rd=random.Random(seed); g=empty('pl',None,loc); g.scale=(s,)*3; tube([(0,.38,.38),(.75,.5,.5)],8,paint('#a4552f',2),g); lf=[paint('#3f6b35',2,.35),paint('#5f8a3c',2,.35)]
    for i in range(16):
        a=i*2.4; l=rd.uniform(1.1,1.9); t=rd.uniform(25,75); e=empty('lf',g,(0,0,.75),(0,0,a)); f=empty('lf2',e,(0,0,0),(R(t),0,0))
        obj('leaf',[(0,0,0),(-.17,0,l*.5),(0,.07,l*.55),(.17,0,l*.5),(0,.05,l)],[(0,1,2),(0,2,3),(1,4,2),(2,4,3)],lf[i%2],f)
def graffiti(loc,rot,w,h,seed):
    rd=random.Random(seed); g=empty('gr',None,loc,rot); box(w,.08,h,paint('#e8d6b0',1.4,.15),g); cs=['#d4472c','#e9a32c','#2f7f86','#1f2233','#e6d9bf','#8f3a5e']
    for i in range(16):
        a=rd.uniform(0,6.3); L=rd.uniform(.3,.55)*min(w,h); t=rd.uniform(.08,.2)*min(w,h); x=rd.uniform(-.27,.27)*w; z=rd.uniform(-.27,.27)*h
        box(L,.02,t,paint(cs[i%6],2,.25),g,(x,-.05-.003*i,z),(0,a,0),jit=.05,seed=i)
def city(y,z0,n,x0,x1,seed,cols=('#c98a5c','#b87450','#dba06c')):
    rd=random.Random(seed)
    for i in range(n):
        h=rd.uniform(2,8); w=rd.uniform(1.2,2.6); box(w,1,h,paint(cols[i%3],.6,.1,emit=.35),loc=(x0+(x1-x0)*i/(n-1),y+rd.uniform(-2,2),z0+h/2))
def loft_room(night=False):
    wall=paint('#93796a' if not night else '#4b4258',.8,.09); fr=paint('#2a2224',2,.2)
    box(18,16,.2,paint('#855c40',.7,.16),loc=(0,0,-1.9))
    for i in range(18): box(.03,16,.02,paint('#3f2414',2),loc=(-8.5+i,0,-1.79))
    # back wall right part, window left/back
    box(7.4,.2,32,wall,loc=(5.4,6,14)); box(.2,16,32,wall,loc=(9,0,14)); box(9,.2,1.6,wall,loc=(-3.4,6,-1.0))
    for i in range(5): box(.16,.2,26,fr,loc=(-7.6+2.3*i,6,12))
    for i in range(9): box(9.6,.2,.14,fr,loc=(-3.2,6,.0+2.3*i))
    for i in range(6): box(.2,.16,26,fr,loc=(-8.2,-6+2.4*i,12))
    for i in range(9): box(.2,14,.14,fr,loc=(-8.2,0,.0+2.3*i))
    sky=glow('#f0b062' if not night else '#1c2550',.62 if not night else .5); box(90,.1,90,sky,loc=(-6,26,20)); box(.1,90,90,sky,loc=(-30,0,20))
    city(20,-3,11,-20,8,4,('#c98a5e','#b77a52','#d49a6a') if not night else ('#2a3160','#232a55','#343b70'))
    if night:
        rd=random.Random(3)
        for i in range(50): box(.22,.05,.3,glow('#ffc65c',4),loc=(rd.uniform(-20,8),17.4,rd.uniform(-1,4)))
    # stairs
    for i in range(9): box(2.0,.62,.12,paint('#5a3620',2),loc=(7.6,4.8-.62*i+.2,-.9+.72*i)); 
    for y in (0,): 
        for x in (6.6,8.6): box(.14,8.4,.3,fr,loc=(x,2.4,2.0),rot=(R(-49),0,0))
        for i in range(9): box(.06,.06,1.7,fr,loc=(6.6,4.8-.62*i+.2,0+.72*i))
        box(.1,8.4,.1,fr,loc=(6.6,2.4,3.6),rot=(R(-49),0,0))
    graffiti((3.6,5.8,4.9),(0,0,0),2.7,3.4,7); graffiti((8.8,-.6,5.2),(0,0,R(90)*-1),2.6,2.6,12)
    # sofa
    sf=paint('#3b3a44',1.4,.25); box(6,1.9,.9,sf,loc=(-4.2,4.3,-1.0),bev=.1); box(6,.6,1.9,sf,loc=(-4.2,5.2,-.3),bev=.1); box(.7,1.9,1.4,sf,loc=(-7.3,4.3,-.8),bev=.1); box(1.1,.4,1.0,paint('#c5702c',2),loc=(-5.6,4.5,-.1),rot=(R(-14),R(12),0)); box(1.1,.4,1.0,paint('#8a2f28',2),loc=(-3.0,4.5,-.1),rot=(R(-14),R(-9),0))
    # vinyl shelf + turntable
    wd=paint('#6b3d22',1.6,.3); box(3.4,1.1,.12,wd,loc=(3.7,5.2,1.6)); box(3.4,1.1,.12,wd,loc=(3.7,5.2,-.1)); box(3.4,1.1,.12,wd,loc=(3.7,5.2,-1.7))
    for x in (2.05,3.7,5.35): box(.12,1.1,3.4,wd,loc=(x,5.2,-.05))
    rd=random.Random(9); cs=['#a3352b','#d9a441','#34507e','#e2d3b4','#2f6b5a','#2a2224','#b5562c']
    for r0 in (-1.6,0.0):
        for i in range(30):
            if i!=15: box(.075,.9,1.35,paint(cs[rd.randrange(7)],2,.2),loc=(2.2+i*.105,5.05,r0+.72),rot=(0,R(rd.uniform(-4,4)),0))
    box(1.5,.9,.2,paint('#231d1f',2),loc=(3.3,5.1,1.78)); tube([(0,.4,.4),(.05,.4,.4)],16,paint('#0e0c10',6,.5,rough=.3),None,(3.1,5.05,1.9)); 
    plant((-6.8,2.4,-1.8),1.7,2); plant((6.0,4.4,-1.8),1.5,5)
def table(loc=(0,-1.9,.6),w=5,d=2.2,col='#7a4a2a'):
    box(w,d,.18,paint(col,1.2,.3),loc=loc); 
    for x in (-1,1): box(.2,d*.8,loc[2]+1.8,paint('#2a2224',2),loc=(loc[0]+x*w*.44,loc[1],(loc[2]-1.8)/2-.05))

def confetti(n=90,seed=1,w=7,d=5,parent=None):
    rd=random.Random(seed); cs=['#e9b23a','#d4472c','#3f9aa8','#f0e6d0','#5c9a56']; L=[]
    for i in range(n):
        o=box(.16,.02,.24,paint(cs[i%5],2,.1),parent); L.append((o,rd.uniform(-w/2,w/2),rd.uniform(-d,1),rd.uniform(0,10),rd.uniform(2.2,4.2),rd.uniform(0,6)))
    def up(t,on=True):
        for o,x,y,z,v,p in L:
            o.hide_render=not on
            if on: o.location=(x+.3*math.sin(t*3+p),y,8.5-((z+v*t)%10)); o.rotation_euler=(t*5+p,t*3+p,p)
    return up
def paper(lines,parent=None,loc=(0,0,0),rot=(0,0,0),w=2.0,h=2.6,col='#f3ead6'):
    g=empty('paper',parent,loc,rot); box(w,.04,h,paint(col,1.5,.05),g)
    for s_,size,c,x,z in lines: text(s_,size,paint(c,3,.1),g,(x,-.05,z))
    return g
def lines(g,n,w,z0,dz=.18):
    for i in range(n): box(w*(1-.18*(i%3)),.02,.05,paint('#a9a3a0',2,.1),g,(-.09*w*(i%3),-.04,z0-i*dz))
def mug(loc,parent=None):
    g=empty('mug',parent,loc); tube([(0,.2,.2),(.42,.24,.24)],9,paint('#c8482e',2,.12),g); tube([(.425,.19,.19),(.43,.19,.19)],9,paint('#2a140c',2),g); box(.06,.2,.24,paint('#c8482e',2,.12),g,(.3,0,.22)); return g
def pencil(parent,loc=(0,0,0),rot=(0,0,0)):
    g=empty('pen',parent,loc,rot); tube([(0,.05,.05),(.95,.05,.05)],6,paint('#e2a62e',3,.1),g); tube([(-.18,.008,.008),(0,.05,.05)],6,paint('#e9cfa0',3,.1),g); tube([(.95,.055,.055),(1.08,.055,.055)],6,paint('#c96a62',3,.1),g); return g
def office(sign=None):
    box(24,20,.2,paint('#8f8472',.7,.12),loc=(0,0,-1.9)); w=paint('#6f9088',.7,.09); box(40,.2,40,w,loc=(0,7,18)); box(.2,20,40,w,loc=(-9,0,18)); box(24,.24,3.4,paint('#4d6a66',.7,.1),loc=(0,6.95,-.2)); box(24,.3,.16,paint('#c9b98f',2,.1),loc=(0,6.9,1.55))
    for x in (-5.6,5.6):
        box(3.2,.1,4.2,glow('#f5c07a',.75),loc=(x,6.86,5)); fr=paint('#4a332a',2)
        for i in (-1,0,1): box(.14,.2,4.4,fr,loc=(x+1.6*i,6.8,5))
        for i in (-1,0,1): box(3.4,.2,.14,fr,loc=(x,6.8,5+2.1*i))
    for i in range(3): box(1.5,1.2,3.6,paint(['#7d8a86','#8a7f6a','#6f7f8a'][i],1.2,.12),loc=(-7.4,5.6-1.8*i,-.0)); 
    for i in range(3):
        for k in range(3): box(.06,.5,.1,paint('#2a2224',2),loc=(-6.62,5.6-1.8*i,-.9+1.1*k))
    plant((7.6,5.4,-1.8),1.7,4)
    if sign: box(6.4,.12,1.2,paint('#23304a',1.5,.1),loc=(0,6.75,8.3)); text(sign,.62,paint('#f0c75c',3,.08),None,(0,6.66,8.3))
def stage():
    box(30,24,.2,paint('#5a3a4a',.7,.15),loc=(0,0,-1.9)); box(50,.2,50,paint('#6a2f42',.6,.12),loc=(0,8,20))
    for i in range(15): tube([(-2,.55,.4),(26,.6,.45)],7,paint('#8f2f35' if i%2 else '#a83a38',1,.12),None,(-9.8+1.4*i,7.2,0))
    for i in range(22): 
        x=-9+18*i/21; z=8.4-.9*math.sin(math.pi*((i%7)/6)); obj('flag',[(-.32,0,0),(.32,0,0),(0,0,-.75)],[(0,1,2)],paint(['#e9b23a','#3f9aa8','#f0e6d0','#d4472c'][i%4],2,.1),None,(x,4.6,z))
