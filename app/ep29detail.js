/* EP29: simplified motor start/stop panel (only the parts the program needs) + 3D detailing.
   Builds EP28G.panel29, EP28G.plc29, EP28G.contactor29, EP28G.motor29, EP28G.pbStart29, EP28G.pbStop29, EP28G.lamp29
   on top of the EP28 assets. Units metres, front +Z. State: EP29DETAIL.state({x0,x1,x2,y0,y1,power,run,cont,lamp}). */
(function(){
const T=()=>THREE;
const cvT=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);if(THREE.SRGBColorSpace)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
const PM=o=>new THREE.MeshPhysicalMaterial(Object.assign({roughness:.5,metalness:0},o));
const MAT={};const mat=(k,o)=>MAT[k]||(MAT[k]=PM(o));
const chrome=()=>mat('chrome',{color:'#d5dade',metalness:1,roughness:.18});
const zinc=()=>mat('zinc',{color:'#b9bec2',metalness:.9,roughness:.3});
const blk=()=>mat('blk',{color:'#1c1f22',roughness:.45,clearcoat:.3});
const dgrey=()=>mat('dgrey',{color:'#3a3f44',roughness:.55});
const lgrey=()=>mat('lgrey',{color:'#dcddd9',roughness:.5});
const mesh=(g,m,p,x,y,z)=>{const o=new THREE.Mesh(g,m);o.position.set(x||0,y||0,z||0);o.castShadow=o.receiveShadow=true;if(p)p.add(o);return o};
const box=(p,w,h,d,m,x,y,z)=>mesh(new THREE.BoxGeometry(w,h,d),m,p,x,y,z);
const cylZ=(p,r1,r2,h,m,x,y,z,seg)=>{const o=mesh(new THREE.CylinderGeometry(r1,r2,h,seg||40),m,p,x,y,z);o.rotation.x=Math.PI/2;return o};
const plane=(p,w,h,tex,x,y,z,o)=>mesh(new THREE.PlaneGeometry(w,h),PM(Object.assign({map:tex,roughness:.6,transparent:true},o||{})),p,x,y,z);
/* screw head facing +Z: dome + cross slot */
function screw(p,x,y,z,r){const g=new THREE.Group();g.position.set(x,y,z);p.add(g);const h=cylZ(g,r,r,r*.5,zinc(),0,0,r*.25,20);
 const s1=box(g,r*1.5,r*.28,r*.3,dgrey(),0,0,r*.52);const s2=box(g,r*.28,r*1.5,r*.3,dgrey(),0,0,r*.52);return g}
function text(w,h,lines,o){o=o||{};return cvT(w,h,(x,W,H)=>{if(o.bg){x.fillStyle=o.bg;x.fillRect(0,0,W,H)}else x.clearRect(0,0,W,H);
 x.fillStyle=o.fg||'#111';x.textAlign=o.align||'center';x.textBaseline='middle';lines.forEach(([t,xx,yy,sz,b])=>{x.font=`${b?'bold ':''}${sz}px Arial`;const mw=x.measureText(t).width,lim=W*(lines.length>1&&o.cols?.9/lines.length:.92);if(mw>lim){sz=sz*lim/mw;x.font=`${b?'bold ':''}${sz}px Arial`}x.fillText(t,xx*W,yy*H)})})}
const emis=(name,color)=>{const m=mat('led_'+name,{color:'#2a2d30',emissive:color,emissiveIntensity:0,roughness:.3,clearcoat:.8});m.userData.on=color;return m};
const STATE={};

/* ---------------- door operators (22 mm style) ---------------- */
function legend(p,x,y,z,txt,w){const t=text(256,80,[[txt,.5,.52,46,1]],{bg:'#17191b',fg:'#f2f2f2'});box(p,w||.036,.012,.0015,PM({color:'#222',metalness:.6,roughness:.35}),x,y,z+.00075);plane(p,(w||.036)*.94,.0108,t,x,y,z+.0017,{transparent:false})}
function pushBtn(p,x,y,z,col,name){const g=new THREE.Group();g.name=name;g.position.set(x,y,z);p.add(g);
 cylZ(g,.0152,.0158,.003,chrome(),0,0,.0015,48);                          // chrome bezel
 cylZ(g,.0128,.0128,.0034,blk(),0,0,.0032,40);                             // black guard ring
 const cap=new THREE.Group();cap.name=name+'_cap';g.add(cap);
 const cm=PM({color:col,roughness:.28,clearcoat:1,clearcoatRoughness:.1});
 cylZ(cap,.0112,.0115,.004,cm,0,0,.004,40);const d=mesh(new THREE.SphereGeometry(.0112,40,12,0,Math.PI*2,0,.35),cm,cap,0,0,.0026);d.rotation.x=Math.PI/2;d.scale.set(1,.35,1);
 return g}
function pilot(p,x,y,z,col,name){const g=new THREE.Group();g.name=name;g.position.set(x,y,z);p.add(g);
 cylZ(g,.0152,.0158,.003,chrome(),0,0,.0015,48);
 const lm=PM({color:col,roughness:.15,clearcoat:1,transparent:true,opacity:.92,emissive:col,emissiveIntensity:.05});lm.userData.on=col;lm.userData.lens=1;MAT['lens_'+name]=lm;
 const inner=cvT(128,128,(c,W,H)=>{const gr=c.createRadialGradient(W/2,H/2,4,W/2,H/2,W/2);gr.addColorStop(0,'#ffffff');gr.addColorStop(.5,col);gr.addColorStop(1,'#222');c.fillStyle=gr;c.fillRect(0,0,W,H);c.fillStyle='rgba(255,255,255,.6)';for(let i=0;i<6;i++){const a=i/6*Math.PI*2;c.beginPath();c.arc(W/2+Math.cos(a)*24,H/2+Math.sin(a)*24,5,0,7);c.fill()}});
 lm.map=inner;
 const d=mesh(new THREE.SphereGeometry(.0118,40,16,0,Math.PI*2,0,Math.PI/2),lm,g,0,0,.003);d.rotation.x=Math.PI/2;d.scale.set(1,.55,1);
 cylZ(g,.0124,.0124,.003,lm,0,0,.0045,40);return g}
function contactBlock(p,z,nc){const g=new THREE.Group();p.add(g);
 box(g,.024,.03,.012,dgrey(),0,0,z-.014);                                 // fixing adapter
 const b=box(g,.012,.036,.03,mat(nc?'cbnc':'cbno',{color:'#f1f1ee',roughness:.5}),0,0,z-.036);
 const lab=text(64,256,[[nc?'NC':'NO',.5,.3,34,1],[nc?'11':'13',.5,.62,26],[nc?'12':'14',.5,.82,26]],{bg:nc?'#d9342b':'#2e9b45',fg:'#fff'});
 const l=plane(g,.0068,.024,lab,.0061,0,z-.036,{transparent:false});l.rotation.y=Math.PI/2;
 screw(g,0,.02,z-.026,.0022).rotation.x=-Math.PI/2;screw(g,0,-.02,z-.026,.0022).rotation.x=Math.PI/2;return g}

function buildDoor(door,GL){GL=GL||{};/* hide original furniture */
 const keep=/^(paint|metal_32|slate_19|white_31|anchor_)/;door.children.forEach(o=>{if(o.isMesh&&!keep.test(o.name))o.visible=false});
 const dp=new THREE.Vector3();door.updateMatrixWorld(true);dp.copy(door.position);
 const g=new THREE.Group();g.name='door29';door.add(g);const L=(wx,wy)=>[wx-dp.x,wy-dp.y];const z=.004;
 // nameplate (engraved)
 {const [x,y]=L(0,.705);box(g,.19,.034,.002,PM({color:'#15171a',roughness:.4,clearcoat:.6}),x,y,z+.001);
  plane(g,.182,.028,text(1024,160,[['MOTOR CONTROL PANEL',.5,.4,62,1],['MCP-01  ·  415 V  50 Hz',.5,.78,40]],{fg:'#f3f3f3'}),x,y,z+.0022);
  [-1,1].forEach(s=>cylZ(g,.0022,.0022,.0012,chrome(),x+s*.088,y,z+.0026,16))}
 // danger sticker
 {const [x,y]=L(.205,.705);plane(g,.05,.044,cvT(256,224,(c,W,H)=>{c.fillStyle='#f6c400';c.fillRect(0,0,W,H);c.strokeStyle='#111';c.lineWidth=10;c.strokeRect(5,5,W-10,H-10);
  c.fillStyle='#111';c.beginPath();c.moveTo(W/2,24);c.lineTo(W*.82,H*.66);c.lineTo(W*.18,H*.66);c.closePath();c.fill();c.fillStyle='#f6c400';c.beginPath();c.moveTo(W/2,48);c.lineTo(W*.74,H*.61);c.lineTo(W*.26,H*.61);c.closePath();c.fill();
  c.fillStyle='#111';c.beginPath();c.moveTo(W*.53,64);c.lineTo(W*.44,H*.43);c.lineTo(W*.51,H*.43);c.lineTo(W*.46,H*.58);c.lineTo(W*.58,H*.37);c.lineTo(W*.51,H*.37);c.lineTo(W*.57,64);c.fill();
  c.font='bold 34px Arial';c.textAlign='center';c.fillText('DANGER 415 V',W/2,H*.84)}),x,y,z+.0008,{transparent:false})}
 // RUN lamp + START / STOP
 const op=(wx,wy)=>{const [x,y]=L(wx,wy);const o=new THREE.Group();o.position.set(x,y,z);o.scale.setScalar(1.6);g.add(o);return o};
 if(GL['pb-start']){const pl=(k,nm,wx,wy)=>{const [x,y]=L(wx,wy);return place(g,GL[k],nm,x,y-.021,z-.0071)};
  pl('lamp-run','door_lamp_run',0,.56);pl('pb-start','door_pb_start',-.065,.44);pl('pb-stop','door_pb_stop',.065,.44);
  // door wiring: each contact terminal -> back -> to a bundle near the hinge -> down to the hinge loop
  door.updateMatrixWorld(true);const W=[['door_pb_stop','t_11','red','24V'],['door_pb_stop','t_12','dblue','X1'],['door_pb_start','t_13','red','24V'],['door_pb_start','t_14','dblue','X0'],['door_lamp_run','t_X1','dblue','Y1'],['door_lamp_run','t_X2','black','0V']];
  const r=.0011;W.forEach(([dv,an,col,lab],i)=>{const a=g.getObjectByName(dv).getObjectByName(an);if(!a)return;const p=new THREE.Vector3();a.getWorldPosition(p);door.worldToLocal(p);
   const zb=p.z-.007-(i%2)*.0024,xb=.035+i*.0026,yb=.09,yd=p.y-.032-(i%2)*.004;const pts=[p.clone(),new THREE.Vector3(p.x,p.y,zb),new THREE.Vector3(p.x,yd,zb),new THREE.Vector3(xb,yd,zb),new THREE.Vector3(xb,yb,zb)];const M=mat('w_'+col,{color:COL[col],roughness:.45});
   const wg=new THREE.Group();wg.name='w29_door_'+dv.replace('door_','')+'_'+an;door.add(wg);
   for(let k=0;k<pts.length-1;k++){const A=pts[k],B=pts[k+1],Ln=A.distanceTo(B);if(Ln<1e-5)continue;const c=new THREE.Mesh(new THREE.CylinderGeometry(r,r,Ln,10),M);c.position.copy(A).add(B).multiplyScalar(.5);c.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),B.clone().sub(A).normalize());wg.add(c);const kk=new THREE.Mesh(new THREE.SphereGeometry(r,10,8),M);kk.position.copy(B);wg.add(kk)}
   sleeve(wg,new THREE.Vector3(p.x,p.y,p.z-.006),lab,false).rotation.x=Math.PI/2;});
  // spiral hose look: cable ties on the bundle
  for(let y=.12;y<.5;y+=.06)box(g,.02,.003,.004,blk(),.042,y,-.024);
 }else{
 {const o=op(0,.56);pilot(o,0,0,0,'#35d05a','door_lamp_run');legend(o,0,-.025,0,'MOTOR RUN',.048)}
 {const o=op(-.07,.43);const b=pushBtn(o,0,0,0,'#1fa34a','door_pb_start');legend(o,0,-.025,0,'START');contactBlock(b,0,false)}
 {const o=op(.07,.43);const b=pushBtn(o,0,0,0,'#d42a20','door_pb_stop');legend(o,0,-.025,0,'STOP');contactBlock(b,0,true)}}
 // swing handle + lock
 {const [x,y]=L(.262,.40);const h=new THREE.Group();h.position.set(x,y,z);g.add(h);
  box(h,.022,.09,.005,chrome(),0,0,.0025);cylZ(h,.006,.006,.012,chrome(),0,.025,.008,24);box(h,.012,.07,.008,chrome(),0,-.005,.014);
  cylZ(h,.0045,.0045,.002,dgrey(),0,-.03,.0055,20);box(h,.0012,.005,.001,blk(),0,-.03,.0068)}
 return g}

