exec(open('/home/claude/art/archer.py').read())
import numpy as np,json,sys
LOW=sys.argv[-1]=='low'
from mathutils.bvhtree import BVHTree
from mathutils import noise
for o in bpy.data.objects:
    if o.type=='CURVE': o.data.resolution_u=4 if o.name.startswith(('Rib','Bow','Quiver strap','Belt')) else 2; o.data.bevel_resolution=1 if o.name!='Bow' else 2
    for m in o.modifiers:
        if m.type=='SUBSURF': m.levels=m.render_levels=0
        if m.type=='BEVEL': m.segments=1
base(); J['Root'].rotation_euler=(0,0,0)
for o in CLOTHS:
    for n in('Wave a','Wave b'): o.data.shape_keys.key_blocks[n].value=0
upd()
bones=list(J.values())+[S1,S2]; names=[b.name for b in bones]; MATS=[BONE,IRON,LEATHER,CLOTH,WOOD,STRING,HOLE,EYE,FEATHER]
KEEP={'Ball':.2}
def mesh(o):
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); m=bpy.data.meshes.new_from_object(e); return m
def decim(m,ratio):
    if ratio>=1: return m
    t=bpy.data.objects.new('tmp',m); col.objects.link(t); d=t.modifiers.new('d','DECIMATE'); d.ratio=ratio; upd(); r=mesh(t); bpy.data.objects.remove(t); return r
V=[];N_=[];C_=[];B=[];M_=[];DA=[];DB=[];I=[];parts=[];OFF=[]
for o in [o for o in bpy.data.objects if o.type in('MESH','CURVE')]:
    bone=o if o in(S1,S2) else o.parent; L=Matrix.Identity(4) if o in(S1,S2) else bone.matrix_world.inverted()@o.matrix_world
    m=mesh(o); n=len(m.polygons); cl=o in CLOTHS
    r=1 if cl or n<60 or o.type=='CURVE' else (.16 if n>400 else .45 if n>150 else .7)
    if o.name in('Skull','Hood'): r=.45
    if o.name=='Mantle': r=.5
    if LOW:
        r*=.3 if o.type!='CURVE' else .4
        if o.name.startswith(('Tooth','Feather','Nose','Skull crack','Finger','Toe','Fletching','Buckle')): r=.3 if o.name.startswith(('Finger','Toe')) else 1
        if o.name.startswith(('Tooth','Nose','Skull crack')): continue
        if cl: r=1
        if n<30: r=1
        if o.name in('Hood','Mantle'): r=.3
    m=decim(m,r); m.calc_loop_triangles(); nm=L.to_3x3().inverted().transposed(); k0=len(V); mt=MATS.index(o.data.materials[0]); d=[None,None]
    if cl:
        for j,w in enumerate(('Wave a','Wave b')):
            kb=o.data.shape_keys.key_blocks[w]; kb.value=1; upd(); q=mesh(o); d[j]=[L.to_3x3()@(a.co-b.co) for a,b in zip(q.vertices,m.vertices)]; kb.value=0
        upd()
    W=(bone.matrix_world@L) ; off=Vector((random.random(),random.random(),random.random()))*7
    for i,v in enumerate(m.vertices):
        V.append(L@v.co); N_.append((nm@v.normal).normalized()); B.append(bones.index(bone)); M_.append(mt); DA.append(d[0][i] if cl else Vector()); DB.append(d[1][i] if cl else Vector()); parts.append((W@v.co,(W.to_3x3()@v.normal).normalized())); OFF.append(off)
    for t in m.loop_triangles: I+= [k0+x for x in t.vertices]
_ab=names.index('Nocked arrow'); _t=[I[i:i+3] for i in range(0,len(I),3)]; _t.sort(key=lambda t:B[t[0]]==_ab); I=[x for t in _t for x in t]
print('verts',len(V),'tris',len(I)//3,'bones',len(bones))
# soft darkness in corners, measured by shooting rays from every point
bvh=BVHTree.FromPolygons([p[0] for p in parts],[I[i:i+3] for i in range(0,len(I),3)])
rays=[]; ga=math.pi*(3-5**.5)
for i in range(40): z=1-(i+.5)/40; r=math.sqrt(1-z*z); rays.append(Vector((math.cos(i*ga)*r,math.sin(i*ga)*r,z)))
AO=[]
for p,n in parts:
    q=n.to_track_quat('Z','Y').to_matrix(); s=0
    for r in rays:
        h=bvh.ray_cast(p+n*.006,q@r,.28)
        if h[0] is not None: s+=(1-h[3]/.28)**.6
    AO.append(max(0,1-s/40*1.35))
# animation: one 3x4 matrix per bone per frame, plus the cloth wave
def frames(kind,n,loop):
    out=[]
    for i in range(n):
        pose(kind,i/n if loop else i/(n-1),0); upd(); row=[]
        for b in bones: m=b.matrix_world; row+= [m[r][c] for r in range(3) for c in range(4)]
        k=CLOTHS[0].data.shape_keys.key_blocks; row+=[k2.data.shape_keys.key_blocks[w].value for k2 in CLOTHS for w in('Wave a','Wave b')]+[0,0]*(6-len(CLOTHS)); out.append(row)
    return out
F=frames('walk',32,True)+frames('shoot',64,False)
F=np.array(F,np.float32); print('anim',F.shape,F.nbytes)
v=np.array(V,np.float32); sc_=1.2; assert abs(v).max()<sc_,abs(v).max()
pos=(v/sc_*32767).astype(np.int16); nor=(np.array(N_)*127).astype(np.int8); da=np.array(DA);db=np.array(DB); dm=max(abs(da).max(),abs(db).max()); print('wave size',dm)
clothid=[next((i for i,o in enumerate(CLOTHS) if o.parent==bones[b]),0) for b in B]
A=np.zeros(len(V),dtype=[('p','<i2',3),('bone','u1'),('mat','u1'),('n','i1',3),('ao','u1'),('da','i1',3),('cl','u1'),('db','i1',3),('o','u1')]); print('stride',A.itemsize)
A['p']=pos;A['bone']=B;A['mat']=M_;A['n']=nor;A['ao']=(np.array(AO)*255).astype(np.uint8);A['da']=(da/dm*127).astype(np.int8);A['db']=(db/dm*127).astype(np.int8);A['cl']=clothid;A['o']=[int(q.x*36) for q in OFF]
import base64; b=lambda x:base64.b64encode(x.tobytes()).decode(); idx=np.array(I,np.uint16 if len(V)<65536 else np.uint32)
arrow=[i for i in range(0,len(I),3) if B[I[i]]==names.index('Nocked arrow')]; print('arrow tris',len(arrow),arrow==list(range(arrow[0],arrow[-1]+3,3)))
json.dump({'v':b(A),'i':b(idx),'f':b(F),'nb':len(bones),'nf':len(F),'walk':32,'shoot':64,'scale':sc_,'wave':float(dm),'arrow':[arrow[0],len(arrow)*3],'arrowBone':names.index('Nocked arrow'),'wrist':names.index('Wrist.L')},open('live/archer_low.json' if LOW else 'live/archer.json','w')); print(os.path.getsize('live/archer.json')//1024 if (os:=__import__('os')) else 0,'KB')
