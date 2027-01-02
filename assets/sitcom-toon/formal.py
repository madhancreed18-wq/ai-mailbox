import bpy,math
from mathutils import Vector
exec(open('/home/claude/toon/intern.py').read().replace("bpy.ops.wm.save_as_mainfile(filepath='/home/claude/toon/karthik.blend')",""))
sh=D['shoes'];P_=[sh.matrix_world@v.co for v in sh.data.vertices];B=[(min(p[k] for p in P_),max(p[k] for p in P_)) for k in range(3)];print('SHOE',[[round(a,2) for a in b] for b in B])
def setcol(m,c,r_):
    b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r_
setcol(PANT,(.040,.042,.050),.85);setcol(BELT,(.010,.010,.011),.3)
# ---- baggy formal trousers, built clean: one hip tube that splits into two creased legs
from mathutils.kdtree import KDTree
Q=D['sweterPants'];OP=[Q.matrix_world@v.co for v in Q.data.vertices];kd=KDTree(len(OP))
for i,p in enumerate(OP):kd.insert(p,i)
kd.balance();OW=[[(Q.vertex_groups[g.group].name,g.weight) for g in v.groups if g.weight>.001] for v in Q.data.vertices]
T_=rig.data.bones['thigh_fk.L'];Sh=rig.data.bones['shin_fk.L']
def axis(z):
    b=T_ if z>T_.tail_local.z else Sh;h,t=b.head_local,b.tail_local;return h.lerp(t,(h.z-z)/(h.z-t.z))
KH=32;M_C=8;vs=[];fs=[]
ss=lambda t:(lambda t:t*t*(3-2*t))(min(1,max(0,t)))
def hip(a,z):
    """a from -90 deg (front) round the outside (+x) to +90 (back)"""
    w=rad(a)+.02;c,sn=math.cos(a),math.sin(a)
    e=1/math.sqrt((c/1.30)**2+(sn/(.80 if sn<0 else .84))**2);t=ss((6.20-z)/1.05);r_=w*(1-t)+e*t
    return Vector((r_*c,cy+r_*sn,z))
HZ=[6.36,6.2,6.0,5.7,5.4,5.1,4.85]
hipi=[]
for z in HZ:
    ring=[]
    for i in range(2*KH):
        a=-math.pi/2+math.pi*i/KH   # 0..KH right half (+x), KH..2KH other half
        p=hip(a,z) if i<=KH else (lambda q:Vector((-q.x,q.y,q.z)))(hip(math.pi-a,z))
        cr=.035*ss((6.3-z)/.9);q=abs(((i+.0)%KH)-KH*.20) if i<=KH else abs((2*KH-i)-KH*.20)
        if q<2.2:p.y-=cr*math.exp(-(q/.8)**2)
        ring.append(len(vs));vs.append(p)
    hipi.append(ring)
for A,B_ in zip(hipi,hipi[1:]):
    for i in range(2*KH):j=(i+1)%(2*KH);fs.append((A[i],B_[i],B_[j],A[j]))
L_=hipi[-1];F,Bk=L_[0],L_[KH];cro=[]
for i in range(1,M_C):
    u=i/M_C;p=vs[F].lerp(vs[Bk],u);p.z-=.30*math.sin(u*math.pi)**.7;cro.append(len(vs));vs.append(p)
