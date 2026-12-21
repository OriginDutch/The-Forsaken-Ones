"""Skeleton archer for Untitled exile game. Run inside Blender 5.x or with the bpy module.
Every part is a separate object hanging from joints (empties), so you can select, move or replace any of them."""
import bpy,math,random,sys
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
BONE=mat('Bone',(.60,.49,.32),(.16,.10,.055),.6,scale=7,bump=.7)
IRON=mat('Rusted iron',(.30,.29,.29),(.20,.075,.03),.42,.85,scale=7,bump=.4)
LEATHER=mat('Leather',(.13,.06,.028),(.06,.03,.018),.7,scale=10)
CLOTH=mat('Rotten cloth',(.085,.088,.062),(.022,.022,.02),.95,scale=6,bump=.9)
WOOD=mat('Bow wood',(.25,.13,.06),(.08,.04,.02),.6,scale=14)
STRING=mat('String',(.7,.65,.55),(.5,.45,.35),.8); HOLE=mat('Hollow',(.012,.008,.007),(.004,.003,.003),1,bump=0)
EYE=glow('Eye fire',(1,.12,.015),7); FEATHER=mat('Feather',(.42,.05,.035),(.16,.02,.02),.8)

# ---------------------------------------------------------------- building blocks
J={}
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
    so=o.modifiers.new('Thick','SOLIDIFY'); so.thickness=.012; su=o.modifiers.new('Smooth','SUBSURF'); su.levels=su.render_levels=1; return o

# ---------------------------------------------------------------- joints (he looks towards -Y)
joint('Root',None,(0,0,0)); joint('Hips','Root',(0,0,.92)); joint('Spine','Hips',(0,.02,.08)); joint('Chest','Spine',(0,0,.22)); joint('Neck','Chest',(0,-.02,.33)); joint('Head','Neck',(0,-.04,.1))
for s,x in(('L',1),('R',-1)):
    joint('Shoulder.'+s,'Chest',(.215*x,0,.25)); joint('Elbow.'+s,'Shoulder.'+s,(0,0,-.31)); joint('Wrist.'+s,'Elbow.'+s,(0,0,-.29))
    joint('Hip.'+s,'Hips',(.1*x,0,-.02)); joint('Knee.'+s,'Hip.'+s,(0,0,-.43)); joint('Ankle.'+s,'Knee.'+s,(0,0,-.41))

# ---------------------------------------------------------------- bones
ball('Skull','Head',(0,.015,.1),(.112,.135,.118),BONE); ball('Brow','Head',(0,-.075,.085),(.092,.055,.035),BONE); ball('Cheeks','Head',(0,-.075,.02),(.08,.058,.045),BONE)
box('Upper jaw','Head',(0,-.098,-.028),(.082,.06,.05),BONE,bevel=.02); box('Jaw','Head',(0,-.075,-.085),(.095,.105,.034),BONE,(R(12),0,0),.016)
for i in range(6): box('Tooth',  'Head',(-.032+i*.0128,-.129,-.058),(.0095,.012,.024),BONE,bevel=.004)
for x in(1,-1): ball('Socket','Head',(.041*x,-.112,.047),(.029,.03,.027),HOLE); ball('Eye','Head',(.041*x,-.136,.046),(.013,.012,.013),EYE)
tube('Skull crack','Head',[(.03,-.07,.2),(.045,-.1,.165),(.035,-.115,.14),(.055,-.11,.11)],.0035,HOLE); ball('Nose','Head',(0,-.136,.005),(.012,.014,.02),HOLE)
for i in range(3): ball('Neck bone','Neck',(0,.012,-.02+i*.042),(.036,.036,.018),BONE)
for i in range(6): ball('Spine bone','Spine',(0,.03,-.04+i*.052),(.042,.04,.021),BONE); box('Spine spike','Spine',(0,.075,-.045+i*.052),(.014,.05,.018),BONE,bevel=.005)
for i in range(6): ball('Back bone','Chest',(0,.065,.02+i*.052),(.036,.036,.02),BONE)
for i,(w,d,z) in enumerate([(.1,.1,.29),(.145,.13,.24),(.168,.145,.185),(.172,.145,.13),(.158,.135,.075),(.125,.11,.025)]):
    for x in(1,-1): tube('Rib','Chest',[(0,.075,z),(w*.75*x,.06,z-.005),(w*x,-.02,z-.025),(w*.72*x,-.02-d*.8,z-.06),(.022*x,-.03-d,z-.055 if i<5 else z-.04)] if i<4 else [(0,.075,z),(w*.75*x,.06,z-.005),(w*x,-.02,z-.025),(w*.8*x,-.02-d*.62,z-.055)],.0135,BONE,taper=[1.1,1.1,1,.9,.8][:5 if i<4 else 4])
