"""Build facial shape keys, mouth interior and face controls for the CC0 'cartoony male character' (moazer, BlendSwap 30691)."""
import bpy,bmesh,math,numpy as np
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='/home/claude/toon/male.blend',use_scripts=False)
rig=bpy.data.objects['rig'];H=bpy.data.objects['head'];EY=bpy.data.objects['eyes'];LA=bpy.data.objects['eyelasshes'];BR=bpy.data.objects['Plane']
BR.name='eyebrows'
def P(o): 
    M=o.matrix_world;return np.array([M@v.co for v in o.data.vertices])
# ---- mouth bag: extrude the mouth opening inward
bm=bmesh.new();bm.from_mesh(H.data);bm.verts.ensure_lookup_table();N0=len(bm.verts)
mi=H.matrix_world.inverted()
ml=[e for e in bm.edges if e.is_boundary and all(abs((H.matrix_world@v.co).x)<.14 and 9.5<(H.matrix_world@v.co).z<9.55 for v in e.verts)]
assert len(ml)==20
ring0=sorted({v.index for e in ml for v in e.verts})
H.data.materials.append(bpy.data.materials.new('mouth_inside'));mm=H.data.materials[-1];mm.use_nodes=True
mm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.10,.012,.015,1);mm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.6
mslot=len(H.data.materials)-1
parent={};cur=ml
for dy,sx in((.05,1.0),(.16,1.0),(.30,.75)):
    r=bmesh.ops.extrude_edge_only(bm,edges=cur)['geom'];nv=[g for g in r if isinstance(g,bmesh.types.BMVert)]
    for f in [g for g in r if isinstance(g,bmesh.types.BMFace)]: f.material_index=mslot;f.smooth=True
    old={v for e in cur for v in e.verts}
    for v in nv:
        src=next(e.other_vert(v) for e in v.link_edges if e.other_vert(v) in old);parent[v]=src
        v.co=mi@Vector(((H.matrix_world@src.co).x*sx,(H.matrix_world@src.co).y+dy-(0 if dy==.05 else 0),(H.matrix_world@src.co).z))
    cur=[g for g in r if isinstance(g,bmesh.types.BMEdge) and g.is_boundary]
cap=bmesh.ops.contextual_create(bm,geom=cur)['faces']
for f in cap:f.material_index=mslot
bm.verts.index_update();par={v.index:s.index for v,s in parent.items()}
bm.to_mesh(H.data);bm.free()
X=P(H);n=len(X)
adj=[set() for _ in range(n)]
for e in H.data.edges:
    a,b=e.vertices
    adj[a].add(b);adj[b].add(a)
def geo(src,stop=()):
    import heapq;d=np.full(n,9.);q=[]
    for s in src:d[s]=0;q.append((0,s))
    while q:
        t,i=heapq.heappop(q)
        if t>d[i]:continue
        for j in adj[i]:
            if j>=N0 or j in stop:continue
            u=t+np.linalg.norm(X[i]-X[j])
            if u<d[j]-1e-9:d[j]=u;heapq.heappush(q,(u,j))
    return d
# split opening loop into upper/lower half
xs=sorted(ring0,key=lambda i:X[i][0]);cor=[xs[0],xs[-1]]
def half(start):
    s=[start];seen={start}
    while s:
        i=s.pop()
        for j in adj[i]:
            if j in ring0 and j not in cor and j not in seen:seen.add(j);s.append(j)
    return sorted(seen,key=lambda i:X[i][0])
U=half(254);L=half(234);assert not set(U)&set(L);print('upper',len(U),'lower',len(L))
def rings(loop,k):
    out=[set(loop)];seen=set(loop)
    for _ in range(k):
        nx={j for i in out[-1] for j in adj[i] if j<N0 and j not in seen};seen|=nx;out.append(nx)
    return out
dU=geo(U,set(L));dL=geo(L,set(U));dM=geo(ring0)
lipU=[i for i in range(N0) if dM[i]<.045 and dU[i]<=dL[i]];lipL=[i for i in range(N0) if dM[i]<.06 and dL[i]<dU[i]]
# uniform-laplacian solver (bilaplacian): displacement handles -> smooth falloff
A=np.zeros((N0,N0))
for i in range(N0):
    nb=[j for j in adj[i] if j<N0];A[i,i]=1
    for j in nb:A[i,j]=-1/len(nb)
