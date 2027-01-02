import math,random
from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
_c={}
def f(z,w=700):
    if (z,w) not in _c:
        q=ImageFont.truetype(F,z);q.set_variation_by_axes([w]);_c[z,w]=q
    return _c[z,w]
BG,PN,TX,MU,G,Y,R,T,O,B=(11,19,34),(23,37,60),(236,242,248),(139,158,182),(64,214,122),(250,196,40),(239,72,72),(22,190,172),(250,128,34),(58,134,255)
def base(t,c=T):
    im=Image.new('RGB',(1280,720),BG);d=ImageDraw.Draw(im);d.rectangle((0,0,1280,78),fill=PN);d.rectangle((0,74,1280,80),fill=c);d.text((32,38),t,font=f(38,800),fill=TX,anchor='lm');d.text((1248,38),'10:02:15',font=f(30,600),fill=MU,anchor='rm');d.ellipse((1060,28,1080,48),fill=G);return im,d
def card(d,x,y,w,h,n,v,u='',c=G,vs=72):
    d.rounded_rectangle((x,y,x+w,y+h),14,fill=PN);d.text((x+22,y+34),n,font=f(25,600),fill=MU,anchor='lm');d.text((x+22,y+h*.62),v,font=f(vs,800),fill=c,anchor='lm')
    if u:d.text((x+w-20,y+h-28),u,font=f(26,600),fill=MU,anchor='rm')
def trend(d,x,y,w,h,ser,ph=0):
    d.rounded_rectangle((x,y,x+w,y+h),14,fill=PN)
    for i in range(1,6):d.line((x+14,y+h*i/6,x+w-14,y+h*i/6),fill=(42,60,88),width=2)
    for i in range(1,10):d.line((x+w*i/10,y+14,x+w*i/10,y+h-14),fill=(34,50,76),width=1)
    for c,b,a,k in ser:
        p=[(x+16+(w-32)*i/90,y+h*(b-a*math.sin((i+ph)*k)-a*.35*math.sin((i+ph)*k*2.7+1))) for i in range(91)];d.line(p,fill=c,width=6,joint='curve')
def mimic(ph=0,t1='72.4'):
    im,d=base('PLANT OVERVIEW')
    for k,(n,c) in enumerate([('LINE 1',T),('LINE 2',B),('LINE 3',O)]):
        y=150+k*190;d.rounded_rectangle((30,y-45,1250,y+115),14,fill=PN);d.text((52,y-12),n,font=f(28,800),fill=c,anchor='lm')
        d.rounded_rectangle((200,y-10,310,y+90),16,outline=MU,width=5);lv=.35+.18*math.sin(ph*.08+k*2);d.rectangle((206,y+86-88*lv,304,y+84),fill=c);d.rectangle((310,y+50,470,y+62),fill=G)
        d.ellipse((470,y+20,546,y+96),fill=(34,54,84),outline=G,width=6);d.polygon([(495,y+38),(495,y+78),(530,y+58)],fill=G);d.rectangle((546,y+50,680,y+62),fill=G)
        d.rectangle((680,y+62,1010,y+76),fill=MU)
        for j in range(5):
            xx=690+((j*68+ph*3)%320);d.rectangle((xx,y+28,xx+40,y+60),fill=Y)
        d.rounded_rectangle((1040,y-10,1226,y+90),12,fill=BG);d.text((1133,y+22),[t1+'°','1500','ON'][k],font=f(46,800),fill=G,anchor='mm');d.text((1133,y+66),['TEMP','RPM','MOTOR'][k],font=f(22,600),fill=MU,anchor='mm')
    return im