box('Breastbone','Chest',(0,-.158,.165),(.036,.018,.21),BONE,(R(-8),0,0),.008)
for x in(1,-1): tube('Collarbone','Chest',[(.01*x,-.12,.3),(.11*x,-.085,.305),(.21*x,-.005,.275)],.0165,BONE); ball('Shoulder blade','Chest',(.105*x,.085,.19),(.065,.014,.085),BONE,(0,R(14*x),0))
ball('Pelvis','Hips',(0,.02,-.015),(.085,.06,.05),BONE)
for x in(1,-1): ball('Hip wing','Hips',(.085*x,.015,.025),(.07,.035,.065),BONE,(0,R(-25*x),0))
for s in'LR':
    bone('Upper arm','Shoulder.'+s,(0,0,0),(0,0,-.31),.026); bone('Forearm a','Elbow.'+s,(.012,0,-.01),(.014,0,-.28),.0165); bone('Forearm b','Elbow.'+s,(-.014,.006,0),(-.012,.004,-.28),.0165)
    ball('Palm','Wrist.'+s,(0,0,-.035),(.032,.017,.04),BONE)
    for i in range(4): tube('Finger','Wrist.'+s,[((i-1.5)*.016,0,-.06),((i-1.5)*.018,-.016,-.095),((i-1.5)*.017,-.044,-.098),((i-1.5)*.015,-.05,-.07)],.0075,BONE)
    bone('Thigh','Hip.'+s,(0,0,0),(0,0,-.43),.033); ball('Kneecap','Knee.'+s,(0,-.04,0),(.032,.02,.035),BONE); bone('Shin','Knee.'+s,(.01,0,-.01),(.005,0,-.41),.026); bone('Calf bone','Knee.'+s,(-.026,.014,-.03),(-.018,.01,-.39),.012)
    ball('Heel','Ankle.'+s,(0,.03,-.045),(.028,.042,.028),BONE)
    for i in range(4): tube('Toe','Ankle.'+s,[((i-1.5)*.013,0,-.03),((i-1.5)*.02,-.055,-.05),((i-1.5)*.024,-.11,-.063)],.013,BONE,taper=[1.2,1,.7])

# ---------------------------------------------------------------- gear
# hood: a shell around the skull, open at the front
bpy.ops.mesh.primitive_uv_sphere_add(segments=36,ring_count=24,radius=1); o=bpy.context.object; import bmesh
bm=bmesh.new(); bm.from_mesh(o.data)
bmesh.ops.delete(bm,geom=[v for v in bm.verts if (v.co.y<-.52 and v.co.z<.62) or v.co.z<-.93],context='VERTS')
for v in bm.verts:
    v.co=Vector((v.co.x*.15*(1+.35*max(0,-v.co.z)),v.co.y*.172+.02,v.co.z*.185+.07)); n=math.sin(v.co.x*60)*math.cos(v.co.z*45)*.005; v.co+=v.co.normalized()*n
    if v.co.y>.1 and v.co.z>.12: v.co.y+=(v.co.z-.12)*.9
bm.to_mesh(o.data); bm.free(); put(o,'Hood','Head',CLOTH); so=o.modifiers.new('Thick','SOLIDIFY'); so.thickness=.016; su=o.modifiers.new('Smooth','SUBSURF'); su.levels=su.render_levels=1
# mantle over the shoulders, with a torn edge
vs=[];fs=[];N=40;M=7;rr=random.Random(3);tear=[.45+.95*rr.random() for _ in range(N)]
for j in range(M+1):
    t=j/M
    for i in range(N): w=i/N*math.tau; rx=.1+.185*t**.72; ry=.1+.115*t**.75; vs.append((math.cos(w)*rx*(1+.04*math.sin(w*9)*t),math.sin(w)*ry*(1+.06*math.sin(w*7)*t)+.0,.375-.015*t-(.21*tear[i])*t**2.1))
for j in range(M):
    for i in range(N): k=(i+1)%N; fs.append((j*N+i,j*N+k,(j+1)*N+k,(j+1)*N+i))
