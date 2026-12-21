/* EP32 Modbus TCP locations: control room (SCADA), network bench (switch + devices + patch cables), inside the Ethernet cable,
   gateway board (TCP ⇄ RTU) + key-point captions. Runs on the EP31 renderer (r31scene.js) through the LOC31 hook. */
(function(){
const T=THREE;const V=(x,y,z)=>new T.Vector3(x,y,z);const ease=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
const L={panel:[0,0,0],room:[60,0,0],net:[100,0,0],cable:[140,1,0],gw:[180,0,0]};
const ENV={panel:{bg:'#141c2b',fog:[5,11],key:[1.6,3,2.6],tg:[0,.9,0],sh:1.6,far:8},
 room:{bg:'#1a2230',fog:[9,22],key:[1.2,3.6,2.4],tg:[0,1,-.6],sh:3.4,far:10},
 net:{bg:'#0e131c',fog:[2.6,6],key:[.5,1.9,1.3],tg:[0,.8,-.1],sh:.95,far:4},
 cable:{bg:'#0f141d',fog:[1.2,3],key:[.25,.6,.5],tg:[0,0,0],sh:.55,far:2},
 gw:{bg:'#111824',fog:[1.6,4],key:[.35,1.5,1.0],tg:[0,1.0,0],sh:.5,far:3}};
let I,S,G={},LOC='panel',X={};
const val=(tl,t,d)=>{let v=d;(tl||[]).forEach(([a,x])=>{if(t>=a)v=x});return v};
const by=(root,n)=>root.getObjectByName(n);
function wp(o){const v=new T.Vector3();o.getWorldPosition(v);return v}
function has(k){return !!EP28G['m31_'+k]}
function grab(k){const g=EP28G['m31_'+k];if(!g)throw new Error('missing GLB '+k);const o=g.clone(true);o.traverse(q=>{if(q.isMesh){q.castShadow=q.receiveShadow=true;if(q.material&&!Array.isArray(q.material))q.material=q.material.clone()}});return o}
function grp(k){const g=new T.Group();g.position.set(...L[k]);g.visible=false;S.add(g);G[k]=g;return g}
function canv(w,h,flip){const c=document.createElement('canvas');c.width=w;c.height=h;const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.flipY=!!flip;t.anisotropy=8;return{c,x:c.getContext('2d'),t,last:null}}
function glowTex(){const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');const g=x.createRadialGradient(64,64,2,64,64,62);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.35,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);return new T.CanvasTexture(c)}
let GT;function glow(parent,col,size){const s=new T.Sprite(new T.SpriteMaterial({map:GT,transparent:true,depthWrite:false,blending:T.AdditiveBlending,color:col}));s.scale.setScalar(size);s.visible=false;parent.add(s);return s}
function pool(n,w){const a=[];for(let i=0;i<n;i++){const s=I.textSprite(w||256,96);s.visible=false;a.push(s)}return a}
function tag(pl,i,p,txt,col,bg,mul){if(i>=pl.length)return i;I.placeTag(pl[i],p,I.cam.position.distanceTo(p),txt,col,bg,mul?null:'tag');if(mul&&pl[i].visible){pl[i].scale.multiplyScalar(mul);const q=pl[i];q.position.copy(I.fitScreen(q.position,q.scale.x*.97,q.scale.y*.9,false,'tag:'+txt))}pl[i].material.opacity=1;return i+1}
function hideFrom(pl,i){for(;i<pl.length;i++)pl[i].visible=false}
function setLed(m,col,k){if(!m)return;const mt=m.material;if(!mt)return;if(!mt.userData.c0)mt.userData.c0=mt.color.clone();mt.emissive=mt.emissive||new T.Color();if(col){mt.emissive.set(col);mt.emissiveIntensity=k==null?2:k;mt.color.set(col)}else{mt.emissiveIntensity=0;mt.color.copy(mt.userData.c0).multiplyScalar(.35)}}
/* world-sized label sprite with coloured segments: segs=[[text,colour],...] */
function wlabel(parent,h,w){const ct=canv(w||1024,160,false);ct.t.flipY=true;const s=new T.Sprite(new T.SpriteMaterial({map:ct.t,transparent:true,depthWrite:false}));s.userData={ct,h};s.visible=false;s.renderOrder=900;parent.add(s);return s}
function wdraw(s,segs,border){const u=s.userData;const k=JSON.stringify([segs,border]);if(u.ct.last===k)return;u.ct.last=k;const x=u.ct.x,W=u.ct.c.width,H=u.ct.c.height;x.clearRect(0,0,W,H);
 x.font='bold 92px Arial';const tw=segs.reduce((a,q)=>a+x.measureText(q[0]).width,0);const bw=Math.min(W-8,tw+80),x0=(W-bw)/2;x.fillStyle='rgba(10,15,25,.92)';x.beginPath();x.roundRect(x0,8,bw,H-16,28);x.fill();x.strokeStyle=border||'#38bdf8';x.lineWidth=8;x.stroke();
 s.userData.tw=Math.min(1,(bw+16)/W);u.ct.t.repeat.x=s.userData.tw;u.ct.t.offset.x=(1-s.userData.tw)/2;let cx=(W-tw)/2;x.textBaseline='middle';segs.forEach(([tx,c])=>{x.fillStyle=c||'#fff';x.textAlign='left';x.fillText(tx,cx,H/2+4);cx+=x.measureText(tx).width});u.ct.t.needsUpdate=true;s.userData.ar=W/H}
function wshow(s,pos,segs,border,k){if(!segs){s.visible=false;return}wdraw(s,segs,border);s.visible=true;const cam=I.cam;const pr=pos.clone().project(cam);if(pr.z>1||Math.abs(pr.x)>1.02||Math.abs(pr.y)>1.02){s.visible=false;return}const d=cam.position.distanceTo(pos);const h=d*Math.tan(cam.fov*Math.PI/360)*2*.085;const w=h*(s.userData.ar||6.4)*(s.userData.tw||1);
 const wp2=I.fitScreen(pos.clone(),w*.97,h*.9,false,'w');s.position.copy(s.parent.worldToLocal(wp2.clone()));s.scale.set(w,h,1);s.material.opacity=1}
/* ---------------- screens ---------------- */
const TILES=[['EM-01','Main incomer','415.2 V','182 A'],['EM-02','Compressor','413.8 V','64 A'],['EM-03','Line 1','414.6 V','38 A'],['EM-04','Line 2','414.1 V','41 A'],['EM-05','Line 3 (old)','',''],['EM-06','Boiler','415.0 V','27 A']];
function scadaDraw(x,w,h,v){v=v||{};x.fillStyle='#0b1220';x.fillRect(0,0,w,h);x.fillStyle='#1e3a8a';x.fillRect(0,0,w,h*.11);x.fillStyle='#fff';x.font=`bold ${h*.06}px Arial`;x.textAlign='left';x.textBaseline='middle';x.fillText(v.mode==='config'?'COMMUNICATION SETUP · MODBUS TCP':'PLANT ENERGY MONITOR',w*.03,h*.055);
 x.textAlign='right';x.font=`${h*.045}px Arial`;x.fillText('SCADA',w*.97,h*.055);
 if(v.mode==='config'){const rows=[['Device','EM-05  Line 3 (old)'],['Via','Modbus gateway'],['IP address','192.168.1.50'],['Port','502'],['Unit ID',String(v.uid||1)],['Status',v.ok?'OK':'Timeout']];
  rows.forEach((r,i)=>{const y=h*(.22+i*.125);x.fillStyle=i%2?'#111c30':'#0f172a';x.fillRect(w*.05,y-h*.055,w*.9,h*.11);x.fillStyle='#94a3b8';x.textAlign='left';x.font=`${h*.05}px Arial`;x.fillText(r[0],w*.08,y);
   const hl=(r[0]==='Unit ID');x.font=`bold ${h*.055}px Arial`;x.fillStyle=r[0]==='Status'?(v.ok?'#22c55e':'#ef4444'):hl?(v.ok?'#22c55e':'#facc15'):'#e2e8f0';x.fillText(r[1],w*.45,y);if(hl){x.strokeStyle=v.ok?'#22c55e':'#facc15';x.lineWidth=4;x.strokeRect(w*.43,y-h*.045,w*.14,h*.09)}});return}
 TILES.forEach((tl,i)=>{const c=i%3,r=Math.floor(i/3);const x0=w*(.03+c*.32),y0=h*(.15+r*.42),tw=w*.3,th=h*.38;const bad=v.bad===i&&!v.ok;const blink=bad&&Math.floor((v.t||0)*2.5)%2===0;
  x.fillStyle=bad?(blink?'#7f1d1d':'#450a0a'):'#111c30';x.fillRect(x0,y0,tw,th);x.strokeStyle=bad?'#ef4444':'#334155';x.lineWidth=bad?6:3;x.strokeRect(x0,y0,tw,th);
  x.textAlign='left';x.fillStyle='#e2e8f0';x.font=`bold ${h*.05}px Arial`;x.fillText(tl[0],x0+tw*.06,y0+th*.16);x.fillStyle='#94a3b8';x.font=`${h*.038}px Arial`;x.fillText(tl[1],x0+tw*.06,y0+th*.32);
  if(bad){x.fillStyle='#fecaca';x.font=`bold ${h*.06}px Arial`;x.fillText('NO RESPONSE',x0+tw*.06,y0+th*.62);x.fillStyle='#fca5a5';x.font=`${h*.04}px Arial`;x.fillText('--- V    --- A',x0+tw*.06,y0+th*.84)}
  else{const vv=i===4?['414.9 V','52 A']:[tl[2],tl[3]];x.fillStyle='#4ade80';x.font=`bold ${h*.075}px Arial`;x.fillText(vv[0],x0+tw*.06,y0+th*.6);x.fillStyle='#93c5fd';x.font=`bold ${h*.055}px Arial`;x.fillText(vv[1],x0+tw*.06,y0+th*.84)}})}
function consoleDraw(x,w,h,v){v=v||{};x.fillStyle='#0c0c0c';x.fillRect(0,0,w,h);x.fillStyle='#1f2937';x.fillRect(0,0,w,h*.08);x.fillStyle='#e5e7eb';x.font=`${h*.045}px Arial`;x.textAlign='left';x.textBaseline='middle';x.fillText('Command Prompt',w*.03,h*.04);
 const L=v.lines||[];x.font=`bold ${h*.052}px "Courier New",monospace`;L.forEach((l,i)=>{x.fillStyle=l[1]||'#d1d5db';x.fillText(l[0],w*.03,h*(.15+i*.085),w*.95)})}
function lcdDraw(x,w,h,v){v=v||{};x.fillStyle='#0b1a12';x.fillRect(0,0,w,h);x.textAlign='center';x.textBaseline='middle';
 if(v.mode==='set'){x.fillStyle='#86efac';x.font=`bold ${h*.13}px Arial`;x.fillText('COMM SETUP',w/2,h*.16);[['Modbus TCP',v.on?'ON':'OFF'],['Port',String(v.port||502)],['IP','192.168.1.40']].forEach((r,i)=>{const y=h*(.42+i*.2);x.textAlign='left';x.fillStyle='#bbf7d0';x.font=`${h*.11}px Arial`;x.fillText(r[0],w*.08,y);x.textAlign='right';x.fillStyle=(r[0]==='Modbus TCP'&&!v.on)?'#f87171':'#4ade80';x.font=`bold ${h*.12}px Arial`;x.fillText(r[1],w*.92,y)});return}
 x.fillStyle='#4ade80';x.font=`bold ${h*.26}px "Courier New",monospace`;x.fillText(v.v||'230.4',w*.47,h*.42);x.font=`bold ${h*.13}px Arial`;x.fillText(v.u||'V  L1-N',w/2,h*.76)}
/* ---------------- ROOM ---------------- */
function buildRoom(){const g=grp('room');const r=grab('e32_scada_room');g.add(r);S.updateMatrixWorld(true);X.r={root:r};
 I.setupDisplay('scrL',by(r,'scr_left'),1280,720,scadaDraw);I.setupDisplay('scrR',by(r,'scr_right'),1280,720,scadaDraw);I.setupDisplay('scrLap',by(r,'scr_laptop'),1024,640,consoleDraw);
 if(by(r,'scr_wall'))I.setupDisplay('scrWall',by(r,'scr_wall'),1600,900,scadaDraw);
 // network cabinet: switch, gateway, firewall on the DIN rail
 const rail=by(r,'a_din_rail');const rp=r.worldToLocal(wp(rail));X.r.cab={};
 [['e32_eth_switch',-.22,'sw'],['e32_modbus_gateway',-.08,'gw'],['e32_firewall',.06,'fw']].forEach(([k,dx,n])=>{if(!has(k))return;const o=grab(k);const clip=by(o,'din_clip');const cy=clip?clip.position.y:.06;o.position.set(rp.x+dx,rp.y-cy,rp.z+.053);r.add(o);X.r.cab[n]=o});
 X.r.leds=[];const sw=X.r.cab.sw;if(sw)for(let i=1;i<=8;i++)X.r.leds.push([by(sw,'led_link_'+i),by(sw,'led_act_'+i)]);
 // short patch cables from the switch down into the cabinet
 if(sw&&has('e32_rj45_plug')){S.updateMatrixWorld(true);[1,2,3,4,5].forEach((i,k)=>{const p=by(sw,'port_'+i);const a=r.worldToLocal(wp(p));const pl=grab('e32_rj45_plug');pl.position.copy(a).add(V(0,0,.011));pl.rotation.y=Math.PI;r.add(pl);
  const c=new T.CatmullRomCurve3([a.clone().add(V(0,0,.02)),a.clone().add(V(0,-.02,.07)),a.clone().add(V(.02+k*.01,-.18,.06)),a.clone().add(V(.03+k*.012,-.36,.0))]);const m=new T.Mesh(new T.TubeGeometry(c,40,.0028,8),new T.MeshStandardMaterial({color:['#2563eb','#16a34a','#eab308','#9333ea','#dc2626'][k],roughness:.5}));r.add(m)})}
 X.r.tags=pool(4,480)}
function frameRoom(t,s){const R=X.r;const rs=val(s.rm,t,{});
 const scr={bad:4,t,...(rs.scr||{})};I.updDisplay('scrL',{...scr,t:Math.floor(t*2.5)/2.5});I.updDisplay('scrR',rs.scr2||{mode:'config',uid:1,ok:false});I.updDisplay('scrLap',rs.lap||{lines:[['C:\\> _','#d1d5db']]});
 if(R.root&&by(R.root,'scr_wall'))I.updDisplay('scrWall',{...scr,t:Math.floor(t*2.5)/2.5});
 R.leds.forEach(([lk,ac],i)=>{const on=i<5;setLed(lk,on?'#22c55e':null,1.8);setLed(ac,on&&Math.sin(t*(9+i*3)+i)>0?'#f59e0b':null,1.6)});
 let k=0;(rs.tags||[]).forEach(([n,txt,col])=>{const o=by(R.root,n)||R.root;const p=wp(o);p.y+=.12;k=tag(R.tags,k,p,txt,col||'#facc15')});hideFrom(R.tags,k)}
/* ---------------- NETWORK BENCH ---------------- */
const TY=.75;
function place(g,o,x,z,ry){o.position.set(x,TY,z);o.rotation.y=ry||0;g.add(o);return o}
function buildNet(){const g=grp('net');const N=X.n={dev:{},cab:{},lab:{},pk:[]};
 const tbl=new T.Mesh(new T.BoxGeometry(1.9,.04,1.1),new T.MeshStandardMaterial({color:'#1f2735',roughness:.75,metalness:.1}));tbl.position.set(0,TY-.02,-.1);tbl.receiveShadow=true;g.add(tbl);
 const mat=new T.Mesh(new T.PlaneGeometry(1.7,.95),new T.MeshStandardMaterial({color:'#263247',roughness:.9}));mat.rotation.x=-Math.PI/2;mat.position.set(0,TY+.001,-.1);mat.receiveShadow=true;g.add(mat);
 const fl=new T.Mesh(new T.PlaneGeometry(12,12),new T.MeshStandardMaterial({color:'#121821',roughness:.9}));fl.rotation.x=-Math.PI/2;g.add(fl);
 const wall=new T.Mesh(new T.PlaneGeometry(8,4),new T.MeshStandardMaterial({color:'#151c28',roughness:.95}));wall.position.set(0,2,-1.4);g.add(wall);
 // devices
 N.dev.sw=place(g,grab('e32_eth_switch'),0,-.05,0);
 const room=grab('e32_scada_room');const lap=new T.Group();room.updateMatrixWorld(true);const keep=[];room.traverse(o=>{if(/^(laptop|scr_laptop)/i.test(o.name))keep.push(o)});keep.forEach(o=>{if(keep.includes(o.parent))return;const c=o.clone(true);o.updateMatrixWorld(true);c.matrix.copy(o.matrixWorld);c.matrix.decompose(c.position,c.quaternion,c.scale);lap.add(c)});
 lap.position.set(-1.05,-(.84-TY),.70);const lapG=new T.Group();lapG.add(lap);lapG.position.set(-.44,0,.12);lapG.rotation.y=.38;g.add(lapG);N.dev.lap=lapG;
 N.dev.plc=place(g,has('e32_plc_eth')?grab('e32_plc_eth'):grab('plc31'),-.2,-.3,.25);
 N.dev.met=place(g,grab('e32_eth_meter'),.22,-.3,Math.PI*.82);
 N.dev.gw=place(g,grab('e32_modbus_gateway'),.4,.04,-.45);
 N.dev.fw=place(g,grab('e32_firewall'),.12,-.16,-.2);
 S.updateMatrixWorld(true);
 I.setupDisplay('netLap',by(lap,'scr_laptop'),1024,640,consoleDraw);I.setupDisplay('emLcd',by(N.dev.met,'lcd'),560,400,lcdDraw);
 // ports: [object, local normal]
 const port=(dev,n,nz)=>{const o=by(dev,n);return{o,n:new T.Vector3(0,0,nz).applyQuaternion(dev.getWorldQuaternion(new T.Quaternion()))}};
 const lapPort={o:new T.Object3D(),n:null};lap.add(lapPort.o);lapPort.o.position.set(1.05+.17,.855,-.72);S.updateMatrixWorld(true);lapPort.n=new T.Vector3(1,0,0).applyQuaternion(lapG.getWorldQuaternion(new T.Quaternion()));
 const plcPort=by(N.dev.plc,'port_eth')?port(N.dev.plc,'port_eth',1):{o:N.dev.plc,n:V(0,0,1)};
 const P={sw:i=>port(N.dev.sw,'port_'+i,1),lap:lapPort,plc:plcPort,met:port(N.dev.met,'port_eth',-1),gw:port(N.dev.gw,'port_eth',1),fwW:port(N.dev.fw,'port_wan',1),fwL:port(N.dev.fw,'port_lan',1)};
 const plugs=[];const mkPlug=(pp)=>{const pl=grab('e32_rj45_plug');const p=g.worldToLocal(wp(pp.o));pl.position.copy(p).add(pp.n.clone().multiplyScalar(.011));pl.quaternion.setFromUnitVectors(V(0,0,1),pp.n.clone().negate());g.add(pl);return pl};
 const cable=(key,a,b,col)=>{const pa=g.worldToLocal(wp(a.o)),pb=g.worldToLocal(wp(b.o));const a1=pa.clone().add(a.n.clone().multiplyScalar(.035)),b1=pb.clone().add(b.n.clone().multiplyScalar(.035));
  const a2=a1.clone().add(a.n.clone().multiplyScalar(.04));a2.y=TY+.005;const b2=b1.clone().add(b.n.clone().multiplyScalar(.04));b2.y=TY+.005;
  const pts=[pa.clone().add(a.n.clone().multiplyScalar(.02)),a1,a2,a2.clone().lerp(b2,.5).setY(TY+.004),b2,b1,pb.clone().add(b.n.clone().multiplyScalar(.02))];
  const c=new T.CatmullRomCurve3(pts,false,'centripetal',.3);const m=new T.MeshStandardMaterial({color:col,roughness:.5});const me=new T.Mesh(new T.TubeGeometry(c,120,.003,8),m);me.castShadow=true;g.add(me);
  const pA=mkPlug(a),pB=mkPlug(b);N.cab[key]={c,m,me,pA,pB,col,a,b};return N.cab[key]};
 cable('lap',P.sw(1),P.lap,'#2563eb');cable('plc',P.sw(2),P.plc,'#16a34a');cable('met',P.sw(3),P.met,'#0ea5e9');cable('gw',P.sw(4),P.gw,'#9333ea');
 cable('fwA',P.sw(5),P.fwW,'#f97316');cable('fwB',P.fwL,P.met,'#f97316');
 N.leds=[];for(let i=1;i<=8;i++)N.leds.push([by(N.dev.sw,'led_link_'+i),by(N.dev.sw,'led_act_'+i)]);
 N.lab={lap:wlabel(g,.034),plc:wlabel(g,.034),met:wlabel(g,.034),gw:wlabel(g,.034),fw:wlabel(g,.034),sw:wlabel(g,.034),met2:wlabel(g,.03)};
 for(let i=0;i<10;i++)N.pk.push({gl:glow(g,'#38bdf8',.05)});N.tags=pool(8,480);
 N.slots=[0,1,2,3].map(i=>{const m=new T.Mesh(new T.SphereGeometry(.007,16,12),new T.MeshStandardMaterial({color:'#334155',emissive:'#000'}));m.visible=false;g.add(m);return m})}
const ABOVE={lap:V(-.44,1.0,.1),plc:V(-.2,.9,-.3),met:V(.22,.91,-.3),gw:V(.4,.88,.04),fw:V(.12,.93,-.16),sw:V(0,.95,-.05),met2:V(.22,.84,-.3)};
function frameNet(t,s){const N=X.n;const ns=val(s.nt,t,{});const g=G.net;
 const fwOn=!!ns.fw;N.dev.fw.visible=fwOn;N.cab.fwA.me.visible=N.cab.fwB.me.visible=fwOn;[N.cab.fwA,N.cab.fwB].forEach(c=>{c.pA.visible=c.pB.visible=fwOn});N.cab.met.me.visible=!fwOn;N.cab.met.pA.visible=!fwOn;N.cab.met.pB.visible=!fwOn;
 // cut cable: pulled-out plug + red cable
 Object.entries(N.cab).forEach(([k,c])=>{const cut=(ns.cut===k);c.m.color.set(cut?'#7f1d1d':c.col);c.m.emissive.set(cut?'#ef4444':'#000');c.m.emissiveIntensity=cut?.4*(.6+.4*Math.sin(t*8)):0;
  const base=c.pB.userData.base||(c.pB.userData.base=c.pB.position.clone());c.pB.position.copy(base).add(c.b.n.clone().multiplyScalar(cut?.03:0))});
 // packets: ns.pk=[[t0, route:[[cable,dir],...], dur, label, colour, bounce]]
 const act={};let k=0,kt=0;(s.netpk||[]).forEach(p=>{const [t0,route,dur,lab,col,bounce]=p;const f=(t-t0)/dur;if(f<0||f>1)return;const segN=route.length;let ff=f;if(bounce){ff=f<.5?f*2*.6:(1-f)*2*.6}const sp=Math.min(segN-1e-6,ff*segN);const si=Math.floor(sp),u=sp-si;const [ck,dir]=route[si];const c=N.cab[ck];if(!c||!c.me.visible)return;const uu=dir>0?u:1-u;const pos=c.c.getPointAt(Math.min(1,Math.max(0,uu))).add(V(0,.012,0));
  act[ck]=1;if(k<N.pk.length){const q=N.pk[k++].gl;q.visible=true;q.position.copy(pos);q.material.color.set(bounce&&f>.5?'#ef4444':col||'#38bdf8');q.scale.setScalar(Math.min(.05,I.cam.position.distanceTo(g.localToWorld(pos.clone()))*.05))}
  if(lab){const w=g.localToWorld(pos.clone().add(V(0,.03,0)));kt=tag(N.tags,kt,w,bounce&&f>.5?'✖':lab,bounce&&f>.5?'#ef4444':col||'#38bdf8')}});
 for(;k<N.pk.length;k++)N.pk[k].gl.visible=false;
 (ns.tags||[]).forEach(([n,txt,col])=>{const w=g.localToWorld(ABOVE[n].clone().add(V(0,.06,0)));kt=tag(N.tags,kt,w,txt,col||'#facc15')});hideFrom(N.tags,kt);
 const swPort={lap:1,plc:2,met:3,gw:4,fwA:5};N.leds.forEach(([lk,ac],i)=>{const ck=Object.keys(swPort).find(q=>swPort[q]===i+1);const c=ck&&N.cab[ck];const up=c&&c.me.visible&&ns.cut!==ck;setLed(lk,up?'#22c55e':null,1.8);setLed(ac,up&&(act[ck]||ns.busy)&&Math.sin(t*(11+i*3))>-.2?'#f59e0b':null,1.6)});
 // device LEDs on the meter/gateway
 [N.dev.met,N.dev.gw,N.dev.fw].forEach(d=>{setLed(by(d,'led_link'),'#22c55e',1.5);setLed(by(d,'led_act'),Math.sin(t*13)>0?'#f59e0b':null,1.4);setLed(by(d,'led_pwr'),'#22c55e',1.4)});
 setLed(by(N.dev.fw,'led_fw'),ns.fwBlock?'#ef4444':'#22c55e',1.8);
 I.updDisplay('netLap',ns.lap||{lines:[['C:\\> _','#d1d5db']]});I.updDisplay('emLcd',ns.lcd||{});
 // IP / role labels: ns.lab={dev:[segs,border]}
 Object.entries(N.lab).forEach(([n,sp])=>{const v=(ns.lab||{})[n];const pos=g.localToWorld(ABOVE[n].clone());if(v&&v[2]&&Math.floor(t*3)%2)return wshow(sp,pos,null);wshow(sp,pos,v?v[0]:null,v?v[1]:null)});
 // connection slots above the meter
 const cs=ns.slots;N.slots.forEach((m,i)=>{m.visible=cs!=null&&i<4;if(!m.visible)return;m.position.copy(ABOVE.met).add(V(-.03+i*.02,-.035,0));const used=i<cs;const deny=i===3&&ns.deny&&Math.sin(t*10)>0;m.material.color.set(i===3?(deny?'#ef4444':'#334155'):used?'#22c55e':'#334155');m.material.emissive.set(i===3?(deny?'#ef4444':'#000'):used?'#16a34a':'#000');m.material.emissiveIntensity=1})}
/* ---------------- CABLE (inside the Ethernet cable) ---------------- */
function pathOf(root,n){const e=by(root,n);const ch=e?[...e.children].sort((a,b)=>a.name<b.name?-1:1):[];const pts=ch.map(c=>root.worldToLocal(wp(c)));return new T.CatmullRomCurve3(pts.length>3?pts:[V(-.5,0,0),V(.5,0,0)])}
function buildCable(){const g=grp('cable');const c=grab('e32_rj45_cable_cutaway');g.add(c);S.updateMatrixWorld(true);const C=X.c={root:c};C.PA=pathOf(c,'a_path');C.tags=pool(14,480);
 C.bytes=[];for(let i=0;i<16;i++){const ct=canv(256,256,true);const sm=new T.MeshStandardMaterial({color:'#64748b',roughness:.4});const fm=new T.MeshStandardMaterial({map:ct.t,roughness:.4});const m=new T.Mesh(new T.BoxGeometry(.0075,.0075,.0075),[sm,sm,sm,sm,fm,sm]);m.userData={sm,fm};m.visible=false;g.add(m);C.bytes.push({m,ct})}
 C.glows=[0,1,2,3,4,5].map(()=>glow(g,'#38bdf8',.012))}
function drawByte(b,lab,col){const k=lab+col;if(b.ct.last===k)return;b.ct.last=k;const x=b.ct.x;x.fillStyle=col;x.fillRect(0,0,256,256);x.strokeStyle='#fff';x.lineWidth=14;x.strokeRect(7,7,242,242);x.fillStyle='#fff';x.font='bold 128px Arial';x.textAlign='center';x.textBaseline='middle';x.fillText(lab,128,136,224);b.ct.t.needsUpdate=true;b.m.userData.sm.color.set(col).multiplyScalar(.7)}
function frameCable(t,s){const C=X.c;const cs=val(s.cb,t,{});const bv=cs.bytes;
 C.glows.forEach((q,i)=>{q.visible=!!cs.flow;if(q.visible){const u=((t*.1+i/6)%1)*.5+.25;q.position.copy(C.PA.getPointAt(u)).add(V(0,.001,.002));q.scale.setScalar(.008+.003*Math.sin(t*10+i))}});
 C.bytes.forEach((b,i)=>{if(!bv||i>=bv.labs.length){b.m.visible=false;return}b.m.visible=true;const isRed=bv.red!=null&&bv.red.includes&&bv.red.includes(i)&&t>bv.redAt;drawByte(b,bv.labs[i],isRed?'#ff1f1f':bv.cols[i]);let p;
  if(bv.mode=='ride'){const x=(bv.x0!=null?bv.x0:-.45)+(t-bv.t0-i*.3)*.09;if(t-bv.t0-i*.3<0||x>(bv.x1!=null?bv.x1:.47)){b.m.visible=false;return}p=C.PA.getPointAt(Math.min(1,x+.5)).clone().add(V(0,.009,.004))}
  else{const n=bv.labs.length;const sp=bv.split||[];p=V((bv.cx||0)+(i-(n-1)/2)*.0105+sp.filter(q=>i>=q).length*.004-sp.length*.002,.016,.018);
   if(bv.drop&&bv.drop.includes(i)&&t>bv.dropAt){const q=Math.min(1,(t-bv.dropAt)/.6);p.y-=q*.03;b.m.scale.setScalar(Math.max(.001,1-q))}
   else if(bv.inFrom!=null&&i<bv.inN){const q=ease(Math.min(1,(t-bv.inFrom)/.8));p.y+=(1-q)*.03;b.m.scale.setScalar(Math.max(.001,q))}else b.m.scale.setScalar(1);
   if(bv.hl&&bv.hl.includes(i))p.y+=.003+.001*Math.sin(t*6)}
  b.m.position.copy(p);if(bv.mode=='ride')b.m.scale.setScalar(1);b.m.rotation.set(0,0,0)});
 let kt=0;(cs.tags||[]).forEach(([x,y,txt,col])=>{const p=G.cable.localToWorld(V(x,y,.018));kt=tag(C.tags,kt,p,txt,col||'#facc15',null,1.7)});hideFrom(C.tags,kt)}
/* ---------------- GATEWAY BOARD ---------------- */
function buildGw(){const g=grp('gw');const W=X.w={met:[],lab:{}};
 const bp=new T.Mesh(new T.BoxGeometry(.9,.42,.01),new T.MeshStandardMaterial({color:'#c9ced4',roughness:.6,metalness:.2}));bp.position.set(.08,1.0,-.01);bp.receiveShadow=true;g.add(bp);
 const rail=new T.Mesh(new T.BoxGeometry(.86,.035,.008),new T.MeshStandardMaterial({color:'#b8bec7',metalness:.8,roughness:.3}));rail.position.set(.08,1.0,.0);g.add(rail);
 const duct=(y)=>{const d=new T.Mesh(new T.BoxGeometry(.86,.04,.05),new T.MeshStandardMaterial({color:'#9ca3af',roughness:.7}));d.position.set(.08,y,.02);d.castShadow=true;g.add(d)};duct(1.17);duct(.83);
 const wall=new T.Mesh(new T.PlaneGeometry(6,4),new T.MeshStandardMaterial({color:'#141b26',roughness:.95}));wall.position.set(0,1.2,-.05);g.add(wall);
 const gw=grab('e32_modbus_gateway');const clip=by(gw,'din_clip');gw.position.set(-.22,1.0-(clip?clip.position.y:.05),.045);g.add(gw);W.gw=gw;
 [0,1,2].forEach(i=>{const m=grab('energy-meter');const b=new T.Box3().setFromObject(m);const c=b.getCenter(new T.Vector3());m.position.set(-.02+i*.15-c.x,1.0-c.y,.035-b.min.z);g.add(m);W.met.push(m)});
 S.updateMatrixWorld(true);
 const lw=p=>g.worldToLocal(wp(p));
 // RS-485 daisy chain (white = D+/A, blue = D-/B), routed through the lower duct
 const pins=[[by(gw,'pin_dp'),by(gw,'pin_dm')],...W.met.map(m=>[by(m,'t_A'),by(m,'t_B')])];
 W.r485=[];for(let w=0;w<2;w++){const pts=[];pins.forEach((pp,i)=>{const p=lw(pp[w]||W.met[0]);if(i>0)pts.push(p.clone().add(V(-.01,-.03,.02)));pts.push(p.clone().add(V(0,0,.004)));pts.push(p.clone().add(V(.01,-.03,.02)))});
  const c=new T.CatmullRomCurve3(pts,false,'centripetal',.4);const m=new T.MeshStandardMaterial({color:w?'#2563eb':'#f8fafc',roughness:.5});g.add(new T.Mesh(new T.TubeGeometry(c,200,.0013,8),m));W.r485.push({c,m})}
 // Ethernet patch cable from the gateway up and away (to the switch)
 const pe=lw(by(gw,'port_eth'));const pl=grab('e32_rj45_plug');pl.position.copy(pe).add(V(0,0,.011));pl.rotation.y=Math.PI;g.add(pl);
 W.eth=new T.CatmullRomCurve3([V(-.75,1.35,.12),V(-.45,1.3,.12),V(-.3,1.18,.11),pe.clone().add(V(0,.03,.06)),pe.clone().add(V(0,0,.03))],false,'centripetal',.4);
 W.ethM=new T.MeshStandardMaterial({color:'#9333ea',roughness:.5});g.add(new T.Mesh(new T.TubeGeometry(W.eth,120,.003,8),W.ethM));
 W.lab={gw:wlabel(g,.024),m0:wlabel(g,.02),m1:wlabel(g,.02),m2:wlabel(g,.02)};
 W.bytes=[];for(let i=0;i<14;i++){const ct=canv(256,256,true);const sm=new T.MeshStandardMaterial({color:'#64748b',roughness:.4});const fm=new T.MeshStandardMaterial({map:ct.t,roughness:.4});const m=new T.Mesh(new T.BoxGeometry(.013,.013,.013),[sm,sm,sm,sm,fm,sm]);m.userData={sm,fm};m.visible=false;g.add(m);W.bytes.push({m,ct})}
 W.glow=[0,1,2].map(()=>glow(g,'#22c55e',.08));W.tags=pool(6,480);W.ledG=gw}
const MB=['00','01','00','00','00','06'],MBC=['#0f766e','#0f766e','#64748b','#64748b','#7c3aed','#7c3aed'];
function frameGw(t,s){const W=X.w;const gs=val(s.gwf,t,{});const g=G.gw;
 const ab=(o,dy)=>{const b=new T.Box3().setFromObject(o);return g.worldToLocal(V((b.min.x+b.max.x)/2,b.max.y+dy,(b.min.z+b.max.z)/2+.02))};
 const lab=gs.lab||{};wshow(W.lab.gw,g.localToWorld(ab(W.gw,.03)),lab.gw?lab.gw[0]:null,lab.gw?lab.gw[1]:'#a78bfa');W.met.forEach((m,i)=>wshow(W.lab['m'+i],g.localToWorld(ab(m,.025)),(lab.ids&&lab.ids[i])||null,(gs.hlm===i)?'#22c55e':'#facc15'));
 setLed(by(W.gw,'led_pwr'),'#22c55e',1.4);setLed(by(W.gw,'led_link'),'#22c55e',1.4);
 const hl=gs.hl||{};W.ethM.emissive.set('#a78bfa');W.ethM.emissiveIntensity=hl.eth?.7+.3*Math.sin(t*6):0;W.r485.forEach(r=>{r.m.emissive.set('#facc15');r.m.emissiveIntensity=hl.r485?.5+.3*Math.sin(t*6):0});
 // frame: gs.fr={t0,uid,target, timeout}
 const fr=gs.fr;const unit=fr?fr.uid:1;const tgt=fr?fr.target:-1;let txOn=false,rxOn=false;
 const gp=ab(W.gw,-.05).add(V(.0,-.02,.04));
 W.bytes.forEach(b=>b.m.visible=false);W.glow.forEach(q=>q.visible=false);let kt=0;
 if(fr&&t>=fr.t0){const d=t-fr.t0;const uidH=('0'+unit.toString(16).toUpperCase()).slice(-2);
  const tcp=[...MB,uidH,'03','00','00','00','01'],tcc=[...MBC,'#2563eb','#16a34a','#ea580c','#ea580c','#9333ea','#9333ea'];
  const crc=unit===5?['85','8E']:['84','0A'];const rtu=[uidH,'03','00','00','00','01',...crc],rtc=['#2563eb','#16a34a','#ea580c','#ea580c','#9333ea','#9333ea','#dc2626','#dc2626'];
  const show=(i,lab,col,p,sc)=>{const b=W.bytes[i];b.m.visible=true;drawByte(b,lab,col);b.m.position.copy(p);b.m.scale.setScalar(sc==null?1:sc)};
  if(d<2.6){ // travel along the Ethernet cable as a TCP frame
   tcp.forEach((l,i)=>{const u=Math.min(1,Math.max(0,d/2.4-i*.035));show(i,l,tcc[i],W.eth.getPointAt(u).add(V(0,.012,0)))});}
  else if(d<4.4){ // at the gateway: line up, MBAP header drops, CRC appears
   const q=ease((d-2.6)/.6),qd=ease((d-3.3)/.6),qc=ease((d-3.7)/.6);const row=(i,n)=>gp.clone().add(V((i-(n-1)/2)*.016+.06,.0,.0));
   tcp.forEach((l,i)=>{const isH=i<6;const pos=row(i,12).lerp(row(i,12),1);if(isH){pos.y-=qd*.05;show(i,l,tcc[i],pos,Math.max(.001,1-qd))}else{const tp=row(i-6+ (0),8);show(i,l,tcc[i],row(i,12).lerp(row(i-6,8),qd))}});
   crc.forEach((l,j)=>{const p=row(6+j,8);p.y-=(1-qc)*.02;show(12+j,l,'#dc2626',p,Math.max(.001,qc))});
   if(d>2.6)kt=tag(W.tags,kt,g.localToWorld(gp.clone().add(V(0,.04,0))),d<3.3?'Modbus TCP frame':d<3.8?'MBAP header ✖':'+ CRC → RTU frame',d<3.3?'#a78bfa':d<3.8?'#f87171':'#22c55e')}
  else if(d<7.0){ // along the RS-485 line as an RTU frame
   const c=W.r485[0].c;const end=tgt>=0?.2+.27*tgt:1;rtu.forEach((l,i)=>{const u=Math.min(1,Math.max(0,(d-4.4)/2.4*1.0-i*.02))*end+.02;show(i,l,rtc[i],c.getPointAt(Math.min(1,u)).add(V(0,.012,.012)),.75)});txOn=true}
  else if(!fr.timeout&&d<9.2){ // reply back
   const c=W.r485[0].c;const end=tgt>=0?.2+.27*tgt:1;const u=end*(1-(d-7)/1.2);if(u>.02){W.glow[0].visible=true;W.glow[0].position.copy(c.getPointAt(Math.max(0,u))).add(V(0,.012,.012));rxOn=true}else{const u2=1-Math.min(1,(d-8.2)/1.0);W.glow[0].visible=true;W.glow[0].position.copy(W.eth.getPointAt(Math.max(0,u2))).add(V(0,.012,0))}
   W.glow[0].material.color.set('#22c55e');kt=tag(W.tags,kt,g.localToWorld(W.glow[0].position.clone().add(V(0,.03,0))),'Reply','#22c55e')}
  else if(fr.timeout&&d>=7.0){kt=tag(W.tags,kt,g.localToWorld(gp.clone().add(V(0,.05,0))),'⌛ Timeout','#ef4444')}
  if(tgt>=0&&d>6.2&&d<9.2&&!fr.timeout){W.glow[1].visible=true;W.glow[1].position.copy(ab(W.met[tgt],-.06));W.glow[1].material.color.set('#22c55e');W.glow[1].scale.setScalar(.12)}}
 setLed(by(W.gw,'led_tx'),txOn&&Math.sin(t*20)>0?'#f59e0b':null,1.6);setLed(by(W.gw,'led_rx'),rxOn&&Math.sin(t*20)>0?'#22c55e':null,1.6);setLed(by(W.gw,'led_err'),fr&&fr.timeout&&t-fr.t0>7?'#ef4444':null,1.6);
 (gs.tags||[]).forEach(([p,txt,col])=>{kt=tag(W.tags,kt,g.localToWorld(V(...p)),txt,col||'#facc15')});hideFrom(W.tags,kt)}
/* ---------------- HUD captions ---------------- */
let HS,HC,HP=[];
function buildHud(){HS=new T.Scene();const W=1920,H=1080;HC=new T.OrthographicCamera(-W/2,W/2,H/2,-H/2,-10,10);
 for(let i=0;i<4;i++){const ct=canv(1800,150,false);ct.t.flipY=true;const m=new T.Mesh(new T.PlaneGeometry(1800,150),new T.MeshBasicMaterial({map:ct.t,transparent:true,depthTest:false,toneMapped:false}));m.visible=false;HS.add(m);HP.push({m,ct,w:0})}}
function drawCap(h,txt,col){const k=txt+col;if(h.ct.last===k)return;h.ct.last=k;const x=h.ct.x;x.clearRect(0,0,1800,150);x.font='bold 64px Arial';const tw=Math.min(1700,x.measureText(txt).width);const w=tw+90,x0=(1800-w)/2;h.w=w;
 x.fillStyle='rgba(8,12,20,.84)';x.beginPath();x.roundRect(x0,18,w,114,22);x.fill();x.fillStyle=col||'#facc15';x.beginPath();x.roundRect(x0,18,14,114,[22,0,0,22]);x.fill();x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';x.fillText(txt,900+7,78,1700);h.ct.t.needsUpdate=true}
let built=false;
window.LOC31={L,init(){I=window.R31I;S=I.S;GT=glowTex();buildRoom();buildNet();buildCable();buildGw();buildHud();built=true},
 off(k,p){const o=L[k];return [p[0]+o[0],p[1]+o[1],p[2]+o[2]]},
 frame(t,s,st){if(!built)return;const cam=I.cam;let best='panel',bd=1e9;Object.entries(L).forEach(([k,o])=>{const d=Math.abs(cam.position.x-o[0]);if(d<bd){bd=d;best=k}});LOC=best;
  Object.entries(G).forEach(([k,g])=>g.visible=k===LOC);const e=ENV[LOC],o=L[LOC];S.background.set(e.bg);S.fog.color.set(e.bg);S.fog.near=e.fog[0];S.fog.far=e.fog[1];
  const K=I.KEY;K.position.set(o[0]+e.key[0],o[1]+e.key[1],o[2]+e.key[2]);K.target.position.set(o[0]+e.tg[0],o[1]+e.tg[1],o[2]+e.tg[2]);const sc=K.shadow.camera;sc.left=sc.bottom=-e.sh;sc.right=sc.top=e.sh;sc.near=Math.max(.02,e.far*.02);sc.far=e.far+5;sc.updateProjectionMatrix();K.target.updateMatrixWorld();
  if(LOC==='room')frameRoom(t,s);else if(LOC==='net')frameNet(t,s);else if(LOC==='cable')frameCable(t,s);else if(LOC==='gw')frameGw(t,s)},
 hud(R,t,s){const act=(s.cap||[]).filter(c=>t>=c[0]&&t<=c[1]).sort((a,b)=>a[0]-b[0]);HP.forEach(h=>h.m.visible=false);if(!act.length)return;
  act.slice(0,4).forEach((c,i)=>{const h=HP[i];drawCap(h,c[2],c[3]);const k=Math.min(1,(t-c[0])/.25,(c[1]-t)/.25);h.m.visible=true;h.m.material.opacity=k;const sc=.92+.08*ease(Math.min(1,(t-c[0])/.25));h.m.scale.set(sc,sc,1);h.m.position.set(0,-540+95+(act.length-1-i)*122,0)});
  R.autoClear=false;R.clearDepth();R.render(HS,HC);R.autoClear=true},
 get loc(){return LOC}};
})();