def trends(ph=0):
    im,d=base('TRENDS');trend(d,30,110,1220,420,[(T,.35,.10,.16),(Y,.58,.08,.11),(B,.78,.05,.22)],ph)
    for k,(n,v,c) in enumerate([('TEMP','72.4 °C',T),('SPEED','1500 rpm',Y),('CURRENT','8.6 A',B)]):
        x=30+k*413;d.rounded_rectangle((x,560,x+394,690),14,fill=PN);d.rectangle((x,560,x+10,690),fill=c);d.text((x+34,596),n,font=f(25,600),fill=MU,anchor='lm');d.text((x+34,650),v,font=f(46,800),fill=TX,anchor='lm')
    return im
def alarms(ph=0):
    im,d=base('ALARMS',R)
    for k,(t,m,s,c) in enumerate([('09:58:12','Line 2  drive comm OK','CLEARED',G),('09:41:07','Line 1  temp high','ACK',Y),('09:12:55','Line 3  guard door','CLEARED',G),('08:47:30','Line 2  motor overload','CLEARED',G),('08:02:11','Line 1  air pressure low','ACK',Y)]):
        y=110+k*116;d.rounded_rectangle((30,y,1250,y+98),12,fill=PN);d.rectangle((30,y,42,y+98),fill=c);d.text((70,y+49),t,font=f(30,600),fill=MU,anchor='lm');d.text((270,y+49),m,font=f(36,700),fill=TX,anchor='lm');d.text((1222,y+49),s,font=f(30,800),fill=c,anchor='rm')
    return im
def line(n,ph=0,c=T,t='72.4',s='1500'):
    im,d=base(f'LINE {n}',c);card(d,30,110,393,230,'TEMPERATURE',t,'°C',G,92);card(d,443,110,393,230,'SPEED',s,'rpm',G,92);card(d,856,110,394,230,'MOTOR','ON','running',G,92);trend(d,30,365,1220,325,[(c,.45,.16,.15)],ph);return im
def energy(ph=0):
    im,d=base('PRODUCTION',B)
    d.rounded_rectangle((30,110,800,690),14,fill=PN)
    for i,v in enumerate([.55,.7,.62,.85,.78,.92,.66]):
        x=75+i*101;d.rounded_rectangle((x,640-v*480,x+62,640),8,fill=[T,B][i%2]);d.text((x+31,664),'MTWTFSS'[i],font=f(24,700),fill=MU,anchor='mm')
    d.rounded_rectangle((820,110,1250,390),14,fill=PN);d.arc((925,135,1145,355),135,405,fill=(42,60,88),width=26);d.arc((925,135,1145,355),135,135+270*.87,fill=G,width=26);d.text((1035,245),'87%',font=f(54,800),fill=TX,anchor='mm');d.text((1035,350),'OEE',font=f(28,700),fill=MU,anchor='mm')
    card(d,820,410,430,280,'TODAY','12,480','boxes',TX,78);return im
def phone(rows=(('LINE 1','72.4°',T),('LINE 2','1500',B),('LINE 3','ON',O)),title='MY PLANT'):
    im=Image.new('RGB',(540,1120),BG);d=ImageDraw.Draw(im);d.text((270,110),title,font=f(54,800),fill=TX,anchor='mm')
    for k,(n,v,c) in enumerate(rows):
        y=190+k*300;d.rounded_rectangle((34,y,506,y+270),34,fill=PN);d.rounded_rectangle((34,y,50,y+270),8,fill=c);d.text((270,y+62),n,font=f(42,700),fill=MU,anchor='mm');d.text((270,y+168),v,font=f(104 if len(v)<6 else 70,800),fill=c if v!='OFFLINE' else R,anchor='mm')
    return im

def drivers(n=3,new=False,k=0):
    im,d=base('SCADA DRIVERS',Y)
    L=[('Siemens','S7 driver','OK',G),('Mitsubishi','SLMP driver','OK',G),('Delta','Modbus driver','OK',G)][:n]
    if new:L.append(('New brand','new driver','SETUP'+'.'*(k%4),R))
    for i,(a,b,c,q) in enumerate(L):
        y=108+i*150;d.rounded_rectangle((30,y,1250,y+132),14,fill=PN);d.rectangle((30,y,44,y+132),fill=q);d.text((80,y+66),a,font=f(50,800),fill=TX,anchor='lm');d.text((540,y+66),b,font=f(44,600),fill=MU,anchor='lm');d.text((1215,y+66),c,font=f(44,800),fill=q,anchor='rm')
    return im
