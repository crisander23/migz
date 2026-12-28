# HD look: softer shadows, bounced light, skin, cloth and rounded edges. Call hd() after a scene is built and before it renders.
# Test: blender -b --factory-startup -P blender3d/realism.py -- outdir ids points w h on|off
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy
def _set(o,**k):
    for a,v in k.items():
        try: setattr(o,a,v)
        except Exception as e: print('skip',a,e)
def _inp(b,name,v):
    if name in b.inputs: b.inputs[name].default_value=v
def _grain(m,scale,strength,dist,stretch=(1,1,1),rough=0):
    """fine bump on top of the brush strokes, with a little change in shine"""
    n=m.node_tree.nodes; l=m.node_tree.links; b=next((x for x in n if x.type=='BSDF_PRINCIPLED'),None)
    if not b: return None
    tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; l.new(tc.outputs['Object'],mp.inputs[0])
    nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=scale; nz.inputs['Detail'].default_value=4; l.new(mp.outputs[0],nz.inputs['Vector'])
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=strength; bp.inputs['Distance'].default_value=dist; l.new(nz.outputs[0],bp.inputs['Height'])
    if b.inputs['Normal'].links: l.new(b.inputs['Normal'].links[0].from_socket,bp.inputs['Normal'])
    l.new(bp.outputs[0],b.inputs['Normal'])
    if rough:
        r=b.inputs['Roughness'].default_value; mr=n.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=max(.05,r-rough); mr.inputs['To Max'].default_value=min(1,r+rough); l.new(nz.outputs[0],mr.inputs['Value']); l.new(mr.outputs[0],b.inputs['Roughness'])
    return b
def _calm(m,k):
    """pull the brush-dab colour and bump towards plain, so walls stop looking like camouflage"""
    for n in m.node_tree.nodes:
        if n.type=='MAP_RANGE' and any(l.to_node.type=='HUE_SAT' for l in n.outputs[0].links):
            a,b=n.inputs['To Min'],n.inputs['To Max']; c=(a.default_value+b.default_value)/2; a.default_value=c+(a.default_value-c)*k; b.default_value=c+(b.default_value-c)*k
        if n.type=='BUMP' and not n.inputs['Normal'].links: n.inputs['Strength'].default_value*=k
def _folds():
    t=bpy.data.textures.get('folds')
    if not t: t=bpy.data.textures.new('folds','CLOUDS'); t.noise_scale=.55; t.noise_depth=2
    return t
