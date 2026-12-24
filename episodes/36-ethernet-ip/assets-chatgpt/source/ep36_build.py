"""EP36 original industrial teaching models. Build in Blender native mm, export metres.
Native front -Y and up +Z; glTF front +Z and up +Y. No vendor CAD/textures.
blender -b -t 6 --python ep36-assets/source/ep36_build.py
"""
import bpy,bmesh,math,json,sys,hashlib,os
from pathlib import Path
from mathutils import Vector as V, Quaternion
from math import sin,cos,pi,tau
OUT=Path(__file__).resolve().parent.parent
SRC=OUT/'source';SRC.mkdir(parents=True,exist_ok=True)
PROOF=OUT/'proof';PROOF.mkdir(exist_ok=True)
ASSETS=['eip-plc','eip-adapter','eip-drive','switch-unmanaged','switch-managed','eth-cable','m12-plug','ip-camera','packaging-line']
R=None;M={};CACHE={};REQ={};PORTS={};CAM=[];SPEC={};ANCHORS={}
def mm(v):return V(v)*.001
def gl(v):return [round(v.x*1000,6),round(v.z*1000,6),round(-v.y*1000,6)]
def mat(n,c,metal=0,rough=.42,em=0,alpha=1,unique=False):
    if n in M and not unique:return M[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;m.diffuse_color=(*c,alpha);p=m.node_tree.nodes.get('Principled BSDF')
    for k,v in [('Base Color',(*c,alpha)),('Metallic',metal),('Roughness',rough),('Emission Color',(*c,1)),('Emission Strength',em),('Alpha',alpha)]:p.inputs[k].default_value=v
    if alpha<1:m.surface_render_method='DITHERED'
    M[n]=m;return m
def obj(n,data,p=(0,0,0),parent=None):
    o=bpy.data.objects.new(n,data);bpy.context.scene.collection.objects.link(o)
    parent=parent or R
    if parent:
        o.parent=parent
        # all construction transforms before rotation; world positions are intentional.
        pos=V((0,0,0));q=parent
        while q:pos+=q.location;q=q.parent
        o.location=mm(p)-pos
    else:o.location=mm(p)
    return o
def req(o,kind='node'):REQ[o.name]=kind;return o
def E(n,p=(0,0,0),parent=None,kind='node'):
    o=obj(n,None,p,parent);o.empty_display_size=.003;return req(o,kind)
def anchor(n,p,parent=None,into=None):
    o=E(n,p,parent,'anchor')
    # local native -Y -> glTF +Z, is the declared pointing axis.
    if into is not None:
        o.rotation_mode='QUATERNION';o.rotation_quaternion=V((0,-1,0)).rotation_difference(V(into).normalized())
        o['axis_local_gltf']='+Z';ANCHORS[n]={'axis_native':list(V(into).normalized())}
    return o
def mesh(n,vs,fs,m,p=(0,0,0),parent=None,smooth=False,uv=None):
    d=bpy.data.meshes.new(n);d.from_pydata([mm(v) for v in vs],[],fs);d.update();d.materials.append(m)
    if smooth:
        for f in d.polygons:f.use_smooth=True
    if uv:
        layer=d.uv_layers.new(name='UVMap')
        for l in d.loops:layer.data[l.index].uv=uv[l.vertex_index]
    return obj(n,d,p,parent)
def box(n,p,d,m,b=.0,parent=None,rotation=None):
    key=(tuple(round(float(x),6) for x in d),m.name,round(b,5))
    if key not in CACHE:
        a,c,f=(v/2 for v in d);verts=[(-a,-c,-f),(a,-c,-f),(a,c,-f),(-a,c,-f),(-a,-c,f),(a,-c,f),(a,c,f),(-a,c,f)]
        faces=[(0,3,2,1),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)]
        me=bpy.data.meshes.new('box_'+str(len(CACHE)));me.from_pydata([mm(v) for v in verts],[],faces);me.update();me.materials.append(m)
        if b:
            bm=bmesh.new();bm.from_mesh(me);bmesh.ops.bevel(bm,geom=list(bm.edges),offset=min(b,min(d)*.24)*.001,segments=2,profile=.5,affect='EDGES',clamp_overlap=True);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(me);bm.free();me.update()
        CACHE[key]=me
    o=obj(n,CACHE[key],p,parent)
    if rotation:o.rotation_euler=rotation
    return o
def cyl(n,p,r,d,m,parent=None,axis=(0,0,1),N=24):
    key=('cyl',r,d,m.name,N)
    if key not in CACHE:
        v=[(r*cos(tau*k/N),r*sin(tau*k/N),z) for z in [-d/2,d/2] for k in range(N)]
        f=[tuple(reversed(range(N))),tuple(range(N,2*N))]+[(k,(k+1)%N,(k+1)%N+N,k+N) for k in range(N)]
        me=bpy.data.meshes.new('cyl_'+str(len(CACHE)));me.from_pydata([mm(vv) for vv in v],[],f);me.update();me.materials.append(m)
        for q in list(me.polygons)[2:]:q.use_smooth=True
        CACHE[key]=me
    o=obj(n,CACHE[key],p,parent);o.rotation_mode='QUATERNION';o.rotation_quaternion=V(axis).to_track_quat('Z','Y');return o
def rod(n,a,b,r,m,parent=None,N=16):
    a,b=V(a),V(b);return cyl(n,(a+b)/2,r,(b-a).length,m,parent,b-a,N)
def ring(n,p,ro,ri,d,m,parent=None,axis=(0,1,0),N=32):
    key=('ring',ro,ri,d,m.name,N)
    if key not in CACHE:
        v=[(r*cos(tau*k/N),r*sin(tau*k/N),z) for r,z in [(ro,-d/2),(ro,d/2),(ri,-d/2),(ri,d/2)] for k in range(N)]
        f=[]
        for k in range(N):
            j=(k+1)%N;f.extend([(k,j,N+j,N+k),(2*N+k,3*N+k,3*N+j,2*N+j),(k,2*N+k,2*N+j,j),(N+k,N+j,3*N+j,3*N+k)])
        me=bpy.data.meshes.new('ring_'+str(len(CACHE)));me.from_pydata([mm(vv) for vv in v],[],f);me.update();me.materials.append(m)
        for q in me.polygons:q.use_smooth=True
        CACHE[key]=me
    o=obj(n,CACHE[key],p,parent);o.rotation_mode='QUATERNION';o.rotation_quaternion=V(axis).to_track_quat('Z','Y');return o
def text(n,s,p,size,m,parent=None,back=False,rot=None):
    d=bpy.data.curves.new(n,'FONT');d.body=s;d.size=size*.001;d.align_x='CENTER';d.align_y='CENTER';d.resolution_u=3;d.materials.append(m)
    o=obj(n,d,p,parent);o.rotation_euler=rot or (pi/2,0,pi if back else 0)
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg),depsgraph=dg);me.name=n+'_font';pa=o.parent;loc=o.location.copy();rot=o.rotation_euler.copy();bpy.data.objects.remove(o,do_unlink=True)
    q=bpy.data.objects.new(n,me);bpy.context.scene.collection.objects.link(q);q.parent=pa;q.location=loc;q.rotation_euler=rot;return q
def screen(n,p,w,h,parent=None):
    x,y,z=p;return req(mesh(n,[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],M['screen'],p,parent,uv=[(0,0),(1,0),(1,1),(0,1)]),'display')
def led(n,p,c='green',parent=None,d=(2.8,.7,2.0)):
    colors={'green':(.025,.58,.09),'amber':(.94,.38,.02),'red':(.68,.015,.018),'off':(.06,.075,.077),'blue':(.045,.24,.78)}
    return req(box(n,p,d,mat(n+'_independent',colors[c],.02,.29,.21 if c!='off' else 0,unique=True),.22,parent),'led')
def screw(n,p,r=1.4,parent=None,back=False):
    x,y,z=p;sign=1 if back else -1;cyl(n,p,r,.65,M['steel'],parent,(0,1,0),16);box(n+'_slot',(x,y+sign*.34,z),(r*1.5,.06,.24),M['inkdark'],0,parent)
