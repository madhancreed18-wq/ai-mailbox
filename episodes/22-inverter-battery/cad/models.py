# EP22 assets – parametric CadQuery models (mm, Z up). Each asset -> parts dict {part: (shape, material)}
import cadquery as cq, math
W=cq.Workplane
def rbox(w,d,h,r=0,er=0,at=(0,0,0)):
    b=W("XY").box(w,d,h)
    dims={'X':w,'Y':d,'Z':h}
    ax='Z' if min(dims.values())>2*r+0.4 else min(dims,key=dims.get)   # round edges parallel to thin axis for plates
    if r:
        o=[v for k,v in dims.items() if k!=ax]; r=min(r,min(o)/2-0.05)
        b=b.edges("|"+ax).fillet(r)
    if er:
        er=min(er,min(dims.values())/2-0.05); b=b.edges("not |"+ax).fillet(er)
    return b.translate(at)
def cylz(r,h,at=(0,0,0)): return W("XY").circle(r).extrude(h).translate(at)
def cyly(r,h,at=(0,0,0)): return W("XZ").circle(r).extrude(h/2,both=True).translate(at)
def cylx(r,h,at=(0,0,0)): return W("YZ").circle(r).extrude(h/2,both=True).translate(at)

def clamp_meter():
    # Typical 400A AC clamp meter: ~ 230 x 78 x 40 mm, jaw opening 30 mm (source: Mastech MS2001C / UNI-T UT204 spec sheets)
    bw,bd,bh=70,38,160
    body=rbox(bw,bd,bh,12,5,(0,0,bh/2))
    guard=rbox(84,46,12,10,4,(0,0,bh+4))
    body=body.union(guard)
    face=rbox(56,2,142,8,0,(0,-bd/2-0.6,82))
    lcd=rbox(48,1.2,30,3,0,(0,-bd/2-1.9,132))
    dial=cyly(17,4,(0,-bd/2-2.6,82)).union(rbox(26,5,6,2,0,(0,-bd/2-4.6,82)))
    btn=rbox(12,2.5,7,2,0,(-14,-bd/2-2.0,108)).union(rbox(12,2.5,7,2,0,(14,-bd/2-2.0,108)))
    jr=cyly(4.2,4,(-14,-bd/2-1.6,24)); jb=cyly(4.2,4,(14,-bd/2-1.6,24))
    jaw=(W("XZ").circle(38).circle(19).extrude(14,both=True).translate((0,0,bh+10+30)))
    jaw=jaw.cut(rbox(80,40,22,0,0,(0,0,bh+10-4)))           # flatten where it meets the body
    jaw=jaw.cut(W("XY").box(3,40,30).translate((-6,0,bh+10+30+28)))  # jaw split line
    jaw=jaw.edges().fillet(2.5) if False else jaw
    trig=rbox(10,22,48,4,2,(bw/2+3,0,bh-18)).rotate((bw/2,0,bh-30),(bw/2,1,bh-30),-12)
    return dict(body=(body,'yellow'),face=(face,'darkgrey'),lcd=(lcd,'lcd'),dial=(dial,'black'),btn=(btn,'grey'),jack_r=(jr,'red'),jack_b=(jb,'black'),jaw=(jaw,'black'),trigger=(trig,'black'))

def multimeter():
    # Handheld DMM with rubber holster ~ 185 x 92 x 45 mm (source: UNI-T UT33/UT58, Fluke 115 holster dims)
    hw,hd,hh=92,44,185
    hol=rbox(hw,hd,hh,14,6,(0,0,hh/2))
    hol=hol.cut(rbox(78,10,170,9,0,(0,-hd/2+2,hh/2)))      # front window for face plate
    face=rbox(80,3,172,9,0,(0,-hd/2+3.5,hh/2))
    lcd=rbox(64,1.5,38,3,0,(0,-hd/2+1.2,150))
    dial=cyly(27,5,(0,-hd/2+0.6,84)).union(rbox(44,7,9,3,0,(0,-hd/2-2.5,84)))
    btn=W("XY")
    for i,x in enumerate([-27,-9,9,27]): btn=btn.union(rbox(14,2.5,7,2,0,(x,-hd/2+1.2,121)))
    jacks={}
    for i,(x,c) in enumerate([(-27,'red'),(-9,'red'),(9,'black'),(27,'red')]):
        j=cyly(5,5,(x,-hd/2+0.8,24)).cut(cyly(2.4,8,(x,-hd/2-1,24))); jacks[f'jack{i}']=(j,c)
    d=dict(holster=(hol,'yellow'),face=(face,'darkgrey'),lcd=(lcd,'lcd'),dial=(dial,'black'),btn=(btn,'grey'));d.update(jacks);return d

