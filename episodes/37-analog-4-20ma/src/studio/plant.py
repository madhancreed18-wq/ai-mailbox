import sys
exec(open('/tmp/b37/common.py').read())
V=sys.argv[2];only=sys.argv[3:] or None
NEW=V in('new','cut','off')
for l in D.lights:l.energy*=.62
sc.view_settings.exposure=-.02
box(0,3.13,4.9,26,.1,4.7,W1,0)
BX,BY=-2.75,1.5
hide=['steam_plume']+(['shell_cladding','front_door','rear_door','burner'] if V in('cut','off') else [])+(['flame'] if V=='off' else [])
b=imp('steam-boiler',(BX,BY,0),1,hide=hide)
for n in('needle_pointer','needle_tail'):b[n].hide_render=True
px_=wp(b['a_ptx']);g=wp(b['gauge_face'])
if NEW:
    tx=imp('pressure-tx-4-20',(px_.x+.064*1.35,px_.y,px_.z-.01),1.35);tx['cover'].location.x-=.139;txo=wp(tx['a_cable']);TXT=(px_.x,px_.y-.05,px_.z+.47)
else:
    tx=imp('pressure-tx-0-10v',(px_.x,px_.y,px_.z-.01),1.7);txo=Vector((px_.x+.105,px_.y,px_.z+.19));TXT=(px_.x,px_.y-.05,px_.z+.33)
# steam header along the wall with the bare hot section
PY,PZ,HX=2.55,2.28,.0
hp=imp('hot-pipe-cable',(HX,PY-.16,PZ),1.25,hide=['cable_ok'] if V=='old' else ['cable_melted','cable_ok'])
if V=='old':hp['cable_melted'].location.y+=.130
bpy.context.view_layer.update();lo,hi=bounds([o for o in hp.values() if o.type=='MESH' and not o.hide_render and any(s in o.name for s in('insul','pipe','clad','jacket'))] or [o for o in hp.values() if o.type=='MESH'])
pz=PZ+.24*1.25;py=PY-.16+.115*1.25
def cyl(x0,x1,y,z,r,m):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=abs(x1-x0),location=((x0+x1)/2,y,z),rotation=(0,math.pi/2,0),vertices=48);o=bpy.context.object;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
SH=M('#dfe3e6',.28,.85)
print('PIPE',[round(x,3) for x in(*lo,*hi)])
RP=.118*1.25
cyl(-3.75,HX-.84,py,pz,RP,SH);cyl(HX+.84,1.75,py,pz,RP,SH)
for x in(-3.0,-2.0,-1.1,1.3):cyl(x-.02,x+.02,py,pz,RP+.006,AL)
for x in(-2.5,1.5):box(x,2.9,pz-.2,.05,.35,.05,GM,.004);box(x,py,pz-.18,.05,.05,.08,GM,.004)
fx,fy,fz=BX-.655,BY+.085,2.485
q=tube([(fx+.01,fy,fz),(fx-.06,fy,fz),(fx-.13,fy+.10,fz+.0),(fx-.13,py-.25,pz-.01),(fx-.02,py-.02,pz),(fx+.15,py,pz)],.085,SH);q.data.use_fill_caps=True
cyl(fx-.03,fx,fy,fz,.125,AL)
cyl(-3.78,-3.75,py,pz,RP+.03,AL);cyl(1.75,1.78,py,pz,RP+.03,AL)
q=tube([(1.77,py,pz),(1.95,py,pz),(2.1,py+.12,pz),(2.1,3.07,pz)],.085,SH);q.data.use_fill_caps=True;box(2.1,3.05,pz,.3,.02,.3,AL,.004)
bz=PZ+.105*1.25;lb=Vector((HX-.60*1.25,PY-.16-.064*1.25,PZ+.10*1.25));rb=Vector((HX+.60*1.25,lb.y,lb.z))
JK=BLK
# wall panel
PX=1.42
P=imp('panel-4-20',(PX,2.72,.85),1.45)
pt_=Vector((PX+.25*1.45,2.72,.85+.65*1.45));pl=imp('generic-plc-ai',tuple(wp(P['a_plc'])-Vector((.0,.085,.10))),1.3)
if V=='old':
    line3('s1',[txo,(txo.x+.1,txo.y+.02,txo.z),(txo.x+.3,txo.y+.5,txo.z+.1),(-.95,2.1,lb.z-.02),(lb.x-.14,lb.y,lb.z-.02),(lb.x-.02,lb.y,lb.z)],.014,JK)
    line3('s2',[(rb.x+.02,rb.y,rb.z),(rb.x+.15,rb.y,rb.z-.01),(pt_.x-.25,rb.y+.05,rb.z-.03),(pt_.x-.03,2.68,rb.z-.18),(pt_.x,2.7,pt_.z+.0)],.014,JK)
else:
    TZ=.34;TY=2.86
    tr=imp('cable-tray',(-.55,TY,TZ),.62)
    for x in(-2.0,-.6,.8):box(x,2.98,TZ-.08,.04,.14,.05,GM,.003)
    line3('s1',[txo,(txo.x-.09,txo.y+.03,txo.z-.01),(txo.x-.12,txo.y+.3,txo.z-.06),(txo.x-.1,1.75,2.27),(txo.x-.05,2.6,2.2),(txo.x,2.86,1.95),(txo.x+.02,2.9,1.2),(txo.x+.08,2.89,.6),(txo.x+.36,TY+.03,TZ+.05),(-.2,TY+.03,TZ+.045),(1.0,TY+.03,TZ+.045),(pt_.x-.2,TY,TZ+.07),(pt_.x-.02,2.75,.6),(pt_.x,2.72,.85)],.014,TE)
