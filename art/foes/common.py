# shared helpers for the foes concept pieces. exec'd after kit.py
import bmesh,json,base64,os
import numpy as np
from mathutils import Vector,Matrix
OUTD='/home/claude/v3/art/foes/'
joint('R',None,(0,0,0))
def cone(name,a,b,r,m,seg=6,mid=.45,parent='R'):
    return lathe(name,parent,a,b,[(0,r),(mid,r*.55),(1,r*.06)],m,seg)
def limb(name,a,b,r1,r2,m,seg=10,parent='R',flat=1):
    return lathe(name,parent,a,b,[(-.04,r1*.6),(0,r1),(.5,(r1+r2)*.5*1.05),(1,r2),(1.04,r2*.6)],m,seg,flat)
def lb(name,loc,size,m,rot=(0,0,0),seg=14,rings=9,parent='R'):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=rings,radius=1); o=bpy.context.object; o.location=loc; o.scale=size; o.rotation_euler=rot; o['keep']=1; return put(o,name,parent,m)
def ico(name,loc,size,m,sub=1,rot=(0,0,0),parent='R'):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=1); o=bpy.context.object; o.location=loc; o.scale=size if hasattr(size,'__len__') else (size,)*3; o.rotation_euler=rot; o['keep']=1; return put(o,name,parent,m)
def bx(name,loc,size,m,rot=(0,0,0),bevel=.01): o=box(name,'R',loc,size,m,rot,bevel); o['keep']=1; return o
def tb(name,pts,r,m,taper=None,cyc=False): return tube(name,'R',pts,r,m,cyc,taper)
def shell(name,loc,size,m,cut,thick=.012,seg=24,rings=14):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=rings,radius=1); o=bpy.context.object
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if cut(v.co)],context='VERTS'); bm.to_mesh(o.data); bm.free()
    o.location=loc; o.scale=size; put(o,name,'R',m); so=o.modifiers.new('Thick','SOLIDIFY'); so.thickness=thick/max(size); o['keep']=1; return o
def prism(name,pts,thick,m,au,av,origin,bevel=.004):
    au,av=Vector(au),Vector(av); an=au.cross(av).normalized(); O=Vector(origin); vs=[];n=len(pts)
    for s in(1,-1):
        for (u,v) in pts: vs.append(tuple(O+au*u+av*v+an*thick*.5*s))
    fs=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i)[::-1] for i in range(n)]
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); me.validate(); o=bpy.data.objects.new(name,me); col.objects.link(o); put(o,name,'R',m,False,bevel); o['keep']=1
    e=o.modifiers.new('Edges','EDGE_SPLIT'); e.split_angle=R(35); return o
def chain(name,pts,r=.008,link=.04,m=None):
    m=m or IRON; P=[Vector(p) for p in pts]; k=0
    for a,b in zip(P,P[1:]):
        d=b-a; n=max(1,int(d.length/link))
        for i in range(n):
            c=a+d*((i+.5)/n); t=d.normalized(); q=t.to_track_quat('Z','Y').to_matrix(); s=q@(Vector((1,0,0)) if k%2 else Vector((0,1,0)))
            bpy.ops.mesh.primitive_torus_add(major_segments=8,minor_segments=4,major_radius=link*.42,minor_radius=r); o=bpy.context.object
            for v in o.data.vertices: v.co.x*=1.45
            o.matrix_world=Matrix((t,s,t.cross(s))).transposed().to_4x4(); o.location=c; o['keep']=1; put(o,name,'R',m); k+=1
def rg(name,top,w,l,m,seed,rot=(0,0,0),cols=6,rows=6,flare=.25,bend=.03):
    o=rag(name,'R',(0,0,0),w,l,m,bend,seed,cols,rows,0,flare); o.location=top; o.rotation_euler=rot; return o
def skull(loc,s,eye=EYE,jaw_open=0,face=(0,-1,0),m=BONE,pre='Skull'):
    x,y,z=loc; lb(pre,(x,y+.01*s,z+.03*s),(.10*s,.12*s,.105*s),m); lb(pre+' face',(x,y-.07*s,z-.035*s),(.075*s,.06*s,.06*s),m)
    for k in(1,-1): lb('Socket',(x+.038*k*s,y-.105*s,z+.0*s),(.027*s,.02*s,.024*s),HOLE,seg=10,rings=6); lb('Eye',(x+.038*k*s,y-.12*s,z),(.012*s,.01*s,.012*s),eye,seg=8,rings=5)
    lb('Nose',(x,y-.128*s,z-.04*s),(.012*s,.01*s,.016*s),HOLE,seg=8,rings=5)
    bx(pre+' jaw',(x,y-.07*s,z-.1*s-.03*jaw_open*s),(.085*s,.09*s,.03*s),m,(R(8+20*jaw_open),0,0),.01*s)
    for i in range(6): bx('Tooth',(x-.03*s+i*.012*s,y-.118*s,z-.075*s),(.008*s,.01*s,.02*s),m,bevel=.003*s)