def probe():
    h=cylz(5,95,(0,0,0)).edges(">Z or <Z").fillet(2)
    guard=W("XY").circle(8).extrude(4).translate((0,0,95))
    tip=cylz(1.2,26,(0,0,99)).union(W("XY").circle(1.2).workplane(offset=6).circle(0.2).loft().translate((0,0,125)))
    return dict(handle=(h.union(guard),'probe'),tip=(tip,'steel'))

def inverter():
    # Home sine-wave inverter 1100 VA ~ 380 x 310 x 150 mm (source: Microtek / Luminous 1100 VA datasheets)
    w,d,h=380,150,310
    body=rbox(w,d,h,22,8,(0,0,h/2))
    for i in range(7): body=body.cut(rbox(4,40,120,0,0,(-w/2+2,  -30+ i*0, h/2)).translate((0,0,0))) if False else body
    vents=W("XY")
    for i in range(9): vents=vents.union(rbox(6,90,3,1.5,0,(w/2,0,70+i*16)))
    body=body.cut(vents).cut(vents.mirror("YZ"))
    fas=rbox(w-16,12,h-16,20,5,(0,-d/2-2,h/2))
    stripe=rbox(w-40,4,26,10,0,(0,-d/2-8.6,62))
    win=rbox(130,3,72,8,0,(-70,-d/2-8.6,205))
    lcd=rbox(110,1.5,56,4,0,(-70,-d/2-10.4,205))
    btn=cyly(11,5,(95,-d/2-9.2,215)).union(cyly(11,5,(95,-d/2-9.2,170)))
    led=cyly(4,3,(40,-d/2-8.8,230)).union(cyly(4,3,(55,-d/2-8.8,230))).union(cyly(4,3,(70,-d/2-8.8,230)))
    feet=W("XY")
    for x in(-150,150):
        for y in(-55,55): feet=feet.union(cylz(10,8,(x,y,-6)))
    return dict(body=(body,'white'),fascia=(fas,'gloss'),stripe=(stripe,'orange'),window=(win,'black'),lcd=(lcd,'lcd'),buttons=(btn,'grey'),leds=(led,'led'),feet=(feet,'black'))

def battery():
    # Tall tubular 150 Ah: 505 x 192 x 455 mm (source: Exide/Luminous/Amaron tall tubular spec sheets)
    L,Wd,H=505,192,410
    body=rbox(L,Wd,H,8,3,(0,0,H/2))
    for x in range(-200,201,80): body=body.cut(rbox(40,4,300,6,0,(x,-Wd/2,H/2-10)))   # side ribs pattern
    lid=rbox(L+8,Wd+8,44,12,6,(0,0,H+18))
    caps=W("XY")
    for i in range(6): caps=caps.union(cylz(13,10,(-175+i*70,0,H+40)))
    dome=W("XY")
    for i in range(6): dome=dome.union(W("XY").sphere(8).translate((-175+i*70,0,H+50)))
    tp=cylz(11,22,(-L/2+55,0,H+40)); tn=cylz(11,22,(L/2-55,0,H+40))
    bootp=cylz(17,14,(-L/2+55,0,H+40)).edges(">Z").fillet(6); bootn=cylz(17,14,(L/2-55,0,H+40)).edges(">Z").fillet(6)
    hand=W("XY")
    for s in(-1,1): hand=hand.union(W("YZ").center(0,H-30).ellipse(48,26).ellipse(42,20).extrude(6,both=True).translate((s*(L/2+6),0,0)).cut(rbox(30,200,60,0,0,(s*(L/2+6),0,H-60))))
    label=rbox(300,1.5,150,8,0,(0,-Wd/2-1,H/2+40))
    return dict(body=(body,'battblack'),lid=(lid,'battgreen'),caps=(caps,'white'),domes=(dome,'floatgreen'),term_p=(bootp,'red'),term_n=(bootn,'black'),posts=(tp.union(tn),'brass'),handles=(hand,'rope'),label=(label,'label'))

