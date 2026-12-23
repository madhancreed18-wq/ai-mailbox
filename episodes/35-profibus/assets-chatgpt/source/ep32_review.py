"""Re-import every delivered GLB into a fresh Blender scene, measure and render.
Render helpers are not part of the GLB. 1600px JPEG proofs plus close-ups.
"""
import bpy, json, math, sys, os
from pathlib import Path
from mathutils import Vector
V=Vector
ROOT=Path(__file__).resolve().parent/'ep32-assets';PROOF=ROOT/'proof';PROOF.mkdir(exist_ok=True)
NAMES=['rj45-cable-cutaway','rj45-plug','modbus-gateway','eth-switch','eth-meter','scada-room','firewall']
def gl(v):return [round(v.x*1000,4),round(v.z*1000,4),round(-v.y*1000,4)]
def snapshot():
    bpy.context.view_layer.update();obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];pts=[o.matrix_world@V(v) for o in obs for v in o.bound_box];lo=V([min(p[i] for p in pts) for i in range(3)]);hi=V([max(p[i] for p in pts) for i in range(3)]);tri=0
    for o in obs:o.data.calc_loop_triangles();tri+=len(o.data.loop_triangles)
    return obs,pts,lo,hi,tri
def look(o,target):o.rotation_euler=(V(target)-o.location).to_track_quat('-Z','Y').to_euler()
def lights(center,extent):
    s=bpy.context.scene
    for name,off,power,size in [('Key',(-1.5,-2,2.5),1250,2.2),('Fill',(2,-.8,1.4),900,2.4),('Rim',(.6,2.3,2),1400,1.8),('Rear fill',(-2,1.8,.75),700,2.0)]:
        d=bpy.data.lights.new(name,'AREA');d.energy=power*extent**2;d.shape='DISK';d.size=size*extent;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=center+V(off)*extent;look(o,center)
def clear_proof_lights():
    for o in list(bpy.context.scene.objects):
        if o.type in ['CAMERA','LIGHT']:bpy.data.objects.remove(o,do_unlink=True)
def render(n,loc,target,scale,pts,fit=False,macro=False):
    clear_proof_lights();s=bpy.context.scene;target=V(target);loc=V(loc);extent=max(scale,.025)
    if fit:extent=max((max(p[i] for p in pts)-min(p[i] for p in pts)) for i in range(3))
    lights(target,extent if macro or fit else max(scale,.05))
    d=bpy.data.cameras.new('proof camera');o=bpy.data.objects.new('proof camera',d);s.collection.objects.link(o);o.location=loc;look(o,target);d.type='ORTHO';d.clip_start=.00005;d.clip_end=1000
    if fit:
        bpy.context.view_layer.update();q=o.matrix_world.inverted();pp=[q@p for p in pts];xmin,xmax=min(p.x for p in pp),max(p.x for p in pp);ymin,ymax=min(p.y for p in pp),max(p.y for p in pp)
        # Recenter projected silhouette before choosing the orthographic frame.
        offset=o.matrix_world.to_quaternion()@V(((xmin+xmax)/2,(ymin+ymax)/2,0));o.location+=offset;scale=max(xmax-xmin,(ymax-ymin)*1.6)*1.18
    d.ortho_scale=scale;s.camera=o;s.render.filepath=str(PROOF/(n+'.jpg'));bpy.ops.render.render(write_still=True);print('RENDERED',n,flush=True)
def check_uv(o):
    if not o or o.type!='MESH' or not o.data.uv_layers:return {'pass':False,'reason':'missing mesh/UV'}
    uvs=[tuple(l.uv) for l in o.data.uv_layers.active.data];coords=[tuple(v.co) for v in o.data.vertices]
    # After import the screen is still a rectangle, with UVs occupying all quadrants.
    # Compare UV vs local x/z axes to establish non-mirrored application, allowing for importer transform.
    xs=[v[0] for v in coords];ys=[v[1] for v in coords];zs=[v[2] for v in coords];spans=[max(q)-min(q) for q in [xs,ys,zs]]
    # Blender reimport retains Z-up local plane orientation for these assets.
    pairs=[(coords[l.vertex_index],uvs[l.index]) for l in o.data.loops]
    uv_span=[min(u[k] for u in uvs) for k in range(2)]+[max(u[k] for u in uvs) for k in range(2)]
    axis_y=2 if spans[2]>spans[1] else 1
    rel=[]
    for pos,uv in pairs:
        ex=(pos[0]-min(xs))/max(spans[0],1e-9);axis=[xs,ys,zs][axis_y];ey=(pos[axis_y]-min(axis))/max(spans[axis_y],1e-9);rel.append(max(abs(ex-uv[0]),abs(ey-uv[1])))
    return {'pass':max(rel)<.001 and max(abs(a-b) for a,b in zip(uv_span,[0,0,1,1]))<.001,'uv_bounds':uv_span,'local_span_mm':[round(a*1000,3) for a in spans],'mapping_max_error':max(rel)}
