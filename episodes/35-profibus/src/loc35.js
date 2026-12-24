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
function fnd(root,name){let r=null;const re=new RegExp('^'+name+'(_?\\d+)?$');root.traverse(o=>{if(!r&&re.test(o.name))r=o});return r}
const CONN=[];
function connect(dev,portName,key){S.updateMatrixWorld(true);const pt=fnd(dev,portName);if(!pt){const nm=[];dev.traverse(o=>{if(/port|dp/i.test(o.name))nm.push(o.name)});throw new Error('noport '+key+' '+nm.slice(0,12).join(','))}const P=wpos(pt);const c=grab('pb_connector');S.add(c);c.updateMatrixWorld(true);
 const tip=by(c,'a_plug_tip');const tl=tip.position.clone();let o=tip.parent;while(o&&o!==c){tl.applyMatrix4(o.matrix);o=o.parent}
 const flip=tl.z>0;if(flip){c.rotation.y=Math.PI;tl.x=-tl.x;tl.z=-tl.z}c.position.copy(P).sub(tl);c.updateMatrixWorld(true);
 const sw=by(c,'term_switch'),so=by(c,'sw_contact_out'),stt=by(c,'sw_contact_term');const k={c,key,sw,so,stt,sw0:sw&&sw.position.clone(),so0:so&&so.position.clone(),st0:stt&&stt.position.clone(),IN:wpos(by(c,'a_IN')),OUT:wpos(by(c,'a_OUT')),flip,on:0,lid:by(c,'lid')};
 CONN.push(k);D['cn_'+key]=c;return k}
function setTerm(k,v){if(!k||!k.sw)return;if(Math.abs(k.on-v)<1e-4)return;k.on=v;k.sw.position.copy(k.sw0).add(V(.009*v,0,0));if(k.so)k.so.position.copy(k.so0).add(V(0,.0045*v,.0015*v));if(k.stt)k.stt.position.copy(k.st0).add(V(-.0045*v,0,-.00325*v))}
const PB=[];// purple bus segments {a,b,curve,mesh}
function busSeg(a,b,drop,key){const A=a.OUT,B=b.IN;const y=Math.min(A.y,B.y)-(drop||.07);const dz=.03;
 const pts=[A,V(A.x,A.y-.02,A.z+.012),V(A.x+.01,y,A.z+dz),V(B.x-.01,y,B.z+dz),V(B.x,B.y-.02,B.z+.012),B];const dens=[];for(let i=0;i<pts.length-1;i++){const n=Math.max(1,Math.ceil(pts[i].distanceTo(pts[i+1])/.03));for(let j=0;j<n;j++)dens.push(pts[i].clone().lerp(pts[i+1],j/n))}dens.push(B);
 const c=new T.CatmullRomCurve3(dens,false,'centripetal');const m=new T.Mesh(tubeGeo(c,Math.max(80,Math.round(c.getLength()*300)),.004,10),new T.MeshStandardMaterial({color:'#7e22ce',roughness:.55}));m.castShadow=true;S.add(m);const s={a,b,c,m,key,len:c.getLength()};PB.push(s);return s}
function tailSeg(a,dir,len){const A=a.OUT;const pts=[A,V(A.x,A.y-.03,A.z+.015),V(A.x+dir*.05,A.y-.08,A.z+.03),V(A.x+dir*len,A.y-.09,A.z+.03)];const c=new T.CatmullRomCurve3(pts);const m=new T.Mesh(tubeGeo(c,80,.004,10),new T.MeshStandardMaterial({color:'#7e22ce',roughness:.55}));S.add(m);return m}
function busPath(list,upto){const k='bp'+list.map(s=>s.key).join()+upto;if(PC.has(k))return PC.get(k);const pts=[];for(let i=0;i<upto;i++){const sp=list[i].c.getSpacedPoints(40);pts.push(...(i?sp.slice(1):sp))}const c=new T.CatmullRomCurve3(pts);PC.set(k,c);return c}
/* telegram train */
const TG=[['SD','68h','#64748b'],['LE','len','#0ea5e9'],['DA','03','#0d9488'],['SA','02','#2563eb'],['FC','fn','#f97316'],['DATA','spd · cmd','#7c3aed'],['FCS','sum','#dc2626'],['ED','16h','#475569']];
function byteBlock(i,txt,sub,col,w){const ct=canv(256,192);const x=ct.x;x.fillStyle=col;x.fillRect(0,0,256,192);x.fillStyle='#fff';x.font='bold 70px Arial';x.textAlign='center';x.textBaseline='middle';x.fillText(txt,128,72,240);x.font='bold 44px Arial';x.fillText(sub,128,148,240);ct.t.needsUpdate=true;
 const mats=[SM(col,.1,.5),SM(col,.1,.5),SM(col,.1,.5),SM(col,.1,.5),new T.MeshStandardMaterial({map:ct.t,roughness:.5}),SM(col,.1,.5)];const m=new T.Mesh(new T.BoxGeometry(w||.03,.024,.012),mats);m.castShadow=true;m.visible=false;S.add(m);return m}
