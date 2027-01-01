T,O,G,Y,R,B,PU=(20,184,166),(249,115,22),(34,197,94),(250,204,21),(239,68,68),(59,130,246),(168,85,247)
fl=lambda t,k=8:int(t*k)
tv=lambda t:['72.4','72.6','72.5','72.3'][int(t*.8)%4]
ROOM={'vw00':lambda t:('mimic',fl(t)%320,tv(t)),'vw01':lambda t:('trends',fl(t,6)%400),'vw10':lambda t:('line',1,fl(t,6)%400,(20,190,172),tv(t),'1500'),'vw11':lambda t:('line',2,20+fl(t,6)%400,(58,134,255),'68.1','1500'),'vw12':lambda t:('line',3,40+fl(t,6)%400,(250,128,34),'70.9','960'),
 'mon1':lambda t:('mimic',fl(t)%320,tv(t)),'mon2':lambda t:('line',1,fl(t,6)%400,(20,190,172),tv(t),'1500'),'mon3':lambda t:('trends',fl(t,6)%400)}
SL=[('line1/temp','72.4'),('line1/speed','1500'),('line2/temp','68.1'),('line2/speed','1500'),('line3/temp','70.9'),('line3/motor','ON')]
def slots(act=None,t0=0,t1=0,vals=True,ret=False,only=None):
    d={}
    for i,(n,v) in enumerate(SL):
        d[f'slot{i}_broker']=(lambda t,i=i,n=n,v=v:('slot',n,v if (vals or (i==act and t>=t0)) else '',i==act and t0<=t<=t1,ret and i==act and t>=t0))
    return d
ph=lambda v='72.4',u='°C',tm=None,top='line1/temp':('dash',540,1120,top,v,u,(20,190,172),tm)
tb=lambda v='72.4',u='°C',tm=None,top='line1/temp':('dash',800,960,top,v,u,(20,190,172),tm)
lp=lambda v='1500',u='rpm',top='line2/speed',tm=None,new=False:('dash',1100,640,top,v,u,(58,134,255),tm,new)
MQ={**slots(),'phone':lambda t:ph(),'tablet':lambda t:tb(),'laptop':lambda t:lp()}
YT={**slots(vals=False),'bt_broker':lambda t:('title','YOUTUBE = BROKER') }
BASESCR={**{k:ROOM for k in('env','cabA','cabB','cabC','cab3','ctrl','mon','gwc','mid')},**{k:MQ for k in('mq','pub','brk','subs','phone','lap','pb')},'two':slots(),'twoc':slots(),
 'tree':{'mon':lambda t:('line',1,fl(t,6)%400,(20,190,172),'72.4','1500')},'tree0':{'mon':lambda t:('line',1,fl(t,6)%400,(20,190,172),'72.4','1500')}}
