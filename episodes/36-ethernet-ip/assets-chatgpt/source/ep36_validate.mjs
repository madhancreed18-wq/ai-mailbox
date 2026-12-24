import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { createRequire } from 'node:module';
const require=createRequire(import.meta.url);
const validator=require(process.env.GLTF_VALIDATOR_PATH||'gltf-validator');
const root=path.resolve(process.argv[2]||path.join(path.dirname(new URL(import.meta.url).pathname),'..'));
const names=['eip-plc','eip-adapter','eip-drive','switch-unmanaged','switch-managed','eth-cable','m12-plug','ip-camera','packaging-line'];
const refs={
'eip-plc':['https://literature.rockwellautomation.com/idc/groups/literature/documents/in/5069-in013_-en-p.pdf','https://literature.rockwellautomation.com/idc/groups/literature/documents/rm/5069-rm001_-en-p.pdf'],
'eip-adapter':['https://literature.rockwellautomation.com/idc/groups/literature/documents/in/1734-in040_-en-p.pdf','https://literature.rockwellautomation.com/idc/groups/literature/documents/sg/1734-sg001_-en-p.pdf'],
'eip-drive':['https://literature.rockwellautomation.com/idc/groups/literature/documents/ap/pflex-ap011_-en-p.pdf','https://literature.rockwellautomation.com/idc/groups/literature/documents/um/520com-um001_-en-e.pdf'],
'switch-unmanaged':['https://www.phoenixcontact.com/en-gb/products/switch-fl-switch-sfn-8tx-24vac-2891020'],
'switch-managed':['https://www.moxa.com/en/products/industrial-network-infrastructure/ethernet-switches/layer-2-managed-switches/eds-408a-series/eds-408a-eip'],
'm12-plug':['https://www.te.com/en/product-CAT-SI113-M1D.html'],
'eth-cable':['https://www.te.com/en/product-CAT-SI113-M1D.html'],
'ip-camera':['https://www.te.com/en/product-CAT-SI113-M1D.html'],
'packaging-line':[]};
let manifest={schema_version:1,repository_episode:'36-ethernet-ip',coordinate_system:{units:'metres',up:'+Y',front:'+Z',origin:'bottom centre of mesh bounds',pivot_values:'mm in glTF coordinate system',anchor_axis:'local +Z points into the socket or along declared insertion axis. Use world transform from anchor node. Render directions are Blender-native coordinates.'},reference_policy:'Original unbranded industrial educational approximations, not manufacturer CAD or certified electrical drawings.',assets:{}};
let all=true;
for(const n of names){
  const b=fs.readFileSync(path.join(root,n+'.glb')),meta=JSON.parse(fs.readFileSync(path.join(root,n+'-meta.json')));
  const gltf=JSON.parse(b.subarray(20,20+b.readUInt32LE(12)).toString('utf8').trim());
  const r=await validator.validateBytes(new Uint8Array(b),{uri:n+'.glb',maxIssues:10000});
  const qaPath=path.join(root,n+'-qa.json'), qa=fs.existsSync(qaPath)?JSON.parse(fs.readFileSync(qaPath)):null;
  let nodes={};
  for(const [i,o] of gltf.nodes.entries()){
    const m=meta.nodes[o.name]||{};nodes[o.name]={...m,gltf_node_index:i,local_translation_m:o.translation||[0,0,0],local_rotation_xyzw:o.rotation||[0,0,0,1]};
  }
  let wrong=Object.keys(meta.required_nodes).filter(k=>!nodes[k]);
  const errors=r.issues.numErrors,warnings=r.issues.numWarnings;
  const ok=errors===0&&wrong.length===0&&qa?.pass===true;
  console.log(n,'errors',errors,'warnings',warnings,'missing',wrong.length,'geometry',qa?.pass,'triangles',qa?.triangles,'bytes',b.length);
  if(errors||warnings)console.log(JSON.stringify(r.issues.messages.filter(x=>x.severity<=1)));
  all&&=ok;
  manifest.assets[n]={file:n+'.glb',size_bytes:b.length,sha256:crypto.createHash('sha256').update(b).digest('hex'),dimensions_mm:meta.dimensions_mm,triangles:qa?.triangles,source:meta.source,requirements:meta.requirements,ports:meta.ports,nodes,required_nodes:meta.required_nodes,camera_guides:meta.camera_guides,reference_urls:refs[n],proofs:fs.readdirSync(path.join(root,'proof')).filter(p=>p.startsWith(n+'-')&&p.endsWith('.jpg')).map(p=>'proof/'+p),qa,validator:{version:r.validatorVersion,errors,warnings,infos:r.issues.numInfos,hints:r.issues.numHints,missing_required_nodes:wrong,pass:ok}};
}
manifest.pass=all;
fs.writeFileSync(path.join(root,'manifest.json'),JSON.stringify(manifest,null,2)+'\n');
if(!all)process.exitCode=1;
