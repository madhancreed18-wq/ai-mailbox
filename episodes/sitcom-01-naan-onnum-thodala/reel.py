exec(open('/home/claude/ep1/hands.py').read().split("if __name__=='__main__'")[0])
for k in KIDS:
    use(k)
    for n in('index','middle','ring','pinky'):
        for S_ in 'LR':pb[f'f_{n}.01_master.{S_}'].rotation_mode='QUATERNION'
    for S_ in 'LR':pb[f'thumb.01_master.{S_}'].rotation_mode='QUATERNION'
def H(S_,n):hand(S_,**SHAPE[n])
def base():
    P_idle();H('L','relax');H('R','relax')
def A_point():
    base();arm('R',(.12,-.50,-.86),(-.24,-.80,.55),(-.62,-.70,.36));H('R','point');rot('chest',z=8);rot('head',z=24)
def A_grab0():
    base();arm('R',(.16,-.45,-.88),(.02,-.60,.80),(-.02,-.25,.97),tf=50,th=35);H('R','open');rot('head',x=-2,z=-8)
def A_close():
    A_grab0();H('R','fist');rot('head',x=3,z=-8)
def A_stop():
    base();arm('R',(.14,-.66,-.74),(.0,-.80,.60),(.0,-.28,.96),tf=50,th=40);H('R','open');rot('chest',x=-3);rot('head',x=-3)
def A_reach():
    base()
    for S_ in 'LR':arm(S_,(.10,-.50,-.86),(-.02,-.97,-.24),(-.10,-.99,-.05));H(S_,'open')
    rot('chest',x=9);rot('head',x=14)
def A_hold():
    base()
    for S_ in 'LR':arm(S_,(.16,-.30,-.94),(-.10,-.97,.20),(-.20,-.97,.14));H(S_,'hold')
    rot('chest',x=-5);rot('head',x=4)
def A_come0():
    base();arm('R',(.12,-.48,-.87),(.0,-.72,.69),(.0,-.62,.78),tf=-60,th=-35);H('R','open');rot('head',y=-6)
def A_come1():
    A_come0();hand('R',idx=.62,mid=.66,rin=.68,pin=.70,th=.05,spread=3)
def A_one():
    base();arm('R',(.14,-.42,-.90),(.02,-.50,.86),(.0,-.15,.99),tf=50,th=35);H('R','point')
def A_two():
    A_one();H('R','two');rot('head',y=5)
def A_up():
    base();arm('R',(.16,-.55,-.82),(-.10,-.93,.36),(-.25,-.95,.18));H('R','thumb');rot('head',y=8,x=-3);rot('chest',x=-3)
def A_hit0():
    base();arm('L',(.10,-.42,-.90),(-.45,-.86,.25),(-.62,-.76,.10),th=-70);H('L','open');arm('R',(.35,-.20,-.91),(.02,-.62,.78),(-.10,-.55,.83));H('R','fist')
def A_hit1():
    A_hit0();arm('R',(.14,-.42,-.90),(-.74,-.66,.12),(-.80,-.58,-.02));rot('chest',x=6);rot('head',x=8)
def A_pinch():
    base();rot('head',x=3);h=pb['head'];R=h.matrix@h.bone.matrix_local.inverted();H('R','pinch');reach('R',R@Vector((-.50,-.98,10.28)),(.35,-.25,.90),(-.75,-.2,-1),all=.1);H('R','pinch')
def A_press0():
    base();arm('R',(.16,-.30,-.94),(.0,-.86,.50),(.0,-.96,.26));H('R','press');rot('head',x=5)
def A_press1():
    A_press0();arm('R',(.06,-.86,-.50),(.0,-.99,.06),(.0,-1,.0));rot('chest',x=7,z=9);rot('head',x=5,z=-8)
