/* EP38 OPC UA & MQTT: scene build + event-driven per-frame animation. Events come from shots38.js (absolute narration times). */
(function(){
let I,T,S,D,V,SM,grab,by,bb,wpos,ease;const N={};let EV=null,HUDS,HUDC;
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const win=(t,a,b,f)=>{f=f||.25;return clamp(Math.min((t-a)/f,(b-t)/f),0,1)};
function canv(w,h,flip){const c=document.createElement('canvas');c.width=w;c.height=h;const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;if(flip===false)t.flipY=false;t.anisotropy=8;return{c,x:c.getContext('2d'),t,last:null}}
function fnd(root,name){let r=null;const re=new RegExp('^'+name+'(_?\\d+)?$');root.traverse(o=>{if(!r&&re.test(o.name))r=o});return r}
/* ---------- labels ---------- */
function label(){const ct=canv(1024,128);const s=new T.Sprite(new T.SpriteMaterial({map:ct.t,transparent:true,depthTest:false}));s.renderOrder=990;s.visible=false;s.layers.set(1);s.userData.ct=ct;S.add(s);return s}
function drawPill(s,txt,col){const ct=s.userData.ct,k=txt+col;if(ct.last===k)return;ct.last=k;const x=ct.x;x.clearRect(0,0,1024,128);x.font='bold 62px Arial';const w=Math.min(1000,x.measureText(txt).width+70),x0=(1024-w)/2;
 x.fillStyle='rgba(15,23,42,.9)';x.beginPath();x.roundRect(x0,12,w,104,22);x.fill();x.strokeStyle=col||'#facc15';x.lineWidth=7;x.stroke();x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';x.fillText(txt,512,66,980);ct.t.needsUpdate=true}
function showLabel(s,p,txt,col,size,op){drawPill(s,txt,col);const cam=I.cam;const d=cam.position.distanceTo(p);const h=d*Math.tan(cam.fov*Math.PI/360)*2*size;s.scale.set(h*8,h,1);s.position.copy(p);s.material.opacity=op;
 const v=p.clone().project(cam);s.visible=v.z<1&&Math.abs(v.x)<1.15&&Math.abs(v.y)<1.15}
/* ---------- glow ---------- */
let GT;function glowTex(){const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');const g=x.createRadialGradient(64,64,2,64,64,62);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.35,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);return new T.CanvasTexture(c)}
function glow(add){const s=new T.Sprite(new T.SpriteMaterial({map:GT,transparent:true,depthWrite:false,blending:add?T.AdditiveBlending:T.NormalBlending}));s.visible=false;s.renderOrder=980;S.add(s);return s}
/* ---------- emissive / colour overrides (reset each frame) ---------- */
const CACHE=new Set();
function meshes(o){const a=[];o.traverse(q=>{if(q.isMesh)a.push(q)});return a}
function cacheM(m){if(!m.userData.m0){if(!m.material.emissive)m.material.emissive=new T.Color();m.material=m.material.clone();m.userData.m0={c:m.material.color.clone(),e:(m.material.emissive||new T.Color()).clone(),ei:m.material.emissiveIntensity||0,op:m.material.opacity,tr:m.material.transparent};CACHE.add(m)}}
function resetM(){CACHE.forEach(m=>{const o=m.userData.m0;m.material.color.copy(o.c);m.material.emissive.copy(o.e);m.material.emissiveIntensity=o.ei;m.material.opacity=o.op;m.material.transparent=o.tr})}
function emis(o,col,k){meshes(o).forEach(m=>{if(!m.material.isMeshStandardMaterial)return;cacheM(m);m.material.emissive=new T.Color(col);m.material.emissiveIntensity=k})}
function tint(o,col){meshes(o).forEach(m=>{if(!m.material.isMeshStandardMaterial)return;cacheM(m);m.material.color.set(col)})}
function fade(o,a){meshes(o).forEach(m=>{cacheM(m);m.material.transparent=true;m.material.opacity=m.userData.m0.op*a})}
/* ---------- placement ---------- */
function place(k,name,x,y,z,ry,s){const o=grab(k);o.position.set(x,y,z);o.rotation.y=ry||0;if(s)o.scale.setScalar(s);S.add(o);D[name]=o;o.userData.p0=o.position.clone();o.userData.s0=o.scale.x;return o}
/* sheet-steel enclosure + glands + drop cables around one PLC panel group */
function enclosure(dev,node){S.updateMatrixWorld(true);const b=bb(fnd(D[dev],node)),k=D[dev].scale.x,m=.035*k,z0=-.638,z1=b.max.z+.035*k,x0=b.min.x-m,x1=b.max.x+m,y0=b.min.y-m,y1=b.max.y+m,cx=(x0+x1)/2,cy=(y0+y1)/2,w=x1-x0,h=y1-y0,d=z1-z0,th=.012*k,C='#d5dade';
 box(w,h,.006,'#eef1f3',cx,cy,b.min.z-.004,.25,.38);box(th,h,d,C,x0,cy,(z0+z1)/2,.1,.42);box(th,h,d,C,x1,cy,(z0+z1)/2,.1,.42);box(w+th,th,d,C,cx,y1,(z0+z1)/2,.1,.42);box(w+th,th,d,C,cx,y0,(z0+z1)/2,.1,.42);
 const lip=.014*k;box(lip,h,.004,C,x0+lip/2,cy,z1,.1,.42);box(lip,h,.004,C,x1-lip/2,cy,z1,.1,.42);box(w,lip,.004,C,cx,y1-lip/2,z1,.1,.42);box(w,lip,.004,C,cx,y0+lip/2,z1,.1,.42);
 [-.16,-.08,0,.08].forEach((o,i)=>{const x=cx+o*k,z=(z0+z1)/2;const g=new T.Mesh(new T.CylinderGeometry(.013*k,.013*k,.03*k,6),SM('#1f2937',0,.5));g.position.set(x,y0-.018*k,z);g.castShadow=true;S.add(g);const c=new T.Mesh(new T.CylinderGeometry(.008*k,.008*k,y0-.02*k,14),SM(['#111827','#111827','#0f766e','#374151'][i],0,.55));c.position.set(x,(y0-.02*k)/2,z);c.castShadow=c.receiveShadow=true;S.add(c)})}
function iso(k,node,name,x,y,z,ry,s){const src=grab(k);const n=fnd(src,node);n.removeFromParent();const inner=new T.Group();inner.add(n);inner.updateMatrixWorld(true);const b=bb(inner);inner.position.set(-(b.min.x+b.max.x)/2,-b.min.y,-(b.min.z+b.max.z)/2);
 const g=new T.Group();g.add(inner);g.position.set(x,y,z);g.rotation.y=ry||0;g.scale.setScalar(s||1);S.add(g);D[name]=g;g.userData.p0=g.position.clone();g.userData.s0=g.scale.x;return g}
/* ---------- studio look: contrast environment, key/rim, half-res AO + composite ---------- */
let PP=null;
function studio(){const pm=new T.PMREMGenerator(I.R),es=new T.Scene();const c=document.createElement('canvas');c.width=8;c.height=256;const x=c.getContext('2d');const g=x.createLinearGradient(0,0,0,256);g.addColorStop(0,'#aebccd');g.addColorStop(.45,'#8793a3');g.addColorStop(.55,'#59626e');g.addColorStop(1,'#7d8692');x.fillStyle=g;x.fillRect(0,0,8,256);const dt=new T.CanvasTexture(c);dt.colorSpace=T.SRGBColorSpace;
 es.add(new T.Mesh(new T.SphereGeometry(20,32,24),new T.MeshBasicMaterial({side:T.BackSide,map:dt})));
 [[0,9,2,9,4,6],[8,4,5,3,6,7],[-9,5,3,2.2,7,5],[-3,3,-9,8,2,4]].forEach(([a,b,d,w,h,k])=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(k,k,k),side:T.DoubleSide}));m.position.set(a,b,d);m.lookAt(0,0,0);es.add(m)});
 S.environment=pm.fromScene(es,.02).texture;S.environmentIntensity=.62;
 S.traverse(o=>{if(o.isHemisphereLight)o.intensity=.22;if(o.isDirectionalLight&&o!==I.KEY){o.intensity=1.1;o.color.set('#bcd4ff');o.position.set(-3,2.4,-2)}if(o.isMesh&&o.geometry.type==='PlaneGeometry'&&o.geometry.parameters.width===400){o.material=SM('#c9d1da',0,.42)}});
 I.KEY.intensity=2.7;I.KEY.color.set('#fff1dc');I.KEY.shadow.radius=5;I.KEY.shadow.normalBias=.03;I.KEY.shadow.bias=-.0012;S.background=new T.Color('#c4cedb');S.fog=new T.Fog('#c4cedb',6,17)}