def mcb():
    # 1-pole MCB: 17.5 mm module, 85 tall, 70 deep, stepped front (source: IEC 60898 DIN-rail MCB drawing). Back at Y=0, front toward -Y
    w=17.5
    base=rbox(w,45,85,0,1,(0,-22.5,0))
    mid=rbox(w,14,45,0,1,(0,-52,0))
    top=rbox(w,8,26,0,1,(0,-63,0))
    body=base.union(mid).union(top).cut(rbox(9,6,14,0,0,(0,-66,0)))
    tog=rbox(7,10,10,0,1.5,(0,-70,4))
    win=rbox(12,0.8,9,1,0,(0,-59.4,-17))
    clip=rbox(w,4,10,0,0,(0,-1,-30))
    return dict(body=(body.union(clip),'mcbwhite'),toggle=(tog,'blue'),window=(win,'label'))

def db_box():
    # 8-way MCB distribution board ~ 240 x 300 x 100 mm (source: Havells/Legrand 8-way DB catalogue)
    w,h,d=240,300,95
    box=rbox(w,d,h,8,3,(0,0,h/2)).cut(rbox(w-6,d,h-6,6,0,(0,-6,h/2)))
    rail=rbox(210,8,35,0,0,(0,10,150))
    nbar=rbox(120,10,10,0,0,(0,0,50)); ebar=rbox(120,10,10,0,0,(0,0,262))
    screws=W("XY")
    for x in range(-50,51,12):
        for z in (50,262): screws=screws.union(cyly(3,4,(x,-6,z)))
    plate=rbox(w-10,3,h-10,6,0,(0,-d/2+2,h/2)).cut(rbox(170,10,46,3,0,(0,-d/2,150)))
    return dict(box=(box,'dbwhite'),rail=(rail,'steel'),bars=(nbar.union(ebar),'brass'),screws=(screws,'steel'),plate=(plate,'dbwhite'))

