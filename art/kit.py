"""Shared toolbox for every model in Untitled exile game."""
import bpy,math,random,sys,os
from mathutils import Vector,Matrix,Euler
R=math.radians; random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; col=sc.collection

# ---------------------------------------------------------------- materials
def mat(name,base,dark,rough=.7,metal=0,scale=6,bump=.25,dirt=.35):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']
    tc=n.new('ShaderNodeTexCoord'); no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=scale; no.inputs['Detail'].default_value=8; no.inputs['Roughness'].default_value=.65
    r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.34; r.color_ramp.elements[1].position=.62; r.color_ramp.elements[0].color=(*dark,1); r.color_ramp.elements[1].color=(*base,1)
    ao=n.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value=dirt; ao.samples=8
    ra=n.new('ShaderNodeValToRGB'); ra.color_ramp.elements[0].position=.25; ra.color_ramp.elements[1].position=.85; ra.color_ramp.elements[0].color=(.12,.09,.07,1)
    mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1
    bu=n.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=bump; bu.inputs['Distance'].default_value=.02
    l.new(tc.outputs['Object'],no.inputs['Vector']); l.new(no.outputs[0],r.inputs[0]); l.new(ao.outputs['AO'],ra.inputs[0])
    l.new(r.outputs[0],mx.inputs[6]); l.new(ra.outputs[0],mx.inputs[7]); l.new(mx.outputs[2],b.inputs['Base Color'])
    l.new(no.outputs[0],bu.inputs['Height']); l.new(bu.outputs[0],b.inputs['Normal'])
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; return m
def glow(name,c,s):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=s; return m
NAMES=['BONE','IRON','LEATHER','CLOTH','WOOD','STRING','HOLE','EYE','FEATHER','SKIN','ROBE','STEEL','BRASS','STONE','GHOST','FLAME','DIRT','MOSS','LEAF','BARK','THATCH','SAND','SNOW','ICE','OBSIDIAN','LAVA','CRYSTAL','HAY','PLASTER','TILE','PINE','DEADWOOD','MARBLE','RUST']
PAL={ # light colour, dark colour, metal, glow. The game draws with these same numbers (linear).
'BONE':((.66,.54,.36),(.20,.125,.07),0,0),'IRON':((.34,.33,.33),(.22,.085,.035),1,0),'LEATHER':((.16,.075,.035),(.055,.028,.016),0,0),'CLOTH':((.115,.118,.082),(.030,.030,.026),0,0),'WOOD':((.25,.13,.06),(.08,.04,.02),0,0),'STRING':((.65,.60,.50),(.4,.35,.27),0,0),'HOLE':((.010,.007,.006),(.004,.003,.003),0,0),'EYE':((1,.12,.015),(1,.12,.015),0,7),'FEATHER':((.45,.055,.04),(.16,.02,.02),0,0),
'SKIN':((.52,.33,.24),(.30,.16,.11),0,0),'ROBE':((.30,.035,.030),(.085,.012,.014),0,0),'STEEL':((.42,.44,.48),(.13,.135,.15),1,0),'BRASS':((.62,.42,.16),(.20,.11,.035),1,0),'STONE':((.23,.205,.175),(.095,.085,.078),0,0),'GHOST':((.25,1,.80),(.25,1,.80),0,6),'FLAME':((1,.45,.08),(1,.45,.08),0,9),'DIRT':((.095,.072,.052),(.040,.030,.022),0,0),'MOSS':((.085,.115,.045),(.030,.045,.018),0,0),'LEAF':((.065,.15,.028),(.018,.045,.010),0,0),'BARK':((.32,.24,.15),(.10,.07,.045),0,0),'THATCH':((.36,.27,.12),(.11,.075,.03),0,0),'SAND':((.50,.42,.28),(.22,.17,.10),0,0),'SNOW':((.78,.81,.86),(.42,.46,.54),0,0),'ICE':((.40,.66,.80),(.12,.26,.38),0,0),'OBSIDIAN':((.050,.045,.055),(.018,.016,.020),0,0),'LAVA':((1,.30,.035),(1,.30,.035),0,6),'CRYSTAL':((.50,.30,1),(.50,.30,1),0,5),'HAY':((.52,.40,.15),(.19,.13,.05),0,0),'PLASTER':((.50,.45,.36),(.19,.16,.12),0,0),'TILE':((.30,.10,.065),(.09,.035,.025),0,0),'PINE':((.035,.080,.045),(.010,.022,.014),0,0),'DEADWOOD':((.15,.13,.11),(.045,.040,.035),0,0),'MARBLE':((.52,.50,.46),(.22,.21,.19),0,0),'RUST':((.30,.12,.05),(.09,.04,.02),1,0)}
MATS={}
for n_,(c_,d_,m_,g_) in PAL.items(): MATS[n_]=glow(n_,c_,g_) if g_ else mat(n_,c_,d_,.42 if m_ else .75,.85*m_,scale=7,bump=.5)
globals().update(MATS)

