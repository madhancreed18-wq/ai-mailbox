"""QA imports each actual GLB into a fresh Blender scene. Two distinct rendered angles.
Checks finite geometry, closed outward mesh triangles, required transforms and bounds.
"""
import bpy,bmesh,json,math,sys,hashlib
from pathlib import Path
from mathutils import Vector as V,Quaternion
OUT=Path(__file__).resolve().parent.parent
MAN=json.loads((OUT/'manifest.json').read_text())
def point(o,target):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
def area(n,p,t,power,size):
 d=bpy.data.lights.new(n,'AREA');d.energy=power;d.shape='DISK';d.size=size
 o=bpy.data.objects.new(n,d);bpy.context.collection.objects.link(o);o.location=p;point(o,t)
def check(a):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 bpy.ops.import_scene.gltf(filepath=str(OUT/a['file']))
 bpy.context.view_layer.update()
 objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
 pts=[o.matrix_world@V(q) for o in objs for q in o.bound_box]
 lo=V(tuple(min(p[i] for p in pts) for i in range(3)));hi=V(tuple(max(p[i] for p in pts) for i in range(3)))
 d=hi-lo;ct=(lo+hi)/2;span=max(d);tri=0;flat=0;nonfinite=0;nonunit=0;negative=[];open_mesh=[];dupf=0
 for o in objs:
  m=o.data;m.calc_loop_triangles();tri+=len(m.loop_triangles)
  nonfinite+=sum(not all(math.isfinite(q) for q in v.co) for v in m.vertices)
  flat+=sum(t.area<1e-14 for t in m.loop_triangles)
  nonunit+=sum(abs(v.normal.length-1)>.02 for v in m.vertices if v.normal.length>1e-5)
  bm=bmesh.new();bm.from_mesh(m)
  # glTF may split normals/UV at seams; weld coincident coordinates for solid-shell volume test.
  bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-7)
  if bm.calc_volume(signed=True)<-1e-13:negative.append(o.name)
  if any(not e.is_manifold for e in bm.edges):open_mesh.append(o.name)
  seen=set()
  for f in bm.faces:
   k=tuple(sorted(tuple(round(x,7) for x in v.co) for v in f.verts))
   if k in seen:dupf+=1
   seen.add(k)
  bm.free()
 missing=[n for n in a['required_nodes'] if bpy.data.objects.get(n) is None]
 wrong=[n for n,v in a['required_nodes'].items() if bpy.data.objects.get(n) and v['kind']=='mesh' and bpy.data.objects[n].type!='MESH']
 root=bpy.data.objects.get(a['root']);base=(root is not None) and abs(lo.z)<2e-6 and abs(lo.x+hi.x)<2e-6 and abs(lo.y+hi.y)<2e-6 and root.matrix_world.translation.length<1e-6
 q={'file':a['file'],'sha256':hashlib.sha256((OUT/a['file']).read_bytes()).hexdigest(),'loaded_from_glb':True,'mesh_objects':len(objs),'triangles':tri,'zero_area_triangles':flat,'nonfinite_vertices':nonfinite,'nonunit_nonzero_vertex_normals':nonunit,'negative_volume_meshes':negative,'post_weld_nonmanifold_meshes':open_mesh,'duplicates_within_mesh':dupf,'missing_nodes':missing,'wrong_node_type':wrong,'base_origin_pass':base,'actual_dimensions_native_m':list(d),'bytes':(OUT/a['file']).stat().st_size}
 q['pass']=not (flat or nonfinite or nonunit or negative or open_mesh or dupf or missing or wrong) and base and q['bytes']<8_000_000
 if a.get('reused_geometry'):q['alias_positions_pass']=all((bpy.data.objects[n].matrix_world.translation-bpy.data.objects[v['same_transform_as']].matrix_world.translation).length<1e-7 for n,v in a['required_nodes'].items());q['pass_alias_only']=not missing and q['alias_positions_pass']
 # Prove manipulability of named targets; moving then restoring changes world transform.
 moved=[]
 for n,v in a['required_nodes'].items():
  o=bpy.data.objects.get(n)
  if not o:continue
  old=o.location.copy();before=o.matrix_world.translation.copy();o.location.x+=span*.03;bpy.context.view_layer.update()
  if (o.matrix_world.translation-before).length>span*.01:moved.append(n)
  o.location=old;bpy.context.view_layer.update()
 q['required_node_translation_test']=len(moved)==len(a['required_nodes']);q['pass'] &= q['required_node_translation_test']
 print('QA',a['file'],json.dumps(q),flush=True)
 # floor not in GLB: proof only.
 bpy.ops.mesh.primitive_plane_add(size=span*200,location=(0,0,-.002*span));floor=bpy.context.object
 mat=bpy.data.materials.new('studio-floor');mat.use_nodes=True;mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.64,.68,.71,1);mat.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.68;floor.data.materials.append(mat)
 sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=12;sc.cycles.use_denoising=False;sc.render.resolution_x=760;sc.render.resolution_y=560;sc.render.resolution_percentage=100
 sc.world=bpy.data.worlds.new('neutral studio');sc.world.use_nodes=True;sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.74,.81,.91,1);sc.world.node_tree.nodes['Background'].inputs[1].default_value=.45
 s=span;area('key',ct+V((-1.4,-1.7,2.1))*s,ct,130*s*s,1.6*s);area('fill',ct+V((1.6,-.6,1.2))*s,ct,80*s*s,1.5*s);area('rim',ct+V((.5,1.2,1.9))*s,ct,160*s*s,1.1*s)
 sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=-.6
 camdata=bpy.data.cameras.new('cam');cam=bpy.data.objects.new('cam',camdata);sc.collection.objects.link(cam);sc.camera=cam;camdata.type='ORTHO';camdata.clip_start=max(s*.001,.00005);camdata.clip_end=s*300
 angles=[('threequarter',V((.60,-1,.53))),('front',V((0,-1,.10)))]
 if a['file']=='steam-boiler.glb':angles=[('threequarter',V((1.05,-1,.58))),('frontside',V((.16,-1,.15)))]
 if a['file'] in ('pressure-tx-0-10v.glb','tx-3wire-4-20.glb','tx-4wire-4-20.glb','generic-plc-ai-active.glb'):angles=[('threequarter',V((.60,-1,.53)))]
 if a['file']=='hot-pipe-cable.glb':angles=[('threequarter',V((.25,-1,1.05))),('front',V((0,-1,.65)))]
 for label,dir in angles:
  cam.location=ct+dir.normalized()*s*3;point(cam,ct);bpy.context.view_layer.update()
  inv=cam.matrix_world.inverted();vs=[inv@p for p in pts];w=max(p.x for p in vs)-min(p.x for p in vs);h=max(p.y for p in vs)-min(p.y for p in vs)
  camdata.ortho_scale=max(w,h*760/560)*1.16
  sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=92;sc.render.filepath=str(OUT/'proof'/(a['file'].replace('.glb','')+'-'+label+'.jpg'));bpy.ops.render.render(write_still=True)
 # Further proofs manipulate the actually imported nodes in memory.
 def show(n,vis):
  o=bpy.data.objects[n];o.hide_render=not vis
  for item in o.children_recursive:item.hide_render=not vis
 def render_detail(label,target,dir,scale):
  cam.location=target+V(dir).normalized()*s*3;point(cam,target);camdata.ortho_scale=scale
  sc.render.filepath=str(OUT/'proof'/(a['file'].replace('.glb','')+'-'+label+'.jpg'));bpy.ops.render.render(write_still=True)
 if a['file']=='steam-boiler.glb':
  nd=bpy.data.objects['gauge_needle'];orig=nd.matrix_world.translation.copy()
  tip=bpy.data.objects['needle_pointer'];before=tip.matrix_world.translation.copy();nd.rotation_mode='QUATERNION';nd.rotation_quaternion=nd.rotation_quaternion@Quaternion((0,1,0),math.radians(67.5));bpy.context.view_layer.update()
  q['gauge_needle_child_moved_m']=(tip.matrix_world.translation-before).length;q['gauge_needle_rotation_pass']=q['gauge_needle_child_moved_m']>.01
  q['gauge_needle_pivot_invariant']=(nd.matrix_world.translation-orig).length<1e-7
  render_detail('gauge-rotated',bpy.data.objects['pressure_gauge'].matrix_world.translation,(.1,-1,.1),.24)
  for n in ['shell_cladding','front_door','rear_door','burner','steam_plume']:show(n,False)
  render_detail('cutaway',ct,(1.02,-1,.62),s*1.26)
 elif a['file']=='pressure-tx-4-20.glb':
  c=bpy.data.objects['cover'];before=c.matrix_world.translation.copy();c.location.x-=.139;bpy.context.view_layer.update()
  q['cover_translation_m']=(c.matrix_world.translation-before).length;q['cover_closed_x_aligned']=abs(c.matrix_world.translation.x-bpy.data.objects['transmitter_housing'].matrix_world.translation.x)<1e-6
  render_detail('cover-closed',bpy.data.objects['transmitter_housing'].matrix_world.translation+V((0,0,-.07)),(.28,-1,.15),.46)
  c.location.x+=.139
  render_detail('terminal-detail',bpy.data.objects['t_plus'].matrix_world.translation+V((.016,0,.008)),(0,-1,.03),.14)
 elif a['file'] in ('pressure-tx-0-10v.glb','tx-3wire-4-20.glb','tx-4wire-4-20.glb','generic-plc-ai-active.glb'):
  names=list(a['required_nodes']);names=[n for n in names if n in ['v_plus','v_minus','signal_out','supply_1','supply_2','out_plus','out_minus','loop_24v','ai_plus','ai_minus']]
  p=[bpy.data.objects[n].matrix_world.translation for n in names];center=sum(p,V((0,0,0)))/len(p)+V((0,0,.006))
  render_detail('terminal-detail',center,(0,-1,.02),max(.085,(max(v.x for v in p)-min(v.x for v in p))*1.52))
 elif a['file']=='hot-pipe-cable.glb':
  show('cable_ok',False);obj=bpy.data.objects['cable_melted'];obj.location.y+=.130;bpy.context.view_layer.update()
  p=obj.matrix_world.translation+V((0,.09,.025))
  render_detail('melted-detail',p,(.04,-1,.70),.27)
  show('cable_melted',False);show('cable_ok',True)
  render_detail('ok-only',ct,(.18,-1,.75),s*1.12)
 elif a['file'] in ('panel-4-20.glb','generic-plc-ai.glb'):
  pp=[bpy.data.objects[n].matrix_world.translation for n in a['required_nodes']];center=sum(pp,V((0,0,0)))/len(pp)
  render_detail('terminal-detail',center,(0,-1,.02),.105)
 return q
if __name__=='__main__':
 selected=set(sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else set()
 old={x['file']:x for x in json.loads((OUT/'proof-qa.json').read_text())} if selected and (OUT/'proof-qa.json').exists() else {}
 qs=[]
 for a in MAN['assets']:
  if selected and a['file'][:-4] not in selected:
   if a['file'] in old:qs.append(old[a['file']])
   continue
  qs.append(check(a));(OUT/'proof-qa.json').write_text(json.dumps(qs+ [v for k,v in old.items() if k not in {q['file'] for q in qs}],indent=2)+'\n')
 (OUT/'proof-qa.json').write_text(json.dumps(qs,indent=2)+'\n')
