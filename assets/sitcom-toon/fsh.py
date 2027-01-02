exec(open('/home/claude/toon/isheet.py').read().split("\nco=setup")[0])
def legs(l,r):
    for S,v in(('L',l),('R',r)):
        pb['thigh_parent.'+S]['IK_FK']=1.0;up();a,b,c=v;k=1 if S=='L' else -1
        aim('thigh_fk.'+S,(.03*k,-math.sin(math.radians(a)),-math.cos(math.radians(a))));aim('shin_fk.'+S,(.03*k,-math.sin(math.radians(b)),-math.cos(math.radians(b))));rot('foot_fk.'+S,x=c)
co=setup(600,800,16);ims=[]
for n,az,ctr,d,w in(('FRONT',0,(0,0,5.8),22.5,0),('SIDE',50,(0,0,5.8),22.5,0),('BACK',155,(0,0,5.8),22.5,0),('SHOES',38,(0,0,1.1),8,0),('WALK',55,(0,0,5.8),22.5,1)):
    reset();P_idle()
    if w:legs((24,10,-8),(-12,-42,20));arm('R',(.2,-.45,-1),(.1,-.75,-.8));arm('L',(.25,.4,-1),(.12,.25,-1))
    pb['head']['mouthSmile']=.5;up();cam(co,ctr,d,az,.9 if n=='SHOES' else .3);s.render.filepath='/home/claude/toon/_p.png';bpy.ops.render.render(write_still=True);ims.append(Image.open('/home/claude/toon/_p.png').convert('RGB'))
o=Image.new('RGB',(3000,800))
for i,im in enumerate(ims):o.paste(im,(i*600,0))
o.save('/home/claude/toon/fsh.png')
