"""Mailbox 213: verify original connector face fix and render proof of actual mating.

Run after building pb-connector.glb. Optional ep35-213-before.glb is the old
212 GLB for a rigid-translation-invariant comparison of protected geometry.
"""
import bpy, math, json, sys
from pathlib import Path
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ep35_review as r
p=r.p;ROOT=r.R;N='pb-connector'

def load_connector(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(path))
    bpy.context.view_layer.update()
    return bpy.context.scene.objects

def bounds(o):
    return p.bbox(o)

def gl(v):
    return [round(v.x,7),round(v.z,7),round(-v.y,7)]

def protected_snapshot(ob):
    origin=ob['term_switch'].matrix_world.translation
    plug=ob['a_plug_tip'];excluded={plug.name,*[x.name for x in plug.children_recursive]}
    out={}
    for o in ob:
        if o.name in excluded or o.name in ['a_IN','a_OUT','pb-connector','connector_back','connector_back_lower_relief'] or o.name.startswith(('angled_outlet_','strain_relief_')):continue
        if o.type not in ('MESH','EMPTY'):continue
        tr=o.matrix_world.translation-origin
        rot=o.matrix_world.to_3x3()
        row=[*tr,*[x for i in rot for x in i]]
        if o.type=='MESH':
            o.data.calc_loop_triangles()
            row.extend([len(o.data.vertices),len(o.data.loop_triangles)])
            # The stored local mesh remains identical after a change of root bounds.
            for v in o.data.vertices:row.extend(v.co)
        out[o.name]=row
    return out

def compare(old,new):
    missing=[k for k in old if k not in new];d=[];changed=[]
    for k,v in old.items():
        if k not in new:continue
        q=new[k]
        if len(v)!=len(q):changed.append(k);continue
        md=max((abs(a-b) for a,b in zip(v,q)),default=0)
        if md>1e-5:changed.append(k)
        d.append(md)
    return dict(protected_nodes=len(old),missing=missing,changed=changed,max_component_delta=max(d,default=0),pass_=not missing and not changed)

def world_bvh(o):
    o.data.calc_loop_triangles();verts=[o.matrix_world@v.co for v in o.data.vertices]
    tris=[tuple(t.vertices) for t in o.data.loop_triangles]
    return BVHTree.FromPolygons(verts,tris,all_triangles=True,epsilon=0)

def proof_setup(pts,lo,hi):
    p.scene();s=bpy.context.scene;s.render.resolution_x=1920;s.render.resolution_y=1080
    p.floor(lo,hi)

def plugged_proof():
    o=load_connector(ROOT/(N+'.glb'))
    bpy.ops.import_scene.gltf(filepath=str(ROOT/'pb-drive.glb'));bpy.context.view_layer.update();o=bpy.context.scene.objects
    tip=o['a_plug_tip'];port=o['port_dp'];o[N].location+=port.matrix_world.translation-tip.matrix_world.translation;bpy.context.view_layer.update()
    obs,pts,lo,hi,tri=p.base.snapshot();proof_setup(pts,lo,hi)
    # Fit the complete connector silhouette rather than cropping the outlets;
    # keep the actual drive option-card context behind it.
    cp=[x.matrix_world@V(v) for x in o[N].children_recursive if x.type=='MESH' for v in x.bound_box]
    q=port.matrix_world.translation;target=q+V((0,-.016,-.026));p.render(N+'-plugged',r.fit_guide(r.guide(target,(.155,-.32,.085),160),cp,1.22),pts)