function initPP(){const W=I.R.domElement.width,H=I.R.domElement.height;const dt=new T.DepthTexture(W,H);dt.type=T.UnsignedIntType;const rt=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4,depthTexture:dt});const ao=new T.WebGLRenderTarget(W/2,H/2,{minFilter:T.LinearFilter,magFilter:T.LinearFilter});
 const vs='varying vec2 u_;void main(){u_=uv;gl_Position=vec4(position.xy,0.,1.);}';
 const aoM=new T.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:{d:{value:dt},pi:{value:new T.Matrix4()},pm:{value:new T.Matrix4()},px:{value:new T.Vector2(1/W,1/H)}},vertexShader:vs,fragmentShader:`varying vec2 u_;uniform highp sampler2D d;uniform mat4 pi,pm;uniform vec2 px;
 vec3 P(vec2 u){vec4 c=pi*vec4(vec3(u,texture2D(d,u).x)*2.-1.,1.);return c.xyz/c.w;}
 void main(){float z=texture2D(d,u_).x;if(z>=.99999){gl_FragColor=vec4(1.);return;}vec3 p=P(u_);
 vec3 a=P(u_+vec2(px.x,0.))-p,a2=p-P(u_-vec2(px.x,0.));if(abs(a2.z)<abs(a.z))a=a2;vec3 b=P(u_+vec2(0.,px.y))-p,b2=p-P(u_-vec2(0.,px.y));if(abs(b2.z)<abs(b.z))b=b2;vec3 n=normalize(cross(a,b));
 float r0=6.2831*fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))));float occ=0.;float R=.13;float s=R*pm[1][1]/(-p.z)*.5;
 for(int i=0;i<14;i++){float f=(float(i)+.5)/14.;float an=r0+float(i)*2.39996;vec2 o=vec2(cos(an),sin(an))*sqrt(f)*s;o.x*=px.x/px.y;vec3 v=P(u_+o)-p;float l=length(v);occ+=max(0.,dot(n,v/max(l,1e-4))-.2)*smoothstep(R*1.6,R*.3,l);}
 gl_FragColor=vec4(vec3(clamp(1.-occ/14.*2.9,0.,1.)),1.);}`});
 const coM=new T.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{c:{value:rt.texture},a:{value:ao.texture},px:{value:new T.Vector2(2/W,2/H)}},vertexShader:vs,fragmentShader:`varying vec2 u_;uniform sampler2D c,a;uniform vec2 px;
 void main(){float o=0.;for(int i=0;i<4;i++)for(int j=0;j<4;j++)o+=texture2D(a,u_+(vec2(float(i),float(j))-1.5)*px).r;o/=16.;vec3 k=texture2D(c,u_).rgb*mix(vec3(.10,.13,.19),vec3(1.),o);vec2 q=u_-.5;k*=1.-dot(q,q)*.42;gl_FragColor=vec4(k,1.);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 }`});
 const q=new T.Mesh(new T.PlaneGeometry(2,2),aoM);q.frustumCulled=false;const qs=new T.Scene();qs.add(q);PP={rt,ao,aoM,coM,q,qs,oc:new T.OrthographicCamera(-1,1,1,-1,0,1)}}
