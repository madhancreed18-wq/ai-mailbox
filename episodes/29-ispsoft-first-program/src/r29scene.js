/* EP29 3D shot renderer (runs in the Inkstroke page; uses THREE, EP28G.panel29/motor29, EP29DETAIL). */
(function(){
const T=THREE;let R,S,cam,P,motor,shaftG,door,W=1920,H=1080,glowMats={},CO=[],cable;
const ease=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
function env(r){const pm=new T.PMREMGenerator(r),es=new T.Scene();const sky=new T.Mesh(new T.SphereGeometry(20,32,16),new T.MeshBasicMaterial({side:T.BackSide,color:'#b9c3cf'}));es.add(sky);
 [[0,8,0,10,4],[6,3,4,3,3],[-6,4,2,3,3]].forEach(([x,y,z,w,h])=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:'#ffffff',side:T.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);es.add(m)});return pm.fromScene(es,.03).texture}
function init(w,h){W=w;H=h;R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.12;R.outputColorSpace=T.SRGBColorSpace;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
 S=new T.Scene();S.background=new T.Color('#141c2b');S.environment=env(R);S.environmentIntensity=.75;S.fog=new T.Fog('#141c2b',4,9);
 S.add(new T.HemisphereLight('#ffffff','#6b7686',.55));const key=new T.DirectionalLight('#fff6ea',2.2);key.position.set(1.6,3,2.6);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0004;key.shadow.normalBias=.01;['left','bottom'].forEach(k=>key.shadow.camera[k]=-1.5);['right','top'].forEach(k=>key.shadow.camera[k]=1.5);key.shadow.camera.near=.5;key.shadow.camera.far=8;S.add(key);
 const rim=new T.DirectionalLight('#cfe0ff',.7);rim.position.set(-2,2,-1.5);S.add(rim);
 // room
 const wallM=new T.MeshStandardMaterial({color:'#2a3447',roughness:.9});const wall=new T.Mesh(new T.PlaneGeometry(12,6),wallM);wall.position.set(0,3,-.13);wall.receiveShadow=true;S.add(wall);
 const fl=new T.Mesh(new T.PlaneGeometry(12,8),new T.MeshStandardMaterial({color:'#3a4352',roughness:.6,metalness:.1}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;S.add(fl);
 // panel on wall
 P=EP28G.panel29.clone(true);P.position.set(0,.6,0);S.add(P);P.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}});
 EP29DETAIL.REG.push(P);
 door=P.getObjectByName('door');
 // motor on a steel stand to the right
 const st=new T.Group();st.position.set(.72,0,.18);S.add(st);const sm=new T.MeshStandardMaterial({color:'#566173',metalness:.7,roughness:.35});
 const top=new T.Mesh(new T.BoxGeometry(.42,.03,.3),sm);top.position.y=.58;top.castShadow=top.receiveShadow=true;st.add(top);[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>{const l=new T.Mesh(new T.BoxGeometry(.03,.58,.03),sm);l.position.set(a*.18,.29,b*.12);l.castShadow=true;st.add(l)});
 motor=EP28G.motor29.clone(true);motor.scale.setScalar(1.7);motor.position.set(.72,.595,.18);motor.rotation.y=-.5;S.add(motor);motor.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}});
 shaftG=motor.getObjectByName('shaft');
 // coupling disc with marker so the spin reads
 {const a=motor.getObjectByName('anchor_shaft');const cpl=new T.Group();cpl.name='cpl';const d=new T.Mesh(new T.CylinderGeometry(.016,.016,.012,32),new T.MeshStandardMaterial({color:'#f2b705',roughness:.4}));d.rotation.x=Math.PI/2;cpl.add(d);const mk=new T.Mesh(new T.BoxGeometry(.004,.03,.013),new T.MeshStandardMaterial({color:'#111'}));cpl.add(mk);cpl.position.copy(a.position);shaftG.add(cpl);}
 // cable panel -> motor
 {const p0=new T.Vector3(.12,.6,-.03),p1=new T.Vector3(.12,.45,.02),m=motor.getObjectByName('anchor_tbox');const p3=new T.Vector3();motor.updateMatrixWorld(true);m.getWorldPosition(p3);
  const c=new T.CatmullRomCurve3([p0,p1,new T.Vector3(.4,.5,.12),new T.Vector3(p3.x-.05,p3.y+.04,p3.z),p3]);cable=new T.Mesh(new T.TubeGeometry(c,60,.008,12),new T.MeshStandardMaterial({color:'#1d1f22',roughness:.6}));cable.castShadow=true;S.add(cable)}
 cam=new T.PerspectiveCamera(30,W/H,.01,30);
 // glow materials per wire group
 P.traverse(o=>{if(/^w29_/.test(o.name)){const ms=[];o.traverse(q=>{if(q.isMesh&&!Array.isArray(q.material)){q.material=q.material.clone();ms.push(q.material)}});glowMats[o.name]=ms}});
 P.updateMatrixWorld(true);return Object.keys(glowMats)}
