/*EP26BUILD*/
async function buildEp26(){
  stopAudio();S.playing=false;S.scenes=[];S.sel=null;S.music=null;setAspect('16:9');S.narrOff=0;S.art='sketch';
  try{await document.fonts.load('700 30px InkHand')}catch(_){}try{await window.EP26G_READY}catch(_){}
  const A=EP26_A,NARR=EP26_NARR,END=NARR+.4,KE=EP26_K;S.g3q=.9;
  const s=newScene({name:'EP26 – Allen-Bradley overview',style:'white',transition:'cut',trans:0,hold:0});s.minDur=END;S.scenes.push(s);
  const K=ep10Kit(s,A,NARR),{ng,T,card}=K,RED=NG.red,BLU=NG.blue,ABR='#b91c1c',PUR='#7c3aed',GRN='#059669',DK='#1e293b';
  const PS=k=>EP26_ON[k]!=null?Math.max(0,EP26_ON[k]-.12):0,PE=k=>k>=13?END:PS(k+1);
  const k=(n,d)=>KE[n]!=null?KE[n]:d;
  const chip=(t,win,bg=ABR,o={})=>card(o.x??28,o.y??22,o.w||Math.min(900,70+t.length*17),62,t,[win[0],win[1]-.05],{bg,size:28,color:'#fff',...o});
  const info=(t,win,o={})=>card(o.x??28,o.y??96,o.w||Math.min(640,60+t.length*14),60,t,[win[0],win[1]-.05],{size:22,bg:o.bg||DK,color:'#fff'});
  const c7=(t,v)=>[t,...v.slice(1)],V=(x,y,z,lx,ly,lz)=>[0,x,y,z,lx,ly,lz];
  const hold=ks=>{const r=[ks[0]];for(let i=1;i<ks.length;i++){r.push([ks[i][0]-.03,...ks[i-1].slice(1)]);r.push(ks[i])}return r};const cutK=ks=>{const r=[ks[0]];for(let i=1;i<ks.length;i++){const p=r[r.length-1],q=ks[i];if(Math.abs(q[1]-p[1])>2.5&&q[0]-p[0]>.05)r.push([q[0]-.03,...p.slice(1)]);r.push(q)}return r};
  const st=(win,o)=>ng('g3',{shot:'stage26',share:'s26',x:0,y:0,w:W,h:H,noPop:true,hero:[[-1e3,'']],net:[[-1e3,'']],hl:[[-1e3,'']],...o,cam:o.cam&&cutK(o.cam)},win);
  const heroCam=id=>{const[w,h]=ep26size(id),hw=w*3/2,hy=.42+h*3/2,LS=Math.max(1,hw/.28),d=Math.max(.95,(hw+.08+.34*LS)/.39,h*3*2.6);return V(16,hy+.08,d,16,hy,0)};
  const hero=(win,list,o={})=>st(win,{hero:list,cam:list.map(([t,id],i)=>c7(t+(i?.02:0),heroCam(id))),coT:o.coT,modJoin:o.modJoin});
  const HOOK=V(-14.05,.95,1.45,-14.05,.62,0),HOOKW=V(-13.6,1.2,2.6,-13.6,.55,0),LINE=V(-.1,1.25,4.4,-.1,.5,0),LEV=V(8,1.4,4.2,8.1,.7,0),OLD=V(24.55,1.2,4.6,24.55,.55,0),SWC=V(31.55,1.05,1.95,31.55,.62,0),NET=V(41.0,1.5,6.0,41.0,.4,.2);
  const devCam=x=>V(x,.9,1.8,x,.48,0);
  ng('fill',{x:0,y:0,w:W,h:H,col:'#0b1220',noPop:true},[0,END]);
  /* P0 hook */
  st([0,PS(1)],{hl:[[0,''],[k('Allen-Bradley hook',T(0,3))-.05,'h_cl']],cam:[c7(0,HOOK),c7(T(0,3)-.05,HOOKW)]});
  card(60,560,200,70,'X0 ✕',[T(0,0)+2.6,T(0,1)],{bg:'#475569',size:32,color:'#fff'});card(280,560,220,70,'I0.0 ✕',[T(0,0)+3.9,T(0,1)],{bg:'#475569',size:32,color:'#fff'});
  info('Tag: Start_PB',[k('Start button',T(0,1))-.05,T(0,3)],{x:40,y:560,w:300});info('Tag: Conveyor_Motor',[k('Conveyor motor',T(0,1)+.6)-.05,T(0,3)],{x:360,y:560,w:380});info('Names, not addresses',[T(0,2)-.05,T(0,3)]);
  card(300,230,680,110,'PLC BRAND SERIES · PART 4',[T(0,4)-.05,PE(0)],{bg:'#f8fafc',size:44});card(340,360,600,110,'ALLEN-BRADLEY',[k('Allen-Bradley title',T(0,5))-.05,PE(0)],{bg:ABR,size:52,color:'#fff'});
  /* P1 families */
  const fam=[[k('Logix',T(1,2)),'l_plc','Logix','PLC',-1.7],[k('PanelView',T(1,3)),'l_hmi','PanelView','HMI touch screen',-.6],[k('PowerFlex',T(1,4)),'l_drv','PowerFlex','Drive',.45]];
  st([PS(1),PE(1)],{hl:[[0,''],[T(1,1)-.05,'l_plc,l_hmi,l_drv,l_ms'],...fam.map(f=>[f[0]-.05,f[1]])],cam:[c7(PS(1),V(-.1,1.6,5.2,-.1,.5,0)),...hold([c7(T(1,1)-.1,LINE),...fam.map(f=>c7(f[0]-.05,devCam(f[4])))])]});
  chip('Rockwell Automation · USA',[k('Rockwell Automation',T(1,0)+1.4)-.05,T(1,1)]);['PLC','HMI','Drive','Motor starter','Safety'].forEach((t,i)=>card(40+i*244,600,230,60,t,[T(1,1)+i*.6,T(1,2)],{size:22,bg:DK,color:'#e2e8f0'}));
  fam.forEach(([t,,n,d],i)=>{const t1=i<2?fam[i+1][0]-.05:PE(1);card(380,560,520,90,n,[t-.05,t1],{bg:ABR,size:46,color:'#fff'});card(440,660,400,48,d,[t-.05,t1],{size:22,bg:DK,color:'#e2e8f0'})});
  /* P2 levels */
  const lv=[[k('Micro800',T(2,2)),'v_m8','Micro800 · small machine',BLU],[k('CompactLogix',T(2,3)),'v_cl','CompactLogix · medium',PUR],[k('ControlLogix',T(2,4)),'v_cx','ControlLogix · big plant',ABR]];
  st([PS(2),PE(2)],{hl:[[0,''],...lv.map(l=>[l[0]-.05,l[1]])],cam:[c7(PS(2),LEV)]});chip('Allen-Bradley PLC · 3 levels',[T(2,1),PE(2)]);
  lv.forEach(([t,,n,c],i)=>card(40+i*420,600,380,80,n,[t-.05,PE(2)],{bg:c,size:23,color:'#fff'}));
  /* P3 Micro800 */
  const m820=k('Micro820',T(3,1)),m850=k('Micro850',T(3,1)+1);
  hero([PS(3),PE(3)],[[PS(3),'micro850'],[m820-.05,'micro820'],[m850-.05,'micro850']],{coT:{micro850:[[k('Plug-in module',T(3,2))-.05,0],[k('Built-in Ethernet port',T(3,3))-.05,1]]}});
  chip('Micro800',[PS(3),m820-.05],BLU);info('Small · low cost',[T(3,0)+1,m820-.05]);chip('Micro820',[m820-.05,m850-.05],BLU);chip('Micro850',[m850-.05,PE(3)],BLU);
  /* P4 CompactLogix */
  hero([PS(4),PE(4)],[[PS(4),'compactlogix5380']],{coT:{compactlogix5380:[[k('Rail CPU',T(4,1))-.05,0],[k('CompactLogix I/O',T(4,1)+1)-.05,1]]},modJoin:{compactlogix5380:[[0,0],[k('CompactLogix I/O',T(4,1)+1)-.2,0],[k('CompactLogix I/O',T(4,1)+1)+.6,1,'e']]}});
  chip('CompactLogix · machine level',[PS(4),PE(4)],PUR);info('Used by many machine builders',[T(4,2)-.05,PE(4)]);
  /* P5 ControlLogix */
  const c59=k('ControlLogix 5590',T(5,3));
  hero([PS(5),PE(5)],[[PS(5),'controllogix'],[c59-.05,'controllogix5590']],{coT:{controllogix:[[k('ControlLogix chassis',T(5,1))-.05,0],[k('ControlLogix CPU',T(5,1)+.4)-.05,1],[k('Communication card',T(5,1)+1.4)-.05,2]],controllogix5590:[[c59+.3,0]]}});
  chip('ControlLogix · big plant',[PS(5),c59-.05]);['Redundancy','Safety','Process control'].forEach((t,i)=>info(t,[k(t,T(5,2)+i*.5)-.05,c59-.05],{x:28+i*230,y:96,w:210}));chip('New · ControlLogix 5590',[c59-.05,PE(5)]);
  /* P6 tags */
  st([PS(6),PE(6)],{cam:[c7(PS(6),HOOK)]});chip('Same software · same programming',[PS(6),T(6,1)],PUR);info('Tag-based: names, not addresses',[k('Tag-based programming',T(6,1))-.05,PE(6)]);
  ['Start_PB','Conveyor_Motor'].forEach((t,i)=>card(40+i*340,560,320,64,t,[T(6,2)-.05,PE(6)],{size:26,bg:'#7f1d1d',color:'#fff'}));
  /* P7 old generation */
  st([PS(7),PE(7)],{hl:[[0,''],[k('MicroLogix',T(7,1))-.05,'o_ml'],[k('SLC 500',T(7,1)+.8)-.05,'o_slc'],[k('PLC-5',T(7,1)+1.6)-.05,'o_plc5'],[T(7,2)-.05,'o_ml,o_slc,o_plc5'],[k('MicroLogix 1100',T(7,4))-.05,'o_ml'],[k('Micro800 replacement',T(7,5))-.05,'o_m8']],cam:[c7(PS(7),OLD),c7(k('MicroLogix 1100',T(7,4))-.05,V(22.8,.9,1.7,22.8,.5,0)),c7(k('Micro800 replacement',T(7,5))-.05,V(26.3,.9,1.7,26.3,.5,0))]});
  chip('Old generation',[PS(7),T(7,4)],'#475569');['MicroLogix','SLC 500','PLC-5'].forEach((t,i)=>card(40+i*260,560,240,70,t,[k(t,T(7,1)+i*.8)-.05,T(7,2)],{size:28,bg:'#475569',color:'#fff'}));
  ['I:0/0','O:0/0','B3:0/0'].forEach((t,i)=>card(40+i*240,560,220,70,t,[T(7,2)+i*.5,T(7,3)],{size:32,bg:'#334155',color:'#fde68a'}));info('Still running in many plants',[T(7,3)-.05,T(7,4)]);
  info('MicroLogix 1100: production stopped',[k('MicroLogix 1100',T(7,4))-.05,PE(7)],{bg:RED});chip('Replacement → Micro800',[k('Micro800 replacement',T(7,5))-.05,PE(7)],GRN);
  /* P8 recap */
  st([PS(8),PE(8)],{hl:[[0,''],[T(8,1)-.05,'v_m8'],[T(8,2)-.05,'v_cl'],[T(8,3)-.05,'v_cx'],[T(8,4)-.05,'']],cam:[c7(PS(8),LEV),c7(T(8,4)-.05,V(23.45,1.0,2.4,23.45,.55,0))]});chip('Simple summary',[PS(8),T(8,4)]);
  [['Small machine → Micro800',1,BLU],['Machine level → CompactLogix',2,PUR],['Big plant → ControlLogix',3,ABR]].forEach(([t,j,c],i)=>card(28,100+i*76,520,64,t,[T(8,j)-.05,T(8,4)],{size:23,bg:c,color:'#fff'}));chip('Old SLC / MicroLogix → plan migration',[T(8,4)-.05,PE(8)],'#b45309');
  /* P9 software */
  const sw=[[k('Studio 5000 Logix Designer',T(9,1)),0,'Studio 5000 Logix Designer','CompactLogix · ControlLogix'],[k('Connected Components Workbench',T(9,2)),1,'Connected Components Workbench (CCW)','Micro800'],[k('RSLogix 500',T(9,3)),2,'RSLogix 500','MicroLogix · SLC 500'],[k('FactoryTalk View',T(9,4)),3,'FactoryTalk View','PanelView screens']];
  st([PS(9),PE(9)],{sw:[[0,0],...sw.map(x=>[x[0]-.05,x[1]])],cam:[c7(PS(9),SWC)]});chip('Software',[PS(9),PE(9)]);
  sw.forEach(([t,,n,d],i)=>{card(28,96+i*76,330,66,n,[t-.05,PE(9)],{bg:ABR,size:n.length>20?17:23,color:'#fff'});card(368,96+i*76,250,66,d,[t+.15,PE(9)],{size:18,bg:DK,color:'#e2e8f0'})});
  /* P10 network */
  st([PS(10),PE(10)],{net:[[0,''],[k('EtherNet/IP',T(10,0)+1.5)-.05,'e1,e2,e3'],[k('DeviceNet',T(10,2)+.5)-.05,'e1,e2,e3,dn'],[k('Modbus',T(10,3)+1)-.05,'e1,e2,e3,dn,mb']],hl:[[0,''],[k('DeviceNet',T(10,2)+.5)-.05,'n_slc'],[k('Modbus',T(10,3)+1)-.05,'n_ob']],cam:[c7(PS(10),NET)]});
  chip('Network',[PS(10),PE(10)],GRN);card(28,96,420,60,'EtherNet/IP · on Ethernet',[k('EtherNet/IP',T(10,0)+1.5)-.05,PE(10)],{size:22,bg:'#166534',color:'#fff'});card(28,164,440,60,'Old plants: DeviceNet · ControlNet',[k('DeviceNet',T(10,2)+.5)-.05,PE(10)],{size:21,bg:'#a16207',color:'#fff'});card(28,232,420,60,'Modbus · other brands',[k('Modbus',T(10,3)+1)-.05,PE(10)],{size:22,bg:'#b45309',color:'#fff'});
  /* P11 comment */
  st([PS(11),PE(11)],{hl:[[0,''],[T(11,1)-.05,'v_m8'],[T(11,1)+.9,'v_cl']],cam:[c7(PS(11),LEV)]});
  card(240,560,800,80,'Allen-Bradley PLC in your factory?',[T(11,0)-.05,PE(11)],{size:28,bg:'#f8fafc'});card(440,650,400,56,'Comment below',[k('Comment',T(11,2))-.05,PE(11)],{size:24,bg:BLU,color:'#fff'});
  /* P12 CTA */
  ng('fill',{x:0,y:0,w:W,h:H,col:'#0b1220',noPop:true},[PS(12),PE(12)]);ng('eqv',{key:'hand-thumbs-up',x:330,y:120,w:420,h:480,noPop:true},[PS(12),PE(12)]);
  card(800,130,420,90,'LIKE',[k('Like',T(12,0)+1.2),PE(12)],{bg:BLU,size:40,color:'#fff'});card(800,240,420,90,'SHARE',[k('Share',T(12,0)+1.8),PE(12)],{bg:NG.teal,size:40,color:'#fff'});card(800,350,420,100,'SUBSCRIBE',[k('Subscribe',T(12,1)+2.7),PE(12)],{bg:RED,size:44,color:'#fff'});
  /* P13 next */
  ng('fill',{x:0,y:0,w:W,h:H,col:'#0b1220',noPop:true},[PS(13),END]);card(340,190,600,90,'NEXT · PART 5',[PS(13),END],{bg:'#f8fafc',size:38});card(300,310,680,130,'SCHNEIDER ELECTRIC PLC',[k('Schneider Electric teaser',T(13,0)+.9)-.05,END],{bg:'#15803d',size:40,color:'#fff'});card(290,480,700,76,'Products · PLC series · software',[T(13,1)-.05,END],{size:26,bg:DK,color:'#e2e8f0'});
  s.els.forEach(e=>{if(e.kind==='card2')e.instant=true});S.captions=false;S.showHand=false;S.penSprite=false;S.cardsDraw=false;S.cur=0;S.pin=false;S.t=1;refresh();
}
/*EP26BUILDE*/