LZ=[4.55,4.25,3.9,3.5,3.1,2.7,2.3,1.9,1.55,1.3,1.1,.93,.78,.64,.56]
def prof(z):return float(np.interp(z,[.5,1.0,2.0,3.0,4.0,4.6],[.50,.50,.535,.58,.625,.65]))
for sx in(1,-1):
    first=([L_[i] for i in range(KH+1)] if sx>0 else [L_[(2*KH-i)%(2*KH)] for i in range(KH+1)])+cro[::-1]
    n=len(first);P0=[vs[i].copy() for i in first];prev=first
    c0=axis(4.85);base=[math.atan2(p.y-cy,abs(p.x)-.66) for p in P0]
    # evenly spread target angles, front of the leg at -90 deg
    i0=min(range(KH+1),key=lambda i:abs(base[i]+math.pi/2));tgt=[-math.pi/2+math.tau*(i-i0)/n for i in range(n)]
    for z in LZ:
        c=axis(z);t=ss((4.85-z)/1.15);ring=[]
        for i in range(n):
            q=tgt[i];R=prof(z);f=abs(((q+math.pi/2+math.pi)%math.tau)-math.pi);bk=abs(((q-math.pi/2+math.pi)%math.tau)-math.pi)
            R*=1+(.095*math.exp(-(f/.17)**2)+.05*math.exp(-(bk/.17)**2))
            if z<1.6:R+=.026*math.sin((z-.56)*9.5+1.1*math.sin(q+sx))*ss((1.6-z)/.5)*ss((z-.5)/.2)*(.65-.35*math.sin(q))
            x=c.x+.03+R*math.cos(q);y=c.y-.02+R*1.02*math.sin(q);x=max(.03,x)
            p0=P0[i];zz=p0.z*(1-ss((4.85-z)/.6))+z*ss((4.85-z)/.6) if i>KH else z
            zz=min(zz,p0.z-.02)
            ring.append(len(vs));vs.append(Vector((sx*(abs(p0.x)*(1-t)+x*t),p0.y*(1-t)+y*t,zz)))
        for i in range(n):
            j=(i+1)%n;f=(prev[i],ring[i],ring[j],prev[j]);fs.append(f if sx>0 else f[::-1])
        prev=ring
me=bpy.data.meshes.new('trousers');me.from_pydata([tuple(v) for v in vs],[],fs);o=bpy.data.objects.new('trousers',me);col.objects.link(o);me.materials.append(PANT)
for p in me.polygons:p.use_smooth=True
o.parent=rig;gs={}
for i,p in enumerate(vs):
    q=p.copy()
    if p.z<4.6:
        c=axis(p.z);sx=1 if p.x>0 else -1;q=Vector((sx*(c.x+(abs(p.x)-c.x)*.75),c.y+(p.y-c.y)*.75,1.3+(p.z-.56)*(2.2-1.3)/(2.2-.56) if p.z<2.2 else p.z))
    acc={};tot=0
    for co_,j,dist in kd.find_n(q,8):
        w=1/(dist+.03);tot+=w
        for nm,g in OW[j]:acc[nm]=acc.get(nm,0)+g*w
    for nm,g in acc.items():gs.setdefault(nm,o.vertex_groups.get(nm) or o.vertex_groups.new(name=nm)).add([i],g/tot,'REPLACE')
m=o.modifiers.new('So','SOLIDIFY');m.thickness=.03;m=o.modifiers.new('Su','SUBSURF');m.levels=m.render_levels=1;m=o.modifiers.new('Ar','ARMATURE');m.object=rig
bpy.data.objects.remove(Q)
import bmesh as _b;bm=_b.new();bm.from_mesh(me);_b.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
# ---- oxford shoes
LEA=mat('shoe_leather',(.008,.008,.009),.16);SOL=mat('shoe_sole',(.018,.014,.012),.6);LACE=mat('shoe_lace',(.022,.022,.024),.7)
for n in('shoes','shoelases','leg'):
    if n in D:bpy.data.objects.remove(D[n])
yt,yb_=B[1][0]-.06,B[1][1]-.02;cx=.845
def half(y):
    u=(y-yt)/(yb_-yt) # 0 toe .. 1 heel
    w=float(np.interp(u,[0,.03,.08,.16,.30,.45,.62,.78,.90,.97,1],[0,.085,.145,.195,.232,.225,.195,.190,.175,.115,0]));return w
def hgt(y):
    u=(y-yt)/(yb_-yt);return float(np.interp(u,[0,.04,.12,.25,.40,.55,.68,.85,1],[.10,.19,.25,.285,.38,.55,.66,.66,.60]))
def base(y):
    u=(y-yt)/(yb_-yt);return float(np.interp(u,[0,.15,.40,.60,1],[.10,.085,.095,.15,.155]))