def slot(t,v='',on=False,ret=False):
    im=Image.new('RGB',(480,270),(14,24,40) if not on else (96,44,8));d=ImageDraw.Draw(im);d.rectangle((0,0,12,270),fill=O);d.text((246,84),t,font=f(44,800),fill=TX,anchor='mm');d.text((246,180),v or '- -',font=f(70,800),fill=O if v else MU,anchor='mm')
    if ret:d.polygon([(400,0),(480,0),(480,80)],fill=Y)
    return im
SL=[('line1/temp','72.4'),('line1/speed','1500'),('line2/temp','68.1'),('line2/speed','1500'),('line3/temp','70.9'),('line3/motor','ON')]
def title(t='MQTT BROKER',c=O):
    im=Image.new('RGB',(1560,190),(14,24,40));d=ImageDraw.Draw(im);d.text((780,92),t,font=f(112,800),fill=TX,anchor='mm');d.rectangle((0,176,1560,190),fill=c);return im
def dash(w,h,t,v,u,c=T,time=None,new=False):
    im=Image.new('RGB',(w,h),BG);d=ImageDraw.Draw(im);k=min(w,h*1.3)/700;d.rectangle((0,0,w,int(90*k)),fill=PN);d.text((w/2,45*k),'NEW DASHBOARD' if new else 'DASHBOARD',font=f(int(40*k),800),fill=TX,anchor='mm');d.text((w/2,h*.32),t,font=f(int(44*k),700),fill=MU,anchor='mm');d.text((w/2,h*.56),v,font=f(int((170 if len(v)<6 else 104)*k),800),fill=R if v=='OFFLINE' else c,anchor='mm');d.text((w/2,h*.78),u,font=f(int(48*k),700),fill=MU,anchor='mm')
    if time:d.rounded_rectangle((w*.2,h*.86,w*.8,h*.97),14,fill=Y);d.text((w/2,h*.915),time,font=f(int(44*k),800),fill=BG,anchor='mm')
    return im
def player(w=840,h=1000,sub=False):
    im=Image.new('RGB',(w,h),(250,250,251));d=ImageDraw.Draw(im);d.rectangle((0,0,w,int(w*.56)),fill=(24,38,62));cx,cy=w/2,w*.28;d.ellipse((cx-80,cy-80,cx+80,cy+80),fill=(255,255,255));d.polygon([(cx-26,cy-44),(cx-26,cy+44),(cx+50,cy)],fill=(24,38,62));d.ellipse((40,w*.56+50,160,w*.56+170),fill=T);d.text((190,w*.56+110),'CHANNEL',font=f(58,800),fill=(20,28,44),anchor='lm');d.rounded_rectangle((40,w*.56+230,w-40,w*.56+370),70,fill=(229,57,53) if not sub else (90,98,110));d.text((w/2,w*.56+300),'SUBSCRIBED' if sub else 'SUBSCRIBE',font=f(64,800),fill='white',anchor='mm');return im
def notif(on=True,w=540,h=1120):
    im=Image.new('RGB',(w,h),(28,44,74));d=ImageDraw.Draw(im);d.text((w/2,190),'10:02',font=f(130,700),fill='white',anchor='mm')
    if on:
        d.rounded_rectangle((28,360,w-28,600),36,fill='white');d.ellipse((60,420,180,540),fill=O);d.polygon([(103,452),(103,508),(150,480)],fill='white');d.text((210,450),'CHANNEL',font=f(42,800),fill=(20,28,44),anchor='lm');d.text((210,515),'New video!',font=f(42,600),fill=(70,80,98),anchor='lm')
    return im
