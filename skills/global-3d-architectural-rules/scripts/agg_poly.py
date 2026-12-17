import bpy, json, collections
def agg(src, dst):
    d=json.load(open(src)); acc={}
    for na,fa,nb,fb,ar,aa,ab,n,da,db,ma,mb,gb in d['faces']:
        if (na,fa)==(nb,fb): continue
        k=(na,fa,nb,fb)
        if k in acc: acc[k][4]+=ar
        else: acc[k]=[na,fa,nb,fb,ar,0,0,n,da,db,ma,mb]
    out=[]
    for k,r in acc.items():
        r[5]=bpy.data.objects[r[0]].data.polygons[r[1]].area
        r[6]=bpy.data.objects[r[2]].data.polygons[r[3]].area
        out.append(r)
    json.dump({'pairs':d['pairs'],'faces':out},open(dst,'w')); return len(out)
