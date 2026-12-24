"""Original PROFIBUS educational models. Native mm / Z up / -Y front;
glTF metres / +Y up / +Z front. No branded CAD or external textures."""
import bpy,sys,math,json
from pathlib import Path
from mathutils import Vector as V
from math import sin,cos,pi,tau
sys.path.insert(0,str(Path(__file__).resolve().parent))
import ep34_build as e
h=e.h
ROOT=Path(__file__).resolve().parent/'ep35-assets';ROOT.mkdir(exist_ok=True)
h.ROOT=ROOT;h.SRC=ROOT/'source';h.SRC.mkdir(exist_ok=True);h.PROOF=ROOT/'proof';h.PROOF.mkdir(exist_ok=True)
box,mesh,cyl,rod,tube,txt,plane,led,jack,plate,sleeve,ap=h.box,h.mesh,h.cyl,h.rod,h.tube,h.txt,h.plane,h.led,h.jack,h.plate,h.sleeve,h.aperture
E,req,M=e.E,e.req,e.M
def setup(n):
    e.setup(n)
    global SHELL,FRONT,EDGE,INK,SCREEN,ALU,STEEL,GOLD,PCB,TRACE,CHIP,WHITE,BLACK,ACCENT,VIOLET,A,B,INS,RES
    SHELL,FRONT,EDGE,INK,SCREEN,ALU,STEEL,GOLD,PCB,TRACE,CHIP,WHITE,BLACK,ACCENT=[getattr(e,k) for k in ['SHELL','FRONT','EDGE','INK','SCREEN','ALU','STEEL','GOLD','PCB','TRACE','CHIP','WHITE','BLACK','ACCENT']]
    VIOLET=M('PROFIBUS violet jacket',(.19,.012,.34),0,.40)
    A=M('A green insulation / highlighted A trace',(.035,.58,.095),0,.43)
    B=M('B red insulation / highlighted B trace',(.79,.035,.025),0,.43)
    INS=M('dark D-sub dielectric',(.025,.028,.032),0,.52)
    RES=M('resistor cream ceramic',(.75,.61,.39),0,.45)
def label(n,s,p,size=2.6,parent=None,m=None):return txt(n,s,p,size,m or INK,parent)
def ring(n,x,y,z,ro,ri,depth,mat,parent=None,N=24):
    v=[(x+r*cos(tau*k/N),y+d,z+r*sin(tau*k/N)) for r,d in [(ro,0),(ro,depth),(ri,0),(ri,depth)] for k in range(N)]
    fs=[]
    for k in range(N):
        j=(k+1)%N;fs.extend([(k,j,N+j,N+k),(2*N+k,3*N+k,3*N+j,2*N+j),(k,2*N+k,2*N+j,j),(N+k,N+j,3*N+j,3*N+k)])
    return mesh(n,v,fs,mat,parent,smooth=True)
def dshell(n,x,y,z,parent,depth=5.4,male=False):
    # Standard trapezoidal DE-9 mating outline, face ring and mounting flange.
    poly=[(-8.9,3.4),(-8.3,4.1),(8.3,4.1),(8.9,3.4),(7.6,-3.4),(6.9,-4.1),(-6.9,-4.1),(-7.6,-3.4)]
    # The male shell nests inside the female shell instead of intersecting its metal rim.
    if male:poly=[(a*.85,b*.76) for a,b in poly]
    inn=[(a*.89,b*.80) for a,b in poly];N=len(poly)
    v=[(x+a,y+d,z+b) for pp,d in [(poly,0),(poly,depth),(inn,0),(inn,depth)] for a,b in pp]
    f=[]
    for k in range(N):
        j=(k+1)%N;f.extend([(k,j,N+j,N+k),(2*N+k,3*N+k,3*N+j,2*N+j),(k,2*N+k,2*N+j,j),(N+k,N+j,3*N+j,3*N+k)])
    mesh(n+'_mating_shell',v,f,ALU,parent)
    # Metal mounting flange extends to screw bosses with open central mouth.
    for xx in (-12.3,12.3):box(n+'_flange',(x+xx,y+depth-.7,z),(7.7,1.4,12.1),ALU,.35,parent)
    for zz in (-5.2,5.2):box(n+'_flange_bridge',(x,y+depth-.7,z+zz),(18,1.4,2.2),ALU,.25,parent)
    return poly,inn
def db9(n,x,y,z,parent=None,male=False):
    g=E(n,(x,y,z),parent);poly,inn=dshell(n,x,y,z,g,male=male)
    # Recessed black dielectric rear, separate individual pins / socket collars.
    vv=[(x+a,y+5.0,z+b) for a,b in inn];mesh(n+'_insulator_back',vv,[tuple(range(len(vv)))],INS,g)
    # Mating side numbering mirrored between plug and socket. 5 upper, 4 lower.
    pos=[]
    for row,num in [(0,5),(1,4)]:
        for k in range(num):
            idx=k+1+(5 if row else 0);xx=(k-(num-1)/2)*2.77*(-1 if not male else 1);zz=1.42 if row==0 else -1.42
            px,pz=x+xx,z+zz;pos.append((idx,px,pz))
            if male:
                cyl(n+'_pin_'+str(idx),(px,y+2.65,pz),.49,4.3,GOLD,g,(0,1,0),14)
            else:
                ring(n+'_dielectric_well_'+str(idx),px,y+1.35,pz,1.15,.58,3.6,INS,g,20)
                ring(n+'_socket_'+str(idx),px,y+1.6,pz,.64,.39,3.4,GOLD,g,18)
    for s in [-1,1]:
        px=x+s*12.3
        if male:
            # Slim illustrative insertion shafts fit the existing socket's thread bores.
            cyl(n+'_screw_lock',(px,y+1.2,z),.75,6.6,STEEL,g,(0,1,0),16);cyl(n+'_thumb_screw',(px,y+4.25,z),2.65,4.3,STEEL,g,(0,1,0),16)
            box(n+'_screw_slot',(px,y+2.06,z),(3.7,.14,.5),EDGE,.045,g)
        else:
            ring(n+'_jackpost_'+str(s),px,y+.30,z,2.63,1.17,4.7,STEEL,g,6);ring(n+'_thread_'+str(s),px,y+.32,z,1.19,.84,3.9,ALU,g,16)
    return g