def vent(n,x,y,z,w,h,count,parent=None,side=False):
    # Recess-color vent slots surrounded by a recessed lip. Visible and separate as one assembly group.
    g=E(n,(x,y,z),parent)
    for k in range(count):
        zz=z+(k-(count-1)/2)*h/count
        box(n+'_slot_'+str(k),(x,y,zz),(.32,w,1.05) if side else (w,.32,1.05),M['dark'],.13,g)
    return g
def rail(n,x,y,z,w,parent=None):
    # back plane y+4; front lip y-4. Real top-hat cross-section, no solid filled block.
    g=E(n,(x,y,z),parent);s=M['steel']
    box(n+'_web',(x,y+3,z),(w,1.5,27),s,.25,g)
    for sign in [-1,1]:
        box(n+'_riser_'+str(sign),(x,y,z+sign*13.7),(w,7.0,1.5),s,.2,g)
        box(n+'_lip_'+str(sign),(x,y-3,z+sign*16),(w,1.7,5.3),s,.2,g)
    for xx in [x-w*.31,x+w*.31] if w>55 else [x]:box(n+'_slot_'+str(xx),(xx,y+2.2,z),(9,.16,3),M['dark'],.5,g)
    return g
def din_mount(x,rear,z,w,parent=None,addrail=True):
    g=E('din_clip',(x,rear,z),parent)
    box('clip_base',(x,rear+1.4,z),(min(w,34),3.2,40),M['edge'],.6,g)
    for k in [-1,1]:box('clip_hook_'+str(k),(x,rear+3.3,z+k*16),(min(w,34),4.2,4.6),M['steel'],.45,g)
    box('rail_release',(x,rear+3.5,z-25),(min(w-3,18),5,11),M['orange'],.7,g)
    if addrail:rail('rail',x,rear+8,z,w+18,parent)
    anchor('a_mount',(x,rear+12,z),parent,into=(0,1,0))
def plate(n,xmin,xmax,zmin,zmax,y,holes,parent=None,m=None,thick=1.8):
    """True through holes; build only extant panel rectangles, not painted sockets."""
    m=m or M['front'];xs=sorted(set([xmin,xmax,*[x for h in holes for x in h[:2]]]));zs=sorted(set([zmin,zmax,*[z for h in holes for z in h[2:]]]));g=E(n,(0,0,0),parent)
    for i,(a,b) in enumerate(zip(xs,xs[1:])):
        for j,(c,d) in enumerate(zip(zs,zs[1:])):
            if any(a>=h[0]-1e-6 and b<=h[1]+1e-6 and c>=h[2]-1e-6 and d<=h[3]+1e-6 for h in holes):continue
            box(n+'_tile_%d_%d'%(i,j),((a+b)/2,y+thick/2,(c+d)/2),(b-a,thick,d-c),m,0,g)
    return g
def hole(x,z):return (x-7.25,x+7.25,z-6.85,z+6.85)
def jack(n,x,y,z,parent=None,anchor_name=None,pins=8):
    """Face y; insertion into +Y. Tip seat 8 mm inside. Mesh shell has actual open centre."""
    g=E(n,(x,y,z),parent,'port');anchor_name=anchor_name or 'a_'+n
    a=anchor(anchor_name,(x,y+8,z),g,into=(0,1,0))
    w=14.0;hh=13.2
    for k,xx,zz,ww,h in [('left',-6.55,0,.9,hh),('right',6.55,0,.9,hh),('top',0,6.15,12.2,.9),('bottom',0,-6.15,12.2,.9)]:
        box(n+'_metal_'+k,(x+xx,y+4.65,z+zz),(ww,9.3,h),M['silver'],.14,g)
    box(n+'_back',(x,y+9.55,z),(12.2,.6,11.2),M['dark'],.15,g)
    # spring bars clear of male housing and located in eight separate channels.
    for k in range(pins):
        xx=x+(k-(pins-1)/2)*1.04
        box(n+'_contact_'+str(k+1),(xx,y+5.15,z+4.93),(.45,8.35,.34),M['gold'],.09,g)
    for xx in [-4.9,4.9]:box(n+'_ledge_'+str(xx),(x+xx,y+4.5,z-5.28),(2.2,7.0,.65),M['edge'],.12,g)
    PORTS[n]={'anchor':anchor_name,'insertion_depth_mm':8,'face_native_mm':[x,y,z],'contacts':pins,'cavity_mm':[12.2,11.4,9.25],'mating':'RJ45' if pins==8 else 'console only'}
    return g
def terminal(n,x,y,z,count,pitch=6,parent=None,labels=None):
    g=E(n,(x,y,z),parent);w=count*pitch+1.6
    box(n+'_body',(x,y+3.4,z),(w,7.0,9.5),M['edge'],.5,g)
    for i in range(count):
        xx=x+(i-(count-1)/2)*pitch;cyl(n+'_well'+str(i),(xx,y-.16,z+1),1.8,.45,M['dark'],g,(0,-1,0),16);screw(n+'_screw'+str(i),(xx,y-.49,z+1),1.16,g)
        cyl(n+'_entry'+str(i),(xx,y+3,z-4.8),1.35,.35,M['dark'],g,(0,0,1),16)
        if labels:text(n+'_label'+str(i),labels[i],(xx,y-.35,z-3.0),1.5,M['white'],g)
    return g
def housing(n,x,w,H,d,y,parent=None,ports=(),face_mat=None,case_mat=None,extra_holes=()):
    # Rear bulk ends behind a 12 mm recessed connector bay; front frame doesn't occupy port interior.
    g=E(n,(x,0,H/2),parent);yback=y+d;cm=case_mat or M['shell']
    box(n+'_body',(x,(y+12+yback)/2,H/2),(w,yback-y-12,H),cm,1.2,g)
    for s in [-1,1]:box(n+'_cheek_'+str(s),(x+s*(w/2-1.1),y+6.5,H/2),(2.2,13,H),cm,.6,g)
    for zz in [1,H-1]:box(n+'_cap_'+str(zz),(x,y+6.5,zz),(w-4.2,13,2.1),cm,.35,g)
    plate(n+'_face',x-w/2+1.15,x+w/2-1.15,1.15,H-1.15,y,[hole(a,b) for a,b in ports]+list(extra_holes),g,face_mat or M['front'])
    return g
def start(n):
    global R,M,CACHE,REQ,PORTS,CAM,SPEC,ANCHORS
    bpy.ops.wm.read_factory_settings(use_empty=True);R=None;M={};CACHE={};REQ={};PORTS={};CAM=[];SPEC={};ANCHORS={}
    R=obj(n,None);R.empty_display_size=.01;bpy.context.scene.unit_settings.system='METRIC'
    for key,c,metal,rough in [('shell',(.47,.49,.51),0,.36),('front',(.115,.155,.18),0,.42),('face_light',(.31,.34,.35),0,.4),('edge',(.043,.054,.064),0,.52),('dark',(.009,.014,.018),0,.63),('inkdark',(.015,.022,.028),0,.52),('white',(.89,.92,.925),0,.48),('steel',(.44,.49,.53),.78,.35),('silver',(.57,.61,.64),.85,.27),('gold',(.82,.51,.105),.75,.3),('screen',(.009,.023,.028),.12,.22),('accent',(.055,.29,.34),.2,.36),('orange',(.82,.255,.034),0,.4),('green',(.04,.43,.13),0,.42),('cable',(.025,.35,.24),0,.47),('black',(.022,.029,.035),0,.63),('cardboard',(.47,.25,.105),0,.66),('carton_edge',(.27,.13,.049),0,.65),('blue',(.043,.18,.36),.15,.41)]:
        mat(key,c,metal,rough)
    mat('displaygreen',(.27,.92,.48),0,.32,.5);mat('glass',(.65,.82,.88),0,.15,0,.25);mat('lens',(.016,.078,.12),.36,.14);mat('copper',(.66,.29,.07),.85,.32);mat('yellow',(.78,.53,.055),0,.40)
