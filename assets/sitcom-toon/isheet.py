exec(open('/home/claude/toon/ksheet.py').read().split("co=setup")[0])
def reach(S,tip,hd,pole,**fg):
    """two-bone IK in code: put the index fingertip at tip with the hand pointing along hd"""
    tip=Vector(tip);hd=Vector(hd).normalized();aim_t=tip.copy();fingers(S,**fg)
    for _ in range(4):
        ua,fa,ha=pb['upper_arm_fk.'+S],pb['forearm_fk.'+S],pb['hand_fk.'+S];A=ua.head.copy();l1=ua.length;l2=fa.length
        w=aim_t-hd*.95;d=w-A;L=min(d.length,(l1+l2)*.995);n=d.normalized();x=(l1*l1-l2*l2+L*L)/(2*L);h=math.sqrt(max(0,l1*l1-x*x));p=Vector(pole);p=(p-n*p.dot(n)).normalized();e=A+n*x+p*h
        aim('upper_arm_fk.'+S,e-A);aim('forearm_fk.'+S,A+n*L-e);aim('hand_fk.'+S,hd)
        got=pb['DEF-f_index.03.'+S].tail;aim_t+=tip-got
    print('TIP',S,(tip-pb['DEF-f_index.03.'+S].tail).length)
def P_push():
    P_idle();rot('head',x=4)
    h=pb['head'];R=h.matrix@h.bone.matrix_local.inverted();reach('R',R@Vector((-.01,-1.03,10.30)),(.50,-.10,.86),(-.7,-.1,-1),all=.62,index=.04,thumb=.25)
def P_excited():
    for S in'LR':arm(S,(.25,-.35,-.9),(-.10,-.62,.85),(-.1,-.35,.95));fingers(S,all=.62,thumb=.3)
    rot('head',x=-5,y=4);rot('chest',x=-4)
def P_confuse():
    P_idle();rot('head',y=14,z=-6)
co=setup(480,640,14);ims=[]
L=[('FRONT',P_idle,dict(mouthSmile=.4),0,0),('SIDE',P_idle,{},50,0),('BACK',P_idle,{},160,0),
('Specs adjust',P_push,dict(mouthSmile=.5),-10,1),('Super sir!',P_excited,dict(jawOpen=.55,mouthSmile=1,browUp=.8),8,1),('Panic',P_shock,dict(jawOpen=.9,mouthWide=.5,browUp=1,eyeWide=.8),-4,1),('Confused',P_confuse,dict(mouthFrown=.5,browSad=.6,lookUp=.7,lookLeft=.5),5,1),('Maatikiten',P_worry,dict(browSad=1,mouthWide=1,mouthPress=.0,lowerLipDown=.7,lookRight=.9),8,1)]
import sys
for n,f,e,az,cl in L:
    reset();f()
    for k in [k for k in pb['head'].keys() if isinstance(pb['head'][k],float)]:pb['head'][k]=float(e.get(k,0))
    up();cam(co,(0,0,9.1) if cl else (0,0,5.8),9.6 if cl else 22.5,az);s.render.filepath='/home/claude/toon/_p.png';bpy.ops.render.render(write_still=True);im=Image.open('/home/claude/toon/_p.png').convert('RGB')
    from PIL import ImageFont
    ImageDraw.Draw(im).text((16,12),n,fill=(20,30,50),font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26));ims.append(im)
o=Image.new('RGB',(1920,1280))
for i,im in enumerate(ims):o.paste(im,(i%4*480,i//4*640))
o.save('/home/claude/toon/karthik-sheet.png')
