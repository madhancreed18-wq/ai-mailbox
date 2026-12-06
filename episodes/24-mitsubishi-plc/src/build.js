/*EP24BUILD*/
const EP24_L={brands:[8.45,9.72,10.98,12.23],list:[20.49,20.95,22.14,22.56,23.1,24.39,24.85,25.22,25.9,26.48],fx5s:70.09,fx5u:[76.6,76.8,77.9,78.46],q:[95.19,96.47,96.82,97.5],r:[105.71,107.12,107.86,108.49,109.0],net:[146.0,147.2,149.81,151.32,151.9,152.55,153.65],cta:[165.3,166.0,169.8]};
async function buildEp24(){
  stopAudio();S.playing=false;S.scenes=[];S.sel=null;S.music=null;setAspect('16:9');S.narrOff=0;S.art='sketch';
  try{await document.fonts.load('700 30px InkHand')}catch(_){}
  const A=EP24_A,NARR=EP24_NARR,END=NARR+.4;S.g3q=.9;
  const s=newScene({name:'EP24 – Mitsubishi overview',style:'white',transition:'cut',trans:0,hold:0});s.minDur=END;S.scenes.push(s);
  const K=ep10Kit(s,A,NARR),{ng,T,card}=K,RED=NG.red,BLU=NG.blue,ORG='#f59e0b',PUR='#7c3aed',GRN='#059669',DK='#1e293b';
  const PS=k=>EP24_ON[k]!=null?Math.max(0,EP24_ON[k]-.12):0,PE=k=>k>=13?END:PS(k+1),Lq=EP24_L;
  const chip=(t,win,bg=BLU,o={})=>card(o.x??28,o.y??22,o.w||Math.min(900,70+t.length*17),62,t,[win[0],win[1]-.05],{bg,size:28,color:'#fff',...o});
  const info=(t,win,o={})=>card(o.x??28,o.y??96,o.w||Math.min(640,60+t.length*14),60,t,[win[0],win[1]-.05],{size:22,bg:o.bg||DK,color:'#fff'});
  const c7=(t,v)=>[t,...v.slice(1)],V=(x,y,z,lx,ly,lz)=>[0,x,y,z,lx,ly,lz];
  const cutK=ks=>{const r=[ks[0]];for(let i=1;i<ks.length;i++){const p=r[r.length-1],q=ks[i];if(Math.abs(q[1]-p[1])>2.5&&q[0]-p[0]>.05)r.push([q[0]-.03,...p.slice(1)]);r.push(q)}return r};
  const st=(win,o)=>ng('g3',{shot:'stage24',share:'s24',x:0,y:0,w:W,h:H,noPop:true,hero:[[-1e3,'']],net:[[-1e3,'']],hl:[[-1e3,'']],...o,cam:o.cam&&cutK(o.cam)},win);
  const HS={fx5u:[150,90],fx5s:[100,90],fx5uj:[95,90],fx5uc:[42.1,90],fx3u:[150,90],fx3g:[90,90],goc:[177,127.8],got:[189,142],fre:[68,128],mrj5:[40,168]};
  const heroCam=id=>{const[w,h]=HS[id],hw=w*3/2000,hy=.5+h*3/2000,d=Math.max(.95,2.35*(hw+.42),h*3/1000*2.6);return V(16,hy+.08,d,16,hy,0)};
  const hero=(win,list,o={})=>st(win,{hero:list,cam:o.cam||list.map(([t,id],i)=>c7(t+(i?.02:0),heroCam(id))),coT:o.coT,flap:o.flap,spin:o.spin});
  const ROOM=V(-19.8,1.25,4.3,-19.9,1.35,-.6),MACH=V(-11.4,1.25,3.6,-11.2,1.0,-.2),LINE=V(0,1.2,4.7,.1,.55,0),LEV=V(8.05,1.45,4.7,8.05,.7,0),FAM=V(24,.8,2.15,24,.55,0),FX3=V(30,.75,1.55,30,.52,0),LAS=V(36,.82,1.55,36,.5,0),QRK=V(44,.86,1.6,44,.52,0),RRK=V(52,.92,1.75,52,.56,0),NET=V(60.1,1.3,3.7,60.1,.4,.2),SWC=V(67.55,1.05,1.95,67.55,.62,0);
  const devCam=x=>V(x,.9,1.7,x,.48,0);
  ng('fill',{x:0,y:0,w:W,h:H,col:'#0b1220',noPop:true},[0,END]);
  /* P0 hook */
  st([0,T(0,1)],{acOn:1,cam:[c7(0,ROOM),c7(T(0,1)-.1,V(-20,1.75,2.9,-20,1.85,-.6))]});chip('Mitsubishi = home AC?',[.4,T(0,1)],'#0e7490');
  st([T(0,1),T(0,2)],{hl:[[T(0,1),'m_plc']],cam:[c7(T(0,1),MACH),c7(T(0,2)-.1,V(-12.2,1.45,1.25,-12.25,1.45,-.45))]});chip('Factory PLC · Mitsubishi Electric',[T(0,1)+.3,T(0,2)],RED);
  const b=Lq.brands;st([T(0,2),T(0,3)],{hl:[[T(0,2),''],[b[0]-.05,'l_plc'],[b[1]-.05,'l_got'],[b[2]-.05,'l_fre'],[b[3]-.05,'l_mr,l_mot']],cam:[c7(T(0,2),LINE)]});
  ['MELSEC PLC','GOT touch screen','FR inverter','MELSERVO servo'].forEach((t,i)=>card(70+i*290,600,270,70,t,[b[i]-.05,T(0,3)],{size:24,bg:DK,color:'#e2e8f0'}));
  st([T(0,3),PE(0)],{hl:[[0,'l_plc,l_got,l_fre,l_mr,l_mot,l_rb']],cam:[c7(T(0,3),V(0,1.6,5.4,.1,.55,0))]});card(300,230,680,110,'PLC BRAND SERIES · PART 2',[T(0,3),PE(0)],{bg:'#f8fafc',size:44});card(390,360,500,110,'MITSUBISHI',[T(0,4)-.05,PE(0)],{bg:RED,size:56,color:'#fff'});
  /* P1 company + families */
  const q1=Lq.list,hl1=['l_plc','l_got','l_fre','l_mr,l_mot','','l_rb','','','',''];
  st([PS(1),T(1,3)],{hl:[[PS(1),''],...q1.map((t,i)=>[t-.05,hl1[i]]),[q1[9]+.5,'']],cam:[c7(PS(1),V(0,1.5,5.2,.1,.5,0)),c7(T(1,2)-.2,LINE)]});chip('Mitsubishi Electric · Japan',[PS(1),T(1,1)]);chip('Factory automation range',[T(1,1),T(1,3)]);
  ['PLC','HMI touch screen','Inverter','Servo','Motion controller','Robot','CNC','Circuit breaker','Contactor','Power meter'].forEach((t,i)=>card(14+(i%5)*252,560+Math.floor(i/5)*72,240,62,t,[q1[i]-.05,T(1,2)],{size:20,bg:DK,color:'#e2e8f0'}));
  chip('Every product → its own family name',[T(1,2),T(1,3)],PUR);
  const fam=[[3,'l_plc',-1.6,'MELSEC','PLC'],[4,'l_got',-.8,'GOT','Touch screen'],[5,'l_fre',0,'FREQROL','Inverter'],[6,'l_mr,l_mot',.9,'MELSERVO','Servo'],[7,'l_rb',1.85,'MELFA','Robot']];
  st([T(1,3),PE(1)],{hl:fam.map(([j,h])=>[T(1,j)-.05,h]),cam:fam.map(([j,,x],i)=>c7(T(1,j)-.05+(i?.0:0),devCam(x)))});
  fam.forEach(([j,,,n,d],i)=>{const t1=i<4?T(1,fam[i+1][0])-.05:PE(1);card(380,560,520,90,n,[T(1,j)-.05,t1],{bg:RED,size:46,color:'#fff'});card(480,660,320,48,d,[T(1,j)-.05,t1],{size:22,bg:DK,color:'#e2e8f0'})});
  /* P2 levels */
  st([PS(2),PE(2)],{hl:[[PS(2),''],[T(2,2)-.05,'v_f'],[T(2,3)-.05,'v_l'],[T(2,4)-.05,'v_q'],[T(2,4)+2.1,'v_q,v_r'],[T(2,5)-.05,'v_f,v_l,v_q,v_r']],cam:[c7(0,LEV)]});
  chip('MELSEC PLC',[PS(2),T(2,1)],RED);chip('MELSEC · 3 levels',[T(2,1),PE(2)],RED);
  card(40,600,360,80,'F family · small machine',[T(2,2)-.05,PE(2)],{bg:BLU,size:24,color:'#fff'});card(460,600,360,80,'L series · medium',[T(2,3)-.05,PE(2)],{bg:PUR,size:24,color:'#fff'});card(880,600,360,80,'Q / iQ-R · big line',[T(2,4)-.05,PE(2)],{bg:RED,size:24,color:'#fff'});
  /* P3 FX3 → FX5 */
  st([PS(3),T(3,3)],{hl:[[PS(3),'t_fx3g,t_fx3u'],[T(3,1)-.05,'t_fx3g'],[T(3,1)+.9,'t_fx3u'],[T(3,2)-.05,'t_fx3g,t_fx3u']],cam:[c7(PS(3),FX3)]});
  chip('F family · older model · FX3',[PS(3),T(3,3)]);info('FX3G',[T(3,1)-.05,T(3,1)+.9],{x:200,y:560,w:200});info('FX3U',[T(3,1)+.9,T(3,3)],{x:860,y:560,w:200});info('Still running in many machines',[T(3,2)-.05,T(3,3)],{y:96});
  st([T(3,3),PE(3)],{hl:[[T(3,3),'f_fx5s,f_fx5uj,f_fx5u,f_fx5uc']],cam:[c7(T(3,3),FAM)]});chip('New generation · iQ-F = FX5',[T(3,3),PE(3)],GRN);
  /* P4 FX5 models */
  st([PS(4),T(4,1)],{hl:[[PS(4),'f_fx5s,f_fx5uj,f_fx5u,f_fx5uc']],cam:[c7(PS(4),FAM)]});chip('FX5 · 4 models',[PS(4),T(4,1)],GRN);
  const fu=Lq.fx5u;hero([T(4,1)-.05,T(4,4)-.05],[[T(4,1)-.05,'fx5s'],[T(4,2)-.05,'fx5uj'],[T(4,3)-.05,'fx5u']],{coT:{fx5s:[[Lq.fx5s-.05,0]],fx5u:[[fu[1]-.05,1],[fu[2]-.05,2],[fu[3]-.05,3]]},flap:[[0,0],[fu[0]-.1,0],[fu[0]+.5,1,'e']]});
  chip('FX5S',[T(4,1)-.05,T(4,2)],GRN);info('Simple · low cost',[T(4,1)+.6,T(4,2)]);
  chip('FX5UJ',[T(4,2)-.05,T(4,3)],GRN);info('More advanced · good value',[T(4,2)+.5,T(4,3)]);
  chip('FX5U · flagship',[T(4,3)-.05,T(4,4)],GRN);
  st([T(4,4)-.05,PE(4)],{hl:[[T(4,4)-.05,'f_fx5u,f_fx5uc'],[T(4,4)+2.2,'f_fx5uc']],cam:[c7(T(4,4)-.05,V(24.56,.72,1.25,24.56,.55,0))]});chip('FX5UC',[T(4,4)-.05,PE(4)],GRN);info('Same power · very compact body',[T(4,4)+.6,PE(4)]);
  /* P5 L series */
  st([PS(5),PE(5)],{lN:[[-1e3,2],[T(5,1)+.2,2],[T(5,1)+.8,3],[T(5,1)+1.3,4],[T(5,1)+1.8,5],[T(5,1)+2.3,6]],cam:[c7(PS(5),LAS)]});chip('L series',[PS(5),PE(5)],PUR);info('No base unit · modular',[T(5,0)+.6,T(5,1)]);info('Add modules beside the CPU',[T(5,1),T(5,2)]);info('Less panel space · medium machines',[T(5,2)-.05,PE(5)]);
  /* P6 Q + iQ-R */
  const qq=Lq.q,rq=Lq.r;st([PS(6),T(6,2)],{qN:[[-1e3,0],[qq[1]-.15,0],[qq[1]+.3,2],[qq[3]-.1,2],[qq[3]+.9,7]],cam:[c7(PS(6),QRK)]});chip('Q series',[PS(6),T(6,2)],RED);
  [['Base unit',0],['CPU',1],['Power supply',2],['I/O cards',3]].forEach(([t,i],k)=>info(t,[qq[i]-.05,T(6,1)],{x:28+k*230,y:96,w:210}));info('Reliable · runs in factories for years',[T(6,1)-.05,T(6,2)]);
  st([T(6,2)-.05,PE(6)],{cam:[c7(T(6,2)-.05,RRK)]});chip('iQ-R · latest high end',[T(6,2)-.05,PE(6)],RED);
  ['Fast system bus','Big lines','Motion','Safety','Process control'].forEach((t,i)=>card(14+i*252,600,240,62,t,[rq[i]-.05,PE(6)],{size:21,bg:DK,color:'#e2e8f0'}));
  /* P7 GOC43 */
  chip('Special model in India',[PS(7)+.1,T(7,1)],'#0e7490');
  hero([PS(7),PE(7)],[[PS(7),'goc']],{coT:{goc:[[T(7,2)+.1,0],[T(7,2)+1.4,1],[T(7,2)+1.4,2]]},spin:[[0,0],[T(7,2)+.6,0],[T(7,2)+1.4,Math.PI,'e']]});
  chip('GOC43',[T(7,1)-.05,PE(7)],'#0e7490');info('Touch screen + PLC in one unit',[T(7,2)-.05,PE(7)]);info('Less space · less cost · small machines',[T(7,3)-.05,PE(7)],{y:166});
  /* P8 recap */
  st([PS(8),PE(8)],{hl:[[T(8,1)-.05,'v_f'],[T(8,2)-.05,'v_l'],[T(8,3)-.05,'v_q,v_r']],cam:[c7(PS(8),LEV)]});chip('Simple summary',[PS(8),PE(8)]);
  [['Small machine → FX5 / old FX3',1,BLU],['Less space · medium → L',2,PUR],['Big line → Q / iQ-R',3,RED]].forEach(([t,j,c],i)=>card(28,100+i*76,520,64,t,[T(8,j)-.05,PE(8)],{size:23,bg:c,color:'#fff'}));
  /* P9 software */
  st([PS(9),PE(9)],{sw:[[0,0],[T(9,2)-.05,1],[T(9,3)-.05,2],[T(9,4)-.05,3]],cam:[c7(PS(9),SWC)]});chip('Software',[PS(9),PE(9)]);
  [['GX Works3','FX5 · iQ-R',1,'#7f1d1d'],['GX Works2','FX3 · Q · L',2,'#334155'],['GT Designer3','GOT screen design',3,'#1e3a8a'],['MELSOFT iQ Works','All in one package',4,'#14532d']].forEach(([n,d,j,c],i)=>{card(28,100+i*80,300,68,n,[T(9,j)-.05,PE(9)],{bg:c,size:26,color:'#fff'});card(338,100+i*80,280,68,d,[T(9,j)+.2,PE(9)],{size:21,bg:DK,color:'#e2e8f0'})});
  /* P10 network */
  const qn=Lq.net;st([PS(10),PE(10)],{net:[[0,''],[qn[0]-.05,'tsn,eth1'],[qn[3]-.05,'m1,m2']],hl:[[0,''],[qn[0]-.05,'n_plc'],[qn[1]-.05,'n_plc,n_mr,n_got'],[qn[3]-.05,'n_plc,n_fre'],[qn[5]-.05,'n_fre'],[qn[6]-.05,'n_fre,n_ob']],cam:[c7(PS(10),NET)]});
  chip('Network',[PS(10),PE(10)],GRN);card(28,96,420,64,'CC-Link · Mitsubishi network',[qn[0]-.05,qn[1]],{size:22,bg:'#166534',color:'#fff'});card(28,96,520,64,'CC-Link IE TSN · runs on Ethernet',[qn[1]-.05,PE(10)],{size:22,bg:'#166534',color:'#fff'});
  card(28,170,420,64,'Modbus · RS-485',[qn[3]-.05,PE(10)],{size:22,bg:'#b45309',color:'#fff'});info('Inverter · other brand devices',[qn[5]-.05,PE(10)],{y:244});
  /* P11 comment */
  st([PS(11),PE(11)],{hl:[[T(11,2)-.05,'t_fx3g,t_fx3u'],[T(11,2)+.7,'f_fx5s,f_fx5uj,f_fx5u,f_fx5uc'],[T(11,2)+1.4,'v_q']],cam:[c7(PS(11),LEV),c7(T(11,2)-.05,FX3),c7(T(11,2)+.7,FAM),c7(T(11,2)+1.4,LEV)]});
  card(240,560,800,80,'Mitsubishi PLC in your factory?',[T(11,1)-.05,PE(11)],{size:30,bg:'#f8fafc'});card(440,650,400,56,'Comment below',[T(11,3)-.05,PE(11)],{size:24,bg:BLU,color:'#fff'});
  /* P12 CTA */
  const ct=Lq.cta;ng('fill',{x:0,y:0,w:W,h:H,col:'#0b1220',noPop:true},[PS(12),PE(12)]);ng('eqv',{key:'hand-thumbs-up',x:330,y:120,w:420,h:480,noPop:true},[PS(12),PE(12)]);
  card(800,130,420,90,'LIKE',[ct[0],PE(12)],{bg:BLU,size:40,color:'#fff'});card(800,240,420,90,'SHARE',[ct[1],PE(12)],{bg:NG.teal,size:40,color:'#fff'});card(800,350,420,100,'SUBSCRIBE',[ct[2],PE(12)],{bg:RED,size:44,color:'#fff'});
  /* P13 next */
  ng('fill',{x:0,y:0,w:W,h:H,col:'#0b1220',noPop:true},[PS(13),END]);card(340,190,600,90,'NEXT · PART 3',[PS(13),END],{bg:'#f8fafc',size:38});card(390,310,500,130,'SIEMENS PLC',[T(13,0)+.4,END],{bg:'#0f766e',size:50,color:'#fff'});card(290,480,700,76,'Products · PLC series · software',[T(13,1)-.05,END],{size:26,bg:DK,color:'#e2e8f0'});
  s.els.forEach(e=>{if(e.kind==='card2')e.instant=true});S.captions=false;S.showHand=false;S.penSprite=false;S.cardsDraw=false;S.cur=0;S.pin=false;S.t=1;refresh();
}
/*EP24BUILDE*/