const TRAIN=[],TRAIN2=[];
function trainPos(blocks,origin,dirx){let x=0;blocks.forEach(b=>{const w=b.geometry.parameters.width;b.position.copy(origin).add(V(dirx*(x+w/2),0,0));x+=w+.003})}
/* oscilloscope HUD */
let HSC,HTB;
function scopeDraw(x,t,o){const W=900,H=420;x.clearRect(0,0,W,H);x.fillStyle='rgba(15,23,42,.92)';x.beginPath();x.roundRect(0,0,W,H,24);x.fill();
 const rows=[['A','#22c55e',1],['B','#ef4444',-1],['B − A','#facc15',0]];const bits=[1,0,1,1,0,0,1,0,1,0,0,1,1,0];
 rows.forEach(([n,c,sg],r)=>{const y0=80+r*125;x.fillStyle='#cbd5e1';x.font='bold 34px Arial';x.textAlign='left';x.fillText(n,22,y0+8);x.strokeStyle=c;x.lineWidth=5;x.beginPath();
  for(let px=150;px<W-30;px+=3){const u=(px-150)/(W-180);const bi=Math.floor((u*bits.length+t*2.5)%bits.length);let v=bits[bi]?1:-1;let nz=0;if(o.noise){nz=(Math.sin(px*.31+t*40)+Math.sin(px*.07+t*13))*0.35}
   let y=sg===0?-v*34:-(sg*v*0.5*34)+(-nz*34)-(sg===1?0:0);if(sg!==0)y=-(sg>0?v:-v)*22-nz*30;const Y=y0+y;px===150?x.moveTo(px,Y):x.lineTo(px,Y)}x.stroke()})}
function tableDraw(x){const W=900,H=420;x.clearRect(0,0,W,H);x.fillStyle='rgba(15,23,42,.92)';x.beginPath();x.roundRect(0,0,W,H,24);x.fill();x.fillStyle='#facc15';x.font='bold 40px Arial';x.textAlign='left';x.fillText('Speed',40,70);x.fillText('Max segment',470,70);
 [['12 Mbit/s','100 m'],['1.5 Mbit/s','200 m'],['187.5 kbit/s','1000 m'],['9.6 kbit/s','1200 m']].forEach(([a,b],i)=>{x.fillStyle=i==0?'#fff':'#cbd5e1';x.font='bold 44px Arial';x.fillText(a,40,150+i*72);x.fillText(b,470,150+i*72)})}