SHOTS=[];CAPS=[]
def sh(t0,p,cam=(1.0,1.08,.5,.5),ev=(),**k):SHOTS.append(dict(t0=t0,p=p,cam=cam,ev=list(ev),**k))
def lab(a,b,t,c,an,dy=0,fz=40):return('lab',a,b,t,c,an,dy,fz)
def pu(a,b,c,col,per=1.0,dur=1.3,dr=1,ln=90):return('pulse',a,b,c,col,per,dur,dr,ln)
def arc(a,d,A,Bn,txt=None,c='o',h=210,lost=False):return('arc',a,d,A,Bn,c,txt,h,lost)
TE3=lambda a,b:[pu(a,b,'a',T),pu(a+.25,b,'b',T),pu(a+.5,b,'c',T)]
MIX=lambda a,b:[pu(a,b,'a',R),pu(a+.3,b,'b',Y),pu(a+.6,b,'c',PU)]
# ===== hook =====
sh(0,'env',(1.0,1.12,.5,.5))
sh(1.58,'cabA',(1.0,1.1,.5,.5),[lab(1.65,9,'SIEMENS',Y,'pA',-40,54)])
sh(2.75,'cabB',(1.0,1.1,.5,.5),[lab(2.8,9,'MITSUBISHI',Y,'pB',-40,54)])
sh(3.85,'cabC',(1.0,1.1,.5,.5),[lab(3.9,9,'DELTA',Y,'pC',-40,54)])
sh(4.9,'cab3',(1.0,1.06,.5,.5),[lab(4.95,9,'SIEMENS',Y,'pA',-36,38),lab(5.05,9,'MITSUBISHI',Y,'pB',-36,38),lab(5.15,9,'DELTA',Y,'pC',-36,38)])
sh(5.99,'ctrl',(1.0,1.12,.5,.48),[lab(6.7,8.2,'SCADA',G,'scada',-10,56)])
P3=lambda t:('phone',);sh(8.24,'phone',(1.05,1.15,.42,.5),[lab(8.3,10.3,'MANAGER MOBILE',G,'phone',-60,44)],scr={'phone':P3,'tablet':lambda t:('dash',800,960,'LINE 1','72.4','°C',(20,190,172))})
sh(10.35,'env',(1.06,1.14,.44,.46),MIX(10.5,15)+[lab(11.4,14.9,'S7',R,'plcA',-70,42),lab(12.0,14.9,'SLMP',Y,'plcB',-70,42),lab(12.6,14.9,'Modbus',PU,'plcC',-70,42)])
sh(14.98,'mon',(1.0,1.1,.42,.56),scr={'mon1':lambda t:('drivers',1 if t<15.5 else 2 if t<16.1 else 3)})
sh(17.99,'mon',(1.1,1.22,.42,.6),scr={'mon1':lambda t:('drivers',3,t>18.3,int(t*3)%4)})
sh(21.35,'mid',(1.0,1.1,.5,.5),[lab(23.1,25.5,'OPC UA',T,'plcC',-60,60),lab(24.24,25.5,'MQTT',O,'gw',-60,60)])
# ===== OPC UA =====
sh(25.58,'env',(1.0,1.1,.5,.48),[('hl',26.0,30.6,k,T) for k in 'abc']+[lab(25.7,27.5,'OPC UA',T,'gw',-120,64)])
sh(27.58,'mid',(1.02,1.1,.5,.48),[pu(27.7,30.7,k,T,.7,1.2) for k in 'bc']+[lab(28.2,30.6,'same language',T,'gw',-110,46)])
sh(30.69,'cabB',(1.04,1.14,.5,.5),[lab(30.9,33,'OPC UA SERVER',T,'pB',-44,54),('ring',30.9,33,'boxB0',T,10)][:1])
sh(33.03,'ctrl',(1.0,1.06,.5,.48),[lab(33.1,34.1,'CLIENT',B,'scada',-10,56)])
sh(34.19,'env',(1.06,1.14,.46,.46),[pu(34.3,35.3,'b',B,2,.9,-1),pu(35.1,36.6,'b',T,2,1.1),lab(34.2,36.6,'SERVER',T,'plcB',-60,44),lab(34.2,36.6,'CLIENT',B,'scada',20,44),lab(34.35,35.15,'request',B,'gw',-170,38),lab(35.2,36.5,'data',T,'gw',-170,38)])
sh(36.65,'gwc',(1.0,1.1,.5,.48),[lab(36.9,38.3,'no server',R,'pC',-40,44),lab(37.7,39.9,'GATEWAY',T,'gw',-40,50),pu(38.1,39.99,'cg',PU,.7,.9),pu(38.7,39.99,'gs',T,.7,.9)])
sh(39.99,'tree0',(1.15,1.2,.34,.45),[lab(41.6,43.6,'DATA TREE',Y,'rootT',-10,48)])
sh(42.3,'tree',(1.17,1.24,.34,.47),[lab(42.3,43.6,'DATA TREE',Y,'rootT',-10,48),lab(43.68,51.4,'MACHINE 1',G,'rootT',-10,44)],xf=.45)
sh(44.68,'node',(1.0,1.06,.5,.5),[lab(44.68,47.8,'MACHINE 1',G,'root',0,40),lab(45.06,47.8,'temperature',T,'tempT',0,38),lab(45.88,47.8,'speed',B,'speedT',0,38),lab(46.58,47.8,'motor status',Y,'motorT',0,38)])
sh(47.88,'tree',(1.0,1.06,.5,.5),[lab(48.0,51.4,'MACHINE 1',G,'rootT',-10,36),lab(48.3,51.4,'any brand → same tree',T,'mon',-20,42),arc(48.6,1.1,'temp','monc',None,h=160)][:2])
sh(51.53,'tree',(1.0,1.06,.5,.5),[lab(51.6,53.4,'READ',T,'mon',-20,48),lab(51.6,53.4,'72.4 °C',G,'tempT',-10,38)])
sh(53.52,'node',(1.0,1.1,.5,.52),[lab(53.6,56.9,'read only',R,'tempT',0,38),lab(54.4,56.9,'write OK',G,'speedT',0,38),lab(55.3,56.9,'1200 → 1500 rpm',G,'speedB',40,40)])
sh(56.97,'tree',(1.0,1.03,.5,.5),[lab(57.1,58.95,'asking again & again ✕',R,'mon',-20,42)])
sh(59.09,'tree',(1.03,1.08,.5,.5),[lab(59.15,62.9,'SUBSCRIBE',B,'mon',-20,50),lab(59.3,60.8,'72.4 °C',G,'tempT',-10,38),lab(60.8,61.9,'73.1 °C',Y,'tempT',-10,42),lab(61.9,62.95,'73.8 °C',Y,'tempT',-10,42)],scr={'mon':lambda t:('line',1,fl(t,6)%400,(20,190,172),'72.4' if t<61.5 else '73.1' if t<62.6 else '73.8','1500')})
READ=[('dot',51.75,.9,'temp','monc',T),('dot',53.0,.0,'temp','monc',T)]
sh(63.05,'good',(1.0,1.05,.5,.5),[lab(63.3,65,'72.4 °C',B,'val',0,44)])
sh(65.13,'good',(1.05,1.14,.5,.5),[lab(65.13,69.9,'72.4 °C',B,'val',0,44),lab(65.5,69.9,'quality: GOOD',G,'qua',0,44),lab(68.04,69.9,'time 10:02:15',Y,'tim',0,44)])
sh(69.96,'bad',(1.14,1.2,.5,.5),[lab(69.96,72.7,'quality: BAD',R,'qua',0,52)],xf=.25)
sh(72.81,'sec',(1.0,1.08,.5,.5),[lab(72.9,76.5,'certificate',Y,'cert',0,42),lab(73.7,76.5,'password',T,'pad',-20,42),lab(74.6,76.5,'blocked',R,'unk',-20,46),('x',75.0,76.5,'unkc',46)])
# ===== MQTT =====
sh(76.56,'mq',(1.0,1.05,.5,.5),[lab(76.7,78.1,'MQTT',O,'brk',-50,64)])
CH=lambda t:('player',840,1000,t>80.5)
sh(78.17,'subs',(1.0,1.06,.5,.5),[lab(79.5,81.1,'YOU',G,'phone',-50,46),lab(80.5,81.15,'SUBSCRIBED',T,'tablet',-50,46)],scr={'tablet':CH,'phone':lambda t:('notif',False),'laptop':lambda t:('player',1100,640,False) if 0 else ('notif',False,1100,640)})
sh(81.22,'mq',(1.0,1.05,.5,.5),[lab(81.3,83.8,'CHANNEL',Y,'pub',-50,42),arc(81.4,.9,'pubc','core','new video'),arc(82.4,.9,'core','phc'),arc(82.5,.9,'core','tac'),arc(82.6,.9,'core','lac'),lab(83.2,83.85,'notification',G,'tablet',-50,40)],scr={'bt_broker':lambda t:('title','YOUTUBE'),'phone':lambda t:('notif',t>83.2),'tablet':lambda t:('notif',t>83.3,800,960),'laptop':lambda t:('notif',t>83.4,1100,1100) if 0 else ('notif',False,1100,640),**slots(vals=False)})
sh(83.86,'pub',(1.0,1.08,.5,.5),[lab(83.95,86.4,'CHANNEL',Y,'pub',-60,48),lab(84.5,86.4,"doesn't know who you are",B,'pubc',250,42)])
sh(86.49,'brk',(1.0,1.1,.5,.5),[('ring',87.8,89.9,'core',O,150),lab(88.2,89.85,'BROKER',O,'brk',-50,60)])
sh(89.90,'pub',(1.04,1.12,.5,.5),[lab(90.0,92.1,'PUBLISHER',Y,'pub',-60,54),pu(90.2,92.1,'gb',O,.7,.9)])
sh(92.11,'subs',(1.02,1.1,.5,.5),[lab(92.4,94.8,'SUBSCRIBERS',G,'tablet',-60,54)])
sh(94.88,'pb',(1.0,1.06,.5,.5),[arc(95.1,1.3,'pubc','core','72.4',h=230),lab(95.6,96.85,'TOPIC',Y,'brk',-50,54)])
sh(96.91,'brk',(1.06,1.14,.46,.48),[lab(97.0,98.2,'topic = address',Y,'brk',-50,50),lab(99.1,102.1,'plant1',Y,'s0',-250,44),lab(99.92,102.1,'line1',T,'core',-292,44),lab(100.88,102.1,'temperature',O,'s1',-250,44)],scr=slots(0,98.3,102.2))
sh(102.16,'mq',(1.0,1.05,.5,.5),[arc(102.25,.95,'pubc','core','line1/temp'),arc(103.4,1.0,'s0','phc','72.4'),arc(103.5,1.0,'s0','tac'),lab(104.4,105.9,'subscribed ✔',G,'tablet',-50,40),lab(104.6,105.9,'other topic',B,'laptop',-46,34)],scr={**slots(0,103.1,104.4),'phone':lambda t:ph('72.4' if t<104.35 else '73.1'),'tablet':lambda t:tb('72.4' if t<104.45 else '73.1')})
# QoS
sh(106.0,'mq',(1.0,1.03,.5,.5),[lab(106.1,107.7,'QoS 0 · 1 · 2',Y,'brk',-50,58)])
sh(107.75,'pb',(1.0,1.06,.5,.5),[lab(107.8,111.6,'QoS 0',Y,'brk',-50,58),arc(108.1,1.0,'pubc','core'),arc(109.4,1.4,'pubc','core',None,lost=True),lab(110.35,111.6,'lost – nobody knows',R,'pub',-50,42)])
sh(111.66,'pb',(1.02,1.08,.5,.5),[lab(111.7,115,'QoS 1',Y,'brk',-50,58),arc(112.0,1.0,'pubc','core'),arc(113.2,1.0,'core','pubc','ACK ✔',h=120),lab(114.0,114.95,'received ✔',G,'pub',-50,42)])
sh(114.97,'mq',(1.03,1.07,.55,.5),[lab(115.0,116.8,'QoS 1',Y,'brk',-50,50),arc(115.0,.85,'core','phc'),arc(115.4,.85,'core','phc'),lab(115.9,116.8,'twice!',R,'phone',-50,44)])
sh(116.85,'pb',(1.02,1.08,.5,.5),[lab(116.9,119.8,'QoS 2',Y,'brk',-50,58)]+[arc(117.1+k*.45,.43,*(('pubc','core') if k%2==0 else ('core','pubc')),h=150-60*(k%2)) for k in range(4)]+[lab(118.9,119.8,'exactly once ✔',G,'pub',-50,42)])
# retained
sh(119.82,'pb',(1.0,1.05,.5,.5),[lab(119.9,121.1,'RETAINED MESSAGE',Y,'brk',-50,50),arc(120.0,1.05,'pubc','s0','retain')],scr=slots(0,121.0,121.13,ret=True))
sh(121.13,'brk',(1.06,1.14,.46,.5),[lab(121.3,123.5,'last value kept',Y,'s0',-165,46)],scr=slots(0,121.13,123.6,ret=True))
sh(123.63,'mq',(1.03,1.07,.55,.5),[lab(123.75,126.2,'new dashboard',B,'laptop',-46,40),arc(124.5,.95,'s0','lac','72.4')],scr={**slots(ret=True,act=0),'laptop':lambda t:lp('- -' if t<125.4 else '72.4','°C','line1/temp',None,True)})
sh(126.32,'lap',(1.0,1.1,.56,.5),[lab(126.5,128.0,'old value?',Y,'laptop',-50,52),lab(128.2,130.4,'send time too',G,'laptop',-50,52)],scr={'laptop':lambda t:lp('72.4','°C','line1/temp','10:02:15' if t>128.3 else None,True)})
# last will
OFF=lambda t0:{'phone':lambda t:ph('OFFLINE','gateway') if t>t0 else ph(),'tablet':lambda t:tb('OFFLINE','gateway',None) if t>t0+.1 else tb(),'laptop':lambda t:lp('OFFLINE','gateway') if t>t0+.2 else lp()}
sh(130.52,'pub',(1.0,1.1,.5,.5),[lab(130.6,132.0,'LAST WILL',R,'pub',-60,56),pu(130.6,132.0,'gb',O,.5,.8),('x',132.2,133.8,'pubc',70),lab(132.3,133.8,'internet lost',R,'pub',-60,50)])
sh(133.7,'mq',(1.0,1.05,.5,.5),[('x',133.7,137,'pubc',40),arc(134.1,.95,'core','phc',None,'r'),arc(134.2,.95,'core','tac',None,'r'),arc(134.3,.95,'core','lac',None,'r'),lab(135.1,137,'gateway OFFLINE',R,'tablet',-50,44)],scr=OFF(135.0))
# ===== both =====
sh(137.1,'env',(1.0,1.06,.5,.5),TE3(137.2,138.5))
sh(138.45,'gwc',(1.04,1.14,.58,.46),[lab(138.55,140.1,'EDGE GATEWAY',Y,'gw',-40,54)])
sh(140.17,'gwc',(1.0,1.06,.48,.48),[lab(140.2,142.7,'OPC UA',T,'pC',-40,56),pu(140.3,142.77,'cg',T,.6,1.0),lab(140.2,142.7,'GATEWAY',Y,'gw',-40,40)])
CLD=lambda a,b:[pu(a,b,'gc',O,.8,1.0)]
sh(142.77,'cl',(1.0,1.06,.5,.5),CLD(142.9,145.2)+[lab(142.9,145.1,'MQTT',O,'pub',-50,50),lab(143.6,145.1,'CLOUD BROKER',O,'cloud',-20,46),arc(144.3,.9,'cc','phc')])
sh(145.2,'clph',(1.0,1.1,.5,.5),[arc(145.2,.95,'cc','phc'),arc(146.3,.95,'cc','phc'),lab(145.3,147.9,'MANAGER MOBILE',G,'phone',-50,48)])
sh(148.04,'env',(1.0,1.03,.5,.5))
sh(149.13,'cab3',(1.0,1.06,.5,.5),[lab(149.2,151.5,'SIEMENS',Y,'pA',-36,38),lab(149.5,151.5,'MITSUBISHI',Y,'pB',-36,38),lab(149.8,151.5,'DELTA',Y,'pC',-36,38)]+TE3(149.3,151.6))
sh(151.5,'env',(1.04,1.1,.5,.47),TE3(151.5,154.2)+[lab(151.7,154.1,'OPC UA',T,'gw',-170,52),lab(152.6,154.1,'SCADA',G,'scada',30,44)])
sh(154.13,'cl',(1.0,1.05,.5,.5),CLD(154.2,156.8)+[lab(154.4,156.7,'MQTT',O,'pub',-50,50),arc(155.2,.95,'cc','phc')])
sh(156.77,'mid',(1.04,1.12,.45,.5),[lab(156.9,159.5,'PLC not open to internet ✔',G,'gw',-110,46),pu(156.9,159.6,'cg',T,.8,1.0),pu(157.2,159.6,'gs',T,.8,1.0)])
# ===== summary =====
sh(159.6,'env',(1.0,1.03,.5,.5))
sh(160.88,'mid',(1.0,1.06,.5,.48),[pu(160.9,163.9,k,T,.7,1.2) for k in 'bc'])
sh(163.89,'ctrl',(1.02,1.06,.5,.48));sh(165.52,'tree',(1.0,1.03,.5,.5));sh(166.82,'good',(1.05,1.1,.5,.5))
sh(168.99,'mq',(1.0,1.04,.5,.5),[arc(169.1,.8,'pubc','core'),arc(169.9,.8,'core','phc'),arc(170.0,.8,'core','tac')])
sh(170.98,'mq',(1.04,1.07,.5,.5),[lab(171.0,174,'broker',O,'brk',-50,46),lab(171.6,174,'publisher',Y,'pub',-50,40),lab(172.3,174,'subscriber',G,'tablet',-50,40),lab(173.2,174,'topic',T,'s0',-70,38)])
sh(174.09,'pb',(1.0,1.05,.5,.5),[arc(174.2,.8,'pubc','core'),arc(175.0,.8,'core','pubc','ACK ✔',h=120)])
sh(176.43,'brk',(1.05,1.1,.48,.5),scr=slots(0,176.5,177.7,ret=True))
sh(177.72,'pub',(1.0,1.03,.5,.5),[('x',177.8,178.6,'pubc',70)])
sh(178.56,'gwc',(1.0,1.08,.5,.48),[pu(178.6,181.3,'cg',T,.7,1.0),pu(178.9,181.3,'gs',O,.7,1.0)])
# ===== problem =====
sh(181.33,'two',(1.0,1.04,.5,.5))
GL=lambda a,b:[lab(a,b,'LINE 1',Y,'g1',-50,42),lab(a,b,'LINE 2',Y,'g2',-50,42)]
def on(a,b,c):return[('hl',a,b,c,G),pu(a,b,c,O,.6,.8)]
sh(182.96,'twoc',(1.0,1.06,.48,.5),GL(183.2,185.5))
sh(185.5,'two',(1.0,1.04,.5,.5),GL(185.5,188)+on(185.7,188,'g1')+on(185.9,188,'g2')+[lab(186.2,188,'same broker',O,'brk',-50,46)])
OFFL=lambda a,b,g:[lab(a,b,'disconnected',R,g,-50,42),('x',a,b,g+'c',40)]
OK=lambda a,b,g:[lab(a,b,'connected ✔',G,g,-50,42)]
sh(188.08,'two',(1.02,1.06,.48,.5),on(188.3,190.6,'g1')+OK(188.3,190.6,'g1')+OFFL(189.5,190.6,'g2'))
sh(190.66,'two',(1.02,1.06,.48,.5),on(190.9,193.7,'g2')+OK(190.9,193.7,'g2')+OFFL(192.0,193.7,'g1'))
ev=[]
for k in range(5):
    a=193.72+k*.72;b=a+.72;x,y=('g1','g2') if k%2==0 else ('g2','g1');ev+=on(a,b,x)+OK(a,b,x)+OFFL(a,b,y)