def unknown():
    im=Image.new('RGB',(1000,580),(40,12,16));d=ImageDraw.Draw(im);d.ellipse((410,70,590,250),outline=R,width=20);d.line((440,100,560,220),fill=R,width=20);d.text((500,350),'UNKNOWN',font=f(96,800),fill='white',anchor='mm');d.text((500,460),'no certificate',font=f(54,600),fill=(240,160,160),anchor='mm');return im
def one(v='72.4',s='1500',hl=None):
    im=line(1,0,T,v,s);return im
if __name__=='__main__':
    X_=dict(mimic=mimic(),trends=trends(),alarms=alarms(),l1=line(1),l2=line(2,20,B,'68.1','1500'),l3=line(3,40,O,'70.9','960'),energy=energy(),phone=phone(),brk_title=title(),ph_topic=dash(540,1120,'line1/temp','72.4','°C'),tab_topic=dash(800,960,'line1/temp','72.4','°C'),lap_topic=dash(1100,640,'line2/speed','1500','rpm',B),unknown=unknown())
    for i,(a,b) in enumerate(SL):X_[f'slot{i}']=slot(a,b)
    for n,i in X_.items():i.save(f'/tmp/b37/scr/{n}.png')
def _rr(d,a,c,**k):d.rounded_rectangle(a,12,fill=c,**k)
def ua(n=1,kids=3,t='72.4',sp='1500',hl=None,mode=None,flash=False,sub=False):
    """OPC UA browser: n machines, kids opened under machine 1. hl = highlighted child row"""
    im,d=base('OPC UA SERVER  -  DATA TREE',T)
    def tri(x,y,op,c):d.polygon([(x,y-9),(x+20,y-9),(x+10,y+10)] if op else [(x,y-11),(x+18,y),(x,y+11)],fill=c)
    y=104;_rr(d,(30,y,1250,y+74),PN);tri(52,y+37,n>0,T);d.text((92,y+37),'Plant 1',font=f(40,800),fill=TX,anchor='lm')
    rows=[]
    if n:
        rows.append(('m','MACHINE 1',T))
        rows+=[('k',i) for i in range(kids)]
        if kids<3 or n>1:rows+=[('m',f'MACHINE {k}',[T,B,O][k-1]) for k in range(2,n+1)]
    y=192;h=104
    K=[('temperature',t,'°C','READ ONLY',R),('speed',sp,'rpm','READ / WRITE',G),('motor status','ON','','READ ONLY',R)]
    for r in rows:
        if y>650:break
        if r[0]=='m':
            _rr(d,(90,y,1250,y+h-10),(28,46,76));tri(112,y+39,r[1]=='MACHINE 1' and kids>0,r[2]);d.text((152,y+39),r[1],font=f(40,800),fill=r[2],anchor='lm')
        else:
            a,v,u,ac,c=K[r[1]];on=hl==r[1]
            _rr(d,(150,y,1250,y+h-10),(20,92,86) if on else PN,outline=T if on else None,width=4);d.line((118,y-10,118,y+39,150,y+39),fill=MU,width=4)
            d.text((180,y+39),a,font=f(40,700),fill=TX,anchor='lm')
            d.text((800,y+39),v+(' '+u if u else ''),font=f(44,800),fill=Y if (flash and r[1]==0) else G,anchor='rm')
            if mode=='acc':d.text((1226,y+39),ac,font=f(32,800),fill=c,anchor='rm')
            if sub and r[1]==0:_rr(d,(900,y+10,1236,y+68),B);d.text((1068,y+39),'SUBSCRIBED',font=f(36,800),fill=TX,anchor='mm')
        y+=h
    return im
