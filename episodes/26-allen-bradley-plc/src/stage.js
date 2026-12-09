/*EP26STAGE*/
/* ChatGPT GLBs are used as delivered: bottom-centre origin, front +Z, metres. Only uniform scale + placement here. */
function ep26dev(T,key,SC){const src=window.EP26G&&window.EP26G[key];const w=new T.Group();if(!src)return w;const g=src.clone(true);g.traverse(o=>{if(o.isMesh){o.castShadow=o.receiveShadow=true}});w.add(g);w.scale.setScalar(SC);w.dev=g;
  w.node=n=>{let r=null;g.traverse(o=>{if(!r&&o.name===n)r=o});return r};g.updateMatrixWorld(true);w.size=new T.Box3().setFromObject(g).getSize(new T.Vector3());
  w.mods=[];g.traverse(o=>{const m=/^module_(\d+)$/.exec(o.name);if(m){o.userData.p0=o.position.clone();w.mods[+m[1]-1]=o}});return w}
function ep26size(key){const T=window.THREE,g=window.EP26G&&window.EP26G[key];if(!g||!T)return[.15,.1];const s=new T.Box3().setFromObject(g).getSize(new T.Vector3());return[s.x,s.y]}
const ABIO={logix:r=>[['Start_PB','Box_Sensor','Auto_Mode','Reset_PB'][r],['Stop_PB','Motor_Run','Count_Done','Fault'][r],['Conveyor_Motor','Run_Lamp','Count_Lamp','Alarm_Horn'][r]],
  ccw:r=>['_IO_EM_DI_0'+r,'Run_'+r,'_IO_EM_DO_0'+r],rsl:r=>['I:0/'+r,'B3:0/'+r,'O:0/'+r]};
