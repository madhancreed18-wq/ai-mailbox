/* EP28 procedural replacements (sensor, Ethernet switch) + material polish. Units: metres, front +Z, bottom-centre origin. */
(function(){
const cvT=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);if(THREE.SRGBColorSpace)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
const STD=(o)=>new THREE.MeshPhysicalMaterial(Object.assign({roughness:.5,metalness:0,clearcoat:0},o));
function sensor(){const T=THREE,g=new T.Group();g.name='sensor';
 const thr=cvT(64,256,(x,w,h)=>{for(let y=0;y<h;y+=8){const gr=x.createLinearGradient(0,y,0,y+8);gr.addColorStop(0,'#6b7280');gr.addColorStop(.5,'#f8fafc');gr.addColorStop(1,'#4b5563');x.fillStyle=gr;x.fillRect(0,y,w,8)}});thr.wrapS=thr.wrapT=T.RepeatWrapping;thr.repeat.set(6,3);
 const steel=STD({color:'#d4d8dc',metalness:.9,roughness:.28,bumpMap:thr,bumpScale:.002,map:thr});
 const R=.009,L=.068,y0=.0135;const bar=new T.Mesh(new T.CylinderGeometry(R,R,L,48),steel);bar.rotation.x=Math.PI/2;bar.position.set(0,y0,0);g.add(bar);
 const nutM=STD({color:'#c7ccd1',metalness:.95,roughness:.22});[.012,-.006].forEach(z=>{const n=new T.Mesh(new T.CylinderGeometry(.0135,.0135,.004,6),nutM);n.rotation.x=Math.PI/2;n.rotation.y=Math.PI/6;n.position.set(0,y0,z);g.add(n);const w=new T.Mesh(new T.CylinderGeometry(.0125,.0125,.0012,40),nutM);w.rotation.x=Math.PI/2;w.position.set(0,y0,z-.0028);g.add(w)});
 const face=new T.Mesh(new T.CylinderGeometry(R*.93,R*.93,.004,48),STD({color:'#1d4ed8',roughness:.35,clearcoat:.6}));face.rotation.x=Math.PI/2;face.position.set(0,y0,L/2+.002);g.add(face);
 const cap=new T.Mesh(new T.CylinderGeometry(R*.95,R*.8,.012,40),STD({color:'#1f2937',roughness:.45,clearcoat:.4}));cap.rotation.x=Math.PI/2;cap.position.set(0,y0,-L/2-.006);g.add(cap);
 const ledm=new T.MeshStandardMaterial({color:'#7c2d12',emissive:'#000',roughness:.3});const led=new T.Mesh(new T.TorusGeometry(R*.82,.0014,10,40),ledm);led.position.set(0,y0,-L/2-.0125);led.name='led_sensor';const lg=new T.Group();lg.name='led_sensor';lg.add(led);g.add(lg);
 const lab=cvT(256,64,(x,w,h)=>{x.fillStyle='#f1f5f9';x.fillRect(0,0,w,h);x.fillStyle='#0f172a';x.font='bold 30px Arial';x.fillText('PNP  NO',14,30);x.font='20px Arial';x.fillText('Sn 8 mm · 10-30 VDC',14,56)});
 const lp=new T.Mesh(new T.CylinderGeometry(R*1.004,R*1.004,.016,40,1,true,-.7,1.4),STD({map:lab,roughness:.6}));lp.rotation.x=Math.PI/2;lp.rotation.y=0;lp.position.set(0,y0,-.018);g.add(lp);
 const gry=STD({color:'#6b7280',roughness:.55});const sr=new T.Mesh(new T.CylinderGeometry(.0045,.006,.016,24),STD({color:'#111827',roughness:.5}));sr.rotation.x=Math.PI/2;sr.position.set(0,y0,-L/2-.02);g.add(sr);
 const cab=new T.CatmullRomCurve3([new T.Vector3(0,y0,-L/2-.026),new T.Vector3(0,y0-.002,-.075),new T.Vector3(0,.004,-.1),new T.Vector3(0,.003,-.13)]);g.add(new T.Mesh(new T.TubeGeometry(cab,40,.0032,14),gry));
 [['brown','#7c3a12',-.004],['blue','#2563eb',0],['black','#111827',.004]].forEach(([n,c,dx])=>{const cu=new T.CatmullRomCurve3([new T.Vector3(0,.003,-.13),new T.Vector3(dx,.003,-.14),new T.Vector3(dx*1.6,.002,-.158)]);g.add(new T.Mesh(new T.TubeGeometry(cu,16,.0011,10),STD({color:c,roughness:.45})));
  const f=new T.Mesh(new T.CylinderGeometry(.0013,.0016,.006,12),STD({color:'#e5e7eb',metalness:.8,roughness:.3}));f.rotation.x=Math.PI/2;f.position.set(dx*1.6,.002,-.161);g.add(f);const a=new T.Object3D();a.name='anchor_'+n;a.position.set(dx*1.6,.002,-.164);g.add(a)});
 const al=new T.Object3D();al.name='anchor_led';al.position.set(0,y0,-L/2-.012);g.add(al);return g}
function ethSwitch(){const T=THREE,g=new T.Group();g.name='switch';const W=.032,H=.11,D=.085;
 const fin=cvT(128,256,(x,w,h)=>{x.fillStyle='#8a96a3';x.fillRect(0,0,w,h);for(let y=0;y<h;y+=12){x.fillStyle='#5d6873';x.fillRect(0,y,w,4)}});
 const body=new T.Mesh(new T.BoxGeometry(W,H,D),[STD({map:fin,metalness:.7,roughness:.35}),STD({map:fin,metalness:.7,roughness:.35}),STD({color:'#9aa5b1',metalness:.7,roughness:.35}),STD({color:'#9aa5b1',metalness:.7,roughness:.35}),STD({color:'#1f2a36',roughness:.4}),STD({color:'#9aa5b1',metalness:.7,roughness:.35})]);body.position.set(0,H/2,0);g.add(body);
 const fr=cvT(256,880,(x,w,h)=>{x.fillStyle='#243140';x.fillRect(0,0,w,h);x.fillStyle='#e2e8f0';x.font='bold 26px Arial';x.textAlign='center';x.fillText('ETHERNET',w/2,70);x.font='22px Arial';x.fillText('5-PORT  10/100',w/2,104);x.fillText('PWR  24 VDC',w/2,150);for(let i=0;i<5;i++){x.fillText(String(i+1),40,250+i*125)}});
 const fp=new T.Mesh(new T.PlaneGeometry(W*.96,H*.98),STD({map:fr,roughness:.45}));fp.position.set(0,H/2,D/2+.0004);g.add(fp);
 const pwr=new T.Mesh(new T.SphereGeometry(.0013,10,8),new T.MeshStandardMaterial({color:'#22c55e',emissive:'#22c55e',emissiveIntensity:1.5}));pwr.position.set(.009,H*.83,D/2+.001);g.add(pwr);
 const jackM=STD({color:'#0b1220',roughness:.6}),pinM=STD({color:'#d4a514',metalness:.9,roughness:.25});
 for(let i=0;i<5;i++){const y=H*.71-i*H*.142;const j=new T.Mesh(new T.BoxGeometry(.016,.0135,.004),STD({color:'#c0c7cf',metalness:.85,roughness:.3}));j.position.set(.002,y,D/2+.002);g.add(j);const hole=new T.Mesh(new T.BoxGeometry(.012,.01,.003),jackM);hole.position.set(.002,y,D/2+.0035);g.add(hole);
  for(let k=0;k<8;k++){const p=new T.Mesh(new T.BoxGeometry(.0006,.003,.0006),pinM);p.position.set(-.0021+k*.0013,y+.0032,D/2+.0049);g.add(p)}
  const lg=new T.Group();lg.name='led_link_'+(i+1);[[-.0095,'#22c55e'],[.0125,'#f59e0b']].forEach(([dx,c])=>{const l=new T.Mesh(new T.BoxGeometry(.0022,.0016,.001),new T.MeshStandardMaterial({color:'#1f2937',emissive:c,emissiveIntensity:0}));l.position.set(dx,y+.0062,D/2+.0012);lg.add(l)});g.add(lg)}
 const tb=new T.Mesh(new T.BoxGeometry(W*.8,.012,.02),STD({color:'#15803d',roughness:.5}));tb.position.set(0,H+.006,D/2-.012);g.add(tb);[-.007,.007].forEach(dx=>{const sc=new T.Mesh(new T.CylinderGeometry(.0025,.0025,.002,16),STD({color:'#cbd5e1',metalness:.9,roughness:.25}));sc.position.set(dx,H+.0125,D/2-.012);g.add(sc)});
 const din=new T.Mesh(new T.BoxGeometry(W*.9,.035,.008),STD({color:'#475569',metalness:.5}));din.position.set(0,H*.5,-D/2-.004);g.add(din);
 const ap=new T.Object3D();ap.name='anchor_ports';ap.position.set(.002,H*.45,D/2+.006);g.add(ap);const apw=new T.Object3D();apw.name='anchor_power';apw.position.set(0,H+.012,D/2-.004);g.add(apw);return g}
function polish(root){root.traverse(o=>{if(!o.isMesh)return;const ms=Array.isArray(o.material)?o.material:[o.material];ms.forEach(m=>{if(!m||m.userData.pol)return;m.userData.pol=1;const n=m.name||'';
  if(/metal|steel|contact/.test(n)){m.metalness=.85;m.roughness=.28}else if(/white|housing|cover|paint|slate|charcoal/.test(n)){m.metalness=Math.min(m.metalness||0,.1);m.roughness=.48}m.envMapIntensity=1.1})})}
window.EP28PROC={sensor,ethSwitch,polish};
})();
