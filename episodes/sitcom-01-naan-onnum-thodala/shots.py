exec(open('/home/claude/ep1/stage.py').read())
# ---- poses
def tipL(k,p):return RIG[k].matrix_world.inverted()@Vector(p)
def R_call():
    slouch();rot('head',x=-2,z=6,y=3);h=pb['head'];T=h.matrix@h.bone.matrix_local.inverted()@Vector((-.92,-.42,10.62));reach('R',T,(.10,.10,1),(-.75,-.5,-1),all=.30,index=.25,thumb=.15)
def R_call2():
    R_call();rot('chest',x=5);rot('head',x=9,z=16)
def R_inno():
    R_shrug()
def R_innostand():
    slouch();rot('head',z=10)
def R_shy():
    slouch();h=pb['head'];T=h.matrix@h.bone.matrix_local.inverted()@Vector((.72,.55,10.15));reach('L',T,(-.2,.45,.85),(.9,.15,-.5),all=.35,thumb=.1);rot('head',x=8,z=-14,y=-6)
def R_proud():
    P_idle();rot('chest',x=-3);arm('L',(.20,-.30,-.95),(.02,-.85,.45),(.0,-.95,.25));fingers('L',all=.15);rot('head',y=8,x=-4)
def R_cas():
    P_idle();rot('chest',y=-3);rot('head',y=9,x=-3);arm('L',(.30,-.25,-.92),(.35,-.80,.35),(.55,-.75,.15));fingers('L',all=.08)
def K_type():
    P_idle()
    for S_ in'LR':arm(S_,(.10,-.25,-.95),(-.12,-.96,-.10),(-.12,-.97,-.20));fingers(S_,all=.25)
    rot('head',x=12)
def K_boast():
    P_idle();arm('L',(.10,-.25,-.95),(-.12,-.96,-.10),(-.12,-.97,-.20));fingers('L',all=.25);rot('head',x=-4,z=12);rot('chest',x=-4);h=pb['head'];T=h.matrix@h.bone.matrix_local.inverted()@Vector((-.01,-1.03,10.30));reach('R',T,(.50,-.10,.86),(-.7,-.1,-1),all=.62,index=.04,thumb=.25)
def K_point():
    K_type();rot('head',x=-16,z=14);arm('R',(.15,-.35,-.9),(.25,-.55,.80),(.15,-.25,1));fingers('R',all=.6,index=.03,thumb=.25)
def K_stun():
    P_idle();rot('head',x=3,z=12);arm('R',(.10,-.3,-.95),(-.05,-.8,.5),(-.1,-.6,.8));fingers('R',all=.1)
def S_talk():
    S_idle();rot('head',z=-12,x=2);arm('L',(.16,-.40,-.88),(.10,-.75,.62),(.10,-.55,.80));fingers('L',all=.20,thumb=.05)
def S_write():
    S_read();rw=pb['hand_fk.R'].head;reach('L',(-.35,-1.75,7.35),(-.75,.10,-.15),(.9,-.1,-1),all=.45,index=.25,thumb=.35);rot('head',x=6,z=6)
def S_look():
    S_idle();rot('head',z=-22,x=-2)
def M_cross():
    M_idle();rot('head',x=2)
def M_side():
    M_idle();rot('head',z=-26,x=4)
def M_tell():
    M_idle();arm('L',(.16,-.38,-.9),(.06,-.72,.70),(.02,-.30,.95));fingers('L',all=.62,index=.03,thumb=.3)
def M_down():
    M_idle();rot('head',x=10)
def M_press(tip,hd,roll=0,**f):
    def g():
        P_idle();reach('L',tipL('M',tip),hd_(hd),hd_((.3,-.5,-1)),**f)
        if roll:aim('hand_fk.L',pb['hand_fk.L'].matrix.col[1].to_3d(),roll)
    return g
