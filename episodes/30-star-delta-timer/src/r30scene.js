/* EP30 star-delta 3D scene (runs in the Inkstroke page after EP29DETAIL loaded the ChatGPT GLBs).
   Devices: plc29.glb, contactor-ol.glb (KM1 with overload; KM2/KM3 with the overload hidden), pb-start/pb-stop/lamp-run, motor29.
   Wires are drawn here between the GLB terminal anchors so the current path can glow. */
(function(){
const T=THREE;let R,S,cam,W=1920,H=1080,motor,shaftG,D={},WG={},FX={},P,door;
const ease=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
function env(r){const pm=new T.PMREMGenerator(r),es=new T.Scene();const sky=new T.Mesh(new T.SphereGeometry(20,32,16),new T.MeshBasicMaterial({side:T.BackSide,color:'#b9c3cf'}));es.add(sky);
 [[0,8,0,10,4],[6,3,4,3,3],[-6,4,2,3,3]].forEach(([x,y,z,w,h])=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:'#ffffff',side:T.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);es.add(m)});return pm.fromScene(es,.03).texture}
const SM=(c,m,r)=>new T.MeshStandardMaterial({color:c,metalness:m||0,roughness:r==null?.6:r});
function boxM(p,w,h,d,m,x,y,z){const o=new T.Mesh(new T.BoxGeometry(w,h,d),m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;p.add(o);return o}
function wpos(o){const v=new T.Vector3();o.getWorldPosition(v);return v}
function anc(dev,n){const a=D[dev].getObjectByName(n);return wpos(a)}
const COLS={L1:'#7a3b14',L2:'#1a1a1a',L3:'#8b9096',ctl:'#1d3f8a',red:'#c0262a',blue:'#2f6fc0'};
/* wire: polyline through pts (world), tube r; group name for glow */
function wire(name,pts,col,r){r=r||.0016;const m=new T.MeshStandardMaterial({color:COLS[col]||col,roughness:.45});const g=WG[name]||(WG[name]={mats:[],objs:[]});g.mats.push(m);
 for(let i=0;i<pts.length-1;i++){const A=pts[i],B=pts[i+1],L=A.distanceTo(B);if(L<1e-5)continue;const c=new T.Mesh(new T.CylinderGeometry(r,r,L,10),m);c.position.copy(A).add(B).multiplyScalar(.5);c.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),B.clone().sub(A).normalize());c.castShadow=true;S.add(c);
  const k=new T.Mesh(new T.SphereGeometry(r,10,8),m);k.position.copy(B);S.add(k)}}
