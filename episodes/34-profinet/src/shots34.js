/* Profinet episode shots. Times = ep34.wav (recording-ep34/sentences-long.txt, ChatGPT 207). Channel intro inserted at 29.85 in assembly. */
window.SHOTS34=function(){const K=(t,v,f,d)=>[t,...v[0],...v[1],f||34,d||1.4];const C=.001;
 const Y='#facc15',G='#22c55e',B='#3b82f6',Rd='#ef4444',W='#ffffff',Pu='#a78bfa';
 /* cameras */
 const L_WIDE=[[1.9,1.6,2.2],[0,.85,-.25]],L_SIDE=[[1.0,1.25,1.9],[0,.9,-.3]],L_SENS=[[-.6,1.06,.6],[-.2,.93,.1]],L_CYL=[[-.95,1.2,-.05],[-.35,.92,-.73]],L_BOX=[[.95,1.3,-.1],[.3,.85,-.75]],
  L_PUSH=[[.25,1.6,-.05],[.05,.88,-.73]],L_CTRL=[[-.45,.86,1.2],[-.45,.64,.55]],L_IO=[[-.44,.7,.8],[-.455,.65,.55]],L_ORB=[[-1.6,1.5,2.0],[0,.85,-.3]];
 const N_WIDE=[[40.02,1.12,1.1],[40.02,.8,-.12]],N_PLC=[[39.62,.93,.3],[39.6,.83,-.12]],N_SW=[[39.97,.94,.3],[39.96,.82,-.1]],N_IO=[[40.1,.88,.2],[40.11,.81,-.15]],
  N_DR=[[40.27,.96,.42],[40.27,.88,-.12]],N_LAP=[[40.55,1.05,.65],[40.72,.85,0]],N_LAY=[[41.6,1.0,.8],[41.6,.9,0]],N_TOP=[[40.0,1.5,.6],[40.0,.76,-.1]],N_SWIO=[[40.03,.92,.3],[40.04,.8,-.12]];
 const I_FRONT=[[80,.06,.3],[80,.06,0]],I_MAC=[[79.973,.052,.115],[79.971,.05,.02]];
 const C_WIDE=[[119.98,1.12,.8],[119.98,.8,-.14]],C_FRONT=[[119.98,.96,.55],[119.98,.79,-.1]],C_RING=[[120.0,1.6,.7],[120.0,.76,-.12]];
 /* routes */
 const IO2PLC=[['io',1],['plc',-1]],PLC2IO=[['plc',1],['io',-1]],PLC2DR=[['plc',1],['dr',-1]],DR2PLC=[['dr',1],['plc',-1]],LAP2PLC=[['lap',1],['plc',-1]],PLC2LAP=[['plc',1],['lap',-1]],HMI2PLC=[['hmi',1],['plc',-1]];
 const IO2SW=[['io',1]],SW2PLC=[['plc',-1]];
 const cyc=(a,b,step,o)=>{const r=[];let k=0;for(let t=a;t<b;t+=step){const bits=(k%3==0?'1':'0')+'0'+(k%2?'1':'0')+'0000000000000';r.push([t,.75,IO2PLC,'io',Object.assign({bits,tag:true},o||{})]);r.push([t+.38,.75,PLC2IO,'out',Object.assign({bits:k%3==0?'1000000000000000':'0000000000000000',tag:true},o||{})]);k++}return r};
 const LAYUP={pts:[[41.37,.82,0],[41.5,.82,0],[41.55,.905,0],[41.61,.99,0],[41.67,.905,0],[41.72,.82,0],[41.85,.82,0]]},LAYST={pts:[[41.37,.81,.03],[41.85,.81,.03]]};
 const CH=[['c1',1],['c2',1],['c3',1]],RINGBACK=[['ring',-1],['c3',-1]];
 /* base states */
 const lineFast={line:{mode:'fast',missEvery:5,countFrom:15.6},cnt:'live'},lineOk={line:{mode:'fast'},cnt:0};
 const net=(o)=>({net:Object.assign({green:true},o)});
 const L1=[];const st=(t,o)=>L1.push([t,o]);
 /* ---- hook ---- */
 st(0,{line:{mode:'slow'}});st(15.6,lineFast);
 /* ---- Modbus TCP polling (blue cables) ---- */
 const mb=[[30.6,.8,PLC2IO,'req'],[31.5,.8,IO2PLC,'rep'],[32.4,.8,PLC2DR,'req'],[33.3,.8,DR2PLC,'rep'],[34.1,.85,PLC2IO,'req'],[35.0,.85,IO2PLC,'rep'],[36.1,.8,PLC2DR,'req'],[37.0,.8,DR2PLC,'rep'],
  [38.0,.8,PLC2IO,'req'],[38.9,.5,IO2SW,'rep'],[41.3,.5,SW2PLC,'rep'],[41.9,.8,PLC2DR,'req'],[42.8,.8,DR2PLC,'rep'],[43.7,.8,PLC2IO,'req'],[44.6,.8,IO2PLC,'rep'],[45.5,.8,PLC2DR,'req'],[46.4,.8,DR2PLC,'rep']];
 const dl=[[37.4,47.8,PLC2LAP,.11,1.1]];
 st(30.1,net({green:false,frames:mb,labels:[[30.1,54,'Modbus TCP',B,'plc::.045']]}));
 st(37.3,net({green:false,frames:mb,traffic:dl,lap:{dl:1},labels:[[37.3,47.8,'Modbus TCP',B,'plc::.045'],[39.4,41.3,'waiting…',Rd,'sw::.03']]}));
 st(48.1,Object.assign({},lineFast,{dim:1}));
 /* ---- Profinet ---- */
 st(54.7,net({labels:[[57.3,65,'PROFINET',G,'plc::.045']]}));
 st(65.7,net({labels:[[67.7,74,'conveyor-io-1',G,'io:name_plate:.03']],glows:[[67.7,74,'io:name_plate','#22c55e',.05]]}));
 st(74.2,{tia:{mode:'device',hl:'name'},tiaFull:1});st(79.5,{tia:{mode:'device',hl:'ip'},tiaFull:1});st(80.7,{tia:{mode:'device',hl:'mod'},tiaFull:1});st(82.0,{tia:{mode:'device',hl:'upd'},tiaFull:1});
 st(84.0,net({ring:{t0:86.0,dur:2.2},labels:[[87.2,91,'Conveyor I O one yaaru?',W,'sw::.06']],glows:[[89.0,91.2,'io:name_plate','#22c55e',.06]],frames:[[89.3,.9,IO2PLC,'rep',{}],[92.0,1.1,PLC2IO,'req',{}]]}));
 st(91.85,net({labels:[[92.6,98,'192.168.0.20',Pu,'io::.03']],frames:[[92.0,1.1,PLC2IO,'req',{}]]}));
 st(93.97,net({cfg:{t0:95.0,ok:105.4,end:107.6},labels:[[93.97,98,'192.168.0.20',Pu,'io::.03'],[98.1,104.9,'DI 16 card',Pu,'io:di1_led_0:.07'],[100.15,104.9,'DQ 16 card',Pu,'io:dq_led_0:.11'],[105.4,107.5,'Match ✔',G,'io::.03']]}));
 st(107.48,net({di:'0000000000000000',labels:[[107.6,109.6,'Cyclic data ▶',G,'io::.03']]}));
 st(109.7,net({frames:cyc(109.9,130.6,.85),di:'1010000000000000',labels:[[110.6,123,'2 ms',G,'io::.03']]}));
 st(118.4,net({frames:cyc(109.9,130.6,.85),di:'1010000000000000',dq:'1000000000000000',labels:[[118.4,123.5,'2 ms',G,'io::.03']]}));
 st(130.7,net({layers:1,frames:[[131.2,4.2,LAYUP,'req',{}],[131.2,1.6,LAYST,'io',{tag:true,bits:'1010000000000000'}],[133.2,1.6,LAYST,'io',{tag:true,bits:'1010000000000000'}],[135.0,1.6,LAYST,'io',{tag:true,bits:'1000000000000000'}],[136.7,1.4,LAYST,'io',{tag:true}]],
  labels:[[131.4,135.4,'Modbus TCP',B,[41.61,1.04,0]],[131.6,138.5,'PROFINET',G,[41.61,.77,.1]]]}));
 st(138.9,net({queue:{jump:142.2,go:144.5},traffic:[[138.9,147,LAP2PLC,.18,1.2]],lap:{dl:1}}));
 st(147.3,net({frames:cyc(147.5,152.6,.85),traffic:[[147.3,152.6,PLC2LAP,.11,1.1],[147.3,152.6,HMI2PLC,.3,1.0]],lap:{dl:1},hmiBusy:1,labels:[[148,152.5,'2 ms',G,'io::.03']]}));
 st(152.8,net({irt:1,frames:cyc(152.9,162.3,.85),labels:[[153.5,162.3,'IRT',G,'dr::.03']]}));
 /* ---- inside: 2-port switch ---- */
 st(162.38,{inside:{open:166.0,chip:166.3,frames:[[168.6,2.4,'p2','io'],[171.4,2.0,'cpu','io']],labels:[[163.9,166,'P1',W,'p1'],[163.9,166,'P2',W,'p2'],[166.3,174.2,'2-port switch',Y,'sw'],[168.6,171,'→ next device',G,'p2'],[171.4,174.2,'→ this device',G,'cpu']]}});
 /* ---- chain / ring ---- */
 const hop=[];for(let t=174.5;t<183;t+=1.3)hop.push([t,2.2,CH,'io']);const back=[];for(let t=183.6;t<187.4;t+=1.1)back.push([t,1.6,RINGBACK,'io']);
 st(174.34,{chain:{frames:hop,labels:[[175,181,'conveyor-io-1',W,'io1'],[175,181,'packing-drive',W,'drC'],[175,181,'filler-io-2',W,'io2']]}});
 st(181.14,{chain:{ring:181.6,cut:183.2,frames:[...hop.filter(f=>f[0]<183),...back],labels:[[181.6,183,'Ring',G,'plcC'],[183.3,187.4,'Cable cut',Rd,'drC']]}});
 /* ---- failure ---- */
 const okc=cyc(187.6,193.1,.85);
 st(187.5,net({frames:okc}));
 st(192.95,net({frames:okc,ioOff:true,plcErr:195.9,labels:[[195.9,197.4,'conveyor-io-1 ✖',Rd,'io::.03']]}));Object.assign(L1[L1.length-1][1],{beats:{t0:193.2,dt:.9,pos:[0,330,0]}});
 st(197.45,net({frames:cyc(197.5,199.4,.85),unplug:'io',unplugAt:199.3,labels:[[199.4,203.8,'PLC frame ✖',Rd,'io::.03']]}));Object.assign(L1[L1.length-1][1],{beats:{t0:199.6,dt:.9,pos:[0,330,0]}});
 st(201.9,net({unplug:'io',unplugAt:199.3,ioSafe:true,labels:[[201.9,203.8,'Outputs → safe state',Y,'io::.03']]}));
 st(203.85,{line:{mode:'stop',from:'fast',at:204.2}});
 st(206.26,net({frames:cyc(206.3,207.6,.85),wireBreak:207.4,labels:[[209.5,213.5,'Module 2',Rd,'io:di2_led_5:.05'],[210.4,213.5,'Channel 5 · wire break',Rd,'io:di2_led_5:.025']],glows:[[207.5,213.6,'io:di2_led_5','#ef4444',.025]]}));
 L1[L1.length-1][1].net.frames.push([208.3,1.0,IO2PLC,'alarm',{}],[210.0,1.0,IO2PLC,'alarm',{}]);
 st(213.71,{tia:{mode:'diag',red:1,online:1},tiaFull:1});st(216.15,{tia:{mode:'diag',red:1,online:1,buffer:1,hl:'buf'},tiaFull:1});
 st(219.06,{tia:{mode:'gsd',dialog:1},tiaFull:1});st(223.1,{tia:{mode:'gsd',dialog:1,installed:1},tiaFull:1});st(227.27,{tia:{mode:'gsd',catalog:1,gsdNew:1},tiaFull:1});
 st(230.3,{tia:{mode:'tags'},tiaFull:1});st(232.9,{tia:{mode:'tags',hl:'i00'},tiaFull:1});st(235.32,{tia:{mode:'tags',hl:'qw'},tiaFull:1});
 /* ---- packing line fixed ---- */
 st(238.67,Object.assign({},lineOk,{lineLabels:[[240.2,244.3,'PROFINET · 2 ms',G,[-.455,.692,.58]]]}));
 /* ---- summary ---- */
 st(255.65,net({ring:{t0:256.6,dur:1.8},glows:[[257.6,259,'io:name_plate','#22c55e',.06]],cfg:{t0:258.6,ok:259.9,end:261}}));
 st(261.08,net({frames:cyc(261.1,267.6,.85)}));
 st(265.24,net({queue:{jump:265.6,go:266.8},traffic:[[265.2,267.6,LAP2PLC,.18,1.2]]}));
 st(267.62,net({ioOff:true,plcErr:268.4,beats:0}));Object.assign(L1[L1.length-1][1],{beats:{t0:267.7,dt:.25,pos:[0,330,0]}});
 st(269.28,net({wireBreak:269.3,frames:[[269.4,1.0,IO2PLC,'alarm',{}]],glows:[[269.3,271.5,'io:di2_led_5','#ef4444',.025]]}));
 /* ---- quiz ---- */
 st(271.57,{line:{mode:'slow'},dim:1});
 st(273.22,{line:{mode:'stop',from:'slow',at:0},night:1,doorOpen:273.4,ioBF:false,blankName:false});
 st(277.62,{line:{mode:'stop',from:'slow',at:0},night:1,doorOpen:0,blankName:true});
 st(282.87,{line:{mode:'stop',from:'slow',at:0},night:1,doorOpen:0,blankName:true,lineLabels:[[283,285.8,'192.168.0.20',Pu,[-.455,.692,.58]]]});
 st(285.85,Object.assign(net({blankName:true,plcErr:285.9,ioBF:true}),{night:1}));
 st(289.33,{line:{mode:'stop',from:'slow',at:0},night:1,dim:1,opts:[['A','Pudhu module-oda update time set pannala'],['B','Pudhu module-kku device name assign pannala'],['C','Pudhu module-kku cross cable venum']],optT:[290.6,294.1,297.4]});
 st(300.71,{line:{mode:'stop',from:'slow',at:0},night:1,dim:1,opts:[['A','Pudhu module-oda update time set pannala','no'],['B','Pudhu module-kku device name assign pannala','ok'],['C','Pudhu module-kku cross cable venum','no']],optT:[0,0,0]});
 st(302.87,Object.assign(net({blankName:true,plcErr:302.9,ioBF:true,labels:[[304,306,'device name: (blank)',Rd,'io:name_plate:.03']]}),{night:1}));
 st(307.89,Object.assign(net({blankName:true,plcErr:302.9,ioBF:true,ring:{t0:308.2,dur:2.0},labels:[[308.4,310,'Conveyor I O one yaaru?',W,'sw::.06'],[310.1,315.4,'no reply',Rd,'io::.03']]}),{night:1}));
 st(316.16,{tia:{mode:'assign'},tiaFull:1});st(318.6,{tia:{mode:'assign',click:1},tiaFull:1});st(320.9,{tia:{mode:'assign',assigned:1},tiaFull:1});
 st(322.78,Object.assign({},lineOk,{doorOpen:0,cnt:null}));
 st(324.41,{tia:{mode:'device',hl:'upd'},tiaFull:1});
 st(327.13,net({labels:[[327.4,330.6,'Auto-crossover port',G,'sw:port_1:.04']]}));
 st(330.78,Object.assign({},lineOk,{cnt:null}));
 /* ---- camera ---- */
 const cam=[K(0,L_WIDE,36),K(1.36,L_SIDE,36,C),K(3.12,L_SENS,34,C),K(5.16,L_CYL,34,C),K(6.9,L_BOX,34,C),K(8.78,L_CTRL,34,C),K(10.8,L_IO,30,1.8),K(13.36,L_WIDE,36,C),
  K(15.63,L_PUSH,40,C),K(18.54,L_CYL,34,C),K(21.4,L_BOX,34,C),K(24.38,L_SENS,34,C),K(25.74,L_CYL,34,C),K(26.89,L_CTRL,34,C),K(27.93,L_IO,30,C),
  K(30.1,N_WIDE,38,C),K(37.34,N_TOP,40,1.6),K(40.7,N_SW,32,1.4),K(43.12,N_WIDE,38,1.4),K(48.14,L_PUSH,40,C),
  K(54.71,N_WIDE,38,C),K(59.2,N_SW,30,1.3),K(61.7,N_WIDE,38,1.2),K(65.74,N_SWIO,34,1.4),K(67.7,N_IO,28,1.4),
  K(74.16,N_WIDE,38,C),K(84.0,N_TOP,40,C),K(88.96,N_IO,30,1.4),K(91.85,N_SWIO,34,1.2),K(97.5,N_IO,30,1.4),K(105.3,N_SWIO,34,1.3),
  K(107.48,N_WIDE,38,C),K(110.3,N_SWIO,32,1.6),K(118.36,N_PLC,32,1.4),K(124.04,N_WIDE,38,1.6),
  K(130.72,N_LAY,36,C),K(138.94,N_SW,30,C),K(147.32,N_WIDE,38,C),K(149.5,N_LAP,36,1.6),K(152.82,N_WIDE,38,1.4),K(156.6,N_DR,32,1.6),
  K(162.38,I_FRONT,30,C),K(165.5,I_MAC,34,2.2),
  K(174.34,C_FRONT,38,C),K(178.9,C_WIDE,36,1.6),K(181.14,C_RING,42,1.6),
  K(187.51,N_WIDE,38,C),K(192.9,N_SWIO,34,1.4),K(197.45,N_SWIO,34,C),K(199.0,N_IO,30,1.2),K(203.85,L_PUSH,40,C),K(205.0,L_WIDE,36,1.0),
  K(206.26,N_IO,28,C),K(208.0,N_SWIO,32,1.6),K(209.4,N_IO,28,1.4),
  K(238.67,L_WIDE,36,C),K(240.21,L_CTRL,34,C),K(242.88,L_IO,30,1.4),K(244.75,L_SENS,34,C),K(246.6,L_PUSH,40,C),K(249.02,L_BOX,34,C),K(251.26,L_ORB,36,C),K(253.5,L_WIDE,36,1.6),
  K(255.65,N_TOP,40,C),K(261.08,N_WIDE,38,C),K(265.24,N_SW,30,C),K(267.62,N_SWIO,34,C),K(269.28,N_IO,28,C),
  K(271.57,L_WIDE,36,C),K(273.22,L_CTRL,34,C),K(277.62,L_IO,28,C),K(285.85,N_PLC,30,C),K(289.33,L_WIDE,36,C),
  K(302.87,N_IO,28,C),K(307.89,N_TOP,40,C),K(322.78,L_WIDE,36,C),K(327.13,N_SW,28,C),K(330.78,L_ORB,36,C),K(333.5,L_WIDE,36,4.5)];
 const cap=[[15.8,20.5,'800 packets / minute',Y],[43.1,47.6,'10 ms … 40 ms — time not fixed',Rd],[48.4,54.5,'Signal late → packet missed',Rd],[82.0,84,'Update time 2 ms',G],
  [139.0,147,'PROFINET frame = high priority',Y],[153,162.3,'IRT: reserved time slot · µs',G],[193.2,197.4,'3 cycles no frame → device failure',Rd],[203.9,206.2,'Safe state: outputs OFF',Y],
  [256.5,260.9,'Name → IP → configuration check',G],[261.1,267.2,'Cyclic data · high priority · fixed time',G],[267.6,271.2,'No frame → safe state · fault → alarm',Y]];
 const all={cam,state:L1,cap,drift:1};const seg=(t0,t1)=>Object.assign({},all,{t0,t1});
 const S={};const cuts=[0,30.1,54.7,84,107.48,130.72,162.38,187.51,213.71,238.67,271.57,302.87,340.3];for(let i=0;i<cuts.length-1;i++)S['s'+i]=seg(cuts[i],cuts[i+1]);
 S.test=seg(0,340.3);return S};
