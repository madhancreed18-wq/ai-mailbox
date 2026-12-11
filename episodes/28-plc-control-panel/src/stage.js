/*EP28STAGE*/
/* ChatGPT GLBs (bottom-centre origin, front +Z, metres) + Claude cosmetic detail (fix28/detail28). Uniform scale + placement + door/handle/lever/cover animation. */
const EP28SC=2.5,EP28HX=10,EP28BX=6,EP28EX=-6.5;
function ep28node(root,n){let r=null;root.traverse(o=>{if(!r&&o.name===n)r=o});return r}
function ep28box(name){const T=window.THREE,g=window.EP28G&&window.EP28G.panel;if(!g)return{c:[0,1,0],s:[.2,.2,.1]};g.updateMatrixWorld(true);const n=ep28node(g,name);const b=new T.Box3().setFromObject(n||g);const c=b.getCenter(new T.Vector3()).multiplyScalar(EP28SC),s=b.getSize(new T.Vector3()).multiplyScalar(EP28SC);return{c:[c.x,c.y,c.z],s:[s.x,s.y,s.z],zmax:b.max.z*EP28SC}}
function ep28enc(name){const T=window.THREE,g=window.EP28G&&window.EP28G.enclosures;if(!g)return{c:[EP28EX,1,0],s:[1,1,1],zmax:.3};g.updateMatrixWorld(true);const n=ep28node(g,name);const b=new T.Box3().setFromObject(n||g);const c=b.getCenter(new T.Vector3());const sz=b.getSize(new T.Vector3());return{c:[c.x+EP28EX,c.y,c.z],s:[sz.x,sz.y,sz.z],zmax:b.max.z}}
function ep28hsize(key){const T=window.THREE,g=window.EP28G&&window.EP28G[key];if(!g)return[.3,.3,.3];const s=new T.Box3().setFromObject(g).getSize(new T.Vector3());return[s.x,s.y,s.z]}
function g3Stage28(){const B=g3Base('#0f172a'),{T,S,cam,M,box,cyl,label}=B;cam.fov=30;cam.updateProjectionMatrix();B.hemi.intensity=.75;B.key.intensity=1.6;
  const fl=new T.Mesh(new T.PlaneGeometry(60,30),new T.MeshStandardMaterial({color:'#1e293b',roughness:.5,metalness:.2}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;S.add(fl);
  const wall=new T.Mesh(new T.PlaneGeometry(60,12),new T.MeshStandardMaterial({color:'#172033',roughness:.9}));wall.position.set(0,6,-2.5);S.add(wall);
  const spot=new T.SpotLight('#ffffff',22,14,.55,.6,1.2);spot.castShadow=false;S.add(spot,spot.target);const fill=new T.PointLight('#e0f2fe',6,8);S.add(fill);
  /* PANEL */
  const pg=window.EP28G.panel.clone(true);pg.scale.setScalar(EP28SC);S.add(pg);pg.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}});
  const N=n=>ep28node(pg,n);const door=N('door'),iso=N('isolator_handle'),lev=N('mcb_lever_3');const covers=[];pg.traverse(o=>{if(/^duct_cover/.test(o.name)){o.userData.p0=o.position.clone();covers.push(o)}});const lev0=lev?{rx:lev.rotation.x,y:lev.position.y}:null;
  const glowMats={};pg.traverse(o=>{if(o.isMesh){let p=o;while(p&&!/^wire_|^door_earth_strap$/.test(p.name))p=p.parent;if(p){o.material=o.material.clone();(glowMats[p.name]=glowMats[p.name]||[]).push(o.material)}}});
  /* yellow highlight frames */
  const frames={};const frame=(id,obj,pad=.012)=>{obj.updateMatrixWorld(true);const b=new T.Box3().setFromObject(obj),s=b.getSize(new T.Vector3()),c=b.getCenter(new T.Vector3());const g=new T.Group();const th=Math.max(.006,Math.min(s.x,s.y)*.035),mt=new T.MeshBasicMaterial({color:'#facc15',transparent:true});const w=s.x+pad*2,h=s.y+pad*2;
  [[0,h/2,w+th,th],[0,-h/2,w+th,th],[w/2,0,th,h],[-w/2,0,th,h]].forEach(([x,y,a,bb])=>{const m=new T.Mesh(new T.BoxGeometry(a,bb,th),mt);m.position.set(x,y,0);g.add(m)});g.position.set(c.x,c.y,b.max.z+.01);g.visible=false;g.mt=mt;S.add(g);frames[id]=g};
  S.updateMatrixWorld(true);['isolator','spd','mcb','transformer','switch','smps','plc','relay','ssr','contactor','overload','mpcb','vfd','tb','fan','plate'].forEach(n=>{const o=N(n);if(o)frame(n,o)});
  /* airflow arrows */
  const air=new T.Group();S.add(air);const fb=ep28box('panel');const arrows=[];for(let i=0;i<14;i++){const a=new T.Mesh(new T.ConeGeometry(.035,.1,12),new T.MeshBasicMaterial({color:i%2?'#38bdf8':'#f87171',transparent:true,opacity:.9}));a.userData.i=i;air.add(a);arrows.push(a)}air.visible=false;
  /* ENCLOSURES */
  const eg=window.EP28G.enclosures.clone(true);eg.position.x=EP28EX;S.add(eg);eg.traverse(o=>{if(o.isMesh)o.castShadow=true});S.updateMatrixWorld(true);['wall_single','floor_double','ss_single'].forEach(n=>{const o=ep28node(eg,n);if(o)frame(n,o,.03)});

  /* WIRING BENCH x 13..20 – real devices + 3D wires with moving current */
  const TY=.8;box(9.4,.06,1.4,M('#3f4b5b',{r:.45,m:.3}),16.4,TY-.03,0);[-1,1].forEach(sx=>[-1,1].forEach(sz=>box(.07,TY-.06,.07,M('#1f2937',{m:.6,r:.3}),16.4+sx*4.6,(TY-.06)/2,sz*.62)));
  const BD={};const bdev=(id,key,x,sc,o={})=>{const src=window.EP28G[key];if(!src)return null;const g=src.clone(true);g.scale.setScalar(sc);const w=new T.Group();w.add(g);w.position.set(x,TY+(o.y||0),o.z||0);if(o.ry)w.rotation.y=o.ry;if(o.rx)g.rotation.x=o.rx;S.add(w);w.updateMatrixWorld(true);w.g=g;BD[id]=w;
    const leds={};g.traverse(n=>{if(/^led_/.test(n.name)&&!leds[n.name]){const ms=[];n.traverse(m=>{if(m.isMesh){m.material=m.material.clone();ms.push(m.material)}});leds[n.name]=ms}});w.leds=leds;w.shaft=ep28node(g,'shaft');return w};
  const ped2=(x,h,z=0,wd=.22)=>box(wd,h,wd,M('#64748b',{r:.5}),x,TY+h/2,z);
  ped2(13.55,.14,.05,.26);ped2(14.3,.1,.05,.24);ped2(16.6,.14,.05,.26);
  bdev('smps','smps',12.8,4.5);bdev('pb','pushbutton',13.55,7,{y:.14,z:.05});bdev('sensor','sensor',14.3,5.5,{y:.1,z:.05});bdev('plc','plc',15.1,5);bdev('relay','relay',15.85,5,{ry:-Math.PI/2});bdev('estop','estop',16.6,5,{y:.14,z:.05});bdev('cont','contactor',17.35,4.5);bdev('motor','motor',18.35,2.6);bdev('switch','switch',19.35,4.5);bdev('vfd','vfd',20.1,3.4);
  
  S.updateMatrixWorld(true);const AP=(id,a)=>{const w=BD[id];const p=new T.Vector3();if(!w)return p;const n=ep28node(w.g,a);(n||w).getWorldPosition(p);return p};
  const WC={red:'#dc2626',blk:'#111827',brn:'#7c3a12',blu:'#2563eb',dbl:'#1e3a8a',gry:'#9ca3af',grn:'#22c55e'};const BW={};
  /* open slotted wire duct above the devices – wires run in it like a real panel */
  const DY=TY+.62,DZ=-.02,DW=.16,DH=.09;{const dm=M('#c4c9ce',{r:.6});box(9.2,.008,DW,dm,16.4,DY-DH/2,DZ);box(9.2,DH,.006,dm,16.4,DY,DZ-DW/2);for(let x=11.9;x<20.9;x+=.045)box(.03,DH*.85,.006,dm,x,DY+DH*.07,DZ+DW/2);box(9.2,.012,.006,dm,16.4,DY-DH/2+.006,DZ+DW/2)}
  box(9.0,DY-TY+.12,.02,M('#b8471a',{r:.6}),16.4,(DY+TY)/2+.02,DZ-DW/2-.03);box(8.8,.035,.012,M('#c9ccd0',{m:.85,r:.3}),16.4,TY+.22,DZ-DW/2-.015);for(let x=12.1;x<20.8;x+=.05)box(.018,.008,.003,M('#8a8f94',{m:.7}),x,TY+.22,DZ-DW/2-.008);
  [-1,1].forEach(sx=>{box(.04,DY-TY,.04,M('#1f2937',{m:.6}),16.4+sx*4.55,(DY+TY)/2-.02,DZ-DW/2-.02)});
  let lane=0;
  const bwire=(id,a,b,col)=>{const A=AP(...a),Bp=AP(...b);const ln=lane++%7,lz=DZ-DW/2+.02+ln*.019,ly=DY-DH/2+.012+(ln%3)*.006;
    const out=.035,poly=[A,new T.Vector3(A.x,A.y,A.z+out),new T.Vector3(A.x,ly,Math.max(lz,A.z+out)),new T.Vector3(A.x,ly,lz),new T.Vector3(Bp.x,ly,lz),new T.Vector3(Bp.x,ly,Math.max(lz,Bp.z+out)),new T.Vector3(Bp.x,Bp.y,Bp.z+out),Bp];
    const pts=[];const r=.03;for(let i=0;i<poly.length-1;i++){const p=poly[i],q=poly[i+1],d=q.clone().sub(p),L=d.length();if(L<1e-5)continue;d.normalize();const s0=i>0?Math.min(r,L/2):0,s1=i<poly.length-2?Math.min(r,L/2):0;
      if(i>0){const c=p,pin=pts.length?pts[pts.length-1]:p;const ctrl=c,end=p.clone().addScaledVector(d,s0);for(let k=1;k<=6;k++){const t=k/6;pts.push(new T.Vector3().copy(pin).multiplyScalar((1-t)*(1-t)).addScaledVector(ctrl,2*t*(1-t)).addScaledVector(end,t*t))}}else pts.push(p.clone());
      pts.push(q.clone().addScaledVector(d,-s1))}
    pts.push(Bp.clone());const cu=new T.CatmullRomCurve3(pts,false,'centripetal');const mt=new T.MeshStandardMaterial({color:WC[col],roughness:.42,emissive:WC[col],emissiveIntensity:0});const m=new T.Mesh(new T.TubeGeometry(cu,260,.0075,10),mt);m.visible=false;S.add(m);
    const sl=new T.Group();[A,Bp].forEach(P=>{const c=new T.Mesh(new T.CylinderGeometry(.011,.011,.03,14),new T.MeshStandardMaterial({color:'#f1f5f9',roughness:.6}));c.position.set(P.x,P.y,P.z+.022);c.rotation.x=Math.PI/2;sl.add(c)});sl.visible=false;S.add(sl);m.add(new T.Object3D());
    const ps=[];for(let i=0;i<6;i++){const p=new T.Mesh(new T.SphereGeometry(.013,10,8),new T.MeshBasicMaterial({color:'#fde047'}));p.visible=false;S.add(p);ps.push(p)}BW[id]={m,mt,cu,ps,sl}};
  bwire('pb1',['smps','anchor_vplus'],['pb','anchor_contact'],'red',0);bwire('pb2',['pb','anchor_contact'],['plc','anchor_x0'],'dbl',.03);bwire('ss0',['plc','anchor_ss'],['smps','anchor_vminus'],'blk',.06);bwire('ss24',['plc','anchor_ss'],['smps','anchor_vplus'],'red',.06);
  bwire('sbr',['sensor','anchor_brown'],['smps','anchor_vplus'],'brn',.09);bwire('sbl',['sensor','anchor_blue'],['smps','anchor_vminus'],'blu',.12);bwire('sbk',['sensor','anchor_black'],['plc','anchor_x1'],'blk',.15);
  bwire('y0',['plc','anchor_y0'],['relay','anchor_coil'],'dbl',0);bwire('rc',['relay','anchor_contact'],['cont','anchor_coil'],'gry',.03);bwire('rc2',['relay','anchor_contact'],['estop','anchor_nc'],'gry',.03);bwire('es',['estop','anchor_nc'],['cont','anchor_coil'],'gry',.06);
  bwire('m1',['cont','anchor_overload'],['motor','anchor_tbox'],'brn',.09);bwire('m2',['cont','anchor_overload'],['motor','anchor_tbox'],'blk',.12);bwire('m3',['cont','anchor_overload'],['motor','anchor_tbox'],'gry',.15);
  bwire('n1',['switch','anchor_ports'],['plc','anchor_power'],'grn',.2);bwire('n2',['switch','anchor_ports'],['vfd','anchor_control'],'grn',.02);bwire('v1',['vfd','anchor_motor_out'],['motor','anchor_tbox'],'brn',.24);
  const MODES={pb:{v:'pb1,pb2,ss0'},pbOn:{v:'pb1,pb2,ss0',a:'pb1,pb2,ss0',led:'plc.led_x0'},sens:{v:'pb1,pb2,ss0,sbr,sbl,sbk'},pnp:{v:'pb1,pb2,ss0,sbr,sbl,sbk',a:'-sbr,sbk,ss0',led:'plc.led_x1,sensor.led_sensor'},
    npn:{v:'pb1,pb2,ss24,sbr,sbl,sbk',a:'-ss24,-sbk,sbl',led:'plc.led_x1,sensor.led_sensor'},mis:{v:'pb1,pb2,ss24,sbr,sbl,sbk',led:'sensor.led_sensor'},
    out:{v:'y0,rc,m1,m2,m3'},outOn:{v:'y0,rc,m1,m2,m3',a:'y0,rc,m1,m2,m3',led:'plc.led_y0,relay.led_run',spin:1},trip:{v:'y0,rc,m1,m2,m3',a:'y0,rc',led:'plc.led_y0,relay.led_run'},
    estop:{v:'y0,rc2,es,m1,m2,m3',a:'y0,rc2,es,m1,m2,m3',led:'plc.led_y0,relay.led_run',spin:1},estopP:{v:'y0,rc2,es,m1,m2,m3',a:'y0',led:'plc.led_y0,relay.led_run',press:1},
    net:{v:'n1,n2,v1',a:'n1,-n1,n2,-n2',led:'switch.led_link_1,switch.led_link_2'},vfd:{v:'n2,v1',a:'v1',spin:2}};

  /* 3D callouts (motion graphics): line grows from the device, label slides in */
  const COS=[];const coMk=(c)=>{const[t0,t1,tg,txt,side]=c;let A=new T.Vector3(),sz=.2;if(tg.startsWith('b:')){const w=BD[tg.slice(2)];if(w){const b=new T.Box3().setFromObject(w);A=b.getCenter(new T.Vector3());A.z=b.max.z;sz=Math.max(b.max.x-b.min.x,b.max.y-b.min.y)}}else{const n=N(tg);if(n){const b=new T.Box3().setFromObject(n);A=b.getCenter(new T.Vector3());A.z=b.max.z;sz=Math.max(b.max.x-b.min.x,b.max.y-b.min.y)}}
    const k=Math.max(.9,Math.min(2.4,sz/.2)),sd=side||1;const E=A.clone().add(new T.Vector3(sd*(sz*.55+.12*k),.07*k,.04));const g=new T.Group();
    const dot=new T.Mesh(new T.SphereGeometry(.008*k,12,8),new T.MeshBasicMaterial({color:'#facc15'}));dot.position.copy(A);g.add(dot);
    const lg=new T.BufferGeometry().setFromPoints([A,E]);const ln=new T.Line(lg,new T.LineBasicMaterial({color:'#facc15'}));g.add(ln);
    const cw=1024,ch=160,cv=document.createElement('canvas');cv.width=cw;cv.height=ch;const x=cv.getContext('2d');x.font='800 74px Inter,Arial,sans-serif';const tw=Math.min(cw-40,x.measureText(txt).width+70);
    x.fillStyle='rgba(15,23,42,.92)';x.beginPath();x.roundRect?x.roundRect(0,20,tw,120,22):x.rect(0,20,tw,120);x.fill();x.fillStyle='#facc15';x.fillRect(0,20,12,120);x.fillStyle='#f8fafc';x.textBaseline='middle';x.fillText(txt,36,82);
    const tex=new T.CanvasTexture(cv);tex.colorSpace=T.SRGBColorSpace;const LW=.42*k,LH=LW*ch/cw;const pl=new T.Mesh(new T.PlaneGeometry(LW,LH),new T.MeshBasicMaterial({map:tex,transparent:true,depthTest:false}));pl.renderOrder=10;
    const off=sd>0?LW/2*(tw/cw)*2-LW/2:0;pl.position.copy(E).add(new T.Vector3(sd>0?LW/2:-LW/2+LW*(1-tw/cw),0,.01));g.add(pl);g.visible=false;S.add(g);return{g,A,E,ln,lg,pl,t0,t1}};
  /* IP demo on the wall enclosure */
  const wallN=ep28node(eg,'wall_single');const wb=new T.Box3().setFromObject(wallN),wc=wb.getCenter(new T.Vector3()),ws=wb.getSize(new T.Vector3());
  const dust=[],drops=[];for(let i=0;i<70;i++){const p=new T.Mesh(new T.SphereGeometry(.012,6,5),new T.MeshBasicMaterial({color:'#a16207'}));p.visible=false;S.add(p);dust.push(p)}
  for(let i=0;i<60;i++){const p=new T.Mesh(new T.SphereGeometry(.016,8,6),new T.MeshBasicMaterial({color:'#38bdf8',transparent:true,opacity:.85}));p.visible=false;S.add(p);drops.push(p)}
  const noz=new T.Mesh(new T.CylinderGeometry(.03,.05,.2,16),M('#475569',{m:.6,r:.3}));noz.rotation.z=Math.PI/2;noz.position.set(wb.max.x+.75,wc.y+.1,wb.max.z+.25);noz.visible=false;S.add(noz);
  /* DIAGRAM BOARD */
  const bc=document.createElement('canvas');bc.width=1600;bc.height=900;const btex=new T.CanvasTexture(bc);btex.colorSpace=T.SRGBColorSpace;const bctx=bc.getContext('2d');
  const board=new T.Mesh(new T.PlaneGeometry(3.2,1.8),new T.MeshBasicMaterial({map:btex}));board.position.set(EP28BX,1.15,0);S.add(board);box(3.3,1.9,.04,M('#334155',{r:.5}),EP28BX,1.15,-.03);
  /* HERO pedestal */
  cyl(.42,.45,.6,M('#334155',{r:.35,m:.3}),EP28HX,.3,0);const ring=new T.Mesh(new T.TorusGeometry(.43,.008,8,64),new T.MeshBasicMaterial({color:'#facc15'}));ring.rotation.x=Math.PI/2;ring.position.set(EP28HX,.6,0);S.add(ring);
  const heroes={};['gland','terminals','plc','plc-modular','sensor','pushbutton','estop','ssr','ferrule','motor','contactor','vfd','smps','mpcb','switch','relay','tb'].forEach(k=>{const src=window.EP28G[k];if(!src)return;const g=src.clone(true);const s=ep28hsize(k),m=Math.max(s[0],s[1],s[2]*.8);const sc=.62/m;g.scale.setScalar(sc);const w=new T.Group();w.add(g);w.position.set(EP28HX,.6,0);w.visible=false;S.add(w);w.g=g;w.shaft=ep28node(g,'shaft');heroes[k]=w});
  const step=(k,tl,d)=>k?k.reduce((a,b)=>tl>=b[0]?b[1]:a,d):d;const stepAt=(k,tl)=>{let r=null;(k||[]).forEach(b=>{if(tl>=b[0])r=b});return r};let heroCur='',heroT=0,dgKey='';
  return{B,update(tl,e){if(!S.environment){const en=g3Env();if(en)S.environment=en}S.environmentIntensity=.9;
    if(door)door.rotation.y=-1.95*(e.door?e20u(e.door,tl):0);if(iso)iso.rotation.z=(Math.PI/2)*(e.iso?e20u(e.iso,tl):0);
    if(lev&&lev0){const tr=e.trip?e20u(e.trip,tl):0;lev.rotation.x=lev0.rx+.9*tr;lev.position.y=lev0.y-.012*tr}
    const cv=e.cover?e20u(e.cover,tl):0;covers.forEach(o=>{o.position.z=o.userData.p0.z+cv*.09;o.visible=cv<.97});
    const gl=step(e.glow,tl,'').split(',');Object.entries(glowMats).forEach(([n,ms])=>{const on=gl.includes(n);ms.forEach(m=>{m.emissive=m.emissive||new T.Color();m.emissive.set(on?'#fde047':'#000000');m.emissiveIntensity=on?(.6+.4*Math.sin(tl*8)):0})});
    const hl=step(e.hl,tl,'').split(',');Object.entries(frames).forEach(([n,f])=>{f.visible=hl.includes(n);f.mt.opacity=.6+.4*Math.sin(tl*6)});
    air.visible=step(e.air,tl,0)===1;if(air.visible){const P=ep28box('panel');arrows.forEach(a=>{const i=a.userData.i,ph=((tl*.35+i/7)%1);if(i<7){a.position.set(P.c[0]+P.s[0]/2+.12,.25+ph*.9,P.c[2]-.2+(i%3)*.12);a.rotation.z=0}else{a.position.set(P.c[0]-.4+(i-7)*.13,P.c[1]+P.s[1]/2-.1+ph*.6,P.c[2]-.1);a.rotation.z=0}a.material.opacity=.9*Math.sin(ph*Math.PI)})}
    const hid=step(e.hero,tl,'');if(hid!==heroCur){heroCur=hid;heroT=(e.hero||[]).reduce((a,b)=>tl>=b[0]?b[0]:a,0)}
    Object.entries(heroes).forEach(([k,w])=>{const on=k===hid;w.visible=on;if(!on)return;const q=Math.min(1,(tl-heroT)/.7),ez=1-Math.pow(1-q,3);w.position.y=.6+(1-ez)*-.2;w.rotation.y=(1-ez)*-.9-.35+.12*Math.sin((tl-heroT)*.4);if(w.shaft){const sp=e.spd?e20u(e.spd,tl):0;w.shaft.rotation.z+=sp*.5}});

    const md=MODES[step(e.bench,tl,'')]||{};const vv=(md.v||'').split(','),aa=(md.a||'').split(',');Object.entries(BW).forEach(([id,o])=>{o.m.visible=vv.includes(id);o.sl.visible=o.m.visible;const on=aa.includes(id)||aa.includes('-'+id),rev=aa.includes('-'+id)&&!aa.includes(id);o.mt.emissiveIntensity=on?.35:0;o.ps.forEach((p,i)=>{p.visible=on&&o.m.visible;if(p.visible)p.position.copy(o.cu.getPoint(((((rev?-1:1)*tl*.3+i/6)%1)+1)%1))});
      if(aa.includes(id)&&aa.includes('-'+id))o.ps.forEach((p,i)=>{if(i%2)p.position.copy(o.cu.getPoint(((((-tl*.45)+i/5)%1)+1)%1))})});
    const lon=(md.led||'').split(',');Object.entries(BD).forEach(([id,w])=>{Object.entries(w.leds).forEach(([n,ms])=>{const on=lon.includes(id+'.'+n)||(id==='plc'&&(n==='led_power'||n==='led_run'))||(id==='smps');ms.forEach(m=>{m.emissive=m.emissive||new T.Color();if(!m.userData.c0)m.userData.c0=m.color.clone();if(on){m.color.set(n==='led_sensor'?'#f59e0b':'#22c55e');m.emissive.set(n==='led_sensor'?'#f59e0b':'#22c55e');m.emissiveIntensity=1.4}else if(/led_x|led_y|led_sensor|led_link/.test(n)){m.color.set('#1f2937');m.emissiveIntensity=0}})})});
    const mo=BD.motor;if(mo&&mo.shaft){const sp=md.spin===2?(e.spd?e20u(e.spd,tl):1):md.spin?1:0;mo.shaft.rotation.z+=sp*.6}
    if(BD.estop)BD.estop.position.z=.05-(md.press?.02:0);
    const ip=step(e.ip,tl,0);noz.visible=ip===3;dust.forEach((p,i)=>{p.visible=ip>=1;if(!p.visible)return;const a=i*2.39+tl*.6,r=ws.x*.75+(i%7)*.05;p.position.set(wc.x+Math.cos(a)*r,wb.min.y+.1+((i*.137+tl*.08)%1)*ws.y*1.1,wc.z+Math.sin(a)*r*.6+ws.z*.6)});
    drops.forEach((p,i)=>{p.visible=ip>=2;if(!p.visible)return;if(ip===2){const ph=(tl*.9+i/60)%1;p.position.set(wb.min.x+(i*.618%1)*ws.x,wb.max.y+.6-ph*(ws.y+.7),wb.max.z+.05+(i%3)*.03)}else{const ph=(tl*1.4+i/60)%1;p.position.set(noz.position.x-.1-ph*.75,noz.position.y+Math.sin(i*1.7)*.08*ph-.15*ph*ph,noz.position.z-.05-ph*.2+Math.cos(i)*.05*ph)}});

    if(e.co){if(!COS.length&&e.co.length)e.co.forEach(c=>COS.push(coMk(c)));COS.forEach(c=>{const on=tl>=c.t0&&tl<c.t1;c.g.visible=on;if(!on)return;const u=Math.min(1,(tl-c.t0)/.35),v=Math.min(1,Math.max(0,(tl-c.t0-.25)/.3)),fo=Math.min(1,(c.t1-tl)/.25);
      const P=c.A.clone().lerp(c.E,u);c.lg.setFromPoints([c.A,P]);c.pl.material.opacity=v*fo;c.ln.material.opacity=fo;c.pl.scale.set(.6+.4*v,1,1)})}
    const dg=stepAt(e.dg,tl);if(dg){draw28(bctx,dg[1],dg[2]||0,tl-dg[0]);btex.needsUpdate=true}
    g3camKeys(cam,e.cam||[[0,0,1.2,4,0,1,0]],tl);
    {const ks=e.cam||[];let i=-1;ks.forEach((k,j)=>{if(tl>=k[0])i=j});if(i>=0){const A=ks[i],nx=ks[i+1],tn=nx?nx[0]:1e9,tr=nx?Math.min(1.6,tn-A[0]):1.6;const same=nx&&Math.hypot(nx[1]-A[1],nx[3]-A[3])<1e-4&&Math.abs(nx[2]-A[2])<1e-4;
      const ue=Math.min(tl,same?1e9:tn-tr)-A[0],fade=(!same&&tl>tn-tr)?Math.max(0,1-(tl-(tn-tr))/tr):1;const uu=nx?g3ease(g3c((tl-(tn-tr))/tr)):0,L=new T.Vector3(A[4]+((nx||A)[4]-A[4])*uu,A[5]+((nx||A)[5]-A[5])*uu,A[6]+((nx||A)[6]-A[6])*uu),P=cam.position.clone().sub(L);const d=P.length();
      const push=Math.min(.14,ue*.011)*fade,ang=Math.sin(ue*.22)*.07*fade,lift=Math.sin(ue*.17)*.03*d*fade;P.applyAxisAngle(new T.Vector3(0,1,0),ang).multiplyScalar(1-push);cam.position.copy(L).add(P);cam.position.y+=lift;cam.lookAt(L)}}
    if(G3D.r&&G3D.r.toneMapping!==T.ACESFilmicToneMapping){G3D.r.toneMapping=T.ACESFilmicToneMapping;G3D.r.toneMappingExposure=1.15}spot.position.set(cam.position.x+.6,3.4,2.2);spot.target.position.set(cam.position.x,.9,0);fill.position.set(cam.position.x-1,1.6,1.8)}}}
G3_BUILD.stage28=g3Stage28;
/*EP28STAGEE*/