function wp(name,an){const o=P.getObjectByName(name);if(!o)return null;const t=an?o.getObjectByName(an):o;const v=new T.Vector3();const b=new T.Box3().setFromObject(t);if(!b.isEmpty())b.getCenter(v);else t.getWorldPosition(v);return v.toArray()}
/* callout: sprite label + leader */
function makeCallout(txt,col){const c=document.createElement('canvas');c.width=1024;c.height=160;const x=c.getContext('2d');x.font='bold 76px Arial';const w=Math.min(1000,x.measureText(txt).width+80);
 x.fillStyle='rgba(15,23,42,.92)';x.beginPath();x.roundRect(0,10,w,140,26);x.fill();x.fillStyle=col||'#facc15';x.fillRect(0,10,14,140);x.fillStyle='#fff';x.textBaseline='middle';x.fillText(txt,40,82);
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;const sp=new T.Sprite(new T.SpriteMaterial({map:t,transparent:true,depthTest:false}));sp.renderOrder=999;sp.center.set(0,.5);sp.userData.ar=1024/160;
 const ln=new T.Line(new T.BufferGeometry().setFromPoints([new T.Vector3(),new T.Vector3()]),new T.LineBasicMaterial({color:col||'#facc15',transparent:true,depthTest:false}));ln.renderOrder=998;
 const dot=new T.Mesh(new T.SphereGeometry(1,16,12),new T.MeshBasicMaterial({color:col||'#facc15',transparent:true,depthTest:false}));dot.renderOrder=998;S.add(sp,ln,dot);return{sp,ln,dot}}
function camAt(keys,t){let i=0;while(i<keys.length-1&&keys[i+1][0]<=t)i++;const a=keys[i],b=keys[i+1];
 if(!b||t<=a[0])return a;const dur=Math.min(b[0]-a[0],b[8]||1.6),st=b[0]-dur;if(t<st)return a;const k=ease((t-st)/dur);return a.map((v,j)=>j==0?t:v+(b[j]-v)*k)}
let SEG=null,COS=[];
function setSeg(seg){SEG=seg;COS.forEach(c=>{S.remove(c.sp,c.ln,c.dot)});COS=(seg.callouts||[]).map(c=>Object.assign(makeCallout(c[3],c[6]),{c}));cam.aspect=W/H;cam.updateProjectionMatrix()}
function val(tl,t,d){let v=d;(tl||[]).forEach(([a,x])=>{if(t>=a)v=x});return v}
function ramp(tl,t){/* [[t,v],...] linear-eased between keys */if(!tl||!tl.length)return 0;let i=0;while(i<tl.length-1&&tl[i+1][0]<=t)i++;const a=tl[i],b=tl[i+1];if(t<=a[0]||!b)return t<a[0]?tl[0][1]:a[1];return a[1]+(b[1]-a[1])*ease((t-a[0])/(b[0]-a[0]))}
let spinA=0,lastT=null;
function frame(t){const s=SEG;
 // state
 const st=Object.assign({},val(s.state,t,{}));EP29DETAIL.state(st);
 door.rotation.y=-1.95*ramp(s.door,t);
 // motor spin with spin-up/down
 const on=val(s.spin,t,0);const dt=lastT==null?0:Math.max(0,Math.min(.1,t-lastT));lastT=t;spinA+=dt*(on?28:0);shaftG.rotation.z=-spinA;
 // glow
 Object.values(glowMats).flat().forEach(m=>{m.emissive&&m.emissive.set('#000');m.emissiveIntensity=0});
 (s.glow||[]).forEach(([a,b,names,col])=>{if(t<a||t>b)return;const k=Math.min(1,(t-a)/.4,(b-t)/.4)*(.65+.35*Math.sin(t*7));names.forEach(n=>(glowMats[n]||[]).forEach(m=>{m.emissive=new T.Color(col||'#38bdf8');m.emissiveIntensity=2.2*k}))});
 // camera
 const c=camAt(s.cam,t);cam.fov=c[7]||30;cam.updateProjectionMatrix();
 const dr=s.drift===0?0:(s.drift||1);const ph=t*.35;const pos=new T.Vector3(c[1],c[2],c[3]),tg=new T.Vector3(c[4],c[5],c[6]);const off=pos.clone().sub(tg);const d=off.length();
 off.applyAxisAngle(new T.Vector3(0,1,0),Math.sin(ph)*.035*dr);pos.copy(tg).add(off);pos.y+=Math.sin(ph*.7)*d*.012*dr;cam.position.copy(pos);cam.lookAt(tg);
 // callouts
 COS.forEach(o=>{const [a,b,tgt,txt,dx,dy]=o.c;const vis=t>=a&&t<=b;[o.sp,o.ln,o.dot].forEach(q=>q.visible=vis);if(!vis)return;const k=Math.min(1,(t-a)/.35,(b-t)/.3);
  const p=new T.Vector3(...(typeof tgt=='string'?wp(...tgt.split(':')):tgt));const dist=cam.position.distanceTo(p);const sc=dist*Math.tan(cam.fov*Math.PI/360)*2*(W<1200?.05:.065);
  const lp=p.clone().add(new T.Vector3(dx*dist*.25,dy*dist*.25,0).applyQuaternion(cam.quaternion));o.sp.position.copy(lp);o.sp.scale.set(sc*o.sp.userData.ar*k,sc,1);o.sp.material.opacity=k;
  o.ln.geometry.setFromPoints([p,lp]);o.ln.material.opacity=k;o.dot.position.copy(p);o.dot.scale.setScalar(dist*.006);o.dot.material.opacity=k});
 R.render(S,cam);return R.domElement.toDataURL('image/jpeg',.9)}
function wpo(n,a){const r=door.rotation.y;door.rotation.y=-1.95;P.updateMatrixWorld(true);const v=wp(n,a);door.rotation.y=r;P.updateMatrixWorld(true);return v}
window.R29={init,setSeg,frame,wp,wpo,get cam(){return cam}};
})();
