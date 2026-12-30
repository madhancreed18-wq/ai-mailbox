/* EP38 OPC UA & MQTT shots. Times = ep38.wav (recording-ep38, ChatGPT 247). Intro inserted at 25.3 in assembly. */
window.SHOTS38=function(){const K=(t,p,f,d)=>[t,...p[0],...p[1],f||36,d||1.3];const C=.001;
 const P={A_WIDE:[[0,1.55,4.4],[0,1.05,-.25]],A_PLC:[[-.15,1.3,1.9],[-.1,1.12,-.5]],A_SC:[[.6,1.45,2.6],[1.15,.95,-.1]],A_CORE:[[.05,1.9,1.5],[0,1.66,-.3]],A_C:[[.95,1.3,1.45],[1.05,1.08,-.5]],A_PH:[[-1.1,1.4,2.2],[-1.4,1.1,0]],
  B_TREE:[[20,1.5,2.3],[20,1.15,-.15]],B_TS:[[20.7,1.45,2.3],[20.7,1.08,-.05]],B_CAP:[[24.2,1.35,1.75],[24.2,1.08,0]],B_SEC:[[26.85,1.35,2.0],[26.85,1.0,0]],
  C_WIDE:[[40.15,1.6,3.6],[40.15,1.05,-.1]],C_PB:[[39.2,1.45,2.3],[39.2,1.05,-.1]],C_BS:[[40.9,1.45,2.4],[40.9,1.05,-.1]],C_TAG:[[39.85,1.7,1.9],[39.85,1.45,-.2]],
  D_WIDE:[[60.0,1.55,3.7],[60.0,1.05,-.1]],D_L:[[59.4,1.4,2.0],[59.5,1.15,-.45]],D_R:[[61.4,1.45,2.6],[61.6,1.1,0]],E_WIDE:[[79.65,1.55,2.9],[79.65,1.05,0]],
  A_PA:[[-.82,1.25,.95],[-.82,1.15,-.5]],A_PB:[[0,1.25,.95],[0,1.15,-.5]],A_PC:[[.82,1.25,.95],[.82,1.15,-.5]],A_LOW:[[.4,.75,2.6],[.6,1.0,-.2]],A_DRV:[[1.4,1.05,1.3],[1.75,.85,.3]],
  B_LOW:[[19.6,.95,1.8],[20,1.2,-.15]],B_NODE:[[19.5,1.42,1.65],[19.65,1.2,-.1]],B_SP:[[20,1.3,1.2],[20,1.15,-.1]],B_SCR:[[21.1,1.35,1.3],[21.4,1.05,.1]],B_Q:[[24.2,1.15,1.0],[24.2,1.08,0]],
  C_LOW:[[39.6,1.0,2.4],[40,1.15,-.1]],C_BRK:[[39.85,1.35,1.35],[39.85,1.15,-.15]],C_SUB:[[41.5,1.2,1.5],[41.6,1.0,-.05]],C_PUB:[[38.6,1.2,1.4],[38.5,1.0,0]],C_WILL:[[39.2,1.4,1.4],[39.2,1.15,0]],
  D_GW:[[60.1,1.2,1.2],[60.2,1.05,-.55]],D_CL:[[62.0,1.3,1.9],[61.9,1.1,0]],E_CL:[[79.0,1.2,1.7],[78.9,1.0,.1]]};
 const Y='#facc15',G='#22c55e',B='#3b82f6',Rd='#ef4444',W='#ffffff',O='#f97316',TL='#14b8a6',Pu='#a855f7';
 const pk=[],labels=[],vis=[],hi=[],mv=[],rot=[],tint=[],hide=[],link=[],glows=[],cap=[];
 const str=(from,to,a,b,per,col,kind,arc,dur,sz)=>{for(let t=a;t<b;t+=per)pk.push([t,dur||per*.9,from,to,col,kind,arc,0,sz])};
 const L=(a,b,txt,col,at,sz)=>labels.push([a,b,txt,col,at,sz||.04]);
 const PL=['plcs:a_eth_a','plcs:a_eth_b','plcs:a_eth_c'];
 /* ===== A: hook ===== */
 L(1.6,5.9,'Siemens',W,'plcs:plc_a:.66',.038);L(2.6,5.9,'Mitsubishi',W,'plcs:plc_b:.66',.038);L(3.6,5.9,'Delta',W,'plcs:plc_c:.66',.038);
 L(6.0,10.1,'SCADA',Y,'scada:screen:.32',.042);L(8.3,10.2,'Manager mobile',Y,'phone:phone_screen:.32',.04);
 str(PL[0],'scada:ipc_case',6.2,10.3,.9,Rd,'cube',.35,1.2);str(PL[1],'scada:ipc_case',6.5,10.3,.9,'#f59e0b','tet',.35,1.2);str(PL[2],'scada:ipc_case',6.8,10.3,.9,Pu,'dot',.35,1.2,1.3);
 str(PL[1],'phone:phone_screen',8.4,10.3,.8,'#f59e0b','tet',.5,1.3);
 /* different languages */
 str(PL[0],'scada:ipc_case',10.4,21.1,.7,Rd,'cube',.35,1.1);pk.push([11.2,1.1,PL[0],'scada:ipc_case',Rd,'cube',.35,0,1,'D100']);pk.push([11.9,1.1,PL[1],'scada:ipc_case','#f59e0b','tet',.35,0,1,'%MW10']);pk.push([12.6,1.1,PL[2],'scada:ipc_case',Pu,'dot',.35,0,1.3,'40001']);str(PL[1],'scada:ipc_case',10.6,21.1,.7,'#f59e0b','tet',.35,1.1);str(PL[2],'scada:ipc_case',10.8,21.1,.7,Pu,'dot',.35,1.1,1.3);
 L(11.6,14.5,'language A',Rd,'plcs:plc_a:.66',.036);L(12.3,14.5,'language B','#f59e0b','plcs:plc_b:.66',.036);L(13.0,14.5,'language C',Pu,'plcs:plc_c:.66',.036);
 [0,1,2].forEach(k=>vis.push([15.0+k*.5,25.4,'drv'+k]));vis.push([18.6,25.4,'drv3']);
 L(15.3,17.6,'driver × 3',Y,'drv1::.05',.04);L(18.7,21.1,'new brand → new driver, setup again',Rd,'drv3::.06',.036);
 L(21.4,25.4,'OPC UA',TL,'plcs:plc_b:.66',.05);L(23.1,25.4,'MQTT',O,'phone:phone_screen:.32',.05);
 /* ===== A: OPC UA common language ===== */
 L(25.7,30.3,'OPC UA',TL,'plcs:plc_b:.66',.05);[0,1,2].forEach(k=>str(PL[k],'scada:ipc_case',27.7+k*.25,30.6,.8,TL,'dot',.35,1.1,1.3));L(28.2,30.4,'one common language',TL,'scada:screen:.32',.04);
 vis.push([30.7,51.6,'acore']);hi.push([30.9,39.9,'acore:opcua_core',TL,1.4]);L(31.0,36.4,'OPC UA SERVER',TL,'acore::.05',.04);
 L(33.1,36.4,'CLIENT',B,'scada:screen:.32',.042);
 for(let t=34.3;t<36.5;t+=1.0){pk.push([t,.55,'scada:ipc_case','acore:opcua_core',B,'dot',.3,0,1.2]);pk.push([t+.55,.55,'acore:opcua_core','scada:ipc_case',TL,'dot',.3,0,1.2])}
 L(36.8,39.9,'no server',Rd,'plcs:plc_c:.66',.036);vis.push([37.6,51.6,'agw']);L(38.0,39.9,'gateway',TL,'agw::.05',.04);
 str('plcs:a_eth_c','agw:a_lan',38.3,39.9,.7,Pu,'dot',.15,.6,1.3);str('agw:a_lan','scada:ipc_case',38.6,39.95,.7,TL,'dot',.3,.8,1.3);
 /* ===== B: tree ===== */
 const grow=[[40.0,'tree:trunk'],[40.3,'tree:node_machine1'],[41.4,'tree:branch'],[44.9,'tree:node_temperature_stem'],[45.06,'tree:node_temperature'],[45.7,'tree:node_speed_stem'],[45.88,'tree:node_speed'],[46.4,'tree:node_motor_status_stem'],[46.58,'tree:node_motor_status']];
 ['foot_-171','foot_0','foot_171','footstem_-171','footstem_0','footstem_171'].forEach((n,k)=>grow.push([44.9+(k%3)*.8,'tree:'+n]));
 hi.push([40.3,51.5,'tree:trunk',TL,.3]);L(41.9,43.4,'tree',Y,'tree:node_machine1:.17',.045);
 hi.push([43.65,51.5,'tree:node_machine1',TL,.4]);L(43.7,51.4,'Machine 1',W,'tree:node_machine1:.17',.036);
 hi.push([45.06,47.9,'tree:node_temperature',Y,.35]);hi.push([45.88,47.9,'tree:node_speed',Y,.35]);hi.push([46.58,47.9,'tree:node_motor_status',Y,.35]);
 L(45.06,51.4,'temperature',W,'tree:node_temperature:-.19',.032);L(45.88,51.4,'speed',W,'tree:node_speed:-.19',.032);L(46.58,51.4,'motor status',W,'tree:node_motor_status:-.19',.032);
 L(48.0,51.4,'any brand → same tree',TL,'tree:node_machine1:.32',.042);
 /* read / write */
 pk.push([52.0,.9,'tree:node_temperature','bscada:screen',TL,'dot',.35,0,1.4,'72.4 °C']);L(52.4,56.9,'72.4 °C',G,'tree:node_temperature:.2',.036);
 hi.push([53.5,56.9,'tree:lock_readonly',Rd,1.6]);L(53.6,56.9,'read only',Rd,'tree:lock_readonly:.12',.03);
 hi.push([54.4,56.9,'tree:pen_writable',G,1.6]);pk.push([54.5,.9,'bscada:screen','tree:node_speed',B,'dot',.35,0,1.4]);rot.push([55.3,56.2,'tree:speed_pointer','z',0,-1.4]);L(55.4,56.9,'setpoint 1200 → 1500',G,'tree:node_speed:-.19',.032);
 /* subscription */
 for(let t=57.0;t<58.9;t+=.42)pk.push([t,.4,'bscada:screen','tree:node_temperature',B,'dot',.3,0,1.1]);L(57.4,58.9,'asking every second ✗',Rd,'bscada:screen:.32',.036);
 pk.push([59.3,.8,'bscada:screen','tree:node_temperature',B,'dot',.3,0,1.6]);L(59.4,62.9,'SUBSCRIBE',B,'bscada:screen:.32',.04);
 L(58.0,60.6,'72.4 °C',W,'tree:node_temperature:.2',.034);pk.push([60.6,.9,'tree:node_temperature','bscada:screen',TL,'dot',.35,0,1.5,'73.1']);L(60.6,61.9,'73.1 °C',G,'tree:node_temperature:.2',.034);
 pk.push([61.9,.9,'tree:node_temperature','bscada:screen',TL,'dot',.35,0,1.5,'73.8']);L(61.9,62.95,'73.8 °C',G,'tree:node_temperature:.2',.034);
 /* ===== B: DataValue ===== */
 hi.push([63.4,72.6,'cap:cmp_value',B,.5]);L(65.3,72.6,'value 72.4 °C',W,'cap:cmp_value:.24',.032);
 hi.push([66.0,70.5,'cap:cmp_quality',G,.4]);L(66.1,69.9,'quality: Good',G,'cap:cmp_quality:.24',.032);
 hi.push([68.04,72.6,'cap:cmp_time',Y,.2]);rot.push([68.1,69.5,'cap:hand_m','z',0,-6.28]);rot.push([68.1,69.5,'cap:hand_h','z',0,-.52]);L(68.4,72.6,'time 10:02:15',Y,'cap:cmp_time:.24',.032);
 tint.push([70.6,72.75,'cap:cmp_quality',Rd]);hi.push([70.6,72.75,'cap:cmp_quality',Rd,.35]);hide.push([70.6,72.75,'cap:quality_tick1']);hide.push([70.6,72.75,'cap:quality_tick2']);L(70.7,72.6,'quality: BAD',Rd,'cap:cmp_quality:.24',.034);
 /* security */
 hi.push([72.9,76.5,'sec:cert',Y,.35]);L(73.0,76.5,'certificate',Y,'sec:cert:.06',.034);mv.push([73.6,74.2,'sec:padlock_shackle',[0,.012,0]]);L(73.7,76.5,'password',W,'sec:padlock:.05',.034);
 pk.push([74.3,1.1,'badpc','sec:padlock',Rd,'dot',.25,1,1.4]);L(74.6,76.5,'unknown ✗',Rd,'badpc::.04',.034);
 /* ===== C: MQTT ===== */
 L(76.6,78.1,'MQTT',O,'broker::.05',.05);
 L(78.3,86.4,'channel',Y,'pub::.05',.04);L(79.5,86.4,'you',W,'sphone::.05',.036);
 pk.push([79.8,1.0,'sphone','broker:core',B,'dot',.35,0,1.5]);L(80.0,81.1,'subscribe',B,'broker::.05',.036);
 pk.push([81.3,1.0,'pub:a_wan','broker:core',O,'env',.3]);['sphone','stab','slap'].forEach((d,k)=>pk.push([82.3+k*.12,1.0,'broker:core',d,O,'env',.3]));L(82.4,83.8,'notification',O,'broker::.05',.036);
 L(84.0,86.4,"doesn't know you",W,'pub::.12',.034);
 glows.push([86.5,94.8,'broker:core',O,.35]);L(87.6,94.8,'BROKER',O,'broker::.05',.045);L(90.0,94.8,'PUBLISHER',Y,'pub::.05',.04);
 [['sphone',92.2],['stab',92.4],['slap',92.6]].forEach(([d,t])=>glows.push([t,94.8,d,G,.25]));L(92.3,94.8,'SUBSCRIBERS',G,'stab::.06',.04);
 /* topic */
 vis.push([96.9,130.4,'tags']);
 pk.push([95.0,1.2,'pub:a_wan','broker:core',O,'env',.3,0,1,'72.4']);L(95.6,98.1,'topic',Y,'pub::.05',.04);
 hi.push([99.1,101.6,'tags:seg_1',Y,.8]);hi.push([99.92,101.6,'tags:seg_2',Y,.8]);hi.push([100.88,101.6,'tags:seg_3',Y,.8]);L(97.0,101.7,'topic = address',Y,'tags::.04',.036);
 pk.push([102.3,.8,'pub:a_wan','broker:core',O,'env',.3,0,1,'plant1/line1/temperature']);pk.push([103.1,.5,'broker:core','broker:slot_2',O,'env',.05]);glows.push([103.2,104.4,'broker:slot_2',O,.25]);hi.push([103.2,104.4,'broker:led_slot_2',O,2]);pk.push([103.6,1.1,'broker:slot_2','sphone',O,'env',.3,0,1,'72.4']);pk.push([103.7,1.1,'broker:slot_2','stab',O,'env',.3,0,1,'72.4']);
 L(103.0,105.9,'subscribed ✔',G,'stab::.06',.034);L(103.4,105.9,'other topic',W,'slap::.05',.03);
 /* QoS */
 L(106.0,107.7,'QoS: 0 · 1 · 2',Y,'broker::.05',.045);
 L(107.8,111.5,'QoS 0',Y,'broker::.05',.045);pk.push([108.2,1.1,'pub:a_wan','broker:core',O,'env',.3]);pk.push([109.4,1.3,'pub:a_wan','broker:core',O,'env',.3,1]);L(110.3,111.5,'lost – nobody knows',Rd,'pub::.05',.034);
 L(111.7,116.7,'QoS 1',Y,'broker::.05',.045);pk.push([112.2,1.1,'pub:a_wan','broker:core',O,'env',.3]);pk.push([113.4,1.0,'broker:core','pub:a_wan',G,'envA',.3]);L(113.9,114.9,'ack ✔',G,'pub::.05',.034);
 pk.push([115.0,1.0,'broker:core','sphone',O,'env',.3]);pk.push([115.45,1.0,'broker:core','sphone',O,'env',.3]);L(115.6,116.7,'twice!',Rd,'sphone::.06',.034);
 L(116.9,119.7,'QoS 2',Y,'broker::.05',.045);[0,1,2,3].forEach(k=>pk.push([117.3+k*.45,.42,k%2?'broker:core':'pub:a_wan',k%2?'pub:a_wan':'broker:core',k%2?G:B,'dot',.15,0,1.3]));
 pk.push([118.5,1.0,'broker:core','sphone',O,'env',.3]);L(118.8,119.7,'exactly once',G,'sphone::.06',.034);
 /* retained */
 pk.push([120.2,1.1,'pub:a_wan','broker:slot_0',O,'envR',.3,0,1,'retain']);glows.push([121.2,130.4,'broker:slot_0',O,.22]);L(121.3,123.5,'last value kept',O,'broker::.05',.038);
 pk.push([124.6,1.0,'broker:slot_0','slap',O,'envR',.3,0,1,'72.4 · 10:02']);L(124.0,126.2,'new dashboard',G,'slap::.05',.034);
 L(126.4,128.0,'old value?',Y,'slap::.05',.036);L(128.2,130.4,'send time too',Y,'slap::.05',.036);
 /* last will */
 vis.push([130.5,137.0,'will']);mv.push([132.2,132.8,'will:chain_l',[0,0,0]]);mv.push([132.2,132.8,'will:chain_r',[.05,0,0],1]);
 hi.push([133.7,137.0,'will:beacon',Rd,2.2]);L(131.0,133.6,'LAST WILL',Rd,'will::.06',.04);
 ['sphone','stab','slap'].forEach((d,k)=>pk.push([134.3+k*.12,1.0,'broker:core',d,Rd,'env',.3,0,1,k==1?'offline':null]));L(134.8,137.0,'gateway OFFLINE',Rd,'stab::.06',.036);
 tint.push([132.3,137.0,'pub:led_wan','#111827']);
 /* ===== D: both together ===== */
 L(138.5,142.7,'edge gateway',Y,'dgw::.05',.04);
 ['plcs','plcs','plcs'];['dplcs:a_eth_a','dplcs:a_eth_b','dplcs:a_eth_c'].forEach((p,k)=>str(p,'dgw:a_lan',140.2+k*.2,147.9,.9,TL,'dot',.18,.8,1.3));L(140.3,142.7,'OPC UA',TL,'dplcs:plc_b:.62',.042);
 str('dgw:a_wan','cloud',142.8,159.5,1.1,O,'env',.35,1.0);pk.push([143.1,1.0,'dgw:a_wan','cloud',O,'env',.35,0,1,'plant1/line1']);L(143.0,145.1,'MQTT → cloud broker',O,'cloud::.05',.04);
 str('cloud','dphone',145.6,159.5,1.1,O,'env',.3,1.0);L(145.3,147.5,'manager mobile',G,'dphone::.05',.036);
 L(149.2,154.0,'Siemens',W,'dplcs:plc_a:.6',.034);L(149.6,154.0,'Mitsubishi',W,'dplcs:plc_b:.6',.034);L(150.0,154.0,'Delta',W,'dplcs:plc_c:.6',.034);
 ['dplcs:a_eth_a','dplcs:a_eth_b','dplcs:a_eth_c'].forEach((p,k)=>str(p,'dscada:ipc_case',149.3+k*.25,154.2,.9,TL,'dot',.3,1.0,1.3));L(151.2,154.0,'OPC UA → SCADA',TL,'dscada:screen:.32',.038);
 L(154.3,156.6,'MQTT → cloud',O,'cloud::.05',.04);
 vis.push([156.8,207.9,'fw']);vis.push([156.8,207.9,'dsec']);mv.push([156.9,157.5,'dsec:padlock_shackle',[0,.012,0]]);L(157.0,159.5,'PLC not open to internet',G,'dsec::.05',.036);
 /* ===== summary (camera tour) ===== */
 [0,1,2].forEach(k=>str(PL[k],'scada:ipc_case',160.9+k*.25,165.5,.8,TL,'dot',.35,1.1,1.3));vis.push([160.9,165.5,'acore']);
 hi.push([165.5,168.9,'tree:node_machine1',TL,.4]);
 str('pub:a_wan','broker:core',169.0,180.4,1.2,O,'env',.3,1.0);str('broker:core','sphone',169.6,180.4,1.2,O,'env',.3,1.0);
 vis.push([177.7,178.6,'will']);
 /* ===== E: problem ===== */
 L(183.2,187.9,'Line 1 gateway',W,'gw1::.05',.036);L(184.6,187.9,'Line 2 gateway',W,'gw2::.05',.036);L(185.6,195.4,'same broker',O,'ebroker::.05',.04);
 const on=(a,b,k)=>{link.push([a,b,k,G,1]);str(k==='e1'?'gw1:a_wan':'gw2:a_wan','ebroker',a,b,.8,O,'env',.2,.7)};const off=(a,b,k,g)=>{link.push([a,b,k,'#94a3b8',.35]);tint.push([a,b,g+':led_wan','#111827'])};
 on(185.6,188.6,'e1');on(185.6,188.6,'e2');
 on(188.64,191.3,'e1');off(189.8,191.3,'e2','gw2');L(189.9,191.2,'disconnected',Rd,'gw2::.05',.034);
 on(191.34,193.7,'e2');off(191.34,193.7,'e1','gw1');off(188.64,189.8,'e2','gw2');L(192.4,193.6,'disconnected',Rd,'gw1::.05',.034);
 for(let t=193.72,k=0;t<199.5;t+=.75,k++){if(k%2){on(t,t+.75,'e1');off(t,t+.75,'e2','gw2')}else{on(t,t+.75,'e2');off(t,t+.75,'e1','gw1')}}
 L(195.5,199.4,'what will you check first?',Y,'ebroker::.05',.04);
 /* ===== practical / CTA ===== */
 str('dgw:a_wan','cloud',199.6,207.9,1.1,O,'env',.35,1.0);['dplcs:a_eth_a','dplcs:a_eth_b','dplcs:a_eth_c'].forEach((p,k)=>str(p,'dgw:a_lan',199.6+k*.2,207.9,.9,TL,'dot',.18,.8,1.3));
 /* screens */
 const tiles=(c)=>[{n:'Machine A',v:'72.4°',s:'running',c},{n:'Machine B',v:'1500',s:'rpm',c},{n:'Machine C',v:'ON',s:'motor',c}];
 const scr={scada:[[0,{tiles:tiles()}]],bscada:[[0,{tiles:[{n:'Temp',v:'72.4°',s:'°C'},{n:'Speed',v:'1200',s:'rpm'},{n:'Motor',v:'ON'}]}],[55.4,{tiles:[{n:'Temp',v:'72.4°',s:'°C'},{n:'Speed',v:'1500',s:'rpm'},{n:'Motor',v:'ON'}]}],[60.9,{tiles:[{n:'Temp',v:'73.1°',s:'°C'},{n:'Speed',v:'1500',s:'rpm'},{n:'Motor',v:'ON'}]}],[62.2,{tiles:[{n:'Temp',v:'73.8°',s:'°C'},{n:'Speed',v:'1500',s:'rpm'},{n:'Motor',v:'ON'}]}]],
  dscada:[[0,{tiles:tiles()}]],phone:[[0,{rows:[{t:'Line 1  72.4°'},{t:'Line 2  1500 rpm'},{t:'Line 3  ON'}]}]],dphone:[[0,{rows:[{t:'Line 1  72.4°'},{t:'Line 2  1500 rpm'},{t:'Line 3  ON'}]}]],
  sphone:[[0,{rows:[{t:'plant1/line1'},{t:'72.4 °C',big:1}]}],[134.8,{rows:[{t:'gateway'},{t:'OFFLINE',c:'#f87171',big:1}]}],[137,{rows:[{t:'plant1/line1'},{t:'72.4 °C',big:1}]}]],
  stab:[[0,{rows:[{t:'plant1/line1'},{t:'72.4 °C',big:1}]}],[134.9,{rows:[{t:'gateway'},{t:'OFFLINE',c:'#f87171',big:1}]}],[137,{rows:[{t:'plant1/line1'},{t:'72.4 °C',big:1}]}]],
  slap:[[0,{rows:[{t:'Line 2'},{t:'1500 rpm',big:1}]}],[121,{off:1}],[125.4,{title:'New dashboard',rows:[{t:'72.4 °C',big:1}]}],[128.4,{title:'New dashboard',rows:[{t:'72.4 °C',big:1},{t:'10:02:15',c:'#facc15'}]}],[135,{rows:[{t:'gateway'},{t:'OFFLINE',c:'#f87171',big:1}]}],[137,{rows:[{t:'Line 2'},{t:'1500 rpm',big:1}]}]]};
 const tags=[[0,['plant1','line1','temperature']]];
 /* captions (key points + conditions from fact check 247) */
 cap.push([28.3,30.5,'OPC UA = one common language (device must support OPC UA)',TL],[60.0,62.95,'Subscribe → server sends when the value changes',TL],[70.7,72.7,'Bad – when the PLC detects the fault and maps the status',Rd],
  [87.6,89.5,'Broker = the MQTT server in the middle',O],[118.6,119.75,'Exactly once – for that MQTT delivery',G],[121.3,123.3,'Only if the publisher sets the retain flag',O],[133.6,136.4,'Last Will is set when the device connects',Rd],
  [160.9,163.5,'OPC UA – common language for all brands',TL],[163.9,165.1,'Server · Client',TL],[165.5,166.4,'Data as a tree',TL],[166.8,168.3,'Value + quality + time',TL],[169.0,170.7,'MQTT – like YouTube',O],[171.0,173.9,'Broker · Publisher · Subscriber · Topic',O],[174.1,176.0,'QoS 0 · 1 · 2',O],[176.4,177.4,'Retained message',O],[177.7,178.3,'Last Will',Rd],[178.6,180.5,'Edge gateway connects both',Y],
  [195.5,199.4,'What will you check first? Comment below 👇',Y],[199.6,204.5,'Practical OPC UA & MQTT video – coming soon',G]);
 vis.push([0,0,'will']);
 const cam=[K(0,P.A_PA,36),K(1.58,P.A_PA,36,C),K(2.7,P.A_PB,36,C),K(4.0,P.A_PC,36,C),K(5.0,P.A_WIDE,42,1.0),K(5.99,P.A_SC,40,1.0),K(8.24,P.A_PH,40,C),
  K(10.35,P.A_LOW,40,C),K(12.6,P.A_WIDE,42,1.2),K(14.98,P.A_DRV,36,C),K(17.99,P.A_DRV,30,1.2),K(21.35,P.A_WIDE,42,C),
  K(25.58,P.A_LOW,40,C),K(27.58,P.A_WIDE,42,1.4),K(30.69,P.A_PB,40,C),K(31.4,P.A_CORE,40,1.0),K(33.03,P.A_SC,40,1.2),K(36.65,P.A_C,40,C),
  K(39.99,P.B_TREE,40,C),K(43.65,P.B_TREE,40,1.2),K(45.0,P.B_NODE,36,C),K(46.2,P.B_SP,38,1.0),K(47.88,P.B_TREE,42,1.0),
  K(51.53,P.B_TS,40,C),K(53.52,P.B_NODE,36,C),K(54.36,P.B_SP,36,.8),K(56.97,P.B_TS,40,C),K(59.09,P.B_SCR,36,C),K(60.4,P.B_TS,40,.8),
  K(63.05,P.B_CAP,40,C),K(65.13,P.B_Q,34,1.2),K(68.04,P.B_CAP,38,1.0),K(69.96,P.B_Q,32,C),K(72.81,P.B_SEC,40,C),
  K(76.56,P.C_LOW,42,C),K(78.17,P.C_PUB,38,C),K(79.42,P.C_SUB,38,C),K(81.22,P.C_WIDE,42,C),K(83.86,P.C_PUB,38,C),K(86.49,P.C_BRK,38,C),K(89.9,P.C_PUB,38,C),K(92.11,P.C_SUB,38,C),
  K(94.88,P.C_WIDE,42,C),K(96.91,P.C_TAG,40,1.0),K(102.16,P.C_BRK,40,1.0),K(103.5,P.C_SUB,38,C),
  K(106.0,P.C_LOW,42,C),K(107.75,P.C_PB,40,C),K(111.66,P.C_PB,38,C),K(114.97,P.C_SUB,38,C),K(116.85,P.C_PB,40,C),K(118.4,P.C_WIDE,42,1.0),
  K(119.82,P.C_PB,40,C),K(121.13,P.C_BRK,38,1.0),K(123.63,P.C_SUB,38,C),K(126.32,P.C_SUB,32,1.2),K(130.52,P.C_WILL,40,C),K(133.7,P.C_WIDE,42,1.0),
  K(137.1,P.D_WIDE,42,C),K(138.45,P.D_GW,36,C),K(140.17,P.D_L,40,1.0),K(142.77,P.D_CL,40,C),K(145.2,P.D_R,40,1.0),K(148.04,P.D_WIDE,42,C),K(149.13,P.D_L,40,C),K(154.13,P.D_CL,40,C),K(156.77,P.D_WIDE,42,C),
  K(159.6,P.D_WIDE,42,C),K(160.88,P.A_WIDE,42,C),K(163.89,P.A_CORE,40,C),K(165.52,P.B_TREE,42,C),K(166.82,P.B_CAP,40,C),K(168.99,P.C_WIDE,42,C),K(170.98,P.C_BRK,40,C),K(174.09,P.C_PB,40,C),K(176.43,P.C_SUB,38,C),K(177.72,P.C_WILL,40,C),K(178.56,P.D_WIDE,42,C),
  K(181.33,P.E_WIDE,40,C),K(185.5,P.E_CL,38,C),K(188.08,P.E_WIDE,40,1.0),K(193.72,P.E_CL,36,C),K(195.42,P.E_WIDE,40,1.0),K(199.54,P.D_WIDE,42,C),K(205.36,P.D_WIDE,40,3)];
 const all={cam,cap,labels,pk,vis,hi,mv,rot,tint,hide,link,glows,scr,tags,grow};
 const seg=(t0,t1)=>Object.assign({},all,{t0,t1});const S={};const cuts=[0,25.58,51.53,76.56,106.0,137.1,159.6,181.33,207.9].map(c=>Math.round(c*30)/30);for(let i=0;i<cuts.length-1;i++)S['s'+i]=seg(cuts[i],cuts[i+1]);S.test=seg(0,207.9);return S};
