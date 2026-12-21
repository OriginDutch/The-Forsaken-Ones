src=open('/home/claude/art/archer.py').read();exec(src)
objs=[*J.values(),S1,S2]
def key(f):
    for o in objs:
        o.keyframe_insert('rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler',frame=f)
        if o in(S1,S2,A_,J['Hips']): o.keyframe_insert('location',frame=f); o.keyframe_insert('scale',frame=f)
def keyall(f):
    key(f)
    for o in CLOTHS:
        for n in('Wave a','Wave b'): o.data.shape_keys.key_blocks[n].keyframe_insert('value',frame=f)
for i in range(25): pose('walk',i/24,0); keyall(1+i)
for i in range(38): pose('shoot',i/37,0); keyall(40+i)
sc.frame_start=1; sc.frame_end=24; sc.render.fps=24; engine(512,64); sc.timeline_markers.new('Walk',frame=1); sc.timeline_markers.new('Shoot',frame=40); sc.frame_set(1)
g=bpy.data.texts.new('READ ME'); g.write('Skeleton archer, built by script.\nNumpad 0: game camera. F12: render. Space: play.\nFrames 1-24 walk, 40-77 shoot (set the start to 40 and the end to 77 to see the shot).\nThe small spheres are the joints: rotate those to pose him. Materials are named: Bone, Rotten cloth, Rusted iron...\n')
for a in bpy.data.screens: 
    for ar in a.areas:
        for sp in ar.spaces:
            if sp.type=='VIEW_3D': sp.region_3d.view_perspective='CAMERA'; sp.shading.type='MATERIAL'
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/art/pack/skeleton_archer.blend',compress=True)
bpy.ops.wm.open_mainfile(filepath='/home/claude/art/pack/skeleton_archer.blend'); s=bpy.context.scene
print('reopened',len(bpy.data.objects),[ (m.name,m.frame) for m in s.timeline_markers]); s.render.resolution_x=s.render.resolution_y=400
for f in(7,62): s.frame_set(f); s.render.filepath=f'/home/claude/art/b{f}.png'; bpy.ops.render.render(write_still=True)