def label(n,s,p,size=2.8,parent=None,m=None):return text(n,s,p,size,m or M['white'],parent)
def display(n,x,y,z,w,h,s,parent=None):
    box(n+'_bezel',(x,y-.65,z),(w+3,1.3,h+3),M['edge'],.7,parent);screen(n,(x,y-1.36,z),w,h,parent)
    st=E(n+'_state',(x,y-1.41,z),parent)
    for i,c in enumerate(s):
        if c!=' ': label(n+'_char_'+str(i),c,(x+(i-(len(s)-1)/2)*w/len(s),y-1.45,z),h*.62,st,M['displaygreen'])
    return st
def io_module(n,x,y,H,w,d,num,parent=None,compact=False):
    g=E(n,(x,0,H/2),parent);box(n+'_body',(x,y+d/2,H/2),(w-.45,d,H),M['shell'],.75,g)
    box(n+'_face',(x,y-.38,H/2),(w-1.2,.76,H-3.0),M['front'],.45,g);box(n+'_accent',(x,y-.87,H-6),(w-1.2,.23,5.5),M['accent'],.25,g)
    label(n+'_title','DI' if num%2 else 'DO',(x,y-1.03,H-6),2.3 if not compact else 3.0,g)
    top=H-14
    for k in range(8):
        z=top-k*(5.3 if compact else 3.4);ln=f'ch{k}_led' if n=='io_module_1' and not compact else f'{n}_ch{k}_led'
        led(ln,(x-w*.20,y-1.0,z),'green' if k in [0,2,5] else 'off',g,(2.0,.55,1.8));label(n+'_ch_num_'+str(k),str(k),(x+w*.17,y-1.22,z),1.45,g)
    # Screw-terminal bank physically attached to lower face, no floating lids.
    zc=H*.21;box(n+'_terminal_bank',(x,y-1.5,zc),(w-1.9,3.4,H*.36),M['edge'],.6,g)
    for k in range(8 if compact else 4):
        zz=zc+(k-((8 if compact else 4)-1)/2)*(H*.033 if compact else H*.059)
        cyl(n+'_termwell_'+str(k),(x,y-3.3,zz),1.5 if compact else 1.15,.36,M['dark'],g,(0,-1,0),12);screw(n+'_terminal_'+str(k),(x,y-3.6,zz),.95 if compact else .72,g)
    box(n+'_release',(x,y-1.25,3.5),(w-3,1.0,4),M['orange'],.35,g)
    box(n+'_rail_clip',(x,y+d+2.0,H/2),(w-2,4.2,32),M['edge'],.4,g)
    for sg in [-1,1]:box(n+'_rail_hook_'+str(sg),(x,y+d+4.1,H/2+sg*15.5),(w-2,3.2,4.2),M['edge'],.3,g)
    return g
def plc():
    start('eip-plc');H=144;w=102;d=136;x=-22;y=-68
    ports=[(x-22,45),(x+3,45)];g=housing('controller',x,w,H,d,y,ports=ports)
    for i,tag in enumerate(['a1','a2']):
        px,pz=ports[i];jack('port_'+tag,px,y,pz,g,'a_port_'+tag);label('port_'+tag+'_label',tag.upper(),(px,y-.15,pz-10),3.1,g)
        led('led_link_'+tag,(px-4.0,y-.5,pz+9.7),'green',g,(2.3,.7,1.8));led('led_act_'+tag,(px+4.0,y-.5,pz+9.7),'amber',g,(2.3,.7,1.8));led('led_net_'+tag,(px,y-.48,pz+16.5),'green',g)
    box('controller_header',(x,y-.55,136),(w-3,1.1,12),M['accent'],.5,g)
    label('model_label','COMPACT CONTROLLER',(x,y-1.18,136),4.2,g)
    display('disp',x-13,y,113,53,13,'RUN ',g)
    for i,(n,c) in enumerate([('ok','green'),('run','green'),('force','off'),('sd','green')]):
        xx=x-32+i*18;led('led_'+n,(xx,y-.55,98),c,g);label('label_'+n,n.upper(),(xx,y-.85,93),2.8,g)
    # right-hand rotary mode key; visible RUN/REM/PROG lettering and slot.
    kx=x+35;kz=112;gk=E('keyswitch',(kx,y-1.8,kz),g)
    cyl('key_bezel',(kx,y-.72,kz),6,1.35,M['silver'],g,(0,-1,0));cyl('key_switch',(kx,y-2,kz),4.6,1.6,M['edge'],gk,(0,-1,0));box('key_slot',(kx,y-2.85,kz),(1.1,.18,5.7),M['silver'],.13,gk)
    label('key_run','RUN',(kx,y-.12,121),2.2,g);label('key_rem','REM',(kx+10,y-.12,112),2.1,g);label('key_prog','PROG',(kx,y-.12,103),2.1,g)
    # SD door, USB, power terminals, bottom ventilation.
    box('sd_cover',(x+28,y-.5,77),(21,1.1,11),M['edge'],.7,g);label('sd_label','SD',(x+28,y-1.15,77),3,g)
    box('usb_shell',(x+32,y-.46,48),(13,1.2,7.6),M['silver'],.4,g);box('usb_recess',(x+32,y-1.11,48),(9.5,.12,4.6),M['dark'],.2,g);label('usb_label','USB',(x+32,y-.7,39),2.7,g)
    terminal('mod_power',x-23,y-1,15,3,6,g,['+','-','PE']);terminal('sa_power',x+24,y-1,15,3,6,g,['+','-','PE'])
    label('mod_power_label','MOD POWER',(x-23,y-.6,23),2.7,g);label('sa_power_label','SA POWER',(x+24,y-.6,23),2.7,g)
    for side in [-1,1]:vent('controller_vent_'+str(side),x+side*(w/2+.12),y+68,76,39,65,12,g,True)
    for i in range(2):io_module('local_io_'+str(i+1),x+w/2+11+i*22,y+19,144,22,117,i+1,R,True)
    box('controller_rail_bridge',(x,y+d+2.4,72),(w-12,4.8,32),M['edge'],.5,g)
    din_mount(0,y+d,72,146)
    SPEC.update(controller_envelope_mm=[102,144,136],local_io_count=2,status_chars=4,reference_family='CompactLogix 5380 class')
    CAM.extend([('front',(0,-1,.04),None,None),('threequarter',(.40,-1,.30),None,None),('ports',(.12,-1,.10),[x-9,y,46],[87,62])])
def rot_dial(n,x,y,z,parent):
    # GlTF +Z rotation: -36 degrees per digit clockwise from front. Printed ring stays fixed.
    cyl(n+'_bezel',(x,y-.48,z),8.95,.95,M['edge'],parent,(0,-1,0),48)
    cyl(n+'_ring',(x,y-1.03,z),8.3,.2,M['face_light'],parent,(0,-1,0),48)
    for k in range(10):
        a=tau*k/10;tx=x+6.62*sin(a);tz=z+6.62*cos(a);label(n+'_digit_'+str(k),str(k),(tx,y-1.18,tz),1.9,parent,M['inkdark'])
    g=E(n,(x,y-1.22,z),parent,'rotary');cyl(n+'_knob',(x,y-1.78,z),4.3,1.18,M['shell'],g,(0,-1,0),32)
    # Painted arrow inserted as closed triangular mesh on knob; points exactly at 0.
    mesh(n+'_pointer',[(-.8,0,-.8),(.8,0,-.8),(.8,0,1.55),(1.8,0,1.55),(0,0,3.65),(-1.8,0,1.55),(-.8,0,1.55)],[(0,1,2,3,4,5,6)],M['dark'],(x,y-2.42,z),g)
    box(n+'_slot',(x,y-2.44,z-1.85),(2.7,.12,.6),M['edge'],.08,g)
    return g
