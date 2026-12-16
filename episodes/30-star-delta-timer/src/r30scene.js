/* EP30 star-delta 3D scene (runs in the Inkstroke page after EP29DETAIL loaded the ChatGPT GLBs).
   Devices: plc29.glb, contactor-ol.glb (KM1 with overload; KM2/KM3 with the overload hidden), pb-start/pb-stop/lamp-run, motor29.
   Wires are drawn here between the GLB terminal anchors so the current path can glow. */
(function(){
const T=THREE;let R,S,cam,W=1920,H=1080,motor,shaftG,D={},WG={},FX={};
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
 // enclosure (open front) + mounting plate
 const enc=SM('#c9ccd0',.3,.55);const ex=0,ey=1.0,ew=.46,eh=.54,ed=.2;
 boxM(S,ew,eh,.006,enc,ex,ey,-.12);boxM(S,.006,eh,ed,enc,ex-ew/2,ey,-.12+ed/2);boxM(S,.006,eh,ed,enc,ex+ew/2,ey,-.12+ed/2);boxM(S,ew,.006,ed,enc,ex,ey+eh/2,-.12+ed/2);boxM(S,ew,.006,ed,enc,ex,ey-eh/2,-.12+ed/2);
 const plate=SM('#b8bcc0',.85,.35);boxM(S,.42,.49,.003,plate,0,1.0,-.112);const PZ=-.1105;
 const rail=SM('#d9dde0',.95,.3),duct=SM('#8e9399',0,.7);
 [1.13,.92].forEach(y=>boxM(S,.40,.035,.0075,rail,0,y,PZ+.004));
 [1.215,1.045,.785].forEach(y=>boxM(S,.40,.035,.04,duct,0,y,PZ+.02));
 // devices
 const G=EP28G;const put=(src,name,x,y,z)=>{const o=src.clone(true);o.name=name;o.position.set(x,y,z);o.traverse(q=>{if(q.isMesh){q.castShadow=q.receiveShadow=true;if(q.material&&!Array.isArray(q.material))q.material=q.material.clone()}});S.add(o);D[name]=o;return o};
 put(G.plc29,'plc',-.15,1.085,PZ+.008);
 put(G.contactor29,'KM1',-.05,.81,PZ+.008);
 ['KM2','KM3'].forEach((n,i)=>{const o=put(G.contactor29,n,.035+i*.07,.81,PZ+.008);['overload','ol_reset','ol_dial'].forEach(k=>{const q=o.getObjectByName(k);if(q)q.visible=false});
  o.traverse(q=>{if(/^t_(95|96|97|98|U|V|W)$/.test(q.name))q.userData.hidden=1})});
 // star bridge on KM2 outputs
 S.updateMatrixWorld(true);
 {const a=anc('KM2','t_1L1'),c=anc('KM2','t_5L3');const b=boxM(S,c.x-a.x+.008,.004,.003,SM('#b87333',.9,.3),(a.x+c.x)/2,a.y+.004,a.z+.002);b.name='starBridge';WG.star={mats:[b.material],objs:[b]}}
 // labels under devices
 [['KM1','KM1 MAIN'],['KM2','KM2 STAR'],['KM3','KM3 DELTA']].forEach(([n,t])=>{const p=wpos(D[n]);const l=label(t.split(' ')[0]);l.position.set(p.x,p.y-.012,PZ+.012);S.add(l)});
 // push-button station on the wall right of the enclosure
 const st=new T.Group();st.position.set(.36,1.0,-.1);S.add(st);const yb=SM('#e2b714',.1,.45);boxM(st,.09,.26,.07,yb,0,0,.0);
 D.pbS=G.pbStart29.clone(true);D.pbS.position.set(0,.06,.035);D.pbS.name='pbS';st.add(D.pbS);
 D.pbT=G.pbStop29.clone(true);D.pbT.position.set(0,-.015,.035);D.pbT.name='pbT';st.add(D.pbT);
 D.lamp=G.lamp29.clone(true);D.lamp.position.set(0,-.09,.035);D.lamp.name='lamp';st.add(D.lamp);
 [D.pbS,D.pbT,D.lamp].forEach(o=>o.traverse(q=>{if(q.isMesh&&q.material&&!Array.isArray(q.material))q.material=q.material.clone()}));
 // motor on stand
 const sd=new T.Group();sd.position.set(.78,0,.2);S.add(sd);const sm=SM('#566173',.7,.35);boxM(sd,.42,.03,.3,sm,0,.58,0);[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>boxM(sd,.03,.58,.03,sm,a*.18,.29,b*.12));
 motor=G.motor29.clone(true);motor.scale.setScalar(1.7);motor.position.set(.78,.595,.2);motor.rotation.y=-.5;S.add(motor);motor.traverse(o=>{if(o.isMesh){o.castShadow=o.receiveShadow=true}});shaftG=motor.getObjectByName('shaft');
 {const a=motor.getObjectByName('anchor_shaft');const cpl=new T.Group();const stl=SM('#c9ced3',.9,.28);const hub=new T.Mesh(new T.CylinderGeometry(.015,.015,.012,40),stl);hub.rotation.x=Math.PI/2;cpl.add(hub);
  const sp=new T.Mesh(new T.BoxGeometry(.004,.03,.0125),SM('#f2b705',0,.45));cpl.add(sp);
  const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');const gr=x.createRadialGradient(128,128,20,128,128,124);gr.addColorStop(0,'rgba(200,206,212,0)');gr.addColorStop(.35,'rgba(200,206,212,.55)');gr.addColorStop(.8,'rgba(242,183,5,.45)');gr.addColorStop(1,'rgba(242,183,5,0)');x.fillStyle=gr;x.beginPath();x.arc(128,128,124,0,7);x.fill();
  const bt=new T.CanvasTexture(c);bt.colorSpace=T.SRGBColorSpace;const bd=new T.Mesh(new T.CircleGeometry(.0165,48),new T.MeshBasicMaterial({map:bt,transparent:true,opacity:0,depthWrite:false}));bd.position.z=.0072;cpl.add(bd);
  cpl.position.set(0,0,a.position.z);shaftG.add(cpl);FX.cpl={sp,bd}}
 S.updateMatrixWorld(true);
 // ---- power wiring ----
 const ph=['L1','L2','L3'],top=['t_1L1','t_3L2','t_5L3'],bot=['t_2T1','t_4T2','t_6T3'];
 const yIn=1.045;
 ph.forEach((p,i)=>{const dz=i*.004;
  // supply from duct to KM1 and KM3 tops
  ['KM1','KM3'].forEach(k=>{const a=anc(k,top[i]);wire('line',[V(a.x,yIn,a.z+.012+dz),V(a.x,a.y,a.z+.012+dz),a],p)});
  // KM1 overload outputs U,V,W -> down to bottom duct (U1 V1 W1)
  {const a=anc('KM1',['t_U','t_V','t_W'][i]);wire('u1',[a,V(a.x,a.y,a.z+.01),V(a.x,.785,a.z+.01)],p)}
  // KM3 outputs (W2 U2 V2) -> down to duct, and branch to KM2 inputs
  {const a=anc('KM3',bot[i]);wire('u2',[a,V(a.x,a.y,a.z+.01),V(a.x,.785,a.z+.01)],p);
   const b=anc('KM2',bot[i]);const y=a.y-.012-dz*2;wire('u2',[V(a.x,y,a.z+.01),V(b.x,y,a.z+.01),V(b.x,b.y,b.z+.01),b],p)}});
 // cable panel bottom -> motor terminal box
 {const m=motor.getObjectByName('anchor_tbox');const p3=wpos(m);const p0=V(.03,.785,-.07),p1=V(.03,.69,-.05);
  const c=new T.CatmullRomCurve3([p0,p1,V(.25,.62,.06),V(.5,.62,.18),V(p3.x-.06,p3.y+.03,p3.z),p3]);const cm=SM('#1d1f22',0,.6);const cab=new T.Mesh(new T.TubeGeometry(c,80,.011,12),cm);cab.castShadow=true;S.add(cab);WG.cable={mats:[cm],objs:[cab]}}
 // ---- control wiring PLC -> coils ----
 const plcY=['t_Y0','t_Y1','t_Y2'],km=['KM1','KM2','KM3'];
 km.forEach((k,i)=>{const a=anc('plc',plcY[i]),b=anc(k,'t_A1');wire('y'+i,route(a,b,1.045-.03-i*.006,.01+i*.002),'ctl',.0011)});
 ['t_X0','t_X1','t_X2'].forEach((n,i)=>{const a=anc('plc',n);wire('x'+i,[a,V(a.x,a.y,a.z+.012),V(a.x,1.215,a.z+.012)],'ctl',.0011)});
 // interlock: KM3 aux NC 21-22 in KM2 coil path, KM2 aux NC 21-22 in KM3 coil path
 [['KM3','KM2'],['KM2','KM3']].forEach(([a,b],i)=>{const p=anc(a,'t_21'),q=anc(a,'t_22');wire('nc'+b,[V(p.x,1.045,p.z+.006),V(p.x,p.y,p.z+.006),p],'red',.0011);wire('nc'+b,[q,V(q.x,q.y,q.z+.009),V(q.x+.0035,q.y,q.z+.009),V(q.x+.0035,1.045,q.z+.009)],'red',.0011)});
 // lamp via KM3 aux NO 13-14
 {const p=anc('KM3','t_13'),q=anc('KM3','t_14');wire('aux',[V(p.x,1.045,p.z+.006),V(p.x,p.y,p.z+.006),p],'blue',.0011);wire('aux',[q,V(q.x,q.y,q.z+.009),V(q.x-.0035,q.y,q.z+.009),V(q.x-.0035,1.045,q.z+.009)],'blue',.0011)}
 // FX: arc spark + short flash
 {const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');const g=x.createRadialGradient(64,64,2,64,64,62);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(160,210,255,.9)');g.addColorStop(1,'rgba(80,140,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);
  const t=new T.CanvasTexture(c);FX.arcMat=new T.SpriteMaterial({map:t,transparent:true,depthWrite:false,blending:T.AdditiveBlending});
  FX.arcs=[];['KM2','KM3'].forEach(k=>{bot.forEach(b=>{const s=new T.Sprite(FX.arcMat.clone());s.position.copy(anc(k,b)).add(V(0,.02,.01));s.scale.setScalar(.0001);s.userData.k=k;S.add(s);FX.arcs.push(s)})});
  const sc=document.createElement('canvas');sc.width=sc.height=128;const y=sc.getContext('2d');const g2=y.createRadialGradient(64,64,2,64,64,62);g2.addColorStop(0,'rgba(255,255,230,1)');g2.addColorStop(.3,'rgba(255,120,40,.9)');g2.addColorStop(1,'rgba(255,40,0,0)');y.fillStyle=g2;y.fillRect(0,0,128,128);
  FX.boom=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(sc),transparent:true,depthWrite:false,blending:T.AdditiveBlending}));FX.boom.position.copy(anc('KM3','t_4T2')).add(V(-.035,-.01,.03));FX.boom.scale.setScalar(.0001);S.add(FX.boom);
  FX.light=new T.PointLight('#ff6a2a',0,1.2);FX.light.position.copy(FX.boom.position).add(V(0,0,.08));S.add(FX.light)}
 cam=new T.PerspectiveCamera(30,W/H,.01,30);return Object.keys(WG)}
