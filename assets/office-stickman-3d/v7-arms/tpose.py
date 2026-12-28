import sys;sys.path.insert(0,'/home/claude/work5');from lib import *
import lib;lib.BLEND=sys.argv[-2];a=load()
v=float(sys.argv[-1])
for sd,sg in (('L',1),('R',-1)): rot(a,f'upperarm_{sd}',0,0,sg*v)
bpy.context.view_layer.update()
s=bpy.context.scene;s.render.resolution_x=600;s.render.resolution_y=500;s.cycles.samples=16
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=1.3;o=bpy.data.objects.new('c',c);s.collection.objects.link(o)
o.location=(0,-6,.55);o.rotation_euler=(1.5708,0,0);s.camera=o;s.render.image_settings.file_format='PNG';s.render.filepath='/tmp/tp_%d.png'%v;bpy.ops.render.render(write_still=True)
