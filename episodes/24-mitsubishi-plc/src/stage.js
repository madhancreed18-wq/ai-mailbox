/*EP24STAGE*/
const FXT=['L','N','⏚','S/S','0V','24V','X0','X1','X2','X3','X4','X5','X6','X7','X10','X11','X12','X13','X14','X15','X16','X17'],FXB=['COM0','Y0','Y1','Y2','Y3','COM1','Y4','Y5','Y6','Y7','COM2','Y10','Y11','Y12','Y13','COM3','Y14','Y15','Y16','Y17'];
const DV24SPEC={
 fx5u:{w:150,h:90,d:83,tb:16,col:'#e8e7e2',flap:24,faces:[{fn:'tband',v:{labels:FXT},y0:0,fh:16,band:1},{fn:'tband',v:{labels:FXB,bot:1},y0:74,fh:16,band:1},{fn:'fx5u',y0:16,fh:58,crop:[24,150]},{fn:'fx5uIn',x0:0,y0:16,fw:24,fh:58}]},
 fx5s:{w:100,h:90,d:79,tb:16,col:'#e8e7e2',faces:[{fn:'tband',v:{labels:FXT.slice(0,4).concat(FXT.slice(6))},y0:0,fh:16,band:1},{fn:'tband',v:{labels:['24V','0V'].concat(FXB.slice(0,13)),bot:1},y0:74,fh:16,band:1},{fn:'fx5s',y0:16,fh:58}]},
 fx5uj:{w:95,h:90,d:83,tb:16,col:'#e8e7e2',faces:[{fn:'tband',v:{labels:FXT.slice(0,4).concat(FXT.slice(6,20))},y0:0,fh:16,band:1},{fn:'tband',v:{labels:['24V','0V'].concat(FXB.slice(0,12)),bot:1},y0:74,fh:16,band:1},{fn:'fx5uj',y0:16,fh:58}]},
 fx5uc:{w:42.1,h:90,d:89.1,col:'#3a3d42',faces:[{fn:'fx5uc',y0:0,fh:90}]},
 fx3u:{w:150,h:90,d:86,tb:16,col:'#e2e1db',faces:[{fn:'tband',v:{labels:FXT,col:'#e2e1db'},y0:0,fh:16,band:1},{fn:'tband',v:{labels:FXB,bot:1,col:'#e2e1db'},y0:74,fh:16,band:1},{fn:'fx3',v:{model:'FX3U-32M',big:1},y0:16,fh:58}]},
 fx3g:{w:90,h:90,d:86,tb:16,col:'#e2e1db',faces:[{fn:'tband',v:{labels:FXT.slice(0,4).concat(FXT.slice(6,16)),col:'#e2e1db'},y0:0,fh:16,band:1},{fn:'tband',v:{labels:FXB.slice(0,11),bot:1,col:'#e2e1db'},y0:74,fh:16,band:1},{fn:'fx3',v:{model:'FX3G-24M',pw:.36,ix:60,n:14},y0:16,fh:58}]},
 got:{w:189,h:142,d:8,rear:[175,128,40],col:'#1a1b1e',faces:[{fn:'got',y0:0,fh:142}]},
 goc:{w:177,h:127.8,d:4,rear:[164.6,105.6,49.2],col:'#1a1b1e',faces:[{fn:'goc',y0:0,fh:127.8}],back:{fn:'gocRear'}},
 fre:{w:68,h:128,d:132.5,col:'#e3e2de',faces:[{fn:'fre',y0:0,fh:128}]},
 mrj5:{w:40,h:168,d:135,col:'#1b1c1f',faces:[{fn:'mrj5',y0:0,fh:168}]}};
