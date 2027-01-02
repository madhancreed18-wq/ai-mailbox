NOSHEET=1
exec(open('/home/claude/toon/msheet.py').read().replace('murugan.blend','raju.blend'))
def slouch():
    P_idle();rot('chest',x=9);rot('neck',x=6);rot('head',x=2,y=4)
def R_idle():
    slouch();tea((.28,-.20,-.95),(-.25,-.90,.42),(-.35,-.92,.15))
def R_phone():
    slouch();tea((.20,-.42,-.88),(-.40,-.78,.62),(-.48,-.82,.28));rot('head',x=14,z=12)
def R_yawn():
    P_idle();rot('chest',x=-7);rot('head',x=-13,y=-7);h=pb['head'];T=h.matrix@h.bone.matrix_local.inverted()@Vector((.30,-1.10,9.45));reach('L',T,(-.45,-.25,.85),(.8,-.1,-1),all=.10,thumb=.05)
def R_sleep():
    slouch();rot('head',x=16,y=17);rot('chest',y=5)
def R_shrug():
    for S_ in'LR':
        rot('shoulder.'+S_,y=-14 if S_=='L' else 14);arm(S_,(.22,-.10,-.97),(.10,-.66,.70),(.42,-.60,.55),th=0);fingers(S_,all=.05)
    rot('head',y=9,x=-3)
def hide_phone(h):
    for o in rig.children:
        if o.name.startswith('phone_'):o.hide_render=h
def go(L,out):
    from PIL import ImageFont
    co=setup(480,640,14);ims=[]
    for n,f,e,az,cl,ph in L:
        reset();f();hide_phone(not ph)
        for k in [k for k in pb['head'].keys() if isinstance(pb['head'][k],float)]:pb['head'][k]=float(e.get(k,0))
        up();cam(co,*(((0,0,5.85),23.5) if cl==0 else ((0,0,8.95),11.4)),az,.3);s.render.filepath='/home/claude/toon/_p.png';bpy.ops.render.render(write_still=True);im=Image.open('/home/claude/toon/_p.png').convert('RGB')
        ImageDraw.Draw(im).text((16,12),n,fill=(20,30,50),font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26));ims.append(im)
    o=Image.new('RGB',(1920,1280))
    for i,im in enumerate(ims):o.paste(im,(i%4*480,i//4*640))
    o.save(out)
if not globals().get('NORAJU'):
    go([('FRONT',R_idle,{},0,0,1),('SIDE',R_idle,{},50,0,1),('BACK',R_idle,{},160,0,1),('Phone-la reel',R_phone,dict(lookDown=.8,mouthSmile=.5),-12,1,1),('Night shift...',R_yawn,dict(jawOpen=1,blink=.95,browUp=.6),-8,1,0),('Ninnutte thookkam',R_sleep,dict(blink=1,jawOpen=.15),6,1,0),('Naan onnum thodala!',R_shrug,dict(browUp=.9,browSad=.6,eyeWide=.7,mouthFrown=.6),0,1,0),('Maatikiten',R_idle,dict(eyeWide=1,browUp=1,mouthWide=1,lowerLipDown=.6,lookRight=.7),10,1,1)],'/home/claude/toon/raju-sheet.png')