const V=(x,y,z)=>new T.Vector3(x,y,z);
/* route helper: from terminal straight out (+z), then vertical to y, then horizontal/vertical to end */
function route(a,b,yMid,zOff){zOff=zOff||.012;const z1=Math.max(a.z,b.z)+zOff;return[a,V(a.x,a.y,z1),V(a.x,yMid,z1),V(b.x,yMid,z1),V(b.x,b.y,z1),b]}
function label(txt,col){const c=document.createElement('canvas');c.width=256;c.height=96;const x=c.getContext('2d');x.fillStyle='#f4f4ef';x.fillRect(0,0,256,96);x.strokeStyle='#333';x.lineWidth=4;x.strokeRect(2,2,252,92);x.fillStyle=col||'#111';x.font='bold 64px Arial';x.textAlign='center';x.textBaseline='middle';x.fillText(txt,128,52);
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return new T.Mesh(new T.PlaneGeometry(.03,.0112),new T.MeshStandardMaterial({map:t,roughness:.6}))}
function init(w,h){W=w;H=h;R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.12;R.outputColorSpace=T.SRGBColorSpace;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
 S=new T.Scene();S.background=new T.Color('#141c2b');S.environment=env(R);S.environmentIntensity=.75;S.fog=new T.Fog('#141c2b',4,9);
 S.add(new T.HemisphereLight('#ffffff','#6b7686',.55));const key=new T.DirectionalLight('#fff6ea',2.2);key.position.set(1.6,3,2.6);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0004;key.shadow.normalBias=.01;['left','bottom'].forEach(k=>key.shadow.camera[k]=-1.5);['right','top'].forEach(k=>key.shadow.camera[k]=1.5);key.shadow.camera.near=.5;key.shadow.camera.far=8;S.add(key);
 const rim=new T.DirectionalLight('#cfe0ff',.7);rim.position.set(-2,2,-1.5);S.add(rim);
 const wall=new T.Mesh(new T.PlaneGeometry(12,6),SM('#2a3447',0,.9));wall.position.set(0,3,-.13);wall.receiveShadow=true;S.add(wall);
 const fl=new T.Mesh(new T.PlaneGeometry(12,8),SM('#3a4352',.1,.6));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;S.add(fl);
 // EP29 motor-control panel (ChatGPT enclosure + isolator + MCB + SMPS + PLC + KM1/OL + terminal strip + door buttons)
 const G=EP28G;P=G.panel29.clone(true);P.position.set(0,.6,0);S.add(P);P.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}});
 EP29DETAIL.REG.push(P);door=P.getObjectByName('door');
 ['relay'].forEach(n=>{const o=P.getObjectByName(n);if(o)o.visible=false});P.traverse(o=>{if(/^w29_t_(13|14)$/.test(o.name))o.visible=false});
 P.traverse(o=>{if(/^w29_/.test(o.name)){const ms=[];o.traverse(q=>{if(q.isMesh&&!Array.isArray(q.material)){q.material=q.material.clone();ms.push(q.material)}});WG[o.name]={mats:ms,objs:[o]}}});
 D.KM1=P.getObjectByName('contol29m');D.pbS=P.getObjectByName('door_pb_start');D.pbT=P.getObjectByName('door_pb_stop');D.lamp=P.getObjectByName('door_lamp_run');D.plc=P.getObjectByName('plc29m');
 const put=(src,name,x,y,z)=>{const o=src.clone(true);o.name=name;o.position.set(x,y,z);o.traverse(q=>{if(q.isMesh){q.castShadow=q.receiveShadow=true;if(q.material&&!Array.isArray(q.material))q.material=q.material.clone()}});P.add(o);D[name]=o;return o};
 ['KM2','KM3'].forEach((n,i)=>{const o=put(G.contactor29,n,-.075+i*.07,.2355,-.049);['overload','ol_reset','ol_dial'].forEach(k=>{const q=o.getObjectByName(k);if(q)q.visible=false})});
 // second terminal group (W2 U2 V2): copy of the strip's U V W blocks, placed right of the strip
 {const tb=P.getObjectByName('tb29');const c=tb.clone(true);c.name='tb30';const pw=.0062,x0=-(12*pw)/2,xu=x0+pw*9;c.children.forEach((o,i)=>{if(o.position.x<xu-.0005||i==0)o.visible=false;if(o.position.x<0&&o.geometry&&o.geometry.parameters&&o.geometry.parameters.width==.003)o.visible=false});
  c.position.x=tb.position.x+(3*pw+.004);P.add(c);D.tb2=c;D.tb1=tb}
 const PL=new T.Vector3();S.updateMatrixWorld(true);
 // star bridge on KM2 top terminals
 {const a=anc('KM2','t_1L1'),c=anc('KM2','t_5L3');const b=boxM(S,c.x-a.x+.008,.004,.003,SM('#b87333',.9,.3),(a.x+c.x)/2,a.y+.004,a.z+.002);b.name='starBridge';WG.star={mats:[b.material],objs:[b]}}
 // ---- power wiring for KM2/KM3 (KM1 is wired by the EP29 panel) ----
 const ph=['L1','L2','L3'],top=['t_1L1','t_3L2','t_5L3'],bot=['t_2T1','t_4T2','t_6T3'];const yTop=.6+.389,yBot=.6+.221;
 ph.forEach((p,i)=>{const dz=i*.003;
  {const a=anc('KM3',top[i]);wire('line',[V(a.x,yTop,a.z+.012+dz),V(a.x,a.y,a.z+.012+dz),a],p)}
  {const a=anc('KM3',bot[i]);wire('u2',[a,V(a.x,a.y,a.z+.01),V(a.x,yBot,a.z+.01)],p);
   const b=anc('KM2',bot[i]);const y=a.y-.012-dz*2;wire('u2',[V(a.x,y,a.z+.01),V(b.x,y,a.z+.01),V(b.x,b.y,b.z+.01),b],p)}});
 // coils KM2/KM3 A1/A2 to the duct above
 ['KM2','KM3'].forEach((k,i)=>{const a=anc(k,'t_A1'),b=anc(k,'t_A2');wire('y'+(i+1),[a,V(a.x,a.y,a.z+.008),V(a.x-.008,a.y,a.z+.008),V(a.x-.008,yTop,a.z+.008)],'ctl',.0011);wire('a2'+k,[b,V(b.x,b.y,b.z+.008),V(b.x+.008,b.y,b.z+.008),V(b.x+.008,yTop,b.z+.008)],'blue',.0011)});
 // interlock NC 21-22 and lamp NO 13-14 (KM3)
 [['KM3','KM2'],['KM2','KM3']].forEach(([a,b])=>{const p=anc(a,'t_21'),q=anc(a,'t_22');wire('nc'+b,[V(p.x,yTop,p.z+.006),V(p.x,p.y,p.z+.006),p],'red',.0011);wire('nc'+b,[q,V(q.x,q.y,q.z+.009),V(q.x+.0035,q.y,q.z+.009),V(q.x+.0035,yTop,q.z+.009)],'red',.0011)});
 {const p=anc('KM3','t_13'),q=anc('KM3','t_14');wire('aux',[V(p.x,yTop,p.z+.006),V(p.x,p.y,p.z+.006),p],'blue',.0011);wire('aux',[q,V(q.x,q.y,q.z+.009),V(q.x-.0035,q.y,q.z+.009),V(q.x-.0035,yTop,q.z+.009)],'blue',.0011)}
 // motor on a stand + cable from the gland
 const sd=new T.Group();sd.position.set(.72,0,.18);S.add(sd);const sm=SM('#566173',.7,.35);boxM(sd,.42,.03,.3,sm,0,.58,0);[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>boxM(sd,.03,.58,.03,sm,a*.18,.29,b*.12));
 motor=G.motor29.clone(true);motor.scale.setScalar(1.7);motor.position.set(.72,.595,.18);motor.rotation.y=-.5;S.add(motor);motor.traverse(o=>{if(o.isMesh){o.castShadow=o.receiveShadow=true}});shaftG=motor.getObjectByName('shaft');
 {const a=motor.getObjectByName('anchor_shaft');const cpl=new T.Group();const stl=SM('#c9ced3',.9,.28);const hub=new T.Mesh(new T.CylinderGeometry(.015,.015,.012,40),stl);hub.rotation.x=Math.PI/2;cpl.add(hub);
  const sp=new T.Mesh(new T.BoxGeometry(.004,.03,.0125),SM('#f2b705',0,.45));cpl.add(sp);
  const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');const gr=x.createRadialGradient(128,128,20,128,128,124);gr.addColorStop(0,'rgba(200,206,212,0)');gr.addColorStop(.35,'rgba(200,206,212,.55)');gr.addColorStop(.8,'rgba(242,183,5,.45)');gr.addColorStop(1,'rgba(242,183,5,0)');x.fillStyle=gr;x.beginPath();x.arc(128,128,124,0,7);x.fill();
  const bt=new T.CanvasTexture(c);bt.colorSpace=T.SRGBColorSpace;const bd=new T.Mesh(new T.CircleGeometry(.0165,48),new T.MeshBasicMaterial({map:bt,transparent:true,opacity:0,depthWrite:false}));bd.position.z=.0072;cpl.add(bd);
  cpl.position.set(0,0,a.position.z);shaftG.add(cpl);FX.cpl={sp,bd}}
 {const p0=V(.12,.6,-.03),p1=V(.12,.45,.02),m=motor.getObjectByName('anchor_tbox');const p3=wpos(m);
  const c=new T.CatmullRomCurve3([p0,p1,V(.4,.5,.12),V(p3.x-.05,p3.y+.04,p3.z),p3]);const cm=SM('#1d1f22',0,.6);const cab=new T.Mesh(new T.TubeGeometry(c,60,.011,12),cm);cab.castShadow=true;S.add(cab);WG.cable={mats:[cm],objs:[cab]}}
 // merged glow groups (EP29 panel wires + ours)
 const add=(n,list)=>{WG[n]=WG[n]||{mats:[],objs:[]};list.forEach(k=>{if(WG[k])WG[n].mats.push(...WG[k].mats)})};
 add('line',['w29_t_1L1','w29_t_3L2','w29_t_5L3']);add('u1',['w29_t_U','w29_t_V','w29_t_W']);add('y0',['w29_t_Y0','w29_t_A1']);add('y1',['w29_t_Y1']);
 add('x0',['w29_t_X0']);add('x1',['w29_t_X1','w29_door_pb_stop_t_11','w29_door_pb_stop_t_12']);add('x2',['w29_t_X2','w29_t_95','w29_t_96']);
 // FX: arc spark + short flash
 {const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');const g=x.createRadialGradient(64,64,2,64,64,62);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(160,210,255,.9)');g.addColorStop(1,'rgba(80,140,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);
  const t=new T.CanvasTexture(c);FX.arcMat=new T.SpriteMaterial({map:t,transparent:true,depthWrite:false,blending:T.AdditiveBlending});
  FX.arcs=[];['KM2','KM3'].forEach(k=>{bot.forEach(b=>{const s=new T.Sprite(FX.arcMat.clone());s.position.copy(anc(k,b)).add(V(0,.02,.01));s.scale.setScalar(.0001);s.userData.k=k;S.add(s);FX.arcs.push(s)})});
  const sc=document.createElement('canvas');sc.width=sc.height=128;const y=sc.getContext('2d');const g2=y.createRadialGradient(64,64,2,64,64,62);g2.addColorStop(0,'rgba(255,255,230,1)');g2.addColorStop(.3,'rgba(255,120,40,.9)');g2.addColorStop(1,'rgba(255,40,0,0)');y.fillStyle=g2;y.fillRect(0,0,128,128);
  FX.boom=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(sc),transparent:true,depthWrite:false,blending:T.AdditiveBlending}));FX.boom.position.copy(anc('KM3','t_4T2')).add(V(-.035,-.01,.03));FX.boom.scale.setScalar(.0001);S.add(FX.boom);
  FX.light=new T.PointLight('#ff6a2a',0,1.2);FX.light.position.copy(FX.boom.position).add(V(0,0,.08));S.add(FX.light)}
 cam=new T.PerspectiveCamera(30,W/H,.01,30);return Object.keys(WG)}
