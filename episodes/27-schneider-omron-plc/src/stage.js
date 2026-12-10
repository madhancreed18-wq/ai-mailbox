/*EP27STAGE*/
/* ChatGPT GLBs used as delivered (bottom-centre origin, front +Z, metres): uniform scale + placement only. */
function ep27dev(T,key,SC){const src=window.EP27G&&window.EP27G[key];const w=new T.Group();w.size=new T.Vector3(.1,.1,.1);w.mods=[];w.node=()=>null;w.dev=w;if(!src){console.warn('EP27 missing GLB',key);return w}const g=src.clone(true);g.traverse(o=>{if(o.isMesh){o.castShadow=o.receiveShadow=true}});w.add(g);w.scale.setScalar(SC);w.dev=g;
  w.node=n=>{let r=null;g.traverse(o=>{if(!r&&o.name===n)r=o});return r};g.updateMatrixWorld(true);w.size=new T.Box3().setFromObject(g).getSize(new T.Vector3());
  w.mods=[];g.traverse(o=>{const m=/^module_(\d+)$/.exec(o.name);if(m){o.userData.p0=o.position.clone();w.mods[+m[1]-1]=o}});return w}
function ep27size(key){const T=window.THREE,g=window.EP27G&&window.EP27G[key];if(!g||!T)return[.15,.1];const s=new T.Box3().setFromObject(g).getSize(new T.Vector3());return[s.x,s.y]}
const SEIO={meb:r=>['%I0.'+r,'%M'+r,'%Q0.'+r],me:r=>[['xStart','xSensor','xAuto','xReset'][r],['xStop','xRun','xDone','xFault'][r],['qMotor','qLamp','qValve','qHorn'][r]],ce:r=>['%I0.1.'+r,'%M'+r,'%Q0.2.'+r],zel:r=>['I'+(r+1),'M'+(r+1),'Q'+(r+1)],
  cx:r=>['0.0'+r,'W0.0'+r,'100.0'+r],sys:r=>[['Start_PB','Box_Sensor','Auto_Mode','Reset_PB'][r],['Stop_PB','Motor_Run','Count_Done','Fault'][r],['Conveyor_Motor','Run_Lamp','Count_Lamp','Alarm_Horn'][r]]};
const SW27=[['EcoStruxure Machine Expert – Basic','#15803d',['M221 · TM221CE16R','Programming · Rung 0','TM3 I/O','Memory · %M'],'meb'],['EcoStruxure Machine Expert','#15803d',['Application','POU · PLC_PRG','Devices · M241','Task Configuration'],'me'],['EcoStruxure Control Expert','#166534',['Station · M580','Program · MAST','Config · rack','Variables'],'ce'],['Zelio Soft','#0f766e',['Zelio SR3B261BD','Ladder','Inputs I1–IB','Outputs Q1–QA'],'zel'],
  ['CX-Programmer','#1e3a8a',['CP1E-N40DR-A','Program · Section1','Symbols','IO Table'],'cx'],['Sysmac Studio','#1e40af',['NX102 · new_Controller_0','Programs · Program0','Global Variables','EtherCAT'],'sys']];