def cable():
    setup('pb-cable');cz=4
    # Staged central reveal, continuous 1 m length, OD exactly 8 mm.
    for a,b,t in [(-500,-126,'left'),(126,500,'right')]:req(sleeve('jacket_'+t,a,b,0,cz,4,3.46,VIOLET))
    braid=M('tinned copper braided shielding',(.51,.55,.57),.92,.28);foil=M('aluminium foil shield',(.76,.78,.80),.95,.24)
    for a,b,t in [(-500,-126,'left'),(126,500,'right')]:sleeve('braid_hidden_'+t,a,b,0,cz,3.43,3.30,braid)
    for a,b,t in [(-126,-87,'left'),(87,126,'right')]:e.braided('braid_'+t,a,b,cz,3.36,braid)
    for a,b,t in [(-500,-45,'left'),(45,500,'right')]:req(sleeve('foil_'+t,a,b,0,cz,3.17,3.09,foil))
    for a,s in [(-45,1),(45,-1)]:
        vv=[];ff=[]
        for i in range(10):
            for j in range(25):
                theta=-.85+j/24*1.70;rr=3.17+.063*i*i;vv.append((a+s*i*.9,rr*cos(theta),cz+rr*sin(theta)))
        for i in range(9):
            for j in range(24):q=i*25+j;ff.append((q,q+1,q+26,q+25))
        o=mesh('foil_peeled_'+str(a),vv,ff,foil,smooth=True);o.modifiers.new('foil thickness','SOLIDIFY').thickness=.00009
    N=1000;pts=[[],[]]
    for k in range(N+1):
        x=-500+1000*k/N;ang=tau*(x+500)/26
        for j in [0,1]:
            t=ang+j*pi;pts[j].append((x,1.18*cos(t),cz+1.18*sin(t)))
    for j,(n,m) in enumerate([('core_A_green',A),('core_B_red',B)]):req(tube(n,pts[j],1.05,m,sides=12))
    path=E('a_path');[h.empty(f'path_{i:03d}',(-500+i*5,0,cz),path) for i in range(201)]
    h.SPECS.update(cable_length_mm=1000,jacket_od_mm=8,jacket_linear_rgb=[.19,.012,.34],pair_count=1,pair_pitch_mm=26,conductor_count=2,wire_map={'A':'green','B':'red'},path_children=201,cutaway_parts=['jacket_left','jacket_right','foil_left','foil_right'],cutaway='Jacket -> braided shield -> foil -> green/red twisted pair; peeled foil. Illustrative section length.')
    return [((140,-420,240),(0,0,4),1040),((25,-140,92),(0,0,4),305),((25,-95,60),(-28,0,4),170)]
