/* EP31 v4 shots (storyboard-v4.md). Panel content comes from shots31.js; this file adds the other locations, cuts between them and key-point captions.
   Camera keys: [t, x,y,z, lx,ly,lz, fov, moveDur]; KL() keys are in location-local coordinates. A cut is a key with moveDur .001. */
window.SHOTS31V4=function(wp){const O=SHOTS31(wp);const off=LOC31.off;
 const K=(t,v,f,d)=>[t,v[0][0],v[0][1],v[0][2],v[1][0],v[1][1],v[1][2],f||30,d||1.6];
 const KL=(t,loc,v,f,d)=>{const a=off(loc,v[0]),b=off(loc,v[1]);return[t,...a,...b,f||30,d||1.6]};const CUT=.001;
 const Y='#facc15',G='#22c55e',B='#38bdf8',Rd='#ef4444',Pu='#a78bfa',Gy='#94a3b8';
 const tc=wp('tc'),hm=wp('hmi'),me=wp('meter'),vf=wp('vfd'),pl=wp('plc');
 const PAN=[[.05,1.02,1.2],[0,.97,-.05]],MET=[[0,.88,.3],[-.01,.87,-.06]],VFD=[[.13,.9,.34],[.122,.89,-.05]],CARD=[[-.05,1.07,.26],[-.065,1.06,-.06]],
  TCc=[[tc[0]+.02,tc[1]+.02,tc[2]+.32],[tc[0],tc[1],tc[2]]],DOOR=[[.12,1.08,1.25],[0,1.02,.1]],MID=[[.25,1.0,1.55],[.05,.95,0]],PLCc=[[pl[0]+.02,pl[1],.32],[pl[0],pl[1],-.06]],
  WIDE9=[[.02,.98,.9],[0,.95,-.05]],DEV2=[[.07,.94,.52],[.06,.9,-.06]],PTX=[[.62,1.15,.45],[.52,1.1,0]];
 // location presets (local)
 const F_FRONT=[[-7.6,3.0,5.6],[-2.2,1.2,0]],F_TC=[[-4.56,1.34,1.2],[-4.64,1.27,.78]],F_TRAY=[[-3.4,3.05,.55],[-1.2,2.42,-.85]],F_PANEL=[[3.75,2.45,-.45],[4.95,1.85,-2.4]],
  F_HMI=[[5.67,1.545,-1.9],[5.65,1.525,-2.374]],F_HIGH=[[0,6.6,8.6],[0,1.0,-.6]],F_LINE=[[-.6,2.3,4.6],[.2,1.05,0]],F_LINE2=[[1.8,2.0,3.6],[.6,1.0,0]];
 const C_WIDE=[[-.02,.036,.125],[0,.006,.012]],C_MACRO=[[-.06,.022,.065],[-.02,.005,.016]],C_ALONG=[[-.12,.03,.075],[-.02,.006,.017]],C_ROW=[[0,.02,.165],[0,.017,.018]],C_NOISE=[[0,.055,.115],[0,.004,.002]];
 const M_ALL=[[0,.33,1.08],[0,.27,0]],M_PCB=[[-.24,.31,.44],[-.27,.27,0]],M_CHIP=[[-.16,.19,.2],[-.2,.15,0]],M_DRW=[[.2,.45,.78],[.086,.38,.1]],M_DRW1=[[.19,.55,.56],[.086,.47,.12]],
  M_RACK=[[.39,.3,.66],[.34,.28,.05]],SHC=y=>[[.37,y+.035,.31],[.34,y,.07]];
 const S_LOW=[[-.11,.06,.13],[-.01,.012,0]],S_TOP=[[0,.165,.2],[0,.008,.004]];
 const N_ALL=[[0,.56,.36],[0,.04,.02]],N_R=[[.12,.41,.17],[.11,.04,0]],N_L=[[-.1,.41,.17],[-.11,.04,0]];
 const Z_WIDE=[[0,.78,2.35],[0,.52,0]],Z_PUSH=[[0,.7,1.85],[0,.55,0]],Z_MID=[[.15,.62,1.5],[.15,.48,0]];
 const HMIFULL={title:'LINE 1 · MODBUS RTU',rows:[['Temperature','85 °C'],['Set temp','90 °C'],['Heater out','62 %'],['Alarm','OK'],['Voltage','230.5 V'],['Current','15.2 A'],['Power factor','0.98'],['Energy','12500 kWh'],['VFD freq','35.0 Hz'],['Motor current','4.1 A'],['Fault code','—']]};
 const HMIDEAD={title:'LINE 1 · MODBUS RTU',rows:HMIFULL.rows.map(r=>[r[0],'---','#f87171'])};
 const REQ=['01','03','00','00','00','01','84','0A'],RQC=['#2563eb','#16a34a','#ea580c','#ea580c','#9333ea','#9333ea','#dc2626','#dc2626'];
 const RSP=['01','03','02','09','01','7F','D4'],RSC=['#2563eb','#16a34a','#0891b2','#ca8a04','#ca8a04','#dc2626','#dc2626'];
 const bx=(n,i,split)=>(i-(n-1)/2)*.0105+split.filter(q=>i>=q).length*.004-split.length*.002; // byte x in a row
 const REG4=[['40001','Voltage','2305'],['40002','Current','152'],['40003','Frequency','500'],['40004','PF','98']];
 const S={};
 /* ---------------- s0 hook: factory → panel → factory mess → inside meter ---------------- */
 S.s0=Object.assign({},O.s0,{door:[[0,0],[34.4,0],[35.4,1]],mess:[[0,0]],callouts:[],
  cam:[KL(0,'factory',F_FRONT,34),KL(4.2,'factory',F_TC,30,2.6),KL(10.2,'factory',F_TRAY,40,2.2),KL(15.2,'factory',F_PANEL,38,3),KL(21.3,'factory',F_HMI,30,1.4),
   K(25.0,DOOR,30,CUT),K(28.6,TCc,30,1.4),K(35.4,CARD,30,1.4),K(45.1,MET,30,1.2),K(51.7,VFD,30,1.2),
   KL(56.2,'factory',F_HIGH,40,CUT),KL(64,'factory',F_LINE,45,4),K(69.4,MET,30,CUT),KL(72.4,'meter',M_CHIP,30,CUT),KL(74.6,'meter',M_ALL,38,.6),K(75.25,VFD,30,CUT),K(78.6,PAN,32,1.6)],
  fx:[[0,{ftc:{pv:85,sv:90},fhmi:{title:'LINE 1',rows:[['Temperature','-- °C','#94a3b8']]}}],[10.8,{aiGlow:1,fhmi:{title:'LINE 1',rows:[['Temperature','-- °C','#94a3b8']]}}],
   [21.5,{aiGlow:1,fhmi:{title:'LINE 1',rows:[['Temperature','85 °C']]}}],[24.8,{fhmi:{title:'LINE 1',rows:[['Temperature','85 °C']]}}]],
  fDev:[[56.2,0],[57.2,0],[61.2,1]],fMess:[[61.4,0],[68,1]],
  ms:[[72.4,{dr:{rows:[['V','Voltage','230.5 V'],['A','Current','15.2 A'],['Hz','Frequency','50.0 Hz'],['PF','Pwr factor','0.98']],open:[0],hl:[0]},sig:[72.5,0,'#facc15']}]],
  cap:[[4.6,9.6,'Task: TC temperature → PLC → HMI',Y],[10.9,15.4,'4–20 mA',B],[15.8,19.2,'4 mA = 0 °C',B],[19.4,21.2,'20 mA = 200 °C',B],[21.7,24.8,'85 °C ✔',G],
   [29,34.3,'+ Set temp · Heater % · Alarm',Rd],[39.2,44.9,'More outputs · inputs · wiring',Rd],[56.6,68.4,'10 VFD + 5 TC + 3 meters',Rd],[61.4,68.4,'Analog cards? Cables?',Rd],
   [72.6,75.1,'The value is already inside',G],[79,84.8,'Send the number directly?',Y]]});
 /* ---------------- s1 devices talk (panel) ---------------- */
 S.s1=Object.assign({},O.s1,{callouts:[],cap:[[85.9,91.8,'INDUSTRIAL COMMUNICATION',Pu],[119.5,122.5,'Only 0 and 1',Y]]});
 /* ---------------- s2 bits on the switch board, serial + baud inside the cable ---------------- */
 S.s2=Object.assign({},O.s2,{swOn:[[122.6,0]],train:[],callouts:[],
  cam:[KL(122.6,'switch',S_LOW,34),KL(127,'switch',S_TOP,34,2.2),KL(143.6,'cable',C_WIDE,35,CUT),KL(148,'cable',C_ALONG,36,2.2),KL(154,'cable',C_WIDE,35,1.4),KL(164,'cable',C_MACRO,32,2),K(172.4,PAN,32,CUT)],
  bits:[[122.6,'00000000'],[128.1,'00000001'],[132,'00000000'],[132.5,'00000001'],[132.9,'00000010'],[133.3,'00000011'],[133.8,'10110010'],[134.4,'01101101'],[135,'11010011'],[135.6,'00111010'],[136.3,'11111111'],[139.2,'00000000'],[141,'11111111'],[142.4,'11100110']],
  swVal:[[122.6,null],[128.1,'= 1'],[132,null],[132.5,'= 1'],[132.9,'= 2'],[133.3,'= 3'],[133.8,null],[136.3,'= 255'],[139.2,'= 0'],[141,'= 255'],[142.4,'= 230']],
  cb:[[143.6,{w8:[143.8,147.6]}],[147.6,{w8:[143.8,147.6],train:[148.2,'11100110',.07,0],x0:-.1,x1:.08,gap:.45}],
   [153.9,{train:[154.2,'1011001110',.14,2],x0:-.08,x1:.07,dx:-.01,gap:.3}],[158.2,{train:[158.4,'11100110',.07,0],x0:-.08,x1:.08,gap:.45}],[164,{train:[164,'1110011010110010',.06,0],x0:-.12,x1:.1,gap:.42,diff:1}]],
  cap:[[126.6,128,'OFF = 0',Gy],[128.2,131.9,'ON = 1 → BIT',Y],[132.2,133.7,'2 switches = 4 combinations',Y],[134,136.2,'8 switches = 256',Y],[136.4,139.1,'8 bits = 1 BYTE',Y],[139.3,143.4,'1 byte = 0 … 255',G],
   [144,147.4,'8 bits → 8 wires?',Rd],[148.2,151.4,'One pair · bit after bit',Y],[151.6,153.8,'SERIAL COMMUNICATION',Pu],[154,158,'Fast sender → bits lost',Rd],[158.4,161.2,'Same speed on both sides',G],
   [161.3,163.6,'= BAUD RATE',Y],[163.7,167.7,'9600 · 19200 baud',Y],[167.9,172.3,'9600 baud = 9600 bits per second',G],[172.6,176.8,'Wiring ✔  Speed ✔  Understood?',Y]]});
 /* ---------------- s3 language → protocol (panel) → protocol names (stage) ---------------- */
 const PROTO={Profinet:[-.72,1.02,-.4,209.3,.015],Profibus:[-.24,1.16,-.5,209.8,.015],'EtherNet/IP':[.24,1.02,-.4,210.4,.015],'CC-Link':[.72,1.16,-.5,211,.015]};
 S.s3=Object.assign({},O.s3,{callouts:[],packets:O.s3.packets.filter(p=>p[0]<190),
  cam:[...O.s3.cam.filter(k=>k[0]<209),KL(209.2,'stage',Z_WIDE,34,CUT),KL(213.8,'stage',Z_PUSH,34,8)],
  ss:[[209.2,{pl:PROTO}],[214.3,{pl:PROTO,lit:{tc:G}}],[215.6,{pl:PROTO,lit:{tc:G,meter:G}}],[216.8,{pl:PROTO,lit:{tc:G,meter:G,vfd:G}}]],
  cap:[[182.9,186.8,'Signal full · voice clear',G],[187.2,192.6,'?? Puriyaadhu',Rd],[188.6,192.6,'Need a common language',Y],[195,201.8,'To whom? · What? · Start / End? · Correct?',Y],[205.6,209,'COMMUNICATION PROTOCOL',Pu]]});
 /* ---------------- s4 MODBUS (stage) ---------------- */
 const MB={MODBUS:[0,1.05,-.15,222.8]},ALLY={plc:Y,meter:Y,vfd:Y,tc:Y};
 S.s4=Object.assign({},O.s4,{callouts:[],glow:[],
  cam:[KL(222.7,'stage',Z_PUSH,34),KL(229,'stage',Z_WIDE,34,4)],
  ss:[[222.7,{pl:MB,lit:ALLY}],[224.1,{pl:Object.assign({},MB,{RTU:[-.42,.86,.12,224.1]}),lit:ALLY}],[225,{pl:Object.assign({},MB,{RTU:[-.42,.86,.12,224.1],ASCII:[0,.86,.12,225]}),lit:ALLY}],
   [225.9,{pl:Object.assign({},MB,{RTU:[-.42,.86,.12,224.1],ASCII:[0,.86,.12,225],TCP:[.42,.86,.12,225.9]}),lit:ALLY}],[228.6,{pl:Object.assign({},MB,{RTU:[-.42,.86,.12,224.1],ASCII:[0,.86,.12,225],TCP:[.42,.86,.12,225.9]}),hlp:['RTU'],lit:ALLY}]],
  cap:[]});
 /* ---------------- s5a terminals (panel) → RS-485 vs Modbus (cable) → manual → daisy chain (panel) ---------------- */
 S.s5a=Object.assign({},O.s5a,{packets:[],glow:[[275.9,287.8,['bus'],Pu]],
  callouts:O.s5a.callouts.filter(c=>c[0]<250),
  cam:[...O.s5a.cam.filter(k=>k[0]<255),KL(256,'cable',C_MACRO,32,CUT),KL(264.2,'cable',C_WIDE,35,1.4),KL(268.7,'manual',N_L,32,CUT),K(275.8,WIDE9,32,CUT)],
  cb:[[256,{diff:1}],[264.2,{bytes:{mode:'ride',t0:264.4,labs:REQ,cols:RQC,x0:-.07,x1:.07}}]],
  mn:[[268.7,{hlL:[0,1]}]],
  cap:[[251.8,255.3,'RS-485 = Modbus?',Rd],[254.6,255.9,'Illai ✖',Rd],[256.2,264.1,'RS-485 = electrical signal (A / B)',B],[264.3,268.6,'Modbus = meaning of the message',Y],[268.9,275.6,'RS-485 port ≠ Modbus → check the manual',Rd],[284.9,287.8,'DAISY CHAIN',Pu]]});
 /* ---------------- s5b collision (panel) → roll call + slave ID (stage) → master/slave, polling (panel) ---------------- */
 const IDP={id_meter:[-.2,.74,.1,311.5,0,'drop']},IDP2=Object.assign({},IDP,{id_vfd:[.2,.74,.1,312.9,0,'drop']}),IDP3=Object.assign({},IDP2,{id_tc:[.6,.74,.1,314.2,0,'drop']});
 S.s5b=Object.assign({},O.s5b,{callouts:[],packets:O.s5b.packets.filter(p=>p[0]<300||p[0]>332),
  cam:[K(287.9,WIDE9,32),KL(297.8,'stage',Z_WIDE,34,CUT),KL(311,'stage',Z_MID,32,2),KL(323.6,'stage',Z_WIDE,34,1.4),K(332.1,WIDE9,32,CUT)],
  ss:[[297.8,{}],[300.2,{tags:[['plc','Unga peru enna?',B]]}],[302.2,{tags:[['plc','Unga peru enna?',B],['meter','ME!',Rd],['vfd','ME!',Rd],['tc','ME!',Rd]],lit:{meter:Rd,vfd:Rd,tc:Rd}}],
   [305.2,{tags:[['plc','Roll No. 1?',B]],lit:{meter:G}}],[307,{tags:[['plc','Roll No. 2?',B]],lit:{vfd:G}}],[308.4,{tags:[['plc','Roll No. 3?',B]],lit:{tc:G}}],
   [311.5,{pl:IDP}],[312.9,{pl:IDP2}],[314.2,{pl:IDP3}],[324,{pl:IDP3,tags:[['plc','ID 1 · Voltage?',B]],lit:{plc:B}}],[327,{pl:IDP3,tags:[['plc','ID 1 · Voltage?',B]],lit:{meter:B,vfd:B,tc:B}}],
   [329,{pl:IDP3,tags:[['meter','230 V',G]],lit:{meter:G},dim:['vfd','tc']}],[332,{pl:IDP3}]],
  cap:[[294.3,297.6,'Collision ✖',Rd],[302.4,305,'Everyone answers → nobody understands',Rd],[316,324,'SLAVE ID',Y],[318.3,324,'1 – 247',G],[321.3,324,'0 = broadcast',Gy],
   [329.2,331.9,'Only ID 1 replies',G],[332.3,335.8,'MASTER → SLAVE',Y],[335.9,338.9,'Client / Server (new documents)',B],[341.8,343.4,'REQUEST → RESPONSE',G],[343.6,347.9,'POLLING',Pu]]});
 /* ---------------- s6 registers (meter inside + manual) ---------------- */
 const R4=(o,h)=>({rows:REG4,open:o||[],hl:h||[]});
 S.s6=Object.assign({},O.s6,{drawers:[[348,null]],callouts:[],packets:[],
  cam:[K(348,MET,30),K(355.9,PLCc,30,1.2),KL(360.6,'meter',M_ALL,38,CUT),KL(363,'meter',M_DRW,32,2),KL(372.8,'manual',N_R,32,CUT),KL(375.3,'meter',M_DRW,32,CUT),KL(399.8,'manual',N_R,32,CUT)],
  ms:[[360.6,{dr:R4()}],[375.5,{dr:R4([0],[0])}],[378.4,{dr:R4([1],[1])}],[380.3,{dr:R4([2],[2])}],[382.6,{dr:R4([3],[3])}],[385.2,{dr:R4()}],
   [389.4,{dr:R4([0,1,2,3],[0,1,2,3]),sig:[389.5,0,B]}],[393.4,{dr:{rows:[['30001','Voltage','2305','#b91c1c'],['30003','Current','152','#b91c1c'],['30005','Frequency','500','#b91c1c'],['30007','PF','98','#b91c1c']],open:[],hl:[]}}]],
  mn:[[372.8,{hlR:[]}],[399.8,{hlR:[0,1,2,3]}]],
  cap:[[356,360.4,'PLC: D100 temp · D101 pressure',Y],[365.1,368.6,'REGISTER',Y],[368.8,372.6,'REGISTER MAP',Pu],[372.8,375.2,'→ communication manual',Y],
   [385.3,389.2,'4 values → 4 requests?',Rd],[389.5,393.2,'1 request · read 4 registers',G],[393.6,399.6,'Other brand / model → other address',Rd],[399.9,401.9,'Check the manual',Y]]});
 /* ---------------- s7 function codes + data types (meter rack) ---------------- */
 S.s7=Object.assign({},O.s7,{drawers:[[402,null]],callouts:[],
  cam:[K(402,TCc,30),KL(413.6,'meter',M_RACK,42,CUT),KL(417,'meter',SHC(.105),30,1.2),KL(427,'meter',SHC(.222),30,1.2),KL(436.8,'meter',M_RACK,42,1.2),KL(443,'meter',SHC(.339),30,1.2),KL(448,'meter',SHC(.456),30,1.2),KL(459.2,'manual',N_R,32,CUT)],
  ms:[[413.6,{shelfOn:1,fc:{}}],[417,{shelfOn:1,fc:{},hlShelf:'di'}],[425,{shelfOn:1,fc:{di:'FC 02'},hlShelf:'di'}],[427,{shelfOn:1,fc:{di:'FC 02'},hlShelf:'coil'}],[430,{shelfOn:1,fc:{di:'FC 02',coil:'FC 01'},hlShelf:'coil'}],
   [431.5,{shelfOn:1,fc:{di:'FC 02',coil:'FC 01 · 05'},hlShelf:'coil'}],[434,{shelfOn:1,fc:{di:'FC 02',coil:'FC 01 · 05 · 15'},hlShelf:'coil'}],[436.8,{shelfOn:1,fc:{di:'FC 02',coil:'FC 01 · 05 · 15'}}],
   [443,{shelfOn:1,fc:{di:'FC 02',coil:'FC 01 · 05 · 15'},hlShelf:'ir'}],[446,{shelfOn:1,fc:{di:'FC 02',coil:'FC 01 · 05 · 15',ir:'FC 04'},hlShelf:'ir'}],
   [448,{shelfOn:1,fc:{di:'FC 02',coil:'FC 01 · 05 · 15',ir:'FC 04'},hlShelf:'hr'}],[452,{shelfOn:1,fc:{di:'FC 02',coil:'FC 01 · 05 · 15',ir:'FC 04',hr:'FC 03'},hlShelf:'hr'}],
   [454,{shelfOn:1,fc:{di:'FC 02',coil:'FC 01 · 05 · 15',ir:'FC 04',hr:'FC 03 · 06'},hlShelf:'hr'}],[455.5,{shelfOn:1,fc:{di:'FC 02',coil:'FC 01 · 05 · 15',ir:'FC 04',hr:'FC 03 · 06 · 16'},hlShelf:'hr'}],
   [457.5,{shelfOn:1,fc:{di:'FC 02',coil:'FC 01 · 05 · 15',ir:'FC 04',hr:'FC 03 · 06 · 16'}}]],
  mn:[[459.2,{hlR:[0]}]],
  cap:[[408.9,411.3,'Read or write?',Y],[411.4,413.4,'FUNCTION CODE',Pu],[417.2,421.3,'VFD running? Yes / No → 1 bit',Y],[437,442.8,'85 °C → 16-bit register',Y],[459.4,467.4,'Manual → address + FC → PLC instruction',Y]]});
 /* ---------------- s8 the real request bytes (meter → cable) ---------------- */
 const SPL=[1,2,4,6],rx=i=>bx(8,i,SPL);
 S.s8=Object.assign({},O.s8,{drawers:[[467.5,null]],bytes:[[467.5,{mode:'off'}]],callouts:[],state:[[467.5,{}]],
  cam:[KL(467.5,'meter',M_DRW1,30),KL(479.3,'cable',C_WIDE,35,CUT),KL(481.8,'cable',C_ROW,32,1.2)],
  ms:[[467.5,{dr:{rows:[['40001','Voltage','2305']],open:[0],hl:[0]},sig:[468,0,Y]}]],
  cb:[[479.3,{bytes:{mode:'ride',t0:479.4,labs:REQ,cols:RQC,x0:-.07,x1:.07}}],[481.8,{bytes:{mode:'row',labs:REQ,cols:RQC,split:SPL}}],
   [496.5,{bytes:{mode:'row',labs:REQ,cols:RQC,split:SPL},tags:[[rx(0),.027,'Slave ID 1','#60a5fa']]}],
   [499,{bytes:{mode:'row',labs:REQ,cols:RQC,split:SPL},tags:[[rx(0),.027,'Slave ID 1','#60a5fa'],[rx(1),.034,'FC 03',G]]}],
   [502.1,{bytes:{mode:'row',labs:REQ,cols:RQC,split:SPL},tags:[[rx(0),.027,'Slave ID 1','#60a5fa'],[rx(1),.034,'FC 03',G],[(rx(2)+rx(3))/2,.027,'Address 0','#fb923c']]}],
   [505.9,{bytes:{mode:'row',labs:REQ,cols:RQC,split:SPL},tags:[[rx(0),.027,'Slave ID 1','#60a5fa'],[rx(1),.034,'FC 03',G],[(rx(2)+rx(3))/2,.027,'Address 0','#fb923c'],[(rx(4)+rx(5))/2,.034,'Count 1','#c084fc']]}],
   [509,{bytes:{mode:'row',labs:REQ,cols:RQC,split:SPL},tags:[[rx(0),.027,'Slave ID 1','#60a5fa'],[rx(1),.034,'FC 03',G],[(rx(2)+rx(3))/2,.027,'Address 0','#fb923c'],[(rx(4)+rx(5))/2,.034,'Count 1','#c084fc'],[(rx(6)+rx(7))/2,.027,'CRC',Rd]]}]],
  cap:[[470,479,'Slave ID 1 · 40001 · FC 03 · 1 register',Y],[492.4,496.3,'Looks like code — each byte has a meaning',Y],[512.6,521.2,'Manual 40001 → message address 0 ?',Rd]]});
 /* ---------------- s9 address offset (meter) → PLC software (panel) ---------------- */
 const OFF=(o,h)=>({rows:[['40001','→ address 0',''],['40002','→ address 1','']],open:o,hl:h});
 S.s9=Object.assign({},O.s9,{drawers:[[521.3,null]],callouts:[],
  cam:[KL(521.3,'meter',M_DRW1,30),KL(533,'meter',M_DRW,32,1.4),K(545.4,PLCc,30,CUT)],
  ms:[[521.3,{dr:{rows:[['40001','Voltage','2305']],open:[0],hl:[0]}}],[525.1,{dr:{rows:[['4xxxx','Holding','FC 03']],open:[0],hl:[0]}}],[533.2,{dr:OFF([0],[])}],[536,{dr:OFF([0],[0])}],[539.4,{dr:OFF([0,1],[1])}]],
  cap:[[525.3,533,'4xxxx = holding register → already in FC 03',G],[533.4,542.6,'The message counts from 0',Y],[542.7,545.3,'ADDRESS OFFSET',Pu],[545.6,557.3,'Software A: 40001 · Software B: 0',Y],[553.3,557.3,'Check manual + PLC instruction format',G]]});
 /* ---------------- s10 noise + CRC + frame (cable) ---------------- */
 const tw=['ID','FC','DATA','CRC','ID','FC','DATA','CRC'],twc=['#2563eb','#16a34a','#ca8a04','#dc2626','#2563eb','#16a34a','#ca8a04','#dc2626'];const SPR=[2,3,4],rs=i=>bx(7,i,SPR);
 S.s10=Object.assign({},O.s10,{bytes:[[557.4,{mode:'off'}]],drawers:[[557.4,null]],spark:[[557.4,null]],glow:[],packets:[],callouts:[],
  cam:[KL(557.4,'cable',C_NOISE,34),KL(565,'cable',C_WIDE,35,1.2),KL(570.6,'cable',C_ROW,32,1.2),KL(598,'cable',C_WIDE,35,1.2)],
  cb:[[557.4,{}],[560.9,{noise:1}],[565,{noise:1,bytes:{mode:'ride',t0:565,labs:REQ,cols:RQC,x0:-.07,x1:.07,red:3,redAt:567.2}}],
   [570.6,{bytes:{mode:'row',labs:REQ,cols:RQC,split:SPL},tags:[[(rx(6)+rx(7))/2,.027,'CRC = 84 0A',Rd]]}],
   [577.2,{bytes:{mode:'row',labs:REQ,cols:RQC,split:SPL},tags:[[(rx(6)+rx(7))/2,.027,'Receiver: 84 0A',Rd]]}],
   [579.5,{bytes:{mode:'row',labs:REQ,cols:RQC,split:SPL},tags:[[(rx(6)+rx(7))/2,.027,'✔ match → ACCEPT',G]]}],
   [580.4,{bytes:{mode:'row',labs:['01','03','00','40','00','01','84','0A'],cols:RQC,split:SPL,red:3,redAt:580.4,burst:581.3},tags:[[(rx(6)+rx(7))/2,.027,'✖ no match → REJECT',Rd]]}],
   [582.2,{}],[588,{bytes:{mode:'row',labs:RSP,cols:RSC,split:SPR},tags:[[rs(0),.027,'ID','#60a5fa'],[rs(1),.034,'FC',G],[rs(2),.027,'2 bytes','#22d3ee'],[(rs(3)+rs(4))/2,.034,'Data = 2305','#facc15'],[(rs(5)+rs(6))/2,.027,'CRC',Rd]]}],
   [598,{bytes:{mode:'two',t0:598.2,labs:tw,cols:twc,x0:-.02}}]],
  cap:[[561,565,'Motor cable · VFD · contactor → noise',Rd],[567.3,570.4,'1 bit flips → wrong value',Rd],[570.8,577,'Sender: data → calculation → CRC',Y],[582.3,588,'CRC = Cyclic Redundancy Check',Pu],[586.2,588,'Handled by the driver',G],
   [594.1,598,'MODBUS FRAME',Pu],[600.2,608.5,'Silent gap ≥ 3.5 characters = frame end',Y]]});
 /* ---------------- s11 scaling (panel/factory HMI/manual) → 32-bit + word order (meter) ---------------- */
 S.s11=Object.assign({},O.s11,{drawers:[[608.6,null]],callouts:[],
  cam:[K(608.6,MET,30),KL(613.9,'factory',F_HMI,30,CUT),KL(620.8,'manual',N_R,32,CUT),K(631.4,MET,30,CUT),KL(636,'meter',M_DRW1,30,CUT),KL(640.6,'meter',[[.2,.52,.62],[.086,.44,.12]],30,1.2)],
  fx:[[613.9,{fhmi:{title:'LINE 1',rows:[['Voltage','2305','#f87171']]},ai:0}]],
  mn:[[620.8,{hlR:[0]}]],
  ms:[[636,{dr:{rows:[['40101','Energy hi','?'],['40102','Energy lo','?']],open:[0],hl:[0]}}],[641.2,{dr:{rows:[['40101','Energy hi','?'],['40102','Energy lo','?']],open:[0,1],hl:[0,1]}}],
   [662.7,{dr:{rows:[['word 1','12',''],['word 2','34','']],open:[0,1],hl:[]}}],[666.6,{dr:{rows:[['word 1','34','✖','#b91c1c'],['word 2','12','✖','#b91c1c']],open:[0,1],hl:[0,1]}}],
   [669.5,{dr:{rows:[['40101','Energy hi','✔','#15803d'],['40102','Energy lo','✔','#15803d']],open:[0,1],hl:[]}}]],
  cap:[[610.4,613.8,'Meter: 230.5 V',G],[614,620.6,'PLC / HMI: 2305 ?',Rd],[621,625,'Manual: scale × 0.1',Y],[625.3,631.3,'2305 × 0.1 = 230.5 V',G],[629.6,631.3,'SCALING',Pu],
   [632.5,636,'Meter: 100 000 kWh',Y],[636.1,640.6,'16-bit max = 65 535',Rd],[641.2,645,'2 registers = 32 bit',Y],[645.1,648.4,'32-bit float',B],[648.6,654.2,'1 register = half the value',Rd],[652.3,654.2,'Check the data type',G],
   [656,660,'Big number / 0 ?',Rd],[660.1,675.5,'WORD ORDER',Pu],[666.7,669.3,'1234 → 3412 ✖',Rd],[673.2,675.5,'Set data type + word order',G]]});
 /* ---------------- s12 troubleshooting (panel/manual/cable/meter) ---------------- */
 const R8={rows:[['40001','Voltage','2305'],['40002','Current','152'],['40003','Frequency','500'],['40004','PF','98']],open:[],hl:[]};
 S.s12=Object.assign({},O.s12,{callouts:O.s12.callouts.filter(c=>c[3]==='A / B polarity'),
  cam:[K(675.6,[[-.15,1.0,1.25],[-.06,.97,0]],32),K(682.3,WIDE9,32,1.4),KL(688.5,'manual',N_L,32,CUT),K(695,WIDE9,32,CUT),K(702.2,[[me[0]-.02,me[1]-.06,.2],[me[0],me[1]-.06,-.06]],28,1.2),
   KL(707.1,'cable',C_NOISE,34,CUT),K(711.3,WIDE9,32,CUT),K(717.2,[[-.03,.97,.55],[-.03,.95,-.06]],30,1.4),K(730.4,MET,30,1.2),KL(737.7,'meter',M_DRW,32,CUT),K(742.6,MET,30,CUT),K(749.8,[[-.03,.97,.55],[-.03,.95,-.06]],30,1.4)],
  mn:[[688.5,{hlL:[3,4]}]],cb:[[707.1,{noise:1,diff:1}]],
  ms:[[737.7,{dr:R8,sig:[737.9,0,Rd],tags:[[[.086,.53,.12],'Register 500 ?',Rd]]}],[740.6,{dr:R8,tags:[[[.086,.53,.12],'Not here ✖',Rd]]}]],
  cap:[[680.6,682.2,'No response…',Rd],[683.6,688.3,'PLC 9600 ≠ Meter 19200 ✖',Rd],[688.6,695,'8E1 = 8 data bits · Even parity · 1 stop bit',Y],[696.3,702,'Same ID → both reply → corrupt',Rd],
   [707.2,711.2,'Twisted pair · keep away from motor cable',Y],[711.4,717,'120 Ω only at both bus ends',G],[720.9,730.2,'⌛ TIMEOUT',Rd],[724.1,730.2,'Power · ID · baud · wiring · timeout setting',Y],
   [734.7,737.6,'EXCEPTION RESPONSE',Pu],[742.7,749.6,'01  Illegal Function',Y],[744.7,749.6,'02  Illegal Data Address',Y],[747.2,749.6,'03  Illegal Data Value',Y],[749.9,758.7,'Timeout = no reply',Rd],[751.1,758.7,'Exception = reply with error code',G]]});
 /* ---------------- s13 payoff (factory) ---------------- */
 S.s13=Object.assign({},O.s13,{callouts:[],packets:[],glow:[],
  cam:[KL(758.8,'factory',F_HMI,30),KL(771.6,'factory',F_LINE2,42,CUT),KL(772,'factory',F_LINE,45,7)],
  fx:[[758.8,{ai:0,allDev:1,fhmi:{title:'LINE 1',rows:[['Temperature','85 °C']]}}],[761.4,{ai:0,allDev:1,fhmi:{title:'LINE 1',rows:HMIFULL.rows.slice(0,4)}}],[764.9,{ai:0,allDev:1,fhmi:{title:'LINE 1',rows:HMIFULL.rows.slice(0,8)}}],
   [768.4,{ai:0,allDev:1,fhmi:HMIFULL}],[771.6,{ai:0,allDev:1,fhmi:HMIFULL,bus:1,devLit:G}]],
  cap:[[761.5,768.3,'Temperature · set temp · heater · alarm · V · A · PF · kWh · Hz',G],[772,779,'One RS-485 line → all data',G],[776.1,779.1,'4–20 mA not needed?',Y]]});
 /* ---------------- s14 4–20 mA vs Modbus (panel → factory) ---------------- */
 S.s14=Object.assign({},O.s14,{callouts:[],glow:[],
  cam:[K(779.2,PTX,30),KL(786.8,'factory',F_LINE,45,CUT),KL(793.6,'factory',F_HIGH,40,3)],
  fx:[[786.8,{ai:0,allDev:1,bus:1,devLit:G,fhmi:HMIFULL}],[793.8,{ai:0,allDev:1,bus:'fail',devLit:Rd,fhmi:HMIDEAD}],[799,{ai:0,allDev:1,bus:'fail',fhmi:HMIDEAD}]],
  cap:[[780.5,786.6,'Only pressure → 4–20 mA: simple, reliable',G],[787.1,793.6,'Many values · remote setting · fault details → Modbus',B],[794,799,'Line fault → every device affected',Rd],[799.1,802.5,'Choose per application',Y]]});
 /* ---------------- s15 summary montage ---------------- */
 S.s15=Object.assign({},O.s15,{callouts:[],drift:1,
  cam:[KL(802.6,'factory',F_HIGH,40),KL(806.8,'stage',Z_WIDE,34,CUT),KL(809.8,'cable',C_MACRO,32,CUT),KL(811.9,'stage',Z_PUSH,34,CUT),K(813.8,WIDE9,32,CUT),KL(817.9,'stage',Z_MID,32,CUT),
   KL(819.9,'meter',M_RACK,42,CUT),KL(821.9,'meter',M_DRW,32,CUT),KL(824.8,'cable',C_ROW,32,CUT),KL(826.8,'manual',N_ALL,34,CUT),KL(836,'manual',N_L,32,8)],
  fx:[[802.6,{ai:0,allDev:1,bus:1,devLit:G,fhmi:HMIFULL}]],
  ss:[[806.8,{pl:PROTO}],[811.9,{pl:Object.assign({},MB,{RTU:[-.42,.86,.12,812]}),hlp:['RTU'],lit:ALLY}],[817.9,{pl:IDP3,lit:{meter:G}}]],
  cb:[[809.8,{diff:1}],[824.8,{bytes:{mode:'row',labs:REQ,cols:RQC,split:SPL},tags:[[(rx(6)+rx(7))/2,.027,'CRC',Rd]]}]],
  ms:[[819.9,{shelfOn:1,fc:{di:'FC 02',coil:'FC 01 · 05 · 15',ir:'FC 04',hr:'FC 03 · 06 · 16'}}],[821.9,{dr:R4([0],[0])}]],
  mn:[[826.8,{hlL:[2,3,4]}]],
  cap:[[803.8,806.7,'Devices exchange data = Industrial Communication',Y],[807,809.7,'Rules = Communication Protocol',Y],[810,811.8,'RS-485 = electrical interface',B],[812,813.7,'Modbus = protocol',Y],
   [814,817.8,'Master request → matching slave replies',G],[818.1,819.8,'Slave ID → which device',Y],[820,821.8,'Function code → what to do',Y],[822,824.7,'Register address → which information',Y],[825,826.7,'CRC → error check',Rd],
   [827.6,836,'Baud · parity · stop bits · slave ID',Pu],[829.6,836,'Address · data type · scaling · word order',Pu]]});
 /* ---------------- s16 quiz (panel) ---------------- */
 S.s16=Object.assign({},O.s16,{callouts:[],
  cap:[[849.3,857,'Power ✔  Wiring ✔  Baud ✔',G],[859,876.1,'A · Change the termination resistor',Gy],[862.1,876.1,'B · Match PLC request ID with meter slave ID',Gy],[867.4,876.1,'C · Divide the register value by 10',Gy],[871.2,876.1,'Answer in the comments 👇',Y]]});
 ['s0','s1','s2','s3','s4','s5a','s5b','s6','s7','s8','s9','s10','s11','s12','s13','s14','s15','s16'].forEach(k=>{if(!S[k])S[k]=O[k]});
 return S};