function g3Stage27(){const B=g3Base('#0b1220'),{T,S,cam,M,box,cyl,label}=B;cam.fov=30;cam.updateProjectionMatrix();B.hemi.intensity=.4;B.key.intensity=1.1;
  S.fog=new T.Fog('#0b1220',8,22);const fl=new T.Mesh(new T.PlaneGeometry(200,40),new T.MeshStandardMaterial({color:'#111827',roughness:.35,metalness:.3}));fl.rotation.x=-Math.PI/2;fl.position.x=30;fl.receiveShadow=true;S.add(fl);
  const spot=new T.SpotLight('#ffffff',14,12,.5,.6,1.2);S.add(spot,spot.target);const acc=new T.PointLight('#22c55e',5,6);S.add(acc);
  const ped=(x,z,r=.42,h=.42)=>{cyl(r,r+.03,h,M('#1f2937',{r:.3,m:.4}),x,h/2,z);const ring=new T.Mesh(new T.TorusGeometry(r+.005,.006,8,64),new T.MeshBasicMaterial({color:'#4ade80'}));ring.rotation.x=Math.PI/2;ring.position.set(x,h,z);S.add(ring);return h};
  const txt=(t,w,h,x,y,z,col='#cbd5e1',size=60)=>{const L=label(t,w,h,x,y,z,S,{size,color:col});L.rotation.x=-Math.PI/2;return L};
  const SC=3,I={};const halo=g=>{const bb=new T.Box3().setFromObject(g),sz=bb.getSize(new T.Vector3()),ct=bb.getCenter(new T.Vector3());const r=new T.Mesh(new T.RingGeometry(Math.max(sz.x,sz.z)*.62,Math.max(sz.x,sz.z)*.62+.025,64),new T.MeshBasicMaterial({color:'#4ade80',transparent:true,opacity:0}));r.rotation.x=-Math.PI/2;r.position.set(ct.x,bb.min.y+.003,ct.z);S.add(r);return r};
  const reg=(id,g,tag)=>{S.add(g);g.updateMatrixWorld(true);I[id]={g,r:halo(g),y0:g.position.y};if(tag){const bb=new T.Box3().setFromObject(g);txt(tag,.75,.08,(bb.min.x+bb.max.x)/2,.01,bb.max.z+.16)}return g};
  const dev=(id,key,x,y,z,o={})=>{const g=ep27dev(T,key,(o.s||1)*SC);g.position.set(x,y,z);return reg(id,g,o.tag)};
  const box2=(t,sub)=>{const g=new T.Group();const k=new T.Mesh(new T.BoxGeometry(.22,.27,.2),M('#64748b',{r:.5}));k.position.y=.135;k.castShadow=true;g.add(k);label(t,.21,.05,0,.2,.101,g,{size:42,color:'#f8fafc'});if(sub)label(sub,.2,.04,0,.13,.101,g,{size:34,color:'#e2e8f0'});return g};
  const lapScreens=SW27.map(([t,b,tr,io])=>cv24(T,'laptop',300,190,{title:t,bar:b,tree:tr,net:io==='me'||io==='sys',io:SEIO[io]}));
  const tube=(A,Bv,col)=>{if(![A.x,A.z,Bv.x,Bv.z].every(Number.isFinite))return{cu:{getPoint:()=>new T.Vector3()},mt:{},ps:[]};const cu=new T.CatmullRomCurve3([A,new T.Vector3(A.x,A.y,A.z+.25),new T.Vector3(Bv.x,Bv.y,Bv.z+.25),Bv]);const mt=new T.MeshStandardMaterial({color:col,emissive:col,emissiveIntensity:.2});S.add(new T.Mesh(new T.TubeGeometry(cu,50,.011,8),mt));const ps=[];for(let i=0;i<3;i++){const p=new T.Mesh(new T.SphereGeometry(.02,12,8),new T.MeshBasicMaterial({color:'#f8fafc'}));p.visible=false;S.add(p);ps.push(p)}return{cu,mt,ps}};
  const anc=g=>{const bb=new T.Box3().setFromObject(g);return new T.Vector3((bb.min.x+bb.max.x)/2,.33,bb.max.z+.04)};const links={};
  /* HOOK x=-14: brands talking Modbus to a Modicon PLC */
  const HX=-14;const hp=dev('h_m221','m221',HX,ped(HX,0,.45,.35),0,{tag:'MODICON'});[['Delta',-1.9],['Mitsubishi',-1.0],['Siemens',1.0],['Allen-Bradley',1.9]].forEach(([t,dx],i)=>{const b=box2(t,'Modbus');b.position.set(HX+dx,ped(HX+dx,.3,.25,.32),.3);reg('h_b'+i,b);links['hb'+i]=tube(anc(b),anc(hp),'#f59e0b')});
  /* SCHNEIDER LINEUP x=0 */
  const LX=0;[['s_plc','m221',-1.6,'MODICON'],['s_hmi','harmony',-.55,'HARMONY'],['s_drv','altivar',.45,'ALTIVAR'],['s_zel','zelio',1.4,'ZELIO']].forEach(([id,k,x,t])=>dev(id,k,LX+x,ped(LX+x,0,.4,.32),0,{tag:t}));
  /* SCHNEIDER LEVELS x=8 */
  const VX=8;dev('v_221','m221',VX-1.9,ped(VX-1.9,0,.36,.3),0,{tag:'M221'});dev('v_241','m241',VX-.95,ped(VX-.95,0,.3,.42),0,{tag:'M241'});dev('v_251','m251',VX-.35,ped(VX-.35,0,.25,.42),0,{tag:'M251'});dev('v_262','m262',VX+.2,ped(VX+.2,0,.25,.42),0,{tag:'M262'});dev('v_340','m340',VX+1.0,ped(VX+1.0,0,.45,.55),0,{tag:'M340'});dev('v_580','m580',VX+2.05,ped(VX+2.05,0,.55,.55),0,{tag:'M580'});
  /* HERO x=16 */
  const HX2=16,PH=ped(HX2,0,.6);const heroes={};
  const CO={m221:[['anchor_cpu','M221 nano PLC',-1],['anchor_tm3','TM3 I/O module',1],['anchor_inputs','Inputs · %I0.0',-1]],m580:[['anchor_cpu','M580 CPU',-1],['anchor_backplane','Ethernet backplane',1]],
    zelio:[['anchor_display','Zelio smart relay',1]],cp1e:[['anchor_in','Input · 0.00',-1],['anchor_out','Output · 100.00',1]],nx1p2:[['anchor_ethercat','EtherCAT port',-1],['anchor_ethernetip','EtherNet/IP port',1]],nx102:[['anchor_ethercat','EtherCAT port',-1],['anchor_ethernetip','EtherNet/IP port',1]],
    'omron-classics':[['anchor_relay','Relay',-1],['anchor_timer','Timer',-1],['anchor_tempctrl','Temperature controller',1],['anchor_sensor','Sensor',1]]};
  const mkHero=key=>{const w=new T.Group();const g=ep27dev(T,key,SC);g.position.y=PH;w.add(g);w.position.x=HX2;w.visible=false;S.add(w);w.g=g;const sz=g.size.clone().multiplyScalar(SC);w.hw=sz.x/2;w.hh=sz.y;
    const L=CO[key]||[],cnt={'-1':0,'1':0},tot={'-1':0,'1':0};L.forEach(c=>tot[c[2]]++);w.updateMatrixWorld(true);const inv=new T.Matrix4().copy(w.matrixWorld).invert();
    w.co=L.map(([node,t,side])=>{const n=g.node(node),p=new T.Vector3();if(n){n.updateMatrixWorld(true);n.getWorldPosition(p);p.applyMatrix4(inv)}const k=cnt[side]++,nn=tot[side];
      const ex=side*(w.hw+.04),ey=PH+w.hh*(nn<2?.6:(.88-.76*(k+.5)/nn)),ez=p.z+.06;
      const dot=new T.Mesh(new T.SphereGeometry(.009,12,8),new T.MeshBasicMaterial({color:'#facc15'}));dot.position.copy(p);const ln=new T.Line(new T.BufferGeometry().setFromPoints([p.clone(),new T.Vector3(ex,ey,ez)]),new T.LineBasicMaterial({color:'#facc15'}));
      const LS=Math.max(1,w.hw/.28),LW=.32*LS,cx=ex+side*(LW/2+.01);const lb=label(t,LW,.0675*LS,cx,ey,ez,S,{size:Math.min(44,Math.floor(1050/t.length)),color:'#fde68a'});S.remove(lb);const bg=new T.Mesh(new T.PlaneGeometry(LW+.015*LS,.045*LS),new T.MeshBasicMaterial({color:'#0f172a',transparent:true,opacity:.9}));bg.position.set(cx,ey,ez-.001);
      const grp=new T.Group();grp.add(dot,ln,bg,lb);grp.visible=false;w.add(grp);grp.bills=[bg,lb];return grp});heroes[key]=w;return w};
  ['m221','m580','quantum','premium','zelio','omron-classics','cp1e','cp2e','cj2','nx1p2','nx102','nj'].forEach(mkHero);
  /* OLD x=24: Quantum / Premium -> M580 */
  const OX=24;dev('o_q','quantum',OX-1.25,ped(OX-1.25,0,.6,.35),0,{tag:'QUANTUM'});dev('o_p','premium',OX,ped(OX,0,.6,.35),0,{tag:'PREMIUM'});dev('o_580','m580',OX+1.25,ped(OX+1.25,0,.55,.35),0,{tag:'M580'});
  /* SOFTWARE x=32 */
  const SX=32;ped(SX,0,.6,.35);const lap=new T.Group();lap.position.set(SX,.35,0);S.add(lap);{const b=new T.Mesh(new T.BoxGeometry(.9,.03,.6),M('#2a2c30',{r:.4,m:.3}));b.position.y=.015;lap.add(b);const kb=new T.Mesh(new T.PlaneGeometry(.78,.3),M('#18191c',{r:.7}));kb.rotation.x=-Math.PI/2;kb.position.set(0,.031,.05);lap.add(kb)}
  const lid=new T.Group();lid.position.set(0,.03,-.29);lid.rotation.x=-.18;lap.add(lid);{const lb=new T.Mesh(new T.BoxGeometry(.9,.58,.02),M('#2a2c30',{r:.4,m:.3}));lb.position.y=.29;lid.add(lb)}const scr=new T.Mesh(new T.PlaneGeometry(.86,.545),new T.MeshBasicMaterial({map:lapScreens[0]}));scr.position.set(0,.29,.011);lid.add(scr);
  /* SCHNEIDER NETWORK x=40 */
  const NX=40;const n580=dev('n_580','m580',NX-.4,ped(NX-.4,0,.5,.32),0);const nh=dev('n_hmi','harmony',NX-1.6,ped(NX-1.6,0,.35,.32),0);const na=dev('n_atv','altivar',NX+.75,ped(NX+.75,0,.3,.32),0);const n241=dev('n_241','m241',NX+1.6,ped(NX+1.6,0,.3,.32),0);const nob=box2('OLD MACHINE','serial');nob.position.set(NX+2.5,ped(NX+2.5,0,.3,.32),0);reg('n_old',nob);
  links.tcp1=tube(anc(n580),anc(nh),'#22c55e');links.tcp2=tube(anc(n580),anc(na),'#22c55e');links.ser=tube(anc(n241),anc(nob),'#f59e0b');links.can=tube(anc(na),anc(n241),'#a855f7');
  /* OMRON CLASSICS x=48 is a hero; OMRON LEVELS x=56 */
  const OL=56;dev('w_cp1e','cp1e',OL-1.9,ped(OL-1.9,0,.38,.3),0,{tag:'CP1E'});dev('w_cp2e','cp2e',OL-1.05,ped(OL-1.05,0,.34,.3),0,{tag:'CP2E'});dev('w_cj2','cj2',OL-.1,ped(OL-.1,0,.45,.42),0,{tag:'CJ2'});dev('w_nx1','nx1p2',OL+.8,ped(OL+.8,0,.38,.55),0,{tag:'NX1P2'});dev('w_nx102','nx102',OL+1.5,ped(OL+1.5,0,.25,.55),0,{tag:'NX102'});dev('w_nj','nj',OL+2.15,ped(OL+2.15,0,.32,.55),0,{tag:'NJ'});
  /* OMRON NETWORK x=64 */
  const ON=64;const o102=dev('m_102','nx102',ON-.5,ped(ON-.5,0,.35,.32),0);const osv=dev('m_sv','omron-servo',ON+.6,ped(ON+.6,0,.4,.32),0);const onx=dev('m_nx1','nx1p2',ON-1.6,ped(ON-1.6,0,.38,.32),0);
  links.ecat=tube(anc(o102),anc(osv),'#06b6d4');links.eip=tube(anc(o102),anc(onx),'#22c55e');
  const step=(k,tl,d)=>k?k.reduce((a,b)=>tl>=b[0]?b[1]:a,d):d;let heroT=0,heroCur='';
  return{B,update(tl,e){if(!S.environment){const en=g3Env();if(en)S.environment=en}S.environmentIntensity=.25;
    const hid=step(e.hero,tl,'');if(hid!==heroCur){heroCur=hid;heroT=(e.hero||[]).reduce((a,b)=>tl>=b[0]?b[0]:a,0)}
    Object.entries(heroes).forEach(([id,w])=>{const on=id===hid;w.visible=on;if(!on)return;const k=Math.min(1,(tl-heroT)/.7),ez=1-Math.pow(1-k,3);w.position.y=(1-ez)*-.25;w.rotation.y=(1-ez)*-.9+.1*Math.sin((tl-heroT)*.35);
      const mj=e.modJoin&&e.modJoin[id]?e20u(e.modJoin[id],tl):1;if(id==='m221')w.g.mods.forEach((m,i)=>{if(m)m.position.x=m.userData.p0.x+(1-mj)*.05*(i+1)});
      const cq=(e.coT&&e.coT[id])||[];w.co.forEach((g,i)=>{g.visible=cq.some(([t,j])=>j===i&&tl>=t);g.bills.forEach(b=>b.quaternion.copy(cam.quaternion).premultiply(w.quaternion.clone().invert()))})});
    const hl=step(e.hl,tl,'');Object.entries(I).forEach(([k,o])=>{const on=hl.split(',').includes(k);o.r.material.opacity=on?.9:0;o.g.position.y=o.y0+(on?.02+.008*Math.sin(tl*5):0)});
    const nl=step(e.net,tl,'');Object.entries(links).forEach(([k,o])=>{const on=nl.split(',').includes(k);o.mt.emissiveIntensity=on?1.2:.15;o.ps.forEach((p,i)=>{p.visible=on;if(on)p.position.copy(o.cu.getPoint((tl*.5+i/3)%1))})});
    scr.material.map=lapScreens[step(e.sw,tl,0)];
    g3camKeys(cam,e.cam||[[0,0,1.2,2.6,0,.75,0]],tl);spot.position.set(cam.position.x+.5,3.2,1.6);spot.target.position.set(cam.position.x,.6,0);acc.position.set(cam.position.x-1.2,1.2,-1)}}}
G3_BUILD.stage27=g3Stage27;
/*EP27STAGEE*/
