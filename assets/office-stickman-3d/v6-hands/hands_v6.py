import sys;sys.path.insert(0,'/home/claude/work5');from lib import *
import bmesh,math,json
from mathutils import Vector
import lib;lib.BLEND=sys.argv[sys.argv.index('--')+1];OUT=sys.argv[sys.argv.index('--')+2]
Q=json.loads(sys.argv[sys.argv.index('--')+3]) if len(sys.argv)>sys.argv.index('--')+3 else {}
a=load()
for o in [o for o in bpy.data.objects if o.name.startswith('hand3_')]: bpy.data.objects.remove(o,do_unlink=True)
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

g=lambda k,d:Q.get(k,d)
for sd in 'LR':
    h=ARM[f'hand_{sd}'];hz=h.head_local.z;cx=sum(ARM[f'{f}1_{sd}'].head_local.x for f in ('index','pinky'))/2
    fx=[ARM[f'{f}1_{sd}'].head_local.x for f in ('index','middle','ring','pinky')]
    width=abs(fx[0]-fx[3])+g('wpad',0.020);baseZ=ARM[f'index1_{sd}'].head_local.z
    n=20;pts=[];rad=[];wts=[]
    z0=hz+0.004;z1=baseZ-g('palm_over',0.004)
    for i in range(n+1):
        t=i/n;z=z0-(z0-z1)*t
        wx=width/2*(g('wrist',0.55)+(1-g('wrist',0.55))*math.sin(min(1,t*1.3)*math.pi/2))
        dz=g('palmd',0.017)*(0.80+0.20*math.sin(min(1,t*1.3)*math.pi/2))
        e=1.0
        if t<0.10: e=math.sqrt(max(0.25,1-((0.10-t)/0.10)**2))
        if t>0.78: e=math.sqrt(max(0.0,1-((t-0.78)/0.22)**2))
        pts.append(Vector((cx,-0.002,z)));rad.append((wx*e,dz*e));wts.append({f'hand_{sd}':1})
    parts=[(pts,rad,wts)]
    tips={'index':g('t_index',0.012),'middle':g('t_middle',0.015),'ring':g('t_ring',0.012),'pinky':g('t_pinky',0.005)}
    for f,rb,rt in (('index',0.0090,0.0068),('middle',0.0092,0.0070),('ring',0.0088,0.0066),('pinky',0.0080,0.0060)):
        P=capsule_chain([f'{f}1_{sd}',f'{f}2_{sd}',f'{f}3_{sd}'],rb*g('fthick',1.0),rt*g('fthick',1.0)*g('taper',0.9),ext_base=0.010,ext_tip=tips[f])
        fx0=ARM[f'{f}1_{sd}'].head_local.x;z0f=ARM[f'{f}1_{sd}'].head_local.z
        pts2=[]
        for p in P[0]:
            tt=max(0.0,(z0f-p.z))/0.06
            pts2.append(Vector((p.x+(fx0-cx)*g('fan',0.35)*tt,p.y-g('curl',0.010)*tt*tt,p.z)))
        parts.append((pts2,P[1],P[2]))
    T=capsule_chain([f'thumb1_{sd}',f'thumb2_{sd}'],0.0115*g('tthick',1.0),0.0082*g('tthick',1.0),n=16,ext_base=g('t_base',0.016),ext_tip=0.004)
    sg=1 if sd=='L' else -1;tz0=ARM[f'thumb1_{sd}'].head_local.z
    tp=[Vector((p.x+sg*g('t_out',0.004)*min(1,max(0,(tz0-p.z)/0.04)),p.y-g('t_fwd',0.009),p.z)) for p in T[0]]
    parts.append((tp,T[1],T[2]))
    for k,pt in enumerate(parts):
        ob=make_obj(f'hand3_{sd}_{k}',[pt],paper);hull(ob,g('ol',0.0045))
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('saved')