/* ---------------- PLC face (DVP14SS2 style, no logo) ---------------- */
function plcFace(p,b){const w=b.max.x-b.min.x,h=b.max.y-b.min.y,cx=(b.min.x+b.max.x)/2,cy=(b.min.y+b.max.y)/2,z=b.max.z;const g=new THREE.Group();g.name='plc29face';g.position.set(cx,cy,z);p.add(g);
 const u=Math.min(w,h/1.9);
 box(g,w*.98,h*.98,.0016,lgrey(),0,0,.0008);
 // terminal blocks top/bottom with screws + labels
 const tbM=mat('plcTB',{color:'#2b2f33',roughness:.55});
 const lt=['S/S','X0','X1','X2','X3','X4','X5','X6','X7'],lb=['+24V','0V','C0','Y0','Y1','Y2','Y3','Y4','Y5'];
 [[1,lt],[-1,lb]].forEach(([s,labs])=>{const yy=s*h*.4;box(g,w*.94,h*.16,u*.16,tbM,0,yy,u*.08);
  const n=labs.length,pw=w*.9/n;for(let i=0;i<n;i++){const xx=-w*.45+pw*(i+.5);box(g,pw*.82,h*.075,u*.02,mat('plcWin',{color:'#121416',roughness:.7}),xx,yy-s*h*.02,u*.165);screw(g,xx,yy-s*h*.02,u*.17,pw*.32)}
  plane(g,w*.92,h*.045,text(512,48,labs.map((t,i)=>[t,(i+.5)/n,.5,26,1]),{fg:'#f2f2f2',cols:1}),0,yy+s*h*.058,u*.161,{transparent:true})});
 // model label
 plane(g,w*.8,h*.07,text(512,64,[['DVP14SS2',.5,.5,46,1]],{fg:'#2a2d30'}),0,h*.235,.0018);
 // LED window
 box(g,w*.86,h*.25,.0014,mat('plcWinS',{color:'#1d2124',roughness:.25,clearcoat:1}),0,h*.065,.0023);
 const rows=[['POWER','RUN','ERROR'],['X0','X1','X2','X3','X4','X5','X6','X7'],['Y0','Y1','Y2','Y3','Y4','Y5']];const cols={POWER:'#2bd45a',RUN:'#2bd45a',ERROR:'#ff3b2f'};
 const lw=new THREE.Group();lw.name='plc29leds';g.add(lw);
 rows.forEach((r,ri)=>{const yy=h*(.155-ri*.075);r.forEach((nm,i)=>{const n=r.length,xx=-w*.38+w*.76*(i+.5)/n;const m=emis(nm.toLowerCase(),cols[nm]||(ri==1?'#ffb020':'#ffb020'));
  const l=box(lw,Math.min(w*.05,.0032),h*.018,.0012,m,xx,yy,.0035);l.name='plcled_'+nm.toLowerCase();});
  plane(g,w*.8,h*.03,text(512,40,r.map((t,i)=>[t,(i+.5)/r.length,.5,ri?26:22,1]),{fg:'#c9ced3',cols:1}),0,yy-h*.026,.0031)});
 // lower cover + RUN/STOP + COM
 box(g,w*.86,h*.17,.003,mat('plcCov',{color:'#c9cac6',roughness:.45}),0,-h*.165,.0024);
 box(g,w*.2,h*.05,.002,blk(),-w*.2,-h*.15,.0042);const sl=box(g,w*.08,h*.035,.003,mat('plcSl',{color:'#e9e9e6'}),-w*.25,-h*.15,.0055);sl.name='plc29_runstop';
 plane(g,w*.36,h*.03,text(256,32,[['RUN',.25,.5,22,1],['STOP',.75,.5,22,1]],{fg:'#333',cols:1}),-w*.2,-h*.195,.0043);
 cylZ(g,w*.09,w*.09,.002,blk(),w*.22,-h*.155,.0043,32);for(let i=0;i<6;i++){const a=i/6*Math.PI*2;cylZ(g,w*.008,w*.008,.0012,zinc(),w*.22+Math.cos(a)*w*.05,-h*.155+Math.sin(a)*w*.05,.0053,8)}
 plane(g,w*.2,h*.025,text(128,32,[['COM1',.5,.5,22,1]],{fg:'#333'}),w*.22,-h*.205,.0043);
 return g}

