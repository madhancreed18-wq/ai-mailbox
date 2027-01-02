import sys
exec(open('/tmp/b37/common.py').read())
SET=sys.argv[2];NOW=len(sys.argv)>3 and sys.argv[3]=='now';sfx='n' if NOW else ''
for l in D.lights:l.energy*=.5
box(0,3.13,4.9,26,.1,4.7,W1,0)
sc.view_settings.exposure=.0
area((-3.2,-2.0,3.2),(0,.8,1),1.4,1.4,80,(1,.95,.88));area((3.2,-.4,2.6),(.5,.9,1.0),.6,1.6,38,(.78,.9,1))
desk(-2.3,2.3,-.15,1.5)
box(0,1.42,1.45,4.3,.05,1.4,M('#eef1f3',.5),.01);box(0,1.39,2.13,4.3,.02,.03,TLED,0)
Z=.75;AN={};QD=[];CV=[];S={};F=.06
def std():pass
def twowire(x,s=2.6,cover=False):
    t=imp('pressure-tx-4-20',(x+.064*s,.78,Z),s,hide=() if cover else ['cover'])
    if cover:t['cover'].location.x-=.139
    return t,wp(t['t_plus']),wp(t['t_minus'])
def ai(x,s=4.2,act=False):
    a=imp('generic-plc-ai-active' if act else 'generic-plc-ai',(x,.85,Z),s)
    return a,wp(a['ai_plus'])+(Vector((0,0,0)) if act else Vector((0,.012,-.028))),wp(a['ai_minus'])+(Vector((0,0,0)) if act else Vector((0,.012,-.028)))
def T_(k,p,dz=.16):AN[k]=(p[0],p[1]-.05,p[2]+dz)
if SET in('w2','meter','clamp','res','act'):
    pass
if SET=='w2':
    (p24,p0)=psu(-1.45,.85,Z);t,tp,tm=twowire(-.15,3.2);a,ap,am=ai(1.15)
    wire('w1',run(p24,tp,.80,.40),RED);wire('w2',run(tm,ap,.80,.33),AMB);wire('w3',run(am,p0,.785,.18),BLU)
    AN.update(psu=(-1.45,.65,1.5),tx=(-.15,.65,1.9),ai=(1.15,.6,1.44));T_('p24',p24);T_('p0',p0);T_('tp',tp,.1);T_('tm',tm,.1);T_('ap',ap);T_('am',am)
    AN.update(low1=(-.75,.4,.82),low2=(.6,.33,.82),low3=(-.1,.18,.80));CV=['w1','w2','w3']
    S={'w2':((0,-3.5,1.75),(-.1,.7,1.22),41.5,None),'w2t':((-.15,-.95,1.75),(-.15,.7,1.48),40,None),'w2a':((1.1,-1.1,1.5),(1.15,.7,1.05),38,None),'w2p':((-1.3,-1.1,1.45),(-1.4,.7,1.05),38,None)}
if SET=='w3':
    (p24,p0)=psu(-1.45,.85,Z);t=imp('tx-3wire-4-20',(0,.8,Z),4.4);tp,to,tm=[wp(t[k]) for k in('v_plus','signal_out','v_minus')];a,ap,am=ai(1.2)
    wire('w1',run(p24,tp,.80,.40),RED);wire('w4',run(p0,tm,.785,.16),BLU);wire('w2',run(to,ap,.80,.30),AMB);wire('w3',run(am,p0+Vector((.018,0,0)),.785,.06),BLU)
    AN.update(psu=(-1.45,.65,1.5),tx=(0,.6,1.52),ai=(1.2,.6,1.44));T_('p24',p24);T_('p0',p0);T_('tp',tp,.13);T_('to',to,.13);T_('tm',tm,.13);T_('ap',ap);T_('am',am);AN['com']=(-.2,.1,.80);CV=['w1','w2','w3','w4']
    S={'w3':((0,-3.5,1.75),(-.08,.7,1.16),41,None),'w3t':((-.05,-1.2,1.55),(-.03,.7,1.12),40,None)}