def wall_fan():
    # 400 mm wall fan: guard Ø 470, motor Ø 130 (source: Usha/Crompton 400 mm wall fan specs)
    mot=W("XZ").circle(65).extrude(80).edges().fillet(20).translate((0,40,0))
    back=W("XZ").circle(50).workplane(offset=50).circle(30).loft().translate((0,90,0))
    knob=cylz(12,18,(0,70,60))
    mount=rbox(70,20,90,10,4,(0,190,-10)).union(rbox(30,90,30,8,4,(0,145,-10)))
    hub=W("XZ").sphere(32).translate((0,-50,0)).cut(rbox(80,80,80,0,0,(0,-10,0)))
    blades=W("XY")
    for i in range(3):
        a=i*120
        bl=W("XZ").ellipse(95,48).extrude(2.5,both=True).translate((0,0,110)).rotate((0,0,110),(0,0,111),0)
        bl=bl.rotate((0,0,110),(0,1,110),0).rotate((0,0,0),(1,0,0),0)
        bl=bl.rotate((0,0,110),(0,0,111),18).rotate((0,0,0),(0,1,0),a).translate((0,-40,0))
        blades=blades.union(bl)
    blades=blades.translate((0,0,0))
    guard=W("XY")
    for r in (50,100,150,195):     # domed front and back grilles meeting at the rim (y=-40)
        bulge=34*(1-(r/225)**2)
        guard=guard.union(W("XZ").circle(r).circle(r-3).extrude(1.5,both=True).translate((0,-40-bulge,0)))
        guard=guard.union(W("XZ").circle(r).circle(r-3).extrude(1.5,both=True).translate((0,-40+bulge,0)))
    for i in range(18):
        for s_ in (-1,1):
            pts=[(0,0)]+[(r, s_*34*(1-(r/225)**2)) for r in range(20,231,15)]
            sp=W("XY").polyline([(x,y-40) for x,y in pts]).offset2D(1.4).extrude(1.4,both=True) if False else None
            seg=W("XY")
            for (r1,b1),(r2,b2) in zip(pts[:-1],pts[1:]):
                L=math.hypot(r2-r1,b2-b1);ang=math.degrees(math.atan2(b2-b1,r2-r1))
                seg=seg.union(W("XY").box(L+1,3,3).rotate((0,0,0),(0,0,1),ang).translate(((r1+r2)/2,(b1+b2)/2-40,0)))
            guard=guard.union(seg.rotate((0,0,0),(0,1,0),i*20))
    rim=W("XZ").circle(230).circle(222).extrude(6,both=True).translate((0,-40,0))
    guard=guard.union(rim)
    return dict(motor=(mot.union(back).union(knob),'fanwhite'),mount=(mount,'fanwhite'),hub=(hub,'fanwhite'),blades=(blades,'blade'),guard=(guard,'chrome'))

def water_cooler():
    # Stainless steel water cooler 80 L: ~ 600 x 550 x 1250 mm (source: Voltas/Blue Star SS cooler catalogue)
    w,d,h=600,550,1250
    body=rbox(w,d,h,10,3,(0,0,h/2))
    louv=W("XY")
    for i in range(10): louv=louv.union(rbox(380,10,6,3,0,(0,-d/2,140+i*22)))
    body=body.cut(louv)
    top=rbox(w+10,d+10,30,12,6,(0,0,h+12))
    panel=rbox(440,8,300,12,0,(0,-d/2-2,880))
    taps=W("XY")
    for x in(-110,110):
        t=cyly(14,40,(x,-d/2-22,920)).union(W("XY").box(16,16,50).translate((x,-d/2-40,895))).union(rbox(36,12,18,4,0,(x,-d/2-30,945)))
        taps=taps.union(t)
    tray=rbox(400,90,25,8,3,(0,-d/2-40,770))
    grill=W("XY")
    for i in range(12): grill=grill.union(rbox(380,4,3,0,0,(0,-d/2-40-30+i*5,784)))
    lamps=cyly(9,4,(170,-d/2-6,1000)).union(cyly(9,4,(200,-d/2-6,1000)))
    return dict(body=(body,'steel'),top=(top,'steel'),panel=(panel,'steeldark'),taps=(taps,'chrome'),tray=(tray,'steeldark'),grill=(grill,'chrome'),lamps=(lamps,'led'))

def ups():
    # 1 kVA online tower UPS ~ 145 x 360 x 220 mm (source: APC SRV1KI / Numeric 1 kVA online datasheet)
    w,d,h=145,360,220
    body=rbox(w,d,h,10,4,(0,0,h/2))
    fas=rbox(w-6,10,h-6,10,3,(0,-d/2-3,h/2))
    lcd=rbox(70,2,32,3,0,(0,-d/2-9,160))
    btn=cyly(7,4,(-25,-d/2-9,110)).union(cyly(7,4,(0,-d/2-9,110))).union(cyly(7,4,(25,-d/2-9,110)))
    grill=W("XY")
    for i in range(8): grill=grill.union(rbox(90,3,4,2,0,(0,-d/2-8.5,30+i*9)))
    sock=W("XY")
    for z in(70,140): sock=sock.union(rbox(40,6,34,6,0,(30,d/2+2,z)))
    return dict(body=(body,'upsblack'),fascia=(fas,'upsdark'),lcd=(lcd,'lcd'),buttons=(btn,'grey'),grill=(grill,'upsblack'),sockets=(sock,'white'))