/* ---------------- contactor + overload faces ---------------- */
function contFace(p,b){const w=b.max.x-b.min.x,h=b.max.y-b.min.y,cx=(b.min.x+b.max.x)/2,cy=(b.min.y+b.max.y)/2,z=b.max.z;const g=new THREE.Group();g.name='cont29face';g.position.set(cx,cy,z);p.add(g);
 const body=mat('contBody',{color:'#e6e7e3',roughness:.45});box(g,w*.98,h*.98,.0016,body,0,0,.0008);
 const win=mat('contWin',{color:'#16181a',roughness:.7});
 [[1,['1/L1','3/L2','5/L3','A1']],[-1,['2/T1','4/T2','6/T3','A2']]].forEach(([s,labs])=>{const yy=s*h*.38;box(g,w*.94,h*.2,.008,mat('contTB',{color:'#d8d9d5',roughness:.5}),0,yy,.004);
  labs.forEach((t,i)=>{const xx=-w*.33+w*.66*i/3;box(g,w*.16,h*.11,.002,win,xx,yy,.0085);screw(g,xx,yy,.0092,w*.055)});
  plane(g,w*.9,h*.06,text(512,48,labs.map((t,i)=>[t,(.17+.66*i/3),.5,28,1]),{fg:'#333',cols:1}),0,yy-s*h*.12,.0083)});
 // aux contact block on the front
 const ax=box(g,w*.66,h*.26,.012,mat('aux',{color:'#efefec',roughness:.45}),0,h*.05,.008);
 plane(g,w*.6,h*.08,text(512,64,[['13 NO    21 NC',.5,.5,36,1]],{fg:'#333'}),0,h*.13,.0142);
 [-1,1].forEach(s=>screw(g,s*w*.22,h*.05,.0145,w*.05));
 // plunger window + flag (moves when energised)
 box(g,w*.2,h*.08,.002,win,0,-h*.08,.0026);const f=box(g,w*.14,h*.04,.0015,mat('flag',{color:'#2aa148'}),0,-h*.07,.0042);f.name='cont29_flag';
 plane(g,w*.86,h*.06,text(512,48,[['AC-3  9 A   ·   coil 24 V DC',.5,.5,30,1]],{fg:'#555'}),0,-h*.19,.0018);
 return g}
