"""Reconstruct an editable Blender rig directly from the final packed game data.
Includes the original sampled animation and wave curves; this is a review/edit
rig, not a replacement for the game's custom JSON export source."""
from cloth_test import *
import bpy, math
from mathutils import Matrix,Vector
kit=ROOT/'kit.py'
if not kit.exists():kit=ROOT.parent/'torven_prototype/kit.py'
exec(compile(kit.read_text(),'kit.py','exec'))
core,_,_=read('hero_core')
anim,w=get_anim(core)
names=core['bones']
parents=[None,'Root','Hips','Spine','Chest','Neck','Chest','Shoulder.L','Elbow.L','Hips','Hip.L','Knee.L','Chest','Shoulder.R','Elbow.R','Hips','Hip.R','Knee.R','Chest','Hips','Hips','Hips','Hips']
translations=[(0,0,0),(0,0,.92),(0,.02,.08),(0,0,.22),(0,-.02,.33),(0,-.04,.1),(.215,0,.25),(0,0,-.31),(0,0,-.29),(.1,0,-.02),(0,0,-.43),(0,0,-.41),(-.215,0,.25),(0,0,-.31),(0,0,-.29),(-.1,0,-.02),(0,0,-.43),(0,0,-.41),(0,.125,.3),(0,-.08,0),(0,.1,.02),(.13,0,0),(-.13,0,0)]
rest_positions={}
for name,parent,t in zip(names,parents,translations): rest_positions[name]=Vector(t)+(rest_positions[parent] if parent else Vector())
arm=bpy.data.armatures.new('Torven game joints'); rig=bpy.data.objects.new('Torven review rig',arm);col.objects.link(rig)
bpy.context.view_layer.objects.active=rig; rig.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
for name,parent in zip(names,parents):
    b=arm.edit_bones.new(name);b.head=rest_positions[name];b.tail=b.head+Vector((0,.065,0))
    if parent: b.parent=arm.edit_bones[parent]
bpy.ops.object.mode_set(mode='OBJECT');rig.show_in_front=True;arm.display_type='STICK'
records=[]
for slot in ['hero_core','robe_chest','robe_head','robe_belt','robe_gloves','robe_boots']:
    m,a,f=read(slot,OUT if slot=='robe_chest' else BASE)
    p=a['p'].astype(float)*m['scale']/32767+np.array([rest_positions[names[i]] for i in a['bone']])
    me=bpy.data.meshes.new(slot);me.from_pydata(p.tolist(),[],f.tolist());me.update()
    for key in NAMES: me.materials.append(MATS[key])
    for poly,mi in zip(me.polygons,a['mat'][f[:,0]]):poly.material_index=int(mi);poly.use_smooth=True
    me.normals_split_custom_set_from_vertices((a['n'].astype(float)/127).tolist())
    ob=bpy.data.objects.new(slot,me);col.objects.link(ob)
    for i in np.unique(a['bone']):
        group=ob.vertex_groups.new(name=names[i]); group.add(np.where(a['bone']==i)[0].tolist(),1.,'REPLACE')
    mod=ob.modifiers.new('Packed game joint skinning','ARMATURE');mod.object=rig
    ob.parent=rig
    channels=[]
    for attr,offset in [('da',0),('db',1)]:
        delta=a[attr].astype(float)*m['wave']/127
        for c in np.unique(a['cl']):
            indices=np.where((a['cl']==c)&np.any(delta!=0,axis=1))[0]
            if not len(indices):continue
            if not ob.data.shape_keys:ob.shape_key_add(name='Basis')
            key=ob.shape_key_add(name=f'Wave_{2*c+offset:02d}');key.slider_min=-10;key.slider_max=10
            for i in indices:key.data[i].co=Vector(p[i]+delta[i])
            channels.append((key,2*int(c)+offset))
    records.append((ob,m,a,channels))
# Build pose keyframes for each exact game frame in order; one timeline marker per clip.
for fr,(ma,wa) in enumerate(zip(anim,w),1):
    mtx=[Matrix([list(row) for row in b]+[[0,0,0,1]]) for b in ma]
    for i,(name,parent) in enumerate(zip(names,parents)):
        pb=rig.pose.bones[name]
        r=arm.bones[name].matrix_local
        if parent:
            pr=arm.bones[parent].matrix_local
            local_rest=pr.inverted()@r
            basis=local_rest.inverted()@mtx[names.index(parent)].inverted()@mtx[i]
        else:basis=r.inverted()@mtx[i]
        pb.rotation_mode='QUATERNION';pb.matrix_basis=basis
        pb.keyframe_insert('location',frame=fr,group=name);pb.keyframe_insert('rotation_quaternion',frame=fr,group=name);pb.keyframe_insert('scale',frame=fr,group=name)
    for ob,m,a,channels in records:
        for key,c in channels:key.value=float(wa[c]);key.keyframe_insert('value',frame=fr)
for name,(start,n,loop) in core['clips'].items():sc.timeline_markers.new(name,frame=start+1)
sc.frame_start=1;sc.frame_end=len(anim);sc.render.fps=30
# Validate evaluated vertex positions against actual JSON pose reconstruction.
worst=0.
for f in [0,32,41,54,126,180]:
    sc.frame_set(f+1);bpy.context.view_layer.update()
    for ob,m,a,channels in records:
        ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); mesh=ev.to_mesh()
        v=np.array([p.co for p in mesh.vertices]); ev.to_mesh_clear()
        target=calc(m,a,anim[f],w[f]);err=float(np.max(np.linalg.norm(v-target,axis=1)))
        worst=max(worst,err)
assert worst<.0005,worst
# Save at an actual running pose, with the rig available to edit.
sc.frame_set(55);bpy.context.view_layer.update()
for o in bpy.data.objects:
    if o.type=='LIGHT':o.data.energy*=.36;o.data.color=(1,.91,.81) if 'Key' in o.name else (.80,.86,1)
light('Soft front fill','AREA',(0,-3.0,2.1),65,(1,.94,.88),2.3)
sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.24,.24,.24,1);sc.world.node_tree.nodes['Background'].inputs[1].default_value=.6
sc.view_settings.exposure=.5
sc.render.film_transparent=False
a,e=math.radians(32),math.radians(35);t=Vector((0,0,.92))
cam.location=t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*6;cam.rotation_euler=(t-cam.location).to_track_quat('-Z','Y').to_euler();cd.ortho_scale=2.06
sc.render.resolution_x=560;sc.render.resolution_y=720;sc.render.resolution_percentage=100
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'Torven_ClothFix_v2.blend'))
print('Rig comparison max vertex error:',worst,flush=True)
(ROOT/'rig_validation.txt').write_text(f'6 sampled frames, all 6 slot meshes; max world vertex difference from packed game data: {worst:.9f} model units.\n')
