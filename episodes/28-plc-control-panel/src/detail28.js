// EP28 detailing: face decals, slotted ducts, wire bundles with ferrule sleeves
(function(){
const T=()=>THREE;
function cv(w,h,draw){const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');draw(x,w,h);const t=new THREE.CanvasTexture(c);t.anisotropy=4;if(THREE.SRGBColorSpace)t.colorSpace=THREE.SRGBColorSpace;return t;}
const rr=(x,a,b,w,h,r)=>{x.beginPath();x.roundRect?x.roundRect(a,b,w,h,r):x.rect(a,b,w,h);};
function screw(x,cx,cy,r){x.fillStyle='#9aa0a4';x.beginPath();x.arc(cx,cy,r,0,7);x.fill();x.strokeStyle='#4a5055';x.lineWidth=r*.25;x.beginPath();x.moveTo(cx-r*.6,cy);x.lineTo(cx+r*.6,cy);x.stroke();}
const D={
 mcb(x,w,h){const n=Math.max(1,Math.round(w/h*5.2));const mw=w/n;x.textAlign='center';
  for(let i=0;i<n;i++){const X=i*mw,cx=X+mw/2,inc=(i<2&&n>2);
   x.fillStyle='#f1f1ee';x.fillRect(X+1,0,mw-2,h);x.fillStyle='#d9d9d5';x.fillRect(X+1,0,1.5,h);x.fillRect(X+mw-2.5,0,1.5,h);
   // terminal windows + screws
   for(const ty of[.035,.855]){x.fillStyle='#2b2e31';rr(x,X+mw*.2,h*ty,mw*.6,h*.11,3);x.fill();screw(x,cx,h*(ty+.055),mw*.15);}
   x.fillStyle='#555';x.font=`${mw*.13}px sans-serif`;x.fillText('1',X+mw*.12,h*.19);x.fillText('2',X+mw*.12,h*.84);
   // ON / OFF marks
   x.fillStyle='#222';x.font=`bold ${mw*.12}px sans-serif`;x.fillText('I-ON',cx,h*.2);x.fillText('O-OFF',cx,h*.6);
   // toggle slot (lever is 3D)
   x.fillStyle='#3a3e42';rr(x,X+mw*.3,h*.25,mw*.4,h*.29,4);x.fill();
   // contact indicator: red = ON
   x.fillStyle='#d62b23';x.fillRect(X+mw*.62,h*.62,mw*.18,h*.035);
   // rating + data
   x.fillStyle='#111';x.font=`bold ${mw*.24}px sans-serif`;x.fillText(inc?'C32':'C16',cx,h*.7);
   x.font=`${mw*.1}px sans-serif`;x.fillStyle='#333';x.fillText('230/400V~',cx,h*.745);
   x.strokeStyle='#333';x.lineWidth=1.2;x.strokeRect(X+mw*.28,h*.765,mw*.44,h*.04);x.font=`bold ${mw*.11}px sans-serif`;x.fillText('6000',cx,h*.797);
   x.font=`${mw*.08}px sans-serif`;x.fillText('IEC 60898-1',cx,h*.835);
   // circuit symbol
   x.strokeStyle='#444';x.lineWidth=1.4;x.beginPath();x.moveTo(X+mw*.82,h*.25);x.lineTo(X+mw*.82,h*.33);x.lineTo(X+mw*.9,h*.38);x.moveTo(X+mw*.82,h*.4);x.lineTo(X+mw*.82,h*.48);x.stroke();
   // label clip strip
   x.fillStyle='#e4e8ec';x.fillRect(X+mw*.1,h*.875-h*.02,0,0);}
  // 2P tie bar marker between first two modules
  if(n>2){x.fillStyle='#2b2e31';x.fillRect(mw*.5,h*.36,mw,h*.03);}},
 spd(x,w,h){const n=Math.max(1,Math.round(w/h*5.2));const mw=w/n;for(let i=0;i<n;i++){const X=i*mw;x.fillStyle='#ededeb';x.fillRect(X+1,0,mw-2,h);screw(x,X+mw/2,h*.12,mw*.18);screw(x,X+mw/2,h*.88,mw*.18);x.fillStyle='#e3e3df';x.fillRect(X+mw*.12,h*.28,mw*.76,h*.44);x.fillStyle='#3fae49';x.fillRect(X+mw*.3,h*.42,mw*.4,h*.1);x.fillStyle='#555';x.font=`${mw*.16}px sans-serif`;x.textAlign='center';x.fillText('SPD',X+mw/2,h*.66);}},
 isolator(x,w,h){x.fillStyle='#4a5157';x.fillRect(0,0,w,h);for(let i=0;i<3;i++){screw(x,w*(.25+.25*i),h*.1,w*.05);screw(x,w*(.25+.25*i),h*.9,w*.05);}
  const r=Math.min(w,h)*.36;x.fillStyle='#f2c200';x.beginPath();x.arc(w/2,h/2,r,0,7);x.fill();x.strokeStyle='#b08e00';x.lineWidth=3;x.stroke();
  x.fillStyle='#111';x.font=`bold ${r*.28}px sans-serif`;x.textAlign='center';x.textBaseline='middle';
  x.fillText('0',w/2-r*.72,h/2-r*.12);x.fillText('I',w/2,h/2-r*.74);x.font=`bold ${r*.17}px sans-serif`;x.fillText('OFF',w/2-r*.66,h/2+r*.2);x.fillText('ON',w/2+r*.4,h/2-r*.62);x.textBaseline='alphabetic';},
 transformer(x,w,h){x.clearRect(0,0,w,h);
  x.fillStyle='#3d4247';x.fillRect(w*.05,h*.22,w*.9,h*.7);x.strokeStyle='#2b2f33';x.lineWidth=1;for(let y=h*.24;y<h*.9;y+=4){x.beginPath();x.moveTo(w*.05,y);x.lineTo(w*.95,y);x.stroke();}
  const g=x.createLinearGradient(w*.25,0,w*.75,0);g.addColorStop(0,'#b5651d');g.addColorStop(.5,'#e8a54b');g.addColorStop(1,'#b5651d');x.fillStyle=g;rr(x,w*.24,h*.3,w*.52,h*.54,8);x.fill();
  x.fillStyle='#efe9d5';rr(x,w*.3,h*.46,w*.4,h*.2,3);x.fill();x.fillStyle='#222';x.font=`bold ${w*.065}px sans-serif`;x.textAlign='center';x.fillText('230V / 24V',w/2,h*.55);x.font=`${w*.05}px sans-serif`;x.fillText('100 VA  50Hz',w/2,h*.62);
  x.fillStyle='#2b2e31';x.fillRect(w*.05,0,w*.9,h*.2);const lab=['0','230','','0','24'];for(let i=0;i<5;i++){if(!lab[i])continue;const X=w*(.15+.175*i);screw(x,X,h*.11,w*.045);x.fillStyle='#ddd';x.font=`${w*.045}px sans-serif`;x.fillText(lab[i],X,h*.19);}
  x.fillStyle='#ddd';x.font=`bold ${w*.045}px sans-serif`;x.fillText('PRI',w*.27,h*.045);x.fillText('SEC',w*.78,h*.045);},
 smps(x,w,h){x.fillStyle='#c8ccce';x.fillRect(0,0,w,h);x.fillStyle='#2f9a4a';x.fillRect(0,0,w,h*.1);x.fillRect(0,h*.9,w,h*.1);for(let i=0;i<4;i++){screw(x,w*(.15+.23*i),h*.05,w*.06);screw(x,w*(.15+.23*i),h*.95,w*.06);}x.fillStyle='#9aa0a4';for(let y=h*.42;y<h*.82;y+=h*.035)x.fillRect(w*.15,y,w*.7,h*.015);x.fillStyle='#3bd85a';x.beginPath();x.arc(w*.3,h*.2,w*.05,0,7);x.fill();x.fillStyle='#333';x.font=`${w*.09}px sans-serif`;x.fillText('DC OK',w*.4,h*.22);x.fillStyle='#777';x.beginPath();x.arc(w*.7,h*.3,w*.06,0,7);x.fill();x.font=`bold ${w*.12}px sans-serif`;x.fillStyle='#222';x.fillText('24V',w*.15,h*.36);},
 relay(x,w,h){x.fillStyle='#1e7a3a';x.fillRect(0,0,w,h);x.fillStyle='#16582a';x.fillRect(0,0,w,h*.16);x.fillRect(0,h*.84,w,h*.16);const n=8,rw=w/n;for(let i=0;i<n;i++){const X=i*rw;screw(x,X+rw/2,h*.08,rw*.16);screw(x,X+rw/2,h*.92,rw*.16);x.fillStyle='#111';rr(x,X+rw*.15,h*.22,rw*.7,h*.48,3);x.fill();x.fillStyle='rgba(220,230,240,.35)';rr(x,X+rw*.2,h*.25,rw*.6,h*.42,3);x.fill();x.fillStyle='#e6e6e6';x.fillRect(X+rw*.3,h*.3,rw*.4,h*.06);x.fillStyle='#4f4';x.beginPath();x.arc(X+rw/2,h*.77,rw*.07,0,7);x.fill();}},
 switchx(x,w,h){x.clearRect(0,0,w,h);x.fillStyle='#4f5a61';x.fillRect(0,0,w,h*.22);x.fillStyle='#ddd';x.font=`bold ${w*.08}px sans-serif`;x.textAlign='center';x.fillText('5-PORT ETHERNET',w/2,h*.09);x.font=`${w*.065}px sans-serif`;x.fillText('24VDC   PWR',w/2,h*.18);x.fillStyle='#4f4';x.beginPath();x.arc(w*.83,h*.16,w*.03,0,7);x.fill();
  x.fillStyle='#4f5a61';x.fillRect(0,h*.8,w,h*.2);x.fillStyle='#ddd';x.fillText('V+  V-  PE',w/2,h*.93);},
 plcx(x,w,h){x.clearRect(0,0,w,h);x.fillStyle='#d9dad6';x.fillRect(0,h*.2,w,h*.12);x.fillStyle='#333';x.font=`bold ${w*.11}px sans-serif`;x.textAlign='center';x.fillText('DVP14SS2',w/2,h*.29);
  x.fillStyle='#d9dad6';x.fillRect(0,h*.68,w,h*.12);x.fillStyle='#2b2e31';rr(x,w*.15,h*.69,w*.3,h*.08,3);x.fill();x.fillStyle='#ccc';x.font=`${w*.07}px sans-serif`;x.fillText('COM',w*.3,h*.75);
  x.fillStyle='#555';rr(x,w*.58,h*.7,w*.26,h*.06,3);x.fill();x.fillStyle='#ddd';rr(x,w*.6,h*.705,w*.1,h*.05,2);x.fill();x.fillStyle='#333';x.font=`${w*.055}px sans-serif`;x.fillText('RUN  STOP',w*.71,h*.8);},
 ssr(x,w,h){x.fillStyle='#202326';x.fillRect(0,0,w,h);x.fillStyle='#ddd';x.font=`bold ${w*.11}px sans-serif`;x.textAlign='center';x.fillText('SSR-25 DA',w/2,h*.5);x.font=`${w*.07}px sans-serif`;x.fillText('INPUT 3-32VDC',w/2,h*.62);x.fillText('LOAD 24-380VAC',w/2,h*.71);[[.25,.18],[.75,.18],[.25,.86],[.75,.86]].forEach(([a,b])=>screw(x,w*a,h*b,w*.08));x.fillStyle='#e33';x.beginPath();x.arc(w*.5,h*.33,w*.03,0,7);x.fill();},
 contactor(x,w,h){x.fillStyle='#e9e9e6';x.fillRect(0,0,w,h);for(let i=0;i<3;i++){screw(x,w*(.25+.25*i),h*.08,w*.06);screw(x,w*(.25+.25*i),h*.92,w*.06);}x.fillStyle='#d8d8d4';x.fillRect(w*.12,h*.2,w*.76,h*.18);x.fillStyle='#333';x.font=`${w*.07}px sans-serif`;x.textAlign='center';x.fillText('13 NO   21 NC',w/2,h*.31);x.fillStyle='#bfc3c6';rr(x,w*.35,h*.45,w*.3,h*.15,4);x.fill();x.fillStyle='#2d6b2f';x.fillRect(w*.42,h*.49,w*.16,h*.07);x.fillStyle='#333';x.font=`bold ${w*.08}px sans-serif`;x.fillText('A1',w*.18,h*.55);x.fillText('A2',w*.82,h*.55);x.font=`${w*.07}px sans-serif`;x.fillText('1/L1 3/L2 5/L3',w/2,h*.75);},
 overload(x,w,h){x.fillStyle='#e2e2de';x.fillRect(0,0,w,h);x.fillStyle='#fff';x.beginPath();x.arc(w*.35,h*.5,h*.3,0,7);x.fill();x.strokeStyle='#333';x.lineWidth=2;x.stroke();x.beginPath();x.moveTo(w*.35,h*.5);x.lineTo(w*.35+h*.22,h*.4);x.stroke();x.fillStyle='#1b5fb0';x.beginPath();x.arc(w*.7,h*.5,h*.15,0,7);x.fill();x.fillStyle='#c22';x.beginPath();x.arc(w*.88,h*.5,h*.1,0,7);x.fill();},
 mpcb(x,w,h){x.fillStyle='#e4e4e0';x.fillRect(0,0,w,h);for(let i=0;i<3;i++){screw(x,w*(.25+.25*i),h*.07,w*.06);screw(x,w*(.25+.25*i),h*.93,w*.06);}
  x.fillStyle='#333';x.font=`${w*.06}px sans-serif`;x.textAlign='center';x.fillText('1/L1  3/L2  5/L3',w/2,h*.17);x.fillText('2/T1  4/T2  6/T3',w/2,h*.87);
  x.fillStyle='#1e1e1e';x.beginPath();x.arc(w*.5,h*.33,w*.15,0,7);x.fill();x.fillStyle='#2e9b45';x.beginPath();x.arc(w*.5,h*.33,w*.12,0,7);x.fill();x.fillStyle='#fff';x.font=`bold ${w*.12}px sans-serif`;x.fillText('I',w*.5,h*.355);
  x.fillStyle='#1e1e1e';x.beginPath();x.arc(w*.5,h*.53,w*.15,0,7);x.fill();x.fillStyle='#c92a22';x.beginPath();x.arc(w*.5,h*.53,w*.12,0,7);x.fill();x.fillStyle='#fff';x.fillText('O',w*.5,h*.555);
  x.fillStyle='#fff';x.beginPath();x.arc(w*.5,h*.72,w*.11,0,7);x.fill();x.strokeStyle='#333';x.lineWidth=1.5;x.stroke();x.beginPath();x.moveTo(w*.5,h*.72);x.lineTo(w*.58,h*.68);x.stroke();
  x.fillStyle='#333';x.font=`${w*.05}px sans-serif`;x.fillText('1.6',w*.33,h*.7);x.fillText('2.5',w*.5,h*.665);x.fillText('4A',w*.67,h*.7);},
 vfd(x,w,h){x.fillStyle='#2a2e31';x.fillRect(0,0,w,h*.2);x.fillRect(0,h*.7,w,h*.3);x.fillStyle='#1e2124';for(let y=h*.06;y<h*.18;y+=h*.025)x.fillRect(w*.15,y,w*.7,h*.012);x.fillStyle='#3a3f43';x.fillRect(w*.1,h*.72,w*.8,h*.22);x.fillStyle='#bbb';x.font=`${w*.05}px sans-serif`;x.textAlign='center';x.fillText('R/L1  S/L2  T/L3     U/T1  V/T2  W/T3',w/2,h*.8);for(let i=0;i<6;i++)screw(x,w*(.18+.128*i),h*.88,w*.035);},
};
function bodyBox(node){let best=null,bv=0;node.traverse(o=>{if(!o.isMesh||/^(wire|cable|led|screen|keypad|knob|decal)/.test(o.name))return;const b=new THREE.Box3().setFromObject(o),q=b.getSize(new THREE.Vector3());const v=q.x*q.y*q.z;if(v>bv){bv=v;best=b}});return best||new THREE.Box3().setFromObject(node);}
function decal(root,node,kind,inset){const b=bodyBox(node),s=b.getSize(new THREE.Vector3());const W=s.x*(1-2*(inset||0)),H=s.y*(1-2*(inset||0));const px=512,ph=Math.max(64,Math.round(px*H/W));
 const tex=cv(px,ph,(x,w,h)=>D[kind](x,w,h));const m=new THREE.Mesh(new THREE.PlaneGeometry(W,H),new THREE.MeshStandardMaterial({map:tex,roughness:.7,metalness:0,transparent:true}));
 m.position.set((b.min.x+b.max.x)/2,(b.min.y+b.max.y)/2,b.max.z+0.0008);m.name='decal_'+kind;root.add(m);root.attach&&0;return m;}
function slotTex(){return cv(256,64,(x,w,h)=>{x.fillStyle='#c4c7c9';x.fillRect(0,0,w,h);x.fillStyle='#55595c';for(let i=0;i<8;i++)x.fillRect(i*32+10,0,12,h*.78);});}
function ducts(root){const covers=[];root.traverse(o=>{if(/^duct_cover/.test(o.name))covers.push(o)});const t=slotTex();t.wrapS=t.wrapT=THREE.RepeatWrapping;
 covers.forEach(c=>{const b=new THREE.Box3().setFromObject(c),s=b.getSize(new THREE.Vector3());const vert=s.y>s.x;const L=vert?s.y:s.x,depth=(b.min.z)-(-0.112);
  for(const side of[-1,1]){const g=new THREE.PlaneGeometry(L,depth);const tt=t.clone();tt.needsUpdate=true;tt.repeat.set(L/0.04,1);const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({map:tt,roughness:.8,side:THREE.DoubleSide}));
   const cx=(b.min.x+b.max.x)/2,cy=(b.min.y+b.max.y)/2,cz=-0.112+depth/2;
   if(vert){m.rotation.set(0,Math.PI/2,0);m.rotation.z=Math.PI/2;m.position.set(side<0?b.min.x:b.max.x,cy,cz);}else{m.rotation.set(Math.PI/2,0,0);m.position.set(cx,side<0?b.min.y:b.max.y,cz);}
   root.add(m);}});}
const COL={brown:0x7a3b14,blue:0x2f6fc0,dblue:0x1d3f8a,red:0xc0262a,black:0x1a1a1a,grey:0x8b9096,gy:0x5aa02c};
function wires(root,specs,ductY){const mats={};const M=c=>mats[c]||(mats[c]=new THREE.MeshStandardMaterial({color:COL[c],roughness:.55}));const sm=new THREE.MeshStandardMaterial({color:0xf2f2ee,roughness:.6});const r=0.0012;
 const G=new THREE.BoxGeometry(1,1,1);
 specs.forEach(([name,cols,pitch])=>{const n=root.getObjectByName(name);if(!n)return;const b=new THREE.Box3().setFromObject(n);const w=b.max.x-b.min.x;const k=Math.max(1,Math.floor((w-0.006)/pitch));
  for(const edge of['top','bot']){const y0=edge=='top'?b.max.y:b.min.y;const dir=edge=='top'?1:-1;let dy=ductY.filter(y=>dir>0?y>y0:y<y0).sort((a,c)=>dir>0?a-c:c-a)[0];if(dy===undefined)continue;
   for(let i=0;i<k;i++){const x=b.min.x+0.003+pitch*(i+.5)+(w-0.006-pitch*k)/2;const c=cols[i%cols.length];const zf=b.max.z-0.006;const len=Math.abs(dy-y0);
    const v=new THREE.Mesh(G,M(c));v.scale.set(r*2,len,r*2);v.position.set(x,(y0+dy)/2,zf);root.add(v);
    const h=new THREE.Mesh(G,M(c));const zd=-0.1;h.scale.set(r*2,r*2,zf-zd);h.position.set(x,dy,(zf+zd)/2);root.add(h);
    const sl=new THREE.Mesh(G,sm);sl.scale.set(r*3.4,0.007,r*3.4);sl.position.set(x,y0+dir*0.008,zf);root.add(sl);}}});}
function rotary(root,node){const b=bodyBox(node);const cx=(b.min.x+b.max.x)/2,cy=(b.min.y+b.max.y)/2,z=b.max.z;const r=Math.min(b.max.x-b.min.x,b.max.y-b.min.y)*.36*.94;
 const red=new THREE.MeshStandardMaterial({color:0xc62820,roughness:.4});const g=new THREE.Group();g.position.set(cx,cy,z);g.name='isolator_handle';
 const hub=new THREE.Mesh(new THREE.CylinderGeometry(r*.42,r*.48,0.008,32),red);hub.rotation.x=Math.PI/2;hub.position.z=0.004;g.add(hub);
 const bar=new THREE.Mesh(new THREE.BoxGeometry(r*.34,r*1.55,0.009),red);bar.position.set(0,r*.18,0.011);g.add(bar);
 const tip=new THREE.Mesh(new THREE.CylinderGeometry(r*.17,r*.17,0.009,24),red);tip.rotation.x=Math.PI/2;tip.position.set(0,r*.95,0.011);g.add(tip);
 g.rotation.z=0; /* ON = pointing to I (up) */ root.add(g);}
function toggles(root,node){const b=bodyBox(node);const w=b.max.x-b.min.x,h=b.max.y-b.min.y,H=h*(1-0.12);const n=Math.max(1,Math.round(w*0.88/(H)*5.2));const mw=w*0.88/n,x0=b.min.x+w*0.06,y0=b.max.y-h*0.06;
 const mat=new THREE.MeshStandardMaterial({color:0x22262a,roughness:.45});const tie=new THREE.MeshStandardMaterial({color:0x22262a,roughness:.45});
 for(let i=0;i<n;i++){const cx=x0+mw*(i+.5),cy=y0-H*.35;const g=new THREE.Mesh(new THREE.BoxGeometry(mw*.34,H*.14,0.007),mat);g.position.set(cx,cy+H*.04,b.max.z+0.0035);g.rotation.x=-0.35;g.name='mcb_lever_'+i;root.add(g);
  const cap=new THREE.Mesh(new THREE.BoxGeometry(mw*.36,H*.04,0.009),mat);cap.position.set(cx,cy+H*.1,b.max.z+0.005);root.add(cap);}
 if(n>2){const t=new THREE.Mesh(new THREE.BoxGeometry(mw*1.1,H*.025,0.004),tie);t.position.set(x0+mw,y0-H*.25,b.max.z+0.008);root.add(t);}}
window.EP28DETAIL=function(root,kind){root.updateMatrixWorld(true);
 if(kind==='panel'){const map={switch:'switchx',plc:'plcx',isolator:'isolator',spd:'spd',mcb:'mcb',transformer:'transformer',smps:'smps',relay:'relay',ssr:'ssr',overload:'overload',mpcb:'mpcb',vfd:'vfd'};
  for(const k in map){const n=root.getObjectByName(k);if(n)decal(root,n,map[k],0.06);}
  // contactor body = overload's sibling 'contactor'
  {const m=root.getObjectByName('mcb');if(m)toggles(root,m);const iso=root.getObjectByName('isolator');if(iso)rotary(root,iso);}
  const c=root.getObjectByName('contactor');if(c)decal(root,c,'contactor',0.05);
  ducts(root);
  wires(root,[['isolator',['brown','blue','brown'],0.018],['spd',['brown','blue'],0.012],['mcb',['brown','blue'],0.0085],['transformer',['grey','grey'],0.012],['switch',['dblue'],0.012],['smps',['red','black','brown','blue'],0.009],['plc',['dblue','dblue','red','black'],0.0055],['relay',['dblue','grey'],0.0075],['ssr',['grey','brown'],0.014],['contactor',['brown','black','grey'],0.012],['mpcb',['brown','black','grey'],0.012],['vfd',['brown','black','grey','grey'],0.01],['tb',['dblue','dblue','red','black','dblue','gy'],0.0065]],[0.07,0.221,0.389,0.549,0.74]);
 } else if(kind==='contactor'){['contactor','overload'].forEach(k=>{const n=root.getObjectByName(k);if(n)decal(root,n,k,0.04)});}
 else if(kind==='plc'){decal(root,root,'plcx',0.04);} else if(kind==='switch'){decal(root,root,'switchx',0.04);} else if(kind!=='relay'&&D[kind]){decal(root,root,kind,0.04);}
};
})();