def connector():
    setup('pb-connector');g=h.R;w,d,H=48,24,68
    # Thin, separate case surfaces around the PCB; male plug is on the rear.
    # Keep the mating shoulder flush at native y=11 around the D-sub. Recess
    # only the lower rear wall by 1.85 mm to clear the drive's terminal dividers.
    box('connector_back',(0,9,54),(w,4,24),SHELL,1.3,g)
    box('connector_back_lower_relief',(0,7.15,23),(w,4,38.1),SHELL,1.1,g)
    for s in [-1,1]:req(box('case_side_'+str(s),(s*22.5,.5,35),(3,20.2,61),SHELL,1.2,g))
    box('connector_upper',(0,-1,64),(48,18,8),SHELL,1.3,g)
    box('connector_bottom_frame',(0,3,6),(48,13,8),SHELL,1.1,g)
    board=req(box('termination_pcb',(0,-1.8,31),(43,1.5,49),M('dark green termination PCB',(.008,.068,.026),.02,.45),.45,g))
    lid=E('lid',(0,-11,29),g);box('lid_cover',(0,-11,28),(46,3.7,47),SHELL,1.3,lid)
    for s in [-1,1]:box('lid_top_shoulder',(s*20,-11,55.5),(7.9,3.7,9),SHELL,.9,lid)
    box('lid_top_bridge',(0,-11,60.2),(46,3.7,1.8),SHELL,.35,lid)
    # The old front-facing D-sub aperture is closed, without changing lid/switch/labels.
    box('lid_top_infill',(0,-11,55.45),(32.2,3.7,7.9),SHELL,.6,lid)
    box('lid_recess',(0,-13.1,29),(42,1,36),FRONT,1,lid)
    label('lid_title','PROFIBUS DP',(0,-13.7,39),4.1,lid)
    label('lid_subtitle','RS-485',(0,-13.7,34),3.0,lid)
    for s,t in [(-1,'IN'),(1,'OUT')]:
        label('entry_label_'+t,t,(s*12,-13.7,14),4.6,lid)
        label('entry_term_print_'+t,'A1 / B1' if s<0 else 'A2 / B2',(s*12,-13.7,9.5),2.35,lid)
        h.screw('lid_screw_'+t,(s*19,-13.35,46),1.3,lid)
    # 35 degrees downward and toward the technician (+Z glTF / -Y Blender).
    v=V((0,-sin(math.radians(35)),-cos(math.radians(35))))
    for s,t in [(-1,'IN'),(1,'OUT')]:
        pp=V((s*12,3,6));end=pp+v*10.5;rod('angled_outlet_'+t,pp,end,5.7,SHELL,g,32)
        # Ring geometry on axis: hollow cable entrance, not a solid cylinder.
        a=E('a_'+t,end,g);a.rotation_mode='QUATERNION';a.rotation_quaternion=v.to_track_quat('Z','Y')
        N=32;vv=[];ff=[];u=V((1,0,0));kvec=v.cross(u).normalized()
        for r,dep in [(5.7,0),(5.7,3.4),(4.05,0),(4.05,3.4)]:
            for k in range(N):vv.append(end+v*dep+r*(cos(tau*k/N)*u+sin(tau*k/N)*kvec))
        for k in range(N):
            j=(k+1)%N;ff.extend([(k,j,N+j,N+k),(2*N+k,3*N+k,3*N+j,2*N+j),(k,2*N+k,2*N+j,j),(N+k,N+j,3*N+j,3*N+k)])
        req(mesh('strain_relief_'+t,vv,ff,EDGE,g,smooth=True))
    # Build face in the helper's forward direction, rotate the complete keyed plug
    # through 180 degrees about Blender +Z, then seat its flange at rear y=+11 mm.
    # The plane of the tip is rear y=+16.4 mm; shell depth 5.4 mm.
    plug=db9('a_plug_tip',0,-16.4,55,g,True)
    plug.rotation_mode='XYZ';plug.rotation_euler[2]=pi;plug.location.y=.0164
    # Switch visible with lid either present or hidden.
    box('switch_recess',(0,-11.2,64.1),(22,1.2,5.3),EDGE,.6,g)
    label('switch_OFF','OFF',(-15,-12.2,64.1),3.3,g,BLACK);label('switch_ON','ON',(15,-12.2,64.1),3.5,g,BLACK)
    sw=E('term_switch',(-4.5,-12.3,64.1),g);box('slider_handle',(-4.5,-12.6,64.1),(7.7,2.4,4.8),VIOLET,.65,sw)
    for j in [-2,0,2]:box('slider_ridge',(-4.5+j,-13.95,64.1),(.45,.5,3.2),WHITE,.08,sw)
    # Four real recessed screw-terminal wells, arranged in IN / OUT columns.
    for x,side in [(-17,'1'),(17,'2')]:
        for z,c,m in [(16,'A',A),(26,'B',B)]:
            n=c+side;term=E('terminal_'+n,(x,-5,z),g)
            box(n+'_block',(x,-4.8,z),(7,5.2,7),m,.45,term)
            ring(n+'_wire_entry',x,-8,z-1.1,2.1,1.15,2.5,EDGE,term,20)
            cyl(n+'_clamp_screw',(x,-7.8,z+1.6),1.6,.8,STEEL,term,(0,-1,0),20);box(n+'_slot',(x,-8.25,z+1.6),(2.5,.12,.35),EDGE,.03,term)
            E('a_'+n,(x,-8,z-1.1),term);label('pcb_'+n,n,(x,-6.2,z-5),2.6,g,WHITE)
    label('pcb_IN','IN',(-17,-4.1,7.2),3.25,g,WHITE);label('pcb_OUT','OUT',(17,-4.1,7.2),3.25,g,WHITE)
    # A and B traces physically join their pads, not printed arrows. A2/B2 isolate in ON.
    ty=-2.8
    for z,c,m in [(16,'A',A),(26,'B',B)]:
        for s in [-1,1]:
            tube('trace_'+c+('1' if s<0 else '2'),[(s*13.6,ty,z),(s*5,ty,z),(s*3.0,ty,z)],.49,m,g,sides=8)
            box('pad_'+c+str(s),(s*3.0,-4.0,z),(3.5,1.0,2.7),GOLD,.18,g)
    out=E('sw_contact_out',(0,-5.05,21),g)
    for z,c in [(16,'A'),(26,'B')]:box('out_bridge_'+c,(0,-4.85,z),(8.7,1.1,2.05),GOLD,.22,out)
    # Series ladder +5 -- 390 -- B -- 220 -- A -- 390 -- GND.
    # The two tap contacts are represented as ganged isolated bridge contacts.
    orange=M('resistor orange band',(.92,.24,.025));brown=M('resistor brown multiplier',(.17,.055,.015));tolerance=M('resistor gold tolerance',(.65,.37,.06),.65,.36)
    for n,x,val,bands in [('r_390_top',-12.6,'390',[orange,WHITE,brown,tolerance]),('r_220',0,'220',[B,B,brown,tolerance]),('r_390_bot',12.6,'390',[orange,WHITE,brown,tolerance])]:
        rr=E(n,(x,-4.55,43.5),g);rod(n+'_lead',(x-6.3,ty,43.5),(x+6.3,ty,43.5),.38,GOLD,rr,12)
        cyl(n+'_body',(x,-4.4,43.5),1.9,7.0,RES,rr,(1,0,0),24)
        for i,m in enumerate(bands):cyl(n+'_band_'+str(i),(x-2.35+i*1.52,-4.4,43.5),1.94,.55,m,rr,(1,0,0),24)
        label(n+'_value',val,(x,-3.2,39.8),2.65,g,WHITE)
    label('vp_label','+5V',(-18.2,-5.0,52),2.75,g,WHITE);label('gnd_label','GND',(18.2,-5.0,52),2.75,g,WHITE)
    # Tap B and A travel to opposing pads at z36. Term bridge lifted OFF, lowered ON.
    for x,c,m in [(-6.3,'B',B),(6.3,'A',A)]:
        tube('termination_tap_'+c,[(x,ty,43.5),(x,ty,39)],.38,m,g,sides=8)
        box('term_top_pad_'+c,(x,-4,38.5),(2.8,1,2.5),GOLD,.16,g)
        box('term_bottom_pad_'+c,(x,-4,33.4),(2.8,1,2.5),GOLD,.16,g)
    # B1 on front; A1 returns around the board backside to avoid a false trace crossing.
    tube('trace_B1_bias',[(-13.5,ty,26),(-12,ty,26),(-12,ty,33.4),(-6.3,ty,33.4)],.43,B,g,sides=8)
    tube('trace_A1_bias_via',[(-13.5,ty,16),(-12,ty,16),(-12,.0,16),(-12,.0,30.5),(6.3,.0,30.5),(6.3,ty,30.5),(6.3,ty,33.4)],.43,A,g,sides=8)
    for x,z in [(-12,16),(6.3,30.5)]:cyl('A_via',(x,-1.5,z),.8,2.1,GOLD,g,(0,1,0),14)
    term=E('sw_contact_term',(4.5,-8,36),g)
    for x,c in [(-6.3,'B'),(6.3,'A')]:box('term_bridge_'+c,(x+4.5,-8.1,35.95),(2.05,1.1,7.5),GOLD,.23,term)
    # The powered ladder is always connected to +5/GND; the taps connect to bus only ON.
    for x,n in [(-18.9,'VP_6'),(18.9,'DGND_5')]:tube('supply_trace_'+n,[(x,ty,43.5),(x,ty,50),(x*.55,ty,53)],.38,TRACE,g,sides=8)
    h.SPECS.update(outlet_angle_degrees=35,outlet_axis_native=[0,round(v.y,6),round(v.z,6)],cutaway_parts=['lid'],pin_count=9,plug_gender='male',pin_assignments={'3':'B red','8':'A green','6':'+5 V','5':'GND'},termination_network='+5V -- 390 ohm -- B -- 220 ohm -- A -- 390 ohm -- GND',switch={'default':'OFF','term_switch_local_translation_on_m':[.009,0,0],'sw_contact_out_local_translation_on_m':[0,.0045,.0015],'sw_contact_term_local_translation_on_m':[-.0045,0,-.00325],'OFF':'OUT A/B bridges touching; termination tap bridges parked beside pads','ON':'OUT A/B bridges move up 4.5 mm and forward 1.5 mm to reveal open pads; termination tap bridges slide left 4.5 mm and back 3.25 mm into contact','animation_note':'Apply all 3 translations together; return to exported transforms for OFF. Exaggerated mechanical movement educational; not vendor PCB layout.'},terminal_anchors=['a_A1','a_B1','a_A2','a_B2'],entry_mapping={'IN':['A1','B1'],'OUT':['A2','B2']})
    h.SPECS.update(plug_normal_gltf=[0,0,-1],front_normal_gltf=[0,0,1],outlet_axis_gltf=[0,round(v.z,6),round(-v.y,6)],plug_mount_back_y_native_mm=11.0,plug_tip_y_native_mm=16.4,rear_lower_clearance_relief_mm=1.85)
    return [((90,-120,91),(0,-1,31),99),((0,-120,46),(0,-9,35),77),((40,-118,65),(0,-4,32),70),((-40,-118,65),(0,-4,32),70),((-14,98,86),(0,16.4,55),47)]

