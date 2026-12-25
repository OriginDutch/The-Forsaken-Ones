"""Convert a rigged hero (.glb) into the engine's weighted, textured model format (tools/skinned.py).

Reusable for future heroes: the .glb must have one skinned mesh on a skeleton with the hero's joint names
(see assets/models/hero_core.json "bones") and one action per hero clip, named <prefix><clip> (Torven_idle, ...).

What it writes (one json, embedded by tools/build.py like every model):
  v      28-byte points: position (short3), uv (ushort2), normal (byte3), ao, 4 joints (ubyte4), 4 weights (ubyte4), tangent (byte4, w = bitangent sign)
  i      triangle indices (uint16, or uint32 with "i32" when there are more than 65,535 points)
  rest   per joint the inverse bind matrix (3x4 rows), in the game's joint order
  anim   the clips baked into the hero's animation rows (per frame, per joint a 3x4 matrix, then 16 spare floats),
         same layout and frame counts as hero_core, so the existing pose code plays them unchanged
  clips  {name: [first row, frames, loops]}
  tex    albedo (sRGB, alpha = 1: not metal) and tangent-space normal map (linear, alpha = gloss), as image data URIs

Pose matrices are written as P = W(t) * W(rest)^-1 * B, with B = the joint's bind frame: its rest position, and for the
wrists a turn that maps "straight down" onto the forearm. The skin uses rest = B^-1, so the turn cancels out for the body
(plain linear blend skinning), while pieces made for the classic skeleton (weapon on Wrist.R, lantern on Wrist.L) keep
their grip in this A-pose.

usage: python3 glb2skinned.py in.glb out.json hero_core.json [--prefix Torven_] [--gloss 0.06]"""
import bpy,sys,json,math,base64,io,os
import numpy as np
from mathutils import Vector,Matrix
a=[x for x in sys.argv if not x.startswith('--')]
GLB,OUT,CORE=a[-3],a[-2],a[-1]
opt=lambda k,d:(sys.argv[sys.argv.index(k)+1] if k in sys.argv else d)
PREFIX=opt('--prefix','Torven_');GLOSS=float(opt('--gloss','0.06'))
core=json.load(open(CORE));BONES=core['bones'];CLIPS=core['clips']

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=GLB)
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'];assert len(arm)==1,'one skeleton expected';arm=arm[0]
meshes=[o for o in bpy.data.objects if o.type=='MESH' and o.vertex_groups and o.find_armature()==arm]
assert len(meshes)==1,('one skinned mesh expected',[o.name for o in meshes]);ob=meshes[0]
skipped=[o.name for o in bpy.data.objects if o.type=='MESH' and o!=ob]
missing=[b for b in BONES if b not in arm.data.bones];assert not missing,('joints missing in the glb',missing)
extra=[b.name for b in arm.data.bones if b.name not in BONES]
sc=bpy.context.scene

# ---------------------------------------------------------------- bind frames
AW=arm.matrix_world
REST={b:AW@arm.data.bones[b].matrix_local for b in BONES}
J={b:REST[b].translation.copy() for b in BONES}
DOWN=Vector((0,0,-1))
def turn(d): return DOWN.rotation_difference(d.normalized()).to_matrix().to_4x4()
BIND={b:Matrix.Translation(J[b]) for b in BONES}
for s in'LR':
    w='Wrist.'+s
    if w in J and 'Elbow.'+s in J: BIND[w]=Matrix.Translation(J[w])@turn(J[w]-J['Elbow.'+s])

# ---------------------------------------------------------------- mesh: rest positions, uv, normals, tangents, weights
for o in bpy.data.objects: o.select_set(False)
arm.data.pose_position='REST';bpy.context.view_layer.update()
me=ob.data;MW=ob.matrix_world;NW=MW.to_3x3().inverted().transposed()
uvname=me.uv_layers.active.name
import bmesh
bm=bmesh.new();bm.from_mesh(me);bmesh.ops.triangulate(bm,faces=bm.faces[:]);bm.to_mesh(me);bm.free()
me.calc_tangents(uvmap=uvname)
uvl=me.uv_layers[uvname].data
gi={g.index:g.name for g in ob.vertex_groups}
def listed(name):            # a joint outside the hero's list hands its weight to its nearest listed ancestor
    b=arm.data.bones.get(name)
    while b is not None and b.name not in BONES: b=b.parent
    return b.name if b is not None else None