def solve(con):
    idx=np.array(sorted(con));free=np.setdiff1d(np.arange(N0),idx);V=np.array([con[i] for i in idx],float).reshape(len(idx),-1)
    Q=A.T@A+1e-3*(A+A.T)/2
    s=np.linalg.solve(Q[np.ix_(free,free)]+1e-9*np.eye(len(free)),-Q[np.ix_(free,idx)]@V)
    D=np.zeros((N0,V.shape[1]));D[idx]=V;D[free]=s;return D
anch=[i for i in range(N0) if X[i][2]>9.78 or (X[i][1]>-.02) or (X[i][2]<9.13 and X[i][1]>-.5)]
Z=np.zeros(3)
W=.127
def full(D):
    """extend face displacement to mouth bag"""
    F=np.zeros((n,3));F[:N0]=D
    for v in range(N0,n):
        r=v;d=0
        while r in par:r=par[r];d+=1
        F[v]=F[r]*(1.0 if d==1 else 1.15 if d==2 else .8)
    return F
# jaw
piv=np.array([0,.05,9.85])
def jawrot(p,a):
    y,z=p[1]-piv[1],p[2]-piv[2];c,s=math.cos(a),math.sin(a);return np.array([0,y*c-z*s-y,y*s+z*c-z])
con={i:[0.] for i in anch}
for i in lipU:con[i]=[0.03*max(0,(abs(X[i][0])/W))]
for i in lipL:
    t=min(1,abs(X[i][0])/W);con[i]=[1-.62*t**2.2]
for c in cor:con[c]=[.36]
chin=[i for i in range(N0) if 9.2<X[i][2]<9.41 and X[i][1]<-.5 and abs(X[i][0])<.16]
for i in chin:con[i]=[1.]
w=np.clip(solve(con)[:,0],0,1.02)
JA=math.radians(15)
keys={}
keys['jawOpen']=full(np.array([w[i]*jawrot(X[i],JA) for i in range(N0)]))
def lips(fU,fL,fC,extra={}):
    con={i:Z for i in anch}
    for i in chin: con[i]=extra.get('chin',Z)
    for i in lipU:con[i]=fU(X[i][0]/W)
    for i in lipL:con[i]=fL(X[i][0]/W)
    for k,c in enumerate(cor):con[c]=fC(-1 if k==0 else 1)
    return full(solve(con))
v=lambda *a:np.array(a,float)
sm=lambda t:abs(t)**1.6
cl=lambda t:max(-1.25,min(1.25,t))
keys['mouthSmile']=lips(lambda t:v(.045*cl(t),.022*sm(cl(t)),.048*sm(cl(t))-.004),lambda t:v(.045*cl(t),.022*sm(cl(t)),.046*sm(cl(t))-.006),lambda s:v(.05*s,.028,.055))
keys['mouthFrown']=lips(lambda t:v(.008*cl(t),.008*sm(cl(t)),-.042*sm(cl(t))+.010),lambda t:v(.008*cl(t),.008*sm(cl(t)),-.042*sm(cl(t))+.012),lambda s:v(.01*s,.01,-.046))
keys['mouthWide']=lips(lambda t:v(.035*cl(t),.014*sm(cl(t)),.014*(1-min(1,abs(t)))),lambda t:v(.035*cl(t),.014*sm(cl(t)),-.016*(1-min(1,abs(t)))),lambda s:v(.038*s,.018,.004))
keys['mouthPucker']=lips(lambda t:v(-.060*cl(t),-.050*(1-.5*min(1,t*t)),.006),lambda t:v(-.060*cl(t),-.050*(1-.5*min(1,t*t)),-.004),lambda s:v(-.062*s,-.028,0))
keys['mouthPress']=lips(lambda t:v(0,.010,-.012*(1-min(1,t*t))),lambda t:v(0,.010,.010*(1-min(1,t*t))),lambda s:v(.004*s,.004,0))
keys['upperLipUp']=lips(lambda t:v(0,.003,.030*(1-.8*min(1,t*t))),lambda t:Z,lambda s:Z)
keys['lowerLipDown']=lips(lambda t:Z,lambda t:v(0,-.004,-.034*(1-.8*min(1,t*t))),lambda s:Z)
# ---- eyes
EX=P(EY);eyeC={}
def sph(p):
    M_=np.c_[2*p,np.ones(len(p))];s=np.linalg.lstsq(M_,(p**2).sum(1),rcond=None)[0];return s[:3],math.sqrt(s[3]+s[:3]@s[:3])
for s in(-1,1):
    p=EX[EX[:,0]*s>0];c,r=sph(p);eyeC[s]=(c,r);print('eye',s,c.round(3),round(r,3),'residual',np.abs(np.linalg.norm(p-c,axis=1)-r).max().round(4))