def dial(n,x,y,z,parent):
    # Knob's local pivot at exact centre, printed surrounding non-rotating 0–9 scale.
    g=E(n,(x,y,z),parent);cyl(n+'_knob',(x,y-.8,z),5.0,2.7,EDGE,g,(0,-1,0),32)
    box(n+'_pointer',(x,y-2.25,z+2.1),(1.0,.6,4.2),WHITE,.15,g)
    for k in range(10):
        ang=tau*k/10;dx=8.3*sin(ang);dz=8.3*cos(ang)
        label(n+'_number_'+str(k),str(k),(x+dx,y+.0,z+dz),2.8,parent,WHITE)
    return g
def drive():
    setup('pb-drive');w,H,d=118,214,170;front=-85
    p=e.shell('drive',0,0,0,w,d,H);f=p['front']
    # Front cover has genuine opening for independent option card and DB9.
    holes=[ap(0,62,110,64)];e.holes_face('drive_face',0,107,114,210,front,holes,f,FRONT)
    box('drive_header',(0,front-1,204),(111,1.5,11),ACCENT,1,f);label('drive_model','COMPACT DRIVE DP',(0,front-1.9,204),5.2,f)
    box('keypad_surround',(0,front-1.6,161),(70,3.4,65),EDGE,2,f);plane('disp',(0,front-3.38,174),53,25,SCREEN,f)
    for i,(x,z,l) in enumerate([(-16,154,'ESC'),(0,154,'OK'),(16,154,'>'),(-17,141,'RUN'),(0,141,'<'),(17,141,'STOP')]):
        box('drive_key_'+str(i),(x,front-3.5,z),(13,2.5,8),A if l=='RUN' else B if l=='STOP' else SHELL,1,f);label('drive_key_text_'+str(i),l,(x,front-4.81,z),2.55,f,EDGE)
    box('name_surround',(0,front-1,116),(101,1.6,15),EDGE,1,f);plane('name_plate',(0,front-1.9,116),96,11,SCREEN,f)
    opt=E('profibus_option_card',(0,front,62));of=E('option_face',(0,front,62),opt)
    e.holes_face('option_card_panel',0,62,108,62,front+.3,[ap(0,42,32,13)],of,FRONT)
    box('dp_band',(0,front-1,89),(105,1.2,7.1),VIOLET,.3,of);label('dp_title','PROFIBUS DP',(0,front-1.68,89),4.4,of)
    db9('port_dp',0,front-.24,42,opt)
    label('dp_port_label','DP',(0,front-1.2,32),3.9,of)
    for x,n,l in [(-29,'rot_x10','x10'),(0,'rot_x1','x1')]:
        dial(n,x,front-1.25,68,of);label(n+'_legend',l,(x,front-1.45,54.1),3.0,of)
    for i,(n,l,c) in enumerate([('led_bf','BF',(.92,.025,.02)),('led_sf','SF',(.87,.23,.035)),('led_run','RUN',(.035,.79,.12))]):
        z=77-i*10;led(n,(32,front-1.4,z),c,of,(4.2,1.4,3.4));label(n+'_print',l,(43,front-1.9,z),3.5,of)
    req(box('option_pcb',(0,front+9,62),(102,1.65,59),PCB,.35,opt));e.chip('dp_transceiver',12,front+6.8,52,13,12,opt,'RS485')
    e.chip('dp_controller',-18,front+6.8,75,18,14,opt,'DP');e.pcb_extras('dp',0,front+8,62,99,57,opt)
    for i in range(5):e.trace('dp_port_trace_'+str(i),[(i*2-5,front+7.9,44),(i*2-5,front+7.9,48),(5,front+7.9,48+i*.95)],opt,.28)
    # Physical lower power terminals and removable guards.
    term=E('power_terminals',(0,front+6,16));box('term_shroud',(0,front+6,17),(109,15,22),EDGE,.8,term)
    for i,l in enumerate(['L1','L2','L3','U','V','W']):
        x=-45+i*18;cyl('term_'+l,(x,front-1,16),4.1,3.2,STEEL,term,(0,-1,0),20);box('term_slot_'+l,(x,front-2.75,16),(6,.3,1.1),EDGE,.08,term);label('term_label_'+l,l,(x,front-1.3,26),3.5,term)
        if i<5:box('terminal_divider',(x+9,front-1.2,17),(1.2,11,22),FRONT,.15,term)
    ctrl=E('control_board',(0,-58,135));req(box('control_pcb',(0,-61,130),(103,1.65,130),PCB,.4,ctrl));e.chip('drive_cpu',0,-63.5,151,20,18,ctrl,'CTRL');e.pcb_extras('drive_ctrl',0,-62,132,100,120,ctrl)
    heat=E('heat_sink',(0,68,107));box('heatsink_base',(0,68,107),(111,8,200),ALU,.6,heat)
    for x in range(-49,50,7):box('heatsink_fin',(x,78,107),(2.4,12,197),ALU,.35,heat)
    req(box('igbt_module',(0,51,110),(92,14,60),CHIP,.8));label('igbt_print','IGBT MODULE',(0,43.7,110),5.2,m=WHITE)
    cap=M('DC link capacitor dark blue',(.055,.11,.28),.05,.32)
    for i,(x,y) in enumerate([(-26,7),(26,7),(-26,-27),(26,-27)]):
        cp=E('capacitor_'+str(i),(x,y,101));cyl('cap_body_'+str(i),(x,y,101),16,65,cap,cp,sides=28);cyl('cap_top_'+str(i),(x,y,134.2),15.3,1.5,ALU,cp,sides=28)
        box('vent_cross_1',(x,y,135.1),(17,.8,.3),EDGE,.05,cp);box('vent_cross_2',(x,y,135.1),(.8,17,.3),EDGE,.05,cp)
    for z in range(25,192,9):
        for s in [-1,1]:box('vent_side_'+str(s),(s*59.1,25,z),(.55,33,2.5),EDGE,.13,p['left' if s<0 else 'right'])
    h.SPECS.update(dimensions_requested_mm=[118,214,170],port_gender='female',port_normal_gltf=[0,0,1],rotary={'rot_x10':'tens','rot_x1':'ones','default_digit':0,'digit_step_deg':36,'axis_gltf':[0,0,1],'clockwise_viewed_from_front_deg':-36},cutaway_parts=[v.name for v in p.values()]+['option_face'],cutaway_note='Hide front, option_face and selected housing sides; separate option and power/control electronics are illustrative. No proprietary dimensions claimed.')
    return [((315,-400,325),(0,0,107),263),((0,-325,76),(0,front,61),122),((325,-300,250),(0,0,107),253)]

