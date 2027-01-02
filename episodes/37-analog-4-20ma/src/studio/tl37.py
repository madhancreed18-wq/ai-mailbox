import math
T,O,G,Y,R,B,PU=(20,184,166),(249,115,22),(34,197,94),(250,204,21),(239,68,68),(59,130,246),(168,85,247)
RD,AM,BL=(225,60,60),(245,140,30),(60,120,235)
SHOTS=[];CAPS=[]
def sh(t0,p,cam=(1.0,1.08,.5,.5),ev=(),**k):SHOTS.append(dict(t0=t0,p=p,cam=cam,ev=list(ev),**k))
def lab(a,b,t,c,an,dy=0,fz=44,dx=0):return('lab',a,b,t,c,an,dy,fz,dx)
def fl(a,b,cs,col=O,sp=420,dr=1):return('flow',a,b,tuple(cs),col,sp,dr)
def ring(a,b,an,c=R,r=90):return('ring',a,b,an,c,r)
def X(a,b,an,r=60):return('x',a,b,an,r)
def st(a,b,g=1.):return('steam',a,b,g)
def glow(a,b,g=1.):return('glow',a,b,g)
mix=lambda a,b,u:a+(b-a)*max(0,min(1,u))
ss=lambda t,a,b:(lambda u:u*u*(3-2*u))(max(0,min(1,(t-a)/(b-a))))
q5=lambda v:round(v*5)/5
def cap(a,b,t,c=T):CAPS.append((a,b,t,c))
bk=lambda t:int(t*2.5)%2==0
# ---------- state for each screen ----------
H=lambda v,m='ok',bn=60:('hmi',f'{v:.1f}',m,bn)
def old(t):
    if t<12.6:return H(10+.1*(int(t*1.3)%3))
    return H(0,'zero',int(mix(60,100,(t-16.2)/1.6)))
GV=lambda t:('graph',10.,'V')
def hm(f):return{'wall':f,'mon0':f}
OLD={**hm(old),'mon1':lambda t:('graph',10. if t<12.6 else 0.,'V')}
NEWB={**hm(lambda t:H(10+.1*(int(t*1.3)%3))),'mon1':lambda t:('band',12.,2)}
BASESCR={**{k:OLD for k in('wide','boil','inst','sv','hmi','wall','pipe','pipw')},**{k:NEWB for k in('wide2','boil2','inst2','sv2','hmi2','wall2','tray','sw','burn','pan','furn','furno')}}
def rig(bf,unit='mA',mon=None,disp=None):
    """live test rig: gauge, display, monitor follow one pressure function"""
    def m(t):
        b=bf(t);return ('ma',f'{4+.8*b:.2f}' if unit=='mA' else f'{b/2:.2f}',unit,'LOOP CURRENT' if unit=='mA' else 'SIGNAL VOLTAGE','g' if unit=='mA' else 'y')
    return dict(bar=bf,scr={'ma':disp or m,'mon':mon or (lambda t:('graph',q5(bf(t)),unit))})