function build(i){I=i;T=I.T;S=I.S;D=I.D;V=I.V;SM=I.SM;grab=I.grab;by=I.by;bb=I.bb;wpos=I.wpos;ease=I.ease||(x=>x<=0?0:x>=1?1:x*x*(3-2*x));GT=glowTex();
 /* LINE */
 const pl=grab('bottling_line');S.add(pl);D.pl=pl;S.updateMatrixWorld(true);N.bottles=[];for(let k=0;k<20;k++){const b=by(pl,'bottle_'+k);if(b){N.bottles.push(b);b.userData.x0=b.position.x}}
 for(let k=1;k<=5;k++)D['ld'+k]=by(pl,'drive_'+k);
 {const a=wpos(by(pl,'a_slot_new'));const nd=grab('pb_drive');S.add(nd);nd.position.copy(a);const p1=wpos(by(pl,'drive_1'));const q=by(pl,'drive_1').getWorldQuaternion(new T.Quaternion());nd.quaternion.copy(q);D.ldN=nd}
 {const a=wpos(by(pl,'a_plc'));const p=grab('pb_plc');S.add(p);p.position.copy(a);D.lplc=p;const f=fnd(p,'flap');if(f)f.rotation.x=-110*Math.PI/180}
 S.updateMatrixWorld(true);
 N.lc={plc:connect(D.lplc,'port_dp','lplc'),d1:connect(D.ld1,'port_dp','ld1'),d2:connect(D.ld2,'port_dp','ld2'),d3:connect(D.ld3,'port_dp','ld3'),dN:connect(D.ldN,'port_dp','ldN'),d4:connect(D.ld4,'port_dp','ld4'),d5:connect(D.ld5,'port_dp','ld5')};
 const L=N.lc;N.lseg=[busSeg(L.plc,L.d1,.08,'l1'),busSeg(L.d1,L.d2,.08,'l2'),busSeg(L.d2,L.d3,.08,'l3'),busSeg(L.d3,L.dN,.08,'l4'),busSeg(L.dN,L.d4,.08,'l5'),busSeg(L.d4,L.d5,.08,'l6')];
 setTerm(L.plc,1);setTerm(L.d5,1);
 /* CABLE (x=40) */
 {const c=grab('pb_cable');c.position.set(40,1.0,0);S.add(c);D.cab=c}
 /* BENCH (x=80): back plate with DIN rail */
 {const BX=80,BY=.9;const bp=new T.Mesh(new T.BoxGeometry(1.5,.75,.02),SM('#dfe5ec',.1,.6));bp.position.set(BX,BY+.12,-.1);bp.receiveShadow=true;S.add(bp);
  const rail=new T.Mesh(new T.BoxGeometry(1.4,.035,.008),SM('#b8c0ca',.8,.3));rail.position.set(BX,BY+.1,-.086);S.add(rail);
  const duct=new T.Mesh(new T.BoxGeometry(1.4,.06,.06),SM('#9ca3af',.1,.6));duct.position.set(BX,BY-.14,-.06);S.add(duct);
  const legs=new T.MeshStandardMaterial({color:'#94a3b8',metalness:.6,roughness:.35});[-.7,.7].forEach(dx=>{const l=new T.Mesh(new T.BoxGeometry(.05,BY+.5,.05),legs);l.position.set(BX+dx,(BY+.5)/2,-.13);S.add(l)});
  place('pb_plc','bplc',BX-.5,BY,-.088);fnd(D.bplc,'flap')&&(fnd(D.bplc,'flap').rotation.x=-110*Math.PI/180);
  place('pb_drive','b3',BX-.2,BY,-.088);place('pb_drive','b4',BX+.02,BY,-.088);place('pb_drive','b5',BX+.24,BY,-.088);place('pb_repeater','brep',BX+.52,BY+.02,-.088);
  namePlate(D.b3,'drive 03');namePlate(D.b4,'drive 04');namePlate(D.b5,'drive 05');
  [['b3',0,3],['b4',0,4],['b5',0,5]].forEach(([k,a,b])=>{const r10=fnd(D[k],'rot_x10'),r1=fnd(D[k],'rot_x1');if(r10)r10.rotation.z=-a*36*Math.PI/180;if(r1)r1.rotation.z=-b*36*Math.PI/180});
  S.updateMatrixWorld(true);N.bc={plc:connect(D.bplc,'port_dp','bplc'),b3:connect(D.b3,'port_dp','b3'),b4:connect(D.b4,'port_dp','b4'),b5:connect(D.b5,'port_dp','b5')};
  const B=N.bc;N.bseg=[busSeg(B.plc,B.b3,.07,'b1'),busSeg(B.b3,B.b4,.07,'b2'),busSeg(B.b4,B.b5,.07,'b3')];setTerm(B.plc,1);setTerm(B.b5,1)}
 /* CONN (x=120): one big connector + reflection demo cable */
 {const c=grab('pb_connector');c.position.set(121.2,1.0,0);S.add(c);D.cx=c;N.cx={c,sw:by(c,'term_switch'),so:by(c,'sw_contact_out'),stt:by(c,'sw_contact_term'),lid:by(c,'lid')};N.cx.sw0=N.cx.sw.position.clone();N.cx.so0=N.cx.so&&N.cx.so.position.clone();N.cx.st0=N.cx.stt&&N.cx.stt.position.clone();N.cx.on=0;
  N.cx.lidM=[];N.cx.lid.traverse(q=>{if(q.isMesh){q.material=q.material.clone();q.material.transparent=true;N.cx.lidM.push(q)}});
  ['r_390_top','r_220','r_390_bot'].forEach(n=>N['cx_'+n]=by(c,n));
  // reflection demo: straight purple cable on a long table strip
  const rc=new T.CatmullRomCurve3([V(119.0,.95,-.35),V(120.6,.95,-.35)]);const rm=new T.Mesh(tubeGeo(rc,200,.005,10),new T.MeshStandardMaterial({color:'#7e22ce',roughness:.55}));S.add(rm);N.rc=rc;
  const endcap=new T.Mesh(new T.CylinderGeometry(.009,.009,.02,16),SM('#475569',.4,.5));endcap.rotation.z=Math.PI/2;endcap.position.set(120.61,.95,-.35);S.add(endcap);N.endcap=endcap;
  const tb=new T.Mesh(new T.BoxGeometry(1.9,.04,.3),SM('#f8fafc',0,.6));tb.position.set(119.8,.91,-.35);tb.receiveShadow=true;S.add(tb)}
 /* labels, glows, pulses */
 N.lab=Array.from({length:12},label);N.gl=Array.from({length:8},()=>glow('#22c55e'));
 N.pulse=Array.from({length:8},()=>{const m=new T.Mesh(new T.SphereGeometry(.01,16,12),new T.MeshBasicMaterial({color:'#38bdf8'}));m.visible=false;S.add(m);const g=glow('#38bdf8');m.userData.g=g;return m});
 TG.forEach(([a,b,c],k)=>{TRAIN.push(byteBlock(k,a,b,c,k==5?.05:.03));TRAIN2.push(byteBlock(k,a,k==2?'02':k==3?'03':k==5?'speed · status':b,c,k==5?.05:.03))});
 buildHud();HSC=hudPlane(900,420);HSC.m.position.set(-480,170,0);HTB=hudPlane(900,420);HTB.m.position.set(-480,170,0)}
