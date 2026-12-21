"""EP32 request 194: preserve accepted geometry/anchors and revise three assets only.
All authored dimensions in mm, Blender Z up; output glTF +Y up/+Z front/metres.
"""
import sys, math, bpy
from pathlib import Path
from math import pi,tau,sin,cos
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).resolve().parent))
import ep32_build as b
V=Vector
ROOT=Path(__file__).resolve().parent/'ep32-195';ROOT.mkdir(exist_ok=True)
b.ROOT=ROOT;b.SRC=ROOT/'source';b.SRC.mkdir(exist_ok=True);b.PROOF=ROOT/'proof';b.PROOF.mkdir(exist_ok=True)
box,cyl,rod,tube,txt,plane,empty=b.box,b.cyl,b.rod,b.tube,b.txt,b.plane,b.empty
def recolor(name,mat):
    o=bpy.data.objects.get(name)
    if o and o.type=='MESH':o.data.materials.clear();o.data.materials.append(mat)
def mat(n,c,metal=0,rough=.45,em=0,alpha=1,trans=0,unique=False):return b.material(n,c,metal,rough,em,alpha,trans,unique)
def lamp(n,p,r,h,c,parent=None):
    b.REQ.append(n);return cyl(n,p,r,h,mat(n+'_independent',c,.02,.27,.14,unique=True),parent,sides=24)
def path(n,pts,r,m,parent=None,sides=10):return tube(n,pts,r,m,parent,sides)
def smooth_path(n,pts,r,m,parent=None,sides=10,sub=8):
    p=list(map(V,pts));out=[]
    for i in range(len(p)-1):
        a=p[max(0,i-1)];q=p[i];c=p[i+1];d=p[min(i+2,len(p)-1)]
        for j in range(sub):
            t=j/sub;out.append(.5*((2*q)+(-a+c)*t+(2*a-5*q+4*c-d)*t*t+(-a+3*q-3*c+d)*t*t*t))
    out.append(p[-1])
    # Parallel-transport the cross-section; unlike a fixed reference-axis switch,
    # this cannot flip a ring abruptly when the cable transitions to vertical.
    vv=[];ff=[];u=None
    for i,q in enumerate(out):
        t=(out[min(i+1,len(out)-1)]-out[max(i-1,0)]).normalized()
        if u is None:
            ref=V((0,0,1)) if abs(t.z)<.8 else V((1,0,0));u=t.cross(ref).normalized()
        else:
            u=(u-t*t.dot(u)).normalized()
        w=t.cross(u).normalized()
        for k in range(sides):a=tau*k/sides;vv.append(q+r*(cos(a)*u+sin(a)*w))
    for i in range(len(out)-1):
        for j in range(sides):ff.append((i*sides+j,i*sides+(j+1)%sides,(i+1)*sides+(j+1)%sides,(i+1)*sides+j))
    ff.extend([tuple(reversed(range(sides))),tuple(range((len(out)-1)*sides,len(out)*sides))]);return b.mesh(n,vv,ff,m,parent,smooth=True)

