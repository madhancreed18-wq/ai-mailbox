exec(open('/home/claude/toon/isheet.py').read().split("\nco=setup")[0].replace("open('/home/claude/toon/ksheet.py').read()","open('/home/claude/toon/ksheet.py').read().replace('karthik.blend','murugan.blend')"))
def hold(w):
    for o in rig.children:
        if o.name.startswith('tea_'):o.hide_render=w!='tea'
        if o.name.startswith('meter_'):o.hide_render=w!='meter'
hold('meter')
def level(S='R'):
    """twist the forearm/hand about the hand axis until the tumbler stands upright"""
    b=pb['hand_fk.'+S];u=(b.matrix.to_3x3()@b.bone.matrix_local.to_3x3().inverted())@Vector((0,-1,0));ax=b.matrix.col[1].to_3d().normalized()
    z=Vector((0,0,1));z=(z-ax*z.dot(ax)).normalized();u=(u-ax*u.dot(ax)).normalized();ang=math.degrees(math.atan2(ax.dot(u.cross(z)),u.dot(z)))
    return ang
def tea(ua=(.38,-.15,-.95),fa=(-.10,-.95,.10),ha=(-.25,-.95,.0)):
    k=-1;f=lambda d:(d[0]*k,d[1],d[2])
    aim('upper_arm_fk.R',f(ua));aim('forearm_fk.R',f(fa));aim('hand_fk.R',f(ha));a=level()
    fm=pb['forearm_fk.R'];aim('forearm_fk.R',f(fa),a*.6);aim('hand_fk.R',f(ha));aim('hand_fk.R',f(ha),level());fingers('R',all=.27,thumb=.22)
WIDE=((.50,-.05,-1),(.28,-.25,-1),(.12,-.25,-1))
def M_idle():
    hold('meter');P_idle();arm('L',*WIDE);tea()
def sip(tilt=28):
    """bring the rim of the tumbler to the lower edge of the moustache"""
    M_idle();rot('head',x=-6);h=pb['head'];T=h.matrix@h.bone.matrix_local.inverted()@Vector((-.03,-1.06,9.63))
    rim=Vector((-4.70,.24-.36,7.93));hd=Vector((.80,-.42,.12)).normalized();pole=Vector((-.75,-.25,-1));aim_w=T-hd*.6
    U,F,W=pb['upper_arm_fk.R'],pb['forearm_fk.R'],pb['hand_fk.R']
    for _ in range(7):
        A=U.head.copy();l1,l2=U.length,F.length;d=aim_w-A;L=min(d.length,(l1+l2)*.995);n=d.normalized();x=(l1*l1-l2*l2+L*L)/(2*L);k=math.sqrt(max(0,l1*l1-x*x));p=(pole-n*pole.dot(n)).normalized();e=A+n*x+p*k
        aim('upper_arm_fk.R',e-A);aim('forearm_fk.R',A+n*L-e);aim('hand_fk.R',hd);a=level();aim('forearm_fk.R',A+n*L-e,a*.5);aim('hand_fk.R',hd);aim('hand_fk.R',hd,level()-tilt)
        aim_w+=T-(W.matrix@W.bone.matrix_local.inverted()@rim)
    print('RIM',(T-(W.matrix@W.bone.matrix_local.inverted()@rim)).length);fingers('R',all=.27,thumb=.22)
def M_sip():sip();hold('tea')
def M_stare():
    M_idle();rot('head',x=5,z=-10)
def M_meter():
    M_idle();tea((.25,-.45,-.85),(-.35,-.80,.62),(-.45,-.85,.25));rot('head',x=13,z=14)
def M_hip():
    M_idle();arm('L',(.80,.25,-.75),(-.85,-.25,-.45),(-.8,-.2,-.5));rot('head',y=-6)
def M_point():
    M_idle();arm('L',(.30,-.45,-.8),(.0,-.62,.85),(-.05,-.15,1));fingers('L',all=.62,index=.03,thumb=.3);rot('head',x=-3)
if __name__=='__main__' and not globals().get('NOSHEET'):
    co=setup(480,640,14);ims=[]
    L=[('FRONT',M_idle,{},0,0),('SIDE',M_idle,{},50,0),('BACK',M_idle,{},165,0),('SAFETY SHOES',M_idle,{},38,2),('Meter reading',M_meter,dict(lookDown=.7,squint=.2),-16,1),('Silent stare',M_stare,dict(squint=.3),10,1),('Thambi, inga paaru',M_point,dict(jawOpen=.45,mouthWide=.3),8,1),('Tea break mattum',M_sip,dict(blink=.55),-14,1)]
    from PIL import ImageFont
    for n,f,e,az,cl in L:
        reset();f()
        for k in [k for k in pb['head'].keys() if isinstance(pb['head'][k],float)]:pb['head'][k]=float(e.get(k,0))
        up();cam(co,*(((0,0,5.8),23) if cl==0 else ((0,0,8.95),11.4) if cl==1 else ((0,0,1.15),7.5)),az,.9 if cl==2 else .3);s.render.filepath='/home/claude/toon/_p.png';bpy.ops.render.render(write_still=True);im=Image.open('/home/claude/toon/_p.png').convert('RGB')
        ImageDraw.Draw(im).text((16,12),n,fill=(20,30,50),font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26));ims.append(im)
    o=Image.new('RGB',(1920,1280))
    for i,im in enumerate(ims):o.paste(im,(i%4*480,i//4*640))
    o.save('/home/claude/toon/murugan-sheet.png')
