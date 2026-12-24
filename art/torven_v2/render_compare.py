"""Render the actual packed V1/v2 game meshes at identical animation frames."""
from cloth_test import *
import bpy, math
from mathutils import Vector
exec(compile((ROOT/'kit.py' if (ROOT/'kit.py').is_file() else ROOT.parent/'torven_prototype/kit.py').read_text(),'kit.py','exec'))
# Use neutral light setup from prior prototype.
for o in bpy.data.objects:
    if o.type=='LIGHT': o.data.energy*=.36; o.data.color=(1,.91,.81) if 'Key' in o.name else (.80,.86,1) if 'Rim' in o.name else (1,.94,.87)
light('Soft front fill','AREA',(0,-3.0,2.1),65,(1,.94,.88),2.3)
sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.24,.24,.24,1)
sc.world.node_tree.nodes['Background'].inputs[1].default_value=.6
sc.view_settings.exposure=.5
sc.render.film_transparent=False
sc.render.resolution_x=560; sc.render.resolution_y=720; sc.render.resolution_percentage=100
sc.render.engine='CYCLES';sc.cycles.samples=24;sc.cycles.use_denoising=False;sc.cycles.max_bounces=3
C,_,_=read('hero_core'); anim,w=get_anim(C)
objs=[]
def load_pose(frame,version,low=False):
    for o in objs:
        me=o.data; bpy.data.objects.remove(o,do_unlink=True); bpy.data.meshes.remove(me)
    objs.clear()
    ma,wa=anim[frame],w[frame]
    for name in ['hero_core','robe_chest','robe_head','robe_belt','robe_gloves','robe_boots']:
        folder=OUT if version=='after' and name=='robe_chest' else BASE
        m,a,f=read(name+('_low' if low else ''),folder)
        v=calc(m,a,ma,wa)
        norms=np.einsum('vij,vj->vi',ma[a['bone'],:,:3],a['n'].astype(float)/127)
        norms/=np.maximum(1e-8,np.linalg.norm(norms,axis=1,keepdims=True))
        me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],f.tolist());me.update()
        for mat in NAMES: me.materials.append(MATS[mat])
        for p,index in zip(me.polygons,a['mat'][f[:,0]]):
            p.material_index=int(index);p.use_smooth=True
        me.normals_split_custom_set_from_vertices(norms.tolist())
        o=bpy.data.objects.new(name,me); col.objects.link(o);objs.append(o)
    bpy.context.view_layer.update()
def camera(angle,elev):
    a,e=math.radians(angle),math.radians(elev)
    t=Vector((0,0,.92))
    cam.location=t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*6
    cam.rotation_euler=(t-cam.location).to_track_quat('-Z','Y').to_euler()
    cd.ortho_scale=2.06
def shot(frame,version,tag,angle,elev,low=False):
    load_pose(frame,version,low); camera(angle,elev)
    sc.render.filepath=str(ROOT/f'{tag}_{version}.png'); bpy.ops.render.render(write_still=True)
report=json.loads((ROOT/'collision_report.json').read_text())
runframe=report['full']['run_peak_before_frame']
# same pose, camera and lighting, no AI images
for version in ('after',) if '--after-only' in sys.argv else ('before','after'):
    shot(runframe,version,'run_peak',32,35)
    shot(32+9,version,'run_stride',42,30)
    shot(0,version,'idle',32,40)
    shot(118+8,version,'dash',45,30)
# Save actual post-export pose for Blender inspection, not an editable development rig.
load_pose(runframe,'after'); camera(32,35)
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'Torven_Cloth_Pose.blend'))