function wp(name,an){if(name==='motor')return wpos(motor).add(V(0,.09,0)).toArray();const o=D[name]||(P&&P.getObjectByName(name))||S.getObjectByName(name);if(!o)return[0,1,0];const t=an?o.getObjectByName(an):o;if(!an){const b=new T.Box3().setFromObject(o);return b.getCenter(new T.Vector3()).toArray()}return wpos(t).toArray()}
function makeCallout(txt,col){const c=document.createElement('canvas');c.width=1024;c.height=160;const x=c.getContext('2d');x.font='bold 76px Arial';const w=Math.min(1000,x.measureText(txt).width+80);
 x.fillStyle='rgba(15,23,42,.92)';x.beginPath();x.roundRect(0,10,w,140,26);x.fill();x.fillStyle=col||'#facc15';x.fillRect(0,10,14,140);x.fillStyle='#fff';x.textBaseline='middle';x.fillText(txt,40,82);
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;const sp=new T.Sprite(new T.SpriteMaterial({map:t,transparent:true,depthTest:false}));sp.renderOrder=999;sp.center.set(0,.5);sp.userData.ar=1024/160;
 const ln=new T.Line(new T.BufferGeometry().setFromPoints([new T.Vector3(),new T.Vector3()]),new T.LineBasicMaterial({color:col||'#facc15',transparent:true,depthTest:false}));ln.renderOrder=998;
 const dot=new T.Mesh(new T.SphereGeometry(1,16,12),new T.MeshBasicMaterial({color:col||'#facc15',transparent:true,depthTest:false}));dot.renderOrder=998;S.add(sp,ln,dot);return{sp,ln,dot}}