function olFace(p,b){const w=b.max.x-b.min.x,h=b.max.y-b.min.y,cx=(b.min.x+b.max.x)/2,cy=(b.min.y+b.max.y)/2,z=b.max.z;const g=new THREE.Group();g.name='ol29face';g.position.set(cx,cy,z);p.add(g);
 box(g,w*.98,h*.96,.0016,mat('olBody',{color:'#dfe0dc',roughness:.45}),0,0,.0008);
 // setting dial
 cylZ(g,h*.26,h*.26,.002,mat('olDialB',{color:'#f5f5f2'}),-w*.22,0,.0026,40);
 const dl=plane(g,h*.5,h*.5,cvT(128,128,(c,W,H)=>{c.strokeStyle='#333';c.lineWidth=3;c.beginPath();c.arc(W/2,H/2,W*.42,Math.PI*.8,Math.PI*2.2);c.stroke();c.fillStyle='#333';c.font='bold 18px Arial';c.textAlign='center';['1.6','2.0','2.5'].forEach((t,i)=>{const a=Math.PI*(.9+.6*i);c.fillText(t,W/2+Math.cos(a)*W*.3,H/2+Math.sin(a)*W*.3+6)})}),-w*.22,0,.0038);
 const kn=cylZ(g,h*.1,h*.11,.004,mat('olKnob',{color:'#1b5fb0',roughness:.35,clearcoat:.6}),-w*.22,0,.0048,24);box(g,h*.03,h*.17,.0012,mat('white',{color:'#fff'}),-w*.22,h*.04,.0071);
 // RESET (blue) + STOP/test (red) buttons
 cylZ(g,h*.14,h*.14,.006,mat('olRes',{color:'#1b5fb0',roughness:.3,clearcoat:.8}),w*.14,0,.004,32);
 cylZ(g,h*.1,h*.1,.006,mat('olStop',{color:'#c62a22',roughness:.3,clearcoat:.8}),w*.34,0,.004,32);
 plane(g,w*.5,h*.16,text(256,40,[['RESET',.3,.5,22,1],['STOP',.75,.5,22,1]],{fg:'#333',cols:1}),w*.22,-h*.32,.0018);
 // trip window
 box(g,w*.08,h*.12,.0015,mat('olTrip',{color:'#9fe0a8'}),w*.04,h*.3,.0024).name='ol29_trip';
 plane(g,w*.6,h*.14,text(256,40,[['95 96  97 98',.5,.5,24,1]],{fg:'#444'}),-w*.05,h*.34,.0018);
 return g}

