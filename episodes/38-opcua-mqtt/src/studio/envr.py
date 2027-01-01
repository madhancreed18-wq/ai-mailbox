exec(open('/tmp/bl/stu.py').read())
N,lo,hi=glb('38-opcua-mqtt/assets-chatgpt/message-envelope.glb',0,0,0,1.0,'e')
for c,o_ in(('o','#ff7a1a'),('r','#e53535')):
    for o in N:
        n=o.name.lower()
        if o.type!='MESH':continue
        if 'tick' in n or 'ack' in n or 'flag' in n:o.hide_render=True;continue
        big=max(o.dimensions)>.9 and min(o.dimensions)>.05
        for sl in o.material_slots:sl.material=M(o_ if big else '#ffffff',.4)
    if c=='o':
        area((-2,-3,3),(0,0,0),2,2,160,(1,.97,.92));area((3,-2,0),(0,0,0),1,2,50,(.85,.92,1));W=D.worlds.new('w');sc.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[1].default_value=.6
        cam=D.cameras.new('c');co=D.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.lens=60;co.location=(-1.3,-3.2,.8);co.rotation_euler=(-co.location).to_track_quat('-Z','Y').to_euler()
        sc.render.engine='CYCLES';sc.cycles.samples=48;sc.cycles.use_denoising=True;sc.render.film_transparent=True;sc.render.resolution_x=420;sc.render.resolution_y=360;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.view_settings.look='AgX - High Contrast'
    sc.render.filepath=f'/tmp/bl/pl/_env_{c}.png';bpy.ops.render.render(write_still=True)