def plc():
    setup('pb-plc');w,H,d=70,147,129;front=-d/2
    e.rail('rail',0,d/2+3,65,280,75)
    g=E('cpu');p=e.shell('cpu',0,0,0,w,d,H,g,False);face=E('cpu_housing_front',(0,front,111),g)
    box('cpu_upper_face',(0,front+1,111),(67.5,3,69),FRONT,.7,face)
    box('cpu_header',(0,front-1,141),(65,1,7),ACCENT,.4,face);label('cpu_model','CPU 1516 PN/DP',(0,front-1.75,141),3.9,face)
    for i,(n,l,c) in enumerate([('led_run','RUN',(.035,.8,.2)),('led_error','ERR',(.9,.025,.02)),('led_maint','MAINT',(.94,.57,.03))]):
        x=-21+i*21;led(n,(x,front-1.1,131),c,face,(4.4,1,2.8));label(n+'_print',l,(x,front-1.75,126.7),2.7,face)
    box('display_surround',(0,front-1.15,108),(35,2.3,31),EDGE,1,face);plane('disp',(0,front-2.36,108),30,24,SCREEN,face)
    for i,(x,z,l) in enumerate([(-12,88,'ESC'),(0,88,'OK'),(12,88,'>'),(-6,80,'<'),(6,80,'>')]):
        box('cpu_button_'+str(i),(x,front-1.45,z),(9.2,1.5,5.5),SHELL,.6,face);label('cpu_key_'+str(i),l,(x,front-2.3,z),2.4,face,EDGE)
    ports=[(-19,52,'port_x1p1','X1 P1 R'),(-19,28,'port_x1p2','X1 P2 R'),(13,52,'port_x2p1','X2 P1')]
    holes=[ap(x,z,14.3,13.6) for x,z,_,_ in ports]+[ap(13,24,32.5,13.6)]
    e.holes_face('cpu_lower_recess',0,36,67.2,69,front+3,holes,g,FRONT)
    for x,z,n,l in ports:
        jack(n,x,front+2.8,z,g);label(n+'_print',l,(x,front+1.15,z+9),2.8,g);led(n+'_link',(x+10.2,front+1.7,z+3),(.035,.7,.1),g,(2.4,.7,1.8))
    db9('port_dp',13,front+2.65,24,g);label('dp_port_print','X3 DP',(13,front+1.18,12.8),3.2,g)
    flap=E('flap',(0,front-1.6,74),g);box('flap_panel',(0,front-1.6,38),(67,3,70.8),SHELL,.7,flap);box('flap_insert',(0,front-3.25,38),(64.5,.9,67.7),FRONT,.48,flap)
    label('flap_pn','X1 / X2  PROFINET',(0,front-3.82,52),3.35,flap);label('flap_dp','X3 DP  PROFIBUS',(0,front-3.82,43),3.35,flap)
    box('pull_lip',(0,front-4.1,4.8),(32,2,3.2),EDGE,.6,flap);cyl('flap_hinge',(0,front-1.65,74),1.6,66,STEEL,g,(1,0,0),22)
    req(box('cpu_pcb',(0,-40,73),(63,1.5,134),PCB,.3,g));e.chip('cpu_main_ic',0,-42,106,19,18,g,'CPU');e.chip('dp_phy',17,-42,40,12,12,g,'RS485');e.chip('pn_switch',-18,-42,59,14,14,g,'PN')
    for i in range(6):box('cpu_ram_'+str(i),(-14+i*5.6,-42,83),(4,2,8),CHIP,.3,g)
    for k in range(5):e.trace('dp_trace_'+str(k),[(8+k*2,-41.5,24),(8+k*2,-41.5,32),(13,-41.5,32+k*.6)],g,.28)
    psx=-61;ps=E('power_supply_module',(psx,0,0));e.shell('psu',psx,0,0,50,d,H,ps,False);box('psu_front',(psx,front+1.3,H/2),(47,3,H-4),FRONT,.65,ps)
    box('psu_header',(psx,front-.75,140),(44,1.2,8),ACCENT,.45,ps);label('psu_model','PS 24V DC',(psx,front-1.6,140),3.9,ps);led('led_psu_ok',(psx-15,front-1,126),(.04,.77,.15),ps);label('psu_ok_label','DC OK',(psx+1,front-1.5,126),2.9,ps)
    for i in range(13):box('psu_vent',(psx,front-.5,111-i*5),(38,.8,1.8),EDGE,.15,ps)
    for i,l in enumerate(['L+','M','PE']):x=psx+(i-1)*13;e.pushterm('psu_terminal_'+str(i),x,front-1,13,ps);label('psu_term_'+l,l,(x,front-1.7,21),2.6,ps)
    h.SPECS.update(cpu_dimensions_mm=[70,147,129],derived_from='205 pn-plc design widened for 1516-style third DP interface; generic design',rail_length_mm=280,port_labels=['X1 P1 R','X1 P2 R','X2 P1','X3 DP'],port_gender='female',port_normal_gltf=[0,0,1],flap_hinge_axis_gltf=[1,0,0],flap_open_angle_degrees=-110,cutaway_parts=['flap','cpu_housing_front']+[v.name for v in p.values()])
    return [((330,-440,275),(-18,0,74),320),((0,-210,70),(0,front,36),100),((220,-245,180),(0,0,75),220)]