if SET in('w4','aa'):
    (s1,s2_)=psu(-.95,.85,Z,tex='p_psu2');t=imp('tx-4wire-4-20',(.1,.8,Z),3.7);a1,a2,op,om=[wp(t[k]) for k in('supply_1','supply_2','out_plus','out_minus')];a,ap,am=ai(1.5,act=SET=='aa')
    (p24,p0)=psu(-1.85,.95,Z,.42,.56)
    wire('w1',run(s1,a1,.80,.40),RED);wire('w4',run(s2_,a2,.785,.28),BLU);wire('w2',run(op,ap,.80,.33),AMB);wire('w3',run(om,am,.785,.18),BLK)
    AN.update(psu=(-.95,.65,1.5),pan=(-1.85,.65,1.42),panc=(-1.85,.6,1.02),tx=(.1,.6,1.56),ai=(1.5,.6,1.44),clash=(.85,.3,.80));T_('op',op,.14);T_('om',om,.14);T_('ap',ap);T_('am',am);T_('s1',s1);T_('s2',s2_);CV=['w1','w2','w3','w4']
    if SET=='w4':S={'w4':((-.1,-3.7,1.75),(-.13,.7,1.1),37,None),'w4t':((.15,-1.25,1.55),(.1,.7,1.15),40,None)}
    else:S={'aa':((.7,-2.5,1.6),(.75,.7,1.08),38,None)}
if SET=='act':
    t,tp,tm=twowire(-.75);a,ap,am=ai(.85,5.0,True);lp=wp(a['loop_24v'])
    wire('w1',run(lp,tp,.785,.20),RED);wire('w2',run(tm,ap,.80,.34),AMB)
    AN.update(tx=(-.75,.65,1.72),ai=(.85,.6,1.52));T_('lp',lp,.14);T_('ap',ap,.14);T_('am',am,.14);T_('tp',tp,.1);T_('tm',tm,.1);CV=['w1','w2']
    S={'act':((.05,-2.9,1.65),(.03,.7,1.12),39,None)}
if SET=='res':
    (p24,p0)=psu(-1.65,.85,Z);t,tp,tm=twowire(-.7,2.3);R_=imp('resistor-250r',(.45,.55,Z),5.2);rp,rm=wp(R_['r_plus']),wp(R_['r_minus']);a,ap,am=ai(1.55,4.0)
    label('p_ai',1.55+.265,.85-.26,Z+.02,.001,.001)
    wire('w1',run(p24,tp,.80,.42),RED);wire('w2',run(tm,rp,.80,.30),AMB,f=(1,0));wire('w3',run(rm,p0,.785,.08),BLU,f=(0,1))
    wire('v1',[rp+Vector((-.01,0,.02)),(rp.x-.02,rp.y-.08,rp.z+.1),(rp.x+.1,rp.y-.05,1.38),(.95,.45,1.42),(ap.x-.1,ap.y-.12,ap.z+.25),(ap.x-.01,ap.y-.1,ap.z+.05),ap],M('#8a4fd8',.38),.010,(0,1))
    wire('v2',[rm+Vector((.01,0,0)),(rm.x+.02,rm.y-.08,rm.z+.05),(rm.x+.16,rm.y-.1,1.12),(1.0,.4,.98),(am.x-.15,am.y-.2,am.z-.12),(am.x-.01,am.y-.09,am.z-.03),am],BLK,.010,(0,1))
    AN.update(res=(.45,.4,1.3),tx=(-.7,.65,1.62),ai=(1.55,.6,1.42),resc=(.45,.4,1.2));T_('rp',rp,.1);T_('rm',rm,.1);CV=['w1','w2','w3','v1','v2']
    S={'res':((-.02,-3.6,1.75),(-.04,.7,1.1),37,None),'resc':((.75,-1.5,1.65),(.85,.6,1.1),38,None)}
