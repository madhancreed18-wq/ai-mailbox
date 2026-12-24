import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import validator from 'gltf-validator';
const root=path.resolve(process.argv[2]||'ep35-assets');
const names=['pb-cable','pb-connector','pb-drive','pb-plc','bottling-line','pb-repeater'];
const refs={
 'pb-cable':['https://www.profibus.com/download/profibus-installation-guidelines','https://cache.industry.siemens.com/dl/files/591/35222591/att_105793/v1/mn_pbnets_76.pdf'],
 'pb-connector':['https://sieportal.siemens.com/en-sg/products-services/detail/6ES7972-0BA42-0XA0','https://cache.industry.siemens.com/dl/files/857/109793857/att_1055387/v1/profibus_connector_manual_en-US_en-US.pdf','https://cache.industry.siemens.com/dl/files/591/35222591/att_105793/v1/mn_pbnets_76.pdf'],
 'pb-drive':['https://library.e.abb.com/public/61d1c17bd80c47a5819a85752ec9ebcc/EN_FPBA_01_UM_H_A4.pdf'],
 'pb-plc':['https://cache.industry.siemens.com/dl/files/914/59191914/att_86487/v1/s71500_cpu1516_3_pn_dp_manual_en-US_en-US.pdf'],
 'pb-repeater':['https://sieportal.siemens.com/en-gb/products-services/10008350']
};
const required={
 'pb-cable':['a_path','jacket_left','jacket_right','foil_left','foil_right','core_A_green','core_B_red'],
 'pb-connector':['lid','term_switch','sw_contact_out','sw_contact_term','a_plug_tip','a_IN','a_OUT','a_A1','a_B1','a_A2','a_B2','r_390_top','r_220','r_390_bot'],
 'pb-drive':['port_dp','rot_x10','rot_x1','led_bf','led_sf','led_run','disp','name_plate','profibus_option_card'],
 'pb-plc':['port_dp','port_x1p1','port_x1p2','port_x2p1','flap','led_run','led_error','led_maint','disp'],
 'bottling-line':['a_slot_new','a_plc',...Array.from({length:5},(_,i)=>`drive_${i+1}`),...Array.from({length:5},(_,i)=>`a_drive_${i+1}_port`),...Array.from({length:20},(_,i)=>`bottle_${i}`)],
 'pb-repeater':['port_seg1','port_seg2','led_seg1_rx','led_seg1_fault','led_seg2_rx','led_seg2_fault']
};
const report={schema_version:1,repository_episode:'35-profibus',coordinate_system:{units:'metres',up:'+Y',front:'+Z',origin:'bottom centre of mesh bounds',pivot_values:'mm in glTF coordinate system',camera_guides:'Suggested cameras, not embedded. Proof images use independently fitted close or full framing.'},reference_policy:'Original unbranded educational industrial models. Manufacturer manuals/reference families consulted for topology and approximate envelope; not proprietary CAD or certified electrical drawings.',assets:{}};
const models={};
for(const n of names){
 const bytes=fs.readFileSync(path.join(root,n+'.glb'));
 if(bytes.toString('ascii',0,4)!=='glTF'||bytes.readUInt32LE(4)!==2||bytes.readUInt32LE(8)!==bytes.length)throw Error(n+' invalid GLB header');
 const len=bytes.readUInt32LE(12),j=JSON.parse(bytes.subarray(20,20+len).toString());models[n]=j;
 const v=await validator.validateBytes(new Uint8Array(bytes),{uri:n+'.glb',maxIssues:100});
 const meta=JSON.parse(fs.readFileSync(path.join(root,n+'-meta.json'))),qa=JSON.parse(fs.readFileSync(path.join(root,n+'-qa.json')));
 const lookup=new Map(j.nodes.map((node,i)=>[node.name,{node,i}]));
 const missing=[...new Set([...Object.keys(meta.nodes),...required[n]])].filter(k=>!lookup.has(k));
 const noEmbedded=(j.animations?.length??0)===0&&(j.cameras?.length??0)===0&&!(j.extensionsUsed??[]).includes('KHR_lights_punctual');
 const texturesEmbedded=(j.images??[]).every(x=>x.bufferView!==undefined||x.uri?.startsWith('data:'));
 const tris=j.nodes.reduce((sum,node)=>sum+(node.mesh===undefined?0:j.meshes[node.mesh].primitives.reduce((s,p)=>s+(p.mode===undefined||p.mode===4?(p.indices===undefined?j.accessors[p.attributes.POSITION].count:j.accessors[p.indices].count)/3:0),0)),0);
 const proofs=fs.readdirSync(path.join(root,'proof')).filter(f=>f.startsWith(n+'-')&&f.endsWith('.jpg')).map(f=>'proof/'+f).sort();
 const screens={};for(const k of ['disp','name_plate'])if(lookup.has(k))screens[k]=lookup.get(k).node.mesh!==undefined;
 const nodeNotes={};for(const [key,val] of Object.entries(meta.nodes)){const item=lookup.get(key),raw=item?.node;nodeNotes[key]={...val,gltf_node_index:item?.i,local_translation_m:raw?.translation??[0,0,0],local_rotation_xyzw:raw?.rotation??[0,0,0,1]};}
 const desc=(i)=>[i,...(j.nodes[i].children??[]).flatMap(desc)];
 let drive_instances;
 if(n==='bottling-line'){
   drive_instances=Array.from({length:5},(_,i)=>{const rootName=`drive_${i+1}`,indices=desc(lookup.get(rootName).i),nodes={};for(const field of ['port_dp','rot_x10','rot_x1','led_bf','led_sf','led_run','disp','name_plate']){const match=indices.filter(index=>j.nodes[index].name===field||j.nodes[index].name?.startsWith(field+'.'));if(match.length!==1)throw Error(`${rootName} ${field}: ${match.length}`);const index=match[0];nodes[field]={name:j.nodes[index].name,index};}return {root:rootName,root_node_index:lookup.get(rootName).i,port_anchor:`a_drive_${i+1}_port`,nodes}});
 }
 const gcam=p=>[p[0],p[2],-p[1]].map(x=>Math.round(x*1e7)/1e7);
 const pass=v.issues.numErrors===0&&!missing.length&&qa.pass&&texturesEmbedded&&noEmbedded&&tris===qa.triangles&&proofs.length>=3&&Object.values(screens).every(Boolean);
 report.assets[n]={file:n+'.glb',size_bytes:bytes.length,sha256:crypto.createHash('sha256').update(bytes).digest('hex'),dimensions_mm:qa.dimensions_mm,triangles:qa.triangles,requirements:meta.requirements,nodes:nodeNotes,...(drive_instances?{drive_instances}:{}),proofs,editable_source:'source/'+n+'.blend',camera_guides:meta.camera_guides.map(g=>({location_m:gcam(g.location),target_m:gcam(g.target),ortho_scale_m:g.ortho_mm/1000})),qa:{...qa,missing_required_nodes:missing,embedded_textures:texturesEmbedded,glb_counted_instance_triangles:tris,gltf_mesh_count:j.meshes.length,gltf_node_count:j.nodes.length,embedded_cameras_lights_animations:!noEmbedded,gltf_validator:{errors:v.issues.numErrors,warnings:v.issues.numWarnings,infos:v.issues.numInfos,messages:v.issues.messages.filter(x=>x.severity<2)},pass},reference_families:refs[n]??[]};
 console.log(n,'pass',pass,'specific',qa.specific_pass,'common',qa.common_pass,'errors',v.issues.numErrors,'warnings',v.issues.numWarnings,'tris',tris,'proofs',proofs.length);if(!pass)process.exitCode=1;
}
const extent=(j,nodeName)=>{const node=j.nodes.find(n=>n.name===nodeName);if(!node)throw Error('Missing '+nodeName);const a=j.accessors[j.meshes[node.mesh].primitives[0].attributes.POSITION];return a.max.map((x,i)=>Math.round((x-a.min[i])*1e6)/1e3)};
const plug=extent(models['pb-connector'],'a_plug_tip_mating_shell'),socket=extent(models['pb-drive'],'port_dp_mating_shell');
const femaleApproxInner=[socket[0]*.89,socket[1]*.80];
// Mesh extent in glTF local coordinates is X width/Y height. Exact mating CAD fit not claimed.
const fit=plug[0]<femaleApproxInner[0]&&plug[1]<femaleApproxInner[1];
report.connector_mating={male_shell_extent_mm:plug,female_shell_extent_mm:socket,approx_female_inner_width_height_mm:femaleApproxInner,smaller_male_shell_envelope:fit,plug_mating_anchor:'a_plug_tip',female_anchor:'port_dp',plug_normal_gltf:[0,0,-1],female_normal_gltf:[0,0,1],align:'Mailbox 213: both asset roots retain identity rotation. connector.position = drive.port_dp.worldPosition - connector.a_plug_tip.worldPosition (for untransformed connector root), with no extra insertion travel. Plug normal -Z faces socket normal +Z; front switch/labels remain +Z. Illustrative fit, not tolerance-certified CAD.',validation:report.assets['pb-connector'].qa.mailbox_213?.mating};
report.assets['pb-connector'].requirements.outlet_anchor_local_axis_gltf=[0,1,0];
report.assets['pb-connector'].requirements.plug_anchor_local_forward_axis_gltf=[0,0,1];
report.all_pass=Object.values(report.assets).every(x=>x.qa.pass)&&fit&&report.assets['pb-connector'].qa.mailbox_213?.pass===true;
if(!report.all_pass)process.exitCode=1;
report.notes=['GLBs are production models; the native .blend files are editable. Proof cameras/lights are not embedded.','Termination is explicitly modeled as an educational ganged mechanism, not actual vendor PCB or safety certification. Apply the 3 listed ON local transform deltas simultaneously; default all OFF. ON contacts reconnect resistor taps to A/B and visibly disconnect OUT from incoming A/B.','PROFIBUS A green = pin 8, B red = pin 3, VP +5 V = pin 6, DGND = pin 5; resistor network +5V–390Ω–B–220Ω–A–390Ω–DGND.','Rotary 0 at 12 o’clock, digits increase clockwise on face: angle −36° × digit around local glTF +Z.','Bottling scene contains five source-equivalent drive roots with shared static geometry; LED and screen material variations remain independent. a_slot_new is between drive_3 and drive_4; a_plc is left of drive_1.','Model proportions and layouts are original and approximate; teaching asset only, not physical wiring/installation instructions.'];
fs.writeFileSync(path.join(root,'manifest.json'),JSON.stringify(report,null,2));
console.log('ALL_PASS',report.all_pass,'mating',JSON.stringify(report.connector_mating));