function busPulse(list,k0,upto,t,a,dur,col,idx,rev){const p=N.pulse[idx];if(t<a||t>a+dur){return}const c=busPath(list,upto);let u=clamp((t-a)/dur,0,1);if(rev)u=1-u;p.visible=true;p.position.copy(c.getPointAt(u));p.material.color.set(col||'#38bdf8');p.userData.g.visible=true;p.userData.g.position.copy(p.position);p.userData.g.material.color.set(col||'#38bdf8');p.userData.g.scale.setScalar(.05)}
function drvLeds(d,bf,run){led(fnd(d,'led_bf'),bf?'#ef4444':null,2.6);led(fnd(d,'led_run'),run===false?null:'#22c55e',2);led(fnd(d,'led_sf'),null)}
function frameLine(t,st){const ls=st.line||{};// bottles move along +x, loop
 const sp=ls.stop!=null&&t>ls.stop?0:.25;const te=ls.stop!=null?Math.min(t,ls.stop):t;N.bottles.forEach(b=>{let x=b.userData.x0+te*.25;x=((x+2.9)%5.8+5.8)%5.8-2.9;b.position.x=x});
 const L=N.lc;['plc','d1','d2','d3','dN','d4','d5'].forEach(k=>{let v=(ls.term||{})[k];v=v==null?(k==='plc'||k==='d5'?1:0):v;(ls.termAnim||[]).forEach(([kk,from,to,at])=>{if(kk===k)v=from+(to-from)*clamp((t-at)/.4,0,1)});setTerm(L[k],v)});
 const bad=ls.bad||[];[['ld1','d1'],['ld2','d2'],['ld3','d3'],['ldN','dN'],['ld4','d4'],['ld5','d5']].forEach(([dk,k])=>drvLeds(D[dk],bad.includes(k)&&(!ls.badBlink||Math.sin(t*9)>0),!bad.includes(k)));
 led(fnd(D.lplc,'led_run'),'#22c55e');led(fnd(D.lplc,'led_error'),bad.length&&Math.sin(t*8)>0?'#ef4444':null,2.5);
 N.pulse.forEach(p=>{p.visible=false;p.userData.g.visible=false});
 (ls.pulses||[]).forEach(([a,dur,upto,col,rev],i)=>busPulse(N.lseg,0,upto,t,a,dur,col,i,rev))}