if SET=='meter':
    (p24,p0)=psu(-1.65,.85,Z);t,tp,tm=twowire(-.75,2.4);a,ap,am=ai(1.5,4.0)
    mm=imp('multimeter',(.3,.6,Z),3.4);o=mm['display']
    from mathutils import Matrix
    sel=mm['range_selector'];cs=bounds([sel]);cc=(cs[0]+cs[1])/2;pp=mm['selector_pointer'];mw=pp.matrix_world.copy();pp.matrix_world=Matrix.Translation(cc)@Matrix.Rotation(math.radians(-71),4,'Y')@Matrix.Translation(-cc)@mw;bpy.context.view_layer.update()
    setscreen(o,'lcd','lcd');sc_=wp(mm['meter_socket']);sm=wp(mm['meter_socket'+'']) ;X=lambda k:Vector((.3+k*3.4,.6-.021*3.4,Z+.027*3.4))
    c0,cm,cv=X(-.025),X(0),X(.025)
    wire('w1',run(p24,tp,.80,.42),RED);wire('w2',run(tm,cm+Vector((0,-.02,0)),.80,.24),AMB,f=(1,1));wire('w4',[c0+Vector((0,-.01,0)),(c0.x,c0.y-.09,c0.z-.01),(c0.x+.02,.36,.80),(c0.x+.2,.33,.795),(ap.x-.3,.33,.795),(ap.x-.08,.35,.82),(ap.x,ap.y-.12,.95),ap],BLK,f=(1,1));wire('w3',run(am,p0,.785,.10),BLU)
    AN.update(mm=(.3,.45,1.48),mA=(cm.x,cm.y-.05,cm.z+.10),com=(c0.x-.1,c0.y-.05,c0.z+.1),tx=(-.75,.65,1.64),ai=(1.5,.6,1.4));CV=['w1','w2','w3','w4'];QD=['lcd']
    S={'meter':((-.02,-3.6,1.75),(-.04,.7,1.1),37,None),'meterc':((.25,-1.25,1.55),(.28,.6,1.08),38,None)}
if SET=='clamp':
    (p24,p0)=psu(-1.55,.85,Z);t,tp,tm=twowire(-.45,2.5);a,ap,am=ai(1.45,4.1)
    wire('w1',run(p24,tp,.80,.42),RED);wire('w3',run(am,p0,.785,.60) if 0 else run(am,p0,.785,.16),BLU)
    cx=.5;wire('w2',[tm+Vector((0,.012,0)),(tm.x,tm.y-.08,tm.z-.01),(tm.x+.03,.42,1.1),(.1,.38,.93),(cx-.15,.38,.93),(cx,.38,.93),(cx+.2,.38,.93),(ap.x-.1,.38,.95),(ap.x-.01,ap.y-.1,ap.z-.05),ap],AMB)
    # DC mA clamp meter: jaw ring round the single wire + body below/front
    bpy.ops.mesh.primitive_torus_add(major_radius=.085,minor_radius=.022,location=(cx,.38,.93),rotation=(0,math.pi/2,.0));bpy.context.object.data.materials.append(M('#e6b422',.4));bpy.ops.object.shade_smooth()
    bd=box(cx,.27,.86+.30,.19,.07,.30,M('#2a3138',.4),.02);box(cx,.28,1.0,.13,.06,.1,M('#e6b422',.4),.015);scrn(cx,.2335,1.2,.15,.075,'lcd',0,0,1.0,'lcd')
    for i in range(3):box(cx-.05+i*.05,.233,1.1,.03,.01,.022,M('#e6b422',.4),.003)
    AN.update(cl=(cx,.2,1.42),tx=(-.45,.65,1.67),one=(cx+.35,.3,1.06));CV=['w1','w2','w3'];QD=['lcd']
    S={'clamp':((.35,-2.1,1.6),(.35,.5,1.1),38,None)}
