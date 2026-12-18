"""blender -b --factory-startup -P tools/bake.py. Adds editable speech and a planted weight shift demo."""
import bpy,json,math
from pathlib import Path
from mathutils import Vector,Matrix
p=Path(__file__).resolve().parent.parent
bpy.ops.wm.open_mainfile(filepath=str(p/'office-stickman-v3.blend'))
s=bpy.context.scene;rig=next(o for o in s.objects if o.type=='ARMATURE')
D=bpy.data.objects;B=rig.pose.bones
B['head'].constraints[0].track_axis='TRACK_Z'
s.frame_set(0);s.frame_end=150
saved=rig.animation_data.action
source=next(t.strips[0].action for t in rig.animation_data.nla_tracks if t.name=='talk_explain')
rig.animation_data.action=source
s.frame_set(0);bpy.context.view_layer.update()
controls=[]
for side in ['L','R']:
 b=B['shin_'+side];c=next(x for x in b.constraints if x.type=='IK')
 controls.append((c,c.target.location.copy()))
 c.target.location=b.tail.copy()
 c.influence=1
frames=[]
for i in range(136):
 s.frame_set(i)
 a=i/135*2*math.pi
 mat=B['hips'].bone.matrix_local.copy()
 mat.translation+=Vector((.01*math.sin(a),0,-.005*(1-math.cos(a))))
 B['hips'].matrix=mat
 bpy.context.view_layer.update()
 mats={b.name:b.matrix.copy() for b in B if b.name.startswith(('hips','thigh_','shin_','foot_'))}
 for side in ['L','R']:
  b=B['foot_'+side]
  mats[b.name]=b.bone.matrix_local.copy()
 frames.append(mats)
for c,where in controls:c.influence=0;c.target.location=where
baked=source.copy();baked.name='Studio • planted explanation';baked.use_fake_user=True;rig.animation_data.action=baked
for i,mats in enumerate(frames):
 for n,m in mats.items():
  b=B[n];parent=b.parent
  local=b.bone.convert_local_to_pose(m,b.bone.matrix_local,parent_matrix=mats.get(parent.name,parent.bone.matrix_local),parent_matrix_local=parent.bone.matrix_local,invert=True)
  b.matrix_basis=local
  for prop in ('location','rotation_quaternion','scale'):b.keyframe_insert(data_path=prop,frame=i,group=n)
err=0
for i in range(136):
 s.frame_set(i)
 for side in ['L','R']:
  b=B['foot_'+side];err=max(err,(b.head-b.bone.head_local).length)
print('Baked foot residual',err)
assert err<.0005
rig.animation_data.action=saved
for b in B:b.matrix_basis.identity()
L=json.loads((p/'lipsync-demo.json').read_text())
for sub in ['mouth','teeth','tongue']:
 face=D[sub].data.shape_keys
 action=bpy.data.actions.new('EP31_30s_'+sub);action.use_fake_user=True
 for j,key in enumerate(L['columns'][:8]):
  curve=action.fcurves.new(data_path=face.key_blocks[key].path_from_id('value'))
  curve.keyframe_points.add(len(L['frames']))
  for i,row in enumerate(L['frames']):
   pt=curve.keyframe_points[i];pt.co=(i,row[j]);pt.interpolation='LINEAR'
  curve.update()
s.frame_set(0)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(p/'studio.blend'),compress=True)
bpy.ops.wm.open_mainfile(filepath=str(p/'studio.blend'))
print('Final actions',len(bpy.data.actions))