function camAt(keys,t){let i=0;while(i<keys.length-1&&keys[i+1][0]<=t)i++;const a=keys[i],b=keys[i+1];
 if(!b||t<=a[0])return a;const dur=Math.min(b[0]-a[0],b[8]||1.6),st=b[0]-dur;if(t<st)return a;const k=ease((t-st)/dur);return a.map((v,j)=>j==0?t:v+(b[j]-v)*k)}
let SEG=null,COS=[];
function setSeg(seg){SEG=seg;COS.forEach(c=>S.remove(c.sp,c.ln,c.dot));COS=(seg.callouts||[]).map(c=>Object.assign(makeCallout(c[3],c[6]),{c}));cam.aspect=W/H;cam.updateProjectionMatrix()}
function ramp(tl,t){if(!tl||!tl.length)return 0;let i=0;while(i<tl.length-1&&tl[i+1][0]<=t)i++;const a=tl[i],b=tl[i+1];if(t<=a[0]||!b)return t<a[0]?tl[0][1]:a[1];return a[1]+(b[1]-a[1])*ease((t-a[0])/(b[0]-a[0]))}
function val(tl,t,d){let v=d;(tl||[]).forEach(([a,x])=>{if(t>=a)v=x});return v}
function emis(m,col,k){if(!m.userData.c0)m.userData.c0=1;m.emissive=new T.Color(col);m.emissiveIntensity=k}
function devState(s){
 EP29DETAIL.state({x0:s.x0,x1:s.x1,x2:s.x2,y0:s.k1,y1:s.y1!=null?s.y1:s.k2,y2:s.y2!=null?s.y2:s.k3,lamp:s.k3,cont:s.k1,trip:s.trip,pressStart:s.pS,pressStop:s.pT});
 [['KM2','k2'],['KM3','k3']].forEach(([n,k])=>{const f=D[n].getObjectByName('plunger_flag');if(f)f.position.z=s[k]?.0608:.0626});
 [['KM1','k1'],['KM2','k2'],['KM3','k3']].forEach(([n,k])=>{const f=D[n].getObjectByName('plunger_flag');f&&f.traverse(q=>{if(q.isMesh){if(!q.userData.mm){q.material=q.material.clone();q.userData.mm=1}emis(q.material,'#22c55e',s[k]?.9:0)}})})}