# name, label, list of (time offset, pose, move time), face
ACT=[('point','POINT',[(.50,A_point,.40),(1.15,A_point,.3)],dict(browUp=.5,jawOpen=.15,lookLeft=.6)),
('close','CLOSE',[(.45,A_grab0,.38),(.80,A_close,.22),(1.25,A_close,.3)],dict(browAngry=.5,mouthFrown=.3)),
('hold','HOLD',[(.50,A_reach,.42),(.95,A_hold,.42),(1.75,A_hold,.3)],dict(mouthSmile=.5,browUp=.3)),
('press','PRESS',[(.42,A_press0,.34),(.72,A_press1,.22),(1.0,A_press0,.22)],dict(eyeWide=.3,browUp=.4)),
('stop','STOP',[(.45,A_stop,.34),(1.2,A_stop,.3)],dict(browAngry=.6,jawOpen=.35)),
('come','INGA VAA',[(.45,A_come0,.38),(.68,A_come1,.18),(.90,A_come0,.18),(1.12,A_come1,.18),(1.34,A_come0,.18)],dict(mouthSmile=.5,browUp=.5)),
('count','ONNU... RENDU',[(.45,A_one,.36),(.80,A_one,.2),(1.05,A_two,.22),(1.5,A_two,.2)],dict(browUp=.5,jawOpen=.2)),
('fix','KANNAADI',[(.50,A_pinch,.42),(1.15,A_pinch,.3)],dict(mouthSmile=.4)),
('hit','ADICHU SOLRADHU',[(.45,A_hit0,.36),(.66,A_hit1,.16),(.90,A_hit0,.20),(1.10,A_hit1,.16),(1.4,A_hit1,.2)],dict(browAngry=.7,jawOpen=.4)),
('up','THUMBS UP',[(.50,A_up,.40),(1.4,A_up,.3)],dict(mouthSmile=1,browUp=.5))]
KEYS=[(0,'base')];FC=[(0,{})];LAB=[];HB=None;t_=.25
for n,lb,ks,fc in ACT:
    for o,f,d in ks:KEYS.append((t_+o,f.__name__,d))
    FC+=[(t_+.05,{}),(t_+.40,fc),(t_+ks[-1][0],fc)];LAB.append((t_+.05,t_+ks[-1][0]+.25,lb))
    if n=='hold':HB=(t_+.50,t_+ks[-1][0]+.30)
    t_+=ks[-1][0]+.18
KEYS.append((t_+.35,'base',.4));FC.append((t_+.4,dict(mouthSmile=.5)));END=t_+.7;json.dump(dict(end=END,lab=LAB),open('/home/claude/ep1/reel.json','w'))
CBX=box_('heldbox',(0,0,-50),(1.15,.95,.85),CT,.03);CT2=box_('heldtape',(0,0,-50),(1.17,.2,.86),TP,0);CT2.parent=CBX;CT2.location=(0,0,.005)
for k,v in list(SEGS.items()):SEGS[k]=[]
SH.clear()
def r1():
    visible('K');place('K',29.0,-8.0,0);trolley(0,0,0,False);cap('K','base',base)
    for n,_,ks,_f in ACT:
        for o,f,d in ks:cap('K',f.__name__,f)
    global BW
    use('K');reset();A_hold();m=rig.matrix_world;BW=((m@pb['DEF-f_middle.01.L'].head-m@pb['DEF-f_middle.01.R'].head).length-.42)/1.15;print('BW',BW)
BW=1.
def rf(t):
    perform('K',t,KEYS,FC,[1.3,3.3,5.2,7.6,9.6,11.6,13.2],0,beats='',sway=.8)
    if HB[0]-.05<=t<=HB[1]:
        m=rig.matrix_world;a=m@pb['DEF-f_middle.01.L'].head;b=m@pb['DEF-f_middle.01.R'].head;CBX.location=(a+b)/2+Vector((0,-.28,.12));CBX.rotation_euler=(0,0,math.atan2((a-b).y,(a-b).x));CBX.scale=(min(1,max(.05,(t-HB[0]+.05)/.05)),)*3 if 0 else (BW,1,1);CBX.hide_render=CT2.hide_render=False
        if t>HB[1]-.22:CBX.location.z-=9*(t-HB[1]+.22)**2*3
    else:CBX.hide_render=CT2.hide_render=True
    cam(co,(29.0,-8,8.5),14.6,-10+6*math.sin(t*.4),.3)
_w=world_
def world_(t):_w(t+21 if t<20 else t)
SH.append((0,END+.1,r1,rf))
if __name__=='__main__':
    os.makedirs('/home/claude/ep1/rl',exist_ok=True);print('END',END)
    if _a[1]=='test':
        T_=[t for t in(0,)]+[KEYS[i][0]+.04 for i in range(1,len(KEYS)-1)];fr=sorted({int(x*24) for x in T_});s.render.resolution_x=300;s.render.resolution_y=533;run(fr,'/home/claude/ep1/rl',False);n=9;o=Image.new('RGB',(n*220,-(-len(fr)//n)*391))
        for i,f in enumerate(fr):im=Image.open(f'/home/claude/ep1/rl/{f:04d}.png').convert('RGB').resize((220,391));ImageDraw.Draw(im).text((5,5),f'{f/24:.2f}',fill=(0,0,0));o.paste(im,(i%n*220,i//n*391))
        o.save('/home/claude/ep1/rl.png')
    else:run(range(int(END*24)),'/home/claude/ep1/rl')