/* ---------------- motor (procedural, TEFC) ---------------- */
function motor(){const g=new THREE.Group();g.name='motor';const R=.042,L=.11,cy=.052;
 const paint=PM({color:'#5d7488',roughness:.42,metalness:.25,clearcoat:.5});const dark=PM({color:'#3d4c59',roughness:.5,metalness:.3});
 const frame=cylZ(g,R,R,L,paint,0,cy,0,48);
 for(let i=0;i<30;i++){const a=i/30*Math.PI*2;if(Math.sin(a)<-.7||Math.abs(a-Math.PI/2)<.32)continue;const f=box(g,.0026,.0075,L*.92,paint,Math.cos(a)*(R+.0032),cy+Math.sin(a)*(R+.0032),0);f.rotation.z=a+Math.PI/2}
 cylZ(g,R*.98,R*.98,.012,paint,0,cy,L/2+.006,48);cylZ(g,R*.42,R*.46,.01,dark,0,cy,L/2+.017,32);
 for(let i=0;i<4;i++){const a=Math.PI/4+i*Math.PI/2;cylZ(g,.0028,.0028,.004,zinc(),Math.cos(a)*R*.82,cy+Math.sin(a)*R*.82,L/2+.013,12)}
 const sh=new THREE.Group();sh.name='shaft';sh.position.set(0,cy,0);g.add(sh);cylZ(sh,.008,.008,.034,PM({color:'#cfd4d8',metalness:1,roughness:.22}),0,0,L/2+.039,32);box(sh,.003,.002,.016,zinc(),0,.0085,L/2+.045);
 const ash=new THREE.Object3D();ash.name='anchor_shaft';ash.position.set(0,cy,L/2+.056);g.add(ash);
 // fan cowl with grille
 cylZ(g,R+.004,R+.004,.03,paint,0,cy,-L/2-.015,48);
 const gr=cvT(256,256,(c,W,H)=>{c.fillStyle='#4f6476';c.fillRect(0,0,W,H);c.fillStyle='#0c0f12';for(let r=20;r<120;r+=16){for(let a=0;a<Math.PI*2;a+=.3){c.save();c.translate(W/2+Math.cos(a)*r,H/2+Math.sin(a)*r);c.rotate(a+Math.PI/2);c.fillRect(-r*.12,-3,r*.24,6);c.restore()}}});
 const cap=cylZ(g,R+.004,R+.004,.002,PM({map:gr,roughness:.6}),0,cy,-L/2-.031,48);
 // feet
 [-1,1].forEach(s=>{box(g,.1,.008,.03,paint,0,.004,s*L*.33);box(g,.022,.018,.03,paint,s*R*.72,.016,s*L*.33);[-1,1].forEach(t=>cylZ(g,.003,.003,.002,dark,t*.04,.0085,s*L*.33,12).rotation.x=0)});
 // terminal box + gland
 box(g,.046,.026,.052,paint,0,cy+R+.008,.004);box(g,.05,.004,.056,paint,0,cy+R+.023,.004);
 [[-1,-1],[-1,1],[1,-1],[1,1]].forEach(([a,b])=>{const s=screw(g,a*.021,cy+R+.0255,.004+b*.024,.0022);s.rotation.x=-Math.PI/2});
 const gl=cylZ(g,.006,.007,.012,dgrey(),.029,cy+R+.008,.004,20);gl.rotation.set(0,0,Math.PI/2);
 const at=new THREE.Object3D();at.name='anchor_tbox';at.position.set(.035,cy+R+.008,.004);g.add(at);
 // nameplate
 const np=plane(g,.05,.03,cvT(320,192,(c,W,H)=>{c.fillStyle='#d8dcdf';c.fillRect(0,0,W,H);c.strokeStyle='#666';c.lineWidth=4;c.strokeRect(4,4,W-8,H-8);c.fillStyle='#222';c.font='bold 24px Arial';c.fillText('3~ INDUCTION MOTOR',16,36);c.font='20px Arial';
  [['0.75 kW','1 HP'],['415 V Δ/Y','1.8 A'],['1440 rpm','50 Hz'],['IP55','Ins. F']].forEach(([a,b],i)=>{c.fillText(a,16,72+i*30);c.fillText(b,190,72+i*30)})}),R+.0062,cy+.004,0,{transparent:false,metalness:.5,roughness:.4});np.rotation.y=Math.PI/2;
 // lifting eye
 const eye=mesh(new THREE.TorusGeometry(.007,.0018,10,24),zinc(),g,0,cy+R+.012,-.034);
 return g}

