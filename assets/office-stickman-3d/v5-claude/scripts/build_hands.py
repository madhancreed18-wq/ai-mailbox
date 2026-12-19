import sys;sys.path.insert(0,'/home/claude/work5');from lib import *
import bmesh, math
from mathutils import Vector, Matrix
a=load()
fig=bpy.data.objects['figure'];out=bpy.data.objects['figure_outline'];cre=bpy.data.objects['creases']
HG=('hand','thumb','index','middle','ring','pinky')
ZCUT=float(sys.argv[-1]) if len(sys.argv)>1 and sys.argv[-1][0].isdigit() else 0.398
def strip(ob):
    bm=bmesh.new();bm.from_mesh(ob.data);dl=bm.verts.layers.deform.active
    names={i:g.name for i,g in enumerate(ob.vertex_groups)}
    cand=[v for v in bm.verts if dl and v.co.z<0.412 and sum(w for k,w in v[dl].items() if names[k].startswith(HG+('forearm',)))>0.6]
    seeds=[v for v in cand if any(names[k].startswith('index') and w>0.8 for k,w in v[dl].items())]
    isl=set();stack=list(seeds)
    while stack:
        v=stack.pop()
        if v.index in isl: continue
        isl.add(v.index)
        for e in v.link_edges:
            o2=e.other_vert(v)
            if o2.index not in isl: stack.append(o2)
    kill=[v for v in cand if v.index in isl]
    print(ob.name,'cand',len(cand),'island',len(isl),'kill',len(kill))
    bmesh.ops.delete(bm,geom=kill,context='VERTS');bm.to_mesh(ob.data);bm.free();return len(kill)
print('strip',[strip(o) for o in (fig,out,cre)])
ARMB=('upperarm','forearm','hand','thumb','index','middle','ring','pinky','shoulder')
LEGB=('thigh','shin','hips','foot')
def clean(ob):
    vgn={g.index:g.name for g in ob.vertex_groups};n=0
    for v in ob.data.vertices:
        leg=sum(g.weight for g in v.groups if vgn[g.group].startswith(LEGB))
        arm=[g for g in v.groups if vgn[g.group].startswith(ARMB)]
        if leg>0.15 and arm and v.co.z<0.5:
            for g in arm: ob.vertex_groups[g.group].remove([v.index])
            n+=1
    return n
print('cleaned',[clean(o) for o in (fig,out,cre,bpy.data.objects['tailoring'],bpy.data.objects['soles'])])
paper=fig.data.materials[0];ink=bpy.data.materials['Ink']
ARM=a.data.bones
def tube(bm,pts,radii,sides=12,cap=True):
    """pts: list of Vector along axis; returns list of rings"""
    rings=[]
    for i,p in enumerate(pts):
        d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized()
        up=Vector((0,1,0)) if abs(d.y)<0.9 else Vector((1,0,0))
        x=d.cross(up).normalized();y=d.cross(x).normalized()
        r=radii[i] if isinstance(radii[i],tuple) else (radii[i],radii[i])
        rings.append([bm.verts.new(p+x*r[0]*math.cos(t)+y*r[1]*math.sin(t)) for t in [2*math.pi*k/sides for k in range(sides)]])
    for r0,r1 in zip(rings,rings[1:]):
        for k in range(sides): bm.faces.new((r0[k],r0[(k+1)%sides],r1[(k+1)%sides],r1[k]))
    if cap:
        for ring,end in ((rings[0],0),(rings[-1],1)):
            c=bm.verts.new(sum((v.co for v in ring),Vector())/len(ring))
            for k in range(sides):
                f=(ring[k],ring[(k+1)%sides],c) if end else (ring[(k+1)%sides],ring[k],c)
                bm.faces.new(f)
    return rings
