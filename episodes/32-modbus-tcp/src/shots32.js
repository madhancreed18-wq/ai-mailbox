/* EP32 Modbus TCP shots. Times = edited narration (ep32-edit.wav, recording-ep32/sentences-edit.txt). The 6 s channel intro is inserted at 134.7 in assembly.
   Camera keys: KL(t, location, [[pos],[target]], fov, moveDur) in location-local coordinates; moveDur .001 = cut. */
window.SHOTS32=function(wp){const O=SHOTS31(wp);const off=LOC31.off;
 const KL=(t,loc,v,f,d)=>{const a=off(loc,v[0]),b=off(loc,v[1]);return[t,...a,...b,f||32,d||1.4]};const C=.001;
 const Y='#facc15',G='#22c55e',B='#38bdf8',Rd='#ef4444',Pu='#a78bfa',Gy='#94a3b8',W='#ffffff';
 const base=Object.assign({},O.s16,{door:[[0,1]],callouts:[],packets:[],glow:[],state:[[0,{}]],bytes:[[0,{mode:'off'}]],drawers:[[0,null]],train:[],spark:[[0,null]],chars:[],mess:[[0,0]],drift:0});
 const seg=(t0,t1,o)=>Object.assign({},base,{t0,t1},o);
 // ---- camera presets ----
 const R_WIDE=[[2.3,1.75,1.9],[-.2,1.1,-.9]],R_DESK=[[0,1.25,.38],[-.1,1.12,-.88]],R_TILE=[[-.38,1.09,-.56],[-.385,1.09,-.88]],R_LAP=[[.93,1.08,-.43],[1.05,.97,-.82]],
  R_CAB=[[-1.82,1.52,-1.2],[-2.08,1.45,-1.78]],R_SCRR=[[.21,1.15,-.36],[.21,1.15,-.88]];
 const N_WIDE=[[0,1.2,.62],[-.02,.8,-.1]],N_TOP=[[0,1.45,.28],[0,.75,-.1]],N_SW=[[.06,.87,.24],[0,.83,-.01]],N_MET=[[.04,.87,.0],[.22,.8,-.3]],N_METF=[[.4,.87,-.58],[.22,.8,-.3]],
  N_LAP=[[-.24,1.02,.55],[-.44,.86,.1]],N_FW=[[.2,.95,.28],[.14,.8,-.16]],N_IP=[[-.06,1.08,.55],[-.06,.86,-.12]],N_IPM=[[.06,1.0,.22],[.2,.86,-.26]],N_IP2=[[.35,1.02,.5],[.3,.84,-.12]],N_GW=[[.3,.9,.36],[.4,.84,.04]];
 const C_WIDE=[[-.02,.028,.085],[0,.006,.0]],C_ROW=[[0,.02,.2],[0,.016,.018]],C_ROWC=[[0,.019,.16],[.005,.016,.018]];
 const G_WIDE=[[.05,1.08,.78],[.05,1.0,0]],G_GW=[[-.15,1.05,.3],[-.22,1.0,.04]],G_LINE=[[.12,.99,.5],[.1,.97,.03]];
 // ---- network packets: route through the switch (cable u=0 at the switch) ----
 const pk=(t0,from,to,lab,col,bounce,dur)=>[t0,[[from,-1],[to,1]],dur||1.3,lab||'',col||B,!!bounce];
 const loopPk=(a,b,pairs,step)=>{const o=[];let k=0;for(let t=a;t<b;t+=step){const p=pairs[k++%pairs.length];o.push(pk(t,p[0],p[1],p[2]||'',p[3]||B))}return o};
 const ip=(last,third,ok)=>[[['192.168.',W],[third==null?'1':String(third),third!=null&&third!==1?Rd:W],['.'+last,W]],ok===false?Rd:'#38bdf8'];
 const ipG=(last)=>[[['192.168.1',G],['.'+last,W]],G];
 const role=(r,c)=>[[[r,c]],c];
 const PING=n=>({lines:[['C:\\> ping 192.168.1.50','#e5e7eb'],...Array.from({length:n},()=>['Reply from 192.168.1.50: bytes=32 time<1ms TTL=64','#4ade80'])]});
 const S={};
 /* s0 hook + RTU recap */
 S.s0=seg(0,34.8,{
  cam:[KL(0,'room',R_WIDE,40),KL(2.2,'room',R_TILE,30,1.6),KL(6.6,'room',R_LAP,34,C),KL(9.6,'net',N_GW,30,C),KL(11.6,'net',N_SW,30,C),KL(13.4,'room',R_TILE,30,C),KL(15.7,'room',R_DESK,38,2.5),
   KL(21.6,'gw',G_LINE,36,C),KL(31.2,'cable',C_WIDE,34,C)],
  rm:[[0,{scr:{bad:4}}],[6.8,{scr:{bad:4},lap:{lines:[['C:\\> ping 192.168.1.50','#e5e7eb']]}}],[7.5,{scr:{bad:4},lap:PING(1)}],[8.1,{scr:{bad:4},lap:PING(2)}],[8.7,{scr:{bad:4},lap:PING(3)}],[9.3,{scr:{bad:4},lap:PING(4)}]],
  nt:[[9.6,{lab:{gw:[[['192.168.1.50',W]],G]}}],[11.6,{busy:1}]],
  gwf:[[21.6,{lab:{ids:[[['ID 1',W]],[['ID 2',W]],[['ID 5',W]]]},fr:{t0:19.8,uid:1,target:0}}]],
  cb:[[31.2,{flow:1}]],
  cap:[[9.8,13.3,'Cable ✔',G],[10.9,13.3,'IP address ✔',G],[11.9,13.3,'Switch light ✔',G],[13.6,21.4,'Ping ✔   Modbus ✖',Rd],[25.9,31.1,'Modbus RTU = 2-wire RS-485',Y],[27.5,31.1,'Slave ID · FC · Register · CRC',Gy],[31.4,34.7,'Same Modbus → Ethernet cable',B]]});
 /* s1 why TCP + star wiring */
 const BUSY=loopPk(55.2,66.6,[['lap','met','',B],['plc','met','',G],['lap','gw','',Pu],['met','lap','',G],['gw','plc','',Y],['lap','plc','',B]],.35);
 const AFTER=loopPk(73.8,87,[['lap','met','',B],['gw','lap','',Pu],['met','lap','',G]],.55);
 S.s1=seg(34.8,87.1,{
  cam:[KL(34.8,'gw',G_LINE,36),KL(39,'gw',G_WIDE,38,3),KL(45,'room',R_WIDE,40,C),KL(47.6,'room',R_CAB,36,2.2),KL(51.2,'gw',G_GW,32,C),KL(55.1,'net',N_WIDE,40,C),KL(66.8,'net',N_TOP,45,2),KL(77.5,'net',N_SW,30,C),KL(84.8,'net',N_WIDE,40,1.6)],
  gwf:[[34.8,{lab:{ids:[[['ID 1',W]],[['ID 2',W]],[['ID 5',W]]]},fr:{t0:36.0,uid:1,target:0}}],[45,{}],[51.2,{lab:{ids:[[['ID 1',W]],[['ID 2',W]],[['ID 5',W]]]},tags:[[[-.62,1.42,.12],'SCADA ⏳',Rd],[[-.5,1.36,.12],'PLC ⏳',Rd],[[-.38,1.3,.12],'HMI ⏳',Rd]]}]],
  netpk:[...BUSY,...AFTER],nt:[[55.1,{busy:1}],[73.9,{busy:1,cut:'plc'}]],
  cap:[[38.3,44.8,'RS-485: one device talks at a time',Y],[42.1,44.8,'19 200 baud',Gy],[51.4,55,'Everyone in one queue ✖',Rd],[60,66.7,'MODBUS TCP',Pu],[62.1,66.7,'100 Mbit/s · many devices at once',B],
   [69.8,73.8,'Every device → own cable → switch',Y],[73,77.4,'STAR wiring',Pu],[74,77.4,'One cable cut → others keep working',G],[77.7,84.8,'Link LED off → cable / connector',Rd],[85,87,'Check the light before the software',Y]]});
 /* s2 IP + subnet */
 const L3={lap:ip(10),plc:ip(20),met:ip(30)};
 S.s2=seg(87.1,134.7,{
  cam:[KL(87.1,'net',N_IP,40),KL(114.4,'net',N_IPM,34,1.4),KL(121.7,'net',N_WIDE,40,1.4),KL(128.5,'net',N_IP2,36,1.4)],
  nt:[[87.1,{}],[93.8,{lab:{lap:ip(10)}}],[97.2,{lab:{lap:ip(10),plc:ip(20)}}],[100.4,{lab:L3}],[108.9,{lab:{lap:ipG(10),plc:ipG(20),met:ipG(30)}}],
   [114.5,{lab:{lap:ipG(10),plc:ipG(20),met:ip(30,0,false)}}],[128.6,{lab:{lap:ip(10),plc:ip(20),met:[...ip(30),1],gw:[...ip(30),1]}}],[132.5,{lab:{lap:ip(10),plc:ip(20),met:ip(30),gw:ip(31)}}]],
  netpk:[pk(121.9,'lap','met','Modbus?',B,true,1.8),pk(124.2,'lap','met','',B,true,1.8)],
  cap:[[87.3,90.4,'RTU → Slave ID',Gy],[90.6,93.7,'Ethernet → IP address',B],[104,114.4,'Subnet mask 255.255.255.0',B],[109,114.4,'First 3 numbers same = same network',G],
   [119.4,127.7,'192.168.0.30 → different network ✖',Rd],[128.7,132.4,'Same IP on 2 devices → drop-outs',Rd],[132.6,134.6,'Every IP unique',G]]});
 /* s3 client/server, connection limit, port 502, firewall */
 S.s3=seg(134.7,200.6,{
  cam:[KL(134.7,'net',N_WIDE,40),KL(145,'net',N_IP,40,1.4),KL(160.5,'net',N_MET,32,1.4),KL(168.4,'net',N_WIDE,40,1.4),KL(176.4,'net',N_MET,32,1.4),KL(189.1,'net',N_FW,34,C)],
  nt:[[134.7,{}],[138.5,{lab:{lap:role('CLIENT',B)}}],[140,{lab:{lap:role('CLIENT',B),met:role('SERVER',G)}}],[146.8,{lab:{plc:role('CLIENT',B),met:role('SERVER',G)}}],[149.1,{lab:{plc:role('SERVER',G),lap:role('CLIENT',B)}}],
   [154.2,{lab:{lap:role('CLIENT',B),plc:role('CLIENT',B),met:role('SERVER',G)}}],[160.7,{lab:{met:role('SERVER',G)},slots:2}],[163.9,{lab:{met:role('SERVER',G)},slots:3}],[166.1,{lab:{met:role('SERVER',G),gw:role('4th client',Rd)},slots:3,deny:1}],
   [168.5,{}],[170.9,{lab:{lap:ip(10),met:[[['192.168.1.30',W],[' : 502',Y]],Y]}}],[189.1,{fw:1,lab:{fw:[[['FIREWALL',W]],Rd]}}],[192.9,{fw:1,fwBlock:1,lab:{fw:[[['FIREWALL',W],[' ✖ 502',Rd]],Rd]}}]],
  netpk:[pk(140.3,'lap','met','Request',B),pk(141.8,'met','lap','Response',G),pk(147,'plc','met','Request',B),pk(148.3,'met','plc','Response',G),pk(149.3,'lap','plc','Request',B),pk(150.6,'plc','lap','Response',G),
   pk(154.5,'lap','met','',B),pk(154.8,'plc','met','',B),pk(157.8,'lap','met','',B),pk(158.1,'plc','met','',B),pk(166.3,'gw','met','Connect?',Rd,true,1.8),
   pk(171.5,'lap','met','→ :502',Y,false,1.6),pk(186.3,'lap','met',':502',Y,false,1.6),
   [189.6,[['lap',-1],['fwA',1],['fwB',1]],2.0,'ping',G,false],[192.4,[['lap',-1],['fwA',1]],2.0,':502',Y,true],[195.1,[['lap',-1],['fwA',1],['fwB',1]],2.0,'ping',G,false],[197.5,[['lap',-1],['fwA',1]],2.0,':502',Y,true]],
  cap:[[134.9,138.3,'Modbus TCP: no master / slave',Gy],[138.6,141.9,'Asks = CLIENT',B],[140.1,144.9,'Replies = SERVER',G],[145.3,152.1,'PLC = client and server',Y],[152.4,154.1,'RTU: only one master',Gy],[154.3,160.5,'TCP: many clients → one server',G],
   [160.8,168.3,'Connection limit (e.g. 3)',Y],[166.2,168.3,'4th client → no reply',Rd],[171,176.4,'Client → server IP + port 502',Y],[178.7,183,'IP = building',B],[183.2,189,'Port = counter · Modbus = 502',Y],[189.3,194.7,'Firewall blocks 502 → ping ✔ Modbus ✖',Rd],[194.9,200.5,'Ping only proves the road',Y]]});
 /* s4 the frame (inside the cable) */
 const RTU=['01','03','00','00','00','01','84','0A'],RTC=['#2563eb','#16a34a','#ea580c','#ea580c','#9333ea','#9333ea','#dc2626','#dc2626'];
 const TCP=['00','01','00','00','00','06','01','03','00','00','00','01'],TCC=['#0f766e','#0f766e','#64748b','#64748b','#7c3aed','#7c3aed','#2563eb','#16a34a','#ea580c','#ea580c','#9333ea','#9333ea'];
 const SPT=[2,4,6,7,8,10],SPR=[1,2,4,6];
 const bx=(n,i,sp)=>(i-(n-1)/2)*.0105+sp.filter(q=>i>=q).length*.004-sp.length*.002;const tx=(i,j)=>(bx(12,i,SPT)+bx(12,j,SPT))/2;const rxp=(i,j)=>(bx(8,i,SPR)+bx(8,j,SPR))/2;
 const TT=[[tx(0,1),.026,'Transaction 1','#2dd4bf']],TP=[[tx(2,3),.034,'Protocol 0',Gy]],TL=[[tx(4,5),.026,'Length 6','#c4b5fd']],TU=[[tx(6,6),.042,'Unit ID 1','#60a5fa']],
  TF=[[tx(7,7),.026,'FC 03',G]],TA=[[tx(8,9),.034,'Address 0','#fb923c']],TC=[[tx(10,11),.026,'Count 1','#c084fc']];
 const row=(o)=>Object.assign({mode:'row',labs:TCP,cols:TCC,split:SPT},o);
 S.s4=seg(200.6,299.6,{
  cam:[KL(200.6,'cable',C_ROW,34),KL(218,'cable',C_ROWC,32,2),KL(226.5,'cable',C_ROW,34,1.4),KL(271.3,'cable',C_WIDE,34,C),KL(283.2,'cable',C_ROW,34,C),KL(288,'net',N_METF,30,C)],
  cb:[[200.6,{}],[203.3,{bytes:{mode:'row',labs:RTU,cols:RTC,split:SPR},tags:[[rxp(0,0),.027,'ID 1','#60a5fa'],[rxp(1,1),.034,'FC 03',G],[rxp(6,7),.027,'CRC',Rd]]}],
   [217.3,{bytes:{mode:'row',labs:RTU,cols:RTC,split:SPR,drop:[6,7],dropAt:217.5},tags:[[rxp(6,7),.027,'CRC ✖',Rd]]}],
   [220.4,{bytes:row({inFrom:220.5,inN:6})}],[222.5,{bytes:row({hl:[0,1,2,3,4,5,6]}),tags:[[tx(0,6),.034,'MBAP header · 7 bytes',Pu]]}],
   [226.7,{bytes:row({hl:[0,1]}),tags:TT}],[236.7,{bytes:row({hl:[2,3]}),tags:[...TT,...TP]}],[243.4,{bytes:row({hl:[4,5]}),tags:[...TT,...TP,...TL]}],[250.5,{bytes:row({hl:[6]}),tags:[...TT,...TP,...TL,...TU]}],
   [256,{bytes:row({hl:[7]}),tags:[...TT,...TP,...TL,...TU,...TF]}],[260.2,{bytes:row({hl:[8,9]}),tags:[...TT,...TP,...TL,...TU,...TF,...TA]}],[261.8,{bytes:row({}),tags:[...TT,...TP,...TL,...TU,...TF,...TA,...TC]}],
   [271.3,{flow:1,bytes:{mode:'ride',t0:271.4,labs:TCP,cols:TCC,x0:-.07,x1:.07}}],[283.2,{bytes:row({hl:[8,9]}),tags:TA}]],
  nt:[[288,{lcd:{v:'12500',u:'kWh  TOTAL'},lab:{met:[[['2 registers = 32 bit',W]],Y]}}]],
  cap:[[203.5,217.2,'Modbus RTU frame',Y],[217.5,220.3,'TCP: no CRC',Rd],[264.4,268.6,'CRC? Ethernet + TCP check errors',G],[268.8,271.2,'Lost packet → TCP sends again',G],
   [271.5,283.1,'FC 03 read · 04 input · 06 write · 16 write many',Y],[284.7,287.9,'Manual 40001 → message address 0',Y],[288.1,294.5,'32-bit value → 2 registers · word order',Y],[294.7,299.5,'Same checks as RTU',G]]});
 /* s5 gateway + unit ID */
 const IDS=[[['ID 1',W]],[['ID 2',W]],[['ID 5',W]]];
 S.s5=seg(299.6,353.9,{
  cam:[KL(299.6,'gw',G_WIDE,38),KL(311,'gw',G_GW,32,1.6),KL(323,'gw',G_WIDE,38,1.6),KL(332,'gw',[[-.08,1.03,.42],[-.1,.97,.04]],34,1.2),KL(336.4,'gw',G_WIDE,38,1.4)],
  gwf:[[299.6,{}],[301.8,{tags:[[[-.02,1.1,.08],'No Ethernet port',Rd],[[.28,1.1,.08],'No IP address',Rd]]}],[311.1,{}],[313.4,{hl:{eth:1}}],[314.9,{hl:{r485:1}}],
   [317.9,{lab:{gw:[[['192.168.1.50',W]],Pu]}}],[323.1,{lab:{gw:[[['192.168.1.50',W]],Pu],ids:IDS}}],[329.8,{lab:{gw:[[['192.168.1.50',W]],Pu],ids:IDS},hlm:2,fr:{t0:332.3,uid:5,target:2}}],
   [346.8,{lab:{gw:[[['Building: 192.168.1.50',W]],Pu],ids:[[['Flat 1',W]],[['Flat 2',W]],[['Flat 5',W]]]}}]],
  cap:[[301.9,310.9,'Old RS-485 meters → no Ethernet, no IP',Rd],[311.2,313.3,'MODBUS GATEWAY',Pu],[313.5,317.7,'Ethernet ⇄ RS-485',B],[323.2,329.7,'Behind it: slave ID 1, 2, 5',Y],[330,334.8,'Unit ID → which meter',Y],
   [335,342.8,'TCP → RTU: MBAP out, CRC in',G],[343,346.7,'Reply → back to TCP → SCADA',G],[348.8,353.8,'IP = apartment · Unit ID = flat number',Y]]});
 /* s6 reveal + 7 mistakes */
 S.s6=seg(353.9,422.8,{
  cam:[KL(353.9,'room',R_DESK,38),KL(356,'room',R_LAP,34,C),KL(360.2,'room',R_SCRR,32,C),KL(362.9,'gw',G_WIDE,38,C),KL(370.3,'room',R_SCRR,32,C),KL(372,'room',R_TILE,30,1.2),KL(374.2,'net',N_METF,30,C),
   KL(389.5,'net',N_SW,30,C),KL(394.4,'net',N_IPM,34,C),KL(398.1,'net',N_IP2,36,C),KL(401.7,'net',N_FW,34,C),KL(405.1,'gw',G_WIDE,38,C),KL(409.1,'net',N_MET,32,C),KL(411.9,'cable',C_ROW,34,C),KL(415.5,'room',R_CAB,36,C)],
  rm:[[353.9,{scr:{bad:4}}],[356,{scr:{bad:4},lap:PING(4)}],[360.2,{scr:{bad:4},scr2:{mode:'config',uid:1,ok:false}}],[370.3,{scr:{bad:4,ok:true},scr2:{mode:'config',uid:5,ok:true}}],[371.2,{scr:{bad:-1,ok:true},scr2:{mode:'config',uid:5,ok:true}}]],
  gwf:[[362.9,{lab:{gw:[[['192.168.1.50',W]],Pu],ids:IDS},hlm:2,fr:{t0:362.0,uid:1,target:-1,timeout:true}}],[405.1,{lab:{gw:[[['Unit ID 1 ✖',W]],Rd],ids:IDS},hlm:2}]],
  nt:[[374.2,{lcd:{mode:'set',on:true,port:502}}],[389.5,{cut:'plc'}],[394.4,{lab:{met:ip(30,0,false)}}],[398.1,{lab:{met:[...ip(30),1],gw:[...ip(30),1]}}],[401.7,{fw:1,fwBlock:1,lab:{fw:[[['FIREWALL',W],[' ✖ 502',Rd]],Rd]}}],
   [409.1,{lab:{met:role('SERVER',G)},slots:3,deny:1}]],
  netpk:[[401.9,[['lap',-1],['fwA',1]],1.7,':502',Y,true],pk(409.3,'gw','met','Connect?',Rd,true,1.7)],
  cb:[[411.9,{bytes:row({hl:[8,9]}),tags:TA}]],
  cap:[[356.2,360,'Ping gateway ✔ = building gate ✔',G],[360.4,362.8,'SCADA Unit ID = 1',Y],[363.1,370.2,'Meter slave ID = 5 → wrong flat',Rd],[370.5,374.1,'Unit ID 5 → value comes ✔',G],[378.5,385.6,'Direct Ethernet device: unit ID 1 / 255 / ignored (manual)',Y],
   [389.7,394.3,'1 · Switch link LED off',Rd],[394.6,398,'2 · Different subnet',Rd],[398.3,401.6,'3 · Same IP twice',Rd],[401.9,405,'4 · Firewall blocks 502',Rd],[405.3,409,'5 · Wrong unit ID behind gateway',Rd],[409.3,411.8,'6 · Connection limit',Rd],[412.1,415.4,'7 · Address offset / word order',Rd],[415.7,422.7,'Light → Network → Modbus',G]]});
 /* s7 summary */
 S.s7=seg(422.8,449.8,{rm:[[0,{scr:{bad:-1,ok:true},scr2:{mode:'config',uid:5,ok:true}}]],
  cam:[KL(422.8,'room',R_WIDE,40),KL(424,'cable',C_WIDE,34,C),KL(428.1,'net',N_TOP,45,C),KL(430,'net',N_IP,40,C),KL(433.7,'net',N_WIDE,40,C),KL(436.2,'net',N_MET,32,C),KL(438.4,'cable',C_ROW,34,C),KL(445.5,'gw',G_WIDE,38,C)],
  cb:[[424,{flow:1}],[438.4,{bytes:row({}),tags:[...TT,...TP,...TL,...TU]}]],
  nt:[[428.1,{busy:1}],[430,{lab:{lap:ipG(10),plc:ipG(20),met:ipG(30)}}],[433.7,{lab:{lap:role('CLIENT',B),met:role('SERVER',G)}}],[436.2,{lab:{met:[[['192.168.1.30',W],[' : 502',Y]],Y]}}]],
  netpk:[pk(434,'lap','met','Request',B),pk(435.3,'met','lap','Response',G)],
  gwf:[[445.5,{lab:{gw:[[['192.168.1.50',W]],Pu],ids:IDS},hlm:2}]],
  cap:[[424.2,428,'Modbus TCP = Modbus over Ethernet',Y],[428.3,429.9,'Star wiring via switch',B],[430.2,433.6,'Unique IP · same subnet',B],[433.9,436.1,'Client asks · server replies',G],[436.4,438.3,'Port 502',Y],[438.6,445.4,'MBAP header · no CRC',Pu],[445.7,449.7,'Behind gateway: Unit ID = flat number',Y]]});
 /* s8 quiz + answer + CTA */
 S.s8=seg(449.8,531.1,{rm:[[0,{scr:{bad:-1,ok:true},scr2:{mode:'config',uid:5,ok:true}}]],
  cam:[KL(449.8,'net',N_WIDE,40),KL(452.1,'net',N_MET,32,1.4),KL(460.7,'net',N_LAP,32,C),KL(464.3,'net',N_WIDE,40,C),KL(470.4,'net',N_IP2,36,1.6),KL(484,'net',N_IP,40,C),KL(499.8,'net',N_MET,32,1.4),KL(508.8,'net',N_METF,30,C),KL(514.5,'room',R_WIDE,40,C),KL(531,'room',[[2.0,1.6,1.5],[-.2,1.1,-.9]],40,16)],
  nt:[[449.8,{}],[452.2,{lab:{met:ip(40)},lcd:{v:'231.0'}}],[459,{lab:{lap:ipG(10),met:ipG(40)}}],
   [460.8,{lab:{met:ip(40)},lap:{lines:[['C:\\> ping 192.168.1.40','#e5e7eb'],['Reply from 192.168.1.40: time<1ms','#4ade80'],['Reply from 192.168.1.40: time<1ms','#4ade80']]}}],
   [464.4,{lab:{met:ip(40)},lap:{lines:[['C:\\> ping 192.168.1.40','#e5e7eb'],['Reply from 192.168.1.40: time<1ms','#4ade80'],['SCADA → 192.168.1.40 : 502','#e5e7eb'],['Connection refused','#f87171']]}}],
   [484,{lab:{lap:ipG(10),met:ipG(40)}}],[491.5,{lab:{met:[[['Unit ID → after connect',W]],Gy]}}],[499.9,{lab:{met:[[['192.168.1.40',W],[' : 502 ✖',Rd]],Rd]}}],
   [508.9,{lcd:{mode:'set',on:false,port:502}}],[510.3,{lcd:{mode:'set',on:true,port:502}}]],
  netpk:[pk(461,'lap','met','ping',G,false,1.4),pk(462.6,'met','lap','reply',G,false,1.4),pk(465,'lap','met',':502',Y,true,1.0),pk(467.5,'lap','met',':502',Y,true,1.0)],
  cap:[[459.1,462.5,'Same subnet ✔',G],[461,464.3,'Ping ✔',G],[462.7,464.3,'No firewall',G],[465,470.3,'Modbus → "Connection refused" at once',Rd],
   [472,483.9,'A · Unit ID wrong',Gy],[474.9,483.9,'B · Modbus TCP server off / wrong port',Gy],[480.5,483.9,'C · Subnet mask wrong',Gy],
   [484.1,488.8,'Answer: B',G],[486.3,491.3,'Ping ✔ → IP + subnet correct → not C',G],[491.6,499.7,'Wrong unit ID → connects, then timeout / error',Y],[500,508.7,'Refused = nobody listening on 502',Rd],[509,514.4,'Enable Modbus TCP · port 502',G]]});
 return S};
