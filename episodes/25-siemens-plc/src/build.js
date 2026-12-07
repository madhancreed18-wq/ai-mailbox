/*EP25BUILD*/
async function buildEp25(){
  stopAudio();S.playing=false;S.scenes=[];S.sel=null;S.music=null;setAspect('16:9');S.narrOff=0;S.art='sketch';
  try{await document.fonts.load('700 30px InkHand')}catch(_){}try{await window.EP25G_READY}catch(_){}
  const A=EP25_A,NARR=EP25_NARR,END=NARR+.4,KE=EP25_K;S.g3q=.9;
  const s=newScene({name:'EP25 – Siemens overview',style:'white',transition:'cut',trans:0,hold:0});s.minDur=END;S.scenes.push(s);
  const K=ep10Kit(s,A,NARR),{ng,T,card}=K,RED=NG.red,BLU=NG.blue,TEAL='#0f766e',PUR='#7c3aed',GRN='#059669',DK='#1e293b';
  const PS=k=>EP25_ON[k]!=null?Math.max(0,EP25_ON[k]-.12):0,PE=k=>k>=13?END:PS(k+1);
  const k=(n,d)=>KE[n]!=null?KE[n]:d;
  const chip=(t,win,bg=TEAL,o={})=>card(o.x??28,o.y??22,o.w||Math.min(900,70+t.length*17),62,t,[win[0],win[1]-.05],{bg,size:28,color:'#fff',...o});
  const info=(t,win,o={})=>card(o.x??28,o.y??96,o.w||Math.min(640,60+t.length*14),60,t,[win[0],win[1]-.05],{size:22,bg:o.bg||DK,color:'#fff'});
  const c7=(t,v)=>[t,...v.slice(1)],V=(x,y,z,lx,ly,lz)=>[0,x,y,z,lx,ly,lz];
  const cutK=ks=>{const r=[ks[0]];for(let i=1;i<ks.length;i++){const p=r[r.length-1],q=ks[i];if(Math.abs(q[1]-p[1])>2.5&&q[0]-p[0]>.05)r.push([q[0]-.03,...p.slice(1)]);r.push(q)}return r};
  const st=(win,o)=>ng('g3',{shot:'stage25',share:'s25',x:0,y:0,w:W,h:H,noPop:true,hero:[[-1e3,'']],net:[[-1e3,'']],hl:[[-1e3,'']],...o,cam:o.cam&&cutK(o.cam)},win);
  const HS={logo8:[71.6,90],'s7-1200':[110,100],'s7-1200g2':[80,125],'s7-1500':[250,147],'s7-300':[205,125],'s7-200smart':[125,100],et200sp:[136,117]};
  const heroCam=id=>{const[w,h]=HS[id],hw=w*3/2000,hy=.55+h*3/2000,d=Math.max(.95,2.35*(hw+.42),h*3/1000*2.6);return V(16+(id==='s7-1500'?.12:0),hy+.08,d,16+(id==='s7-1500'?.12:0),hy,0)};
  const hero=(win,list,o={})=>st(win,{hero:list,cam:list.map(([t,id],i)=>c7(t+(i?.02:0),heroCam(id))),coT:o.coT});
  const HOOK=V(-14,1.45,3.6,-14,.85,0),LINE=V(0,1.25,4.9,.05,.5,0),LEV=V(8,1.35,4.0,8.1,.65,0),ASM=V(22,.85,1.6,22,.52,0),ET=V(30,1.2,3.0,30,.45,.1),OLD=V(38.1,.95,2.4,38.1,.55,0),SWC=V(45.55,1.05,1.95,45.55,.62,0),NET=V(55.0,1.45,5.4,55.0,.4,.2);
  const devCam=x=>V(x,.9,1.7,x,.45,0);
  ng('fill',{x:0,y:0,w:W,h:H,col:'#0b1220',noPop:true},[0,END]);
  /* P0 hook */
  st([0,PS(1)],{hl:[[0,''],[T(0,0),'h_old'],[T(0,1),'h_new'],[T(0,2),'h_old,h_new'],[T(0,3),'']],cam:[c7(0,HOOK),c7(T(0,3)-.05,V(-14,1.2,1.5,-14,.95,.5)),c7(T(0,5)-.05,HOOK)]});
  info('Old machine',[T(0,0)+.2,T(0,3)],{x:40,y:560,w:360});info('New machine',[T(0,1),T(0,3)],{x:880,y:560,w:360});
  chip('Old project won\'t open in new software',[T(0,3),T(0,5)],RED);chip('2 generations of Siemens PLC',[T(0,5),T(0,6)],TEAL);
  card(300,230,680,110,'PLC BRAND SERIES · PART 3',[T(0,6)-.05,PE(0)],{bg:'#f8fafc',size:44});card(390,360,500,110,'SIEMENS',[T(0,7)-.05,PE(0)],{bg:TEAL,size:56,color:'#fff'});
  /* P1 families */
  const fam=[['SIMATIC','PLC + HMI',k('SIMATIC',T(1,3)),'l_plc,l_hmi',-1.22],['SINAMICS','Drive',k('SINAMICS',T(1,4)),'l_drv',.2],['SIMOTICS','Motor',k('SIMOTICS',T(1,5)),'l_mot',1.0],['SIRIUS','Contactor · overload relay',k('SIRIUS',T(1,6)),'l_sir',1.75]];
  st([PS(1),PE(1)],{hl:[[0,''],...fam.map(f=>[f[2]-.05,f[3]])],cam:[c7(PS(1),V(0,1.6,5.6,.05,.5,0)),c7(T(1,2)-.1,LINE),...fam.map(f=>c7(f[2]-.05,V(f[4],1.0,f[0]==='SIMATIC'?2.4:1.7,f[4],.5,0)))]});
  chip('Siemens · Germany',[PS(1),T(1,1)]);['PLC','HMI','Drive','Motor','Contactor','MCB'].forEach((t,i)=>card(40+i*205,600,190,60,t,[T(1,1)+i*.35,T(1,2)],{size:22,bg:DK,color:'#e2e8f0'}));
  chip('Every product → a family name',[T(1,2),fam[0][2]-.05],PUR);
  fam.forEach(([n,d,t],i)=>{const t1=i<3?fam[i+1][2]-.05:PE(1);card(380,560,520,90,n,[t-.05,t1],{bg:TEAL,size:46,color:'#fff'});card(440,660,400,48,d,[t-.05,t1],{size:22,bg:DK,color:'#e2e8f0'})});
  /* P2 levels */
  const lv=[[k('LOGO',T(2,2)),'v_logo','LOGO! · small jobs',BLU],[k('S7-1200',T(2,3)),'v_1200','S7-1200 · machine',PUR],[k('S7-1500',T(2,4)),'v_1500','S7-1500 · big line',RED]];
  st([PS(2),PE(2)],{hl:[[0,''],...lv.map(l=>[l[0]-.05,l[1]])],cam:[c7(PS(2),LEV)]});chip('SIMATIC PLC · 3 levels',[T(2,1),PE(2)]);
  lv.forEach(([t,,n,c],i)=>card(40+i*420,600,380,80,n,[t-.05,PE(2)],{bg:c,size:24,color:'#fff'}));
  /* P3 LOGO */
  hero([PS(3),PE(3)],[[PS(3),'logo8']],{coT:{logo8:[[T(3,0)+.6,0],[T(3,0)+.9,1],[k('Timer',T(3,1)),2],[k('contactor',T(3,1)+2),3]]}});chip('LOGO! · smart relay',[PS(3),PE(3)],BLU);
  ['Timer','Relay','Contactor logic'].forEach((t,i)=>info(t,[k(['Timer','relay','contactor'][i],T(3,1)+i*.8)-.05,T(3,2)],{x:28+i*220,y:96,w:200}));
  ['Light control','Pump','Gate'].forEach((t,i)=>info(t,[k(['Light control','pump','gate'][i],T(3,2)+i*.7)-.05,PE(3)],{x:28+i*220,y:96,w:200}));
  /* P4 S7-1200 */
  hero([PS(4),T(4,2)],[[PS(4),'s7-1200']],{coT:{'s7-1200':[[k('Ethernet port',T(4,1))-.05,0],[T(4,0)+1.2,1],[T(4,0)+1.8,2]]}});chip('S7-1200 · compact PLC',[PS(4),T(4,2)],PUR);
  st([T(4,2)-.05,T(4,4)],{smJoin:[[0,0],[k('signal module',T(4,2))-.1,0],[k('communication module',T(4,2)+1.2)+.5,1,'e']],cam:[c7(T(4,2)-.05,ASM)]});chip('Add modules beside the CPU',[T(4,2)-.05,T(4,4)],PUR);
  info('Signal module (SM)',[k('signal module',T(4,2))-.05,T(4,4)],{x:860,y:560,w:340});info('Communication module (CM)',[k('communication module',T(4,2)+1.2)-.05,T(4,4)],{x:40,y:560,w:420});info('Most machines use this',[T(4,3)-.05,T(4,4)]);
  hero([T(4,4)-.05,PE(4)],[[T(4,4)-.05,'s7-1200g2']],{coT:{'s7-1200g2':[[k('G2',T(4,4)+1),0],[k('G2',T(4,4)+1)+.4,1]]}});chip('S7-1200 G2 · new generation',[T(4,4)-.05,PE(4)],PUR);
  info('Motion',[k('Motion',T(4,5))-.05,PE(4)],{x:28,y:96,w:180});info('Safety',[k('safety',T(4,5)+.5)-.05,PE(4)],{x:220,y:96,w:180});
  /* P5 S7-1500 */
  hero([PS(5),PE(5)],[[PS(5),'s7-1500']],{coT:{'s7-1500':[[k('display',T(5,2))-.05,0],[k('error',T(5,2)+1)-.05,1],[T(5,1)+.3,2]]}});chip('S7-1500 · high end',[PS(5),PE(5)],RED);
  ['Big process line','Fast processing','Lots of I/O'].forEach((t,i)=>info(t,[T(5,1)+i*.45,T(5,2)],{x:28+i*250,y:96,w:230}));info('Separate CPUs for safety & motion',[k('Safety',T(5,3))-.05,PE(5)]);
  /* P6 ET 200SP */
  st([PS(6),PE(6)],{eNet:[[0,0],[k('network cable',T(6,2)+1.5)-.05,1]],hl:[[0,''],[k('ET 200SP',T(6,0)+1.2)-.05,'e_io'],[T(6,2)-.05,'e_plc,e_io']],cam:[c7(PS(6),ET)]});
  chip('ET 200SP · distributed I/O',[k('ET 200SP',T(6,0)+1.2)-.05,PE(6)],TEAL);info('One network cable to the PLC',[k('network cable',T(6,2)+1.5)-.05,PE(6)]);info('Much less wiring',[k('Wiring',T(6,3))-.05,PE(6)],{y:166});
  /* P7 old generation */
  st([PS(7),T(7,4)],{hl:[[0,''],[k('S7-300',T(7,1)+.8)-.05,'o_300'],[T(7,4)-1,'']],cam:[c7(PS(7),OLD),c7(T(7,3)-.05,V(37.45,.95,1.5,37.45,.6,0))]});chip('Old generation',[PS(7),T(7,4)],'#475569');
  ['S7-200','S7-300','S7-400'].forEach((t,i)=>card(40+i*240,560,220,70,t,[k(t,T(7,1)+i*.8)-.05,T(7,2)],{size:30,bg:'#475569',color:'#fff'}));info('Still running in many factories',[T(7,2)-.05,T(7,3)]);
  info('S7-300: production stopped',[k('production stop',T(7,3)+.6)-.05,T(7,4)],{bg:RED});info('Spare parts only',[k('spare part',T(7,3)+1.6)-.05,T(7,4)],{y:166});
  st([T(7,4)-.05,T(7,5)],{hl:[[0,'v_1200,v_1500']],cam:[c7(T(7,4)-.05,V(8.45,1.1,2.6,8.45,.62,0))]});chip('New project → S7-1200 / S7-1500',[T(7,4)-.05,T(7,5)],GRN);
  st([T(7,5)-.05,PE(7)],{hl:[[0,'o_smart']],cam:[c7(T(7,5)-.05,V(38.75,.85,1.35,38.75,.52,0))]});chip('S7-200 SMART · budget model (India)',[T(7,5)-.05,PE(7)],'#b45309');
  /* P8 recap */
  st([PS(8),PE(8)],{hl:[[0,''],[T(8,1)-.05,'v_logo'],[T(8,2)-.05,'v_1200'],[T(8,3)-.05,'v_1500'],[T(8,4)-.05,'']],cam:[c7(PS(8),LEV),c7(T(8,4)-.05,V(37.45,.95,1.6,37.45,.6,0))]});chip('Simple summary',[PS(8),T(8,4)]);
  [['Small logic → LOGO!',1,BLU],['One machine → S7-1200',2,PUR],['Big line → S7-1500',3,RED]].forEach(([t,j,c],i)=>card(28,100+i*76,480,64,t,[T(8,j)-.05,T(8,4)],{size:23,bg:c,color:'#fff'}));chip('Old S7-300 → plan migration',[T(8,4)-.05,PE(8)],'#b45309');
  /* P9 software */
  const sw=[[k('TIA Portal',T(9,1)),0,'TIA Portal','All new PLCs'],[k('STEP 7',T(9,2)),0,'STEP 7','PLC program'],[k('WinCC',T(9,2)+1.3),1,'WinCC','HMI screens'],[k('STEP 7 classic',T(9,3)),2,'STEP 7 classic','S7-300 / S7-400'],[k('LOGO Soft Comfort',T(9,4)),3,'LOGO! Soft Comfort','LOGO!'],[k('Micro WIN SMART',T(9,5)),4,'Micro/WIN SMART','S7-200 SMART']];
  st([PS(9),PE(9)],{sw:[[0,0],...sw.map(x=>[x[0]-.05,x[1]]),[k('migrate',T(9,7)+1)-.05,5]],cam:[c7(PS(9),SWC)]});chip('Software',[PS(9),PE(9)]);
  sw.forEach(([t,,n,d],i)=>{card(28,96+i*70,290,60,n,[t-.05,T(9,6)],{bg:TEAL,size:23,color:'#fff'});card(328,96+i*70,250,60,d,[t+.15,T(9,6)],{size:20,bg:DK,color:'#e2e8f0'})});
  chip('Old project → migrate to TIA Portal',[T(9,6)-.05,PE(9)],RED);
  /* P10 network */
  st([PS(10),PE(10)],{net:[[0,''],[k('PROFINET',T(10,0)+1.5)-.05,'pn1,pn2'],[k('PROFIBUS',T(10,2)+1)-.05,'pn1,pn2,dp'],[k('Modbus',T(10,3)+1.6)-.05,'pn1,pn2,dp,mb1']],hl:[[0,''],[k('PROFIBUS',T(10,2)+1)-.05,'n_300'],[k('Modbus',T(10,3)+1.6)-.05,'n_drv,n_ob']],cam:[c7(PS(10),NET)]});
  chip('Network',[PS(10),PE(10)],GRN);card(28,96,400,60,'PROFINET · on Ethernet',[k('PROFINET',T(10,0)+1.5)-.05,PE(10)],{size:22,bg:'#166534',color:'#fff'});card(28,164,420,60,'PROFIBUS · purple cable',[k('PROFIBUS',T(10,2)+1)-.05,PE(10)],{size:22,bg:'#6b21a8',color:'#fff'});card(28,232,420,60,'Modbus · other brands',[k('Modbus',T(10,3)+1.6)-.05,PE(10)],{size:22,bg:'#b45309',color:'#fff'});
  /* P11 comment */
  st([PS(11),PE(11)],{hl:[[0,''],[k('LOGO-vaa',T(11,1))-.05,'v_logo'],[k('1200-aa',T(11,1)+.7)-.05,'v_1200']],cam:[c7(PS(11),LEV)]});
  card(240,560,800,80,'Siemens PLC in your factory?',[T(11,0)-.05,PE(11)],{size:30,bg:'#f8fafc'});card(440,650,400,56,'Comment below',[T(11,2)-.05,PE(11)],{size:24,bg:BLU,color:'#fff'});
  /* P12 CTA */
  ng('fill',{x:0,y:0,w:W,h:H,col:'#0b1220',noPop:true},[PS(12),PE(12)]);ng('eqv',{key:'hand-thumbs-up',x:330,y:120,w:420,h:480,noPop:true},[PS(12),PE(12)]);
  card(800,130,420,90,'LIKE',[k('like',T(12,0)+1.6),PE(12)],{bg:BLU,size:40,color:'#fff'});card(800,240,420,90,'SHARE',[k('share',T(12,0)+2.3),PE(12)],{bg:NG.teal,size:40,color:'#fff'});card(800,350,420,100,'SUBSCRIBE',[k('subscribe',T(12,1)+3.2),PE(12)],{bg:RED,size:44,color:'#fff'});
  /* P13 next */
  ng('fill',{x:0,y:0,w:W,h:H,col:'#0b1220',noPop:true},[PS(13),END]);card(340,190,600,90,'NEXT · PART 4',[PS(13),END],{bg:'#f8fafc',size:38});card(340,310,600,130,'ALLEN-BRADLEY PLC',[k('Allen-Bradley',T(13,0)+.6)-.05,END],{bg:'#b91c1c',size:46,color:'#fff'});card(290,480,700,76,'Products · PLC series · software',[T(13,1)-.05,END],{size:26,bg:DK,color:'#e2e8f0'});
  s.els.forEach(e=>{if(e.kind==='card2')e.instant=true});S.captions=false;S.showHand=false;S.penSprite=false;S.cardsDraw=false;S.cur=0;S.pin=false;S.t=1;refresh();
}
/*EP25BUILDE*/
