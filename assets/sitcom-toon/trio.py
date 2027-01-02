NORAJU=1
exec(open('/home/claude/toon/rsheet.py').read())
R0=rig
def add(f):
    before=set(bpy.data.objects)
    with bpy.data.libraries.load(f,link=False) as (a,b):b.objects=list(a.objects)
    new=[o for o in bpy.data.objects if o not in before];r=next(o for o in new if o.type=='ARMATURE' and o.name.startswith('rig'));keep=[o for o in new if o.type=='MESH' and o.parent==r]
    for o in [r]+keep:s.collection.objects.link(o)
    for o in new:
        if o not in keep and o!=r:bpy.data.objects.remove(o)
    for o in keep:o.hide_render=o.name.startswith('tea_')
    return r
RK=add('/home/claude/toon/karthik-ppe.blend');RM=add('/home/claude/toon/murugan.blend')
def use(r):
    global rig,pb
    rig=r;pb=r.pose.bones
def face_(e):
    for k in [k for k in pb['head'].keys() if isinstance(pb['head'][k],float)]:pb['head'][k]=float(e.get(k,0))
for r in(RK,RM):
    use(r)
    for S_ in 'LR':pb['upper_arm_parent.'+S_]['IK_FK']=1.0
RK.location=(-3.9,0,0);RK.rotation_euler[2]=.25;RM.location=(0,.3,0);RM.scale=(.955,)*3;R0.location=(4.0,0,0);R0.rotation_euler[2]=-.2;R0.scale=(1.05,)*3
def show(h):
    for o in rig.children:
        if o.name.startswith('tea_'):o.hide_render=h!='tea'
        if o.name.startswith('meter_'):o.hide_render=h!='meter'
hold=lambda w:show(w)
co=setup(1440,1080,20)
use(RK);reset();P_excited();face_(dict(jawOpen=.5,mouthSmile=1,browUp=.5));up()
use(RM);reset();M_idle();face_({});up()
use(R0);reset();R_sleep();hide_phone(True);face_(dict(blink=1,jawOpen=.15));up()
cam(co,(0,0,5.95),30.5,0,.6);s.render.filepath='/home/claude/toon/trio.png';bpy.ops.render.render(write_still=True)
use(RK);s.render.resolution_x=720;s.render.resolution_y=720;cam(co,(-3.9,0,9.6),9,14,.1);s.render.filepath='/home/claude/toon/khel.png';bpy.ops.render.render(write_still=True)
