exec(open('/home/claude/ep1/gest.py').read())
SH.clear()
def d1():
    visible('RM');prop('R',[]);prop('M',['meter_']);place('R',18.1,-7.4,26);place('M',23.5,-8.2,-50);trolley(0,0,0,False)
    for n,f in(('inst',R_innostand),('scr',G_scratch),('open',G_open),('p0',G_press0),('press',G_press),('c0',G_cut0),('cut',G_cut),('thumb',G_thumb)):cap('R',n,f)
    cap('M','stare',M_stare);cap('M','idle',M_idle);cap('M','hip',M_hip)
cA=lerpcam(24.0,28.9,((20.6,-7.8,8.0),22.0,4,.4),((20.4,-7.8,8.3),20.4,6,.3))
def g1(t):
    act_f=[(23.9,dict(browSad=.9,lookDown=.4)),(24.5,dict(browSad=1,lookDown=.5)),(25.6,dict(browSad=.5,lookLeft=.5)),(25.95,dict(browUp=.7,mouthSmile=.5,lookLeft=.5)),(28.0,dict(browUp=.8,mouthSmile=.9,lookLeft=.5)),(28.9,dict(mouthSmile=1,browUp=.7,lookLeft=.5))]
    perform('R',t,[(23.5,'inst'),(24.45,'scr',.5),(25.62,'inst',.5),(25.98,'open',.34),(26.42,'p0',.28),(26.72,'press',.24),(27.10,'c0',.30),(27.42,'cut',.26),(28.12,'thumb',.42)],act_f,[24.3,25.6,27.0,28.7],1.,beats='R' if t<25.5 else 'LR',glance=[(25.7,29.5,9)])
    perform('M',t,[(23.5,'idle'),(25.0,'stare',.8),(28.6,'hip',.6)],[(23.9,dict(blink=.15,lookRight=.5)),(26.6,dict(blink=.1,squint=.35,lookRight=.5)),(27.5,dict(browUp=.5,blink=.05,lookRight=.5)),(28.5,dict(squint=.5,browAngry=.3,lookRight=.5))],[25.1,26.9,28.4],0,sway=.7);cA(t)
SH.append((24.0,28.9,d1,g1))
def d2():
    visible('RMKS');prop('R',[]);prop('M',['meter_']);prop('S',['clip_']);trolley(0,0,0,False)
    for k,f in(('M',W_murugan),('R',slouch),('K',W_base),('S',S_idle)):cap(k,'walk',f)
def g2(t):
    d=math.radians(-62)
    walk('M',t,(34.5,-8.6),d,1.25,.92,t0=28.5,armR=1,face=dict(blink=.15),blinks=(30.2,31.9))
    walk('K',t,(38.6,-7.0),d,1.0,.80,t0=28.5,face=dict(browUp=.9,eyeWide=.6,jawOpen=.1),blinks=(29.8,31.3))
    walk('S',t,(40.0,-9.6),d,.95,.77,t0=28.5,armR=1,face=dict(browAngry=.4,eyeWide=.2),blinks=(30.6,))
    walk('R',t,(43.6,-8.0),d,1.35,.98,t0=28.5,slouch_=7,face=dict(browSad=.9,eyeWide=.3,lookDown=.3),blinks=(29.6,31.5))
    m=RIG['M'].location;cam(co,(m.x+1.9,-7.6,6.6),27,-24,1.2)
SH.append((28.9,32.5,d2,g2))
if __name__=='__main__':
    import time
    os.makedirs('/home/claude/ep1/d',exist_ok=True)
    if _a[1]=='test':
        fr=[int(float(x)*24) for x in _a[2].split(',')];run(fr,'/home/claude/ep1/d',False);n=min(8,len(fr));o=Image.new('RGB',(n*270,-(-len(fr)//n)*480))
        for i,f in enumerate(fr):o.paste(Image.open(f'/home/claude/ep1/d/{f:04d}.png').convert('RGB').resize((270,480)),(i%n*270,i//n*480))
        o.save('/home/claude/ep1/d.png')
    else:run(range(576,780),'/home/claude/ep1/d')