me=bpy.data.meshes.new('Mantle'); me.from_pydata(vs,[],fs); o=bpy.data.objects.new('Mantle',me); col.objects.link(o); put(o,'Mantle','Chest',CLOTH); so=o.modifiers.new('Thick','SOLIDIFY'); so.thickness=.014; su=o.modifiers.new('Smooth','SUBSURF'); su.levels=su.render_levels=1
rag('Cape','Chest',(0,.125,.3),.3,.74,CLOTH,-.13,5,16,14,-.03,.5)
rag('Loincloth front','Hips',(0,-.08,.0),.16,.44,CLOTH,.02,2); rag('Loincloth back','Hips',(0,.1,.02),.19,.46,CLOTH,-.03,9)
tube('Belt','Hips',[(0,-.075,.0),(.1,-.045,.02),(.125,.03,.03),(0,.085,.02),(-.125,.03,.03),(-.1,-.045,.02)],.022,LEATHER,True); box('Buckle','Hips',(0,-.1,.0),(.06,.018,.055),IRON,bevel=.01)
# iron on the bow arm
for i in range(3): ball('Shoulder plate','Shoulder.L',(.022+i*.012,0,.035-i*.05),(.088-i*.008,.092-i*.008,.05),IRON,(0,R(18+i*9),0))
lathe('Bracer','Elbow.L',(0,0,-.07),(0,0,-.25),[(0,.047),(.05,.05),(.5,.044),(.95,.04),(1,.037)],IRON,18); lathe('Wrap','Elbow.R',(0,0,-.12),(0,0,-.25),[(0,.034),(.2,.037),(.4,.034),(.6,.037),(.8,.033),(1,.03)],LEATHER,16)
for s in'LR': lathe('Boot strap','Knee.'+s,(0,0,-.22),(0,0,-.36),[(0,.046),(.3,.05),(.6,.046),(1,.04)],LEATHER,16)
tube('Quiver strap','Chest',[(.17,-.07,.29),(.05,-.19,.16),(-.12,-.14,.02),(-.16,.06,.0),(0,.14,.13),(.17,.07,.28)],.013,LEATHER,True)
joint('Quiver','Chest',(-.07,.185,.11)); J['Quiver'].rotation_euler=(R(-8),R(-28),0)
lathe('Quiver tube','Quiver',(0,0,-.22),(0,0,.2),[(0,.04),(.04,.05),(.5,.054),(.96,.06),(1,.063)],LEATHER,18)
for i in range(6):
    w=i/6*math.tau; x,y=math.cos(w)*.03,math.sin(w)*.03; h=.3+.03*math.sin(i*2.3); lathe('Arrow','Quiver',(x,y,.05),(x*1.3,y*1.3,h),[(0,.006),(1,.006)],WOOD,8)
    for k in range(3): box('Feather','Quiver',(x*1.28+math.cos(k*2.09)*.013,y*1.28+math.sin(k*2.09)*.013,h-.035),(.026,.003,.065),FEATHER if i%2 else STRING,(0,0,k*2.09),.001)
# bow: long axis = X of the hand, belly away from the arm
H=.52; bow=tube('Bow','Wrist.L',[(H,0,.075),(H*.93,0,.03),(H*.6,0,-.075),(H*.22,0,-.07),(0,0,-.05),(-H*.22,0,-.07),(-H*.6,0,-.075),(-H*.93,0,.03),(-H,0,.075)],.017,WOOD,taper=[.4,.6,.95,1.15,1.35,1.15,.95,.6,.4])
for x in(1,-1): lathe('Bow iron','Wrist.L',(x*H*.55,0,-.075),(x*H*.67,0,-.067),[(0,.02),(.5,.023),(1,.02)],IRON,12)
lathe('Grip','Wrist.L',(-.06,0,-.052),(.06,0,-.052),[(0,.025),(.5,.028),(1,.025)],LEATHER,12)
S1=lathe('String up','Root',(0,0,0),(0,0,1),[(0,.0042),(1,.0042)],STRING,6); S2=lathe('String down','Root',(0,0,0),(0,0,1),[(0,.0042),(1,.0042)],STRING,6)
A_=joint('Nocked arrow','Root',(0,0,0)); lathe('Shaft','Nocked arrow',(0,0,0),(0,0,.9),[(0,.0075),(1,.0075)],WOOD,8); lathe('Arrowhead','Nocked arrow',(0,0,.88),(0,0,.99),[(0,.008),(.15,.026),(1,.001)],IRON,4)
for k in range(3): box('Fletching','Nocked arrow',(math.cos(k*2.09)*.018,math.sin(k*2.09)*.018,.06),(.032,.003,.09),FEATHER,(0,0,k*2.09),.001)

# ---------------------------------------------------------------- poses
def rot(n,x=0,y=0,z=0): J[n].rotation_euler=(R(x),R(y),R(z))
def base():
    for n in J:
        if n not in('Root','Quiver','Nocked arrow'): J[n].rotation_euler=(0,0,0)
    J['Hips'].location=(0,0,.92)
