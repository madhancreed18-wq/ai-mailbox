/* EP31 Modbus RTU 3D scene. EP29 ChatGPT panel + EP31 ChatGPT devices (plc31, analog card, energy meter, VFD on the plate;
   temperature controller + HMI on the door), RS-485 daisy chain, packets, bit train, register drawers, byte blocks, stickman cut-outs. */
(function(){
const T=THREE;let KEY,CH=[],R,S,cam,W=1920,H=1080,P,door,D={},WG={},FX={},BUS=null,BUSPTS=[],BUSU={},SPR={};
const ease=x=>x<=0?0:x>=1?1:x*x*(3-2*x);const V=(x,y,z)=>new T.Vector3(x,y,z);
function env(r){const pm=new T.PMREMGenerator(r),es=new T.Scene();es.add(new T.Mesh(new T.SphereGeometry(20,32,16),new T.MeshBasicMaterial({side:T.BackSide,color:'#b9c3cf'})));
 [[0,8,0,10,4],[6,3,4,3,3],[-6,4,2,3,3]].forEach(([x,y,z,w,h])=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:'#fff',side:T.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);es.add(m)});return pm.fromScene(es,.03).texture}
const SM=(c,m,r)=>new T.MeshStandardMaterial({color:c,metalness:m||0,roughness:r==null?.6:r});
function boxM(p,w,h,d,m,x,y,z){const o=new T.Mesh(new T.BoxGeometry(w,h,d),m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;p.add(o);return o}
function wpos(o){const v=new T.Vector3();o.getWorldPosition(v);return v}
function anc(dev,n){const a=D[dev].getObjectByName(n);return a?wpos(a):wpos(D[dev])}
function canvasTex(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.flipY=false;return{c,x:c.getContext('2d'),t,last:null}}
function textSprite(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;const s=new T.Sprite(new T.SpriteMaterial({map:t,transparent:true,depthTest:false}));s.renderOrder=990;s.userData={c,x:c.getContext('2d'),t,last:null,ar:w/h};S.add(s);return s}
function drawLabel(s,txt,col,bg){const u=s.userData,key=txt+col+bg;if(u.last===key)return;u.last=key;const x=u.x,w=u.c.width,h=u.c.height;x.clearRect(0,0,w,h);
 x.font=`bold ${Math.round(h*.5)}px Arial`;const bw=w>300?Math.min(w-8,x.measureText(txt).width+h*.7):w-8;const x0=(w-bw)/2;
 x.fillStyle=bg||'rgba(15,23,42,.92)';x.beginPath();x.roundRect(x0,4,bw,h-8,h*.18);x.fill();x.strokeStyle=col||'#facc15';x.lineWidth=h*.06;x.stroke();
 x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';x.fillText(txt,w/2,h/2+2,w-h*.4);u.t.needsUpdate=true}
/* ---------- displays ---------- */
const DISP={};
function setupDisplay(key,mesh,w,h,draw){if(!mesh)return;const ct=canvasTex(w,h);mesh.material=new T.MeshBasicMaterial({map:ct.t,toneMapped:false});DISP[key]={ct,draw}}
function updDisplay(key,val){const d=DISP[key];if(!d)return;const k=JSON.stringify(val);if(d.ct.last===k)return;d.ct.last=k;d.draw(d.ct.x,d.ct.c.width,d.ct.c.height,val);d.ct.t.needsUpdate=true}
function lcdDraw(x,w,h,v){x.fillStyle=v&&v.err?'#f5d0c8':'#bfe3c6';x.fillRect(0,0,w,h);x.fillStyle='#10261a';x.textAlign='right';x.textBaseline='middle';
 const lines=(v&&v.lines)||['230.5 V','15.2 A','50.0 Hz'];const n=lines.length;lines.forEach((l,i)=>{x.font=`bold ${Math.round(h/(n+.6))}px "Courier New",monospace`;x.fillText(l,w-10,h*(i+.75)/(n+.5))})}
function segDraw(col){return (x,w,h,v)=>{x.fillStyle='#120606';x.fillRect(0,0,w,h);x.fillStyle=col;x.font=`bold ${Math.round(h*.82)}px "Courier New",monospace`;x.textAlign='right';x.textBaseline='middle';x.shadowColor=col;x.shadowBlur=h*.15;x.fillText(String(v==null?'':v),w-6,h*.55);x.shadowBlur=0}}
function hmiDraw(x,w,h,v){x.fillStyle='#0b1220';x.fillRect(0,0,w,h);x.fillStyle='#1e3a8a';x.fillRect(0,0,w,h*.14);x.fillStyle='#fff';x.font=`bold ${h*.09}px Arial`;x.textAlign='left';x.textBaseline='middle';x.fillText((v&&v.title)||'LINE 1',w*.04,h*.07);
 const rows=(v&&v.rows)||[];const rh=Math.min(h*.12,(h*.84)/Math.max(1,rows.length));x.font=`${rh*.62}px Arial`;rows.forEach((r,i)=>{const y=h*.16+rh*(i+.5);x.fillStyle=i%2?'#111c33':'#16233f';x.fillRect(0,y-rh/2,w,rh);x.fillStyle='#cbd5e1';x.textAlign='left';x.fillText(r[0],w*.04,y);x.fillStyle=r[2]||'#4ade80';x.textAlign='right';x.font=`bold ${rh*.62}px Arial`;x.fillText(r[1],w*.96,y);x.font=`${rh*.62}px Arial`})}
/* ---------- wires / tubes ---------- */
function tube(name,pts,col,r,closed){const m=new T.MeshStandardMaterial({color:col,roughness:.5});const c=new T.CatmullRomCurve3(pts,false,'centripetal');const g=new T.Mesh(new T.TubeGeometry(c,Math.max(16,pts.length*12),r||.0016,8),m);g.castShadow=true;S.add(g);(WG[name]=WG[name]||{mats:[],objs:[]});WG[name].mats.push(m);WG[name].objs.push(g);return{g,c}}
function init(w,h){W=w;H=h;R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.12;R.outputColorSpace=T.SRGBColorSpace;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
 S=new T.Scene();S.background=new T.Color('#141c2b');S.environment=env(R);S.environmentIntensity=.75;S.fog=new T.Fog('#141c2b',5,11);
 S.add(new T.HemisphereLight('#fff','#6b7686',.6));const key=new T.DirectionalLight('#fff6ea',2.1);key.position.set(1.6,3,2.6);key.castShadow=true;key.shadow.mapSize.set(1536,1536);key.shadow.bias=-.0004;key.shadow.normalBias=.01;['left','bottom'].forEach(k=>key.shadow.camera[k]=-1.6);['right','top'].forEach(k=>key.shadow.camera[k]=1.6);key.shadow.camera.near=.5;key.shadow.camera.far=8;S.add(key);KEY=key;S.add(key.target);
 const rim=new T.DirectionalLight('#cfe0ff',.7);rim.position.set(-2,2,-1.5);S.add(rim);
 const wall=new T.Mesh(new T.PlaneGeometry(14,6),SM('#2a3447',0,.9));wall.position.set(0,3,-.13);wall.receiveShadow=true;S.add(wall);
 const fl=new T.Mesh(new T.PlaneGeometry(14,8),SM('#3a4352',.1,.6));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;S.add(fl);
 const G=EP28G;P=G.panel29.clone(true);P.position.set(0,.6,0);S.add(P);P.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}});
 door=P.getObjectByName('door');['relay','plc29m'].forEach(n=>{const o=P.getObjectByName(n);if(o)o.visible=false});
 P.traverse(o=>{if(/^w29_t_(13|14|Y1|Y0|A1)$/.test(o.name)||/^wire_(coil|y0)$/.test(o.name))o.visible=false});
 S.updateMatrixWorld(true);
 const put=(k,name,x,y,z,parent)=>{const o=G['m31_'+k].clone(true);o.name=name;o.traverse(q=>{if(q.isMesh){q.castShadow=q.receiveShadow=true;if(q.material&&!Array.isArray(q.material))q.material=q.material.clone()}});o.position.set(x,y,z);(parent||S).add(o);D[name]=o;return o};
 const PZ=-.112+.6*0;const py=.6;
 put('plc31','plc',-.085,py+.424,-.112);put('analog-card','card',-.085+.0252,py+.424,-.112);
 put('energy-meter','meter',-.01,py+.245,-.112);put('vfd-small','vfd',.122,py+.2335,-.112);
 // models are bottom-centre; push their back onto the plate
 ['plc','card','meter','vfd'].forEach(n=>{const b=new T.Box3().setFromObject(D[n]);D[n].position.z+=(-.112-b.min.z)});
 // door devices (front faces +Z when closed): HMI on top, temperature controller under the buttons
 S.updateMatrixWorld(true);
 {const o=put('hmi-7in','hmi',0,py+.615,0);const b=new T.Box3().setFromObject(o);o.position.z+=(.112+.004-b.max.z)+(b.max.z-b.min.z)-.018;door.attach(o)}
 {const o=put('temp-controller','tc',0,py+.30,0);const b=new T.Box3().setFromObject(o);o.position.z+=(.118-b.max.z)+.006;door.attach(o)}
 // pressure transmitter on a pipe to the right of the panel
 {const g=new T.Group();g.position.set(.95,1.05,0);S.add(g);const pm=SM('#9aa3ad',.85,.3);const pipe=new T.Mesh(new T.CylinderGeometry(.03,.03,1.4,24),pm);pipe.rotation.z=Math.PI/2;pipe.position.set(.7,0,0);g.add(pipe);
  boxM(g,.04,.06,.04,pm,0,.04,0);const o=put('pressure-tx','ptx',0,.07,0,g);D.ptxG=g}
 // displays
 {const m=D.meter.getObjectByName('lcd');setupDisplay('meter',m,512,320,lcdDraw)}
 {const dd=D.vfd.getObjectByName('display_digits');if(dd)dd.visible=false;setupDisplay('vfd',D.vfd.getObjectByName('display'),384,160,segDraw('#ff3b30'))}
 {['disp_pv_digits','disp_sv_digits'].forEach(n=>{const q=D.tc.getObjectByName(n);if(q)q.visible=false});setupDisplay('pv',D.tc.getObjectByName('disp_pv'),256,128,segDraw('#ff3b30'));setupDisplay('sv',D.tc.getObjectByName('disp_sv'),256,128,segDraw('#3bff6a'))}
 setupDisplay('hmi',D.hmi.getObjectByName('screen'),640,400,hmiDraw);
 S.updateMatrixWorld(true);
 // ---- RS-485 bus: PLC COM2 -> meter A/B -> VFD 485 -> terminal strip -> door -> TC ----
 // RS-485 terminals: two-core (D+/A white, D-/B blue) into each device's 485 terminals; cable splits ~25 mm below
 const P1=anc('plc','t_485p'),P2=anc('plc','t_485n'),M1=anc('meter','t_A'),M2=anc('meter','t_B'),V1=anc('vfd','t_485p'),V2=anc('vfd','t_485n');
 // PLC: add a visible RS-485 terminal block (D+ D- SG) at the PLC's 485 port
 {const c=document.createElement('canvas');c.width=256;c.height=96;const x=c.getContext('2d');x.fillStyle='#1f7a3a';x.fillRect(0,0,256,96);x.fillStyle='#fff';x.font='bold 30px Arial';x.textAlign='center';x.fillText('D+',48,34);x.fillText('D-',128,34);x.fillText('SG',208,34);
  x.font='bold 22px Arial';x.fillText('RS-485',128,82);const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;
  const mid=P1.clone().lerp(P2,.5).add(V(.0025,0,0));const mats=[SM('#1f7a3a',0,.6),SM('#1f7a3a',0,.6),SM('#1f7a3a',0,.6),SM('#1f7a3a',0,.6),new T.MeshStandardMaterial({map:tx,roughness:.6}),SM('#1f7a3a',0,.6)];
  const tb=new T.Mesh(new T.BoxGeometry(.017,.011,.007),mats);tb.position.copy(mid).add(V(0,.0,.0035));S.add(tb);
  [P1,P2,P2.clone().add(P2.clone().sub(P1))].forEach(p=>{const sc=new T.Mesh(new T.CylinderGeometry(.0015,.0015,.002,12),SM('#c9ced4',.9,.3));sc.rotation.x=Math.PI/2;sc.position.copy(p).add(V(0,.0035,.0075));S.add(sc)})}
 const split=(a,b,dy,dz)=>a.clone().lerp(b,.5).add(V(0,dy,dz));
 const pA=split(P1,P2,-.026,.022),mA=split(M1,M2,-.03,.022),vA=split(V1,V2,-.03,.022);
 FX.cores=[];const core=(from,to,col,key)=>{const c=new T.CatmullRomCurve3([from,from.clone().lerp(to,.5).add(V(0,0,.008)),to.clone().add(V(0,-.004,.006)),to.clone().add(V(0,0,.002))]);const m=new T.Mesh(new T.TubeGeometry(c,24,.0011,8),SM(col,0,.5));S.add(m);FX.cores.push({m,key})};
 [[P1,'#f2f2f2'],[P2,'#2f6fc0']].forEach(([p,c])=>core(pA,p,c,'plc'));[[M1,'#f2f2f2'],[M2,'#2f6fc0']].forEach(([p,c])=>core(mA,p,c,'meter'));[[V1,'#f2f2f2'],[V2,'#2f6fc0']].forEach(([p,c])=>core(vA,p,c,'vfd'));
 const yd=.6+.221;
 {const DZ=-.078,D1=.6+.389,D2=.6+.221,xv=mA.x-.047;
 BUSPTS=[pA,V(pA.x,pA.y-.008,pA.z-.004),V(pA.x+.004,D1+.004,DZ+.02),V(pA.x+.012,D1,DZ),V(xv-.01,D1,DZ),V(xv,D1-.01,DZ),V(xv,D2+.012,DZ),V(xv+.01,D2,DZ),
  V(mA.x-.006,D2,DZ),V(mA.x-.002,D2+.008,DZ+.03),mA,V(mA.x+.004,D2+.008,DZ+.03),V(mA.x+.01,D2,DZ),
  V(vA.x-.008,D2,DZ),V(vA.x-.003,D2+.008,DZ+.03),vA,V(vA.x+.003,D2+.008,DZ+.03),V(vA.x+.01,D2-.002,DZ),
  V(vA.x+.03,D2-.004,DZ),V(-.2,D2-.004,DZ),V(-.24,D2-.01,DZ+.01),V(-.255,.6+.19,-.04)];}
 const busCurve=new T.CatmullRomCurve3(BUSPTS,false,'centripetal');
 const bm=new T.MeshStandardMaterial({color:'#6b4fa3',roughness:.45});BUS={curve:busCurve,mesh:new T.Mesh(new T.TubeGeometry(busCurve,260,.0028,10),bm),mat:bm};BUS.mesh.castShadow=true;S.add(BUS.mesh);WG.bus={mats:[bm],objs:[BUS.mesh]};
 // u of each device along the bus
 const N=400,pts=busCurve.getSpacedPoints(N);const nearest=p=>{let bi=0,bd=1e9;pts.forEach((q,i)=>{const d=q.distanceTo(p);if(d<bd){bd=d;bi=i}});return bi/N};
 BUSU={plc:0,meter:nearest(mA),vfd:nearest(vA),tc:1};
 // TC drop cable (rebuilt when the door moves)
 BUS.tcMat=new T.MeshStandardMaterial({color:'#6b4fa3',roughness:.45});WG.bus.mats.push(BUS.tcMat);
 // 4-20 mA pair: analog card ch1 -> bottom duct -> hinge (to the TC on the door)
 {const c1=anc('card','t_ch1p');const pts=[c1,V(c1.x,c1.y,c1.z+.02),V(c1.x+.02,.6+.40,c1.z+.03),V(-.23,.6+.40,-.05),V(-.24,.6+.25,-.04),V(-.285,.6+.2,.08)];tube('ai',pts,'#2f6fc0',.0018)}
 // termination resistors at both bus ends
 ['plc','tc'].forEach(n=>{const r=put('resistor-120','res_'+n,0,0,0);r.scale.setScalar(1.6);r.visible=false});
 // ---- wire mess (signature 1) ----
 FX.mess=[];const rnd=(a,b)=>a+Math.random()*(b-a);let seed=7;Math.random=(()=>{return()=>{seed=(seed*16807)%2147483647;return(seed-1)/2147483646}})();
 for(let i=0;i<90;i++){const a=V(rnd(-.25,.25),rnd(.6+.1,.6+.74),-.06),b=V(-.085+rnd(-.02,.02),.6+rnd(.43,.5),-.05);const m1=a.clone().lerp(b,.5).add(V(rnd(-.15,.15),rnd(-.1,.1),rnd(.02,.12)));
  const col=['#c0262a','#1d3f8a','#1a1a1a','#e2b714','#7a3b14','#2f6fc0'][i%6];const tb=tube('mess',[a,m1,b],col,.0012);tb.g.visible=false;FX.mess.push(tb.g)}
 // ---- toggle-switch bit board ----
 {const g=new T.Group();g.position.set(-.05,1.17,.34);S.add(g);boxM(g,.27,.05,.012,SM('#1f2937',.2,.6),0,.0,-.008);FX.sw=[];
  for(let i=0;i<8;i++){const o=G['m31_toggle-switch'].clone(true);o.position.set(-.1155+i*.033,-.016,0);g.add(o);const lv=o.getObjectByName('lever');const lab=textSprite(128,128);lab.userData.anchor=o;FX.sw.push({o,lv,lab})}
  FX.swG=g;g.visible=false}
 // ---- register drawers (signature 5) ----
 {FX.dr=[];const mb=new T.Box3().setFromObject(D.meter);const x0=mb.max.x+.07,y0=mb.max.y+.02;
  for(let i=0;i<4;i++){const ct=canvasTex(512,128);const mat=[SM('#8d99a6',.6,.4),SM('#8d99a6',.6,.4),SM('#8d99a6',.6,.4),SM('#8d99a6',.6,.4),new T.MeshStandardMaterial({map:ct.t,roughness:.5}),SM('#8d99a6',.6,.4)];
   ct.t.flipY=true;const m=new T.Mesh(new T.BoxGeometry(.12,.03,.05),mat);m.position.set(x0,y0-i*.034,.05);m.castShadow=true;S.add(m);m.visible=false;FX.dr.push({m,ct,base:m.position.clone()})}}
 // ---- byte blocks (signature 6) ----
 {FX.bytes=[];const labs=['01','03','00','00','00','01','84','0A'];const cols=['#2563eb','#16a34a','#ea580c','#ea580c','#9333ea','#9333ea','#dc2626','#dc2626'];
  labs.forEach((l,i)=>{const ct=canvasTex(256,256);ct.t.flipY=true;const x=ct.x;x.fillStyle=cols[i];x.fillRect(0,0,256,256);x.strokeStyle='#fff';x.lineWidth=14;x.strokeRect(7,7,242,242);x.fillStyle='#fff';x.font='bold 130px Arial';x.textAlign='center';x.textBaseline='middle';x.fillText(l,128,136);ct.t.needsUpdate=true;
   const m=new T.Mesh(new T.BoxGeometry(.022,.022,.022),new T.MeshStandardMaterial({map:ct.t,roughness:.4,emissive:'#000'}));m.visible=false;S.add(m);FX.bytes.push({m,l,col:cols[i]})})}
 // ---- generic sprites (packets, bits, tags, bubbles, X) ----
 FX.pk=[];for(let i=0;i<16;i++){const s=textSprite(256,96);s.visible=false;FX.pk.push(s)}
 FX.tags={};['plc','meter','vfd','tc'].forEach(n=>{const s=textSprite(256,96);s.visible=false;FX.tags[n]=s});
 FX.glow={};['plc','meter','vfd','tc','hmi'].forEach(n=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');const g=x.createRadialGradient(64,64,4,64,64,62);g.addColorStop(0,'rgba(255,255,255,.9)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);
  const s=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(c),transparent:true,depthWrite:false,blending:T.AdditiveBlending,color:'#22c55e'}));s.visible=false;S.add(s);FX.glow[n]=s});
 {const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');const g=x.createRadialGradient(64,64,2,64,64,62);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.3,'rgba(160,210,255,.9)');g.addColorStop(1,'rgba(80,140,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);
  FX.spark=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(c),transparent:true,depthWrite:false,blending:T.AdditiveBlending}));FX.spark.visible=false;S.add(FX.spark)}
 // ---- 3D office stickman characters (Blender v5, GLB with clips) ----
 CH=[];['m31_stickman','m31_stickman2'].forEach(k=>{const src=EP28G[k];if(!src)return;const root=src;root.visible=false;S.add(root);
  const mix=new T.AnimationMixer(root);const clips={};(root.userData.animations||[]).forEach(c=>clips[c.name]=c);
  let mouth=null,eyes=[],props={};root.traverse(o=>{if(o.isMesh){o.frustumCulled=false;o.castShadow=true;
    const m=o.material,nm=(m&&m.name)||'';const COL={Paper:'#ffffff',Kraft:'#c9a26b',Glass:'#34465a',Mint:'#9be3c4',Coral:'#ff8a75',Yellow:'#ffd23f',Slate:'#2a2e35'};
    if(nm==='Ink'||/^row\d/.test(o.name))o.material=new T.MeshBasicMaterial({color:'#0b0b0d',side:T.FrontSide});
    else if(nm==='Sole')o.material=new T.MeshBasicMaterial({color:o.name==='soles'?'#ffffff':'#151517'});
    else if(nm==='Slate')o.material=new T.MeshBasicMaterial({color:'#2a2e35'});
    else o.material=new T.MeshToonMaterial({color:COL[nm]||'#ffffff',emissive:nm==='Paper'?'#ffffff':'#000000',emissiveIntensity:.42});}
    if(o.name==='mouth'&&o.morphTargetDictionary)mouth=o;if(/^eye_[LR]$/.test(o.name))eyes.push(o);if(o.name==='phone'||o.name==='clipboard')o.visible=false});
  let hb=null;root.traverse(o=>{if(o.isBone&&o.name==='hand_R')hb=o});if(hb){const ph=new T.Group();const bx=new T.Mesh(new T.BoxGeometry(.022,.11,.05),new T.MeshBasicMaterial({color:'#111'}));ph.add(bx);ph.position.set(0,.07,.0);ph.visible=false;hb.add(ph);props.phone=ph}
  CH.push({root,mix,clips,mouth,eyes,props})});
 // phone scene area (white room to the left)
 {const g=new T.Group();g.position.set(-3.2,0,0);S.add(g);const wm=SM('#f4f1ea',0,.95);const bw=new T.Mesh(new T.PlaneGeometry(3,2.4),wm);bw.position.set(0,1.2,-.1);g.add(bw);D.room2=g}
 cam=new T.PerspectiveCamera(30,W/H,.005,60);window.R31I=I;if(window.LOC31)LOC31.init();return Object.keys(D)}