def adapter():
    start('eip-adapter');H=77.5;w=73;d=133.4;x=-24.2;y=-66.7;ps=[(x-12,23.3),(x+12,23.3)]
    g=housing('adapter_body',x,w,H,d,y,ports=ps);box('adapter_header',(x,y-.65,72.7),(w-3,1.3,6.8),M['accent'],.4,g);label('adapter_title','ETHERNET I/O ADAPTER',(x,y-1.42,73),3.2,g)
    for i,(n,xx) in enumerate(zip(['rot_100','rot_10','rot_1'],[x-22,x,x+22])):
        rot_dial(n,xx,y,52.2,g);label(n+'_place',['100','10','1'][i],(xx,y-.3,40.5),2.3,g)
    for i,(xx,zz) in enumerate(ps,1):
        jack('port_'+str(i),xx,y,zz,g,'a_port_'+str(i));label('port_number_'+str(i),'P'+str(i),(xx,y-.4,13.3),2.6,g);led('led_link_'+str(i),(xx-4.2,y-.48,32.5),'green',g,(2,.65,1.6));led('led_act_'+str(i),(xx+4.2,y-.48,32.5),'amber',g,(2,.65,1.6))
    for n,xx in [('mod',x-27),('net',x+27)]:
        led('led_'+n,(xx,y-.52,7.1),'green',g,(2.4,.72,1.8));label('led_'+n+'_label',n.upper(),(xx,y-.65,3.6),2.3,g)
    terminal('adapter_power',x,y-.5,5.8,2,5,g,['+','-'])
    # Four 12.1-mm I/O slices, backed against same rail. Rear-depth difference is real.
    for i in range(4):io_module('io_module_'+str(i+1),x+w/2+6.05+12.1*i,y+d-56.6,H,12.1,56.6,i+1)
    box('adapter_rail_bridge',(x,y+d+2.4,H/2),(w-12,4.8,32),M['edge'],.5,g)
    din_mount(0,y+d,H/2,121.4)
    SPEC.update(adapter_envelope_mm=[73,77.5,133.4],io_slice_width_mm=12.1,io_count=4,rotary_nodes=['rot_100','rot_10','rot_1'],default_digits='000',rotation_gltf_degrees_per_digit=-36,rotation_axis_local_gltf=[0,0,1],reference_family='POINT I/O dual-port adapter class; visible rotary teaching dial, not literal push thumbwheel')
    CAM.extend([('front',(0,-1,.03),None,None),('threequarter',(.35,-1,.28),None,None),('rotary',(.04,-1,.04),[x,y,52],[72,33]),('rotary-020',(.04,-1,.04),[x,y,52],[72,33]),('ports',(.07,-1,.06),[x,y,24],[61,34])])
def drive():
    start('eip-drive');H=152;w=72;d=172;y=-86;x=0
    g=housing('drive_housing',0,w,H,d,y,ports=[(15,49)],face_mat=M['front'],extra_holes=[(-33,33,2.0,33.0)])
    box('top_bezel',(0,y-.65,144),(w-3,1.3,13),M['accent'],.7,g);label('drive_name','AC DRIVE',(0,y-1.45,145),4.3,g)
    display('disp',0,y,127,50,13,'0000',g)
    led('led_fault',(-25,y-.55,114),'off',g);label('fault_label','FAULT',(-16,y-.72,114),2.5,g);led('led_link',(21,y-.55,114),'green',g);label('link_label','LINK',(13,y-.72,108),2.4,g)
    led('led_enet',(31,y-.55,114),'green',g)
    # Potentiometer + 4-way keypad with actual raised controls.
    cyl('navigation_bezel',(0,y-1.2,91),13,1.8,M['edge'],g,(0,-1,0),48)
    cyl('nav_ring',(0,y-2.2,91),11.5,1.3,M['face_light'],g,(0,-1,0),48)
    for k,(dx,dz,s) in enumerate([(0,7,'^'),(7,0,'>'),(0,-7,'v'),(-7,0,'<')]):label('nav_'+str(k),s,(dx,y-2.9,91+dz),3.0,g)
    cyl('nav_enter',(0,y-3.1,91),4.8,1.65,M['edge'],g,(0,-1,0),32);label('nav_ok','OK',(0,y-4,91),3.1,g)
    for n,xx,s,c in [('esc',-24,'ESC',M['edge']),('sel',24,'SEL',M['edge']),('start',-22,'I',M['green']),('stop',22,'O',mat('stop_red',(.59,.028,.019),0,.45))]:
        zz=96 if n in ('esc','sel') else 76;box('button_'+n,(xx,y-1.2,zz),(14,2.1,8),c,.9,g);label('button_'+n+'_label',s,(xx,y-2.32,zz),3.5,g)
    jack('port_enet',15,y,49,g,'a_port_enet');label('enet_label','ETHERNET/IP',(15,y-.45,59),2.7,g);led('enet_port_link',(9,y-.5,39.4),'green',g)
    box('parameter_area',(-18,y-.58,49),(21,1.15,15),M['edge'],.5,g);label('param_text','CTRL',(-18,y-1.22,49),3,g)
    # Separate motor terminal cover in lower section; interior retained for reveal.
    cover=E('motor_terminal_cover',(0,y-1,17),g)
    box('motor_cover_body',(0,y-1,17),(69,4,34),M['shell'],1.2,cover)
    for i in range(9):box('motor_vent_'+str(i),(-26+i*6.5,y-3.07,11),(2.5,.25,15),M['dark'],.21,cover)
    label('motor_cover_label','MOTOR TERMINALS',(0,y-3.2,27),3.2,cover,M['inkdark'])
    terminal('motor_terminals',0,y+3,15,4,13,g,['U','V','W','PE'])
    for s in [-1,1]:
        for k in range(12):box('heatsink_fin_'+str(s)+'_'+str(k),(s*(w/2+.65),y+99,28+k*8.5),(1.5,66,2.8),M['steel'],.35,g)
    # metal rear mounting flanges flush with back panel
    box('mounting_plate',(0,y+d+.7,H/2),(w-10,1.4,H),M['steel'],.4);anchor('a_mount',(0,y+d+1.4,H/2),into=(0,1,0))
    SPEC.update(reference_family='PowerFlex 525 class Frame A approximate envelope',body_mm=[72,152,172],display_digits=4)
    CAM.extend([('front',(0,-1,.02),None,None),('threequarter',(.36,-1,.32),None,None),('port',(.12,-1,.10),[15,y,50],[52,35])])
def switch(managed=False):
    name='switch-managed' if managed else 'switch-unmanaged';start(name);w,H,d=(62,141,105) if managed else (50,130,100);y=-d/2;ps=[(x,z) for z in [89,67,45,23] for x in [-12,12]]
    if managed:ps=[(x,z) for z in [86,64,42,20] for x in [-14,14]]
    holes=ps+([(17,111)] if managed else [])
    g=housing('switch_housing',0,w,H,d,y,ports=holes,face_mat=M['front'],case_mat=M['blue'] if managed else M['shell'])
    box('header',(0,y-.57,H-6),(w-3,1.14,10),M['accent'] if not managed else M['blue'],.45,g);label('switch_name','MANAGED' if managed else 'UNMANAGED',(0,y-1.27,H-6),4.1 if managed else 3.3,g)
    for i,(x,z) in enumerate(ps,1):
        jack('p'+str(i),x,y,z,g,'a_p'+str(i));led('led_link_'+str(i),(x-4.6,y-.5,z+8.7),'green',g,(2.1,.65,1.65));led('led_act_'+str(i),(x+4.6,y-.5,z+8.7),'amber',g,(2.1,.65,1.65));label('p'+str(i)+'_number',str(i),(x,y-.75,z+8.7),2.6,g)
    if managed:
        jack('console_port',17,y,111,g,'a_console_port',10);label('console_label','CONSOLE',(17,y-.4,121),2.45,g)
        for i,(n,c) in enumerate([('pwr','green'),('fault','off'),('ring','green'),('mgmt','blue')]):
            z=120-i*7;led('led_'+n,(-24,y-.7,z),c,g);label(n+'_print',n.upper(),(-14,y-.88,z),2.25,g)
        box('managed_accent',(-29,y-.7,55),(2,1.4,83),M['accent'],.35,g)
    else:
        for i,n in enumerate(['pwr','alarm']):
            xx=-12+24*i;led('led_'+n,(xx-7,y-.6,112),'green' if i==0 else 'off',g);label(n+'_print',n.upper(),(xx+5,y-.8,112),2.1,g)
    label('switch_subtitle','8 PORT  |  ETHERNET',(0,y-.3,4.8),2.4,g)
    # Top terminal block with screw wells, placed on actual top cover.
    tg=E('dual_power_terminal',(0,0,H),g);box('terminal_top_body',(0,9,H+3.4),(35,12,6.8),M['edge'],.55,tg)
    for i in range(4):
        xx=(i-1.5)*7.8;cyl('top_screw_'+str(i),(xx,9,H+6.95),1.65,.42,M['steel'],tg,(0,0,1),20);box('top_slot_'+str(i),(xx,9,H+7.18),(2.4,.35,.12),M['dark'],.03,tg)
    for s in [-1,1]:vent('switch_side_vent_'+str(s),s*(w/2+.12),y+50,76,44,75,14,g,True)
    din_mount(0,y+d,H/2,w)
    SPEC.update(data_port_count=8,managed=managed,console_separate=managed,reference_family='industrial DIN rail 8-port switch class')
    CAM.extend([('front',(0,-1,.02),None,None),('threequarter',(.42,-1,.28),None,None),('ports',(.08,-1,.06),[0,y,55],[w+3,100])])