const SW26=[['Studio 5000 Logix Designer','#7f1d1d',['Controller: CompactLogix','Tasks · MainProgram','Controller Tags','I/O Configuration'],'logix'],['Connected Components Workbench','#1e3a8a',['Project','Micro850','Programs · Prog1','Global Variables'],'ccw'],['RSLogix 500','#334155',['Project','SLC 5/05','LAD 2','Data Files · I, O, B3'],'rsl'],['FactoryTalk View','#14532d',['Application','Displays','PanelView Plus 7','Tags'],'hmi']];
function g3Stage26(){const B=g3Base('#0b1220'),{T,S,cam,M,box,cyl,label}=B;cam.fov=30;cam.updateProjectionMatrix();B.hemi.intensity=.4;B.key.intensity=1.1;
  S.fog=new T.Fog('#0b1220',8,22);const fl=new T.Mesh(new T.PlaneGeometry(160,40),new T.MeshStandardMaterial({color:'#111827',roughness:.35,metalness:.3}));fl.rotation.x=-Math.PI/2;fl.position.x=20;fl.receiveShadow=true;S.add(fl);
  const spot=new T.SpotLight('#ffffff',14,12,.5,.6,1.2);S.add(spot,spot.target);const red=new T.PointLight('#ef4444',5,6);S.add(red);
  const ped=(x,z,r=.42,h=.42)=>{cyl(r,r+.03,h,M('#1f2937',{r:.3,m:.4}),x,h/2,z);const ring=new T.Mesh(new T.TorusGeometry(r+.005,.006,8,64),new T.MeshBasicMaterial({color:'#f87171'}));ring.rotation.x=Math.PI/2;ring.position.set(x,h,z);S.add(ring);return h};
  const txt=(t,w,h,x,y,z,col='#cbd5e1',size=60)=>{const L=label(t,w,h,x,y,z,S,{size,color:col});L.rotation.x=-Math.PI/2;return L};
  const SC=3,I={};const halo=g=>{const bb=new T.Box3().setFromObject(g),sz=bb.getSize(new T.Vector3()),ct=bb.getCenter(new T.Vector3());const r=new T.Mesh(new T.RingGeometry(Math.max(sz.x,sz.z)*.62,Math.max(sz.x,sz.z)*.62+.025,64),new T.MeshBasicMaterial({color:'#f87171',transparent:true,opacity:0}));r.rotation.x=-Math.PI/2;r.position.set(ct.x,bb.min.y+.003,ct.z);S.add(r);return r};
  const reg=(id,g,tag)=>{S.add(g);g.updateMatrixWorld(true);I[id]={g,r:halo(g),y0:g.position.y};if(tag){const bb=new T.Box3().setFromObject(g);txt(tag,.75,.08,(bb.min.x+bb.max.x)/2,.01,bb.max.z+.16)}return g};
  const dev=(id,key,x,y,z,o={})=>{const g=ep26dev(T,key,(o.s||1)*SC);g.position.set(x,y,z);return reg(id,g,o.tag)};
  const lapScreens=SW26.map(([t,b,tr,io])=>cv24(T,'laptop',300,190,{title:t,bar:b,tree:tr,mode:io==='hmi'?'hmi':undefined,net:io==='logix',io:ABIO[io]}));
  const mkLap=(x,y,z,s=1)=>{const g=new T.Group();g.position.set(x,y,z);g.scale.setScalar(s);S.add(g);const b=new T.Mesh(new T.BoxGeometry(.9,.03,.6),M('#2a2c30',{r:.4,m:.3}));b.position.y=.015;g.add(b);const kb=new T.Mesh(new T.PlaneGeometry(.78,.3),M('#18191c',{r:.7}));kb.rotation.x=-Math.PI/2;kb.position.set(0,.031,.05);g.add(kb);
    const lid=new T.Group();lid.position.set(0,.03,-.29);lid.rotation.x=-.18;g.add(lid);const lb=new T.Mesh(new T.BoxGeometry(.9,.58,.02),M('#2a2c30',{r:.4,m:.3}));lb.position.y=.29;lid.add(lb);const scr=new T.Mesh(new T.PlaneGeometry(.86,.545),new T.MeshBasicMaterial({map:lapScreens[0]}));scr.position.set(0,.29,.011);lid.add(scr);return scr};
  /* HOOK x=-14: Studio 5000 ladder with tag names */
  const HX=-14;ped(HX,0,.6,.35);const scrH=mkLap(HX,.35,0);dev('h_cl','compactlogix5380',HX+.95,ped(HX+.95,0,.4,.35),0,{});
  /* LINEUP x=0 */
  const LX=0;[['l_plc','compactlogix5380',-1.7,'LOGIX PLC'],['l_hmi','panelview',-.6,'PANELVIEW'],['l_drv','powerflex525',.45,'POWERFLEX'],['l_ms','motorstarter',1.4,'MOTOR STARTER']].forEach(([id,k,x,t])=>dev(id,k,LX+x,ped(LX+x,0,.4,.32),0,{tag:t}));
  /* LEVELS x=8 */
  const VX=8;dev('v_m8','micro850',VX-1.5,ped(VX-1.5,0,.38,.3),0,{tag:'MICRO800'});dev('v_cl','compactlogix5380',VX-.3,ped(VX-.3,0,.45,.45),0,{tag:'COMPACTLOGIX'});dev('v_cx','controllogix',VX+1.15,ped(VX+1.15,0,.7,.6),0,{tag:'CONTROLLOGIX'});
  /* HERO x=16 */
  const HX2=16,PH=ped(HX2,0,.6);const heroes={};
  const CO={micro850:[['anchor_plugin','Plug-in module',-1],['anchor_ethernet','Built-in Ethernet port',-1]],micro820:[['anchor_ethernet','Ethernet port',-1]],
    compactlogix5380:[['anchor_cpu','CPU on DIN rail',-1],['anchor_io','I/O modules beside CPU',1]],controllogix:[['anchor_chassis','Chassis (slots)',1],['anchor_cpu','CPU',-1],['anchor_comm','Communication card',1]],
    controllogix5590:[['anchor_cpu','ControlLogix 5590',1]]};
  const mkHero=key=>{const w=new T.Group();const g=ep26dev(T,key,SC);g.position.y=PH;w.add(g);w.position.x=HX2;w.visible=false;S.add(w);w.g=g;const sz=g.size.clone().multiplyScalar(SC);w.hw=sz.x/2;w.hh=sz.y;
    const L=CO[key]||[],cnt={'-1':0,'1':0},tot={'-1':0,'1':0};L.forEach(c=>tot[c[2]]++);w.updateMatrixWorld(true);const inv=new T.Matrix4().copy(w.matrixWorld).invert();
    w.co=L.map(([node,t,side])=>{const n=g.node(node),p=new T.Vector3();if(n){n.updateMatrixWorld(true);n.getWorldPosition(p);p.applyMatrix4(inv)}const k=cnt[side]++,nn=tot[side];
      const ex=side*(w.hw+.04),ey=PH+w.hh*(nn<2?.6:(.88-.76*(k+.5)/nn)),ez=p.z+.06;
      const dot=new T.Mesh(new T.SphereGeometry(.009,12,8),new T.MeshBasicMaterial({color:'#facc15'}));dot.position.copy(p);const ln=new T.Line(new T.BufferGeometry().setFromPoints([p.clone(),new T.Vector3(ex,ey,ez)]),new T.LineBasicMaterial({color:'#facc15'}));
      const LS=Math.max(1,w.hw/.28),LW=.32*LS,cx=ex+side*(LW/2+.01);const lb=label(t,LW,.0675*LS,cx,ey,ez,S,{size:Math.min(44,Math.floor(1050/t.length)),color:'#fde68a'});S.remove(lb);const bg=new T.Mesh(new T.PlaneGeometry(LW+.015*LS,.045*LS),new T.MeshBasicMaterial({color:'#0f172a',transparent:true,opacity:.9}));bg.position.set(cx,ey,ez-.001);
      const grp=new T.Group();grp.add(dot,ln,bg,lb);grp.visible=false;w.add(grp);grp.bills=[bg,lb];return grp});heroes[key]=w;return w};
  ['micro850','micro820','compactlogix5380','controllogix','controllogix5590','micrologix1100','slc500','plc5'].forEach(mkHero);
  /* OLD x=24 */
  const OX=24;dev('o_ml','micrologix1100',OX-1.2,ped(OX-1.2,0,.36,.35),0,{tag:'MICROLOGIX'});dev('o_slc','slc500',OX-.1,ped(OX-.1,0,.5,.35),0,{tag:'SLC 500'});dev('o_plc5','plc5',OX+1.15,ped(OX+1.15,0,.55,.35),0,{tag:'PLC-5'});dev('o_m8','micro850',OX+2.3,ped(OX+2.3,0,.36,.35),0,{tag:'MICRO800'});
  /* SOFTWARE x=32 */
  const SX=32;ped(SX,0,.6,.35);const scr=mkLap(SX,.35,0);
  /* NETWORK x=40 */
  const NX=40,nd={};nd.n_hmi=dev('n_hmi','panelview',NX-1.8,ped(NX-1.8,0,.4,.32),0);nd.n_cx=dev('n_cx','controllogix',NX-.55,ped(NX-.55,0,.55,.32),0);nd.n_cl=dev('n_cl','compactlogix5380',NX+.75,ped(NX+.75,0,.45,.32),0);nd.n_pf=dev('n_pf','powerflex525',NX+1.7,ped(NX+1.7,0,.3,.32),0);nd.n_slc=dev('n_slc','slc500',NX+2.75,ped(NX+2.75,0,.5,.32),0);
  const ob=new T.Group();{const k=new T.Mesh(new T.BoxGeometry(.21,.27,.2),M('#64748b',{r:.5}));k.position.y=.135;k.castShadow=true;ob.add(k);label('OTHER BRAND',.2,.05,0,.2,.101,ob,{size:44,color:'#f8fafc'});label('Modbus device',.2,.04,0,.13,.101,ob,{size:36,color:'#e2e8f0'})}ob.position.set(NX+3.75,ped(NX+3.75,0,.3,.32),0);nd.n_ob=reg('n_ob',ob);
  const anc=id=>{const bb=new T.Box3().setFromObject(nd[id]);return new T.Vector3((bb.min.x+bb.max.x)/2,.33,bb.max.z+.04)};
  const LK={e1:['n_cx','n_hmi','#22c55e'],e2:['n_cx','n_cl','#22c55e'],e3:['n_cl','n_pf','#22c55e'],dn:['n_cx','n_slc','#eab308'],mb:['n_slc','n_ob','#f59e0b']},links={};
  Object.entries(LK).forEach(([k,[a,b,col]])=>{const A=anc(a),Bv=anc(b);const cu=new T.CatmullRomCurve3([A,new T.Vector3(A.x,.33,A.z+.25),new T.Vector3(Bv.x,.33,Bv.z+.25),Bv]);const mt=new T.MeshStandardMaterial({color:col,emissive:col,emissiveIntensity:.2});S.add(new T.Mesh(new T.TubeGeometry(cu,50,.011,8),mt));const ps=[];for(let i=0;i<3;i++){const p=new T.Mesh(new T.SphereGeometry(.02,12,8),new T.MeshBasicMaterial({color:'#f8fafc'}));p.visible=false;S.add(p);ps.push(p)}links[k]={cu,mt,ps}});
  const step=(k,tl,d)=>k?k.reduce((a,b)=>tl>=b[0]?b[1]:a,d):d;let heroT=0,heroCur='';
  return{B,update(tl,e){if(!S.environment){const en=g3Env();if(en)S.environment=en}S.environmentIntensity=.25;
    const hid=step(e.hero,tl,'');if(hid!==heroCur){heroCur=hid;heroT=(e.hero||[]).reduce((a,b)=>tl>=b[0]?b[0]:a,0)}
    Object.entries(heroes).forEach(([id,w])=>{const on=id===hid;w.visible=on;if(!on)return;const k=Math.min(1,(tl-heroT)/.7),ez=1-Math.pow(1-k,3);w.position.y=(1-ez)*-.25;w.rotation.y=(1-ez)*-.9+.1*Math.sin((tl-heroT)*.35);
      const mj=e.modJoin&&e.modJoin[id]?e20u(e.modJoin[id],tl):1;w.g.mods.forEach((m,i)=>{if(m&&id==='compactlogix5380')m.position.x=m.userData.p0.x+(1-mj)*.06*(i+1)});
      const cq=(e.coT&&e.coT[id])||[];w.co.forEach((g,i)=>{g.visible=cq.some(([t,j])=>j===i&&tl>=t);g.bills.forEach(b=>b.quaternion.copy(cam.quaternion).premultiply(w.quaternion.clone().invert()))})});
    const hl=step(e.hl,tl,'');Object.entries(I).forEach(([k,o])=>{const on=hl.split(',').includes(k);o.r.material.opacity=on?.9:0;o.g.position.y=o.y0+(on?.02+.008*Math.sin(tl*5):0)});
    const nl=step(e.net,tl,'');Object.entries(links).forEach(([k,o])=>{const on=nl.split(',').includes(k);o.mt.emissiveIntensity=on?1.2:.15;o.ps.forEach((p,i)=>{p.visible=on;if(on)p.position.copy(o.cu.getPoint((tl*.5+i/3)%1))})});
    scr.material.map=lapScreens[step(e.sw,tl,0)];scrH.material.map=lapScreens[0];
    g3camKeys(cam,e.cam||[[0,0,1.2,2.6,0,.75,0]],tl);spot.position.set(cam.position.x+.5,3.2,1.6);spot.target.position.set(cam.position.x,.6,0);red.position.set(cam.position.x-1.2,1.2,-1)}}}
G3_BUILD.stage26=g3Stage26;
/*EP26STAGEE*/
