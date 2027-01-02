"""Karthik on the shop floor: oversized white visitor helmet and safety boots."""
M=open('/home/claude/toon/murugan.py').read()
def part(a,b=None):
    i=M.index('# ---- '+a);return M[i:M.index('# ---- '+b) if b else None]
exec(M[:M.index("for o in list(D):\n")])
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
TH=tree(H);hz=part('safety helmet','tea tumbler');hz=hz[hz.index("HEL=mat"):].replace("(.92,.52,.015)","(.82,.83,.84)").replace("(H,D['hair_cap'],D['hair_side'],D['hair_back'])","(H,D['hair_cap'])");exec(hz)
bm=bmesh.new();o=D['hair_top'];bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if (o.matrix_world@v.co).z>10.92],context='VERTS');bm.to_mesh(o.data);bm.free()
def big(p):
    c=Vector((0,.15,10.86));d=(p-c)*1.10;a=math.radians(5);d=Vector((d.x,d.y*math.cos(a)-d.z*math.sin(a),d.y*math.sin(a)+d.z*math.cos(a)));return c+d+Vector((0,0,-.075))
for n in('helmet','helmet_brim'):remap(D[n],big)
bt=part('steel-toe safety boots','clamp meter').replace("(.30,.155,.055)","(.035,.033,.034)");exec(bt)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/toon/karthik-ppe.blend')