def room():
    main,close=b.build_room()
    # Preserve the original room envelope, camera coordinate origin and existing UVs/anchors.
    tile=mat('sealed antistatic grey tile',(.30,.335,.35),.025,.57);seam=mat('subtle grout joint',(.17,.20,.21),0,.67);wall=mat('painted light grey wall',(.57,.61,.62),0,.64);skirt=mat('dark grey protective skirting',(.22,.26,.28),.03,.52)
    recolor('room_floor',tile)
    for o in list(bpy.context.scene.objects):
        if o.name.startswith(('back_wall_','left_return','right_return')):recolor(o.name,wall)
    for x in range(-2400,2401,600):box('floor_joint_x',(x,0,.13),(2.5,4000,.26),seam)
    for y in range(-1400,1801,600):box('floor_joint_y',(0,y,.14),(6000,2.5,.28),seam)
    # Skirting follows inside wall faces; stop at door opening.
    for x,w in [(-1600,2800),(800,2000),(1860,120),(2940,120)]:box('back_skirting',(x,1870,50),(w,20,100),skirt,2)
    box('left_skirting',(-2870,1170,50),(20,1540,100),skirt,2);box('right_skirting',(2870,1470,50),(20,940,100),skirt,2)
    # A true framed door opening replaces the previous right wall slab (same outer envelope).
    bpy.data.objects.remove(bpy.data.objects['back_wall_right'],do_unlink=True)
    box('door_wall_jamb_left',(1860,1940,1400),(120,120,2800),wall,3);box('door_wall_jamb_right',(2940,1940,1400),(120,120,2800),wall,3);box('door_wall_header',(2400,1940,2475),(960,120,650),wall,3)
    door=mat('control-room painted steel door',(.38,.43,.45),.22,.42);doorframe=mat('door frame graphite',(.10,.14,.15),.23,.40)
    for x in [1920,2880]:box('door_jamb',(x,1878,1050),(44,70,2100),doorframe,3)
    box('door_frame_header',(2400,1878,2100),(1000,70,46),doorframe,3);box('door_leaf',(2400,1925,1044),(916,54,2088),door,5)
    # Inspection window, kick plate and physical handle on the closed leaf.
    box('door_window_frame',(2400,1895,1550),(270,9,440),doorframe,5);box('door_window',(2400,1889,1550),(240,5,410),mat('door vision panel',(.17,.39,.48),.22,.25),3)
    box('door_kick_plate',(2400,1895,125),(850,5,200),b.STEEL,2);box('door_handle_backplate',(2775,1892,1030),(54,12,160),b.STEEL,4);rod('door_lever',(2775,1885,1045),(2775,1830,1045),10,b.STEEL);rod('door_lever_grip',(2775,1830,1045),(2690,1830,1045),9,b.STEEL)
    for z in [180,1030,1890]:box('door_hinge',(1944,1900,z),(36,40,90),b.STEEL,3)
    sign=mat('door plaque graphite',(.055,.085,.10),.13,.42);box('control_room_sign',(2400,1869,2210),(875,14,108),sign,6);txt('sign_letters','ELECTRICAL CONTROL ROOM',(2400,1860,2210),39,b.WHITE)
    # Wall display is fixed high on the left rear wall, clear of the existing cabinet and window.
    wx,wz=-1020,2290
    box('wall_display_mount',(wx,1854,wz),(750,52,300),b.BLACK,10);box('wall_display_bezel',(wx,1816,wz),(1640,37,940),b.BLACK,11);plane('scr_wall',(wx,1796.8,wz),1600,900,b.SCREEN)
    box('wall_lamp_strip',(wx,1836,1747),(1050,70,112),b.BLACK,7)
    for i,(c,label) in enumerate([((.71,.03,.025),'ALARM'),((.92,.48,.025),'WARN'),((.035,.60,.15),'RUN'),((.10,.30,.8),'NET'),((.77,.82,.83),'READY')],1):
        x=wx+(i-3)*194;b.REQ.append('lamp_'+str(i));cyl('lamp_'+str(i),(x,1796,1748),25,12,mat('lamp_'+str(i)+'_independent',c,.03,.24,.2,unique=True),axis=(0,-1,0),sides=24);txt('lamp_label_'+str(i),label,(x,1798,1706),23,b.WHITE)
    # Desk props, all seated on the original 750 mm worktop rather than floating.
    phone=empty('desk_phone',(-744,610,750));ph=mat('phone dark ABS',(.038,.05,.056),0,.41);box('phone_base',(-744,610,766),(188,221,32),ph,11,phone);box('phone_key_panel',(-709,592,784),(100,143,10),b.CASE,3,phone);box('phone_lcd',(-710,676,787),(95,35,5),b.SCREEN,2,phone)
    for j in range(4):
        for i in range(3):box('phone_key',(-742+i*33,540+j*25,792),(23,17,7),b.BLACK,3,phone)
    box('handset_body',(-805,610,804),(49,180,36),ph,13,phone)
    for y in [535,685]:box('handset_receiver',(-805,y,809),(64,54,38),ph,11,phone)
    # A small coiled cord joins handset and base at the rear, no unsupported ends.
    pts=[(-805+4*cos(tau*i/12),704-i*.65,789+4*sin(tau*i/12)) for i in range(90)];path('phone_coil',pts,2.4,b.BLACK,phone,8)
    paper=mat('warm white paper',(.80,.82,.78),0,.86);ink=mat('printed ruled lines',(.22,.27,.28),0,.78);notebook=empty('notepad',(-475,429,750));box('notepad_cover',(-475,438,754),(151,203,8),mat('notebook navy cover',(.045,.09,.16),0,.55),3,notebook);box('notepad_pages',(-475,438,762),(144,193,8),paper,2,notebook)
    for i in range(12):box('notepad_rule',(-475,360+i*14,766.15),(124,.6,.26),ink,0,notebook)
    for i in range(8):cyl('notepad_binding',(-535+i*17,536,766),3.3,5.5,b.STEEL,notebook,axis=(1,0,0),sides=10)
    penmat=mat('blue pen barrel',(.04,.16,.36),.15,.37);rod('pen',(-414,368,771),(-431,490,771),4,penmat,notebook);rod('pen_tip',(-414,368,771),(-412,357,771),2.1,b.STEEL,notebook)
    # Real hollow mug: ring wall, closed base, beverage, handle.
    mug=empty('coffee_mug',(630,940,750));cer=mat('ceramic mug ivory',(.78,.79,.74),.04,.25);cyl('mug_base',(630,940,754),37,8,cer,mug,sides=32)
    vv=[];ff=[];N=40
    for z,r in [(758,39),(839,41),(758,34),(839,36)]:vv.extend((630+r*cos(tau*i/N),940+r*sin(tau*i/N),z) for i in range(N))
    for i in range(N):j=(i+1)%N;ff.extend([(i,j,N+j,N+i),(2*N+i,3*N+i,3*N+j,2*N+j),(i,2*N+i,2*N+j,j),(N+i,N+j,3*N+j,3*N+i)])
    b.mesh('mug_wall',vv,ff,cer,mug,smooth=True);cyl('coffee_surface',(630,940,824),35,1.6,mat('coffee',(.10,.045,.018),0,.37),mug,sides=36);path('mug_handle',[(668+24*sin(pi*i/24),940,776+49*i/24) for i in range(25)],5.8,cer,mug,10)
    tray=empty('document_tray',(1390,1040,750));traymat=mat('document tray graphite',(.09,.12,.14),0,.48)
    for z in [769,845]:
        box('tray_floor',(1390,1040,z),(245,250,12),traymat,3,tray);box('tray_back',(1390,1161,z+15),(245,10,40),traymat,2,tray)
        for x in [1272,1508]:box('tray_side',(x,1040,z+15),(9,250,40),traymat,2,tray)
        box('tray_papers',(1390,1040,z+10),(218,224,6),paper,2,tray)
    for x in [1276,1504]:
        for y in [930,1150]:box('tray_post',(x,y,800),(9,9,100),traymat,2,tray)
    # Cylindrical 3-colour stack tower on sturdy base; independently animated lamp materials.
    sx,sy=1520,420;stack=empty('desk_stack_light',(sx,sy,750));cyl('stack_base',(sx,sy,760),33,20,b.BLACK,stack,sides=28);cyl('stack_stem',(sx,sy,795),11,55,b.STEEL,stack,sides=20)
    for idx,(n,c) in enumerate([('stack_g',(.035,.65,.13)),('stack_y',(.96,.50,.025)),('stack_r',(.82,.035,.025))]):
        z=831+idx*32;lamp(n,(sx,sy,z),24,26,c,stack);cyl('stack_separator',(sx,sy,z+15),24.8,4,b.BLACK,stack,sides=24)
    cyl('stack_cap',(sx,sy,915),25,10,b.BLACK,stack,sides=24)
    # Desk cable grommet: dark seated ring with real descending cable paths.
    gx,gy=-83,1098;grom=empty('desk_cable_grommet',(gx,gy,750));cut=cyl('_temporary_grommet_cutter',(gx,gy,725),32,80,None,sides=48)
    desk=bpy.data.objects['control_desk_top'];bpy.context.view_layer.objects.active=desk;mod=desk.modifiers.new('true cable pass through','BOOLEAN');mod.operation='DIFFERENCE';mod.solver='EXACT';mod.object=cut;bpy.ops.object.modifier_apply(modifier=mod.name);bpy.data.objects.remove(cut,do_unlink=True)
    vv=[];ff=[];N=40
    for z,r in [(748,37),(755,37),(748,29),(755,29)]:vv.extend((gx+r*cos(tau*i/N),gy+r*sin(tau*i/N),z) for i in range(N))
    for i in range(N):j=(i+1)%N;ff.extend([(i,j,N+j,N+i),(2*N+i,3*N+i,3*N+j,2*N+j),(i,2*N+i,2*N+j,j),(N+i,N+j,3*N+j,3*N+i)])
    b.mesh('grommet_lip',vv,ff,b.BLACK,grom,smooth=True)
    for k,(x,col) in enumerate([(-385,b.BLACK),(210,b.BLACK),(1050,mat('desk ethernet patch lead',(.035,.16,.45),0,.43))]):
        p0=(x,932 if k<2 else 810,1020 if k<2 else 770);pts=[p0,(x,985,928 if k<2 else 780),(x,1020,850 if k<2 else 774),(gx+(k-1)*10,gy-28,786),(gx+(k-1)*10,gy,750),(gx+(k-1)*10,gy+6,688),(gx+(k-1)*10,gy+14,535),(gx+(k-1)*10,gy+17,420)]
        smooth_path('desk_drop_cable_'+str(k+1),pts,5.4,col,sides=8,sub=5)
    # Floor-standing PC, seated on feet under the left desk, front service vents/ports.
    px,py=-600,890;pc=empty('pc_tower',(px,py,0));tower=mat('PC steel enclosure',(.10,.135,.15),.29,.44)
    box('pc_tower_body',(px,py,225),(180,390,430),tower,8,pc);box('pc_front_panel',(px,py-197,225),(183,12,430),b.BLACK,5,pc)
    for dx in [-60,60]:
        for dy in [-135,135]:box('pc_foot',(px+dx,py+dy,5),(39,45,10),b.BLACK,3,pc)
    for z in range(70,270,17):box('pc_vent',(px,py-204,z),(135,2.4,5),b.CASE,1,pc)
    cyl('pc_power_button',(px-40,py-206,397),11,3,b.STEEL,pc,axis=(0,-1,0),sides=20);cyl('pc_power_indicator',(px-40,py-208,397),4,1.8,mat('pc green status',(.035,.55,.13),0,.28,.16),pc,axis=(0,-1,0),sides=16)
    for x in [px+20,px+49]:box('pc_usb',(x,py-205,397),(16,3,7),b.DARK,1,pc)
    # Cabinet retains exact original rail anchor. Recolour enclosure and mount plate; add duct/patch panel.
    cab=bpy.data.objects['network_cabinet'];ccx=-2050;front=1553;back=1875;rz=1390
    cabcoat=mat('network cabinet powder coated grey',(.13,.17,.19),.25,.44);mount=mat('light grey cabinet backplate',(.53,.58,.60),.19,.49);duct=mat('slotted grey wire duct',(.23,.28,.30),0,.57)
    for o in cab.children_recursive:
        if o.name.startswith(('cabinet_side','cabinet_back','cabinet_horizontal')):recolor(o.name,cabcoat)
        if o.name=='cabinet_mount_panel':recolor(o.name,mount)
    box('cabinet_task_light_housing',(ccx,1735,1789),(540,28,17),cabcoat,3,cab);box('cabinet_task_light_diffuser',(ccx,1735,1778),(515,23,5),mat('cabinet interior task light diffuser',(.88,.92,.94),0,.27,.55),2,cab)
    for z in [1223,1518]:
        # duct open toward front with side slots, separate removable lid
        box('wire_duct_back',(ccx,1829,z),(610,18,46),duct,2,cab);box('wire_duct_cover',(ccx,1770,z),(610,13,48),duct,2,cab)
        for x in range(-2335,-1764,20):
            for dz in [-23,23]:box('wire_duct_finger',(x,1800,z+dz),(10,48,7),duct,1,cab)
    # 12 patch jacks in one real recessed rack panel, individually named anchors.
    ppz=1660;ppy=1608;centres=[ccx+(i-5.5)*40 for i in range(12)]
    b.plate('patch_panel_face',(ccx-285,ccx+285),(ppz-22,ppz+22),ppy,[b.aperture(x,ppz) for x in centres],thick=2.0,parent=cab,mat=b.BLACK)
    box('patch_panel_back',(ccx,ppy+17,ppz),(570,10,44),cabcoat,2,cab)
    for x in [ccx-270,ccx+270]:box('patch_panel_mount_bracket',(x,1700,ppz),(22,175,44),b.STEEL,2,cab)
    for k,x in enumerate(centres,1):
        b.jack('patch_'+str(k),x,ppy-.15,ppz,cab);txt('patch_label_'+str(k),str(k),(x,ppy-.6,ppz+14.8),8,b.WHITE,cab)
    for i,k in enumerate([2,6,10]):
        x=centres[k-1];cm=mat('patch_lead_colour_'+str(i),[(.035,.21,.54),(.035,.43,.23),(.72,.40,.04)][i],0,.40)
        g=b.make_plug((x,1598,ppz),cab,'patch_plug_'+str(k));g.rotation_euler.z=pi
        # Cable exits toward room then bends down into the lower cable duct.
        pts=[(x,1587,ppz),(x,1557,ppz-12),(x+3,1535,1600),(x+9,1517,1510),(x+13,1510,1400),(x+23,1518,1325),(x+40,1542,1292),(x+55,1590,1280),(x+65,1650,1294),(x+68,1720,1309),(x+69,1797,1281),(x+69,1810,1240)]
        smooth_path('cabinet_patch_cable_'+str(k),pts,3.4,cm,cab,10,7)
    # Open glazed door at 100 degrees from closed, on actual left-side hinges.
    hinge_x=ccx-355;hinge_y=front-10;doorgrp=empty('cabinet_glass_door',(hinge_x,hinge_y,1390),cab,True);glass=mat('cabinet smoke safety glass',(.47,.61,.66),0,.15,alpha=.25,trans=.12)
    for z in [984,1796]:box('cabinet_door_horizontal',(ccx,hinge_y,z),(710,28,28),cabcoat,3,doorgrp)
    for x in [hinge_x+14,hinge_x+696]:box('cabinet_door_vertical',(x,hinge_y,1390),(28,28,840),cabcoat,3,doorgrp)
    box('cabinet_door_glass',(ccx,hinge_y+2,1390),(654,8,786),glass,1,doorgrp);box('cabinet_door_handle',(hinge_x+660,hinge_y-25,1390),(18,44,95),b.BLACK,4,doorgrp)
    for z in [1130,1650]:cyl('cabinet_hinge',(hinge_x,hinge_y,z),13,70,b.STEEL,cab,sides=16)
    doorgrp.rotation_euler.z=math.radians(-100)
    # Cable ladder supported by back wall and vertical drop into cabinet.
    traysteel=mat('galvanised cable ladder',(.36,.41,.44),.52,.41)
    # Above the display's top edge: no tray occluding or crossing the screen plane.
    for y in [1660,1810]:box('ceiling_tray_side',(60,y,2818),(4210,18,42),traysteel,2)
    for x in range(-1990,2120,180):box('ceiling_tray_rung',(x,1735,2805),(23,150,13),traysteel,2)
    for x in [-1950,-650,650,1950]:box('tray_wall_bracket',(x,1830,2790),(60,110,22),b.STEEL,3);rod('tray_brace',(x,1780,2790),(x,1876,2740),10,b.STEEL)
    for x in [ccx-72,ccx+72]:box('vertical_tray_side',(x,1835,2305),(16,55,990),traysteel,2)
    for z in range(1880,2800,80):box('vertical_tray_rung',(ccx,1813,z),(144,15,15),traysteel,1)
    for k,dx in enumerate([-34,0,34]):smooth_path('ceiling_network_cable_'+str(k),[(1800,1735+dx,2814),(0,1735+dx,2814),(-1880,1735+dx,2814),(-2020+dx,1800,2735),(-2050+dx,1812,2440),(-2050+dx,1812,1830),(-2050+dx,1812,1809)],6,b.BLACK,sides=9,sub=5)
    # Fire extinguisher on wall bracket near door; body supported by floor stand.
    ex,ey=1822,1755;ext=empty('fire_extinguisher',(ex,ey,0));red=mat('extinguisher red powder coat',(.64,.025,.018),.13,.38)
    cyl('extinguisher_foot',(ex,ey,12),79,24,b.BLACK,ext,sides=28);cyl('extinguisher_body',(ex,ey,225),67,410,red,ext,sides=32);cyl('extinguisher_neck',(ex,ey,440),24,34,red,ext,sides=24);box('extinguisher_valve',(ex,ey,464),(53,40,32),b.STEEL,5,ext);rod('extinguisher_handle',(ex-30,ey,482),(ex+65,ey,482),9,b.BLACK,ext);path('extinguisher_hose',[(ex+32,ey,467),(ex+93,ey-3,443),(ex+95,ey-7,340),(ex+75,ey-12,220)],8,b.BLACK,ext,10)
    box('extinguisher_label',(ex,ey-66,250),(70,3,103),b.WHITE,2,ext);txt('extinguisher_label_text','ABC',(ex,ey-68,269),20,b.BLACK,ext);box('extinguisher_wall_sign',(ex,1862,1000),(110,8,120),red,4);txt('extinguisher_sign_text','FIRE',(ex,1856,1000),28,b.WHITE)
    # Existing monitor/cabinet coordinates are unchanged; new desk view is wider for prop evidence.
    b.SPECS.update(screen_count=4,wall_display_mm=[1600,900],wall_lamp_count=5,stack_lamp_count=3,patch_ports=12,glass_door_deg=100,floor_joint_pitch_mm=600,desk_props=['phone','notepad+pen','mug','document tray','grommet/3 drops','stack light','PC tower'],cabinet_features=['open glass door','upper/lower duct','12 RJ45 patch panel','3 patch leads','light grey mount plate'],room_style='detailed plant control room; open front for camera access')
    return main,[(730,-2640,1670),(110,770,1240),3500]