function frameBench(t,st){const bs=st.bench||{};const B=N.bc;['plc','b3','b4','b5'].forEach(k=>{const v=(bs.term||{})[k];setTerm(B[k],v==null?(k==='plc'||k==='b5'?1:0):v)});
 const bad=bs.bad||[];['b3','b4','b5'].forEach(k=>drvLeds(D[k],bad.includes(k)&&Math.sin(t*9)>0,!(bs.stop||[]).includes(k)));led(fnd(D.bplc,'led_run'),'#22c55e');led(fnd(D.bplc,'led_error'),bad.length&&Math.sin(t*8)>0?'#ef4444':null,2.5);
 // unplug a connector
 if(bs.unplug){const k=B[bs.unplug.k];const u=clamp((t-bs.unplug.t)/.6,0,1);k.c.position.z=k.c.userData.z0==null?(k.c.userData.z0=k.c.position.z):k.c.userData.z0;k.c.position.z=k.c.userData.z0+.04*u}else Object.values(B).forEach(k=>{if(k.c.userData.z0!=null)k.c.position.z=k.c.userData.z0});
 N.pulse.forEach(p=>{p.visible=false;p.userData.g.visible=false});(bs.pulses||[]).forEach(([a,dur,upto,col,rev],i)=>busPulse(N.bseg,0,upto,t,a,dur,col,i,rev));
 // telegram train
 [...TRAIN,...TRAIN2].forEach(b=>b.visible=false);const tr=bs.train;if(tr){const p0=B.plc.OUT.clone().add(V(.06,.17,.06));let n=tr.blocks.filter(a=>t>=a).length;const vis=TRAIN.slice(0,n);vis.forEach(b=>b.visible=true);
  let org=p0.clone();if(tr.go&&t>tr.go){const u=ease(clamp((t-tr.go)/1.2,0,1));const dst=B.b3.IN.clone().add(V(-.14,.2,.06));org.lerp(dst,u);if(t>tr.go+1.2&&tr.hide&&t>tr.hide)vis.forEach(b=>b.visible=false)}trainPos(TRAIN.slice(0,8),org,1);
  if(tr.reply&&t>tr.reply){const u=ease(clamp((t-tr.reply)/2.2,0,1));const a=B.b3.IN.clone().add(V(-.14,.12,.06)),b=p0.clone().add(V(0,-.08,0));const o=a.lerp(b,u);TRAIN2.forEach(b=>b.visible=t<tr.reply+3.6);trainPos(TRAIN2,o,1)}}
 // rotary glow labels etc.
 N.lab.forEach(l=>l.visible=false);(bs.labels||[]).forEach(([a,b,txt,col,at],k)=>{if(t<a||t>b)return;showLabel(N.lab[k],typeof at==='string'?labelAt(at):V(...at),txt,col)});
 N.gl.forEach(g=>g.visible=false);(bs.glows||[]).forEach(([a,b,at,col,sz],k)=>{if(t<a||t>b)return;const g=N.gl[k];g.visible=true;g.position.copy(typeof at==='string'?labelAt(at,true):V(...at));g.material.color.set(col||'#22c55e');g.scale.setScalar((sz||.05)*(1+.12*Math.sin(t*8)))})}
function frameConn(t,st){const cs=st.conn||{};const C=N.cx;const on=cs.on!=null?clamp((t-cs.on)/.5,0,1):0;const off=cs.off!=null?clamp((t-cs.off)/.5,0,1):0;const v=cs.on!=null?on*(1-off):0;
 C.sw.position.copy(C.sw0).add(V(.009*v,0,0));if(C.so)C.so.position.copy(C.so0).add(V(0,.0045*v,.0015*v));if(C.stt)C.stt.position.copy(C.st0).add(V(-.0045*v,0,-.00325*v));
 const lo=cs.lid!=null?clamp((t-cs.lid)/1,0,1):0;C.lidM.forEach(q=>{q.material.opacity=1-lo;q.visible=lo<.98});
 ['r_220','r_390_top','r_390_bot'].forEach(n=>led(N['cx_'+n],(cs.rglow||[]).some(([a,b,m])=>m===n&&t>=a&&t<=b)?'#facc15':null,1.4));
 // reflection pulses on the demo cable
 N.pulse.forEach(p=>{p.visible=false;p.userData.g.visible=false});(cs.refl||[]).forEach(([a,term],i)=>{const d=1.6;if(t<a||t>a+d*2)return;const u=(t-a)/d;const p=N.pulse[i];let x;if(u<=1)x=u;else{if(term){if(u>1.15)return;x=1}else x=2-u}p.visible=true;p.position.copy(N.rc.getPointAt(clamp(x,0,1))).add(V(0,.012,0));const col=u>1?(term?'#facc15':'#ef4444'):'#38bdf8';p.material.color.set(col);p.userData.g.visible=true;p.userData.g.position.copy(p.position);p.userData.g.material.color.set(col);p.userData.g.scale.setScalar(.06)});
 N.lab.forEach(l=>l.visible=false);(cs.labels||[]).forEach(([a,b,txt,col,at],k)=>{if(t<a||t>b)return;showLabel(N.lab[k],V(...at),txt,col,.06)})}