def vqt(v='72.4',q=None,tm=False):
    bad=q=='BAD';im,d=base('MACHINE 1  /  temperature',R if bad else T)
    d.rounded_rectangle((40,112,1240,372),18,fill=PN);d.text((80,160),'VALUE',font=f(34,700),fill=MU,anchor='lm');d.text((640,262),v+' °C',font=f(160,800),fill=MU if bad else G,anchor='mm')
    for i,(n,t,c,on) in enumerate([('QUALITY',q,R if bad else G,q),('TIME','10:02:15',Y,tm)]):
        x=40+i*610;d.rounded_rectangle((x,402,x+590,682),18,fill=((74,20,26) if bad and i==0 else PN) if on else (16,27,46));d.text((x+40,450),n,font=f(34,700),fill=MU,anchor='lm')
        if on:d.text((x+295,570),t,font=f(100,800),fill=c,anchor='mm')
        else:d.text((x+295,570),'?',font=f(100,800),fill=(60,78,104),anchor='mm')
    return im
def login(st=0):
    im,d=base('OPC UA  -  SECURITY',Y)
    L=[('SCADA PC','certificate','OK' if st>0 else '. . .',G if st>0 else MU),('User: engineer','password  '+('*'*8 if st>1 else ''),'OK' if st>1 else '. . .',G if st>1 else MU),('Unknown PC','no certificate','BLOCKED' if st>2 else '',R)]
    for i,(a,b,q,c) in enumerate(L):
        if i==2 and st<3:break
        y=116+i*190;d.rounded_rectangle((40,y,1240,y+168),18,fill=(74,20,26) if i==2 else PN);d.rectangle((40,y,56,y+168),fill=c);d.text((90,y+58),a,font=f(50,800),fill=TX,anchor='lm');d.text((90,y+118),b,font=f(38,600),fill=MU,anchor='lm');d.text((1200,y+84),q,font=f(60,800),fill=c,anchor='rm')
    return im
# ---------- EP37 ----------
def _bar(d,x,y,w,h,v,mx,c):
    d.rounded_rectangle((x,y,x+w,y+h),10,fill=(10,17,30),outline=(70,90,116),width=3);hh=int((h-12)*max(0,min(1,v/mx)))
    if hh>3:d.rounded_rectangle((x+6,y+h-6-hh,x+w-6,y+h-6),6,fill=c)
    for i in range(5):
        yy=y+h-6-(h-12)*i/4;d.line((x+w+6,yy,x+w+20,yy),fill=MU,width=3);d.text((x+w+30,yy),str(int(mx*i/4)),font=f(28,600),fill=MU,anchor='lm')
def hmi(v='10.0',mode='ok',burn=60,blink=False):
    c={'ok':T,'zero':Y,'fault':R,'five':Y}[mode];im,d=base('BOILER 1  -  HMI',c);fv=float(v) if v!='---' else 0
    d.rounded_rectangle((36,108,800,470),18,fill=PN);d.text((76,154),'STEAM PRESSURE',font=f(40,800),fill=MU,anchor='lm')
    if mode=='fault':
        d.rounded_rectangle((36,108,800,470),18,fill=(128,24,30) if blink else (92,20,26));d.text((418,240),'SENSOR FAULT',font=f(86,800),fill=TX,anchor='mm');d.text((418,350),'Steam pressure signal',font=f(44,700),fill=(255,214,214),anchor='mm');d.text((418,412),'loop wire / transmitter',font=f(36,600),fill=(255,190,190),anchor='mm')
    else:d.text((400,310),v,font=f(190,800),fill=G if mode=='ok' else Y,anchor='mm');d.text((760,400),'bar',font=f(64,800),fill=MU,anchor='rm')
    _bar(d,900,112,150,356,0 if mode=='fault' else fv,20,(90,100,112) if mode=='fault' else c);d.text((1190,290),'bar',font=f(36,700),fill=MU,anchor='mm')
    on=burn>0;d.rounded_rectangle((36,498,1244,686),18,fill=PN);d.ellipse((72,552,152,632),fill=O if on else (66,80,100));d.text((190,592),'BURNER',font=f(56,800),fill=TX,anchor='lm')
    d.text((760,592),f'{burn} %' if on else 'OFF',font=f(92,800),fill=O if on else TX,anchor='mm')
    d.text((1210,592),'HIGH FIRE' if burn>=95 else 'RUN' if on else 'STOPPED',font=f(40,800),fill=R if burn>=95 else G if on else MU,anchor='rm');return im
