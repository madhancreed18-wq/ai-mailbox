import bpy,sys,math
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
D='../'
def imp(f,loc,yaw):
    before=set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=D+f)
    new=[o for o in bpy.data.objects if o not in before]
    roots=[o for o in new if o.parent is None]
    for r in roots:
        r.location=Vector(loc); r.rotation_mode='XYZ'; r.rotation_euler[2]+=math.radians(yaw)
    return new
imp('factory-floor.glb',(0,0,0),0)
# blender: glTF Y-up -> Z-up, glTF (x,y,z)->(x,-z,y)
X,Z=-3.2,-0.86
imp('selvi.glb',(X-.72,-Z+.05,0),14)
imp('karthik.glb',(X-.25,-Z,0),6)
imp('murugan.glb',(X+.25,-Z,0),-6)
imp('raju.glb',(X+.72,-Z+.05,0),-14)
for m in bpy.data.materials:
    for n in (m.node_tree.nodes if m.node_tree else []):
        if n.type=='TEX_IMAGE': n.interpolation='Closest'
sc=bpy.context.scene
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));sc.collection.objects.link(cam);sc.camera=cam
cam.location=(X,-(Z+2.3),1.0);cam.rotation_euler=(math.radians(88),0,0);cam.data.lens=50;cam.data.sensor_fit='HORIZONTAL'
cam.data.type='PERSP'
# frame: aim at head height
cam.data.lens=34
def light(t,loc,e,col,size=2):
    l=bpy.data.lights.new(t,'AREA');l.energy=e;l.color=col;l.size=size;o=bpy.data.objects.new(t,l);sc.collection.objects.link(o);o.location=loc;
    d=Vector((X,-Z,1.1))-Vector(loc);o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
light('key',(X-1.8,-(Z+2.5),2.6),420,(1,.9,.78),2.5)
light('fill',(X+2.2,-(Z+2),1.6),160,(.8,.88,1),3)
light('rim',(X+.5,-(Z-1.5),2.4),200,(1,.85,.7),1.5)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.6,.65,1);w.node_tree.nodes['Background'].inputs[1].default_value=.35
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=int(sys.argv[-1]) if sys.argv[-1].isdigit() else 32;sc.cycles.use_denoising=True
sc.render.resolution_x=1080;sc.render.resolution_y=1080
sc.view_settings.view_transform='Standard'
sc.view_settings.exposure=-0.15;sc.frame_set(30)
sc.render.filepath='../proof/blender-cast.png';bpy.ops.render.render(write_still=True)
print('done')
