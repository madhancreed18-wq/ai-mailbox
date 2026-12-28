import sys;sys.path.insert(0,'/home/claude/work5');from lib import *
import bmesh,math,json
from mathutils import Vector
import lib;lib.BLEND=sys.argv[sys.argv.index('--')+1];OUT=sys.argv[sys.argv.index('--')+2]
Q=json.loads(sys.argv[sys.argv.index('--')+3]) if len(sys.argv)>sys.argv.index('--')+3 else {}
g=lambda k,d:Q.get(k,d)
a=load()
paper=bpy.data.objects['figure'].data.materials[0];ink=bpy.data.materials['Ink']
ARM=a.data.bones
ARMB=('shoulder','upperarm','forearm')
def strip(o,th=0.5):
    vg={gg.index:gg.name for gg in o.vertex_groups}
    bm=bmesh.new();bm.from_mesh(o.data);dl=bm.verts.layers.deform.active
    kill=[v for v in bm.verts if sum(w for k,w in v[dl].items() if vg[k].startswith(ARMB))>th]
    bmesh.ops.delete(bm,geom=kill,context='VERTS');bm.to_mesh(o.data);bm.free();return len(kill)
print('stripped',[strip(bpy.data.objects[n],g('th',0.5)) for n in ('figure','figure_outline','creases')])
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

for sd in 'LR':
    sg=1 if sd=='L' else -1
    sh=ARM[f'shoulder_{sd}'];ua=ARM[f'upperarm_{sd}'];fa=ARM[f'forearm_{sd}']
    P=capsule_chain([f'upperarm_{sd}',f'forearm_{sd}'],g('r_up',0.028),g('r_lo',0.025),n=28,ext_base=g('ext_base',0.03),tipround=False,ext_tip=-0.010)
    # shoulder cap: extend base up into torso, round it
    pts=[Vector((p.x-sg*g('inset',0.0),p.y,p.z)) for p in P[0]]
    parts=[(pts,P[1],P[2])]
    ob=make_obj(f'sleeve_{sd}',parts[0:1] and [parts[0]],paper);hull(ob,g('ol',0.0045))
pts=[Vector((0,0.0,z)) for z in (0.372,0.38,0.40,0.42,0.44,0.455)]
rr=[(g('wx',0.086)*f,g('wy',0.066)*f) for f in (0.93,0.98,1.0,1.0,1.0,0.99)]
wb=make_obj('waistband',[(pts,rr,[{'hips':1}]*len(pts))],ink);hull(wb,0.004)
bpy.ops.wm.save_as_mainfile(filepath=OUT);print('saved')
