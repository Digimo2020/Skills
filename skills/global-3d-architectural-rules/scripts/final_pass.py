import bpy, bmesh, json, collections
def final_pass(scan, skip=()):
    d=json.load(open(scan)); acc={}
    for na,fa,nb,fb,ar,aa,ab,n,da,db,ma,mb,gb in d['faces']:
        k=(na,fa,nb,fb)
        if k in acc: acc[k][0]+=ar; acc[k][1]=min(acc[k][1],gb)
        else: acc[k]=[ar,gb,n,ma,mb]
    dele=collections.defaultdict(set); mv=collections.defaultdict(dict); why=collections.Counter()
    for (na,fa,nb,fb),(ar,gb,n,ma,mb) in acc.items():
        if (na,fa) in skip or (nb,fb) in skip: continue
        pa=bpy.data.objects[na].data.polygons[fa].area; pb=bpy.data.objects[nb].data.polygons[fb].area
        small,sa=((na,fa),pa) if pa<=pb else ((nb,fb),pb)
        if small[1] in dele[small[0]]: continue
        if ma==mb and ar>=0.5*sa: dele[small[0]].add(small[1]); why['del']+=1
        else: mv[small[0]][small[1]]=0.008 if abs(n[2])<0.7 else 0.012; why['mv']+=1
    for nm in set(list(dele)+list(mv)):
        o=bpy.data.objects[nm]; me=o.data
        bm=bmesh.new(); bm.from_mesh(me); bm.normal_update(); bm.faces.ensure_lookup_table()
        for fi,dd in mv.get(nm,{}).items():
            if fi in dele.get(nm,()): continue
            f=bm.faces[fi]; nn=f.normal.copy()
            for v in f.verts: v.co-=nn*dd
        if dele.get(nm): bmesh.ops.delete(bm,geom=[bm.faces[i] for i in dele[nm]],context='FACES')
        bm.to_mesh(me); bm.free()
    return dict(why)
