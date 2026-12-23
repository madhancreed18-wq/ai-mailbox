"""Re-import final glTFs, measure actual geometry and contact state, render 1080p proofs."""
import bpy,sys,math,json
from pathlib import Path
from mathutils import Vector as V
sys.path.insert(0,str(Path(__file__).resolve().parent))
import ep34_review as p
R=Path(__file__).resolve().parent/'ep35-assets';P=R/'proof';P.mkdir(exist_ok=True);p.P=P
NAMES=['pb-cable','pb-connector','pb-drive','pb-plc','pb-repeater','bottling-line']
def bbox(o):return p.bbox(o)
def hit(a,b,eps=.000025):return p.overlap(bbox(a),bbox(b),eps)
def measure(o,axis):
    a,b=bbox(o);return round((b[axis]-a[axis])*1000,3)
def cut(names):
    for n in names:p.hidden(n)
def guide(target,offset,mm):return dict(target=list(target),location=list(V(target)+V(offset)),ortho_mm=mm)
def fit_guide(g,points,margin=1.14):
    loc,target=V(g['location']),V(g['target']);q=(target-loc).to_track_quat('-Z','Y');inv=q.inverted()
    coords=[inv@(v-loc) for v in points];xs=[v.x for v in coords];ys=[v.y for v in coords];dx=(min(xs)+max(xs))/2;dy=(min(ys)+max(ys))/2
    d=q@V((dx,dy,0));return dict(location=list(loc+d),target=list(target+d),ortho_mm=max(max(xs)-min(xs),(max(ys)-min(ys))*1920/1080)*1000*margin)
def set_termination(o,on):
    sign=1 if on else -1
    p.move(o['term_switch'],(.009*sign,0,0));p.move(o['sw_contact_out'],(0,-.0015*sign,.0045*sign));p.move(o['sw_contact_term'],(-.0045*sign,.00325*sign,0));bpy.context.view_layer.update()