def foil_normal():
    m=mat('aluminium foil shield',(.68,.70,.72),1.0,.25)
    # Tangent normal derived from small overlapping ridges. Embedded image, no plugin dependency.
    N=128;im=bpy.data.images.new('foil_crinkle_normal',width=N,height=N,alpha=True,float_buffer=False);im.colorspace_settings.name='Non-Color';pixels=[]
    def height(u,v):return .045*sin(tau*(3*u+2*v))+.032*sin(tau*(7*u-4*v+.15*sin(tau*3*v)))+.014*cos(tau*(13*u+9*v))
    for j in range(N):
        for i in range(N):
            u=i/N;v=j/N;dx=(height(u+1/N,v)-height(u-1/N,v))*.9;dy=(height(u,v+1/N)-height(u,v-1/N))*.9;n=V((-dx,-dy,.16)).normalized();pixels.extend((.5+.5*n.x,.5+.5*n.y,.5+.5*n.z,1))
    im.pixels.foreach_set(pixels);im.update();im.filepath_raw=str(ROOT/'foil-crinkle-normal.png');im.file_format='PNG';im.save();im.pack()
    nt=m.node_tree;tex=nt.nodes.new('ShaderNodeTexImage');tex.image=im;tex.extension='REPEAT';tex.interpolation='Linear';normal=nt.nodes.new('ShaderNodeNormalMap');normal.inputs['Strength'].default_value=.23;nt.links.new(tex.outputs['Color'],normal.inputs['Color']);nt.links.new(normal.outputs['Normal'],nt.nodes.get('Principled BSDF').inputs['Normal']);return m
