import bpy, sys
sys.path.insert(0,'/home/claude/work5')
bpy.ops.wm.open_mainfile(filepath='/home/claude/work5/office-stickman-v5-claude.blend')
from ratio import ratio
a=bpy.data.objects['OfficeRig']
if a.animation_data: a.animation_data.action=None
for pb in a.pose.bones:
    pb.rotation_mode='QUATERNION'; pb.rotation_quaternion=(1,0,0,0); pb.rotation_euler=(0,0,0); pb.location=(0,0,0); pb.scale=(1,1,1)
ratio(a)
for sd in 'LR':
    a.pose.bones[f'thigh_{sd}'].scale=(1,1,1); a.pose.bones[f'foot_{sd}'].scale=(1.2,1.2,1.2)
a.pose.bones['root'].location=(0,0,0)
bpy.context.view_layer.update()
bonepar=[o for o in bpy.data.objects if o.parent==a and o.parent_type=='BONE']
saved={o.name:o.matrix_world.copy() for o in bonepar}
skinned=[o for o in bpy.data.objects if o.type=='MESH' and any(m.type=='ARMATURE' for m in o.modifiers)]
for o in skinned:
    with bpy.context.temp_override(object=o,active_object=o,selected_objects=[o]):
        for m in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)
bpy.context.view_layer.objects.active=a
bpy.ops.object.mode_set(mode='POSE'); bpy.ops.pose.select_all(action='SELECT'); bpy.ops.pose.armature_apply(selected=False); bpy.ops.object.mode_set(mode='OBJECT')
bpy.context.view_layer.update()
for o in bonepar: o.matrix_world=saved[o.name]
K=1.16;ZC=0.456;DEL=ZC*(K-1)
def g(z):
    st=ZC-(ZC-z)*K
    if z>=0.46: w=0
    elif z<=0.42: w=1
    else:
        t=(0.46-z)/0.04; w=t*t*(3-2*t)
    return z*(1-w)+st*w+DEL
for o in skinned:
    for v in o.data.vertices: v.co.z=g(v.co.z)
bpy.context.view_layer.objects.active=a
bpy.ops.object.mode_set(mode='EDIT')
for eb in a.data.edit_bones:
    eb.head.z=g(eb.head.z); eb.tail.z=g(eb.tail.z)
bpy.ops.object.mode_set(mode='OBJECT')
bpy.context.view_layer.update()
for o in skinned:
    m=o.modifiers.new('Armature','ARMATURE'); m.object=a
# keep only rig actions we use, drop per-object actions
keep=sys.argv[sys.argv.index('--')+1].split(',')
for act in list(bpy.data.actions):
    base=act.name[:-len('_OfficeRig')] if act.name.endswith('_OfficeRig') else None
    if base not in keep: bpy.data.actions.remove(act)
    else: act.name=base; act.use_fake_user=True
for o in bpy.data.objects:
    if o.animation_data: o.animation_data.action=None
    for n in ('teeth','tongue'):
        pass
for n in ('teeth','tongue'):
    o=bpy.data.objects[n]; bpy.data.objects.remove(o)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/work5/stickman-baked.blend')
# export: character + phone + clipboard(+children)
sel={'OfficeRig'}
for o in bpy.data.objects:
    if o.parent==a or (o.parent and o.parent.name in ('phone','clipboard','pupil_L','pupil_R','eye_L','eye_R')): sel.add(o.name)
for o in bpy.data.objects:
    o.select_set(o.name in sel and not o.name.startswith(('hardhat',)))
    if o.name in ('phone','clipboard') or (o.parent and o.parent.name in ('phone','clipboard')): o.hide_render=False; o.hide_viewport=False; o.hide_set(False)
bpy.ops.export_scene.gltf(filepath='/home/claude/work5/stickman-v5.glb',use_selection=True,export_animations=True,export_animation_mode='ACTIONS',export_morph=True,export_skins=True,export_apply=False,export_yup=True,export_force_sampling=True)
print('exported',len(bpy.data.actions),[x.name for x in bpy.data.actions])
