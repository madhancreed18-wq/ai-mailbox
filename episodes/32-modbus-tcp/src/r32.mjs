// node r31.mjs HTML SRCDIR SEG OUTDIR stills t1 t2 ... | frames n0 n1
import { chromium } from 'playwright';import fs from 'fs';import path from 'path';
const [HTML,SRC,SEG,OUT,MODE,...R]=process.argv.slice(2);const W=+(process.env.RW||1920),H=+(process.env.RH||1080);
const REPO=path.resolve(path.dirname(HTML),'..');const A=REPO+'/episodes/31-modbus-rtu/assets-chatgpt';const A32=REPO+'/episodes/32-modbus-tcp/assets-chatgpt';const S31=REPO+'/episodes/31-modbus-rtu/src';
fs.mkdirSync(OUT,{recursive:true});
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:W,height:H}});p.on('pageerror',e=>console.log('PAGEERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});
await p.goto('file://'+path.resolve(HTML));await p.waitForFunction(()=>window.EP28G_READY,null,{timeout:120000});
await p.evaluate(()=>window.EP28G_READY);
const glbs=fs.readdirSync(A).filter(f=>f.endsWith('.glb')).map(f=>[f.replace('.glb',''),fs.readFileSync(A+'/'+f).toString('base64')]);
fs.readdirSync(A32).filter(f=>f.endsWith('.glb')).forEach(f=>glbs.push(['e32_'+f.replace('.glb','').replace(/-/g,'_'),fs.readFileSync(A32+'/'+f).toString('base64')]));
if(false)fs.readdirSync(A+'/v4').filter(f=>f.endsWith('.glb')).forEach(f=>glbs.push(['v4_'+f.replace('.glb','').replace(/-/g,'_'),fs.readFileSync(A+'/v4/'+f).toString('base64')]));
const st=process.env.STICK||'/none';if(fs.existsSync(st)){const b64=fs.readFileSync(st).toString('base64');glbs.push(['stickman',b64],['stickman2',b64])}
await p.evaluate(async G=>{const L=new GLTFLoaderX();for(const [n,b64] of G){const bin=Uint8Array.from(atob(b64),c=>c.charCodeAt(0)).buffer;const g=await new Promise((res,rej)=>L.parse(bin,'',res,rej));const sc=g.scene;sc.userData.animations=g.animations;window.EP28G['m31_'+n]=sc}},glbs);
const tl=false?fs.readFileSync(SRC+'/timing.json','utf8'):'null';await p.evaluate(t=>{window.TIMING31=JSON.parse(t)},tl);
await p.addScriptTag({path:S31+'/r31scene.js'});await p.addScriptTag({path:SRC+'/loc32.js'});await p.addScriptTag({path:S31+'/shots31.js'});await p.addScriptTag({path:SRC+'/shots32.js'});
await p.evaluate(([w,h])=>R31.init(w,h),[W,H]);
const seg=await p.evaluate(s=>{const S=window.SHOTS32(R31.wp)[s];R31.setSeg(S);return {t0:S.t0,t1:S.t1}},SEG);
const save=(f,d)=>fs.writeFileSync(f,Buffer.from(d.split(',')[1],'base64'));
if(MODE==='stills'){for(const t of R){await p.evaluate(t=>{for(let k=20;k>0;k--)R31.frame(t-k/30)},+t);const d=await p.evaluate(t=>R31.frame(t),+t);save(`${OUT}/${SEG}-${t}.jpg`,d)}}
else{const N=Math.round((seg.t1-seg.t0)*30);const n0=+(R[0]||0),n1=Math.min(+(R[1]||N),N);
 if(n0>0)await p.evaluate(([n0,t0])=>{for(let k=Math.max(0,n0-20);k<n0;k++)R31.frame(t0+k/30)},[n0,seg.t0]);
 for(let i=n0;i<n1;i+=10){const ds=await p.evaluate(([i,j,t0])=>{const o=[];for(let k=i;k<j;k++)o.push(R31.frame(t0+k/30));return o},[i,Math.min(i+10,n1),seg.t0]);ds.forEach((d,k)=>save(`${OUT}/f${String(i+k).padStart(5,'0')}.jpg`,d))}}
await b.close();console.log('errs 0');
