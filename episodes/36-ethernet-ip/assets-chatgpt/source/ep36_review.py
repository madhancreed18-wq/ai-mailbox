"""Independent GLB reimport geometry and render checks for mailbox 217."""
import bpy,sys,json,math,subprocess
import os as env_os
from pathlib import Path
from mathutils import Vector as V,Quaternion
from mathutils.bvhtree import BVHTree
OUT=Path(__file__).resolve().parent.parent;P=OUT/'proof'
NAMES=['eip-plc','eip-adapter','eip-drive','switch-unmanaged','switch-managed','eth-cable','m12-plug','ip-camera','packaging-line']
ARGS=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
def gl(v):return [round(v.x,8),round(v.z,8),round(-v.y,8)]
def load(n,reset=True):
    if reset:bpy.ops.wm.read_factory_settings(use_empty=True)
    before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=str(OUT/(n+'.glb')));bpy.context.view_layer.update()
    obs=set(bpy.data.objects)-before
    r=next(o for o in obs if not o.parent and o.type=='EMPTY' and (o.name==n or o.name.startswith(n+'.')))
    return r,obs
def node(r,n):
    return next(o for o in [r,*r.children_recursive] if o.name==n or o.name.startswith(n+'.'))
def meshlist(r=None):
    return [o for o in (r.children_recursive if r else bpy.context.scene.objects) if o.type=='MESH' and not o.hide_render]
def corners(o):return [o.matrix_world@V(v) for v in o.bound_box]
def bbox(o):
    p=corners(o);return V([min(v[i] for v in p) for i in range(3)]),V([max(v[i] for v in p) for i in range(3)])
def bounds(os):
    p=[v for o in os for v in corners(o)];return V([min(v[i] for v in p) for i in range(3)]),V([max(v[i] for v in p) for i in range(3)]),p
def hide(g):
    for o in [g,*g.children_recursive]:o.hide_render=True
def direction(a):return (a.matrix_world.to_3x3()@V((0,-1,0))).normalized()
def bvh(o):
    o.data.calc_loop_triangles();return BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[tuple(t.vertices) for t in o.data.loop_triangles],all_triangles=True,epsilon=0)
def overlaps(os,ps,eps=.000004):
    A={o:bbox(o) for o in os};B={p:bbox(p) for p in ps};cache={};hits=[];candidate=0
    for o,(lo,hi) in A.items():
        for p,(l,h) in B.items():
            if any(min(hi[i],h[i])-max(lo[i],l[i])<=eps for i in range(3)):continue
            candidate+=1
            if o not in cache:cache[o]=bvh(o)
            if p not in cache:cache[p]=bvh(p)
            n=len(cache[o].overlap(cache[p]))
            if n:hits.append([o.name,p.name,n])
    return hits,candidate
def qa_common(n,r,meta):
    os=meshlist(r);lo,hi,_=bounds(os);o={x.name:x for x in r.children_recursive};missing=sorted(set(meta['nodes'])-set(o))
    tris=sum(len(x.data.loop_triangles) for x in os if not x.data.calc_loop_triangles()) # calc returns None
    ls=[x for x in o.values() if x.type=='MESH' and (meta['required_nodes'].get(x.name)=='led')]
    lm=[x.data.materials[0].name for x in ls];axes={};bad_axes=[]
    for k,v in meta['nodes'].items():
        if 'axis_gltf' in v:
            actual=gl(direction(o[k]));axes[k]=actual
            if max(abs(a-b) for a,b in zip(actual,v['axis_gltf']))>.0001:bad_axes.append(k)
    ds={}
    for name,kind in meta['required_nodes'].items():
        if kind=='display':
            x=o[name];uv=[tuple(l.uv) for l in x.data.uv_layers.active.data] if x.data.uv_layers else []
            ds[name]=bool(uv and min(u[0] for u in uv)<.001 and min(u[1] for u in uv)<.001 and max(u[0] for u in uv)>.999 and max(u[1] for u in uv)>.999)
    oa=abs(lo.z)<.00003 and abs(lo.x+hi.x)<.00005 and abs(lo.y+hi.y)<.00005
    q=dict(reimport=True,dimensions_mm=[round((hi.x-lo.x)*1000,4),round((hi.z-lo.z)*1000,4),round((hi.y-lo.y)*1000,4)],triangles=tris,origin_bottom_center=oa,missing_nodes=missing,led_count=len(ls),unique_led_materials=len(set(lm))==len(lm),anchor_axes=axes,axes_mismatch=bad_axes,display_uv=ds,no_animation_lights_cameras=not any(x.type in ('CAMERA','LIGHT') or x.animation_data for x in r.children_recursive))
    q['common_pass']=oa and not missing and not bad_axes and q['unique_led_materials'] and all(ds.values()) and q['no_animation_lights_cameras']
    return q
