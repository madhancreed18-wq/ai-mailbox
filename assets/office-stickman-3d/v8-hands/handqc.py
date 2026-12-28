import sys,math;sys.path.insert(0,'/home/claude/work5')
import bpy
from mathutils import Vector
from lib import sheet
IN=sys.argv[-2];OUT=sys.argv[-1]
bpy.ops.wm.open_mainfile(filepath=IN);a=bpy.data.objects['OfficeRig']
for pb in a.pose.bones: pb.rotation_mode='QUATERNION'
for o in bpy.data.objects:
    if o.type=='MESH' and not o.name.startswith(('hand4_','hand3_','cuff','sleeve')): o.hide_render=True
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=10;s.render.resolution_x=s.render.resolution_y=260;s.render.image_settings.file_format='PNG'
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=.15;co=bpy.data.objects.new('c',c);s.collection.objects.link(co);s.camera=co
a.animation_data_create()
fs=[]
for clip in ['rest','hand_relaxed','hand_fist','hand_point','hand_thumbs_up','hand_open','hand_tool_grip']:
    if clip=='rest': a.animation_data.action=None
    else:
        act=bpy.data.actions.get(clip+'_OfficeRig')
        if not act: continue
        a.animation_data.action=act;s.frame_set(int(sum(act.frame_range)/2))
    if clip=='rest':
        for pb in a.pose.bones: pb.rotation_quaternion=(1,0,0,0)
    bpy.context.view_layer.update()
    pb=a.pose.bones['hand_L'];ctr=a.matrix_world@((pb.head+pb.tail)/2+(pb.tail-pb.head)*0.6)
    for az in (0,180,-90):
        th=math.radians(az);co.location=ctr+Vector((2*math.sin(th),-2*math.cos(th),0));co.rotation_euler=(ctr-co.location).to_track_quat('-Z','Y').to_euler()
        p='/tmp/hq_%s_%d.png'%(clip,az);s.render.filepath=p;bpy.ops.render.render(write_still=True);fs.append(p)
sheet(fs,OUT,cols=6)