def repeater():
    setup('pb-repeater');w=47;d=65;H=120;front=-32.5;g=h.R
    p=e.shell('repeater',0,0,0,w,d,H,g);f=p['front'];e.rail('din_rail',0,d/2+3,60,95,35)
    e.holes_face('repeater_face',0,60,44,116,front,[ap(0,76,32,13),ap(0,37,32,13)],f,FRONT)
    box('repeater_header',(0,front-1,112),(44,1.4,9),VIOLET,.4,f);label('repeater_title','DP REPEATER',(0,front-1.8,112),4,f)
    for i,z in [(1,76),(2,37)]:
        db9('port_seg'+str(i),0,front-.2,z,g);label('segment_'+str(i),'SEG '+str(i),(0,front-1.3,z+11),3.5,f)
        led('led_seg'+str(i)+'_rx',(-9,front-1.3,z-11),(.035,.78,.12),f,(3.6,1.1,2.8));led('led_seg'+str(i)+'_fault',(9,front-1.3,z-11),(.91,.055,.025),f,(3.6,1.1,2.8));label('seg'+str(i)+'_rx_label','RX',(-9,front-1.8,z-16),2.4,f);label('seg'+str(i)+'_err_label','ERR',(9,front-1.8,z-16),2.4,f)
    for i,l in enumerate(['L+','M']):x=-9+18*i;e.pushterm('pwr_'+l,x,front-1.1,9,f);label('pwr_print_'+l,l,(x,front-1.8,15),2.8,f)
    req(box('repeater_pcb',(0,-15,60),(40,1.55,110),PCB,.4,g));e.chip('phy_seg1',0,-17.5,85,13,12,g,'RS485');e.chip('phy_seg2',0,-17.5,45,13,12,g,'RS485');e.chip('isolation_bridge',0,-17.5,65,12,8,g,'ISO')
    for i in range(4):
        x=-5+i*3;e.trace('seg1_trace_'+str(i),[(x,-16.2,76),(x,-16.2,84)],g,.3);e.trace('seg2_trace_'+str(i),[(x,-16.2,37),(x,-16.2,45)],g,.3)
    h.SPECS.update(dimensions_requested_mm=[47,120,65],port_count=2,port_normal_gltf=[0,0,1],port_gender='female',cutaway_parts=[v.name for v in p.values()],note='Generic DB9 two-segment repeater, not a Siemens-specific terminal-block product.')
    return [((155,-210,185),(0,0,60),153),((0,-190,65),(0,front,60),132),((135,-170,155),(0,0,60),145)]

