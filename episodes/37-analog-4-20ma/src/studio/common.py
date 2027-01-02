src=open('/tmp/b37/room2.py').read()
i=src.index("# ---- CONTROL ROOM");j=src.index("# ---- light ----")
head=src[:i];k=src.index("def pot(");pt=src[k:src.index("pot(.2,2.6)")]
exec(head+"CUR={}\nLG=M('#9fb0b8',.45)\ndef line3(k,pts,R=.013,m=None):CUR[k]=(pts,R);return tube(pts,R,m or LG)\nCB=M('#dde1e4',.42);IN=M('#eceff1',.5);DK=M('#22272b',.5)\n"+pt+src[j:])
s2=open('/tmp/bl/sets.py').read().replace('/tmp/bl','/tmp/b37');a=s2.index("def desk(");b=s2.index("def onz(");c=s2.index("def setscreen(");d=s2.index("def gateway(")
exec(s2[a:b]+s2[c:d])
A37='37-analog-4-20ma/assets-chatgpt/'
RED=M('#d93636',.38);BLU=M('#2f6fe0',.38);AMB=M('#f08a1c',.38);BLK=M('#1c2126',.42);COP=M('#c87a45',.3,1)
def imp(k,loc,s=1.,rz=0,hide=(),only=None):
    """import glb; returns dict of nodes. loc = base centre"""
    old=set(D.objects);bpy.ops.import_scene.gltf(filepath=E+A37+k+'.glb');N=[o for o in D.objects if o not in old];e=D.objects.new('e_'+k,None);sc.collection.objects.link(e);ids={o.name.split('.')[0] if '.' in o.name else o.name:o for o in reversed(N)}
    def sub(o):return [o]+[y for c in o.children for y in sub(c)]
    bpy.context.view_layer.update()
    if only:
        r=ids[only];m=r.matrix_world.copy();r.parent=None;r.matrix_world=m;keep=set(sub(r))
        for o in N:
            if o not in keep:D.objects.remove(o)
        N=list(keep);ids={o.name.split('.')[0]:o for o in N};bpy.context.view_layer.update();lo,hi=bounds(N);c=(lo+hi)/2;r.location-=Vector((c.x,c.y,lo.z))
    for o in N:
        if o.parent is None:o.parent=e
    e.location=loc;e.scale=(s,)*3;e.rotation_euler[2]=rz
    for h in hide:
        for o in sub(ids[h]):o.hide_render=True;o.hide_viewport=True
    bpy.context.view_layer.update();return ids
def wp(n):return n.matrix_world.translation.copy()
def label(tex,x,y,z,w,h,name=None,es=.75):return scrn(x,y,z,w,h,tex,0,0,es,name)
def term(x,y,z,c,r=.032):
    """big ring-socket terminal, face towards -Y, returns socket point"""
    box(x,y+.03,z+.012,r*2.9,.06,r*4.6,DK,.005)
    bpy.ops.mesh.primitive_torus_add(major_radius=r*.72,minor_radius=r*.2,location=(x,y-.002,z-.012),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(AL);bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cylinder_add(radius=r*.68,depth=.004,location=(x,y-.0005,z-.012),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(M('#050708',.8))
    bpy.ops.mesh.primitive_cylinder_add(radius=r*.6,depth=.012,location=(x,y-.004,z+r*1.35),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(AL);box(x,y-.011,z+r*1.35,r*.9,.004,r*.16,DK,0)
    box(x,y-.004,z-r*2.1,r*2.2,.02,r*.45,c,.002);return Vector((x,y-.006,z-.012))
def ferr(p,R):
    """ferrule sleeve at a wire end"""
    bpy.ops.mesh.primitive_cylinder_add(radius=R*1.35,depth=.05,location=(p[0],p[1]-.03,p[2]),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(IN)
def psu(x,y,z,w=.5,h=.62,tex='p_psu'):
    box(x,y,z+h/2,w,.3,h,M('#55636e',.4),.012);yf=y-.15;box(x,yf-.004,z+h/2,w-.05,.01,h-.05,M('#3d4a54',.45),.004)
    label(tex,x,yf-.0105,z+h-.13,w-.1,(w-.1)*.3);box(x+w/2-.05,yf-.012,z+h-.035,.03,.008,.018,M('#35e08a',.4,0,5),.002)
    for i in range(9):box(x-w/2+.06+i*(w-.12)/8,y,z+h+.001,.02,.2,.004,DK,0)
    L=('p_24','p_0') if tex=='p_psu' else ('p_s1','p_s2')
    P=[term(x+s*.11,yf-.03,z+.19,cc) for s,cc in((-1,RED),(1,BLU))]
    for s,t in zip((-1,1),L):label(t,x+s*.11,yf-.0105,z+.33,.13,.07)
    return P
def wire(k,pts,m,R=.0135,f=(1,1)):
    if not NOW:line3(k,pts,R,m)
    else:CUR[k]=(pts,R)
    if not NOW:
        if f[0]:ferr(pts[0],R)
        if f[1]:ferr(pts[-1],R)
NOW=False
def run(A,B,low,ya,mid=None):
    """socket A out to the front, down to height low, across, up into socket B"""
    A,B=Vector(A),Vector(B);s=1 if B.x>A.x else -1
    return [A+Vector((0,.012,0)),(A.x,A.y-.075,A.z-.01),(A.x+s*.01,ya,(A.z+low)/2),(A.x+s*.06,ya,low+.03),(A.x+s*.14,ya,low),(B.x-s*.14,ya,low),(B.x-s*.06,ya,low+.03),(B.x-s*.01,ya,(B.z+low)/2),(B.x,B.y-.075,B.z-.01),B+Vector((0,.012,0))]
def fin(S,QD,CV,AN,only=None):
    TT=sys.argv[1]
    for k,(p,t,ln,fs) in S.items():
        if only and k not in only:continue
        look(p,t,ln,fs)
        if TT=='test':sc.render.resolution_percentage=36;sc.cycles.samples=10;sc.render.filepath=f'/tmp/b37/pt-{k}.png';bpy.ops.render.render(write_still=True);print('TEST',k,flush=True)
        else:export(k,QD,CV,AN)
