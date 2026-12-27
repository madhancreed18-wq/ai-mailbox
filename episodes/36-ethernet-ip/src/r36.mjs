// node r34.mjs SEG OUTDIR stills t1 t2 ... | frames n0 n1 | probe
import { chromium } from 'playwright';import fs from 'fs';import path from 'path';
const [SEG,OUT,MODE,...R]=process.argv.slice(2);const W=+(process.env.RW||1920),H=+(process.env.RH||1080);
const REPO='/home/claude/madhancreed18-wq/ai-mailbox';const SRC=REPO+'/episodes/36-ethernet-ip/src';const S34=REPO+'/episodes/34-profinet/src';
const SETS=[[REPO+'/episodes/36-ethernet-ip/assets-chatgpt',''],[REPO+'/episodes/34-profinet/assets-chatgpt','',['pn-plug']],[REPO+'/episodes/31-modbus-rtu/assets-chatgpt','e31_',['hmi-7in']]];
fs.mkdirSync(OUT,{recursive:true});
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:W,height:H}});let ERR=0;p.on('pageerror',e=>{ERR++;console.log('PAGEERR',e.message)});p.on('console',m=>{if(m.type()==='error'){ERR++;console.log('CONSOLE',m.text())}else if(process.env.LOG)console.log(m.text())});
await p.goto('file://'+REPO+'/app/_h.html');await p.waitForFunction(()=>window.EP28G_READY,null,{timeout:120000});
const glbs=[];for(const [dir,pre,only] of SETS)fs.readdirSync(dir).filter(f=>f.endsWith('.glb')&&(!only||only.includes(f.replace('.glb','')))).forEach(f=>glbs.push([pre+f.replace('.glb','').replace(/-/g,'_'),fs.readFileSync(dir+'/'+f).toString('base64')]));
await p.evaluate(async G=>{window.G34={};const L=new GLTFLoaderX();for(const [n,b64] of G){const bin=Uint8Array.from(atob(b64),c=>c.charCodeAt(0)).buffer;const g=await new Promise((res,rej)=>L.parse(bin,'',res,rej));window.G34[n]=g.scene}},glbs);
await p.addScriptTag({path:S34+'/r34scene.js'});await p.addScriptTag({path:SRC+'/loc36.js'});await p.addScriptTag({path:SRC+'/studio36.js'});await p.addScriptTag({path:SRC+'/shots36.js'});
if(process.env.DBG)await p.evaluate(()=>window.DBG34=1);await p.evaluate(([w,h])=>R34.init(w,h),[W,H]);
if(MODE==='probe'){console.log(await p.evaluate(q=>R34.probe(q),R[0]||''));await b.close();process.exit(0)}
const seg=await p.evaluate(s=>{const S=window.SHOTS36()[s];R34.setSeg(S);return {t0:S.t0,t1:S.t1}},SEG);
const save=(f,d)=>fs.writeFileSync(f,Buffer.from(d.split(',')[1],'base64'));
if(MODE==='stills'){for(const t of R){await p.evaluate(t=>{for(let k=8;k>0;k--)R34.frame(t-k/30,true)},+t);const d=await p.evaluate(t=>R34.frame(t),+t);save(`${OUT}/${SEG}-${t}.jpg`,d)}}
else{const N=Math.round((seg.t1-seg.t0)*30);const n0=+(R[0]||0),n1=Math.min(+(R[1]||N),N);
 for(let i=n0;i<n1;i+=10){const ds=await p.evaluate(([i,j,t0])=>{const o=[];for(let k=i;k<j;k++)o.push(R34.frame(t0+k/30));return o},[i,Math.min(i+10,n1),seg.t0]);ds.forEach((d,k)=>save(`${OUT}/f${String(i+k).padStart(5,'0')}.jpg`,d))}}
await b.close();console.log('errs '+ERR);