def tube(n,pts,r,m,parent=None,N=10,stripe=None):
    pts=list(map(V,pts));vs=[];fs=[]
    for i,q in enumerate(pts):
        t=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized();u=t.cross(V((0,0,1)) if abs(t.z)<.90 else V((1,0,0))).normalized();v=t.cross(u).normalized()
        for k in range(N):a=tau*k/N;vs.append(q+r*(u*cos(a)+v*sin(a)))
    for i in range(len(pts)-1):
        for k in range(N):j=(k+1)%N;fs.append((i*N+k,i*N+j,(i+1)*N+j,(i+1)*N+k))
    fs.extend([tuple(reversed(range(N))),tuple(range((len(pts)-1)*N,len(pts)*N))]);o=mesh(n,vs,fs,m,parent=parent,smooth=True)
    if stripe:
        o.data.materials.append(stripe)
        for i,p in enumerate(list(o.data.polygons)[:-2]):p.material_index=1 if i%N in (0,1) else 0
    return o
def cable():
    start('eth-cable');g=E('rj45_plug',(0,0,0))
    # male points +Y native / glTF -Z. Tip plane y=0; 8 mm male nose inserted when anchored.
    anchor('a_plug_tip',(0,0,0),g,into=(0,1,0))
    # shielded plug clear molded housing; contact nose has actual separate 8 blades
    box('plug_floor',(0,-6,-3.9),(11.55,12,1),M['glass'],.25,g)
    for s in [-1,1]:box('plug_wall_'+str(s),(s*5.35,-6,0),(.75,12,7.2),M['glass'],.14,g)
    box('plug_top_shell',(0,-7,3.6),(11.55,9,1.0),M['glass'],.2,g)
    box('plug_tip_dielectric',(0,-1.05,0),(10.6,2.1,7.5),M['glass'],.12,g)
    box('plug_tip_top_support',(0,-1.15,3.94),(10.6,2.3,.48),M['glass'],.06,g)
    for i in range(8):box('plug_contact_'+str(i+1),((i-3.5)*1.04,-3.8,4.32),(.52,7.20,.46),M['gold'],.07,g)
    # nose strictly within mating cavity; remaining shoulder external to jack.
    box('shielded_plug_shell',(0,-16,0),(12.6,8.2,10.6),M['silver'],.55,g)
    box('plug_latch_base',(0,-7.3,-4.65),(3.2,6.0,.65),M['glass'],.12,g)
    mesh('plug_latch',[(-1.65,-3,-4.4),(1.65,-3,-4.4),(1.65,-10,-5.05),(-1.65,-10,-5.05),(-1.65,-3,-4.85),(1.65,-3,-4.85),(1.65,-10,-5.45),(-1.65,-10,-5.45)],[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],M['glass'],parent=g)
    # strain relief extends away from plug, all concentric; cable jacket starts 0.6 mm under last rib
    box('boot_block',(0,-21,0),(12.4,6.6,10.4),M['edge'],1.0,g)
    for i in range(5):ring('boot_rib_'+str(i),(0,-25-i*1.75,0),5.3-i*.30,3.42,1.9,M['edge'],g,N=24)
    cg=E('cable_segment',(0,-31,0));jg=E('jacket',(0,-31,0),cg,'cutaway');fg=E('foil_shield',(0,-31,0),cg,'cutaway')
    cable_start=-31;end=-431
    for a,b,n in [(-31,-101,'near'),(-231,-431,'far')]:ring('jacket_'+n,(0,(a+b)/2,0),3.65,3.25,abs(a-b),M['cable'],jg,N=40)
    for a,b,n in [(-31,-139,'near'),(-217,-431,'far')]:ring('foil_'+n,(0,(a+b)/2,0),3.15,3.05,abs(a-b),M['silver'],fg,N=40)
    # Peel-back shield is an authentic section of the foil surface, hinged out of the pair bundle.
    vs=[];fs=[]
    for i in range(11):
        t=i/10;yy=-139-17*t;rr=3.15+4.8*t*t
        for k in range(21):
            a=-1.05+2.10*k/20;vs.append((rr*sin(a),yy,rr*cos(a)))
    for i in range(10):
        for k in range(20):a=i*21+k;fs.append((a,a+1,a+22,a+21))
    mesh('foil_peeled',vs,fs,M['silver'],parent=fg,smooth=True)
    pair_colors={'orange':(.94,.24,.025),'green':(.028,.59,.11),'blue':(.034,.23,.84),'brown':(.33,.115,.045)}
    for idx,(tag,col) in enumerate(pair_colors.items()):
        mc=mat('wire_'+tag,col,0,.5);wg=E('pair_'+tag,(0,-181,0),cg);ang0=pi/4+idx*pi/2;cx=1.53*cos(ang0);cz=1.53*sin(ang0);pitch=[16,20,23,27][idx]
        for j in range(2):
            pts=[]
            for k in range(401):
                yy=-31-k;a=tau*k/pitch+j*pi+idx*.8;f=sin(pi*(k-110)/76)**2 if 110<k<186 else 0;fan_z=[3.8,1.3,-1.3,-3.8][idx];pts.append((cx+.55*cos(a),yy,cz*(1-f)+fan_z*f+.55*sin(a)))
            tube('wire_'+tag+('_white_stripe' if j else '_solid'),pts,.42,M['white'] if j else mc,wg,10,stripe=mc if j else None)
    pg=E('a_path',(0,-31,0),cg)
    for i in range(81):anchor('path_%03d'%i,(0,-31-i*5,0),pg,into=(0,-1,0))
    anchor('a_cable',(0,-431,0),cg,into=(0,-1,0))
    SPEC.update(cable_length_mm=400,outer_diameter_mm=7.3,pair_count=4,wire_count=8,striped_wire_count=4,plug='shielded male RJ45',mating_tip='a_plug_tip',mating_tip_axis_gltf=[0,0,-1],cutaway_parts=['jacket','foil_shield'],note='Staged shield/jacket reveal, not an exact manufacturer wiring color order at contact blades.')
    CAM.extend([('front',(1,-.10,.20),None,None),('threequarter',(1,-.30,.48),None,None),('cutaway',(1,-.12,.46),[0,-159,0],[152,28]),('rj45-close',(1,.60,.52),[0,-14,0],[46,31])])