# ---------------------------------------------------------------- building blocks
J={}; CLOTHS=[]
def joint(name,parent,loc):
    e=bpy.data.objects.new(name,None); e.empty_display_size=.06; e.empty_display_type='SPHERE'; col.objects.link(e); e.parent=J.get(parent); e.location=loc; e.rotation_mode='XYZ'; J[name]=e; return e
def put(o,name,parent,m,smooth=True,bevel=0):
    o.name=name; o.data.name=name; o.parent=J[parent]; o.data.materials.append(m)
    if smooth: o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    if bevel: b=o.modifiers.new('Bevel','BEVEL'); b.width=bevel; b.segments=3
    return o
def ball(name,parent,loc,size,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=18,radius=1); o=bpy.context.object; o.location=loc; o.scale=size; o.rotation_euler=rot; return put(o,name,parent,m)
def box(name,parent,loc,size,m,rot=(0,0,0),bevel=.015):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object
    for v in o.data.vertices: v.co=Vector((v.co.x*size[0],v.co.y*size[1],v.co.z*size[2]))
    o.location=loc; o.rotation_euler=rot; return put(o,name,parent,m,True,bevel)
def lathe(name,parent,a,b,prof,m,seg=14,flat=1):
    """a shape turned around the line a-b. prof = [(0..1 along, radius)]"""
    a,b=Vector(a),Vector(b); d=b-a; q=d.to_track_quat('Z','Y').to_matrix(); vs=[];fs=[]
    for t,r in prof:
        for i in range(seg): w=i/seg*math.tau; vs.append(a+d*t+q@Vector((math.cos(w)*r,math.sin(w)*r*flat,0)))
    for k in range(len(prof)-1):
        for i in range(seg): j=(i+1)%seg; fs.append((k*seg+i,k*seg+j,(k+1)*seg+j,(k+1)*seg+i))
    fs.append(tuple(range(seg))[::-1]); fs.append(tuple(range((len(prof)-1)*seg,len(prof)*seg)))
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs],[],fs); o=bpy.data.objects.new(name,me); col.objects.link(o); return put(o,name,parent,m)
def bone(name,parent,a,b,r=.028,k=1.75): # shaft with knuckles on both ends
    return lathe(name,parent,a,b,[(-.03,r*.5),(0,r*k*.95),(.05,r*k),(.12,r*1.25),(.25,r*.95),(.5,r*.82),(.75,r*.95),(.88,r*1.2),(.95,r*k*.95),(1,r*k*.9),(1.03,r*.5)],m=BONE)
def tube(name,parent,pts,r,m,cyc=False,taper=None):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=4; c.resolution_u=10; s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1); s.use_cyclic_u=cyc
    for i,(p,q) in enumerate(zip(s.bezier_points,pts)): p.co=q; p.handle_left_type=p.handle_right_type='AUTO'; p.radius=taper[i] if taper else 1
    o=bpy.data.objects.new(name,c); col.objects.link(o); o.parent=J[parent]; c.materials.append(m); return o