def drill():
    # 13 mm corded drill ~ 260 x 70 x 230 mm (source: Bosch GSB 13 RE spec)
    prof=(W("XZ").moveTo(-110,160).lineTo(70,160).threePointArc((95,185),(70,210)).lineTo(-110,210).threePointArc((-130,185),(-110,160)).close())
    barrel=prof.extrude(32,both=True).edges().fillet(10)
    grip=W("XZ").moveTo(-70,165).lineTo(-30,165).lineTo(-40,40).lineTo(-80,40).close().extrude(26,both=True).edges().fillet(8)
    base=rbox(90,60,40,12,8,(-60,0,25))
    trig=rbox(14,16,26,4,2,(-22,0,140))
    chuck=W("YZ").circle(20).workplane(offset=50).circle(14).loft().translate((95,0,185))
    bit=cylx(4,90,(190,0,185))
    return dict(body=(barrel.union(grip).union(base),'drillorange'),trigger=(trig,'black'),chuck=(chuck,'black'),bit=(bit,'steel'))

ASSETS=dict(clamp_meter=clamp_meter,multimeter=multimeter,probe=probe,inverter=inverter,battery=battery,mcb=mcb,db_box=db_box,wall_fan=wall_fan,water_cooler=water_cooler,ups=ups,drill=drill)

def office_chair():
    # Mid-back office chair: seat 480x470, seat height ~470, 5-star base Ø 640 (source: typical BIFMA task chair spec)
    base=W("XY")
    for i in range(5):
        leg=rbox(300,40,28,0,8,(150,0,90)).rotate((0,0,0),(0,0,1),i*72)
        base=base.union(leg)
    hub=cylz(45,70,(0,0,65))
    casters=W("XY")
    for i in range(5):
        a=math.radians(i*72);x,y=290*math.cos(a),290*math.sin(a)
        casters=casters.union(cylx(28,30,(x,y,30)).rotate((x,y,0),(x,y,1),i*72))
    lift=cylz(16,260,(0,0,130)).union(cylz(24,120,(0,0,130)))
    seat=rbox(480,470,70,60,25,(0,0,430))
    back=rbox(460,60,520,60,25,(0,215,760)).rotate((0,215,500),(1,215,500),-8)
    spine=rbox(60,30,260,10,5,(0,240,480))
    arms=W("XY")
    for s in(-1,1): arms=arms.union(rbox(30,40,200,8,5,(s*255,30,520))).union(rbox(60,260,30,12,8,(s*255,10,630)))
    return dict(base=(base.union(hub),'chromedark'),casters=(casters,'black'),lift=(lift,'chrome'),seat=(seat,'fabric'),back=(back,'fabric'),frame=(spine.union(arms),'black'))

def monitor():
    # 22" monitor: 500 x 300 panel, 12 mm bezel (source: typical 21.5" LED monitor)
    panel=rbox(500,22,300,6,3,(0,0,330))
    neck=rbox(40,30,170,8,4,(0,25,215))
    foot=rbox(220,170,14,40,6,(0,20,7))
    scr=rbox(476,1,276,2,0,(0,-11.6,334))
    return dict(panel=(panel.union(neck).union(foot),'black'),screen=(scr,'screen'))

def cpu_tower():
    b=rbox(180,400,400,6,3,(0,0,200))
    face=rbox(176,4,396,6,0,(0,-200,200))
    pw=cyly(9,4,(0,-203,350));led=rbox(40,3,4,1,0,(0,-203,330))
    return dict(case=(b,'black'),face=(face,'upsdark'),power=(pw,'grey'),led=(led,'led'))