def m12():
    start('m12-plug');g=E('m12_connector',(0,0,0))
    # Keyed 4-pin M12 D-coded male. Front points -Y / glTF +Z (mates camera rear).
    anchor('a_plug_tip',(0,-19,0),g,into=(0,-1,0))
    ring('coupling_nut',(0,-5.0,0),8.0,6.40,14.0,M['silver'],g,N=48)
    # internal coupling ridges (clear bore >=12.4 mm)
    for i in range(5):ring('thread_ring_'+str(i),(0,-11.2+i*1.8,0),6.65,6.23,.6,M['steel'],g,N=40)
    for i in range(24):
        a=tau*i/24;box('knurl_'+str(i),(8.00*cos(a),-2.8,8.00*sin(a)),(.65,8.0,1.0),M['steel'],.11,g,rotation=(0,-a,0))
    cyl('plug_body',(0,5,0),6.9,12.0,M['edge'],g,(0,1,0),40)
    cyl('inner_carrier',(0,-5,0),4.20,10.5,M['edge'],g,(0,1,0),40)
    ring('dielectric_retainer',(0,-11.1,0),3.56,3.24,2.6,M['edge'],g,N=40)
    ring('tip_shell',(0,-13,0),4.15,3.45,6,M['silver'],g,N=40)
    cyl('dielectric_insert',(0,-13.70,0),3.32,3.7,M['dark'],g,(0,1,0),40)
    # D-key flat/guide at top, four separately visible round gold pins.
    box('d_key',(0,-15.8,3.0),(2.3,5.1,1.0),M['edge'],.2,g)
    for i,a in enumerate([pi/4,3*pi/4,5*pi/4,7*pi/4],1):cyl('d_pin_'+str(i),(2.05*cos(a),-17.25,2.05*sin(a)),.48,3.5,M['gold'],g,(0,1,0),20)
    for i in range(6):ring('relief_rib_'+str(i),(0,12+i*1.6,0),5.7-i*.31,3.0,1.9,M['edge'],g,N=28)
    cyl('cable_stub',(0,29,0),3.04,21,M['cable'],g,(0,1,0),32);anchor('a_cable',(0,39.5,0),g,into=(0,1,0))
    SPEC.update(coding='M12 D-coded male educational connector',pin_count=4,thread_nominal_mm=12,tip_axis_gltf=[0,0,1])
    CAM.extend([('front',(0,-1,.08),None,None),('threequarter',(.55,-1,.40),None,None),('pin-close',(.08,-1,.06),[0,-15,0],[22,20])])
def camera():
    start('ip-camera');w,H,d=42,46,64;y=-32;g=E('camera_body',(0,0,H/2))
    box('camera_housing',(0,0,H/2),(w,d,H),M['shell'],1.5,g)
    box('camera_front',(0,y-.65,H/2),(w-1.8,1.3,H-2),M['edge'],.8,g)
    for xx in [-17,17]:
        for zz in [5,41]:screw('camera_screw_'+str(xx)+'_'+str(zz),(xx,y-1.45,zz),1.4,g)
    # Lens barrel, rings and recessed optical glass.
    z=H/2
    cyl('lens_mount',(0,y-3.2,z),16,6.3,M['silver'],g,(0,-1,0),48)
    ring('lens_barrel',(0,y-11,z),14.2,10.2,16,M['edge'],g,(0,-1,0),48)
    for i in range(5):ring('focus_knurl_'+str(i),(0,y-6-i*2.6,z),14.8,13.7,1.2,M['black'],g,(0,-1,0),48)
    cyl('outer_glass',(0,y-17.4,z),9.7,.65,M['lens'],g,(0,-1,0),64)
    ring('optical_retainer',(0,y-17.8,z),11.4,9.85,.8,M['silver'],g,(0,-1,0),48)
    label('vision_label','VISION',(0,y-1.5,3.8),3.2,g)
    # Rear M12 port: projecting 12-mm threaded female collar with 4 wells.
    rear=y+d;z=23;box('rear_plate',(0,rear+.55,H/2),(w-2,1.1,H-2.4),M['edge'],.5,g)
    rg=E('m12_socket',(0,rear+1,z),g,'port')
    ring('socket_collar',(0,rear+5,z),6.0,4.40,8,M['silver'],rg,(0,1,0),48)
    ring('socket_insert',(0,rear+1.6,z),4.23,3.80,1.2,M['dark'],rg,(0,1,0),40)
    for i,a in enumerate([pi/4,3*pi/4,5*pi/4,7*pi/4],1):
        ring('socket_contact_'+str(i),(2.05*cos(a),rear+2.7,z+2.05*sin(a)),.88,.57,3.5,M['gold'],rg,(0,1,0),24)
    anchor('a_cable',(0,rear+1.1,z),rg,into=(0,-1,0));led('led_status',(-13,rear+.9,37),'green',g)
    # Mount on side/back above cable receptacle; rigid top mounting lug.
    box('camera_mount_lug',(0,10,H+2),(30,25,4),M['steel'],.6,g);anchor('a_mount',(0,10,H+4),g,into=(0,0,1))
    SPEC.update(lens_facing_gltf=[0,0,1],cable_exit='rear M12 D-coded female',socket_anchor='a_cable',socket_axis_gltf=[0,0,1])
    CAM.extend([('front',(0,-1,.04),None,None),('threequarter',(.5,-1,.30),None,None),('rear',(.28,1,.23),None,None)])
def panel_mount(name,p,asset,rot=None,parent=None):
    """Panel rail/backplate point p corresponds to standalone a_mount. Root anchors include offset."""
    meta=json.loads((OUT/(asset+'-meta.json')).read_text());offset=V(meta['mount_native_mm'])
    if rot:offset=rot@offset
    g=anchor(name,V(p)-offset,parent)
    if rot:g.rotation_mode='QUATERNION';g.rotation_quaternion=rot
    g['asset']=asset;g['target_mount_native_mm']=list(p);SPEC.setdefault('placement_anchors',{})[name]={'asset':asset,'mount_target_native_mm':list(p),'root_offset_native_mm':list(offset),'hide_embedded_rail':asset in ['eip-plc','eip-adapter','switch-managed','switch-unmanaged']}
    return g
def duct(n,x,y,z,w,h=45,parent=None):
    g=E(n,(x,y,z),parent)
    box(n+'_base',(x,y+23,z),(w,46,h),M['edge'],.65,g)
    box(n+'_lid',(x,y-1.0,z),(w,2,h-3),M['shell'],.5,g)
    # vent slot reliefs on realistic slotted duct edge
    for i in range(int(w/22)):
        xx=x-w/2+13+i*22
        for s in [-1,1]:box(n+'_slot_'+str(i)+'_'+str(s),(xx,y-2.1,z+s*(h/2-5)),(6.0,.26,7.0),M['dark'],.12,g)
    return g
def carton(n,x,y,z,L,W,H,open_top=False):
    g=E(n,(x,y,z));c=M['cardboard'];dark=M['carton_edge']
    if not open_top:
        box(n+'_body',(x,y,z+H/2),(L,W,H),c,2.0,g);box(n+'_seam',(x,y,z+H+.25),(L-2,2,.5),dark,0,g)
        box(n+'_tape',(x,y,z+H+.6),(L-3,38,.65),mat('packing_tape',(.60,.47,.28),0,.47),.2,g)
        for xx in [x-L*.30,x+L*.30]:box(n+'_crease_'+str(xx),(xx,y-W/2-.35,z+H*.5),(1,.6,H-3),dark,.02,g)
    else:
        box(n+'_bottom',(x,y,z+2),(L,W,4),c,.9,g)
        for s in [-1,1]:
            box(n+'_side_'+str(s),(x,y+s*(W/2-2),z+H/2),(L,4,H),c,.8,g)
            box(n+'_end_'+str(s),(x+s*(L/2-2),y,z+H/2),(4,W-8,H),c,.8,g)
            theta=pi/3.1;box(n+'_flap_'+str(s),(x,y+s*(W/2-2+sin(theta)*W*.22),z+H+cos(theta)*W*.22),(L,4,W*.44),c,.7,g,rotation=(-s*theta,0,0))
    return g