def capsule_chain(bones,r_base,r_tip,n=22,ext_base=0.0,tipround=True,ext_tip=0.0):
    """points along chain head->tail with rounded tip; returns pts, radii, weights per point"""
    heads=[ARM[b].head_local.copy() for b in bones];tail=ARM[bones[-1]].tail_local.copy()
    poly=heads+[tail];L=[ (poly[i+1]-poly[i]).length for i in range(len(bones))];tot=sum(L)
    d0=(poly[1]-poly[0]).normalized();dl=(poly[-1]-poly[-2]).normalized();poly[-1]=poly[-1]+dl*ext_tip;L[-1]+=ext_tip;tot=sum(L);tot2=tot+ext_base
    pts=[];rad=[];wts=[]
    for i in range(n+1):
        s=i/n*tot2-ext_base
        # position
        acc=0;seg=0
        for j,l in enumerate(L):
            if s<=acc+l or j==len(L)-1: seg=j;break
            acc+=l
        u=max(0,(s-acc)/L[seg]) if s>=0 else s/L[0]
        p=poly[seg]+(poly[seg+1]-poly[seg])*u
        tt=i/n;r=r_base+(r_tip-r_base)*tt
        rt=r_base*1.0/tot2
        tipL=r*1.0;sl=tot2-(s+ext_base)
        if tipround and sl<tipL: r*=math.sqrt(max(0.0,1-((tipL-sl)/tipL)**2))
        bl0=r_base*0.9
        if (s+ext_base)<bl0: r*=math.sqrt(max(0.15,1-((bl0-(s+ext_base))/bl0)**2))
        pts.append(p);rad.append(r)
        # weights: blend near joints
        w={}
        for j in range(len(bones)):
            c0=sum(L[:j]);c1=c0+L[j];bl=0.35*L[j]
            if s<c0-bl or s>c1+bl: continue
            f=1.0
            if s<c0+bl and j>0: f=min(1,(s-(c0-bl))/(2*bl))
            if s>c1-bl and j<len(bones)-1: f=min(f,((c1+bl)-s)/(2*bl))
            w[bones[j]]=max(0,f)
        if not w: w={bones[0]:1}
        sm=sum(w.values());wts.append({k:v/sm for k,v in w.items()})
    return pts,rad,wts
def make_obj(name,parts,mat):
    me=bpy.data.meshes.new(name);bm=bmesh.new();vw=[]
    for pts,rad,wts in parts:
        rings=tube(bm,pts,rad)
        for ring,w in zip(rings,wts):
            for v in ring: vw.append((v,w))
        # caps centres
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    bm.verts.ensure_lookup_table()
    # cap centre verts: weight = nearest ring weight
    capw=[]
    bm.to_mesh(me);
    ob=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(ob)
    ob.parent=a;me.materials.append(mat)
    for v,w in vw:
        for b,x in w.items():
            g=ob.vertex_groups.get(b) or ob.vertex_groups.new(name=b);g.add([v.index],x,'REPLACE')
    # unweighted (cap centres): assign to nearest weighted vertex's groups
    wset={v.index for v,_ in vw};co=[v.co for v in me.vertices]
    for v in me.vertices:
        if v.index in wset: continue
        j=min(wset,key=lambda k:(co[k]-v.co).length)
        for g in me.vertices[j].groups: ob.vertex_groups[g.group].add([v.index],g.weight,'REPLACE')
    md=ob.modifiers.new('Armature','ARMATURE');md.object=a
    for p in me.polygons: p.use_smooth=True
    return ob