def ribs(c,w,d,h,n,r,m=BONE,open_front=.03):
    x,y,z=c
    for i in range(n):
        t=i/max(1,n-1); zz=z+h*.5-h*t; ww=w*(.75+.35*math.sin(math.pi*(.25+.6*t))); dd=d*(.8+.3*math.sin(math.pi*(.2+.6*t)))
        for k in(1,-1): tb('Rib',[(x,y+dd,zz),(x+ww*.8*k,y+dd*.75,zz-.01),(x+ww*k,y,zz-.03*h),(x+ww*.7*k,y-dd*.8,zz-.06*h),(x+open_front*k,y-dd,zz-.07*h)],r,m,[1.1,1.1,1,.85,.6])
    for i in range(n+2): lb('Vertebra',(x,y+d*1.02,z+h*.55-h*1.1*i/(n+1)),(r*2.3,r*2,r*1.4),m,seg=8,rings=5)
def spine_bones(a,b,n,r,m=BONE):
    a,b=Vector(a),Vector(b)
    for i in range(n): p=a.lerp(b,i/(n-1)); lb('Vertebra',tuple(p),(r,r,r*.6),m,seg=8,rings=5)
def candle(loc,h=.08,r=.018,m=None):
    x,y,z=loc; lathe('Candle','R',(x,y,z),(x,y,z+h),[(0,r),(.8,r*.95),(1,r*.7)],m or PLASTER,8)
    tb('Drip',[(x+r,y,z+h*.9),(x+r*1.15,y,z+h*.5),(x+r*1.1,y-r*.3,z+h*.2)],r*.25,PLASTER,[1,.8,.4])
    lathe('Flame','R',(x,y,z+h),(x,y,z+h+r*2.6),[(0,r*.2),(.3,r*.55),(1,0)],FLAME,6)
def bell(top,h,r,m=BRASS,crack=True,name='Bell'):
    x,y,z=top
    o=lathe(name,'R',(x,y,z),(x,y,z-h),[(0,.0),(.02,r*.35),(.12,r*.5),(.45,r*.55),(.75,r*.72),(.92,r*.98),(1,r*1.02)],m,20)
    so=o.modifiers.new('T','SOLIDIFY'); so.thickness=r*.06
    lathe(name+' lip','R',(x,y,z-h*.97),(x,y,z-h*1.02),[(0,r*1.04),(1,r*1.06)],m,20)
    lb('Clapper',(x,y,z-h*.85),(r*.16,)*3,IRON,seg=10,rings=6); tb('Clapper rod',[(x,y,z-.02),(x,y,z-h*.8)],r*.03,IRON)
    if crack: prism('Crack',[(0,0),(.25*h,-.03*h),(.4*h,.05*h),(.62*h,.0),(.85*h,.06*h),(.85*h,.075*h),(.62*h,.02*h),(.4*h,.075*h),(.25*h,0),(0,.015*h)],r*.08,HOLE,(0,0,-1),(1,0,0),(x-.02*r,y-r*.80,z-h*.18))
    lathe(name+' crown','R',(x,y,z+h*.02),(x,y,z+h*.14),[(0,r*.22),(.5,r*.26),(1,r*.12)],m,10)