def ma(v='12.00',u='mA',t='LOOP CURRENT',c='g'):
    im=Image.new('RGB',(1000,560),(9,15,24));d=ImageDraw.Draw(im);col={'g':G,'r':R,'y':Y,'b':(96,178,255)}[c];d.text((500,76),t,font=f(54,800),fill=MU,anchor='mm');d.text((470,300),v,font=f(250,800),fill=col,anchor='mm');d.text((950,492),u,font=f(84,800),fill=TX,anchor='rm');return im
def lcd(v='12.00',u='mA'):
    im=Image.new('RGB',(900,400),(196,210,196));d=ImageDraw.Draw(im);d.text((620,205),v,font=f(240,800),fill=(22,30,28),anchor='rm') if 0 else d.text((400,205),v,font=f(230,800),fill=(22,30,28),anchor='mm');d.text((870,320),u,font=f(96,800),fill=(22,30,28),anchor='rm');d.text((870,70),'DC',font=f(60,800),fill=(22,30,28),anchor='rm');return im
def graph(bar=10.,u='mA',mk=3):
    """straight line: bar -> mA (or V)"""
    lo,hi=(4,20) if u=='mA' else (0,10);im,d=base('0 - 20 bar   =   '+('4 - 20 mA' if u=='mA' else '0 - 10 V'),T if u=='mA' else Y)
    X=lambda b:190+b*48;Y_=lambda q:610-q/(20 if u=='mA' else 10)*470
    d.line((190,120,190,610),fill=MU,width=5);d.line((190,610,1200,610),fill=MU,width=5)
    for b in(0,10,20):d.text((X(b),656),f'{b} bar',font=f(42,800),fill=TX,anchor='mm')
    val=lambda b:lo+(hi-lo)*b/20
    for i,b in enumerate((0,20,10)):
        if i<mk:
            q=val(b);d.line((190,Y_(q),X(b),Y_(q)),fill=(50,72,100),width=3);d.line((X(b),610,X(b),Y_(q)),fill=(50,72,100),width=3);d.text((172,Y_(q)),f'{q:g}',font=f(46,800),fill=TX,anchor='rm')
    if mk>=3:d.line((X(0),Y_(val(0)),X(20),Y_(val(20))),fill=T if u=='mA' else Y,width=10)
    q=val(bar);x,y=X(bar),Y_(q);d.ellipse((x-22,y-22,x+22,y+22),fill=O,outline=TX,width=5)
    tx=f'{q:.1f} {u}';xx=min(max(x-150,360),1060);d.rounded_rectangle((xx-130,max(96,y-112),xx+130,max(96,y-112)+74),14,fill=O);d.text((xx,max(96,y-112)+38),tx,font=f(48,800),fill=(255,255,255),anchor='mm');return im
