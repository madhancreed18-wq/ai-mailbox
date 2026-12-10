/*EP27BUILD*/
async function buildEp27(){
  stopAudio();S.playing=false;S.scenes=[];S.sel=null;S.music=null;setAspect('16:9');S.narrOff=0;S.art='sketch';
  try{await document.fonts.load('700 30px InkHand')}catch(_){}try{await window.EP27G_READY}catch(_){}
  const A=EP27_A,NARR=EP27_NARR,END=NARR+.4,KE=EP27_K;S.g3q=.9;
  const s=newScene({name:'EP27 – Schneider + Omron overview',style:'white',transition:'cut',trans:0,hold:0});s.minDur=END;S.scenes.push(s);
  const K=ep10Kit(s,A,NARR),{ng,T,card}=K,RED=NG.red,BLU=NG.blue,SE='#15803d',OM='#1d4ed8',PUR='#7c3aed',DK='#1e293b';
  const PS=k=>EP27_ON[k]!=null?Math.max(0,EP27_ON[k]-.12):0,PE=k=>k>=14?END:PS(k+1);
  const k=(n,d)=>KE[n]!=null?KE[n]:d;
  const chip=(t,win,bg=SE,o={})=>card(o.x??28,o.y??22,o.w||Math.min(900,70+t.length*17),62,t,[win[0],win[1]-.05],{bg,size:28,color:'#fff',...o});
  const info=(t,win,o={})=>card(o.x??28,o.y??96,o.w||Math.min(640,60+t.length*14),60,t,[win[0],win[1]-.05],{size:22,bg:o.bg||DK,color:'#fff'});
  const c7=(t,v)=>[t,...v.slice(1)],V=(x,y,z,lx,ly,lz)=>[0,x,y,z,lx,ly,lz];
  const hold=ks=>{const r=[ks[0]];for(let i=1;i<ks.length;i++){r.push([ks[i][0]-.03,...ks[i-1].slice(1)]);r.push(ks[i])}return r};
  const cutK=ks=>{const r=[ks[0]];for(let i=1;i<ks.length;i++){const p=r[r.length-1],q=ks[i];if(Math.abs(q[1]-p[1])>2.5&&q[0]-p[0]>.05)r.push([q[0]-.03,...p.slice(1)]);r.push(q)}return r};
  const st=(win,o)=>ng('g3',{shot:'stage27',share:'s27',x:0,y:0,w:W,h:H,noPop:true,hero:[[-1e3,'']],net:[[-1e3,'']],hl:[[-1e3,'']],...o,cam:o.cam&&cutK(o.cam)},win);
  const heroCam=id=>{const[w,h]=ep27size(id),hw=w*3/2,hy=.42+h*3/2,LS=Math.max(1,hw/.28),d=Math.max(.95,(hw+.08+.34*LS)/.39,h*3*2.6);return V(16,hy+.08,d,16,hy,0)};
  const hero=(win,list,o={})=>st(win,{hero:list,cam:list.map(([t,id],i)=>c7(t+(i?.02:0),heroCam(id))),coT:o.coT,modJoin:o.modJoin});
  const devCam=x=>V(x,.9,1.8,x,.48,0),HOOK=V(-14,1.3,4.2,-14,.5,.1),SLINE=V(-.1,1.25,4.2,-.1,.5,0),SLEV=V(8.1,1.45,4.6,8.1,.65,0),OLD=V(24,1.2,3.9,24,.55,0),SWC=V(31.55,1.05,1.95,31.55,.62,0),SNET=V(40.4,1.4,5.0,40.4,.4,.2),OLEV=V(56.1,1.4,4.6,56.1,.65,0),ONET=V(63.75,1.2,3.6,63.75,.4,.2);
  ng('fill',{x:0,y:0,w:W,h:H,col:'#0b1220',noPop:true},[0,END]);
  /* P0 hook */
  st([0,PS(1)],{net:[[0,''],[k('Modbus',T(0,1))-.05,'hb0,hb1,hb2,hb3']],hl:[[0,''],[k('Modicon',T(0,3)+3)-.05,'h_m221']],cam:[c7(0,HOOK),c7(k('Modicon',T(0,3)+3)-.05,V(-14,1.0,2.0,-14,.55,0))]});
  chip('Modbus',[k('Modbus',T(0,1))-.05,T(0,3)],'#b45309');chip('1979 · Modicon',[T(0,3)+1.5,T(0,4)],'#b45309');chip('Modicon = Schneider Electric',[k('Schneider Electric',T(0,4)+.5)-.05,T(0,5)]);
  card(300,230,680,110,'PLC BRAND SERIES · PART 5',[T(0,5)-.05,PE(0)],{bg:'#f8fafc',size:44});card(340,360,600,110,'SCHNEIDER ELECTRIC',[k('Schneider Electric title',T(0,6))-.05,PE(0)],{bg:SE,size:46,color:'#fff'});
  /* P1 families */
  const fam=[[T(1,1)+.78,'s_plc','Modicon','PLC',-1.6],[k('Harmony',T(1,2)),'s_hmi','Harmony','HMI',-.55],[k('Altivar',T(1,3)),'s_drv','Altivar','Drive',.45],[k('Zelio smart relay',T(1,4)),'s_zel','Zelio','Smart relay',1.4]];
  st([PS(1),PE(1)],{hl:[[0,''],...fam.map(f=>[f[0]-.05,f[1]])],cam:[c7(PS(1),SLINE),...hold(fam.map(f=>c7(f[0]-.05,devCam(f[4]))))]});chip('Schneider Electric · France',[PS(1),fam[0][0]-.05]);
  fam.forEach(([t,,n,d],i)=>{const t1=i<3?fam[i+1][0]-.05:PE(1);card(380,560,520,90,n,[t-.05,t1],{bg:SE,size:46,color:'#fff'});card(440,660,400,48,d,[t-.05,t1],{size:22,bg:DK,color:'#e2e8f0'})});
  /* P2 levels */
  const lv=[[k('M221',T(2,1)),'v_221'],[k('M241',T(2,2)),'v_241'],[k('M251',T(2,2)+1),'v_241,v_251'],[k('M262',T(2,2)+2),'v_241,v_251,v_262'],[k('M340',T(2,3)),'v_340'],[k('M580',T(2,3)+1),'v_340,v_580']];
  st([PS(2),PE(2)],{hl:[[0,''],...lv.map(l=>[l[0]-.05,l[1]])],cam:[c7(PS(2),SLEV)]});chip('Modicon PLC · 3 levels',[PS(2),PE(2)]);
  [['M221 · small machine',lv[0][0],BLU],['M241 · M251 · M262 · advanced',lv[1][0],PUR],['M340 · M580 · big plant',lv[4][0],SE]].forEach(([n,t,c],i)=>card(30+i*420,600,400,80,n,[t-.05,PE(2)],{bg:c,size:22,color:'#fff'}));
  /* P3 M221 */
  hero([PS(3),PE(3)],[[PS(3),'m221']],{coT:{m221:[[k('M221',T(3,0))+.1,0],[k('TM3 I/O',T(3,1))-.05,1],[k('%I0.0',T(3,2))-.05,2]]},modJoin:{m221:[[0,0],[k('TM3 I/O',T(3,1))-.2,0],[k('TM3 I/O',T(3,1))+.6,1,'e']]}});
  chip('M221 · nano PLC',[PS(3),PE(3)],BLU);['%I0.0','%Q0.0','%M0'].forEach((t,i)=>card(40+i*230,560,210,70,t,[k('%I0.0',T(3,2))-.05+i*.3,PE(3)],{size:32,bg:'#334155',color:'#fde68a'}));
  /* P4 M580 */
  hero([PS(4),T(4,2)],[[PS(4),'m580']],{coT:{m580:[[T(4,0)+.3,0],[k('Backplane',T(4,1))-.05,1]]}});chip('M580 · high end',[PS(4),T(4,2)]);info('Ethernet on the backplane',[k('Ethernet backplane',T(4,1)+.8)-.05,T(4,2)]);
  st([T(4,2)-.05,PE(4)],{hl:[[0,''],[k('Quantum',T(4,2))-.05,'o_q'],[k('Premium',T(4,2)+1)-.05,'o_q,o_p'],[T(4,2)+2,'o_580']],cam:[c7(T(4,2)-.05,OLD)]});chip('Old Quantum · Premium → M580',[T(4,2)-.05,PE(4)],'#475569');
  /* P5 software */
  const sw=[[k('EcoStruxure Machine Expert Basic',T(5,1)),0,'Machine Expert – Basic','M221 · free'],[k('Machine Expert',T(5,3)),1,'Machine Expert','M241 · M251 · M262'],[k('Control Expert',T(5,4)),2,'Control Expert','M340 · M580 (was Unity Pro)'],[k('Zelio Soft',T(5,6)),3,'Zelio Soft','Zelio']];
  st([PS(5),PE(5)],{sw:[[0,0],...sw.map(x=>[x[0]-.05,x[1]])],cam:[c7(PS(5),SWC)]});chip('Software',[PS(5),PE(5)]);
  sw.forEach(([t,,n,d],i)=>{card(28,96+i*76,300,66,n,[t-.05,PE(5)],{bg:SE,size:n.length>18?20:24,color:'#fff'});card(338,96+i*76,280,66,d,[t+.15,PE(5)],{size:n==='Control Expert'?16:19,bg:DK,color:'#e2e8f0'})});
  info('Free download',[k('Machine Expert Basic',T(5,2))+.4,T(5,3)],{x:640,y:96,w:240,bg:'#b45309'});
  /* P6 Schneider network */
  st([PS(6),PE(6)],{net:[[0,''],[k('Modbus TCP',T(6,0)+1.5)-.05,'tcp1,tcp2'],[k('Modbus serial',T(6,2)+.5)-.05,'tcp1,tcp2,ser'],[k('CANopen',T(6,2)+1.5)-.05,'tcp1,tcp2,ser,can']],hl:[[0,''],[k('Modbus serial',T(6,2)+.5)-.05,'n_old'],[k('CANopen',T(6,2)+1.5)-.05,'n_241,n_atv']],cam:[c7(PS(6),SNET)]});
  chip('Network',[PS(6),PE(6)]);card(28,96,400,60,'Modbus TCP · on Ethernet',[k('Modbus TCP',T(6,0)+1.5)-.05,PE(6)],{size:22,bg:'#166534',color:'#fff'});card(28,164,340,60,'Modbus serial',[k('Modbus serial',T(6,2)+.5)-.05,PE(6)],{size:22,bg:'#b45309',color:'#fff'});card(28,232,300,60,'CANopen',[k('CANopen',T(6,2)+1.5)-.05,PE(6)],{size:22,bg:'#6b21a8',color:'#fff'});
  /* P7 Omron intro */
  const oc=[[k('MY2N relay',T(7,3)),0],[k('H3CR timer',T(7,3)+.8),1],[k('E5CC temperature controller',T(7,3)+1.6),2],[k('E3Z sensor',T(7,3)+2.6),3]];
  hero([PS(7),PE(7)],[[PS(7),'omron-classics']],{coT:{'omron-classics':oc.map(([t,i])=>[t-.05,i])}});chip('Omron · Japan',[k('Omron',T(7,1))-.05,PE(7)],OM);
  /* P8 Omron levels */
  const ol=[[k('CP1E',T(8,1)),'w_cp1e'],[k('CP2E',T(8,1)+1),'w_cp1e,w_cp2e'],[k('CJ series',T(8,2)),'w_cj2'],[k('NX1P2',T(8,3)+1),'w_nx1'],[k('NX102',T(8,3)+2),'w_nx1,w_nx102'],[k('NJ',T(8,3)+3),'w_nx1,w_nx102,w_nj']];
  st([PS(8),PE(8)],{hl:[[0,''],...ol.map(l=>[l[0]-.05,l[1]])],cam:[c7(PS(8),OLEV)]});chip('Omron PLC · 3 levels',[PS(8),PE(8)],OM);
  [['CP1E · CP2E · small machine',k('CP series',T(8,1)),BLU],['CJ · modular',k('CJ series',T(8,2)),PUR],['Sysmac · NX1P2 · NX102 · NJ',k('Sysmac',T(8,3)),OM]].forEach(([n,t,c],i)=>card(30+i*420,600,400,80,n,[t-.05,PE(8)],{bg:c,size:21,color:'#fff'}));
  /* P9 addressing */
  hero([PS(9),T(9,3)],[[PS(9),'cp1e']],{coT:{cp1e:[[k('0.00',T(9,1))-.05,0],[k('100.00',T(9,2))-.05,1]]}});chip('CP1E · channel.bit',[PS(9),T(9,3)],OM);
  card(40,560,240,70,'0.00',[k('0.00',T(9,1))-.05,T(9,3)],{size:34,bg:'#334155',color:'#fde68a'});card(300,560,260,70,'100.00',[k('100.00',T(9,2))-.05,T(9,3)],{size:34,bg:'#334155',color:'#fde68a'});
  hero([T(9,3)-.05,PE(9)],[[T(9,3)-.05,'nx102']]);chip('Sysmac · variable names',[T(9,3)-.05,PE(9)],OM);['Start_PB','Conveyor_Motor'].forEach((t,i)=>card(40+i*340,560,320,64,t,[T(9,3)+.6,PE(9)],{size:26,bg:'#1e3a8a',color:'#fff'}));
  /* P10 Omron software */
  const osw=[[k('CX-Programmer',T(10,1)),4,'CX-Programmer','CP · CJ'],[k('CX-One',T(10,2)),4,'CX-One','package'],[k('Sysmac Studio',T(10,3)),5,'Sysmac Studio','NX · NJ']];
  st([PS(10),PE(10)],{sw:[[0,4],...osw.map(x=>[x[0]-.05,x[1]])],cam:[c7(PS(10),SWC)]});chip('Software',[PS(10),PE(10)],OM);
  osw.forEach(([t,,n,d],i)=>{card(28,96+i*76,300,66,n,[t-.05,PE(10)],{bg:OM,size:24,color:'#fff'});card(338,96+i*76,200,66,d,[t+.15,PE(10)],{size:20,bg:DK,color:'#e2e8f0'})});
  ['Logic','Motion','Safety','HMI'].forEach((t,i)=>card(40+i*200,600,180,56,t,[T(10,4)+i*.6,PE(10)],{size:22,bg:'#334155',color:'#fff'}));
  /* P11 Omron network */
  st([PS(11),PE(11)],{net:[[0,''],[k('EtherCAT',T(11,0)+1.5)-.05,'ecat'],[k('EtherNet/IP',T(11,2)+.3)-.05,'ecat,eip']],hl:[[0,''],[k('1S servo',T(11,1))-.05,'m_sv'],[k('EtherNet/IP',T(11,2)+.3)-.05,'m_nx1']],cam:[c7(PS(11),ONET)]});
  chip('Network',[PS(11),PE(11)],OM);card(28,96,380,60,'EtherCAT · fast · servo, I/O',[k('EtherCAT',T(11,0)+1.5)-.05,PE(11)],{size:21,bg:'#0e7490',color:'#fff'});card(28,164,300,60,'EtherNet/IP',[k('EtherNet/IP',T(11,2)+.3)-.05,PE(11)],{size:22,bg:'#166534',color:'#fff'});
  /* P12 comment */
  st([PS(12),PE(12)],{hl:[[0,''],[T(12,0)+1.09,'v_221,v_580'],[T(12,0)+2.71,'']],cam:[c7(PS(12),SLEV),c7(T(12,0)+2.71,OLEV)]});
  card(240,560,800,80,'Schneider or Omron in your factory?',[T(12,0)-.05,PE(12)],{size:28,bg:'#f8fafc'});card(440,650,400,56,'Comment below',[T(12,1)-.05,PE(12)],{size:24,bg:BLU,color:'#fff'});
  /* P13 CTA */
  ng('fill',{x:0,y:0,w:W,h:H,col:'#0b1220',noPop:true},[PS(13),PE(13)]);ng('eqv',{key:'hand-thumbs-up',x:330,y:120,w:420,h:480,noPop:true},[PS(13),PE(13)]);
  card(800,130,420,90,'LIKE',[k('Like',T(13,0)+1.5),PE(13)],{bg:BLU,size:40,color:'#fff'});card(800,240,420,90,'SHARE',[k('Share',T(13,0)+2.3),PE(13)],{bg:NG.teal,size:40,color:'#fff'});card(800,350,420,100,'SUBSCRIBE',[k('Subscribe',T(13,1)+1),PE(13)],{bg:RED,size:44,color:'#fff'});
  /* P14 next */
  ng('fill',{x:0,y:0,w:W,h:H,col:'#0b1220',noPop:true},[PS(14),END]);card(340,200,600,90,'NEXT VIDEO',[PS(14),END],{bg:'#f8fafc',size:38});card(290,320,700,120,'REAL SOFTWARE PRACTICAL',[T(14,0)+.8,END],{bg:'#b45309',size:40,color:'#fff'});card(290,480,700,76,'Write the program · run it in a simulator',[T(14,1)-.05,END],{size:24,bg:DK,color:'#e2e8f0'});
  s.els.forEach(e=>{if(e.kind==='card2')e.instant=true});S.captions=false;S.showHand=false;S.penSprite=false;S.cardsDraw=false;S.cur=0;S.pin=false;S.t=1;refresh();
}
/*EP27BUILDE*/