GMAP={i:listed(n) for i,n in gi.items()}
folded=sorted({gi[i] for i,m in GMAP.items() if m is not None and m!=gi[i]})
def weights(v):
    acc={}
    for g in v.groups:
        m=GMAP.get(g.group)
        if g.weight>1e-4 and m is not None: acc[BONES.index(m)]=acc.get(BONES.index(m),0)+g.weight
    ws=sorted(acc.items(),key=lambda x:-x[1])[:4]
    t=sum(w for _,w in ws) or 1;ws=[(b,w/t) for b,w in ws]
    if not ws: ws=[(BONES.index('Root'),1.)]
    while len(ws)<4: ws.append((0,0.))
    return ws
WV=[weights(v) for v in me.vertices]
lost=sum(1 for v in me.vertices if len([g for g in v.groups if g.weight>1e-4])>4)
unweighted=sum(1 for v in me.vertices if not any(g.weight>1e-4 and GMAP.get(g.group) for g in v.groups))
key={};P=[];UV=[];NR=[];TG=[];BI=[];BW=[];I=[]
for poly in me.polygons:
    t=[]
    for li in poly.loop_indices:
        L=me.loops[li];vi=L.vertex_index;u=uvl[li].uv;n=(NW@L.normal).normalized();tg=(MW.to_3x3()@L.tangent).normalized();sg=L.bitangent_sign
        k=(vi,round(u.x,5),round(u.y,5),round(n.x,2),round(n.y,2),round(n.z,2),sg)
        if k not in key:
            key[k]=len(P);P.append(tuple(MW@me.vertices[vi].co));UV.append((u.x,1-u.y));NR.append(tuple(n));TG.append((tg.x,tg.y,tg.z,sg))
            BI.append([b for b,_ in WV[vi]]);BW.append([w for _,w in WV[vi]])
        t.append(key[k])
    I.append(t)
nv=len(P);p=np.array(P,np.float32);SC=float(math.ceil((abs(p).max()+.05)*4)/4)
V=np.zeros(nv,dtype=[('p','<i2',3),('uv','<u2',2),('n','i1',3),('ao','u1'),('bi','u1',4),('bw','u1',4),('t','i1',4),('pad','u1',2)])
assert V.itemsize==28
V['p']=np.round(p/SC*32767);V['uv']=np.round(np.clip(np.array(UV),0,1)*65535);nn=np.array(NR);V['n']=np.round(nn/np.linalg.norm(nn,axis=1,keepdims=True)*127);V['ao']=255
V['bi']=np.array(BI);w=np.array(BW);wq=np.round(w*255).astype(int);wq[:,0]+=255-wq.sum(1);V['bw']=wq   # weights sum to exactly 255
tg=np.array(TG);V['t'][:,:3]=np.round(tg[:,:3]*127);V['t'][:,3]=np.where(tg[:,3]<0,-127,127)
I32=nv>65535;idx=np.array(I,np.uint32 if I32 else np.uint16)

# ---------------------------------------------------------------- clips, baked into the hero's animation rows
arm.data.pose_position='POSE'
if not arm.animation_data: arm.animation_data_create()
FPS_SRC=30.;f2b=sc.render.fps/FPS_SRC                         # glTF keys at k/30 s land on Blender frames k*24/30
rows=[];at={};report={}
for name,(r0,n0,loop) in sorted(CLIPS.items(),key=lambda x:x[1][0]):
    act=bpy.data.actions.get(PREFIX+name);assert act,('clip missing',PREFIX+name)
    arm.animation_data.action=act
    if hasattr(arm.animation_data,'action_slot') and getattr(act,'slots',None): arm.animation_data.action_slot=act.slots[0]
    lo,hi=act.frame_range;n=int(round(hi/f2b))-int(round(lo/f2b))+1
    report[name]=(n,n0)
    at[name]=[len(rows),n,loop]
    for k in range(n):
        f=(int(round(lo/f2b))+k)*f2b;sc.frame_set(int(math.floor(f)),subframe=f-math.floor(f))
        row=[]
        for b in BONES:
            m=AW@arm.pose.bones[b].matrix@REST[b].inverted()@BIND[b];row+=[m[r][c] for r in range(3) for c in range(4)]
        rows.append(row+[0.]*16)