/* modules for L / Q / iQ-R */
const MOD24={l:{h:90,d:95,col:'#e9e9e5',list:[['L61P',45,{kind:'ps'}],['L02CPU',70,{kind:'cpu',io40:1}],['LX40C6',28.5,{kind:'io',tag:'IN 16'}],['LY10R2',28.5,{kind:'io',tag:'OUT 16',out:1}],['LX40C6',28.5,{kind:'io',tag:'IN 16'}],['L6EC',13,{kind:'end'}]]},
 q:{h:98,d:90,col:'#ebebe7',base:[245,98,20],list:[['Q61P',55.2,{kind:'ps'}],['Q03UDVCPU',27.4,{kind:'cpu',leds:['MODE','RUN','ERR','USER','BAT','BOOT']}],['QX40',27.4,{kind:'io',tag:'IN'}],['QX40',27.4,{kind:'io',tag:'IN'}],['QY10',27.4,{kind:'io',tag:'OUT',out:1}],['QY10',27.4,{kind:'io',tag:'OUT',out:1}],['Q64AD',27.4,{kind:'io',tag:'A/D'}]]},
 r:{h:106,d:110,col:'#e4e4e0',strip:'#4b5563',stripTxt:'#f8fafc',base:[245,106,20],list:[['R61P',55.2,{kind:'ps'}],['R04CPU',27.8,{kind:'cpu',leds:['READY','ERROR','PROG','USER','BAT','CARD'],disp:1}],['RX40C7',27.8,{kind:'io',tag:'IN'}],['RX40C7',27.8,{kind:'io',tag:'IN'}],['RY10R2',27.8,{kind:'io',tag:'OUT',out:1}],['RJ71EN71',27.8,{kind:'lan'}],['RD75P4',27.8,{kind:'io',tag:'MOTION'}]]}};
