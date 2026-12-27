/* Studio 5000 Logix Designer style screens (2D). Allen-Bradley address format: IO_Adapter_1:I.Data */
window.TIA34={draw(x,W,H,v,t){const m=v.mode;
 const rr=(X,Y,w,h,c,r)=>{x.fillStyle=c;x.beginPath();x.roundRect(X,Y,w,h,r||0);x.fill()};const tx=(s,X,Y,f,c,al)=>{x.font=f;x.fillStyle=c;x.textAlign=al||'left';x.textBaseline='middle';x.fillText(s,X,Y)};
 const hl=(X,Y,w,h)=>{x.strokeStyle='#f59e0b';x.lineWidth=6;x.beginPath();x.roundRect(X,Y,w,h,8);x.stroke()};
 const tri=(X,Y,s)=>{x.fillStyle='#facc15';x.beginPath();x.moveTo(X,Y-s);x.lineTo(X+s,Y+s*.8);x.lineTo(X-s,Y+s*.8);x.closePath();x.fill();x.strokeStyle='#713f12';x.lineWidth=2;x.stroke();tx('!',X,Y+s*.2,'bold '+Math.round(s*1.1)+'px Arial','#713f12','center')};
 rr(0,0,W,H,'#e5e7eb');rr(0,0,W,54,'#3f3f46');tx('Logix Designer - Packaging_Line',24,27,'bold 26px Arial','#fff');tx('Studio 5000',W-24,27,'bold 24px Arial','#e4e4e7','right');
 rr(0,54,W,42,'#f4f4f5');['File','Edit','View','Search','Logic','Communications','Tools','Window','Help'].forEach((s,i)=>tx(s,24+i*130,75,'22px Arial','#27272a'));
 rr(0,96,W,52,'#fafafa');tx(v.fault?'Run Mode  ·  I/O Not Responding':'Run Mode  ·  I/O OK',30,122,'bold 22px Arial',v.fault?'#b91c1c':'#15803d');rr(W-260,106,220,32,v.fault?'#dc2626':'#16a34a',6);tx(v.fault?'I/O fault':'Online',W-150,122,'bold 20px Arial','#fff','center');
 /* controller organizer */
 rr(0,148,430,H-148,'#ffffff');x.fillStyle='#d4d4d8';x.fillRect(430,148,2,H-148);tx('Controller Organizer',20,176,'bold 22px Arial','#18181b');
 const tree=[['▾ Controller Packaging_Line',0],['▸ Tasks',1],['▸ Data Types',1],['▾ I/O Configuration',1],['▾ Ethernet',2],['PLC_1  192.168.1.10',3],['IO_Adapter_1  192.168.1.20',3],['IO_Adapter_2  192.168.1.21',3],['IO_Adapter_3  192.168.1.22',3],['Drive_1  192.168.1.31',3],['Drive_2  192.168.1.32',3]];
 tree.forEach(([s,d],i)=>{const y=210+i*40;const sel=s.startsWith('IO_Adapter_1')&&m!=='eds';if(sel)rr(8,y-18,414,36,'#dbeafe',4);tx(s,20+d*24,y,'20px Arial','#27272a');if(s.startsWith('IO_Adapter_1')&&v.fault)tri(400,y,13)});
 const X0=450,Y0=165,CW=W-X0-20;
 /* tag monitor strip (always) */
 rr(X0,H-210,CW,190,'#ffffff');tx('Monitor Tags',X0+20,H-188,'bold 22px Arial','#18181b');
 [['IO_Adapter_1:I.Data[0].3','Carton_Sensor',v.fault?'?':'1'],['IO_Adapter_1:O.Data[0].1','Sealer_Run',v.fault?'?':'1'],['Drive_1:I.OutputFrequency','',v.fault?'':'30.00']].forEach(([a,b,c],i)=>{const y=H-148+i*42;tx(a,X0+20,y,'bold 21px Consolas, monospace','#1d4ed8');tx(b,X0+540,y,'20px Arial','#3f3f46');tx(c,X0+860,y,'bold 21px Consolas, monospace',v.fault?'#b91c1c':'#15803d')});
 const PH=H-210-Y0-20;
 if(m==='eds'){rr(X0,Y0,CW,PH,'#f4f4f5');rr(X0+260,Y0+60,900,460,'#ffffff',10);rr(X0+260,Y0+60,900,52,'#3f3f46',10);tx('EDS Wizard – Register an EDS file',X0+290,Y0+86,'bold 22px Arial','#fff');
  tx('Named:',X0+300,Y0+160,'22px Arial','#27272a');rr(X0+420,Y0+140,600,42,'#f4f4f5',4);tx('IO_Adapter_1734.eds',X0+436,Y0+161,'bold 22px Consolas, monospace','#1d4ed8');if(v.sel==='file')hl(X0+414,Y0+134,612,54);
  [['Inputs','8 bytes'],['Outputs','4 bytes'],['Parameters','RPI, comm format, fault mode']].forEach(([a,b],i)=>{tx(a,X0+300,Y0+240+i*56,'bold 22px Arial','#27272a');tx(b,X0+520,Y0+240+i*56,'22px Arial','#3f3f46')});
  const k=v.prog==null?1:v.prog;rr(X0+300,Y0+420,780,26,'#e4e4e7',13);rr(X0+300,Y0+420,780*k,26,'#16a34a',13);tx(k>=1?'Registered ✔':'Registering…',X0+690,Y0+475,'bold 22px Arial',k>=1?'#15803d':'#3f3f46','center')}
 else if(m==='rpi'||m==='outcfg'){rr(X0,Y0,CW,PH,'#f4f4f5');rr(X0+140,Y0+30,1160,PH-60,'#ffffff',10);rr(X0+140,Y0+30,1160,52,'#3f3f46',10);tx('Module Properties: IO_Adapter_1 (1734-AENT)',X0+170,Y0+56,'bold 22px Arial','#fff');
  const tabs=['General','Connection','Module Info','Configuration','Internet Protocol'];tabs.forEach((s,i)=>{const on=(m==='rpi'&&s==='Connection')||(m==='outcfg'&&s==='Configuration');rr(X0+160+i*220,Y0+92,210,40,on?'#ffffff':'#e4e4e7',4);tx(s,X0+265+i*220,Y0+112,on?'bold 20px Arial':'20px Arial','#27272a','center')});
  if(m==='rpi'){tx('Requested Packet Interval (RPI):',X0+200,Y0+190,'bold 24px Arial','#27272a');rr(X0+620,Y0+168,160,46,'#f4f4f5',4);tx('10.0',X0+700,Y0+191,'bold 26px Consolas, monospace','#1d4ed8','center');tx('ms  (1.0 – 750.0)',X0+800,Y0+191,'22px Arial','#3f3f46');if(v.sel==='rpi')hl(X0+612,Y0+160,176,62);
   tx('Connection over EtherNet/IP:',X0+200,Y0+270,'bold 24px Arial','#27272a');rr(X0+620,Y0+248,260,46,'#f4f4f5',4);tx((v.unicast?'Unicast':'Multicast')+'  ▾',X0+750,Y0+271,'bold 24px Arial',v.unicast?'#15803d':'#7c3aed','center');if(v.sel==='conn')hl(X0+612,Y0+240,276,62);
   tx('☐ Inhibit Module',X0+200,Y0+350,'22px Arial','#27272a');tx('☑ Major Fault On Controller If Connection Fails',X0+200,Y0+396,'22px Arial','#27272a');
   if(v.fault){rr(X0+200,Y0+440,1060,52,'#fee2e2',6);tx('Module Fault (Code 16#0203) Connection Request Error: Connection timed out.',X0+220,Y0+466,'bold 22px Arial','#b91c1c')}}
  else{tx('Output state on communication fault:',X0+200,Y0+190,'bold 24px Arial','#27272a');[['Off','outputs go to 0'],['Hold last state','outputs keep last value']].forEach(([a,b],i)=>{const on=i===(v.hold?1:0);x.beginPath();x.arc(X0+220,Y0+260+i*60,13,0,7);x.lineWidth=3;x.strokeStyle='#3f3f46';x.stroke();if(on){x.fillStyle='#2563eb';x.beginPath();x.arc(X0+220,Y0+260+i*60,7,0,7);x.fill()}tx(a,X0+250,Y0+260+i*60,'bold 22px Arial','#27272a');tx(b,X0+520,Y0+260+i*60,'22px Arial','#52525b')});if(v.sel==='mode')hl(X0+196,Y0+234,700,112)}}
 else{rr(X0,Y0,CW,PH,'#ffffff');tx('I/O Configuration  ·  Ethernet',X0+20,Y0+28,'bold 22px Arial','#18181b');
  const box=(X,Y,a,b,f)=>{rr(X,Y,290,120,'#f4f4f5',8);rr(X,Y,290,40,f?'#b91c1c':'#3f3f46',8);tx(a,X+14,Y+20,'bold 20px Arial','#fff');tx(b,X+14,Y+78,'20px Consolas, monospace','#27272a');if(f)tri(X+262,Y+80,18)};
  box(X0+60,Y0+80,'PLC_1','192.168.1.10',false);box(X0+440,Y0+80,'IO_Adapter_1','192.168.1.20',v.fault);box(X0+820,Y0+80,'IO_Adapter_2','192.168.1.21',false);box(X0+440,Y0+260,'Drive_1','192.168.1.31',false);box(X0+820,Y0+260,'Drive_2','192.168.1.32',false);
  if(v.sel==='io1')hl(X0+432,Y0+72,306,136)}
}};