anim=np.array(rows,np.float32)
rest=[]
for b in BONES:
    m=BIND[b].inverted();rest+=[m[r][c] for r in range(3) for c in range(4)]

# ---------------------------------------------------------------- textures, embedded as they are
from PIL import Image
mats=[m for m in me.materials if m]
assert len(mats)==1,('one material expected (one albedo + one normal map)',[m.name for m in mats])
BSDF=[nd for nd in mats[0].node_tree.nodes if nd.type=='BSDF_PRINCIPLED'];assert len(BSDF)==1,'one Principled BSDF expected';BSDF=BSDF[0]
def upstream(sock,want):
    seen=set();todo=[l.from_node for l in sock.links]
    while todo:
        nd=todo.pop()
        if nd.name in seen: continue
        seen.add(nd.name)
        if want(nd): return nd
        for i in nd.inputs: todo+=[l.from_node for l in i.links]
def node_img(which):
    if which=='Base Color': nd=upstream(BSDF.inputs['Base Color'],lambda n:n.type=='TEX_IMAGE')
    else:
        nm=upstream(BSDF.inputs['Normal'],lambda n:n.type=='NORMAL_MAP');assert nm,'no normal map'
        nd=upstream(nm.inputs['Color'],lambda n:n.type=='TEX_IMAGE')
    assert nd and nd.image,('texture not found',which);return nd.image
def pixels(img):
    W_,H_=img.size;x=np.array(img.pixels[:],np.float32).reshape(H_,W_,4)[::-1].copy();return x   # byte images give their stored (sRGB) values
alb=pixels(node_img('Base Color'));alb[...,3]=1
nrm=pixels(node_img('Normal'));nrm[...,3]=1
rough=BSDF.inputs['Roughness'].default_value
NSCALE=1.
nmn=upstream(BSDF.inputs['Normal'],lambda n:n.type=='NORMAL_MAP')
if nmn: NSCALE=float(nmn.inputs['Strength'].default_value)          # glTF normalTexture.scale
def uri(x,q,lossless=False):
    b=io.BytesIO();Image.fromarray((np.clip(x,0,1)*255+.5).astype(np.uint8),'RGBA').save(b,'WEBP',quality=q,method=6,lossless=lossless,exact=True);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode(),b.tell()
au,asz=uri(alb,92);nu,nsz=uri(nrm,100,lossless=True)          # normals lossless: lossy WebP halves colour resolution
b64=lambda x:base64.b64encode(np.ascontiguousarray(x).tobytes()).decode()
out={'smooth':1,'tangents':1,'v':b64(V),'i':b64(idx),'i32':bool(I32),'scale':SC,'bones':BONES,'rest':b64(np.array(rest,np.float32)),
     'anim':b64(anim),'clips':at,'tex':{'alb':au,'nrm':nu},'nrmScale':NSCALE,'gloss':GLOSS,'src':os.path.basename(GLB)}
json.dump(out,open(OUT,'w'))
h=p[:,2].max()-p[:,2].min()
print(json.dumps({'out':OUT,'KB':os.path.getsize(OUT)//1024,'points':nv,'triangles':len(I),'i32':I32,'scale':SC,'height':round(float(h),3),
  'feet_z':round(float(p[:,2].min()),3),'albedo_KB':asz//1024,'normal_KB':nsz//1024,'clips(frames, classic frames)':report,
  'points_with_more_than_4_joints(kept the 4 largest)':lost,'points_without_listed_joint(held by Root)':unweighted,'skipped_meshes':skipped,'extra_joints':extra,'weights_folded_to_ancestor':folded,'roughness':rough,'gloss_used':GLOSS,'normal_strength':NSCALE},indent=1))
mism={c:v for c,v in report.items() if v[0]!=v[1]}
if mism: print('NOTE: clip frame counts differ from the classic hero (fine: clips play by normalised time):',mism)