def hd_(v):return RIG['M'].matrix_world.to_3x3().inverted()@Vector(v)
SH=[]
def shot(a,b,setup_,frame):SH.append((a,b,setup_,frame))
GX,GY=18.2,-7.2
def lerpcam(ta,tb,A,B):
    def f(t):
        u=ease((t-ta)/(tb-ta));m=lambda x,y:x+(y-x)*u;cam(co,[m(x,y) for x,y in zip(A[0],B[0])],m(A[1],B[1]),m(A[2],B[2]),m(A[3],B[3]))
    return f
calm=dict(browUp=.1)
# 1 Raju on the phone, dead line and red beacon behind him
def s1():
    visible('R');prop('R',['phone_']);place('R',19.3,-8.2,6);trolley(0,0,0,False);cap('R','call',R_call);cap('R','call2',R_call2)
c1=lerpcam(0,5.1,((20.2,-8.0,9.0),16.5,-8,.5),((19.9,-8.0,9.9),11.5,-12,.2))
def f1(t):
    act('R',t,[(0,'call'),(2.7,'call'),(3.15,'call2'),(6,'call2')],[(0,dict(eyeWide=1,browUp=.9,browSad=.5)),(2.8,dict(eyeWide=1,browUp=.8,browSad=.7)),(3.2,dict(eyeWide=.6,browSad=1,lookRight=.7)),(4.2,dict(eyeWide=.8,browSad=1,lookLeft=.7))],[1.5,2.95,4.6]);c1(t)
shot(0,5.1,s1,f1)
# 2 Murugan has arrived
def s2():
    visible('RM');prop('R',['phone_']);prop('M',['meter_']);place('R',18.5,-7.6,38);place('M',23.2,-8.4,-34);trolley(0,0,0,False);cap('R','inst',R_innostand);cap('M','idle',M_idle);cap('M','down',M_down);cap('R','idle',R_idle)
c2=lerpcam(5.1,7.6,((20.9,-8,7.9),22.5,2,.5),((20.9,-8,8.2),21,0,.4))
def f2(t):
    act('R',t,[(5,'idle'),(6.9,'idle'),(7.3,'inst')],[(5,dict(browSad=.9,eyeWide=.5)),(7.0,dict(browSad=.9,eyeWide=.6)),(7.35,dict(browUp=.8,eyeWide=.9,lookLeft=.5))],[5.6,7.1]);act('M',t,[(5,'down'),(5.6,'down'),(5.95,'idle')],[(5,dict(blink=.35)),(5.9,dict(blink=.1,squint=.3))],[5.5,7.45],.5);c2(t)
shot(5.1,7.6,s2,f2)
# 3 "naan onnum thodala"
def s3():
    visible('R');prop('R',[]);place('R',18.4,-7.6,14);trolley(0,0,0,False);cap('R','inno',R_inno);cap('R','inst',R_innostand)
c3=lerpcam(7.6,9.7,((18.5,-7.6,9.3),14.6,8,.1),((18.5,-7.6,9.45),13.4,8,.1))
def f3(t):
    act('R',t,[(7.5,'inst'),(7.72,'inst'),(8.05,'inno'),(9.45,'inno'),(9.75,'inst')],[(7.5,dict(browUp=.8,eyeWide=.9)),(8.0,dict(browUp=1,eyeWide=.9,browSad=.4)),(9.35,dict(browUp=1,eyeWide=.9,browSad=.5)),(9.6,dict(browUp=.5,eyeWide=.6,lookRight=.9,mouthPress=.5))],[8.6],1.4);c3(t)
shot(7.6,9.7,s3,f3)
# 4 Karthik and Selvi at the panel
def s4():
    visible('KS');prop('S',['clip_']);place('K',30.6,-7.2,16);place('S',34.6,-7.7,-20);trolley(29.9,-9.7,.28+math.pi);cap('K','type',K_type);cap('K','boast',K_boast);cap('K','point',K_point);cap('S','idle',S_look);cap('S','talk',S_talk)