def check(n,render=False):
    r,_=load(n);meta=json.loads((OUT/(n+'-meta.json')).read_text());q=qa_common(n,r,meta)
    if meta['ports']:
        plug,_=load('eth-cable',False);peg=node(plug,'a_plug_tip');pr=node(plug,'rj45_plug')
        # Keep all cable geometry for collision check (tube extends away from mating face).
        pm=meshlist(plug);hm=meshlist(r);results={}
        for name,v in meta['ports'].items():
            host=node(r,name);a=node(r,v['anchor']);contacts=sum(x.name.startswith(name+'_contact_') for x in host.children_recursive)
            face_err=abs((a.matrix_world.translation-host.matrix_world.translation).dot(direction(a))*1000-v['insertion_depth_mm'])
            vdot=direction(a).dot(V((0,1,0)))
            if v['mating']=='RJ45':
                plug.location+=a.matrix_world.translation-peg.matrix_world.translation;bpy.context.view_layer.update()
                err=(a.matrix_world.translation-peg.matrix_world.translation).length*1000
                hits,count=overlaps(pm,hm)
                results[name]=dict(anchor=v['anchor'],contacts=contacts,direction_gltf=gl(direction(a)),seat_depth_error_mm=round(face_err,6),anchor_error_mm=round(err,7),zero_rotation_deg=round(plug.rotation_euler.to_quaternion().angle*180/math.pi,5) if plug.rotation_mode=='XYZ' else 0,plug_axis_dot=round(direction(peg).dot(direction(a)),8),broadphase_pairs=count,mesh_intersections=hits,pass_=contacts==8 and vdot>.99999 and err<.001 and face_err<.002 and not hits and direction(peg).dot(direction(a))>.99999)
            else:results[name]=dict(anchor=v['anchor'],contacts=contacts,direction_gltf=gl(direction(a)),pass_=contacts==10 and vdot>.99999,notes='Console only; not a data RJ45 mating target')
        q['ports']=results;q['specific_pass']=all(x['pass_'] for x in results.values())
    else:q['specific_pass']=True
    if n=='eip-adapter':
        dials={}
        for name in ['rot_100','rot_10','rot_1']:
            a=node(r,name);c=a.matrix_world.translation;ptr=node(r,name+'_pointer');orig=a.rotation_mode;old=a.rotation_quaternion.copy() if orig=='QUATERNION' else a.rotation_euler.to_quaternion()
            counts=sum(1 for i in range(10) if bpy.data.objects.get(name+'_digit_'+str(i)))
            # world pointer geometric vertex centroid shifted above pivot; compare radial alignment for each digit.
            a.rotation_mode='QUATERNION';errs=[]
            for k in range(10):
                a.rotation_quaternion=old@Quaternion(V((0,1,0)),math.radians(36*k));bpy.context.view_layer.update()
                # Pointer tip is furthest vertex from pivot in dial plane.
                p=max((ptr.matrix_world@v.co for v in ptr.data.vertices),key=lambda p:((p.x-c.x)**2+(p.z-c.z)**2));dv=node(r,name+'_digit_'+str(k)).matrix_world.translation-c
                a1=V((p.x-c.x,0,p.z-c.z)).normalized();a2=V((dv.x,0,dv.z)).normalized();errs.append(math.degrees(a1.angle(a2)))
            a.rotation_quaternion=old;bpy.context.view_layer.update();dials[name]=dict(digits=counts,max_error_degrees=round(max(errs),5),pass_=counts==10 and max(errs)<.3)
        q['dials']=dials;q['module1_leds']=sum(bpy.data.objects.get(f'ch{k}_led') is not None for k in range(8));q['specific_pass'] &= all(x['pass_'] for x in dials.values()) and q['module1_leds']==8
    if n=='eth-cable':
        ws=[o for o in r.children_recursive if o.name.startswith('wire_') and o.type=='MESH'];q.update(wire_count=len(ws),striped_count=sum(len(o.data.materials)==2 for o in ws),pair_groups=sum(o.name.startswith('pair_') for o in r.children_recursive if o.type=='EMPTY'),plug_contact_count=sum(o.name.startswith('plug_contact_') for o in r.children_recursive),path_anchors=len(node(r,'a_path').children))
        q['specific_pass']=q['wire_count']==8 and q['striped_count']==4 and q['pair_groups']==4 and q['plug_contact_count']==8 and q['path_anchors']==81
    if n=='m12-plug':
        q['pin_count']=sum(o.name.startswith('d_pin_') for o in r.children_recursive);q['specific_pass']=q['pin_count']==4
    if n=='ip-camera':
        m,_=load('m12-plug',False);a=node(r,'a_cable');t=node(m,'a_plug_tip');m.location+=a.matrix_world.translation-t.matrix_world.translation;bpy.context.view_layer.update()
        hits,count=overlaps(meshlist(r),meshlist(m));err=(a.matrix_world.translation-t.matrix_world.translation).length*1000
        q['m12_mating']=dict(anchor_error_mm=round(err,8),axis_dot=round(direction(a).dot(direction(t)),7),mesh_intersections=hits,zero_rotation_deg=0,broadphase=count)
        q['specific_pass']=err<.001 and direction(a).dot(direction(t))>.99999 and not hits
    if n=='packaging-line':
        names=meta['requirements']['placement_anchors'];errors={};boxes={};collision=[]
        # All 12 anchors checked on actual reimported source root/mount and cabinet targets.
        for name,d in names.items():
            a=node(r,name);p,_=load(d['asset'],False);p.matrix_world=a.matrix_world.copy();bpy.context.view_layer.update();m=node(p,'a_mount')
            error=(m.matrix_world.translation-V(d['mount_target_native_mm'])*.001).length*1000;errors[name]=round(error,6)
            try:hide(node(p,'rail'))
            except StopIteration:pass
            lo,hi,_=bounds(meshlist(p));boxes[name]=[list(lo),list(hi)]
            # remove only the just imported instance after measuring bounds
            for x in sorted(list(p.children_recursive),key=lambda x:len(x.children_recursive)):bpy.data.objects.remove(x,do_unlink=True)
            bpy.data.objects.remove(p,do_unlink=True)
        for i,(n1,(lo,hi)) in enumerate(boxes.items()):
            for n2,(l,h) in list(boxes.items())[i+1:]:
                if all(min(hi[k],h[k])-max(lo[k],l[k])>.001 for k in range(3)):collision.append([n1,n2])
        belt=bbox(node(r,'belt_upper'))[1].z;gaps={}
        for i in range(1,9):g=node(r,'carton_'+str(i));bottom=min(bbox(o)[0].z for o in meshlist(g));gaps[str(i)]=round((bottom-belt)*1000,4)
        q.update(mount_anchor_errors_mm=errors,installed_envelope_overlap=collision,carton_belt_gaps_mm=gaps,conveyor_length_mm=round((bbox(node(r,'belt_upper'))[1].x-bbox(node(r,'belt_upper'))[0].x)*1000,3),slots=len(names))
        q['specific_pass']=max(errors.values())<.025 and not collision and max(abs(x) for x in gaps.values())<.015 and len(names)==12
    q['pass']=q['common_pass'] and q['specific_pass'];(OUT/(n+'-qa.json')).write_text(json.dumps(q,indent=2));print('QA',n,q['pass'],json.dumps({k:v for k,v in q.items() if k not in ['anchor_axes','dimensions_mm']}),flush=True)
    return q['pass']
