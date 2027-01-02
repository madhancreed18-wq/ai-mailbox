import bpy,math,json,sys
from mathutils import Vector,Matrix
from PIL import Image,ImageDraw
import colorsys
sys.argv=sys.argv
bpy.ops.wm.open_mainfile(filepath='/home/claude/toon/karthik_face.blend',use_scripts=False)
s=bpy.context.scene;rig=bpy.data.objects['rig'];pb=rig.pose.bones
bpy.data.objects['eyelasshes'].visible_shadow=False
bpy.data.materials['Material.003'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.045,.16,.42,1)
for o in bpy.data.objects:
    if o.type in('MESH','CURVE','LIGHT'):o.hide_render=not(o.type=='MESH' and o.parent==rig)
for S in 'LR':pb['upper_arm_parent.'+S]['IK_FK']=1.0
up=lambda:(rig.update_tag(),bpy.context.view_layer.update())
def reset():
    for b in pb:b.matrix_basis=Matrix()
    up()
def aim(n,d,twist=0):
    """point bone at armature-space direction d (minimal rotation from its current pose), then twist (deg) about its own axis"""
    b=pb[n];M=b.matrix.copy();y=M.col[1].to_3d().normalized();d=Vector(d).normalized()
    q=y.rotation_difference(d).to_matrix();R=Matrix.Rotation(math.radians(twist),3,d)@q@M.to_3x3();N=R.to_4x4();N.translation=M.translation;b.matrix=N;up()
def rot(n,x=0,y=0,z=0):
    """rotate about armature axes"""
    b=pb[n];M=b.matrix.copy();R=(Matrix.Rotation(math.radians(z),3,'Z')@Matrix.Rotation(math.radians(y),3,'Y')@Matrix.Rotation(math.radians(x),3,'X'))@M.to_3x3();N=R.to_4x4();N.translation=M.translation;b.matrix=N;up()
def fingers(S,**c):
    for f in('index','middle','ring','pinky'):pb[f'f_{f}.01_master.{S}'].scale=(1,1-c.get(f,c.get('all',.12)),1)
    pb[f'thumb.01_master.{S}'].scale=(1,1-c.get('thumb',.05),1);up()
def arm(S,ua,fa,ha=None,tu=0,tf=0,th=0):
    k=1 if S=='L' else -1;f=lambda d:(d[0]*k,d[1],d[2])
    aim('upper_arm_fk.'+S,f(ua),tu*k);aim('forearm_fk.'+S,f(fa),tf*k);aim('hand_fk.'+S,f(ha or fa),th*k)
BONES=[b+'.'+S for S in 'LR' for b in('upper_arm_fk','forearm_fk','hand_fk','shoulder','thumb.01_master','f_index.01_master','f_middle.01_master','f_ring.01_master','f_pinky.01_master')]+['head','neck','chest','torso','hips']
DOWN=((.30,.02,-1),(.12,-.22,-1),(.08,-.2,-1))
def P_idle():
    arm('L',*DOWN);arm('R',*DOWN);fingers('L',all=.16);fingers('R',all=.16)
def P_call():
    P_idle();arm('R',(.55,-.25,-.8),(.35,-.55,.9),(.2,-.25,1),tf=0,th=0);fingers('R',all=.03);rot('head',z=-8,x=-3)
def P_shock():
    for S in'LR':arm(S,(.55,-.25,-.9),(.45,-.75,.35),(.6,-.6,.6));fingers(S,all=.02)
    rot('chest',x=4);rot('head',x=-4)
def P_proud():
    P_idle();arm('R',(.42,-.30,-.9),(-.55,-.75,.12),(-.75,-.35,.1));fingers('R',all=.12);rot('head',x=-6,y=5);rot('chest',x=-4)
def P_thumb():
    P_idle();arm('R',(.35,-.35,-.85),(.05,-.9,.30),(.0,-.95,.2),tf=0,th=0);fingers('R',all=.5,thumb=-.05);rot('head',y=6)
def P_worry():
    P_idle();arm('R',(.75,-.15,.35),(-.45,.25,.85),(-.8,.2,.35));fingers('R',all=.2);rot('head',x=8,z=14,y=-5)
POSES={k[2:]:v for k,v in list(globals().items()) if k.startswith('P_')}
def setup(rx,ry,spl):
    s.render.engine='CYCLES';s.cycles.samples=spl;s.cycles.use_denoising=True;s.render.image_settings.file_format='PNG';s.render.use_compositing=False;s.render.use_sequencer=False;s.render.use_persistent_data=True
    s.cycles.max_bounces=3
    s.render.resolution_percentage=100;s.render.resolution_x=rx;s.render.resolution_y=ry;s.view_settings.view_transform='Standard'
    w=bpy.data.worlds.new('w');s.world=w;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.8,.84,.9,1);b.inputs[1].default_value=.75
    l=bpy.data.lights.new('k','SUN');l.energy=2.4;l.angle=.15;lo=bpy.data.objects.new('k',l);s.collection.objects.link(lo);lo.rotation_euler=(.95,.1,-.45)
    c=bpy.data.cameras.new('c');c.lens=60;co=bpy.data.objects.new('c',c);s.collection.objects.link(co);s.camera=co
    bpy.ops.mesh.primitive_plane_add(size=200);g=bpy.context.object;m=bpy.data.materials.new('g');m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.62,.66,.72,1);g.data.materials.append(m)
    return co
def cam(co,ctr,d,az,h=.3):
    ctr=Vector(ctr);t=math.radians(az);co.location=ctr+Vector((d*math.sin(t),-d*math.cos(t),h));co.rotation_euler=(ctr-co.location).to_track_quat('-Z','Y').to_euler()
if __name__=='__main__' and 'sheet' in sys.argv:
    co=setup(320,560,8);ims=[]
    for n,f in POSES.items():
        for az in(0,45):
            reset();f();cam(co,(0,0,6.6),21,az);s.render.filepath='/home/claude/toon/_p.png';bpy.ops.render.render(write_still=True);im=Image.open('/home/claude/toon/_p.png').convert('RGB');ImageDraw.Draw(im).text((6,4),n,fill=(0,0,0));ims.append(im)
    o=Image.new('RGB',(1920,1120))
    for i,im in enumerate(ims):o.paste(im,(i%6*320,i//6*560))
    o.save('/home/claude/toon/psheet.png')