/* ---------------- wire bundles for the kept devices ---------------- */
const COL={brown:0x7a3b14,blue:0x2f6fc0,dblue:0x1d3f8a,red:0xc0262a,black:0x1a1a1a,grey:0x8b9096,gy:0x5aa02c};
function wires(root,specs,ductY){const mats={};const M=c=>mats[c]||(mats[c]=new THREE.MeshStandardMaterial({color:COL[c],roughness:.5}));const sm=new THREE.MeshStandardMaterial({color:0xf2f2ee,roughness:.6});const r=.0012;const G=new THREE.CylinderGeometry(1,1,1,8);const Gb=new THREE.BoxGeometry(1,1,1);
 const grp=new THREE.Group();grp.name='wires29';root.add(grp);
 specs.forEach(([name,cols,pitch])=>{const n=root.getObjectByName(name);if(!n)return;const b=new THREE.Box3().setFromObject(n);const w=b.max.x-b.min.x;const k=Math.max(1,Math.floor((w-.006)/pitch));
  for(const edge of['top','bot']){const y0=edge=='top'?b.max.y:b.min.y;const dir=edge=='top'?1:-1;const dy=ductY.filter(y=>dir>0?y>y0:y<y0).sort((a,c)=>dir>0?a-c:c-a)[0];if(dy===undefined)continue;
   for(let i=0;i<k;i++){const x=b.min.x+.003+pitch*(i+.5)+(w-.006-pitch*k)/2;const c=cols[i%cols.length];const zf=b.max.z-.006,len=Math.abs(dy-y0);
    const v=new THREE.Mesh(G,M(c));v.scale.set(r,len,r);v.position.set(x,(y0+dy)/2,zf);grp.add(v);
    const hh=new THREE.Mesh(G,M(c));hh.rotation.x=Math.PI/2;const zd=-.1;hh.scale.set(r,zf-zd,r);hh.position.set(x,dy,(zf+zd)/2);grp.add(hh);
    const sl=new THREE.Mesh(Gb,sm);sl.scale.set(r*3.4,.007,r*3.4);sl.position.set(x,y0+dir*.008,zf);grp.add(sl)}}});return grp}

/* ---------------- compact terminal strip ---------------- */
function tStrip(root,cx,cy,cz){const g=new THREE.Group();g.name='tb29';g.position.set(cx,cy,cz);root.add(g);
 const labs=['L','N','PE','24V','0V','X0','X1','X2','Y0','U','V','W'];const pw=.0062,H=.045,D=.04;const n=labs.length;const x0=-(n*pw)/2;
 const grey=mat('tbG',{color:'#a9aeb2',roughness:.55}),gy=mat('tbGY',{color:'#7fb24a',roughness:.5}),blu=mat('tbB',{color:'#5b8fd0',roughness:.5});
 box(g,n*pw+.03,.035,.008,zinc(),0,0,-D/2-.004);                     // DIN rail
 const wc={L:'brown',N:'blue','24V':'red','0V':'black',X0:'dblue',X1:'dblue',X2:'dblue',Y0:'dblue',U:'brown',V:'black',W:'grey',PE:'gy'};
 const mats={};const M=c=>mats[c]||(mats[c]=new THREE.MeshStandardMaterial({color:COL[c],roughness:.5}));const G=new THREE.CylinderGeometry(1,1,1,8);
 labs.forEach((t,i)=>{const x=x0+pw*(i+.5);const m=t=='PE'?gy:(t=='N'?blu:grey);
  box(g,pw*.92,H,D,m,x,0,0);box(g,pw*.92,H*.3,D*.25,m,x,H*.18,D*.55);box(g,pw*.92,H*.3,D*.25,m,x,-H*.18,D*.55);
  [1,-1].forEach(s=>{box(g,pw*.6,pw*.6,.004,mat('tbHole',{color:'#202326'}),x,s*H*.36,D/2+.001);screw(g,x,s*H*.18,D*.68,pw*.3)});
  // marker
  box(g,pw*.8,.008,.004,mat('tbMk',{color:'#f4f4f0'}),x,0,D/2+.002);
  plane(g,pw*.78,.0075,text(64,72,[[t,.5,.5,t.length>2?26:34,1]],{fg:'#111'}),x,0,D/2+.0042,{transparent:false});
  // wire up into duct, field wire down
  const c=wc[t];const v=new THREE.Mesh(G,M(c));v.scale.set(.0012,.05,.0012);v.position.set(x,H*.5+.025,D*.4);g.add(v);
  const d=new THREE.Mesh(G,M(c));d.scale.set(.0012,.04,.0012);d.position.set(x,-H*.5-.02,D*.4);g.add(d);});
 [x0-.002,-x0+.002].forEach(x=>{box(g,.003,H*1.05,D*1.02,mat('tbEnd',{color:'#e0b400'}),x,0,0)});
 return g}

/* ---------------- ChatGPT GLBs (159) ---------------- */
const REG=[];
function load29(){const src=window.EP29GLB||{};const out={};return Promise.all(Object.keys(src).map(k=>new Promise(res=>{try{const b=atob(src[k]),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);
 new GLTFLoaderX().parse(u.buffer,'',g=>{g.scene.traverse(o=>{if(o.isMesh){o.castShadow=o.receiveShadow=true}});out[k]=g.scene;res()},e=>{console.warn('EP29 glb',k,e);res()})}catch(e){console.warn(e);res()}}))).then(()=>out)}
function place(parent,src,name,x,y,z,sc){const o=src.clone(true);o.name=name;o.position.set(x,y,z);if(sc)o.scale.setScalar(sc);parent.add(o);REG.push(o);return o}
function sleeve(g,p,txt,vert){const t=text(96,40,[[txt,.5,.55,30,1]],{bg:'#f6f6f2',fg:'#111'});const m=new THREE.Mesh(new THREE.BoxGeometry(vert?.0034:.0075,vert?.0075:.0034,.0034),[mat('slv',{color:'#f6f6f2'}),mat('slv',{color:'#f6f6f2'}),mat('slv',{color:'#f6f6f2'}),mat('slv',{color:'#f6f6f2'}),PM({map:t,roughness:.6}),mat('slv',{color:'#f6f6f2'})]);
 if(vert){m.material[4].map.center.set(.5,.5);m.material[4].map.rotation=Math.PI/2}m.position.copy(p);g.add(m);return m}
