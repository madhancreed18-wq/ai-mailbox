/* EP29 3D segments. Times are narration seconds (sentences-fixed.txt). cam key: [t, x,y,z, lx,ly,lz, fov, moveDur] */
window.SHOTS29=function(wp,wpo){
 const v=(n,a)=>wp(n,a);wpo=wpo||wp;
 const pS=v('door_pb_start'),pT=v('door_pb_stop'),pL=v('door_lamp_run'),plc=v('plc29m'),co=v('contol29m');
 const X0=v('plc29m','t_X0'),X1=v('plc29m','t_X1'),X2=v('plc29m','t_X2'),Y0=v('plc29m','t_Y0'),Y1=v('plc29m','t_Y1');
 const LX1=v('plc29m','led_x1'),O95=v('contol29m','t_95'),A1=v('contol29m','t_A1');
 const nc11=wpo('door_pb_stop','t_11'),no13=wpo('door_pb_start','t_13');
 const M=[.72,.68,.18];
 const K=(t,p,l,fov,dur)=>[t,p[0],p[1],p[2],l[0],l[1],l[2],fov||30,dur||1.6];
 const add=(a,b)=>a.map((x,i)=>x+b[i]);
 const wide=[.32,1.08,2.05],wideL=[.22,.92,0];
 const doorFront=add(pS,[.06,.03,.42]),doorL=add(pS,[.065,0,0]);
 const plcCam=add(plc,[.09,.02,.2]),plcL=add(plc,[.004,0,0]);
 const coCam=add(co,[.1,.03,.24]),coL=add(co,[0,0,0]);
 const motCam=[.95,.86,.75],motL=M;
 const inside=[0,1.0,1.25],insideL=[-.05,.98,-.05];
 // door rear: door open -1.95 => inner side faces +x; blocks at door-local z<0
 const rearL=add(nc11,[0,.02,0]),rearCam=add(nc11,[.33,.06,.13]);const ncCam=add(nc11,[.14,.03,.055]);
 const RUN={x0:0,x1:1,x2:1,y0:1,y1:1,cont:1,lamp:1};
 return {
 intro:{t0:0,t1:21.58,cam:[K(0,[.5,1.15,2.4],[.2,.95,0],30),K(5.6,doorFront,doorL,30,2.2),K(11.0,[.9,1.05,1.55],[.33,.85,.05],30,1.6),K(17.3,inside,insideL,32,1.4),K(19.6,plcCam,plcL,30,1.6)],
  door:[[0,0],[16.0,0],[17.6,1]],spin:[[0,0],[11.9,1],[16.2,0]],
  state:[[0,{}],[11.6,{pressStart:1}],[11.9,{x0:1,y0:1,y1:1,cont:1,lamp:1}],[12.4,RUN],[16.2,{x1:1,x2:1}]],
  callouts:[[6.2,10.8,'door_pb_start','START',-1.1,.5,'#22c55e'],[6.6,10.8,'door_pb_stop','STOP',.6,.5,'#ef4444'],[7.0,10.8,'door_lamp_run','MOTOR RUN lamp',.5,.45],[12.2,16.6,M,'Motor running',.35,.55,'#22c55e'],[19.9,21.5,'plc29m:led_x1','X1 = ?',.45,.4,'#ef4444']]},
 req:{t0:76.9,t1:92.91,cam:[K(76.9,[.5,1.15,2.3],[.2,.95,0],30),K(79.6,doorFront,doorL,30,1.6),K(82.9,coCam,coL,30,1.2),K(84.9,motCam,motL,30,.7),K(86.0,[.85,1.1,1.75],[.28,.9,.05],30,1.4),K(90.7,coCam,coL,30,1.2)],
  door:[[76.9,0],[81.9,0],[83.0,1],[84.6,1],[85.5,0],[89.9,0],[90.6,1]],spin:[[0,0],[85.9,1],[89.6,0],[90.2,1],[91.7,0]],
  state:[[76.9,{x1:1,x2:1}],[85.6,{x1:1,x2:1,pressStart:1}],[85.9,RUN],[86.4,RUN],[89.4,Object.assign({},RUN,{pressStop:1,x1:0})],[89.7,{x1:0,x2:1}],[90.0,{x1:1,x2:1}],[90.2,RUN],[91.5,{x1:1,x2:0,trip:1}]],
  callouts:[[79.9,82.0,'door_pb_start','START',-1.1,.5,'#22c55e'],[80.3,82.0,'door_pb_stop','STOP',.6,.5,'#ef4444'],[83.2,84.4,'contol29m:t_A1','Contactor',.5,.5],[83.5,84.4,'contol29m:ol_dial','Overload relay',.5,-.4],[84.6,85.6,M,'Motor',.4,.5],[86.4,89.2,'door_lamp_run','Running lamp',.5,.4,'#22c55e'],[91.4,92.8,'contol29m:ol_dial','Overload TRIP',.5,.3,'#ef4444']]},
 io:{t0:92.91,t1:105.91,cam:[K(92.91,inside,insideL,32),K(94.0,add(X1,[.07,0,.15]),add(X1,[.0,0,0]),28,1.2),K(98.4,add(Y0,[.07,.0,.15]),add(Y0,[0,0,0]),28,1.0),K(102.3,inside,insideL,34,1.4)],
  door:[[0,1]],spin:[[0,0]],state:[[92.9,{x1:1,x2:1}],[100.9,{x1:1,x2:1,y1:1,lamp:1}],[102,{x1:1,x2:1}]],
  glow:[[94.2,105.9,['w29_t_X0']],[95.4,105.9,['w29_t_X1']],[96.9,105.9,['w29_t_X2','w29_t_96']],[98.8,105.9,['w29_t_Y0','w29_t_A1']],[100.9,105.9,['w29_t_Y1']]],
  callouts:[[94.24,102.2,'plc29m:t_X0','X0 = START',.5,.45,'#22c55e'],[95.42,102.2,'plc29m:t_X1','X1 = STOP',.55,.15,'#ef4444'],[96.92,102.2,'plc29m:t_X2','X2 = Overload',.6,-.15],[98.78,102.2,'plc29m:t_Y0','Y0 = Contactor',.55,.1,'#38bdf8'],[100.94,102.2,'plc29m:t_Y1','Y1 = Lamp',.55,-.2,'#38bdf8']]},
 nc:{t0:105.91,t1:120.0,cam:[K(105.91,rearCam,rearL,30),K(107.4,ncCam,nc11,26,1.2),K(110.0,add(LX1,[.05,.01,.12]),LX1,26,1.0),K(113.6,ncCam,nc11,26,1.0),K(115.3,add(O95,[.05,.02,.13]),O95,26,1.0),K(118.0,add(LX1,[.05,.01,.12]),LX1,26,1.0)],
  door:[[0,1]],spin:[[0,0]],
  state:[[105.9,{x1:1,x2:1}],[111.0,{x1:0,x2:1,pressStop:1}],[111.8,{x1:1,x2:1}],[112.3,{x1:0,x2:1}],[115.0,{x1:1,x2:1}]],
  glow:[[107.7,110.0,['w29_door_pb_stop_t_11','w29_door_pb_stop_t_12']],[112.3,115.0,['w29_door_pb_stop_t_12'],'#ef4444'],[115.5,118.0,['w29_t_96','w29_t_95']],[118.1,120,['w29_t_X1']]],
  callouts:[[107.8,109.6,'door_pb_stop:t_11','NC  11-12',.35,.5,'#ef4444'],[110.0,112.2,'plc29m:led_x1','Normal: X1 ON',.45,.35,'#22c55e'],[111.0,112.2,'plc29m:led_x1','Press STOP: X1 OFF',.45,-.1,'#ef4444'],[112.4,115.0,'door_pb_stop:t_12','Wire cut = OFF = safe',.3,.45,'#ef4444'],[115.7,117.9,'contol29m:t_95','95-96 NC',.4,.4,'#ef4444'],[118.1,120,'plc29m:led_x1','X1 = ON normally',.45,.35,'#facc15']]},
 /* split-screen right halves (960x1080): follow the simulator clip */
 sim14:{t0:246.2,t1:272.0,half:1,cam:[K(246.2,[.05,1.08,1.0],[-.07,1.0,0],34),K(251.5,add(LX1,[.05,.01,.14]),LX1,28,1.4),K(255.6,ncCam,nc11,28,1.2),K(260.0,add(LX1,[.05,.01,.14]),LX1,28,1.2),K(266.5,[.05,1.08,1.0],[-.07,1.0,0],34,1.2)],
  door:[[0,1]],spin:[[0,0]],state:[[246.2,{x1:1,x2:1}]],
  glow:[[255.8,259.8,['w29_door_pb_stop_t_11','w29_door_pb_stop_t_12']],[260.0,266,['w29_t_X1']]],
  callouts:[[251.0,255.4,'plc29m:led_x1','Real panel: X1 = ON',.4,.35,'#22c55e'],[256,259.8,'door_pb_stop:t_11','STOP = NC',.3,.5,'#ef4444'],[264.0,266.3,'plc29m:led_x1','NC contact in program -> OPEN',.2,-.2,'#ef4444'],[267.6,271.8,'contol29m:t_A1','Motor never starts',.3,.4,'#ef4444']]},
 sim15:{t0:272.0,t1:315.46,half:1,cam:[K(272,[.05,1.08,1.0],[-.07,1.0,0],34),K(287.4,add(LX1,[.05,.01,.14]),LX1,28,1.2),K(296.0,[.75,1.15,1.6],[.3,.92,.05],32,1.4),K(306.6,[.6,1.12,1.4],[.15,.95,.05],32,1.2)],
  door:[[0,1],[295.0,1],[296.0,0]],spin:[[0,0],[297.0,1],[308.0,0]],
  state:[[272,{}],[288.6,{x1:1}],[291.9,{x1:1,x2:1}],[296.8,Object.assign({},RUN,{x0:1,pressStart:1})],[297.0,Object.assign({},RUN,{x0:1})],[299.4,RUN],[307.9,{x1:0,x2:1,pressStop:1}],[308.6,{x1:0,x2:1}],[312.0,{x1:1,x2:1}]],
  glow:[[288.6,291,['w29_t_X1']],[291.9,294,['w29_t_X2']],[297,307.8,['w29_t_Y0','w29_t_A1','w29_t_Y1']]],
  callouts:[[288.8,291.4,'plc29m:led_x1','X1 ON',.4,.35,'#22c55e'],[292.0,294.5,'plc29m:led_x2','X2 ON',.4,-.1,'#22c55e'],[297.5,306.5,M,'Motor running',.3,.55,'#22c55e'],[301,306.5,'door_lamp_run','Lamp ON',.4,.35,'#22c55e'],[308.2,311.4,M,'STOP -> motor OFF',.3,.55,'#ef4444'],[312.2,315.3,'door_pb_stop','Release STOP -> still OFF',.2,.5]]},
 sim16:{t0:315.46,t1:330.74,half:1,cam:[K(315.46,[.75,1.12,1.6],[.3,.92,.05],32),K(317.6,add(O95,[.06,.03,.16]),O95,28,1.2),K(322.0,[.75,1.12,1.6],[.3,.92,.05],32,1.2),K(328.3,[.75,1.12,1.6],[.28,.92,.05],32,1)],
  door:[[0,1],[321.0,1],[322.0,0]],spin:[[0,1],[317.2,0],[329.1,1]],
  state:[[315.46,RUN],[317.0,{x1:1,x2:0,trip:1}],[324.6,{x1:1,x2:1}],[328.9,Object.assign({},RUN,{x0:1,pressStart:1})],[329.4,RUN]],
  glow:[[317.0,324,['w29_t_96','w29_t_95'],'#ef4444']],
  callouts:[[317.3,321.5,'contol29m:t_95','Overload trip: 95-96 OPEN',.3,.4,'#ef4444'],[324.6,328.6,M,'Reset: no auto start',.3,.55,'#facc15'],[329.2,330.7,M,'START -> runs',.3,.55,'#22c55e']]},
 real:{t0:330.74,t1:339.31,cam:[K(330.74,[-.02,1.12,.3],add(plc,[0,-.01,0]),30),K(335.4,[.6,1.12,1.4],[.15,.95,.05],32,1.2),K(336.9,add(plc,[.05,.01,.16]),plcL,28,1.0),K(337.9,coCam,coL,28,.8),K(338.7,motCam,motL,30,.7)],
  door:[[0,1],[334.6,1],[335.4,0],[336.6,0],[337.0,1]],spin:[[0,0],[337.4,1]],
  state:[[330.7,{x1:1,x2:1,run:0}],[335.8,{x1:1,x2:1}],[336.2,Object.assign({},RUN,{x0:1,pressStart:1})],[336.8,RUN]],
  callouts:[[331.2,334.4,'plc29m','COM port: USB / RS-232',-.9,-.35,'#38bdf8'],[336.9,337.8,'plc29m:led_y0','X0, Y0 LED',.4,.3,'#22c55e'],[337.9,338.6,'contol29m:t_A1','click',.4,.4,'#22c55e']]},
 sum:{t0:339.31,t1:347.33,cam:[K(339.31,[.95,1.2,1.9],[.3,.92,0],30),K(347.3,[-.4,1.15,1.9],[.15,.95,0],30,8)],
  door:[[0,1]],spin:[[0,1]],state:[[339.3,RUN]],glow:[[339.3,347.3,['w29_t_X0','w29_t_X1','w29_t_X2','w29_t_Y0','w29_t_Y1']]],drift:0},
 spintest:{t0:11.3,t1:17.5,cam:[K(11.3,[.42,.8,.78],[.66,.67,.27],28)],door:[[0,0]],spin:[[0,0],[11.9,1],[15.5,0]],state:[[0,{}]],drift:0},
 cta:{t0:347.33,t1:358.71,cam:[K(347.33,[.6,1.1,2.4],[.3,.95,0],30),K(353.7,[.4,1.05,2.0],[.3,.95,0],30,6.3)],
  door:[[0,0]],spin:[[0,1]],state:[[347.3,RUN]],drift:0}
 };
};
