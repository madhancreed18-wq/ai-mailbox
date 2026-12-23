"""EP32 industrial 3D assets. All construction dimensions are mm; native Blender Z-up,
front -Y. glTF converts to metres, +Y up and +Z front. Procedural original geometry.
Run: blender -b --python ep32_build.py -- [asset name(s)]
"""
import bpy, math, json, sys, os
from pathlib import Path
from mathutils import Vector
from math import pi, tau, sin, cos
V=Vector
ROOT=Path(__file__).resolve().parent/'ep32-assets';ROOT.mkdir(exist_ok=True)
SRC=ROOT/'source';SRC.mkdir(exist_ok=True);PROOF=ROOT/'proof';PROOF.mkdir(exist_ok=True)
M={}; R=None; REQ=[]; SPECS={}
def mm(v):return V(v)*.001
def gl(v):return [round(v.x*1000,5),round(v.z*1000,5),round(-v.y*1000,5)]
def wpos(o):
    p=V(o.location)
    while o.parent:o=o.parent;p+=o.location
    return p
def place(o,p,parent=None):
    o.parent=parent or R;o.location=mm(p)-(wpos(o.parent) if o.parent else V((0,0,0)));return o
def material(n,c,metal=0,rough=.43,em=0,alpha=1,trans=0,unique=False):
    if n in M and not unique:return M[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;m.diffuse_color=(*c,alpha);b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(*c,alpha);b.inputs['Metallic'].default_value=metal;b.inputs['Roughness'].default_value=rough;b.inputs['Alpha'].default_value=alpha
    b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em
    if trans:b.inputs['Transmission Weight'].default_value=trans
    if alpha<1:
        try:m.surface_render_method='DITHERED'
        except:pass
    M[n]=m;return m
def addmat(o,m):
    if m:o.data.materials.append(m)
    return o
def mesh(n,verts,faces,m,parent=None,loc=(0,0,0),uv=None,smooth=False):
    me=bpy.data.meshes.new(n);me.from_pydata([mm(v) for v in verts],[],faces);me.update();o=bpy.data.objects.new(n,me);bpy.context.scene.collection.objects.link(o);place(o,loc,parent);addmat(o,m)
    if smooth:
        for p in me.polygons:p.use_smooth=True
    if uv:
        layer=me.uv_layers.new(name='UVMap')
        for l in me.loops:layer.data[l.index].uv=uv[l.vertex_index]
    return o
def empty(n,p=(0,0,0),parent=None,required=False):
    o=bpy.data.objects.new(n,None);bpy.context.scene.collection.objects.link(o);place(o,p,parent);o.empty_display_size=.002
    if required:REQ.append(n)
    return o
def box(n,p,d,m,bevel=0,parent=None,rot=None):
    a,b,c=[x/2 for x in d];v=[(-a,-b,-c),(a,-b,-c),(a,b,-c),(-a,b,-c),(-a,-b,c),(a,-b,c),(a,b,c),(-a,b,c)]
    o=mesh(n,v,[(0,3,2,1),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],m,parent,p)
    if rot:o.rotation_euler=rot
    if bevel:
        mod=o.modifiers.new('Edge fillets','BEVEL');mod.width=min(bevel,min(d)*.24)*.001;mod.segments=2
        o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
    return o
def cyl(n,p,r,h,m,parent=None,axis=(0,0,1),sides=16):
    v=[(r*cos(tau*k/sides),r*sin(tau*k/sides),z) for z in [-h/2,h/2] for k in range(sides)]
    f=[tuple(reversed(range(sides))),tuple(range(sides,sides*2))]+[(k,(k+1)%sides,(k+1)%sides+sides,k+sides) for k in range(sides)]
    o=mesh(n,v,f,m,parent,p);o.rotation_mode='QUATERNION';o.rotation_quaternion=V(axis).to_track_quat('Z','Y')
    for f in list(o.data.polygons)[2:]:f.use_smooth=True
    return o
def rod(n,a,b,r,m,parent=None,sides=12):
    aa,bb=V(a),V(b);return cyl(n,(aa+bb)/2,r,(bb-aa).length,m,parent,bb-aa,sides)
def tube(n,pts,r,m,parent=None,sides=8,stripe=None):
    v=[];f=[];pts=list(map(V,pts))
    for i,p in enumerate(pts):
        t=(pts[min(i+1,len(pts)-1)]-pts[max(0,i-1)]).normalized();ref=V((0,0,1)) if abs(t.z)<.92 else V((0,1,0));u=t.cross(ref).normalized();w=t.cross(u).normalized()
        for k in range(sides):ang=tau*k/sides;v.append(p+r*(cos(ang)*u+sin(ang)*w))
    for i in range(len(pts)-1):
        for k in range(sides):f.append((i*sides+k,i*sides+(k+1)%sides,(i+1)*sides+(k+1)%sides,(i+1)*sides+k))
    f.extend([tuple(reversed(range(sides))),tuple(range((len(pts)-1)*sides,len(pts)*sides))]);o=mesh(n,v,f,m,parent,smooth=True)
    if stripe:
        o.data.materials.append(stripe)
        for i,p in enumerate(o.data.polygons[:-2]):p.material_index=1 if i%sides==0 else 0
    return o
def sleeve(n,a,b,cy,cz,ro,ri,m,parent=None,segments=48):
    ring=[(x,r) for x,r in [(a,ro),(b,ro),(a,ri),(b,ri)]];v=[(x,cy+r*cos(tau*j/segments),cz+r*sin(tau*j/segments)) for x,r in ring for j in range(segments)];f=[];N=segments
    for i in range(N):j=(i+1)%N;f.extend([(i,j,N+j,N+i),(2*N+i,3*N+i,3*N+j,2*N+j),(i,2*N+i,2*N+j,j),(N+i,N+j,3*N+j,3*N+i)])
    return mesh(n,v,f,m,parent,smooth=True)
def txt(n,s,p,size,m,parent=None,back=False,rot=None):
    data=bpy.data.curves.new(n,'FONT');data.body=s;data.size=size*.001;data.align_x='CENTER';data.align_y='CENTER';data.resolution_u=3;obj=bpy.data.objects.new(n,data);bpy.context.scene.collection.objects.link(obj);place(obj,p,parent);obj.rotation_euler=rot or (pi/2,0,pi if back else 0);addmat(obj,m)
    bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=obj;obj.select_set(True);bpy.ops.object.convert(target='MESH');return bpy.context.object
def plane(n,p,w,h,m,parent=None):
    REQ.append(n);return mesh(n,[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],m,parent,p,[(0,0),(1,0),(1,1),(0,1)])
def common(name):
    global R,M,REQ,SPECS,BLACK,CASE,SILVER,GOLD,WHITE,DARK,SCREEN,GREEN,ORANGE,TEAL,GLASS,RAIL,PCB,STEEL
    bpy.ops.wm.read_factory_settings(use_empty=True);M={};REQ=[];SPECS={};R=None;R=empty(name,(0,0,0));s=bpy.context.scene;s.unit_settings.system='METRIC';s.unit_settings.scale_length=1
    BLACK=material('moulded graphite polymer',(.025,.032,.038),0,.47);CASE=material('anodized gray housing',(.22,.26,.29),.35,.38);DARK=material('recess interior',(.008,.012,.015),0,.65);SILVER=material('nickel plated jack shell',(.53,.59,.62),.84,.26);STEEL=material('zinc plated steel',(.45,.50,.54),.83,.33);GOLD=material('gold plated copper contacts',(.86,.52,.09),.78,.24);WHITE=material('silkscreen off white',(.84,.87,.9),0,.48);SCREEN=material('blank dark glass',(.012,.028,.037),.11,.24);GREEN=material('terminal green PBT',(.045,.28,.10),0,.43);ORANGE=material('orange accent',(.77,.16,.035),.05,.36);TEAL=material('industrial green jacket',(.025,.36,.22),0,.44);GLASS=material('clear connector shell',(.74,.87,.93),0,.12,alpha=.32,trans=.3);RAIL=material('DIN rail galvanized',(.51,.56,.60),.88,.35);PCB=material('PCB solder mask',(.025,.18,.09),0,.5)
def screw(n,p,r,parent=None,axis=(0,-1,0)):
    screw=cyl(n,p,r,.65,STEEL,parent,axis,16);x,y,z=p
    if abs(axis[2])>.5:box(n+'_slot',(x,y,z+.35),(r*1.55,.28,.09),DARK,0,parent)
    else:box(n+'_slot',(x,y+axis[1]*.35,z),(r*1.55,.1,.27),DARK,0,parent)
    return screw
def led(n,p,color,parent=None,size=(2.6,.85,1.6)):
    REQ.append(n);m=material(n+'_unique_material',color,.02,.24,.23,unique=True);return box(n,p,size,m,.2,parent)
def jack(n,x,y,z,parent=None,sign=-1):
    """Position p is the mating face; sign gives outward y. Interior is recessed."""
    a=empty(n,(x,y,z),parent,True);w,h,d=13.8,13.0,9.4
    # Nickel-plated shell with a real open centre; back, walls and latch keyway are spatial geometry.
    def at(dx,dep,dz):return(x+dx,y-sign*dep,z+dz)
    for name,dx,dz,sx,sz in [('left',-w/2+.45,0,.9,h),('right',w/2-.45,0,.9,h),('top',0,h/2-.45,w,.9),('bottom_left',-4.85,-h/2+.45,4.1,.9),('bottom_right',4.85,-h/2+.45,4.1,.9)]:
        box(n+'_rim_'+name,at(dx,.38,dz),(sx,.76,sz),SILVER,.12,a);box(n+'_inside_'+name,at(dx,5,dz),(sx,9.2,sz),DARK,.09,a)
    box(n+'_back',at(0,d,0),(w-1.4,.9,h-1.4),DARK,.05,a)
    # latch relief is open between two lower inner shoulders
    for dx in [-4.7,4.7]:box(n+'_latch_ledge',at(dx,2.6,-5.4),(3.8,3.8,.8),BLACK,.18,a)
    for k in range(8):
        dx=(k-3.5)*1.04;points=[at(dx,.8,3.8),at(dx,2.4,3.4),at(dx,4.8,2.75),at(dx,7.8,3.5)]
        # Single connected stamped spring contact, with solid rectangular cross-section.
        vv=[(px+sx,py,pz+sz) for px,py,pz in points for sx,sz in [(-.275,-.12),(.275,-.12),(.275,.12),(-.275,.12)]]
        ff=[(3,2,1,0)]+[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(3) for j in range(4)]+[(12,13,14,15)]
        mesh(f'{n}_contact_{k+1}_0',vv,ff,GOLD,a)
    return a
def plate(n,xlim,zlim,y,holes,thick=1.6,parent=None,sign=-1,mat=None):
    """Single perforated panel: no black painted fake holes. Rectangular apertures with thickness."""
    mat=mat or BLACK;xs=sorted(set([*xlim,*[v for h in holes for v in h[:2]]]));zs=sorted(set([*zlim,*[v for h in holes for v in h[2:]]]))
    vs=[];fs=[]
    def face(points):i=len(vs);vs.extend(points);fs.append(tuple(range(i,i+len(points))))
    back=y-sign*thick
    for a,b in zip(xs,xs[1:]):
        for c,d in zip(zs,zs[1:]):
            if any(a>=h[0]-1e-6 and b<=h[1]+1e-6 and c>=h[2]-1e-6 and d<=h[3]+1e-6 for h in holes):continue
            face([(a,y,c),(b,y,c),(b,y,d),(a,y,d)] if sign==-1 else [(a,y,d),(b,y,d),(b,y,c),(a,y,c)])
            face([(a,back,d),(b,back,d),(b,back,c),(a,back,c)] if sign==-1 else [(a,back,c),(b,back,c),(b,back,d),(a,back,d)])
    for a,b,c,d in [(*xlim,*zlim),*holes]:
        for p,q in [((a,c),(b,c)),((b,c),(b,d)),((b,d),(a,d)),((a,d),(a,c))]:face([(p[0],y,p[1]),(q[0],y,q[1]),(q[0],back,q[1]),(p[0],back,p[1])])
    return mesh(n,vs,fs,mat,parent)
def din(w,h,depth,front,body_h=None):
    """Rear clip has horizontal steel lip and release tab; front space reserved for real recesses."""
    H=body_h or h;rear=front+depth-6
    box('housing_back',(0,(front+12+rear)/2,H/2),(w,rear-(front+12),H),CASE,1.3)
    box('front_side_left',(-w/2+1.15,front+6.5,H/2),(2.3,13,H),CASE,.5);box('front_side_right',(w/2-1.15,front+6.5,H/2),(2.3,13,H),CASE,.5)
    box('front_top',(0,front+6.5,H-1),(w-4,13,2),CASE,.45);box('front_bottom',(0,front+6.5,1),(w-4,13,2),CASE,.45)
    clip=empty('din_clip',(0,rear+3,H/2),required=True)
    box('rail_latch_back',(0,rear+2,H/2),(min(w-4,32),4,39),BLACK,.7,clip)
    box('rail_hook_upper',(0,rear+4,H/2+16),(min(w-4,32),4,5),RAIL,.5,clip);box('rail_hook_lower',(0,rear+4,H/2-16),(min(w-4,32),4,5),RAIL,.5,clip)
    box('release_tab',(0,rear+4,H/2-24),(min(w-8,18),3.8,10),ORANGE,.5,clip)
    # shallow embossed ventilation ribs on side, actual structural seams
    for k in range(8):
        zz=H*.32+k*4
        if zz<H-8:
            for side in [-1,1]:box('side_vent_%s_%d'%(side,k),(side*(w/2+.05),front+depth*.60,zz),(.25,14,1.15),BLACK,.08)
    return rear
def term(n,x,y,z,pins,names,parent=None,sign=-1,pitch=5.08,top=False):
    a=empty(n,(x,y,z),parent,True);width=pitch*pins+1.5
    if not top:
        # Green terminal shell with open circular screw wells on face and wire entries underneath.
        box(n+'_body',(x,y-sign*3.8,z),(width,7.0,9),GREEN,.55,a)
        for k,(label,anchorname) in enumerate(names):
            xx=x+(k-(pins-1)/2)*pitch
            cyl(n+'_well_'+str(k),(xx,y-sign*.24,z+.65),1.85,.45,DARK,a,(0,sign,0),20)
            screw(n+'_screw_'+str(k),(xx,y-sign*.04,z+.65),1.30,a,(0,sign,0))
            cyl(n+'_wire_entry_'+str(k),(xx,y-sign*2,z-4.65),1.37,.45,DARK,a,(0,0,1),16)
            if k<pins-1:box(n+'_separator_'+str(k),(xx+pitch/2,y-sign*.35,z),(.28,.7,8),BLACK,.02,a)
            if anchorname:empty(anchorname,(xx,y+sign*.32,z+.65),a,True)
            txt(n+'_label_'+str(k),label,(xx,y+sign*.62,z-3.05),1.7,WHITE,a,back=(sign==1))
    else:
        box(n+'_body',(x,y,z+3.6),(width,9,7.2),GREEN,.55,a)
        for k,(label,anchorname) in enumerate(names):
            xx=x+(k-(pins-1)/2)*pitch;cyl(n+'_well_'+str(k),(xx,y,z+7.24),1.65,.42,DARK,a,(0,0,1));screw(n+'_screw_'+str(k),(xx,y,z+7.48),1.2,a,(0,0,1));txt(n+'_label_'+str(k),label,(xx,y-4.58,z+3.2),1.6,WHITE,a)
            if anchorname:empty(anchorname,(xx,y,z+7.8),a,True)
    return a
def aperture(x,z,w=14.2,h=13.4):return(x-w/2,x+w/2,z-h/2,z+h/2)
def build_switch():
    common('eth-switch');w,H,d=45,132,110;y=-d/2;din(w,H,d,y);ports=[(x,z) for z in [101,78,55,32] for x in [-10.5,10.5]];plate('perforated_front',(-w/2+1,w/2-1),(1,H-1),y,[aperture(x,z) for x,z in ports])
    for k,(x,z) in enumerate(ports,1):
        jack(f'port_{k}',x,y-.15,z);led(f'led_link_{k}',(x-4.7,y-.55,z+8.2),(.035,.65,.15));led(f'led_act_{k}',(x+4.7,y-.55,z+8.2),(.95,.42,.028));txt(f'port_number_{k}',str(k),(x,y-.63,z+8.4),2.25,WHITE)
    txt('device_name','ETHERNET SWITCH',(0,y-.65,122),3.1,WHITE);txt('model','8 PORT  /  INDUSTRIAL',(0,y-.65,116.6),2.1,WHITE)
    for k,x in enumerate([-8,8],1):led(f'led_pwr{k}',(x,y-.65,13),(.035,.65,.15));txt('power_label'+str(k),'PWR'+str(k),(x,y-.66,17),2.1,WHITE)
    term('pwr_terminal',0,-31,H,4,[('P1+',None),('P1-',None),('P2+',None),('P2-',None)],top=True)
    SPECS.update(port_count=8,contact_count_per_port=8,led_count=18,dimensions_requested_mm=[45,140,110]);return [(70,-200,185),(0,-8,72),157],[(20,-130,110),(0,y,67),93]
def build_gateway():
    common('modbus-gateway');w,H,d=25,100,90;y=-d/2;din(w,H,d,y);plate('perforated_front',(-w/2+1,w/2-1),(1,H-1),y,[aperture(0,74)])
    jack('port_eth',0,y-.15,74);led('led_link',(-4.8,y-.55,83),(.035,.65,.15));led('led_act',(4.8,y-.55,83),(.95,.42,.028));txt('eth_label','ETH',(0,y-.65,86.7),2.4,WHITE)
    txt('gateway_line1','Modbus TCP',(0,y-.65,94.5),2.8,WHITE);txt('gateway_line2','RTU Gateway',(0,y-.65,90.4),2.65,WHITE)
    for n,x,z,c in [('pwr',-7,59,(.03,.65,.15)),('tx',7,59,(.95,.42,.028)),('rx',-7,50,(.035,.65,.15)),('err',7,50,(.86,.035,.025))]:
        led('led_'+n,(x,y-.55,z),c);txt('label_'+n,n.upper(),(x,y-.65,z+3.3),1.9,WHITE)
    box('separator_band',(0,y-.1,43),(21,.7,1),ORANGE,.12);txt('rs485_label','RS-485',(0,y-.65,38.8),2.9,WHITE)
    term('term_485',0,y-.8,29,3,[('D+','pin_dp'),('D-','pin_dm'),('SG','pin_sg')]);txt('power_label','24 VDC',(0,y-.7,17.7),2.4,WHITE);term('term_24v',0,y-.8,9,2,[('+',None),('-',None)])
    SPECS.update(port_count=1,contact_count_per_port=8,led_count=6,dimensions_requested_mm=[25,100,90]);return [(40,-148,128),(0,-8,50),117],[(12,-108,72),(0,y,52),106]
def build_meter():
    common('eth-meter');w,H,d=96,96,80;y=-40;rear=40
    box('meter_body',(0,-3,48),(90,68,90),CASE,1.1);box('front_bezel',(0,y+3.5,48),(96,7,96),BLACK,1.8)
    # The LCD is an independent blank, planar node at the face; molded surround sits below it.
    box('lcd_recess_surround',(0,y-.45,58),(75,1.1,55),CASE,1.5);plane('lcd',(0,y-1.08,58),70,50,SCREEN)
    txt('model_name','Energy Meter EM-TCP',(0,y-1.15,89),3.3,WHITE)
    for k,x in enumerate([-27,-9,9,27]):
        box('key_'+str(k+1),(x,y-1.05,17),(12,2.0,7.0),material('button gray',(.27,.32,.35),0,.43),.95);txt('key_label_'+str(k+1),['ESC','<','>','OK'][k],(x,y-2.14,17),2.3,WHITE)
    # rear connector bay is actually perforated; body is recessed behind rear face.
    plate('rear_connector_panel',(-44,44),(4,92),rear,[aperture(-28,73)],sign=1,mat=BLACK)
    # Back support edges act as enclosure walls; keep connector space between old body and rear plate.
    for x in [-43,43]:box('rear_side_'+str(x),(x,36,48),(2,8,88),CASE,.4)
    for z in [5,91]:box('rear_edge_'+str(z),(0,36,z),(85,8,2),CASE,.4)
    jack('port_eth',-28,rear+.15,73,sign=1);led('led_link',(-32.5,rear+.58,82),(.035,.65,.15),size=(2.6,.85,1.6));led('led_act',(-23.5,rear+.58,82),(.95,.42,.028));txt('rear_eth_label','ETHERNET',(-28,rear+.7,86),2.6,WHITE,back=True)
    term('voltage_term',12,rear+.7,72,4,[('L1',None),('L2',None),('L3',None),('N',None)],sign=1,pitch=6.6);txt('voltage_title','VOLTAGE',(12,rear+.8,82.5),2.8,WHITE,back=True)
    term('current_term',0,rear+.7,40,6,[('I1+',None),('I1-',None),('I2+',None),('I2-',None),('I3+',None),('I3-',None)],sign=1,pitch=7.4);txt('ct_term_title','CURRENT INPUT',(0,rear+.8,50),2.7,WHITE,back=True)
    term('power_term',23,rear+.7,17,2,[('L',None),('N',None)],sign=1,pitch=7);txt('aux_power_title','AUX',(23,rear+.8,25),2.5,WHITE,back=True)
    for x in [-40,40]:box('mounting_clip_'+str(x),(x,18,48),(3.8,25,17),STEEL,.45)
    SPECS.update(lcd_mm=[70,50],bezel_mm=[96,96],rear_port=True,buttons=4);return [(140,-170,154),(0,0,48),145],[(-125,185,140),(0,rear,49),120]
def build_firewall():
    common('firewall');w,H,d=50,140,110;y=-55;din(w,H,d,y);ports=[(-10,85),(10,85)];plate('perforated_front',(-w/2+1,w/2-1),(1,H-1),y,[aperture(x,z) for x,z in ports])
    box('orange_accent',(-21.4,y-.8,H/2),(4.1,1.4,H-5),ORANGE,.45);txt('model_name','FIREWALL',(2,y-.8,124),4.1,WHITE);txt('model_desc','INDUSTRIAL ROUTER',(2,y-.8,116),2.35,WHITE)
    for name,(x,z) in zip(['wan','lan'],ports):
        jack('port_'+name,x,y-.15,z);led('led_link_'+name,(x-4.8,y-.55,z+8.2),(.035,.65,.15));led('led_act_'+name,(x+4.8,y-.55,z+8.2),(.95,.42,.028));txt('port_label_'+name,name.upper(),(x,y-.7,z-9.5),3.1,WHITE)
    for n,x,c in [('pwr',-7,(.035,.65,.15)),('fw',10,(.95,.42,.028))]:led('led_'+n,(x,y-.55,54),c);txt('label_'+n,n.upper(),(x,y-.65,58.1),2.5,WHITE)
    term('pwr_terminal',3,y-.8,16,2,[('+',None),('-',None)]);txt('power_label','24 VDC',(3,y-.65,25),2.65,WHITE)
    SPECS.update(port_count=2,contact_count_per_port=8,led_count=6,dimensions_requested_mm=[50,140,110]);return [(80,-200,188),(0,-7,74),167],[(18,-132,112),(0,y,79),99]

def make_plug(center=(0,0,5),parent=None,n='rj45_plug'):
    # center is insertion-tip elevation; linear connector points toward -Y, cable entry +Y.
    x,y,z=center;g=empty(n,center,parent,True)
    def p(dx,dy,dz):return(x+dx,y+dy,z+dz)
    # Clear shell: real floor, side walls and top with the exposed contact nose, not opaque solid block.
    box(n+'_floor',p(0,0,-4.2),(11.65,22.2,1.3),GLASS,.35,g)
    for side in [-1,1]:box(n+'_clear_side_'+str(side),p(side*5.4,0,0),(1.0,22.2,7.6),GLASS,.32,g)
    box(n+'_clear_back',p(0,8.8,.0),(10.7,4.3,7.6),GLASS,.55,g);box(n+'_clear_top',p(0,3,3.7),(11.6,16,1.1),GLASS,.35,g)
    box(n+'_nose',p(0,-10.55,-1.1),(11.6,1.3,5.9),GLASS,.3,g)
    # T568B sequence as seen across contact nose; individual gold plated blades exposed on top.
    colors=[('white_orange',(.92,.90,.80)),('orange',(.90,.26,.042)),('white_green',(.92,.90,.80)),('blue',(.035,.20,.77)),('white_blue',(.92,.90,.8)),('green',(.035,.44,.12)),('white_brown',(.92,.90,.80)),('brown',(.31,.13,.055))]
    for k,(c,col) in enumerate(colors):
        xx=(k-3.5)*1.02
        box(n+'_gold_pin_'+str(k+1),p(xx,-8.0,2.9),(.64,5.7,1.13),GOLD,.08,g)
        box(n+'_pin_tip_'+str(k+1),p(xx,-10.55,1.15),(.64,.7,2.8),GOLD,.035,g)
        ins=material('plug_wire_'+c,col,0,.43);tube(n+'_wire_'+c,[p(xx,-4.9,1.7),p(xx*.94,0,.25),p(xx*.62,5,-.25),p(xx*.48,9.5,-.5)],.42,ins,g,6)
    # sprung latch is an angled tongue with a retaining nose under the plug
    o=box(n+'_latch_base',p(0,-6.6,-4.95),(5.1,4.0,1.1),GLASS,.22,g)
    o=box(n+'_latch_spring',p(0,0.2,-5.65),(4.7,10.8,1.0),GLASS,.22,g,rot=(math.radians(-8),0,0));box(n+'_latch_tip',p(0,5.7,-6.3),(4.7,2.3,1.05),GLASS,.22,g)
    empty('a_plug_tip' if n=='rj45_plug' else n+'_tip',p(0,-11.25,0),g,True)
    return g
def build_plug():
    common('rj45-plug');make_plug();SPECS.update(contact_count=8,pin_order=['white-orange','orange','white-green','blue','white-blue','green','white-brown','brown']);return [(20,-32,24),(0,0,5),35],[(4,-31,16),(0,-7,5),19]
def build_cable():
    common('rj45-cable-cutaway');cy=0;cz=3.25;length=1000;ro=3.25
    for a,b in [(-500,-300),(300,500)]:sleeve('jacket_'+str(a),a,b,cy,cz,ro,2.68,TEAL)
    for a,b in [(-500,-200),(200,500)]:sleeve('foil_'+str(a),a,b,cy,cz,2.64,2.52,SILVER)
    # Continuous eight insulated cores. Four different lay lengths, phase offsets and colored longitudinal stripes.
    pair_specs=[('orange',(.91,.26,.045),(-1.05,1.05),13.0),('green',(.03,.48,.12),(1.05,1.05),17.0),('blue',(.035,.20,.75),(-1.05,-1.05),21.0),('brown',(.31,.13,.05),(1.05,-1.05),25.0)]
    for index,(n,c,(dy,dz),pitch) in enumerate(pair_specs):
        col=material(n+' insulation',c,0,.45);white=material('white with '+n+' stripe',(.84,.84,.79),0,.46)
        # Eleven samples per revolution, six-sided cross-section. Hidden and exposed cores remain continuous.
        nn=math.ceil(length/pitch*11);pts=[[],[]]
        for k in range(nn+1):
            x=-500+length*k/nn;phase=tau*(x+500)/pitch+index*.62
            for j in range(2):
                a=phase+j*pi;pts[j].append((x,cy+dy+.52*cos(a),cz+dz+.52*sin(a)))
        tube('core_'+n,pts[0],.49,col,sides=6);tube('core_white_'+n,pts[1],.49,white,sides=6,stripe=col)
    # Route centreline at midpoint of orange pair. Each child is a physical point, ordered by x.
    path=empty('a_path',(0,0,0),required=True)
    for k in range(201):empty(f'path_{k:03d}',(-500+5*k,-1.05,cz+1.05),path)
    # Connector at right end, oriented to point along +X. Cable enters its rear gland.
    plug=make_plug((511.1,0,cz+.65));bpy.context.view_layer.update();plug.rotation_euler.z=pi/2
    # An end strain-relief boot bridges the jacket and clear shell at x=500.
    sleeve('strain_relief',494,503,cy,cz,3.52,2.6,TEAL)
    SPECS.update(cable_length_mm=1000,jacket_od_mm=6.5,jacket_removed_mm=600,foil_removed_mm=400,pairs=4,conductor_count=8,lay_lengths_mm=[13,17,21,25],path_children=201,contact_count=8,pin_order=['white-orange','orange','white-green','blue','white-blue','green','white-brown','brown']);return [(80,-480,290),(8,0,3),1120],[(0,-135,105),(0,0,3),105]

def build_room():
    common('scada-room');FLOOR=material('industrial gray epoxy',(.31,.35,.38),.06,.61);WALL=material('light gray wall',(.63,.67,.69),0,.67);WOOD=material('neutral gray laminate',(.32,.35,.36),0,.52);FRAME=material('furniture powdercoat',(.08,.1,.12),.2,.48);FABRIC=material('dark mesh chair upholstery',(.035,.048,.055),0,.73);BLUE=material('window glass',(.38,.64,.76),.1,.23);LIGHT=material('fixture diffuser',(.84,.88,.91),0,.27,.22)
    box('room_floor',(0,0,-45),(6000,4000,90),FLOOR,0)
    # An open-front location with partial side return walls. Back wall has true glazed window opening.
    box('back_wall_left',(-1600,1940,1400),(2800,120,2800),WALL,4);box('back_wall_right',(2400,1940,1400),(1200,120,2800),WALL,4)
    box('back_wall_window_sill',(800,1940,475),(2000,120,950),WALL,4);box('back_wall_window_head',(800,1940,2400),(2000,120,800),WALL,4)
    box('right_return',(2940,1470,1400),(120,940,2800),WALL,4);box('left_return',(-2940,1170,1400),(120,1540,2800),WALL,4)
    for x in [-190,1790]:box('window_jamb_'+str(x),(x,1872,1475),(30,68,1050),FRAME,3)
    for z in [960,1990]:box('window_rail_'+str(z),(800,1872,z),(2000,68,30),FRAME,3)
    box('window_mullion',(800,1870,1475),(35,65,1050),FRAME,3)
    for x in [300,1300]:box('window_glazing_'+str(x),(x,1903,1475),(970,9,1000),BLUE,0)
    # suspended fixture geometry only: no actual light objects delivered
    for x in [-1400,1400]:
        box('fixture_housing_'+str(x),(x,600,2670),(1000,245,80),WHITE,12);box('fixture_diffuser_'+str(x),(x,600,2626),(940,205,12),LIGHT,5)
        for dx in [-380,380]:rod('fixture_hanger',(x+dx,600,2710),(x+dx,600,2800),6,STEEL)
        box('overhead_crossmember_'+str(x),(x,970,2820),(65,1850,50),STEEL,3)
    # Desk: upper surface exactly 750 mm off floor; four legs contact floor.
    box('control_desk_top',(380,760,725),(2500,850,50),WOOD,12)
    for x in [-795,1555]:
        for y in [410,1110]:box('desk_leg',(x,y,350),(65,65,700),FRAME,5)
    box('desk_back_stretcher',(380,1125,535),(2350,65,45),FRAME,4);box('drawer_pedestal',(1250,850,375),(480,600,650),WOOD,7);box('pedestal_plinth',(1250,850,25),(440,560,50),FRAME,3)
    for z in [170,385,595]:box('drawer_face',(1250,544,z),(445,12,190),CASE,5);box('drawer_handle',(1250,522,z),(125,32,14),STEEL,4)
    # Actual 24-inch 16:9 screens, 531.3 x 298.9 mm; independent correct UVs.
    for n,x in [('left',-385),('right',210)]:
        box('monitor_'+n+'_housing',(x,905,1064),(548,44,317),BLACK,8);plane('scr_'+n,(x,881.8,1064),531.3,298.856,SCREEN)
        box('monitor_'+n+'_foot',(x,985,763),(213,195,26),FRAME,10);box('monitor_'+n+'_stand',(x,980,899),(45,35,250),FRAME,5);box('monitor_'+n+'_mount',(x,944,1040),(95,70,52),FRAME,4)
        led('led_monitor_'+n,(x+246,881.5,915),(.035,.65,.15),size=(4,1.2,3))
    # keyboard meaningful size with raised keycaps, mouse and mousepad.
    box('keyboard_body',(-165,515,762),(455,160,24),BLACK,9)
    for row in range(5):
        for k in range(15):box('keycap',(-369+k*29,451+row*26,777),(25,21,6),CASE,2)
    box('spacebar',(-164,440,779),(145,21,7),DARK,2);box('mousepad',(420,503,753),(220,210,5),FABRIC,6)
    box('mouse',(420,495,771),(62,109,32),BLACK,12);box('mouse_wheel',(420,472,788),(11,18,6),CASE,3)
    # Laptop: compact 15.6-inch open machine with vertically upright (slightly reclined) display.
    lx,ly=1050,700;box('laptop_base',(lx,ly,762),(360,255,24),CASE,8)
    for row in range(4):
        for k in range(13):box('laptop_key',(lx-150+k*25,ly-12+row*22,776),(21,18,4),BLACK,1.5)
    box('laptop_touchpad',(lx,ly-82,775),(110,59,2),BLACK,3)
    lap=empty('laptop_display_assembly',(lx,ly+120,774));box('laptop_screen_housing',(lx,ly+120,884),(360,16,220),BLACK,6,lap);plane('scr_laptop',(lx,ly+111,884),344,193.5,SCREEN,lap);lap.rotation_euler.x=math.radians(-12)
    # operator chair with five grounded casters, column, seat, arms and backrest
    cx,cy=-100,-350;chair=empty('office_chair',(cx,cy,0));cyl('chair_column',(cx,cy,269),37,395,STEEL,chair,sides=20)
    for k in range(5):
        a=tau*k/5;x=cx+252*cos(a);y=cy+252*sin(a);rod('chair_spoke',(cx,cy,95),(x,y,53),26,FRAME,chair);cyl('caster',(x,y,30),30,32,BLACK,chair,(cos(a),sin(a),0),16)
    box('seat',(cx,cy,465),(490,470,90),FABRIC,35,chair);box('chair_back',(cx,cy-210,775),(475,85,610),FABRIC,32,chair,rot=(math.radians(-8),0,0))
    for x in [cx-250,cx+250]:box('arm_support',(x,cy,585),(38,45,210),FRAME,6,chair);box('armrest',(x,cy,690),(69,280,35),FABRIC,9,chair)
    # Open network cabinet attached to back wall; empty rail for Claude's own network hardware.
    cab=empty('network_cabinet',(-2050,1720,1390));cw,ch,cd=710,840,325;ccx=-2050;front=1553;back=1875;bottom=970
    box('cabinet_back',(ccx,back-8,bottom+ch/2),(cw,16,ch),CASE,2,cab);box('cabinet_mount_spacer',(ccx,1877.5,bottom+ch/2),(cw-30,5,ch-30),FRAME,1,cab)
    for sx in [-1,1]:box('cabinet_side',(ccx+sx*(cw/2-9),(front+back)/2,bottom+ch/2),(18,cd,ch),CASE,2,cab)
    for zz in [bottom+9,bottom+ch-9]:box('cabinet_horizontal',(ccx,(front+back)/2,zz),(cw,cd,18),CASE,2,cab)
    box('cabinet_mount_panel',(ccx,back-30,bottom+ch/2),(cw-60,13,ch-60),RAIL,2,cab)
    rz=bottom+ch/2;rail_y=back-55
    box('din_rail_web',(ccx,rail_y,rz),(cw-100,13,35),RAIL,1,cab)
    for dz in [-16,16]:box('din_rail_lip',(ccx,rail_y-9,rz+dz),(cw-100,13,5),RAIL,1,cab)
    empty('a_din_rail',(ccx,rail_y-15,rz),cab,True)
    SPECS.update(room_footprint_mm=[6000,4000],desk_height_mm=750,monitor_diagonal_inches=24,monitor_screen_mm=[531.3,298.856],screen_count=3,room_style='open front and partial side walls for camera access');return [(4700,-6800,4750),(0,300,1150),7600],[(1080,-2400,1900),(320,745,1020),2850]

BUILD={'rj45-cable-cutaway':build_cable,'rj45-plug':build_plug,'modbus-gateway':build_gateway,'eth-switch':build_switch,'eth-meter':build_meter,'scada-room':build_room,'firewall':build_firewall}
def bounds_all():
    bpy.context.view_layer.update();pts=[o.matrix_world@V(v) for o in bpy.context.scene.objects if o.type=='MESH' for v in o.bound_box]
    lo=V([min(v[i] for v in pts) for i in range(3)]);hi=V([max(v[i] for v in pts) for i in range(3)]);return lo,hi
def export(name,cameras):
    bpy.context.view_layer.update();lo,hi=bounds_all();delta=V((-(lo.x+hi.x)/2,-(lo.y+hi.y)/2,-lo.z))
    for o in R.children:o.location+=delta
    bpy.context.view_layer.update();lo,hi=bounds_all();dg=bpy.context.evaluated_depsgraph_get();tris=0
    for o in bpy.context.scene.objects:
        if o.type=='MESH':e=o.evaluated_get(dg);me=e.to_mesh();me.calc_loop_triangles();tris+=len(me.loop_triangles);e.to_mesh_clear()
    nodes={};
    for n in REQ:
        o=bpy.data.objects.get(n);nodes[n]={'pivot_mm':gl(o.matrix_world.translation),'type':o.type,'parent':o.parent.name if o.parent else None,'children':len(o.children)}
        if o.type=='MESH':nodes[n]['material_names']=[m.name for m in o.data.materials];nodes[n]['dimensions_mm']=[round(abs(t),3) for t in gl(o.dimensions)]
    bpy.ops.wm.save_as_mainfile(filepath=str(SRC/(name+'.blend')))
    bpy.ops.export_scene.gltf(filepath=str(ROOT/(name+'.glb')),export_format='GLB',export_yup=True,export_apply=True,export_animations=False,export_cameras=False,export_lights=False,export_texcoords=True,export_normals=True)
    camera_guides=[dict(location=list(mm(c[0])+delta),target=list(mm(c[1])+delta),ortho_mm=c[2]) for c in cameras]
    meta=dict(asset=name,description='original generic industrial educational asset',dimensions_mm=[round(abs(x),3) for x in gl(hi-lo)],min_mm=gl(lo),max_mm=gl(hi),source_triangles=tris,nodes=nodes,requirements=SPECS,camera_guides=camera_guides)
    (ROOT/(name+'-meta.json')).write_text(json.dumps(meta,indent=2));print('EXPORTED',name,meta['dimensions_mm'],tris,(ROOT/(name+'.glb')).stat().st_size,flush=True)

if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else list(BUILD)
    for name in args:
        a,b=BUILD[name]();export(name,[a,b])
