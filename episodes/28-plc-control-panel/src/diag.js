/*EP28DIAG*/
/* 2D diagram board for EP28 (canvas 1600x900). draw28(ctx,id,step,t) – t = seconds since this step started */
function draw28(c,id,st,t){const W=1600,H=900;c.clearRect(0,0,W,H);c.fillStyle='#f8fafc';c.fillRect(0,0,W,H);c.lineCap='round';c.lineJoin='round';
 const tx=(s,x,y,sz=44,col='#0f172a',al='center',wt=800)=>{c.font=`${wt} ${sz}px Inter,Arial,sans-serif`;c.fillStyle=col;c.textAlign=al;c.textBaseline='middle';c.fillText(s,x,y)};
 const rr=(x,y,w,h,r,f,s,lw=4)=>{c.beginPath();c.roundRect?c.roundRect(x,y,w,h,r):c.rect(x,y,w,h);if(f){c.fillStyle=f;c.fill()}if(s){c.strokeStyle=s;c.lineWidth=lw;c.stroke()}};
 const ln=(pts,col,lw=8,dash)=>{c.beginPath();c.moveTo(pts[0][0],pts[0][1]);pts.slice(1).forEach(p=>c.lineTo(p[0],p[1]));c.strokeStyle=col;c.lineWidth=lw;c.setLineDash(dash||[]);c.stroke();c.setLineDash([])};
 const flow=(pts,col='#facc15',sp=220,gap=70,r=9)=>{let L=0;const seg=[];for(let i=1;i<pts.length;i++){const d=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);seg.push(d);L+=d}
   for(let s=(t*sp)%gap;s<L;s+=gap){let a=s,i=0;while(i<seg.length&&a>seg[i]){a-=seg[i];i++}if(i>=seg.length)break;const f=a/seg[i],x=pts[i][0]+(pts[i+1][0]-pts[i][0])*f,y=pts[i][1]+(pts[i+1][1]-pts[i][1])*f;c.beginPath();c.arc(x,y,r,0,7);c.fillStyle=col;c.fill();c.strokeStyle='#92400e';c.lineWidth=2;c.stroke()}};
 const led=(x,y,on,col='#22c55e',r=16)=>{c.beginPath();c.arc(x,y,r,0,7);c.fillStyle=on?col:'#cbd5e1';c.fill();if(on){c.beginPath();c.arc(x,y,r*2,0,7);c.fillStyle=col+'44';c.fill()}c.beginPath();c.arc(x,y,r,0,7);c.strokeStyle='#334155';c.lineWidth=3;c.stroke()};
 const term=(x,y,lab,side=1)=>{c.beginPath();c.arc(x,y,11,0,7);c.fillStyle='#e2e8f0';c.fill();c.strokeStyle='#334155';c.lineWidth=3;c.stroke();tx(lab,x+side*30,y,30,'#0f172a',side>0?'left':'right',800)};
 const cross=(x,y,s=60)=>{ln([[x-s,y-s],[x+s,y+s]],'#dc2626',14);ln([[x+s,y-s],[x-s,y+s]],'#dc2626',14)};
 const tick=(x,y,s=40)=>ln([[x-s,y],[x-s*.3,y+s*.7],[x+s,y-s*.7]],'#16a34a',14);
 const title=s=>{tx(s,W/2,70,54,'#0f172a')};
 const RED='#dc2626',BLK='#111827',BRN='#7c3a12',BLU='#2563eb',DBL='#1e3a8a',GY='#16a34a',YL='#eab308';
 if(id==='ip'){title('IP RATING');const dg=st>=3?(st>=4?['6','5']:['5','4']):['?','?'];
   tx('IP',420,330,190,'#0f172a');rr(620,200,260,260,30,'#fff','#0f172a',8);rr(940,200,260,260,30,'#fff','#0f172a',8);tx(dg[0],750,335,190,st>=3?'#b45309':'#94a3b8');tx(dg[1],1070,335,190,st>=3?'#1d4ed8':'#94a3b8');
   if(st>=2){tx('DUST',750,520,48,'#b45309');for(let i=0;i<26;i++){const a=i*2.4,r=20+i*3.2;c.beginPath();c.arc(750+Math.cos(a+t)*r,650+Math.sin(a)*r*.45,6,0,7);c.fillStyle='#a16207';c.fill()}
     tx('WATER',1070,520,48,'#1d4ed8');const drop=(x,y,s)=>{c.beginPath();c.moveTo(x,y-s);c.quadraticCurveTo(x+s*.8,y+s*.2,x,y+s*.6);c.quadraticCurveTo(x-s*.8,y+s*.2,x,y-s);c.fillStyle='#3b82f6';c.fill()};
     if(st<4)for(let i=0;i<4;i++)drop(1010+i*40,620+((t*90+i*37)%90),22);else{for(let i=0;i<9;i++){const a=-.5+i*.12;ln([[1180,600],[1180-Math.cos(a)*(120+(t*300+i*40)%120),600+Math.sin(a)*(120+(t*300+i*40)%120)]],'#3b82f6',6)}rr(1170,575,60,50,10,'#475569')}}
   if(st>=3)tx(st>=4?'IP65 · dust tight · water jet OK':'IP54 · dust protected · splash OK',W/2,820,44,'#0f172a')}
 if(id==='noise'){title(st>=1?'AC + DC in one duct?':'Separate ducts');
   const duct=(x,y,w,lab,cols)=>{rr(x,y,w,170,18,'#e2e8f0','#64748b',5);cols.forEach((cl,i)=>ln([[x+20,y+30+i*24],[x+w-20,y+30+i*24]],cl,12));tx(lab,x+w/2,y+210,36,'#334155')};
   if(st==0){duct(150,300,560,'AC 230 V · power',[BRN,BLU,BRN,BLU,BRN]);duct(890,300,560,'DC 24 V · signal',[DBL,DBL,DBL,RED,BLK]);tick(800,650)}
   else{duct(300,300,1000,'AC + DC together',[BRN,DBL,BLU,DBL,BRN]);if(st>=2){c.beginPath();for(let x=320;x<1280;x+=6){const y=354+Math.sin(x*.12+t*20)*14*Math.sin(x*.02);x==320?c.moveTo(x,y):c.lineTo(x,y)}c.strokeStyle='#f59e0b';c.lineWidth=5;c.stroke();tx('NOISE → wrong sensor signal',W/2,760,50,'#dc2626');cross(1400,380,45)}}}
 if(id==='chain'){title(st>=9?'Power flow':'From supply to the machine');const B=[['415 / 230 V AC','#475569'],['ISOLATOR','#ca8a04'],['SPD','#16a34a'],['MCB','#2563eb'],['SMPS','#64748b'],['24 V DC','#dc2626'],['TERMINAL BLOCK','#475569'],['PLC','#1e3a8a'],['RELAY · CONTACTOR · VFD','#7c3aed'],['MACHINE','#0f172a']];
   const n=Math.min(B.length,st+1);const pos=i=>i<5?[120+i*290,250]:[120+(9-i)*290,600];
   for(let i=0;i<n;i++){const[x,y]=pos(i);rr(x,y,250,120,20,B[i][1]);tx(B[i][0],x+125,y+60,B[i][0].length>16?17:B[i][0].length>12?22:32,'#fff');if(i>0){const[px,py]=pos(i-1);const a=i==5?[[px+125,py+120],[x+125,y]]:i<5?[[px+250,py+60],[x,y+60]]:[[px,py+60],[x+250,y+60]];ln(a,'#94a3b8',8);flow(a,'#facc15',200,60,8)}}}
 if(id==='size'){title('SMPS size');const R=[['PLC','0.5 A'],['Sensors (8)','1.0 A'],['Relays (8)','1.2 A'],['HMI','0.6 A'],['Switch','0.2 A']];
   R.forEach((r,i)=>{rr(380,150+i*95,840,80,14,'#fff','#cbd5e1',3);tx(r[0],420,190+i*95,40,'#0f172a','left');tx(r[1],1180,190+i*95,40,'#1d4ed8','right')});
   if(st>=1){ln([[380,640],[1220,640]],'#0f172a',5);tx('Total 3.5 A  × 1.3 margin ≈ 4.6 A',W/2,700,44,'#0f172a');rr(560,760,480,90,20,'#16a34a');tx('Select 5 A SMPS',W/2,805,46,'#fff')}}
 if(id==='input'){title(st>=4?'Mismatch!':st>=1?'3-wire sensor':'Push button input');
   const P24=200,P0=760;ln([[120,P24],[1480,P24]],RED,10);ln([[120,P0],[1480,P0]],BLK,10);tx('+24 V',110,P24-40,38,RED,'left');tx('0 V',110,P0+45,38,BLK,'left');
   rr(1020,300,330,380,24,'#e5e7eb','#334155',5);tx('PLC',1185,340,42,'#0f172a');const X0=[1020,420],X1=[1020,520],SS=[1020,630];term(...X0,'X0',1);term(...X1,'X1',1);term(...SS,'S/S',1);
   const npn=st==3,mis=st>=4;const ssTo=(npn||mis)?P24:P0;ln([[SS[0],SS[1]],[960,SS[1]],[960,ssTo]],ssTo==P24?RED:BLK,8);
   // push button
   ln([[380,P24],[380,330]],RED,8);rr(330,330,100,70,12,'#16a34a','#14532d',4);ln([[380,400],[380,X0[1]],[X0[0],X0[1]]],DBL,8);tx('PB',380,300,32,'#14532d');
   const pbOn=st==0&&(t%3)>1;if(pbOn){flow([[380,P24],[380,X0[1]],[X0[0],X0[1]],[1060,X0[1]]]);flow([[SS[0],SS[1]],[960,SS[1]],[960,P0]])}led(1270,420,pbOn&&st==0);
   if(st>=1){const sx=640;rr(sx-60,330,120,220,30,'#94a3b8','#334155',4);tx('SENSOR',sx,580,30,'#334155');const sl=st>=2;led(sx,380,sl,'#f59e0b',14);
     ln([[sx-40,550],[sx-40,620],[sx-90,620],[sx-90,P24]],BRN,8);ln([[sx+40,550],[sx+40,P0]],BLU,8);ln([[sx,550],[sx,X1[1]+80],[X1[0]-60,X1[1]+80],[X1[0]-60,X1[1]],[X1[0],X1[1]]],BLK,8);
     tx('brown +',sx-150,600,30,BRN,'right');tx('blue 0V',sx+60,700,30,BLU,'left');tx('black signal',sx+90,X1[1]+110,30,BLK,'left');
     const ok=st==2||st==3;if(st>=2){tx(npn?'NPN → signal 0 V · S/S to +24 V':mis?'PNP sensor + S/S on +24 V → sensor LED ON, PLC LED OFF':'PNP → signal +24 V · S/S to 0 V',W/2,850,mis?36:40,mis?'#dc2626':'#0f172a');
       if(ok){const sp=[[sx,550],[sx,X1[1]+80],[X1[0]-60,X1[1]+80],[X1[0]-60,X1[1]],[1060,X1[1]]];flow(npn?sp.slice().reverse():sp);flow(npn?[[960,P24],[960,SS[1]],[SS[0],SS[1]]]:[[SS[0],SS[1]],[960,SS[1]],[960,P0]])}}
     led(1270,520,st==2||st==3);tx('X1 LED',1300,520,28,'#334155','left');if(mis){cross(1270,520,40)}}
   tx('X0 LED',1300,420,28,'#334155','left')}
 if(id==='output'){title(st==0?'Relay output vs Transistor output':'PLC output → interface relay → load');
   if(st==0){rr(150,220,580,520,30,'#fff','#cbd5e1',4);tx('RELAY OUTPUT',440,280,46,'#1e3a8a');ln([[300,450],[400,450],[540,400]],BLK,10);ln([[560,450],[640,450]],BLK,10);tx('AC + DC',440,580,44,'#16a34a');tx('slow · contact wears',440,650,36,'#64748b');
     rr(870,220,580,520,30,'#fff','#cbd5e1',4);tx('TRANSISTOR OUTPUT',1160,280,46,'#7c3aed');c.beginPath();c.arc(1160,450,80,0,7);c.strokeStyle=BLK;c.lineWidth=8;c.stroke();ln([[1120,400],[1120,500]],BLK,10);ln([[1120,430],[1190,390]],BLK,8);ln([[1120,470],[1190,510]],BLK,8);tx('DC only',1160,580,44,'#dc2626');tx('very fast',1160,650,36,'#64748b')}
   else{rr(80,300,230,300,24,'#e5e7eb','#334155',5);tx('PLC',195,340,42);term(310,450,'Y0',-1);const on=(t%4)>1.2;
     rr(520,330,300,240,24,'#1e7a3a','#14532d',4);tx('INTERFACE',670,370,30,'#fff');tx('RELAY',670,410,30,'#fff');rr(590,450,80,80,10,on?'#facc15':'#0f172a');tx('A1 A2',630,555,24,'#fff');ln([[700,520],[760,on?520:480]],'#fff',8);
     ln([[310,450],[590,490]],DBL,8);if(on)flow([[310,450],[590,490]]);ln([[780,520],[1000,520],[1000,450]],BRN,8);ln([[1000,300],[1000,240],[760,240],[760,480]],BRN,8);tx('230 V',880,210,30,BRN);
     c.beginPath();c.arc(1000,375,75,0,7);c.fillStyle=on?'#fde047':'#e2e8f0';c.fill();c.strokeStyle='#334155';c.lineWidth=6;c.stroke();tx('LOAD',1000,375,30,'#0f172a');if(on)flow([[760,240],[1000,240],[1000,300]],'#fb923c');
     tx('PLC output only drives a small coil',W/2,700,40,'#0f172a');if(st>=2){rr(1180,300,300,280,24,'#fff','#16a34a',6);tx('Relay fails?',1330,370,36,'#dc2626');tx('swap relay',1330,440,36,'#16a34a');tx('PLC safe ✓',1330,510,36,'#16a34a')}}}
 if(id==='motor'){title(st>=3?'Overload trip':'Contactor');const on=(st==1)||(st==2&&t<.2)||(st==0&&false);const trip=st>=3&&t>1.2;const run=st==1||(st>=3&&!trip);
   ['L1','L2','L3'].forEach((p,i)=>{const x=560+i*120;tx(p,x,170,34,BRN);ln([[x,200],[x,330]],BRN,8);ln([[x,run?330:300],[x+(run?0:40),run?400:390]],BLK,10);ln([[x,400],[x,560]],BRN,8);rr(x-40,560,80,70,8,trip&&i==1?'#fca5a5':'#e5e7eb','#334155',3);ln([[x,630],[x,720]],BRN,8);if(run)flow([[x,200],[x,720]],'#facc15',260,60,7)});
   rr(500,300,360,120,18,null,'#1e3a8a',5);tx('MAIN CONTACTS',360,360,30,'#1e3a8a','right');tx('OVERLOAD',460,595,30,'#b91c1c','right');if(trip)tx('TRIP!',1000,595,48,'#dc2626','left');
   rr(1050,250,220,150,20,run?'#facc15':'#e2e8f0','#334155',5);tx('COIL',1160,300,34);tx('A1 · A2',1160,350,30);ln([[1050,325],[860,325]],'#334155',4,[12,10]);
   c.beginPath();c.arc(680,790,70,0,7);c.fillStyle='#64748b';c.fill();tx('M',680,790,56,'#fff');if(run){for(let k=0;k<3;k++){const a=t*8+k*2.1;ln([[680,790],[680+Math.cos(a)*60,790+Math.sin(a)*60]],'#fff',6)}}
   tx(st==2?'coil OFF → motor stops':run?'coil ON → motor runs':trip?'overcurrent → overload trips':'',1160,500,38,trip?'#dc2626':'#0f172a')}
 if(id==='vfd'){title('VFD · speed control');const hz=st==0?Math.min(50,t*12):Math.min(50,t*10);c.beginPath();c.arc(560,520,260,Math.PI,2*Math.PI);c.strokeStyle='#cbd5e1';c.lineWidth=40;c.stroke();c.beginPath();c.arc(560,520,260,Math.PI,Math.PI+Math.PI*hz/50);c.strokeStyle='#2563eb';c.stroke();tx(hz.toFixed(1)+' Hz',560,470,80,'#1d4ed8');tx('frequency → speed',560,580,36,'#64748b');
   ln([[950,700],[1450,700]],'#334155',4);ln([[950,700],[950,250]],'#334155',4);tx('speed',960,230,30,'#334155','left');tx('time',1450,740,30,'#334155','right');const pts=[[950,700],[1050,700]];for(let k=0;k<=20;k++)pts.push([1050+k*15,700-k*20]);pts.push([1450,300]);ln(pts,'#16a34a',8);tx('soft start',1220,620,34,'#16a34a');ln([[1000,700],[1005,300],[1450,300]],'#dc2626',4,[10,10]);tx('direct start = high current',1220,260,28,'#dc2626')}
 if(id==='net'){title('Network');const ctr=[800,470];rr(680,410,240,120,20,'#475569');tx('SWITCH',800,470,36,'#fff');const N=[['PLC',300,250,'#1e3a8a'],['HMI',1300,250,'#0f766e'],['VFD',300,690,'#7c3aed'],['REMOTE I/O',1300,690,'#b45309'],['LAPTOP',800,800,'#0f172a']];
   N.slice(0,st>=1?5:4).forEach(([n,x,y,col],i)=>{ln([[x,y],ctr],'#22c55e',8);flow([[x,y],ctr],'#bbf7d0',160,70,7);rr(x-130,y-55,260,110,20,col);tx(n,x,y,34,'#fff')})}
 if(id==='estop'){title(st>=1?'E-stop pressed → coil supply cut':'E-stop in the coil circuit');const pr=st>=1;
   ln([[200,250],[1400,250]],RED,8);tx('control supply',200,210,30,RED,'left');rr(450,200,200,100,16,pr?'#fecaca':'#fff','#dc2626',6);tx('E-STOP (NC)',550,330,30,'#dc2626');ln([[480,250],[620,pr?200:250]],BLK,10);
   rr(800,200,220,100,16,'#e5e7eb','#334155',4);tx('PLC relay',910,330,30,'#334155');rr(1150,190,240,120,20,pr?'#e2e8f0':'#facc15','#334155',5);tx('COIL',1270,250,36);if(!pr)flow([[200,250],[1150,250]],'#facc15',240,60,8);
   c.beginPath();c.arc(800,600,110,0,7);c.fillStyle='#64748b';c.fill();tx('M',800,600,70,'#fff');if(!pr){for(let k=0;k<3;k++){const a=t*8+k*2.1;ln([[800,600],[800+Math.cos(a)*95,600+Math.sin(a)*95]],'#fff',8)}}tx(pr?'machine stops at once · no program needed':'running',W/2,800,40,pr?'#dc2626':'#16a34a');if(pr)tx('HARDWIRED',W/2,140,40,'#dc2626')}
 if(id==='colors'){title('Wire colour standard');const R=[['Line (L)',[BRN,RED],'brown or red'],['Neutral (N)',[BLU],'blue'],['Earth (PE)',['gy'],'green-yellow'],['+24 V DC',[RED],'red'],['0 V',[BLK],'black'],['DC signal',[DBL],'dark blue']];
   R.forEach(([n,cols,d],i)=>{if(i>(st<1?2:5))return;const y=180+i*110;tx(n,180,y,40,'#0f172a','left');cols.forEach((cl,j)=>{const L=cols.length>1?190:400,x=560+j*210;if(cl==='gy'){for(let s=0;s<10;s++)ln([[x+s*40,y],[x+s*40+40,y]],s%2?YL:GY,26)}else ln([[x,y],[x+L,y]],cl,26)});tx(d,1050,y,36,'#475569','left')})}
 if(id==='ferrule'){title('Ferrule');rr(300,380,500,60,30,'#2563eb');for(let i=0;i<9;i++)ln([[800,395+i*6],[950+(st==0?i*8:0),388+i*(st==0?11:7)]],'#b45309',4);if(st>=1){rr(820,370,220,80,8,'#cbd5e1','#64748b',3);rr(780,360,60,100,10,'#1d4ed8')}tx(st==0?'loose strands → short circuit':'crimped ferrule · no copper visible',W/2,600,44,st==0?'#dc2626':'#16a34a');if(st==0)cross(1100,420,40);else tick(1150,420,40)}
 if(id==='numbers'){title('Wire numbers');const sl=(x,y,s)=>{rr(x-50,y-24,100,48,8,'#fff','#334155',3);tx(s,x,y,26,'#0f172a')};
   rr(80,300,220,320,20,'#e5e7eb','#334155',4);tx('TB',190,330,34);rr(1300,300,220,320,20,'#e5e7eb','#334155',4);tx('PLC',1410,330,34);rr(700,260,200,90,14,'#16a34a');tx('PB',800,305,32,'#fff');
   const w1=[[300,420],[700,420]],w2=[[900,420],[1300,420]];ln(w1,RED,8);ln(w2,DBL,8);const hiA=st>=2&&st<5,hiB=st>=4;sl(360,380,'24V');sl(640,380,'24V');sl(960,380,'X0');sl(1240,380,'X0');
   if(st>=2){[[360,380],[640,380]].forEach(([x,y])=>{c.strokeStyle='#f59e0b';c.lineWidth=6;c.strokeRect(x-58,y-32,116,64)})}
   if(st>=3){[500,560].forEach((y,i)=>{ln([[300,y],[700+i*300,y]],RED,8);sl(360,y-40,'24V');sl(640+i*300,y-40,'24V')});tx('same potential = same number',W/2,700,40,'#0f172a')}
   if(st>=4){ln([[1300,560],[1100,560]],DBL,8);sl(1240,520,'Y0');sl(1160,520,'Y0')}
   if(st>=5){rr(560,740,480,120,10,'#fff','#334155',4);tx('DRAWING · follow the number',800,800,34,'#1d4ed8')}}
 if(id==='earth'){title('Earth = safety');rr(300,250,380,320,20,'#94a3b8','#334155',5);tx('MOTOR / PANEL BODY',490,410,30,'#fff');ln([[490,570],[490,760],[1100,760]],GY,12);for(let s=0;s<14;s++)ln([[490,570+s*14],[490,584+s*14]],s%2?YL:GY,12);
   ln([[1060,760],[1140,760]],BLK,10);ln([[1075,785],[1125,785]],BLK,8);ln([[1090,810],[1110,810]],BLK,6);tx('EARTH',1100,850,32,'#0f172a');flow([[490,570],[490,760],[1100,760]],'#facc15',260,60,8);tx('leakage current → earth',1150,500,40,'#16a34a');tx('no shock to the operator',1150,570,40,'#16a34a')}
}
/*EP28DIAGE*/
