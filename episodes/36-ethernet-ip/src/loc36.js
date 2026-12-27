/* EtherNet/IP episode: scene build + per-frame animation. State comes from shots34.js segments. */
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
function table(cx,cz,w,d,y){const g=new T.Group();const top=new T.Mesh(new T.BoxGeometry(w,.03,d),SM('#f8fafc',0,.55));top.position.set(cx,y-.015,cz);top.name='tabletop';top.receiveShadow=top.castShadow=true;g.add(top);
 const lm=SM('#94a3b8',.6,.35);[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>{const l=new T.Mesh(new T.BoxGeometry(.04,y-.03,.04),lm);l.position.set(cx+a*(w/2-.06),(y-.03)/2,cz+b*(d/2-.06));l.castShadow=true;g.add(l)});S.add(g);return g}
function place(k,name,x,y,z,ry){const o=grab(k);o.position.set(x,y,z);o.rotation.y=ry||0;S.add(o);D[name]=o;return o}
function namePlate(dev,txt){const m=by(dev,'name_plate');if(!m)return;if(!m.userData.ct){m.userData.ct=canv(512,96,false);m.material=new T.MeshBasicMaterial({map:m.userData.ct.t,toneMapped:false})}const ct=m.userData.ct;if(ct.last===txt)return;ct.last=txt;const x=ct.x;
 x.fillStyle=txt?'#f8fafc':'#cbd5e1';x.fillRect(0,0,512,96);x.fillStyle='#0f172a';x.font='bold 52px Arial';x.textAlign='center';x.textBaseline='middle';x.fillText(txt||'',256,50);ct.t.needsUpdate=true}
function screenTex(mesh,w,h){const ct=canv(w,h,false);mesh.material=new T.MeshBasicMaterial({map:ct.t,toneMapped:false});return ct}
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
/* ===== Profibus episode ===== */
/* ===== EtherNet/IP episode ===== */
function fnd(root,name){let r=null;const re=new RegExp('^'+name+'(_?\\d+)?$');root.traverse(o=>{if(!r&&re.test(o.name))r=o});return r}
function mount(k,anchor,name){const o=grab(k);S.add(o);S.updateMatrixWorld(true);const am=fnd(o,'a_mount');const off=am?wpos(am).sub(o.position):V(0,0,0);o.position.copy(anchor).sub(off);D[name]=o;S.updateMatrixWorld(true);return o}
function P(dev,an){const o=fnd(dev,an);if(!o)throw new Error('noanchor '+an);return{p:wpos(o),n:V(0,0,1)}}
const TEAL='#1aa39a';
/* pulses */
function pulsePool(n){N.pu=Array.from({length:n},()=>{const m=new T.Mesh(new T.SphereGeometry(.0045,14,10),new T.MeshBasicMaterial({color:'#38bdf8'}));m.visible=false;S.add(m);const g=glow('#38bdf8');m.userData.g=g;return m})}
let PI_=0;function pulseAt(key,u,col,sz){const c=CAB[key];if(!c||!c.me.visible)return;const p=N.pu[PI_++];if(!p)return;p.visible=true;p.position.copy(c.c.getPointAt(clamp(u,0,1)));p.material.color.set(col);p.scale.setScalar(sz||1);const g=p.userData.g;g.visible=true;g.position.copy(p.position);g.material.color.set(col);g.scale.setScalar(.03*(sz||1))}
/* run list of pulse events: [t0,dur,key,col,rev,sz] ; returns keys active */
function runPulses(list,t){const act=new Set();(list||[]).forEach(([a,d,k,col,rev,sz])=>{if(t<a||t>a+d)return;let u=(t-a)/d;if(rev)u=1-u;pulseAt(k,u,col||'#38bdf8',sz);act.add(k)});return act}
/* cyclic traffic generator: keys, period, phase, colour, rev */
function cyc(keys,t0,t1,per,col,rev,dur){const o=[];keys.forEach((k,i)=>{for(let t=t0+i*per/keys.length;t<t1;t+=per)o.push([t,dur||per*.9,k,col,rev])});return o}
function swLeds(sw,act,map){for(let p=1;p<=8;p++){const k=map[p];const on=k&&CAB[k]&&CAB[k].me.visible;led(fnd(sw,'led_link_'+p),on?'#22c55e':null,1.8);led(fnd(sw,'led_act_'+p),on&&act.has(k)?'#f59e0b':null,2.4)}led(fnd(sw,'led_pwr'),'#22c55e',1.6)}
function exact(root,n){let r=null;root.traverse(o=>{if(!r&&o.name===n)r=o});return r}
function rot(dev,d3){[['rot_100',d3[0]],['rot_10',d3[1]],['rot_1',d3[2]]].forEach(([n,v])=>{['_knob','_pointer','_slot'].forEach(sf=>{const o=exact(dev,n+sf);if(o){if(o.userData.r0==null)o.userData.r0=o.rotation.z;o.rotation.z=o.userData.r0-v*36*Math.PI/180}})})}
function devLed(dev,kind,fault){if(kind==='plc'){led(fnd(dev,'led_ok'),'#22c55e',1.8);led(fnd(dev,'led_run'),'#22c55e',1.8);led(fnd(dev,'led_link_a1'),'#22c55e',1.8);led(fnd(dev,'led_net_a1'),fault?'#ef4444':'#22c55e',2);return}
 if(kind==='io'){led(fnd(dev,'led_mod'),'#22c55e',1.8);led(fnd(dev,'led_net'),fault?'#ef4444':'#22c55e',2.2);led(fnd(dev,'led_link_1'),'#22c55e',1.6);return}
 if(kind==='drv'){led(fnd(dev,'led_link'),'#22c55e',1.6);led(fnd(dev,'led_enet'),fault?'#ef4444':'#22c55e',2);led(fnd(dev,'led_fault'),fault?'#ef4444':null,2.4);return}
 if(kind==='cam'){led(fnd(dev,'led_status'),'#22c55e',1.8)}}
