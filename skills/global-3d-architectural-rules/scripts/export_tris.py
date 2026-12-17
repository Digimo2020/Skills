import bpy,json
def export_tris(path):
    F=[]
    dg=bpy.context.evaluated_depsgraph_get()
    for o in bpy.data.objects:
        if o.type!='MESH' or o.hide_render: continue
        me=o.data; me.calc_loop_triangles(); m=o.matrix_world
        vs=[m@v.co for v in me.vertices]
        mats=[x.name if x else '' for x in me.materials]
        for t in me.loop_triangles:
            P=[vs[i] for i in t.vertices]
            n=(P[1]-P[0]).cross(P[2]-P[0])
            if n.length<1e-10: continue
            n.normalize()
            F.append([o.name,t.polygon_index,[round(c,7) for c in n],[tuple(round(c,5) for c in p) for p in P],mats[t.material_index] if mats else ''])
    json.dump(F,open(path,'w')); return len(F)