function renderPP(cam){const r=I.R;if(!PP)initPP();cam.layers.set(0);r.setRenderTarget(PP.rt);r.clear();r.render(S,cam);PP.aoM.uniforms.pi.value.copy(cam.projectionMatrixInverse);PP.aoM.uniforms.pm.value.copy(cam.projectionMatrix);
 PP.q.material=PP.aoM;r.setRenderTarget(PP.ao);r.render(PP.qs,PP.oc);PP.q.material=PP.coM;r.setRenderTarget(null);r.render(PP.qs,PP.oc);
 const bg=S.background,sh=r.shadowMap.autoUpdate;S.background=null;r.shadowMap.autoUpdate=false;r.autoClear=false;r.clearDepth();cam.layers.set(1);r.render(S,cam);cam.layers.set(0);r.autoClear=true;r.shadowMap.autoUpdate=sh;S.background=bg}
function box(w,h,d,col,x,y,z,m,r){const o=new T.Mesh(new T.BoxGeometry(w,h,d),SM(col,m||0,r==null?.6:r));o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;S.add(o);return o}
function pedestal(x,z,w,d,h){const o=box(w,h,d,'#dfe5ec',x,h/2,z,0,.4);const r=new T.Mesh(new T.BoxGeometry(w+.006,.01,d+.006),new T.MeshStandardMaterial({color:'#14b8a6',emissive:'#14b8a6',emissiveIntensity:.35,roughness:.4}));r.position.set(x,h-.016,z);S.add(r);return o}
function wall(x,z,w,h){const o=box(w,h,.04,'#b9c4d0',x,h/2,z,0,.7);return o}
function screenTex(mesh,w,h){const ct=canv(w,h,false);mesh.material=new T.MeshBasicMaterial({map:ct.t,toneMapped:false});return ct}
/* ---------- points ---------- */
function at(spec){if(Array.isArray(spec))return V(...spec);const [dev,node,dy]=spec.split(':');const o=D[dev];if(!o)throw new Error('nodev '+spec);if(node){const n=fnd(o,node);if(!n)throw new Error('nonode '+spec);return wpos(n).add(V(0,+(dy||0),0))}
 const b=bb(o);const c=b.getCenter(new T.Vector3());return V(c.x,b.max.y+(+(dy||.04)),c.z)}
