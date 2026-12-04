# STL parts -> compact JS: per asset list of {p,m,v:base64 int16 positions (0.1mm units), n:base64 int8 normals}
import trimesh,glob,os,json,base64,numpy as np,collections
A=collections.OrderedDict()
for f in sorted(glob.glob('out/*.stl')):
    n,p,m=os.path.basename(f)[:-4].split('__')
    t=trimesh.load(f,force='mesh')
    if len(t.faces)==0: continue
    t.merge_vertices(); 
    v=t.vertices[t.faces].reshape(-1,3)          # non-indexed
    fn=np.repeat(t.face_normals,3,axis=0)
    # smooth normals where angle small: use vertex normals if close to face normal
    vn=t.vertex_normals[t.faces].reshape(-1,3)
    use=(vn*fn).sum(1)>0.85; nrm=np.where(use[:,None],vn,fn)
    q=np.round(v*10).astype(np.int16); nq=np.round(nrm*127).astype(np.int8)
    A.setdefault(n,[]).append(dict(p=p,m=m,v=base64.b64encode(q.tobytes()).decode(),n=base64.b64encode(nq.tobytes()).decode()))
open('ep22assets.js','w').write('window.EP22A='+json.dumps(A,separators=(',',':'))+';\n')
print({k:sum(len(x['v'])*3//4//6 for x in v) for k,v in A.items()}, os.path.getsize('ep22assets.js')//1024,'KB')
