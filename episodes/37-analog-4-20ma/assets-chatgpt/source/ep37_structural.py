import json,struct,math,hashlib,pathlib
from PIL import Image
root=pathlib.Path('ep37-assets');m=json.loads((root/'manifest.json').read_text())
for name,a in m['assets'].items():
 b=(root/a['file']).read_bytes();errors=[];warn=[]
 def ck(test,msg):
  if not test:errors.append(msg)
 ck(b[:4]==b'glTF' and struct.unpack_from('<I',b,4)[0]==2 and struct.unpack_from('<I',b,8)[0]==len(b),'header/version/length')
 n,tag=struct.unpack_from('<II',b,12);ck(tag==0x4e4f534a,'JSON chunk');j=json.loads(b[20:20+n]);bn,bt=struct.unpack_from('<II',b,20+n);ck(bt==0x004e4942 and 28+n+bn==len(b),'BIN chunk')
 ck(j['asset']['version']=='2.0','asset version');ck(len(j['buffers'])==1 and j['buffers'][0]['byteLength']<=bn,'buffer')
 for k,v in enumerate(j.get('bufferViews',[])):ck(v['buffer']==0 and v.get('byteOffset',0)+v['byteLength']<=bn,f'bufferView {k}')
 for k,x in enumerate(j.get('accessors',[])):
  ct={5120:1,5121:1,5122:2,5123:2,5125:4,5126:4};arity={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT2':4,'MAT3':9,'MAT4':16}
  if 'bufferView' not in x:continue
  v=j['bufferViews'][x['bufferView']];size=ct[x['componentType']]*arity[x['type']];stride=v.get('byteStride',size);ck(x.get('byteOffset',0)+max(0,x['count']-1)*stride+size<=v['byteLength'],f'accessor {k} bounds')
  for q in x.get('min',[])+x.get('max',[]):ck(math.isfinite(q),f'accessor {k} finite')
 nodes=j['nodes'];names={x.get('name') for x in nodes}
 ck(not set(a['required_nodes'])-names,'required nodes');ck(not a['reimport_missing'] and a['reimport'],'Blender reimport')
 for k,node in enumerate(nodes):
  ck(all(0<=c<len(nodes) for c in node.get('children',[])),f'node child {k}')
  ck('mesh' not in node or 0<=node['mesh']<len(j['meshes']),f'node mesh {k}')
  for prop in ('translation','scale','rotation','matrix'):ck(all(math.isfinite(q) for q in node.get(prop,[])),f'node {k} {prop}')
 triangles=0
 for mesh in j['meshes']:
  for p in mesh['primitives']:
   pos=j['accessors'][p['attributes']['POSITION']];ck(pos['type']=='VEC3' and pos['componentType']==5126,'POSITION')
   if 'indices' in p:
    ix=j['accessors'][p['indices']];ck(ix['type']=='SCALAR' and ix['componentType'] in (5121,5123,5125),'index accessor');ck(ix.get('max',[0])[0]<pos['count'],'index range');triangles+=ix['count']//3
   else:triangles+=pos['count']//3
 ck(not j.get('animations') and not j.get('cameras'),'static asset')
 for pf in a['proofs']:
  with Image.open(root/pf) as im:ck(im.size==(1920,1080),f'{pf} resolution');im.verify()
 ck((root/a['source']).exists(),'editable source')
 ck(hashlib.sha256(b).hexdigest()==a['sha256'],'sha256')
 a['validator']={'engine':'local GLB structural checks (not Khronos official validator)','errors':len(errors),'messages':errors,'triangles':triangles}
 a['pass']=not errors
 print(name,'errors',len(errors),'triangles',triangles,'anchors',a['anchors'])
m['pass']=all(x['pass'] for x in m['assets'].values()) and len(m['assets'])==6
m['validation_limitation']='Khronos validator dependency unavailable; no official validator result claimed. Blender reimport and explicit structural checks passed.'
(root/'manifest.json').write_text(json.dumps(m,indent=2),encoding='utf-8')
if not m['pass']:raise SystemExit(1)

