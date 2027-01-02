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
RK=add('/home/claude/toon/karthik-ppe.blend');RM=add('/home/claude/toon/murugan.blend');RS=add('/home/claude/toon/selvi.blend')
def use(r):
    global rig,pb
    rig=r;pb=r.pose.bones
def face_(e):
    for k in [k for k in pb['head'].keys() if isinstance(pb['head'][k],float)]:pb['head'][k]=float(e.get(k,0))
for r in(RK,RM,RS):
    use(r)
    for S_ in 'LR':pb['upper_arm_parent.'+S_]['IK_FK']=1.0
RK.location=(-5.9,0,0);RK.rotation_euler[2]=.28;RS.location=(-2.05,.2,0);RS.scale=(.93,)*3;RS.rotation_euler[2]=.05;RM.location=(1.95,.2,0);RM.scale=(.955,)*3;RM.rotation_euler[2]=-.05;R0.location=(6.0,0,0);R0.rotation_euler[2]=-.25;R0.scale=(1.05,)*3
def show(h):
    for o in rig.children:
        if o.name.startswith('tea_'):o.hide_render=h!='tea'
        if o.name.startswith('meter_'):o.hide_render=h!='meter'
hold=lambda w:show(w)
SIDE_=((.16,-.02,-1),(.10,-.22,-1),(.06,-.2,-1))
def S_idle():
    P_idle();arm('L',*SIDE_);tea((.22,-.20,-.95),(-.62,-.72,.10),(-.80,-.60,.12));fingers('R',all=.30,thumb=.15)
def S_hip():
    S_idle();arm('L',(.72,.22,-.75),(-.85,-.25,-.45),(-.8,-.2,-.5));rot('head',y=-7,x=3)
def S_up():
    S_idle();arm('L',(.16,-.45,-.88),(.02,-.60,.85),(-.03,-.12,1));fingers('L',all=.62,index=.03,thumb=.3);rot('head',x=-2)
def S_read():
    S_idle();rot('head',x=14,z=12)
def S_lean():
    S_idle();rot('chest',x=9);rot('head',x=-2);arm('L',(.16,-.50,-.86),(-.02,-.92,.30),(0,-.98,.12));fingers('L',all=.62,index=.03,thumb=.3)
co=setup(1920,1080,20)
use(RS);reset();S_hip();face_(dict(browAngry=.6,squint=.3,mouthFrown=.2));up()
use(RK);reset();P_excited();face_(dict(jawOpen=.5,mouthSmile=1,browUp=.5));up()
use(RM);reset();M_idle();face_({});up()
use(R0);reset();R_sleep();hide_phone(True);face_(dict(blink=1,jawOpen=.15));up()
cam(co,(0,0,5.95),40.5,0,.6);s.render.filepath='/home/claude/toon/sitcom-team.png';bpy.ops.render.render(write_still=True)