c4=lerpcam(9.7,16.1,((32.7,-7.6,8.2),22.0,4,.9),((32.9,-7.6,8.5),20.0,0,.7))
def f4(t):
    act('K',t,[(9.6,'type'),(9.95,'boast'),(11.2,'boast'),(11.7,'point'),(13.1,'point'),(13.6,'type'),(17,'type')],[(9.6,{}),(10,dict(mouthSmile=.5,browUp=.6)),(11.7,dict(browUp=.9,mouthSmile=.3,lookLeft=.4)),(13.2,dict(mouthSmile=.8,browUp=.5)),(14.2,dict(mouthSmile=.5,lookLeft=.6))],[10.9,12.6,14.6])
    act('S',t,[(9.6,'idle'),(13.1,'idle'),(13.5,'talk'),(15.7,'talk'),(16.2,'idle')],[(9.6,dict(browSad=.3)),(12.9,dict(browUp=.5,eyeWide=.3)),(13.4,dict(browAngry=.35,eyeWide=.2)),(15.9,dict(browAngry=.3))],[10.6,13.15,15.3]);c4(t)
shot(9.7,16.1,s4,f4)
# 5a Murugan notices
def s5():
    visible('M');prop('M',['meter_']);place('M',25.9,-7.9,0);trolley(0,0,0,False);cap('M','idle',M_idle);cap('M','side',M_side)
c5=lerpcam(16.1,17.3,((25.5,-7.9,9.2),11.4,-6,.1),((25.4,-7.9,9.3),10.8,-6,.1))
def f5(t):
    act('M',t,[(16,'idle'),(16.45,'idle'),(16.8,'side'),(18,'side')],[(16,dict(blink=.15)),(16.35,dict(blink=.1)),(16.5,dict(lookRight=1,browUp=.2)),(17.3,dict(lookRight=.8,lookDown=.4,browUp=.5))],[16.25],.3);c5(t)
shot(16.1,17.3,s5,f5)
# 5b insert: twist, pop, start
MA=(CX+3.15,CY-.75,-100);MB=(CX+1.35,CY-1.85,-104)
def s6():
    visible('M');prop('M',[]);place('M',*MA);trolley(0,0,0,False);bpy.context.view_layer.update()
    k0=EC+Vector((0,-.50,0))
    cap('M','away',M_press(k0+Vector((1.3,-1.5,-.6)),(-.80,.45,-.1),all=.25,thumb=.1));cap('M','grab',M_press(k0+Vector((-.10,-.05,.16)),(-.80,.50,-.25),all=.34,index=.30,thumb=.25));cap('M','twist',M_press(k0+Vector((-.10,-.05,.16)),(-.80,.50,-.25),35,all=.34,index=.30,thumb=.25))
    place('M',*MB);bpy.context.view_layer.update()
    st=Vector((CX-1.05,CY-.5-.88,4.98+.021*SB));cap('M','aimst',M_press(st+Vector((.15,-.55,.1)),(-.72,.66,-.15),all=.62,index=.04,thumb=.3));cap('M','push',M_press(st+Vector((0,-.02,0)),(-.72,.66,-.15),all=.62,index=.04,thumb=.3))
c6=lerpcam(17.3,20.2,((CX+.95,CY,5.75),9.6,-20,1.2),((CX-.05,CY,5.75),10.4,-12,1.2))
def f6(t):
    u=ease((t-18.95)/.5);place('M',*[a+(b-a)*u for a,b in zip(MA,MB)])
    act('M',t,[(17.2,'away'),(17.45,'away'),(17.95,'grab'),(18.3,'grab'),(18.72,'twist'),(18.95,'twist'),(19.4,'aimst'),(19.70,'push'),(19.86,'push'),(20.2,'aimst')],[(0,{})],[],0);c6(t)
shot(17.3,20.2,s6,f6)
# 6 everybody frozen, line runs behind
def s7():
    visible('RKS');prop('R',[]);prop('S',['clip_']);place('R',26.4,-6.6,8);place('K',29.5,-8.0,-4);place('S',32.5,-7.0,-14);trolley(0,0,0,False);cap('R','inst',R_innostand);cap('K','stun',K_stun);cap('S','look',S_look)