def foil_sleeve(n,a,zend,cy,cz,m):
    # Preserve shield length. Thin (0.10 mm) foil with tiny physical longitudinal/diagonal wrinkles.
    N=36;xs=[a];x=a
    while x<zend-1e-6:
        step=1.6 if abs(x)<305 else 7.0;x=min(zend,x+step);xs.append(x)
    steps=len(xs)-1;v=[];uv=[];f=[];L=N+1;num=(steps+1)*L
    for layer in range(2):
        for i in range(steps+1):
            x=xs[i]
            for j in range(L):
                t=tau*j/N;wr=.018*sin(x*2.7+9*t+.73*sin(x*.19))+.011*cos(x*4.2-13*t+.45*cos(x*.27))+.008*sin(x*.75+3*t);r=2.62-.10*layer+wr
                # Tiny irregular curl at exposed ends, not a thick tube lip.
                enddist=min(x-a,zend-x);fl=.11*(1-min(enddist/2.6,1))*max(0,cos(t-2.2))**4;r+=fl
                v.append((x,cy+r*cos(t),cz+r*sin(t)));uv.append(((x-a)/9,j/N))
    for layer in range(2):
        k=layer*num
        for i in range(steps):
            for j in range(N):
                a0=k+i*L+j;q=(a0,a0+1,a0+L+1,a0+L);f.append(q if layer==0 else tuple(reversed(q)))
    for k in [0,steps*L]:
        for j in range(N):f.append((k+j,k+j+num,k+j+num+1,k+j+1))
    return b.mesh(n,v,f,m,uv=uv,smooth=True)