sh(193.72,'two',(1.0,1.08,.47,.5),ev)
sh(197.9,'twoc',(1.0,1.05,.48,.5),on(197.9,198.7,'g1')+on(198.7,199.5,'g2'))
sh(199.54,'env',(1.0,1.1,.5,.5),TE3(199.6,206))
sh(205.36,'env',(1.1,1.12,.5,.5),TE3(205.2,212))
for i,s in enumerate(SHOTS):s['t1']=SHOTS[i+1]['t0'] if i+1<len(SHOTS) else 207.93
def add(t,evs):
    s=[s for s in SHOTS if s['t0']<=t<s['t1']][0];s['ev']+=evs
# data travelling between tree and monitor (teal / blue light balls)
def ball(t,d,a,b,c,tag=None):add(t,[('ball',t,d,a,b,c,tag)])
ball(48.6,1.0,'temp','monc',T);ball(49.2,1.0,'speed','monc',T);ball(49.8,1.0,'motor','monc',T)
ball(51.8,1.1,'temp','monc',T,'72.4 °C')
ball(54.5,.01,'temp','speed',T)
for k in range(4):ball(57.0+k*.46,.42,'monc','temp',B,'?')
ball(59.3,.9,'monc','temp',B,'subscribe');ball(60.8,.8,'temp','monc',T,'73.1');ball(61.95,.75,'temp','monc',T,'73.8')
ball(74.0,.95,'unkc','padc',R)
CAPS+=[(28.3,30.55,'OPC UA = one common language',T),(36.75,39.9,'No OPC UA server in the PLC → use a gateway',T),(60.0,62.95,'Value changes → server sends it',T),(70.2,72.7,'Bad – when the PLC detects the fault and maps the status',R),(87.6,89.8,'Broker = the MQTT server in the middle',O),(117.9,119.75,'Exactly once – for that MQTT delivery',G),(121.4,123.55,'Only if the publisher sets the retain flag',O),(133.9,136.9,'Last Will is set when the device connects',R),
(160.9,163.7,'OPC UA – common language for all brands',T),(163.9,165.3,'Server · Client',T),(165.5,166.6,'Data as a tree',T),(166.8,168.7,'Value + quality + time',T),(169.0,170.8,'MQTT – like YouTube',O),(171.0,173.95,'Broker · Publisher · Subscriber · Topic',O),(174.1,176.2,'QoS 0 · 1 · 2',O),(176.4,177.5,'Retained message',O),(177.7,178.4,'Last Will',R),(178.6,181.0,'Edge gateway connects both',Y),
(195.5,199.4,'What will you check first? Comment below',Y),(199.6,205.0,'Practical OPC UA & MQTT video – coming soon',G)]
