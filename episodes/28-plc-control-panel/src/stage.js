/*EP28STAGE*/
/* ChatGPT GLBs (bottom-centre origin, front +Z, metres) + Claude cosmetic detail (fix28/detail28). Uniform scale + placement + door/handle/lever/cover animation. */
const EP28SC=2.5,EP28HX=10,EP28BX=6,EP28EX=-6.5;
function ep28node(root,n){let r=null;root.traverse(o=>{if(!r&&o.name===n)r=o});return r}
function ep28box(name){const T=window.THREE,g=window.EP28G&&window.EP28G.panel;if(!g)return{c:[0,1,0],s:[.2,.2,.1]};g.updateMatrixWorld(true);const n=ep28node(g,name);const b=new T.Box3().setFromObject(n||g);const c=b.getCenter(new T.Vector3()).multiplyScalar(EP28SC),s=b.getSize(new T.Vector3()).multiplyScalar(EP28SC);return{c:[c.x,c.y,c.z],s:[s.x,s.y,s.z],zmax:b.max.z*EP28SC}}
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
  /* DIAGRAM BOARD */
  const bc=document.createElement('canvas');bc.width=1600;bc.height=900;const btex=new T.CanvasTexture(bc);btex.colorSpace=T.SRGBColorSpace;const bctx=bc.getContext('2d');
  const board=new T.Mesh(new T.PlaneGeometry(3.2,1.8),new T.MeshBasicMaterial({map:btex}));board.position.set(EP28BX,1.15,0);S.add(board);box(3.3,1.9,.04,M('#334155',{r:.5}),EP28BX,1.15,-.03);
  /* HERO pedestal */
  cyl(.42,.45,.6,M('#334155',{r:.35,m:.3}),EP28HX,.3,0);const ring=new T.Mesh(new T.TorusGeometry(.43,.008,8,64),new T.MeshBasicMaterial({color:'#facc15'}));ring.rotation.x=Math.PI/2;ring.position.set(EP28HX,.6,0);S.add(ring);
  const heroes={};['gland','terminals','plc','plc-modular','sensor','pushbutton','estop','ssr','ferrule','motor','contactor','vfd','smps','mpcb','switch','relay','tb'].forEach(k=>{const src=window.EP28G[k];if(!src)return;const g=src.clone(true);const s=ep28hsize(k),m=Math.max(s[0],s[1],s[2]*.8);const sc=.62/m;g.scale.setScalar(sc);const w=new T.Group();w.add(g);w.position.set(EP28HX,.6,0);w.visible=false;S.add(w);w.g=g;w.shaft=ep28node(g,'shaft');heroes[k]=w});
  const step=(k,tl,d)=>k?k.reduce((a,b)=>tl>=b[0]?b[1]:a,d):d;const stepAt=(k,tl)=>{let r=null;(k||[]).forEach(b=>{if(tl>=b[0])r=b});return r};let heroCur='',heroT=0,dgKey='';
  return{B,update(tl,e){if(!S.environment){const en=g3Env();if(en)S.environment=en}S.environmentIntensity=.35;
    if(door)door.rotation.y=-1.95*(e.door?e20u(e.door,tl):0);if(iso)iso.rotation.z=(Math.PI/2)*(e.iso?e20u(e.iso,tl):0);
    if(lev&&lev0){const tr=e.trip?e20u(e.trip,tl):0;lev.rotation.x=lev0.rx+.9*tr;lev.position.y=lev0.y-.012*tr}
    const cv=e.cover?e20u(e.cover,tl):0;covers.forEach(o=>{o.position.z=o.userData.p0.z+cv*.09;o.visible=cv<.97});
    const gl=step(e.glow,tl,'').split(',');Object.entries(glowMats).forEach(([n,ms])=>{const on=gl.includes(n);ms.forEach(m=>{m.emissive=m.emissive||new T.Color();m.emissive.set(on?'#fde047':'#000000');m.emissiveIntensity=on?(.6+.4*Math.sin(tl*8)):0})});
    const hl=step(e.hl,tl,'').split(',');Object.entries(frames).forEach(([n,f])=>{f.visible=hl.includes(n);f.mt.opacity=.6+.4*Math.sin(tl*6)});
    air.visible=step(e.air,tl,0)===1;if(air.visible){const P=ep28box('panel');arrows.forEach(a=>{const i=a.userData.i,ph=((tl*.35+i/7)%1);if(i<7){a.position.set(P.c[0]+P.s[0]/2+.12,.25+ph*.9,P.c[2]-.2+(i%3)*.12);a.rotation.z=0}else{a.position.set(P.c[0]-.4+(i-7)*.13,P.c[1]+P.s[1]/2-.1+ph*.6,P.c[2]-.1);a.rotation.z=0}a.material.opacity=.9*Math.sin(ph*Math.PI)})}
    const hid=step(e.hero,tl,'');if(hid!==heroCur){heroCur=hid;heroT=(e.hero||[]).reduce((a,b)=>tl>=b[0]?b[0]:a,0)}
    Object.entries(heroes).forEach(([k,w])=>{const on=k===hid;w.visible=on;if(!on)return;const q=Math.min(1,(tl-heroT)/.7),ez=1-Math.pow(1-q,3);w.position.y=.6+(1-ez)*-.2;w.rotation.y=(1-ez)*-.9-.35+.12*Math.sin((tl-heroT)*.4);if(w.shaft){const sp=e.spd?e20u(e.spd,tl):0;w.shaft.rotation.z+=sp*.5}});
    const dg=stepAt(e.dg,tl);if(dg){draw28(bctx,dg[1],dg[2]||0,tl-dg[0]);btex.needsUpdate=true}
    g3camKeys(cam,e.cam||[[0,0,1.2,4,0,1,0]],tl);spot.position.set(cam.position.x+.6,3.4,2.2);spot.target.position.set(cam.position.x,.9,0);fill.position.set(cam.position.x-1,1.6,1.8)}}}
G3_BUILD.stage28=g3Stage28;
/*EP28STAGEE*/