function wp(name,an){if(name==='motor')return wpos(motor).add(V(0,.09,0)).toArray();const o=D[name]||S.getObjectByName(name);if(!o)return[0,1,0];const t=an?o.getObjectByName(an):o;if(!an){const b=new T.Box3().setFromObject(o);return b.getCenter(new T.Vector3()).toArray()}return wpos(t).toArray()}
function makeCallout(txt,col){const c=document.createElement('canvas');c.width=1024;c.height=160;const x=c.getContext('2d');x.font='bold 76px Arial';const w=Math.min(1000,x.measureText(txt).width+80);
 x.fillStyle='rgba(15,23,42,.92)';x.beginPath();x.roundRect(0,10,w,140,26);x.fill();x.fillStyle=col||'#facc15';x.fillRect(0,10,14,140);x.fillStyle='#fff';x.textBaseline='middle';x.fillText(txt,40,82);
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;const sp=new T.Sprite(new T.SpriteMaterial({map:t,transparent:true,depthTest:false}));sp.renderOrder=999;sp.center.set(0,.5);sp.userData.ar=1024/160;
 const ln=new T.Line(new T.BufferGeometry().setFromPoints([new T.Vector3(),new T.Vector3()]),new T.LineBasicMaterial({color:col||'#facc15',transparent:true,depthTest:false}));ln.renderOrder=998;
 const dot=new T.Mesh(new T.SphereGeometry(1,16,12),new T.MeshBasicMaterial({color:col||'#facc15',transparent:true,depthTest:false}));dot.renderOrder=998;S.add(sp,ln,dot);return{sp,ln,dot}}