# ===== HOOK =====
b0=lambda t:10+.06*math.sin(t*3)
up=lambda t:mix(10,16.6,ss(t,8.9,12)) if t<20 else 16.6-.0*(t)
sh(0,'wide',(1.0,1.08,.48,.50),[lab(.3,1.45,'STEAM BOILER',T,'boiler',-120,54)],bar=b0)
sh(1.49,'inst',(1.0,1.16,.55,.58),[lab(1.9,3.6,'10 bar',G,'gc',-190,64)],bar=b0)
sh(3.62,'inst',(1.12,1.2,.47,.35),[lab(3.8,6.3,'PRESSURE TRANSMITTER',T,'tx',-34,46),fl(4.9,6.33,['s1'],O,520)],bar=b0)
sh(5.35,'wide',(1.42,1.5,.60,.48),[fl(5.35,6.33,['s1','s2'],O,420),lab(5.5,6.3,'PLC',B,'panel',-30,46)],bar=b0)
sh(6.33,'hmi',(1.0,1.1,.5,.5),[lab(7.0,8.7,'PLC controls the burner',O,'hmi',60,0)][:0])
sh(7.55,'furn',(1.18,1.26,.52,.60),[glow(7.5,8.9,.7),lab(7.7,8.75,'BURNER',O,'fl',150,48)])
sh(8.86,'boil',(1.0,1.1,.45,.48),[st(10.0,11.1,1.)],bar=up,shake=(10.0,10.9))
sh(11.05,'sv',(1.0,1.12,.46,.56),[st(10.0,13.5,1.15),lab(11.3,13.2,'SAFETY VALVE',Y,'sv',190,52,-430)],shake=(11.05,11.8))
sh(13.32,'hmi',(1.0,1.14,.42,.62),[])
sh(16.14,'hmi',(1.3,1.44,.42,.66),[])
sh(17.7,'furn',(1.1,1.2,.52,.60),[glow(17.6,19.8,1.35),lab(18.1,19.7,'HIGH FIRE',R,'fl',170,56)],bar=up)
sh(19.77,'sv',(1.1,1.0,.46,.56),[st(18,22.6,1.1),lab(20.2,22.4,'SAFETY VALVE',G,'sv',190,52,-430)])
cap(20.5,22.5,'Safety valve = last mechanical protection',Y)
sh(22.58,'inst',(1.15,1.3,.45,.34),[lab(22.8,24.1,'TRANSMITTER',T,'tx',-34,46),lab(24.25,25.35,'TRANSMITTER  OK',G,'tx',-34,50)],bar=lambda t:10.)
sh(25.42,'pipw',(1.0,1.06,.5,.5),[lab(25.7,28.2,'SIGNAL CABLE',O,'cut',150,46)],bar=lambda t:10.)
sh(28.36,'pipe',(1.0,1.55,.5,.53),[lab(28.6,30.3,'HOT STEAM PIPE',O,'hotT',-40,48),ring(31.0,32.9,'cut',R,120),lab(31.2,32.9,'CABLE CUT',R,'cut',210,58)])
# ===== 0-10 V =====
v1=lambda t:mix(10,0,ss(t,35.2,35.8)) if t<37 else mix(0,20,ss(t,37.2,38.0))
sh(32.93,'volt',(1.0,1.02,.52,.52),[lab(33.1,35.3,'OLD: VOLTAGE SIGNAL',Y,'tx',-50,46),fl(33.3,35.6,['w2'],Y,360)],**rig(v1,'V'))
sh(35.55,'voltg',(1.0,1.05,.5,.5),[lab(35.9,37.1,'0 bar  =  0 V',Y,'gT',-30,54),lab(37.6,39,'20 bar  =  10 V',Y,'gT',-30,54)],**rig(v1,'V'))
cutv=lambda t:('ma','10.00' if t<40.9 else '0.00','V','SIGNAL VOLTAGE','y' if t<40.9 else 'r')
sh(39.03,'volt',(1.0,1.02,.52,.52),[fl(39.1,40.9,['w2'],Y,360),X(40.9,43.1,'cut',62),lab(41.0,43.0,'WIRE CUT',R,'cut',-110,48)],**rig(lambda t:20.,'V',lambda t:H(20. if t<41.1 else 0.,'ok' if t<41.1 else 'zero',60 if t<41.1 else 100),cutv))
fv=lambda t:[2.37,6.81,4.12,8.05,1.44,5.33][int(t*3.2)%6]
sh(43.04,'volt',(1.16,1.22,.62,.52),[X(43,46.3,'cut',62)],**rig(lambda t:20.,'V',lambda t:H(fv(t)*2,'zero',60),lambda t:('ma',f'{fv(t):.2f}','V','SIGNAL VOLTAGE','r')))
cap(43.1,46.2,'Some inputs float: any random value',Y)
sh(46.35,'volt',(1.0,1.02,.52,.52),[X(46.35,48.9,'cut',62),lab(47.9,49.4,'CABLE CUT?',R,'cut',-110,50),lab(49.0,51.3,'NO PRESSURE?',Y,'gT',-30,50)],**rig(lambda t:0.,'V',lambda t:H(0.,'zero',100),lambda t:('ma','0.00','V','SIGNAL VOLTAGE','r')))
cap(49.5,51.4,'0 V  →  PLC can not tell which one',R)
# ===== 4-20 mA =====
sh(51.90,'live',(1.0,1.04,.5,.52),[lab(52.3,53.9,'4 - 20 mA',T,'tx',-60,80)],**rig(lambda t:10.))
p1=lambda t:mix(10,0,ss(t,56.3,57.1)) if t<58.5 else mix(0,20,ss(t,58.6,59.4)) if t<60.3 else mix(20,10,ss(t,60.4,61.1))
sh(53.98,'live',(1.0,1.04,.5,.52),[fl(54,57,['w1','w2'],O,420),lab(55.4,56.7,'CURRENT, not voltage',T,'tx',-50,48)],**rig(p1))
sh(57.0,'live',(1.0,1.04,.5,.52),[fl(57,58.7,['w1','w2'],O,140),fl(58.7,60.45,['w1','w2'],O,700),fl(60.45,62.2,['w1','w2'],O,420),lab(57.2,58.5,'0 bar  =  4 mA',T,'gT',-30,54),lab(59.0,60.3,'20 bar  =  20 mA',T,'gT',-30,54),lab(60.7,62.15,'10 bar  =  12 mA',T,'gT',-30,54)],**rig(p1))
p2=lambda t:10+10*math.sin((t-62.2)*3.3)
sh(62.20,'livem',(1.15,1.24,.62,.48),[],bar=p2,scr={'ma':lambda t:('ma',f'{4+.8*p2(t):.2f}'),'mon':lambda t:('graph',q5(p2(t)))})
z=lambda t:0.
sh(63.98,'live',(1.0,1.04,.5,.52),[fl(64,66.7,['w1','w2'],O,140),lab(64.2,66.5,'0 bar',Y,'gT',-30,54),lab(65.2,66.5,'4 mA, not 0',T,'ma',-60,54)],**rig(z))
sh(66.68,'liveg',(1.0,1.08,.55,.5),[fl(66.7,71.7,['w1','w2'],O,140),lab(70.3,71.6,'LIVE ZERO',G,'tx',-60,70)],**rig(z))
cap(67.5,70.0,'No pressure, but 4 mA still flows',T)
c3=lambda t:('ma','12.00' if t<72.9 else '0.00','mA','LOOP CURRENT','g' if t<72.9 else 'r')
sh(71.64,'live',(1.0,1.04,.5,.52),[fl(71.64,72.9,['w1','w2'],O,420),X(72.9,76.8,'cut',62),lab(73.0,74.3,'WIRE CUT',R,'cut',-110,48),lab(73.6,76.7,'0 mA',R,'ma',-60,60)],**rig(lambda t:10.,'mA',lambda t:H(10.) if t<73.2 else ('band',0.,1),c3))
sh(75.9,'livem',(1.1,1.2,.6,.5),[],scr={'ma':c3,'mon':lambda t:('band',0.,1) if t<77.3 else ('hmi','---','fault',0,bk(t))})
cap(76.7,79.0,'NOT zero pressure  →  LOOP FAULT',R)
bv=lambda t:12. if t<82.4 else mix(12,3.4,ss(t,82.4,83.3)) if t<84.6 else mix(3.4,21.6,ss(t,84.6,85.5)) if t<86.9 else mix(21.6,3.9,ss(t,86.9,87.9)) if t<88.4 else mix(3.9,20.4,ss(t,88.4,89.4))
sh(79.24,'livem',(1.3,1.42,.68,.46),[],scr={'ma':lambda t:('ma',f'{bv(t):.2f}','mA','LOOP CURRENT','r' if bv(t)<=3.6 or bv(t)>=21 else 'g'),'mon':lambda t:('band',round(bv(t),1),0 if t<82.4 else 1 if t<87 else 3)})
cap(79.5,82.3,'NAMUR NE 43 transmitter',T);cap(82.9,86.7,'Fault:  I ≤ 3.6 mA   or   I ≥ 21 mA',R);cap(87.3,90.4,'Measurement:  3.8 to 20.5 mA',G)
sh(90.54,'livem',(1.15,1.25,.66,.48),[],scr={'ma':lambda t:('ma','12.00'),'mon':lambda t:('plc','x' if t<91.9 else 'two')})
sh(93.72,'w2t',(1.0,1.1,.5,.48),[fl(93.8,95.6,['w1','w2'],O,300),lab(93.9,95.4,'4 mA:  one more reason',T,'tx',-40,46)])
sh(95.57,'w2',(1.0,1.06,.48,.52),[fl(95.6,98.3,['w1','w2','w3'],O,420),lab(95.7,96.8,'2-WIRE',T,'tx',-50,60),lab(96.95,98.2,'no separate power cable',Y,'tx',-50,48)])
sh(98.27,'w2t',(1.1,1.22,.5,.42),[fl(98.3,102,['w1','w2'],O,420),ring(99.6,101.9,'txm',T,230),lab(99.8,101.9,'same 2 wires power it',T,'tx',-30,48)])
sh(101.99,'liveg',(1.0,1.1,.58,.5),[fl(102,107.5,['w1','w2'],O,140),lab(104.3,107.3,'0 bar',Y,'gT',-30,54)],**rig(z))
cap(104.9,107.3,'0 bar  →  4 mA still powers the transmitter',T)
# ===== WIRING =====
sh(107.51,'w2',(1.0,1.05,.5,.52),[lab(107.6,109.35,'WIRING',T,'tx',-50,80)])
sh(109.35,'w2t',(1.0,1.03,.5,.46),[lab(109.4,109.95,'2-WIRE',T,'tx',-30,64)])
sh(109.95,'w3t',(1.0,1.03,.5,.5),[lab(109.95,110.55,'3-WIRE',T,'tx',-60,64)])
sh(110.55,'w4t',(1.0,1.03,.5,.5),[lab(110.55,111.45,'4-WIRE',T,'tx',-60,64)])
sh(111.48,'w2',(1.0,1.03,.49,.53),[lab(111.6,113.0,'2-WIRE',T,'tx',-50,60),ring(113.1,114.2,'p24r',RD,60),lab(113.2,115.6,'+24 V',RD,'p24',-60,44),ring(114.5,115.6,'tpr',RD,60),lab(114.6,115.65,'TX +',RD,'tp',-70,44,-90),
  lab(116.1,118.6,'TX -',AM,'tm',-70,44,90),lab(117.3,118.7,'AI +',AM,'ap',-60,44,-60),ring(117.3,118.7,'apr',AM,60),lab(119.1,121.5,'AI -',BL,'am',-60,44,60),lab(120.3,121.55,'0 V',BL,'p0',-60,44,50),ring(120.4,121.55,'p0r',BL,60),fl(121.6,122.9,['w1','w2','w3'],O,620),lab(121.7,122.75,'ONE SERIES LOOP',T,'tx',-50,54)],
  wires={'w1':(113.9,1.1),'w2':(116.6,1.1),'w3':(119.6,1.2)})
