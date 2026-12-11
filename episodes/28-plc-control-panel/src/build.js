/*EP28BUILD*/
async function buildEp28(){
  stopAudio();S.playing=false;S.scenes=[];S.sel=null;S.music=null;setAspect('16:9');S.narrOff=0;S.art='sketch';
  try{await document.fonts.load('700 30px InkHand')}catch(_){}try{await window.EP28G_READY}catch(_){}
  const A=EP28_A,NARR=EP28_NARR,END=NARR+.4;S.g3q=.9;
  const s=newScene({name:'EP28 – PLC control panel',style:'white',transition:'cut',trans:0,hold:0});s.minDur=END;S.scenes.push(s);
  const K=ep10Kit(s,A,NARR),{ng,T,card}=K,BLU=NG.blue,RED=NG.red,DK='#1e293b',AMB='#b45309',GRN='#15803d';
  const PS=p=>EP28_ON[p]!=null?Math.max(0,EP28_ON[p]-.12):0,PE=p=>p>=26?END:PS(p+1);
  const KE=EP28_K,k=(n,d,i=0)=>KE[n]&&KE[n][i]!=null&&Math.abs(KE[n][i]-d)<4?KE[n][i]:d;
  const chip=(t,win,bg=BLU,o={})=>card(o.x??28,o.y??22,o.w||Math.min(900,70+t.length*17),62,t,[win[0],win[1]-.05],{bg,size:28,color:'#fff',...o});
  const info=(t,win,o={})=>card(o.x??28,o.y??96,o.w||Math.min(760,60+t.length*14),58,t,[win[0],win[1]-.05],{size:22,bg:o.bg||DK,color:'#fff'});
  const pop=(t,win,x,y,o={})=>card(x,y,o.w||Math.min(560,50+t.length*16),o.h||60,t,[win[0],win[1]-.05],{size:o.size||26,bg:o.bg||'#f8fafc',color:o.color||'#0f172a'});
  const V=(x,y,z,lx,ly,lz)=>[x,y,z,lx,ly,lz],c7=(t,v)=>[t,...v];
  const hold=ks=>{const r=[ks[0]];for(let i=1;i<ks.length;i++){r.push([ks[i][0]-.03,...ks[i-1].slice(1)]);r.push(ks[i])}return r};
  const cutK=ks=>{const r=[ks[0]];for(let i=1;i<ks.length;i++){const p=r[r.length-1],q=ks[i];if(Math.hypot(q[1]-p[1],q[3]-p[3])>2.5&&q[0]-p[0]>.05)r.push([q[0]-.03,...p.slice(1)]);r.push(q)}return r};
  const dc=(n,f=1,dx=.06)=>{const b=ep28box(n),m=Math.max(b.s[0],b.s[1]);return V(b.c[0]+dx,b.c[1]+.03,b.zmax+m*1.75*f+.14,b.c[0],b.c[1],b.zmax-.02)};
  const PW=V(0,1.15,4.7,0,1.0,0),PW2=V(.9,1.2,4.2,0,1.0,0),DOORF=V(0,1.15,3.1,0,1.05,0),BRD=V(6,1.15,3.45,6,1.15,0),ENC=V(-6.5,1.25,6.4,-6.5,1.0,0);
  const HC=k=>{const s=ep28hsize(k),m=Math.max(s[0],s[1],s[2]*.8),h=s[1]*.62/m;return V(10.05,.6+h/2+.12,1.55,10,.6+h/2,0)};
  /* shot list – all keys collected, one g3 element for the whole video */
  const cam=[],hl=[[0,'']],hero=[[0,'']],dg=[],glow=[[0,'']],air=[[0,0]];
  const C=(t,v)=>cam.push(c7(t,v)),HL=(t,s)=>hl.push([t,s]),HR=(t,s)=>hero.push([t,s]),D=(t,id,st=0)=>dg.push([t,id,st]),G=(t,s)=>glow.push([t,s]);
  const asm=[],apIn=[[0,0]],harn=[[0,0]],aglow=[[0,'']];const AS=(t,n)=>asm.push([t,n]);const AW=V(13,1.05,4.1,13,1.0,-.2);
  const dcA=(n,f=1)=>{const v=dc(n,f);v[0]+=13;v[3]+=13;return v};const doorK=[[0,0]],isoK=[[0,0]],tripK=[[0,0]],covK=[[0,0]],spdK=[[0,0]],bench=[[0,'']],co=[],ipK=[[0,0]];const BN=(t,m)=>bench.push([t,m]),CO=(t0,t1,n,l,sd=1)=>co.push([t0,t1,n,l,n.startsWith('b:')?1:sd]),IP=(t,v)=>ipK.push([t,v]);
  const TY=.8,VIN=V(13.75,1.15,2.7,13.6,1.0,0),VPLC=V(12.85,1.3,1.4,12.8,1.18,-.1),VOUT=V(13.75,.95,2.9,13.55,.8,0),VES=V(13.85,1.6,2.7,13.65,1.45,0);
  const WE=ep28enc('wall_single'),IPC=V(WE.c[0]+.35,WE.c[1]+.2,WE.zmax+2.3,WE.c[0]+.2,WE.c[1],WE.zmax);
  ng('fill',{x:0,y:0,w:W,h:H,col:'#0f172a',noPop:true},[0,END]);
  const G3O={shot:'stage28',x:0,y:0,w:W,h:H,noPop:true,cam:[],hl,hero,dg,glow,air,bench,co,ip:ipK,asm,apIn,harn,aglow,door:doorK,iso:isoK,trip:tripK,cover:covK,spd:spdK};const g3el=ng('g3',G3O,[0,PS(25)]);
  /* P0 intro */
  C(0,V(.4,1.3,6.2,0,1.0,0));C(T(0,3),PW);HL(T(0,4)+1,'plc');HL(T(0,5),'');
  chip('Assembly line → who controls it?',[T(0,0),T(0,3)],'#475569');card(380,520,520,96,'CONTROL PANEL',[T(0,3)-.05,T(0,5)],{bg:'#f8fafc',size:46});pop('Brain + nerves of the machine',[T(0,4),T(0,5)],400,630,{w:480});
  card(240,250,800,110,'PLC CONTROL PANEL',[T(0,5)-.05,PE(0)],{bg:BLU,size:46,color:'#fff'});card(340,380,600,70,'part by part · basic to wiring',[T(0,5)+.3,PE(0)],{size:28,bg:'#f8fafc'});
  /* P1 enclosure */
  C(PS(1),ENC);chip('Enclosure',[PS(1),PE(1)]);HL(T(1,2),'wall_single');HL(T(1,3),'floor_double');HL(T(1,4),'floor_double');HL(T(1,5),'wall_single,floor_double');HL(T(1,6),'ss_single');HL(PE(1)-.1,'');
  pop('Wall mount',[T(1,2),T(1,3)],60,600);pop('Floor standing',[T(1,3),T(1,4)],500,600);pop('Single door · Double door',[T(1,4),T(1,5)],400,600,{w:520});pop('Mild steel · powder coated',[T(1,5),T(1,6)],380,600,{w:520});pop('Stainless steel · food, pharma',[T(1,6),PE(1)],720,600,{w:520});
  /* P2 IP */
  C(PS(2),IPC);HL(PS(2),'wall_single');chip('IP rating',[PS(2),PE(2)]);card(1000,120,200,90,'IP ? ?',[T(2,1),T(2,3)],{bg:'#f8fafc',size:40});pop('1st digit = dust · 2nd digit = water',[T(2,2),T(2,3)],60,600,{w:600});IP(T(2,2),1);
  card(1000,120,200,90,'IP 54',[T(2,3),T(2,4)],{bg:'#fde68a',size:40});pop('IP54 · dust + splash protected',[T(2,3),T(2,4)],60,600,{w:560});IP(T(2,3),2);card(1000,120,200,90,'IP 65',[T(2,4),PE(2)],{bg:'#bae6fd',size:40});pop('IP65 · dust tight · water jet OK',[T(2,4),PE(2)],60,600,{w:560});IP(T(2,4),3);IP(PE(2),0);HL(PE(2)-.1,'');
  /* P3 mounting plate */
  C(PS(3),PW2);doorK.push([PS(3)+.2,0],[PS(3)+1.6,1,'e']);HL(T(3,0)+1.5,'plate');HL(T(3,3),'');C(T(3,2),AW);apIn.push([T(3,2)-.1,0],[T(3,2)+1.3,1,'o']);HL(T(3,2),'');C(T(3,3),V(12.9,1.25,2.2,13,1.2,-.1));AS(T(3,6)+.2,'mcb');chip('Mounting plate · DIN rail',[PS(3),PE(3)]);pop('Mounting plate',[T(3,0)+1.5,T(3,3)],60,560);pop('DIN rail · 35 mm',[T(3,3),PE(3)],60,560);pop('click on · click off',[T(3,6),PE(3)],60,640);
  /* P4 duct */
  C(PS(4),V(12.7,1.0,2.0,12.7,.95,-.1));chip('Wire duct',[PS(4),T(4,5)]);covK.push([T(4,2)-.3,0],[T(4,2)+.6,1,'e'],[T(4,3),1],[T(4,3)+.6,0,'e']);pop('Slotted channel',[T(4,1),T(4,3)],60,560);pop('Cover on → clean panel',[T(4,3),T(4,4)],60,560);pop('Keep spare space',[T(4,4),T(4,5)],60,560);
  C(T(4,5),V(0,1.2,2.8,0,1.15,0));G(T(4,5),'wire_L_in,wire_N_in,wire_L_smps,wire_N_smps');pop('AC 230 V power · own duct',[T(4,5),T(4,5)+2.5],60,600,{w:480,bg:'#fde68a'});G(T(4,5)+2.5,'wire_24v_out,wire_0v_out,wire_x0,wire_x1,wire_ss');pop('DC 24 V signal · separate duct',[T(4,5)+2.5,T(4,6)],60,600,{w:480,bg:'#bfdbfe'});
  G(T(4,6),'wire_L_smps,wire_N_smps,wire_x0,wire_x1');pop('Together? ⚠ noise → wrong sensor signal',[T(4,6),PE(4)],60,600,{w:640,bg:'#fee2e2',color:'#991b1b'});G(PE(4)-.1,'');
  /* P5 gland */
  C(PS(5),HC('gland'));HR(PS(5),'gland');chip('Cable gland',[PS(5),PE(5)]);pop('cable in · dust + water sealed',[T(5,2),PE(5)],60,600,{w:520});
  /* P6 isolator */
  C(PS(6),AW);HR(PS(6),'');C(T(6,2),AW);AS(T(6,2)+.2,'isolator');C(T(6,2)+1.4,dcA('isolator',.9));HL(T(6,2)+1.4,'a:isolator');chip('Main isolator',[T(6,2),PE(6)],'#a16207');CO(T(6,2)+1.6,T(6,4),'a:isolator','Main isolator',1);isoK.push([T(6,3)+.3,0],[T(6,3)+1,1,'e'],[T(6,4)-.2,1],[T(6,4)+.4,0,'e']);pop('OFF = whole panel off',[T(6,3)+1,T(6,4)],60,600);
  pop('Door interlock · ON = door locked',[T(6,4),T(6,6)],60,600,{w:560});pop('⚠ Incoming terminals still LIVE',[T(6,6),PE(6)],60,600,{bg:'#fee2e2',color:'#991b1b',w:560});aglow.push([T(6,6),'wire_L_in,wire_N_in'],[PE(6)-.1,'']);
  /* P7 SPD */
  C(PS(7),AW);AS(PS(7)+.3,'spd');C(PS(7)+1.4,dcA('spd',1));HL(PS(7)+1.4,'a:spd');chip('Surge protection device (SPD)',[PS(7),PE(7)],GRN);CO(PS(7)+1.6,PE(7),'a:spd','SPD',1);pop('Spike → earth · devices safe',[T(7,1)+1,PE(7)],60,600,{w:520});
  /* P8 MCB */
  C(PS(8),dcA('mcb',1));HL(PS(8),'a:mcb');chip('MCB · miniature circuit breaker',[PS(8),PE(8)]);CO(PS(8)+.4,T(8,2),'a:mcb','MCB · C16 / C32',1);tripK.push([T(8,2)+1.8,0],[T(8,2)+2.1,1,'i'],[T(8,4),1],[T(8,4)+.4,0]);pop('Short circuit / overcurrent → TRIP',[T(8,2),T(8,3)],60,600,{w:560,bg:'#fee2e2',color:'#991b1b'});
  pop('SMPS · Drive · Fan → own MCB each',[T(8,4),T(8,5)],60,600,{w:560});pop('One fault → only that branch off',[T(8,5),PE(8)],60,600,{w:560});tripK.push([T(8,5)+.4,0],[T(8,5)+.7,1,'i'],[PE(8)-.3,1],[PE(8),0]);
  /* P9 SMPS */
  C(PS(9),V(-.2,1.75,2.4,-.2,1.6,0));HL(PS(9),'isolator');G(PS(9),'wire_L_in,wire_N_in');pop('Incoming 415 / 230 V AC',[T(9,1),T(9,2)],60,600,{w:480});HL(T(9,1)+1.5,'mcb');G(T(9,2),'wire_L_smps,wire_N_smps');HL(T(9,2),'smps');C(T(9,2),V(-.35,1.35,2.2,-.3,1.25,0));pop('PLC · sensor · push button = 24 V DC',[T(9,2),T(9,3)],60,600,{w:600});
  C(T(9,3),AW);AS(T(9,3)+.2,'smps');C(T(9,3)+1.3,dcA('smps',.9));HL(T(9,3)+1.3,'a:smps');chip('SMPS · 230 V AC → 24 V DC',[T(9,3),T(9,7)]);CO(T(9,3)+1.5,T(9,4),'a:smps','SMPS 24 V',1);pop('Input · L  N  PE',[T(9,4),T(9,5)],60,600);pop('Output · +V  −V  (24 V / 0 V)',[T(9,5),T(9,6)],60,600,{w:520});pop('DC OK LED · voltage adjust pot',[T(9,6),T(9,7)],60,600,{w:520});
  ['PLC 0.5 A','Sensors 1.0 A','Relays 1.2 A','HMI 0.6 A','Switch 0.2 A'].forEach((r,i)=>card(900,110+i*64,330,56,r,[T(9,7)+i*.35,T(9,8)],{size:24,bg:'#f8fafc'}));card(830,440,400,60,'3.5 A × 1.3 ≈ 4.6 A',[T(9,7)+2.4,T(9,8)],{size:26,bg:DK,color:'#fff'});card(860,510,340,64,'→ 5 A SMPS',[T(9,7)+3.4,T(9,8)],{size:30,bg:GRN,color:'#fff'});C(T(9,8),AW);AS(T(9,8)+.2,'transformer');C(T(9,8)+1.2,dcA('transformer',1));HL(T(9,8)+1.2,'a:transformer');chip('Control transformer · 230 V AC control',[T(9,8),PE(9)],'#475569');CO(T(9,8)+1.4,PE(9),'a:transformer','Control transformer',-1);
  /* P10 terminal block */
  C(PS(10),AW);AS(PS(10)+.2,'tb');harn.push([PS(10)+1.2,1]);C(PS(10)+1.6,dcA('tb',.55));HL(PS(10)+1.6,'a:tb');chip('Terminal block',[PS(10),T(10,3)]);aglow.push([PS(10)+1.6,'wire_24v_out,wire_0v_out'],[T(10,1),'']);
  C(T(10,3),HC('terminals'));HL(T(10,3),'');HR(T(10,3),'terminals');pop('Grey · feed through',[T(10,3),T(10,4)],60,600);pop('Green-yellow · earth (PE)',[T(10,4),T(10,5)],60,600);pop('Fuse terminal',[T(10,5),T(10,6)],60,600);pop('Jumper · share 24 V',[T(10,6),T(10,7)],60,600);
  C(T(10,7),dcA('tb',.55));HR(T(10,7),'');HL(T(10,7),'a:tb');pop('↑ panel wire',[T(10,7),PE(10)],60,180);pop('↓ field wire (machine)',[T(10,7)+1.2,PE(10)],60,560);
  /* P11 PLC */
  C(PS(11),AW);AS(PS(11)+.2,'plc');C(PS(11)+1.2,dcA('plc',.9));HL(PS(11)+1.2,'a:plc');chip('PLC · the brain',[PS(11),PE(11)],'#1e3a8a');CO(PS(11)+1.4,T(11,1),'a:plc','PLC',1);C(T(11,1),dcA('plc',.9));pop('Compact · power + CPU + I/O in one body',[T(11,1),T(11,2)],60,600,{w:600});
  C(T(11,2),HC('plc-modular'));HR(T(11,2),'plc-modular');HL(T(11,2),'');pop('Modular · power | CPU | I/O modules',[T(11,2),T(11,4)],60,600,{w:600});
  C(T(11,4),dcA('plc',.9));HR(T(11,4),'');HL(T(11,4),'a:plc');pop('Input → program → output',[T(11,5),T(11,6)],60,600,{w:520});pop('Each I/O has an LED',[T(11,6),T(11,8)],60,600);pop('Troubleshoot: check the LED first',[T(11,8),PE(11)],60,600,{w:560});
  /* P12 inputs */
  HL(PS(12),'');C(PS(12),HC('pushbutton'));HR(PS(12),'pushbutton');HR(T(12,1)+3.6,'sensor');chip('PLC inputs',[PS(12),T(12,2)],'#1e3a8a');pop('push button · selector · limit switch · sensor',[T(12,1),T(12,2)],60,600,{w:640});
  C(T(12,2),VIN);HR(T(12,2),'');BN(T(12,2),'pb');BN(T(12,2)+1.2,'pbOn');CO(T(12,2)+.2,T(12,4),'b:pb','Push button',-1);CO(T(12,2)+.6,T(12,4),'a:tb','to terminal block → PLC X0',-1);pop('+24 V → button → X0 · S/S → 0 V',[T(12,2),T(12,4)],60,600,{w:560});
  BN(T(12,4),'sens');CO(T(12,4),T(12,5),'b:sensor','3-wire sensor',-1);C(T(12,5),V(14.2,1.1,1.3,14.25,1.0,.05));pop('brown + · blue 0 V · black signal',[T(12,5),T(12,6)],60,600,{w:560});
  C(T(12,6),VIN);BN(T(12,6),'pnp');pop('PNP → S/S to 0 V',[T(12,6),T(12,7)],60,600,{bg:'#dcfce7',color:'#166534'});BN(T(12,7),'npn');pop('NPN → S/S to +24 V',[T(12,7),T(12,8)],60,600,{bg:'#dbeafe',color:'#1e3a8a'});
  BN(T(12,8),'mis');C(T(12,9),VPLC);pop('PNP sensor + S/S on +24 V',[T(12,8),PE(12)],60,600,{w:520,bg:'#fee2e2',color:'#991b1b'});pop('sensor LED ON · PLC X1 LED OFF ✗',[T(12,9),PE(12)],60,670,{w:560,bg:'#fee2e2',color:'#991b1b'});
  /* P13 outputs */
  C(PS(13),VPLC);BN(PS(13),'out');CO(PS(13)+.3,T(13,3),'a:plc','PLC output · Y0',1);pop('Relay output · AC + DC · slow',[T(13,1),T(13,2)],60,600,{w:520});pop('Transistor output · DC · very fast',[T(13,2),T(13,3)],60,600,{w:540});
  C(T(13,3),AW);AS(T(13,4),'relay');C(T(13,4)+1.2,dcA('relay',.8));HL(T(13,4)+1.2,'a:relay');CO(T(13,4)+1.3,T(13,7),'a:relay','Interface relay',1);aglow.push([T(13,5),'wire_y0,wire_coil'],[T(13,7),'']);BN(T(13,5),'outOn');pop('Y0 → relay coil → contact → load',[T(13,5),T(13,7)],60,600,{w:560});pop('relay fails → swap relay · PLC safe',[T(13,7),T(13,8)],60,600,{w:580,bg:'#dcfce7',color:'#166534'});AS(T(13,8)+.2,'ssr');C(T(13,8),dcA('ssr',.9));HL(T(13,8),'a:ssr');chip('SSR · solid state relay',[T(13,8),PE(13)],'#0f766e');pop('no contact · silent · long life',[T(13,9),PE(13)],60,600,{w:520});
  /* P14 contactor */
  C(PS(14),AW);HR(PS(14),'');AS(PS(14)+.2,'contactor');AS(PS(14)+.6,'overload');C(PS(14)+1.2,dcA('contactor',1.1));HL(PS(14)+1.2,'a:contactor,a:overload');chip('Contactor',[PS(14),T(14,2)]);CO(PS(14)+1.3,T(14,2),'a:contactor','Contactor',1);CO(PS(14)+1.7,T(14,2),'a:overload','Overload relay',1);
  C(T(14,2),VOUT);HL(T(14,2),'');HR(T(14,2),'');BN(T(14,2),'out');BN(T(14,2)+1.5,'outOn');CO(T(14,2),T(14,3),'a:contactor','A1 · A2 coil ON',1);CO(T(14,2)+1,T(14,4),'b:motor','Motor runs',1);BN(T(14,3),'out');pop('coil OFF → motor stops',[T(14,3),T(14,4)],60,600);
  BN(T(14,4)+.2,'outOn');CO(T(14,4),T(14,6),'a:overload','Overload relay',1);BN(T(14,5)+2.5,'trip');pop('too much current → overload trips',[T(14,5),T(14,7)],60,600,{w:560,bg:'#fee2e2',color:'#991b1b'});
  C(T(14,7),dcA('mpcb',1));AS(T(14,7)-.4,'mpcb');HL(T(14,7)+.3,'a:mpcb');chip('MPCB · motor protection circuit breaker',[T(14,7),PE(14)],'#475569');CO(T(14,7)+.5,PE(14),'a:mpcb','MPCB',1);
  /* P15 VFD */
  C(PS(15),VOUT);HL(PS(15),'');AS(T(15,2)-.2,'vfd');C(T(15,2)+.6,dcA('vfd',.9));HL(T(15,2)+.6,'a:vfd');chip('VFD · variable frequency drive',[T(15,2),T(15,3)],'#7c3aed');C(T(15,3),VOUT);HL(T(15,3),'');BN(T(15,3),'vfd');spdK.push([T(15,3),0],[T(15,3)+4,1.6,'e']);CO(T(15,3),PE(15),'a:vfd','VFD',1);['10 Hz','25 Hz','50 Hz'].forEach((h,i)=>card(1000,130,180,80,h,[T(15,3)+i*1.4,i<2?T(15,3)+(i+1)*1.4:T(15,4)],{bg:'#ede9fe',size:36,color:'#5b21b6'}));pop('soft start · low current',[T(15,4),T(15,5)],60,600);pop('run · speed signal / network',[T(15,5),PE(15)],60,600,{w:520});CO(T(15,5),PE(15),'b:motor','Motor speed',1);
  /* P16 network */
  C(PS(16),AW);HR(PS(16),'');BN(PS(16),'');AS(PS(16)+.5,'switch');pop('PLC · drive · HMI · remote I/O on one network',[T(16,1),T(16,2)],60,600,{w:640});C(T(16,2),dcA('switch',1));HL(T(16,2),'a:switch');chip('Network switch · 24 V',[T(16,2),T(16,5)]);CO(T(16,2)+.3,T(16,5),'a:switch','Ethernet switch',-1);CO(T(16,5),PE(16),'a:switch','Laptop → online',-1);
  /* P17 door */
  doorK.push([PS(17)-.6,1],[PS(17)+.6,0,'e']);C(PS(17),DOORF);chip('Panel door = operator side',[PS(17),PE(17)]);pop('HMI touch screen',[T(17,1),T(17,4)],60,520);pop('status · count · alarm · settings',[T(17,2),T(17,4)],60,600,{w:520});
  card(60,520,170,56,'START',[T(17,5),PE(17)],{bg:'#16a34a',color:'#fff',size:24});card(240,520,170,56,'STOP',[T(17,5)+.6,PE(17)],{bg:'#dc2626',color:'#fff',size:24});card(420,520,170,56,'RESET',[T(17,5)+1.2,PE(17)],{bg:'#eab308',size:24});
  card(60,590,260,56,'● running',[T(17,6),PE(17)],{bg:'#dcfce7',color:'#166534',size:24});card(330,590,260,56,'● fault',[T(17,6)+.8,PE(17)],{bg:'#fee2e2',color:'#991b1b',size:24});pop('Temperature controller · selector switch',[T(17,7),PE(17)],60,660,{w:600});
  /* P18 E-stop */
  C(PS(18),HC('estop'));HR(PS(18),'estop');chip('Emergency stop',[PS(18),T(18,3)],'#dc2626');pop('red mushroom · yellow background',[T(18,1),T(18,2)],60,600,{w:520});pop('press → locks · twist to release',[T(18,2),T(18,3)],60,600,{w:520});
  C(T(18,3),VES);HR(T(18,3),'');BN(T(18,3),'estop');CO(T(18,3),PE(18),'b:estop','E-stop NC · in coil line',-1);BN(PE(18),'');pop('hardwired · not through the program',[T(18,3),T(18,5)],60,600,{w:560});BN(T(18,5)+.8,'estopP');pop('pressed → coil cut → machine stops',[T(18,5)+.8,PE(18)],60,600,{w:600,bg:'#fee2e2',color:'#991b1b'});
  /* P19 colours + ferrule */
  doorK.push([PS(19)-1.4,0],[PS(19)-.1,1,'e']);C(PS(19),dc('tb',.6));HL(PS(19),'tb');[['L · brown / red','#7c3a12'],['N · blue','#2563eb'],['PE · green-yellow','#15803d']].forEach(([t,c],i)=>card(60+i*300,560,280,60,t,[T(19,2)+i*.8,T(19,3)],{bg:c,color:'#fff',size:22}));[['+24 V · red','#dc2626'],['0 V · black','#111827'],['DC signal · dark blue','#1e3a8a']].forEach(([t,c],i)=>card(60+i*300,560,280,60,t,[T(19,3)+i*.8,T(19,4)],{bg:c,color:'#fff',size:22}));
  C(T(19,4),HC('ferrule'));HL(T(19,4),'');HR(T(19,4),'ferrule');pop('ferrule crimped · no loose strands',[T(19,4),PE(19)],60,600,{w:560});
  /* P20 numbers */
  C(PS(20),V(-.15,.62,1.05,-.15,.4,-.1));HR(PS(20),'');HL(PS(20),'tb');pop('number sleeve on every wire',[PS(20),T(20,2)],60,600,{w:500});pop('same number at both ends',[T(20,2),T(20,3)],60,600,{w:460});pop('same potential = same number',[T(20,3),T(20,5)],60,600,{w:500});
  ['24V','24V','0V','X0','Y0'].forEach((t,i)=>card(860+(i%3)*130,120+Math.floor(i/3)*70,120,56,t,[T(20,4)+i*.4,T(20,6)],{bg:'#f8fafc',size:28}));pop('fault? follow the number on the drawing',[T(20,6),T(20,7)],60,600,{w:600});HL(T(20,7),'');C(T(20,7),V(.4,1.0,3.0,0,.9,0));pop('drawing pocket on the door',[T(20,7)+.6,PE(20)],60,600,{w:520});
  /* P21 earth */
  C(PS(21),PW2);doorK.push([PS(21),.9],[PS(21)+.3,1]);G(PS(21),'wire_PE_in,wire_PE_smps,door_earth_strap');chip('Earth · green-yellow',[PS(21),T(21,3)],GRN);pop('door earth strap',[T(21,2),T(21,3)],60,600);pop('leakage → earth · no shock',[T(21,3),PE(21)],60,600,{bg:'#dcfce7',color:'#166534'});
  /* P22 cooling */
  C(PS(22),V(1.6,1.2,4.0,.2,1.0,0));HL(PS(22),'smps,vfd');chip('Cooling',[PS(22),PE(22)],'#0369a1');pop('too hot → PLC hangs · drive trips',[T(22,2),T(22,4)],60,600,{w:540,bg:'#fee2e2',color:'#991b1b'});
  HL(T(22,4),'fan');air.push([T(22,4),1],[PE(22),0]);pop('filter fan (bottom) · outlet filter (top)',[T(22,4),T(22,6)],60,600,{w:600});pop('clean the filter regularly',[T(22,6),PE(22)],60,600,{w:480});
  /* P23 summary */
  C(PS(23),V(.5,1.25,4.3,0,1.0,0));HL(PS(23),'');G(PS(23),'wire_L_in,wire_N_in');HL(T(23,1),'isolator,spd,mcb');HL(T(23,2),'smps');G(T(23,2),'wire_L_smps,wire_N_smps,wire_24v_out,wire_0v_out');HL(T(23,3),'tb');HL(T(23,4),'plc,relay,contactor,vfd');G(T(23,4),'wire_plc_24v,wire_plc_0v,wire_x0,wire_y0,wire_coil');HL(T(23,5),'');G(T(23,5),'');
  [['Isolator · SPD · MCB',T(23,1)],['SMPS 24 V',T(23,2)],['Terminal block',T(23,3)],['PLC → relay · contactor · VFD',T(23,4)]].forEach(([t,tt],i)=>card(40+i*300,610,290,64,t,[tt,PE(23)],{bg:['#a16207','#475569','#334155','#1e3a8a'][i],color:'#fff',size:20}));
  /* P24 – P26 */
  C(PS(24),V(.6,1.3,5.6,0,1.0,0));HL(PS(24),'');chip('My real panels →',[PS(24),PE(24)],AMB);
  ng('fill',{x:0,y:0,w:W,h:H,col:'#0f172a',noPop:true},[PS(25),END]);card(340,200,600,90,'NEXT VIDEO',[PS(25),PE(25)],{bg:'#f8fafc',size:38});card(290,320,700,120,'WRITE THE PLC PROGRAM',[T(25,0)+.8,PE(25)],{bg:AMB,size:40,color:'#fff'});card(290,480,700,76,'real software · for this panel',[T(25,0)+1.5,PE(25)],{size:24,bg:DK,color:'#e2e8f0'});
  ng('eqv',{key:'hand-thumbs-up',x:330,y:120,w:420,h:480,noPop:true},[PS(26),END]);card(800,130,420,90,'LIKE',[T(26,0)+1,END],{bg:BLU,size:40,color:'#fff'});card(800,240,420,90,'SHARE',[T(26,0)+2,END],{bg:NG.teal,size:40,color:'#fff'});card(800,350,420,100,'SUBSCRIBE',[T(26,1)+2,END],{bg:RED,size:44,color:'#fff'});
  const CK=cutK(cam.sort((a,b)=>a[0]-b[0]));G3O.cam=CK;if(g3el&&g3el!==G3O)g3el.cam=CK;s.els.forEach(e=>{if(e.kind==='g3'&&e.shot==='stage28')e.cam=CK});[hl,hero,dg,glow,air,bench,ipK,apIn,harn,aglow].forEach(a=>a.sort((x,y)=>x[0]-y[0]));
  s.els.forEach(e=>{if(e.kind==='card2')e.instant=true});S.captions=false;S.showHand=false;S.penSprite=false;S.cardsDraw=false;S.cur=0;S.pin=false;S.t=1;refresh();
}
/*EP28BUILDE*/