function camAt(keys,t){let i=0;while(i<keys.length-1&&keys[i+1][0]<=t)i++;const a=keys[i],b=keys[i+1];
 if(!b||t<=a[0])return a;const dur=Math.min(b[0]-a[0],b[8]||1.6),st=b[0]-dur;if(t<st)return a;const k=ease((t-st)/dur);return a.map((v,j)=>j==0?t:v+(b[j]-v)*k)}
let SEG=null,COS=[];
function setSeg(seg){SEG=seg;COS.forEach(c=>S.remove(c.sp,c.ln,c.dot));COS=(seg.callouts||[]).map(c=>Object.assign(makeCallout(c[3],c[6]),{c}));cam.aspect=W/H;cam.updateProjectionMatrix()}
function val(tl,t,d){let v=d;(tl||[]).forEach(([a,x])=>{if(t>=a)v=x});return v}
function emis(m,col,k){if(!m.userData.c0)m.userData.c0=1;m.emissive=new T.Color(col);m.emissiveIntensity=k}
function devState(s){
 [['KM1','k1'],['KM2','k2'],['KM3','k3']].forEach(([n,k])=>{const f=D[n].getObjectByName('plunger_flag');if(f)f.position.z=s[k]?.0608:.0626;f&&f.traverse(q=>{if(q.isMesh)emis(q.material,'#22c55e',s[k]?.9:0)})});
 D.KM1.traverse(o=>{if(o.name==='ol_reset'){if(o.userData.z0===undefined)o.userData.z0=o.position.z;o.position.z=o.userData.z0+(s.trip?.002:0)}});
 const ledOn={x0:s.x0,x1:s.x1,x2:s.x2,y0:s.k1&&!s.nolink,y1:s.y1!=null?s.y1:s.k2,y2:s.y2!=null?s.y2:s.k3,power:1,run:1};
 D.plc.traverse(o=>{const m=/^led_(power|run|error|x\d|y\d)$/.exec(o.name);if(!m)return;const on=!!ledOn[m[1]];o.traverse(q=>{if(q.isMesh)emis(q.material,m[1]=='power'||m[1]=='run'?'#2bff6a':'#ffb020',on?3:0)})});
 D.lamp.traverse(o=>{if(o.name==='led_lamp')o.traverse(q=>{if(q.isMesh){if(!q.userData.cc)q.userData.cc=q.material.color.clone();emis(q.material,'#12b83c',s.k3?1.8:0);q.material.color.copy(s.k3?new T.Color('#2fd45a'):q.userData.cc)}})});
 [[D.pbS,'pS'],[D.pbT,'pT']].forEach(([d,k])=>d.traverse(o=>{if(o.name==='cap'){if(o.userData.z0===undefined)o.userData.z0=o.position.z;o.position.z=o.userData.z0-(s[k]?.0015:0)}}))}
let spinA=0,lastT=null,spinV=0;
function frame(t){const s=SEG;const st=Object.assign({},val(s.state,t,{}));devState(st);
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