function ctr(spec){if(Array.isArray(spec))return V(...spec);const [dev,node,dy]=spec.split(':');const o=node?fnd(D[dev],node):D[dev];const bx=bb(o);const c=bx.isEmpty()?wpos(o):bx.getCenter(new T.Vector3());c.y+=+(dy||0);return c}
/* ---------- packets ---------- */
function pkPool(){N.dot=Array.from({length:40},()=>{const m=new T.Mesh(new T.SphereGeometry(.026,20,16),new T.MeshBasicMaterial({color:'#2dd4bf'}));m.visible=false;S.add(m);m.userData.g=glow();return m});
 N.cube=Array.from({length:16},()=>{const m=new T.Mesh(new T.BoxGeometry(.034,.034,.034),new T.MeshBasicMaterial({color:'#ef4444'}));m.visible=false;S.add(m);m.userData.g=glow();return m});
 N.tet=Array.from({length:16},()=>{const m=new T.Mesh(new T.TetrahedronGeometry(.03),new T.MeshBasicMaterial({color:'#f59e0b'}));m.visible=false;S.add(m);m.userData.g=glow();return m});
 N.env=Array.from({length:12},()=>{const e=grab('message_envelope');e.visible=false;S.add(e);e.userData.g=glow();return e});
 N.tr=Array.from({length:420},()=>{const m=new T.Mesh(new T.SphereGeometry(.011,10,8),new T.MeshBasicMaterial({color:'#14b8a6',transparent:true,depthWrite:false}));m.visible=false;S.add(m);return m});N.plab=Array.from({length:8},label)}
let PU;
function runPk(t,list){PU={dot:0,cube:0,tet:0,env:0};let TI=0,PL=0;N.tr.forEach(m=>m.visible=false);N.plab.forEach(l=>l.visible=false);(list||[]).forEach(pk=>{const [a,d,from,to,col,kind,arc,lost,sz,txt]=pk;if(t<a||t>a+d)return;let u=(t-a)/d;const k=kind||'dot';const pool=k.startsWith('env')?'env':k;const m=N[pool][PU[pool]++];if(!m)return;
 const A=typeof from==='string'?ctr(from):V(...from),B=typeof to==='string'?ctr(to):V(...to);const mid=A.clone().lerp(B,.5);mid.y+=arc==null?.12:arc;
 const bz=w=>A.clone().multiplyScalar((1-w)*(1-w)).add(mid.clone().multiplyScalar(2*w*(1-w))).add(B.clone().multiplyScalar(w*w));const ue=ease(u);const p=bz(ue);
 const lim=lost?.62:1;for(let j=1;j<=12;j++){const w=ue-j*.022;if(w<0||ue>lim+.05)break;const q=N.tr[TI++];if(!q)break;q.visible=true;q.position.copy(bz(w));q.material.color.set(col||'#14b8a6');q.material.opacity=.55*(1-j/13);q.scale.setScalar((pool==='env'?1.6:1.15)*(1-j/16)*(sz||1))}
 if(txt){const l=N.plab[PL++];if(l)showLabel(l,p.clone().add(V(0,pool==='env'?.09:.06,0)),txt,col,.06,1)}
 let op=1;if(lost&&u>.5){op=clamp(1-(u-.5)/.2,0,1);p.y-=(u-.5)*.3}
 m.visible=op>0;m.position.copy(p);const s=(sz||1);
 if(pool==='env'){m.scale.setScalar(.7*s);m.rotation.set(0,0,Math.sin(t*6)*.08);const ak=fnd(m,'ack_tick'),rf=fnd(m,'retain_flag');if(ak)ak.visible=k==='envA';if(rf)rf.visible=k==='envR';fade(m,op);if(col){const en=fnd(m,'env');if(en)tint(en,col)}}
 else{m.material.color.set(col||'#2dd4bf');m.material.transparent=true;m.material.opacity=op;m.scale.setScalar(s);m.rotation.set(t*3,t*2,0)}
 const g=m.userData.g;g.visible=op>0;g.position.copy(p);g.material.color.set(col||'#2dd4bf');g.material.opacity=op;g.scale.setScalar((pool==='env'?.22:.15)*s)})}
