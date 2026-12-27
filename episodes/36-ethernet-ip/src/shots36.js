/* EtherNet/IP episode shots. Times = ep36.wav (recording-ep36/sentences-long.txt, ChatGPT 220). Intro inserted at 24.2 in assembly. */
window.SHOTS36=function(){const K=(t,v,f,d)=>[t,...v[0],...v[1],f||34,d||1.4];const C=.001;
 const P={L_WIDE:[[.8,2.0,3.6],[.2,1.1,-.3]],L_PANEL:[[-.3,1.25,.5],[-.3,1.2,-1.05]],L_SW:[[-.575,1.52,-.75],[-.575,1.5,-1.06]],L_IO:[[-.68,1.27,-.68],[-.68,1.24,-1.05]],L_IO2:[[-.31,1.27,-.68],[-.31,1.24,-1.05]],L_DRV:[[-.55,.9,-.55],[-.55,.86,-1.04]],L_NEW:[[.06,.9,-.6],[.06,.86,-1.04]],L_CAM:[[1.3,1.6,1.4],[1.73,1.35,.5]],L_CONV:[[-.2,1.3,1.8],[.5,.95,.3]],L_HMI:[[-1.05,1.4,-.35],[-1.32,1.32,-.92]],
  C_CUT:[[40,1.06,.25],[40,1.0,0]],C_WIDE:[[40,1.2,.6],[40,1,0]],C_M12:[[40.12,1.05,.25],[40.06,1.0,.09]],B_WIDE:[[80.1,1.06,1.35],[80.1,.98,-.05]],B_SW:[[79.8,1.0,.3],[79.8,.97,-.09]],B_IO:[[80.02,1.0,.28],[80.02,.98,-.08]],B_ROT:[[80.0,.99,.17],[80.0,.985,-.06]],B_PLC:[[79.58,1.0,.3],[79.58,.98,-.08]],B_SWIO:[[79.91,1.01,.42],[79.91,.97,-.08]]};
 const Y='#facc15',G='#22c55e',B='#3b82f6',Rd='#ef4444',W='#ffffff',Pu='#c084fc',O='#f97316';
 const L1=[];const st=(t,o)=>L1.push([t,o]);
 const T0=[0,400,.55];
 /* ---- hook ---- */
 st(0,{line:{traffic:T0,newOn:7.6}});
 st(1.26,{line:{traffic:T0,newOn:7.6},labels:[[1.4,4,'PLC',Y,'lplc::.02',.04],[2.2,4,'remote I/O ×6',W,'lio3::.02',.04],[3,4,'drive ×4',W,'ld2::.02',.04]]});
 st(4.16,{line:{traffic:T0,newOn:7.6},labels:[[4.5,7.4,'Ethernet switch',Y,'lsw::.02',.04]]});
 st(7.5,{line:{traffic:T0,newOn:7.8},labels:[[8,10,'+2 new drives',G,'ldn1::.02',.045]]});
 st(9.1,{line:{traffic:T0},labels:[[9.2,10.2,'+ camera',G,'lcam::.03',.045]]});
 st(10.25,{line:{traffic:T0}});
 st(11.52,{line:{traffic:T0,fault:[['lio1',12.2,15.4]],stops:[[14.6,15.5]]},labels:[[12.4,15.4,'connection fault',Rd,'lio1:led_net:.02',.04]]});
 st(14.46,{line:{traffic:T0,fault:[['lio1',12.2,15.4]],stops:[[14.6,15.5]]}});
 st(15.42,{line:{traffic:T0,stops:[[14.6,15.5]]},labels:[[15.6,17.2,'OK again',G,'lio1:led_net:.02',.04]]});
 st(17.42,{line:{traffic:T0,stops:[[14.6,15.5]]},labels:[[17.5,18.9,'HMI slow…',Y,'lhmi::.03',.045]]});
 st(19.02,{line:{traffic:T0,stops:[[14.6,15.5]]},glows:[[19.1,20.1,'lio1:a_port_1',Y,.03]],labels:[[19.1,20.1,'new cable',W,'lio1:a_port_1:.03',.04]]});
 st(20.2,{line:{traffic:T0,stops:[[14.6,15.5]]},glows:[[20.3,21.5,'lsw:a_p2',Y,.03]],labels:[[20.3,21.5,'new port',W,'lsw:a_p2:.03',.04]]});
 st(21.68,{line:{traffic:T0,stops:[[14.6,15.5]]},labels:[[21.8,22.9,'192.168.1.20 ✔',G,'lio1::.02',.04],[22,22.9,'192.168.1.21 ✔',G,'lio2::.06',.04]]});
 st(23.03,{line:{traffic:T0,fault:[['lio1',23.2,24.3]],stops:[[14.6,15.5],[23.3,24.3]]},labels:[[23.2,24.2,'fault again',Rd,'lio1:led_net:.02',.04]]});
 /* ---- what EtherNet/IP is ---- */
 const BC=[24.3,120,.9];
 st(24.3,{bench:{cyc:BC},labels:[[24.5,29.3,'EtherNet/IP',Y,'bsw::.05',.05]]});
 st(29.44,{bench:{cyc:BC},labels:[[29.6,33.2,'Ethernet cable',W,'bdr:a_port_enet:.05',.04],[30.6,33.2,'switch',W,'bsw::.03',.04],[31.6,33.2,'IP address',W,'bio::.03',.04]]});
 st(33.47,{bench:{cyc:BC},labels:[[34,38.7,'CIP',Pu,'bsw::.05',.06]]});
 /* ---- cable ---- */
 st(39.16,{cab:{}});st(40.93,{cab:{fade:41.1},labels:[[41.6,43.5,'RJ45',W,[39.79,1.03,0],.045],[42.4,43.5,'4 twisted pairs',Y,[40.0,1.03,0],.045]]});
 st(43.62,{cab:{fade:41.1},labels:[[43.9,50.2,'M12 connector',Y,[40.06,1.025,.09],.05],[44.7,50.2,'shielded cable',W,[40.12,1.03,0],.045]]});
 /* ---- IP address ---- */
 st(50.33,{bench:{cyc:BC},labels:[[50.5,52.2,'IP address',Y,'bio::.03',.05]]});
 st(52.33,{bench:{cyc:BC,rot:[55.2,[0,2,0]]},labels:[[52.6,55,'100',W,'bio:rot_100:.022',.03],[52.9,55,'10',W,'bio:rot_10:.022',.03],[53.2,55,'1',W,'bio:rot_1:.022',.03]]});
 st(55.08,{bench:{cyc:BC,rot:[55.2,[0,2,0]]},labels:[[56.8,57.9,'0 · 2 · 0 → 20',Y,'bio:rot_10:.024',.035]]});
 st(57.95,{bench:{cyc:BC,rot:[0,[0,2,0]]},labels:[[58.1,61.2,'192.168.1.20',Y,'bio::.03',.055]]});
 st(61.34,{bench:{cyc:BC,rot:[0,[0,2,0]]},labels:[[61.5,65.2,'or BOOTP / DHCP server',W,'bio::.03',.045]]});
 st(65.42,{bench:{cyc:[65.42,66.6,.9],rot:[0,[0,2,0]],fault:[['bio',66.8,69.5],['bdr',66.8,69.5]]},labels:[[65.6,69.4,'192.168.1.20',Rd,'bio::.03',.045],[65.9,69.4,'192.168.1.20',Rd,'bdr::.03',.045]]});
 /* ---- scanner / adapter / EDS ---- */
 st(69.6,{bench:{cyc:BC,rot:[0,[0,2,0]]},labels:[[69.8,73.4,'SCANNER',Y,'bplc::.03',.05]]});
 st(71.26,{bench:{cyc:BC,rot:[0,[0,2,0]]},labels:[[69.8,73.4,'SCANNER',Y,'bplc::.03',.045],[71.4,73.4,'ADAPTER',G,'bio::.03',.045],[71.8,73.4,'ADAPTER',G,'bdr::.03',.045]]});
 st(73.53,{tia:{mode:'eds',prog:0},tiaFull:1});st(74.3,{tia:{mode:'eds',prog:.5},tiaFull:1});st(75.4,{tia:{mode:'eds',prog:1,sel:'file'},tiaFull:1});
 /* ---- Forward Open ---- */
 const FO=[[83.2,1.0,'bplc',B,true],[84.2,1.0,'bio',B,false]];
 st(82.81,{bench:{rot:[0,[0,2,0]],pulses:FO},labels:[[83.2,86.6,'Forward Open',B,'bsw::.05',.05]]});
 st(86.82,{bench:{rot:[0,[0,2,0]],pulses:[[87,1,'bplc',B,true],[88,1,'bio',B,false]]}});
 st(88.92,{bench:{rot:[0,[0,2,0]],pulses:[[89,1,'bplc',B,true],[90,1,'bio',B,false]]},labels:[[89.2,92,'bytes · every 10 ms',W,'bsw::.05',.045]]});
 st(92.18,{bench:{rot:[0,[0,2,0]],pulses:[[92.3,1,'bio',G,true],[93.3,1,'bplc',G,false]],cyc:[94.3,120,.9]},labels:[[92.4,94.5,'OK ✔',G,'bio::.03',.05]]});
 /* ---- explicit ---- */
 const EX=[[100.8,1,'bplc',B,true],[101.8,1,'bdr',B,false],[104.2,1,'bdr',G,true],[105.2,1,'bplc',G,false]];
 st(95.16,{bench:{rot:[0,[0,2,0]],cyc:[95.16,97.5,.9]}});
 st(97.54,{bench:{rot:[0,[0,2,0]],pulses:EX},labels:[[97.7,100.6,'EXPLICIT',B,'bsw::.05',.05]]});
 st(100.66,{bench:{rot:[0,[0,2,0]],pulses:EX},labels:[[100.8,104,'read: Accel Time ?',B,'bdr::.03',.045],[104.2,105.4,'Accel Time = 5.0 s',G,'bdr::.03',.045]]});
 st(105.54,{bench:{rot:[0,[0,2,0]],pulses:[[106,1,'bplc',B,true],[107,1,'bdr',B,false],[108.2,1,'bdr',G,true],[109.2,1,'bplc',G,false]]},labels:[[105.7,110.8,'TCP 44818',B,'bsw::.05',.055]]});
 /* ---- implicit ---- */
 const IM=[110.96,124.4,.6];
 st(110.96,{bench:{rot:[0,[0,2,0]],cyc:IM},labels:[[111.1,114.2,'IMPLICIT = I/O data',G,'bsw::.05',.05]]});
 st(114.36,{bench:{rot:[0,[0,2,0]],cyc:IM},labels:[[114.5,117.6,'sensor input',W,'bio::.03',.04],[115.4,117.6,'speed · start',W,'bdr::.03',.04]]});
 st(118.1,{bench:{rot:[0,[0,2,0]],cyc:IM},labels:[[118.3,121.9,'no request – sent every time',G,'bsw::.05',.045]]});
 st(122.03,{bench:{rot:[0,[0,2,0]],cyc:IM},labels:[[122.1,124.3,'UDP 2222',G,'bsw::.05',.055]]});
 /* ---- RPI ---- */
 st(124.48,{tia:{mode:'rpi',sel:'rpi'},tiaFull:1});
 st(128.39,{bench:{rot:[0,[0,2,0]],cyc:[128.39,135.7,1.0]},labels:[[128.6,132.7,'PLC → output every 10 ms',G,'bplc::.03',.04],[132.8,135.6,'adapter → input every 10 ms',G,'bio::.03',.04]]});
 /* ---- timeout ---- */
 st(135.72,{bench:{rot:[0,[0,2,0]],cyc:[135.72,141.3,1.0]},labels:[[137.5,140.6,'timeout = RPI × multiplier',Y,'bio::.03',.045]]});
 st(140.75,{bench:{rot:[0,[0,2,0]],cyc:[140.75,141.3,1.0],unplug:141.3,fault:[['bio',142.6,150.9]]},labels:[[141.6,143.9,'no packet…',Rd,'bio::.03',.045],[142.7,143.9,'connection fault',Rd,'bio:led_net:.02',.04]]});
 st(144.03,{tia:{mode:'tree',fault:1,sel:'io1'},tiaFull:1});
 st(147.16,{tia:{mode:'outcfg',sel:'mode'},tiaFull:1});
 /* ---- multicast ---- */
 const MC=[151.0,172.6,1.3];
 st(150.9,{bench:{rot:[0,[0,2,0]],mc:MC},labels:[[151,153.6,'PRODUCER',Pu,'bio::.03',.045],[152,153.6,'CONSUMER',W,'bplc::.03',.045]]});
 st(153.96,{bench:{rot:[0,[0,2,0]],mc:MC},labels:[[154,156.3,'producer → consumer',Pu,'bsw::.05',.045]]});
 st(156.34,{bench:{rot:[0,[0,2,0]],mc:MC},labels:[[156.4,160.1,'MULTICAST: one packet → group',Pu,'bsw::.05',.045]]});
 st(160.75,{bench:{rot:[0,[0,2,0]],mc:MC,flood:[160.75,172.6]},labels:[[160.9,165.4,'unmanaged: copy to every port',Rd,[79.68,.94,-.05],.04]]});
 st(165.97,{bench:{rot:[0,[0,2,0]],mc:MC,flood:[160.75,172.6]},labels:[[166,168.9,'camera',W,'bcam::.03',.04],[166.5,168.9,'HMI',W,'bhmi::.03',.04],[167,168.9,'drive',W,'bdr::.03',.04]]});
 st(169.06,{bench:{rot:[0,[0,2,0]],mc:[169.06,172.6,.55],flood:[160.75,172.6],video:[169.06,172.6]},labels:[[169.2,171.9,'traffic on every port ↑',Rd,'bsw::.05',.045]]});
 st(172.68,{bench:{rot:[0,[0,2,0]],mc:[172.68,183.6,1.0],managed:173.0},labels:[[173.2,177.1,'managed switch · IGMP snooping ON',G,[79.68,.94,-.05],.04]]});
 st(177.73,{tia:{mode:'rpi',sel:'conn',unicast:1},tiaFull:1});
 st(180.89,{bench:{rot:[0,[0,2,0]],mc:[180.89,183.6,1.0,1]},labels:[[181,183.2,'UNICAST → only the PLC that asked',G,[79.68,.94,-.05],.045]]});
 /* ---- story solved ---- */
 const SL=[183.7,219.5,.5],ST=[[205.1,209.5]];
 st(183.7,{line:{traffic:SL}});
 st(185.4,{line:{traffic:SL,mc:[185.4,211.7,.8],stops:ST},labels:[[185.6,189.5,'multicast · RPI 10 ms',Pu,'lsw::.03',.04]]});
 st(189.71,{line:{traffic:SL,mc:[185.4,211.7,.8],stops:ST},labels:[[189.8,191.1,'unmanaged',Rd,'lsw::.03',.045]]});
 st(191.42,{line:{traffic:SL,mc:[191.42,211.7,.45],stops:ST},labels:[[191.6,194.5,'+2 drives → more multicast',Pu,'ldn1::.02',.04]]});
 st(194.94,{line:{traffic:SL,mc:[191.42,211.7,.45],video:[194.94,216],stops:ST},labels:[[195.1,196.9,'camera video',O,'lcam::.03',.045]]});
 st(197.37,{line:{traffic:SL,mc:[191.42,211.7,.45],video:[194.94,216],stops:ST},glows:[[197.4,198.8,'lsw',Rd,.09]],labels:[[197.5,198.8,'switch buffer full',Rd,'lsw::.03',.045]]});
 st(198.87,{line:{traffic:SL,mc:[191.42,211.7,.45],video:[194.94,216],drop:[198.9,206.5],stops:ST},labels:[[198.9,200.2,'packet dropped ✖',Rd,'lsw::.03',.045]]});
 st(200.32,{line:{traffic:SL,mc:[191.42,211.7,.45],video:[194.94,216],drop:[198.9,206.5],stops:ST},labels:[[200.4,203.5,'no packet before timeout',Rd,'lio1::.02',.04]]});
 st(203.92,{line:{traffic:SL,mc:[191.42,211.7,.45],video:[194.94,216],drop:[198.9,206.5],fault:[['lio1',203.95,209.5]],stops:ST},labels:[[204,205,'connection fault',Rd,'lio1:led_net:.02',.04]]});
 st(205.09,{line:{traffic:SL,mc:[191.42,211.7,.45],video:[194.94,216],drop:[198.9,206.5],fault:[['lio1',203.95,209.5]],stops:ST}});
 st(206.5,{line:{traffic:SL,mc:[191.42,211.7,.45],video:[194.94,216],drop:[198.9,206.5],fault:[['lio1',203.95,209.5]],stops:ST,pulses:[[206.7,1.2,'lplc',B,true],[207.9,1.2,'lio1',B,false]]},labels:[[206.7,209.1,'Forward Open again',B,'lsw::.03',.045]]});
 st(209.46,{line:{traffic:SL,mc:[191.42,211.7,.45],video:[194.94,216],stops:ST},labels:[[209.6,211,'OK – until next time',Y,'lio1::.02',.04]]});
 st(211.76,{line:{traffic:SL,video:[194.94,216],stops:ST}});
 st(213.4,{tia:{mode:'rpi',sel:'conn',unicast:1},tiaFull:1});
 st(215.74,{line:{traffic:SL,fix:216.2,stops:ST},labels:[[216.4,217.6,'camera → own network',G,'lcam::.03',.045]]});
 st(217.98,{line:{traffic:SL,fix:0,stops:ST},labels:[[218.1,219.4,'line OK',G,'lplc::.02',.045]]});
 /* ---- summary ---- */
 st(219.88,{bench:{rot:[0,[0,2,0]],cyc:[219.88,255,.9]},labels:[[220.6,223.3,'IP = Industrial Protocol',Y,'bsw::.05',.045]]});
 st(223.67,{bench:{rot:[0,[0,2,0]],cyc:[219.88,255,.9]},labels:[[223.7,225.7,'CIP',Pu,'bsw::.05',.055]]});
 st(225.78,{bench:{rot:[0,[0,2,0]],cyc:[219.88,255,.9]},labels:[[226,231,'IP: rotary switch · BOOTP · DHCP',W,'bio::.03',.04]]});
 st(231.36,{bench:{rot:[0,[0,2,0]],cyc:[219.88,255,.9]},labels:[[231.4,233.4,'SCANNER',Y,'bplc::.03',.045],[231.6,233.4,'ADAPTER',G,'bio::.03',.045]]});
 st(233.77,{tia:{mode:'eds',prog:1,sel:'file'},tiaFull:1});
 st(236.01,{bench:{rot:[0,[0,2,0]],pulses:[[236.2,.9,'bplc',B,true],[237.1,.9,'bio',B,false]]},labels:[[236.1,238,'Forward Open',B,'bsw::.05',.045]]});
 st(238.49,{bench:{rot:[0,[0,2,0]],pulses:[[238.6,.8,'bplc',B,true],[239.4,.8,'bdr',B,false],[240.2,.6,'bdr',G,true],[240.8,.5,'bplc',G,false]]},labels:[[238.6,241.2,'explicit · TCP 44818',B,'bsw::.05',.045]]});
 st(241.52,{bench:{rot:[0,[0,2,0]],cyc:[241.52,245.4,.6]},labels:[[241.6,245.3,'implicit · UDP 2222 · every RPI',G,'bsw::.05',.04]]});
 st(245.45,{bench:{rot:[0,[0,2,0]],unplug:245.5,fault:[['bio',246,248.9]]},labels:[[246,248.6,'timeout → connection fault',Rd,'bio::.03',.045]]});
 st(248.95,{bench:{rot:[0,[0,2,0]],managed:0,mc:[248.95,255,1.0]},labels:[[249,254.6,'unicast  ·  IGMP snooping',G,[79.68,.94,-.05],.045]]});
 /* ---- problem ---- */
 st(255.14,{dim:1,line:{traffic:[255,280,.5]}});
 st(256.41,{line:{traffic:[255,280,.5]},labels:[[256.6,260.3,'PLC + drive: OK',G,'ld1::.02',.045]]});
 st(260.61,{line:{traffic:[255,280,.5],fault:[['ld1',263.5,266.6]]},labels:[[260.8,266.5,'laptop on this switch →',Y,'lsw::.03',.04],[263.5,266.5,'drive fault?',Rd,'ld1:led_fault:.02',.04]]});
 st(266.7,{line:{traffic:[255,280,.5]},labels:[[266.8,270.9,'What will you check first?',Y,'lsw::.05',.05]]});
 st(271.07,{line:{traffic:[255,280,.5]}});
 /* ---- camera ---- */
 const cam=[K(0,P.L_WIDE,44),K(1.26,P.L_PANEL,44,C),K(4.16,P.L_SW,36,C),K(7.5,P.L_NEW,36,C),K(9.1,P.L_CAM,40,C),K(10.25,P.L_PANEL,44,C),K(11.52,P.L_IO,38,C),K(14.46,P.L_CONV,42,C),K(15.42,P.L_IO,38,C),K(17.42,P.L_HMI,40,C),K(19.02,P.L_IO,38,C),K(20.2,P.L_SW,36,C),K(21.68,P.L_IO,40,C),K(23.03,P.L_IO,38,C),
  K(24.3,P.B_WIDE,42,C),K(29.44,P.B_WIDE,42,C),K(33.47,P.B_SWIO,38,1.4),
  K(39.16,P.C_WIDE,36,C),K(40.93,P.C_CUT,30,1.4),K(43.62,P.C_M12,30,1.4),K(47.04,P.C_WIDE,34,1.6),
  K(50.33,P.B_IO,32,C),K(52.33,P.B_ROT,26,1.2),K(57.95,P.B_IO,32,1.0),K(61.34,P.B_IO,34,C),K(65.42,P.B_WIDE,42,C),
  K(69.6,P.B_PLC,36,C),K(71.26,P.B_WIDE,42,1.2),
  K(82.81,P.B_WIDE,42,C),K(86.82,P.B_SWIO,38,1.4),K(92.18,P.B_WIDE,42,1.2),
  K(95.16,P.B_WIDE,42,C),K(100.66,P.B_WIDE,40,1.2),K(105.54,P.B_SW,36,1.2),
  K(110.96,P.B_WIDE,42,C),K(114.36,P.B_SWIO,38,1.2),K(118.1,P.B_WIDE,42,1.2),
  K(128.39,P.B_WIDE,42,C),K(135.72,P.B_IO,34,C),K(140.75,P.B_SWIO,38,1.2),
  K(150.9,P.B_WIDE,42,C),K(156.34,P.B_SW,38,1.2),K(160.75,P.B_SW,36,C),K(165.97,P.B_WIDE,42,1.2),K(172.68,P.B_SW,36,C),K(180.89,P.B_WIDE,42,C),
  K(183.7,P.L_WIDE,44,C),K(185.4,P.L_PANEL,44,C),K(189.71,P.L_SW,36,C),K(191.42,P.L_NEW,38,C),K(194.94,P.L_CAM,40,C),K(197.37,P.L_SW,36,C),K(200.32,P.L_IO,38,C),K(205.09,P.L_CONV,42,C),K(206.5,P.L_SW,36,C),K(209.46,P.L_IO,38,C),K(211.76,P.L_PANEL,44,C),K(215.74,P.L_CAM,40,C),K(217.98,P.L_WIDE,44,C),
  K(219.88,P.B_WIDE,42,C),K(223.67,P.B_SWIO,38,1.0),K(225.78,P.B_ROT,28,C),K(227.8,P.B_IO,34,1.2),K(231.36,P.B_WIDE,42,C),K(236.01,P.B_WIDE,42,C),K(238.49,P.B_WIDE,42,C),K(241.52,P.B_SWIO,38,C),K(245.45,P.B_IO,34,C),K(248.95,P.B_SW,36,C),
  K(255.14,P.L_PANEL,44,C),K(256.41,P.L_DRV,40,C),K(260.61,P.L_PANEL,44,C),K(266.7,P.L_WIDE,44,C),K(271.07,P.L_WIDE,44,C),K(272,P.L_CONV,42,3)];
 const cap=[[12.4,15.3,'Connection fault – line stops',Rd],[27.97,29.3,'IP = Industrial Protocol (not Internet)',Y],[37.01,38.7,'CIP = Common Industrial Protocol',Pu],[46.8,50.2,'Shielded cable / M12 → noise & vibration',W],[65.6,69.4,'Same IP on two devices → both drop out',Rd],
  [86.82,88.8,'Forward Open = open the connection',B],[105.6,108.0,'Explicit message · TCP port 44818',B],[122.1,124,'Implicit I/O · UDP port 2222',G],[126.7,128.3,'RPI = Requested Packet Interval',Y],[144.1,146.8,'Module Fault 16#0203 – connection timed out',Rd],[160.9,165.4,'Unmanaged switch floods multicast to every port',Rd],[172.8,177.1,'IGMP snooping → only ports that asked',G],[213.4,217.5,'Fix: unicast connections + camera on its own network',G]];
 const all={cam,state:L1,cap};const seg=(t0,t1)=>Object.assign({},all,{t0,t1});
 const S={};const cuts=[0,24.3,50.33,82.81,110.96,135.72,160.75,183.7,211.76,236.01,273.7].map(c=>Math.round(c*30)/30);for(let i=0;i<cuts.length-1;i++)S['s'+i]=seg(cuts[i],cuts[i+1]);S.test=seg(0,273.7);return S};
