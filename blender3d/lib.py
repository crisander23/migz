import bpy, math, random
from mathutils import Vector, Matrix, Euler
R=math.radians
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
_m={}
def srgb(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)
def paint(hexc, stroke=3.0, var=.32, warm=.12, rough=.8, emit=0, bump=.35):
    """Hand-painted material: voronoi dabs + stretched noise vary value and hue, with brush bump."""
    k=(hexc,stroke,var,warm,rough,emit)
    if k in _m: return _m[k]
    m=bpy.data.materials.new('p'+hexc); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links
    b=next(x for x in n if x.type=='BSDF_PRINCIPLED')
    tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(stroke*1.5,stroke*1.5,stroke*.62); mp.inputs['Rotation'].default_value=(.45,.3,.5)
    l.new(tc.outputs['Object'],mp.inputs[0])
    nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.6; nz.inputs['Detail'].default_value=3; l.new(mp.outputs[0],nz.inputs['Vector'])
    add=n.new('ShaderNodeVectorMath'); add.operation='ADD'; l.new(mp.outputs[0],add.inputs[0]); 
    sc=n.new('ShaderNodeVectorMath'); sc.operation='SCALE'; sc.inputs['Scale'].default_value=.9; l.new(nz.outputs['Color'],sc.inputs[0]); l.new(sc.outputs[0],add.inputs[1])
    vo=n.new('ShaderNodeTexVoronoi'); l.new(add.outputs[0],vo.inputs['Vector'])
    sep=n.new('ShaderNodeSeparateColor'); l.new(vo.outputs['Color'],sep.inputs[0])
    hs=n.new('ShaderNodeHueSaturation'); hs.inputs['Color'].default_value=(*srgb(hexc),1)
    def rng(sock,lo,hi):
        r=n.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value=lo; r.inputs['To Max'].default_value=hi; l.new(sock,r.inputs['Value']); return r.outputs[0]
    l.new(rng(sep.outputs[0],1-var,1+var*.8),hs.inputs['Value']); l.new(rng(sep.outputs[1],.5-warm*.02,.5+warm*.16),hs.inputs['Hue']); l.new(rng(sep.outputs[2],.74,.98),hs.inputs['Saturation'])
    l.new(hs.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough
    try: b.inputs['Specular IOR Level'].default_value=.22
    except KeyError: pass
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.03; l.new(sep.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    if emit: l.new(hs.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    _m[k]=m; return m
def glow(hexc,s=3):
    k=('g',hexc,s)
    if k in _m: return _m[k]
    m=bpy.data.materials.new('g'); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*srgb(hexc),1); b.inputs['Emission Color'].default_value=(*srgb(hexc),1); b.inputs['Emission Strength'].default_value=s; _m[k]=m; return m
def obj(name,verts,faces,mat,parent=None,loc=(0,0,0),rot=(0,0,0),scale=(1,1,1)):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts],[],faces); me.update()
    import bmesh
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    if mat: me.materials.append(mat)
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.parent=parent; o.location=loc; o.rotation_euler=rot; o.scale=scale; return o
def empty(name,parent=None,loc=(0,0,0),rot=(0,0,0)):
    o=bpy.data.objects.new(name,None); bpy.context.scene.collection.objects.link(o); o.parent=parent; o.location=loc; o.rotation_euler=rot; return o
def box(sx,sy,sz,mat,parent=None,loc=(0,0,0),rot=(0,0,0),taper=1,jit=0,seed=0,bev=0):
    rd=random.Random(seed); v=[]
    for z in (-1,1):
        t=taper if z>0 else 1
        for x,y in ((-1,-1),(1,-1),(1,1),(-1,1)): v.append((x*sx/2*t+rd.uniform(-jit,jit),y*sy/2*t+rd.uniform(-jit,jit),z*sz/2+rd.uniform(-jit,jit)))
    o=obj('box',v,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mat,parent,loc,rot)
    if max(sx,sy,sz)>=30: o.visible_shadow=False
    if bev: m=o.modifiers.new('b','BEVEL'); m.width=bev; m.segments=1
    return o
