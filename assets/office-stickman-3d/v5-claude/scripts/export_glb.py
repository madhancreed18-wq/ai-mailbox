import bpy,sys
src,out=sys.argv[sys.argv.index('--')+1:][:2]
bpy.ops.wm.open_mainfile(filepath=src)
a=bpy.data.objects['OfficeRig']
for act in bpy.data.actions: act.use_fake_user=True
a.animation_data.action=None
for pb in a.pose.bones: pb.rotation_mode='QUATERNION';pb.rotation_quaternion=(1,0,0,0);pb.location=(0,0,0);pb.scale=(1,1,1)
sel={'OfficeRig'}
for o in bpy.data.objects:
    if o.parent==a or (o.parent and o.parent.name in ('phone','clipboard','pupil_L','pupil_R','eye_L','eye_R')): sel.add(o.name)
for o in bpy.data.objects:
    ok=o.name in sel and not o.name.startswith('hardhat')
    if ok: o.hide_render=False;o.hide_viewport=False;o.hide_set(False)
    o.select_set(ok)
bpy.ops.export_scene.gltf(filepath=out,use_selection=True,export_animations=True,export_animation_mode='ACTIONS',export_morph=True,export_skins=True,export_yup=True,export_force_sampling=True,export_frame_step=2)
print('done')