# ------------------------------------------------------------ the existing ghoul, posed in its idle, for scale
def ghoul(x,y,yaw=0):
    j=json.load(open('/home/claude/v3/out/ghoul.json')); dt=[('p','<i2',3),('bone','u1'),('mat','u1'),('n','i1',3),('ao','u1'),('da','i1',3),('cl','u1'),('db','i1',3),('o','u1')]
    A=np.frombuffer(base64.b64decode(j['v']),dt); I=np.frombuffer(base64.b64decode(j['i']),np.uint16).reshape(-1,3); p=A['p']/32767*j['scale']
    an=np.frombuffer(base64.b64decode(j['anim']),np.float32).reshape(-1,len(j['bones'])*12+16); row=an[j['clips']['idle'][0]+3]; nb=len(j['bones'])
    B=row[:nb*12].reshape(nb,3,4); Q=B[A['bone']]; P=np.einsum('nij,nj->ni',Q[:,:,:3],p)+Q[:,:,3]
    me=bpy.data.meshes.new('ghoul'); me.from_pydata(P.tolist(),[],I.tolist()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    for n in NAMES: me.materials.append(MATS[n])
    me.polygons.foreach_set('material_index',A['mat'][I[:,0]].astype(int).tolist()); o=bpy.data.objects.new('ghoul ref',me); col.objects.link(o); o.location=(x,y,0); o.rotation_euler=(0,0,R(yaw)); return o

# ------------------------------------------------------------ renders
def kill_lights():
    for o in [o for o in col.objects if o.type=='LIGHT']: bpy.data.objects.remove(o)
def L(name,kind,loc,energy,color,size=1,target=(0,0,1)):
    d=bpy.data.lights.new(name,kind); d.energy=energy; d.color=color
    if kind=='AREA': d.size=size
    if kind=='POINT': d.shadow_soft_size=size
    o=bpy.data.objects.new(name,d); col.objects.link(o); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def floorp(n=30):
    me=bpy.data.meshes.new('floor'); me.from_pydata([(-n,-n,0),(n,-n,0),(n,n,0),(-n,n,0)],[],[(0,1,2,3)]); m=bpy.data.materials.new('floor'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.012,.011,.011,1); b.inputs['Roughness'].default_value=.95; me.materials.append(m); o=bpy.data.objects.new('floor',me); col.objects.link(o); return o
HAZE={'drownedbishop':(.15,.9,.6),'ossuaryengine':(.2,.85,1),'ashmother':(1,.35,.06),'bellringer':(1,.7,.25),'gravedigger':(1,.5,.15),'coffinguard':(.55,.65,.85),'wispmother':(.3,1,.6)}
def fadefloor(radius,c=(.03,.028,.026),stone=False):
    n=radius*3; me=bpy.data.meshes.new('floor'); me.from_pydata([(-n,-n,0),(n,-n,0),(n,n,0),(-n,n,0)],[],[(0,1,2,3)]); m=bpy.data.materials.new('floor'); m.use_nodes=True
    N=m.node_tree.nodes; Lk=m.node_tree.links; b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.92
    tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/radius,1/radius,1); gr=N.new('ShaderNodeTexGradient'); gr.gradient_type='SPHERICAL'
    Lk.new(tc.outputs['Object'],mp.inputs[0]); Lk.new(mp.outputs[0],gr.inputs[0])
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(.004,.0035,.004,1); mx.inputs[7].default_value=(*c,1)
    if stone:
        vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=1.4; Lk.new(tc.outputs['Object'],vo.inputs['Vector']); mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.6; mr.inputs[4].default_value=1.15; Lk.new(vo.outputs['Distance'],mr.inputs[0])
        m2=N.new('ShaderNodeMix'); m2.data_type='RGBA'; m2.blend_type='MULTIPLY'; m2.inputs[0].default_value=1; m2.inputs[6].default_value=(*c,1); Lk.new(mr.outputs[0],m2.inputs[7]); Lk.new(m2.outputs[2],mx.inputs[7])
    pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=1.3; Lk.new(gr.outputs['Fac'],pw.inputs[0]); Lk.new(pw.outputs[0],mx.inputs[0]); Lk.new(mx.outputs[2],b.inputs['Base Color'])
    if not stone:
        tr=N.new('ShaderNodeBsdfTransparent'); ms=N.new('ShaderNodeMixShader'); p2=N.new('ShaderNodeMath'); p2.operation='POWER'; p2.inputs[1].default_value=1.6; Lk.new(gr.outputs['Fac'],p2.inputs[0])
        Lk.new(p2.outputs[0],ms.inputs[0]); Lk.new(tr.outputs[0],ms.inputs[1]); Lk.new(b.outputs[0],ms.inputs[2]); Lk.new(ms.outputs[0],N['Material Output'].inputs['Surface'])
    me.materials.append(m); o=bpy.data.objects.new('floor',me); col.objects.link(o); return o
def haze(key,t,H,camdir):
    c=HAZE.get(key,(.5,.5,.5)); sz=H*3.2; me=bpy.data.meshes.new('haze'); me.from_pydata([(-sz,-sz,0),(sz,-sz,0),(sz,sz,0),(-sz,sz,0)],[],[(0,1,2,3)]); m=bpy.data.materials.new('haze'); m.use_nodes=True
    N=m.node_tree.nodes; Lk=m.node_tree.links; N.remove(N['Principled BSDF']); out=N['Material Output']
    tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/(H*1.25),1/(H*1.0),1); gr=N.new('ShaderNodeTexGradient'); gr.gradient_type='SPHERICAL'
    no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.9; no.inputs['Detail'].default_value=2
    Lk.new(tc.outputs['Object'],mp.inputs[0]); Lk.new(mp.outputs[0],gr.inputs[0]); Lk.new(tc.outputs['Object'],no.inputs['Vector'])
    pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.2; Lk.new(gr.outputs['Fac'],pw.inputs[0])
    mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; Lk.new(pw.outputs[0],mu.inputs[0]); Lk.new(no.outputs['Fac'],mu.inputs[1])
    mu2=N.new('ShaderNodeMath'); mu2.operation='MULTIPLY'; mu2.inputs[1].default_value=.22; Lk.new(mu.outputs[0],mu2.inputs[0])
    em=N.new('ShaderNodeEmission'); em.inputs['Color'].default_value=(*c,1); Lk.new(mu2.outputs[0],em.inputs['Strength'])
    tr=N.new('ShaderNodeBsdfTransparent'); ad=N.new('ShaderNodeAddShader'); Lk.new(em.outputs[0],ad.inputs[0]); Lk.new(tr.outputs[0],ad.inputs[1]); Lk.new(ad.outputs[0],out.inputs['Surface'])
    me.materials.append(m); o=bpy.data.objects.new('haze',me); col.objects.link(o)
    o.location=t-camdir*H*1.3+Vector((0,0,H*.05)); o.rotation_euler=camdir.to_track_quat('Z','Y').to_euler(); o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False; return o