c7=lerpcam(20.2,21.5,((29.5,-7,8.2),25.5,0,.9),((29.5,-7,8.4),24.0,0,.8))
def f7(t):
    act('R',t,[(20,'inst')],[(20,dict(eyeWide=1,browUp=1)),(20.8,dict(eyeWide=1,browUp=1,lookRight=.9,mouthPress=.6))],[21.2],.3);act('K',t,[(20,'stun')],[(20,dict(eyeWide=.9,browUp=1,jawOpen=.35))],[20.9],.3);act('S',t,[(20,'look')],[(20,dict(eyeWide=.9,browUp=.9,jawOpen=.2)),(20.9,dict(eyeWide=.4,browAngry=.6,lookRight=.7))],[20.6],.3);c7(t)
shot(20.2,21.5,s7,f7)
# 7 "idha yaaru azhuthunadhu?"
def s8():
    visible('M');prop('M',['meter_']);place('M',25.9,-7.9,-8);trolley(0,0,0,False);cap('M','stare',M_stare);cap('M','idle',M_idle)
c8=lerpcam(21.5,24.1,((25.9,-7.9,9.2),12.0,-4,.1),((25.9,-7.9,9.5),9.6,-4,.0))
def f8(t):
    act('M',t,[(21.4,'idle'),(21.7,'stare'),(25,'stare')],[(21.4,dict(blink=.15)),(21.8,dict(squint=.45,browAngry=.25)),(24,dict(squint=.5,browAngry=.35))],[21.65,23.95],.35);c8(t)
shot(21.5,24.1,s8,f8)
# 8 Raju confesses, proudly
def s9():
    visible('R');prop('R',[]);place('R',18.4,-7.6,14);trolley(0,0,0,False);cap('R','shy',R_shy);cap('R','proud',R_proud);cap('R','inst',R_innostand)
c9=lerpcam(24.1,28.9,((18.8,-7.6,9.1),14.4,8,.1),((18.9,-7.6,9.2),13.6,4,.1))
def f9(t):
    act('R',t,[(24,'inst'),(24.4,'shy'),(25.45,'shy'),(25.9,'proud'),(27.7,'proud'),(28.1,'proud')],[(24,dict(browSad=.9,lookDown=.5)),(24.5,dict(browSad=1,lookDown=.6,mouthWide=.3)),(25.5,dict(browSad=.5)),(25.95,dict(browUp=.7,mouthSmile=.6)),(28.0,dict(browUp=.8,mouthSmile=.9)),(28.8,dict(mouthSmile=1,browUp=.7))],[24.3,25.55,27.2,28.75],1.2);c9(t)
shot(24.1,28.9,s9,f9)
# 9 Murugan explains, tired
def s10():
    visible('M');prop('M',['meter_']);place('M',25.9,-7.9,-6);trolley(0,0,0,False);cap('M','idle',M_idle);cap('M','tell',M_tell);cap('M','down',M_down)
c10=lerpcam(28.9,34.9,((25.9,-7.9,8.9),13.6,-10,.2),((25.9,-7.9,9.1),12.4,-4,.2))
def f10(t):
    act('M',t,[(28.8,'idle'),(29.15,'down'),(29.7,'down'),(30.0,'idle'),(31.5,'idle'),(31.85,'tell'),(33.6,'tell'),(34.3,'idle')],[(28.8,dict(blink=.1)),(29.2,dict(blink=.95,browSad=.3)),(29.75,dict(blink=.9,browSad=.3)),(30.0,dict(blink=.1,browAngry=.2)),(31.8,dict(browUp=.4)),(34,dict(blink=.2))],[30.55,32.6,34.5],.5);c10(t)
