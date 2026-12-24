/* Profibus DP episode shots. Times = ep35.wav (recording-ep35/sentences-long.txt, ChatGPT 211). Intro inserted at 23.45 in assembly. */
window.SHOTS35=function(){const K=(t,v,f,d)=>[t,...v[0],...v[1],f||34,d||1.4];const C=.001;
 const P={L_WIDE:[[.4,2.3,3.2],[0,1.25,-.6]],L_PANEL:[[0,1.55,.55],[0,1.5,-1.0]],L_NEW:[[.3,1.5,-.5],[.25,1.46,-.95]],L_D45:[[.72,1.52,-.55],[.7,1.5,-.95]],L_PLC:[[-1.0,1.5,-.65],[-1.04,1.48,-.95]],L_BOT:[[-1.2,1.3,1.6],[0,1.0,.45]],
  C_CUT:[[40.0,1.045,.13],[40.0,1.006,0]],C_WIDE:[[40,1.25,.8],[40,1,0]],B_WIDE:[[80.05,1.12,1.35],[80.05,1.0,-.05]],B_PLC:[[79.5,1.0,.42],[79.5,.97,-.05]],B_3:[[79.8,1.0,.38],[79.8,.97,-.05]],B_TRAIN:[[79.68,1.1,.55],[79.66,1.06,-.02]],B_ROT:[[79.8,.98,.13],[79.8,.968,-.01]],
  B_RIGHT:[[80.35,1.06,.6],[80.35,1.0,-.05]],K_FRONT:[[121.2,1.05,.2],[121.2,1.038,0]],K_SIDE:[[121.36,1.09,-.16],[121.2,1.04,-.01]],R_WIDE:[[119.8,1.16,.85],[119.8,.97,-.35]]};
 const Y='#facc15',G='#22c55e',B='#3b82f6',Rd='#ef4444',W='#ffffff',Pu='#c084fc';
 /* states */
 const L1=[];const st=(t,o)=>L1.push([t,o]);
 const allP=(a,b,dt,upto,col)=>{const r=[];for(let t=a;t<b;t+=dt)r.push([t,1.4,upto,col||'#38bdf8']);return r.slice(0,8)};
 const lineOK={pulses:allP(0,24,3.2,6)};
 /* hook */
 st(0,{line:{pulses:allP(0,6,1.4,6)}});
 st(6.56,{line:{term:{dN:1},pulses:allP(6.6,16,1.3,4)},labels:[[6.9,10.4,'NEW drive',W,'ldN:led_bf:.03']]});
 st(11.68,{line:{term:{dN:1},bad:['d4','d5'],badBlink:1,pulses:allP(11.7,21,1.3,4)},labels:[[12.2,15,'drive 4',Rd,'ld4:led_bf:.03'],[12.6,15,'drive 5',Rd,'ld5:led_bf:.03']]});
 st(15.26,{line:{term:{dN:1},bad:['d4','d5'],badBlink:1,pulses:allP(15.3,24,1.3,4)},labels:[[18.9,20.5,'address 04',W,'ld4:rot_x1:.03']]});
 /* cable */
 st(23.69,{line:{term:{dN:1},pulses:allP(23.7,32,1.3,4)},labels:[[23.9,32,'PROFIBUS DP',Pu,'pl:drive_panel:-.34']]});
 st(32.16,{labels:[[35.09,39.9,'A — green',G,[40.03,1.03,.0]],[36.3,39.9,'B — red',Rd,[39.97,1.03,.0]],[37.6,39.9,'foil + braid shield',W,[40.16,1.03,0]]]});
 st(39.99,{scope:{}});st(48.48,{scope:{noise:1}});
 /* master / slave / address */
 st(54.86,{bench:{labels:[[55.2,62,'MASTER',Y,'bplc::.03'],[56.9,62,'slave',W,'b3::.03'],[57.2,62,'slave',W,'b4::.03'],[57.5,62,'slave',W,'b5::.03']],pulses:[[60.5,1.2,1,'#38bdf8'],[61.8,1.2,1,'#22c55e',1]]}});
 st(62.92,{bench:{labels:[[64.6,67,'address 03',Y,'b3:rot_x1:.025']],glows:[[64.6,67,'b3:rot_x1','#facc15',.03]]}});
 st(66.3,{bench:{labels:[[66.4,68.4,'03',Y,'b3::.03'],[66.9,68.4,'04',Y,'b4::.03'],[67.4,68.4,'05',Y,'b5::.03']]}});
 /* telegram */
 const blocks=[73.43,77.61,80.55,85.07,89.65,92.45,96.22,104.14];
 st(68.44,{bench:{train:{blocks}}});
 st(99.86,{bench:{train:{blocks},labels:[[100,103.4,'FCS check ✔',G,'b3:led_bf:.035'],[101.9,103.4,'FCS ✖ → discard',Rd,'b3:led_bf:.06']]}});
 st(104.14,{bench:{train:{blocks}}});
 st(106.5,{bench:{train:{blocks,go:106.6,hide:108.2,reply:108.9},labels:[[107.3,108.6,'03 → reply',G,'b3::.03']]}});
 /* polling */
 const poll=[];let pt=112.28;[[2],[3],[1],[2],[3],[1],[2]].forEach(([u])=>{poll.push([pt,1.0,u,'#38bdf8'],[pt+1.0,1.0,u,'#22c55e',1]);pt+=1.6});
 st(112.28,{bench:{pulses:poll.slice(0,8),labels:[[112.3,113.9,'→ 04',B,'b4::.03'],[114,115,'→ 05',B,'b5::.03'],[115.1,117,'→ 03',B,'b3::.03']]}});
 st(117.09,{bench:{pulses:poll.slice(6,14).map((p,i)=>[117.1+i*.5,p[1],p[2],p[3],p[4]])}});
 /* startup */
 st(121.33,{bench:{bad:['b3','b4','b5'],labels:[[121.5,123.3,'Data exchange: waiting',W,'bplc::.03']]}});
 st(123.41,{bench:{bad:['b3','b4','b5'],pulses:[[123.6,1.2,1,'#a855f7'],[124.4,1.4,2,'#a855f7'],[125.2,1.6,3,'#a855f7']],labels:[[124.8,129.6,'1. Parameter',Pu,'bplc::.03'],[126.6,129.6,'watchdog 100 ms',W,'b3::.03'],[127.9,129.6,'ident 0x0A12',W,'b3::.07']]}});
 st(129.75,{bench:{bad:['b3','b4','b5'],pulses:[[130,1.2,1,'#f97316']],labels:[[129.8,136,'2. Config check',Pu,'bplc::.03'],[131.3,136,'slot 1: 16 in',W,'b3:led_bf:.035'],[133.1,136,'slot 2: 8 out',W,'b3:led_bf:.06'],[134.8,136,'same?',Y,'b3:led_bf:.085']]}});
 st(136.1,{bench:{bad:['b5'],pulses:allP(137,139.4,.8,3).map(p=>[p[0],.9,p[2],'#22c55e']),labels:[[136.2,139.4,'✔ match → 3. Data exchange',G,'b3::.03']]}});
 st(139.47,{bench:{bad:['b5'],labels:[[139.5,143.6,'config ✖ → diagnostic',Rd,'b5::.03']],glows:[[141.8,143.6,'bplc:led_error','#ef4444',.03]]}});
 st(143.69,{tia:{mode:'gsd',dialog:1},tiaFull:1});st(146.3,{tia:{mode:'gsd',dialog:1,installed:1},tiaFull:1});st(148.44,{tia:{mode:'gsd',catalog:1,gsdNew:1},tiaFull:1});
 /* watchdog */
 st(151.16,{bench:{pulses:allP(151.2,152.6,.7,1)}});
 st(152.35,{bench:{unplug:{k:'b3',t:153.0},labels:[[153.4,155.4,'no message …',Rd,'b3:led_bf:.035'],[154.3,155.4,'watchdog 100 ms ⏱',Y,'b3:led_bf:.06']]}});
 st(155.4,{bench:{unplug:{k:'b3',t:153.0},bad:['b3'],labels:[[155.4,160.9,'communication fault',Rd,'b3:led_bf:.035'],[156.2,160.9,'→ fault response set in drive',Y,'b3:led_bf:.06']]}});
 /* speed */
 st(160.93,{table:1,bench:{pulses:allP(161,177,1.2,3)}});
 st(166.39,{table:1,bench:{labels:[[166.4,169.5,'1 bit = 83 ns',Y,'b4::.03']]}});
 st(177.21,{bench:{labels:[[177.3,180.6,'1 segment: max 32 devices',Y,'b4::.03']]}});
 st(180.68,{bench:{labels:[[180.7,182.5,'Repeater → next segment',G,'brep::.03']],glows:[[180.7,182.5,'brep','#22c55e',.08]]}});
 /* connector */
 st(182.52,{conn:{labels:[[184.1,185.7,'9-pin D-type (back)',W,[121.2,1.05,-.03]]]}});
 st(191.33,{conn:{on:193.6,off:194.6,labels:[[191.4,195.7,'termination switch',Y,[121.2,1.092,.02]]]}});
 st(195.8,{conn:{refl:[[196.0,0],[198.2,0],[200.4,0]],labels:[[196,204.5,'cable end (no termination)',W,[120.55,1.0,-.35]]]}});
 st(204.67,{conn:{lid:204.7,on:205.6,rglow:[[208.0,210.9,'r_220'],[210.9,214.6,'r_390_top'],[210.9,214.6,'r_390_bot']],labels:[[208.1,210.9,'220 Ω : A–B',Y,[121.2,1.055,.02]],[211,214.6,'390 Ω : fixed level',Y,[121.2,1.055,.02]],[215,222.6,'+5 V from device',G,[121.18,1.07,.02]],[218.1,222.6,'device OFF → no 5 V ✖',Rd,[121.2,1.02,.02]]]}});
 st(222.73,{bench:{labels:[[222.8,228.5,'ON',G,'cn_bplc::.01'],[225.2,228.5,'OFF',W,'cn_b3::.01'],[225.6,228.5,'OFF',W,'cn_b4::.01'],[226,228.5,'ON',G,'cn_b5::.01']]}});
 st(228.62,{conn:{lid:0,on:231.0,labels:[[231.6,236.4,'OUT disconnected ✖',Rd,[121.19,1.0,.02]],[234.5,236.4,'line ends here',Y,[121.2,1.09,.02]]]}});
 /* story solved */
 const badP=allP(236.6,259,1.3,4),okP=allP(264,272.3,1.1,6);
 st(236.55,{line:{term:{dN:1},bad:['d4','d5'],badBlink:1,pulses:badP}});
 st(238.39,{line:{term:{dN:1},bad:['d4','d5'],badBlink:1},labels:[[241.8,246,'switch ON ✖',Rd,'ldN:led_bf:.03']],glows:[[241.8,246,'cn_ldN:term_switch','#ef4444',.025]]});
 st(244.64,{line:{term:{dN:1},bad:['d4','d5'],badBlink:1,pulses:badP},labels:[[246.4,250,'no signal',Rd,'ld4:led_bf:.03']]});
 st(250.17,{line:{term:{dN:1},bad:['d4','d5'],badBlink:1,pulses:[[250.3,1.4,4,'#38bdf8'],[253.4,1.4,4,'#38bdf8']]},labels:[[251,252.4,'→ 04',B,'ld4:led_bf:.03'],[252.4,253.3,'no reply',Rd,'ld4:led_bf:.03'],[253.4,254.4,'→ 05',B,'ld5:led_bf:.03'],[254.5,255.3,'no reply',Rd,'ld5:led_bf:.03'],[255.4,258.9,'watchdog ✖',Rd,'ld4:led_bf:.03']]});
 st(259.3,{line:{termAnim:[['dN',1,0,260.0]],bad:['d4','d5'],badBlink:1},labels:[[260.4,261.7,'OFF ✔',G,'ldN:led_bf:.03']]});
 st(261.75,{line:{bad:['d4','d5'],badBlink:1},labels:[[262,264,'ON (last)',G,'ld5:led_bf:.03']]});
 st(264.08,{line:{pulses:okP},labels:[[266.8,270.4,'Parameter → Config → Data',G,'pl:drive_panel:-.34']]});
 /* summary */
 st(272.33,{line:{pulses:okP}});st(273.41,{scope:{noise:1}});
 st(277.95,{bench:{train:{blocks:[0,0,0,0,0,0,0,0],go:279.2,hide:280.6,reply:280.8}}});
 st(281.9,{bench:{pulses:[[282,1,1,'#a855f7'],[283,1,1,'#f97316'],[284,1,1,'#22c55e']],labels:[[282,283,'Parameter',Pu,'bplc::.03'],[283,284,'Config',Pu,'bplc::.03'],[284,285.2,'Data',G,'bplc::.03']]}});
 st(285.47,{bench:{labels:[[285.5,288.8,'ON',G,'cn_bplc::.01'],[285.5,288.8,'OFF',W,'cn_b3::.01'],[285.5,288.8,'OFF',W,'cn_b4::.01'],[285.5,288.8,'ON',G,'cn_b5::.01']]}});
 st(288.92,{line:{term:{dN:1},bad:['d4','d5'],badBlink:1,pulses:allP(289,293,1.2,4)}});
 /* problem */
 st(293.06,{dim:1,line:{pulses:allP(293.1,311,1.3,6)}});
 st(297.33,{dim:1,line:{bad:['d2','d3'],badBlink:1,pulses:allP(297.4,311,1.3,6)},labels:[[297.6,303.4,'big motor start → bus fault?',Y,'pl:drive_panel:-.34']]});
 st(301.61,{dim:1,line:{pulses:allP(301.7,320,1.3,6)}});
 st(304.07,{line:{pulses:allP(304.1,330,1.3,6)},labels:[[304.2,307.5,'What will you check first?',Y,'pl:drive_panel:-.34']]});
 st(308.33,{line:{pulses:allP(308.4,330,1.3,6)}});
 /* camera */
 const cam=[K(0,P.L_WIDE,44),K(1.06,P.L_PANEL,44,C),K(5.23,P.L_BOT,38,C),K(6.56,P.L_NEW,32,C),K(11.68,P.L_D45,36,C),K(15.26,P.L_PLC,34,C),K(16.32,P.L_PANEL,44,C),K(18.72,P.L_D45,32,C),K(21.11,P.L_WIDE,44,C),
  K(23.69,P.L_PANEL,44,C),K(25.67,P.L_PLC,40,2.5),K(32.16,P.C_WIDE,36,C),K(33.6,P.C_CUT,30,1.4),K(39.99,P.C_CUT,32,C),
  K(54.86,P.B_WIDE,42,C),K(59.0,P.B_PLC,40,1.6),K(62.92,P.B_ROT,30,1.4),K(66.3,P.B_WIDE,42,1.2),
  K(68.44,P.B_TRAIN,36,C),K(99.86,P.B_3,34,C),K(104.14,P.B_TRAIN,36,C),K(106.5,P.B_WIDE,42,1.0),
  K(112.28,P.B_WIDE,42,C),K(121.33,P.B_WIDE,42,C),K(129.75,P.B_3,34,1.2),K(136.1,P.B_WIDE,42,1.2),K(139.47,P.B_RIGHT,36,1.2),
  K(151.16,P.B_3,34,C),K(160.93,P.B_WIDE,42,C),K(177.21,P.B_RIGHT,40,1.4),
  K(182.52,P.K_FRONT,30,C),K(183.7,P.K_SIDE,30,1.0),K(185.8,P.K_FRONT,30,1.0),K(195.8,P.R_WIDE,52,C),K(204.67,P.K_FRONT,28,C),K(222.73,P.B_WIDE,42,C),K(228.62,P.K_FRONT,28,C),
  K(236.55,P.L_PANEL,44,C),K(238.39,P.L_NEW,30,C),K(244.64,P.L_PANEL,44,C),K(246.46,P.L_D45,36,1.2),K(250.17,P.L_PANEL,44,C),K(257.83,P.L_PLC,34,C),K(259.3,P.L_NEW,30,C),K(261.75,P.L_D45,34,C),K(264.08,P.L_PANEL,44,C),K(268,P.L_WIDE,44,2.4),
  K(272.33,P.L_WIDE,44,C),K(273.41,P.C_CUT,32,C),K(277.95,P.B_TRAIN,36,C),K(281.9,P.B_WIDE,42,C),K(288.92,P.L_PANEL,44,C),
  K(293.06,P.L_WIDE,44,C),K(297.33,P.L_PANEL,44,C),K(304.07,P.L_WIDE,44,C),K(308.33,P.L_BOT,38,C),K(310,P.L_WIDE,44,3)];
 const cap=[[15.4,18.4,'Bus fault — drives 4 & 5',Rd],[43.8,47.9,'Data = B − A',Y],[48.6,54.5,'Noise hits both wires → B − A unchanged',G],[118.8,121.2,'Cyclic data exchange',G],
  [156.3,157.95,'Watchdog → comm fault → drive response (not E-stop)',Y],[199.3,204.5,'Reflection → data mixed',Rd],[223,228.4,'Termination: both ends ON, middle OFF',Y],[230.9,236.4,'Switch ON → OUT cable cut',Rd]];
 const all={cam,state:L1,cap};const seg=(t0,t1)=>Object.assign({},all,{t0,t1});
 const S={};const cuts=[0,23.69,54.86,68.44,107.28,121.33,151.16,182.52,204.67,236.55,272.33,311.2].map(c=>Math.round(c*30)/30);for(let i=0;i<cuts.length-1;i++)S['s'+i]=seg(cuts[i],cuts[i+1]);S.test=seg(0,311.2);return S};