function build(i){I=i;T=I.T;S=I.S;D=I.D;V=I.V;SM=I.SM;grab=I.grab;by=I.by;bb=I.bb;wpos=I.wpos;ease=I.ease||(x=>x<=0?0:x>=1?1:x*x*(3-2*x));GT=glowTex();
 /* ---------- LINE x=0 ---------- */
 const pl=grab('packaging_line');S.add(pl);D.pl=pl;S.updateMatrixWorld(true);
 N.cartons=[];for(let k=1;k<=12;k++){const c=fnd(pl,'carton_'+k);if(c&&!N.cartons.includes(c)){N.cartons.push(c);c.userData.x0=c.position.x}}
 const A=n=>wpos(fnd(pl,n));
 mount('eip_plc',A('a_plc'),'lplc');mount('switch_unmanaged',A('a_switch'),'lsw');
 [1,2,3].forEach(k=>{mount('eip_adapter',A('a_io_'+k),'lio'+(2*k-1));mount('eip_adapter',A('a_io_'+k).add(V(.17,0,0)),'lio'+(2*k))});[1,2,3,4].forEach(k=>mount('eip_drive',A('a_drive_'+k),'ld'+k));
 mount('eip_drive',A('a_drive_new_1'),'ldn1');mount('eip_drive',A('a_drive_new_2'),'ldn2');
 {const cm=mount('ip_camera',A('a_camera'),'lcam')}
 const sw=D.lsw,SP=k=>P(sw,'a_p'+k);const o={col:TEAL,r:.0026,lift:.03};
 cable('lplc',SP(1),P(D.lplc,'a_port_a1'),o);cable('lio1',SP(2),P(D.lio1,'a_port_1'),o);
 [1,2,3,4,5].forEach(k=>cable('lio'+k+(k+1),P(D['lio'+k],'a_port_2'),P(D['lio'+(k+1)],'a_port_1'),{col:TEAL,r:.0026,lift:.025,floor:P(D['lio'+k],'a_port_2').p.y-.05}));
 cable('ld1',SP(3),P(D.ld1,'a_port_enet'),o);cable('ld2',SP(4),P(D.ld2,'a_port_enet'),o);cable('ld3',SP(5),P(D.ld3,'a_port_enet'),o);cable('ld4',SP(6),P(D.ld4,'a_port_enet'),o);
 cable('ldn1',SP(7),P(D.ldn1,'a_port_enet'),o);cable('ldn2',SP(8),P(D.ldn2,'a_port_enet'),o);
 {const c=P(D.lcam,'a_cable');const s=P(D.lio6,'a_port_2');const panelB=wpos(fnd(pl,'panel_backplate')||fnd(pl,'panel_back'));
  cable('lcam',s,c,{col:TEAL,r:.0028,lift:.03,floor:s.p.y-.32,via:[V(s.p.x+.25,s.p.y-.32,s.p.z+.06),V(c.p.x-.05,.25,-.6),V(c.p.x,.25,c.p.z-.08)]})}
 {const h=grab('e31_hmi_7in');h.position.set(-1.32,1.28,-.92);h.rotation.y=.35;S.add(h);D.lhmi=h;const st=new T.Mesh(new T.CylinderGeometry(.025,.025,1.28,16),SM('#94a3b8',.6,.35));st.position.set(-1.32,.64,-.97);S.add(st)}
 /* camera network (fix): second small switch on the rail right of switch + cable */
 {const p=A('a_switch').add(V(.42,0,0));mount('switch_managed',p,'lsw2');D.lsw2.visible=false;const c=P(D.lcam,'a_cable');const s=P(D.lsw2,'a_p1');
  cable('lcam2',s,c,{col:'#f59e0b',r:.0028,lift:.03,floor:s.p.y-.45,via:[V(s.p.x+.1,s.p.y-.45,s.p.z+.06),V(c.p.x-.05,.25,-.6),V(c.p.x,.25,c.p.z-.08)]});CAB.lcam2.me.visible=false;CAB.lcam2.plugs.forEach(g=>g.visible=false)}
 N.lmap={1:'lplc',2:'lio1',3:'ld1',4:'ld2',5:'ld3',6:'ld4',7:'ldn1',8:'ldn2'};
 /* ---------- CABLE x=40 ---------- */
 {const c=grab('eth_cable');c.rotation.y=Math.PI/2;c.position.set(40,1.0,0);S.add(c);D.cab=c;const m=grab('m12_plug');m.rotation.y=-Math.PI/2;m.position.set(40.06,1.0,.09);S.add(m);D.m12=m;
  N.jk=[];['jacket','jacket_near','jacket_far'].forEach(n=>{const o=fnd(c,n);if(o)o.traverse(q=>{if(q.isMesh){q.material=q.material.clone();q.material.transparent=true;N.jk.push(q)}})});
  const tb=new T.Mesh(new T.BoxGeometry(.8,.02,.4),SM('#f8fafc',0,.6));tb.position.set(40,.985,0);tb.receiveShadow=true;S.add(tb)}
 /* ---------- BENCH x=80 ---------- */
 {const BX=80,BY=.9;const bp=new T.Mesh(new T.BoxGeometry(1.5,.6,.02),SM('#dfe5ec',.1,.6));bp.position.set(BX,BY+.1,-.11);bp.receiveShadow=true;S.add(bp);
  const rail=new T.Mesh(new T.BoxGeometry(1.4,.035,.008),SM('#b8c0ca',.8,.3));rail.position.set(BX,BY+.07,-.096);S.add(rail);
  const duct=new T.Mesh(new T.BoxGeometry(1.4,.05,.05),SM('#9ca3af',.1,.6));duct.position.set(BX,BY-.12,-.07);S.add(duct);
  const R=(x)=>V(x,BY+.07,-.092);mount('eip_plc',R(BX-.42),'bplc');mount('switch_unmanaged',R(BX-.2),'bsw');mount('switch_managed',R(BX-.2),'bsw2');mount('eip_adapter',R(BX+.02),'bio');mount('eip_drive',R(BX+.25),'bdr');mount('ip_camera',V(BX+.44,BY+.08,-.08),'bcam');{const h=grab('e31_hmi_7in');h.position.set(BX+.64,BY-.02,-.07);S.add(h);D.bhmi=h}
  const o={col:TEAL,r:.0028,lift:.03,floor:BY-.11};
  ['bsw','bsw2'].forEach((s,j)=>{const sfx=j?'m':'';const SP=k=>P(D[s],'a_p'+k);cable('bplc'+sfx,SP(1),P(D.bplc,'a_port_a1'),o);cable('bio'+sfx,SP(2),P(D.bio,'a_port_1'),o);cable('bdr'+sfx,SP(3),P(D.bdr,'a_port_enet'),o);cable('bcam'+sfx,SP(4),P(D.bcam,'a_cable'),o);{const hb=bb(D.bhmi);cable('bhmi'+sfx,SP(5),{p:V(hb.min.x+.03,hb.min.y+.03,hb.min.z+.005),n:V(0,0,-1)},Object.assign({},o,{dz:.02}))}});
  ['bplcm','biom','bdrm','bcamm','bhmim'].forEach(k=>{CAB[k].me.visible=false;CAB[k].plugs.forEach(g=>g.visible=false)});D.bsw2.visible=false;
  rot(D.bio,[0,0,0])}
 /* labels, glows, pulses */
 N.lab=Array.from({length:12},label);N.gl=Array.from({length:8},()=>glow('#22c55e'));pulsePool(60);
 buildHud()}