def cable():
    a,c=b.build_cable();m=foil_normal();cy,cz=0,3.25
    for n in ['foil_-500','foil_200']:bpy.data.objects.remove(bpy.data.objects[n],do_unlink=True)
    foil_sleeve('foil_-500',-500,-200,cy,cz,m);foil_sleeve('foil_200',200,500,cy,cz,m)
    # Local thin peeled/rolled edge flap attached to the foil near its right-hand cut.
    verts=[];uv=[]
    for i in range(13):
        t=i/12;ang=2.35+.24*sin(pi*t);r=2.61+.53*sin(pi*t*.90);x=-201.8+5.2*t
        for j in range(7):
            q=ang+(j/6-.5)*.92;rr=r+.035*sin(j*1.3+i*.73);verts.append((x,rr*cos(q),cz+rr*sin(q)));uv.append((t,j/6))
    faces=[]
    for i in range(12):
        for j in range(6):p=i*7+j;faces.append((p,p+1,p+8,p+7))
    flap=b.mesh('foil_peeled_edge',verts,faces,m,uv=uv,smooth=True);mod=flap.modifiers.new('foil 0.10mm sheet','SOLIDIFY');mod.thickness=.00010
    # Bare tinned copper drain remains continuous inside shield and visible on exposed span.
    drain=mat('bare tinned copper drain wire',(.63,.66,.68),.96,.27);pts=[(-500+i*2,-2.23+.045*sin(i*.18),cz+.07*sin(i*.10)) for i in range(501)];path('drain_wire',pts,.25,drain,sides=8);b.REQ.append('drain_wire')
    b.SPECS.update(foil_metallic=1.0,foil_roughness=.25,foil_nominal_thickness_mm=.10,foil_normal_embedded=True,drain_wire_diameter_mm=.5,drain_wire_continuous=True)
    return a,c

