import sys;sys.path.insert(0,'/home/claude/work5')
import bpy,bmesh,math,json
from mathutils import Vector
IN=sys.argv[sys.argv.index('--')+1];OUT=sys.argv[sys.argv.index('--')+2]
Q=json.loads(sys.argv[sys.argv.index('--')+3]) if len(sys.argv)>sys.argv.index('--')+3 else {}
g=lambda k,d:Q.get(k,d)
bpy.ops.wm.open_mainfile(filepath=IN);a=bpy.data.objects['OfficeRig']
for pb in a.pose.bones: pb.rotation_quaternion=(1,0,0,0);pb.rotation_euler=(0,0,0)
a.animation_data and setattr(a.animation_data,'action',None)
for o in [o for o in bpy.data.objects if o.name.startswith(('hand3_','hand4_'))]: bpy.data.objects.remove(o,do_unlink=True)
paper=bpy.data.objects['figure'].data.materials[0];ink=bpy.data.materials['Ink']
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

def remesh_union(name,parts,mat,vox):
    src=make_obj(name+'_src',parts,mat)
    dst=bpy.data.objects.new(name,src.data.copy());bpy.context.scene.collection.objects.link(dst);dst.parent=a
    for m in list(dst.modifiers): dst.modifiers.remove(m)
    dst.vertex_groups.clear()
    bpy.context.view_layer.objects.active=dst
    rm=dst.modifiers.new('rm','REMESH');rm.mode='VOXEL';rm.voxel_size=vox;rm.use_smooth_shade=True
    bpy.ops.object.modifier_apply(modifier='rm')
    sm=dst.modifiers.new('sm','SMOOTH');sm.factor=0.5;sm.iterations=g('smooth',6);bpy.ops.object.modifier_apply(modifier='sm')
    bm=bmesh.new();bm.from_mesh(dst.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(dst.data);bm.free()
    for vg in src.vertex_groups: dst.vertex_groups.new(name=vg.name)
    dt=dst.modifiers.new('dt','DATA_TRANSFER');dt.object=src;dt.use_vert_data=True;dt.data_types_verts={'VGROUP_WEIGHTS'};dt.vert_mapping='POLYINTERP_NEAREST'
    dt.layers_vgroup_select_src='ALL';dt.layers_vgroup_select_dst='NAME'
    bpy.ops.object.modifier_apply(modifier='dt')
    md=dst.modifiers.new('Armature','ARMATURE');md.object=a
    for p in dst.data.polygons:p.use_smooth=True
    bpy.data.objects.remove(src,do_unlink=True)
    return dst
for sd in 'LR':
    sg=1 if sd=='L' else -1
    h=ARM[f'hand_{sd}'];hz=h.head_local.z
    fx=[ARM[f'{f}1_{sd}'].head_local.x for f in ('index','middle','ring','pinky')];cx=sum(fx)/4
    width=abs(fx[0]-fx[3])+g('wpad',0.017);baseZ=ARM[f'index1_{sd}'].head_local.z
    n=20;pts=[];rad=[];wts=[]
    z0=hz+0.002;z1=baseZ-0.008
    for i in range(n+1):
        t=i/n;z=z0-(z0-z1)*t
        wx=width/2*(g('wrist',0.62)+(1-g('wrist',0.62))*math.sin(min(1,t*1.25)*math.pi/2))
        dz=g('palmd',0.016)
        e=1.0
        if t<0.08: e=math.sqrt(max(0.3,1-((0.08-t)/0.08)**2))
        pts.append(Vector((cx,-0.004,z)));rad.append((wx*e,dz*e));wts.append({f'hand_{sd}':1})
    parts=[(pts,rad,wts)]
    tips={'index':g('t_index',0.004),'middle':g('t_middle',0.007),'ring':g('t_ring',0.004),'pinky':g('t_pinky',-0.004)}
    fps={}
    for f,rb,rt in (('index',0.0094,0.0088),('middle',0.0096,0.0090),('ring',0.0092,0.0086),('pinky',0.0086,0.0080)):
        P=capsule_chain([f'{f}1_{sd}',f'{f}2_{sd}',f'{f}3_{sd}'],rb*g('fthick',1.0),rt*g('fthick',1.0),ext_base=0.012,ext_tip=tips[f])
        fps[f]=P;parts.append(P)
    tb=ARM[f'thumb1_{sd}'].head_local
    mz=[tb.z+0.004-0.020*i/10 for i in range(11)]
    mp=[Vector((tb.x-sg*0.010,0.004,z)) for z in mz]
    mr=[(0.010*math.sin(math.pi*(0.15+0.7*i/10)),0.011*math.sin(math.pi*(0.15+0.7*i/10))) for i in range(11)]
    parts.append((mp,mr,[{f'hand_{sd}':1}]*11))
    hand=remesh_union(f'hand4_{sd}',parts,paper,g('vox',0.0011))
    hand.data.materials.append(ink)
    so=hand.modifiers.new('outline','SOLIDIFY');so.thickness=g('ol',0.0040);so.offset=1.0;so.use_flip_normals=True;so.use_rim=False;so.material_offset=1;so.use_even_offset=False
    # armature must come before solidify
    bpy.context.view_layer.objects.active=hand
    while hand.modifiers[0].name!='Armature': bpy.ops.object.modifier_move_up(modifier='Armature')
    # groove lines between fingers
    names=['index','middle','ring','pinky']
    for k in range(3):
        A=fps[names[k]];Bp=fps[names[k+1]];m=len(A[0])
        i0=int(m*g('gstart',0.30));i1=m-3
        lp=[(A[0][i]+Bp[0][i])/2+Vector((0,-g('gback',0.0055),0)) for i in range(i0,i1)]
        lw=[dict(Bp[2][i]) for i in range(i0,i1)]
        lr=[(g('gr',0.0011),g('gr',0.0011)*g('gdepth',9.0)) for _ in lp]
        ln=make_obj(f'hand4_{sd}_groove{k}',[(lp,lr,lw)],ink)
    T=capsule_chain([f'thumb1_{sd}',f'thumb2_{sd}'],0.0105*g('tthick',1.0),0.0085*g('tthick',1.0),n=16,ext_base=g('t_base',0.014),ext_tip=0.003)
    tz0=ARM[f'thumb1_{sd}'].head_local.z
    tp=[Vector((p.x+sg*g('t_out',0.004)*min(1,max(0,(tz0-p.z)/0.04)),p.y-g('t_fwd',0.007),p.z)) for p in T[0]]
    import mathutils
    from mathutils.bvhtree import BVHTree
    dg=bpy.context.evaluated_depsgraph_get();bvh=BVHTree.FromObject(hand,dg)
    def crease(name,pts2d):
        pts=[];
        for (x,z) in pts2d:
            hit=bvh.ray_cast(Vector((x,0.2,z)),Vector((0,-1,0)))
            if hit[0] is not None: pts.append(hit[0]+Vector((0,0.0004,0)))
        if len(pts)>2:
            ob=make_obj(name,[(pts,[g('cr',0.0010)]*len(pts),[{f'hand_{sd}':1}]*len(pts))],ink)
    px0=fx[0];px3=fx[3];hz0=hz;bz=baseZ
    W=px0-px3
    # life line: from between thumb & index arcing down around thumb mound
    crease(f'hand4_{sd}_crease1',[(px0-W*0.08-W*0.22*math.sin(t*math.pi*0.6), bz+0.012+(hz0-bz)*0.70*t) for t in [i/12 for i in range(13)]])
    # heart line: across upper palm from pinky side, curving up toward index
    crease(f'hand4_{sd}_crease2',[(px3+W*(0.02+0.62*t), bz+0.006+0.010*t-0.003*math.sin(t*math.pi)) for t in [i/12 for i in range(13)]])
    th=make_obj(f'hand4_{sd}_thumb',[(tp,T[1],T[2])],paper);hull(th,g('ol',0.0040))
bpy.ops.wm.save_as_mainfile(filepath=OUT);print('saved')
