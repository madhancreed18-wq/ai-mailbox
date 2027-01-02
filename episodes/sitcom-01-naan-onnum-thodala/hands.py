exec(open('/home/claude/ep1/gest.py').read())
SG=1
def hand(S_,idx=.05,mid=.05,rin=.05,pin=.05,th=.05,spread=0,tx=0,ty=0,tz=0):
    """finger curls 0 open .. .6 closed; spread degrees; thumb swing tx/ty/tz in its own frame"""
    for n,c in(('index',idx),('middle',mid),('ring',rin),('pinky',pin)):pb[f'f_{n}.01_master.{S_}'].scale=(1,1-(c if c<0 else .58*c),1)
    pb[f'thumb.01_master.{S_}'].scale=(1,1-th,1);up()
    q=1 if S_=='L' else -1
    for n,k,c in(('index',1.,idx),('middle',.25,mid),('ring',-.45,rin),('pinky',-1.1,pin)):
        b=pb[f'f_{n}.01_master.{S_}'];b.rotation_mode='QUATERNION';b.rotation_quaternion=Quaternion((0,0,1),math.radians(q*k*spread))@Quaternion((1,0,0),math.radians(SG*84*max(0,c)))
    b=pb[f'thumb.01_master.{S_}'];b.rotation_mode='QUATERNION';b.rotation_quaternion=Quaternion((1,0,0),math.radians(tx))@Quaternion((0,1,0),math.radians(q*ty))@Quaternion((0,0,1),math.radians(q*tz));up()
_c=dict(mid=.97,rin=.98,pin=.98)
SHAPE=dict(open=dict(idx=-.14,mid=-.14,rin=-.13,pin=-.12,th=-.10,spread=12),relax=dict(idx=.06,mid=.10,rin=.14,pin=.18,th=.05,spread=2),point=dict(idx=-.13,th=.42,ty=28,**_c),fist=dict(idx=.97,th=.46,ty=34,**_c),hold=dict(idx=.52,mid=.54,rin=.56,pin=.58,th=.30,ty=12),press=dict(idx=-.05,th=.34,ty=20,**_c),thumb=dict(idx=.97,th=-.16,ty=-14,**_c),two=dict(idx=-.13,mid=-.13,rin=.97,pin=.98,th=.44,ty=34,spread=12),pinch=dict(idx=.42,mid=.20,rin=.10,pin=.02,th=.34,ty=16,spread=7))
if __name__=='__main__' and _a[1]=='shapes':
    for k in KIDS:
        for o in KIDS[k]:o.hide_render=True
    for o in L_+pn+lp+PED+TR:o.hide_render=True
    visible('K');place('K',0,-20,0);T={k:float(v) for k,v in(x.split('=') for x in _a[2:])};ims=[]
    s.render.resolution_x=300;s.render.resolution_y=300
    for n,f in SHAPE.items():
        g=dict(f)
        pass
        use('K');reset();P_idle();arm('R',(.3,-.35,-.9),(.1,-.3,1),(.05,-.1,1));hand('R',**g)
        W_=rig.matrix_world@((pb['hand_fk.R'].head+pb['DEF-f_middle.03.R'].tail)/2)
        for az in(-20,70,160):cam(co,W_,3.6,az,.15);s.render.filepath='/home/claude/ep1/_h.png';bpy.ops.render.render(write_still=True);im=Image.open('/home/claude/ep1/_h.png').convert('RGB');ImageDraw.Draw(im).text((6,4),n,fill=(0,0,0));ims.append(im)
    o=Image.new('RGB',(9*200,3*200))
    for i,m in enumerate(ims):o.paste(m.resize((200,200)),(i%9*200,i//9*200))
    o.save('/home/claude/ep1/h.png')