function cv24(T,fn,fw,fh,v){const c=document.createElement('canvas');c.width=Math.round(fw*12);c.height=Math.round(fh*12);DV24[fn](c.getContext('2d'),c.width,c.height,v||{});const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
function mk24(T,id){const sp=DV24SPEC[id],g=new T.Group(),m=v=>v/1000,mat=new T.MeshStandardMaterial({color:sp.col,roughness:.55});
  const bx=(w,h,d,x,y,z,mt=mat)=>{const k=new T.Mesh(new T.BoxGeometry(m(w),m(h),m(d)),mt);k.position.set(m(x),m(y),m(z));k.castShadow=k.receiveShadow=true;g.add(k);return k};
  const bandD=sp.d-10;if(sp.tb){bx(sp.w,sp.h-2*sp.tb,sp.d,0,sp.h/2,0);bx(sp.w,sp.tb,bandD,0,sp.tb/2,-5);bx(sp.w,sp.tb,bandD,0,sp.h-sp.tb/2,-5)}else bx(sp.w,sp.h,sp.d,0,sp.h/2,0);
  if(sp.rear){const[rw,rh,rd]=sp.rear;bx(rw,rh,rd,0,sp.h/2,-sp.d/2-rd/2,new T.MeshStandardMaterial({color:'#2a2c30',roughness:.6}));if(sp.back){const t=cv24(T,sp.back.fn,rw,rh);const p=new T.Mesh(new T.PlaneGeometry(m(rw),m(rh)),new T.MeshStandardMaterial({map:t,roughness:.5}));p.rotation.y=Math.PI;p.position.set(0,m(sp.h/2),m(-sp.d/2-rd-.3));g.add(p)}}
  sp.faces.forEach(f=>{const x0=f.x0||0,fw=f.fw||sp.w,t=cv24(T,f.fn,fw,f.fh,f.v);let pw=fw,px=x0;if(f.crop){t.repeat.x=(f.crop[1]-f.crop[0])/fw;t.offset.x=f.crop[0]/fw;pw=f.crop[1]-f.crop[0];px=f.crop[0]}
    const p=new T.Mesh(new T.PlaneGeometry(m(pw),m(f.fh)),new T.MeshStandardMaterial({map:t,roughness:.5}));p.position.set(m(px+pw/2-sp.w/2),m(sp.h-f.y0-f.fh/2),m((f.band?sp.d/2-10:sp.d/2)+.25));g.add(p)});
  if(sp.flap){const pv=new T.Group();pv.position.set(m(-sp.w/2),m(sp.h/2),m(sp.d/2+.4));const fl=new T.Mesh(new T.BoxGeometry(m(sp.flap),m(sp.h-2*sp.tb),m(1.6)),new T.MeshStandardMaterial({color:'#e4e3de',roughness:.5}));fl.position.set(m(sp.flap/2),0,m(.8));fl.castShadow=true;pv.add(fl);g.add(pv);g.flap=pv}
  if(sp.tb||id==='fx5uc'){[-.3,.3].forEach(k=>bx(12,4,8,k*sp.w,-2,sp.d/2-14,new T.MeshStandardMaterial({color:'#d4d3ce'})))}
  g.sp=sp;return g}
function mkMod24(T,fam,name,w,v){const F=MOD24[fam],g=new T.Group(),m=x=>x/1000;const k=new T.Mesh(new T.BoxGeometry(m(w-.6),m(F.h),m(F.d)),new T.MeshStandardMaterial({color:v.kind==='io'||v.kind==='ps'?F.col:F.col,roughness:.55}));k.position.y=m(F.h/2);k.castShadow=k.receiveShadow=true;g.add(k);
  const t=cv24(T,'mod',w-.6,F.h,{...v,name,col:F.col,strip:F.strip,stripTxt:F.stripTxt});const p=new T.Mesh(new T.PlaneGeometry(m(w-.6),m(F.h)),new T.MeshStandardMaterial({map:t,roughness:.5}));p.position.set(0,m(F.h/2),m(F.d/2+.25));g.add(p);g.w=w;return g}
function rack24(T,fam,SC){const F=MOD24[fam],g=new T.Group(),mods=[];let base=null;const tot=F.list.reduce((a,b)=>a+b[1],0);let x=-tot/2;
  if(F.base){const[bw,bh,bd]=F.base;base=new T.Mesh(new T.BoxGeometry(bw/1000,bh/1000+.012,bd/1000),new T.MeshStandardMaterial({color:'#9aa1a9',roughness:.5,metalness:.3}));base.position.set(0,bh/2000,-F.d/2000-bd/2000+.004);base.castShadow=base.receiveShadow=true;g.add(base)}
  F.list.forEach(([n,w,v])=>{const md=mkMod24(T,fam,n,w,v);md.position.x=(x+w/2)/1000;md.x0=md.position.x;x+=w;g.add(md);mods.push(md)});g.scale.setScalar(SC);g.mods=mods;g.wid=tot;g.hgt=F.h;return g}
function robot24(T,SC){const g=new T.Group(),W=new T.MeshStandardMaterial({color:'#eceae4',roughness:.45}),D=new T.MeshStandardMaterial({color:'#2b2d31',roughness:.5});const cy=(r,h,mt,x,y,z,rx=0,rz=0,p=g)=>{const k=new T.Mesh(new T.CylinderGeometry(r,r,h,28),mt);k.position.set(x,y,z);k.rotation.set(rx,0,rz);k.castShadow=true;p.add(k);return k};
  cy(.11,.05,D,0,.025,0);cy(.09,.12,W,0,.11,0);const j1=new T.Group();j1.position.y=.17;g.add(j1);cy(.07,.12,W,0,0,0,Math.PI/2,0,j1);const up=new T.Group();j1.add(up);const a1=new T.Mesh(new T.BoxGeometry(.08,.32,.08),W);a1.position.y=.16;a1.castShadow=true;up.add(a1);
  const j2=new T.Group();j2.position.y=.32;up.add(j2);cy(.055,.1,W,0,0,0,Math.PI/2,0,j2);const fa=new T.Mesh(new T.BoxGeometry(.26,.065,.065),W);fa.position.x=.13;fa.castShadow=true;j2.add(fa);const wr=new T.Group();wr.position.x=.27;j2.add(wr);cy(.03,.05,D,0,0,0,0,Math.PI/2,wr);cy(.012,.04,D,.03,-.03,0,0,0,wr);
  g.scale.setScalar(SC/3*1.2);g.anim=t=>{j1.rotation.y=.5*Math.sin(t*.6);up.rotation.z=-.25+.15*Math.sin(t*.8);j2.rotation.z=-.4+.25*Math.sin(t*.9+1)};return g}
function motor24(T,SC){const g=new T.Group(),Bk=new T.MeshStandardMaterial({color:'#18191c',roughness:.45,metalness:.2});const b=new T.Mesh(new T.BoxGeometry(.06,.06,.09),Bk);b.position.set(0,.04,0);b.castShadow=true;g.add(b);const fl=new T.Mesh(new T.BoxGeometry(.07,.07,.01),new T.MeshStandardMaterial({color:'#9ca3af',metalness:.7,roughness:.3}));fl.position.set(0,.04,.05);g.add(fl);
  const sh=new T.Mesh(new T.CylinderGeometry(.007,.007,.03,16),new T.MeshStandardMaterial({color:'#e5e7eb',metalness:.9,roughness:.2}));sh.rotation.x=Math.PI/2;sh.position.set(0,.04,.07);g.add(sh);const cn=new T.Mesh(new T.BoxGeometry(.02,.02,.03),Bk);cn.position.set(0,.08,-.02);g.add(cn);g.scale.setScalar(SC);return g}
function g3Stage24(){const B=g3Base('#0b1220'),{T,S,cam,M,box,cyl,label}=B;cam.fov=30;cam.updateProjectionMatrix();B.hemi.intensity=.55;B.key.intensity=1.6;
  S.fog=new T.Fog('#0b1220',8,22);const fl=new T.Mesh(new T.PlaneGeometry(160,40),new T.MeshStandardMaterial({color:'#111827',roughness:.35,metalness:.3}));fl.rotation.x=-Math.PI/2;fl.position.x=30;fl.receiveShadow=true;S.add(fl);
  const spot=new T.SpotLight('#ffffff',30,12,.5,.6,1.2);S.add(spot,spot.target);const blue=new T.PointLight('#3b82f6',6,6);S.add(blue);
  const ped=(x,z,r=.42,h=.42)=>{cyl(r,r+.03,h,M('#1f2937',{r:.3,m:.4}),x,h/2,z);const ring=new T.Mesh(new T.TorusGeometry(r+.005,.006,8,64),new T.MeshBasicMaterial({color:'#38bdf8'}));ring.rotation.x=Math.PI/2;ring.position.set(x,h,z);S.add(ring);return h};
  const txt=(t,w,h,x,y,z,col='#cbd5e1',size=60)=>{const L=label(t,w,h,x,y,z,S,{size,color:col});L.rotation.x=-Math.PI/2;return L};
  const SC=3,I={};const halo=g=>{const bb=new T.Box3().setFromObject(g),sz=bb.getSize(new T.Vector3()),ct=bb.getCenter(new T.Vector3());const r=new T.Mesh(new T.RingGeometry(Math.max(sz.x,sz.z)*.62,Math.max(sz.x,sz.z)*.62+.025,64),new T.MeshBasicMaterial({color:'#38bdf8',transparent:true,opacity:0}));r.rotation.x=-Math.PI/2;r.position.set(ct.x,bb.min.y+.003,ct.z);S.add(r);return r};
  const reg=(id,g,tag)=>{S.add(g);I[id]={g,r:halo(g),y0:g.position.y};if(tag){const bb=new T.Box3().setFromObject(g);txt(tag,.6,.08,(bb.min.x+bb.max.x)/2,g.position.y+.01,bb.max.z+.14)}return g};
  const dev=(id,key,x,y,z,o={})=>{const g=mk24(T,key);g.scale.setScalar((o.s||1)*SC);g.position.set(x,y,z);if(o.ry)g.rotation.y=o.ry;return reg(id,g,o.tag)};
  /* ROOM x=-20 : home AC */
  const RX=-20;box(4,3.2,.1,M('#8c8273',{r:.9}),RX,1.6,-.8);box(4,.12,.1,M('#cbb89c'),RX,.06,-.74);const ac=new T.Mesh(new T.BoxGeometry(1.0,.3,.24),M('#f5f5f3',{r:.4}));ac.position.set(RX,2.15,-.62);ac.castShadow=true;S.add(ac);{const t=cv24(T,'ac',1000,300);const p=new T.Mesh(new T.PlaneGeometry(1.0,.3),new T.MeshStandardMaterial({map:t,roughness:.4}));p.position.set(RX,2.15,-.499);S.add(p)}
  const flow=[];for(let i=0;i<5;i++){const f=new T.Mesh(new T.PlaneGeometry(.9,.012),new T.MeshBasicMaterial({color:'#7dd3fc',transparent:true,opacity:.5}));f.position.set(RX,1.92,-.4);f.rotation.x=-.6;S.add(f);flow.push(f)}
  const sofa=M('#475569',{r:.8});box(1.6,.4,.6,sofa,RX+.6,.2,0);box(1.6,.45,.15,sofa,RX+.6,.62,-.25);const warm=new T.PointLight('#ffd7a3',3,5);warm.position.set(RX,2.3,1);S.add(warm);
  /* MACHINE x=-12 : control panel */
  const PX=-12,ENC=M('#c8ccd2',{r:.5,m:.3});box(1.5,1.9,.05,ENC,PX,1.05,-.5);[-1,1].forEach(s=>box(.05,1.9,.5,ENC,PX+s*.75,1.05,-.25));box(1.5,.05,.5,ENC,PX,2.0,-.25);box(1.5,.05,.5,ENC,PX,.1,-.25);box(1.4,1.8,.02,M('#eef2f6',{r:.6}),PX,1.05,-.47);
  const rail=M('#b8bec6',{m:.85,r:.3});[1.55,.85].forEach(y=>box(1.3,.035,.01,rail,PX,y,-.455));const duct=M('#9ca3af',{r:.6});[1.85,1.2,.45].forEach(y=>box(1.3,.07,.07,duct,PX,y,-.42));
  dev('m_plc','fx5u',PX-.3,1.55-.0675,-.455+.063,{s:.5});dev('m_fre','fre',PX+.2,.5,-.455+.1,{s:.5});dev('m_mr','mrj5',PX+.5,.45,-.455+.102,{s:.5});
  const door=box(.06,1.9,1.4,ENC,PX+.78,1.05,.45);door.rotation.y=-.25;const gotD=mk24(T,'got');gotD.scale.setScalar(1.5);gotD.position.set(PX+.86,1.15,.5);gotD.rotation.y=Math.PI/2-.25;S.add(gotD);
  box(2.6,.08,.5,M('#374151',{r:.5}),PX+2.4,.7,.2);for(let i=0;i<10;i++)cyl(.04,.04,.5,M('#9ca3af',{m:.7,r:.3}),PX+1.2+i*.27,.75,.2).rotation.x=Math.PI/2;const boxes=[];for(let i=0;i<3;i++){boxes.push(box(.3,.22,.3,M('#c08a4b',{r:.8}),PX+1.4+i*.8,.9,.2))}
  /* LINEUP x=0 */
  const LX=0;const lp=[['l_plc','fx5u',-1.6,'PLC'],['l_got','got',-.8,'TOUCH SCREEN'],['l_fre','fre',0,'INVERTER'],['l_mr','mrj5',.75,'SERVO']];lp.forEach(([id,k,x,t])=>{const h=ped(LX+x,0,.36,.32);dev(id,k,LX+x,h,0,{tag:t})});
  const mot=motor24(T,SC);mot.position.set(LX+1.08,ped(LX+1.08,0,.2,.32),0);reg('l_mot',mot);const rb=robot24(T,SC);rb.position.set(LX+1.85,ped(LX+1.85,0,.38,.32),0);reg('l_rb',rb,'ROBOT');
  /* LEVELS x=8 */
  const VX=8;const fL=dev('v_f','fx5u',VX-1.55,ped(VX-1.55,0,.4,.3),-.05,{tag:'F · FX'});const lr=rack24(T,'l',SC);lr.position.set(VX-.45,ped(VX-.45,0,.45,.45),-.05);reg('v_l',lr,'L SERIES');
  const qr=rack24(T,'q',SC);qr.position.set(VX+.55,ped(VX+.55,0,.5,.6),0);reg('v_q',qr,'Q SERIES');const rr=rack24(T,'r',SC);rr.position.set(VX+1.6,ped(VX+1.6,0,.5,.75),0);reg('v_r',rr,'iQ-R');
  /* HERO pedestal x=16 */
  const HX=16,PH=ped(HX,0,.5);const heroes={};
  const CO={fx5u:[[34,50,'Ethernet port (LAN)'],[12,63,'RS-485 terminal'],[12,31,'SD card slot'],[24,84,'Y0–Y3 · pulse output → positioning'],[14,47,'RUN / STOP / RESET']],fx5s:[[15.5,24,'Built-in Ethernet port']],goc:[[88,50,'Touch screen (HMI)'],[60,23,'PLC digital inputs',1],[60,71,'PLC relay outputs',1]]};
  const mkHero=id=>{const g=mk24(T,id);g.scale.setScalar(SC);const sp=g.sp,w=new T.Group();g.position.set(0,PH,0);w.add(g);w.position.x=HX;w.visible=false;S.add(w);w.dev=g;const hw=sp.w*SC/2000;
    const L=CO[id]||[],pts=L.map(([mx,my,t,rear])=>{if(rear){const[rw,rh,rd]=sp.rear;return[(rw/2-mx)/1000*SC,PH+(sp.h/2+rh/2-my)/1000*SC,-(sp.d/2+rd+1)/1000*SC,t,1]}return[(mx-sp.w/2)/1000*SC,PH+(sp.h-my)/1000*SC,(sp.d/2+1)/1000*SC,t,0]});
    const cnt={},tot={};pts.forEach(p=>{const k=(p[0]<0?-1:1)+'/'+p[4];tot[k]=(tot[k]||0)+1});
    w.co=pts.map(([lx,ly,lz,t,rear])=>{const side=lx<0?-1:1,key=side+'/'+rear,k=cnt[key]=(cnt[key]||0),n=tot[key];cnt[key]++;const hwr=rear?sp.rear[0]*SC/2000:hw;
      const ex=side*(hwr+.03),ey=PH+(sp.h*SC/1000)*(n<2?.6:(.85-.7*(k+.5)/n)),ez=lz+(rear?-.06:.06);
      const dot=new T.Mesh(new T.SphereGeometry(.009,12,8),new T.MeshBasicMaterial({color:'#facc15'}));dot.position.set(lx,ly,lz);const ln=new T.Line(new T.BufferGeometry().setFromPoints([new T.Vector3(lx,ly,lz),new T.Vector3(ex,ey,ez)]),new T.LineBasicMaterial({color:'#facc15'}));
      const LW=.32,cx=ex+side*(LW/2+.01);const lb=label(t,LW,.0675,cx,ey,ez,S,{size:Math.min(44,Math.floor(1050/t.length)),color:'#fde68a'});S.remove(lb);const bg=new T.Mesh(new T.PlaneGeometry(LW+.015,.045),new T.MeshBasicMaterial({color:'#0f172a',transparent:true,opacity:.9}));bg.position.set(cx,ey,ez+(rear?.001:-.001));
      const grp=new T.Group();grp.add(dot,ln,bg,lb);grp.visible=false;grp.rear=rear;w.add(grp);grp.bills=[bg,lb];return grp});heroes[id]=w;return w};
  ['fx5u','fx5s','fx5uj','fx5uc','fx3u','fx3g','goc','got','fre','mrj5'].forEach(mkHero);
  /* FX5 family x=24 */
  const FX=24;ped(FX,0,.75,.35);box(1.3,.035,.012,rail,FX,.35+.135,-.14);{let cx=FX-.6;['fx5s','fx5uj','fx5u','fx5uc'].forEach(k=>{const w=DV24SPEC[k].w*SC/1000;cx+=w/2;dev('f_'+k,k,cx,.35,-.13+DV24SPEC[k].d*SC/2000,{});txt(k.toUpperCase(),.3,.06,cx,.36,.42);cx+=w/2+.03})}
  /* FX3 pair x=30 */
  const F3=30;ped(F3,0,.55,.35);box(.9,.035,.012,rail,F3,.35+.135,-.14);dev('t_fx3g','fx3g',F3-.3,.35,0,{});dev('t_fx3u','fx3u',F3+.17,.35,0,{});txt('FX3G',.3,.06,F3-.3,.36,.42);txt('FX3U',.3,.06,F3+.17,.36,.42);
  /* L assembly x=36 */
  const LA=36;ped(LA,0,.75,.35);const la=rack24(T,'l',SC);la.position.set(LA,.35,0);S.add(la);box(1.4,.035,.012,rail,LA,.35+.135,-.15);
  /* Q rack x=44, iQ-R x=52 */
  const QA=44;ped(QA,0,.75,.35);const qa=rack24(T,'q',SC);qa.position.set(QA,.35,0);S.add(qa);const RA=52;ped(RA,0,.75,.35);const ra=rack24(T,'r',SC);ra.position.set(RA,.35,0);S.add(ra);
  /* NETWORK x=60 */
  const NX=60;const nd={n_got:dev('n_got','got',NX-1.55,ped(NX-1.55,0,.36,.32),0),n_plc:dev('n_plc','fx5u',NX-.6,ped(NX-.6,0,.36,.32),0),n_mr:dev('n_mr','mrj5',NX+.3,ped(NX+.3,0,.3,.32),0),n_fre:dev('n_fre','fre',NX+1.0,ped(NX+1.0,0,.3,.32),0)};
  const ob=new T.Group();{const k=new T.Mesh(new T.BoxGeometry(.21,.27,.2),M('#64748b',{r:.5}));k.position.y=.135;k.castShadow=true;ob.add(k);const lb=label('OTHER BRAND',.2,.05,0,.2,.101,ob,{size:44,color:'#f8fafc'});const l2=label('Modbus device',.2,.04,0,.13,.101,ob,{size:36,color:'#e2e8f0'})}ob.position.set(NX+1.75,ped(NX+1.75,0,.3,.32),0);nd.n_ob=reg('n_ob',ob);
  const anc=id=>{const bb=new T.Box3().setFromObject(nd[id]);return new T.Vector3((bb.min.x+bb.max.x)/2,.33,bb.max.z+.04)};
  const LK={eth1:['n_plc','n_got','#22c55e'],tsn:['n_plc','n_mr','#22c55e'],m1:['n_plc','n_fre','#f59e0b'],m2:['n_fre','n_ob','#f59e0b']},links={};
  Object.entries(LK).forEach(([k,[a,b,col]])=>{const A=anc(a),Bv=anc(b);const cu=new T.CatmullRomCurve3([A,new T.Vector3(A.x,.33,A.z+.25),new T.Vector3(Bv.x,.33,Bv.z+.25),Bv]);const mt=new T.MeshStandardMaterial({color:col,emissive:col,emissiveIntensity:.2});const tb=new T.Mesh(new T.TubeGeometry(cu,50,.011,8),mt);S.add(tb);const ps=[];for(let i=0;i<3;i++){const p=new T.Mesh(new T.SphereGeometry(.02,12,8),new T.MeshBasicMaterial({color:col==='#22c55e'?'#bbf7d0':'#fde68a'}));p.visible=false;S.add(p);ps.push(p)}links[k]={cu,mt,ps}});
  /* SOFTWARE x=68 */
  const SX=68;ped(SX,0,.6,.35);const lap=new T.Group();lap.position.set(SX,.35,0);S.add(lap);{const b=new T.Mesh(new T.BoxGeometry(.9,.03,.6),M('#2a2c30',{r:.4,m:.3}));b.position.y=.015;lap.add(b);const kb=new T.Mesh(new T.PlaneGeometry(.78,.3),M('#18191c',{r:.7}));kb.rotation.x=-Math.PI/2;kb.position.set(0,.031,.05);lap.add(kb);}
  const lid=new T.Group();lid.position.set(0,.03,-.29);lid.rotation.x=-.18;lap.add(lid);const lb=new T.Mesh(new T.BoxGeometry(.9,.58,.02),M('#2a2c30',{r:.4,m:.3}));lb.position.y=.29;lid.add(lb);const SWS=[['GX Works3','#7f1d1d',['Project','Program · Ladder','FX5U CPU','Parameters']],['GX Works2','#334155',['Project','Program · Ladder','FX3U / Q / L','Parameters']],['GT Designer3','#1e3a8a',['Project','Screens','GOT2000','Common'],'hmi'],['MELSOFT iQ Works','#14532d',['Workspace','PLC · GX Works3','HMI · GT Designer3','Motion · MT Works2']]].map(([t,b,tr,md])=>cv24(T,'laptop',300,190,{title:t,bar:b,tree:tr,mode:md}));
  const scr=new T.Mesh(new T.PlaneGeometry(.86,.545),new T.MeshBasicMaterial({map:SWS[0]}));scr.position.set(0,.29,.011);lid.add(scr);
  const step=(k,tl,d)=>k?k.reduce((a,b)=>tl>=b[0]?b[1]:a,d):d;let heroT=0,heroCur='';
  return{B,update(tl,e){if(!S.environment){const en=g3Env();if(en)S.environment=en}S.environmentIntensity=.45;
    flow.forEach((f,i)=>{const u=(tl*.4+i/5)%1;f.position.set(RX+(u-.5)*.1,1.95-u*.9,-.45+u*1.2);f.material.opacity=.5*(1-u)*(e.acOn?1:0)});
    rb.anim(tl);boxes.forEach((b,i)=>{b.position.x=PX+1.2+((tl*.25+i*.33)%1)*2.4});
    const hid=step(e.hero,tl,'');if(hid!==heroCur){heroCur=hid;heroT=(e.hero||[]).reduce((a,b)=>tl>=b[0]?b[0]:a,0)}
    Object.entries(heroes).forEach(([id,w])=>{const on=id===hid;w.visible=on;if(!on)return;const k=Math.min(1,(tl-heroT)/.7),ez=1-Math.pow(1-k,3),spin=e20u(e.spin||[[0,0]],tl);w.position.y=(1-ez)*-.25;w.rotation.y=(1-ez)*-.9+.1*Math.sin((tl-heroT)*.35)+spin;
      if(w.dev.flap)w.dev.flap.rotation.y=-1.9*e20u(e.flap||[[0,0]],tl);const cq=(e.coT&&e.coT[id])||[];w.co.forEach((g,i)=>{g.visible=cq.some(([t,j])=>j===i&&tl>=t)&&(!!g.rear===(Math.cos(spin)<0));g.bills.forEach(b=>b.quaternion.copy(cam.quaternion).premultiply(w.quaternion.clone().invert()))})});
    const hl=step(e.hl,tl,'');Object.entries(I).forEach(([k,o])=>{const on=hl.split(',').includes(k);o.r.material.opacity=on?.9:0;o.g.position.y=o.y0+(on?.02+.008*Math.sin(tl*5):0)});
    const ln=e.lN?e20u(e.lN,tl):9;la.mods.forEach((md,i)=>{const f=Math.min(1,Math.max(0,ln-i));md.visible=f>0;md.position.x=md.x0+(1-f)*.06});
    const qn=e.qN?e20u(e.qN,tl):9;qa.mods.forEach((md,i)=>{const f=Math.min(1,Math.max(0,qn-i));md.visible=f>0;md.position.z=(1-f)*.08;md.position.y=(1-f)*.03});
    const nl=step(e.net,tl,'');Object.entries(links).forEach(([k,o])=>{const on=nl.split(',').includes(k);o.mt.emissiveIntensity=on?1.2:.15;o.ps.forEach((p,i)=>{p.visible=on;if(on){const u=(tl*.5+i/3)%1;p.position.copy(o.cu.getPoint(u))}})});
    scr.material.map=SWS[step(e.sw,tl,0)];
    g3camKeys(cam,e.cam||[[0,0,1.2,2.6,0,.75,0]],tl);spot.intensity=cam.position.x<-15?8:30;spot.position.set(cam.position.x+.5,3.2,1.6);spot.target.position.set(cam.position.x,.6,0);blue.position.set(cam.position.x-1.2,1.2,-1)}}}
G3_BUILD.stage24=g3Stage24;
/*EP24STAGEE*/