be=[e for e in H.data.edges];cnt={}
for f in H.data.polygons:
    for k in f.edge_keys:cnt[k]=cnt.get(k,0)+1
bd={i for k,c in cnt.items() if c==1 for i in k}
lidinfo={}
def lid(amount_up,amount_lo,name):
    """move lid margins toward (+) / away (-) from the closing line"""
    con={i:Z for i in range(N0) if X[i][2]<9.86 or X[i][2]>10.36 or X[i][1]>-.2 or abs(X[i][0])<.05}
    for s in(-1,1):
        loop=[i for i in bd if X[i][0]*s>0 and X[i][2]>10];loop.sort(key=lambda i:X[i][0]);a,b=loop[0],loop[-1]
        line=lambda x:X[a][2]+(X[b][2]-X[a][2])*(x-X[a][0])/(X[b][0]-X[a][0])
        up=[i for i in loop if i not in(a,b) and X[i][2]>line(X[i][0])];lo=[i for i in loop if i not in(a,b) and i not in up]
        ux=sorted(up,key=lambda i:X[i][0]);lx=sorted(lo,key=lambda i:X[i][0])
        fz=lambda ids,x:np.interp(x,[X[a][0]]+[X[i][0] for i in ids]+[X[b][0]],[X[a][2]]+[X[i][2] for i in ids]+[X[b][2]])
        lidinfo[s]=(a,b,ux,lx,fz)
        c,r=eyeC[s]
        rg=rings(loop,3)
        for k,R in enumerate(rg[:3]):
            for i in R:
                if i>=N0 or X[i][2]<9.9:continue
                x=min(max(X[i][0],X[a][0]),X[b][0]);zu,zl=fz(ux,x),fz(lx,x);zc=zl+.14*(zu-zl)
                isup=X[i][2]>=line(X[i][0])
                amt=amount_up if isup else amount_lo;d=(zc-(zu if isup else zl))*amt*(1 if k<2 else .78)
                con[i]=v(0,0,d)
        con[a]=con[b]=Z
    D=solve(con)
    # keep the lids outside the eyeball
    for s in(-1,1):
        c,r=eyeC[s]
        for i in range(N0):
            if X[i][0]*s>0 and np.linalg.norm(D[i])>1e-4 and X[i][1]<-.3:
                q=X[i]+D[i];dx,dz=q[0]-c[0],q[2]-c[2];rr=(r+.016)**2-dx*dx-dz*dz
                if rr>0:
                    y=c[1]-math.sqrt(rr)
                    if q[1]>y:D[i][1]+=y-q[1]
    return full(D)
keys['blink']=lid(1.06,.55,'blink');keys['eyeWide']=lid(-.52,-.30,'wide');keys['squint']=lid(.38,.9,'sq')
# ---- brows (skin above follows brows)
def brow(fi,fo):
    con={i:Z for i in range(N0) if X[i][2]<10.17 or X[i][2]>10.62 or X[i][1]>-.1}
    for i in range(N0):
        if i not in con and 10.2<X[i][2]<10.38 and .05<abs(X[i][0])<.44:
            t=(abs(X[i][0])-.06)/.37;con[i]=.55*(fi*(1-t)+fo*t)*v(np.sign(X[i][0]),1,1)
    return full(solve(con)),(fi,fo)
bk={'browUp':brow(v(0,0,.075),v(0,.0,.06)),'browAngry':brow(v(-.022,-.006,-.055),v(0,0,.022)),'browSad':brow(v(-.008,0,.06),v(0,0,-.045))}
for k,(D,_) in bk.items():keys[k]=D
def addkeys(o,D):
    if not o.data.shape_keys:o.shape_key_add(name='Basis')
    R=np.array(o.matrix_world.inverted().to_3x3())
    for k,d in D.items():
        sk=o.shape_key_add(name=k,from_mix=False)
        for i in np.nonzero(np.abs(d).sum(1)>1e-6)[0]:sk.data[i].co=o.data.vertices[i].co+Vector(R@d[i])
addkeys(H,keys)
BX=P(BR);d={}
for k,(_,(fi,fo)) in bk.items():
    t=np.clip((np.abs(BX[:,0])-.06)/.37,0,1)[:,None];m=fi*(1-t)+fo*t;m=m.copy();m[:,0]*=np.sign(BX[:,0]);m[:,1]-=.004;d[k]=m