def light(center,extent):
    s=bpy.context.scene
    for n,off,power,size in [('key',(-1.6,-2.1,2.6),1000,2.0),('fill',(2,-1.4,1.8),650,2.25),('rim',(.8,2.1,2.1),1150,1.8),('rear',(-2,2,1.1),360,2.5)]:
        d=bpy.data.lights.new(n,'AREA');d.energy=power*extent*extent;d.shape='DISK';d.size=size*extent;o=bpy.data.objects.new(n,d);s.collection.objects.link(o);o.location=center+V(off)*extent;o.rotation_euler=(center-o.location).to_track_quat('-Z','Y').to_euler()
def setup(scene,lo,hi):
    s=scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=10;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.10;s.cycles.use_denoising=False;s.cycles.max_bounces=3;s.cycles.transparent_max_bounces=6
    s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.compression=3;s.render.film_transparent=False;s.render.threads_mode='FIXED';s.render.threads=int(env_os.environ.get('EP36_THREADS','8'))
    s.world=bpy.data.worlds.new('neutral light studio');s.world.use_nodes=True;s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.42,.44,.46,1);s.world.node_tree.nodes.get('Background').inputs[1].default_value=.55
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=-1.60
    # Light neutral floor, no extra geometry in exported model.
    extent=max(hi-lo);bpy.ops.mesh.primitive_plane_add(size=extent*200,location=((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z-.00012));o=bpy.context.object;o.name='proof_floor';m=bpy.data.materials.new('studio_matte');m.use_nodes=True;m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(.32,.36,.39,1);m.node_tree.nodes.get('Principled BSDF').inputs['Roughness'].default_value=.8;o.data.materials.append(m)
def render(r,n,guide,scope=None):
    s=bpy.context.scene;os=scope or meshlist(r);lo,hi,pts=bounds(os)
    for o in list(s.objects):
        if o.type in ['LIGHT','CAMERA']:bpy.data.objects.remove(o,do_unlink=True)
    view=V(guide['direction']).normalized();target=V(guide['target_native_mm'])*.001 if guide['target_native_mm'] is not None else (lo+hi)/2
    extent=max(hi-lo);scale=guide['frame_mm'];d=bpy.data.cameras.new('proof_cam');c=bpy.data.objects.new('proof_cam',d);s.collection.objects.link(c);c.location=target+view*max(extent*2.5,.12);c.rotation_euler=(target-c.location).to_track_quat('-Z','Y').to_euler();d.type='ORTHO';d.clip_start=.00005;d.clip_end=max(200,extent*50);s.camera=c;bpy.context.view_layer.update()
    if scale is None:
        p=[c.matrix_world.inverted()@v for v in pts];xmin,xmax=min(v.x for v in p),max(v.x for v in p);ymin,ymax=min(v.y for v in p),max(v.y for v in p)
        c.location+=c.matrix_world.to_quaternion()@V(((xmin+xmax)/2,(ymin+ymax)/2,0));d.ortho_scale=max(xmax-xmin,(ymax-ymin)*1920/1080)*1.13
    else:d.ortho_scale=max(scale[0],scale[1]*1920/1080)*.001*1.07
    light(target,max(extent,.025))
    s.cycles.samples=12 if 'rotary' in n else int(env_os.environ.get('EP36_SAMPLES','10'))
    raw=OUT.parent/'ep36-render-raw';raw.mkdir(exist_ok=True);f=raw/(n+'.png');s.render.filepath=str(f);bpy.ops.render.render(write_still=True)
    subprocess.run([env_os.environ.get('EP36_PYTHON','python'),str(OUT/'source'/'ep36_denoise.py'),str(f),str(P/(n+'.jpg'))],check=True)
    print('RENDERED',n,flush=True)
def proofs(n,tags=None):
    r,_=load(n);meta=json.loads((OUT/(n+'-meta.json')).read_text());lo,hi,_=bounds(meshlist(r));setup(bpy.context.scene,lo,hi)
    for guide in meta['camera_guides']:
        tag=guide['tag']
        if tags and tag not in tags:continue
        if n=='eip-adapter' and tag=='rotary-020':
            a=node(r,'rot_10');a.rotation_mode='QUATERNION';a.rotation_quaternion=Quaternion(V((0,1,0)),math.radians(72));bpy.context.view_layer.update()
        if n=='packaging-line' and tag in ('panel','panel-slots'):
            for ch in r.children:
                if ch.name!='control_panel':hide(ch)
        elif n=='packaging-line' and tag=='sealer':
            # isolate machine/conveyor rather than cabinet blocking this closeup
            hide(node(r,'control_panel'))
        render(r,n+'-'+tag,guide)
        if n=='eip-adapter' and tag=='rotary-020':
            a.rotation_quaternion=Quaternion();bpy.context.view_layer.update()
        if n=='packaging-line':
            for o in r.children_recursive:o.hide_render=False
def mounted_proof():
    r,_=load('packaging-line');meta=json.loads((OUT/'packaging-line-meta.json').read_text());lo,hi,_=bounds(meshlist(r));setup(bpy.context.scene,lo,hi)
    for ch in r.children:
        if ch.name!='control_panel':hide(ch)
    scope=meshlist(r)
    for name,d in meta['requirements']['placement_anchors'].items():
        if name in ('a_camera','a_drive_new_1','a_drive_new_2'):continue
        a=node(r,name);p,_=load(d['asset'],False);p.matrix_world=a.matrix_world.copy();bpy.context.view_layer.update()
        try:hide(node(p,'rail'))
        except StopIteration:pass
        scope+=meshlist(p)
    g=next(g for g in meta['camera_guides'] if g['tag']=='panel-slots');render(r,'packaging-line-panel-populated',g,scope)

def mating_proofs():
    for host,port,plug,tip,tag,view in [('switch-unmanaged','a_p1','eth-cable','a_plug_tip','rj45-mated',(.48,-1,.21)),('ip-camera','a_cable','m12-plug','a_plug_tip','m12-mated',(.48,1,.24))]:
        r,_=load(host);p,_=load(plug,False);a=node(r,port);t=node(p,tip);p.location+=a.matrix_world.translation-t.matrix_world.translation;bpy.context.view_layer.update()
        lo,hi,_=bounds(meshlist(r));setup(bpy.context.scene,lo,hi)
        if plug=='eth-cable':
            # Macro of seated plug. Cable continues from boot, full cable in its standalone views.
            target=a.matrix_world.translation+V((0,-.012,0));fr=[62,54]
        else:target=a.matrix_world.translation+V((0,.010,0));fr=[88,64]
        guide={'direction':view,'target_native_mm':[v*1000 for v in target],'frame_mm':fr}
        render(r,host+'-'+tag,guide,meshlist(r)+meshlist(p))

if __name__=='__main__':
    mode=ARGS[0] if ARGS else 'qa';names=[n for n in ARGS[1:] if n in NAMES] or NAMES;tags=[n for n in ARGS[1:] if n not in NAMES]
    if mode=='qa':
        res=[check(n) for n in names]
        if not all(res):raise RuntimeError('GEOMETRY QA FAILED')
    elif mode=='proof':
        for n in names:proofs(n,tags)
    elif mode=='mounted':mounted_proof()
    elif mode=='mating':mating_proofs()
