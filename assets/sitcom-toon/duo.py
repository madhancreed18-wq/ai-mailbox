NOSHEET=1
exec(open('/home/claude/toon/msheet.py').read())
RA,PA=rig,pb
before=set(bpy.data.objects)
with bpy.data.libraries.load('/home/claude/toon/karthik.blend',link=False) as (a,b):
    b.objects=[n for n in a.objects]
new=[o for o in bpy.data.objects if o not in before]
RB=next(o for o in new if o.type=='ARMATURE' and o.name.startswith('rig'))
keep=[o for o in new if o.type=='MESH' and o.parent==RB]
for o in [RB]+keep:s.collection.objects.link(o)
for o in new:
    if o not in keep and o!=RB:bpy.data.objects.remove(o)
for o in keep:o.hide_render=False;o.hide_viewport=False
RB.location=(-2.0,0,0);RB.rotation_euler=(0,0,math.radians(20));RA.location=(2.0,0,0);RA.rotation_euler=(0,0,math.radians(-18));RA.scale=(.955,)*3
def use(r):
    global rig,pb
    rig=r;pb=r.pose.bones
def face_(e):
    for k in [k for k in pb['head'].keys() if isinstance(pb['head'][k],float)]:pb['head'][k]=float(e.get(k,0))
use(RB)
for S_ in 'LR':pb['upper_arm_parent.'+S_]['IK_FK']=1.0
co=setup(720,1280,20);co.data.lens=60;out=[]
def shot(n,pk,ek,pm,em,ctr,d,az):
    use(RB);reset();pk();face_(ek);up();use(RA);reset();pm();face_(em);up()
    cam(co,ctr,d,az,.5);s.render.filepath=f'/home/claude/toon/duo_{n}.png';bpy.ops.render.render(write_still=True);out.append(Image.open(s.render.filepath).convert('RGB'))
shot('a',P_idle,dict(mouthSmile=.8,jawOpen=.15,browUp=.3),M_idle,dict(lookRight=.0),(0,0,5.7),26,0)
def K_push():
    P_idle();rot('head',x=4,z=14);h=pb['head'];R=h.matrix@h.bone.matrix_local.inverted();reach('R',R@Vector((-.01,-1.03,10.30)),(.50,-.10,.86),(-.7,-.1,-1),all=.62,index=.04,thumb=.25)
shot('b',K_push,dict(mouthSmile=.9,jawOpen=.3,lookLeft=.6),M_idle,dict(lookRight=.9,squint=.2),(0,0,7.9),18.8,0)
def K_panic():
    P_shock()
    for S_ in'LR':arm(S_,(.02,-.45,-.9),(-.10,-.75,.72),(.0,-.45,.9));fingers(S_,all=.02)
    rot('head',z=10)
shot('c',K_panic,dict(jawOpen=.95,mouthWide=.4,browUp=1,eyeWide=.9),M_meter,dict(lookDown=.7,squint=.2),(0,0,7.9),18.8,0)
o=Image.new('RGB',(2160,1280))
for i,m in enumerate(out):o.paste(m,(i*720,0))
o.save('/home/claude/toon/karthik-murugan.png')
