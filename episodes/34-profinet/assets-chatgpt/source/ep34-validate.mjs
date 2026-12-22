import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import validator from 'gltf-validator';
const root=path.resolve('ep34-assets');
const names=['packing-line','pn-remote-io','pn-plc','pn-cable','pn-plug','pn-drive','hardwired-bundle'];
const refs={
 'pn-plc':['https://support.industry.siemens.com/cs/attachments/109977233/s71500_cpu1511_1_pn_dtc_manual_en-US_en-US.pdf'],
 'pn-remote-io':['https://support.industry.siemens.com/cs/attachments/109977116/et200sp_im_155_6_pn_ba_manual_en-US_en-US.pdf','https://support.industry.siemens.com/cs/attachments/109826046/et200sp_im_155_6_pn_st_manual_zh-CHS_zh-CHS.pdf'],
 'pn-drive':['https://support.industry.siemens.com/cs/attachments/109791930/G120_fieldbus_fct_man_1120_en-US.pdf'],
 'pn-cable':['https://www.profibus.fr/wp-content/uploads/2021/04/PN-Cabling-Guide_2252_V411_Oct19.pdf','https://us.profinet.com/wp-content/uploads/2018/02/PROFINET_Assembling_8072_V28_Sep19.pdf'],
 'pn-plug':['https://www.profibus.fr/wp-content/uploads/2021/04/PN-Cabling-Guide_2252_V411_Oct19.pdf']
};
const report={schema_version:1,episode_owner:'EP33 PROFINET',repository_episode:'34-profinet',coordinate_system:{units:'metres',up:'+Y',front:'+Z',origin:'bottom centre of mesh bounds',pivot_values:'mm in glTF coordinate system',camera_guides:'suggested only; no cameras embedded'},reference_policy:'Original unbranded illustrative educational industrial geometry. Product family manuals used for envelope, topology, connector references; internal PCB layout is conceptual, not proprietary teardown.',assets:{}};
for(const n of names){
 const f=path.join(root,n+'.glb'),bytes=fs.readFileSync(f);const len=bytes.readUInt32LE(12),j=JSON.parse(bytes.subarray(20,20+len).toString());
 if(bytes.toString('ascii',0,4)!=='glTF'||bytes.readUInt32LE(4)!==2||bytes.readUInt32LE(8)!==bytes.length)throw Error(n+' invalid header');
 const v=await validator.validateBytes(new Uint8Array(bytes),{uri:n+'.glb',maxIssues:100});
 const meta=JSON.parse(fs.readFileSync(path.join(root,n+'-meta.json'))),qa=JSON.parse(fs.readFileSync(path.join(root,n+'-qa.json')));
 const lookup=new Map(j.nodes.map((node,i)=>[node.name,{node,i}]));
 const missing=Object.keys(meta.nodes).filter(k=>!lookup.has(k));
 const ledNodes=j.nodes.filter(o=>o.mesh!==undefined&&Object.hasOwn(meta.nodes,o.name)&&(/^(led_|sensor_led_|valve_led_)/.test(o.name??'')||/^(di1|di2|dq)_led_\d+$/.test(o.name??'')));
 const ledMats=ledNodes.map(o=>j.meshes[o.mesh].primitives[0].material);
 const independentLED=new Set(ledMats).size===ledMats.length&&ledMats.length===qa.led_count;
 const noEmbedded=(j.animations?.length??0)===0&&(j.cameras?.length??0)===0&&!(j.extensionsUsed??[]).includes('KHR_lights_punctual');
 const texturesEmbedded=(j.images??[]).every(x=>x.bufferView!==undefined||x.uri?.startsWith('data:'));
 const proofs=fs.readdirSync(path.join(root,'proof')).filter(f=>f.startsWith(n+'-')&&f.endsWith('.jpg')).map(f=>'proof/'+f).sort();
 let specific=true;
 if(n==='packing-line')specific=qa.triangles<=300000&&qa.plate_sweep_collision_nodes.length===0&&qa.rod_overlap_body_full_stroke_mm>0&&qa.packet_fits_guides&&qa.packet_landing_inside_box&&qa.box_rim_below_belt&&Math.abs(qa.belt_length_mm-2500)<6;
 if(n==='pn-remote-io')specific=qa.channel_leds===48&&qa.terminal_anchors===48&&qa.switch_chip_count===1&&qa.switch_between_ports_x&&qa.led_count===53;
 if(n==='pn-plc')specific=qa.rail_length_mm===482&&qa.flap_pivot_at_top&&qa.led_count===6;
 if(n==='pn-cable')specific=qa.cores===4&&qa.path_children>=100&&qa.braid_strands===48&&qa.plugs===2;
 if(n==='pn-plug')specific=qa.contact_count===8&&qa.four_colored_cores===4;
 if(n==='pn-drive')specific=qa.capacitors===4&&qa.igbt_present&&qa.heatsink_present&&qa.power_terminal_anchors===6;
 if(n==='hardwired-bundle')specific=qa.wire_count===48&&Math.abs(qa.tray_length_mm-1500)<1;
 const pass=v.issues.numErrors===0&&!missing.length&&qa.pass_common&&independentLED&&noEmbedded&&texturesEmbedded&&specific&&proofs.length>=3;
 const nodeNotes={};for(const [key,val] of Object.entries(meta.nodes)){let item=lookup.get(key),raw=item?.node;nodeNotes[key]={...val,gltf_node_index:item?.i,local_translation_m:raw?.translation??[0,0,0],local_rotation_xyzw:raw?.rotation??[0,0,0,1]};}
 const gcam=p=>[p[0],p[2],-p[1]].map(x=>Math.round(x*1e7)/1e7);
 report.assets[n]={file:n+'.glb',size_bytes:bytes.length,sha256:crypto.createHash('sha256').update(bytes).digest('hex'),dimensions_mm:qa.dimensions_mm,triangles:qa.triangles,requirements:meta.requirements,nodes:nodeNotes,proofs,editable_source:'source/'+n+'.blend',camera_guides:meta.camera_guides.map(g=>({location_m:gcam(g.location),target_m:gcam(g.target),ortho_scale_m:g.ortho_mm/1000})),qa:{...qa,pass_specific:specific,independent_gltf_led_materials:independentLED,embedded_textures:texturesEmbedded,gltf_node_count:j.nodes.length,embedded_cameras_lights_animations:!noEmbedded,gltf_validator:{errors:v.issues.numErrors,warnings:v.issues.numWarnings,infos:v.issues.numInfos,hints:v.issues.numHints,messages:v.issues.messages.filter(x=>x.severity<2)},pass},reference_families:refs[n]??[]};
 console.log(n,'pass',pass,'specific',specific,'common',qa.pass_common,'errors',v.issues.numErrors,'warnings',v.issues.numWarnings,'triangles',qa.triangles,'proofs',proofs.length);if(!pass)process.exitCode=1;
}
report.all_pass=Object.values(report.assets).every(x=>x.qa.pass);
report.notes=['Use GLBs as production assets; .blend is editable source. The rendered proof cameras/lights are not included.','PROFINET two-pair standard colors: pins 1 yellow, 2 orange, 3 white, 6 blue; other contacts have no cable conductor.','Interface and drive PCB/chip layout is educational, not exact commercial IC placement.','Packing line motion verification is geometric only. Animation authored by Claude. +X 625 mm push with lower-rim box and transfer chute.','Original unbranded geometry; model dimensions approximate product families, not vendor-certified CAD.'];
fs.writeFileSync(path.join(root,'manifest.json'),JSON.stringify(report,null,2));
