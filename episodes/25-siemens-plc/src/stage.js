/*EP25STAGE*/
function ep25dev(T,key,SC){const src=window.EP25G&&window.EP25G[key];const w=new T.Group();if(!src)return w;const g=src.clone(true);
  const dark=/^s7-(300|1500)/.test(key);g.traverse(o=>{if(o.isMesh){o.material=o.material.clone();o.castShadow=o.receiveShadow=true;const m=o.material;if(/^led_/.test(m.name||''))m.emissiveIntensity=2.2;else if(dark&&m.color&&!m.map&&!/purple|profibus|screen|display|lcd|copper|silver|rail|key/i.test(m.name||'')){const c=m.color,l=(c.r+c.g+c.b)/3,sat=Math.max(c.r,c.g,c.b)-Math.min(c.r,c.g,c.b);if(l>.18&&sat<.12)c.setRGB(.035,.042,.05)}}});
  w.add(g);g.updateMatrixWorld(true);const bb=new T.Box3().setFromObject(g),c=bb.getCenter(new T.Vector3());g.position.set(-c.x,-bb.min.y,-c.z);w.scale.setScalar(SC);w.dev=g;w.size=bb.getSize(new T.Vector3());
  w.node=n=>{let r=null;g.traverse(o=>{if(!r&&o.name===n)r=o});return r};return w}
function motor25(T,SC){const g=new T.Group(),B=new T.MeshStandardMaterial({color:'#3f6f8f',roughness:.45,metalness:.3}),S=new T.MeshStandardMaterial({color:'#c7ccd2',metalness:.8,roughness:.3});
  const body=new T.Mesh(new T.CylinderGeometry(.045,.045,.13,32),B);body.rotation.x=Math.PI/2;body.position.y=.055;g.add(body);for(let i=0;i<10;i++){const f=new T.Mesh(new T.BoxGeometry(.006,.1,.11),B);const a=i/10*Math.PI*2;f.position.set(Math.cos(a)*.045,.055+Math.sin(a)*.045,0);f.rotation.z=a;g.add(f)}
  const sh=new T.Mesh(new T.CylinderGeometry(.008,.008,.04,16),S);sh.rotation.x=Math.PI/2;sh.position.set(0,.055,.085);g.add(sh);const tb=new T.Mesh(new T.BoxGeometry(.05,.03,.05),B);tb.position.set(0,.11,0);g.add(tb);const ft=new T.Mesh(new T.BoxGeometry(.1,.012,.11),B);ft.position.y=.006;g.add(ft);
  g.traverse(o=>{if(o.isMesh)o.castShadow=true});g.scale.setScalar(SC);return g}