def desk():
    # Office desk 1400 x 700 x 750 with 3-drawer pedestal (source: Godrej/Featherlite office desk)
    top=rbox(1400,700,25,8,3,(0,0,738))
    ped=rbox(420,620,700,4,2,(450,0,370))
    drw=W("XY")
    for i,h in enumerate([150,150,330]):
        z=[640,480,250][i];drw=drw.union(rbox(400,6,h-12,4,1,(450,-313,z)))
    hnd=W("XY")
    for z in(640,480,330): hnd=hnd.union(rbox(120,14,12,5,2,(450,-322,z+40)))
    leg=rbox(30,620,700,3,1,(-680,0,370))
    modesty=rbox(1100,18,380,2,1,(-120,320,520))
    return dict(top=(top,'woodlight'),pedestal=(ped.union(leg).union(modesty),'deskgrey'),drawers=(drw,'woodlight'),handles=(hnd,'chrome'))

def keyboard():
    b=rbox(440,140,18,8,3,(0,0,9))
    keys=W("XY")
    for r in range(5):
        for c in range(15): keys=keys.union(rbox(22,20,5,3,0,(-180+c*26,-50+r*25,20)))
    mouse=W("XY").ellipse(32,55).extrude(25).edges(">Z").fillet(10).translate((290,0,0))
    return dict(base=(b,'black'),keys=(keys,'grey'),mouse=(mouse,'black'))

def file_cabinet():
    # 4-drawer steel filing cabinet 470 x 620 x 1330 (source: Godrej 4-drawer)
    b=rbox(470,620,1330,4,2,(0,0,665))
    drw=W("XY");hnd=W("XY")
    for i in range(4):
        z=160+i*325;drw=drw.union(rbox(440,6,300,4,1,(0,-312,z)));hnd=hnd.union(rbox(140,20,24,6,3,(0,-322,z+60)));hnd=hnd.union(rbox(60,3,30,2,0,(0,-316,z+110)))
    return dict(body=(b,'cabgrey'),drawers=(drw,'cabgrey2'),handles=(hnd,'chrome'))

def wall_clock():
    rim=W("XZ").circle(160).circle(145).extrude(25,both=True)
    face=W("XZ").circle(146).extrude(6,both=True).translate((0,8,0))
    ticks=W("XY")
    for i in range(12):
        ticks=ticks.union(W("XY").box(6,3,22 if i%3==0 else 12).translate((0,-1,125)).rotate((0,0,0),(0,1,0),i*30))
    h1=W("XY").box(8,3,80).translate((0,-3,36)).rotate((0,0,0),(0,1,0),-60)
    h2=W("XY").box(5,3,115).translate((0,-5,52)).rotate((0,0,0),(0,1,0),70)
    return dict(rim=(rim,'black'),face=(face,'white'),marks=(ticks.union(h1).union(h2),'black'))

def door():
    # Flush door 900 x 2100 with frame and lever handle
    fr=rbox(1000,120,2160,0,0,(0,0,1080)).cut(rbox(900,200,2100,0,0,(0,0,1050)))
    leaf=rbox(890,40,2090,0,3,(0,0,1048))
    pane=rbox(300,8,700,10,0,(0,-22,1450))
    lever=cyly(22,40,(360,-40,1000)).union(rbox(120,20,18,6,4,(310,-62,1000)))
    return dict(frame=(fr,'woodlight'),leaf=(leaf,'wooddoor'),pane=(pane,'glass'),lever=(lever,'chrome'))

def plant():
    pot=W("XY").circle(140).workplane(offset=320).circle(170).loft().translate((0,0,0))
    soil=cylz(160,10,(0,0,300))
    leaves=W("XY")
    for i in range(9):
        a=i*40;h=500+(i%3)*160
        lf=W("XY").ellipse(40,14).extrude(h).translate((0,0,300)).rotate((0,0,300),(1,0,300),18+(i%3)*8).rotate((0,0,0),(0,0,1),a)
        leaves=leaves.union(lf)
    return dict(pot=(pot,'potwhite'),soil=(soil,'soil'),leaves=(leaves,'leaf'))

ASSETS.update(office_chair=office_chair,monitor=monitor,cpu_tower=cpu_tower,desk=desk,keyboard=keyboard,file_cabinet=file_cabinet,wall_clock=wall_clock,door=door,plant=plant)