def line():
    start('packaging-line');L=5000;W=700;z=850
    machine=E('conveyor',(0,0,0))
    # Real extrusion frame, solid belt and rollers. Motor/guard fixed to drive end.
    for sy in [-1,1]:
        box('frame_long_'+str(sy),(0,sy*W/2,765),(L,65,94),M['steel'],5,machine)
        box('side_guide_'+str(sy),(0,sy*(W/2-32),892),(L-80,22,40),M['silver'],2,machine)
        for i,x in enumerate([-2350,-1500,-650,200,1050,1900,2350]):
            box('leg_'+str(i)+'_'+str(sy),(x,sy*305,395),(65,65,790),M['steel'],4,machine)
            box('foot_'+str(i)+'_'+str(sy),(x,sy*305,12),(122,115,24),M['steel'],4,machine)
            rod('level_stud_'+str(i)+'_'+str(sy),(x,sy*305,23),(x,sy*305,76),15,M['steel'],machine)
            box('guide_post_'+str(i)+'_'+str(sy),(x,sy*(W/2-32),856),(12,12,70),M['steel'],1.2,machine)
        for i,x in enumerate([-2000,-1000,0,1000,2000]):box('lower_brace_'+str(i)+'_'+str(sy),(x,sy*305,420),(820,42,42),M['steel'],3,machine)
    for i,x in enumerate(range(-2400,2401,300)):
        box('crossmember_'+str(i),(x,0,735),(45,640,45),M['steel'],3,machine)
        rod('roller_'+str(i),(x,-316,815),(x,316,815),26,M['silver'],machine,16)
    box('belt_upper',(0,0,842),(L-35,630,16),M['black'],6,machine)
    for i in range(33):box('belt_seam_'+str(i),(-2400+i*145,0,850.15),(1.2,627,.3),M['edge'],0,machine)
    for sx in [-1,1]:rod('end_drum_'+str(sx),(sx*2460,-320,820),(sx*2460,320,820),37,M['black'],machine,32)
    # geared motor mounted onto actual end plate, axis across conveyor width
    mg=E('conveyor_motor',(2220,405,785),machine)
    box('motor_gearbox',(2220,389,785),(155,80,145),M['shell'],9,mg);rod('motor_shaft',(2220,328,785),(2220,350,785),24,M['steel'],mg)
    rod('motor_body',(2220,425,785),(2220,600,785),76,M['blue'],mg,32)
    for i in range(9):ring('motor_fin_'+str(i),(2220,437+i*17,785),83,73,6,M['blue'],mg,N=32)
    cyl('motor_fancap',(2220,607,785),80,15,M['edge'],mg,(0,1,0),32)
    # cartons seated on belt, varying stages through case-sealer.
    for i,x in enumerate([-2190,-1570,-950,-320,430,1110,1780,2300]):carton('carton_'+str(i+1),x,0,850,380 if i%3 else 420,300,240 if i%2 else 260,open_top=(i==2))
    # Case erector / sealer: detailed frame, top tape head and side compression belts.
    sg=E('case_sealer',(600,0,850));sx=600
    for xx in [sx-450,sx+450]:
        for yy in [-440,440]:
            box('sealer_leg_'+str(xx)+'_'+str(yy),(xx,yy,700),(75,75,1400),M['steel'],4,sg)
            box('sealer_foot_'+str(xx)+'_'+str(yy),(xx,yy,13),(118,118,26),M['steel'],3,sg)
        box('sealer_cross_'+str(xx),(xx,0,1395),(75,940,75),M['steel'],4,sg)
    for yy in [-440,440]:box('sealer_top_long_'+str(yy),(sx,yy,1395),(975,75,75),M['steel'],4,sg)
    box('sealer_tape_head',(sx,0,1225),(700,270,144),M['shell'],9,sg)
    box('sealer_pressure_roller',(sx,0,1132),(625,85,44),M['edge'],7,sg)
    for yy in [-218,218]:
        box('side_belt_guard_'+str(yy),(sx,yy,1000),(740,135,175),M['shell'],8,sg)
        box('side_belt_'+str(yy),(sx,yy*.75,992),(710,26,130),M['black'],5,sg)
        for xx in [sx-315,sx+315]:rod('side_belt_roller_'+str(xx)+'_'+str(yy),(xx,yy*.75,930),(xx,yy*.75,1053),19,M['rubber'] if 'rubber' in M else M['black'],sg)
        # fixed safety grilles on both sides, leave operator open access below.
        for k in range(8):box('sealer_guard_bar_'+str(k)+'_'+str(yy),(sx-400+k*114,yy*2.03,1265),(18,18,170),M['yellow'],1.6,sg)
    # camera crossbar downstream, actual lower plate over conveyor. Camera can be independently instanced downward.
    cg=E('camera_mount',(1730,0,0))
    for yy in [-430,430]:
        box('camera_upright_'+str(yy),(1730,yy,775),(55,55,1550),M['steel'],3,cg)
        box('camera_mount_base_'+str(yy),(1730,yy,13),(110,100,26),M['steel'],3,cg)
    box('camera_crossbar',(1730,0,1550),(55,910,55),M['steel'],3,cg)
    box('camera_bracket',(1730,0,1508),(88,105,30),M['steel'],4,cg)
    # camera mount lug atop model; pitch +90 native around X aims lens downward.
    # a_mount on original native top points up; after rotation its plane is vertical,
    # so use a right-angle bracket face at y=0 and z1450.
    box('camera_angle_plate',(1730,-5,1460),(90,10,95),M['steel'],3,cg)
    panel_mount('a_camera',(1730,0,1455),'ip-camera',Quaternion(V((1,0,0)),pi/2),cg)
    # Cabinet with open front, backplate and real power/distribution hardware.
    px=-330;py=1620;Wc=1480;Dc=420;bottom=300;top=2200;mid=(bottom+top)/2;front=py-Dc/2;back=py+Dc/2;plate_y=back-32
    pg=E('control_panel',(px,py,bottom))
    for xx in [px-Wc/2+9,px+Wc/2-9]:box('panel_side_'+str(xx),(xx,py,mid),(18,Dc,top-bottom),M['shell'],5,pg)
    for zz in [bottom+9,top-9]:box('panel_cap_'+str(zz),(px,py,zz),(Wc-18,Dc,18),M['shell'],5,pg)
    box('panel_back',(px,back-8,mid),(Wc-25,16,top-bottom-22),M['shell'],3,pg)
    box('panel_backplate',(px,plate_y+6,mid),(Wc-84,12,top-bottom-80),M['steel'],2,pg)
    for xx in [px-Wc/2+90,px+Wc/2-90]:
        box('panel_plinth_'+str(xx),(xx,py,150),(135,Dc-30,300),M['edge'],5,pg);box('panel_feet_'+str(xx),(xx,py,12),(175,Dc,24),M['steel'],4,pg)
    # enclosure lip front frame and actual hinged door opened 165 degrees
    for xx in [px-Wc/2+15,px+Wc/2-15]:box('door_jamb_'+str(xx),(xx,front,mid),(28,16,top-bottom-22),M['edge'],2,pg)
    for zz in [bottom+15,top-15]:box('door_frame_'+str(zz),(px,front,zz),(Wc-30,16,28),M['edge'],2,pg)
    hinge_x=px+Wc/2;dg=E('panel_door',(hinge_x,front-5,mid),pg)
    box('door_sheet',(hinge_x-Wc/2,front-9,mid),(Wc-18,18,top-bottom-18),M['shell'],6,dg)
    for xx in [hinge_x-55,hinge_x-Wc+55]:box('door_stiffener_'+str(xx),(xx,front+1.5,mid),(31,10,top-bottom-150),M['steel'],3,dg)
    for zz in [bottom+65,top-65]:box('door_cross_'+str(zz),(hinge_x-Wc/2,front+1.5,zz),(Wc-105,10,32),M['steel'],3,dg)
    box('handle_back',(hinge_x-Wc+95,front-21,mid),(42,15,175),M['edge'],4,dg);box('handle_grip',(hinge_x-Wc+95,front-35,mid),(20,14,102),M['black'],5,dg)
    for zz in [bottom+290,top-290]:
        rod('door_hinge_barrel_'+str(zz),(hinge_x,front-4,zz-38),(hinge_x,front-4,zz+38),14,M['steel'],pg,24)
        box('hinge_leaf_'+str(zz),(hinge_x-23,front-11,zz),(42,15,71),M['steel'],3,dg)
    dg.rotation_euler.z=math.radians(165)
    # Panel rail centers and empty mount slots; exact independent asset-root alignment.
    # Top circuit protection row, 2 communications rows, lower drive mounting plate.
    rail('panel_rail_top',px,plate_y-4,1900,1325,pg)
    rail('panel_rail_plc',px,plate_y-4,1575,1325,pg)
    rail('panel_rail_io',px,plate_y-4,1280,1325,pg)
    rail('panel_rail_terminal',px,plate_y-4,540,1325,pg)
    for zz in [2040,1760,1424,1130,710,435]:duct('wire_duct_'+str(zz),px,plate_y-46,zz,1310,70,pg)
    # breaker + isolator row. All firmly seated at rail/front face.
    ix=px-510;fy=plate_y-93
    ig=E('main_isolator',(ix,fy,1900),pg);box('isolator_body',(ix,fy+35,1900),(115,82,140),M['front'],5,ig)
    box('isolator_bezel',(ix,fy-9,1900),(88,12,93),M['yellow'],3,ig);cyl('isolator_rotary',(ix,fy-17,1900),27,10,M['edge'],ig,(0,-1,0),32);box('isolator_handle',(ix,fy-24,1900),(51,16,15),M['orange'],3,ig)
    label('isolator_label','MAIN',(ix,fy-17,1952),15,ig)
    box('isolator_din_mount',(ix,plate_y-13,1900),(70,12,32),M['edge'],1.5,ig)
    for i in range(6):
        xx=px-330+i*66;bg=E('mcb_'+str(i+1),(xx,fy,1900),pg)
        box('mcb_case_'+str(i),(xx,fy+36,1900),(54,80,106),M['shell'],3,bg);box('mcb_front_'+str(i),(xx,fy-5,1900),(48,12,84),M['white'],2,bg)
        box('mcb_din_mount_'+str(i),(xx,plate_y-13,1900),(46,12,32),M['edge'],1.5,bg);box('mcb_toggle_'+str(i),(xx,fy-14,1900),(23,13,31),M['edge'],3,bg);label('mcb_number_'+str(i),'Q'+str(i+1),(xx,fy-12,1932),9,bg,M['inkdark'])
        for zz in [1863,1939]:cyl('mcb_terminal_'+str(i)+'_'+str(zz),(xx,fy-12,zz),7,1.8,M['steel'],bg,(0,-1,0),16)
    psx=px+310;pwg=E('panel_24v_supply',(psx,fy,1900),pg);box('psu_body',(psx,fy+35,1900),(117,82,116),M['shell'],4,pwg);box('psu_face',(psx,fy-8,1900),(110,8,110),M['front'],3,pwg)
    label('psu_label','24 V DC',(psx,fy-13,1933),12,pwg)
    box('psu_din_mount',(psx,plate_y-13,1900),(77,12,32),M['edge'],1.5,pwg)
    for i in range(7):box('psu_vent_'+str(i),(psx,fy-13,1870+i*7),(83,.8,2.5),M['edge'],.6,pwg)
    terminal('psu_term',psx,fy-13,1858,4,21,pwg,['L','N','+','-'])
    # Empty rails, exact slots for separately imported devices. Backplate directly supports VFD mounts.
    panel_mount('a_plc',(px-460,plate_y,1575),'eip-plc',parent=pg)
    panel_mount('a_switch',(px-245,plate_y,1575),'switch-unmanaged',parent=pg)
    for i,xoff in enumerate([-440,-70,300],1):panel_mount('a_io_'+str(i),(px+xoff,plate_y,1280),'eip-adapter',parent=pg)
    for i,xoff in enumerate([-530,-325,-120,85,290,495],1):
        n='a_drive_'+str(i) if i<=4 else 'a_drive_new_'+str(i-4)
        panel_mount(n,(px+xoff,plate_y,920),'eip-drive',parent=pg)
        # four mounting holes per footprint; flush on mounting plate. No fake drive geometry.
        for s in [-1,1]:
            for k in [-1,1]:cyl('mount_hole_'+str(i)+'_'+str(s)+'_'+str(k),(px+xoff+s*28,plate_y-.18,920+k*65),3.0,.23,M['dark'],pg,(0,-1,0),16)
    for i in range(32):
        xx=px-550+i*35;bg=E('panel_terminal_'+str(i+1),(xx,plate_y-25,540),pg)
        box('terminal_block_'+str(i),(xx,plate_y-19,540),(32,35,47),M['yellow'] if i in [0,31] else M['edge'],2,bg)
        for zz in [527,553]:cyl('terminal_screw_'+str(i)+'_'+str(zz),(xx,plate_y-38,zz),6.5,1.8,M['steel'],bg,(0,-1,0),16)
    # central earth bar and gland plate at cabinet bottom.
    box('earth_bar',(px,plate_y-35,379),(880,24,22),M['gold'],2,pg)
    for i in range(12):cyl('earth_bolt_'+str(i),(px-385+i*70,plate_y-49,379),6.5,4,M['steel'],pg,(0,-1,0),16)
    for i in range(10):ring('panel_gland_'+str(i),(px-525+i*115,py,bottom+18),17,9,12,M['edge'],pg,(0,0,1),24)
    SPEC.update(conveyor_length_mm=5000,carton_count=8,control_panel_empty_slots=True,camera_mount='a_camera',drive_slot_count=6,existing_drive_slot_count=4,extra_drive_slots=2,io_slot_count=3,panel_open_door_native_deg=165)
    CAM.extend([('front',(0,-1,.18),None,None),('threequarter',(.32,-1,.42),None,None),('panel',(.10,-1,.11),None,None),('sealer',(.30,-1,.30),[600,0,900],[1900,1600]),('panel-slots',(0,-1,.015),[px,plate_y,1260],[1480,1520])])