def plc():
    b.common('plc-eth');w,h,d=110,100,75;y=-37.5;b.din(w,h,d,y);b.plate('front_panel',(-53,53),(1,99),y,[b.aperture(34,55)],mat=b.BLACK)
    # Front fascia vertical seam, recessed communications port and compact CPU/I/O bank.
    box('cpu_side_seam',(12,y-.28,50),(1.3,.7,78),b.CASE,.16);box('model_accent',(-49,y-.7,74),(4,1.4,15),b.ORANGE,.4);txt('plc_model','PLC-ETH',(-23,y-.9,75),5.1,b.WHITE);txt('plc_description','COMPACT CPU',(-22,y-.9,69),2.6,b.WHITE)
    # Real screw terminals with Delta-style octal group labels: X0–X7, X10–X17; Y0–Y7, Y10–Y13.
    di=['X'+format(i,'o') for i in range(16)];do=['Y'+format(i,'o') for i in range(12)]
    b.term('term_di',0,y-1,90,16,[(n,'t_'+n) for n in di],pitch=6.0);b.term('term_do',-6,y-1,10,12,[(n,'t_'+n) for n in do],pitch=6.4)
    for i,n in enumerate(di):
        x=-47+(i%8)*7.0;z=60-(i//8)*9.5;b.led('led_'+n,(x,y-.65,z),(.038,.52,.13),size=(3.5,.84,2.2));txt('label_'+n,n,(x,y-.8,z+3.1),1.9,b.WHITE)
    for i,n in enumerate(do):
        x=-47+(i%8)*7.0;z=40-(i//8)*9.5;b.led('led_'+n,(x,y-.65,z),(.93,.45,.028),size=(3.5,.84,2.2));txt('label_'+n,n,(x,y-.8,z+3.1),1.9,b.WHITE)
    b.jack('port_eth',34,y-.15,55);b.led('led_link',(29,y-.62,64),(.035,.65,.15));b.led('led_act',(39,y-.62,64),(.94,.42,.027));txt('eth_label','ETHERNET',(34,y-.8,69.5),2.6,b.WHITE)
    b.led('led_run',(24,y-.62,79),(.035,.65,.13));b.led('led_err',(43,y-.62,79),(.9,.03,.022));txt('run_label','RUN',(24,y-.8,83),2.3,b.WHITE);txt('err_label','ERR',(43,y-.8,83),2.3,b.WHITE)
    b.term('term_485',34,y-.8,31,3,[('D+','t_dp'),('D-','t_dm'),('SG','t_sg')],pitch=5.08);txt('rs485_label','RS-485',(34,y-.8,38.5),2.85,b.WHITE)
    b.term('term_24v',43,y-.8,10,2,[('+',None),('-',None)],pitch=5.08);txt('supply_label','24V',(43,y-.8,18.5),2.6,b.WHITE)
    # Removable terminal end stops, DIN clip already provided by generic housing assembly.
    for x in [-50,50]:box('terminal_end_guard',(x,y-.4,89),(3,3,10),b.CASE,.35)
    b.SPECS.update(dimensions_requested_mm=[110,100,75],input_count=16,output_count=12,io_address_style='octal (Delta DVP-style, generic no logo)',di_labels=di,do_labels=do,led_count=32,port_count=1,contact_count_per_port=8,rs485_terminals=['D+','D-','SG'])
    return [(119,-185,155),(0,-6,50),165],[(38,-106,90),(18,y,54),100]

BUILD={'scada-room':room,'rj45-cable-cutaway':cable,'plc-eth':plc}
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else list(BUILD)
    for n in args:
        cams=BUILD[n]();b.export(n,list(cams))
        if n=='rj45-cable-cutaway':
            # Normal-mapped foil needs exported tangent frames for portable GLB rendering.
            bpy.ops.export_scene.gltf(filepath=str(ROOT/(n+'.glb')),export_format='GLB',export_yup=True,export_apply=True,export_animations=False,export_cameras=False,export_lights=False,export_texcoords=True,export_normals=True,export_tangents=True)