let spinA=0,lastT=null,spinV=0;
function frame(t){const s=SEG;const st=Object.assign({},val(s.state,t,{}));devState(st);door.rotation.y=-1.95*ramp(s.door||[[0,1]],t);
 // motor: target speed 0 / .6 (star) / 1 (delta)
 const tgt=st.k1?(st.k3?1:st.k2?.62:0):0;const dt=lastT==null?0:Math.max(0,Math.min(.1,t-lastT));if(lastT==null||t<lastT-.001)spinV=tgt;lastT=t;
 spinV+=(tgt-spinV)*Math.min(1,dt/(tgt>spinV?.7:1.2));spinA+=dt*spinV*7.5;shaftG.rotation.z=-spinA;motor.position.y=.595+(spinV>.5?Math.sin(t*95)*.00035:0);
 if(FX.cpl){FX.cpl.bd.material.opacity=Math.max(0,spinV-.25)*.95;FX.cpl.bd.rotation.z=spinA*.3}
 // glow
 Object.values(WG).forEach(g=>g.mats.forEach(m=>{m.emissive=new T.Color('#000');m.emissiveIntensity=0}));
 const auto=[];if(st.k1)auto.push(['line','#38bdf8'],['u1','#38bdf8'],['cable','#38bdf8']);if(st.k3)auto.push(['u2','#38bdf8']);if(st.k2)auto.push(['star','#facc15']);
 if(st.k3)auto.push(['aux','#22c55e']);if(st.k1)auto.push(['y0','#38bdf8']);if(st.k2)auto.push(['y1','#38bdf8']);if(st.k3)auto.push(['y2','#38bdf8']);
 if(s.autoglow!==0)auto.forEach(([n,c])=>(WG[n]||{mats:[]}).mats.forEach(m=>{m.emissive=new T.Color(c);m.emissiveIntensity=n=='cable'?.15:1.1}));
 (s.glow||[]).forEach(([a,b,names,col])=>{if(t<a||t>b)return;const k=Math.min(1,(t-a)/.4,(b-t)/.4)*(.65+.35*Math.sin(t*7));names.forEach(n=>(WG[n]||{mats:[]}).mats.forEach(m=>{m.emissive=new T.Color(col||'#38bdf8');m.emissiveIntensity=2.4*k}))});
 // FX
 const arc=val(s.arc,t,null),boom=val(s.boom,t,null);
 FX.arcs.forEach((sp,i)=>{const on=arc&&sp.userData.k===arc;const fl=on?(.6+.4*Math.abs(Math.sin(t*61+i*7)))*(Math.random()*.3+.7):0;sp.scale.setScalar(.0001+fl*.03);sp.material.opacity=fl});
 const bk=boom!=null&&t>=boom?Math.max(0,1-(t-boom)/1.2):0;FX.boom.scale.setScalar(.0001+bk*.07*(1+.2*Math.sin(t*50)));FX.boom.material.opacity=bk*.9;FX.light.intensity=bk*1.2;
 // camera
 const c=camAt(s.cam,t);cam.fov=c[7]||30;cam.updateProjectionMatrix();
 const dr=s.drift===0?0:(s.drift||1);const ph=t*.35;const pos=new T.Vector3(c[1],c[2],c[3]),tg=new T.Vector3(c[4],c[5],c[6]);const off=pos.clone().sub(tg);const d=off.length();
 off.applyAxisAngle(new T.Vector3(0,1,0),Math.sin(ph)*.035*dr);pos.copy(tg).add(off);pos.y+=Math.sin(ph*.7)*d*.012*dr;
 if(bk>0){pos.x+=Math.sin(t*90)*.004*bk;pos.y+=Math.cos(t*77)*.004*bk}
 cam.position.copy(pos);cam.lookAt(tg);
 COS.forEach(o=>{const [a,b,tgt,txt,dx,dy]=o.c;const vis=t>=a&&t<=b;[o.sp,o.ln,o.dot].forEach(q=>q.visible=vis);if(!vis)return;const k=Math.min(1,(t-a)/.35,(b-t)/.3);
  const p=new T.Vector3(...(typeof tgt=='string'?wp(...tgt.split(':')):tgt));const dist=cam.position.distanceTo(p);const sc=dist*Math.tan(cam.fov*Math.PI/360)*2*.06;
  const lp=p.clone().add(new T.Vector3(dx*dist*.25,dy*dist*.25,0).applyQuaternion(cam.quaternion));o.sp.position.copy(lp);o.sp.scale.set(sc*o.sp.userData.ar*k,sc,1);o.sp.material.opacity=k;
  o.ln.geometry.setFromPoints([p,lp]);o.ln.material.opacity=k;o.dot.position.copy(p);o.dot.scale.setScalar(dist*.006);o.dot.material.opacity=k});
 R.render(S,cam);return R.domElement.toDataURL('image/jpeg',.9)}
window.R30={init,setSeg,frame,wp,get cam(){return cam}};
})();