if SET in('live','volt'):
    # pressure test rig: big dial, transmitter, loop supply + display, HMI monitor
    gk=3.6;ga=imp('steam-boiler',(-1.62,.72,.93),gk,only='pressure_gauge')
    for n in('needle_pointer','needle_tail'):ga[n].hide_render=True
    bpy.context.view_layer.update();g=wp(ga['gauge_face']);gf=bounds([ga['gauge_face']]);rr=(gf[1].x-gf[0].x)/2*.78
    box(-1.62,.72,.84,.16,.16,.18,AL,.01);tube([(-1.62,.72,.80),(-1.3,.72,.80),(-.95,.78,.80),(-.72,.78,.80)],.035,AL).data.use_fill_caps=True
    if SET=='live':t,tp,tm=twowire(-.72,2.7);tz=1.72
    else:
        t=imp('pressure-tx-0-10v',(-.72,.78,Z),4.2);tp,to,tm=[wp(t[k]) for k in('v_plus','signal_out','v_minus')];tz=1.5
    ix=.28;box(ix,.85,Z+.3,.66,.28,.6,M('#55636e',.4),.012);yf=.71;box(ix,yf-.004,Z+.3,.61,.01,.55,M('#3d4a54',.45),.004);scrn(ix,yf-.012,Z+.42,.54,.30,'ma',name='ma')
    A_=term(ix-.14,yf-.03,Z+.16,RED,.028);B_=term(ix+.14,yf-.03,Z+.16,BLU,.028)
    if SET=='live':
        wire('w1',run(A_,tp,.79,.28),RED);wire('w2',run(tm,B_,.80,.42),AMB);CV=['w1','w2']
    else:
        C_=term(ix,yf-.03,Z+.16,AMB,.028);wire('w1',run(A_,tp,.785,.20),RED);wire('w2',run(to,C_,.80,.30),AMB);wire('w3',run(tm,B_,.80,.42),BLU);CV=['w1','w2','w3']
    box(1.4,.95,.765,.4,.26,.014,GM,.004);box(1.4,1.0,.95,.07,.04,.36,GM,.004);o=box(1.4,.9,1.35,1.28,.04,.76,BK,.01);o.rotation_euler[2]=-.10;s=scrn(0,0,0,1.24,.70,'hmi2',0,0,1.05,'mon');s.parent=o;s.location=(0,-.0215,0)
    e=line3('eth',[(ix+.32,.9,.86),(ix+.42,.95,.80),(1.1,1.1,.775),(1.35,1.05,.78)],.012,TE)
    AN.update(gc=g+Vector((0,-.02,0)),gu=g+Vector((0,-.02,rr)),gr=g+Vector((rr,-.02,0)),gT=(-1.62,.5,1.72),tx=(-.72,.65,tz),ma=(ix,.65,1.42),mon=(1.4,.8,1.80),cut=(-.2,.42,.80),cut2=(-.2,.28,.79));QD=['ma','mon']
    if SET=='volt':AN['cut']=(-.2,.30,.80)
    S={SET:((-.02,-3.55,1.72),(-.03,.7,1.22),37.5,None),SET+'g':((-1.1,-1.9,1.5),(-1.15,.7,1.2),37,None),SET+'m':((1.1,-1.75,1.55),(1.0,.8,1.27),35,None)}
if SET=='cab':
    lc=imp('loop-cable',(0,.55,Z+.36),9.5,rz=.0);box(-1.25,.55,Z+.17,.12,.2,.34,GM,.01);box(1.25,.55,Z+.17,.12,.2,.34,GM,.01)
    AN.update(tw=(.0,.4,1.33),foil=(.6,.4,1.33),dr=(.1,.4,1.0),jk=(-1.05,.4,1.33));S={'cab':((.25,-1.9,1.75),(.0,.55,1.13),42,None)}
fin({k+sfx:v for k,v in S.items() if not NOW or k==SET},QD,CV,AN)