/* ---------- helpers for shots ---------- */
function wp(name,an){const o=D[name]||(P&&P.getObjectByName(name))||S.getObjectByName(name);if(!o)return[0,1,0];if(an){const a=o.getObjectByName(an);if(a)return wpos(a).toArray()}const b=new T.Box3().setFromObject(o);return b.getCenter(new T.Vector3()).toArray()}
function makeCallout(txt,col){const c=document.createElement('canvas');const x0=c.getContext('2d');x0.font='bold 76px Arial';const w=Math.ceil(x0.measureText(txt).width+80);c.width=w+8;c.height=160;const x=c.getContext('2d');x.font='bold 76px Arial';
 x.fillStyle='rgba(15,23,42,.92)';x.beginPath();x.roundRect(0,10,w,140,26);x.fill();x.fillStyle=col||'#facc15';x.fillRect(0,10,14,140);x.fillStyle='#fff';x.textBaseline='middle';x.fillText(txt,40,82);
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;const sp=new T.Sprite(new T.SpriteMaterial({map:t,transparent:true,depthTest:false}));sp.renderOrder=999;sp.center.set(0,.5);sp.userData.ar=c.width/160;sp.userData.wf=w/c.width;sp.userData.txt=txt;
 const ln=new T.Line(new T.BufferGeometry().setFromPoints([new T.Vector3(),new T.Vector3()]),new T.LineBasicMaterial({color:col||'#facc15',transparent:true,depthTest:false}));ln.renderOrder=998;
 const dot=new T.Mesh(new T.SphereGeometry(1,16,12),new T.MeshBasicMaterial({color:col||'#facc15',transparent:true,depthTest:false}));dot.renderOrder=998;S.add(sp,ln,dot);return{sp,ln,dot}}
