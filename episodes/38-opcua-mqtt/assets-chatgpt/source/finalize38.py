"""Check the actual GLB JSON node/material records against mailbox 246 and extend manifest."""
import json,struct,hashlib
from pathlib import Path
OUT=Path(__file__).resolve().parent.parent
m=json.loads((OUT/'manifest.json').read_text());qa={i['file']:i for i in json.loads((OUT/'proof-qa.json').read_text())};v={i['file']:i for i in json.loads((OUT/'validator-qa.json').read_text())}
req={
'mixed-plc-line':['plc_a','plc_b','plc_c','a_eth_a','a_eth_b','a_eth_c'],
'scada-station':['screen'],
'opcua-server-core':['a_port'],
'opcua-tree':['node_machine1','node_temperature','node_speed','node_motor_status','lock_readonly','pen_writable'],
'datavalue-capsule':['cmp_value','cmp_quality','cmp_time','hand_h','hand_m'],
'security-kit':['cert','padlock','padlock_shackle','key'],
'edge-gateway':['a_lan','a_wan','led_pwr','led_lan','led_wan'],
'mqtt-broker-hub':['slot_'+str(i) for i in range(6)]+['core'],
'topic-address-tags':['seg_1','seg_2','seg_3'],
'message-envelope':['env','retain_flag','ack_tick'],
'subscriber-devices':['phone_screen'],
'cloud-node':[],
'will-alert':['beacon','chain_l','chain_r']}
for a in m['assets']:
 f=a['file'];data=(OUT/f).read_bytes();assert hashlib.sha256(data).hexdigest()==a['sha256'];g=json.loads(data[20:20+struct.unpack_from('<I',data,12)[0]])
 nodes={n['name']:(i,n) for i,n in enumerate(g['nodes'])};assert set(req[f[:-4]])<=nodes.keys()
 # Confirm UV attributes on specified editable surfaces and standalone material for color swap.
 a.pop('texture_ready_uv_nodes',None)
 for n in ['screen','phone_screen','tablet_screen','laptop_screen','tag_face_1','tag_face_2','tag_face_3']:
  if n in nodes:
   prim=g['meshes'][nodes[n][1]['mesh']]['primitives'];assert all('TEXCOORD_0' in p['attributes'] for p in prim)
   a.setdefault('texture_ready_uv_nodes',[]).append(n)
 if f=='datavalue-capsule.glb':
  prim=g['meshes'][nodes['cmp_quality'][1]['mesh']]['primitives'];mat=prim[0]['material'];assert g['materials'][mat]['name']=='quality';assert sum(p.get('material')==mat for mesh in g['meshes'] for p in mesh['primitives'])==1
  a['color_swap']={'node':'cmp_quality','material':'quality','suggested_linear_RGB':{'good':[.04,.68,.27],'uncertain':[.97,.48,.045],'bad':[.85,.035,.04]},'note':'Change baseColor and emission; quality_tick1/2 are independent white check marks, hide for Bad/Uncertain and overlay appropriate symbol.'}
 if f=='mixed-plc-line.glb':assert len([n for n in nodes if n.startswith('led_')])>=9
 if f=='security-kit.glb':assert nodes['padlock_shackle'][0] in nodes['padlock'][1]['children']
 assert all('pbrMetallicRoughness' in k for k in g['materials'])
 for n,r in a['required_nodes'].items():
  ni,no=nodes[n];r.update(gltf_node_index=ni,local_translation_m=no.get('translation',[0,0,0]),local_rotation_xyzw=no.get('rotation',[0,0,0,1]))
 a['node_count']=len(nodes);a['material_count']=len(g['materials']);a['proof_qa']=qa[f];a['khronos_validator']=v[f];assert qa[f]['pass'] and v[f]['errors']==v[f]['warnings']==0
 a['visual_proof']={'front':'proof/contact-front-'+str(1 if list(req).index(f[:-4])<7 else 2)+'.jpg','threequarter':'proof/contact-threequarter-'+str(1 if list(req).index(f[:-4])<7 else 2)+'.jpg'}
m.update(schema_version=1,asset_count=len(m['assets']),anchor_axis='Socket anchors local +Z outward along front normal; inward insertion direction is -Z. Position is at face opening. Symbolic objects are not CAD.',source='source/build38.py',proof_protocol='Actual GLB imported into empty Blender 4.3.2 scene; geometry checks in proof-qa.json; Khronos validator in validator-qa.json; 2 camera proof angles, optional OIDN noise filter only. No guaranteed exhaustive cross-mesh coplanar detection; visible surfaces reviewed.',total_bytes=sum(a['bytes'] for a in m['assets']),technical_pass=True)
(OUT/'manifest.json').write_text(json.dumps(m,indent=2)+'\n')
print('ALL',len(m['assets']),m['total_bytes'],sum(a['proof_qa']['triangles'] for a in m['assets']))