def main():
    baseline=Path(__file__).resolve().parent/'ep35-213-before.glb'
    old=protected_snapshot(load_connector(baseline)) if baseline.exists() else None
    o=load_connector(ROOT/(N+'.glb'));protected=compare(old,protected_snapshot(o)) if old is not None else {'baseline_optional':True,'pass_':True}
    tip=o['a_plug_tip'];normal=tip.matrix_world.to_3x3()@V((0,-1,0));normal.normalize()
    native_out=[(o[k].matrix_world.to_3x3()@V((0,0,1))).normalized() for k in ('a_IN','a_OUT')]
    expected=V((0,-math.sin(math.radians(35)),-math.cos(math.radians(35))))
    angles=[math.degrees(v.angle(V((0,0,-1)))) for v in native_out]
    rear=bounds(o['connector_back'])[1][1];shell_mount=bounds(o['a_plug_tip_mating_shell'])[0][1]
    # Derive normal, mount and named front positions from actual reimported mesh.
    frontnodes=['term_switch','switch_OFF','switch_ON','lid_recess','lid_title','entry_label_IN','entry_label_OUT','termination_pcb']
    frontpos={k:gl(o[k].matrix_world.translation) for k in frontnodes}
    # In Blender front is -Y, back +Y. A front-facing connector still has all
    # technician-facing parts ahead of its rear wall.
    front_ok=all(o[k].matrix_world.translation.y<rear-.002 for k in frontnodes)
    pin_count=sum(x.name.startswith('a_plug_tip_pin_') for x in tip.children_recursive)
    qa=dict(plug_normal_gltf=gl(normal),plug_tip_mm=[round(x*1000,5) for x in gl(tip.matrix_world.translation)],pin_count=pin_count,back_shell_mount_gap_mm=round((shell_mount-rear)*1000,6),outlet_normals_gltf=[gl(v) for v in native_out],outlet_angles_from_down_deg=[round(v,5) for v in angles],front_positions_m=frontpos,protected=protected)
    qa['orientation_pass']=normal.dot(V((0,1,0)))>.99999 and abs(tip.matrix_world.translation.z*1000-63.6556)<.1 and abs(shell_mount-rear)<.0001 and front_ok and pin_count==9 and all(v.dot(expected)>.99999 for v in native_out) and protected['pass_']
    if not qa['orientation_pass']:raise RuntimeError('Orientation/protected checks '+json.dumps(qa))
    # Verify installed position, exactly as Claude requested: same root identity
    # rotations, connector origin = port_dp - a_plug_tip. Do not insert further.
    bpy.ops.import_scene.gltf(filepath=str(ROOT/'pb-drive.glb'));bpy.context.view_layer.update();o=bpy.context.scene.objects
    root=o[N];droot=o['pb-drive'];port=o['port_dp'];tip=o['a_plug_tip'];delta=port.matrix_world.translation-tip.matrix_world.translation
    root.location+=delta;bpy.context.view_layer.update()
    plug_meshes=[x for x in root.children_recursive if x.type=='MESH'];drive_meshes=[x for x in droot.children_recursive if x.type=='MESH']
    mating_set={x.name for x in tip.children_recursive}
    ppos=port.matrix_world.translation;dpnormal=(port.matrix_world.to_3x3()@V((0,-1,0))).normalized()
    body=[x for x in plug_meshes if x.name not in mating_set]
    body_clear=min((o2.matrix_world@v.co-ppos).dot(dpnormal) for o2 in body for v in o2.data.vertices)
    db={x.name:bounds(x) for x in drive_meshes};pairs=[];candidate_count=0;cache={}
    for c in plug_meshes:
        cb=bounds(c)
        for d in drive_meshes:
            if not p.overlap(cb,db[d.name],eps=.000005):continue
            candidate_count+=1
            if c.name not in cache:cache[c.name]=world_bvh(c)
            if d.name not in cache:cache[d.name]=world_bvh(d)
            overlaps=cache[c.name].overlap(cache[d.name])
            if overlaps:pairs.append(dict(connector=c.name,drive=d.name,triangle_pairs=len(overlaps)))
    qa['mating']={'root_rotation_deg':0.0,'translation_gltf_m':gl(delta),'port_normal_gltf':gl(dpnormal),'anchor_error_mm':round((tip.matrix_world.translation-ppos).length*1000,8),'body_clearance_from_port_plane_mm':round(body_clear*1000,6),'candidate_mesh_pairs':candidate_count,'intersecting_mesh_pairs':pairs,'front_label_distance_mm':{k:round((o[k].matrix_world.translation-ppos).dot(dpnormal)*1000,5) for k in ['switch_OFF','switch_ON','lid_title','entry_label_IN','entry_label_OUT']}}
    qa['mating']['pass']=qa['mating']['anchor_error_mm']<.001 and body_clear>.0001 and not pairs and all(v>0 for v in qa['mating']['front_label_distance_mm'].values()) and dpnormal.dot(normal)<-.99999
    qa['pass']=qa['orientation_pass'] and qa['mating']['pass']
    (ROOT/'pb-connector-213-qa.json').write_text(json.dumps(qa,indent=2));print('QA213',json.dumps(qa),flush=True)
    if not qa['pass']:raise RuntimeError('Mating check failed; see pb-connector-213-qa.json')
    if '--qa-only' in sys.argv:return
    # Render refreshed, complete original proof set from the corrected GLB.
    r.main(N)
    # Dedicated side/back proof with down/front outlets and rear pin face visible.
    o=load_connector(ROOT/(N+'.glb'));obs,pts,lo,hi,tri=p.base.snapshot();center=(lo+hi)/2;proof_setup(pts,lo,hi)
    p.render(N+'-side',r.fit_guide(r.guide(center,(.17,.028,.012),140),pts,1.1),pts)
    # Plugged proof using actual zero-rotation aligned GLBs, 3/4 front view.
    plugged_proof()
    qa0=json.loads((ROOT/(N+'-qa.json')).read_text());qa0['mailbox_213']=qa;qa0['pass']=qa0['pass'] and qa['pass'];(ROOT/(N+'-qa.json')).write_text(json.dumps(qa0,indent=2))

if __name__=='__main__':
    if '--plug-proof-only' in sys.argv:plugged_proof()
    else:main()