# control desk + wall screen
VX=3.95
box(VX,3.0,1.95,2.5,.1,1.42,BK,.01);scrn(VX,2.945,1.95,2.42,1.34,'hmi',name='wall')
box(VX,2.93,1.2,2.5,.03,.02,TLED,0)
DY=1.55
box(VX,DY,.74,2.3,.85,.04,DSK,.01)
for x in(-1.0,1.0):box(VX+x,DY,.36,.05,.75,.72,GM,.006)
box(VX,DY+.27,.42,1.96,.03,.55,WD,.004);box(VX,DY-.43,.755,2.2,.012,.016,TLED,0)
for k,(dx,rz,t) in enumerate([(-.5,.12,'hmi'),(.5,-.12,'hmi2')]):
    x=VX+dx;y=DY+.15;box(x,y+.03,.765,.26,.18,.012,GM,.004);box(x,y+.06,.92,.05,.03,.32,GM,.004);o=box(x,y,1.14,.92,.035,.54,BK,.008);o.rotation_euler[2]=rz;n=Vector((math.sin(rz),-math.cos(rz),0))*.019;scrn(x+n.x,y+n.y,1.14,.89,.505,t,rz,name=f'mon{k}')
box(VX-.45,DY-.22,.772,.44,.14,.014,GM,.004);box(VX-.1,DY-.22,.775,.06,.1,.02,GM,.008)
line3('eth',[(pt_.x+.12,2.74,.86),(pt_.x+.14,2.8,.5),(pt_.x+.3,2.97,.2),(VX-1.3,2.97,.2),(VX-1.0,2.7,.06),(VX-.96,DY+.3,.05),(VX-.95,DY+.28,.5),(VX-.75,DY+.22,.77)],.012,TE)
pot(5.5,2.6);pot(-5.3,2.6)
if V in('cut','off'):
    o=b.get('furnace_tube') or [x for x in D.objects if x.name.startswith('furnace_tube')][0]
    m=M('#c8703c',.25);m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.22;o.data.materials.clear();o.data.materials.append(m)
    if V=='cut':
        fm=M('#ff8a1e',.5,0,3.2);fm2=M('#ffd35a',.5,0,5)
        for x in b['flame'].children_recursive:
            if x.type=='MESH':x.data.materials.clear();x.data.materials.append(fm2 if 'core' in x.name else fm)
# burner motor power cable (orange)
if V!='cut' and V!='off':
    a=wp(b['a_burner']);line3('mot',[a,(a.x+.08,a.y-.05,a.z-.1),(a.x+.15,a.y+.0,.5),(a.x+.35,a.y+.4,.06),(-.1,2.7,.06),(1.0,2.75,.06),(pt_.x-.28,2.78,.3),(pt_.x-.28,2.74,.86)],.02,ORM)
area((-3.5,-2.5,3.8),(BX,BY,1.2),2.2,2.2,190,(1,.95,.88));area((1.5,-1.0,3.2),(0,2.5,2.3),1.2,1.2,75,(1,.97,.94))
sv=wp(b['safety_valve']);sw=wp(b['a_cable_exit']);fl=Vector((BX+1.13,BY+.085,.83))
k_=.062
AN={'gc':g+Vector((0,-.006,0)),'gu':g+Vector((0,-.006,k_)),'gr':g+Vector((k_,-.006,0)),'tx':TXT,'txc':tuple(wp(tx['terminal_compartment' if not NEW else 'transmitter_housing'])),'sv':(sv.x,sv.y-.1,sv.z+.62),'svo':Vector((BX-1.0,BY-.175,2.37)),'sw':(sw.x-.1,sw.y-.08,sw.z+.22),'swc':(sw.x-.1,sw.y-.08,sw.z),'cut':(HX-.005,lb.y,PZ+.115*1.25),'hot':(HX,py-.15,pz),'hotT':(HX,py,pz+.25),'panel':(pt_.x-.0,2.5,pt_.z+.1),'plc':tuple(wp(pl['ai_plus'])),'hmi':(VX,2.9,2.72),'boiler':(BX,1.0,2.35),'fl':fl,'fl2':fl+Vector((-.5,0,0)),'bur':(BX+1.9,1.4,1.3),'mot':tuple(wp(b['a_burner'])),'tray':(-.4,2.8,.6)}
QD=['wall','mon0','mon1'];CV=['s1','s2','eth','mot'] if V=='old' else ['s1','eth']+(['mot'] if V=='new' else [])
if V in('old','new'):
    n='' if V=='old' else '2'
    S={'wide'+n:((-.1,-6.3,1.7),(.02,2,1.62),25.5,None),'boil'+n:((-1.0,-3.7,1.9),(-2.45,1.4,1.35),31,None),'inst'+n:((-1.15,-1.35,2.15),(-1.62,.85,2.03),42,None),'sv'+n:((-3.2,-1.9,2.55),(-3.6,1.5,2.72),36,None),'hmi'+n:((3.2,-1.15,1.5),(3.55,1.7,1.3),38,None),'wall'+n:((3.4,-2.2,1.7),(3.8,2.5,1.6),34,None)}
    if V=='old':S.update(pipe=((.12,.55,2.4),(.0,2.35,2.42),38,None),pipw=((-.5,-1.9,2.1),(-.25,2.3,1.95),33,None))
    else:S.update(tray=((.1,-2.5,1.5),(.0,2.7,1.15),33,None),sw=((-2.05,-.9,2.2),(-2.1,.93,2.07),50,None),burn=((.9,-1.3,1.25),(-.75,1.6,.95),35,None),pan=((1.75,-.35,1.6),(1.75,2.6,1.38),38,None))
else:S={('furn' if V=='cut' else 'furno'):((-1.0,-2.7,1.7),(-2.35,1.5,1.15),34,None)}
fin(S,QD,CV,AN,only)