cap(112.2,118.5,'PLC passive current input',T)
sh(122.78,'inst2',(1.1,1.2,.47,.38),[lab(122.85,124.05,'our boiler:  2-WIRE',T,'tx',-30,46)],bar=lambda t:10.)
sh(124.11,'w3',(1.0,1.04,.49,.54),[lab(124.2,125.2,'3-WIRE',T,'tx',-60,60),lab(125.3,128.3,'+24 V',RD,'p24',-60,44),lab(126.4,128.3,'0 V',BL,'p0',-60,44,50),lab(127.1,128.4,'POWER',Y,'tx',-60,52),
  lab(128.7,131.3,'SIGNAL',AM,'to',-110,50),lab(130.1,131.45,'AI +',AM,'ap',-60,44,-60),lab(131.7,133.9,'AI -',BL,'am',-60,44,60),lab(132.8,134.1,'same 0 V',BL,'p0',-60,48,50),fl(133.55,134.17,['w2','w3'],O,700)],
  wires={'w1':(125.5,1.0),'w4':(126.5,1.0),'w2':(129.3,1.1),'w3':(132.0,1.2)})
cap(128.9,134.0,'Sourcing output, common 0 V, passive input',T)
sh(134.17,'w4',(1.0,1.04,.49,.56),[lab(134.3,135.6,'4-WIRE',T,'tx',-50,60),lab(135.7,138.0,'OWN POWER SUPPLY',Y,'psu',-60,44)],wires={'w1':(135.0,.8),'w4':(135.6,.9),'w2':(199,1),'w3':(199,1)})
sh(136.59,'w4',(1.1,1.16,.56,.56),[lab(136.7,138.1,'2 signal wires',AM,'tx',-50,48),lab(138.4,140.2,'OUT +',AM,'op',-100,44),lab(139.2,140.3,'AI +',AM,'ap',-60,44,-60),lab(140.4,142.4,'OUT -',(150,160,172),'om',-100,44,40),lab(141.3,142.5,'AI -',(150,160,172),'am',-60,44,60),fl(142.55,144.5,['w2'],O,560),fl(142.55,144.5,['w3'],O,560,-1),lab(142.7,144.3,'TRANSMITTER sends the current',T,'tx',-50,46)],wires={'w1':(130,.8),'w4':(130,.9),'w2':(138.7,1.0),'w3':(140.8,1.1)})
sh(144.42,'w4',(1.25,1.32,.25,.60),[fl(144.4,147.2,['w2'],O,560),X(145.3,147.1,'panc',105),lab(145.4,147.1,'do NOT add this 24 V',R,'pan',-60,50,140)],wires={'w1':(130,.8),'w4':(130,.9),'w2':(130,1.0),'w3':(130,1.1)})
cap(137.0,144.2,'4-wire ACTIVE output  →  passive input',T)
sh(147.12,'w2a',(1.0,1.08,.5,.48),[lab(147.4,149.9,'check the card manual',Y,'ai',-50,50),lab(150.1,152.0,'PASSIVE  or  ACTIVE?',Y,'ai',-50,54)])
sh(152.13,'w2',(1.0,1.05,.49,.53),[lab(152.3,154.8,'PASSIVE input',T,'ai',-50,50),lab(153.3,154.8,'power from outside',RD,'psu',-60,46),fl(153.3,154.9,['w1','w2','w3'],O,560)])
sh(154.89,'act',(1.0,1.05,.5,.52),[lab(155.0,157.2,'ACTIVE input',G,'ai',-50,54),ring(155.9,157.3,'lpr',RD,60),lab(155.9,157.3,'card gives loop power',RD,'lp',-90,44,-170)],wires={'w1':(199,1),'w2':(199,1)})
sh(157.32,'act',(1.05,1.1,.5,.52),[lab(157.5,159.3,'2-WIRE  →  direct',G,'tx',-50,52),fl(158.75,159.4,['w1','w2'],O,620)],wires={'w1':(157.4,.7),'w2':(158.0,.7)})
sh(159.38,'aa',(1.0,1.06,.5,.52),[lab(160.1,162.5,'4-WIRE ACTIVE output',AM,'tx',-50,48),lab(161.2,162.5,'ACTIVE input',G,'ai',-50,48),X(161.8,162.7,'clash',70)])
sh(162.60,'aa',(1.12,1.2,.52,.56),[('flowto',162.6,166.8,'w2',O,1),('flowto',162.6,166.8,'w2',G,-1),ring(162.9,166.7,'clash',R,120),lab(162.8,164.1,'2 power sources clash',R,'clash',-130,52)])
cap(164.2,166.6,'Wrong reading, card damage possible',R)
# ===== SERIES / NOISE / RESISTOR =====
sh(166.85,'w2',(1.0,1.05,.49,.55),[fl(166.9,169.6,['w1','w2','w3'],O,520),lab(167.2,169.5,'12 mA',T,'low1',-70,48),lab(167.5,169.5,'12 mA',T,'low2',-70,48),lab(167.8,169.5,'12 mA',T,'low3',80,48)])
sh(169.55,'tray',(1.0,1.08,.5,.5),[fl(169.6,172.8,['s1'],O,420),lab(170.0,172.6,'long cable  =  more voltage drop',Y,'tray',-90,46)],bar=lambda t:10.)
sh(172.70,'w2t',(1.0,1.1,.5,.46),[fl(172.7,175.9,['w1','w2'],O,420),lab(173.5,175.8,'minimum voltage OK?',Y,'tx',-30,50)])
cap(174.6,175.85,'Enough voltage  →  current does not change',T)
sh(175.87,'w2p',(1.0,1.1,.5,.48),[fl(175.9,178.9,['w1'],O,420),lab(176.3,178.7,'keep voltage headroom',T,'psu',-40,50)])
sh(178.90,'tray',(1.1,1.16,.52,.52),[fl(178.9,181.8,['s1'],O,420),lab(179.9,181.7,'current loop: strong against noise',T,'tray',-90,46)],bar=lambda t:10.)
sh(181.80,'burn',(1.0,1.1,.5,.55),[fl(182.3,184.8,['mot'],O,700),lab(182.6,184.7,'BLOWER MOTOR CABLE',O,'mot',-120,46),lab(183.9,184.7,'keep signal cable away',R,'mot',190,46,120)])
sh(184.80,'cab',(1.0,1.1,.5,.5),[lab(184.9,187.6,'TWISTED PAIR',T,'tw',-70,48),lab(185.7,187.6,'SHIELD',B,'foil',100,48,90),lab(186.3,187.6,'GROUND (drain wire)',G,'dr',120,44,-200)])
sh(187.70,'w2a',(1.0,1.08,.5,.46),[fl(187.8,189.9,['w2','w3'],O,420),lab(188.3,189.8,'CURRENT input',T,'ai',-50,54)])
sh(189.90,'res',(1.0,1.05,.52,.55),[lab(190.2,191.35,'VOLTAGE input',PU,'ai',-50,54),lab(192.2,194.0,'250 ohm',Y,'res',-60,60),fl(191.5,194.1,['w1','w2','w3'],O,420)])
sh(194.08,'resc',(1.0,1.08,.45,.52),[fl(194.1,196.5,['w2','w3'],O,140),fl(196.5,198.3,['w2','w3'],O,700),lab(194.3,196.45,'4 mA  x  250 ohm  =  1 V',T,'res',-150,54,60),lab(196.6,198.25,'20 mA  x  250 ohm  =  5 V',T,'res',-150,54,60)])
# ===== FORMULA =====
fk=lambda t:0 if t<203.6 else 1 if t<205 else 2 if t<206.5 else 3 if t<208.1 else 4 if t<210.6 else 5 if t<212.2 else 6 if t<214.4 else 7
sh(198.30,'livem',(1.2,1.46,.66,.47),[],scr={'ma':lambda t:('ma','12.00'),'mon':lambda t:('formula',fk(t)) if t>201.4 else ('graph',10.)})
sh(209.0,'livem',(1.34,1.48,.68,.46),[],scr={'ma':lambda t:('ma','12.00'),'mon':lambda t:('formula',fk(t))})
L12=lambda t:('lcd','12.00')
sh(216.52,'meter',(1.0,1.05,.5,.54),[lab(217.0,219.5,'CHECK LOOP CURRENT',T,'mm',-50,50)],scr={'lcd':L12})
cap(217.7,219.5,'First isolate the process safely',Y)
sh(219.60,'meterc',(1.0,1.1,.5,.52),[ring(220.6,221.8,'mA',R,70),lab(220.5,221.75,'fused mA port',R,'mA',-10,46,330)],scr={'lcd':L12})
sh(221.80,'meter',(1.06,1.12,.48,.56),[fl(221.8,223.5,['w1','w2','w4','w3'],O,620),lab(222.2,223.4,'IN SERIES',T,'mm',-50,56)],scr={'lcd':L12})
sh(223.47,'clamp',(1.0,1.1,.5,.52),[fl(223.5,227.3,['w1','w2'],O,420),lab(223.9,225.3,'DC mA CLAMP',Y,'cl',-40,52),lab(225.4,227.2,'around ONE wire only',T,'one',150,48,80)],scr={'lcd':L12})
# ===== FIX =====
tn=lambda t:10.
sh(227.34,'wide2',(1.04,1.16,.42,.50),[],bar=tn)
sh(228.53,'inst2',(1.05,1.22,.47,.38),[lab(229.9,233.4,'NEW:  4 - 20 mA, 2-WIRE',G,'tx',-30,48)],bar=tn)
sh(233.50,'tray',(1.0,1.08,.5,.5),[fl(233.6,236.2,['s1'],O,420),lab(234.0,236.1,'away from the hot pipe',G,'tray',-90,50)],bar=tn)
sh(236.20,'hmi2',(1.22,1.34,.72,.62),[],scr={'mon1':lambda t:('plc','x' if t<237.3 else 'lo' if t<239.2 else 'hi' if t<240.6 else 'two')})
cap(237.3,241.9,'I ≤ 3.6 mA  or  I ≥ 21 mA  →  SIGNAL FAULT',R)
sh(242.16,'furn',(1.14,1.2,.52,.60),[glow(242,242.95,.8)])
sh(242.85,'furno',(1.17,1.2,.52,.60),[lab(242.9,243.85,'BURNER OFF',G,'fl',150,54)],xf=.3)
sh(243.93,'sw',(1.0,1.14,.47,.5),[ring(246.8,249,'swc',Y,170),lab(246.7,249.5,'HIGH PRESSURE SWITCH',Y,'sw',-40,48)],bar=tn)
cap(244.2,249.4,'Hard-wired to the burner safety circuit, not through the PLC',Y)
ft=lambda t:H(10.) if t<250.9 else ('hmi','---','fault',0 if t>254.6 else 60,bk(t))
sh(249.61,'hmi2',(1.0,1.12,.46,.56),[],scr={**hm(ft),'mon1':lambda t:('band',12. if t<250.9 else 0.,1)})
sh(253.07,'hmi2',(1.3,1.4,.40,.66),[],scr={**hm(ft),'mon1':lambda t:('band',0.,1)})
sh(254.62,'furn',(1.16,1.2,.52,.60),[glow(254.5,254.95,.8)],scr=hm(ft))
sh(254.90,'furno',(1.16,1.2,.52,.60),[lab(254.95,255.85,'BURNER OFF',G,'fl',150,54)],xf=.25,scr=hm(ft))
sh(255.88,'sv2',(1.0,1.1,.46,.56),[lab(256.1,257.6,'SAFETY VALVE: stays closed',G,'sv',190,48,-330)])
# ===== SUMMARY =====
sh(257.71,'live',(1.0,1.04,.5,.52),[fl(258,260.6,['w1','w2'],O,420),lab(258.8,260.5,'4 - 20 mA  =  current signal',T,'tx',-60,52)],**rig(tn))
sh(260.56,'liveg',(1.0,1.06,.55,.5),[fl(260.6,262,['w1','w2'],O,140),lab(260.7,261.95,'4 mA  =  LIVE ZERO',G,'tx',-60,56)],**rig(z))
sh(261.99,'live',(1.0,1.04,.5,.52),[X(262.2,263.5,'cut',62),lab(262.5,263.5,'LOOP FAULT',R,'cut',-110,54)],**rig(tn,'mA',lambda t:('hmi','---','fault',0,bk(t)),lambda t:('ma','0.00','mA','LOOP CURRENT','r')))
b2=lambda t:12. if t<265.3 else mix(12,3.4,ss(t,265.3,266)) if t<266.6 else mix(3.4,21.6,ss(t,266.6,267.3))
sh(263.55,'livem',(1.3,1.38,.68,.46),[],scr={'ma':lambda t:('ma',f'{b2(t):.2f}','mA','LOOP CURRENT','r' if b2(t)<=3.6 or b2(t)>=21 else 'g'),'mon':lambda t:('band',round(b2(t),1),3)})
cap(264.9,268.1,'Fault:  I ≤ 3.6 mA   or   I ≥ 21 mA',R)
sh(268.20,'w2',(1.0,1.05,.49,.53),[fl(268.2,270.8,['w1','w2','w3'],O,520),lab(268.3,270.7,'2-WIRE: power + signal together',T,'tx',-50,48)])
sh(270.81,'w3',(1.0,1.04,.49,.54),[fl(270.9,272.7,['w2'],O,520),lab(270.9,272.6,'3-WIRE: separate signal wire',T,'tx',-60,48)])
sh(272.69,'w4',(1.0,1.04,.5,.56),[fl(272.8,275,['w2'],O,520),lab(272.8,274.9,'4-WIRE: power and signal separate',T,'tx',-50,48)])
sh(274.99,'w2a',(1.0,1.06,.5,.48),[lab(275.1,276.6,'PASSIVE?',T,'ai',-50,56)])
sh(276.5,'act',(1.1,1.14,.56,.52),[lab(276.5,277.9,'ACTIVE?',G,'ai',-50,56)])
sh(277.98,'w2',(1.05,1.1,.49,.55),[fl(278,280.5,['w1','w2','w3'],O,520),lab(278.3,280.3,'same current',T,'low1',-70,46),lab(278.5,280.3,'same current',T,'low2',-70,46)])
sh(280.41,'livem',(1.3,1.4,.68,.46),[],scr={'ma':lambda t:('ma','12.00'),'mon':lambda t:('formula',1 if t<282.4 else 2 if t<283.1 else 3)})
# ===== PROBLEM =====
sh(284.40,'wide2',(1.04,1.1,.42,.5),[],bar=tn)
sh(285.63,'inst2',(1.05,1.16,.47,.40),[lab(286.0,289.6,'0 - 20 bar   |   4 - 20 mA',T,'tx',-30,50)],bar=tn)
sh(289.68,'meterc',(1.0,1.12,.5,.42),[lab(290.7,291.85,'12 mA',G,'mm',-40,70)],scr={'lcd':L12})
five={**hm(lambda t:('hmi','5.0','five',60)),'mon1':lambda t:('graph',10.)}
sh(291.89,'hmi2',(1.2,1.34,.40,.62),[],scr={**five,'mon1':NEWB['mon1']})
cap(292.5,294.0,'HMI shows only 5 bar',Y)
sh(294.05,'wide2',(1.0,1.08,.5,.5),[],bar=tn,scr={**five,'mon1':NEWB['mon1']})
cap(294.3,297.3,'What will you check first? Comment below',Y)
sh(297.76,'wide2',(1.08,1.1,.5,.5),[],bar=tn)
DUR=299.98
for i,s in enumerate(SHOTS):
    s['t1']=SHOTS[i+1]['t0'] if i+1<len(SHOTS) else DUR
    assert s['t1']>s['t0'],(s['t0'],s['p'])
SHOTS=[s for s in SHOTS]