function labelAt(at,center){const [dev,node,dy]=at.split(':');const o=D[dev];const n=node?fnd(o,node):null;if(n)return wpos(n).add(V(0,+(dy||0),0));const b=bb(o);const c=b.getCenter(new T.Vector3());return center?c:V(c.x,b.max.y+(+(dy||.03)),c.z)}
const LOCS={line:[0,1.5],cable:[40,1],bench:[80,1],conn:[120,1]};
const ENV={line:{key:[1.6,3.2,2.2],sh:3.2,tg:[0,1,0]},cable:{key:[.6,1.4,1],sh:.8,tg:[40,1,0]},bench:{key:[.8,1.6,1.4],sh:1.1,tg:[80,.9,0]},conn:{key:[.6,1.2,1],sh:.9,tg:[120,.95,-.1]},tia:{key:[1,2,1],sh:1,tg:[0,1,0]}};
function camAt(keys,t){let i=0;while(i<keys.length-1&&keys[i+1][0]<=t)i++;const a=keys[i],b=keys[i+1];if(!b||t<=a[0])return a;const dur=Math.min(b[0]-a[0],b[8]||1.6),st=b[0]-dur;if(t<st)return a;const k=ease((t-st)/dur);return a.map((v,j)=>j==0?t:v+(b[j]-v)*k)}
function setSeg(s){SEG=s}
function frame(t,pre){const s=SEG;const st=Object.assign({},val(s.state,t,{}));const cam=I.cam;
 const c=camAt(s.cam,t);cam.fov=c[7]||32;cam.aspect=1920/1080;cam.updateProjectionMatrix();const pos=V(c[1],c[2],c[3]),tg=V(c[4],c[5],c[6]);
 const off=pos.clone().sub(tg);off.applyAxisAngle(V(0,1,0),Math.sin(t*.3)*.025);cam.position.copy(tg).add(off);cam.lookAt(tg);cam.updateMatrixWorld();
 let best='line',bd=1e9;Object.entries(LOCS).forEach(([k,o])=>{const d=Math.abs(cam.position.x-o[0]);if(d<bd){bd=d;best=k}});LOC=st.tia&&st.tiaFull?'tia':best;
 const e=ENV[LOC];const K=I.KEY;const tgt=V(...e.tg);K.position.copy(tgt).add(V(...e.key));K.target.position.copy(tgt);K.target.updateMatrixWorld();const sc=K.shadow.camera;sc.left=sc.bottom=-e.sh;sc.right=sc.top=e.sh;sc.near=.05;sc.far=9;sc.updateProjectionMatrix();
 I.R.toneMappingExposure=st.dim?.8:1.0;
 N.lab.forEach(l=>l.visible=false);N.gl.forEach(g=>g.visible=false);
 frameLine(t,st);if(LOC==='bench')frameBench(t,st);else if(LOC==='conn')frameConn(t,st);
 if(LOC==='line'||LOC==='cable'){(st.labels||[]).forEach(([a,b,txt,col,at],k)=>{if(t<a||t>b)return;showLabel(N.lab[k],typeof at==='string'?labelAt(at):V(...at),txt,col)});(st.glows||[]).forEach(([a,b,at,col,sz],k)=>{if(t<a||t>b)return;const g=N.gl[k];g.visible=true;g.position.copy(typeof at==='string'?labelAt(at,true):V(...at));g.material.color.set(col||'#22c55e');g.scale.setScalar((sz||.05)*(1+.12*Math.sin(t*8)))})}
 if(LOC!=='bench')[...TRAIN,...TRAIN2].forEach(b=>b.visible=false);
 if(pre)return null;
 if(LOC==='tia'){I.R.setClearColor('#000');I.R.clear()}else I.R.render(S,cam);
 HSC.m.visible=false;HTB.m.visible=false;
 if(st.scope){const k='sc'+Math.floor(t*15)+!!st.scope.noise;if(HSC.ct.last!==k){HSC.ct.last=k;scopeDraw(HSC.ct.x,t,st.scope);HSC.ct.t.needsUpdate=true}HSC.m.visible=true}
 if(st.table){if(HTB.ct.last!=='tb'){HTB.ct.last='tb';tableDraw(HTB.ct.x);HTB.ct.t.needsUpdate=true}HTB.m.visible=true}
 hud(t,s,st);
 return I.R.domElement.toDataURL('image/jpeg',.9)}
window.B34={build,setSeg,frame,N};
})();
