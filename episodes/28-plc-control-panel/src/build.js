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
  const doorK=[[0,0]],isoK=[[0,0]],tripK=[[0,0]],covK=[[0,0]],spdK=[[0,0]];
  ng('fill',{x:0,y:0,w:W,h:H,col:'#0f172a',noPop:true},[0,END]);
  const G3O={shot:'stage28',x:0,y:0,w:W,h:H,noPop:true,cam:[],hl,hero,dg,glow,air,door:doorK,iso:isoK,trip:tripK,cover:covK,spd:spdK};const g3el=ng('g3',G3O,[0,PS(25)]);
  /* P0 intro */
  C(0,V(.4,1.3,6.2,0,1.0,0));C(T(0,3),PW);HL(T(0,4)+1,'plc');HL(T(0,5),'');
  chip('Assembly line → who controls it?',[T(0,0),T(0,3)],'#475569');card(380,520,520,96,'CONTROL PANEL',[T(0,3)-.05,T(0,5)],{bg:'#f8fafc',size:46});pop('Brain + nerves of the machine',[T(0,4),T(0,5)],400,630,{w:480});
  card(240,250,800,110,'PLC CONTROL PANEL',[T(0,5)-.05,PE(0)],{bg:BLU,size:46,color:'#fff'});card(340,380,600,70,'part by part · basic to wiring',[T(0,5)+.3,PE(0)],{size:28,bg:'#f8fafc'});
  /* P1 enclosure */
  C(PS(1),ENC);chip('Enclosure',[PS(1),PE(1)]);HL(T(1,2),'wall_single');HL(T(1,3),'floor_double');HL(T(1,4),'floor_double');HL(T(1,5),'wall_single,floor_double');HL(T(1,6),'ss_single');HL(PE(1)-.1,'');
  pop('Wall mount',[T(1,2),T(1,3)],60,600);pop('Floor standing',[T(1,3),T(1,4)],500,600);pop('Single door · Double door',[T(1,4),T(1,5)],400,600,{w:520});pop('Mild steel · powder coated',[T(1,5),T(1,6)],380,600,{w:520});pop('Stainless steel · food, pharma',[T(1,6),PE(1)],720,600,{w:520});
  /* P2 IP */
  C(PS(2),BRD);D(PS(2),'ip',0);D(T(2,2),'ip',2);D(T(2,3),'ip',3);D(T(2,4),'ip',4);D(T(2,5),'ip',4);
  /* P3 mounting plate */
  C(PS(3),PW2);doorK.push([PS(3)+.2,0],[PS(3)+1.6,1,'e']);HL(T(3,0)+1.5,'plate');HL(T(3,3),'');C(T(3,3),V(-.1,1.25,2.2,0,1.2,-.1));chip('Mounting plate · DIN rail',[PS(3),PE(3)]);pop('Mounting plate',[T(3,0)+1.5,T(3,3)],60,560);pop('DIN rail · 35 mm',[T(3,3),PE(3)],60,560);pop('click on · click off',[T(3,6),PE(3)],60,640);
  /* P4 duct */
  C(PS(4),V(-.3,1.0,2.0,-.3,.95,-.1));chip('Wire duct',[PS(4),T(4,5)]);covK.push([T(4,2)-.3,0],[T(4,2)+.6,1,'e'],[T(4,3),1],[T(4,3)+.6,0,'e']);pop('Slotted channel',[T(4,1),T(4,3)],60,560);pop('Cover on → clean panel',[T(4,3),T(4,4)],60,560);pop('Keep spare space',[T(4,4),T(4,5)],60,560);
  C(T(4,5),BRD);D(T(4,5),'noise',0);D(T(4,6),'noise',1);D(T(4,7),'noise',2);
  /* P5 gland */
  C(PS(5),HC('gland'));HR(PS(5),'gland');chip('Cable gland',[PS(5),PE(5)]);pop('cable in · dust + water sealed',[T(5,2),PE(5)],60,600,{w:520});
  /* P6 isolator */
  C(PS(6),PW2);HR(PS(6),'');C(T(6,2),dc('isolator',.9));HL(T(6,2),'isolator');chip('Main isolator',[T(6,2),PE(6)],'#a16207');isoK.push([T(6,3)+.3,0],[T(6,3)+1,1,'e'],[T(6,4)-.2,1],[T(6,4)+.4,0,'e']);pop('OFF = whole panel off',[T(6,3)+1,T(6,4)],60,600);
  pop('Door interlock · ON = door locked',[T(6,4),T(6,6)],60,600,{w:560});pop('⚠ Incoming terminals still LIVE',[T(6,6),PE(6)],60,600,{bg:'#fee2e2',color:'#991b1b',w:560});G(T(6,6),'wire_L_in,wire_N_in');G(PE(6)-.1,'');
  /* P7 SPD */
  C(PS(7),dc('spd',1));HL(PS(7),'spd');chip('Surge protection device (SPD)',[PS(7),PE(7)],GRN);pop('Spike → earth · devices safe',[T(7,1)+1,PE(7)],60,600,{w:520});
  /* P8 MCB */
  C(PS(8),dc('mcb',1));HL(PS(8),'mcb');chip('MCB · miniature circuit breaker',[PS(8),PE(8)]);tripK.push([T(8,2)+1.8,0],[T(8,2)+2.1,1,'i'],[T(8,4),1],[T(8,4)+.4,0]);pop('Short circuit / overcurrent → TRIP',[T(8,2),T(8,3)],60,600,{w:560,bg:'#fee2e2',color:'#991b1b'});
  pop('SMPS · Drive · Fan → own MCB each',[T(8,4),T(8,5)],60,600,{w:560});pop('One fault → only that branch off',[T(8,5),PE(8)],60,600,{w:560});tripK.push([T(8,5)+.4,0],[T(8,5)+.7,1,'i'],[PE(8)-.3,1],[PE(8),0]);
  /* P9 SMPS */
  C(PS(9),BRD);HL(PS(9),'');D(PS(9),'chain',0);D(T(9,1),'chain',1);D(T(9,2),'chain',5);
  C(T(9,3),dc('smps',.9));HL(T(9,3),'smps');chip('SMPS · 230 V AC → 24 V DC',[T(9,3),T(9,7)]);G(T(9,4),'wire_L_smps,wire_N_smps,wire_PE_smps');pop('Input · L  N  PE',[T(9,4),T(9,5)],60,600);G(T(9,5),'wire_24v_out,wire_0v_out');pop('Output · +V  −V  (24 V / 0 V)',[T(9,5),T(9,6)],60,600,{w:520});pop('DC OK LED · voltage adjust pot',[T(9,6),T(9,7)],60,600,{w:520});G(T(9,6),'');
  C(T(9,7),BRD);HL(T(9,7),'');D(T(9,7),'size',0);D(T(9,7)+3,'size',1);C(T(9,8),dc('transformer',1));HL(T(9,8),'transformer');chip('Control transformer · 230 V AC control',[T(9,8),PE(9)],'#475569');
  /* P10 terminal block */
  C(PS(10),dc('tb',.55));HL(PS(10),'tb');chip('Terminal block',[PS(10),T(10,3)]);G(PS(10),'wire_24v_out,wire_0v_out');G(T(10,1),'');
  C(T(10,3),HC('terminals'));HL(T(10,3),'');HR(T(10,3),'terminals');pop('Grey · feed through',[T(10,3),T(10,4)],60,600);pop('Green-yellow · earth (PE)',[T(10,4),T(10,5)],60,600);pop('Fuse terminal',[T(10,5),T(10,6)],60,600);pop('Jumper · share 24 V',[T(10,6),T(10,7)],60,600);
  C(T(10,7),dc('tb',.55));HR(T(10,7),'');HL(T(10,7),'tb');pop('↑ panel wire',[T(10,7),PE(10)],60,180);pop('↓ field wire (machine)',[T(10,7)+1.2,PE(10)],60,560);
  /* P11 PLC */
  C(PS(11),dc('plc',.9));HL(PS(11),'plc');chip('PLC · the brain',[PS(11),PE(11)],'#1e3a8a');C(T(11,1),dc('plc',.9));pop('Compact · power + CPU + I/O in one body',[T(11,1),T(11,2)],60,600,{w:600});
  C(T(11,2),HC('plc-modular'));HR(T(11,2),'plc-modular');HL(T(11,2),'');pop('Modular · power | CPU | I/O modules',[T(11,2),T(11,4)],60,600,{w:600});
  C(T(11,4),dc('plc',.9));HR(T(11,4),'');HL(T(11,4),'plc');pop('Input → program → output',[T(11,5),T(11,6)],60,600,{w:520});pop('Each I/O has an LED',[T(11,6),T(11,8)],60,600);pop('Troubleshoot: check the LED first',[T(11,8),PE(11)],60,600,{w:560});
  /* P12 inputs */
  HL(PS(12),'');C(PS(12),HC('pushbutton'));HR(PS(12),'pushbutton');HR(T(12,1)+3.6,'sensor');chip('PLC inputs',[PS(12),T(12,2)],'#1e3a8a');pop('push button · selector · limit switch · sensor',[T(12,1),T(12,2)],60,600,{w:640});
  C(T(12,2),BRD);HR(T(12,2),'');D(T(12,2),'input',0);D(T(12,4),'input',1);D(T(12,6),'input',2);D(T(12,7),'input',3);D(T(12,8),'input',4);
  /* P13 outputs */
  D(PS(13),'output',0);D(T(13,3),'output',1);D(T(13,7),'output',2);C(T(13,8),HC('ssr'));HR(T(13,8),'ssr');chip('SSR · solid state relay',[T(13,8),PE(13)],'#0f766e');pop('no contact · silent · long life',[T(13,9),PE(13)],60,600,{w:520});
  /* P14 contactor */
  C(PS(14),dc('contactor',1.1));HR(PS(14),'');HL(PS(14),'contactor,overload');chip('Contactor',[PS(14),T(14,2)]);G(PS(14),'wire_coil');G(T(14,2),'');
  C(T(14,2),BRD);HL(T(14,2),'');D(T(14,2),'motor',1);D(T(14,3),'motor',2);D(T(14,4),'motor',3);
  C(T(14,7),dc('mpcb',1));HL(T(14,7),'mpcb');chip('MPCB · motor protection circuit breaker',[T(14,7),PE(14)],'#475569');
  /* P15 VFD */
  C(PS(15),dc('vfd',.9));HL(PS(15),'vfd');chip('VFD · variable frequency drive',[T(15,2),T(15,3)],'#7c3aed');C(T(15,3),BRD);HL(T(15,3),'');D(T(15,3),'vfd',0);C(T(15,5),HC('motor'));HR(T(15,5),'motor');spdK.push([T(15,5),0],[T(15,5)+2,1]);pop('run · speed signal / network',[T(15,5),PE(15)],60,600,{w:520});
  /* P16 network */
  C(PS(16),BRD);HR(PS(16),'');D(PS(16),'net',0);C(T(16,2),dc('switch',1));HL(T(16,2),'switch');chip('Network switch · 24 V',[T(16,2),T(16,5)]);C(T(16,5),BRD);HL(T(16,5),'');D(T(16,5),'net',1);
  /* P17 door */
  doorK.push([PS(17)-.6,1],[PS(17)+.6,0,'e']);C(PS(17),DOORF);chip('Panel door = operator side',[PS(17),PE(17)]);pop('HMI touch screen',[T(17,1),T(17,4)],60,520);pop('status · count · alarm · settings',[T(17,2),T(17,4)],60,600,{w:520});
  card(60,520,170,56,'START',[T(17,5),PE(17)],{bg:'#16a34a',color:'#fff',size:24});card(240,520,170,56,'STOP',[T(17,5)+.6,PE(17)],{bg:'#dc2626',color:'#fff',size:24});card(420,520,170,56,'RESET',[T(17,5)+1.2,PE(17)],{bg:'#eab308',size:24});
  card(60,590,260,56,'● running',[T(17,6),PE(17)],{bg:'#dcfce7',color:'#166534',size:24});card(330,590,260,56,'● fault',[T(17,6)+.8,PE(17)],{bg:'#fee2e2',color:'#991b1b',size:24});pop('Temperature controller · selector switch',[T(17,7),PE(17)],60,660,{w:600});
  /* P18 E-stop */
  C(PS(18),HC('estop'));HR(PS(18),'estop');chip('Emergency stop',[PS(18),T(18,3)],'#dc2626');pop('red mushroom · yellow background',[T(18,1),T(18,2)],60,600,{w:520});pop('press → locks · twist to release',[T(18,2),T(18,3)],60,600,{w:520});
  C(T(18,3),BRD);HR(T(18,3),'');D(T(18,3),'estop',0);D(T(18,5)+.5,'estop',1);
  /* P19 colours + ferrule */
  D(PS(19),'colors',0);D(T(19,3),'colors',1);D(T(19,4),'ferrule',0);D(T(19,6),'ferrule',1);C(T(19,4)+.01,BRD);
  /* P20 numbers */
  D(PS(20),'numbers',0);D(T(20,2),'numbers',2);D(T(20,3),'numbers',3);D(T(20,5),'numbers',4);D(T(20,6),'numbers',5);C(T(20,7),V(.3,.75,2.6,.4,.6,.2));doorK.push([T(20,7)-.4,0],[T(20,7)+.8,.9,'e']);pop('drawing pocket on the door',[T(20,7)+.6,PE(20)],60,600,{w:520});
  /* P21 earth */
  C(PS(21),PW2);doorK.push([PS(21),.9],[PS(21)+.3,1]);G(PS(21),'wire_PE_in,wire_PE_smps,door_earth_strap');chip('Earth · green-yellow',[PS(21),T(21,3)],GRN);pop('door earth strap',[T(21,2),T(21,3)],60,600);C(T(21,3),BRD);D(T(21,3),'earth',0);G(T(21,3),'');
  /* P22 cooling */
  C(PS(22),V(1.6,1.2,4.0,.2,1.0,0));HL(PS(22),'smps,vfd');chip('Cooling',[PS(22),PE(22)],'#0369a1');pop('too hot → PLC hangs · drive trips',[T(22,2),T(22,4)],60,600,{w:540,bg:'#fee2e2',color:'#991b1b'});
  HL(T(22,4),'fan');air.push([T(22,4),1],[PE(22),0]);pop('filter fan (bottom) · outlet filter (top)',[T(22,4),T(22,6)],60,600,{w:600});pop('clean the filter regularly',[T(22,6),PE(22)],60,600,{w:480});
  /* P23 summary */
  C(PS(23),BRD);HL(PS(23),'');D(PS(23),'chain',0);D(T(23,1),'chain',3);D(T(23,2),'chain',5);D(T(23,3),'chain',7);D(T(23,4),'chain',9);
  /* P24 – P26 */
  C(PS(24),V(.6,1.3,5.6,0,1.0,0));HL(PS(24),'');chip('My real panels →',[PS(24),PE(24)],AMB);
  ng('fill',{x:0,y:0,w:W,h:H,col:'#0f172a',noPop:true},[PS(25),END]);card(340,200,600,90,'NEXT VIDEO',[PS(25),PE(25)],{bg:'#f8fafc',size:38});card(290,320,700,120,'WRITE THE PLC PROGRAM',[T(25,0)+.8,PE(25)],{bg:AMB,size:40,color:'#fff'});card(290,480,700,76,'real software · for this panel',[T(25,0)+1.5,PE(25)],{size:24,bg:DK,color:'#e2e8f0'});
  ng('eqv',{key:'hand-thumbs-up',x:330,y:120,w:420,h:480,noPop:true},[PS(26),END]);card(800,130,420,90,'LIKE',[T(26,0)+1,END],{bg:BLU,size:40,color:'#fff'});card(800,240,420,90,'SHARE',[T(26,0)+2,END],{bg:NG.teal,size:40,color:'#fff'});card(800,350,420,100,'SUBSCRIBE',[T(26,1)+2,END],{bg:RED,size:44,color:'#fff'});
  const CK=cutK(cam.sort((a,b)=>a[0]-b[0]));G3O.cam=CK;if(g3el&&g3el!==G3O)g3el.cam=CK;s.els.forEach(e=>{if(e.kind==='g3'&&e.shot==='stage28')e.cam=CK});[hl,hero,dg,glow,air].forEach(a=>a.sort((x,y)=>x[0]-y[0]));
  s.els.forEach(e=>{if(e.kind==='card2')e.instant=true});S.captions=false;S.showHand=false;S.penSprite=false;S.cardsDraw=false;S.cur=0;S.pin=false;S.t=1;refresh();
}
/*EP28BUILDE*/