def rag(name,parent,top,width,length,m,bend=.05,seed=1,cols=12,rows=12,curve=0,flare=.25):
    """torn cloth: a hanging sheet whose lower edge is ripped"""
    rnd=random.Random(seed); cut=[length*(.55+.45*rnd.random()) for _ in range(cols+1)]; vs=[];fs=[]
    for j in range(rows+1):
        for i in range(cols+1):
            u=i/cols-.5; t=j/rows; fold=math.sin(u*19+seed)*.02*(.3+t); w=width*(1+flare*t)
            vs.append((top[0]+u*w,top[1]+curve*(u*2)**2+fold-bend*t*t,top[2]-cut[i]*t))
    for j in range(rows):
        for i in range(cols): k=j*(cols+1)+i; fs.append((k,k+1,k+cols+2,k+cols+1))
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); o=bpy.data.objects.new(name,me); col.objects.link(o); put(o,name,parent,m)
    o.shape_key_add(name='Basis')
    for nm,ph in(('Wave a',0),('Wave b',math.pi/2)):
        k=o.shape_key_add(name=nm); k.slider_min=-1
        for j in range(rows+1):
            for i in range(cols+1): t=j/rows; q=k.data[j*(cols+1)+i]; q.co.y+=.16*length*t**1.4*math.sin(t*4.2+(i/cols)*1.8+ph); q.co.x+=.04*length*t*math.sin(t*3+ph)
    CLOTHS.append(o); so=o.modifiers.new('Thick','SOLIDIFY'); so.thickness=.012; su=o.modifiers.new('Smooth','SUBSURF'); su.levels=su.render_levels=1; return o

# ---------------------------------------------------------------- posing
def rot(n,x=0,y=0,z=0): J[n].rotation_euler=(R(x),R(y),R(z))
def base(hips=.92):
    """every joint back to zero"""
    for n in J: J[n].rotation_euler=(0,0,0)
    J['Hips'].location=(0,0,hips)
def upd(): bpy.context.view_layer.update()
def ease(x): x=max(0,min(1,x)); return x*x*x*(x*(6*x-15)+10)
def seg(t,a,b): return ease((t-a)/(b-a))
def mix(a,b,u): return a+(b-a)*u
def mixv(a,b,u): return Vector(a).lerp(Vector(b),u)
def aim_joint(n,d,front):
    """turn a joint so that its bone points along d, with its front side towards front"""
    z=-d.normalized(); f=front-z*front.dot(z); y=-(f.normalized()); x=y.cross(z); m=Matrix((x,y,z)).transposed(); o=J[n]; o.rotation_euler=(o.parent.matrix_world.to_3x3().normalized().inverted()@m).to_euler('XYZ',o.rotation_euler); upd()
def reach(a,b,target,l1,l2,pole,front=None):
    """two bones that end exactly at target, bending towards pole"""
    p=J[a].matrix_world.translation.copy(); d=target-p; L=min(d.length,(l1+l2)*.998); u=d.normalized(); k=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(0,l1*l1-k*k)); q=pole-u*pole.dot(u); q.normalize(); mid=p+u*k+q*h
    aim_joint(a,mid-p,front or pole); aim_joint(b,p+u*L-mid,front or pole)
def cloth(w,amp,swing):
    for i,o in enumerate(CLOTHS): k=o.data.shape_keys.key_blocks; k['Wave a'].value=amp*math.cos(w-i*.8); k['Wave b'].value=amp*math.sin(w-i*.8)
    J['Cape top'].rotation_euler=(R(swing[0]),0,R(swing[1])); J['Cloth front'].rotation_euler=(R(swing[2]),0,0); J['Cloth back'].rotation_euler=(R(swing[3]),0,0)