function camAt(keys,t){let i=0;while(i<keys.length-1&&keys[i+1][0]<=t)i++;const a=keys[i],b=keys[i+1];if(!b||t<=a[0])return a;const dur=Math.min(b[0]-a[0],b[8]||1.6),st=b[0]-dur;if(t<st)return a;const k=ease((t-st)/dur);return a.map((v,j)=>j==0?t:v+(b[j]-v)*k)}
function ramp(tl,t){if(!tl||!tl.length)return 0;let i=0;while(i<tl.length-1&&tl[i+1][0]<=t)i++;const a=tl[i],b=tl[i+1];if(t<=a[0]||!b)return t<a[0]?tl[0][1]:a[1];return a[1]+(b[1]-a[1])*ease((t-a[0])/(b[0]-a[0]))}
function val(tl,t,d){let v=d;(tl||[]).forEach(([a,x])=>{if(t>=a)v=x});return v}
let SEG=null,COS=[];
function setSeg(seg){SEG=seg;COS.forEach(c=>S.remove(c.sp,c.ln,c.dot));COS=(seg.callouts||[]).map(c=>Object.assign(makeCallout(c[3],c[6]),{c}));cam.aspect=W/H;cam.updateProjectionMatrix()}
function busPt(u){return BUS.curve.getPointAt(Math.max(0,Math.min(1,u)))}
const AUD=[];
function fitScreen(pos,sw,sh,left,tag){ // keep a label (world size sw x sh) fully inside the frame
 const v=pos.clone().project(cam);const d=pos.clone().sub(cam.position).dot(cam.getWorldDirection(new T.Vector3()));const hy=d*Math.tan(cam.fov*Math.PI/360),hx=hy*cam.aspect;
 const ww=sw/hx,hh=sh/hy,m=.965;let x0=left?v.x:v.x-ww/2,x1=x0+ww;
 const out=()=>(x1>1||x0<-1||v.y+hh/2>1||v.y-hh/2<-1)&&d>0;
 if(window.NOCLAMP31){if(window.AUDIT31&&out())AUD.push(tag);return pos}
 if(x1>m){v.x-=x1-m;x0-=x1-m;x1=m}if(x0<-m){const dd=-m-x0;v.x+=dd;x0+=dd;x1+=dd}if(v.y+hh/2>m)v.y=m-hh/2;if(v.y-hh/2<-m)v.y=-m+hh/2;
 if(window.AUDIT31&&out())AUD.push(tag);return v.unproject(cam)}