def setup_render():
    s=bpy.context.scene;s.render.engine='BLENDER_EEVEE';s.render.resolution_x=1600;s.render.resolution_y=1000;s.render.resolution_percentage=100;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=91;s.render.film_transparent=False
    s.world=bpy.data.worlds.new('neutral proof environment');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.31,.36,.42,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.65;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=-2.3
    try:s.eevee.taa_render_samples=32
    except:pass
def add_floor(lo,hi):
    width=max(hi.x-lo.x,hi.y-lo.y,.05)*3;bpy.ops.mesh.primitive_plane_add(size=width,location=((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z-.0001));o=bpy.context.object;o.name='proof floor only';m=bpy.data.materials.new('proof neutral matte');m.diffuse_color=(.18,.21,.24,1);m.use_nodes=True;m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(.18,.21,.24,1);m.node_tree.nodes.get('Principled BSDF').inputs['Roughness'].default_value=.7;o.data.materials.append(m)
def main(name):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(ROOT/(name+'.glb')));obs,pts,lo,hi,tri=snapshot();meta=json.loads((ROOT/(name+'-meta.json')).read_text());objects=bpy.context.scene.objects
    req=set(meta['nodes']);missing=[k for k in req if k not in objects];leds=[o for o in obs if o.name.startswith('led_')];led_materials=[o.data.materials[0].name for o in leds if len(o.data.materials)]
    jacks=[n for n in req if n.startswith('port_') and n in objects];contacts={n:len([o for o in objects[n].children_recursive if o.name.startswith(n+'_contact_') and o.name.endswith('_0')]) for n in jacks}
    plug_pins=len([o for o in obs if 'rj45_plug_gold_pin_' in o.name]);uvs={k:check_uv(objects.get(k)) for k in req if k in ['lcd','scr_left','scr_right','scr_laptop']}
    check={'reimport':True,'dimensions_mm':[abs(x) for x in gl(hi-lo)],'origin_bottom_centre':abs(lo.z)<.00001 and abs(lo.x+hi.x)<.0001 and abs(lo.y+hi.y)<.0001,'triangles':tri,'missing_nodes':missing,'led_count':len(leds),'led_materials_unique':len(set(led_materials))==len(leds)==len(led_materials),'jack_contact_counts':contacts,'plug_pin_count':plug_pins,'screen_uv':uvs,'no_lights_cameras_animations':not any(o.type in ('CAMERA','LIGHT') or o.animation_data for o in objects)}
    if name=='rj45-cable-cutaway':
        path=objects.get('a_path');check['path_children']=len(path.children) if path else 0;check['eight_cores']=len([o for o in obs if o.name.startswith('core_')])==8
    if name=='modbus-gateway':check['eth_above_rs485']=objects['port_eth'].matrix_world.translation.z>objects['term_485'].matrix_world.translation.z
    if name=='scada-room':
        desk=objects.get('control_desk_top');floor=objects.get('room_floor');zdesk=max((desk.matrix_world@V(v)).z for v in desk.bound_box);zfloor=max((floor.matrix_world@V(v)).z for v in floor.bound_box);check['desk_height_mm']=round((zdesk-zfloor)*1000,2);check['floor_contact']=all(min((o.matrix_world@V(v)).z for v in o.bound_box)>=zfloor-.001 for o in obs if o.name.startswith(('desk_leg','caster')))
    (ROOT/(name+'-qa.json')).write_text(json.dumps(check,indent=2));print('QA',name,json.dumps(check),flush=True)
    setup_render();add_floor(lo,hi)
    g=meta['camera_guides'];render(name+'-proof',g[0]['location'],g[0]['target'],g[0]['ortho_mm']*.001,pts,fit=True)
    render(name+'-close',g[1]['location'],g[1]['target'],g[1]['ortho_mm']*.001,pts,fit=name=='eth-meter',macro=True)
    if name=='rj45-cable-cutaway':
        # Layer check at the foil boundary and independent plug macro.
        off=objects['a_path'].matrix_world.translation;render(name+'-layers',off+V((-.195,-.064,.040)),off+V((-.201,0,.004)),.092,pts,macro=True)
        p=objects['rj45_plug'].matrix_world.translation;render(name+'-plug',p+V((.036,-.025,.028)),p,.043,pts,macro=True)
    if name=='scada-room':
        p=objects['a_din_rail'].matrix_world.translation;render(name+'-cabinet',p+V((.48,-1.6,.45)),p,.95,pts,macro=True)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else NAMES
    for name in args:main(name)
