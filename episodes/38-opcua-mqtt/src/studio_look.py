exec(open('/tmp/bl/stu.py').read())
wall=M('#dfe3e6',.55);steel=M('#c3c8cc',.28,1);duct=M('#b4bac0',.55);dark=M('#22272b',.5);teal=M('#14a89a',.42);white=M('#eef0f1',.6)
# studio: cyclorama + mounting plate
box(0,.9,-.2,14,.05,8,M('#e6ebf0',.9),0);box(0,-2,-1.3,14,8,.05,M('#e9edf0',.8),0)
box(0,.012,0,2.1,.018,1.02,wall,.004)
for x in(-.98,-.5,0,.5,.98):
    for z in(-.46,.46):
        bpy.ops.mesh.primitive_cylinder_add(radius=.007,depth=.006,location=(x,0,z),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(steel)
box(0,-.004,.1,2.0,.006,.035,steel,.001)
for z in(.118,.082):box(0,-.008,z,2.0,.012,.002,steel,0)
# slotted duct
DZ=-.19
box(0,-.03,DZ,2.0,.06,.075,duct,.002);box(0,-.064,DZ,2.0,.006,.082,M('#c6cbd0',.5),.002)
import random
for i in range(98):box(-.98+i*.02,-.0615,DZ+.046,.006,.006,.018,dark,0)
R='assets-chatgpt/';B=-.004
d={}
d['a']=glb('34-profinet/'+R+'pn-plc.glb',-.40,.1,B,None,'a');d['b']=glb('36-ethernet-ip/'+R+'eip-plc.glb',-.17,.1,B,None,'b');d['c']=glb('32-modbus-tcp/'+R+'plc-eth.glb',.04,.1,B,.14,'c');d['g']=glb('38-opcua-mqtt/'+R+'edge-gateway.glb',.25,.1,B,.155,'g');d['h']=glb('31-modbus-rtu/'+R+'hmi-7in.glb',.57,.1,B,.27,'h')
F='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def f(z,w=800):
    q=ImageFont.truetype(F,z);q.set_variation_by_axes([w]);return q
im=Image.new('RGB',(1280,760),(13,24,42));dr=ImageDraw.Draw(im);dr.rectangle((0,0,1280,100),fill=(20,168,154));dr.text((40,50),'SCADA',font=f(58),fill='white',anchor='lm');dr.ellipse((1180,35,1210,65),fill=(74,222,128))
for k,(n,v,u) in enumerate([('LINE 1','72.4','°C'),('LINE 2','1500','rpm'),('LINE 3','ON','motor')]):
    x=35+k*408;dr.rounded_rectangle((x,135,x+390,440),22,fill=(29,53,87));dr.text((x+195,185),n,font=f(42),fill=(168,218,220),anchor='mm');dr.text((x+195,300),v,font=f(112),fill=(74,222,128),anchor='mm');dr.text((x+195,395),u,font=f(38,600),fill=(150,170,190),anchor='mm')
dr.line([(50+i*38,620-62*math.sin(i*.5)-26*math.sin(i*1.4)) for i in range(32)],fill=(255,183,3),width=11,joint='curve');im.save('/tmp/bl/hmi.png')
so=[o for o in d['h'][0] if o.name.lower().startswith('screen')][0];lo,hi=bounds([so]);a=M('#000000',.15);t=a.node_tree;tx=t.nodes.new('ShaderNodeTexImage');tx.image=D.images.load('/tmp/bl/hmi.png');b=t.nodes['Principled BSDF'];t.links.new(tx.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.0
bpy.ops.mesh.primitive_plane_add(size=1,location=((lo.x+hi.x)/2,lo.y-.0008,(lo.z+hi.z)/2),rotation=(math.pi/2,0,0));p=bpy.context.object;p.scale=(hi.x-lo.x,hi.z-lo.z,1);p.data.materials.append(a)
# LEDs glow
for k in d:
    for o in d[k][0]:
        if o.type=='MESH' and o.name.lower().startswith('led') and 'text' not in o.name and 'label' not in o.name:
            for s in o.material_slots:
                if s.material and s.material.use_nodes:
                    q=s.material.node_tree.nodes.get('Principled BSDF')
                    if q:
                        c=q.inputs['Base Color'].default_value
                        if max(c[:3])>.25:q.inputs['Emission Color'].default_value=c;q.inputs['Emission Strength'].default_value=2.5
def pc(k,*names):
    for n in names:
        L=[o for o in d[k][0] if o.type=='MESH' and o.name.lower().split('.')[0].startswith(n) and 'label' not in o.name]
        if L:
            lo,hi=bounds(L);return Vector(((lo.x+hi.x)/2,lo.y,(lo.z+hi.z)/2))
    print('NOPORT',k,sorted({o.name for o in d[k][0]})[:80]);return None
P={'a':pc('a','port_x1p1'),'b':pc('b','port_a1'),'c':pc('c','port_eth'),'g':pc('g','lan','rj45_lan','port_lan','a_lan'),'w':pc('g','wan','rj45_wan','port_wan')}
print(P)
pulse=M('#00e6c3',.4,0,1.5);pulseO=M('#ff6a10',.4,0,1.5);org=M('#f07a1c',.42)
def cable(p,x2,m,pm,us,up=False,end=None):
    old=set(D.objects);N,lo,hi=glb('34-profinet/'+R+'pn-plug.glb',p.x,p.z,p.y+.016,None,'plug')
    y=lo.y;e=(x2,-.045,DZ+.035)
    pts=[(p.x,y+.004,p.z),(p.x,y-.018,p.z-.006),(p.x+(e[0]-p.x)*.5,y-.016,p.z-.05),e]
    if up:pts=[(p.x,y+.004,p.z),(p.x,y-.02,p.z-.004),(p.x+.06,y-.022,p.z-.045)]+end
    tube(pts,.0033,m)
    for u in us:
        o=tube(pts,.0037,pm);o.data.bevel_factor_start=u;o.data.bevel_factor_end=u+.14
if P['a']:cable(P['a'],P['a'].x+.02,teal,pulse,(.35,))
if P['b']:cable(P['b'],P['b'].x+.02,teal,pulse,(.55,))
if P['c']:cable(P['c'],P['c'].x+.02,teal,pulse,(.3,))
if P['g']:cable(P['g'],P['g'].x-.02,teal,pulse,(.5,))
if P['w']:cable(P['w'],0,org,pulseO,(.3,.7),True,[(.40,-.075,-.1),(.52,-.05,-.11),(.56,-.02,-.02)])
# light: big soft key left, rim right, overhead strip
area((-1.7,-2.0,1.7),(0,0,0),1.1,1.1,64,(1,.94,.86));area((1.9,-1.1,.9),(.2,0,0),.5,1.4,16,(.82,.91,1));area((0,-.7,1.5),(0,0,.1),2.6,.25,14,(1,1,1))
W=D.worlds.new('w');sc.world=W;W.use_nodes=True;b=W.node_tree.nodes['Background'];b.inputs[0].default_value=(*hx('#dfe8f2'),1);b.inputs[1].default_value=.36
cam=D.cameras.new('c');co=D.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.sensor_width=36
def look(p,t,ln,fs,foc=None):
    co.location=p;co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();cam.lens=ln;cam.dof.use_dof=True;cam.dof.aperture_fstop=fs;cam.dof.focus_distance=(Vector(foc or t)-Vector(p)).length
sc.render.engine='CYCLES';sc.cycles.samples=40;sc.cycles.use_denoising=True;sc.cycles.max_bounces=6;sc.cycles.caustics_reflective=False;sc.cycles.caustics_refractive=False;sc.render.use_persistent_data=True
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.15
sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.resolution_percentage=int(sys.argv[2]);sc.render.image_settings.file_format='PNG'
from bpy_extras.object_utils import world_to_camera_view as wc
Y,G,OR=(250,204,21),(74,222,128),(249,115,22);TE=(20,184,166)
S={'wide':((-.42,-1.62,.3),(.1,0,.035),40,7,(.1,-.1,.08),[('PLC 1',(-.40,-.07,.215),Y),('PLC 2',(-.17,-.07,.215),Y),('PLC 3',(.04,-.05,.215),Y),('GATEWAY',(.25,-.05,.22),OR),('SCADA',(.57,-.03,.272),G)],'OPC UA = one common language'),
'close':((-.3,-.66,.2),(-.13,-.07,.075),40,4.5,(-.17,-.14,.07),[('OPC UA',(-.17,-.1,.195),TE)],None)}
def pill(im,x,y,t,c,fz):
    d=ImageDraw.Draw(im);ft=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',fz);w=d.textlength(t,font=ft)/2+fz*.55;h=fz*.85;d.rounded_rectangle((x-w,y-h,x+w,y+h),fz*.34,fill=(15,23,42),outline=c,width=max(3,fz//11));d.text((x,y),t,font=ft,fill='white',anchor='mm')
for k in sys.argv[3:]:
    p,t,ln,fs,fo,L,capt=S[k];look(p,t,ln,fs,fo);sc.render.filepath=f'/tmp/bl/st-{k}.png';t0=time.time();bpy.ops.render.render(write_still=True);print('TIME',k,round(time.time()-t0,1),flush=True)
    im=Image.open(f'/tmp/bl/st-{k}.png').convert('RGB');w,h=im.size;s=w/1920
    for tx_,q,c in L:
        v=wc(sc,co,Vector(q));pill(im,v.x*w,(1-v.y)*h,tx_,c,int(38*s))
    if capt:pill(im,w/2,h-95*s,capt,TE,int(56*s))
    im.save(f'/tmp/bl/st-{k}.jpg',quality=93)