def walk(t):
    base(); w=t*math.tau; s=math.sin(w); c=math.cos(w)
    J['Hips'].location=(.018*c,0,.885+.026*math.cos(2*w)); rot('Hips',6,3*c,9*s); rot('Spine',8,0,-7*s); rot('Chest',13,0,-9*s); rot('Neck',-10,0,4*s); rot('Head',-15+3*math.cos(2*w),4*c,3*s)
    for q,k in(('L',1),('R',-1)):
        a=k*s; b=k*c; rot('Hip.'+q,-12-30*a,0,0); rot('Knee.'+q,16+42*max(0,b),0,0); rot('Ankle.'+q,-4-10*a,0,0)
    rot('Shoulder.L',-14+20*s,-16,-8); rot('Elbow.L',-34,0,0); rot('Wrist.L',-20,0,68)
    rot('Shoulder.R',2-26*s,15,6); rot('Elbow.R',-42-8*s,0,0); return 0
def shoot(t):
    """0 raise, .25 draw, .7 hold, .8 loose, 1 recover"""
    base(); up=min(1,t/.25); up=up*up*(3-2*up); dr=max(0,min(1,(t-.2)/.4)); dr=dr*dr*(3-2*dr); loose=t>.78; kick=max(0,1-(t-.78)/.22) if loose else 0
    mixd=lambda a,b:a+(b-a)*up
    J['Hips'].location=(0,0,.86); rot('Hips',3,0,mixd(0,-28)); rot('Spine',3,0,mixd(0,-18)); rot('Chest',mixd(8,2)-3*kick,0,mixd(0,-26)); rot('Neck',-4,0,mixd(0,32)); rot('Head',-5,mixd(0,8),mixd(0,36))
    rot('Hip.L',-24,-12,12); rot('Knee.L',24); rot('Ankle.L',-3); rot('Hip.R',17,14,-20); rot('Knee.R',17); rot('Ankle.R',-20)
    rot('Shoulder.L',mixd(-14,0),mixd(-16,-88)+4*kick,mixd(0,-14)); rot('Elbow.L',mixd(-30,-5)); rot('Wrist.L',0,0,mixd(60,0))
    rot('Shoulder.R',mixd(0,-35)+26*dr*up,mixd(12,78)+18*dr+10*kick,0); rot('Elbow.R',mixd(-30,-100)-42*dr*(1-.25*kick)); return 0 if loose else dr
def between(o,a,b):
    d=b-a; o.parent=None; o.location=a; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); o.scale=(1,1,d.length)
def string(draw,show):
    bpy.context.view_layer.update(); W=J['Wrist.L'].matrix_world; a,b=W@Vector((H,0,.075)),W@Vector((-H,0,.075)); rest=W@Vector((0,0,.075)); hand=J['Wrist.R'].matrix_world@Vector((0,-.03,-.085)); n=rest.lerp(hand,draw) if draw>.02 else rest
    between(S1,a,n); between(S2,b,n); grip=W@Vector((0,0,-.05)); A_.parent=None; A_.location=n; A_.rotation_mode='QUATERNION'; A_.rotation_quaternion=(grip-n).to_track_quat('Z','Y'); A_.scale=(1,1,1) if show else (.0001,)*3

# ---------------------------------------------------------------- light and camera
def light(name,kind,loc,energy,color,size=1):
    d=bpy.data.lights.new(name,kind); d.energy=energy; d.color=color
    if kind=='AREA': d.size=size
    o=bpy.data.objects.new(name,d); col.objects.link(o); o.location=loc; o.rotation_euler=(Vector((0,0,.9))-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
light('Key, candle','AREA',(-2.4,-2.2,3.6),250,(1,.74,.48),.7); light('Rim, cold','AREA',(1.9,2.6,2.6),520,(.36,.62,1),.8); light('Fill','AREA',(2.8,-2.6,1.0),14,(.75,.62,.85),2.5)
wd=bpy.data.worlds.new('World'); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(.05,.045,.06,1); wd.node_tree.nodes['Background'].inputs[1].default_value=.45
cd=bpy.data.cameras.new('Game camera'); cam=bpy.data.objects.new('Game camera',cd); col.objects.link(cam); cd.type='ORTHO'; cd.ortho_scale=3.3; el=R(38); tgt=Vector((0,0,.95)); cam.location=tgt+Vector((0,-math.cos(el),math.sin(el)))*8; cam.rotation_euler=(tgt-cam.location).to_track_quat('-Z','Y').to_euler(); sc.camera=cam
sc.view_settings.exposure=.95 # monsters must stand out from a dark floor
sc.render.film_transparent=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
try: sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
except Exception as e: print(e)
def engine(px,samples):
    sc.render.engine='CYCLES'; c=sc.cycles; c.samples=samples; c.use_denoising=True; c.max_bounces=4; sc.render.resolution_x=sc.render.resolution_y=px
def shot(path,kind,t,deg):
    J['Root'].rotation_euler=(0,0,R(deg)); d=(walk if kind=='walk' else shoot)(t); string(d,kind=='shoot' and .15<t<=.78); sc.render.filepath=path; bpy.ops.render.render(write_still=True)
