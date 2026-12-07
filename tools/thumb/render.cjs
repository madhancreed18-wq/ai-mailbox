// usage: node render.cjs <variant> <out.png>
const {chromium}=require('playwright');const path=require('path');
(async()=>{const[v,out]=process.argv.slice(2);const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1280,height:720}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+path.resolve(__dirname,'thumb.html')+'#'+v);await p.waitForFunction(()=>document.title==='done',null,{timeout:20000}).catch(()=>{});
await p.locator('#c').screenshot({path:out});console.log(out,errs);await b.close()})();