def loft(rings,mat,parent=None,loc=(0,0,0),rot=(0,0,0),cap=True,name='loft'):
    v=[];f=[];n=len(rings[0])
    for r in rings: v+=r
    for i in range(len(rings)-1):
        for j in range(n): a=i*n+j; b=i*n+(j+1)%n; f+=[(a,b,b+n),(a,b+n,a+n)] if (i+j)%2 else [(a,b,a+n),(b,b+n,a+n)]
    if cap: f+=[tuple(range(n)),tuple(range((len(rings)-1)*n,len(rings)*n))]
    return obj(name,v,f,mat,parent,loc,rot)
def tube(pts,n,mat,parent=None,loc=(0,0,0),rot=(0,0,0),jit=0,seed=1):
    """pts: (z, rx, ry[, dx, dy])"""
    rd=random.Random(seed); rings=[]
    for p in pts:
        z,rx,ry=p[:3]; dx,dy=(p[3],p[4]) if len(p)>3 else (0,0)
        rings.append([(dx+math.cos(2*math.pi*(j+.5)/n)*rx*(1+rd.uniform(-jit,jit)),dy+math.sin(2*math.pi*(j+.5)/n)*ry*(1+rd.uniform(-jit,jit)),z+rd.uniform(-jit,jit)*.25) for j in range(n)])
    return loft(rings,mat,parent,loc,rot)
def ball(r,mat,parent=None,loc=(0,0,0),seg=10,ring=7,scale=(1,1,1),half=False,rot=(0,0,0)):
    pts=[]; a0=0.02
    for i in range(ring): a=a0+(math.pi*(.5 if half else 1)-2*a0*(not half)-a0*half)*i/(ring-1); pts.append((math.cos(a)*r,math.sin(a)*r,math.sin(a)*r))
    o=tube(pts,seg,mat,parent,loc,rot); o.scale=scale; return o
def text(s,size,mat,parent=None,loc=(0,0,0),rot=(R(90),0,0),ext=.02,font='C:/Windows/Fonts/ariblk.ttf',align='CENTER'):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.extrude=ext; c.align_x=align; c.align_y='CENTER'
    try: c.font=bpy.data.fonts.load(font,check_existing=True)
    except Exception: pass
    c.materials.append(mat); o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); o.parent=parent; o.location=loc; o.rotation_euler=rot; return o
# ---------- head table: rows bottom->top, half profile from front centre to back centre
HEAD=[(-1.30,[(0,-.60),(.15,-.58),(.27,-.48),(.33,-.34),(.34,-.16),(.30,.02),(.2,.1),(0,.12)]),
(-1.08,[(0,-.84),(.20,-.82),(.34,-.66),(.45,-.44),(.53,-.18),(.5,.08),(.36,.28),(0,.34)]),
(-.86,[(0,-.76),(.20,-.74),(.40,-.62),(.58,-.40),(.69,-.10),(.66,.18),(.46,.44),(0,.52)]),
(-.60,[(0,-.88),(.22,-.84),(.46,-.66),(.64,-.42),(.76,-.06),(.73,.28),(.52,.6),(0,.68)]),
(-.34,[(0,-.90),(.20,-.84),(.50,-.72),(.72,-.48),(.82,-.06),(.79,.32),(.57,.7),(0,.80)]),
(-.04,[(0,-.88),(.17,-.80),(.50,-.80),(.80,-.56),(.88,-.08),(.83,.36),(.61,.78),(0,.90)]),
(.22,[(0,-.82),(.15,-.70),(.44,-.62),(.73,-.52),(.85,-.08),(.83,.38),(.63,.82),(0,.96)]),
(.48,[(0,-.96),(.18,-.96),(.50,-.88),(.77,-.62),(.85,-.12),(.83,.38),(.63,.84),(0,.98)]),
(.82,[(0,-.90),(.24,-.88),(.50,-.76),(.73,-.50),(.81,-.08),(.79,.38),(.61,.8),(0,.92)]),
(1.14,[(0,-.64),(.22,-.62),(.44,-.50),(.60,-.30),(.67,.02),(.63,.36),(.47,.62),(0,.70)]),
(1.30,[(0,-.24),(.1,-.22),(.18,-.16),(.24,-.06),(.26,.08),(.24,.22),(.16,.32),(0,.36)])]
def ring(half,z,s=1,cy=0): 
    p=[(x*s,(y-cy)*s+cy,z) for x,y in half]; return p+[(-x,y,z) for x,y,z in p[-2:0:-1]]