def rim(loc,tgt,e,col):
    """narrow light from behind, aimed at the characters, so it edges them without touching the wall"""
    from mathutils import Vector
    import lib
    l=bpy.data.lights.new('rim','SPOT'); l.energy=e; l.color=lib.srgb(col); l.spot_size=1.15; l.spot_blend=.8; l.shadow_soft_size=.8; o=bpy.data.objects.new('rim',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def hd(kuwa=1.6,samples=24,world=.75,rims=True):
    if rims: rim((-5,4.6,10.5),(0,-.5,4),2600,'#ffd9a8'); rim((6,4.6,9.5),(0,-.5,4),1700,'#9cc0ea')
    s=bpy.context.scene; e=s.eevee
    _set(e,taa_render_samples=samples,use_raytracing=True,ray_tracing_method='SCREEN',use_fast_gi=True,fast_gi_method='GLOBAL_ILLUMINATION',fast_gi_distance=6,fast_gi_ray_count=2,fast_gi_step_count=8,fast_gi_resolution='2',use_shadows=True,shadow_ray_count=2,shadow_step_count=6,shadow_resolution_scale=1.0)
    _set(e.ray_tracing_options,resolution_scale='2',use_denoise=True)
    for nd in s.world.node_tree.nodes:
        if nd.type=='BACKGROUND': nd.inputs[1].default_value*=world
    for o in s.objects:
        if o.type=='LIGHT':
            d=o.data; _set(d,use_shadow_jitter=True,shadow_filter_radius=2)
            if d.type=='SUN': d.angle=max(d.angle,.12)
            elif d.type=='AREA': d.size*=1.4
    if s.compositing_node_group:
        for nd in s.compositing_node_group.nodes:
            if nd.type=='KUWAHARA':
                for i in nd.inputs:
                    if i.name=='Size': i.default_value=kuwa*s.render.resolution_x/1080
    skin=set(); cloth=set(); hair={o.data.materials[0] for o in s.objects if o.type=='MESH' and o.name.split('.')[0] in('brow','tuft','mus') and o.data.materials}
    for o in s.objects:
        if o.type=='MESH' and o.name.split('.')[0] in('head','ear') and o.data.materials: skin.add(o.data.materials[0])
    for o in s.objects:
        if o.type=='MESH' and o.parent and o.parent.name.split('.')[0] in('body','sh','el','root') and o.name.startswith('loft') and o.data.materials and o.data.materials[0] not in skin: cloth.add(o.data.materials[0])
    for m in bpy.data.materials:
        if not m.name.startswith('p#') or not m.users: continue
        if m in hair: _grain(m,18,.5,.03,(1,1,.4)); continue
        _calm(m,.55 if m in skin else .4 if m in cloth else .3)
        if m in skin:
            b=_grain(m,26,.16,.012,rough=.12); _inp(b,'Subsurface Weight',.18); _inp(b,'Subsurface Radius',(1,.35,.18)); _inp(b,'Subsurface Scale',.10); _inp(b,'Specular IOR Level',.42)
            b.inputs['Roughness'].default_value=.55
        elif m in cloth: b=_grain(m,34,.35,.015,(1,1,.35)); _inp(b,'Sheen Weight',.35); _inp(b,'Sheen Roughness',.5)
        else: b=_grain(m,9,.18,.02,rough=.15); _inp(b,'Specular IOR Level',.38)
    for o in s.objects:
        if o.type!='MESH' or not o.data.polygons or o.modifiers or (o.data.materials and o.data.materials[0].name.startswith('g')): continue
        k=o.name.split('.')[0]; dm=sorted(x for x in o.dimensions if x>.001)
        if not dm or len(o.data.polygons)>900: continue
        o.data.shade_smooth()
        par=o.parent.name.split('.')[0] if o.parent else ''
        if k=='loft' and par in('body','sh','el','root','ha','neck'):
            at=o.data.attributes.new('crease_edge','FLOAT','EDGE'); ends={tuple(sorted(ek)) for p in o.data.polygons if len(p.vertices)>4 for ek in p.edge_keys}
            for ed,x in zip(o.data.edges,at.data): x.value=.8 if tuple(sorted(ed.vertices)) in ends else 0
            sb=o.modifiers.new('sub','SUBSURF'); sb.levels=sb.render_levels=2
            if o.data.materials and o.data.materials[0] in cloth and dm[0]>.5:
                sb.render_levels=3; dp=o.modifiers.new('fold','DISPLACE'); dp.texture=_folds(); dp.texture_coords='LOCAL'; dp.strength=.08; dp.mid_level=.5
            continue
        if k in('head','ear','nose'):
            at=o.data.attributes.new('crease_edge','FLOAT','EDGE')
            for x in at.data: x.value={'head':.42,'ear':.3,'nose':.5}[k]
            sb=o.modifiers.new('sub','SUBSURF'); sb.levels=sb.render_levels=3; continue
        w={'head':.07,'nose':.045,'shell':.03}.get(k,min(.05,dm[0]*.2))
        md=o.modifiers.new('hd','BEVEL'); md.width=w; md.segments=3 if k in('head','nose') else 2; md.limit_method='ANGLE'; md.angle_limit=.14 if k in('head','nose','loft') else .5; md.harden_normals=True; md.use_clamp_overlap=True
def focus(cam,r,fstop=.22):
    from mathutils import Vector
    d=cam.data.dof; d.use_dof=True; d.aperture_fstop=fstop; d.focus_distance=(Vector(r[1])-Vector(r[0])).length-1.1
if __name__=='__main__':
    import ep3,lib
    a=sys.argv[sys.argv.index('--')+1:]; out=os.path.abspath(a[0]); os.makedirs(out,exist_ok=True); w,h=int(a[3]),int(a[4])
    for i in map(int,a[1].split(',')):
        f,t0,t1=ep3.EP[i]; lib._m.clear(); lib.reset(); lib.setup(w,h,'#8a7a78',.5,4,20); u=f(); cam=lib.camera((0,-8,4),(0,0,4),24)
        if a[5]=='on': hd()
        for j,m in enumerate(a[2].split('/')):
            t=t0+(t1-t0)*float(m); r=u(t,t); lib.camera(*r[:4],cam); a[5]=='on' and focus(cam,r); bpy.context.scene.render.filepath=f'{out}/{a[5]}{i:02d}_{j}.png'; T=time.time(); bpy.ops.render.render(write_still=True); print('FRAME',i,j,a[5],round(time.time()-T,2),flush=True)