addkeys(BR,d)
LX=P(LA);d={}
for k in('blink','eyeWide','squint'):
    m=np.zeros_like(LX)
    for i,p in enumerate(LX):
        s=1 if p[0]>0 else -1;a,b,ux,lx,_f=lidinfo[s];ids=[a]+ux+[b];x=[X[j][0] for j in ids]
        m[i]=[np.interp(p[0],x,[keys[k][j][c] for j in ids]) for c in range(3)]
    d[k]=m
addkeys(LA,d)
g={}
for k,ax,an in(('lookLeft',2,13),('lookRight',2,-13),('lookUp',0,-10),('lookDown',0,10)):
    m=np.zeros_like(EX);a=math.radians(an)
    for i,p in enumerate(EX):
        c,_=eyeC[1 if p[0]>0 else -1];q=p-c
        if ax==2:r=v(q[0]*math.cos(a)-q[1]*math.sin(a),q[0]*math.sin(a)+q[1]*math.cos(a),q[2])
        else:r=v(q[0],q[1]*math.cos(a)-q[2]*math.sin(a),q[1]*math.sin(a)+q[2]*math.cos(a))
        m[i]=r-q
    g[k]=m
addkeys(EY,g)
# ---- teeth + tongue
def mk(name,verts,faces,col,rough,jaw):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(p) for p in verts],[],faces);o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o)
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;me.materials.append(m)
    for p in me.polygons:p.use_smooth=True
    o.parent=rig;g=o.vertex_groups.new(name='DEF-spine.006');g.add(range(len(verts)),1,'REPLACE')
    if jaw:
        o.shape_key_add(name='Basis');sk=o.shape_key_add(name='jawOpen')
        for i,p in enumerate(verts):sk.data[i].co=Vector(p)+Vector(jawrot(np.array(p),JA)*jaw)
    s=o.modifiers.new('Subdivision','SUBSURF');s.levels=s.render_levels=2
    a=o.modifiers.new('Armature','ARMATURE');a.object=rig;return o
def teeth(name,zt,zb,yf,jaw):
    vs=[];fs=[];m=14
    for i in range(m+1):
        t=-1+2*i/m;x=.118*math.sin(t*1.25)/math.sin(1.25);y=yf+.11*t*t
        for (dy,z) in((0,zt),(-.004,(zt+zb)/2),(0,zb),(.022,zb),(.022,zt)):vs.append((x,y+dy,z))
    for i in range(m):
        for k in range(5):a=i*5+k;b=i*5+(k+1)%5;fs.append((a,b,b+5,a+5))
    fs+=[tuple(range(4,-1,-1)),tuple(m*5+k for k in range(5))]
    return mk(name,vs,fs,(.86,.84,.78),.25,jaw)
teeth('teeth_upper',9.575,9.512,-.628,0);teeth('teeth_lower',9.500,9.445,-.612,.98)
vs=[];fs=[]
for i in range(7):
    u=i/6;y=-.585+.30*u;wd=.072*math.sqrt(max(.12,1-(1-min(1,u*2.2))**2));z=9.497+.018*math.sin(u*math.pi)
    for k in range(8):
        a=2*math.pi*k/8;vs.append((wd*math.cos(a),y,z+.020*math.sin(a)-(.006 if abs(math.cos(a))<.1 and math.sin(a)>0 else 0)))
for i in range(6):
    for k in range(8):a=i*8+k;b=i*8+(k+1)%8;fs.append((a,a+8,b+8,b))
fs+=[tuple(range(8)),tuple(48+k for k in range(7,-1,-1))]
mk('tongue',vs,fs,(.55,.13,.14),.4,.80)
# ---- face controls: custom properties on the head bone drive every mesh
hb=rig.pose.bones['head'];names=[]
for o in(H,EY,LA,BR,bpy.data.objects['teeth_lower'],bpy.data.objects['tongue']):
    for kb in o.data.shape_keys.key_blocks[1:]:
        if kb.name not in names:
            names.append(kb.name);hb[kb.name]=0.0;hb.id_properties_ui(kb.name).update(min=0,max=1,soft_min=0,soft_max=1)
        kb.slider_min=0;kb.slider_max=1
        dr=kb.driver_add('value').driver;dr.type='AVERAGE';va=dr.variables.new();va.type='SINGLE_PROP';va.targets[0].id=rig;va.targets[0].data_path=f'pose.bones["head"]["{kb.name}"]'
print('controls',names)
bpy.data.objects['metarig'].hide_render=True
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/toon/karthik_face.blend');print('SAVED')
