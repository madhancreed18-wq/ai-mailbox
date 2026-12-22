/* TIA Portal style screens (2D, Siemens look: teal title bar, grey panels, PN green line). */
window.TIA34={draw(x,W,H,v,t){const m=v.mode;
 const rr=(X,Y,w,h,c,r)=>{x.fillStyle=c;x.beginPath();x.roundRect(X,Y,w,h,r||0);x.fill()};const tx=(s,X,Y,f,c,al)=>{x.font=f;x.fillStyle=c;x.textAlign=al||'left';x.textBaseline='middle';x.fillText(s,X,Y)};
 const hl=(X,Y,w,h)=>{x.strokeStyle='#f59e0b';x.lineWidth=6;x.beginPath();x.roundRect(X,Y,w,h,8);x.stroke()};
 // frame
 rr(0,0,W,H,'#e9edf1');rr(0,0,W,56,'#00646e');tx('Project  Packing_Line',24,28,'bold 26px Arial','#fff');tx('Totally Integrated Automation PORTAL',W-24,28,'bold 24px Arial','#d6f3f2','right');
 rr(0,56,W,44,'#f4f6f8');['Project','Edit','View','Insert','Online','Options','Tools'].forEach((s,i)=>tx(s,24+i*120,78,'22px Arial','#334155'));
 if(v.online){rr(900,62,190,32,'#f59e0b',6);tx('Go online ●',995,78,'bold 20px Arial','#111','center')}
 // project tree
 rr(0,100,360,H-100,'#f8fafc');x.fillStyle='#cbd5e1';x.fillRect(360,100,2,H-100);tx('Project tree',20,128,'bold 22px Arial','#0f172a');
 const tree=[['▾ Packing_Line',0],['▾ PLC_1 [CPU 1516-3 PN/DP]',1],['Device configuration',2],['Online & diagnostics',2],['▸ Program blocks',2],['▸ PLC tags',2],['▾ Distributed I/O',1],['conveyor-io-1',2],['packing-drive',2]];
 tree.forEach(([s,d],i)=>{const sel=(m==='tags'&&s.includes('PLC tags'))||(m!=='tags'&&s==='conveyor-io-1');if(sel)rr(8,150+i*40,344,36,'#cfe8ea',4);tx(s,20+d*22,168+i*40,'21px Arial','#1e293b');
  if(s==='conveyor-io-1'&&v.red){x.fillStyle='#dc2626';x.beginPath();x.arc(335,168+i*40,10,0,7);x.fill()}});
 const X0=380,Y0=110,CW=W-X0-20;
 if(m==='device'||m==='diag'||m==='assign'||m==='gsd'){
  rr(X0,Y0,CW,560,'#ffffff');tx('Network view',X0+20,Y0+28,'bold 22px Arial','#0f172a');x.fillStyle='#e2e8f0';x.fillRect(X0,Y0+50,CW,2);
  const box=(X,Y,t1,t2,red,sel)=>{rr(X,Y,300,150,'#d7e3ea',6);rr(X,Y,300,46,red?'#dc2626':'#00646e',6);tx(t1,X+14,Y+24,'bold 22px Arial','#fff');tx(t2,X+14,Y+80,'20px Arial','#0f172a');rr(X+14,Y+100,90,30,'#16a34a',4);tx('PN',X+59,Y+116,'bold 18px Arial','#fff','center');if(sel)hl(X-6,Y-6,312,162)};
  box(X0+80,Y0+120,'PLC_1','CPU 1516-3 PN/DP',false,false);box(X0+560,Y0+120,'conveyor-io-1','IM 155-6 PN ST',v.red,v.sel==='io');box(X0+1040,Y0+120,'packing-drive','PN drive',false,false);
  x.strokeStyle='#16a34a';x.lineWidth=7;x.beginPath();x.moveTo(X0+150,Y0+300);x.lineTo(X0+150,Y0+360);x.lineTo(X0+1110,Y0+360);x.lineTo(X0+1110,Y0+300);x.moveTo(X0+630,Y0+300);x.lineTo(X0+630,Y0+360);x.stroke();tx('PN/IE_1',X0+880,Y0+390,'bold 20px Arial','#16a34a');
  if(v.gsdNew){box(X0+1040,Y0+400,'new-drive','Brand X PN drive',false,true)}
  // properties
  const PY=Y0+580;rr(X0,PY,CW,H-PY-20,'#ffffff');tx('conveyor-io-1 [IM 155-6 PN ST]  ·  Properties',X0+20,PY+28,'bold 22px Arial','#0f172a');x.fillStyle='#e2e8f0';x.fillRect(X0,PY+50,CW,2);
  const rows=[['PROFINET device name',v.name==null?'conveyor-io-1':v.name,'name'],['IP address','192.168.0.20','ip'],['Modules','Slot 1: DI 16x24VDC  ·  Slot 2: DI 16x24VDC  ·  Slot 3: DQ 16x24VDC','mod'],['Update time','2 ms','upd']];
  rows.forEach(([a,b,k],i)=>{const Y=PY+90+i*64;tx(a,X0+30,Y,'22px Arial','#475569');rr(X0+380,Y-22,820,44,'#f1f5f9',4);tx(b,X0+396,Y,'bold 24px Arial','#0f172a');if(v.hl===k)hl(X0+374,Y-28,832,56)})}
 if(m==='assign'){rr(0,0,W,H,'rgba(15,23,42,.35)');const X=560,Y=230;rr(X,Y,800,520,'#f8fafc',10);rr(X,Y,800,56,'#00646e',10);tx('Assign PROFINET device name',X+24,Y+28,'bold 24px Arial','#fff');
  tx('Configured PROFINET device',X+30,Y+96,'bold 22px Arial','#0f172a');tx('PROFINET device name:',X+30,Y+146,'22px Arial','#475569');rr(X+330,Y+124,430,44,'#fff',4);tx('conveyor-io-1',X+344,Y+146,'bold 22px Arial','#0f172a');
  tx('Accessible devices in the network:',X+30,Y+210,'bold 22px Arial','#0f172a');rr(X+30,Y+232,740,40,'#e2e8f0');['IP address','MAC address','Device','PROFINET name'].forEach((s,i)=>tx(s,X+44+i*185,Y+252,'bold 19px Arial','#334155'));
  const done=v.assigned;rr(X+30,Y+276,740,44,done?'#dcfce7':'#fef3c7');['192.168.0.20','28-63-36-5A-1B-04','IM 155-6 PN',done?'conveyor-io-1':'(empty)'].forEach((s,i)=>tx(s,X+44+i*185,Y+298,(i==3?'bold ':'')+'19px Arial',i==3&&!done?'#b45309':'#0f172a'));
  rr(X+540,Y+440,230,50,done?'#94a3b8':'#00646e',6);tx('Assign name',X+655,Y+465,'bold 22px Arial','#fff','center');if(!done&&v.click)hl(X+534,Y+434,242,62);
  if(done){tx('✔ Name assigned',X+30,Y+465,'bold 24px Arial','#15803d')}}
 if(m==='diag'&&v.buffer){const Y=H-330;rr(X0,Y,CW,310,'#ffffff');tx('Diagnostic buffer',X0+20,Y+28,'bold 22px Arial','#0f172a');x.fillStyle='#e2e8f0';x.fillRect(X0,Y+50,CW,2);
  [['1','21:47:12.380','conveyor-io-1 · Slot 2 · Channel 5: Wire break',true],['2','21:31:05.114','Operating mode RUN',false]].forEach(([n,ti,ev,red],i)=>{const YY=Y+90+i*56;rr(X0+10,YY-24,CW-20,48,red?'#fee2e2':'#f8fafc',4);tx(n,X0+30,YY,'20px Arial','#334155');tx(ti,X0+90,YY,'20px Arial','#334155');tx(ev,X0+300,YY,(red?'bold ':'')+'22px Arial',red?'#b91c1c':'#0f172a')});
  if(v.hl==='buf')hl(X0+4,Y+60,CW-8,60)}
 if(m==='gsd'&&v.dialog){rr(0,0,W,H,'rgba(15,23,42,.3)');const X=520,Y=200;rr(X,Y,880,500,'#f8fafc',10);rr(X,Y,880,56,'#00646e',10);tx('Manage general station description files',X+24,Y+28,'bold 24px Arial','#fff');
  tx('Source path:  D:\\GSD\\',X+30,Y+100,'22px Arial','#334155');rr(X+30,Y+130,820,40,'#e2e8f0');['File','Version','Language','Status'].forEach((s,i)=>tx(s,X+44+[0,430,560,690][i],Y+150,'bold 19px Arial','#334155'));
  rr(X+30,Y+174,820,44,'#dbeafe');['GSDML-V2.43-BrandX-PNdrive.xml','V2.43','English',v.installed?'Installed ✔':'Not installed'].forEach((s,i)=>tx(s,X+44+[0,430,560,690][i],Y+196,'19px Arial',i==3&&v.installed?'#15803d':'#0f172a'));
  rr(X+640,Y+420,210,50,'#00646e',6);tx('Install',X+745,Y+445,'bold 22px Arial','#fff','center');if(!v.installed)hl(X+634,Y+414,222,62)}
 if(m==='gsd'&&v.catalog){const X=W-430,Y=110;rr(X,Y,410,560,'#ffffff');tx('Hardware catalog',X+16,Y+28,'bold 22px Arial','#0f172a');['▾ Other field devices','  ▾ PROFINET IO','    ▾ Drives','      ▾ Brand X','         PN drive'].forEach((s,i)=>{if(i==4)rr(X+8,Y+70+i*44,394,40,'#cfe8ea',4);tx(s,X+16,Y+90+i*44,'21px Arial','#1e293b')})}
 if(m==='tags'){rr(X0,Y0,CW,H-Y0-20,'#ffffff');tx('PLC tags  ·  Default tag table',X0+20,Y0+28,'bold 22px Arial','#0f172a');rr(X0,Y0+56,CW,48,'#e2e8f0');['Name','Data type','Address','Comment'].forEach((s,i)=>tx(s,X0+30+[0,420,700,960][i],Y0+80,'bold 21px Arial','#334155'));
  [['Sensor_packet','Bool','%I0.0','Photo sensor on conveyor'],['Cylinder_push','Bool','%Q0.0','Push cylinder valve'],['Drive_speed_setpoint','Word','%QW256','packing-drive speed'],['Drive_actual_speed','Word','%IW256','packing-drive feedback']].forEach((r,i)=>{const Y=Y0+140+i*60;const h=(v.hl==='i00'&&i==0)||(v.hl==='qw'&&i==2);rr(X0+10,Y-26,CW-20,52,h?'#fef3c7':(i%2?'#f8fafc':'#fff'),4);r.forEach((s,j)=>tx(s,X0+30+[0,420,700,960][j],Y,(j==2?'bold ':'')+'23px Arial','#0f172a'))})}
}};
