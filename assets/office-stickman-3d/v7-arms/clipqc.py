import sys;sys.path.insert(0,'/home/claude/work5');from lib import *
bpy.ops.wm.open_mainfile(filepath=sys.argv[-2]);a=bpy.data.objects['OfficeRig']
for n in ['multimeter','laptop','pen','clipboard','phone','hardhat','coffee_mug','fx_head','fx_lines','fx_spiral','fx_bubble','rs485','stool','screwdriver','pointer_stick','gloves']:
    ob=bpy.data.objects.get(n)
    if ob:
        for q in [ob]+list(ob.children_recursive): q.hide_render=True
names=sorted({x.name[:-len('_OfficeRig')] for x in bpy.data.actions if x.name.endswith('_OfficeRig')})
print('clips',names)
for pb in a.pose.bones: pb.rotation_mode='QUATERNION'
want=[n for n in ('wave','point_right','arms_crossed','facepalm','celebrate','thumbs_up','shrug','thinking') if n in names]
s=bpy.context.scene;s.render.resolution_x=300;s.render.resolution_y=400;s.cycles.samples=12;s.render.image_settings.file_format='PNG'
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=1.2;o=bpy.data.objects.new('c',c);s.collection.objects.link(o)
fs=[]
for n in want:
    act=bpy.data.actions[n+'_OfficeRig'];a.animation_data_create();a.animation_data.action=act
    try: a.animation_data.action_slot=act.slots[0]
    except Exception: pass
    f=int(act.frame_range[0]+(act.frame_range[1]-act.frame_range[0])*0.5);s.frame_set(f)
    for az in (0,-35):
        th=math.radians(az);o.location=(6*math.sin(th),-6*math.cos(th),.55);o.rotation_euler=(Vector((0,0,.55))-o.location).to_track_quat('-Z','Y').to_euler();s.camera=o
        p='/tmp/cq_%s_%d.png'%(n,az);s.render.filepath=p;bpy.ops.render.render(write_still=True);fs.append(p)
sheet(fs,sys.argv[-1],cols=8)
