"""Reimport GLB geometry, measure named nodes and motion, render light-grey proofs."""
import bpy,sys,math,json,hashlib,struct
from pathlib import Path
from mathutils import Vector
V=Vector
sys.path.insert(0,str(Path(__file__).resolve().parent))
import ep32_review as base
R=Path(__file__).resolve().parent/'ep34-assets';P=R/'proof';P.mkdir(exist_ok=True)
NAMES=['packing-line','pn-remote-io','pn-plc','pn-cable','pn-plug','pn-drive','hardwired-bundle']
def bbox(o):
    p=[o.matrix_world@V(v) for v in o.bound_box];return ([min(v[i] for v in p) for i in range(3)],[max(v[i] for v in p) for i in range(3)])
def overlap(a,b,eps=.0001):
    return all(min(a[1][k],b[1][k])-max(a[0][k],b[0][k])>eps for k in range(3))
def sweep(a,dx):
    return [[a[0][0]+min(0,dx),*a[0][1:]],[a[1][0]+max(0,dx),*a[1][1:]]]
def vector_mm(p):return [round(p.x*1000,4),round(p.z*1000,4),round(-p.y*1000,4)]
def hidden(n):
    o=bpy.data.objects.get(n)
    if not o:raise RuntimeError('Missing hide node '+n)
    o.hide_render=True
    for c in o.children_recursive:c.hide_render=True
def move(o,d):
    o.location+=o.parent.matrix_world.to_3x3().inverted()@V(d) if o.parent else V(d)
def rotate(o,axis,deg):
    o.rotation_mode='XYZ';o.rotation_euler[axis]+=math.radians(deg)
def look(o,p):o.rotation_euler=(V(p)-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,loc,target,energy,size):
    d=bpy.data.lights.new(name,'AREA');d.energy=energy;d.shape='DISK';d.size=size;o=bpy.data.objects.new(name,d);bpy.context.scene.collection.objects.link(o);o.location=loc;look(o,target)
def scene():
    s=bpy.context.scene;s.render.engine='BLENDER_EEVEE';s.render.resolution_x=1600;s.render.resolution_y=1000;s.render.resolution_percentage=100;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=91
    s.render.film_transparent=False
    world=bpy.data.worlds.new('light grey studio environment');world.use_nodes=True;world.node_tree.nodes['Background'].inputs[0].default_value=(.52,.55,.57,1);world.node_tree.nodes['Background'].inputs[1].default_value=.75;s.world=world
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=-.9
    try:s.eevee.taa_render_samples=32
    except:pass