/* ---------- screens ---------- */
function drawScada(ct,st){const k=JSON.stringify(st);if(ct.last===k)return;ct.last=k;const x=ct.x,w=ct.c.width,h=ct.c.height;x.fillStyle='#0b1220';x.fillRect(0,0,w,h);
 x.fillStyle='#1e293b';x.fillRect(0,0,w,h*.14);x.fillStyle='#e2e8f0';x.font=`bold ${h*.08}px Arial`;x.textBaseline='middle';x.textAlign='left';x.fillText('SCADA',w*.04,h*.07);
 const tiles=st.tiles||[];tiles.forEach((tl,i)=>{const tw=w*.29,x0=w*.035+i*(tw+w*.03),y0=h*.22;x.fillStyle=tl.c||'#1e293b';x.fillRect(x0,y0,tw,h*.66);x.fillStyle='#94a3b8';x.font=`bold ${h*.07}px Arial`;x.fillText(tl.n,x0+tw*.08,y0+h*.1);
  x.fillStyle=tl.vc||'#4ade80';x.font=`bold ${h*.15}px Arial`;x.fillText(tl.v,x0+tw*.08,y0+h*.36);x.fillStyle='#64748b';x.font=`bold ${h*.06}px Arial`;x.fillText(tl.s||'',x0+tw*.08,y0+h*.56)});ct.t.needsUpdate=true}
function drawPhone(ct,st){const k=JSON.stringify(st);if(ct.last===k)return;ct.last=k;const x=ct.x,w=ct.c.width,h=ct.c.height;x.fillStyle=st.off?'#020617':'#0b1220';x.fillRect(0,0,w,h);if(st.off){ct.t.needsUpdate=true;return}
 x.textAlign='center';x.textBaseline='middle';x.fillStyle='#94a3b8';const fs=Math.min(w,h*.8);x.font=`bold ${fs*.1}px Arial`;x.fillText(st.title||'Dashboard',w/2,h*.12);
 (st.rows||[]).forEach((r,i)=>{const y=h*.34+i*h*.24;x.fillStyle=r.bg||'#1e293b';x.beginPath();x.roundRect(w*.07,y-h*.1,w*.86,h*.2,w*.05);x.fill();x.fillStyle=r.c||'#4ade80';x.font=`bold ${fs*(r.big?.16:.105)}px Arial`;x.fillText(r.t,w/2,y)});ct.t.needsUpdate=true}