def head_mesh(mat,parent,wide=1,jaw=1):
    rings=[]
    for i,(z,h) in enumerate(HEAD):
        w=wide*(jaw if i<4 else 1); rings.append(ring([(x*w,y) for x,y in h],z))
    return loft(rings,mat,parent,name='head')
def shell(rows,cols,off,mat,parent,wide=1,jaw=1,close_top=0):
    """thick patch hugging the face: rows/cols ranges of HEAD, both sides mirrored through the centre"""
    idx=list(range(-cols[1],cols[1]+1)) if cols[0]==0 else None
    vs=[];fs=[]
    for layer in (0,off):
        for ri in rows:
            z,h=HEAD[ri]; w=wide*(jaw if ri<4 else 1)
            for c in idx:
                x,y=h[abs(c)]; x*=w*(1 if c>=0 else -1); d=Vector((x,y,0)).normalized() if (x or y) else Vector((0,-1,0)); q=Vector((x,y,z))+d*(layer if layer else -.03); vs.append(q)
    n=len(idx); m=len(rows); o=n*m
    for i in range(m-1):
        for j in range(n-1):
            a=i*n+j; fs+=[(a,a+1,a+n+1,a+n),(a+o,a+n+o,a+n+1+o),(a+o,a+n+1+o,a+1+o)]
    for i in range(m-1): fs+=[(i*n,(i+1)*n,(i+1)*n+o,i*n+o),(i*n+n-1,i*n+n-1+o,(i+1)*n+n-1+o,(i+1)*n+n-1)]
    for j in range(n-1): fs+=[(j,j+o,j+1+o,j+1),((m-1)*n+j,(m-1)*n+j+1,(m-1)*n+j+1+o,(m-1)*n+j+o)]
    return obj('shell',vs,fs,mat,parent)
