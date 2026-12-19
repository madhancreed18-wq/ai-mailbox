import bpy, math
from mathutils import Euler, Vector
D=math.radians
BLEND='/home/claude/work5/office-v5.blend'
def load():
    bpy.ops.wm.open_mainfile(filepath=BLEND)
    a=bpy.data.objects['OfficeRig']
    if a.animation_data: a.animation_data.action=None
    for pb in a.pose.bones:
        pb.rotation_mode='XYZ'; pb.rotation_euler=(0,0,0); pb.location=(0,0,0); pb.scale=(1,1,1)
        for c in pb.constraints:
            if c.type=='IK': c.influence=0
    # hide props
    for n in ['multimeter','laptop','pen','clipboard','phone','hardhat','coffee_mug','fx_head','fx_lines','fx_spiral','fx_bubble','rs485','stool','screwdriver','pointer_stick','gloves']:
        o=bpy.data.objects.get(n)
        if o:
            for q in [o]+list(o.children_recursive): q.hide_render=True
    return a
def rot(a,bone,x=0,y=0,z=0):
    pb=a.pose.bones[bone]; pb.rotation_euler=(D(x),D(y),D(z))
def curl(a,side,ang,thumb=None,spread=0):
    for f,k in [('index',0.8),('middle',1.0),('ring',1.1),('pinky',1.2)]:
        for j in (1,2,3): rot(a,f'{f}{j}_{side}',x=ang*k*(0.8 if j==1 else 1.0))
    if thumb is not None:
        rot(a,f'thumb1_{side}',x=thumb[0],z=thumb[1]); rot(a,f'thumb2_{side}',x=thumb[2] if len(thumb)>2 else 0)
VIEWS=[('front',0),('3q_front',-45),('side',-90),('3q_back',-135),('back',180)]
def cams(scale=1.35,cz=0.6,dist=6):
    s=bpy.context.scene; out=[]
    for name,az in VIEWS:
        c=bpy.data.cameras.new(name); c.type='ORTHO'; c.ortho_scale=scale
        o=bpy.data.objects.new('cam_'+name,c); s.collection.objects.link(o)
        th=math.radians(az)  # az measured from -Y toward -X
        o.location=(-math.sin(-th)*dist if False else dist*math.sin(th), -dist*math.cos(th), cz)
        d=Vector((0,0,cz))-o.location; o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
        out.append((name,o))
    return out
def render(path_prefix,res=(420,560),views=None):
    s=bpy.context.scene; s.render.resolution_x,s.render.resolution_y=res; s.render.resolution_percentage=100
    s.cycles.samples=16; s.render.image_settings.file_format='PNG'
    files=[]
    for name,o in cams():
        if views and name not in views: continue
        s.camera=o; f=f'{path_prefix}_{name}.png'; s.render.filepath=f; bpy.ops.render.render(write_still=True); files.append(f)
    return files
def closeup(a,bone,prefix,azs=(0,-45,-90,-135,180,90),scale=0.26,res=320):
    bpy.context.view_layer.update()
    pb=a.pose.bones[bone]; c=a.matrix_world@(pb.head+(pb.tail-pb.head)*1.3)
    s=bpy.context.scene; s.render.resolution_x=s.render.resolution_y=res; s.cycles.samples=16; s.render.image_settings.file_format='PNG'; s.render.resolution_percentage=100
    fs=[]
    for az in azs:
        cam=bpy.data.cameras.new('cu'); cam.type='ORTHO'; cam.ortho_scale=scale
        o=bpy.data.objects.new('cu',cam); s.collection.objects.link(o)
        th=math.radians(az); o.location=c+Vector((3*math.sin(th),-3*math.cos(th),0))
        o.rotation_euler=(c-o.location).to_track_quat('-Z','Y').to_euler()
        s.camera=o; f=f'{prefix}_{az}.png'; s.render.filepath=f; bpy.ops.render.render(write_still=True); fs.append(f)
    return fs
def sheet(files,out,cols=6):
    from PIL import Image
    ims=[Image.open(f).convert('RGB') for f in files]; w,h=ims[0].size
    W=Image.new('RGB',(w*min(cols,len(ims)),h*((len(ims)+cols-1)//cols)),'white')
    for i,im in enumerate(ims): W.paste(im,((i%cols)*w,(i//cols)*h))
    W.save(out)
