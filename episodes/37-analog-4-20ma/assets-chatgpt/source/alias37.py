"""Add exact-name aliases preserving all original geometry and original node transforms."""
from pathlib import Path
import json,struct,copy,hashlib
out=Path(__file__).resolve().parent.parent
m=json.loads((out/'manifest.json').read_text())
m['assets']=[a for a in m['assets'] if not a.get('reused_geometry')]
for fn,aliases in [('generic-plc-ai.glb',{'ai_plus':'ai0_plus','ai_minus':'ai0_minus'}),('panel-4-20.glb',{'v24':'a_psu_plus','v0':'a_psu_minus'})]:
 b=(out/'input'/fn).read_bytes();n,typ=struct.unpack_from('<II',b,12);assert typ==0x4e4f534a
 j=json.loads(b[20:20+n]);orig=copy.deepcopy(j['nodes']);req={}
 for target,src in aliases.items():
  i=next(i for i,x in enumerate(j['nodes']) if x.get('name')==src);x=copy.deepcopy(j['nodes'][i]);assert 'mesh' not in x and not x.get('children')
  x['name']=target;k=len(j['nodes']);j['nodes'].append(x)
  parent=next(p for p in j['nodes'] if i in p.get('children',[]));parent['children'].append(k)
  req[target]={'kind':'anchor/group','same_transform_as':src,'parent':parent['name'],'translation_local_gltf_m':x.get('translation',[0,0,0])}
 jc=json.dumps(j,separators=(',',':'),ensure_ascii=False).encode();jc+=b' '*((-len(jc))%4);tail=b[20+n:]
 bb=struct.pack('<III',0x46546c67,2,20+len(jc)+len(tail))+struct.pack('<II',len(jc),typ)+jc+tail
 (out/fn).write_bytes(bb)
 assert bb[20+len(jc):]==tail
 # original meshes, materials, accessors and transforms unchanged; only parent-child lists gain aliases
 assert all({k:v for k,v in old.items() if k!='children'}=={k:v for k,v in new.items() if k!='children'} for old,new in zip(orig,j['nodes']))
 root=j['nodes'][j['scenes'][j.get('scene',0)]['nodes'][0]]['name']
 m['assets'].append({'file':fn,'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest(),'reused_geometry':True,'source_sha256':hashlib.sha256(b).hexdigest(),'root':root,'required_nodes':req,'original_geometry_bin_identical':True})
(out/'manifest.json').write_text(json.dumps(m,indent=2)+'\n')
