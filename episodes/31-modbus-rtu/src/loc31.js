/* EP31 v4 locations: factory line, inside the RS-485 cable, inside the meter, bit switch board, manual, device stage + key-point captions (HUD).
   Each location sits at its own world offset; the camera cuts between them. Shot data lives in shots31v4.js. */
(function(){
const T=THREE;const V=(x,y,z)=>new T.Vector3(x,y,z);const ease=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
const L={panel:[0,0,0],factory:[60,0,0],cable:[100,1,0],meter:[140,0,0],switch:[180,1,0],manual:[220,1,0],stage:[-60,0,0]};
const ENV={panel:{bg:'#141c2b',fog:[5,11],key:[1.6,3,2.6],tg:[0,.9,0],sh:1.6,far:8},
 factory:{bg:'#1a2230',fog:[30,70],key:[3,9,7],tg:[0,1,-.5],sh:7.5,far:25},
 cable:{bg:'#0f141d',fog:[1.2,3],key:[.25,.6,.5],tg:[0,0,0],sh:.55,far:2},
 meter:{bg:'#111824',fog:[2.5,6],key:[.5,1.3,1.1],tg:[0,.25,0],sh:.75,far:4},
 switch:{bg:'#111824',fog:[1.5,4],key:[.2,.5,.45],tg:[0,0,0],sh:.3,far:2},
 manual:{bg:'#111824',fog:[2,5],key:[.3,.9,.6],tg:[0,0,0],sh:.45,far:3},
 stage:{bg:'#090c12',fog:[4,9],key:[.8,3,2.4],tg:[0,.4,0],sh:1.4,far:7}};
let I,S,G={},LOC='panel',X={};
const val=(tl,t,d)=>{let v=d;(tl||[]).forEach(([a,x])=>{if(t>=a)v=x});return v};
const ramp=(tl,t)=>{if(!tl||!tl.length)return 0;let i=0;while(i<tl.length-1&&tl[i+1][0]<=t)i++;const a=tl[i],b=tl[i+1];if(t<=a[0]||!b)return t<a[0]?tl[0][1]:a[1];return a[1]+(b[1]-a[1])*ease((t-a[0])/(b[0]-a[0]))};
const by=(root,n)=>root.getObjectByName(n);
function wp(o){const v=new T.Vector3();o.getWorldPosition(v);return v}
function grab(k){const g=EP28G['m31_'+k];if(!g)throw new Error('missing GLB '+k);const o=g.clone(true);o.traverse(q=>{if(q.isMesh){q.castShadow=q.receiveShadow=true;if(q.material&&!Array.isArray(q.material))q.material=q.material.clone()}});return o}
function grp(k){const g=new T.Group();g.position.set(...L[k]);g.visible=false;S.add(g);G[k]=g;return g}
function canv(w,h,flip){const c=document.createElement('canvas');c.width=w;c.height=h;const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.flipY=!!flip;t.anisotropy=8;return{c,x:c.getContext('2d'),t,last:null}}
function glowTex(){const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');const g=x.createRadialGradient(64,64,2,64,64,62);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.35,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);return new T.CanvasTexture(c)}
let GT;function glow(parent,col,size){const s=new T.Sprite(new T.SpriteMaterial({map:GT,transparent:true,depthWrite:false,blending:T.AdditiveBlending,color:col}));s.scale.setScalar(size);s.visible=false;parent.add(s);return s}
function pool(n,w){const a=[];for(let i=0;i<n;i++){const s=I.textSprite(w||256,96);s.visible=false;a.push(s)}return a}
function tag(pl,i,p,txt,col,bg,mul){if(i>=pl.length)return i;I.placeTag(pl[i],p,I.cam.position.distanceTo(p),txt,col,bg,mul?null:'tag');if(mul&&pl[i].visible){pl[i].scale.multiplyScalar(mul);const q=pl[i];q.position.copy(I.fitScreen(q.position,q.scale.x*.97,q.scale.y*.9,false,'tag:'+txt))}pl[i].material.opacity=1;return i+1}
function hideFrom(pl,i){for(;i<pl.length;i++)pl[i].visible=false}
function emis(mats,col,k){mats.forEach(m=>{if(!m.emissive)return;m.emissive.set(col);m.emissiveIntensity=k})}
function matsOf(o){const m=[];o.traverse(q=>{if(q.isMesh&&q.material&&!Array.isArray(q.material))m.push(q.material)});return m}
/* ---------------- displays ---------------- */
function tcDraw(x,w,h,v){x.fillStyle='#07090c';x.fillRect(0,0,w,h);x.textBaseline='middle';
 const row=(lab,val,col,y)=>{x.fillStyle='#9aa4b1';x.font=`bold ${h*.13}px Arial`;x.textAlign='left';x.fillText(lab,w*.06,y);x.fillStyle=col;x.shadowColor=col;x.shadowBlur=h*.05;x.font=`bold ${h*.36}px "Courier New",monospace`;x.textAlign='right';x.fillText(String(val),w*.95,y+h*.02);x.shadowBlur=0};
 row('PV',v&&v.pv!=null?v.pv:85,'#ff3b30',h*.28);row('SV',v&&v.sv!=null?v.sv:90,'#3bff6a',h*.72)}
/* ---------------- FACTORY ---------------- */
function buildFactory(){const g=grp('factory');const f=grab('v4_factory_line');g.add(f);X.f={root:f};
 f.traverse(o=>{if(/^HMI[ _](header|row|status)/i.test(o.name))o.visible=false});
 S.updateMatrixWorld(true);
 I.setupDisplay('ftc',by(f,'tc_display'),420,300,tcDraw);I.setupDisplay('fhmi',by(f,'hmi_screen'),640,360,I.hmiDraw);
 const Y=2.43,TZ=-.85;
 // 4-20 mA pair: TC box -> tray -> main panel
 const r=[V(-4.64,1.45,.64),V(-4.64,1.9,.64),V(-4.64,2.36,.6),V(-4.64,Y,.45),V(-4.64,Y,TZ+.1),V(-4.5,Y,TZ),V(4.8,Y,TZ),V(4.97,Y,TZ-.15),V(4.97,Y,-2.25),V(4.97,Y-.05,-2.405),V(4.97,2.03,-2.405)];
 const mk=(pts,col,rad)=>{const c=new T.CatmullRomCurve3(pts,false,'centripetal',.2);const m=new T.MeshStandardMaterial({color:col,roughness:.45});const me=new T.Mesh(new T.TubeGeometry(c,Math.max(80,pts.length*30),rad||.009,8),m);me.castShadow=true;g.add(me);return{c,m,me}};
 X.f.ai=mk(r,'#2f6fc0',.014);X.f.pulse=[0,1,2,3,4].map(()=>glow(g,'#60a5fa',.5));
 // 18 field devices (10 VFD, 5 TC, 3 meters) on machine fronts, each with its own cable to the panel (the mess)
 const kinds=[];for(let i=0;i<18;i++)kinds.push(i%6==1||i%6==4?'tc':(i==2||i==9||i==15?'meter':'vfd'));let nt=0;kinds.forEach((k,i)=>{if(k=='tc')nt++});
 X.f.dev=[];X.f.mess=[];X.f.bus=null;const cols=['#c0262a','#1d3f8a','#1a1a1a','#e2b714','#7a3b14','#2f6fc0','#9ca3af','#15803d'];
 const xs=[];for(let i=0;i<18;i++)xs.push(-5.45+i*.6);
 xs.forEach((x,i)=>{const d=new T.Group();const z=.59,y=.72;d.position.set(x,y,z);g.add(d);
  const box=new T.Mesh(new T.BoxGeometry(.2,.26,.1),I.SM('#c9ced4',.1,.55));box.castShadow=true;d.add(box);
  const k=kinds[i];const m=grab(k=='vfd'?'vfd-small':k=='tc'?'temp-controller':'energy-meter');const b=new T.Box3().setFromObject(m);const sz=b.getSize(new T.Vector3());const sc=Math.min(.16/sz.x,.2/sz.y)*1.0;m.scale.setScalar(sc);
  const b2=new T.Box3().setFromObject(m);m.position.set(-(b2.min.x+b2.max.x)/2,-(b2.min.y+b2.max.y)/2,.05-b2.min.z);d.add(m);d.visible=false;
  const gl=glow(d,'#22c55e',.45);gl.position.set(0,0,.12);X.f.dev.push({d,gl,kind:k,x});
  const yy=Y+.005+(i%6)*.012,zz=TZ-.1+i*.011;
  const pts=[V(x,y+.13,z),V(x,y+.6,z+.01),V(x,1.9,z),V(x,yy-.05,z-.05),V(x,yy,z-.3),V(x,yy,zz+.05),V(x+.12,yy,zz),V(4.75,yy,zz),V(4.97-.05+i*.006,yy,zz-.2),V(4.97-.05+i*.006,yy,-2.3),V(4.97-.05+i*.006,2.03,-2.405)];
  const t=mk(pts,cols[i%cols.length],.0065);t.me.visible=false;X.f.mess.push(t.me)});
 // Modbus daisy chain: panel -> tray -> down at the line end -> through every device box (right to left)
 {const pts=[V(4.99,2.03,-2.405),V(4.99,Y,-2.3),V(4.99,Y,TZ-.2),V(5.05,Y,TZ+.05),V(5.45,Y,.1),V(5.45,1.5,.62),V(5.4,1.0,.62)];
  for(let i=17;i>=0;i--){const x=xs[i];pts.push(V(x+.08,.89,.62),V(x,.86,.62),V(x-.08,.89,.62));if(i>0)pts.push(V(x-.3,.96,.62))}
  X.f.bus=mk(pts,'#6b4fa3',.008);X.f.bus.me.visible=false;X.f.bus.pulse=[0,1,2,3].map(()=>glow(g,'#c4b5fd',.3))}
 X.f.tags=pool(4,480)}
function frameFactory(t,s){const F=X.f;const fs=val(s.fx,t,{});
 I.updDisplay('ftc',fs.ftc||{pv:85,sv:90});I.updDisplay('fhmi',fs.fhmi||{title:'LINE 1',rows:[['Temperature','-- °C','#94a3b8']]});
 F.ai.me.visible=fs.ai!==0;const pk=fs.aiGlow?(.6+.4*Math.sin(t*6)):0;F.ai.m.emissive.set('#3b82f6');F.ai.m.emissiveIntensity=1.6*pk;
 F.pulse.forEach((p,i)=>{p.visible=!!fs.aiGlow;if(p.visible){const u=((t*.12+i/5)%1);p.position.copy(F.ai.c.getPointAt(u))}});
 const nd=Math.round(ramp(s.fDev,t)*18),nm=Math.round(ramp(s.fMess,t)*18);
 F.dev.forEach((d,i)=>{const on=i<nd||fs.allDev;d.d.visible=on;d.d.scale.setScalar(on?1:0);d.gl.visible=!!fs.devLit&&on;if(d.gl.visible){d.gl.material.color.set(fs.devLit);d.gl.material.opacity=.5+.3*Math.sin(t*6+i)}});
 F.mess.forEach((m,i)=>m.visible=i<nm);
 const bus=fs.bus;F.bus.me.visible=!!bus;const bc=bus==='fail'?'#ef4444':'#a78bfa';F.bus.m.emissive.set(bc);F.bus.m.emissiveIntensity=bus?(bus==='fail'?1.4*(.5+.5*Math.sin(t*9)):1.2):0;
 F.bus.pulse.forEach((p,i)=>{p.visible=bus===1||bus==='on';if(p.visible){const u=((t*.08+i/4)%1);p.position.copy(F.bus.c.getPointAt(u))}});
 let k=0;(fs.tags||[]).forEach(([n,txt,col])=>{const o=by(F.root,n)||F.root;const p=wp(o);p.y+=.25;k=tag(F.tags,k,p,txt,col||'#facc15')});hideFrom(F.tags,k)}
/* ---------------- CABLE ---------------- */
function pathOf(root,n){const e=by(root,n);const ch=[...e.children].sort((a,b)=>a.name<b.name?-1:1);const pts=ch.map(c=>root.worldToLocal(wp(c)));return new T.CatmullRomCurve3(pts.length>3?pts:[V(-.5,.004,.017),V(.5,.004,.017)])}
function buildCable(){const g=grp('cable');const c=grab('v4_cable_cutaway');g.add(c);S.updateMatrixWorld(true);
 const C=X.c={root:c};C.PA=pathOf(c,'a_path_a');C.PB=pathOf(c,'a_path_b');
 C.coreA=matsOf(by(c,'core_a'));C.coreB=matsOf(by(c,'core_b'));C.motor=matsOf(by(c,'motor_cable'));
 C.bits=pool(26);C.tags=pool(8,480);C.glA=[0,1,2,3,4,5].map(()=>glow(g,'#facc15',.012));C.glB=[0,1,2,3,4,5].map(()=>glow(g,'#38bdf8',.012));
 C.spark=[0,1,2].map(()=>glow(g,'#93c5fd',.02));
 // 8 parallel wires (shown before serial)
 C.w8=new T.Group();C.w8.position.set(0,.0035,.017);g.add(C.w8);const wc=['#ef4444','#f97316','#eab308','#22c55e','#06b6d4','#3b82f6','#8b5cf6','#ec4899'];
 C.w8m=[];for(let i=0;i<8;i++){const m=new T.MeshStandardMaterial({color:wc[i],roughness:.5,transparent:true});const w=new T.Mesh(new T.CylinderGeometry(.0011,.0011,.62,10),m);w.rotation.z=Math.PI/2;w.position.set(0,.012+i*.0045,0);C.w8.add(w);C.w8m.push(m)}C.w8.visible=false;
 // byte blocks
 C.bytes=[];for(let i=0;i<16;i++){const ct=canv(256,256,true);const sm=new T.MeshStandardMaterial({color:'#64748b',roughness:.4});const fm=new T.MeshStandardMaterial({map:ct.t,roughness:.4});const m=new T.Mesh(new T.BoxGeometry(.0075,.0075,.0075),[sm,sm,sm,sm,fm,sm]);m.userData.sm=sm;m.userData.fm=fm;m.visible=false;g.add(m);C.bytes.push({m,ct})}}
const BCOL={id:'#2563eb',fc:'#16a34a',ad:'#ea580c',ct:'#9333ea',crc:'#dc2626',n:'#0891b2',d:'#ca8a04'};
function drawByte(b,lab,col){const k=lab+col;if(b.ct.last===k)return;b.ct.last=k;const x=b.ct.x;x.fillStyle=col;x.fillRect(0,0,256,256);x.strokeStyle='#fff';x.lineWidth=14;x.strokeRect(7,7,242,242);x.fillStyle='#fff';x.font='bold 128px Arial';x.textAlign='center';x.textBaseline='middle';x.fillText(lab,128,136,224);b.ct.t.needsUpdate=true;b.m.userData.sm.color.set(col).multiplyScalar(.7)}
function frameCable(t,s){const C=X.c;const cs=val(s.cb,t,{});let k=0;
 // differential signal glow on the pair
 const diff=cs.diff;C.glA.forEach((q,i)=>{q.visible=!!diff;if(diff){const u=((t*.12+i/6)%1)*.6+.2;q.position.copy(C.PA.getPointAt(u)).add(V(0,.0006,.002));q.material.color.set(cs.diffCol||'#facc15');q.scale.setScalar(.009+.003*Math.sin(t*10+i))}});
 C.glB.forEach((q,i)=>{q.visible=!!diff;if(diff){const u=((t*.12+i/6)%1)*.6+.2;q.position.copy(C.PB.getPointAt(u)).add(V(0,.0006,.002));q.scale.setScalar(.009+.003*Math.cos(t*10+i))}});
 emis(C.coreA,'#facc15',diff?.35:0);emis(C.coreB,'#38bdf8',diff?.35:0);
 // noise on the motor cable
 const nz=cs.noise;by(C.root,'motor_cable').visible=!!(nz||cs.motor);emis(C.motor,'#ef4444',nz?(.5+.5*Math.sin(t*23))*.15:0);
 C.spark.forEach((q,i)=>{q.visible=!!nz&&Math.sin(t*31+i*2)>.2;if(q.visible){q.position.set(-.15+i*.12+.03*Math.sin(t*7+i),.006,.002);q.scale.setScalar(.012+.01*Math.abs(Math.sin(t*41+i)))}});
 // 8 parallel wires collapsing into one pair: cs.w8=[tStart,tCollapse]
 if(cs.w8){C.w8.visible=true;const a=Math.min(1,(t-cs.w8[0])/.6),c=ease((t-cs.w8[1])/1.4);C.w8.scale.set(1,Math.max(.01,1-c),1);C.w8m.forEach(m=>m.opacity=a*(1-c*.9));if(c>=1)C.w8.visible=false}else C.w8.visible=false;
 // serial bit train along core A: cs.train=[t0,'bits',speed(m/s),dropEvery,label?]
 if(cs.train){const [a,bits,spd,drop]=cs.train;for(let i=0;i<bits.length;i++){const ts=a+i*(cs.gap||.3);if(t<ts)continue;const X0=cs.x0!=null?cs.x0:-.45,X1=cs.x1!=null?cs.x1:.47;let x=X0+(t-ts)*spd;if(x>X1&&!drop)continue;if(drop&&x>X1+.15)continue;
   let p=C.PA.getPointAt(Math.min(1,Math.max(0,(x+.5)))).clone().add(V(0,.009,.003));if(drop&&i%drop==1&&x>(cs.dx||.05)){const f=(x-(cs.dx||.05))/spd;p.y-=f*f*.35;p.z+=f*.05}
   const red=drop&&i%drop==1&&x>(cs.dx||.05);G.cable.localToWorld(p);k=tag(C.bits,k,p,bits[i],red?'#ef4444':bits[i]=='1'?'#facc15':'#94a3b8',null,1.7)}}
 // byte blocks: cs.bytes={labs:[..],cols:[..],mode:'ride'|'row'|'two',t0,red,redAt,burst}
 const bv=cs.bytes;C.bytes.forEach((b,i)=>{if(!bv||i>=bv.labs.length){b.m.visible=false;return}b.m.visible=true;const isRed=bv.red!=null&&i==bv.red&&t>bv.redAt;drawByte(b,bv.labs[i],isRed?'#ff1f1f':bv.cols[i]);let p;
  if(bv.mode=='ride'){const x=(bv.x0!=null?bv.x0:-.45)+(t-bv.t0-i*.35)*.09;if(t-bv.t0-i*.35<0||x>(bv.x1!=null?bv.x1:.47)){b.m.visible=false;return}p=C.PA.getPointAt(Math.min(1,x+.5)).clone().add(V(0,.009,.004));b.m.rotation.set(0,0,0)}
  else if(bv.mode=='two'){const n=bv.labs.length/2;const grpI=i<n?0:1;const x=(bv.x0!=null?bv.x0:-.45)+(t-bv.t0)*.012-(i%n)*.0095-grpI*(.0095*n+.03);if(x<-.46){b.m.visible=false;return}p=C.PA.getPointAt(Math.max(0,Math.min(1,x+.5))).clone().add(V(0,.009,.004));b.m.rotation.set(0,0,0)}
  else{const n=bv.labs.length;p=V((bv.cx||0)+(i-(n-1)/2)*.0105+(bv.split||[]).filter(q=>i>=q).length*.004,.016,.018);b.m.rotation.set(0,0,0)}
  b.m.position.copy(p);const red=bv.red!=null&&i==bv.red&&t>bv.redAt;b.m.userData.fm.emissive.set(red?'#ff0000':'#000');b.m.userData.fm.emissiveIntensity=red?.9:0;
  if(bv.burst&&t>bv.burst){const q=Math.min(1,(t-bv.burst)/.5);b.m.scale.setScalar(Math.max(.001,1-q));b.m.position.add(V((i-3.5)*.004*q,.008*q,.004*q))}else b.m.scale.setScalar(isRed?1.3:1)});
 // tags: cs.tags=[[x,y,text,col]] in cable-local coords
 const tg=X.c.root.parent;let kt=0;(cs.tags||[]).forEach(([x,y,txt,col])=>{const p=tg.localToWorld(V(x,y,.018));kt=tag(C.tags,kt,p,txt,col||'#facc15',null,1.8)});hideFrom(C.tags,kt);
 hideFrom(C.bits,k)}
/* ---------------- METER INSIDE ---------------- */
function buildMeter(){const g=grp('meter');const m=grab('v4_meter_inside');g.add(m);S.updateMatrixWorld(true);const M=X.m={root:m,dr:[],sh:{}};
 for(let i=1;i<=8;i++){const d=by(m,'drawer_'+i),lab=by(m,'drawer_'+i+'_label');const ct=canv(512,128,false);if(lab)lab.material=new T.MeshBasicMaterial({map:ct.t,toneMapped:false});M.dr.push({d,base:d.position.clone(),ct,ox:0})}
 ['di','coil','ir','hr'].forEach(n=>{const lab=by(m,'shelf_'+n+'_label');const ct=canv(512,128,false);if(lab)lab.material=new T.MeshBasicMaterial({map:ct.t,toneMapped:false});M.sh[n]={ct,o:by(m,'shelf_'+n)}});
 M.sig=[0,1,2,3].map(()=>glow(g,'#38bdf8',.03));M.tags=pool(6,480);M.hl=glow(g,'#facc15',.25);
 const P=n=>{const o=by(m,n);return o?m.worldToLocal(wp(o)):V(0,0,0)};M.path=[P('term_ab').add(V(0,0,.02)),P('xcvr').add(V(0,0,.02)),P('mcu').add(V(0,0,.02))];M.rackX=.086}
function drawRow(ct,r,hl){const key=JSON.stringify(r)+hl;if(ct.last===key)return;ct.last=key;const x=ct.x;x.fillStyle=hl?'#fde68a':'#e5e7eb';x.fillRect(0,0,512,128);x.fillStyle='#0f172a';x.textBaseline='middle';
 if(!r){ct.t.needsUpdate=true;return}x.font='bold 46px Arial';x.textAlign='left';x.fillText(r[0]||'',14,66,160);x.font='38px Arial';x.fillText(r[1]||'',186,66,r[2]?200:310);x.textAlign='right';x.font='bold 44px Arial';x.fillStyle=r[3]||'#1d4ed8';x.fillText(r[2]||'',500,66,108);ct.t.needsUpdate=true}
function frameMeter(t,s){const M=X.m;const ms=val(s.ms,t,{});const dv=ms.dr||{rows:[]};
 M.dr.forEach((d,i)=>{const j=7-i;/* drawer_8 is the top one: row 0 = top */const r=(dv.rows||[])[j];drawRow(d.ct,r,(dv.hl||[]).includes(j));const op=(dv.open||[]).includes(j)?1:0;d.ox+=(op-d.ox)*.18;d.d.position.copy(d.base).add(V(0,0,.12*d.ox))});
 const SH={di:['DISCRETE INPUT','read only'],coil:['COIL','read / write'],ir:['INPUT REGISTER','read only'],hr:['HOLDING REGISTER','read / write']};
 Object.entries(M.sh).forEach(([n,o])=>{const fc=(ms.fc||{})[n]||'';const hl=ms.hlShelf===n;const key=[ms.shelfOn,fc,hl].join('|');if(o.ct.last===key)return;o.ct.last=key;const x=o.ct.x;x.fillStyle=hl?'#fde68a':'#e5e7eb';x.fillRect(0,0,512,128);if(!ms.shelfOn){o.ct.t.needsUpdate=true;return}
  x.fillStyle='#0f172a';x.textAlign='center';x.textBaseline='middle';x.font='bold 44px Arial';x.fillText(SH[n][0],256,40,490);x.font='bold 38px Arial';x.fillStyle=fc?'#b91c1c':'#475569';x.fillText(fc||SH[n][1],256,94,490);o.ct.t.needsUpdate=true});
 // signal path: terminal A/B -> RS-485 chip -> MCU -> drawer
 const sg=ms.sig;M.sig.forEach((q,i)=>{if(!sg){q.visible=false;return}const k=((t-sg[0])*.9-i*.12);if(k<0||k>1.15){q.visible=false;return}q.visible=true;q.material.color.set(sg[2]||'#38bdf8');
  const row=sg[1]||0;const pts=[...M.path,V(M.rackX,.492-row*.061,.08)];const seg=Math.min(pts.length-1.001,k*(pts.length-1));const a=Math.floor(seg),f=seg-a;const p=pts[a].clone().lerp(pts[a+1],f);if(sg[3])p.copy(pts[pts.length-1]).lerp(pts[0],Math.min(1,k));q.position.copy(p);q.scale.setScalar(.035*(1-i*.15))});
 let k=0;(ms.tags||[]).forEach(([p,txt,col])=>{const w=M.root.localToWorld(V(...p));k=tag(M.tags,k,w,txt,col||'#facc15',null,1.8)});hideFrom(M.tags,k);
 M.hl.visible=false}
/* ---------------- SWITCH BOARD ---------------- */
function buildSwitch(){const g=grp('switch');const b=grab('v4_switch_board');g.add(b);const W=X.w={root:b,sw:[],led:[]};
 for(let i=0;i<8;i++){W.sw.push(by(b,'sw_'+i));const l=by(b,'led_'+i);l.material=l.material.clone();W.led.push(l.material)}W.tags=pool(2)}
function frameSwitch(t,s){const W=X.w;const bits=val(s.bits,t,'00000000');/* bits string is MSB first: char 0 = bit 7 */
 for(let i=0;i<8;i++){const on=bits[7-i]=='1';const o=W.sw[i];o.userData.r=(o.userData.r||0)+((on?-.98:0)-(o.userData.r||0))*.35;o.rotation.x=o.userData.r;const m=W.led[i];m.emissive=m.emissive||new T.Color();m.emissive.set(on?'#16a34a':'#000');m.emissiveIntensity=on?1.6:0;m.color.set(on?'#4ade80':'#1f3d2b')}
 let k=0;const v=val(s.swVal,t,null);if(v){const p=W.root.localToWorld(V(0,.04,-.022));k=tag(W.tags,k,p,v,'#facc15',null,2)}hideFrom(W.tags,k)}
/* ---------------- MANUAL ---------------- */
const RM=[['40001','Voltage L-N','V','× 0.1','UINT16'],['40002','Current','A','× 0.1','UINT16'],['40003','Frequency','Hz','× 0.1','UINT16'],['40004','Power factor','—','× 0.01','INT16'],['40101–40102','Total energy','kWh','—','FLOAT32 (hi word 1st)']];
function pageL(x,w,h,v){x.fillStyle='#fbfbf8';x.fillRect(0,0,w,h);x.fillStyle='#111827';x.font='bold 52px Arial';x.textAlign='left';x.textBaseline='alphabetic';x.fillText('6  Communication',70,120);x.fillStyle='#6b7280';x.font='30px Arial';x.fillText('Energy meter EM-3  ·  Modbus RTU over RS-485',70,170);
 const rows=[['Interface','RS-485, 2-wire (A, B, SG)'],['Protocol','Modbus RTU'],['Slave ID','1 … 247 (default 1)'],['Baud rate','4800 / 9600 / 19200 bps'],['Format','8 data bits, Even parity, 1 stop (8E1)'],['Termination','120 Ω at both bus ends']];
 rows.forEach((r,i)=>{const y=250+i*96;const hl=(v&&v.hlL||[]).includes(i);x.fillStyle=hl?'#fde68a':(i%2?'#f3f4f6':'#ffffff');x.fillRect(60,y-60,w-120,92);x.fillStyle='#111827';x.font='bold 36px Arial';x.fillText(r[0],80,y);x.font='34px Arial';x.fillText(r[1],390,y)});
 x.strokeStyle='#d1d5db';x.lineWidth=3;x.strokeRect(60,190,w-120,rows.length*96);x.fillStyle='#9ca3af';x.font='26px Arial';x.fillText('— 41 —',w/2-40,h-60)}
function pageR(x,w,h,v){x.fillStyle='#fbfbf8';x.fillRect(0,0,w,h);x.fillStyle='#111827';x.font='bold 52px Arial';x.textAlign='left';x.fillText('7  Modbus register map',70,120);x.fillStyle='#6b7280';x.font='30px Arial';x.fillText('Holding registers · read with FC 03',70,170);
 const cx=[80,330,640,740,860];x.fillStyle='#1f2937';x.fillRect(60,200,w-120,70);x.fillStyle='#fff';x.font='bold 30px Arial';['Address','Parameter','Unit','Scale','Type'].forEach((c,i)=>x.fillText(c,cx[i],246));
 const rows=(v&&v.rows)||RM;rows.forEach((r,i)=>{const y=330+i*92;const hl=(v&&v.hlR||[]).includes(i);x.fillStyle=hl?'#fde68a':(i%2?'#f3f4f6':'#ffffff');x.fillRect(60,y-58,w-120,88);x.fillStyle='#111827';x.font='bold 30px Arial';x.fillText(r[0],cx[0],y);x.font='30px Arial';x.fillText(r[1],cx[1],y);x.fillText(r[2],cx[2],y);x.fillText(r[3],cx[3],y);x.font='26px Arial';x.fillText(r[4],cx[4],y)});
 x.strokeStyle='#d1d5db';x.lineWidth=3;x.strokeRect(60,200,w-120,70+rows.length*92);x.fillStyle='#9ca3af';x.font='26px Arial';x.fillText('— 42 —',w/2-40,h-60)}
function buildManual(){const g=grp('manual');const b=grab('v4_manual_open');g.add(b);X.n={root:b};
 I.setupDisplay('pageL',by(b,'page_left'),1024,1448,pageL);I.setupDisplay('pageR',by(b,'page_right'),1024,1448,pageR);
 ['pageL','pageR'].forEach(k=>{const d=I.DISP[k];if(d){d.ct.t.anisotropy=8}})}
function frameManual(t,s){const ns=val(s.mn,t,{});I.updDisplay('pageL',{hlL:ns.hlL||[]});I.updDisplay('pageR',{hlR:ns.hlR||[],rows:ns.rows})}
/* ---------------- STAGE ---------------- */
function plate(txt,w,h,col,fg){const ct=canv(1024,Math.round(1024*h/w),true);const x=ct.x;x.fillStyle=col||'#1e293b';x.fillRect(0,0,ct.c.width,ct.c.height);x.fillStyle=fg||'#fff';x.font=`bold ${Math.round(ct.c.height*.55)}px Arial`;x.textAlign='center';x.textBaseline='middle';x.fillText(txt,512,ct.c.height*.54);ct.t.needsUpdate=true;
 const side=new T.MeshStandardMaterial({color:col||'#1e293b',roughness:.4,metalness:.3});const m=new T.Mesh(new T.BoxGeometry(w,h,.012),[side,side,side,side,new T.MeshStandardMaterial({map:ct.t,roughness:.35,emissive:'#ffffff',emissiveMap:ct.t,emissiveIntensity:.35}),side]);m.castShadow=true;return m}
function buildStage(){const g=grp('stage');const Z=X.z={dev:{},pl:{},glow:{}};
 const fl=new T.Mesh(new T.CircleGeometry(2.2,64),new T.MeshStandardMaterial({color:'#1b2230',roughness:.35,metalness:.4}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;g.add(fl);
 const ring=new T.Mesh(new T.RingGeometry(1.0,1.03,96),new T.MeshBasicMaterial({color:'#334155'}));ring.rotation.x=-Math.PI/2;ring.position.y=.002;g.add(ring);
 const back=new T.Mesh(new T.PlaneGeometry(8,4),new T.MeshStandardMaterial({color:'#0e1420',roughness:.9}));back.position.set(0,2,-1.6);g.add(back);
 [['plc','plc31',-.6],['meter','energy-meter',-.2],['vfd','vfd-small',.2],['tc','temp-controller',.6]].forEach(([n,k,x])=>{const ped=new T.Mesh(new T.CylinderGeometry(.13,.15,.32,40),new T.MeshStandardMaterial({color:'#263043',roughness:.4,metalness:.5}));ped.position.set(x,.16,0);ped.castShadow=ped.receiveShadow=true;g.add(ped);
  const o=grab(k);const b=new T.Box3().setFromObject(o);const sz=b.getSize(new T.Vector3());const sc=.26/Math.max(sz.x,sz.y);o.scale.setScalar(sc);const b2=new T.Box3().setFromObject(o);o.position.set(x-(b2.min.x+b2.max.x)/2,.32-b2.min.y,-(b2.min.z+b2.max.z)/2);g.add(o);Z.dev[n]=o;
  const gl=glow(g,'#22c55e',.55);gl.position.set(x,.45,.05);Z.glow[n]=gl});
 // ID plates above slaves
 ['meter','vfd','tc'].forEach((n,i)=>{const p=plate('ID '+(i+1),.2,.07,'#facc15','#111827');p.visible=false;g.add(p);Z.pl['id_'+n]=p});
 // protocol plates
 [['Profinet','#0f766e'],['Profibus','#7c3aed'],['EtherNet/IP','#1d4ed8'],['CC-Link','#b45309'],['MODBUS','#ca8a04'],['RTU','#16a34a'],['ASCII','#475569'],['TCP','#2563eb']].forEach(([n,c])=>{const big=n=='MODBUS';const p=plate(n,big?.62:.34,big?.15:.09,c);p.visible=false;g.add(p);Z.pl[n]=p});
 Z.tags=pool(6,480)}
function frameStage(t,s){const Z=X.z;const ss=val(s.ss,t,{});
 Object.entries(Z.glow).forEach(([n,g])=>{const c=(ss.lit||{})[n];g.visible=!!c;if(c){g.material.color.set(c);g.material.opacity=.55+.25*Math.sin(t*7);g.scale.setScalar(.55)}});
 Object.entries(Z.dev).forEach(([n,o])=>{const d=(ss.dim||[]).includes(n);o.traverse(q=>{if(q.isMesh&&q.material.color){q.material.userData.c0=q.material.userData.c0||q.material.color.clone();q.material.color.copy(q.material.userData.c0).multiplyScalar(d?.35:1)}})});
 // plates: ss.pl={name:[x,y,z,tIn]} fly in from the right
 Object.entries(Z.pl).forEach(([n,p])=>{const v=(ss.pl||{})[n];if(!v){p.visible=false;return}p.visible=true;const k=ease((t-v[3])/.7);if(v[5]==='drop'){p.position.set(v[0],v[1]+(1-k)*.6,v[2]);p.rotation.y=0}else{p.position.set(v[0]+(1-k)*2.2,v[1]+(1-k)*.3,v[2]);p.rotation.y=(1-k)*-.8}const hl=(ss.hlp||[]).includes(n);p.scale.setScalar(hl?1.12+.04*Math.sin(t*6):1);
  if(v[4]){p.position.x=v[0]-(t-v[3])*v[4]}});
 let k=0;(ss.tags||[]).forEach(([n,txt,col])=>{const o=Z.dev[n];const b=new T.Box3().setFromObject(o);const p=V((b.min.x+b.max.x)/2,b.max.y+.06,(b.min.z+b.max.z)/2);k=tag(Z.tags,k,p,txt,col||'#facc15')});hideFrom(Z.tags,k)}
/* ---------------- HUD captions ---------------- */
let HS,HC,HP=[];
function buildHud(){HS=new T.Scene();const W=1920,H=1080;HC=new T.OrthographicCamera(-W/2,W/2,H/2,-H/2,-10,10);
 for(let i=0;i<4;i++){const ct=canv(1800,150,false);ct.t.flipY=true;const m=new T.Mesh(new T.PlaneGeometry(1800,150),new T.MeshBasicMaterial({map:ct.t,transparent:true,depthTest:false,toneMapped:false}));m.visible=false;HS.add(m);HP.push({m,ct,w:0})}}
function drawCap(h,txt,col){const k=txt+col;if(h.ct.last===k)return;h.ct.last=k;const x=h.ct.x;x.clearRect(0,0,1800,150);x.font='bold 64px Arial';const tw=Math.min(1700,x.measureText(txt).width);const w=tw+90,x0=(1800-w)/2;h.w=w;
 x.fillStyle='rgba(8,12,20,.84)';x.beginPath();x.roundRect(x0,18,w,114,22);x.fill();x.fillStyle=col||'#facc15';x.beginPath();x.roundRect(x0,18,14,114,[22,0,0,22]);x.fill();x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';x.fillText(txt,900+7,78,1700);h.ct.t.needsUpdate=true}
/* ---------------- init / frame ---------------- */
let built=false;
window.LOC31={L,init(){I=window.R31I;S=I.S;GT=glowTex();buildFactory();buildCable();buildMeter();buildSwitch();buildManual();buildStage();buildHud();built=true},
 off(k,p){const o=L[k];return [p[0]+o[0],p[1]+o[1],p[2]+o[2]]},
 frame(t,s,st){if(!built)return;const cam=I.cam;let best='panel',bd=1e9;Object.entries(L).forEach(([k,o])=>{const d=Math.abs(cam.position.x-o[0]);if(d<bd){bd=d;best=k}});LOC=best;
  Object.entries(G).forEach(([k,g])=>g.visible=k===LOC);const e=ENV[LOC],o=L[LOC];S.background.set(e.bg);S.fog.color.set(e.bg);S.fog.near=e.fog[0];S.fog.far=e.fog[1];
  const K=I.KEY;K.position.set(o[0]+e.key[0],o[1]+e.key[1],o[2]+e.key[2]);K.target.position.set(o[0]+e.tg[0],o[1]+e.tg[1],o[2]+e.tg[2]);const sc=K.shadow.camera;sc.left=sc.bottom=-e.sh;sc.right=sc.top=e.sh;sc.near=Math.max(.02,e.far*.02);sc.far=e.far+5;sc.updateProjectionMatrix();K.target.updateMatrixWorld();
  if(LOC==='factory')frameFactory(t,s);else if(LOC==='cable')frameCable(t,s);else if(LOC==='meter')frameMeter(t,s);else if(LOC==='switch')frameSwitch(t,s);else if(LOC==='manual')frameManual(t,s);else if(LOC==='stage')frameStage(t,s)},
 hud(R,t,s){const act=(s.cap||[]).filter(c=>t>=c[0]&&t<=c[1]).sort((a,b)=>a[0]-b[0]);HP.forEach(h=>h.m.visible=false);if(!act.length)return;
  act.slice(0,4).forEach((c,i)=>{const h=HP[i];drawCap(h,c[2],c[3]);const k=Math.min(1,(t-c[0])/.25,(c[1]-t)/.25);h.m.visible=true;h.m.material.opacity=k;const sc=.92+.08*ease(Math.min(1,(t-c[0])/.25));h.m.scale.set(sc,sc,1);h.m.position.set(0,-540+95+(act.length-1-i)*122,0)});
  R.autoClear=false;R.clearDepth();R.render(HS,HC);R.autoClear=true},
 get loc(){return LOC}};
})();
