import bpy, bmesh, json, collections
from mathutils import Vector
from mathutils.bvhtree import BVHTree
SITE_PREFIX=('01','04')
def is_transparent(mat):
    m=mat.lower(); return any(k in m for k in ('glass','water','glaz'))
def build_bvh():
    verts=[];polys=[];info=[]
    for o in bpy.data.objects:
        if o.type!='MESH' or o.hide_render: continue
        me=o.data; m=o.matrix_world; R=m.to_3x3().inverted().transposed()
        base=len(verts); verts.extend([m@v.co for v in me.vertices])
        mats=[x.name if x else '' for x in me.materials]
        for p in me.polygons:
            polys.append([base+i for i in p.vertices])
            info.append((o.name,p.index,(R@p.normal).normalized(),mats[p.material_index] if mats else ''))
    return BVHTree.FromPolygons(verts,polys,all_triangles=False,epsilon=0.0),info
_TRI={}
def face_samples(o,fi):
    me=o.data; m=o.matrix_world
    key=o.name
    if key not in _TRI:
        me.calc_loop_triangles(); d=collections.defaultdict(list)
        for t in me.loop_triangles: d[t.polygon_index].append(tuple(t.vertices))
        _TRI[key]=d
    tris=_TRI[key].get(fi,[])
    S=[]
    for t in tris[:40]:
        a,b,c=[m@me.vertices[i].co for i in t]
        S.append((a+b+c)/3)
    if not S:
        p=me.polygons[fi]; vs=[m@me.vertices[i].co for i in p.vertices]; S=[sum(vs,Vector())/len(vs)]
    return S
def blocked(tree,info,pt,n,me_key,reach=0.013):
    t=0.0
    while t<=reach:
        q=pt+n*t
        for (loc,nrm,idx,dist) in tree.find_nearest_range(q,0.0008):
            nm,fi,hn,mat=info[idx]
            if (nm,fi)==me_key: continue
            if hn.dot(n)<-0.5 and not is_transparent(mat): return True
        t+=0.001
    return False
def coll_site(o):
    return any(c.name.startswith(SITE_PREFIX) for c in o.users_collection)
def delete_faces(todel):
    for nm,fis in todel.items():
        o=bpy.data.objects[nm]; bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table()
        fs=[bm.faces[i] for i in sorted(set(fis)) if i<len(bm.faces)]
        bmesh.ops.delete(bm,geom=fs,context='FACES_ONLY')
        bm.to_mesh(o.data); bm.free(); o.data.update()
def pass_hidden(scanjson):
    _TRI.clear()
    D=json.load(open(scanjson)); tree,info=build_bvh()
    flagged={}
    for na,fa,nb,fb,ar,aa,ab,n,da,db,ma,mb in D['faces']:
        flagged[(na,fa)]=n; flagged[(nb,fb)]=n
    todel=collections.defaultdict(list); why=collections.Counter()
    for (nm,fi),n in flagged.items():
        o=bpy.data.objects[nm]; n=Vector(n)
        if fi>=len(o.data.polygons): continue
        S=face_samples(o,fi)
        if n.z<-0.9 and coll_site(o) and max(s.z for s in S)<=0.40:
            todel[nm].append(fi); why['ground_bottom']+=1; continue
        if all(blocked(tree,info,s,n,(nm,fi)) for s in S):
            todel[nm].append(fi); why['hidden']+=1
    delete_faces(todel)
    return dict(why)

def island_extent(bm,f,n):
    seen={f}; stack=[f]; verts=set()
    while stack:
        x=stack.pop()
        for v in x.verts:
            verts.add(v)
            for g in v.link_faces:
                if g not in seen: seen.add(g); stack.append(g)
        if len(seen)>4000: return None,None
    ds=[v.co.dot(n) for v in verts]
    return verts,max(ds)-min(ds)

def pass_shift(scanjson,SEP=0.012,SEPXY=0.004):
    D=json.load(open(scanjson))
    dele=collections.defaultdict(set); move={}   # (obj,fi)->delta along world n
    why=collections.Counter()
    for na,fa,nb,fb,ar,aa,ab,n,da,db,ma,mb in D['faces']:
        if fa in dele.get(na,()) or fb in dele.get(nb,()): continue
        nz=n[2]
        if ar>=0.97*min(aa,ab):
            if ar>=0.97*max(aa,ab) and abs(da-db)<0.001:
                dele[na].add(fa); why['duplicate']+=1; continue
            if nz<=0.7 or ma==mb:
                if aa<=ab: dele[na].add(fa)
                else: dele[nb].add(fb)
                why['covered']+=1; continue
        # shift the smaller face
        if aa<=ab: key,dthis,doth=(na,fa),da,db
        else: key,dthis,doth=(nb,fb),db,da
        sep=SEP if abs(nz)>0.7 else SEPXY
        if nz>0.7 and ma!=mb: delta=(doth+sep)-dthis
        else: delta=(doth-sep)-dthis
        old=move.get(key)
        if old is None or abs(delta)>abs(old[0]): move[key]=(delta,n)
    # moves (skip faces just deleted)
    byobj=collections.defaultdict(list)
    for (nm,fi),(delta,n) in move.items():
        if fi in dele.get(nm,()): continue
        byobj[nm].append((fi,delta,n))
    for nm,L in byobj.items():
        o=bpy.data.objects[nm]; mw=o.matrix_world
        bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table()
        Rinv=mw.to_3x3().inverted()
        moved=set()
        for fi,delta,n in L:
            if fi>=len(bm.faces): continue
            f=bm.faces[fi]; wn=Vector(n); ln=(Rinv@wn)
            sc=ln.length; ln.normalize()
            verts,ext=island_extent(bm,f,ln)
            if verts is not None and ext is not None and ext<0.06:
                vs=verts; why['island_move']+=1
            else:
                vs=set(f.verts); why['face_move']+=1
            for v in vs:
                if v in moved: continue
                v.co+=ln*(delta/ max(sc,1e-9)) if False else (Rinv@(wn*delta))
                moved.add(v)
        bm.to_mesh(o.data); bm.free(); o.data.update()
    delete_faces({k:list(v) for k,v in dele.items()})
    return dict(why)