function drawTag(ct,txt){if(ct.last===txt)return;ct.last=txt;const x=ct.x,w=ct.c.width,h=ct.c.height;x.fillStyle='#f8fafc';x.fillRect(0,0,w,h);x.fillStyle='#0f172a';x.font=`bold ${h*.42}px Arial`;x.textAlign='center';x.textBaseline='middle';x.fillText(txt,w/2,h/2,w*.9);ct.t.needsUpdate=true}
/* ---------- HUD captions ---------- */
let HP=[];
function hudPlane(w,h){const ct=canv(w,h);const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:ct.t,transparent:true,depthTest:false,toneMapped:false}));m.visible=false;HUDS.add(m);return{m,ct}}
function buildHud(){HUDS=new T.Scene();HUDC=new T.OrthographicCamera(-960,960,540,-540,-10,10);for(let i=0;i<3;i++)HP.push(hudPlane(1800,150))}
function drawCap(h,txt,col){const k=txt+col;if(h.ct.last===k)return;h.ct.last=k;const x=h.ct.x;x.clearRect(0,0,1800,150);x.font='bold 64px Arial';const tw=Math.min(1700,x.measureText(txt).width);const w=tw+90,x0=(1800-w)/2;
 x.fillStyle='rgba(15,23,42,.88)';x.beginPath();x.roundRect(x0,18,w,114,22);x.fill();x.fillStyle=col||'#facc15';x.beginPath();x.roundRect(x0,18,14,114,[22,0,0,22]);x.fill();x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';x.fillText(txt,907,78,1700);h.ct.t.needsUpdate=true}
function hud(t){HP.forEach(h=>h.m.visible=false);const act=(EV.cap||[]).filter(c=>t>=c[0]&&t<=c[1]);act.slice(0,3).forEach((c,i)=>{const h=HP[i];drawCap(h,c[2],c[3]);h.m.visible=true;h.m.material.opacity=win(t,c[0],c[1]);h.m.position.set(0,-540+95+(act.length-1-i)*122,0)});
 I.R.autoClear=false;I.R.clearDepth();I.R.render(HUDS,HUDC);I.R.autoClear=true}
/* ---------- links (straight tubes between two points) ---------- */
const LK={};function link(key,A,B,col,r,sag){const a=at(A),b=at(B);const m=a.clone().lerp(b,.5);m.y-=sag||0;const c=new T.QuadraticBezierCurve3(a,m,b);const me=new T.Mesh(new T.TubeGeometry(c,48,r||.004,10),SM(col||'#64748b',.1,.5));me.castShadow=true;S.add(me);LK[key]={me,c};return me}
/* =================== BUILD =================== */
function build(i){I=i;T=I.T;S=I.S;D=I.D;V=I.V;SM=I.SM;grab=I.grab;by=I.by;bb=I.bb;wpos=I.wpos;ease=I.ease||(x=>x<=0?0:x>=1?1:x*x*(3-2*x));GT=glowTex();
 /* ---- A: plant (x=0) ---- */
 wall(0,-.66,5.4,2.4);place('mixed_plc_line','plcs',0,.72,-.57,0,1.4);['plc_a','plc_b','plc_c'].forEach(n=>enclosure('plcs',n));
 place('scada_station','scada',1.95,0,.2,-.7);
 pedestal(-1.85,.1,.32,.32,1.0);iso('subscriber_devices','phone','phone',-1.85,1.0,.1,.45,2.4);
 N.drv=['#ef4444','#f59e0b','#a855f7','#e879f9'].map((c,k)=>{const o=box(.07,.05,.05,c,0,0,0,.2,.4);o.position.copy(V(1.55+k*.09,.79,.42));o.visible=false;D['drv'+k]=o;return o});
 place('opcua_server_core','acore',0,1.7,-.25,0,1.2);
 place('edge_gateway','agw',1.42,.9,-.62,0,1.4);
 /* ---- B: OPC UA (x=20) ---- */
 pedestal(20,-.1,1.9,.7,.72);place('opcua_tree','tree',20,.72,-.15,0,2.8);
 place('scada_station','bscada',21.45,0,.25,-.85);
 pedestal(24.2,0,1.3,.5,.85);place('datavalue_capsule','cap',24.2,.85,0,0,3);
 pedestal(27.2,0,1.2,.5,.8);place('security_kit','sec',27.2,.8,0,0,3);
 pedestal(26.15,.15,.3,.3,.8);iso('scada_station','ipc_case','badpc',26.15,.8,.15,.5,.6);
 /* ---- C: MQTT (x=40) ---- */
 wall(40,-.75,5,2.4);
 pedestal(38.45,0,.42,.42,.8);place('edge_gateway','pub',38.45,.8,0,.3,2.4);
 pedestal(39.85,-.15,.95,.55,.72);place('mqtt_broker_hub','broker',39.85,.72,-.15,0,2.3);
 pedestal(41.65,-.05,1.35,.55,.78);iso('subscriber_devices','phone','sphone',41.15,.78,0,-.25,2.2);iso('subscriber_devices','tablet','stab',41.58,.78,-.05,-.25,1.7);iso('subscriber_devices','laptop','slap',42.08,.78,-.05,-.3,1.25);
 place('topic_address_tags','tags',39.85,1.62,-.2,0,2.0);
 place('will_alert','will',39.03,1.2,.15,0,1.85);
 /* ---- D: architecture (x=60) ---- */
 wall(59.3,-.64,3.2,2.3);place('mixed_plc_line','dplcs',59.0,.85,-.55,0,.9);['plc_a','plc_b','plc_c'].forEach(n=>enclosure('dplcs',n));
 place('scada_station','dscada',57.45,0,.35,.75);
 place('edge_gateway','dgw',60.25,1.0,-.6,0,1.4);
 pedestal(61.6,-.2,.85,.6,.75);place('cloud_node','cloud',61.6,.75,-.2,0,2.6);
 pedestal(62.35,.35,.3,.3,.95);iso('subscriber_devices','phone','dphone',62.35,.95,.35,-.45,2.2);
 {const fw=new T.Mesh(new T.BoxGeometry(.03,1.9,1.8),new T.MeshStandardMaterial({color:'#f97316',transparent:true,opacity:.42,roughness:.3}));fw.position.set(60.85,.95,.0);S.add(fw);D.fw=fw}
 place('security_kit','dsec',60.85,1.92,.3,0,1.5);
 /* ---- E: problem (x=80) ---- */
 pedestal(78.45,.1,.4,.4,.8);place('edge_gateway','gw1',78.45,.8,.1,.25,2.3);
 pedestal(79.25,.1,.4,.4,.8);place('edge_gateway','gw2',79.25,.8,.1,.25,2.3);
 pedestal(80.85,0,.85,.6,.75);place('cloud_node','ebroker',80.85,.75,0,0,2.6);
 /* links */
 S.updateMatrixWorld(true);
 link('e1','gw1:a_wan',[80.5,1.12,.05],'#64748b',.006,-.3);link('e2','gw2:a_wan',[80.5,1.0,.05],'#64748b',.006,.0);
 link('dlan','dgw:a_lan',[59.6,1.05,-.5],'#1aa39a',.004,.0);
 /* screens */
 N.scr={};[['scada','screen'],['bscada','screen'],['dscada','screen']].forEach(([d,n])=>{const m=fnd(D[d],n);if(m)N.scr[d]=screenTex(m,1024,640)});
 [['phone','phone_screen'],['sphone','phone_screen'],['dphone','phone_screen'],['stab','tablet_screen'],['slap','laptop_screen']].forEach(([d,n])=>{const m=fnd(D[d],n);if(m)N.scr[d]=screenTex(m,d==='slap'?800:d==='stab'?600:400,d==='slap'?500:d==='stab'?680:800)});
 N.tag=[1,2,3].map(k=>{const m=fnd(D.tags,'tag_face_'+k);return m?screenTex(m,512,256):null});
 studio();N.lab=Array.from({length:14},label);N.gl=Array.from({length:10},glow);pkPool();buildHud()}
/* =================== FRAME =================== */
function setSeg(s){EV=s}
function pose(keys,i,t){const a=keys[i];const nx=keys[i+1];const d=clamp((t-a[0])/Math.max(2.5,(nx?nx[0]:a[0]+6)-a[0]),0,1);const tg=V(a[4],a[5],a[6]);const off=V(a[1],a[2],a[3]).sub(tg);off.multiplyScalar(1-.12*ease(d));off.applyAxisAngle(V(0,1,0),(i%2?1:-1)*.1*d);const p=tg.clone().add(off);return [t,p.x,p.y,p.z,tg.x,tg.y,tg.z,a[7],a[8]]}
function camAt(keys,t){let i=0;while(i<keys.length-1&&keys[i+1][0]<=t)i++;const b=keys[i+1];if(!b||t<=keys[i][0])return pose(keys,i,t);const dur=Math.min(b[0]-keys[i][0],b[8]||1.6),st=b[0]-dur;if(t<st)return pose(keys,i,t);const a=pose(keys,i,st);const k=ease((t-st)/dur);return a.map((v,j)=>j==0?t:v+(b[j]-v)*k)}
const STX=[0,20,40,60,80];
function frame(t,pre){const cam=I.cam;const c=camAt(EV.cam,t);cam.fov=c[7]||34;cam.aspect=1920/1080;cam.near=.12;cam.far=40;cam.updateProjectionMatrix();const pos=V(c[1],c[2],c[3]),tg=V(c[4],c[5],c[6]);
 const off=pos.clone().sub(tg);cam.position.copy(tg).add(off);cam.lookAt(tg);cam.updateMatrixWorld();
 let sx=STX.reduce((b,x)=>Math.abs(cam.position.x-x)<Math.abs(cam.position.x-b)?x:b,0);if(sx===20&&cam.position.x>22.8)sx=25.5;
 const K=I.KEY;const tgt=V(tg.x,.9,0);K.position.copy(tgt).add(V(1.4,3.2,2.4));K.target.position.copy(tgt);K.target.updateMatrixWorld();const sc=K.shadow.camera;sc.left=sc.bottom=-3;sc.right=sc.top=3;sc.near=.05;sc.far=9;sc.updateProjectionMatrix();
 resetM();N.lab.forEach(l=>l.visible=false);N.gl.forEach(g=>g.visible=false);['dot','cube','tet','env'].forEach(p=>N[p].forEach(m=>{m.visible=false;m.userData.g.visible=false}));
 /* visibility windows */
 const VW={};(EV.vis||[]).forEach(([a,b,d])=>{(VW[d]=VW[d]||[]).push([a,b])});Object.entries(VW).forEach(([d,ws])=>{const o=D[d];if(!o)return;let k=0;ws.forEach(([a,b])=>{if(t>=a&&t<=b)k=Math.max(k,clamp(Math.min((t-a)/.3,(b-t)/.3),0,1))});o.visible=k>0;const s0=o.userData.s0||1;o.scale.setScalar(s0*(k>0?(.6+.4*ease(k)):1));if(o.userData.p0)o.position.y=o.userData.p0.y-.25*(1-ease(k))});
 (EV.grow||[]).forEach(([a,spec])=>{const [d,n]=spec.split(':');const o=n?fnd(D[d],n):D[d];if(!o)return;if(o.userData.gs==null)o.userData.gs=o.scale.clone();const k=clamp((t-a)/.45,0,1);const e=k<=0?0.0001:k<1?1+Math.sin(k*Math.PI)*.25*(1-k)+(ease(k)-1):1;o.scale.copy(o.userData.gs).multiplyScalar(Math.max(.0001,e))});
 /* moves: [a,b,dev:node,[dx,dy,dz] offset at start -> 0 at end] */
 (EV.mv||[]).forEach(([a,b,spec,off,back])=>{const [d,n]=spec.split(':');const o=n?fnd(D[d],n):D[d];if(!o)return;if(o.userData.lp==null)o.userData.lp=o.position.clone();if(t<a)return;const k=ease(clamp((t-a)/(b-a),0,1));const f=back?k:1-k;o.position.copy(o.userData.lp).add(V(...off).multiplyScalar(f))});
 (EV.rot||[]).forEach(([a,b,spec,ax,r0,r1])=>{const [d,n]=spec.split(':');const o=n?fnd(D[d],n):D[d];if(!o)return;if(o.userData.r0==null)o.userData.r0=o.rotation[ax];if(t<a)return;const k=ease(clamp((t-a)/(b-a),0,1));o.rotation[ax]=o.userData.r0+r0+(r1-r0)*k});
 (EV.hi||[]).forEach(([a,b,spec,col,kk])=>{if(t<a||t>b)return;const [d,n]=spec.split(':');const o=n?fnd(D[d],n):D[d];if(!o)return;emis(o,col,(kk||1.2)*win(t,a,b,.3)*(.8+.2*Math.sin(t*7)))});
 (EV.tint||[]).forEach(([a,b,spec,col])=>{if(t<a||t>b)return;const [d,n]=spec.split(':');const o=n?fnd(D[d],n):D[d];if(o)tint(o,col)});
 (EV.hide||[]).forEach(([a,b,spec])=>{const [d,n]=spec.split(':');const o=n?fnd(D[d],n):D[d];if(!o)return;if(o.userData.v0==null)o.userData.v0=o.visible;o.visible=(t>=a&&t<=b)?false:o.userData.v0});
 (EV.link||[]).forEach(([a,b,k,col,op])=>{const L=LK[k];if(!L)return;if(t<a||t>b)return;cacheM(L.me);L.me.material.color.set(col);L.me.material.transparent=op<1;L.me.material.opacity=op});
 /* screens */
 Object.entries(EV.scr||{}).forEach(([d,list])=>{const ct=N.scr[d];if(!ct)return;let st=null;list.forEach(([a,s])=>{if(t>=a)st=s});if(!st)return;if(d.endsWith('scada'))drawScada(ct,st);else drawPhone(ct,st)});
 (EV.tags||[]).forEach(([a,arr])=>{if(t>=a)arr.forEach((s,k)=>N.tag[k]&&drawTag(N.tag[k],s))});
 runPk(t,EV.pk);
 let li=0;(EV.labels||[]).forEach(([a,b,txt,col,sp,sz])=>{if(t<a||t>b)return;const l=N.lab[li++];if(!l)return;showLabel(l,at(sp),txt,col,(sz||.045)*1.95,win(t,a,b))});
 let gi=0;(EV.glows||[]).forEach(([a,b,sp,col,sz])=>{if(t<a||t>b)return;const g=N.gl[gi++];if(!g)return;g.visible=true;g.position.copy(ctr(sp));g.material.color.set(col||'#22c55e');g.material.opacity=win(t,a,b);g.scale.setScalar((sz||.1)*(1+.12*Math.sin(t*8)))});
 if(pre)return null;renderPP(cam);hud(t);return I.R.domElement.toDataURL('image/jpeg',.9)}
window.B34={build,setSeg,frame,N};
})();