def bottle_mesh(n,xx,yy,zz,mat,capmat):
    profile=[(0,25),(5,33),(13,35),(152,35),(172,34),(187,29),(206,17),(218,12.4),(236,12.4),(239,14),(243,14),(243,10.8),(238,10.8),(228,10.8),(219,10.8)]
    # Continuous glass/PET body with shoulder and molded neck; separate crown cap.
    N=24;verts=[(r*cos(tau*k/N),r*sin(tau*k/N),z) for z,r in profile for k in range(N)];faces=[tuple(reversed(range(N)))]
    for j in range(len(profile)-1):
        for k in range(N):faces.append((j*N+k,j*N+(k+1)%N,(j+1)*N+(k+1)%N,(j+1)*N+k))
    o=req(mesh(n,verts,faces,mat,loc=(xx,yy,zz),smooth=True));cyl(n+'_crown',(xx,yy,zz+244),14.8,5.5,capmat,o,sides=24)
    for k in range(16):
        a=tau*k/16;rod(n+'_crown_crimp',(xx+14*cos(a),yy+14*sin(a),zz+241),(xx+14.8*cos(a),yy+14.8*sin(a),zz+246),.59,capmat,o,6)
    return o
_DRIVE_TEMPLATE=None
def import_drive(i,x,y,z):
    global _DRIVE_TEMPLATE
    if _DRIVE_TEMPLATE is None:
        old=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=str(ROOT/'pb-drive.glb'));objs=[o for o in bpy.data.objects if o not in old];roots=[o for o in objs if not o.parent];assert len(roots)==1,(i,[o.name for o in roots]);r=roots[0]
        _DRIVE_TEMPLATE=(r,list(objs),r.location.copy())
    else:
        base,originals,_origin=_DRIVE_TEMPLATE;duplicates={}
        for orig in originals:
            dup=orig.copy();bpy.context.scene.collection.objects.link(dup);duplicates[orig]=dup
            # Shared immutable geometry; unique adjustable display and LED materials per drive.
            if orig.type=='MESH' and orig.name in ['led_bf','led_sf','led_run','disp','name_plate']:
                dup.data=orig.data.copy()
                for j,mat in enumerate(dup.data.materials):dup.data.materials[j]=mat.copy()
        for orig,dup in duplicates.items():
            if orig.parent in duplicates:dup.parent=duplicates[orig.parent]
        r=duplicates[base];objs=list(duplicates.values())
    r.name='drive_'+str(i);r.parent=h.R;r.location=_DRIVE_TEMPLATE[2]+h.mm((x,y,z));req(r);bpy.context.view_layer.update()
    port=next(o for o in objs if o.name.startswith('port_dp') and o.type=='EMPTY');pos=port.matrix_world.translation*1000
    E('a_drive_'+str(i)+'_port',pos,r)
    # Independent instance roots preserve all imported drive children / dials / LEDs.
    return r
