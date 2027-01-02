exec(open('/home/claude/toon/act.py').read().split("if __name__=='__main__'")[0].replace('karthik_face.blend','karthik.blend').replace("bpy.data.materials['Material.003']","#"))
c=open('/home/claude/toon/clip.py').read();exec(c[c.index("def P_thumb"):c.index("import bmesh")])
def P_cross():
    P_idle();arm('R',(.10,-.30,-.95),(-.9,-.42,.12),(-.95,-.15,.25));arm('L',(.10,-.34,-.95),(-.9,-.55,.28),(-.95,-.05,.15));rot('head',y=5)
co=setup(480,640,16);ims=[]
L=[('FRONT',P_idle,{},0,0),('SIDE',P_idle,{},50,0),('BACK',P_idle,{},180,0),
('Anna!',P_call,dict(jawOpen=.7,browUp=.5,eyeWide=.3),12,1),('Shock',P_shock,dict(jawOpen=.8,browUp=1,eyeWide=1),-6,1),('Proud',P_thumb,dict(mouthSmile=1,jawOpen=.18,browUp=.4,squint=.3),-8,1),('Worry',P_worry,dict(browSad=1,eyeWide=.6,mouthFrown=.7,lookRight=.8),8,1),('Blink / smile',P_proud,dict(blink=1,mouthSmile=.9),-4,1)]
for n,f,e,az,cl in L:
    reset();f()
    for k in [k for k in pb['head'].keys() if isinstance(pb['head'][k],float)]:pb['head'][k]=float(e.get(k,0))
    up();cam(co,(0,0,8.95) if cl else (0,0,5.6),9.2 if cl else 22,az);s.render.filepath='/home/claude/toon/_p.png';bpy.ops.render.render(write_still=True);im=Image.open('/home/claude/toon/_p.png').convert('RGB')
    from PIL import ImageFont
    ImageDraw.Draw(im).text((16,12),n,fill=(20,30,50),font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26));ims.append(im)
o=Image.new('RGB',(1920,1280))
for i,im in enumerate(ims):o.paste(im,(i%4*480,i//4*640))
o.save('/home/claude/toon/karthik-sheet.png')
