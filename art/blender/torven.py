"""Torven, hero 01 — the new, textured and smoothly skinned version (experiment).
Same joints as the old hero (art/blender/hero.py), so his poses and clips carry over; the mesh is built as
continuous surfaces (robe, sleeves, hood and mantle, head, beard, hands, feet), weighted to up to 4 joints,
UV-unwrapped into one atlas and baked: colour (with ambient occlusion), a tangent-space normal map and gloss.

python3 torven.py            build, bake, export /home/claude/v3/out/torven.json and preview renders
python3 torven.py preview    build only and render a quick look with the procedural materials (no bake)"""
import bpy,bmesh,math,random,os,sys,json,base64,io
import numpy as np
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
MODE=sys.argv[1] if len(sys.argv)>1 else 'all'
OUT='/home/claude/v3/out/'; SHOTS='/home/claude/v3/torven/'; os.makedirs(SHOTS,exist_ok=True)
R=math.radians; rng=random.Random(11)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; col=sc.collection
def upd(): bpy.context.view_layer.update()
def sm(a,b,x): t=min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t

# ================================================================ joints: the old hero's, in his rest pose
J={}
def joint(n,p,loc):
    o=bpy.data.objects.new(n,None); col.objects.link(o); o.empty_display_size=.03
    if p: o.parent=J[p]
    o.location=loc; J[n]=o; return o
joint('Root',None,(0,0,0)); joint('Hips','Root',(0,0,.92)); joint('Spine','Hips',(0,.02,.08)); joint('Chest','Spine',(0,0,.22)); joint('Neck','Chest',(0,-.02,.33)); joint('Head','Neck',(0,-.04,.1))
for s,x in(('L',1),('R',-1)):
    joint('Shoulder.'+s,'Chest',(.215*x,0,.25)); joint('Elbow.'+s,'Shoulder.'+s,(0,0,-.31)); joint('Wrist.'+s,'Elbow.'+s,(0,0,-.29))
    joint('Hip.'+s,'Hips',(.1*x,0,-.02)); joint('Knee.'+s,'Hip.'+s,(0,0,-.43)); joint('Ankle.'+s,'Knee.'+s,(0,0,-.41))
joint('Cape top','Chest',(0,.125,.3)); joint('Cloth front','Hips',(0,-.08,0)); joint('Cloth back','Hips',(0,.1,.02)); joint('Skirt.L','Hips',(.13,0,0)); joint('Skirt.R','Hips',(-.13,0,0))
upd()
BONES=['Root','Hips','Spine','Chest','Neck','Head','Shoulder.L','Elbow.L','Wrist.L','Hip.L','Knee.L','Ankle.L','Shoulder.R','Elbow.R','Wrist.R','Hip.R','Knee.R','Ankle.R','Cape top','Cloth front','Cloth back','Skirt.L','Skirt.R']
W=lambda n:J[n].matrix_world.translation.copy()
# bone segments for distance weights (from the joint towards where its child sits)
SEG={'Hips':(W('Hips'),W('Spine')),'Spine':(W('Spine'),W('Chest')),'Chest':(W('Chest'),W('Neck')),'Neck':(W('Neck'),W('Head')),'Head':(W('Head'),W('Head')+Vector((0,0,.22))),
     'Cape top':(W('Cape top'),W('Cape top')+Vector((0,.05,-.35))),'Cloth front':(W('Cloth front'),W('Cloth front')+Vector((0,-.05,-.6))),'Cloth back':(W('Cloth back'),W('Cloth back')+Vector((0,.05,-.6)))}
for s in'LR':
    SEG['Shoulder.'+s]=(W('Shoulder.'+s),W('Elbow.'+s)); SEG['Elbow.'+s]=(W('Elbow.'+s),W('Wrist.'+s)); SEG['Wrist.'+s]=(W('Wrist.'+s),W('Wrist.'+s)+Vector((0,0,-.13)))
    SEG['Hip.'+s]=(W('Hip.'+s),W('Knee.'+s)); SEG['Knee.'+s]=(W('Knee.'+s),W('Ankle.'+s)); SEG['Ankle.'+s]=(W('Ankle.'+s),W('Ankle.'+s)+Vector((0,-.13,-.05)))
    SEG['Skirt.'+s]=(W('Skirt.'+s),W('Skirt.'+s)+Vector((.06 if s=='L' else -.06,0,-.6)))
def segd(p,a,b):
    ab=b-a; t=0 if ab.length<1e-6 else max(0,min(1,(p-a).dot(ab)/ab.dot(ab))); return (a+ab*t-p).length