function showCab(k,v){const c=CAB[k];if(!c)return;c.me.visible=v;c.plugs.forEach(g=>g.visible=v)}
function frameLine(t,st){const ls=st.line||{};PI_=0;
 const stop=ls.stop!=null&&t>=ls.stop&&(ls.go==null||t<ls.go);const sp=.18;N.cartons.forEach(c=>{if(c.userData.tx==null)c.userData.tx=0;});
 const run=ls.stopT?0:1;const tt=N.tLine||0;
 // carton motion: integrate distance with stop windows
 let dist=t*sp;(ls.stops||[]).forEach(([a,b])=>{if(t>a)dist-=(Math.min(t,b)-a)*sp});
 N.cartons.forEach(c=>{let x=c.userData.x0+dist;x=((x+2.5)%5+5)%5-2.5;c.position.x=x});
 const nw=ls.newOn!=null&&t>=ls.newOn;['ldn1','ldn2','lcam'].forEach(k=>{D[k].visible=ls.newOn==null?true:nw});showCab('ldn1',ls.newOn==null||nw);showCab('ldn2',ls.newOn==null||nw);
 const fix=ls.fix!=null&&t>=ls.fix;showCab('lcam',(ls.newOn==null||nw)&&!fix);showCab('lcam2',fix);D.lsw2.visible=fix;
 const F=new Set((ls.fault||[]).filter(([k,a,b])=>t>=a&&t<=b).map(x=>x[0]));
 devLed(D.lplc,'plc',F.size>0);[1,2,3,4,5,6].forEach(k=>devLed(D['lio'+k],'io',F.has('lio'+k)));['ld1','ld2','ld3','ld4','ldn1','ldn2'].forEach(k=>devLed(D[k],'drv',F.has(k)));devLed(D.lcam,'cam');
 let pl=ls.pulses||[];if(ls.traffic){const [a,b,per]=ls.traffic;pl=pl.concat(cyc(['lplc','lio1','lio12','lio23','lio34','lio45','lio56','ld1','ld2','ld3','ld4'].concat(nw||ls.newOn==null?['ldn1','ldn2']:[]),a,b,per,'#22c55e',true,per*.8))}
 if(ls.mc){const [a,b,per]=ls.mc;pl=pl.concat(cyc(['lplc','ld1','ld2','ld3','ld4','ldn1','ldn2'],a,b,per,'#a855f7',false,per*.8))}
 if(ls.video){const [a,b]=ls.video;pl=pl.concat(cyc(['lcam'],a,b,.35,'#f97316',true,.6))}
 if(ls.drop){const [a,b]=ls.drop;pl=pl.filter(p=>!(p[2]==='lio1'&&p[0]>a&&p[0]<b))}
 const act=runPulses(pl,t);swLeds(D.lsw,act,N.lmap)}