def floor(lo,hi):
    extent=max(hi.x-lo.x,hi.y-lo.y,hi.z-lo.z,.04)
    bpy.ops.mesh.primitive_plane_add(size=extent*6,location=((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z-.0003))
    o=bpy.context.object;o.name='proof light studio floor only';mat=bpy.data.materials.new('light neutral studio floor');mat.use_nodes=True;bs=mat.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(.56,.59,.62,1);bs.inputs['Roughness'].default_value=.75;o.data.materials.append(mat)
def render(n,guide,pts,fit=False,lighting_extent=None):
    s=bpy.context.scene
    for o in list(s.objects):
        if o.type in ['LIGHT','CAMERA']:bpy.data.objects.remove(o,do_unlink=True)
    target=V(guide['target']);loc=V(guide['location']);scale=guide['ortho_mm']*.001
    extent=lighting_extent or max(scale,.03)
    for title,off,power,size in [('Key',(-1.4,-2.2,2.8),1050,2.0),('Fill',(2,-1.6,1.9),630,2.4),('Rim',(.8,2,2.6),1050,1.9),('Front',(-.15,-2.8,.8),220,2.3)]:
        light(title,target+V(off)*extent,target,power*.42*extent*extent,size*extent)
    d=bpy.data.cameras.new('proof camera');cam=bpy.data.objects.new('proof camera',d);s.collection.objects.link(cam);cam.location=loc;look(cam,target);d.type='ORTHO';d.sensor_fit='HORIZONTAL';d.clip_start=.00005;d.clip_end=200;s.camera=cam
    if fit:
        bpy.context.view_layer.update();inv=cam.matrix_world.inverted();coords=[inv@v for v in pts];xmin,xmax=min(p.x for p in coords),max(p.x for p in coords);ymin,ymax=min(p.y for p in coords),max(p.y for p in coords)
        cam.location+=cam.matrix_world.to_quaternion()@V(((xmin+xmax)/2,(ymin+ymax)/2,0));scale=max(xmax-xmin,(ymax-ymin)*1.6)*1.12
    d.ortho_scale=scale;s.render.filepath=str(P/(n+'.jpg'));bpy.ops.render.render(write_still=True);print('RENDERED',n,flush=True)
def main(n):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(R/(n+'.glb')))
    obs,pts,lo,hi,tri=base.snapshot();meta=json.loads((R/(n+'-meta.json')).read_text());objs=bpy.context.scene.objects;requirements=meta['requirements']
    nodes=meta['nodes'];missing=[k for k in nodes if k not in objs]
    leds=[o for o in obs if o.name in nodes and (o.name.startswith(('led_','sensor_led_','valve_led_')) or ('_led_' in o.name and o.name.startswith(('di1','di2','dq'))))]
    mats=[o.data.materials[0].name for o in leds if o.data.materials]
    ports=[k for k in nodes if k.startswith('port_')];contact={k:len([o for o in objs[k].children_recursive if o.name.startswith(k+'_contact_') and o.name.endswith('_0')]) for k in ports}
    screens={k:base.check_uv(objs.get(k)) for k in nodes if k in ['disp','name_plate']}
    qa=dict(reimport=True,triangles=tri,dimensions_mm=[abs(x) for x in vector_mm(hi-lo)],min_mm=vector_mm(lo),max_mm=vector_mm(hi),origin_bottom_center=abs(lo.z)<.00002 and abs(lo.x+hi.x)<.00005 and abs(lo.y+hi.y)<.00005,missing_nodes=missing,led_count=len(leds),led_materials_unique=len(mats)==len(leds)==len(set(mats)),port_contact_counts=contact,screen_uv=screens,no_lights_cameras_animations=all(o.type not in ['CAMERA','LIGHT'] and not o.animation_data for o in objs))
    if n=='pn-remote-io':
        qa['channel_leds']=sum(f'{pre}_led_{k}' in objs for pre in ['di1','di2','dq'] for k in range(16))
        qa['terminal_anchors']=sum(f'{pre}_t_{k}' in objs for pre in ['di1','di2','dq'] for k in range(16))
        qa['switch_chip_count']=sum(o.name=='switch_chip' for o in obs)
        qa['switch_between_ports_x']=min(objs[k].matrix_world.translation.x for k in ['port_p1','port_p2'])<objs['switch_chip'].matrix_world.translation.x<max(objs[k].matrix_world.translation.x for k in ['port_p1','port_p2'])
        qa['pcb_cutaway_parts']=requirements['cutaway_parts']
    if n=='pn-plc':
        qa['rail_length_mm']=round((bbox(objs['rail_web'])[1][0]-bbox(objs['rail_web'])[0][0])*1000,2)
        qa['flap_pivot_mm']=vector_mm(objs['flap'].matrix_world.translation)
        qa['flap_pivot_at_top']=abs(bbox(objs['flap_panel'])[1][2]-objs['flap'].matrix_world.translation.z)<.002
    if n=='pn-cable':
        qa['path_children']=len(objs['a_path'].children);qa['cores']=sum('core_'+k in objs for k in ['yellow','orange','white','blue']);qa['braid_strands']=sum(o.name.startswith('braid_') for o in obs);qa['plugs']=sum(k in objs for k in ['a_plug_tip_left','a_plug_tip_right'])
    if n=='pn-plug':
        qa['contact_count']=sum(o.name.startswith('pn_connector_gold_pin_') for o in obs);qa['four_colored_cores']=sum('pn_connector_wire_'+k in objs for k in ['yellow','orange','white','blue'])
    if n=='pn-drive':
        qa['capacitors']=sum(f'dc_bus_capacitor_{i}' in objs for i in range(4));qa['igbt_present']='igbt_module' in objs;qa['heatsink_present']='heat_sink' in objs;qa['power_terminal_anchors']=sum('a_power_'+k in objs for k in ['L1','L2','L3','U','V','W'])
    if n=='hardwired-bundle':
        qa['wire_count']=sum(o.name.startswith('wire_') and len(o.name)==7 for o in obs);qa['tray_length_mm']=round((bbox(objs['tray_bottom'])[1][0]-bbox(objs['tray_bottom'])[0][0])*1000,2)
    if n=='packing-line':
        arm=objs['cyl_rod'];plate=objs['push_plate'];pkt=objs['packet_carton'];body=objs['cyl_body']
        stroke=requirements['stroke_mm']/1000;sw=sweep(bbox(plate),stroke)
        blockers=[o for o in obs if o.name.startswith(('side_guide','guide_bracket','box_side','box_folded_flap','frame_rail','transfer_chute'))]
        collisions=[o.name for o in blockers if overlap(sw,bbox(o))]
        shaft=bbox(arm);bodybb=bbox(body);rod_after=[[shaft[0][0]+stroke,*shaft[0][1:]],[shaft[1][0]+stroke,*shaft[1][1:]]]
        # Rod spans its own +X axis; at full stroke shaft must still overlap end cap/body.
        box_sides=[bbox(o) for o in obs if o.name.startswith('box_side')]
        box_inner=[[min(x[0][0] for x in box_sides)+.004,min(x[0][1] for x in box_sides)+.004],[max(x[1][0] for x in box_sides)-.004,max(x[1][1] for x in box_sides)-.004]]
        pp=bbox(pkt);dx=requirements['packet_landing_x_mm']/1000
        landed=[[pp[0][0]+dx,pp[0][1]],[pp[1][0]+dx,pp[1][1]]]
        belt=objs['belt'];uv=belt.data.uv_layers.active
        qa.update(rod_axis_local='+X',stroke_mm=stroke*1000,plate_sweep_collision_nodes=collisions,rod_overlap_body_full_stroke_mm=round((min(rod_after[1][0],bodybb[1][0])-max(rod_after[0][0],bodybb[0][0]))*1000,2),packet_fits_guides=(pp[1][0]-pp[0][0])<.402,packet_landing_inside_box=all(landed[0][i]>box_inner[0][i] and landed[1][i]<box_inner[1][i] for i in [0,1]),belt_uv_range=[[min(l.uv[k] for l in uv.data),max(l.uv[k] for l in uv.data)] for k in [0,1]],belt_length_mm=round((bbox(belt)[1][1]-bbox(belt)[0][1])*1000,2),box_rim_below_belt=max(x[1][2] for x in box_sides)<bbox(belt)[1][2])
    qa['pass_common']=qa['origin_bottom_center'] and not missing and qa['led_materials_unique'] and qa['no_lights_cameras_animations'] and all(v==8 for v in contact.values()) and all(v['pass'] for v in screens.values())
    (R/(n+'-qa.json')).write_text(json.dumps(qa,indent=2));print('QA',n,json.dumps(qa),flush=True)
    if not qa['pass_common']:raise RuntimeError('Common geometry QA failed')
    scene()
    if n!='packing-line':floor(lo,hi)
    guides=meta['camera_guides']
    # packing-line proof framed to show machine, not all the surrounding wall area.
    render(n+'-proof',guides[0],pts,fit=n!='packing-line')
    if n=='pn-plc':rotate(objs['flap'],0,-110)
    if n=='pn-cable':
        guides[1]={'location':[.169,-.07,.044], 'target':[.169,0,.004], 'ortho_mm':132}
        guides[2]={'location':[.024,-.043,.037], 'target':[.024,0,.004], 'ortho_mm':78}
    if n=='packing-line':
        guides[1]={'location':[-.8,-.84,1.48], 'target':[0,-.115,.93], 'ortho_mm':950}
        guides[2]={'location':[1.2,-1.1,2.5], 'target':[.05,.0,.72], 'ortho_mm':1800}
    render(n+'-close',guides[1],pts)
    if n=='pn-remote-io':
        for k in requirements['cutaway_parts']:hidden(k)
    elif n=='pn-plc':
        # Flap already open; side/front reveal of CPU internals without losing port names.
        hidden('cpu_housing_right');hidden('cpu_housing_top');hidden('cpu_housing_front');hidden('flap')
    elif n=='pn-drive':
        for k in requirements['cutaway_parts']:hidden(k)
    elif n=='pn-plug':
        hidden('pn_connector_metal_shell')
    elif n=='hardwired-bundle':
        hidden('tray_side_front')
    elif n=='packing-line':
        move(objs['cyl_rod'],(requirements['stroke_mm']/1000,0,0))
        # Packet has crossed transfer chute; place onto interior box base.
        dz=bbox(objs['box_base'])[1][2]-bbox(objs['packet_carton'])[0][2]
        move(objs['packet'],(requirements['packet_landing_x_mm']/1000,0,dz))
        rotate(objs['door'],2,-110)
    bpy.context.view_layer.update()
    render(n+'-cutaway',guides[2],pts)
    if n=='packing-line':
        p=objs['a_rail'].matrix_world.translation
        g={'target':list(p),'location':list(p+V((-.48,-.74,.48))),'ortho_mm':510}
        render(n+'-enclosure',g,pts)
    if n=='pn-cable':
        p=objs['a_plug_tip_right'].matrix_world.translation
        g={'target':list(p+V((-.016,0,0))),'location':list(p+V((.04,-.05,.037))),'ortho_mm':65}
        render(n+'-connector',g,pts)
    if n=='pn-drive':
        p=objs['heat_sink'].matrix_world.translation
        g={'target':list(p+V((0,-.025,0))),'location':list(p+V((.24,.20,.18))),'ortho_mm':220}
        render(n+'-powerstage',g,pts)
if __name__=='__main__':
    for name in (sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else NAMES):main(name)
