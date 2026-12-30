// node r34.mjs SEG OUTDIR stills t1 t2 ... | frames n0 n1 | probe
import { chromium } from 'playwright';import fs from 'fs';import path from 'path';
const [SEG,OUT,MODE,...R]=process.argv.slice(2);const W=+(process.env.RW||1920),H=+(process.env.RH||1080);
const REPO='/home/claude/madhancreed18-wq/ai-mailbox';const SRC=REPO+'/episodes/38-opcua-mqtt/src';const S34=REPO+'/episodes/34-profinet/src';
const SETS=[[REPO+'/episodes/38-opcua-mqtt/assets-chatgpt','']];
fs.mkdirSync(OUT,{recursive:true});
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:W,height:H}});let ERR=0;p.on('pageerror',e=>{ERR++;console.log('PAGEERR',e.message)});p.on('console',m=>{if(m.type()==='error'){ERR++;console.log('CONSOLE',m.text())}else if(process.env.LOG)console.log(m.text())});
await p.goto('file://'+REPO+'/app/_h.html');await p.waitForFunction(()=>window.EP28G_READY,null,{timeout:120000});
const glbs=[];for(const [dir,pre,only] of SETS)fs.readdirSync(dir).filter(f=>f.endsWith('.glb')&&(!only||only.includes(f.replace('.glb','')))).forEach(f=>glbs.push([pre+f.replace('.glb','').replace(/-/g,'_'),fs.readFileSync(dir+'/'+f).toString('base64')]));
await p.evaluate(async G=>{window.G34={};const L=new GLTFLoaderX();for(const [n,b64] of G){const bin=Uint8Array.from(atob(b64),c=>c.charCodeAt(0)).buffer;const g=await new Promise((res,rej)=>L.parse(bin,'',res,rej));window.G34[n]=g.scene}},glbs);

const d=await p.evaluate(()=>{const T=THREE;const R=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});R.setSize(2400,1500);R.setClearColor(0,0);R.toneMapping=T.ACESFilmicToneMapping;R.outputColorSpace=T.SRGBColorSpace;R.shadowMap.enabled=true;
const S=new T.Scene();const pm=new T.PMREMGenerator(R),es=new T.Scene();es.add(new T.Mesh(new T.SphereGeometry(20,32,16),new T.MeshBasicMaterial({side:T.BackSide,color:'#aab6c4'})));[[0,9,2,9,4,5],[8,4,5,3,6,5],[-9,5,3,2,7,4]].forEach(([a,b,c,w,h,k])=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(k,k,k),side:T.DoubleSide}));m.position.set(a,b,c);m.lookAt(0,0,0);es.add(m)});S.environment=pm.fromScene(es,.02).texture;S.environmentIntensity=.8;
const K=new T.DirectionalLight('#fff4e4',2.2);K.position.set(2,4,5);S.add(K);
const find=(r,n)=>{let x;r.traverse(o=>{if(!x&&o.name===n)x=o});return x};
const put=(o,x,y,z,h,ry)=>{const g=new T.Group(),q=new T.Group();q.add(o);g.add(q);const b=new T.Box3().setFromObject(q);const k=h/(b.max.y-b.min.y);q.position.set(-(b.min.x+b.max.x)/2,-b.min.y,-(b.min.z+b.max.z)/2);g.scale.setScalar(k);g.position.set(x,y,z);g.rotation.y=ry;S.add(g)};
const G=window.G34;const iso=(k,n)=>{const o=find(G[k].clone(true),n);o.removeFromParent();return o};
const names=[];G.subscriber_devices.traverse(o=>names.push(o.name));
const plc=iso('mixed_plc_line','plc_b');const pn=[];plc.traverse(o=>pn.push(o.name));
put(plc,-1.6,1.2,0,1.75,.3);put(G.edge_gateway.clone(true),-1.0,-.1,.6,1.05,.3);put(G.cloud_node.clone(true),1.05,.55,-.2,1.95,-.25);
const ph=iso('subscriber_devices','phone');const sc=find(ph,'phone_screen');const c=document.createElement('canvas');c.width=400;c.height=800;const x=c.getContext('2d');x.fillStyle='#0b1220';x.fillRect(0,0,400,800);x.textAlign='center';x.fillStyle='#cbd5e1';x.font='bold 52px Arial';x.fillText('LINE 1',200,200);x.fillStyle='#4ade80';x.font='bold 100px Arial';x.fillText('72.4°',200,400);x.fillText('ON',200,600);const t=new T.CanvasTexture(c);t.flipY=false;t.colorSpace=T.SRGBColorSpace;if(sc)sc.material=new T.MeshBasicMaterial({map:t,toneMapped:false});
put(ph,2.05,-.15,1.0,1.6,-.3);
const tube=(a,m,b,col)=>{S.add(new T.Mesh(new T.TubeGeometry(new T.QuadraticBezierCurve3(new T.Vector3(...a),new T.Vector3(...m),new T.Vector3(...b)),60,.045,14),new T.MeshStandardMaterial({color:col,roughness:.4})))};
tube([-1.95,1.25,.3],[-2.2,.3,.6],[-1.4,.25,.75],'#14b8a6');tube([-.6,.3,.95],[.1,-.3,1.0],[.55,.75,.4],'#f97316');
const cam=new T.PerspectiveCamera(24,1.6,.1,50);cam.position.set(.1,2.0,9.6);cam.lookAt(.2,1.05,0);R.render(S,cam);return{u:R.domElement.toDataURL('image/png'),names,pn:pn.slice(0,20)}});
fs.writeFileSync(OUT+'/cluster.png',Buffer.from(d.u.split(',')[1],'base64'));console.log(d.names.join(' ').slice(0,300),d.pn.join(' '));await b.close();