function frameCable(t,st){const cs=st.cab||{};const a=cs.fade!=null?clamp((t-cs.fade)/1.2,0,1):0;N.jk.forEach(m=>{m.material.opacity=1-.85*a;m.material.depthWrite=a<.5})}
function frameBench(t,st){const bs=st.bench||{};PI_=PI_||0;
 const m=bs.managed!=null&&t>=bs.managed;D.bsw.visible=!m;D.bsw2.visible=m;['bplc','bio','bdr','bcam','bhmi'].forEach(k=>{showCab(k,!m);showCab(k+'m',m)});
 const sfx=m?'m':'';
 if(bs.unplug!=null&&t>=bs.unplug)showCab('bio'+sfx,false);
 const digits=bs.rot?(()=>{const [t0,d]=bs.rot;const k=clamp((t-t0)/1.6,0,1);return [Math.round(d[0]*k),Math.round(d[1]*ease(k)),Math.round(d[2]*k)]})():[0,0,0];rot(D.bio,digits);
 const F=new Set((bs.fault||[]).filter(([k,a,b])=>t>=a&&t<=b).map(x=>x[0]));devLed(D.bplc,'plc',F.has('bplc'));devLed(D.bio,'io',F.has('bio'));devLed(D.bdr,'drv',F.has('bdr'));devLed(D.bcam,'cam');
 let pl=(bs.pulses||[]).map(p=>{const q=p.slice();q[2]=q[2]+sfx;return q});
 if(bs.cyc){const [a,b,per]=bs.cyc;pl=pl.concat(cyc(['bplc'+sfx],a,b,per,'#22c55e',false,per*.45)).concat(cyc(['bio'+sfx],a+per*.5,b,per,'#22c55e',true,per*.45))}
 if(bs.mc){const [a,b,per,only]=bs.mc;for(let t0=a;t0<b;t0+=per){pl.push([t0,per*.45,'bio'+sfx,'#a855f7',true]);(only||m?['bplc']:['bplc','bdr','bcam','bhmi']).forEach(k=>pl.push([t0+per*.45,per*.5,k+sfx,'#a855f7',false]))}}
 if(bs.video){const [a,b]=bs.video;pl=pl.concat(cyc(['bcam'+sfx],a,b,.3,'#f97316',true,.5))}
 const act=runPulses(pl,t);const map={1:'bplc'+sfx,2:'bio'+sfx,3:'bdr'+sfx,4:'bcam'+sfx,5:'bhmi'+sfx};const swd=m?D.bsw2:D.bsw;swLeds(swd,act,map);
 if(bs.flood&&t>=bs.flood[0]&&t<=bs.flood[1]&&!m){for(let p=6;p<=8;p++)led(fnd(swd,'led_act_'+p),Math.sin(t*40+p)>0?'#f59e0b':null,2.4)}}
