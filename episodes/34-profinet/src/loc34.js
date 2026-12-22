/* Profinet episode: scene build + per-frame animation. State comes from shots34.js segments. */
(function(){
let I,T,S,D,V,SM,grab,by,bb,wpos,ease;const N={};let SEG=null,LOC='line',HUDS,HUDC;
const val=(tl,t,d)=>{let v=d;(tl||[]).forEach(([a,x])=>{if(t>=a)v=x});return v};
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
function canv(w,h,flip){const c=document.createElement('canvas');c.width=w;c.height=h;const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;if(flip===false)t.flipY=false;return{c,x:c.getContext('2d'),t,last:null}}
/* ---------- labels (dark pill sprites, fixed screen size) ---------- */
function label(){const ct=canv(1024,128);const s=new T.Sprite(new T.SpriteMaterial({map:ct.t,transparent:true,depthTest:false}));s.renderOrder=990;s.visible=false;s.userData.ct=ct;S.add(s);return s}
function drawPill(s,txt,col){const ct=s.userData.ct,k=txt+col;if(ct.last===k)return;ct.last=k;const x=ct.x;x.clearRect(0,0,1024,128);x.font='bold 62px Arial';const w=Math.min(1000,x.measureText(txt).width+70),x0=(1024-w)/2;
 x.fillStyle='rgba(15,23,42,.9)';x.beginPath();x.roundRect(x0,12,w,104,22);x.fill();x.strokeStyle=col||'#facc15';x.lineWidth=7;x.stroke();x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';x.fillText(txt,512,66,980);ct.t.needsUpdate=true;s.userData.w=w/1024}
function showLabel(s,p,txt,col,size){if(!txt){s.visible=false;return}drawPill(s,txt,col);const cam=I.cam;const d=cam.position.distanceTo(p);const h=d*Math.tan(cam.fov*Math.PI/360)*2*(size||.05);s.scale.set(h*8,h,1);s.position.copy(p);
 const v=p.clone().project(cam);s.visible=v.z<1&&Math.abs(v.x)<1.1&&Math.abs(v.y)<1.1}
/* ---------- glow sprite ---------- */
let GT;function glowTex(){const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');const g=x.createRadialGradient(64,64,2,64,64,62);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.35,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);return new T.CanvasTexture(c)}
function glow(col){const s=new T.Sprite(new T.SpriteMaterial({map:GT,transparent:true,depthWrite:false,blending:T.AdditiveBlending,color:col}));s.visible=false;S.add(s);return s}
/* ---------- LED helper ---------- */
function led(o,col,k){if(!o)return;o.traverse(q=>{if(q.isMesh){const m=q.material;if(!m.userData.c0)m.userData.c0=m.color.clone();m.color.copy(m.userData.c0);if(!col)m.color.multiplyScalar(.35);m.emissive=new T.Color(col||'#000');m.emissiveIntensity=col?(k||2.2):0}})}
/* ---------- ports & cables ---------- */
function port(dev,name,nz){const o=by(dev,name);const p=wpos(o);const n=V(0,0,nz||1).applyQuaternion(dev.getWorldQuaternion(new T.Quaternion()));return{p,n}}
function tubeGeo(c,n,r,rs){rs=rs||10;const P=c.getSpacedPoints(n);const pos=[],idx=[];let N0=null;
 for(let i=0;i<=n;i++){const a=P[Math.max(0,i-1)],b=P[Math.min(n,i+1)];const tg=b.clone().sub(a);if(tg.lengthSq()<1e-12)tg.set(1,0,0);tg.normalize();
  if(!N0){N0=Math.abs(tg.y)<.9?V(0,1,0):V(1,0,0);N0.sub(tg.clone().multiplyScalar(N0.dot(tg))).normalize()}else{N0.sub(tg.clone().multiplyScalar(N0.dot(tg)));if(N0.lengthSq()<1e-8)N0=Math.abs(tg.y)<.9?V(0,1,0):V(1,0,0);N0.normalize()}
  const B=tg.clone().cross(N0).normalize();for(let j=0;j<rs;j++){const a2=j/rs*Math.PI*2;const v=P[i].clone().addScaledVector(N0,Math.cos(a2)*r).addScaledVector(B,Math.sin(a2)*r);pos.push(v.x,v.y,v.z)}}
 for(let i=0;i<n;i++)for(let j=0;j<rs;j++){const a=i*rs+j,b=i*rs+(j+1)%rs,c2=(i+1)*rs+j,d=(i+1)*rs+(j+1)%rs;idx.push(a,c2,b,b,c2,d)}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setIndex(idx);g.computeVertexNormals();return g}
const CAB={};
function cable(key,A,B,opt){opt=opt||{};const ya=opt.floor!=null?opt.floor:Math.min(A.p.y,B.p.y)-.02;const lift=opt.lift||.035;
 const a1=A.p.clone().addScaledVector(A.n,lift),b1=B.p.clone().addScaledVector(B.n,lift);
 const pts=[A.p.clone().addScaledVector(A.n,.012),a1,V(a1.x,ya+.0045,a1.z+(opt.dz||0)),...(opt.via||[]),V(b1.x,ya+.0045,b1.z+(opt.dz||0)),b1,B.p.clone().addScaledVector(B.n,.012)];
 const dens=[];for(let i=0;i<pts.length-1;i++){const a=pts[i],b=pts[i+1];const n=Math.max(1,Math.ceil(a.distanceTo(b)/.04));for(let k=0;k<n;k++)dens.push(a.clone().lerp(b,k/n))}dens.push(pts[pts.length-1]);
 const c=new T.CatmullRomCurve3(dens,false,'centripetal');const m=new T.MeshStandardMaterial({color:opt.col||'#1f9d55',roughness:.55});
 const me=new T.Mesh(tubeGeo(c,Math.max(120,Math.round(c.getLength()*400)),opt.r||.0032,10),m);me.castShadow=true;S.add(me);
 const plugs=[A,B].map(P=>{const g=grab('pn_plug');g.scale.setScalar(opt.ps||1);const q=new T.Quaternion().setFromUnitVectors(V(0,0,1),P.n.clone().negate());g.quaternion.copy(q);g.position.copy(P.p).addScaledVector(P.n,.0193*(opt.ps||1));S.add(g);return g});
 if(opt.col&&opt.col!=='#1f9d55')plugs.forEach(g=>g.traverse(q=>{if(q.isMesh&&/strain/.test(q.name))q.material.color.set(opt.col)}));
 CAB[key]={c,me,m,plugs,A,B,len:c.getLength(),col0:opt.col||'#1f9d55'};if(window.DBG34)console.log(key,'mid',c.getPointAt(.5).toArray().map(v=>v.toFixed(3)).join(','),'n',me.geometry.attributes.position.count,me.geometry.attributes.position.array.slice(3000,3003).join(','),pts.map(p=>p.toArray().map(v=>v.toFixed(3)).join(',')).join(' / '));return CAB[key]}
function setCableCol(k,col){const c=CAB[k];if(!c)return;c.m.color.set(col);c.plugs.forEach(g=>g.traverse(q=>{if(q.isMesh&&/strain/.test(q.name))q.material.color.set(col)}))}
/* route: [[cableKey, dir(+1 A->B, -1 B->A)], ...] -> point at fraction u (0..1) */
function flat(v){const w=v.clone();w.y=0;if(w.lengthSq()<.04)return V(1,0,0);return w.normalize()}
const PC=new Map();function ptsCurve(r){if(!PC.has(r))PC.set(r,new T.CatmullRomCurve3(r.pts.map(p=>V(...p)),false,'centripetal'));return PC.get(r)}
function routePt(route,u){if(route.pts)return ptsCurve(route).getPointAt(clamp(u,0,1));const segs=route.map(([k,d])=>({c:CAB[k],d}));const tot=segs.reduce((s,q)=>s+q.c.len,0);let x=clamp(u,0,1)*tot;
 for(const q of segs){if(x<=q.c.len||q===segs[segs.length-1]){const f=clamp(x/q.c.len,0,1);return q.c.c.getPointAt(q.d>0?f:1-f)}x-=q.c.len}}
function routeTan(route,u){if(route.pts)return ptsCurve(route).getTangentAt(clamp(u,0,1));const a=routePt(route,clamp(u-.004,0,1)),b=routePt(route,clamp(u+.004,0,1));return b.sub(a).normalize()}
/* ---------- the hero frame ---------- */
function makeFrame(kind){const g=new T.Group();const base={io:'#16a34a',out:'#16a34a',req:'#2563eb',rep:'#0ea5e9',alarm:'#dc2626',ip:'#7c3aed',cfg:'#7c3aed'}[kind]||'#16a34a';
 const hm=SM('#475569',.2,.5),bm=new T.MeshStandardMaterial({color:base,roughness:.35,emissive:base,emissiveIntensity:.35});
 const body=new T.Mesh(new T.BoxGeometry(.05,.011,.016),bm);g.add(body);const head=new T.Mesh(new T.BoxGeometry(.012,.013,.018),hm);head.position.x=.031;g.add(head);
 const tag=new T.Mesh(new T.BoxGeometry(.006,.016,.02),new T.MeshStandardMaterial({color:'#facc15',emissive:'#facc15',emissiveIntensity:.6}));tag.position.x=.04;g.add(tag);g.userData.tag=tag;
 const cubes=[];if(kind==='io'||kind==='out'){for(let i=0;i<16;i++){const m=new T.MeshStandardMaterial({color:'#e2e8f0',roughness:.4});const c=new T.Mesh(new T.BoxGeometry(.0042,.0042,.0042),m);c.position.set(-.021+(i%8)*.0056,.0083,i<8?-.0035:.0035);g.add(c);cubes.push(c)}}
 if(kind==='alarm'){body.visible=false;const tri=new T.Mesh(new T.ConeGeometry(.014,.022,3),bm);tri.rotation.z=-Math.PI/2;g.add(tri)}
 g.userData.cubes=cubes;g.userData.body=bm;g.traverse(q=>{if(q.isMesh)q.castShadow=true});g.visible=false;S.add(g);return g}
const POOL={};function fr(kind,i){const k=kind+i;if(!POOL[k])POOL[k]=makeFrame(kind);return POOL[k]}
/* ---------- grey traffic blocks ---------- */
const GB=[];function gblock(i){if(!GB[i]){const m=new T.Mesh(new T.BoxGeometry(.016,.012,.012),SM('#9aa4b2',.1,.5));m.castShadow=true;m.visible=false;S.add(m);GB[i]=m}return GB[i]}
/* ---------- build ---------- */
function table(cx,cz,w,d,y){const g=new T.Group();const top=new T.Mesh(new T.BoxGeometry(w,.03,d),SM('#f8fafc',0,.55));top.position.set(cx,y-.015,cz);top.name='tabletop';top.receiveShadow=top.castShadow=true;g.add(top);
 const lm=SM('#94a3b8',.6,.35);[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>{const l=new T.Mesh(new T.BoxGeometry(.04,y-.03,.04),lm);l.position.set(cx+a*(w/2-.06),(y-.03)/2,cz+b*(d/2-.06));l.castShadow=true;g.add(l)});S.add(g);return g}
function place(k,name,x,y,z,ry){const o=grab(k);o.position.set(x,y,z);o.rotation.y=ry||0;S.add(o);D[name]=o;return o}
function namePlate(dev,txt){const m=by(dev,'name_plate');if(!m)return;if(!m.userData.ct){m.userData.ct=canv(512,96,false);m.material=new T.MeshBasicMaterial({map:m.userData.ct.t,toneMapped:false})}const ct=m.userData.ct;if(ct.last===txt)return;ct.last=txt;const x=ct.x;
 x.fillStyle=txt?'#f8fafc':'#cbd5e1';x.fillRect(0,0,512,96);x.fillStyle='#0f172a';x.font='bold 52px Arial';x.textAlign='center';x.textBaseline='middle';x.fillText(txt||'',256,50);ct.t.needsUpdate=true}
function screenTex(mesh,w,h){const ct=canv(w,h,false);mesh.material=new T.MeshBasicMaterial({map:ct.t,toneMapped:false});return ct}
function build(i){I=i;T=I.T;S=I.S;D=I.D;V=I.V;SM=I.SM;grab=I.grab;by=I.by;bb=I.bb;wpos=I.wpos;ease=I.ease||(x=>x<=0?0:x>=1?1:x*x*(3-2*x));GT=glowTex();
 /* LINE */
 const pl=grab('packing_line');S.add(pl);D.pl=pl;N.pk0=by(pl,'packet');N.pk0.visible=false;N.rod=by(pl,'cyl_rod');N.rod0=N.rod.position.clone();N.plate=by(pl,'push_plate');
 {const pp=N.plate.parent;N.plateParentIsRod=(pp===N.rod)}
 N.belt=by(pl,'belt');{const m=N.belt.material;if(m.map){m.map=m.map.clone();m.map.wrapS=m.map.wrapT=T.RepeatWrapping;m.map.needsUpdate=true}N.beltMat=m}
 N.pk=[];for(let k=0;k<10;k++){const c=N.pk0.clone(true);c.visible=false;c.traverse(q=>{if(q.isMesh){q.castShadow=true;q.material=q.material.clone()}});N.pk0.parent.add(c);N.pk.push(c)}
 N.sLed=by(pl,'sensor_led_out');N.sPwr=by(pl,'sensor_led_pwr');led(N.sPwr,'#22c55e',1.6);
 {const a=wpos(by(pl,'a_beam_from')),b=wpos(by(pl,'a_beam_to'));const g=new T.CylinderGeometry(.0012,.0012,a.distanceTo(b),8);g.rotateZ(Math.PI/2);N.beam=new T.Mesh(g,new T.MeshBasicMaterial({color:'#ef4444',transparent:true,opacity:.55}));N.beam.position.copy(a).lerp(b,.5);S.add(N.beam)}
 N.door=by(pl,'door');
 {const r=wpos(by(pl,'a_rail'));const io=grab('pn_remote_io');io.position.set(r.x,r.y-.0585,r.z+.042);S.add(io);D.ioL=io;namePlate(io,'conveyor-io-1')}
 // line cable from the remote IO in the box down through the gland and away
 {const A=port(D.ioL,'port_p1',1);const g=wpos(by(pl,'cable_gland'));cable('lineIO',A,{p:g.clone(),n:V(0,-1,0)},{floor:g.y-.05,lift:.04,via:[V(A.p.x+.02,g.y+.03,A.p.z+.03)]});
  const tail=new T.CatmullRomCurve3([g,V(g.x,.05,g.z+.02),V(g.x-.4,.006,g.z+.5),V(g.x-1.6,.006,g.z+1.2)]);const tm=new T.Mesh(tubeGeo(tail,200,.0032,8),CAB.lineIO.m);S.add(tm);CAB.lineIO.tail=tm;CAB.lineIO.plugs[1].visible=false}
 /* NET (x=40) */
 const NX=40,TY=.75;table(NX,0,1.7,.75,TY);
 place('pn_plc','plc',NX-.4,TY,-.16);place('e32_eth_switch','sw',NX-.04,TY,-.12);place('pn_remote_io','io',NX+.11,TY,-.16);place('pn_drive','dr',NX+.28,TY,-.16);place('e31_hmi_7in','hmi',NX+.5,TY,-.13,-.3);
 namePlate(D.io,'conveyor-io-1');namePlate(D.dr,'packing-drive');
 {const f=by(D.plc,'flap');f.rotation.x=-110*Math.PI/180}
 // laptop from the EP32 room
 {const room=grab('e32_scada_room');room.updateMatrixWorld(true);const lap=new T.Group();const keep=[];room.traverse(o=>{if(/^(laptop|scr_laptop)/i.test(o.name))keep.push(o)});keep.forEach(o=>{if(keep.includes(o.parent))return;const c=o.clone(true);c.matrix.copy(o.matrixWorld);c.matrix.decompose(c.position,c.quaternion,c.scale);lap.add(c)});
  const b0=bb(lap);const g=new T.Group();lap.position.set(-(b0.min.x+b0.max.x)/2,-b0.min.y,-(b0.min.z+b0.max.z)/2);g.add(lap);g.position.set(NX+.78,TY,.0);g.rotation.y=-.55;S.add(g);D.lap=g;N.lapScr=screenTex(by(lap,'scr_laptop'),1024,640)}
 S.updateMatrixWorld(true);
 const sw=i=>port(D.sw,'port_'+i,1);const lapB=bb(D.lap);
 cable('plc',port(D.plc,'port_x1p1',1),sw(1),{floor:TY});cable('io',port(D.io,'port_p1',1),sw(2),{floor:TY});cable('dr',port(D.dr,'port_p1',1),sw(3),{floor:TY});
 cable('lap',{p:V(lapB.max.x-.01,TY+.012,lapB.min.z+.06),n:V(1,0,0)},sw(4),{floor:TY});
 {const hb=bb(D.hmi);cable('hmi',{p:V(hb.min.x+.03,TY+.03,hb.min.z+.005),n:V(0,0,-1)},sw(5),{floor:TY,dz:.02})}
 N.swLeds=[1,2,3,4,5].map(i=>[by(D.sw,'led_link_'+i),by(D.sw,'led_act_'+i)]);
 N.hmiScr=screenTex(by(D.hmi,'screen'),640,400);
 N.plcDisp=screenTex(by(D.plc,'disp'),256,256);N.drDisp=screenTex(by(D.dr,'disp'),512,256);
 // layer stack (Ethernet / IP / TCP) on the right of the table
 {N.lay=[];['Ethernet','IP','TCP'].forEach((n,k)=>{const ct=canv(512,128);const x=ct.x;x.fillStyle='rgba(255,255,255,0)';x.clearRect(0,0,512,128);x.fillStyle='#0f172a';x.font='bold 64px Arial';x.textAlign='left';x.textBaseline='middle';x.fillText(n,24,66);ct.t.needsUpdate=true;
  const m=new T.Mesh(new T.BoxGeometry(.42,.004,.16),new T.MeshStandardMaterial({color:['#93c5fd','#c4b5fd','#fcd34d'][k],transparent:true,opacity:.62,roughness:.2}));m.position.set(NX+1.6,TY+.05+k*.09,0);S.add(m);
  const lb=new T.Mesh(new T.PlaneGeometry(.16,.04),new T.MeshBasicMaterial({map:ct.t,transparent:true}));lb.position.set(NX+1.47,TY+.07+k*.09,.082);S.add(lb);N.lay.push(m,lb)})}
 // IRT timeline strip
 {N.irt=canv(2048,128);const m=new T.Mesh(new T.PlaneGeometry(.42,.026),new T.MeshBasicMaterial({map:N.irt.t,transparent:true}));m.position.set(NX+.25,TY+.235,-.05);m.visible=false;S.add(m);N.irtM=m}
 /* INSIDE (x=80): cutaway remote IO, macro */
 place('pn_remote_io','ioX',80,0,0);namePlate(D.ioX,'conveyor-io-1');N.shell=[];D.ioX.traverse(o=>{if(/^(ifm_housing_|ifm_bus_adapter_title|ifm_front_panel|ifm_header_strip|ifm_model|ifm_name_recess|ifm_power_recess|ifm_pwr_|led_(rn|er|mt)|name_plate|ifm_port_label)/.test(o.name)&&!N.shell.includes(o.parent))N.shell.push(o)});
 N.shell.forEach(o=>o.traverse(q=>{if(q.isMesh){q.material.transparent=true}}));
 /* CHAIN (x=120) */
 const CX=120;table(CX,0,1.9,.7,TY);place('pn_plc','plcC',CX-.42,TY,-.14);place('pn_remote_io','io1',CX-.02,TY,-.14);place('pn_drive','drC',CX+.16,TY,-.14);place('pn_remote_io','io2',CX+.36,TY,-.14);
 namePlate(D.io1,'conveyor-io-1');namePlate(D.io2,'filler-io-2');namePlate(D.drC,'packing-drive');by(D.plcC,'flap').rotation.x=-110*Math.PI/180;S.updateMatrixWorld(true);
 cable('c1',port(D.plcC,'port_x1p2',1),port(D.io1,'port_p1',1),{floor:TY});cable('c2',port(D.io1,'port_p2',1),port(D.drC,'port_p1',1),{floor:TY});cable('c3',port(D.drC,'port_p2',1),port(D.io2,'port_p1',1),{floor:TY});
 {const a=port(D.io2,'port_p2',1),b=port(D.plcC,'port_x1p1',1);cable('ring',a,b,{floor:TY,via:[V(a.p.x+.12,TY+.004,a.p.z+.1),V(a.p.x+.16,TY+.004,-.3),V(b.p.x-.32,TY+.004,-.3),V(b.p.x-.3,TY+.004,b.p.z+.12)]});CAB.ring.me.visible=false;CAB.ring.plugs.forEach(p=>p.visible=false)}
 /* labels, glows */
 N.lab=Array.from({length:10},label);N.gl=Array.from({length:6},()=>glow('#22c55e'));
 N.ring=new T.Mesh(new T.TorusGeometry(1,.06,8,48),new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.8,depthWrite:false}));N.ring.visible=false;S.add(N.ring);
 N.ghost=[0,1].map(()=>{const m=new T.Mesh(new T.BoxGeometry(.016,.11,.075),new T.MeshStandardMaterial({color:'#7c3aed',transparent:true,opacity:.35,emissive:'#7c3aed',emissiveIntensity:.4}));m.visible=false;S.add(m);return m});
 N.spark=glow('#ffb020');
 buildHud()}
/* ---------- HUD: captions, counter, option cards, beat markers, TIA overlay ---------- */
let HP=[],HCNT,HOPT=[],HTIA,HBEAT;
function hudPlane(w,h){const ct=canv(w,h);const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:ct.t,transparent:true,depthTest:false,toneMapped:false}));m.visible=false;HUDS.add(m);return{m,ct}}
function buildHud(){HUDS=new T.Scene();HUDC=new T.OrthographicCamera(-960,960,540,-540,-10,10);for(let i=0;i<3;i++)HP.push(hudPlane(1800,150));HCNT=hudPlane(520,150);HCNT.m.position.set(960-300,540-110,0);
 for(let i=0;i<3;i++)HOPT.push(hudPlane(1500,130));HTIA=hudPlane(1920,1080);HTIA.m.renderOrder=-1;HBEAT=hudPlane(600,140)}
