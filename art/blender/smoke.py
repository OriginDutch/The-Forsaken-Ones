import bpy,time,sys
print(bpy.app.version_string)
bpy.ops.wm.read_factory_settings(use_empty=False)
s=bpy.context.scene
print([e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items])
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.device='CPU';s.render.resolution_x=s.render.resolution_y=256;s.render.film_transparent=True;s.render.filepath='/home/claude/art/smoke.png'
t=time.time();bpy.ops.render.render(write_still=True);print('cycles',time.time()-t)
