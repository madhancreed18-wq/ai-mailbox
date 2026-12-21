import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import validator from 'gltf-validator';
const root=path.resolve('ep32-assets');
const names=['rj45-cable-cutaway','rj45-plug','modbus-gateway','eth-switch','eth-meter','scada-room','firewall'];
const refs={
 'eth-switch':['https://www.phoenixcontact.com/en-pc/products/industrial-ethernet-switch-fl-switch-1008e-2891065'],
 'modbus-gateway':['https://www.moxa.com/en/products/industrial-edge-connectivity/protocol-gateways/modbus-tcp-gateways/mgate-mb3180-mb3280-mb3480-series'],
 'eth-meter':['https://productinfo.se.com/pm5500/595e2aa946e0fb0001f715da/PM5500%20user%20manual/English/PM5500SeriesUserManualv02_0000044889.ditamap/$/C_Meter_PM5500SeriesMeterModels_0000034377'],
 'rj45-cable-cutaway':['https://www.belden.com/products/cable/ethernet-cable/industrial-ethernet-cable/7903a'],
};
const report={schema_version:1,coordinate_system:{units:'metres',up:'+Y',front:'+Z',origin:'bottom centre of mesh bounds',pivot_values:'mm in glTF coordinate system',camera_guides:'suggested only; no cameras embedded'},reference_policy:'Original unbranded educational geometry, using industrial product families as shape/scale references, not an exact manufacturer CAD model.',assets:{}};
for(const n of names){
 const bytes=fs.readFileSync(path.join(root,n+'.glb'));
 const len=bytes.readUInt32LE(12), j=JSON.parse(bytes.subarray(20,20+len).toString());
 if(bytes.toString('ascii',0,4)!=='glTF'||bytes.readUInt32LE(4)!==2||bytes.readUInt32LE(8)!==bytes.length)throw Error(n+' invalid GLB header');
 const vr=await validator.validateBytes(new Uint8Array(bytes),{uri:n+'.glb',maxIssues:100});
 const meta=JSON.parse(fs.readFileSync(path.join(root,n+'-meta.json'))),qa=JSON.parse(fs.readFileSync(path.join(root,n+'-qa.json')));
 const lookup=new Map(j.nodes.map((node,i)=>[node.name,{node,i}]));
 const missing=Object.keys(meta.nodes).filter(k=>!lookup.has(k));
 const ledNodes=j.nodes.filter(o=>o.name?.startsWith('led_')&&o.mesh!==undefined), ledMats=ledNodes.map(o=>j.meshes[o.mesh].primitives[0].material);
 const expectedLED=meta.requirements.led_count??ledNodes.length;
 const noEmbedded=(j.animations?.length??0)===0&&(j.cameras?.length??0)===0&&!(j.extensionsUsed??[]).includes('KHR_lights_punctual');
 const pathCount=lookup.get('a_path')?.node.children?.length??0;
 const portCounts=Object.values(qa.jack_contact_counts);
 const pass=vr.issues.numErrors===0&&!missing.length&&!qa.missing_nodes.length&&qa.origin_bottom_centre&&qa.led_materials_unique&&ledNodes.length===expectedLED&&new Set(ledMats).size===ledMats.length&&noEmbedded&&qa.no_lights_cameras_animations&&portCounts.every(k=>k===8)&&Object.values(qa.screen_uv).every(u=>u.pass)&&(!n.startsWith('rj45-')||qa.plug_pin_count===8)&&(n!=='rj45-cable-cutaway'||pathCount>=50&&qa.eight_cores)&&(n!=='scada-room'||qa.triangles<=250000&&qa.desk_height_mm===750&&qa.floor_contact)&&(n!=='modbus-gateway'||qa.eth_above_rs485);
 const proofs=fs.readdirSync(path.join(root,'proof')).filter(f=>f.startsWith(n+'-')).map(f=>'proof/'+f);
 const nodeNotes={};for(const [key,value] of Object.entries(meta.nodes)){const raw=lookup.get(key)?.node;nodeNotes[key]={...value,gltf_node_index:lookup.get(key)?.i,local_translation_m:raw?.translation??[0,0,0],local_rotation_xyzw:raw?.rotation??[0,0,0,1]};}
 const glCamera=p=>[p[0],p[2],-p[1]].map(v=>Math.round(v*1e7)/1e7);
 report.assets[n]={file:n+'.glb',size_bytes:bytes.length,sha256:crypto.createHash('sha256').update(bytes).digest('hex'),dimensions_mm:qa.dimensions_mm,triangles:qa.triangles,requirements:meta.requirements,nodes:nodeNotes,proofs,editable_source:'source/'+n+'.blend',camera_guides:meta.camera_guides.map(g=>({location_m:glCamera(g.location),target_m:glCamera(g.target),ortho_scale_m:g.ortho_mm/1000})),qa:{...qa,gltf_validator:{errors:vr.issues.numErrors,warnings:vr.issues.numWarnings,infos:vr.issues.numInfos,hints:vr.issues.numHints,messages:vr.issues.messages},gltf_node_count:j.nodes.length,embedded_cameras_lights_animations:!noEmbedded,pass},reference_families:refs[n]??[]};
 console.log(n,'PASS?',pass,'errors',vr.issues.numErrors,'warnings',vr.issues.numWarnings,'tris',qa.triangles,'bytes',bytes.length);if(!pass)process.exitCode=1;
}
report.all_pass=Object.values(report.assets).every(x=>x.qa.pass);
report.notes=['Cable jacket is 1000 mm excluding connector; total assembly is about 1022 mm.','Room is intentionally open front with partial side walls for camera access.','Blank display surfaces have independent node names and full rectangular UVs.','Proof renders are physically separate from assets; GLBs contain no cameras, lights, or animations.','Mating geometry is illustrative; not a tested electrical/mechanical part or certified CAD.','Blender 5.3.1 clean reimport and Khronos glTF validation; target Blender 4.3 integration has not been executed.'];
fs.writeFileSync(path.join(root,'manifest.json'),JSON.stringify(report,null,2));