function drawCap(h,txt,col){const k=txt+col;if(h.ct.last===k)return;h.ct.last=k;const x=h.ct.x;x.clearRect(0,0,1800,150);x.font='bold 64px Arial';const tw=Math.min(1700,x.measureText(txt).width);const w=tw+90,x0=(1800-w)/2;
 x.fillStyle='rgba(15,23,42,.88)';x.beginPath();x.roundRect(x0,18,w,114,22);x.fill();x.fillStyle=col||'#facc15';x.beginPath();x.roundRect(x0,18,14,114,[22,0,0,22]);x.fill();x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';x.fillText(txt,907,78,1700);h.ct.t.needsUpdate=true}
function hud(t,s,st){[...HP,HCNT,...HOPT,HTIA,HBEAT].forEach(h=>h.m.visible=false);
 const tia=st.tia;if(tia&&window.TIA34){const k=JSON.stringify(tia)+Math.floor(t*10);if(HTIA.ct.last!==k){HTIA.ct.last=k;TIA34.draw(HTIA.ct.x,1920,1080,tia,t);HTIA.ct.t.needsUpdate=true}HTIA.m.visible=true}
 const act=(s.cap||[]).filter(c=>t>=c[0]&&t<=c[1]);act.slice(0,3).forEach((c,i)=>{const h=HP[i];drawCap(h,c[2],c[3]);const k=Math.min(1,(t-c[0])/.25,(c[1]-t)/.25);h.m.visible=true;h.m.material.opacity=k;h.m.position.set(0,-540+95+(act.length-1-i)*122,0)});
 if(st.cnt!=null){const n=typeof st.cnt==='number'?st.cnt:N.missCount;const k='c'+n+st.cntOk;if(HCNT.ct.last!==k){HCNT.ct.last=k;const x=HCNT.ct.x;x.clearRect(0,0,520,150);x.fillStyle='rgba(15,23,42,.88)';x.beginPath();x.roundRect(10,10,500,130,24);x.fill();x.fillStyle='#cbd5e1';x.font='bold 44px Arial';x.textBaseline='middle';x.textAlign='left';x.fillText('Missed',44,76);x.fillStyle=n>0?'#f87171':'#4ade80';x.font='bold 84px Arial';x.textAlign='right';x.fillText(String(n),470,80);HCNT.ct.t.needsUpdate=true}HCNT.m.visible=true}
 if(st.opts){st.opts.forEach((o,i)=>{const h=HOPT[i];const k=o.join('|');if(h.ct.last!==k){h.ct.last=k;const x=h.ct.x;x.clearRect(0,0,1500,130);const ok=o[2]==='ok',bad=o[2]==='no';x.fillStyle=ok?'rgba(22,101,52,.95)':bad?'rgba(30,41,59,.55)':'rgba(15,23,42,.9)';x.beginPath();x.roundRect(6,6,1488,118,22);x.fill();
   x.fillStyle=ok?'#4ade80':'#facc15';x.font='bold 60px Arial';x.textBaseline='middle';x.textAlign='left';x.fillText(o[0],40,68);x.fillStyle=bad?'#94a3b8':'#fff';x.font='bold 52px Arial';x.fillText(o[1],140,68,1320);h.ct.t.needsUpdate=true}
  const a=st.optT?st.optT[i]:0;const kk=clamp((t-a)/.3,0,1);if(kk<=0)return;h.m.visible=true;h.m.material.opacity=kk;h.m.position.set(0,250-i*150,0)})}
 if(st.beats){const b=st.beats;const n=clamp(Math.floor((t-b.t0)/b.dt)+1,0,3);const k='b'+n;if(HBEAT.ct.last!==k){HBEAT.ct.last=k;const x=HBEAT.ct.x;x.clearRect(0,0,600,140);x.fillStyle='rgba(15,23,42,.88)';x.beginPath();x.roundRect(6,6,588,128,24);x.fill();
   for(let j=0;j<3;j++){x.beginPath();x.arc(120+j*180,70,40,0,7);x.lineWidth=8;x.strokeStyle='#94a3b8';x.stroke();if(j<n){x.fillStyle='#ef4444';x.fill()}}HBEAT.ct.t.needsUpdate=true}HBEAT.m.visible=t>=b.t0;HBEAT.m.position.set(...(b.pos||[0,330,0]))}
 I.R.autoClear=false;I.R.clearDepth();I.R.render(HUDS,HUDC);I.R.autoClear=true}
/* ---------- packing line ---------- */
const LINE={slow:{gap:2.2,v:.55},fast:{gap:.95,v:1.45}};
const ZIN=1.15,ZP=-.73,ZS=.115;
function rodPulse(dt){if(dt<0||dt>.75)return 0;if(dt<.16)return ease(dt/.16);if(dt<.3)return 1;return 1-ease((dt-.3)/.35)}
function frameLine(t,st){const ls=st.line||{mode:'slow'};const P=LINE[ls.mode==='stop'?(ls.from||'fast'):ls.mode]||LINE.slow;const te=ls.mode==='stop'?Math.min(t,ls.at):t;
 const travel=(ZIN-ZP)/P.v;const miss=i=>ls.missEvery&&((i*7+3)%ls.missEvery===0);
 // belt texture scroll
 if(N.beltMat.map){N.beltMat.map.offset.y=-(te*P.v)/2.5*1;}
 let ext=0,blocked=false;const i1=Math.floor(te/P.gap),i0=i1-Math.ceil((travel+3)/P.gap);let n=0,missed=0;
 for(let i=i0;i<=i1;i++){const ts=i*P.gap;const age=te-ts;if(age<0)continue;const tp=ts+travel;const m=miss(i);
  if(!m){ext=Math.max(ext,rodPulse(te-tp))}else{ext=Math.max(ext,rodPulse(te-tp-.32))}
  if(m&&ls.countFrom!=null&&tp<=t&&tp>=ls.countFrom)missed++;
  if(n>=N.pk.length)continue;const pk=N.pk[n];let x=0,y=.916,z=ZIN-P.v*age,vis=true;
  if(z<ZP){if(!m){const dt=te-tp;const e=rodPulse(dt);const plateX=-.216+.625*(dt<.3?e:1);x=Math.max(0,Math.min(.461,plateX+.05));z=ZP;if(dt>.16){const fall=dt-.2;if(x>=.46&&fall>0)y=Math.max(.676,.916-4.9*fall*fall)}if(dt>1.6)vis=false}
   else{if(z<-1.25){const f=(-1.25-z)/P.v;y=.916-4.9*f*f;if(y<.3)vis=false}}}
  if(age>travel+5)vis=false;pk.visible=vis&&z<1.2;pk.position.set(x,y,z);if(Math.abs(z-ZS)<.078&&x<.1)blocked=true;n++}
 for(;n<N.pk.length;n++)N.pk[n].visible=false;if(ls.countFrom!=null){missed=0;for(let i=Math.ceil((ls.countFrom-travel)/P.gap);i*P.gap+travel<=t;i++)if(miss(i))missed++}N.missCount=missed;
 if(ls.mode==='stop'&&t>ls.at)ext=0;
 N.rod.position.copy(N.rod0);N.rod.position.x+=.625*ext;if(!N.plateParentIsRod){N.plate.userData.p0=N.plate.userData.p0||N.plate.position.clone();N.plate.position.copy(N.plate.userData.p0);N.plate.position.x+=.625*ext}
 N.beam.material.opacity=blocked?.15:.55;led(N.sLed,blocked?'#f59e0b':null,2.5);
 N.door.rotation.y=-ramp1(st.doorOpen!=null?st.doorOpen:-10,t)*110*Math.PI/180;
 led(by(D.ioL,'led_rn'),st.ioDead?null:'#22c55e');led(by(D.ioL,'led_er'),st.ioBF?(Math.sin(t*9)>0?'#ef4444':null):null);led(by(D.ioL,'led_link_1'),'#22c55e');
 namePlate(D.ioL,st.blankName?'':'conveyor-io-1')}
function ramp1(a,t){return clamp((t-a)/1.2,0,1)}
/* ---------- NET ---------- */
function frameNet(t,st){const ns=st.net||{};
 Object.keys(CAB).forEach(k=>{if(['plc','io','dr','lap','hmi'].includes(k))setCableCol(k,ns.green?'#1f9d55':'#3b82f6')});
 // frames
 let fi={};const F=(kind)=>{fi[kind]=(fi[kind]||0);return fr(kind,fi[kind]++)};
 Object.values(POOL).forEach(g=>g.visible=false);GB.forEach(g=>g&&(g.visible=false));
 (ns.frames||[]).forEach(e=>{let [a,dur,route,kind,o]=e;o=o||{};if(t<a||t>a+dur+.05)return;const u=clamp((t-a)/dur,0,1);const g=F(kind);g.visible=true;const p=routePt(route,o.ease?ease(u):u);g.position.copy(p).add(V(0,.012*(o.s||1),0));
  const tg=flat(routeTan(route,u));g.quaternion.setFromUnitVectors(V(-1,0,0),tg);const sk=(o.s||1)*clamp(I.cam.position.distanceTo(p)/.45,1,1.7);g.scale.setScalar(sk);g.position.y+=.012*(sk-1);g.userData.tag.visible=!!o.tag;
  (g.userData.cubes||[]).forEach((c,j)=>c.material.color.set((o.bits||'').charAt(j)==='1'?'#facc15':'#e2e8f0'))});
 // grey traffic
 let gi=0;(ns.traffic||[]).forEach(([a,b,route,step,dur])=>{for(let s=a;s<b;s+=step){if(t<s||t>s+dur)continue;const g=gblock(gi++);if(!g)break;g.visible=true;g.position.copy(routePt(route,(t-s)/dur)).add(V(0,.01,0))}});
 // queue in front of the switch: grey blocks waiting, hero jumps to front
 if(ns.queue){const q=ns.queue;const sp=wpos(by(D.sw,'port_2')).add(V(.035,-.035,.075));for(let k=0;k<5;k++){const g=gblock(gi++);g.visible=true;g.position.copy(sp).add(V(.024*(k+(t>q.jump?1:0)),0,0))}
  const g=F('io');g.visible=true;g.userData.tag.visible=true;g.scale.setScalar(1);const j=clamp((t-q.jump)/.7,0,1);const back=sp.clone().add(V(.024*6.5,0,0));const front=sp.clone().add(V(-.004,0,0));
  const p=back.clone().lerp(front,ease(j));p.y+=Math.sin(j*Math.PI)*.03+.002;g.position.copy(p);g.quaternion.identity();g.scale.setScalar(.75);g.userData.tag.material.emissiveIntensity=t>q.jump-.4?1.6+Math.sin(t*12)*.6:.6}
 // switch LEDs
 N.swLeds.forEach(([lk,ac],i)=>{const dead=(ns.unplug==='io'&&i===1)||(ns.ioOff&&i===1);led(lk,dead?null:'#22c55e',1.8);led(ac,!dead&&Math.sin(t*(9+i*2))>.2?'#f59e0b':null,1.6)});
 // device LEDs
 const ioDead=!!ns.ioOff;['led_rn','led_er','led_mt','led_link_1','led_link_2'].forEach(n=>led(by(D.io,n),null));
 if(!ioDead){led(by(D.io,'led_rn'),ns.ioBF?null:'#22c55e');led(by(D.io,'led_link_1'),ns.unplug==='io'?null:'#22c55e')}led(by(D.io,'led_er'),(ns.ioBF||ns.ioSafe)&&Math.sin(t*9)>0?'#ef4444':null);
 for(let k=0;k<16;k++){const on=!ioDead&&!ns.ioSafe&&((ns.di||'').charAt(k)==='1');led(by(D.io,'di1_led_'+k),on?'#22c55e':null,1.8);const o2=!ioDead&&!ns.ioSafe&&((ns.dq||'').charAt(k)==='1');led(by(D.io,'dq_led_'+k),o2?'#f59e0b':null,1.8)}
 if(ns.wireBreak&&t>ns.wireBreak)led(by(D.io,'di2_led_5'),Math.sin(t*10)>0?'#ef4444':null,2.5);
 led(by(D.plc,'led_run'),'#22c55e');led(by(D.plc,'led_error'),ns.plcErr&&t>ns.plcErr&&Math.sin(t*8)>0?'#ef4444':null,2.5);led(by(D.plc,'led_link_1'),'#22c55e');led(by(D.dr,'led_link_1'),'#22c55e');
 namePlate(D.io,ns.blankName?'':'conveyor-io-1');
 // unplug: move the IO-end plug out
 {const c=CAB.io;const k=ns.unplug==='io'?clamp((t-(ns.unplugAt||0))/.5,0,1):0;c.plugs[0].position.copy(c.A.p).addScaledVector(c.A.n,.0193+.03*k)}
 // displays
 drawLap(t,ns.lap);drawHmi(t,ns);drawPlcDisp(ns);drawDrDisp(ns);
 // name ring broadcast: ns.ring={t0,dur,reply:true/false}
 N.ring.visible=false;if(ns.ring&&t>=ns.ring.t0&&t<ns.ring.t0+ns.ring.dur){const k=(t-ns.ring.t0)/ns.ring.dur;const c=wpos(D.sw).add(V(0,.07,0));N.ring.visible=true;N.ring.position.copy(c);N.ring.rotation.x=Math.PI/2;N.ring.scale.setScalar(.05+.85*k);N.ring.material.opacity=.85*(1-k)}
 // ghost modules (config)
 N.ghost.forEach(g=>g.visible=false);if(ns.cfg){const c=ns.cfg;const tg=[by(D.io,'di1_led_0'),by(D.io,'dq_led_0')];N.ghost.forEach((g,k)=>{const a=c.t0+k*.6;if(t<a)return;g.visible=true;const u=clamp((t-a)/1.6,0,1);const src=wpos(D.plc).add(V(0,.09,.05));const dst=wpos(tg[k]).add(V(0,-.045,-.03));
  const p=src.clone().lerp(dst,ease(u));p.y+=Math.sin(u*Math.PI)*.12;g.position.copy(p);const ok=t>c.ok;g.material.color.set(ok?'#22c55e':'#7c3aed');g.material.emissive.set(ok?'#22c55e':'#7c3aed');g.material.opacity=ok?.45+.15*Math.sin(t*8):.35;if(t>c.end)g.visible=false})}
 // layer stack + IRT strip visibility
 N.lay.forEach(m=>m.visible=!!ns.layers);N.irtM.visible=!!ns.irt;if(ns.irt)drawIrt(t);
 // labels
 N.lab.forEach(l=>l.visible=false);(ns.labels||[]).forEach(([a,b,txt,col,at],k)=>{if(t<a||t>b||k>=N.lab.length)return;const p=typeof at==='string'?labelAt(at):V(...at);showLabel(N.lab[k],p,txt,col)});
 // glows
 N.gl.forEach(g=>g.visible=false);(ns.glows||[]).forEach(([a,b,at,col,sz],k)=>{if(t<a||t>b)return;const g=N.gl[k];g.visible=true;g.position.copy(labelAt(at,true));g.material.color.set(col||'#22c55e');g.scale.setScalar((sz||.08)*(1+.12*Math.sin(t*8)))})}
function labelAt(at,center){const [dev,node,dy]=at.split(':');const o=D[dev];const n=node?by(o,node):null;if(n)return wpos(n).add(V(0,+(dy||0),0));const b=bb(o);const c=b.getCenter(new T.Vector3());return center?c:V(c.x,b.max.y+(+(dy||.03)),c.z)}
function drawLap(t,lap){const ct=N.lapScr,k=JSON.stringify(lap||{})+(lap&&lap.dl?Math.floor(t*4):'');if(ct.last===k)return;ct.last=k;const x=ct.x;x.fillStyle='#0b1220';x.fillRect(0,0,1024,640);
 if(lap&&lap.dl){x.fillStyle='#e2e8f0';x.font='bold 54px Arial';x.fillText('Downloading…',60,180);const p=(t*.13)%1;x.fillStyle='#334155';x.fillRect(60,260,900,60);x.fillStyle='#3b82f6';x.fillRect(60,260,900*p,60);x.font='40px Arial';x.fillStyle='#94a3b8';x.fillText('Large file · 2.4 GB',60,400)}else{x.fillStyle='#64748b';x.font='40px Arial';x.fillText('TIA Portal',60,120)}ct.t.needsUpdate=true}
function drawHmi(t,ns){const ct=N.hmiScr,k='h'+(ns.hmiBusy?Math.floor(t*3):0);if(ct.last===k)return;ct.last=k;const x=ct.x;x.fillStyle='#0b1220';x.fillRect(0,0,640,400);x.fillStyle='#1e3a8a';x.fillRect(0,0,640,56);x.fillStyle='#fff';x.font='bold 34px Arial';x.fillText('PACKING LINE',20,40);
 x.font='30px Arial';[['Speed','800 /min'],['Packets OK','12 840'],['State','RUN']].forEach((r,i)=>{x.fillStyle='#cbd5e1';x.fillText(r[0],24,120+i*80);x.fillStyle='#4ade80';x.textAlign='right';x.fillText(r[1],616,120+i*80);x.textAlign='left'});ct.t.needsUpdate=true}
function drawPlcDisp(ns){const ct=N.plcDisp,k='p'+!!ns.plcErr;if(ct.last===k)return;ct.last=k;const x=ct.x;x.fillStyle=ns.plcErr?'#7f1d1d':'#0f172a';x.fillRect(0,0,256,256);x.fillStyle='#fff';x.font='bold 40px Arial';x.textAlign='center';x.fillText(ns.plcErr?'ERROR':'RUN',128,110);x.font='28px Arial';x.fillText(ns.plcErr?'Device fault':'PN OK',128,170);ct.t.needsUpdate=true}
function drawDrDisp(ns){const ct=N.drDisp,k='d'+(ns.drSpd||'');if(ct.last===k)return;ct.last=k;const x=ct.x;x.fillStyle='#0f172a';x.fillRect(0,0,512,256);x.fillStyle='#4ade80';x.font='bold 96px "Courier New",monospace';x.textAlign='center';x.textBaseline='middle';x.fillText(ns.drSpd||'45.0',256,120);x.font='bold 40px Arial';x.fillText('Hz',256,210);ct.t.needsUpdate=true}
function drawIrt(t){const ct=N.irt,k=Math.floor(t*20);if(ct.last===k)return;ct.last=k;const x=ct.x;x.clearRect(0,0,2048,128);x.fillStyle='rgba(15,23,42,.85)';x.fillRect(0,0,2048,128);const off=(t*180)%400;
 for(let s=-400;s<2448;s+=400){const X=s+off;x.fillStyle='#22c55e';x.fillRect(X,14,120,100);x.fillStyle='#0f172a';x.font='bold 46px Arial';x.textAlign='center';x.textBaseline='middle';x.fillText('IRT',X+60,66);x.fillStyle='#64748b';for(let g=0;g<3;g++)x.fillRect(X+150+g*80,34,60,60)}ct.t.needsUpdate=true}
/* ---------- INSIDE ---------- */
function frameInside(t,st){const ins=st.inside||{};const k=ins.open!=null?clamp((t-ins.open)/1.2,0,1):0;N.shell.forEach(o=>o.traverse(q=>{if(q.isMesh){q.material.opacity=1-k;q.visible=k<.98}}));
 const io=D.ioX;const p1=wpos(by(io,'port_p1')),p2=wpos(by(io,'port_p2')),swc=wpos(by(io,'switch_chip')),cpu=wpos(by(io,'cpu_chip'));
 const glowChip=ins.chip&&t>ins.chip;led(by(io,'switch_chip'),glowChip?'#22d3ee':null,.6+.4*Math.sin(t*6));led(by(io,'led_link_1'),'#22c55e');led(by(io,'led_link_2'),'#22c55e');led(by(io,'led_rn'),'#22c55e');
 Object.values(POOL).forEach(g=>g.visible=false);let n=0;
 (ins.frames||[]).forEach(([a,dur,to,kind])=>{if(t<a||t>a+dur)return;const u=(t-a)/dur;const g=fr(kind||'io',n++);g.visible=true;g.scale.setScalar(.22);g.userData.tag.visible=true;
  const pin=p1.clone().add(V(0,0,.03)),pts=to==='cpu'?[pin,p1,swc,cpu]:[pin,p1,swc,p2,p2.clone().add(V(0,0,.03))];const c=new T.CatmullRomCurve3(pts,false,'centripetal');const p=c.getPointAt(u);g.position.copy(p).add(V(0,0,.004));g.quaternion.setFromUnitVectors(V(-1,0,0),c.getTangentAt(u))});
 N.lab.forEach(l=>l.visible=false);(ins.labels||[]).forEach(([a,b,txt,col,at],j)=>{if(t<a||t>b)return;const pt={p1,p2,sw:swc,cpu}[at]||V(...at);showLabel(N.lab[j],pt.clone().add(V(0,.012,.01)),txt,col,.045)})}
/* ---------- CHAIN ---------- */
function frameChain(t,st){const cs=st.chain||{};CAB.ring.me.visible=CAB.ring.plugs[0].visible=CAB.ring.plugs[1].visible=!!cs.ring&&t>=cs.ring;
 const cut=cs.cut&&t>cs.cut;setCableCol('c2',cut?'#ef4444':'#1f9d55');N.spark.visible=false;if(cs.cut&&t>cs.cut&&t<cs.cut+.8){N.spark.visible=true;N.spark.position.copy(CAB.c2.c.getPointAt(.5)).add(V(0,.01,0));N.spark.scale.setScalar(.05+.05*Math.abs(Math.sin(t*40)))}
 Object.values(POOL).forEach(g=>g.visible=false);let n=0;
 (cs.frames||[]).forEach(([a,dur,route,kind,o])=>{o=o||{};if(t<a||t>a+dur)return;const u=(t-a)/dur;const g=fr(kind||'io',n++);g.visible=true;const pp=routePt(route,u);const sk=(o.s||1)*clamp(I.cam.position.distanceTo(pp)/.45,1,1.7);g.scale.setScalar(sk);g.userData.tag.visible=true;g.position.copy(pp).add(V(0,.012*sk,0));g.quaternion.setFromUnitVectors(V(-1,0,0),flat(routeTan(route,u)));(g.userData.cubes||[]).forEach(c=>c.material.color.set('#e2e8f0'))});
 ['io1','io2'].forEach(k=>{led(by(D[k],'led_rn'),'#22c55e');led(by(D[k],'led_link_1'),'#22c55e');led(by(D[k],'led_link_2'),'#22c55e')});led(by(D.plcC,'led_run'),'#22c55e');led(by(D.drC,'led_link_1'),'#22c55e');led(by(D.drC,'led_link_2'),'#22c55e');
 N.lab.forEach(l=>l.visible=false);(cs.labels||[]).forEach(([a,b,txt,col,at],j)=>{if(t<a||t>b)return;showLabel(N.lab[j],labelAt(at),txt,col)})}
/* ---------- main ---------- */
const ENV={line:{key:[1.6,3.2,2.2],sh:2.2,dim:0},net:{key:[1.2,2.4,1.6],sh:1.2},inside:{key:[.3,.6,.5],sh:.2},chain:{key:[1.2,2.4,1.6],sh:1.3},tia:{key:[1,2,1],sh:1}};
function camAt(keys,t){let i=0;while(i<keys.length-1&&keys[i+1][0]<=t)i++;const a=keys[i],b=keys[i+1];if(!b||t<=a[0])return a;const dur=Math.min(b[0]-a[0],b[8]||1.6),st=b[0]-dur;if(t<st)return a;const k=ease((t-st)/dur);return a.map((v,j)=>j==0?t:v+(b[j]-v)*k)}
function setSeg(s){SEG=s}
function frame(t,pre){const s=SEG;const st=Object.assign({},val(s.state,t,{}));const cam=I.cam;
 const c=camAt(s.cam,t);cam.fov=c[7]||32;cam.aspect=1920/1080;cam.updateProjectionMatrix();const pos=V(c[1],c[2],c[3]),tg=V(c[4],c[5],c[6]);
 const dr=s.drift===0?0:1;const off=pos.clone().sub(tg);off.applyAxisAngle(V(0,1,0),Math.sin(t*.3)*.025*dr);cam.position.copy(tg).add(off);cam.lookAt(tg);cam.updateMatrixWorld();
 let best='line',bd=1e9;Object.entries(I.L).forEach(([k,o])=>{const d=Math.abs(cam.position.x-o[0]);if(d<bd){bd=d;best=k}});LOC=st.tia&&st.tiaFull?'tia':best;
 const e=ENV[LOC]||ENV.line,o=I.L[LOC]||[0,0,0];const K=I.KEY;const tgt=LOC==='line'?V(0,.8,0):LOC==='inside'?V(80,.06,0):V(o[0],.8,0);K.position.copy(tgt).add(V(...e.key));K.target.position.copy(tgt);K.target.updateMatrixWorld();const sc=K.shadow.camera;sc.left=sc.bottom=-e.sh;sc.right=sc.top=e.sh;sc.near=.05;sc.far=8;sc.updateProjectionMatrix();
 const night=st.night?1:0;I.R.toneMappingExposure=night?.62:(st.dim?.85:1.0);S.background.set(night?'#9aa6b8':'#e6ebf1');S.fog.color.copy(S.background);
 frameLine(t,st);if(LOC==='net')frameNet(t,st);else if(LOC==='inside')frameInside(t,st);else if(LOC==='chain')frameChain(t,st);
 if(LOC!=='net'&&LOC!=='inside'&&LOC!=='chain'){N.lab.forEach(l=>l.visible=false);N.gl.forEach(g=>g.visible=false);Object.values(POOL).forEach(g=>g.visible=false);GB.forEach(g=>g&&(g.visible=false));N.ring.visible=false;N.ghost.forEach(g=>g.visible=false)
  ;(st.lineLabels||[]).forEach(([a,b,txt,col,at],k)=>{if(t<a||t>b)return;showLabel(N.lab[k],V(...at),txt,col)})}
 if(pre)return null;
 if(LOC==='tia'){I.R.setClearColor('#000');I.R.clear()}else I.R.render(S,cam);hud(t,s,st);return I.R.domElement.toDataURL('image/jpeg',.9)}
window.B34={build,setSeg,frame,CAB,N};
})();
