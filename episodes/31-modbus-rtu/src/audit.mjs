import { chromium } from 'playwright';import fs from 'fs';import path from 'path';
const [HTML,SRC,NOCLAMP]=process.argv.slice(2);const REPO=path.resolve(path.dirname(HTML),'..');const A=REPO+'/episodes/31-modbus-rtu/assets-chatgpt';
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+path.resolve(HTML));await p.waitForFunction(()=>window.EP28G_READY);await p.evaluate(()=>window.EP28G_READY);
const glbs=fs.readdirSync(A).filter(f=>f.endsWith('.glb')).map(f=>[f.replace('.glb',''),fs.readFileSync(A+'/'+f).toString('base64')]);
await p.evaluate(async G=>{const L=new GLTFLoaderX();for(const [n,b64] of G){const bin=Uint8Array.from(atob(b64),c=>c.charCodeAt(0)).buffer;const g=await new Promise((res,rej)=>L.parse(bin,'',res,rej));window.EP28G['m31_'+n]=g.scene}},glbs);
await p.evaluate(t=>{window.TIMING31=JSON.parse(t)},fs.readFileSync(SRC+'/timing.json','utf8'));
await p.addScriptTag({path:SRC+'/r31scene.js'});await p.addScriptTag({path:SRC+'/shots31.js'});
const out=await p.evaluate(nc=>{window.NORENDER31=1;window.AUDIT31=1;if(nc)window.NOCLAMP31=1;R31.init(1920,1080);const S=SHOTS31(R31.wp);const res=[];
 for(const k of Object.keys(S)){const s=S[k];R31.setSeg(s);for(let t=s.t0;t<s.t1;t+=1/15){R31.AUD.length=0;R31.frame(t);if(R31.AUD.length)res.push([k,+t.toFixed(2),[...new Set(R31.AUD)].join(' | ')])}}return res},NOCLAMP==='1');
fs.writeFileSync('/tmp/r31/audit'+(NOCLAMP==='1'?'_noclamp':'')+'.json',JSON.stringify(out));
const byS={};out.forEach(([k,t,m])=>{(byS[k]=byS[k]||[]).push(t)});for(const k in byS){const ts=byS[k];console.log(k,ts.length,'frames',ts[0],'-',ts[ts.length-1])}
console.log('total',out.length);await b.close();