def leg(q,x,y,lift,pitch,yaw=0):
    k=1 if q=='L' else -1; a=math.radians(yaw); f=Vector((math.sin(a),-math.cos(a),0)); reach('Hip.'+q,'Knee.'+q,Vector((x*k,y,.093+lift)),.43,.41,f+Vector((.12*k,0,0)),f)
    b=math.radians(pitch); aim_joint('Ankle.'+q,Vector((0,0,-1))*math.cos(b)-f*math.sin(b),f*math.cos(b)-Vector((0,0,1))*math.sin(b))
STEP=.38
# ---------------------------------------------------------------- light and camera
def light(name,kind,loc,energy,color,size=1):
    d=bpy.data.lights.new(name,kind); d.energy=energy; d.color=color
    if kind=='AREA': d.size=size
    o=bpy.data.objects.new(name,d); col.objects.link(o); o.location=loc; o.rotation_euler=(Vector((0,0,.9))-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
light('Key, candle','AREA',(-2.4,-2.2,3.6),250,(1,.74,.48),.7); light('Rim, cold','AREA',(1.9,2.6,2.6),520,(.36,.62,1),.8); light('Fill','AREA',(2.8,-2.6,1.0),14,(.75,.62,.85),2.5)
wd=bpy.data.worlds.new('World'); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(.05,.045,.06,1); wd.node_tree.nodes['Background'].inputs[1].default_value=.45
cd=bpy.data.cameras.new('Game camera'); cam=bpy.data.objects.new('Game camera',cd); col.objects.link(cam); cd.type='ORTHO'; cd.ortho_scale=3.3; el=R(38); tgt=Vector((0,0,.95)); cam.location=tgt+Vector((0,-math.cos(el),math.sin(el)))*8; cam.rotation_euler=(tgt-cam.location).to_track_quat('-Z','Y').to_euler(); sc.camera=cam
sc.view_settings.exposure=.95
sc.render.film_transparent=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
try: sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
except Exception as e: print(e)
def engine(px,samples):
    sc.render.engine='CYCLES'; c=sc.cycles; c.samples=samples; c.use_denoising=True; c.max_bounces=4; sc.render.resolution_x=sc.render.resolution_y=px

# ---------------------------------------------------------------- export for the game
def export(path,objs,bones,clips=None,quality=1.0,scale=1.4,ao_dist=.28,ao_also=()):
    """objs: the objects of this model. bones: list of joints (objects) it hangs on, [None] for a static thing.
    clips: list of (name, frames, loops, function(t 0..1)) that pose the skeleton. Writes json."""
    import numpy as np,json,base64
    from mathutils.bvhtree import BVHTree
    b64=lambda x:base64.b64encode(x.tobytes()).decode()
    for o in list(objs)+list(ao_also):
        if o.type=='CURVE': o.data.resolution_u=max(2,round(4*min(1,quality))); o.data.bevel_resolution=1
        for m in o.modifiers:
            if m.type=='SUBSURF': m.levels=m.render_levels=0
            if m.type=='BEVEL': m.segments=1
    for o in CLOTHS:
        for n in('Wave a','Wave b'): o.data.shape_keys.key_blocks[n].value=0
    upd()
    def ev(o): return bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    def dec(m,r):
        if r>=1: return m
        t=bpy.data.objects.new('tmp',m); col.objects.link(t); d=t.modifiers.new('d','DECIMATE'); d.ratio=r; upd(); q=ev(t); bpy.data.objects.remove(t); return q
    V=[];Nn=[];B=[];M=[];DA=[];DB=[];CL=[];OF=[];WP=[];I=[];cloths=[o for o in objs if o in CLOTHS]
    allc=sorted(CLOTHS,key=lambda o:o.name)
    def add(o,keep):
        bone=o.parent if o.parent in bones else None; m=ev(o); n=len(m.polygons); cl=o in CLOTHS
        r=o.get('keep',1 if cl or n<60 or o.type=='CURVE' else .16 if n>400 else .45 if n>150 else .7)
        if not cl and n>=30: r*=quality
        m=dec(m,r); m.calc_loop_triangles(); L=(bone.matrix_world.inverted()@o.matrix_world) if bone else o.matrix_world.copy(); nm=L.to_3x3().inverted().transposed(); W=o.matrix_world; wn=W.to_3x3().inverted().transposed(); d=None
        if cl:
            d=[]
            for w in('Wave a','Wave b'):
                kb=o.data.shape_keys.key_blocks[w]; kb.value=1; upd(); q=ev(o); d.append([L.to_3x3()@(a.co-b.co) for a,b in zip(q.vertices,m.vertices)]); kb.value=0
            upd()
        k0=len(WP); of=random.random()*250
        for i,v in enumerate(m.vertices):
            WP.append((W@v.co,(wn@v.normal).normalized()))
            V.append(L@v.co); Nn.append((nm@v.normal).normalized()); B.append(bones.index(bone) if bone else 0); M.append(NAMES.index(o.data.materials[0].name.split('.')[0])); DA.append(d[0][i] if cl else Vector()); DB.append(d[1][i] if cl else Vector()); CL.append(allc.index(o) if cl else 0); OF.append(of)
        T=[[k0+x for x in t.vertices] for t in m.loop_triangles]; I.extend(T); return T
    for o in objs: add(o,True)
    nv,ni=len(V),len(I)
    for o in ao_also: add(o,False)
    bvh=BVHTree.FromPolygons([p[0] for p in WP],I); ga=math.pi*(3-5**.5); rays=[]
    for i in range(40): z=1-(i+.5)/40; r=math.sqrt(1-z*z); rays.append(Vector((math.cos(i*ga)*r,math.sin(i*ga)*r,z)))
    AO=[]
    for p,n in WP[:nv]:
        q=n.to_track_quat('Z','Y').to_matrix(); s=0
        for r in rays:
            h=bvh.ray_cast(p+n*.006,q@r,ao_dist)
            if h[0] is not None: s+=(1-h[3]/ao_dist)**.6
        AO.append(max(0,1-s/40*1.35))
    v=np.array(V[:nv],np.float32); assert abs(v).max()<scale,('model bigger than scale',abs(v).max()); da=np.array(DA[:nv]);db=np.array(DB[:nv]); dm=float(max(abs(da).max(),abs(db).max(),1e-6))
    A=np.zeros(nv,dtype=[('p','<i2',3),('bone','u1'),('mat','u1'),('n','i1',3),('ao','u1'),('da','i1',3),('cl','u1'),('db','i1',3),('o','u1')])
    A['p']=v/scale*32767;A['bone']=B[:nv];A['mat']=M[:nv];A['n']=np.array(Nn[:nv])*127;A['ao']=np.array(AO)*255;A['da']=da/dm*127;A['db']=db/dm*127;A['cl']=CL[:nv];A['o']=OF[:nv]
    out={'v':b64(A),'i':b64(np.array(I[:ni],np.uint16)),'scale':scale,'wave':dm,'bones':[b.name if b else 'static' for b in bones]}; assert nv<65536
    if clips:
        rows=[];at={}
        for name,n,loop,fn in clips:
            at[name]=[len(rows),n,loop]
            for i in range(n):
                fn(i/n if loop else i/(n-1)); upd(); row=[]
                for b in bones: m=b.matrix_world; row+=[m[r][c] for r in range(3) for c in range(4)]
                w=[c.data.shape_keys.key_blocks[k].value for c in allc for k in('Wave a','Wave b')]; w+=[0]*(16-len(w)); rows.append(row+w[:16])
        out['anim']=b64(np.array(rows,np.float32)); out['clips']=at
    json.dump(out,open(path,'w')); print(path.split('/')[-1],'triangles',ni,'points',nv,'KB',os.path.getsize(path)//1024)
