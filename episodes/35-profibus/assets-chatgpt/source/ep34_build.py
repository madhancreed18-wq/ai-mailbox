"""Original PROFINET educational 3-D asset pack. Construction in mm, Blender
Z up/front -Y; GLB export Y up/front +Z/metres. Not manufacturer CAD."""
import bpy,sys,math,json,hashlib
from pathlib import Path
from mathutils import Vector
from math import pi,tau,sin,cos
sys.path.insert(0,str(Path(__file__).resolve().parent))
import ep32_build as h
V=Vector
ROOT=Path(__file__).resolve().parent/'ep34-assets';ROOT.mkdir(exist_ok=True)
h.ROOT=ROOT;h.SRC=ROOT/'source';h.SRC.mkdir(exist_ok=True);h.PROOF=ROOT/'proof';h.PROOF.mkdir(exist_ok=True)
box=h.box;mesh=h.mesh;cyl=h.cyl;rod=h.rod;tube=h.tube;txt=h.txt;plane=h.plane;led=h.led;jack=h.jack;plate=h.plate;sleeve=h.sleeve;ap=h.aperture
def E(n,p=(0,0,0),parent=None):return h.empty(n,p,parent,True)
def req(o):
    if o.name not in h.REQ:h.REQ.append(o.name)
    return o
def M(n,c,metal=0,rough=.42,em=0):return h.material(n,c,metal,rough,em)
def setup(n):
    global SHELL,FRONT,EDGE,INK,SCREEN,ALU,STEEL,GOLD,PCB,TRACE,CHIP,BLUE,GREEN,ORANGE,WHITE,BLACK,ACCENT
    h.common(n)
    SHELL=M('medium light grey molded housing',(.46,.49,.52),0,.36)
    FRONT=M('graphite blue-grey face',(.115,.155,.18),0,.42)
    EDGE=M('dark polymer seam',(.035,.047,.058),0,.55)
    INK=M('light silkscreen',(.88,.91,.92),0,.53)
    SCREEN=M('blank blue black glass',(.012,.026,.041),.12,.25)
    ALU=M('brushed aluminium',(.50,.54,.57),.8,.34)
    STEEL=M('zinc plated steel',(.39,.43,.46),.84,.33)
    GOLD=M('copper alloy contact',(.84,.50,.10),.82,.23)
    PCB=M('green PCB solder mask',(.023,.21,.10),.04,.43)
    TRACE=M('illustrative copper-gold highlighted PCB trace',(.92,.55,.06),.65,.30,.12)
    CHIP=M('black epoxy IC',(.025,.038,.043),0,.34)
    BLUE=M('signal blue',(.035,.18,.66),0,.36)
    GREEN=M('industrial PROFINET green',(.035,.48,.13),0,.38)
    ORANGE=M('terminal orange',(.91,.26,.035),0,.41)
    WHITE=M('white polymer',(.85,.86,.83),0,.45)
    BLACK=M('black elastomer',(.025,.032,.035),0,.7)
    ACCENT=M('muted industrial turquoise accent',(.05,.36,.40),0,.39)
    return h.R
def color_led(n,p,c,parent=None,size=(2.5,.8,2.2)):return led(n,p,c,parent,size)
def label(n,s,p,size=2.6,parent=None,m=None):return txt(n,s,p,size,m or INK,parent)
def holes_face(n,x,z,w,height,y,holes,parent,mat= None):
    return plate(n,(x-w/2,x+w/2),(z-height/2,z+height/2),y,holes,thick=1.5,parent=parent,mat=mat or FRONT)
def rail(n,x,y,z,length,width=35,parent=None):
    a=E(n,(x,y,z),parent)
    box(n+'_web',(x,y,z),(length,2.8,width),ALU,.3,a)
    for e in (-1,1):
        box(n+'_fold_'+str(e),(x,y-3.5,z+e*(width/2-2)),(length,6.8,4),STEEL,.3,a)
        box(n+'_lip_'+str(e),(x,y-6.4,z+e*(width/2-5)),(length,1.6,7),ALU,.3,a)
    for xx in range(int(x-length/2+20),int(x+length/2-5),52):
        box(n+'_mount_slot',(xx,y-1.6,z),(14,.25,4.5),EDGE,.4,a)
    return a
def shell(prefix,x,y,z,w,d,H,parent=None,front=True):
    # Split wall geometry, never a solid hiding the interior. Each face named.
    parts={}
    for kind,p,dim in [('left',(x-w/2+1.3,y,z+H/2),(2.6,d,H)),('right',(x+w/2-1.3,y,z+H/2),(2.6,d,H)),('back',(x,y+d/2-1.3,z+H/2),(w-5.2,2.6,H)),('top',(x,y,z+H-1.3),(w-5.2,d,2.6)),('bottom',(x,y,z+1.3),(w-5.2,d,2.6))]:
        parts[kind]=req(box(prefix+'_housing_'+kind,p,dim,SHELL,.65,parent))
    if front:parts['front']=E(prefix+'_housing_front',(x,y-d/2,z+H/2),parent)
    return parts
def chip(n,x,y,z,w,ht,parent=None,mark=None):
    # Front of PCB in -Y; pins along both sides and top/bottom.
    o=req(box(n,(x,y,z),(w,2.8,ht),CHIP,.25,parent))
    for i in range(9):
        t=(i-4)*w*.09;u=(i-4)*ht*.09
        for s in (-1,1):
            box(n+'_leg',(x+s*(w/2+.55),y+.8,z+u),(1.5,.48,.48),GOLD,.025,parent)
            box(n+'_leg',(x+t,y+.8,z+s*(ht/2+.55)),(.48,.48,1.5),GOLD,.025,parent)
    if mark:label(n+'_print',mark,(x,y-1.45,z),min(w*.20,2.7),parent,WHITE)
    return o
def trace(n,points,parent=None,r=.28):
    # Actual small conductive routes on front of solder-mask board.
    return req(tube(n,points,r,TRACE,parent,sides=6))