function placeTag(s,p,dist,txt,col,bg,mode){s.visible=true;drawLabel(s,txt,col,bg);const sc=dist*Math.tan(cam.fov*Math.PI/360)*2*.045;s.scale.set(sc*s.userData.ar,sc,1);
 if(mode==='tag'){const v=p.clone().project(cam);if(Math.abs(v.x)>.98||Math.abs(v.y)>.98||v.z>1){s.visible=false;return}s.position.copy(fitScreen(p,sc*s.userData.ar*.97,sc*.9,false,'tag:'+txt))}else s.position.copy(p)}
function frame(t){const s=SEG;const st=Object.assign({},val(s.state,t,{}));
 door.rotation.y=-1.95*ramp(s.door||[[0,1]],t);S.updateMatrixWorld(true);
 // camera
 const c=camAt(s.cam,t);cam.fov=c[7]||30;cam.updateProjectionMatrix();
 const dr=s.drift===0?0:(s.drift||1);const ph=t*.35;const pos=V(c[1],c[2],c[3]),tg=V(c[4],c[5],c[6]);const off=pos.clone().sub(tg);const d=off.length();
 off.applyAxisAngle(V(0,1,0),Math.sin(ph)*.03*dr);pos.copy(tg).add(off);pos.y+=Math.sin(ph*.7)*d*.01*dr;cam.position.copy(pos);cam.lookAt(tg);cam.updateMatrixWorld();
 // displays
 updDisplay('meter',st.lcd||{lines:['230.5 V','15.2 A','50.0 Hz']});updDisplay('vfd',st.vfd==null?'35.0':st.vfd);updDisplay('pv',st.pv==null?85:st.pv);updDisplay('sv',st.sv==null?90:st.sv);
 updDisplay('hmi',st.hmi||{title:'LINE 1',rows:[['Temperature','85 °C']]});
 // cable build (RS-485 bus is drawn when communication is introduced)
 {const k=SEG.build?ramp(SEG.build,t):1;const g=BUS.mesh.geometry;const n=g.index.count;g.setDrawRange(0,Math.floor(n*k/60)*60);BUS.mesh.visible=k>0.002;
  FX.cores.forEach(c=>c.m.visible=k>=(BUSU[c.key]||0)+(c.key==='plc'?0.002:0));BUS.build=k}
 // TC drop cable: from bus end to TC rear A/B (door moves)
 {const a=BUSPTS[BUSPTS.length-1],b=anc('tc','t_A');const k=Math.round(door.rotation.y*100);if(BUS.k!==k){BUS.k=k;if(BUS.tc){S.remove(BUS.tc);BUS.tc.geometry.dispose()}
  const hinge=V(-.285,.6+.19,.09);const c=new T.CatmullRomCurve3([a,hinge,b.clone().add(V(0,-.02,-.03)),b],false,'centripetal');BUS.tc=new T.Mesh(new T.TubeGeometry(c,60,.0026,8),BUS.tcMat);S.add(BUS.tc);BUS.tcCurve=c}BUS.tc.visible=BUS.build>=.999}
 // glow groups
 Object.values(WG).forEach(g=>g.mats.forEach(m=>{m.emissive=new T.Color('#000');m.emissiveIntensity=0}));
 (s.glow||[]).forEach(([a,b,names,col])=>{if(t<a||t>b)return;const k=Math.min(1,(t-a)/.4,(b-t)/.4)*(.65+.35*Math.sin(t*7));names.forEach(n=>(WG[n]||{mats:[]}).mats.forEach(m=>{m.emissive=new T.Color(col||'#38bdf8');m.emissiveIntensity=2.2*k}))});
 // wire mess: st.mess 0..1 (count visible), st.messFade
 {const n=Math.round((ramp(s.mess,t))*FX.mess.length);FX.mess.forEach((g,i)=>{g.visible=i<n})}
 // device glow + tags
 Object.entries(FX.glow).forEach(([n,g])=>{const on=(st.lit||[]).includes(n);g.visible=on;if(on){const p=V(...wp(n));g.position.copy(p).add(V(0,0,.02));const d=cam.position.distanceTo(p);g.scale.setScalar(.16*(1+.08*Math.sin(t*8)));g.material.color.set(st.litCol||'#22c55e');g.material.opacity=.55}});
 const dim=st.dim||[];
 Object.entries(FX.tags).forEach(([n,sp])=>{const txt=(st.tags||{})[n];if(!txt){sp.visible=false;return}const p=V(...wp(n));const b=new T.Box3().setFromObject(D[n]);p.y=b.max.y+.022;placeTag(sp,p,cam.position.distanceTo(p),txt,dim.includes(n)?'#64748b':(st.tagCol||'#facc15'),dim.includes(n)?'rgba(30,41,59,.7)':null,'tag')});
 // packets on the bus: st.pk=[[t0,dur,label,col,dir,u0,u1]]
 let pi=0;(s.packets||[]).forEach(([a,d,lab,col,u0,u1])=>{if(t<a||t>a+d+.3||pi>=FX.pk.length)return;const k=Math.min(1,(t-a)/d);const uu=(typeof u0=='string'?BUSU[u0]:u0)+((typeof u1=='string'?BUSU[u1]:u1)-(typeof u0=='string'?BUSU[u0]:u0))*ease(k);
  const p=busPt(uu).add(V(0,.018,.012));placeTag(FX.pk[pi],p,cam.position.distanceTo(p),lab,col);FX.pk[pi].material.opacity=t>a+d?Math.max(0,1-(t-a-d)/.3):1;pi++});
 // bit train: s.train=[[t0, bits, speed(u/s), dropEvery]]
 (s.train||[]).forEach(([a,bits,spd,drop,u0])=>{for(let i=0;i<bits.length&&pi<FX.pk.length;i++){const ts=a+i*.28;if(t<ts)continue;let u=(u0||0)+(t-ts)*spd;if(u>BUSU.meter+.002&&!drop)u=BUSU.meter;
   let p=busPt(Math.min(u,1)).add(V(0,.014,.012));if(drop&&i%drop==1&&u>BUSU.meter*.55){const f=(u-BUSU.meter*.55)/spd;p.y-=f*f*.6;p.z+=f*.1}
   placeTag(FX.pk[pi],p,cam.position.distanceTo(p),bits[i],bits[i]=='1'?'#facc15':'#94a3b8');FX.pk[pi].material.opacity=1;pi++}});
 for(;pi<FX.pk.length;pi++)FX.pk[pi].visible=false;
 // toggle switches
 {const on=val(s.swOn,t,0);FX.swG.visible=!!on;if(on){const bits=val(s.bits,t,'00000000');FX.sw.forEach((w,i)=>{const b=bits[i]=='1';w.lv.rotation.z=(b?-26:26)*Math.PI/180;const p=wpos(w.o).add(V(0,.04,0));if(val(s.swLab,t,1))placeTag(w.lab,p,cam.position.distanceTo(p),bits[i],b?'#facc15':'#94a3b8');else w.lab.visible=false})}else FX.sw.forEach(w=>w.lab.visible=false)}
 // register drawers: s.drawers=[[t,{n,open:[..],rows:[[addr,name,val]]}]]
 {const dv=val(s.drawers,t,null);FX.dr.forEach((d,i)=>{if(!dv||i>=dv.n){d.m.visible=false;return}d.m.visible=true;const r=dv.rows[i];const key=r.join('|')+(dv.hl||'');if(d.ct.last!==key){d.ct.last=key;const x=d.ct.x;x.fillStyle=(dv.hl||[]).includes(i)?'#fde68a':'#e2e8f0';x.fillRect(0,0,512,128);x.fillStyle='#0f172a';x.font='bold 46px Arial';x.textAlign='left';x.textBaseline='middle';x.fillText(r[0],16,64);x.font='40px Arial';x.fillText(r[1],170,64);x.textAlign='right';x.font='bold 44px Arial';x.fillStyle='#1d4ed8';x.fillText(r[2],500,64);d.ct.t.needsUpdate=true}
  const op=(dv.open||[]).includes(i)?1:0;d.ox=(d.ox||0)+(op-(d.ox||0))*.2;d.m.position.copy(d.base).add(V(0,0,.05*d.ox))})}
 // byte blocks: s.bytes=[[t,{mode:'ride'|'row'|'off', t0, red, burst}]]
 {const bv=val(s.bytes,t,null);FX.bytes.forEach((b,i)=>{if(!bv||bv.mode=='off'){b.m.visible=false;return}b.m.visible=true;let p;
  if(bv.mode=='ride'){const u=Math.min(BUSU.meter,(t-bv.t0-i*.12)*.35);p=busPt(Math.max(0,u)).add(V(0,.018,.016));if(t-bv.t0-i*.12<0)b.m.visible=false}
  else{const c=V(...bv.c);p=c.clone().add(V((i-3.5)*.028+(i>=2?.006:0)+(i>=4?.006:0)+(i>=6?.006:0),0,0))}
  b.m.position.copy(p);b.m.rotation.y=bv.mode=='ride'?t*2:0;const red=bv.red!=null&&i==bv.red&&t>bv.redAt;b.m.material.emissive.set(red?'#ff0000':'#000');b.m.material.emissiveIntensity=red?.8:0;
  if(bv.burst&&t>bv.burst){const k=Math.min(1,(t-bv.burst)/.5);b.m.scale.setScalar(Math.max(.001,1-k));b.m.position.add(V((i-3.5)*.02*k,.03*k,.02*k))}else b.m.scale.setScalar(1)})}
 // spark
 {const sp=val(s.spark,t,null);if(sp&&t-sp[0]<sp[1]){FX.spark.visible=true;FX.spark.position.copy(busPt(sp[2]).add(V(0,.005,.015)));FX.spark.scale.setScalar(.02+.025*Math.abs(Math.sin(t*53)));}else FX.spark.visible=false}
 // termination resistors
 {const on=val(s.res,t,0);['plc','tc'].forEach(n=>{const r=D['res_'+n];r.visible=!!on;if(on){const p=n=='plc'?anc('plc','t_485p'):anc('tc','t_A');r.position.copy(p).add(V(n=='plc'?-.004:0,.004,.006))}})}
 // 3D characters: s.chars=[[t0,t1,idx,[x,y,z],rotY,scale,[[tc,clip],...],{talk,props:[...]}]]
 CH.forEach(c=>{c.root.visible=false});(s.chars||[]).forEach(([a,b,idx,pos,ry,sc,clipsTL,opt])=>{const c=CH[idx];if(!c||t<a||t>b)return;opt=opt||{};
  const r=c.root;r.visible=true;r.position.set(...pos);r.rotation.set(0,ry*Math.PI/180,0);
  const pop=Math.min(1,(t-a)/.35,(b-t)/.35);const ps=sc*(pop<1?(.6+.4*ease(pop)):1);r.scale.setScalar(ps);
  let i=0;while(i<clipsTL.length-1&&clipsTL[i+1][0]<=t)i++;
  c.mix.stopAllAction();const LOOP=/^(idle|talk_explain|phone_talk|phone_confused|clipboard_read|worry|head_scratch|wave|thinking)$/;
  const setA=(e,w)=>{const cl=c.clips[e[1]];if(!cl||w<=0)return;const ac=c.mix.clipAction(cl);ac.play();let tt=t-e[0];tt=LOOP.test(e[1])?tt%cl.duration:Math.min(tt,cl.duration*.55);ac.time=Math.max(0,tt);ac.setEffectiveWeight(w)};
  const cur=clipsTL[i],w=i>0?Math.min(1,(t-cur[0])/.35):1;setA(cur,w);if(i>0&&w<1)setA(clipsTL[i-1],1-w);c.mix.update(0);
  const pr=opt.props||[];Object.entries(c.props).forEach(([n,o])=>o.visible=pr.includes(n));if(c.props.phone&&opt.phoneOff)c.props.phone.position.set(...opt.phoneOff);
  if(c.mouth){const D=c.mouth.morphTargetDictionary,I=c.mouth.morphTargetInfluences;I.fill(0);let e=0;
   if(opt.talk&&window.TIMING31){const f=Math.round(t*30),E=TIMING31.env;e=Math.max(E[f]||0,(E[f-1]||0)*.6,(E[f+1]||0)*.6)}
   const ph=Math.sin(t*23)*.5+.5;if(e>0.05){if(D.AA!=null)I[D.AA]=Math.min(1,e*1.1)*(.6+.4*ph);if(D.OO!=null)I[D.OO]=e*(1-ph)*.5}else if(D.smile!=null)I[D.smile]=opt.mood==='worry'?0:.7;
   if(opt.mood==='worry'&&D.sad!=null)I[D.sad]=1}
  const bl=((t+idx*1.3)%3.4)<.12?.12:1;c.eyes.forEach(o=>{o.userData.s0=o.userData.s0||o.scale.clone();o.scale.set(o.userData.s0.x,o.userData.s0.y*bl,o.userData.s0.z)})});
  const BX=[];COS.forEach(o=>{const [a,b,tgt,txt,dx,dy]=o.c;const vis=t>=a&&t<=b;[o.sp,o.ln,o.dot].forEach(q=>q.visible=vis);if(!vis)return;const k=Math.min(1,(t-a)/.35,(b-t)/.3);
  const p=V(...(typeof tgt=='string'?wp(...tgt.split(':')):tgt));const dist=cam.position.distanceTo(p);const sc=dist*Math.tan(cam.fov*Math.PI/360)*2*.06;
  const sw=sc*o.sp.userData.ar*o.sp.userData.wf,sh=sc*.9;const lp=fitScreen(p.clone().add(V(dx*dist*.25,dy*dist*.25,0).applyQuaternion(cam.quaternion)),sw,sh,true,'callout:'+o.sp.userData.txt);
  const v=lp.clone().project(cam);const d=lp.clone().sub(cam.position).dot(cam.getWorldDirection(new T.Vector3()));const hy=d*Math.tan(cam.fov*Math.PI/360),hx=hy*cam.aspect;
  BX.push({o,p,k,sc,v,ww:sw/hx,hh:sh/hy,a});o.dot.position.copy(p);o.dot.scale.setScalar(dist*.006);o.dot.material.opacity=k;o.sp.material.opacity=k;o.ln.material.opacity=k;o.sp.scale.set(sc*o.sp.userData.ar*k,sc,1)});
  // keep labels from overlapping: older labels stay, newer ones move down (or up near the bottom)
  BX.sort((p,q)=>p.a-q.a);for(let i=0;i<BX.length;i++){const B=BX[i];for(let it=0;it<8;it++){let hit=null;for(let j=0;j<i;j++){const C=BX[j];if(B.v.x<C.v.x+C.ww&&C.v.x<B.v.x+B.ww&&Math.abs(B.v.y-C.v.y)<(B.hh+C.hh)/2+.01){hit=C;break}}
   if(!hit)break;let ny=hit.v.y-(B.hh+hit.hh)/2-.015;if(ny-B.hh/2<-.965)ny=hit.v.y+(B.hh+hit.hh)/2+.015;B.v.y=ny}}
  BX.forEach(B=>{const lp=B.v.clone().unproject(cam);B.o.sp.position.copy(lp);B.o.ln.geometry.setFromPoints([B.p,lp])});
 if(window.LOC31)LOC31.frame(t,s,st);
 if(window.NORENDER31)return null;R.render(S,cam);if(window.LOC31)LOC31.hud(R,t,s);return R.domElement.toDataURL('image/jpeg',.9)}
const I={get S(){return S},get cam(){return cam},get KEY(){return KEY},get R(){return R},D,FX,DISP,setupDisplay,updDisplay,canvasTex,textSprite,placeTag,drawLabel,lcdDraw,hmiDraw,segDraw,SM,V,ease,ramp,val,tube,WG,fitScreen,wpos};
window.R31={init,setSeg,frame,wp,AUD,get cam(){return cam},get BUSU(){return BUSU}};
})();