function labelAt(at,center){const [dev,node,dy]=at.split(':');const o=D[dev];const n=node?fnd(o,node):null;if(n)return wpos(n).add(V(0,+(dy||0),0));const b=bb(o);const c=b.getCenter(new T.Vector3());return center?c:V(c.x,b.max.y+(+(dy||.03)),c.z)}
const LOCS={line:[0,1.5],cable:[40,1],bench:[80,1]};
const ENV={line:{key:[1.6,3.4,2.4],sh:3.2,tg:[0,1,-.3]},cable:{key:[.6,1.4,1],sh:.7,tg:[40,1,0]},bench:{key:[.8,1.6,1.4],sh:1.1,tg:[80,.95,0]},tia:{key:[1,2,1],sh:1,tg:[0,1,0]}};
function camAt(keys,t){let i=0;while(i<keys.length-1&&keys[i+1][0]<=t)i++;const a=keys[i],b=keys[i+1];if(!b||t<=a[0])return a;const dur=Math.min(b[0]-a[0],b[8]||1.6),st=b[0]-dur;if(t<st)return a;const k=ease((t-st)/dur);return a.map((v,j)=>j==0?t:v+(b[j]-v)*k)}
function setSeg(s){SEG=s}
function frame(t,pre){const s=SEG;const st=Object.assign({},val(s.state,t,{}));const cam=I.cam;
 const c=camAt(s.cam,t);cam.fov=c[7]||32;cam.aspect=1920/1080;cam.updateProjectionMatrix();const pos=V(c[1],c[2],c[3]),tg=V(c[4],c[5],c[6]);
 const off=pos.clone().sub(tg);off.applyAxisAngle(V(0,1,0),Math.sin(t*.3)*.025);cam.position.copy(tg).add(off);cam.lookAt(tg);cam.updateMatrixWorld();
 let best='line',bd=1e9;Object.entries(LOCS).forEach(([k,o])=>{const d=Math.abs(cam.position.x-o[0]);if(d<bd){bd=d;best=k}});LOC=st.tia&&st.tiaFull?'tia':best;
 const e=ENV[LOC];const K=I.KEY;const tgt=V(...e.tg);K.position.copy(tgt).add(V(...e.key));K.target.position.copy(tgt);K.target.updateMatrixWorld();const sc=K.shadow.camera;sc.left=sc.bottom=-e.sh;sc.right=sc.top=e.sh;sc.near=.05;sc.far=9;sc.updateProjectionMatrix();
 I.R.toneMappingExposure=st.dim?.8:1.0;
 N.lab.forEach(l=>l.visible=false);N.gl.forEach(g=>g.visible=false);N.pu.forEach(p=>{p.visible=false;p.userData.g.visible=false});PI_=0;
 if(LOC==='line')frameLine(t,st);else if(LOC==='bench')frameBench(t,st);else if(LOC==='cable')frameCable(t,st);
 (st.labels||[]).forEach(([a,b,txt,col,at,sz],k)=>{if(t<a||t>b)return;showLabel(N.lab[k],typeof at==='string'?labelAt(at):V(...at),txt,col,(sz||.045)*1.75)});
 (st.glows||[]).forEach(([a,b,at,col,sz],k)=>{if(t<a||t>b)return;const g=N.gl[k];g.visible=true;g.position.copy(typeof at==='string'?labelAt(at,true):V(...at));g.material.color.set(col||'#22c55e');g.scale.setScalar((sz||.05)*(1+.12*Math.sin(t*8)))});
 if(pre)return null;
 if(LOC==='tia'){I.R.setClearColor('#000');I.R.clear()}else I.R.render(S,cam);
 hud(t,s,st);
 return I.R.domElement.toDataURL('image/jpeg',.9)}
window.B34={build,setSeg,frame,N};
})();