shot(28.9,34.9,s10,f10)
# 10 Selvi and the report
def s11():
    visible('S');prop('S',['clip_']);place('S',33.0,-7.6,-10);trolley(0,0,0,False);cap('S','write',S_write);cap('S','look',S_look)
c11=lerpcam(34.9,37.0,((32.9,-7.6,8.5),11.8,-10,.3),((32.9,-7.6,8.6),11.2,-10,.3))
def f11(t):
    act('S',t,[(34.8,'write'),(36.3,'write'),(36.8,'look')],[(34.8,dict(lookDown=.9,browAngry=.2)),(36.25,dict(lookDown=.7,browAngry=.3)),(36.6,dict(browUp=.5,lookRight=.5))],[35.0,36.45]);c11(t)
shot(34.9,37.0,s11,f11)
# 11 the punch line
def s12():
    visible('R');prop('R',['phone_']);place('R',18.4,-7.6,16);trolley(0,0,0,False);cap('R','cas',R_cas);cap('R','idle',R_idle)
c12=lerpcam(37.0,39.2,((18.4,-7.6,9.4),12.0,6,.1),((18.4,-7.6,9.6),10.8,6,.1))
def f12(t):
    act('R',t,[(36.9,'idle'),(37.3,'cas'),(38.9,'cas'),(39.2,'idle')],[(36.9,dict(blink=.1)),(37.3,dict(browUp=.6,mouthSmile=.35)),(39,dict(browUp=.4,mouthSmile=.6))],[37.1,38.2],1.);c12(t)
shot(37.0,39.2,s12,f12)
# 12 the stare
def s13():
    visible('M');prop('M',['meter_']);place('M',25.9,-7.9,0);trolley(0,0,0,False);cap('M','idle',M_idle);cap('M','stare',M_cross)
c13=lerpcam(39.0,41.4,((25.9,-7.9,9.3),11.0,0,.0),((25.9,-7.9,9.75),6.4,0,.0))
def f13(t):
    act('M',t,[(39,'stare')],[(39,dict(blink=.1)),(39.9,dict(blink=.1)),(40.1,dict(lookRight=.9,squint=.2)),(40.5,dict(lookRight=.9,squint=.2)),(40.7,dict(squint=.35,blink=.05))],[40.6],.15);c13(t)
shot(39.2,41.2,s13,f13)
FPS=24
def run(frames,out,skip=True):
    cur=None
    for f in frames:
        p=f'{out}/{f:04d}.png'
        if skip and os.path.exists(p):continue
        t=f/FPS;S0=next(x for x in SH if x[0]<=t+1e-6<x[1])
        if S0 is not cur:CAPS.clear();S0[2]();cur=S0
        import time as _t;q0=_t.time();world_(t);S0[3](t);up();q1=_t.time();s.render.filepath=p;bpy.ops.render.render(write_still=True);print('T',f,round(q1-q0,2),round(_t.time()-q1,2))
if __name__=='__main__':
    import time
    a=sys.argv
    if a[1]=='test':
        ts=[float(x) for x in a[2].split(',')];os.makedirs('/home/claude/ep1/t',exist_ok=True);s.render.resolution_x=360;s.render.resolution_y=640;s.render.resolution_x=int(os.environ.get('RX',360));s.render.resolution_y=int(os.environ.get('RX',360))*16//9;t0=time.time()
        fr=[int(x*FPS) for x in ts];run(fr,'/home/claude/ep1/t',False);print('SEC/FRAME',(time.time()-t0)/len(fr))
        n=min(6,len(fr));o=Image.new('RGB',(n*360,-(-len(fr)//n)*640))
        for i,f in enumerate(fr):o.paste(Image.open(f'/home/claude/ep1/t/{f:04d}.png').convert('RGB').resize((360,640)),(i%n*360,i//n*640))
        o.save('/home/claude/ep1/t.png')
    else:
        os.makedirs('/home/claude/ep1/fr',exist_ok=True);run(range(int(a[1]),int(41.2*FPS),int(a[2])),'/home/claude/ep1/fr')
