"""Clean GLB reimport and request-specific checks/renders for revision 195."""
import bpy,sys,json,math
from pathlib import Path
from mathutils import Vector
V=Vector
sys.path.insert(0,str(Path(__file__).resolve().parent))
import ep32_review as r
ROOT=Path(__file__).resolve().parent/'ep32-195';r.ROOT=ROOT;r.PROOF=ROOT/'proof';OLD=Path(__file__).resolve().parent/'ep32-assets';r.PROOF.mkdir(exist_ok=True)
def boxminmax(o):
    pp=[o.matrix_world@V(v) for v in o.bound_box];return V([min(p[i] for p in pp) for i in range(3)]),V([max(p[i] for p in pp) for i in range(3)])
def main(name):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(ROOT/(name+'.glb')));obs,pts,lo,hi,tri=r.snapshot();m=json.loads((ROOT/(name+'-meta.json')).read_text());objects=bpy.context.scene.objects
    req=set(m['nodes']);missing=sorted(n for n in req if n not in objects);leds=[o for o in obs if o.name.startswith(('led_','lamp_','stack_r','stack_y','stack_g')) and not o.name.startswith('lamp_label_') and not o.name.startswith('stack_separator')];ledm=[o.data.materials[0].name for o in leds if len(o.data.materials)];uvs={n:r.check_uv(objects.get(n)) for n in req if n.startswith('scr_')}
    q={'reimport':True,'dimensions_mm':[abs(x) for x in r.gl(hi-lo)],'origin_bottom_centre':abs(lo.z)<.00001 and abs(lo.x+hi.x)<.0001 and abs(lo.y+hi.y)<.0001,'triangles':tri,'missing_nodes':missing,'led_count':len(leds),'led_materials_unique':len(set(ledm))==len(leds)==len(ledm),'screen_uv':uvs,'no_lights_cameras_animations':not any(o.type in ('CAMERA','LIGHT') or o.animation_data for o in objects)}
    if name in ('scada-room','rj45-cable-cutaway'):
        old=json.loads((OLD/(name+'-meta.json')).read_text());diff={}
        for k,prev in old['nodes'].items():
            now=m['nodes'].get(k)
            if now is None:diff[k]='missing'
            else:
                err=max(abs(a-b) for a,b in zip(prev['pivot_mm'],now['pivot_mm']))
                if err>.02:diff[k]=round(err,5)
        q['protected_anchor_deltas_over_0_02mm']=diff
    if name=='scada-room':
        q['desk_height_mm']=round((boxminmax(objects['control_desk_top'])[1].z-boxminmax(objects['room_floor'])[1].z)*1000,3)
        q['patch_ports']={f'patch_{k}':len([o for o in objects[f'patch_{k}'].children_recursive if o.name.startswith(f'patch_{k}_contact_')]) for k in range(1,13)}
        q['named_features']={n:n in objects for n in ['scr_wall','lamp_1','lamp_2','lamp_3','lamp_4','lamp_5','desk_phone','notepad','pen','coffee_mug','document_tray','desk_cable_grommet','desk_drop_cable_1','desk_drop_cable_2','desk_drop_cable_3','stack_r','stack_y','stack_g','pc_tower','cabinet_glass_door','a_din_rail','cabinet_mount_panel','cabinet_patch_cable_2','cabinet_patch_cable_6','cabinet_patch_cable_10','control_room_sign','fire_extinguisher']}
        q['support_check_mm']={n:round((boxminmax(objects[n])[0].z-boxminmax(objects['control_desk_top'])[1].z)*1000,3) for n in ['phone_base','notepad_cover','mug_base','stack_base']}
        q['floor_support_mm']={n:round((boxminmax(objects[n])[0].z-boxminmax(objects['room_floor'])[1].z)*1000,3) for n in ['pc_foot','extinguisher_foot','desk_leg','pedestal_plinth']}
        q['floor_joint_count']=len([o for o in obs if o.name.startswith('floor_joint_')]);q['door_angle_deg']=round(abs(math.degrees(objects['cabinet_glass_door'].rotation_euler.z)),2) if objects['cabinet_glass_door'].rotation_mode=='XYZ' else round(math.degrees(objects['cabinet_glass_door'].rotation_quaternion.angle),2)
    if name=='rj45-cable-cutaway':
        q['path_children']=len(objects['a_path'].children);q['cores']=len([o for o in obs if o.name.startswith('core_')]);q['plug_pin_count']=len([o for o in obs if o.name.startswith('rj45_plug_gold_pin_')]);q['foil_peeled_edge']='foil_peeled_edge' in objects
        dm=objects['drain_wire'];q['drain_wire_present']=bool(dm);q['drain_span_mm']=r.gl(boxminmax(dm)[1]-boxminmax(dm)[0]);fo=objects['foil_-500'].data.materials[0];bs=fo.node_tree.nodes.get('Principled BSDF');q['foil_metallic']=bs.inputs['Metallic'].default_value;q['foil_roughness']=bs.inputs['Roughness'].default_value;q['foil_normal_connected']=bs.inputs['Normal'].is_linked;q['foil_normal_image']=any(n.type=='TEX_IMAGE' and n.image for n in fo.node_tree.nodes)
    if name=='plc-eth':
        q['jack_contacts']=len([o for o in objects['port_eth'].children_recursive if o.name.startswith('port_eth_contact_')]);q['input_anchors']=sorted(n for n in req if n.startswith('t_X'));q['output_anchors']=sorted(n for n in req if n.startswith('t_Y'));q['rs485_anchors']=all(n in objects for n in ['t_dp','t_dm','t_sg']);q['io_anchor_alignment']={}
        for typ,tag,labels in [('di','X',m['requirements']['di_labels']),('do','Y',m['requirements']['do_labels'])]:
            for i,n in enumerate(labels):
                a=objects['t_'+n].matrix_world.translation;s=objects[f'term_{typ}_screw_{i}'].matrix_world.translation;q['io_anchor_alignment'][n]=round(max(abs(a.x-s.x),abs(a.z-s.z))*1000,4)
    (ROOT/(name+'-qa.json')).write_text(json.dumps(q,indent=2));print('QA',name,json.dumps(q),flush=True)
    r.setup_render();r.add_floor(lo,hi);g=m['camera_guides']
    r.render(name+'-proof',g[0]['location'],g[0]['target'],g[0]['ortho_mm']*.001,pts,fit=True)
    r.render(name+'-close',g[1]['location'],g[1]['target'],g[1]['ortho_mm']*.001,pts,macro=True)
    if name=='scada-room':
        p=objects['a_din_rail'].matrix_world.translation;r.render(name+'-cabinet',p+V((.42,-1.75,.48)),p+V((0,0,.07)),1.22,pts,macro=True)
        # Wider alternate low camera for detailed props; original desk-level close angle is preserved in manifest.
        t=V((.15,.66,1.10));r.render(name+'-desk-alt',V((1.80,-2.55,1.68)),t,3.55,pts,macro=True)
    if name=='rj45-cable-cutaway':
        p=objects['a_path'].matrix_world.translation
        r.render(name+'-layers',p+V((-.245,-.26,.14)),p+V((-.235,0,.004)),.177,pts,macro=True)
        r.render(name+'-drain',p+V((-.220,-.095,.050)),p+V((-.199,0,.003)),.045,pts,macro=True)
        r.render(name+'-pairs-reverse',p+V((.02,.100,.075)),p+V((.02,0,.003)),.072,pts,macro=True)
    if name=='plc-eth':
        p=objects['port_eth'].matrix_world.translation;r.render(name+'-port',p+V((.015,-.085,.030)),p,.033,pts,macro=True)
        r.render(name+'-rear',V((.114,.166,.143)),V((0,.02,.050)),.16,pts,fit=True)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['scada-room','rj45-cable-cutaway','plc-eth']
    for n in args:main(n)