/* wire from a terminal anchor: out sideways (dx) then vertical to the duct, then back into it */
function tWire(root,dev,an,col,duct,o){o=o||{};const a=dev.getObjectByName(an);if(!a)return null;const p=new THREE.Vector3();a.getWorldPosition(p);root.worldToLocal(p);
 const r=.0011,M=mat('w_'+col,{color:COL[col],roughness:.45});const g=new THREE.Group();g.name='w29_'+(o.name||an);root.add(g);
 const zf=p.z+.003,dx=o.dx||0;const pts=[new THREE.Vector3(p.x,p.y,p.z+.001),new THREE.Vector3(p.x,p.y,zf)];
 if(dx){pts.push(new THREE.Vector3(p.x+dx,p.y,zf))}
 const x2=p.x+dx;pts.push(new THREE.Vector3(x2,duct,zf),new THREE.Vector3(x2,duct,-.1));
 for(let i=0;i<pts.length-1;i++){const A=pts[i],B=pts[i+1],L=A.distanceTo(B);if(L<1e-5)continue;const c=new THREE.Mesh(new THREE.CylinderGeometry(r,r,L,10),M);c.position.copy(A).add(B).multiplyScalar(.5);c.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),B.clone().sub(A).normalize());g.add(c);
  const k=new THREE.Mesh(new THREE.SphereGeometry(r,10,8),M);k.position.copy(B);g.add(k)}
 // ferrule + number sleeve
 const fd=pts[1].clone();const fe=new THREE.Mesh(new THREE.CylinderGeometry(r*1.25,r*1.25,.006,12),zinc());
 if(dx){fe.rotation.z=Math.PI/2;fe.position.set(p.x+Math.sign(dx)*.003,p.y,zf);}else{fe.position.set(p.x,p.y+Math.sign(duct-p.y)*.003,zf)}g.add(fe);
 if(o.label){const sp=dx?new THREE.Vector3(p.x+dx*.65,p.y,zf):new THREE.Vector3(p.x,p.y+Math.sign(duct-p.y)*.011,zf);sleeve(g,sp,o.label,!dx)}
 return g}

/* ---------------- build ---------------- */
function heroFrom(src,names){/* copy named nodes (+ their detail groups) into a hero object, bottom-centre origin */
 const g=new THREE.Group();src.updateMatrixWorld(true);const B=new THREE.Box3();
 names.forEach(n=>{const o=src.getObjectByName(n);if(!o)return;const c=o.clone(true);o.matrixWorld.decompose(c.position,c.quaternion,c.scale);g.add(c);B.expandByObject(o)});
 const ctr=B.getCenter(new THREE.Vector3());g.children.forEach(c=>{c.position.x-=ctr.x;c.position.y-=B.min.y;c.position.z-=ctr.z});
 const s=.112/(B.max.y-B.min.y);const w=new THREE.Group();w.add(g);g.scale.setScalar(s);g.position.multiplyScalar(1);return w}