def footw(o,vs):
    for v in o.vertex_groups[:]:o.vertex_groups.remove(v)
    sd='L' if vs[0].x>0 else 'R';a=o.vertex_groups.new(name='DEF-foot.'+sd);b=o.vertex_groups.new(name='DEF-toe.'+sd)
    for i,v in enumerate(vs):
        t=min(1,max(0,(-.10-v.y)/.20));a.add([i],1-t,'REPLACE');b.add([i],t,'REPLACE')
def fm(n,vs,fs,m,sub=0):
    o=mk(n,vs,fs,m,sub=sub,bone='DEF-foot.'+('L' if vs[0].x>0 else 'R'));footw(o,vs);return o
us=[0.004,.02,.05,.09,.15,.22,.30,.38,.46,.54,.62,.70,.78,.86,.92,.97,.996]
for sx,sd in((1,'L'),(-1,'R')):
    pt=lambda x,y,z:Vector((sx*(cx+x+.05*max(0,-y)*.6),y,z))
    k=16;vs=[];fs=[]
    def top(u,q):
        y=yt+(yb_-yt)*u;w=half(y);b0=base(y);H_=hgt(y)-b0;c_,s_=math.cos(q),math.sin(q)
        return pt(w*math.copysign(abs(c_)**.75,c_),y,b0+H_*s_**.85)
    for u in us:
        for a in range(k+1):vs.append(top(u,math.pi*a/k))
    for j in range(len(us)-1):
        for a in range(k):q=(j*(k+1)+a,j*(k+1)+a+1,(j+1)*(k+1)+a+1,(j+1)*(k+1)+a);fs.append(q if sx>0 else q[::-1])
    fs+=[tuple(range(k+1)),tuple((len(us)-1)*(k+1)+a for a in range(k,-1,-1))]
    fm('oxford.'+sd,vs,fs,LEA,1)
    # welted sole and heel
    out=[(half(yt+(yb_-yt)*u)+.028,yt+(yb_-yt)*u) for u in us];ring=[(0,yt-.03)]+out+[(0,yb_+.03)]+[(-w,y) for w,y in out[::-1]]
    def slab(n,rg,z0,z1,m):
        N=len(rg);vs=[pt(x,y,z0(y)) for x,y in rg]+[pt(x,y,z1(y)) for x,y in rg];fs=[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)];L=N//2
        vs+=[pt(0,y,z0(y)) for x,y in rg]+[pt(0,y,z1(y)) for x,y in rg]
        for i in range(N):
            a,b=i,(i+1)%N;fs+=[(a,2*N+a,2*N+b,b),(N+a,N+b,3*N+b,3*N+a)]
        fm(n,vs,fs,m)
    slab('sole.'+sd,ring,lambda y:base(y)-.075,lambda y:base(y)+.012,SOL)
    hr=[(w,y) for w,y in ring if y>yt+(yb_-yt)*.70 and w>=0]+[(w,y) for w,y in ring if y>yt+(yb_-yt)*.70 and w<0]
    slab('heel.'+sd,hr,lambda y:.012,lambda y:base(y)-.07,SOL)
    def ft(n,pts,rd,m):
        o=tube(n,pts,rd,m);footw(o,[v.co for v in o.data.vertices])
    lift=lambda v:v+Vector((0,-.004,.010))
    ft('toecap.'+sd,[lift(top(.235+.03*math.sin(math.pi*a/20),math.pi*a/20)) for a in range(21)],.010,LEA)
    for i,u in enumerate((.39,.45,.51,.57)):ft(f'lace{i}.{sd}',[lift(top(u,math.radians(d)))+Vector((0,0,.006)) for d in(58,70,82,98,110,122)],.014,LACE)
    for s2 in(1,-1):ft(f'bow{s2}.{sd}',[lift(top(.60,math.radians(90)))+Vector((sx*s2*a,-.03*b_,c_)) for a,b_,c_ in((0,0,.01),(.07,1,.05),(.13,1.6,.035),(.11,2.2,.0),(.03,1,.0))],.011,LACE)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/toon/karthik.blend')