def main(n):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(R/(n+'.glb')))
    obs,pts,lo,hi,tri=p.base.snapshot();meta=json.loads((R/(n+'-meta.json')).read_text());o=bpy.context.scene.objects;needs=meta['requirements'];nodes=meta['nodes'];missing=[k for k in nodes if k not in o]
    ports=[k for k in nodes if k.startswith('port_') and o.get(k) and o[k].type=='EMPTY'];contacts={}
    for k in ports:contacts[k]=sum(c.name.startswith(k+'_socket_') or c.name.startswith(k+'_contact_') and c.name.endswith('_0') for c in o[k].children_recursive)
    leds=[k for k in nodes if k.startswith('led_') and o.get(k) and o[k].type=='MESH'];mats=[o[k].data.materials[0].name for k in leds]
    screens={k:p.base.check_uv(o.get(k)) for k in nodes if k in ['disp','name_plate']}
    qa=dict(reimport=True,triangles=tri,dimensions_mm=[abs(x) for x in p.vector_mm(hi-lo)],min_mm=p.vector_mm(lo),max_mm=p.vector_mm(hi),origin_bottom_center=abs(lo.z)<.00002 and abs(lo.x+hi.x)<.00005 and abs(lo.y+hi.y)<.00005,missing_nodes=missing,led_count=len(leds),led_materials_unique=len(mats)==len(set(mats)),port_contact_counts=contacts,screen_uv=screens,no_lights_cameras_animations=all(x.type not in ['CAMERA','LIGHT'] and not x.animation_data for x in o))
    qa['common_pass']=qa['origin_bottom_center'] and not missing and qa['led_materials_unique'] and qa['no_lights_cameras_animations'] and all(v['pass'] for v in screens.values())
    if n=='pb-cable':
        color=list(o['jacket_left'].data.materials[0].node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value[:3]);qa.update(path_children=len(o['a_path'].children),jacket_od_mm=measure(o['jacket_left'],2),purple_linear_rgb=color,cores_present=['core_A_green' in o,'core_B_red' in o],braid_strands=sum(x.name.startswith('braid_') and x.name not in ['braid_hidden_left','braid_hidden_right'] for x in obs))
        qa['specific_pass']=qa['path_children']>=100 and abs(qa['jacket_od_mm']-8)<.05 and color[0]>.18 and color[2]>color[0] and color[1]<.1 and all(qa['cores_present']) and qa['braid_strands']==48
    elif n=='pb-connector':
        def state():
            return {'out_A':all(hit(o['out_bridge_A'],o['pad_A'+s]) for s in ['-1','1']),'out_B':all(hit(o['out_bridge_B'],o['pad_B'+s]) for s in ['-1','1']),'term_A':all(hit(o['term_bridge_A'],o['term_'+s+'_pad_A']) for s in ['top','bottom']),'term_B':all(hit(o['term_bridge_B'],o['term_'+s+'_pad_B']) for s in ['top','bottom'])}
        off=state();set_termination(o,True);on=state();set_termination(o,False)
        qa.update(pin_count=sum(x.name.startswith('a_plug_tip_pin_') for x in obs),terminals=sum(k in o for k in ['a_A1','a_B1','a_A2','a_B2']),resistors=sum(k in o for k in ['r_390_top','r_220','r_390_bot']),off_state=off,on_state=on,switch_travel_mm=9,labels_present=all(k in o for k in ['entry_label_IN','entry_label_OUT','switch_ON','switch_OFF']),angle_deg=needs['outlet_angle_degrees'])
        qa['specific_pass']=qa['pin_count']==9 and qa['terminals']==4 and qa['resistors']==3 and qa['labels_present'] and off==dict(out_A=True,out_B=True,term_A=False,term_B=False) and on==dict(out_A=False,out_B=False,term_A=True,term_B=True)
    elif n=='pb-drive':
        counts={k:sum(f'{k}_number_{digit}' in o for digit in range(10)) for k in ['rot_x10','rot_x1']};directions={k:o[k+'_number_1'].matrix_world.translation.x>o[k].matrix_world.translation.x>o[k+'_number_9'].matrix_world.translation.x for k in counts};qa.update(rotary_numbers=counts,rotary_pointers=[k+'_pointer' in o for k in counts],rotary_clockwise_digits=directions,bf_red=o['led_bf'].data.materials[0].diffuse_color[0]>o['led_bf'].data.materials[0].diffuse_color[1])
        qa['specific_pass']=contacts.get('port_dp')==9 and all(v==10 for v in counts.values()) and all(qa['rotary_pointers']) and all(directions.values()) and qa['bf_red'] and qa['led_count']==3
    elif n=='pb-plc':
        qa.update(dp_label='dp_port_print' in o,flap_pivot_at_top=abs(bbox(o['flap_panel'])[1][2]-o['flap'].matrix_world.translation.z)<.002,dp_sockets=contacts.get('port_dp'),pn_contacts={k:v for k,v in contacts.items() if k!='port_dp'})
        qa['specific_pass']=qa['dp_label'] and qa['flap_pivot_at_top'] and qa['dp_sockets']==9 and len(qa['pn_contacts'])==3 and all(v==8 for v in qa['pn_contacts'].values()) and qa['led_count']>=3
    elif n=='pb-repeater':qa['specific_pass']=contacts=={'port_seg1':9,'port_seg2':9} and qa['led_count']==4
    elif n=='bottling-line':
        drives=[o.get(f'drive_{i}') for i in range(1,6)];anchors=[o.get(f'a_drive_{i}_port') for i in range(1,6)];bottles=[o.get(f'bottle_{i}') for i in range(20)]
        actual=[];diff=[];sizes=[];led_materials=[];display_materials=[]
        for i,r in enumerate(drives):
            if not r:continue
            port=next((c for c in r.children_recursive if c.type=='EMPTY' and c.name.startswith('port_dp')),None)
            if port and anchors[i]:diff.append(round((port.matrix_world.translation-anchors[i].matrix_world.translation).length*1000,5))
            actual.append(sum(c.type=='MESH' for c in r.children_recursive));sizes.append(len(r.children_recursive))
            for c in r.children_recursive:
                if c.type=='MESH' and c.name.split('.')[0] in ['led_bf','led_sf','led_run']:led_materials.append(c.data.materials[0].name)
                if c.type=='MESH' and c.name.split('.')[0] in ['disp','name_plate']:display_materials.append(c.data.materials[0].name)
        pos=[r.matrix_world.translation.x for r in drives];slot=o['a_slot_new'].matrix_world.translation.x
        base_height=bbox(o['chain_slat'])[1][2];gaps=[round((bbox(b)[0][2]-base_height)*1000,2) for b in bottles if b]
        qa.update(bottles=sum(b is not None and b.type=='MESH' for b in bottles),drive_count=sum(d is not None for d in drives),drive_mesh_counts=actual,drive_descendant_counts=sizes,drive_port_anchor_offsets_mm=diff,slot_between_3_and_4=pos[2]<slot<pos[3],plc_left=o['a_plc'].matrix_world.translation.x<pos[0],bottle_belt_gaps_mm=gaps,conveyor_length_mm=measure(o['conveyor_side_-1'],0),independent_drive_led_materials=len(led_materials)==15 and len(set(led_materials))==15,drive_display_material_count=len(set(display_materials)))
        qa['specific_pass']=qa['bottles']==20 and qa['drive_count']==5 and len(set(actual))==1 and len(diff)==5 and max(diff)<.05 and qa['slot_between_3_and_4'] and qa['plc_left'] and max(abs(x) for x in gaps)<2 and abs(qa['conveyor_length_mm']-6000)<.1 and tri<=400000 and qa['independent_drive_led_materials'] and qa['drive_display_material_count']>=5
    qa['pass']=qa['common_pass'] and qa['specific_pass'];(R/(n+'-qa.json')).write_text(json.dumps(qa,indent=2));print('QA',n,json.dumps(qa),flush=True)
    if not qa['pass']:raise RuntimeError('Failed '+n+' geometry QA')
    p.scene();s=bpy.context.scene;s.render.resolution_x=1920;s.render.resolution_y=1080
    # Set sufficiently high samples and neutral studio background. No proof cameras in GLB.
    if n!='bottling-line':p.floor(lo,hi)
    gs=meta['camera_guides'];p.render(n+'-proof',fit_guide(gs[0],pts),pts,fit=False)
    if n=='pb-cable':
        p.render(n+'-close',gs[1],pts);p.render(n+'-cutaway',gs[2],pts)
    elif n=='pb-connector':
        center=(lo+hi)/2;p.render(n+'-close',fit_guide(guide(center,(0,-.17,.008),140),pts,1.09),pts);p.render(n+'-pins',gs[4],pts)
        p.render(n+'-outlets',fit_guide(guide(center,(.115,-.088,.009),140),pts,1.1),pts)
        cut(['lid']);t=o['termination_pcb'].matrix_world.translation+V((0,-.003,0));g=fit_guide(guide(center,(.018,-.15,.009),150),pts,1.09)
        detail=guide(t,(.012,-.135,.007),98)
        p.render(n+'-cutaway-OFF',g,pts);p.render(n+'-switch-detail-OFF',detail,pts)
        set_termination(o,True);p.render(n+'-cutaway-ON',g,pts);p.render(n+'-switch-detail-ON',detail,pts)
    elif n=='pb-drive':
        p.render(n+'-close',gs[1],pts);cut(needs['cutaway_parts']);p.render(n+'-cutaway',fit_guide(gs[2],pts),pts)
    elif n=='pb-plc':
        p.rotate(o['flap'],0,-110);bpy.context.view_layer.update();p.render(n+'-close',gs[1],pts);cut(['cpu_housing_right','cpu_housing_top','cpu_housing_front','flap']);p.render(n+'-cutaway',fit_guide(gs[2],pts),pts)
    elif n=='pb-repeater':
        p.render(n+'-close',gs[1],pts);cut(needs['cutaway_parts']);p.render(n+'-cutaway',fit_guide(gs[2],pts),pts)
    elif n=='bottling-line':
        target=o['drive_panel'].matrix_world.translation;g=guide(target,(0,-.90,.23),2600);p.render(n+'-panel',g,pts,lighting_extent=2.6);p.render(n+'-machines',gs[2],pts)
if __name__=='__main__':
    for n in (sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else NAMES):main(n)