def finish(n):
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
    ms=[o for o in R.children_recursive if o.type=='MESH'];pts=[o.matrix_world@V(v) for o in ms for v in o.bound_box]
    lo=V([min(v[i] for v in pts) for i in range(3)]);hi=V([max(v[i] for v in pts) for i in range(3)]);delta=V((-(lo.x+hi.x)/2,-(lo.y+hi.y)/2,-lo.z))
    for o in list(R.children):o.location+=delta
    bpy.context.view_layer.update();nodes={}
    for o in R.children_recursive:
        entry={'type':o.type,'parent':o.parent.name if o.parent else None,'pivot_mm':gl(o.matrix_world.translation),'local_translation_m':gl(o.location)}
        entry['local_translation_m']=[v/1000 for v in entry['local_translation_m']]
        if o.name in REQ:entry['required_kind']=REQ[o.name]
        if o.name in ANCHORS:
            d=(o.matrix_world.to_3x3()@V((0,-1,0))).normalized();entry['axis_gltf']=[round(d.x,7),round(d.z,7),round(-d.y,7)]
        if o.type=='MESH':entry['material_names']=[m.name for m in o.data.materials]
        nodes[o.name]=entry
    # all anchors and required nodes; cameras framed on post-recenter coordinates.
    cams=[]
    for tag,view,target,size in CAM:cams.append(dict(tag=tag,direction=view,target_native_mm=[round(v*1000,5) for v in mm(target)+delta] if target is not None else None,frame_mm=size))
    meta=dict(asset=n,dimensions_mm=[round((hi.x-lo.x)*1000,4),round((hi.z-lo.z)*1000,4),round((hi.y-lo.y)*1000,4)],required_nodes=REQ,nodes=nodes,ports=PORTS,requirements=SPEC,camera_guides=cams,source='source/'+n+'.blend')
    if 'a_mount' in nodes:meta['mount_native_mm']=[float(v)*1000 for v in bpy.data.objects['a_mount'].matrix_world.translation]
    if n=='packaging-line':
        for name,p in SPEC['placement_anchors'].items():p['mount_target_native_mm']=[round(x+delta[i]*1000,6) for i,x in enumerate(p['mount_target_native_mm'])]
    # Save editable geometry without proof cameras/lights. No texture dependencies.
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(SRC/(n+'.blend')),compress=True)
    bpy.ops.export_scene.gltf(filepath=str(OUT/(n+'.glb')),export_format='GLB',export_yup=True,export_animations=False,export_cameras=False,export_lights=False,export_extras=True,export_materials='EXPORT')
    meta['sha256']=hashlib.sha256((OUT/(n+'.glb')).read_bytes()).hexdigest();meta['size_bytes']=(OUT/(n+'.glb')).stat().st_size
    (OUT/(n+'-meta.json')).write_text(json.dumps(meta,indent=2))
    print('BUILT',n,len(ms),len(nodes),meta['dimensions_mm'],meta['size_bytes'],flush=True)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ASSETS
    fs={'eip-plc':plc,'eip-adapter':adapter,'eip-drive':drive,'switch-unmanaged':lambda:switch(False),'switch-managed':lambda:switch(True),'eth-cable':cable,'m12-plug':m12,'ip-camera':camera,'packaging-line':line}
    for n in args:fs[n]();finish(n)