const SW25=[['TIA Portal V20','#0e7490',['Project','PLC · STEP 7','HMI · WinCC','Devices & networks']],['TIA Portal · WinCC','#0e7490',['Project','HMI screens','KTP700 Basic','Tags'],'hmi'],['SIMATIC Manager · STEP 7 V5','#475569',['S7-300 station','CPU 315-2 PN/DP','Blocks · OB1','Hardware']],['LOGO! Soft Comfort','#166534',['Diagram','Inputs I1–I8','Timers','Outputs Q1–Q4']],['STEP 7-Micro/WIN SMART','#7c2d12',['Project','Main · OB1','S7-200 SMART','System block']],['TIA Portal · Migration','#0e7490',['Old STEP 7 project','→ Migrate','→ S7-1500','Compile']]];
function g3Stage25(){const B=g3Base('#0b1220'),{T,S,cam,M,box,cyl,label}=B;cam.fov=30;cam.updateProjectionMatrix();B.hemi.intensity=.35;B.key.intensity=1.0;
  S.fog=new T.Fog('#0b1220',8,22);const fl=new T.Mesh(new T.PlaneGeometry(160,40),new T.MeshStandardMaterial({color:'#111827',roughness:.35,metalness:.3}));fl.rotation.x=-Math.PI/2;fl.position.x=20;fl.receiveShadow=true;S.add(fl);
  const spot=new T.SpotLight('#ffffff',12,12,.5,.6,1.2);S.add(spot,spot.target);const teal=new T.PointLight('#14b8a6',6,6);S.add(teal);
  const ped=(x,z,r=.42,h=.42)=>{cyl(r,r+.03,h,M('#1f2937',{r:.3,m:.4}),x,h/2,z);const ring=new T.Mesh(new T.TorusGeometry(r+.005,.006,8,64),new T.MeshBasicMaterial({color:'#2dd4bf'}));ring.rotation.x=Math.PI/2;ring.position.set(x,h,z);S.add(ring);return h};
  const txt=(t,w,h,x,y,z,col='#cbd5e1',size=60)=>{const L=label(t,w,h,x,y,z,S,{size,color:col});L.rotation.x=-Math.PI/2;return L};
  const SC=3,I={};const halo=g=>{const bb=new T.Box3().setFromObject(g),sz=bb.getSize(new T.Vector3()),ct=bb.getCenter(new T.Vector3());const r=new T.Mesh(new T.RingGeometry(Math.max(sz.x,sz.z)*.62,Math.max(sz.x,sz.z)*.62+.025,64),new T.MeshBasicMaterial({color:'#2dd4bf',transparent:true,opacity:0}));r.rotation.x=-Math.PI/2;r.position.set(ct.x,bb.min.y+.003,ct.z);S.add(r);return r};
  const reg=(id,g,tag)=>{S.add(g);g.updateMatrixWorld(true);I[id]={g,r:halo(g),y0:g.position.y};if(tag){const bb=new T.Box3().setFromObject(g);txt(tag,.7,.08,(bb.min.x+bb.max.x)/2,.01,bb.max.z+.16)}return g};
  const dev=(id,key,x,y,z,o={})=>{const g=ep25dev(T,key,(o.s||1)*SC);g.position.set(x,y,z);if(o.ry)g.rotation.y=o.ry;return reg(id,g,o.tag)};
  const rail=M('#b8bec6',{m:.85,r:.3});
  /* HOOK x=-14 : old machine vs new machine, laptop between */
  const HX=-14,ENC=M('#c8ccd2',{r:.5,m:.3});[[-1.05,'OLD MACHINE'],[1.05,'NEW MACHINE']].forEach(([dx,t])=>{const x=HX+dx;box(1.2,1.5,.05,ENC,x,.95,-.5);[-1,1].forEach(s=>box(.05,1.5,.45,ENC,x+s*.6,.95,-.27));box(1.2,.05,.45,ENC,x,1.7,-.27);box(1.2,.05,.45,ENC,x,.2,-.27);box(1.1,1.4,.02,M('#eef2f6',{r:.6}),x,.95,-.47);box(1.05,.035,.01,rail,x,.95,-.455);txt(t,.9,.09,x,.01,.25)});
  dev('h_old','s7-300',HX-1.05,.62,-.46+.25,{s:1});dev('h_new','s7-1500',HX+1.05,.62,-.46+.25,{s:1});
  const lapH=new T.Group();lapH.position.set(HX,.0,.55);S.add(lapH);{const tb=new T.Mesh(new T.BoxGeometry(.9,.6,.5),M('#334155',{r:.6}));tb.position.y=.3;lapH.add(tb)}
  const mkLap=(par,y)=>{const b=new T.Mesh(new T.BoxGeometry(.6,.02,.4),M('#2a2c30',{r:.4,m:.3}));b.position.y=y+.01;par.add(b);const lid=new T.Group();lid.position.set(0,y+.02,-.19);lid.rotation.x=-.2;par.add(lid);const lb=new T.Mesh(new T.BoxGeometry(.6,.38,.015),M('#2a2c30',{r:.4,m:.3}));lb.position.y=.19;lid.add(lb);const scr=new T.Mesh(new T.PlaneGeometry(.57,.355),new T.MeshBasicMaterial({color:'#fff'}));scr.position.set(0,.19,.008);lid.add(scr);return scr};
  const errTex=cv24(T,'laptop',300,190,{title:'TIA Portal',bar:'#0e7490',tree:['Open project…','S7-300 project','⚠ Cannot open','Migration needed'],net:1,io:r=>['%I0.'+r,'%M0.'+r,'%Q0.'+r]});const scrH=mkLap(lapH,.6);scrH.material.map=errTex;
  /* LINEUP x=0 : SIMATIC PLC, SIMATIC HMI, SINAMICS drive, SIMOTICS motor, SIRIUS contactor */
  const LX=0;[['l_plc','s7-1200',-1.7,'SIMATIC PLC'],['l_hmi','hmi-ktp700',-.75,'SIMATIC HMI'],['l_drv','g120',.2,'SINAMICS'],['l_sir','sirius-3rt2',1.75,'SIRIUS']].forEach(([id,k,x,t])=>{const h=ped(LX+x,0,.36,.32);dev(id,k,LX+x,h,0,{tag:t})});
  const mt=motor25(T,SC);mt.position.set(LX+1.0,ped(LX+1.0,0,.32,.32),0);mt.rotation.y=-.5;reg('l_mot',mt,'SIMOTICS');
  /* LEVELS x=8 */
  const VX=8;dev('v_logo','logo8',VX-1.45,ped(VX-1.45,0,.32,.3),0,{tag:'LOGO!'});dev('v_1200','s7-1200',VX-.4,ped(VX-.4,0,.42,.45),0,{tag:'S7-1200'});
  {const h=ped(VX+1.05,0,.62,.6);dev('v_1500','s7-1500',VX+.8,h,0,{});const io=ep25dev(T,'s7-1500-io',SC);io.position.set(VX+.8+.111*SC+.0,h,0);S.add(io);txt('S7-1500',.7,.08,VX+1.0,.01,.75)}
  /* HERO pedestal x=16 */
  const HX2=16,PH=ped(HX2,0,.55);const heroes={};
  const CO={logo8:[['lcd','Display',-1],['cursor_key','Keys',1],['terminal_row','Inputs',1],['terminal_row.001','Outputs (relay)',1]],
    's7-1200':[['rj45_recess','Ethernet (PROFINET) port',-1],['led_0','RUN / ERROR / MAINT',1],['led_io.004','I/O status LEDs',1]],
    's7-1200g2':[['led_0.003','Status LEDs',-1],['rj45_recess.001','2 × Ethernet ports',1]],
    's7-1500':[['display','Front display',1],['display_key.003','Keys · error check',1],['rj45_key.003','PROFINET ports',-1]],
    's7-300':[['mode_switch','Mode switch',1],['profibus_connector','PROFIBUS DP plug',-1]],
    's7-200smart':[['rj45_recess','Ethernet port',-1]],
    et200sp:[['im_face','Interface module (IM)',-1],['io_slice.001','Slim I/O modules',1]]};
  const mkHero=key=>{const w=new T.Group();const g=ep25dev(T,key,SC);g.position.y=PH;w.add(g);w.position.x=HX2;w.visible=false;S.add(w);w.g=g;const sz=g.size.clone().multiplyScalar(SC);w.hw=sz.x/2;w.hh=sz.y;
    if(key==='s7-1500'){const io=ep25dev(T,'s7-1500-io',SC);io.position.set(.111*SC,PH,0);w.add(io)}
    const L=CO[key]||[],cnt={'-1':0,'1':0},tot={'-1':0,'1':0};L.forEach(c=>tot[c[2]]++);w.updateMatrixWorld(true);const inv=new T.Matrix4().copy(w.matrixWorld).invert();
    w.co=L.map(([node,t,side])=>{const n=g.node(node);const p=new T.Vector3();if(n){n.updateMatrixWorld(true);new T.Box3().setFromObject(n).getCenter(p);p.applyMatrix4(inv)}const k=cnt[side]++,nn=tot[side];
      const ex=side*(w.hw+.04)+(key==='s7-1500'&&side>0?.111*SC:0),ey=PH+w.hh*(nn<2?.6:(.88-.76*(k+.5)/nn)),ez=p.z+.06;
      const dot=new T.Mesh(new T.SphereGeometry(.009,12,8),new T.MeshBasicMaterial({color:'#facc15'}));dot.position.copy(p);const ln=new T.Line(new T.BufferGeometry().setFromPoints([p.clone(),new T.Vector3(ex,ey,ez)]),new T.LineBasicMaterial({color:'#facc15'}));
      const LW=.32,cx=ex+side*(LW/2+.01);const lb=label(t,LW,.0675,cx,ey,ez,S,{size:Math.min(44,Math.floor(1050/t.length)),color:'#fde68a'});S.remove(lb);const bg=new T.Mesh(new T.PlaneGeometry(LW+.015,.045),new T.MeshBasicMaterial({color:'#0f172a',transparent:true,opacity:.9}));bg.position.set(cx,ey,ez-.001);
      const grp=new T.Group();grp.add(dot,ln,bg,lb);grp.visible=false;w.add(grp);grp.bills=[bg,lb];return grp});heroes[key]=w;return w};
  ['logo8','s7-1200','s7-1200g2','s7-1500','s7-300','s7-200smart','et200sp'].forEach(mkHero);
  /* S7-1200 assembly x=22 : CM | CPU | SM slide together */
  const AX=22;ped(AX,0,.75,.35);box(1.5,.035,.012,rail,AX,.35+.15,-.12);const smg=ep25dev(T,'s7-1200-sm',SC);smg.position.set(AX,.35,0);S.add(smg);const cpuA=ep25dev(T,'s7-1200',SC);cpuA.position.set(AX-.02*SC,.35,0);S.add(cpuA);
  const smParts=[];smg.dev.traverse(o=>{if(o.parent&&o.parent.name==='s7-1200-sm'&&!/rail/.test(o.name))smParts.push(o)});smParts.forEach(o=>{o.userData.x0=o.position.x});
  /* ET200SP distributed x=30: PLC in panel, station in field, cable */
  const EX=30;dev('e_plc','s7-1500',EX-1.0,ped(EX-1.0,0,.5,.4),0,{tag:'PLC (panel)'});dev('e_io','et200sp',EX+.9,ped(EX+.9,0,.4,.3),0,{tag:'ET 200SP (field)'});
  const eA=new T.Vector3(EX-1.0+.05,.42,.38),eB=new T.Vector3(EX+.75,.32,.3),eCu=new T.CatmullRomCurve3([eA,new T.Vector3(EX-.6,.05,.7),new T.Vector3(EX+.3,.05,.7),eB]);const eMat=new T.MeshStandardMaterial({color:'#22c55e',emissive:'#22c55e',emissiveIntensity:.3});const eTube=new T.Mesh(new T.TubeGeometry(eCu,60,.013,8),eMat);S.add(eTube);const ePs=[0,1,2].map(()=>{const p=new T.Mesh(new T.SphereGeometry(.022,12,8),new T.MeshBasicMaterial({color:'#bbf7d0'}));S.add(p);return p});
  /* OLD GEN x=38 */
  const OX=38;dev('o_300','s7-300',OX-.55,ped(OX-.55,0,.55,.4),0,{tag:'S7-300'});dev('o_smart','s7-200smart',OX+.75,ped(OX+.75,0,.42,.35),0,{tag:'S7-200 SMART'});
  /* SOFTWARE x=46 */
  const SX=46;ped(SX,0,.6,.35);const lap=new T.Group();lap.position.set(SX,.35,0);S.add(lap);{const b=new T.Mesh(new T.BoxGeometry(.9,.03,.6),M('#2a2c30',{r:.4,m:.3}));b.position.y=.015;lap.add(b);const kb=new T.Mesh(new T.PlaneGeometry(.78,.3),M('#18191c',{r:.7}));kb.rotation.x=-Math.PI/2;kb.position.set(0,.031,.05);lap.add(kb)}
  const lid=new T.Group();lid.position.set(0,.03,-.29);lid.rotation.x=-.18;lap.add(lid);{const lb=new T.Mesh(new T.BoxGeometry(.9,.58,.02),M('#2a2c30',{r:.4,m:.3}));lb.position.y=.29;lid.add(lb)}
  const SIO=r=>['%I0.'+r,'%M0.'+r,'%Q0.'+r],LIO=r=>['I'+(r+1),'M'+(r+1),'Q'+(r+1)],S200=r=>['I0.'+r,'M0.'+r,'Q0.'+r];const SWT=SW25.map(([t,b,tr,md],i)=>cv24(T,'laptop',300,190,{title:t,bar:b,tree:tr,mode:md,net:1,io:i===3?LIO:i===4?S200:i===2?S200:SIO}));const scr=new T.Mesh(new T.PlaneGeometry(.86,.545),new T.MeshBasicMaterial({map:SWT[0]}));scr.position.set(0,.29,.011);lid.add(scr);
  /* NETWORK x=54 */
  const NX=54,nd={};nd.n_hmi=dev('n_hmi','hmi-ktp700',NX-1.7,ped(NX-1.7,0,.4,.32),0);nd.n_plc=dev('n_plc','s7-1500',NX-.55,ped(NX-.55,0,.45,.32),0);nd.n_io=dev('n_io','et200sp',NX+.5,ped(NX+.5,0,.35,.32),0);nd.n_300=dev('n_300','s7-300',NX+1.55,ped(NX+1.55,0,.45,.32),0);nd.n_drv=dev('n_drv','g120',NX+2.6,ped(NX+2.6,0,.32,.32),0);
  const ob=new T.Group();{const k=new T.Mesh(new T.BoxGeometry(.21,.27,.2),M('#64748b',{r:.5}));k.position.y=.135;k.castShadow=true;ob.add(k);label('OTHER BRAND',.2,.05,0,.2,.101,ob,{size:44,color:'#f8fafc'});label('Modbus device',.2,.04,0,.13,.101,ob,{size:36,color:'#e2e8f0'})}ob.position.set(NX+3.5,ped(NX+3.5,0,.3,.32),0);nd.n_ob=reg('n_ob',ob);
  const anc=id=>{const bb=new T.Box3().setFromObject(nd[id]);return new T.Vector3((bb.min.x+bb.max.x)/2,.33,bb.max.z+.04)};
  const LK={pn1:['n_plc','n_hmi','#22c55e'],pn2:['n_plc','n_io','#22c55e'],dp:['n_300','n_io','#a855f7'],mb1:['n_drv','n_ob','#f59e0b']},links={};
  Object.entries(LK).forEach(([k,[a,b,col]])=>{const A=anc(a),Bv=anc(b);const cu=new T.CatmullRomCurve3([A,new T.Vector3(A.x,.33,A.z+.25),new T.Vector3(Bv.x,.33,Bv.z+.25),Bv]);const mt=new T.MeshStandardMaterial({color:col,emissive:col,emissiveIntensity:.2});S.add(new T.Mesh(new T.TubeGeometry(cu,50,.011,8),mt));const ps=[];for(let i=0;i<3;i++){const p=new T.Mesh(new T.SphereGeometry(.02,12,8),new T.MeshBasicMaterial({color:'#f8fafc'}));p.visible=false;S.add(p);ps.push(p)}links[k]={cu,mt,ps}});
  const step=(k,tl,d)=>k?k.reduce((a,b)=>tl>=b[0]?b[1]:a,d):d;let heroT=0,heroCur='';
  return{B,update(tl,e){if(!S.environment){const en=g3Env();if(en)S.environment=en}S.environmentIntensity=.22;
    const hid=step(e.hero,tl,'');if(hid!==heroCur){heroCur=hid;heroT=(e.hero||[]).reduce((a,b)=>tl>=b[0]?b[0]:a,0)}
    Object.entries(heroes).forEach(([id,w])=>{const on=id===hid;w.visible=on;if(!on)return;const k=Math.min(1,(tl-heroT)/.7),ez=1-Math.pow(1-k,3);w.position.y=(1-ez)*-.25;w.rotation.y=(1-ez)*-.9+.1*Math.sin((tl-heroT)*.35);
      const fl=w.g.node('flap');if(fl){fl.rotation.y=0}
      const cq=(e.coT&&e.coT[id])||[];w.co.forEach((g,i)=>{g.visible=cq.some(([t,j])=>j===i&&tl>=t);g.bills.forEach(b=>b.quaternion.copy(cam.quaternion).premultiply(w.quaternion.clone().invert()))})});
    const hl=step(e.hl,tl,'');Object.entries(I).forEach(([k,o])=>{const on=hl.split(',').includes(k);o.r.material.opacity=on?.9:0;o.g.position.y=o.y0+(on?.02+.008*Math.sin(tl*5):0)});
    const sj=e.smJoin?e20u(e.smJoin,tl):1;smParts.forEach(o=>{const L=o.userData.x0<0?-1:1;o.position.x=o.userData.x0+L*(1-sj)*60});
    const eo=step(e.eNet,tl,0);eMat.emissiveIntensity=eo?1.1:.2;ePs.forEach((p,i)=>{p.visible=!!eo;if(eo)p.position.copy(eCu.getPoint((tl*.45+i/3)%1))});
    const nl=step(e.net,tl,'');Object.entries(links).forEach(([k,o])=>{const on=nl.split(',').includes(k);o.mt.emissiveIntensity=on?1.2:.15;o.ps.forEach((p,i)=>{p.visible=on;if(on)p.position.copy(o.cu.getPoint((tl*.5+i/3)%1))})});
    scr.material.map=SWT[step(e.sw,tl,0)];
    g3camKeys(cam,e.cam||[[0,0,1.2,2.6,0,.75,0]],tl);spot.position.set(cam.position.x+.5,3.2,1.6);spot.target.position.set(cam.position.x,.6,0);teal.position.set(cam.position.x-1.2,1.2,-1)}}}
G3_BUILD.stage25=g3Stage25;
/*EP25STAGEE*/