def hero_shot(key,H,glows=(),yaw=-32,el=12,samples=40,warm=(1,.55,.3),cold=(.4,.62,1),px=768):
    kill_lights(); s=H/1.8; t=Vector((0,0,H*.52))
    L('Key','AREA',(-2.6*s,-2.4*s,3.2*s),70*s*s,globals().get('KEYC',(1,.78,.55)),1.2*s,t)
    L('Rim cold','AREA',(2.4*s,2.6*s,2.6*s),420*s*s,cold,.6*s,t)
    L('Rim warm','AREA',(-2.6*s,2.2*s,1.6*s),220*s*s,globals().get('WARMC',warm),.6*s,t)
    L('Fill','AREA',(2.6*s,-2.4*s,.8*s),5*s*s,(.7,.6,.85),2.5*s,t)
    for p,e,c in glows: L('Glow','POINT',p,e,c,.05)
    wd=sc.world; wd.node_tree.nodes['Background'].inputs[0].default_value=(.004,.0035,.004,1); wd.node_tree.nodes['Background'].inputs[1].default_value=1
    fl=fadefloor(H*1.1); cd.type='PERSP'; cd.lens=55; a=R(yaw); e=R(el); dist=H*2.35
    d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))); cam.location=t+d*dist; cam.rotation_euler=(t-cam.location).to_track_quat('-Z','Y').to_euler()
    hz=haze(key,t,H,d)
    engine(px,samples); sc.render.film_transparent=False; sc.render.filepath=OUTD+key+'_hero.png'; bpy.ops.render.render(write_still=True); bpy.data.objects.remove(fl); bpy.data.objects.remove(hz)
def game_shot(key,H,R_,glows=(),samples=20,px=480):
    kill_lights(); s=max(1,H/1.8); gx=R_+.55
    sun=bpy.data.lights.new('moon','SUN'); sun.energy=1.5; sun.color=(.5,.66,1); sun.angle=.05; so=bpy.data.objects.new('moon',sun); col.objects.link(so); so.rotation_euler=(R(35),0,R(30))
    L('Warm local','POINT',(-1.2*s,-1.4*s,1.6*s),90*s*s,(1,.55,.25),.3*s)
    L('Warm ghoul','POINT',(gx-.8,-1.2,1.6),40,(1,.55,.25),.3)
    for p,e,c in glows: L('Glow','POINT',p,e,c,.05)
    wd=sc.world; wd.node_tree.nodes['Background'].inputs[0].default_value=(.02,.025,.04,1); wd.node_tree.nodes['Background'].inputs[1].default_value=.6
    g=ghoul(gx,0,-20); fl=fadefloor(max(H,3)*1.6,(.075,.07,.065),True)
    cd.type='ORTHO'; w=gx+.6+R_; cd.ortho_scale=max(w+.4,H*1.6+.6); tg=Vector((gx*.5-.0,0,H*.4)); e=R(50); cam.location=tg+Vector((0,-math.cos(e),math.sin(e)))*12; cam.rotation_euler=(tg-cam.location).to_track_quat('-Z','Y').to_euler()
    engine(px,samples); sc.render.film_transparent=False; sc.render.filepath=OUTD+key+'_game.png'; bpy.ops.render.render(write_still=True); bpy.data.objects.remove(fl); bpy.data.objects.remove(g)
def finish(key,H,R_,glows=(),gglows=None,yaw=-32,el=12,samples=32):
    mode=sys.argv[2:] or ['hero','game','export']
    if 'hero' in mode: hero_shot(key,H,glows,yaw,el,samples)
    if 'game' in mode: game_shot(key,H,R_,gglows if gglows is not None else glows)
    if 'export' in mode:
        objs=[o for o in bpy.data.objects if o.type in('MESH','CURVE')]; mx=max(max(abs(c) for c in (o.matrix_world@Vector(b)))  for o in objs for b in o.bound_box)
        try: export(OUTD+key+'.json',objs,[None],None,float(os.environ.get('Q','1')),scale=mx*1.1+.1)
        except Exception as ex: print('EXPORT FAIL',ex)