def band(v=12.,lab=3):
    im,d=base('LOOP CURRENT  -  NAMUR NE 43',T);X=lambda q:80+q/24*1120;y=330;h=130
    Z=[(0,3.6,R,'FAULT'),(3.6,3.8,(70,82,100),''),(3.8,20.5,G,'NORMAL'),(20.5,21,(70,82,100),''),(21,24,R,'FAULT')]
    for i,(a,b,c,t) in enumerate(Z):
        on=(c==R and lab&1) or (c==G and lab&2);cc=c if on else tuple(int(z*.28+14) for z in c);d.rectangle((X(a),y,X(b),y+h),fill=cc)
        if t and on:d.text(((X(a)+X(b))/2,y+h/2),t,font=f(44 if c==G else 32,800),fill=(255,255,255),anchor='mm')
    for q,dy,on in((3.6,0,lab&1),(21,0,lab&1),(3.8,1,lab&2),(20.5,1,lab&2)):
        if on:
            s=('≤ ' if q==3.6 else '≥ ' if q==21 else '')+f'{q:g}';d.line((X(q),y+h,X(q),y+h+(36 if not dy else 110)),fill=TX,width=4)
            d.text((X(q)+(-34 if q in(3.6,20.5) else 34),y+h+(64 if not dy else 140)),s,font=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',46),fill=R if q in(3.6,21) else G,anchor='mm')
    x=X(v);c=R if v<=3.6 or v>=21 else G;d.polygon([(x-26,y-52),(x+26,y-52),(x,y-6)],fill=TX);w=150;xx=min(max(x,w+20),1260-w);d.rounded_rectangle((xx-w,y-150,xx+w,y-56),16,fill=c);d.text((xx,y-103),f'{v:.1f} mA',font=f(58,800),fill=(255,255,255),anchor='mm');return im
def formula(k=0):
    im,d=base('mA  →  bar'.replace('→','to'),T);F2=lambda z:f(z,800)
    d.rounded_rectangle((40,108,1240,300),18,fill=PN);d.text((76,204),'bar  =',font=F2(64),fill=TX,anchor='lm')
    d.text((500,160),'mA - 4',font=F2(62),fill=O if k in(1,) else TX,anchor='mm');
    if k>=2:d.line((370,204,630,204),fill=TX,width=6);d.text((500,252),'16',font=F2(62),fill=O if k==2 else TX,anchor='mm')
    if k>=3:d.text((700,204),'x',font=F2(64),fill=TX,anchor='mm');d.text((940,204),'RANGE' if k<4 else '20 bar',font=F2(68),fill=O if k in(3,4) else TX,anchor='mm')
    L=[(5,'12 - 4','= 8'),(6,'8 / 16','= 0.5'),(7,'0.5 x 20','= 10 bar')]
    for i,(n,a,b) in enumerate(L):
        y=326+i*122
        if k>=n:d.rounded_rectangle((40,y,1240,y+108),16,fill=(20,92,86) if n==7 else PN);d.text((90,y+54),a,font=F2(62),fill=TX,anchor='lm');d.text((1190,y+54),b,font=F2(70),fill=G if n==7 else Y,anchor='rm')
    return im
def plc(st='ok',blink=False):
    im,d=base('PLC  -  ANALOG INPUT',T if st=='ok' else R);L=[('I ≤ 3.6 mA','FAULT',R),('I ≥ 21 mA','FAULT',R),('Fault active','BURNER OFF',O)]
    for i,(a,b,c) in enumerate(L):
        y=112+i*192;on=(st in('lo','hi','trip')) and (i==0 if st=='lo' else i==1 if st=='hi' else True) or st=='all' or (st=='two' and i<2)
        d.rounded_rectangle((40,y,1240,y+172),18,fill=PN if not on else tuple(int(z*.35) for z in c));d.rectangle((40,y,56,y+172),fill=c);d.text((100,y+86),a,font=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',66),fill=TX,anchor='lm')
        if on:d.text((1196,y+86),b,font=f(64,800),fill=TX,anchor='rm')
    return im
def plate(t,sub='',w=1000,h=300,bg='#dfe5ea',fg='#1b2733'):
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);z=int(h*(.5 if sub else .6));
    while f(z,800).getlength(t)>w*.9:z-=4
    d.text((w/2,h*(.36 if sub else .5)),t,font=f(z,800),fill=fg,anchor='mm')
    if sub:d.text((w/2,h*.78),sub,font=f(int(h*.22),700),fill='#4b5a68',anchor='mm')
    return im