function apply(GL){GL=GL||{};const G=window.EP28G;if(!G||!G.panel||G.panel29)return;
 const P=G.panel.clone(true);P.name='panel29';P.updateMatrixWorld(true);
 const drop=['spd','transformer','switch','ssr','mpcb','vfd','fan','wire_estop','anchor_estop','door_earth_strap_x'];
 drop.forEach(n=>{const o=P.getObjectByName(n);if(o)o.visible=false});
 // old decals + old generic wire bundles off; old 3D lever/handle stay
 P.children.forEach(o=>{if(/^decal_(spd|transformer|switchx|ssr|mpcb|vfd|plcx|contactor|overload)$/.test(o.name))o.visible=false;
  if(o.isMesh&&o.geometry&&o.geometry.type==='BoxGeometry'&&o.geometry.parameters.width===1&&o.geometry.parameters.height===1)o.visible=false});
 // ethernet switch from EP28PROC might be attached by name 'switch' elsewhere
 P.traverse(o=>{if(o.name==='switch')o.visible=false});
 // GLB wiring: merged plate wiring + named runs off (only short device drops remain)
 const plate=P.getObjectByName('plate');plate.children.forEach(o=>{if(/^(brown|white|sky|blue|contact)/.test(o.name))o.visible=false});
 P.traverse(o=>{if(/^wire_/.test(o.name))o.visible=false});
 const tb=P.getObjectByName('tb');tb.visible=false;
 P.updateMatrixWorld(true);
 // remove plc-level LED spheres of the GLB (replaced)
 const plc=P.getObjectByName('plc');plc.traverse(o=>{if(o.isMesh&&/led/.test(o.name))o.visible=false});
 const bb=n=>{const o=P.getObjectByName(n);let best=null,bv=0;o.traverse(q=>{if(!q.isMesh||!q.visible)return;const b=new THREE.Box3().setFromObject(q),s=b.getSize(new THREE.Vector3()),v=s.x*s.y*s.z;if(v>bv){bv=v;best=b}});return best};
 let plcM=null,coM=null;
 if(GL['plc29']){P.getObjectByName('plc').visible=false;plcM=place(P,GL['plc29'],'plc29m',-.085,.424,-.0819)}else plcFace(P,bb('plc'));
 if(GL['contactor-ol']){['contactor','overload'].forEach(n=>P.getObjectByName(n).visible=false);coM=place(P,GL['contactor-ol'],'contol29m',-.145,.2355,-.049)}else{contFace(P,bb('contactor'));olFace(P,bb('overload'))}
 P.updateMatrixWorld(true);
 if(plcM){[['t_SS','dblue','S/S'],['t_X0','dblue','X0'],['t_X1','dblue','X1'],['t_X2','dblue','X2']].forEach(([a,c,l])=>tWire(P,plcM,a,c,.549,{dx:.008,label:l}));
  [['t_C0','red','24V'],['t_Y0','dblue','Y0'],['t_Y1','dblue','Y1']].forEach(([a,c,l])=>tWire(P,plcM,a,c,.389,{dx:.008,label:l}));}
 if(coM){[['t_1L1','brown','L1'],['t_3L2','black','L2'],['t_5L3','grey','L3']].forEach(([a,c,l])=>tWire(P,coM,a,c,.389,{label:l}));
  [['t_A1','grey','A1'],['t_A2','blue','A2']].forEach(([a,c,l])=>tWire(P,coM,a,c,.389,{dx:a=='t_A1'?-.012:.012,label:l}));
  [['t_13','dblue','13'],['t_14','dblue','14']].forEach(([a,c,l])=>tWire(P,coM,a,c,.389,{dx:a=='t_13'?-.02:.02,label:l}));
  [['t_95','dblue','95'],['t_96','dblue','X2']].forEach(([a,c,l])=>tWire(P,coM,a,c,.221,{dx:a=='t_95'?-.034:-.028,label:l,name:a}));
  [['t_U','brown','U'],['t_V','black','V'],['t_W','grey','W']].forEach(([a,c,l])=>tWire(P,coM,a,c,.221,{label:l}));}
 wires(P,[['isolator',['brown','blue','brown'],.018],['mcb',['brown','blue'],.0085],['smps',['red','black','brown','blue'],.009],['relay',['dblue','grey'],.0075]],[.07,.221,.389,.549,.74]);
 {const b=new THREE.Box3().setFromObject(P.getObjectByName('relay'));}
 tStrip(P,-.09,.143,-.087);
 buildDoor(P.getObjectByName('door'),GL);
 G.panel29=P;
 G.motor29=motor();
 // hero copies
 const H=(names)=>{const w=heroFrom(P,names);return w};
 G.plc29=GL['plc29']?(REG.push(GL['plc29']),GL['plc29']):H(['plc','plc29face']);G.contactor29=GL['contactor-ol']?(REG.push(GL['contactor-ol']),GL['contactor-ol']):H(['contactor','overload','cont29face','ol29face']);
 ['pb-start','pb-stop','lamp-run'].forEach(k=>{if(GL[k])REG.push(GL[k])});
 G.pbStart29=GL['pb-start'];G.pbStop29=GL['pb-stop'];G.lamp29=GL['lamp-run'];
}
function state(s){s=s||{};Object.assign(STATE,s);
 const led=(k,on)=>{const m=MAT['led_'+k];if(m){m.emissiveIntensity=on?2.6:0;m.color.set(on?m.userData.on:'#2a2d30')}};
 ['x0','x1','x2','x3','x4','x5','x6','x7','y0','y1','y2','y3','y4','y5','error'].forEach(k=>led(k,!!s[k]));led('power',s.power!==false);led('run',s.run!==false);
 Object.keys(MAT).filter(k=>/^lens_/.test(k)).forEach(k=>{const m=MAT[k];const on=k==='lens_door_lamp_run'||k==='lens_hero_lamp'?!!s.lamp:false;m.emissiveIntensity=on?2.2:.05});
 const f=MAT.flag;if(f)f.color.set(s.cont?'#2aa148':'#6b7077');
 const ledCol={power:'#2bff6a',run:'#2bff6a',error:'#ff3b2f'};
 REG.forEach(r=>r.traverse(o=>{const n=o.name;let m=/^led_(power|run|error|x\d|y\d)$/.exec(n);
  if(m){const k=m[1];const on=k=='power'?s.power!==false:k=='run'?s.run!==false:!!s[k];o.traverse(q=>{if(q.isMesh){if(!q.userData.m0){q.userData.m0=q.material;q.material=q.material.clone()}q.material.emissive=new THREE.Color(ledCol[k]||'#ffb020');q.material.emissiveIntensity=on?3:0}})}
  if(n==='led_lamp'){o.traverse(q=>{if(q.isMesh){if(!q.userData.m0){q.userData.m0=1;q.material=q.material.clone();q.userData.c0=q.material.color.clone()}q.material.emissive=new THREE.Color('#12b83c');q.material.emissiveIntensity=s.lamp?1.8:0;q.material.color.copy(s.lamp?new THREE.Color('#2fd45a'):q.userData.c0)}})}
  if(n==='plunger_flag'){o.position.z=s.cont?.0608:.0626}
  if(n==='ol_reset'){if(o.userData.z0===undefined)o.userData.z0=o.position.z;o.position.z=o.userData.z0+(s.trip?.002:0)}
  if(n==='cap'){if(o.userData.z0===undefined)o.userData.z0=o.position.z;let p=o.parent;while(p&&!/pb|door_pb/.test(p.name))p=p.parent;const nm=p?p.name:'';o.position.z=o.userData.z0-((/start/.test(nm)&&s.pressStart)||(/stop/.test(nm)&&s.pressStop)?.0015:0)}}));}
window.EP29DETAIL={apply,state,MAT,STATE,REG};
if(window.EP28G_READY)window.EP28G_READY=window.EP28G_READY.then(()=>load29()).then(GL=>{try{apply(GL);state({})}catch(e){console.warn('EP29 detail',e)}});
})();
