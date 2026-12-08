/*EP24FACES*/
const DV24={};(function(){
 const K=12,mm=x=>x*K;
 const F=(c,sz,wt=700,col='#fff',al='center')=>{c.font=`${wt} ${mm(sz)}px "IBM Plex Sans",Arial`;c.fillStyle=col;c.textAlign=al;c.textBaseline='middle'};
 const R=(c,x,y,w,h,r,fill,stroke,lw=2)=>{c.beginPath();c.roundRect(mm(x),mm(y),mm(w),mm(h),mm(r));if(fill){c.fillStyle=fill;c.fill()}if(stroke){c.strokeStyle=stroke;c.lineWidth=lw;c.stroke()}};
 const T=(c,t,x,y)=>c.fillText(t,mm(x),mm(y));
 const led=(c,x,y,col,on,r=.8)=>{c.beginPath();c.arc(mm(x),mm(y),mm(r),0,7);c.fillStyle=on?col:'#c9ccd0';c.fill();c.strokeStyle='rgba(0,0,0,.35)';c.lineWidth=1;c.stroke();if(on){c.save();c.shadowColor=col;c.shadowBlur=mm(r)*2.5;c.fill();c.restore()}};
 const bar=(c,x,y,col,on)=>{R(c,x,y-.7,3.2,1.4,.7,on?col:'#c9ccd0');if(on){c.save();c.shadowColor=col;c.shadowBlur=mm(1.6);R(c,x,y-.7,3.2,1.4,.7,col);c.restore()}};
 const screw=(c,x,y,r=1.5)=>{c.beginPath();c.arc(mm(x),mm(y),mm(r),0,7);const g=c.createRadialGradient(mm(x-r*.3),mm(y-r*.3),1,mm(x),mm(y),mm(r));g.addColorStop(0,'#f3f4f6');g.addColorStop(1,'#7b8189');c.fillStyle=g;c.fill();c.strokeStyle='#3f444a';c.lineWidth=mm(.25);c.beginPath();c.moveTo(mm(x-r*.6),mm(y));c.lineTo(mm(x+r*.6),mm(y));c.stroke()};
 const rj45=(c,x,y,w=12,h=12)=>{R(c,x,y,w,h,.8,'#f4f4f2','#8a8f96',3);R(c,x+w*.15,y+h*.22,w*.7,h*.62,.4,'#17181a');R(c,x+w*.35,y+h*.72,w*.3,h*.16,0,'#17181a');for(let i=0;i<8;i++){c.fillStyle='#c8a24a';c.fillRect(mm(x+w*.2+i*w*.075),mm(y+h*.26),mm(w*.04),mm(h*.12))}};
 const body=(c,W,H,col)=>{c.fillStyle=col;c.fillRect(0,0,W,H);const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'rgba(255,255,255,.08)');g.addColorStop(1,'rgba(0,0,0,.08)');c.fillStyle=g;c.fillRect(0,0,W,H)};
 const ioGrid=(c,x,y,tag,n,rows,on,dark)=>{F(c,2.2,800,dark?'#f1f5f9':'#1f2328','left');T(c,tag,x,y+1.4);for(let i=0;i<n;i++){const col=i%8,row=Math.floor(i/8),xx=x+5.8+col*3.3,yy=y+row*(rows>1?4.6:0);F(c,1.5,700,dark?'#e5e7eb':'#1f2328');T(c,String(row*10+col),xx,yy);led(c,xx,yy+2.2,'#22c55e',on(i),.75)}};
 /* terminal band: labels strip + black terminal block with screws */
 DV24.tband=(c,W,H,v)=>{body(c,W,H,v.col||'#e8e7e2');const n=v.labels.length,p=(W/K-(v.pad||4))/n,x0=(v.pad||4)/2,top=!v.bot;
  const lblY=top?H/K-4.2:4.2,blkY=top?1.2:H/K-1.2-8.8;R(c,x0-.6,blkY,p*n+1.2,8.8,.6,'#1b1c1f');
  v.labels.forEach((t,i)=>{const x=x0+p*(i+.5);screw(c,x,blkY+4.4,Math.min(1.7,p*.38));F(c,Math.min(1.7,p*.42),700,'#1f2328');T(c,t,x,lblY);c.fillStyle='rgba(0,0,0,.25)';c.fillRect(mm(x0+p*i),mm(lblY-1.6),1,mm(3.2))})};
 /* FX5U centre band 150 x 58 (behind: x0-24 is the top-cover flap) */
 DV24.fx5u=(c,W,H,v)=>{body(c,W,H,'#e8e7e2');
  R(c,24,0,29,58,0,'#6a6e73');F(c,2,700,'#fff','left');T(c,'RS-485',25.5,10.5);T(c,'LAN',25.5,17.5);c.fillStyle='#fff';c.fillRect(mm(25),mm(13.8),mm(24),2);c.fillRect(mm(25),mm(20.8),mm(24),2);
  [['CARD',6.5,1],['RD',10,0],['SD',13.5,1],['SD/RD',17.2,1]].forEach(([t,y,on])=>{F(c,1.8,700,'#fff','right');T(c,t,48,y);led(c,50.6,y,'#22c55e',on,.8)});c.setLineDash([mm(.6),mm(.6)]);c.strokeStyle='#fff';c.lineWidth=2;c.strokeRect(mm(39),mm(4.6),mm(13.2),mm(14.6));c.setLineDash([]);
  F(c,1.9,800,'#fff','left');c.save();c.font=`italic 700 ${mm(2.1)}px Arial`;T(c,'CC-Link IE Field Basic',25,24.5);c.restore();rj45(c,28,28,12,13);
  R(c,53,0,48,58,0,'#55595e');F(c,3.2,900,'#fff','left');T(c,'MITSUBISHI',57,8);T(c,'ELECTRIC',57,12.2);c.fillStyle='#8b9096';c.fillRect(mm(54),mm(16.5),mm(46),mm(.5));F(c,3,800,'#9ca3af','left');T(c,'MELSEC',56,50);
  R(c,101,0,34,58,0,'#6a6e73');ioGrid(c,102,4.5,'IN',16,2,i=>i%3==0,1);
  [['PWR',1],['ERR',0],['P.RUN',1],['BAT',0]].forEach(([t,on],i)=>{F(c,1.9,800,'#fff','right');T(c,t,113.5,22+i*3.6);bar(c,114.4,22+i*3.6,i==1||i==3?'#ef4444':'#22c55e',on)});F(c,2.6,900,'#fff','left');T(c,'FX5U-32M',119,30);
  ioGrid(c,102,43,'OUT',16,2,i=>i==1||i==6,1);
  F(c,1.7,800,'#1f2328');T(c,'MR/ES',143,53.5)};
 /* under FX5U top cover: 24 x 58 */
 DV24.fx5uIn=(c,W,H)=>{body(c,W,H,'#d9d8d3');R(c,1.5,3,21,21,1,'#2a2c30');F(c,1.6,800,'#fff');T(c,'SD MEMORY CARD',12,6.2);R(c,4,8.5,16,13,.6,'#0f1012','#9ca3af',2);R(c,5.5,9.5,13,3,.3,'#3b82f6');F(c,1.5,700,'#cbd5e1');T(c,'SD',12,17);
  R(c,1.5,26,21,10,1,'#2a2c30');F(c,1.5,800,'#fff','left');T(c,'RUN',3,28.5);T(c,'STOP',3,31.5);T(c,'RESET',3,34.5);R(c,12,27,4,8,.5,'#0f1012');R(c,12.4,27.6,3.2,3,.4,'#e5e7eb');
  R(c,1.5,38,21,18,1,'#1b6b3a');F(c,1.4,800,'#fff');['RDA','RDB','SDA','SDB','SG'].forEach((t,i)=>{screw(c,4+i*4,48,1.4);T(c,t,4+i*4,42.5)})};
 DV24.fx5s=(c,W,H,v)=>{body(c,W,H,'#e8e7e2');rj45(c,9,2,13,12);F(c,1.8,800,'#1f2328','left');c.save();c.font=`italic 700 ${mm(1.9)}px Arial`;T(c,'CC-Link IE Field Basic',2.5,17.2);c.restore();
  R(c,1,20,30.5,34,1,'#dedcd6','#b8b6b0',2);F(c,2,800,'#1f2328','right');T(c,'PULL ▽',29,50);
  R(c,32,0,30,58,0,'#55595e');F(c,2.6,900,'#fff','left');T(c,'MITSUBISHI',34,7);T(c,'ELECTRIC',34,10.6);c.fillStyle='#8b9096';c.fillRect(mm(33),mm(14.6),mm(28),mm(.5));F(c,2.4,800,'#9ca3af','left');T(c,'MELSEC',34,52);
  R(c,64.5,1.5,6,6,.3,'#fff','#1f2328',2);for(let i=0;i<16;i++)if((i*7)%3)c.fillRect(mm(65.2+(i%4)*1.2),mm(2.2+Math.floor(i/4)*1.2),mm(1),mm(1));F(c,1.3,800,'#1f2328');T(c,'Manual',67.5,9);
  ioGrid(c,73,4.5,'IN',16,2,i=>i%4==1,0);[['PWR',1],['ERR',0],['P.RUN',1],['LAN SD/RD',1]].forEach(([t,on],i)=>{F(c,1.8,800,'#1f2328','right');T(c,t,95,22+i*3.4);led(c,97,22+i*3.4,i==1?'#ef4444':'#22c55e',on,.75)});
  F(c,2.3,900,'#1f2328','right');T(c,v.model||'FX5S-30MR/ES',99,37.5);ioGrid(c,73,44,'OUT',16,2,i=>i==2,0)};
 DV24.fx5uj=(c,W,H,v)=>{body(c,W,H,'#e8e7e2');R(c,1,2,26,52,1,'#dedcd6','#b8b6b0',2);
  R(c,28,0,27,58,0,'#55595e');F(c,2.5,900,'#fff','left');T(c,'MITSUBISHI',30,7);T(c,'ELECTRIC',30,10.5);c.fillStyle='#8b9096';c.fillRect(mm(29),mm(14.6),mm(25),mm(.5));F(c,2.4,800,'#9ca3af','left');T(c,'MELSEC',30,52);
  c.save();F(c,1.6,700,'#1f2328','left');c.font=`italic 700 ${mm(1.7)}px Arial`;T(c,'CC-Link IE Field Basic',56,4);c.restore();ioGrid(c,62,9,'IN',16,2,i=>i%3==2,0);
  [['PWR',1],['ERR',0],['P.RUN',1],['CARD',0],['LAN SD/RD',1]].forEach(([t,on],i)=>{F(c,1.7,800,'#1f2328','right');T(c,t,90,23+i*3.1);led(c,92,23+i*3.1,i==1?'#ef4444':'#22c55e',on,.7)});
  F(c,2.3,900,'#1f2328','right');T(c,'FX5UJ-24M',94,40.5);ioGrid(c,62,46,'OUT',16,2,i=>i==0,0)};
 DV24.fx5uc=(c,W,H)=>{body(c,W,H,'#3a3d42');R(c,3,3,18,26,.5,'#55595e');F(c,1.8,900,'#fff','left');T(c,'MITSUBISHI',4,5.5);
  [['PWR',1],['ERR',0],['P.RUN',1],['BAT',0],['CARD',0],['LAN SD/RD',1],['RS-485 RD',0],['SD',1]].forEach(([t,on],i)=>{F(c,1.4,800,'#fff','left');T(c,t,4,9+i*2.5);led(c,19.5,9+i*2.5,i==1?'#ef4444':'#22c55e',on,.6)});
  F(c,1.6,800,'#fff','right');T(c,'◀ PULL',20,31.5);rj45(c,6,35,12,11);c.save();F(c,1.4,700,'#e5e7eb','left');c.font=`italic 700 ${mm(1.5)}px Arial`;T(c,'CC-Link IE Field Basic',3,49);c.restore();
  R(c,4,52,15,28,.6,'#2f7d4a');['RDA','RDB','SDA','SDB','SG'].forEach((t,i)=>{screw(c,13.5,55.5+i*5,1.4);R(c,4.6,54+i*5,5,3,.3,'#f8fafc');F(c,1.3,800,'#111');T(c,t,7.1,55.5+i*5)});
  F(c,2,900,'#fff','right');T(c,'FX5UC-32MT/D',41,4.5);[[7,'IN'],[47,'OUT']].forEach(([y,t])=>{R(c,24,y,9,34,.6,'#141517','#6b7280',2);for(let k=0;k<10;k++){c.fillStyle='#9ca3af';c.fillRect(mm(26),mm(y+2+k*3.1),mm(1.4),mm(1.4));c.fillRect(mm(29.5),mm(y+2+k*3.1),mm(1.4),mm(1.4))}R(c,34.5,y+29,5,4,.3,'#e5e7eb');F(c,1.4,800,'#111');T(c,t,37,y+31)});
  for(let i=0;i<16;i++){F(c,1.2,700,'#e5e7eb','right');T(c,String(i<8?i:i+2),39.5,9+i*1.95);led(c,40.6,9+i*1.95,'#22c55e',i%3==0,.5)}};
 DV24.fx3=(c,W,H,v)=>{body(c,W,H,'#e2e1db');const w=W/K,pw=v.pw||.5;R(c,1,2,w*.2,54,1,'#d6d4cd','#aaa79f',2);F(c,1.6,800,'#1f2328');T(c,'PULL',1+w*.1,50);
  R(c,w*.22,0,w*pw,58,0,'#4f5358');F(c,2.6,900,'#fff','left');T(c,'MITSUBISHI',w*.22+3,8);F(c,v.big?4.2:3.4,900,'#fff','left');T(c,v.model,w*.22+3,33);F(c,1.8,700,'#cbd5e1','left');T(c,'MELSEC',w*.22+3,40);
  const x=v.ix||w*.74;['POWER','RUN','BATT','ERROR'].forEach((t,i)=>{F(c,1.5,800,'#1f2328','left');T(c,t,x+2.2,22+i*3.3);led(c,x+.8,22+i*3.3,i>=2?'#ef4444':'#22c55e',i<2,.7)});
  ioGrid(c,x-1,4.5,'IN',v.n||16,2,i=>i%3==0,0);ioGrid(c,x-1,44,'OUT',v.n||16,2,i=>i==3,0)};
 /* generic module fronts (L / Q / iQ-R) */
 DV24.mod=(c,W,H,v)=>{const w=W/K,h=H/K;body(c,W,H,v.col||'#e6e6e2');const dk=v.dark;
  if(v.strip){R(c,0,0,w,h*.11,0,v.strip)}F(c,Math.min(2.4,w*.085),900,v.stripTxt||'#1f2328');T(c,v.name,w/2,h*.055);
  if(v.kind==='ps'){F(c,1.6,800,'#1f2328','left');led(c,4,h*.18,'#22c55e',1,.9);T(c,'POWER',6,h*.18);R(c,3,h*.3,w-6,h*.55,.8,'#1b1c1f');['INPUT','100-240VAC','','+24V','24G','FG','LG','INPUT'].forEach((t,i)=>{screw(c,w*.62,h*.34+i*h*.065,1.5);F(c,1.3,700,'#e5e7eb','left');T(c,t,4.2,h*.34+i*h*.065)})}
  if(v.kind==='cpu'){const L=v.leds||['MODE','RUN','ERR','USER','BAT','BOOT'];L.forEach((t,i)=>{F(c,1.4,800,'#1f2328','left');T(c,t,4.4,h*.15+i*2.8);led(c,2.6,h*.15+i*2.8,i==2||i==4?'#ef4444':'#22c55e',i<2,.65)});
   if(v.disp){R(c,w*.5,h*.13,w*.44,h*.08,.4,'#0b0c0e');F(c,1.6,700,'#22d3ee');T(c,'RUN',w*.72,h*.17)}
   R(c,2,h*.38,w-4,h*.12,.6,'#2a2c30');F(c,1.3,800,'#fff');T(c,'SD CARD',w/2,h*.41);R(c,w*.2,h*.43,w*.6,h*.035,.2,'#0a0a0b');
   F(c,1.3,800,'#1f2328','left');T(c,'RUN',2,h*.555);T(c,'STOP',2,h*.585);R(c,w*.65,h*.535,3,6,.4,'#0f1012');R(c,w*.65+.4,h*.54,2.2,2.4,.3,'#e5e7eb');
   if(v.eth!==false)rj45(c,w/2-5.5,h*.66,11,11);F(c,1.3,800,'#1f2328');T(c,'USB',w/2,h*.8+2);R(c,w/2-3,h*.82+2,6,3,.4,'#1b1c1f');
   if(v.io40){R(c,w*.08,h*.9-6,w*.84,10,.6,'#141517');for(let k=0;k<10;k++){c.fillStyle='#9ca3af';c.fillRect(mm(w*.13+k*w*.075),mm(h*.9-3.5),mm(1.2),mm(1.2));c.fillRect(mm(w*.13+k*w*.075),mm(h*.9-.5),mm(1.2),mm(1.2))}}}
  if(v.kind==='io'){F(c,1.5,800,'#1f2328');T(c,v.tag||'',w/2,h*.13);for(let i=0;i<16;i++){led(c,w*.3+(i%2)*w*.4,h*.17+Math.floor(i/2)*1.9,'#22c55e',v.out?i==2:i%3==0,.55)}
   R(c,1.5,h*.36,w-3,h*.6,.8,'#1b1c1f');for(let i=0;i<9;i++){screw(c,w*.32,h*.39+i*h*.064,1.3);screw(c,w*.68,h*.42+i*h*.064,1.3)}}
  if(v.kind==='end'){R(c,1,h*.1,w-2,h*.8,.6,v.col||'#e6e6e2','#b5b3ad',2)}
  if(v.kind==='lan'){F(c,1.4,800,'#1f2328','left');['RUN','ERR','LINK'].forEach((t,i)=>{led(c,2.6,h*.16+i*2.8,'#22c55e',i!=1,.65);T(c,t,4.4,h*.16+i*2.8)});rj45(c,w/2-5.5,h*.4,11,11);rj45(c,w/2-5.5,h*.58,11,11)}};
 /* GOT HMI screen (generic machine screen, not a logo) */
 const screen=(c,x,y,w,h,v)=>{R(c,x,y,w,h,.4,'#050607');const g=c.createLinearGradient(0,mm(y),0,mm(y+h));g.addColorStop(0,'#16324f');g.addColorStop(1,'#0a1626');c.fillStyle=g;c.fillRect(mm(x+1),mm(y+1),mm(w-2),mm(h-2));
  const s=w/150;R(c,x+1,y+1,w-2,10*s,0,'#b91c1c');F(c,5*s,800,'#fff','left');T(c,v.title||'LINE 1 · AUTO',x+4*s,y+6*s);
  [['SPEED','42.5 m/min'],['COUNT','1 268'],['TEMP','62.0 °C']].forEach(([a,b],i)=>{R(c,x+5*s,y+(15+i*21)*s,78*s,16*s,2*s,'rgba(255,255,255,.07)','#334155');F(c,3.6*s,700,'#93c5fd','left');T(c,a,x+8*s,y+(23+i*21)*s);F(c,4.6*s,800,'#fff','right');T(c,b,x+80*s,y+(23+i*21)*s)});
  R(c,x+90*s,y+17*s,52*s,24*s,3*s,'#16a34a');F(c,6*s,900,'#fff');T(c,'START',x+116*s,y+29*s);R(c,x+90*s,y+47*s,52*s,24*s,3*s,'#dc2626');c.fillStyle='#fff';T(c,'STOP',x+116*s,y+59*s)};
 DV24.got=(c,W,H,v)=>{body(c,W,H,'#1a1b1e');const w=W/K,h=H/K;screen(c,(w-154)/2,9,154,87,{title:'CONVEYOR · AUTO'});F(c,3,800,'#d1d5db','left');T(c,'GOT2000',8,h-8);F(c,2.2,700,'#9ca3af','right');T(c,'GT2507-WTSD',w-8,h-8);led(c,w-5,h-26,'#22c55e',1,.9)};
 DV24.goc=(c,W,H)=>{body(c,W,H,'#1a1b1e');const w=W/K,h=H/K;screen(c,(w-112)/2,12,112,68,{title:'PUMP · AUTO'});F(c,2.6,800,'#d1d5db','left');T(c,'GOC43',8,h-9);F(c,2,700,'#9ca3af','right');T(c,'HMI + PLC',w-8,h-9);led(c,w-6,9,'#22c55e',1,.9)};
 DV24.gocRear=(c,W,H)=>{body(c,W,H,'#2a2c30');const w=W/K,h=H/K;F(c,2.6,900,'#e5e7eb','left');T(c,'PLC I/O',6,8);
  [[14,'DIGITAL IN',['COM','1','2','3','4','5','6','7','8','9','10']],[62,'RELAY OUT',['C','1','2','3','4','C','5','6','7','8']]].forEach(([y,t,L])=>{F(c,2.2,900,'#fbbf24','left');T(c,t,6,y);R(c,6,y+3,w-12,13,.6,'#111214');L.forEach((s,i)=>{const x=10+i*(w-20)/L.length;screw(c,x+3,y+9.5,1.6);F(c,1.4,700,'#e5e7eb');T(c,s,x+3,y+18.5)})});
  F(c,1.8,800,'#e5e7eb','left');T(c,'24V DC',6,h-16);R(c,6,h-13,22,8,.6,'#111214');screw(c,11,h-9,1.5);screw(c,17,h-9,1.5);screw(c,23,h-9,1.5);rj45(c,w-40,h-24,13,13);R(c,w-22,h-20,10,6,.6,'#0f1012');F(c,1.4,700,'#cbd5e1');T(c,'USB',w-17,h-11)};
 DV24.fre=(c,W,H)=>{body(c,W,H,'#e3e2de');const w=W/K;R(c,4,6,w-8,50,2,'#2d3035');F(c,2.4,900,'#fff','left');T(c,'FR-E800',7,10.5);
  R(c,7,14,35,12,.8,'#0c0303');c.save();c.font=`700 ${mm(9)}px "Courier New",monospace`;c.fillStyle='#ff3b30';c.textAlign='center';c.textBaseline='middle';c.shadowColor='#ff3b30';c.shadowBlur=mm(1.5);T(c,'50.00',24.5,20.5);c.restore();
  ['Hz','A','RUN','PU','EXT'].forEach((t,i)=>{F(c,1.4,800,'#e5e7eb','left');T(c,t,44.5,14.5+i*2.6);led(c,49.5+ (t.length>2?3:0),14.5+i*2.6,'#22c55e',i==0||i==2||i==4,.5)});
  c.beginPath();c.arc(mm(w/2),mm(36),mm(7),0,7);const kg=c.createRadialGradient(mm(w/2-2),mm(34),mm(1),mm(w/2),mm(36),mm(7));kg.addColorStop(0,'#6b7280');kg.addColorStop(1,'#16171a');c.fillStyle=kg;c.fill();F(c,1.6,800,'#e5e7eb');T(c,'M',w/2,36);
  const btn=(x,y,t,col)=>{R(c,x,y,13,6.5,1.2,'#3a3e44','#55595f',2);F(c,t.length>4?1.6:2,900,col);T(c,t,x+6.5,y+3.3)};btn(6,45,'MODE','#f8fafc');btn(w-19,45,'SET','#f8fafc');btn(6,28,'PU/EXT','#f8fafc');btn(w-19,28,'RUN','#22c55e');F(c,1.6,800,'#ef4444');R(c,w/2-7,45,14,6.5,1.2,'#3a3e44','#55595f',2);T(c,'STOP',w/2,47.2);c.fillText('RESET',mm(w/2),mm(49.6));
  F(c,2.4,900,'#3a3d42');T(c,'MITSUBISHI',w/2,66);F(c,1.8,700,'#55595e');T(c,'FR-E820-0.75K',w/2,71);for(let i=0;i<9;i++){c.fillStyle='rgba(0,0,0,.18)';c.fillRect(mm(10),mm(82+i*4.4),mm(w-20),mm(1.4))}};
 DV24.mrj5=(c,W,H)=>{body(c,W,H,'#1b1c1f');const w=W/K;F(c,2.2,900,'#fff','left');T(c,'MR-J5',3,5);R(c,3,9,w-6,9,.6,'#0c0303');c.save();c.font=`700 ${mm(6)}px "Courier New",monospace`;c.fillStyle='#ff3b30';c.textAlign='center';c.textBaseline='middle';c.shadowColor='#ff3b30';c.shadowBlur=mm(1.2);T(c,'r 0',w/2,13.6);c.restore();
  ['MODE','▲','▼','SET'].forEach((t,i)=>{R(c,3+i*8.6,20,7.6,4.6,.6,'#34373c');F(c,1.4,800,'#e5e7eb');T(c,t,6.8+i*8.6,22.3)});
  [['CN5 USB',30,8],['CN3',42,10],['CN1',58,30],['CN2',94,12],['CN4',112,8]].forEach(([t,y,h])=>{R(c,6,y,w-12,h,.6,'#0d0e10','#5b6068',2);F(c,1.4,800,'#cbd5e1','left');T(c,t,7,y-1.4)});
  R(c,3,128,w-6,36,.8,'#26282c');F(c,1.4,800,'#e5e7eb');['L1','L2','L3','U','V','W'].forEach((t,i)=>{T(c,t,w/2-5,132+i*5.6);R(c,w/2-1,130.6+i*5.6,7,3,.4,'#4b5563')});led(c,w-5,166,'#ef4444',1,.7);F(c,1.2,800,'#e5e7eb','right');T(c,'CHARGE',w-7,166)};
 DV24.ac=(c,W,H)=>{body(c,W,H,'#f5f5f3');const w=W/K,h=H/K;F(c,2.6,700,'#9ca3af','right');for(let i=0;i<6;i++){c.fillStyle='rgba(0,0,0,.05)';c.fillRect(0,mm(h*.62+i*2.2),W,mm(.5))}led(c,w-14,h*.4,'#38bdf8',1,1.2);F(c,3,700,'#64748b');T(c,'24°C',w-30,h*.4)};
 DV24.laptop=(c,W,H,v)=>{c.fillStyle='#1e1f22';c.fillRect(0,0,W,H);const w=W/K,h=H/K;c.fillStyle='#f3f4f6';c.fillRect(mm(4),mm(4),mm(w-8),mm(h-8));c.fillStyle=v.bar||'#334155';c.fillRect(mm(4),mm(4),mm(w-8),mm(14));F(c,7,800,'#fff','left');T(c,v.title||'',8,11.2);
  c.fillStyle='#e5e7eb';c.fillRect(mm(4),mm(18),mm(48),mm(h-22));F(c,4.2,700,'#334155','left');(v.tree||['Project','Program','Devices','Parameters']).forEach((t,i)=>T(c,'▸ '+t,8,28+i*10));
  if(v.mode==='hmi'){screen(c,62,26,w-72,h-36,{title:'SCREEN 1'})}else{c.strokeStyle='#1f2937';c.lineWidth=mm(.7);const x0=60,x1=w-10;for(let r=0;r<4;r++){const y=32+r*28;if(v.net){F(c,3.2,700,'#475569','left');T(c,'Network '+(r+1),x0+2,y-15)}c.beginPath();c.moveTo(mm(x0),mm(y-10));c.lineTo(mm(x0),mm(y+14));c.moveTo(mm(x1),mm(y-10));c.lineTo(mm(x1),mm(y+14));c.moveTo(mm(x0),mm(y));c.lineTo(mm(x0+18),mm(y));c.moveTo(mm(x0+28),mm(y));c.lineTo(mm(x0+60),mm(y));c.moveTo(mm(x0+70),mm(y));c.lineTo(mm(x1-28),mm(y));c.moveTo(mm(x1-14),mm(y));c.lineTo(mm(x1),mm(y));c.stroke();
   [x0+18,x0+60].forEach((x,k)=>{c.beginPath();c.moveTo(mm(x),mm(y-5));c.lineTo(mm(x),mm(y+5));c.moveTo(mm(x+10),mm(y-5));c.lineTo(mm(x+10),mm(y+5));c.stroke();F(c,3.6,700,'#1d4ed8');T(c,v.io?v.io(r)[k]:['X'+r,'M'+(r+1)][k],x+5,y-9)});c.beginPath();c.arc(mm(x1-21),mm(y),mm(7),Math.PI*.7,Math.PI*1.3);c.stroke();c.beginPath();c.arc(mm(x1-21),mm(y),mm(7),-Math.PI*.3,Math.PI*.3);c.stroke();F(c,3.6,700,'#b91c1c');T(c,v.io?v.io(r)[2]:'Y'+r,x1-21,y-11)}}};
})();
/*EP24FACESE*/