class Person:
    """faceted caricature. Pose with .pose(**kw), angles in degrees."""
    def __init__(s,loc=(0,0,0),rot=0,skin='#a8623a',hair='#17120f',shirt='#e9e2d6',style='migs',wide=1,jaw=1,seed=3,scale=1,beard=True):
        s.root=empty('root',None,loc,(0,0,R(rot))); s.root.scale=(scale,)*3; s.base=Vector(loc); s.rz=rot; rd=random.Random(seed)
        sk=paint(skin,2.1,.13,.10,bump=.3); skd=paint(skin,2.6,.22,.10); hr=paint(hair,5,.45,rough=.7); sh=paint(shirt,1.2,.07,.05); s.style=style
        s.body=empty('body',s.root); s.neck=empty('neck',s.body,(0,.06,3.0)); s.head=empty('head',s.neck,(0,0,1.42))
        tube([(-.3,.42,.42),(.35,.36,.38,0,-.02),(.8,.4,.4,0,-.05)],8,skd,s.neck)
        head_mesh(sk,s.head,wide,jaw)
        # nose
        obj('nose',[(-.11,-.88,.5),(.11,-.88,.5),(-.09,-1.1,.02),(.09,-1.1,.02),(-.13,-1.25,-.2),(.13,-1.25,-.2),(-.27,-.86,-.24),(.27,-.86,-.24),(-.15,-1.12,-.36),(.15,-1.12,-.36),(0,-.84,-.4)],
            [(0,1,3,2),(2,3,5,4),(0,2,6),(1,7,3),(2,4,6),(3,7,5),(4,5,9,8),(4,8,6),(5,7,9),(8,9,10),(6,8,10),(7,10,9)],sk,s.head)
        for x in (-1,1):
            e=obj('ear',[(0,-.12,.34),(0,.2,.4),(0,.22,-.1),(0,-.02,-.3),(.2,-.02,.42),(.26,.28,.36),(.2,.26,-.08),(.1,.02,-.26)],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],skd,s.head,(.84*wide*x,.12,-.02)); e.scale.x=x
        if style in('migs','boy'):
            for x in (-1,1): ball(.065,glow('#f7ead0',.35),s.head,(.93*wide*x,-.04,-.27),6,5)
        # eyes
        s.lids=[];s.pup=[];s.brow=[];s.lowlid=[]
        for x in (-1,1):
            ec=(.37*wide*x,-.60,.2); ball(.225,paint('#f3ead8',2,.05,rough=.35),s.head,ec,14,10)
            p=empty('eye',s.head,ec); s.pup.append(p); ball(.115,paint('#2b1509',5,.4,rough=.25),p,(0,-.148,0),10,6,(1,.75,1)); ball(.028,glow('#fff4dc',2.5),p,(.04,-.212,.045),6,5)
            l=empty('lid',s.head,ec); s.lids.append(l); ball(.262,skd,l,(0,0,0),12,6,half=True,rot=(0,0,0))
            l2=empty('lid2',s.head,ec); s.lowlid.append(l2); ball(.255,skd,l2,(0,0,0),12,6,half=True,rot=(R(180),0,0))
            b=empty('brow',s.head,(.40*wide*x,-1.03,.56)); s.brow.append(b)
            o=obj('brow',[(-.27,-.04,-.10),(.34,.24,-.02),(.30,.22,.16),(-.25,-.06,.13),(-.27,.12,-.10),(.34,.36,-.02),(.30,.34,.16),(-.25,.1,.13)],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],hr,b); o.scale.x=x
        # mouths
        s.m={}; dark=paint('#34100d',3,.3); teeth=paint('#f6eedc',2,.05,rough=.4); lip=paint({'mom':'#9c3f34'}.get(style,'#7c3a28'),3,.25)
        def arc(w,up,lo,y,cur,n=7):
            top=[];bot=[]
            for i in range(n):
                u=-1+2*i/(n-1); yy=y+.30*(u*w)**2*1.5; top.append((u*w,yy,up+cur*u*u)); bot.append((u*w*.97,yy,lo+(cur+(up-lo)*.82)*u*u))
            return top,bot
        def band(w,up,lo,y,cur,mat,par,th=.06):
            t,b=arc(w,up,lo,y,cur); n=len(t); v=t+b+[(x,yy+th+.08,z) for x,yy,z in t]+[(x,yy+th+.08,z) for x,yy,z in b]
            f=[(i,i+1,n+i+1,n+i) for i in range(n-1)]+[(i,2*n+i,2*n+i+1,i+1) for i in range(n-1)]+[(n+i,n+i+1,3*n+i+1,3*n+i) for i in range(n-1)]
            return obj('band',v,f,mat,par)
        g=s.m['grin']=empty('grin',s.head,(0,0,-.60)); band(.47*wide,.13,-.25,-.93,.13,lip,g); band(.43*wide,.09,-.20,-.955,.13,dark,g); band(.41*wide,.075,-.13,-.975,.13,teeth,g)
        for i in range(-2,3): box(.012,.02,.2,dark,g,(i*.105*wide,-.985+.45*(i*.105)**2,-.03+.75*(i*.105)**2))
        fl=s.m['flat']=empty('flat',s.head,(0,0,-.62)); band(.27,.05,-.09,-.93,-.06,lip,fl); band(.25,.0,-.025,-.95,-.06,dark,fl)
        op=s.m['open']=empty('open',s.head,(0,0,-.62)); band(.25,.12,-.24,-.93,-.02,lip,op); band(.2,.08,-.19,-.955,-.02,dark,op); band(.17,.075,.02,-.97,-.02,teeth,op)
        # facial hair + hair
        if style=='migs' and beard:
            shell([0,1,2],(0,3),.075,hr,s.head,wide,jaw); 
            for x in (-1,1): obj('jawstrap',[(.50*x,-.42,-.98),(.60*x,-.38,-.80),(.80*x,-.02,-.30),(.72*x,-.02,-.62),(.55*x,-.50,-.96),(.66*x,-.46,-.80),(.86*x,-.08,-.28),(.78*x,-.10,-.62)],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],hr,s.head)
        if style in('migs','boy') and beard:
            for x in (-1,1): obj('mus',[(.0,-1.0,-.36),(.0,-1.0,-.47),(.30*x,-.95,-.42),(.42*x,-.82,-.58),(.38*x,-.86,-.46),(0,-.86,-.36),(0,-.86,-.47),(.40*x,-.74,-.56),(.36*x,-.74,-.44)],[(0,1,2),(0,2,4),(2,3,4),(0,4,8,5),(1,6,7,3,2),(3,7,8,4)],hr,s.head,(0,-.06,0))
        top=HEAD[7:]
        if style=='migs':
            hrings=[ring([(x*1.07*wide,(y+(.10 if i==0 else 0))*1.06 if y<.2 else y*1.07) for x,y in h],[.92,1.10,1.28,1.46][i] if 0 else z+[.44,.24,.12,.12][i]) for i,(z,h) in enumerate(HEAD[7:])]; loft([ring([(x*1.07*wide,max(y,.05)*1.07) for x,y in HEAD[k][1]],HEAD[k][0]) for k in (5,6,7,8)],hr,s.head); loft(hrings,hr,s.head)
            for i in range(150):
                a=rd.uniform(0,2*math.pi); t=rd.random()**.6; z=1.50-.52*t**2.4; rr=.86*t; x=math.cos(a)*rr*.96*wide; y=math.sin(a)*rr*1.02+.02
                L=rd.uniform(.26,.40); obj('tuft',[(-.11,.10,0),(.11,.10,0),(0,.08,.12),(rd.uniform(-.07,.07),-L,-.05)],[(0,1,2),(0,1,3),(1,2,3),(2,0,3)],hr,s.head,(x,y,z),(R(38*t*max(0,-math.sin(a))+rd.uniform(-14,6)),R(48*t*math.cos(a)),R(-62*math.cos(a)*t+rd.uniform(-22,22))))
            for i in range(9):
                u=-1+i/4; obj('fringe',[(-.12,.10,.10),(.12,.10,.10),(0,-.09,.10),(rd.uniform(-.05,.05),-.05,-.24)],[(0,1,2),(0,1,3),(1,2,3),(2,0,3)],hr,s.head,(u*.66*wide,-.88+.36*u*u,1.0-.02*(i%2)),(0,0,R(-30*u)))
        elif style=='boy':
            hrings=[ring([(x*1.08*wide,(y+(.12 if i==0 else 0))*1.05) for x,y in h],z+[.46,.26,.12,.1][i]) for i,(z,h) in enumerate(HEAD[7:])]; loft(hrings,hr,s.head)
            for i in range(7):
                u=i/6; obj('pomp',[(-.13,-.1,0),(.13,-.1,0),(.13,.9,.12),(-.13,.9,.12),(-.12,-.46,.62),(.12,-.46,.62),(.13,.7,.62),(-.13,.7,.62)],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],hr,s.head,((-.66+1.32*u)*wide,-.62+.16*(2*u-1)**2,1.02+.14*math.sin(math.pi*u)),(0,R(-14+34*u),R(10-20*u)))
            loft([ring([(x*1.06*wide,max(y,.08)*1.07) for x,y in HEAD[k][1]],HEAD[k][0]) for k in (5,6,7,8)],hr,s.head)
        else:
            loft([ring([(x*1.09*wide,max(y,.0)*1.08) for x,y in HEAD[k][1]],HEAD[k][0]) for k in (5,6,7,8)],hr,s.head); hrings=[ring([(x*1.10*wide,(y+(.12 if i==0 else 0))*1.07) for x,y in h],z+[.42,.24,.12,.12][i]) for i,(z,h) in enumerate(HEAD[7:])]; loft(hrings,hr,s.head)
            if style=='mom':
                back=[ring([(x*1.12,max(y,-.1)*1.12+.05) for x,y in HEAD[i][1]],HEAD[i][0]) for i in (2,3,4,5,6,7,8)]; loft(back,hr,s.head); ball(.46,hr,s.head,(0,.35,1.72),8,6)
        # body: oversized tee as faceted loft
        n=14
        if style=='migs' or style=='mom' or style=='extra': prof=[(-.4,1.30,.86),(.5,1.34,.88),(1.3,1.36,.86),(2.05,1.42,.80),(2.62,1.30,.68),(2.92,.86,.54),(3.06,.52,.48)]
        else: prof=[(-.4,1.12,.78),(.5,1.14,.80),(1.3,1.24,.80),(2.05,1.40,.76),(2.62,1.30,.64),(2.92,.82,.52),(3.08,.46,.46)]
        tube(prof,n,sh,s.body,jit=.045,seed=seed)
        tube([(0,.52,.48),(.09,.50,.46)],14,sh,s.body,(0,0,3.02))
        if style=='boy':
            emb=paint('#cdbb93',3,.2)
            for r in range(6):
                for x in (-.32,.32): box(.17,.04,.17,emb,s.body,(x,-.80+.02*r if r<4 else -.72+.05*(r-4),.55+.36*r),(0,R(45),0))
            for x in (-1,1): obj('col',[(.02*x,-.58,2.86),(.50*x,-.36,3.10),(.62*x,-.42,2.84),(.30*x,-.74,2.62),(.04*x,-.50,2.86),(.50*x,-.26,3.08)],[(0,1,2,3),(0,3,4),(1,5,2)],sh,s.body)
        for x in (-1,1): tube([(.0,.56,.58),(-.9,.48,.5),(-1.38,.46,.46)],8,paint('#2a2830' if style!='mom' else '#4a3550',1.6,.15),s.root,(.58*x,0,-.3)); box(.62,1.1,.32,paint('#e6ddcf' if style=='migs' else '#231a18',2,.1),s.root,(.60*x,-.2,-1.72),bev=.08)
        # arms
        s.arm=[]
        for x in (-1,1):
            sho=empty('sh',s.body,(1.16*x,.0,2.56)); el=empty('el',sho,(0,0,-1.32)); ha=empty('ha',el,(0,0,-1.15))
            if style=='boy': tube([(.18,.36,.36),(-.3,.42,.42),(-1.0,.36,.36),(-1.36,.33,.33)],8,sh,sho,jit=.05,seed=4); tube([(.04,.33,.33),(-.6,.31,.31),(-1.05,.29,.29)],8,sh,el,jit=.05,seed=6)
            else: tube([(.20,.42,.44),(-.35,.52,.52),(-1.12,.58,.56)],9,sh,sho,jit=.06,seed=4); tube([(-.6,.26,.26),(-1.34,.22,.22)],7,sk,sho); tube([(.06,.22,.22),(-.4,.25,.24),(-1.1,.16,.15)],7,sk,el)
            tube([(.06,.15,.13),(-.16,.24,.13),(-.42,.25,.12)],6,skd,ha)
            for i in range(4): box(.105,.13,.36,sk,ha,((-.18+.12*i),-.02,-.56-.03*(i in(1,2))),(R(18),0,0),.8)
            box(.12,.13,.34,sk,ha,(-.25*x,-.08,-.28),(R(20),R(32*x),0),.8)
            s.arm.append((sho,el,ha))
        s.pose()
    def pose(s,yaw=0,nod=0,tilt=0,lean=0,sway=0,twist=0,up=0,dx=0,dy=0,look=(0,0),blink=.25,squint=.15,brow=(0,0),browt=0,mouth='grin',mo=1,mw=1,L=(8,0,10,0),A=(8,0,10,0),sq=0):
        s.root.location=s.base+Vector((dx,dy,up)); s.body.rotation_euler=(R(-lean)*-1,R(sway),R(twist)); s.body.scale=(1+sq*.5,1+sq*.5,1-sq)
        s.head.rotation_euler=(R(nod),R(tilt),R(yaw)); 
        for i,x in enumerate((-1,1)):
            s.pup[i].rotation_euler=(R(-look[1]),0,R(look[0]))
            s.lids[i].rotation_euler=(R(-38+100*blink),0,0) ; s.lowlid[i].rotation_euler=(R(28-60*squint),0,0)
            s.brow[i].location.z=.50+min(.12,brow[i]); s.brow[i].rotation_euler=(0,R(browt*x),0)
        for k,o in s.m.items():
            on=k==mouth
            for c in o.children: c.hide_render=not on; c.hide_viewport=not on
            o.scale=(mw,1,mo) if on else (1,1,1)
        for (sho,el,ha),a,x in zip(s.arm,(L,A),(-1,1)):
            # a=(out, forward, elbow bend, elbow in)
            sho.rotation_euler=Euler((R(-a[1]),R(-a[0]*x),0),'XYZ'); el.rotation_euler=Euler((R(-a[2]),R(a[3]*x),0),'XYZ')
            if len(a)>4: ha.rotation_euler=(R(a[4]),0,R(a[5]*x if len(a)>5 else 0))