def bottling():
    global _DRIVE_TEMPLATE
    _DRIVE_TEMPLATE=None
    setup('bottling-line');floor=M('light industrial epoxy floor',(.55,.59,.62),.02,.69); wall=M('warm light grey painted wall',(.73,.75,.75),0,.76);chain=M('dark slate conveyor chain',(.13,.18,.20),.28,.48);g=h.R
    box('floor_slab',(0,450,-31),(6400,2900,62),floor,4,g);box('wall_back',(0,1790,1400),(6400,100,2800),wall,4,g)
    # 6 m chain conveyor; a full articulated slat array, guide rails, gear motor and legs.
    for s in [-1,1]:
        box('conveyor_side_'+str(s),(0,s*235,825),(6000,40,160),ALU,4,g);box('rail_guide_'+str(s),(0,s*102,973),(5890,24,18),STEEL,3,g)
        for x in range(-2800,2801,400):
            box('guide_mount',(x,s*215,938),(26,25,108),STEEL,2,g);box('guide_arm',(x,s*157,973),(24,115,15),STEEL,2,g)
    for x in range(-2940,2941,49):box('chain_slat',(x,0,901),(46,396,15),chain,2,g)
    for x in [-2750,-1650,-550,550,1650,2750]:
        for s in [-1,1]:
            box('conveyor_leg',(x,s*205,411),(70,70,812),STEEL,3,g);box('foot_pad',(x,s*205,12),(120,115,24),EDGE,3,g)
        box('cross_brace',(x,0,390),(55,410,55),STEEL,2,g)
    for x in [-2940,2940]:cyl('conveyor_end_roller',(x,0,832),67,430,ALU,g,(0,1,0),28)
    motor=E('gear_motor',(2820,320,800));cyl('motor_body',(2820,350,800),59,185,FRONT,motor,(0,1,0),24);box('gearbox',(2820,251,800),(145,112,145),ALU,6,motor)
    for k in range(9):cyl('motor_rib',(2820,288+k*15,800),61,4,STEEL,motor,(0,1,0),24)
    bottlemat=h.material('green bottle translucent polymer',(.025,.40,.115),.06,.22,alpha=.91,trans=.12);capmat=M('gold crown cap',(.73,.48,.11),.72,.3)
    for i in range(20):bottle_mesh('bottle_'+str(i),-2760+i*(5520/19),0,909,bottlemat,capmat)
    # Stainless filler/capper modules physically supported from conveyor framework.
    for cx,n,width in [(-900,'filler',1000),(850,'capper',700)]:
        mg=E(n,(cx,0,0));
        for sx in [-1,1]:
            for yy in [-310,310]:box(n+'_post',(cx+sx*(width/2-40),yy,1260),(55,55,910),ALU,2,mg)
        box(n+'_upper_frame',(cx,0,1735),(width,710,200),SHELL,9,mg);box(n+'_front_header',(cx,-355,1735),(width-40,13,140),FRONT,4,mg);label(n+'_header',n.upper(),(cx,-363,1735),47,mg)
        box(n+'_rear_control',(cx,320,1450),(width-110,130,400),SHELL,6,mg)
        for sx in [-1,1]:box(n+'_foot_brace',(cx+sx*(width/2-40),0,835),(70,690,60),STEEL,3,mg)
        if n=='filler':
            box('filler_manifold',(cx,0,1530),(760,120,82),ALU,4,mg)
            for j in range(4):
                x=cx-330+j*220;cyl('fill_cylinder',(x,0,1420),25,185,STEEL,mg,sides=20);cyl('fill_nozzle',(x,0,1303),11,108,GOLD,mg,sides=16)
                tube('filler_hose',[(x,35,1570),(x,47,1610),(x+35,75,1635)],10,EDGE,mg,sides=10)
        else:
            cyl('capper_head',(cx,0,1420),70,220,ALU,mg,sides=32);cyl('capper_chuck',(cx,0,1295),42,65,STEEL,mg,sides=28);box('cap_chute',(cx-145,70,1580),(260,70,55),ALU,4,mg,rot=(0,math.radians(18),0))
    # IP54-style wall cabinet, open front, rear plate, bottom wire duct and 5 actual imports.
    px=0;py=1480;pz=1470;cw=2380;ch=625;cd=280
    panel=E('drive_panel',(px,py,pz));box('panel_back',(px,py+cd/2-8,pz),(cw,16,ch),SHELL,6,panel)
    for sx in [-1,1]:box('panel_side',(px+sx*(cw/2-8),py,pz),(16,cd,ch),SHELL,6,panel)
    for sz in [-1,1]:box('panel_end',(px,py,pz+sz*(ch/2-8)),(cw,cd,16),SHELL,6,panel)
    backy=py+100;box('panel_mount_plate',(px,backy,pz),(cw-75,12,ch-70),ALU,3,panel);e.rail('panel_drive_din_rail',px,backy-12,pz+15,cw-130,35,panel)
    ductz=pz-230;box('cable_duct_back',(px,backy-42,ductz),(cw-130,58,85),FRONT,4,panel);box('cable_duct_cover',(px,backy-73,ductz),(cw-130,12,83),SHELL,3,panel)
    for x in range(-1080,1081,26):box('duct_slot',(x,backy-72,ductz+35),(12,8,16),EDGE,1,panel)
    # Imported drive's back is +Y, approximately +85mm from its mesh-centred origin.
    xs=[-650,-350,-50,550,850];sy=backy-12-6.5-85;sz=pz-92
    for i,x in enumerate(xs,1):import_drive(i,x,sy,sz)
    E('a_slot_new',(250,sy,sz),panel);E('a_plc',(-1040,sy,sz),panel)
    label('panel_title','DRIVE CONTROL PANEL',(0,py-cd/2-1,pz+ch/2-21),26,panel,EDGE)
    h.SPECS.update(conveyor_length_mm=6000,bottle_count=20,drive_count=5,drive_instances=[f'drive_{i}' for i in range(1,6)],drive_port_anchors=[f'a_drive_{i}_port' for i in range(1,6)],empty_slot_between=[3,4],slot_anchor='a_slot_new',plc_anchor='a_plc',panel_construction='Open-front IP54-style grey enclosure; mount plate; transverse DIN rail and bottom wire duct; 5 independent pb-drive instance roots sharing identical static geometry with independently editable LED/display materials. No certification claimed.',triangles_limit=400000)
    return [((6400,-7400,5200),(0,580,1200),7600),((0,-4000,2300),(0,1480,1470),2850),((-2400,-2500,2100),(-120,0,1100),2900)]

BUILD={'pb-cable':cable,'pb-connector':connector,'pb-drive':drive,'pb-plc':plc,'pb-repeater':repeater,'bottling-line':bottling}
if __name__=='__main__':
    names=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else list(BUILD)
    for name in names:
        cams=BUILD[name]();h.export(name,cams)