def hull(src,t=0.0045):
    me=src.data.copy();ob=bpy.data.objects.new(src.name+'_outline',me);bpy.context.scene.collection.objects.link(ob)
    ob.parent=a;me.materials.clear();me.materials.append(ink)
    pass
    for v in me.vertices: v.co=v.co+v.normal*t
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.reverse_faces(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    md=ob.modifiers.new('Armature','ARMATURE');md.object=a
    for p in me.polygons: p.use_smooth=True
    return ob
tl=bpy.data.objects['tailoring']
bm=bmesh.new();bm.from_mesh(tl.data);seen=set();kill=[]
for v0 in bm.verts:
    if v0.index in seen: continue
    comp=[];st=[v0]
    while st:
        v=st.pop()
        if v.index in seen: continue
        seen.add(v.index);comp.append(v)
        st.extend(e.other_vert(v) for e in v.link_edges)
    xs=[v.co.x for v in comp];ys=[v.co.y for v in comp];zs=[v.co.z for v in comp]
    if max(max(xs)-min(xs),max(ys)-min(ys),max(zs)-min(zs))<0.015 and 0.37<sum(zs)/len(zs)<0.45 and abs(abs(sum(xs)/len(xs))-0.093)<0.04: kill+=comp
print('button verts',len(kill));bmesh.ops.delete(bm,geom=kill,context='VERTS');bm.to_mesh(tl.data);bm.free()
for n in ('teeth','tongue'): bpy.data.objects[n].hide_render=True
for sd in 'LR':
    fa=ARM[f'forearm_{sd}'];cxx=fa.tail_local.x
    pts=[Vector((cxx,0.0,z)) for z in (0.390,0.392,0.396,0.402,0.410,0.418,0.422,0.424)]
    rr=[(0.027,0.028),(0.031,0.032),(0.0335,0.0345),(0.034,0.035),(0.034,0.035),(0.0335,0.0345),(0.032,0.033),(0.029,0.030)]
    wt=[{f'forearm_{sd}':1}]*len(pts)
    cuff=make_obj(f'cuff_{sd}',[(pts,rr,wt)],paper);hull(cuff,0.0038)
    for zc,(rx,ry) in ((0.3915,(0.0305,0.0315)),(0.4225,(0.0305,0.0315))):
        me=bpy.data.meshes.new('cline');bm=bmesh.new();N=40;S=6;rings=[]
        for i in range(N):
            t=2*math.pi*i/N;p=Vector((cxx+rx*math.cos(t),ry*math.sin(t),zc));tg=Vector((-rx*math.sin(t),ry*math.cos(t),0)).normalized()
            n1=Vector((math.cos(t),math.sin(t),0));n2=Vector((0,0,1))
            rings.append([bm.verts.new(p+(n1*math.cos(2*math.pi*k/S)+n2*math.sin(2*math.pi*k/S))*0.0017) for k in range(S)])
        for i in range(N):
            r0,r1=rings[i],rings[(i+1)%N]
            for k in range(S): bm.faces.new((r0[k],r0[(k+1)%S],r1[(k+1)%S],r1[k]))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
        ob=bpy.data.objects.new(f'cuffline_{sd}',me);bpy.context.scene.collection.objects.link(ob);ob.parent=a;me.materials.append(ink)
        g=ob.vertex_groups.new(name=f'forearm_{sd}');g.add(list(range(len(me.vertices))),1,'REPLACE');md=ob.modifiers.new('Armature','ARMATURE');md.object=a
for sd in 'LR':
    h=ARM[f'hand_{sd}'];hz=h.head_local.z;cx=sum(ARM[f'{f}1_{sd}'].head_local.x for f in ('index','pinky'))/2
    fx=[ARM[f'{f}1_{sd}'].head_local.x for f in ('index','middle','ring','pinky')]
    width=abs(fx[0]-fx[3])+0.017;baseZ=ARM[f'index1_{sd}'].head_local.z
    # palm: tube from wrist down to finger bases, elliptical cross-section
    n=18;pts=[];rad=[];wts=[]
    z0=hz+0.004;z1=baseZ-0.010
    for i in range(n+1):
        t=i/n;z=z0-(z0-z1)*t
        wx=width/2*(0.42+0.58*math.sin(min(1,t*1.4)*math.pi/2))
        dz=0.0125*(0.70+0.30*math.sin(min(1,t*1.4)*math.pi/2))
        e=1.0
        if t<0.10: e=math.sqrt(max(0.2,1-((0.10-t)/0.10)**2))
        if t>0.80: e=math.sqrt(max(0.0,1-((t-0.80)/0.20)**2))
        pts.append(Vector((cx,-0.002,z)));rad.append((wx*e,dz*e));wts.append({f'hand_{sd}':1})
    palm=(pts,rad,wts)
    parts=[palm]
    for f,rb,rt,ln in (('index',0.0086,0.0078,0),('middle',0.0088,0.0080,0),('ring',0.0084,0.0076,0),('pinky',0.0078,0.0070,0)):
        P=capsule_chain([f'{f}1_{sd}',f'{f}2_{sd}',f'{f}3_{sd}'],rb,rt,ext_base=0.010,ext_tip={'index':0.015,'middle':0.018,'ring':0.015,'pinky':0.009}[f])
        parts.append(P)
    T=capsule_chain([f'thumb1_{sd}',f'thumb2_{sd}'],0.0100,0.0086,n=16,ext_base=0.012,ext_tip=0.004)
    parts.append(T)
    # each piece its own object so each gets its own outline (finger lines over palm)
    objs=[]
    for k,pt in enumerate(parts):
        ob=make_obj(f'hand3_{sd}_{k}',[pt],paper);objs.append(ob);hull(ob)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/work5/office-v5.blend')
print('saved')