# ---------- camera / render
def camera(loc,tgt,lens=24,roll=0,cam=None,fstop=None,focus=None):
    if cam is None:
        c=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('cam',c); bpy.context.scene.collection.objects.link(cam); bpy.context.scene.camera=cam; c.sensor_fit='VERTICAL'; c.sensor_height=36
    cam.location=loc; d=Vector(tgt)-Vector(loc); q=d.to_track_quat('-Z','Y'); cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=q@Euler((0,0,R(roll))).to_quaternion(); cam.data.lens=lens
    if fstop: cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=fstop; cam.data.dof.focus_distance=focus or d.length
    return cam
def sun(rot,e=4,col='#ffb35c',ang=2):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=srgb(col); l.angle=R(ang); o=bpy.data.objects.new('s',l); bpy.context.scene.collection.objects.link(o); o.rotation_euler=[R(x) for x in rot]; return o
def area(loc,tgt,e,col,size=3):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.color=srgb(col); l.size=size; o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def setup(w=1080,h=1920,world='#4a5a7a',ws=.5,kuwa=5,samples=24,exposure=0):
    s=bpy.context.scene; s.render.engine='BLENDER_EEVEE'; s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.fps=24
    s.eevee.taa_render_samples=samples
    try: s.eevee.use_raytracing=False; s.eevee.use_shadows=True
    except Exception: pass
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e: print(e)
    s.view_settings.exposure=exposure
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; bg=next(x for x in wd.node_tree.nodes if x.type=='BACKGROUND'); bg.inputs[0].default_value=(*srgb(world),1); bg.inputs[1].default_value=ws
    if kuwa:
        g=bpy.data.node_groups.new('comp','CompositorNodeTree'); s.compositing_node_group=g
        g.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor'); rl=g.nodes.new('CompositorNodeRLayers'); k=g.nodes.new('CompositorNodeKuwahara'); out=g.nodes.new('NodeGroupOutput')
        for i in k.inputs:
            if i.name=='Size': i.default_value=kuwa*w/1080
            if i.name=='Type': i.default_value='Anisotropic'
        g.links.new(rl.outputs['Image'],k.inputs['Image']); g.links.new(k.outputs[0],out.inputs[0])
    s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGB'
