import bpy,math,sys
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:]
blend,acts,out=args[0],args[1].split(','),args[2]
bpy.ops.wm.open_mainfile(filepath=blend)
a=bpy.data.objects['OfficeRig'];s=bpy.context.scene
if not a.animation_data: a.animation_data_create()
s.render.resolution_x=360;s.render.resolution_y=420;s.render.resolution_percentage=100;s.cycles.samples=10;s.render.image_settings.file_format='PNG'
AZ=[0,-45,-90,90,180]
cams=[]
for az in AZ:
  c=bpy.data.cameras.new('c');c.lens=45;o=bpy.data.objects.new('c',c);s.collection.objects.link(o)
  th=math.radians(az);o.location=(1.1*math.sin(th),-1.1*math.cos(th),0.75);o.rotation_euler=(Vector((0,0,0.55))-o.location).to_track_quat('-Z','Y').to_euler();cams.append(o)
from PIL import Image
rows=[]
for n in acts:
  act=bpy.data.actions[n];a.animation_data.action=act
  try: a.animation_data.action_slot=act.slots[0]
  except: pass
  f0,f1=act.frame_range;s.frame_set(int(f0+(f1-f0)*0.55))
  ims=[]
  for i,o in enumerate(cams):
    s.camera=o;s.render.filepath=f'/tmp/sm/p_{n}_{i}.png';bpy.ops.render.render(write_still=True);ims.append(Image.open(s.render.filepath).convert('RGB'))
  rows.append(ims)
W=Image.new('RGB',(360*len(AZ),420*len(rows)),'white')
for r,ims in enumerate(rows):
  for i,im in enumerate(ims):W.paste(im,(i*360,r*420))
W.save(out)