def pcb_extras(prefix,x,y,z,w,ht,parent=None):
    for i in range(8):
        xx=x-w*.33+(i%4)*w*.22;zz=z-ht*.38+(i//4)*ht*.73
        box(prefix+'_smd_'+str(i),(xx,y-.7,zz),(2.5,1.4,3.8),CHIP,.16,parent)
        for ex in (-1,1):box(prefix+'_smd_pad',(xx+ex*1.4,y-.35,zz),(.7,.46,3.8),GOLD,.1,parent)
    for i in range(4):
        xx=x-w*.37+(i%2)*w*.74;zz=z-ht*.42+(i//2)*ht*.84
        cyl(prefix+'_board_screw',(xx,y-.8,zz),1.2,1,STEEL,parent,(0,-1,0),16)
def pushterm(prefix,x,y,z,parent):
    # Two real recessed entry windows; anchor on conductor insertion opening.
    a=E(prefix,(x,y-.15,z),parent)
    for xx in [-1.9,1.9]:box(prefix+'_wall',(x+xx,y+1.4,z),(.7,4,4.4),EDGE,.12,a)
    for zz in [-1.9,1.9]:box(prefix+'_bridge',(x,y+1.4,z+zz),(3.8,4,.6),EDGE,.1,a)
    box(prefix+'_entry_depth',(x,y+3.4,z),(3.1,.5,3.4),BLACK,.12,a)
    box(prefix+'_spring',(x,y+2.1,z+1.15),(2.3,.6,.55),GOLD,.05,a)
    return a
def ifmodule():
    setup('pn-remote-io')
    # 50 mm interface, 3 x 15 mm I/O, server end. Front y=-37, base z=0.
    cx=-29;front=-37;H=117.1;d=74;w=50
    im=E('interface_module',(cx,0,0));part=shell('ifm',cx,0,0,w,d,H,im)
    f=part['front'];backplane=E('ifm_backplane',(cx,-21,58),im)
    # Front panel upper indicators and name strip; separate perforated bus adapter.
    zjack=29;xs=[cx-12.8,cx+12.8]
    holes=[ap(x,zjack,14.2,13.4) for x in xs]
    holes_face('ifm_front_panel',cx,H/2,46.5,H-4,front,holes,f,FRONT)
    box('ifm_header_strip',(cx,front-.85,111),(45,1.5,7.5),ACCENT,.35,f)
    label('ifm_model','IM 155 PN',(cx,front-1.7,111),3.5,f)
    for i,(n,s,c) in enumerate([('led_rn','RN',(.035,.8,.18)),('led_er','ER',(.9,.055,.04)),('led_mt','MT',(.96,.55,.04))]):
        x=cx-15+i*15;color_led(n,(x,front-1.15,99),c,f,(3.2,.9,2.1));label(n+'_label',s,(x,front-1.65,94.8),2.5,f)
    # label strip is a flat, correctly mapped UV plane for compositor text.
    box('ifm_name_recess',(cx,front-.85,82),(43,1.2,12),EDGE,.6,f)
    plane('name_plate',(cx,front-1.55,82),39,8,SCREEN,f)
    label('ifm_bus_adapter_title','BA 2xRJ45',(cx,front-1.45,56),3,f)
    for i,x in enumerate(xs,1):
        jack('port_p'+str(i),x,front-.1,zjack,im);color_led('led_link_'+str(i),(x,front-1,40),(.04,.77,.16),f)
        label('ifm_port_label_'+str(i),'P'+str(i),(x,front-1.6,17.5),3.3,f)
    box('ifm_power_recess',(cx,front-.7,6),(25,1.3,8),EDGE,.35,f)
    for i,l in enumerate(['L+','M']):
        x=cx+(i-.5)*10;pushterm('ifm_pwr_'+l,x,front-1.4,6,f);label('ifm_pwr_label_'+str(i),l,(x,front-1.9,11),2.6,f)
    # PCB and the visible, single 2-port switching ASIC. Port backs/magnetics
    # remain when any housing part disappears.
    req(box('ifm_pcb',(cx,-21.7,61),(43,1.65,105),PCB,.25,backplane))
    for i,x in enumerate(xs,1):
        req(box('magnetics_p'+str(i),(x,-23.6,38),(9,4,10),CHIP,.35,backplane))
        label('magnetics_label_'+str(i),'MAG',(x,-25.75,38),1.7,backplane)
        trace('trace_port_'+str(i)+'_magnetics',[(x,-23,35),(x,-23,40)],backplane)
    chip('switch_chip',cx,-23.8,48,13.5,12,backplane,'2-port\nswitch')
    chip('cpu_chip',cx,-23.8,78,18,17,backplane,'CPU')
    for i,x in enumerate(xs,1):
        for k in range(3):
            z=43.2+k*1.5
            trace('trace_p'+str(i)+'_switch_'+str(k),[(x,-23,42),(x,-23,z),(cx+(-1 if i==1 else 1)*8.1,-23,z)],backplane,.23)
    for k in range(4):
        x=cx-3+k*2;trace('trace_switch_cpu_'+str(k),[(x,-23,55),(x,-23,68.5)],backplane,.27)
    pcb_extras('ifm',cx,-23,65,42,98,backplane)
    # I/O modules; sixteen channel LEDs and sixteen push-in anchors each.
    for idx,(pre,typ) in enumerate([('di1','DI 16'),('di2','DI 16'),('dq','DQ 16')]):
        x=3.5+15*idx;g=E(pre+'_module',(x,0,0))
        box(pre+'_base',(x,1,20),(14.6,72,40),SHELL,.7,g)
        box(pre+'_case',(x,2,79.1),(14.6,69,75.7),SHELL,.55,g)
        p=E(pre+'_front',(x,front,59),g)
        box(pre+'_upper_face',(x,front+.6,85.5),(13.8,2.2,61),FRONT,.35,p)
        box(pre+'_color_band',(x,front-1,110),(13.4,1.0,6),ACCENT if pre!='dq' else ORANGE,.25,p)
        label(pre+'_type',typ,(x,front-1.62,110),2.25,p)
        label(pre+'_voltage','24V DC',(x,front-1,103.8),1.6,p)
        holes=[]
        for k in range(16):
            col=k%2;row=k//2;xx=x+(-3.5 if col==0 else 3.5)
            zz=97-row*5.3;color_led(f'{pre}_led_{k}',(xx,front-1.15,zz),(.04,.73,.19) if pre!='dq' else (.93,.62,.06),p,(2.8,.85,1.8))
            label(f'{pre}_channel_{k}',str(k),(xx,front-1.3,zz-2.25),1.38,p)
            tz=49-row*5.6;holes.append(ap(xx,tz,4.45,4.45))
            pushterm(f'{pre}_t_{k}',xx,front-.2,tz,p)
            box(pre+'_release_'+str(k),(xx,front-1, tz+2.55),(2.7,1,.8),ORANGE,.13,p)
        holes_face(pre+'_terminal_face',x,29.3,14,49.3,front,holes,p,FRONT)
        box(pre+'_base_lock',(x,front-1,3),(11,1.8,4.5),EDGE,.4,p)
    sx=48.5;sg=E('server_module',(sx,0,0));box('server_case',(sx,0,H/2),(12.5,72,H),SHELL,.55,sg);box('server_front',(sx,front+.7,H/2),(11.8,2.3,H-3),FRONT,.35,sg)
    label('server_label','END',(sx,front-.75,110),2.15,sg)
    rail('io_din_rail',0,40,34,111,35)
    h.SPECS.update(interface_dimensions_mm=[50,117.1,74],module_pitch_mm=15,channel_count=48,terminal_count=48,port_count=2,switch_chip_count=1,cutaway_parts=[v.name for v in part.values()],cutaway_note='Hide ifm_housing_front, left, right, top, bottom, back. PCB/ports remain; routing illustrative, not proprietary layout.',module_order=['IFM','DI16','DI16','DQ16','END'])
    return [((180,-250,180),(0,0,60),155),((22,-160,90),(cx,-31,42),79),((40,-175,145),(cx,-23,60),115)]

def plc():
    setup('pn-plc');cx=0;H=147;w=35;d=129;front=-d/2
    rail('rail',0,d/2+3,65,482,75)
    g=E('cpu',(cx,0,0));parts=shell('cpu',cx,0,0,w,d,H,g,False)
    face=E('cpu_housing_front',(cx,front,110),g)
    box('cpu_upper_front',(cx,front+1,111),(33.8,3.0,69),FRONT,.5,face)
    box('cpu_header',(cx,front-1,141),(31,1,7),ACCENT,.4,face);label('cpu_model','CPU 1511 PN',(cx,front-1.68,141),2.8,face)
    for i,(n,l,color) in enumerate([('led_run','RUN',(.035,.8,.2)),('led_error','ERR',(.91,.05,.035)),('led_maint','MAINT',(.98,.51,.03))]):
        x=-10.3+i*10.3;color_led(n,(x,front-1.1,131),color,face,(3.5,1,2.5));label(n+'_text',l,(x,front-1.72,127),2.05,face)
    box('display_surround',(0,front-1.15,108),(27,2.3,31),EDGE,1,face);plane('disp',(0,front-2.35,108),22,24,SCREEN,face)
    for i,(x,z,s) in enumerate([(-9,88,'ESC'),(0,88,'OK'),(9,88,'>'),(-5,80,'<'),(5,80,'>')]):
        box('cpu_button_'+str(i),(x,front-1.45,z),(7.5,1.5,5),SHELL,.6,face);label('cpu_key_label_'+str(i),s,(x,front-2.3,z),2.1,face,EDGE)
    holes=[ap(0,z,14.2,13.4) for z in [47,21]]
    holes_face('cpu_lower_recess',0,36,33.5,69,front+3,holes,g,FRONT)
    for i,z in enumerate([47,21],1):
        jack(f'port_x1p{i}',0,front+2.85,z,g);color_led(f'led_link_{i}',(11,front+1.6,z+5),(.04,.75,.13),g,(2.8,.85,1.9));label(f'cpu_port{i}_label',f'X1 P{i} R',(0,front+1.25,z+9),2.75,g)
    flap=E('flap',(0,front-1.6,74),g)
    box('flap_panel',(0,front-1.6,38),(33.6,3,70.8),SHELL,.65,flap)
    box('flap_dark_insert',(0,front-3.25,38),(31.4,.9,67.7),FRONT,.48,flap)
    label('flap_print','X1 PROFINET',(0,front-3.85,51),3.0,flap)
    label('flap_print2','P1 / P2',(0,front-3.85,43),2.65,flap)
    box('flap_pull_lip',(0,front-4.15,4.8),(19,2,3.2),EDGE,.6,flap)
    cyl('flap_hinge',(0,front-1.65,74),1.55,33,STEEL,g,(1,0,0),20)
    # A realistic, generic internal PCB is provided, not a measured CPU teardown.
    req(box('cpu_pcb',(0,-40,73),(28,1.5,134),PCB,.3,g));chip('cpu_main_ic',0,-42,106,15,16,g,'CPU')
    for i in range(5):box('cpu_ram_'+str(i),(-8+i*4,-42,82),(3,2,7),CHIP,.3,g)
    # Matching adjacent PSU module, generic, rail-mounted with physical terminal recess.
    psx=-43;ps=E('power_supply_module',(psx,0,0));shell('psu',psx,0,0,50,129,H,ps,False)
    box('psu_front',(psx,front+1.3,H/2),(47,3,H-4),FRONT,.65,ps)
    box('psu_header',(psx,front-.75,140),(44,1.2,8),ACCENT,.45,ps);label('psu_model','PS 24V DC',(psx,front-1.6,140),3.9,ps)
    color_led('led_psu_ok',(psx-15,front-1,126),(.04,.77,.15),ps);label('psu_ok_label','DC OK',(psx+1,front-1.5,126),2.9,ps)
    for i in range(13):box('psu_vent',(psx,front-.5,111-i*5),(38,.8,1.8),EDGE,.18,ps)
    for i,l in enumerate(['L+','M','PE']):
        x=psx+(i-1)*13;pushterm('psu_terminal_'+str(i),x,front-1,13,ps);label('psu_term_label_'+str(i),l,(x,front-1.7,21),2.6,ps)
    h.SPECS.update(cpu_dimensions_requested_mm=[35,147,129],rail_length_mm=482,flap_hinge_local_axis='X',flap_open_angle_degrees=-110,port_labels=['X1 P1 R','X1 P2 R'],port_count=2,cutaway_note='Open flap about local X at its upper pivot; housing split for educational reveal.')
    return [((510,-630,380),(0,0,75),540),((45,-220,92),(0,front,36),105),((110,-260,180),(0,front,72),195)]

def drive():
    setup('pn-drive');w,H,d=100,200,170;front=-85
    root=h.R;parts=shell('drive',0,0,0,w,d,H,root);f=parts['front']
    # Segmented face shell apertures actually expose two RJ45 jacks.
    xs=[-15,15];jz=69;holes=[ap(x,jz,14.2,13.4) for x in xs]
    holes_face('drive_panel',0,102,96,192,front,holes,f,FRONT)
    box('drive_header',(0,front-.8,191),(94,1.2,10),ACCENT,1,f);label('drive_model','COMPACT DRIVE PN',(0,front-1.5,191),5.4,f)
    box('keypad_frame',(0,front-1.5,150),(65,3,64),EDGE,2,f);plane('disp',(0,front-3.1,163),48,26,SCREEN,f)
    for i,(x,z,l) in enumerate([(-16,142,'ESC'),(0,142,'OK'),(16,142,'>'),(-17,128,'RUN'),(0,128,'<'),(17,128,'STOP')]):
        col=GREEN if l=='RUN' else ORANGE if l=='STOP' else SHELL;box('keypad_key_'+str(i),(x,front-3.5,z),(13,2.5,8),col,1.2,f);label('keypad_label_'+str(i),l,(x,front-4.85,z),2.35,f,EDGE)
    box('drive_name_surround',(0,front-1,108),(83,1.5,15),EDGE,.9,f);plane('name_plate',(0,front-1.85,108),78,11,SCREEN,f)
    label('drive_bus_title','PROFINET X150',(0,front-1.4,88),4,f)
    for i,x in enumerate(xs,1):
        jack('port_p'+str(i),x,front-.12,jz);color_led('led_link_'+str(i),(x,front-1,80.5),(.04,.8,.12),f,(3.2,1,2.1));label('drive_port_label_'+str(i),'P'+str(i),(x,front-1.6,57),3.7,f)
    # Bottom removable power-terminal guard, connectors accessible below.
    terminals=E('power_terminals',(0,front+7,21));box('terminal_shroud',(0,front+8,18),(92,17,23),EDGE,.8,terminals)
    for i,l in enumerate(['L1','L2','L3','U','V','W']):
        x=-37.5+15*i
        req(cyl('term_'+l,(x,front-1,18),4.5,3.3,STEEL,terminals,(0,-1,0),24))
        box('terminal_slot_'+l,(x,front-3,18),(6.2,.6,1.3),EDGE,.2,terminals)
        E('a_power_'+l,(x,front+1,7.5),terminals);label('drive_power_label_'+str(i),l,(x,front-1,31),3.9,terminals)
        if i<5:box('terminal_divider',(x+7.5,front-1.7,18),(.9,12,23),FRONT,.15,terminals)
    # Realistic separation of control electronics from power stage.
    control=E('control_board',(0,-65,94))
    req(box('control_pcb',(0,-66,101),(87,1.7,95),PCB,.5,control))
    for i,x in enumerate(xs,1):
        req(box('drive_magnetics_'+str(i),(x,-68.5,80),(11,4,11),CHIP,.3,control))
        for k in range(3):trace(f'drive_p{i}_trace_{k}',[(x,-67.3,87),(x,-67.3,91+k*1.8),((-1 if i==1 else 1)*8.3,-67.3,91+k*1.8)],control,.32)
    chip('switch_chip',0,-69,94,13.5,13,control,'2-port\nswitch');chip('drive_cpu',0,-69,124,20,18,control,'CTRL')
    for k in range(5):trace('drive_switch_cpu_'+str(k),[(-4+k*2,-67.5,101.8),(-4+k*2,-67.5,113.5)],control,.32)
    pcb_extras('drive',0,-67,102,83,89,control)
    heat=E('heat_sink',(0,68,100));box('heatsink_base',(0,69,100),(94,9,190),ALU,.7,heat)
    for x in range(-42,43,7):box('heatsink_fin',(x,79,100),(2.2,12,186),ALU,.35,heat)
    req(box('igbt_module',(0,56,98),(77,15,61),CHIP,1.1));label('igbt_print','IGBT MODULE',(0,47.9,99),5.8,m=WHITE)
    for i in range(6):box('igbt_bus_lug',(-31+12.5*i,47.5,130),(6,4,8),GOLD,.4)
    # DC-link electrolytic cylinders with scored vent discs, silver top / blue sleeve.
    capmat=M('DC bus capacitor blue sleeve',(.045,.12,.40),.05,.36)
    for i,(x,y) in enumerate([(-24,8),(24,8),(-24,-24),(24,-24)]):
        g=E('dc_bus_capacitor_'+str(i),(x,y,95))
        cyl('cap_body_'+str(i),(x,y,95),17,66,capmat,g,sides=32);cyl('cap_top_'+str(i),(x,y,128.3),15.9,1.6,ALU,g,sides=32)
        box('cap_vent_cross1',(x,y,129.2),(19,.8,.45),EDGE,.08,g);box('cap_vent_cross2',(x,y,129.2),(.8,19,.45),EDGE,.08,g)
        for k in [-7,7]:cyl('cap_terminal',(x+k,y,61),2.4,3.5,GOLD,g,sides=16)
    req(box('rectifier_module',(0,41,32),(68,19,25),CHIP,.7));label('rectifier_print','RECTIFIER',(0,30.9,34),4.2,m=WHITE)
    for sign in [-1,1]:
        box('dc_busbar_'+str(sign),(sign*21,26,60),(10,50,3),GOLD,.35)
    for z in range(20,186,8):
        for side in (-1,1):
            # Side vents are actual dark seams/slots; close-up cutaway removes enclosure walls.
            box('drive_vent_'+str(side)+'_'+str(z),(side*50.1,25,z),(.6,37,2.4),EDGE,.15,parts['left' if side<0 else 'right'])
    h.SPECS.update(dimensions_requested_mm=[100,200,170],port_count=2,power_terminals=['L1','L2','L3','U','V','W'],cutaway_parts=[v.name for v in parts.values()],capacitors=4,cutaway_note='Generic illustrative control/power layout; hide front and selected housing sides to expose PCB, switch chip, caps, IGBT and heatsink.')
    return [((300,-380,330),(0,0,100),245),((20,-270,131),(0,front,72),108),((320,-310,250),(0,0,103),235)]

def capsule_belt(n,width,length,z,r):
    # Continuous belt loop with V following travel, +Y along top run.
    L=length/2-r;pts=[]
    pts.append((-L,z));pts.append((L,z))
    for i in range(1,25):
        a=pi/2-pi*i/24;pts.append((L+r*cos(a),z-r+r*sin(a)))
    pts.append((-L,z-2*r))
    for i in range(1,25):
        a=-pi/2-pi*i/24;pts.append((-L+r*cos(a),z-r+r*sin(a)))
    if (V(pts[-1])-V(pts[0])).length<1e-5:pts.pop()
    pts.append(pts[0]);dist=[0]
    for a,b in zip(pts,pts[1:]):dist.append(dist[-1]+(V(a)-V(b)).length)
    vs=[];uv=[];faces=[]
    for i,(y,zz) in enumerate(pts):
        for x,u in [(-width/2,0),(width/2,1)]:
            vs.append((x,y,zz));uv.append((u,dist[i]/dist[-1]))
        if i:faces.append((2*i-2,2*i-1,2*i+1,2*i))
    beltmat=M('matte charcoal PU conveyor belt',(.06,.095,.105),.0,.74)
    # Embedded subtle physical fabric texture; no external path.
    im=bpy.data.images.new('belt_scroll_texture',width=64,height=256,alpha=True)
    pixels=[]
    for j in range(256):
        for i in range(64):
            v=.105+.016*sin(tau*j/16)+.006*cos(tau*i/8);pixels.extend([v*.85,v,v*1.05,1])
    im.pixels.foreach_set(pixels);im.pack()
    nt=beltmat.node_tree;tex=nt.nodes.new('ShaderNodeTexImage');tex.image=im;nt.links.new(tex.outputs['Color'],nt.nodes.get('Principled BSDF').inputs['Base Color'])
    b=req(mesh(n,vs,faces,beltmat,uv=uv,smooth=True));sol=b.modifiers.new('Belt thickness','SOLIDIFY');sol.thickness=.0025
    return b
def cyl_x_mesh(n,loc,length,r,m,parent=None):
    v=[(x,r*cos(tau*k/28),r*sin(tau*k/28)) for x in [-length/2,length/2] for k in range(28)]
    fs=[tuple(reversed(range(28))),tuple(range(28,56))]+[(k,(k+1)%28,(k+1)%28+28,k+28) for k in range(28)]
    return req(mesh(n,v,fs,m,parent,loc,smooth=True))
def packing():
    setup('packing-line')
    # 2.5 m conveyor length on native Y; +X cross conveyor push. Floor at z=0.
    floor=M('light gray industrial epoxy',(.56,.59,.61),.02,.66);wall=M('light studio industrial wall',(.76,.79,.81),0,.73)
    carton=M('unbranded kraft cardboard',(.54,.32,.15),0,.78);inside=M('cardboard inner fiber',(.66,.45,.24),0,.80);packetmat=M('natural light carton',(.82,.76,.62),0,.67)
    box('floor',(0,0,-18),(3400,3400,36),floor,.5);box('back_wall',(0,1640,1000),(3400,70,2000),wall,1)
    conveyor=E('conveyor',(0,0,0))
    # Fixed extrusion frame. Push section guide gaps exactly clear the plate.
    for x in [-242,242]:box('frame_rail',(x,0,805),(46,2500,80),ALU,4,conveyor)
    for y in [-1120,-360,410,1120]:
        for x in [-210,210]:
            box('conveyor_leg',(x,y,398),(55,55,796),ALU,3,conveyor)
            box('leg_foot',(x,y,13),(117,115,26),STEEL,5,conveyor)
            for dx in [-33,33]:cyl('foot_anchor',(x+dx,y,28),6.5,5,STEEL,conveyor,sides=12)
        box('frame_crossbar',(0,y,365),(465,45,45),ALU,3,conveyor)
    for x in [-210,210]:
        for y in [-725, 20,765]:box('lower_stretcher',(x,y,260),(40,710,44),ALU,3,conveyor)
    capsule_belt('belt',432,2500,850,48)
    for y in [-1202,1202]:
        cyl('end_roller',(0,y,802),47,433,STEEL,conveyor,(1,0,0),32)
        for x in [-255,255]:cyl('roller_bearing',(x,y,802),33,36,EDGE,conveyor,(1,0,0),24)
    # Drive motor + gearbox attached, not decorative.
    motor=E('conveyor_drive',(325,1200,784),conveyor)
    box('gearbox',(300,1200,786),(115,120,120),SHELL,8,motor)
    cyl('motor_body',(391,1200,786),57,130,ACCENT,motor,(1,0,0),30)
    for x in [337,352,367,382,397,412,427,442]:cyl('motor_cooling_fin',(x,1200,786),60,4,ACCENT,motor,(1,0,0),24)
    cyl('motor_endcap',(466,1200,786),56,12,EDGE,motor,(1,0,0),28)
    box('motor_terminal_box',(394,1200,852),(72,56,30),FRONT,4,motor)
    # Side guides open between y 595 and 865: plate/packet pass across +X.
    for x in [-207,207]:
        for y0,y1 in [(-1200,595),(865,1200)]:
            box('side_guide',(x,(y0+y1)/2,890),(12,y1-y0,60),SHELL,2,conveyor)
            for y in range(int(y0+65),int(y1-30),245):
                box('guide_bracket',(x+(-17 if x<0 else 17),y,858),(45,30,80),STEEL,2,conveyor)
    # Photoelectric sensor/reflector bracket; beam across belt in X.
    sy=-115;sz=895
    sensor=E('sensor',(-260,sy,sz));box('sensor_housing',(-262,sy,sz),(57,45,51),EDGE,4,sensor)
    box('sensor_face',(-232,sy,sz),(3.6,38,42),FRONT,2,sensor)
    for zz,rr in [(sz+10,9),(sz-10,7.5)]:
        cyl('sensor_optic',(-229,sy,zz),rr,2.3,M('dark ruby optical window',(.32,.025,.045),.2,.24),sensor,(1,0,0),24)
    color_led('sensor_led_out',(-268,sy-10,sz+26),(.95,.38,.04),sensor,(8,5,2))
    color_led('sensor_led_pwr',(-268,sy+10,sz+26),(.04,.8,.12),sensor,(8,5,2))
    box('sensor_bracket',(-287,sy,850),(35,34,93),STEEL,3,sensor)
    box('sensor_bracket_base',(-270,sy,806),(70,42,8),STEEL,1,sensor)
    ref=E('reflector',(258,sy,sz));box('reflector_frame',(258,sy,sz),(15,50,60),EDGE,3,ref)
    box('reflector_face',(249,sy,sz),(2.4,43,52),WHITE,2,ref)
    for a in range(6):
        for b in range(7):
            box('reflector_prism',(247.5,sy-17.5+a*7,sz-21+b*7),(1.1,5.7,5.7),ALU,.7,ref)
    box('reflector_bracket',(278,sy,850),(33,34,95),STEEL,3,ref)
    E('a_beam_from',(-227.5,sy,sz+10),sensor);E('a_beam_to',(246.9,sy,sz+10),ref)
    # Heavy guided push cylinder, +X stroke 625 mm. Body is back from conveyor.
    py=730;pz=884
    body=cyl_x_mesh('cyl_body',(-750,py,pz),720,36,ALU)
    for x in [-1109,-390]:
        box('cylinder_endcap',(x,py,pz),(38,82,82),SHELL,5,body)
        for dy in [-26,26]:
            for dz in [-26,26]:cyl('cyl_end_screw',(x+(-20 if x< -750 else 20),py+dy,pz+dz),4.4,2.5,STEEL,body,(1,0,0),16)
    # Rod's actual local X axis = push axis, moving assembly is rod plus plate.
    rstart=-1020;rend=-235
    move=cyl_x_mesh('cyl_rod',((rstart+rend)/2,py,pz),rend-rstart,12,STEEL)
    req(box('push_plate',(-225,py,pz),(18,125,54),ALU,3,move))
    box('pusher_rubber_face',(-214.8,py,pz),(2.4,115,48),BLACK,1.5,move)
    for yy in [py-56,py+56]:
        rod('guided_support_rod',(-1100,yy,pz),(-390,yy,pz),7,STEEL,body,20)
    for xx in [-1010,-490]:
        box('cylinder_mount',(xx,py,820),(83,150,48),STEEL,4,body)
        box('cylinder_stand',(xx,py,405),(50,50,810),ALU,4,body)
        box('cylinder_foot',(xx,py,12),(113,113,24),STEEL,3,body)
    for i,x in enumerate([-1065,-440]):
        cyl('pneumatic_fitting',(x,py,pz+43),8,18,STEEL,body,sides=16)
    # Two solenoid status LEDs on the adjacent valve island.
    valves=E('solenoid_valve_island',(-750,py+136,790))
    box('valve_manifold',(-750,py+136,790),(175,75,40),ALU,4,valves)
    for i,x in enumerate([-805,-695]):
        box('solenoid_coil_'+str(i),(x,py+136,820),(58,47,35),EDGE,4,valves)
        color_led('valve_led_extend' if i==0 else 'valve_led_retract',(x,py+108,825),(.04,.76,.14),valves,(5,2,4))
        for side in [-1,1]:cyl('valve_fitting',(x+side*15,py+136,845),5.8,13,STEEL,valves,sides=14)
    # Air tubes kept behind rod/belt; not through moving assembly.
    tube('air_line_extend',[(-805,py+136,852),(-865,py+136,956),(-1065,py+60,956),(-1065,py,936)],3.7,BLUE,sides=10)
    tube('air_line_retract',[(-695,py+136,852),(-620,py+136,956),(-440,py+60,956),(-440,py,936)],3.7,BLUE,sides=10)
    # Packet stands on conveyor immediately in front of plate (initial X=0).
    pkt=E('packet',(0,py,880));box('packet_carton',(0,py,880),(100,150,60),packetmat,1.4,pkt)
    box('packet_fold',(0,py,910.2),(93,2,.4),carton,.05,pkt)
    for k in range(15):box('packet_barcode',(-34+k*4,py-75.25,882),(.8,.38,14),EDGE,.04,pkt)
    # Open box is deliberately LOWER than the belt. Rod and moving packet can
    # pass above near rim; free packet drops into the top opening.
    bx=457;by=py;bottom=580;rim=827;bw=365;bd=310
    req(box('transfer_chute',(246,py,842.5),(69,195,3),ALU,1.0,rot=(0,math.radians(9),0)))
    tgt=E('box_target',(bx,by,bottom));box('box_base',(bx,by,bottom+2),(bw,bd,4),carton,1,tgt)
    for xx in [bx-bw/2+2,bx+bw/2-2]:box('box_side',(xx,by,(bottom+rim)/2),(4,bd,rim-bottom),carton,.9,tgt)
    for yy in [by-bd/2+2,by+bd/2-2]:box('box_side',(bx,yy,(bottom+rim)/2),(bw-8,4,rim-bottom),carton,.9,tgt)
    # Open flaps folded outward, never obstruct rim/trajectory.
    for s in [-1,1]:
        box('box_folded_flap',(bx,by+s*(bd/2+51),rim-8),(bw,100,4),inside,1,tgt,rot=(s*math.radians(-8),0,0))
    box('box_support_deck',(bx,by,563),(402,354,34),ALU,3)
    for x in [bx-156,bx+156]:
        for y in [by-125,by+125]:box('box_support_leg',(x,y,273),(43,43,546),ALU,3);box('box_support_foot',(x,y,8),(79,79,16),STEEL,2)
    # Machine-side IP65 style enclosure with separable door and real empty rail.
    cx=-455;cy=-555;cz=612;cw,ch,cd=360,330,195;g=E('control_box',(cx,cy,cz))
    box('control_back',(cx,cy+cd/2-5,cz),(cw,10,ch),SHELL,3,g)
    for x in [cx-cw/2+5,cx+cw/2-5]:box('control_side',(x,cy,cz),(10,cd,ch),SHELL,2,g)
    for z in [cz-ch/2+5,cz+ch/2-5]:box('control_top_bottom',(cx,cy,z),(cw,cd,10),SHELL,2,g)
    box('control_mount_plate',(cx,cy+cd/2-18,cz),(cw-30,5,ch-30),ALU,2,g)
    rail('control_din_rail',cx,cy+cd/2-28,cz,300,35,g)
    E('a_rail',(cx,cy+cd/2-36,cz),g)
    door=E('door',(cx-cw/2,cy-cd/2-3,cz),g)
    box('control_door_panel',(cx,cy-cd/2-5,cz),(cw,9,ch),SHELL,4,door)
    box('door_gasket',(cx,cy-cd/2+1,cz),(cw-14,2,ch-14),EDGE,3,door)
    cyl('door_lock',(cx+cw/2-28,cy-cd/2-11,cz),10,7,STEEL,door,(0,-1,0),20)
    for z in [cz-105,cz+105]:cyl('door_hinge',(cx-cw/2,cy-cd/2-3,z),6,42,STEEL,g,(0,0,1),18)
    for x in [cx-100,cx,cx+100]:cyl('cable_gland',(x,cy,cz-ch/2-10),12,21,EDGE,g,sides=16)
    box('control_box_support',(-280,cy,cz),(45,105,120),STEEL,4,g)
    h.SPECS.update(conveyor_length_mm=2500,belt_width_mm=432,belt_surface_mm=850,belt_uv='U across belt, V along continuous travel; native +Y on top run',rod_axis_local_gltf='+X',stroke_mm=625,rod_retracted_tip_mm=-235,packet_dimensions_mm=[100,60,150],packet_push_start_x_mm=0,packet_landing_x_mm=461.4,box_inner_bounds_native_mm=[[278.5,579,584],[635.5,881,827]],box_rim_mm=827,guide_gap_y_mm=[595,865],push_y_mm=730,plate_width_y_mm=125,rod_overlap_with_guides=False,cutaway_parts=['door'],door_hinge_native_axis='Z',door_open_degrees=-110,triangles_limit=300000,proof_motion='Extended rod proof translates +625 mm, moves packet into box and drops it onto base.')
    return [((-3200,-4150,3150),(0,100,750),3400),((-1000,-1100,1250),(0,sy,sz),720),((-2400,800,1900),(0,py,800),1900)]

def plug(center=(0,0,6),parent=None,n='pn_connector',anchor='a_plug_tip'):
    x,y,z=center;g=E(n,center,parent)
    def p(dx,dy,dz):return(x+dx,y+dy,z+dz)
    # Narrow 8P8C nose mates with real recess; metal industrial shell behind.
    clear=h.material('plug translucent engineering plastic',(.72,.85,.88),0,.22,alpha=.40,trans=.15)
    box(n+'_nose_floor',p(0,-5.2,-4.1),(11.65,12.5,1.3),clear,.32,g)
    for side in [-1,1]:box(n+'_nose_side',p(side*5.4,-5.2,-.1),(1,12.5,7.4),clear,.28,g)
    box(n+'_nose_front',p(0,-11.0,-1.1),(11.65,.7,5.9),clear,.2,g)
    shield=E(n+'_metal_shell',p(0,7.4,0),g)
    # Each metal shell face can be hidden to show connector internals.
    for side in [-1,1]:req(box(n+'_metal_side_'+str(side),p(side*6.9,7.5,0),(1.4,17.5,10.5),ALU,.46,shield))
    req(box(n+'_metal_top',p(0,7.5,5),(14.8,17.5,1.4),ALU,.46,shield))
    req(box(n+'_metal_bottom',p(0,7.5,-5),(14.8,17.5,1.4),ALU,.46,shield))
    req(box(n+'_metal_rear',p(0,16.1,0),(14.5,1.4,10.4),ALU,.45,shield))
    box(n+'_insert',p(0,4,0),(11.3,9,6.7),FRONT,.45,g)
    pin_colors={1:('yellow',(.91,.77,.06)),2:('orange',(.93,.27,.035)),3:('white',(.86,.88,.85)),6:('blue',(.04,.25,.78))}
    for k in range(1,9):
        xx=(k-4.5)*1.02;req(box(n+'_gold_pin_'+str(k),p(xx,-8.4,3),(.65,5,1.05),GOLD,.05,g))
        if k in pin_colors:
            c,col=pin_colors[k];tube(n+'_wire_'+c,[p(xx,-5.5,1.7),p(xx,0,.6),p(xx*.72,7,-.1),p(xx*.45,16,-.2)],.43,M('PN '+c+' insulation',col),g,sides=8)
    box(n+'_latch_base',p(0,-7.7,-4.8),(4.9,3.5,1),clear,.22,g);box(n+'_latch_spring',p(0,-.75,-5.4),(4.6,11,1),clear,.2,g,rot=(math.radians(-8),0,0))
    for j in range(6):cyl(n+'_strain_relief_'+str(j),p(0,17.8+j*1.7,0),4.9-j*.22,1.8,GREEN,g,(0,1,0),24)
    E(anchor,p(0,-11.4,0),g);return g
def pnplug():
    setup('pn-plug');plug(n='pn_connector',anchor='a_plug_tip')
    h.SPECS.update(pin_count=8,connected_pins={'1':'yellow','2':'orange','3':'white','6':'blue'},cutaway_parts=['pn_connector_metal_shell'],tip_anchor='a_plug_tip',orientation='front +Z in GLB')
    return [((35,-58,44),(0,7,6),55),((8,-41,23),(0,-8,6),28),((25,-32,34),(0,5,6),45)]
def braided(n,a,b,cz,r,mat):
    # 24 continuous crossing shield strands, alternating winding senses.
    for side in [-1,1]:
        for q in range(12):
            points=[]
            N=max(20,math.ceil((b-a)/1.2))
            for k in range(N+1):
                x=a+(b-a)*k/N;theta=side*tau*(x-a)/21+tau*q/12
                rr=r+(.035 if side==1 else -.035)*cos(theta*12)
                points.append((x,rr*cos(theta),cz+rr*sin(theta)))
            tube(n+'_'+str(side)+'_'+str(q),points,.10,mat,sides=5)
def pncable():
    setup('pn-cable');cz=3.25
    # Jacket + braid + foil staged exposed layers. Continuous cores beneath.
    for a,b,tag in [(-500,-235,'left'),(235,500,'right')]:req(sleeve('jacket_'+tag,a,b,0,cz,3.25,2.84,GREEN))
    braidmat=M('tinned copper braided shield',(.42,.46,.49),.92,.28)
    foil=M('aluminum foil shielding',(.70,.73,.75),1,.25)
    for a,b,tag in [(-500,-155,'left'),(155,500,'right')]:
        # Mesh real braid in the exposed 80 mm, concealed under green sleeve elsewhere.
        sleeve('under_jacket_braid_'+tag,a,(-235 if tag=='left' else b),0,cz,2.80,2.67,braidmat) if tag=='left' else sleeve('under_jacket_braid_'+tag,235,b,0,cz,2.8,2.67,braidmat)
        ba,bb=(-235,-155) if tag=='left' else (155,235);braided('braid_'+tag,ba,bb,cz,2.74,braidmat)
    for a,b,tag in [(-500,-80,'left'),(80,500,'right')]:req(sleeve('foil_'+tag,a,b,0,cz,2.58,2.47,foil))
    for a,s in [(-80,1),(80,-1)]:
        vv=[];ff=[]
        for i in range(9):
            xx=a+s*i*1.55
            for j in range(25):
                ang=-.9+j/24*1.9;rr=2.58+.001*i+.09*i*i
                vv.append((xx,rr*cos(ang),cz+rr*sin(ang)))
        for i in range(8):
            for j in range(24):q=i*25+j;ff.append((q,q+1,q+26,q+25))
        fl=mesh('foil_peeled_'+str(a),vv,ff,foil,smooth=True);mo=fl.modifiers.new('foil thickness','SOLIDIFY');mo.thickness=.00010
    pairs=[('yellow',(.93,.76,.05),'orange',(.92,.28,.035),-.94,15),('white',(.86,.89,.85),'blue',(.04,.24,.75),.94,19)]
    for tag,c,tag2,c2,dy,pitch in pairs:
        N=math.ceil(1000/pitch*12);pts=[[],[]]
        for k in range(N+1):
            xx=-500+k*1000/N;phase=tau*(xx+500)/pitch
            for j in [0,1]:
                a=phase+j*pi;pts[j].append((xx,dy+.49*cos(a),cz+.49*sin(a)))
        req(tube('core_'+tag,pts[0],.46,M(tag+' insulation',c),sides=8));req(tube('core_'+tag2,pts[1],.46,M(tag2+' insulation',c2),sides=8))
    path=E('a_path')
    for i in range(201):h.empty(f'path_{i:03d}',(-500+5*i,0,cz),path)
    for s,tag in [(-1,'left'),(1,'right')]:
        g=plug((s*519,0,cz+.5),n='pn_plug_'+tag,anchor='a_plug_tip_'+tag);bpy.context.view_layer.update();g.rotation_euler.z=s*pi/2
        sleeve('plug_boot_'+tag,(-505 if s<0 else 493),(-493 if s<0 else 505),0,cz,3.6,2.7,GREEN)
    h.SPECS.update(cable_length_mm=1000,jacket_od_mm=6.5,pair_count=2,conductor_count=4,twisted_pairs=[['yellow','orange'],['white','blue']],lay_lengths_mm=[15,19],pin_map={'1':'yellow','2':'orange','3':'white','6':'blue'},path_children=201,shield_braid_exposed_mm=80,foil_exposed_mm=75,cutaway='Staged jacket, braid, foil, continuous exposed two twisted pairs with peeled foil edges',connector_count=2)
    return [((100,-550,340),(0,0,3.5),1135),((140,-110,85),(125,0,4),275),((0,-90,55),(0,0,4),200)]

def hardwire():
    setup('hardwired-bundle')
    # Open panel side. 48 independent control conductors fan into long tray.
    panel=E('panel',( -620,80,280));box('panel_mount_plate',(-620,83,290),(500,12,580),ALU,3,panel)
    box('panel_side_return',(-865,0,290),(12,180,580),SHELL,3,panel)
    for z in [110,255,400]:rail('panel_rail_'+str(z),-620,66,z,460,35,panel)
    # Two banks of 24 grey terminals, 5.2 mm pitch. Wires emerge from front/right.
    tray=E('tray',(350,0,65))
    box('tray_bottom',(350,0,65),(1500,135,5),ALU,1.0,tray)
    for y in [-67,67]:
        side=E('tray_side_front' if y<0 else 'tray_side_back',(350,y,88),tray)
        box('tray_wall',(350,y,91),(1500,4,50),STEEL,1,side)
        box('tray_top_lip',(350,y-(-1 if y<0 else 1)*4,115),(1500,9,4),ALU,1,side)
    for x in range(-365,1096,45):
        box('tray_rung',(x,0,69),(16,128,3),STEEL,.6,tray)
    for x in [-300,350,1000]:
        box('tray_mount',(x,0,39),(45,170,43),STEEL,2,tray)
    cols=[M('control wire blue',(.035,.19,.67)),M('control wire red',(.74,.035,.027)),M('control wire gray',(.40,.44,.48))]
    def smooth(ps):
        ps=list(map(V,ps));out=[]
        for i in range(len(ps)-1):
            a,b,c,d=ps[max(0,i-1)],ps[i],ps[i+1],ps[min(len(ps)-1,i+2)]
            for j in range(9):
                t=j/9;out.append(.5*(2*b+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t))
        return out+[ps[-1]]
    for i in range(48):
        bank=i//24;col=i%24;x=-788+col*13.5;z=400-bank*145;y=55
        g=E(f'terminal_{i:02d}',(x,y,z),panel)
        box('terminal_body',(x,y,z),(12.4,25,25),SHELL,.6,g);box('terminal_separator',(x+6,y-1,z),(.6,25,26),EDGE,.1,g)
        cyl('terminal_screw',(x,y-13.2,z+3),3.3,1,STEEL,g,(0,-1,0),18);box('terminal_slot',(x,y-13.85,z+3),(4.5,.3,.55),EDGE,.02,g)
        cyl('terminal_wire_well',(x,y-13.5,z-7),2.25,1.4,EDGE,g,(0,-1,0),16);E(f'a_wire_start_{i:02d}',(x,y-14.4,z-7),g)
        label('terminal_number_'+str(i),str(i+1),(x,y-13.8,z+9),2.8,g,EDGE)
        # Separate paths: nested Y lanes during fanout, compact 8 x 6 packing in tray.
        lane=i%8;layer=i//8;yy=-22+lane*6.25;zz=73+layer*3.5
        pts=[(x,y-14,z-7),(x,18,z-8),(x+13,-4-(i%4)*3,z-35),(x+33,yy-14,z-65),
             (-422-(i%6)*5,yy-7,zz+95+bank*6),(-370,yy,zz+35),(-310,yy,zz),(0,yy,zz),(520,yy,zz),(1090,yy,zz)]
        req(tube('wire_'+str(i).zfill(2),smooth(pts),1.13,cols[i%3],sides=8))
    h.SPECS.update(wire_count=48,conductor_mm2=.75,illustrated_insulated_wire_od_mm=2.26,tray_length_mm=1500,wire_colors=['blue','red','grey'],cutaway_parts=['tray_side_front'],note='Individual routed control wires; illustrative terminal strip, no electrical assignments.')
    return [((1950,-1800,1350),(100,0,220),2300),((-1000,-620,720),(-620,0,280),545),((430,-550,400),(350,0,90),720)]

BUILD={'packing-line':packing,'pn-remote-io':ifmodule,'pn-plc':plc,'pn-cable':pncable,'pn-plug':pnplug,'pn-drive':drive,'hardwired-bundle':hardwire}
def run(name):
    cams=BUILD[name]();h.export(name,cams)
if __name__=='__main__':
    names=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else list(BUILD)
    for n in names:run(n)