# ================================================================ materials (procedural; baked into the atlas later)
def node_mat(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    out=nt.nodes.new('ShaderNodeOutputMaterial'); b=nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(b.outputs[0],out.inputs[0]); return m,nt,b
def N(nt,t,**kw):
    n=nt.nodes.new(t)
    for k,v in kw.items():
        if k in n.inputs: n.inputs[k].default_value=v
        else: setattr(n,k,v)
    return n
def L(nt,a,b): nt.links.new(a,b)
def ramp(nt,stops):
    r=N(nt,'ShaderNodeValToRGB'); e=r.color_ramp.elements
    while len(e)<len(stops): e.new(0)
    for el,(p,c) in zip(e,stops): el.position=p; el.color=(*c,1)
    return r
def cloth_mat(name,light,dark,hem_dirt=True,weave=260,bump=.35):
    m,nt,b=node_mat(name); tc=N(nt,'ShaderNodeTexCoord')
    mot=N(nt,'ShaderNodeTexNoise',Scale=7.,Detail=8.,Roughness=.62); L(nt,tc.outputs['Object'],mot.inputs['Vector'])
    big=N(nt,'ShaderNodeTexNoise',Scale=1.6,Detail=3.); L(nt,tc.outputs['Object'],big.inputs['Vector'])
    cr=ramp(nt,[(.30,dark),(.70,light)]); mixv=N(nt,'ShaderNodeMath',operation='MULTIPLY_ADD',); L(nt,mot.outputs[0],mixv.inputs[0]); mixv.inputs[1].default_value=.75; L(nt,big.outputs[0],mixv.inputs[2])
    mixv2=N(nt,'ShaderNodeMath',operation='MULTIPLY'); L(nt,mixv.outputs[0],mixv2.inputs[0]); mixv2.inputs[1].default_value=.72; L(nt,mixv2.outputs[0],cr.inputs[0])
    # weave: two crossing fine bands
    w1=N(nt,'ShaderNodeTexWave',wave_type='BANDS',bands_direction='Z',Scale=weave,Distortion=1.2); w2=N(nt,'ShaderNodeTexWave',wave_type='BANDS',bands_direction='X',Scale=weave,Distortion=1.2)
    L(nt,tc.outputs['Object'],w1.inputs['Vector']); L(nt,tc.outputs['Object'],w2.inputs['Vector']); wv=N(nt,'ShaderNodeMath',operation='MAXIMUM'); L(nt,w1.outputs['Fac'],wv.inputs[0]); L(nt,w2.outputs['Fac'],wv.inputs[1])
    col_=cr.outputs[0]
    shade=N(nt,'ShaderNodeMixRGB',blend_type='MULTIPLY'); shade.inputs[0].default_value=.18; L(nt,col_,shade.inputs[1]); L(nt,wv.outputs[0],shade.inputs[2]); col_=shade.outputs[0]
    if hem_dirt:   # dust and mud climbing up from the hem
        sep=N(nt,'ShaderNodeSeparateXYZ'); L(nt,tc.outputs['Object'],sep.inputs[0]); dn=N(nt,'ShaderNodeTexNoise',Scale=9.,Detail=6.); L(nt,tc.outputs['Object'],dn.inputs['Vector'])
        hz=N(nt,'ShaderNodeMath',operation='MULTIPLY_ADD'); L(nt,dn.outputs[0],hz.inputs[0]); hz.inputs[1].default_value=.22; L(nt,sep.outputs['Z'],hz.inputs[2])
        hr=N(nt,'ShaderNodeMapRange',**{'From Min':.22,'From Max':.60,'To Min':.85,'To Max':0.}); L(nt,hz.outputs[0],hr.inputs['Value'])
        dirt=N(nt,'ShaderNodeMixRGB',blend_type='MIX'); dirt.inputs[2].default_value=(.07,.055,.04,1); L(nt,hr.outputs['Result'],dirt.inputs[0]); L(nt,col_,dirt.inputs[1]); col_=dirt.outputs[0]
    L(nt,col_,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.86
    bn=N(nt,'ShaderNodeBump',Strength=bump,Distance=.004); h=N(nt,'ShaderNodeMath',operation='MULTIPLY_ADD'); L(nt,wv.outputs[0],h.inputs[0]); h.inputs[1].default_value=.6; L(nt,mot.outputs[0],h.inputs[2])
    L(nt,h.outputs[0],bn.inputs['Height']); L(nt,bn.outputs['Normal'],b.inputs['Normal']); return m
def skin_mat():
    m,nt,b=node_mat('Skin'); tc=N(nt,'ShaderNodeTexCoord'); n1=N(nt,'ShaderNodeTexNoise',Scale=34.,Detail=10.,Roughness=.7); L(nt,tc.outputs['Object'],n1.inputs['Vector'])
    n2=N(nt,'ShaderNodeTexNoise',Scale=6.,Detail=4.); L(nt,tc.outputs['Object'],n2.inputs['Vector'])
    cr=ramp(nt,[(.25,(.16,.10,.085)),(.55,(.30,.215,.18)),(.85,(.38,.29,.25))]); L(nt,n2.outputs[0],cr.inputs[0]); L(nt,cr.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.62
    vor=N(nt,'ShaderNodeTexVoronoi',Scale=60.,feature='DISTANCE_TO_EDGE'); L(nt,tc.outputs['Object'],vor.inputs['Vector'])
    h=N(nt,'ShaderNodeMath',operation='MULTIPLY_ADD'); L(nt,n1.outputs[0],h.inputs[0]); h.inputs[1].default_value=.5; L(nt,vor.outputs['Distance'],h.inputs[2])
    bn=N(nt,'ShaderNodeBump',Strength=.28,Distance=.003); L(nt,h.outputs[0],bn.inputs['Height']); L(nt,bn.outputs['Normal'],b.inputs['Normal']); return m
def hair_mat():
    m,nt,b=node_mat('Beard'); tc=N(nt,'ShaderNodeTexCoord')
    w=N(nt,'ShaderNodeTexWave',wave_type='BANDS',bands_direction='X',Scale=95.,Distortion=9.,**{'Detail':6.,'Detail Scale':2.}); L(nt,tc.outputs['Object'],w.inputs['Vector'])
    n=N(nt,'ShaderNodeTexNoise',Scale=12.,Detail=5.); L(nt,tc.outputs['Object'],n.inputs['Vector'])
    cr=ramp(nt,[(.15,(.025,.022,.020)),(.6,(.11,.10,.092)),(.95,(.24,.22,.20))]); mx=N(nt,'ShaderNodeMath',operation='MULTIPLY_ADD'); L(nt,w.outputs['Fac'],mx.inputs[0]); mx.inputs[1].default_value=.7; L(nt,n.outputs[0],mx.inputs[2])
    mx2=N(nt,'ShaderNodeMath',operation='MULTIPLY'); L(nt,mx.outputs[0],mx2.inputs[0]); mx2.inputs[1].default_value=.66; L(nt,mx2.outputs[0],cr.inputs[0]); L(nt,cr.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.55
    bn=N(nt,'ShaderNodeBump',Strength=.9,Distance=.004); L(nt,w.outputs['Fac'],bn.inputs['Height']); L(nt,bn.outputs['Normal'],b.inputs['Normal']); return m
def rope_mat():
    m,nt,b=node_mat('Rope'); tc=N(nt,'ShaderNodeTexCoord'); w=N(nt,'ShaderNodeTexWave',wave_type='RINGS',Scale=110.,Distortion=2.); L(nt,tc.outputs['Object'],w.inputs['Vector'])
    n=N(nt,'ShaderNodeTexNoise',Scale=20.,Detail=6.); L(nt,tc.outputs['Object'],n.inputs['Vector'])
    cr=ramp(nt,[(.2,(.20,.17,.12)),(.75,(.52,.46,.35))]); mx=N(nt,'ShaderNodeMath',operation='MULTIPLY_ADD'); L(nt,w.outputs['Fac'],mx.inputs[0]); mx.inputs[1].default_value=.5; L(nt,n.outputs[0],mx.inputs[2])
    mx2=N(nt,'ShaderNodeMath',operation='MULTIPLY'); L(nt,mx.outputs[0],mx2.inputs[0]); mx2.inputs[1].default_value=.7; L(nt,mx2.outputs[0],cr.inputs[0]); L(nt,cr.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.9
    bn=N(nt,'ShaderNodeBump',Strength=.8,Distance=.006); L(nt,w.outputs['Fac'],bn.inputs['Height']); L(nt,bn.outputs['Normal'],b.inputs['Normal']); return m
def leather_mat():
    m,nt,b=node_mat('Leather'); tc=N(nt,'ShaderNodeTexCoord'); n=N(nt,'ShaderNodeTexNoise',Scale=9.,Detail=8.); L(nt,tc.outputs['Object'],n.inputs['Vector'])
    vor=N(nt,'ShaderNodeTexVoronoi',Scale=140.,feature='DISTANCE_TO_EDGE'); L(nt,tc.outputs['Object'],vor.inputs['Vector'])
    cr=ramp(nt,[(.3,(.045,.026,.016)),(.75,(.16,.085,.042))]); L(nt,n.outputs[0],cr.inputs[0]); L(nt,cr.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.6
    bn=N(nt,'ShaderNodeBump',Strength=.35,Distance=.003); L(nt,vor.outputs['Distance'],bn.inputs['Height']); L(nt,bn.outputs['Normal'],b.inputs['Normal']); return m
ROBE=cloth_mat('Robe',(.30,.035,.030),(.085,.012,.014)); MANTLE=cloth_mat('Mantle',(.26,.03,.026),(.070,.011,.012),hem_dirt=False)
WRAP=cloth_mat('Wraps',(.42,.37,.29),(.16,.13,.10),hem_dirt=False,weave=320,bump=.5); SKIN=skin_mat(); HAIR=hair_mat(); ROPE=rope_mat(); LEATHER=leather_mat()

# ================================================================ geometry helpers
PARTS=[]   # (object, weight rule)
def grid_obj(name,P,mat,cyc=True,rule=None,smooth=True,keep=None):
    """P: array [rows][cols][3]; quads between them (wrapping in cols if cyc). keep(i,j) -> False drops that quad."""
    rows,cols=P.shape[0],P.shape[1]; vs=[tuple(p) for row in P for p in row]; fs=[]
    for i in range(rows-1):
        for j in range(cols if cyc else cols-1):
            j2=(j+1)%cols
            if keep and not keep(i,j): continue
            fs.append((i*cols+j,i*cols+j2,(i+1)*cols+j2,(i+1)*cols+j))
    return mesh_obj(name,vs,fs,mat,rule,smooth)
def mesh_obj(name,vs,fs,mat,rule,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); me.validate(); me.update()
    o=bpy.data.objects.new(name,me); col.objects.link(o); me.materials.append(mat)
    for p in me.polygons: p.use_smooth=smooth
    PARTS.append((o,rule)); return o
def tube_pts(path,radii,seg=10,twist=0):
    """a tube along a polyline: returns rows (one per path point) of ring points."""
    path=[Vector(p) for p in path]; rows=[]; prev=None
    for k,p in enumerate(path):
        t=(path[min(k+1,len(path)-1)]-path[max(k-1,0)]).normalized()
        up=Vector((0,0,1)) if abs(t.z)<.9 else Vector((0,1,0)); x=t.cross(up).normalized(); y=t.cross(x)
        if prev is not None and x.dot(prev)<0: x=-x; y=-y
        prev=x; r=radii[k] if hasattr(radii,'__len__') else radii; ring=[]
        for i in range(seg):
            a=i/seg*math.tau+twist*k; rr=r(a) if callable(r) else r; ring.append(tuple(p+(x*math.cos(a)+y*math.sin(a))*rr))
        rows.append(ring)
    return np.array(rows)
def cap(o,ring_idx_first=True): pass
def noise1(x,seed=0):
    s=0; a=1; f=1
    for o in range(4): s+=a*math.sin(x*f*1.7+seed*3.1+o*1.3)*math.cos(x*f*.9+seed*.7); a*=.5; f*=2.1
    return s

# ================================================================ the robe: neck line to hem, belted at the waist
# key sections: z, half-width (x), half-depth (y), centre y
KEYS=[(1.43,.205,.125,.015),(1.36,.205,.135,.015),(1.24,.185,.140,.010),(1.10,.170,.130,.005),(1.03,.163,.123,.003),(.985,.152,.115,.0),(.94,.165,.125,.0),(.86,.190,.150,.005),(.66,.215,.180,.008),(.45,.240,.205,.012),(.12,.285,.250,.015)]
def keyat(z):
    for (z0,*a),(z1,*b) in zip(KEYS,KEYS[1:]):
        if z<=z0 and z>=z1:
            t=(z0-z)/(z0-z1); t=t*t*(3-2*t); return [lerp(u,v,t) for u,v in zip(a,b)]
    return KEYS[0][1:] if z>KEYS[0][0] else KEYS[-1][1:]
ROWS,COLS=58,96; ph=[rng.random()*math.tau for _ in range(6)]
P=np.zeros((ROWS,COLS,3))
for i in range(ROWS):
    v=i/(ROWS-1); z=lerp(1.43,.115,v**1.04)
    hx,hy,cy=keyat(z); below=sm(.985,.80,z); above=sm(1.00,1.12,z)*(1-sm(1.20,1.30,z))
    for j in range(COLS):
        th=j/COLS*math.tau; s,c=math.sin(th),-math.cos(th)    # th=0 at the front (-y)
        fold=(math.sin(7*th+ph[0])*.55+math.sin(11*th+ph[1]+z*3)*.30+math.sin(17*th+ph[2]-z*5)*.15)
        amp=.012+.10*below**1.3 if z<.985 else .010*above
        gather=1+(.04*above)                      # the robe blouses over the belt
        k=1+amp*fold
        hz=z
        if i==ROWS-1: hz=z+.022*noise1(th*3,1)+.035*max(0,c)**2      # ragged hem, a touch higher in front
        P[i,j]=(s*hx*k*gather, cy+c*hy*k*gather, hz)
robe=grid_obj('Robe',P,ROBE,rule='robe')

# ================================================================ sleeves (bell sleeves, arms hanging in the rest pose)
for s,x in(('L',1),('R',-1)):
    sh=W('Shoulder.'+s); el=W('Elbow.'+s); wr=W('Wrist.'+s)
    path=[sh+Vector((-.16*x,0,-.02)),sh+Vector((0,0,-.10)),el+Vector((0,0,.05)),el,el+Vector((0,0,-.10)),wr+Vector((0,0,.06)),wr+Vector((0,0,-.02))]
    base=[.03,.080,.072,.070,.074,.092,.112]
    rows=[]
    for k,p in enumerate(path):
        ring=[]
        for i in range(28):
            a=i/28*math.tau; fold=1+(.05+.07*(k/6))*math.sin(5*a+k*1.3+ph[3]); r=base[k]*fold
            z=p.z
            if k==len(path)-1: z=p.z-.035*max(0,math.cos(a-math.pi*.5*x))-.012*noise1(a*2,7)   # the cuff hangs lower behind the arm
            ring.append((p.x+math.cos(a)*r*1.05, p.y+math.sin(a)*r, z))
        rows.append(ring)
    grid_obj('Sleeve.'+s,np.array(rows),ROBE,rule='arm.'+s)
    # forearm and wrist under the sleeve (seen when it swings)
    grid_obj('Forearm.'+s,tube_pts([el+Vector((0,0,-.04)),wr+Vector((0,0,.03)),wr+Vector((0,0,-.03))],[.036,.028,.027],10),SKIN,rule='arm.'+s)

# ================================================================ hands: gaunt, long fingers, slightly curled (fingers point down in the rest pose)
def hand(s,x):
    wr=W('Wrist.'+s); c=wr+Vector((0,-.005,-.055))
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1);
    for v in bm.verts: v.co=Vector((v.co.x*.032,v.co.y*.072,v.co.z*.085))
    me=bpy.data.meshes.new('Palm.'+s); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new('Palm.'+s,me); col.objects.link(o); o.location=c; o.rotation_euler=(0,0,R(90)); me.materials.append(SKIN)
    md=o.modifiers.new('s','SUBSURF'); md.levels=2; PARTS.append((o,'hand.'+s))
    for k,(dy,ln) in enumerate([(-.028,.075),(-.009,.085),(.010,.080),(.027,.064)]):
        base=c+Vector((0,dy,-.075)); pts=[base,base+Vector((.003*x,-.004,-ln*.45)),base+Vector((.010*x,-.010,-ln*.80)),base+Vector((.016*x,-.018,-ln))]
        grid_obj('Finger.%s%d'%(s,k),tube_pts(pts,[.0105,.0092,.0082,.0068],8),SKIN,cyc=True,rule='hand.'+s)
    tb=c+Vector((-.012*x,-.040,-.02)); grid_obj('Thumb.'+s,tube_pts([tb,tb+Vector((-.010*x,-.022,-.035)),tb+Vector((-.004*x,-.030,-.065))],[.0125,.010,.008],8),SKIN,rule='hand.'+s)
for s,x in(('L',1),('R',-1)): hand(s,x)

# ================================================================ head: a long, gaunt face sculpted from a sphere
hc=W('Head')+Vector((0,.005,.085))
bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=28,radius=1,location=(0,0,0)); head=bpy.context.object; head.name='Head'
for v in head.data.vertices:
    p=v.co.copy(); x,y,z=p
    fwd=max(0,-y)                                   # 1 at the face
    sx=.088*(1-.18*max(0,-z)*fwd); sy=.108; sz=.122*(1+.12*max(0,-z))   # narrow, long jaw
    q=Vector((x*sx,y*sy,z*sz))
    q.y-=.016*fwd**4*math.exp(-((z+.02)/.16)**2)*math.exp(-(x/.16)**2)    # nose ridge
    q.y+=.010*math.exp(-((z-.18)/.12)**2)*fwd*math.exp(-(abs(x)-.38)**2/.02)  # eye sockets
    q.y-=.006*math.exp(-((z-.30)/.10)**2)*fwd                                  # brow ridge
    q.x*=1-.10*math.exp(-((z+.25)/.20)**2)*fwd                                 # hollow cheeks
    v.co=hc+q
head.data.materials.append(SKIN); [setattr(p,'use_smooth',True) for p in head.data.polygons]; PARTS.append((head,'head'))
for x in(1,-1):   # dark eyes in deep sockets
    bpy.ops.mesh.primitive_uv_sphere_add(segments=10,ring_count=8,radius=.012,location=tuple(hc+Vector((.032*x,-.093,.022)))); e=bpy.context.object; e.name='Eye'; e.data.materials.append(LEATHER); PARTS.append((e,'head'))
# beard: from the jaw down onto the chest, narrowing to a ragged point; and the moustache
rows=[]
for i in range(12):
    t=i/11; z=hc.z-.040-t*.21; w=.066*(1-t*.62)*(1+.12*math.sin(t*3)); d=.058*(1-t*.45); yc=hc.y-.045-t*.050+.02*t*t
    ring=[]
    for j in range(20):
        a=j/20*math.tau; r=1+.08*math.sin(6*a+t*4)+(.10*rng.random() if i==11 else 0)
        ring.append((math.sin(a)*w*r, yc-math.cos(a)*d*r, z-(.03*noise1(a*3,4) if i==11 else 0)))
    rows.append(ring)
grid_obj('Beard',np.array(rows),HAIR,rule='beard')
grid_obj('Moustache',tube_pts([hc+Vector((.045,-.088,-.036)),hc+Vector((.018,-.103,-.022)),hc+Vector((0,-.106,-.024)),hc+Vector((-.018,-.103,-.022)),hc+Vector((-.045,-.088,-.036))],[.008,.012,.010,.012,.008],8),HAIR,rule='head')

# ================================================================ hood and mantle: one surface, crown to the shoulder cape, open at the face
HK=[(0,1.925,.0,.0,.015),(.08,1.905,.105,.120,.020),(.20,1.855,.148,.168,.022),(.34,1.775,.162,.182,.020),(.48,1.665,.148,.168,.015),(.58,1.585,.135,.150,.012),(.68,1.525,.195,.180,.012),(.82,1.445,.245,.205,.014),(1.0,1.335,.272,.232,.016)]
def hkey(v):
    for a,b in zip(HK,HK[1:]):
        if a[0]<=v<=b[0]: t=(v-a[0])/(b[0]-a[0]); t=t*t*(3-2*t); return [lerp(p,q,t) for p,q in zip(a[1:],b[1:])]
    return HK[-1][1:]
HR,HC=40,72; P=np.zeros((HR,HC,3))
for i in range(HR):
    v=i/(HR-1); z,hx,hy,cy=hkey(v)
    for j in range(HC):
        th=j/HC*math.tau; s,c=math.sin(th),-math.cos(th)
        k=1+(.02+.09*sm(.6,1,v)**1.5)*math.sin(7*th+ph[4]+v*4)+.02*sm(.6,1,v)*math.sin(15*th+ph[5])
        back=max(0,-c); zz=z
        if .05<v<.45: zz-=.05*back**3*math.sin((v-.05)/.40*math.pi)       # the hood's peak sags backwards
        yy=cy+c*hy*k+.05*back**4*sm(.1,.4,v)*(1-sm(.4,.6,v))
        zz-=.07*abs(c)**1.5*sm(.62,1,v)          # the mantle rests on the shoulders and hangs lower front and back
        if i==HR-1: zz+=.018*noise1(th*4,9)
        P[i,j]=(s*hx*k,yy,zz)
OPEN=lambda i,j: not((i/(HR-1))>.13 and (i/(HR-1))<.585 and math.cos(j/HC*math.tau)>math.cos(R(52+18*math.sin((i/(HR-1)-.13)/.455*math.pi))))
hood=grid_obj('Hood',P,MANTLE,rule='hood',keep=lambda i,j:OPEN(i,j))
so=hood.modifiers.new('t','SOLIDIFY'); so.thickness=.012; so.offset=1; ss=hood.modifiers.new('s','SUBSURF'); ss.levels=1

# ================================================================ rope belt, knot and hanging cords; pouch
belt=[]
for i in range(48):
    th=i/48*math.tau; s,c=math.sin(th),-math.cos(th); belt.append((s*.162,c*.124,.985+.006*math.sin(th*2)))
o=grid_obj('Belt',tube_pts(belt+[belt[0]],.0135,8,twist=.0),ROPE,cyc=True,rule='belt')
kn=Vector((.055,-.125,.975))
bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=.021,location=tuple(kn)); k_=bpy.context.object; k_.name='Knot'; k_.scale=(1.2,.8,1); k_.data.materials.append(ROPE); PARTS.append((k_,'belt'))
for dx,ln,sd in((0,.32,1),(.03,.26,2)):
    pts=[kn+Vector((dx,-.005,-.01)),kn+Vector((dx+.01,-.020,-ln*.35)),kn+Vector((dx+.02,-.032,-ln*.7)),kn+Vector((dx+.025,-.040,-ln))]
    grid_obj('Cord',tube_pts(pts,[.010,.010,.0095,.009],8),ROPE,rule='cord')
    e=pts[-1]; grid_obj('Tassel',tube_pts([e,e+Vector((0,-.004,-.03)),e+Vector((0,-.006,-.06))],[.012,.016,.004],10),ROPE,rule='cord')
bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
for v in bm.verts: v.co=Vector((v.co.x*.075,v.co.y*.040,v.co.z*.085))
me=bpy.data.meshes.new('Pouch'); bm.to_mesh(me); bm.free(); po=bpy.data.objects.new('Pouch',me); col.objects.link(po); po.location=(.168,-.055,.905); po.rotation_euler=(0,0,R(58)); me.materials.append(LEATHER)
md=po.modifiers.new('s','SUBSURF'); md.levels=2; PARTS.append((po,'pouch'))

# ================================================================ feet: sandals and cloth wraps up the shins
for s,x in(('L',1),('R',-1)):
    an=W('Ankle.'+s); kn_=W('Knee.'+s)
    grid_obj('Shin.'+s,tube_pts([kn_+Vector((0,0,-.05)),an+Vector((0,0,.12)),an+Vector((0,0,.02))],[.045,.038,.034],12),WRAP,rule='leg.'+s)
    for k in range(5):   # wraps spiralling around the shin
        z0=an.z+.03+k*.045; pts=[]
        for i in range(13):
            a=i/12*math.tau*1.05; pts.append((an.x+math.cos(a)*.041,an.y+math.sin(a)*.041,z0+i/12*.03))
        grid_obj('Wrap',tube_pts(pts,.0085,6),WRAP,cyc=True,rule='leg.'+s)
    sole=[];
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=Vector((v.co.x*.085,v.co.y*.24,v.co.z*.022))
    me=bpy.data.meshes.new('Sole.'+s); bm.to_mesh(me); bm.free(); so_=bpy.data.objects.new('Sole.'+s,me); col.objects.link(so_); so_.location=an+Vector((0,-.055,-.05)); me.materials.append(LEATHER)
    md=so_.modifiers.new('s','SUBSURF'); md.levels=2; PARTS.append((so_,'foot.'+s))
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=Vector((v.co.x*.072,v.co.y*.20,v.co.z*.05))
    me=bpy.data.meshes.new('Foot.'+s); bm.to_mesh(me); bm.free(); fo=bpy.data.objects.new('Foot.'+s,me); col.objects.link(fo); fo.location=an+Vector((0,-.06,-.015)); me.materials.append(WRAP)
    md=fo.modifiers.new('s','SUBSURF'); md.levels=2; PARTS.append((fo,'foot.'+s))
upd()

# ================================================================ weights: up to 4 joints per point, by rule
def weights(rule,p):
    def near(names,k=4.):
        ws={n:1/(segd(p,*SEG[n])**k+1e-7) for n in names}; return ws
    if rule=='robe':
        z=p.z; th=math.atan2(p.x,-(p.y-.01)); below=sm(.99,.62,z)
        ws={}
        if z>1.0:
            ws=near(['Hips','Spine','Chest']);
            if z>1.30: ws.update({k:v*.5 for k,v in near(['Shoulder.L','Shoulder.R'],6).items()})
            t=sum(ws.values()); return {k:v/t for k,v in ws.items()}
        ang={'Cloth front':max(0,math.cos(th))**2,'Cloth back':max(0,-math.cos(th))**2,'Skirt.L':max(0,math.sin(th))**2,'Skirt.R':max(0,-math.sin(th))**2}
        t=sum(ang.values()); ws={k:v/t*below for k,v in ang.items()}; ws['Hips']=1-below; return ws
    if rule.startswith('arm.'): s=rule[-1]; return near(['Shoulder.'+s,'Elbow.'+s,'Wrist.'+s,'Chest'] if p.z>1.36 else ['Shoulder.'+s,'Elbow.'+s,'Wrist.'+s],5)
    if rule.startswith('hand.'): return {'Wrist.'+rule[-1]:1}
    if rule=='head': return {'Head':1}
    if rule=='beard': t=sm(1.62,1.50,p.z); return {'Head':1-t*.6,'Neck':t*.6}
    if rule=='hood':
        if p.z>1.60: return {'Head':1}
        if p.z>1.52: t=sm(1.60,1.52,p.z); return {'Head':1-t,'Neck':t}
        ws={k:v for k,v in near(['Chest','Shoulder.L','Shoulder.R','Neck','Cape top'],4).items()}; return ws
    if rule=='belt': return {'Hips':1}
    if rule=='cord': return {'Cloth front':1}
    if rule=='pouch': return {'Skirt.L':.7,'Hips':.3}
    if rule.startswith('leg.'): s=rule[-1]; return near(['Hip.'+s,'Knee.'+s,'Ankle.'+s],5)
    if rule.startswith('foot.'): return {'Ankle.'+rule[-1]:1}
    return {'Hips':1}
def top4(ws):
    it=sorted(ws.items(),key=lambda a:-a[1])[:4]; t=sum(v for _,v in it) or 1; return [(BONES.index(k),v/t) for k,v in it]

# ================================================================ preview with the procedural materials
def look(path,px=900,cam_list=((25,30),(160,30),(70,55)),samples=24,objs=None):
    sc.render.engine='CYCLES'; sc.cycles.samples=samples; sc.cycles.use_denoising=True; sc.render.resolution_x=px*len(cam_list); sc.render.resolution_y=px
    sc.render.film_transparent=False
    if not sc.world: wd=bpy.data.worlds.new('W'); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(.045,.04,.05,1); wd.node_tree.nodes['Background'].inputs[1].default_value=.6
    for n,(loc,e,c,sz) in {'Key':((-2.4,-2.2,3.4),260,(1,.8,.6),.8),'Rim':((1.9,2.6,2.6),220,(.45,.65,1),.8),'Fill':((2.8,-2.6,1.2),25,(.8,.7,.9),2.5)}.items():
        if n in bpy.data.objects: continue
        d=bpy.data.lights.new(n,'AREA'); d.energy=e; d.color=c; d.size=sz; o=bpy.data.objects.new(n,d); col.objects.link(o); o.location=loc; o.rotation_euler=(Vector((0,0,1))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    imgs=[]
    for k,(yaw,el) in enumerate(cam_list):
        cd=bpy.data.cameras.new('c'); cd.lens=70; cam=bpy.data.objects.new('cam',cd); col.objects.link(cam); sc.camera=cam
        d=4.2; a=R(yaw-90); e=R(el); cam.location=(math.cos(a)*math.cos(e)*d,math.sin(a)*math.cos(e)*d,1.0+math.sin(e)*d); cam.rotation_euler=(Vector((0,0,1.0))-cam.location).to_track_quat('-Z','Y').to_euler()
        sc.render.resolution_x=px; sc.render.filepath=SHOTS+'_v%d.png'%k; bpy.ops.render.render(write_still=True); imgs.append(SHOTS+'_v%d.png'%k); bpy.data.objects.remove(cam)
    from PIL import Image
    ims=[Image.open(f) for f in imgs]; m=Image.new('RGB',(px*len(ims),px)); [m.paste(im.convert('RGB'),(px*i,0)) for i,im in enumerate(ims)]; m.save(path)

if MODE=='preview':
    look(SHOTS+'preview.png',px=520,samples=16); sys.exit()

# ================================================================ bake: join, unwrap, bake colour+AO, normal, roughness into one atlas
import time; T0=time.time()
for o,rule in PARTS:   # apply modifiers, record weights as vertex groups
    bpy.context.view_layer.objects.active=o; o.select_set(True)
    for md in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
    o.select_set(False)
    mw=o.matrix_world; groups={}
    for v in o.data.vertices:
        p=mw@v.co
        for b,w in top4(weights(rule,p)):
            n=BONES[b]; g=groups.get(n) or o.vertex_groups.new(name=n); groups[n]=g; g.add([v.index],w,'REPLACE')
bpy.ops.object.select_all(action='DESELECT')
for o,_ in PARTS: o.select_set(True)
bpy.context.view_layer.objects.active=PARTS[0][0]; bpy.ops.object.join(); body=bpy.context.object; body.name='Torven'
bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
print('joined',len(body.data.vertices),'verts',len(body.data.polygons),'faces',round(time.time()-T0,1),'s')
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.quads_convert_to_tris();
bpy.ops.uv.smart_project(angle_limit=R(58),island_margin=.004,area_weight=0.0,correct_aspect=True,scale_to_bounds=False)
bpy.ops.uv.pack_islands(margin=.003)
bpy.ops.object.mode_set(mode='OBJECT')
TS=int(os.environ.get('TS','1024'))
imgs={n:bpy.data.images.new(n,TS,TS,alpha=False,float_buffer=True) for n in('col','ao','nrm','rough')}   # float images hold linear values
for m in body.data.materials:
    nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.name='BAKE'; nt.nodes.active=t
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; bk=sc.render.bake; bk.margin=6; bk.use_clear=True
def bake(kind,img,samples,**kw):
    for m in body.data.materials: m.node_tree.nodes['BAKE'].image=img; m.node_tree.nodes.active=m.node_tree.nodes['BAKE']
    sc.cycles.samples=samples; bpy.context.view_layer.objects.active=body; body.select_set(True)
    if kind=='DIFFUSE': bk.use_pass_direct=False; bk.use_pass_indirect=False; bk.use_pass_color=True
    if kind=='NORMAL': bk.normal_space='TANGENT'
    bpy.ops.object.bake(type=kind); print('baked',kind,round(time.time()-T0,1),'s')
bake('DIFFUSE',imgs['col'],1); bake('AO',imgs['ao'],int(os.environ.get('AOS','48'))); bake('NORMAL',imgs['nrm'],4); bake('ROUGHNESS',imgs['rough'],1)
def arr(img): a=np.array(img.pixels[:],dtype=np.float32).reshape(TS,TS,4); return a[::-1]   # top row first
C=arr(imgs['col']); A=arr(imgs['ao']); Nn=arr(imgs['nrm']); Rg=arr(imgs['rough'])
ao=np.clip(A[...,0],0,1)**.9*.82+.18
lin=C[...,:3]*ao[...,None]                         # colour is linear; the game's texture is read as sRGB and linearised
srgb=np.clip(lin,0,1)**(1/2.2)
from PIL import Image
alb=np.dstack([srgb,np.ones((TS,TS))]).clip(0,1); nrm=np.dstack([Nn[...,:3],1-Rg[...,0]]).clip(0,1)
def uri(a,q):
    b=io.BytesIO(); Image.fromarray((a*255+.5).astype(np.uint8),'RGBA').save(b,'WEBP',quality=q,method=6); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode(),b.tell()
Image.fromarray((alb*255).astype(np.uint8),'RGBA').save(SHOTS+'albedo.png'); Image.fromarray((nrm*255).astype(np.uint8),'RGBA').save(SHOTS+'normal.png')

# ================================================================ export: split by uv, 24-byte vertices, rest inverses
me=body.data; me.calc_loop_triangles(); uvl=me.uv_layers.active.data; gi={g.index:g.name for g in body.vertex_groups}
key={}; V=[];UV=[];NR=[];BI=[];BW=[];I=[]
me.calc_normals_split() if hasattr(me,'calc_normals_split') else None
for tri in me.loop_triangles:
    t=[]
    for li,vi in zip(tri.loops,tri.vertices):
        u=uvl[li].uv; k=(vi,round(u.x,5),round(u.y,5))
        if k not in key:
            key[k]=len(V); v=me.vertices[vi]; V.append(tuple(v.co)); UV.append((u.x,1-u.y)); NR.append(tuple(me.loops[li].normal) if hasattr(me.loops[li],'normal') else tuple(v.normal))
            gs=sorted(((BONES.index(gi[g.group]),g.weight) for g in v.groups if g.weight>0),key=lambda a:-a[1])[:4]
            while len(gs)<4: gs.append((0,0.))
            s=sum(w for _,w in gs) or 1; BI.append([b for b,_ in gs]); BW.append([w/s for _,w in gs])
        t.append(key[k])
    I.append(t)
nv=len(V); assert nv<65536,nv
SCALE=2.0; v=np.array(V,np.float32); assert abs(v).max()<SCALE
A=np.zeros(nv,dtype=[('p','<i2',3),('uv','<u2',2),('n','i1',3),('ao','u1'),('bi','u1',4),('bw','u1',4),('pad','u1',2)])
A['p']=np.round(v/SCALE*32767); A['uv']=np.round(np.clip(np.array(UV),0,1)*65535); A['n']=np.round(np.array(NR)*127); A['ao']=255; A['bi']=np.array(BI); w=np.array(BW); A['bw']=np.round(w*255)
rest=[]
for n in BONES:
    m=J[n].matrix_world.inverted(); rest+=[m[r][c] for r in range(3) for c in range(4)]
au,asz=uri(alb,88); nu,nsz=uri(nrm,92)
b64=lambda x:base64.b64encode(x.tobytes()).decode()
out={'smooth':1,'v':b64(A),'i':b64(np.array(I,np.uint16)),'scale':SCALE,'bones':BONES,'rest':b64(np.array(rest,np.float32)),'tex':{'alb':au,'nrm':nu}}
json.dump(out,open(OUT+'torven.json','w'))
print('torven.json  triangles',len(I),'points',nv,'KB',os.path.getsize(OUT+'torven.json')//1024,'(albedo',asz//1024,'KB, normal',nsz//1024,'KB)',round(time.time()-T0,1),'s')
bpy.ops.wm.save_as_mainfile(filepath=SHOTS+'torven.blend')
