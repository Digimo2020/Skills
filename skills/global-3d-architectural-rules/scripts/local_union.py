import bpy, bmesh
def _island(bm, seeds):
    seen=set(); st=[bm.faces[i] for i in seeds]
    while st:
        f=st.pop()
        if f.index in seen: continue
        seen.add(f.index)
        for e in f.edges:
            for g in e.link_faces:
                if g.index not in seen: st.append(g)
    return seen
def local_union(name, seeds):
    o=bpy.data.objects[name]
    bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); isl=_island(bm,seeds); bm.free()
    if bpy.context.mode!='OBJECT': bpy.ops.object.mode_set(mode='OBJECT')
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o
    for p in o.data.polygons: p.select=(p.index in isl)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_mode(type='FACE')
    bpy.ops.mesh.separate(type='SELECTED'); bpy.ops.object.mode_set(mode='OBJECT')
    t=[x for x in bpy.context.selected_objects if x!=o][0]
    ec=bpy.data.collections.get('_empty_u') or bpy.data.collections.new('_empty_u')
    m=t.modifiers.new('U','BOOLEAN'); m.operation='UNION'; m.operand_type='COLLECTION'; m.collection=ec; m.solver='EXACT'; m.use_self=True; m.use_hole_tolerant=True
    for x in bpy.context.selected_objects: x.select_set(False)
    t.select_set(True); bpy.context.view_layer.objects.active=t
    bpy.ops.object.modifier_apply(modifier='U')
    bm=bmesh.new(); bm.from_mesh(t.data)
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=0.0001)
    bmesh.ops.dissolve_limit(bm,angle_limit=0.0087,verts=bm.verts,edges=bm.edges,delimit={'MATERIAL'})
    bm.to_mesh(t.data); bm.free()
    o.select_set(True); bpy.context.view_layer.objects.active=o
    bpy.ops.object.join()
    return len(isl)
