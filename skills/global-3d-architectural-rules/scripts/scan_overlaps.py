"""Scene-wide coplanar overlap scan (any orientation).
Flags pairs of same-facing faces whose planes are within TOL (m) and angle < 1 deg,
and whose 2D overlap area > AMIN. Within-object pairs counted too.
usage: scan_all.py faces.json out.json [tol]"""
import json, sys, math, collections
import numpy as np
from shapely.geometry import Polygon
from shapely.strtree import STRtree
TOL = float(sys.argv[3]) if len(sys.argv) > 3 else 0.010
AMIN = 0.0005
TOLXY = float(sys.argv[4]) if len(sys.argv) > 4 else 0.003
F = json.load(open(sys.argv[1]))
NQ = 0.04
buckets = collections.defaultdict(list)
recs = []
for idx, (name, fi, n, pts, mat) in enumerate(F):
    if len(pts) < 3: continue
    n = np.array(n); P = np.array(pts)
    if not np.isfinite(n).all() or np.linalg.norm(n) < 0.5: continue
    kn = tuple(int(round(c / NQ)) for c in n)
    nc = np.array(kn, float); nc /= np.linalg.norm(nc)
    d = float(P.mean(0) @ nc)  # canonical-normal plane offset (robust to tiny tilt far from origin)
    recs.append((name, n, d, P, fi, mat))
    buckets[(kn, int(math.floor(d / TOL)))].append(len(recs) - 1)

def basis(n):
    a = np.array([1.0, 0, 0]) if abs(n[0]) < 0.9 else np.array([0, 1.0, 0])
    u = np.cross(n, a); u /= np.linalg.norm(u); v = np.cross(n, u); return u, v

pairs = collections.defaultdict(float)
FP = []
where = {}
done = set()
for key, ids in buckets.items():
    kn, kd = key
    cand = set(ids)
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for dz in (-1, 0, 1):
                for dd in (-1, 0, 1):
                    k2 = ((kn[0]+dx, kn[1]+dy, kn[2]+dz), kd+dd)
                    if k2 in buckets: cand.update(buckets[k2])
    cand = sorted(cand)
    if len(cand) < 2: continue
    n0 = recs[ids[0]][1]; u, v = basis(n0)
    geoms = []; gid = []
    for i in cand:
        P = recs[i][3]
        try:
            g = Polygon(np.c_[P @ u, P @ v]).buffer(0)
        except Exception: continue
        if g.is_empty or g.area < AMIN: continue
        geoms.append(g); gid.append(i)
    if len(geoms) < 2: continue
    tree = STRtree(geoms)
    own = set(ids)
    for a, ga in enumerate(geoms):
        ia = gid[a]
        if ia not in own: continue
        for b in tree.query(ga):
            ib = gid[b]
            if ib == ia: continue
            if recs[ia][0]==recs[ib][0] and recs[ia][4]==recs[ib][4]: continue
            pk = (min(ia, ib), max(ia, ib))
            if pk in done: continue
            na, nva, da, _, fa, ma = recs[ia]; nb, nvb, db, _, fb, mb = recs[ib]
            if float(nva @ nvb) < math.cos(math.radians(1.0)): continue
            tol = TOL if abs(nva[2]) > 0.7 else TOLXY
            if abs(da - db) > tol + 0.05: continue
            done.add(pk)
            inter = ga.intersection(geoms[b])
            ar = inter.area
            if ar <= AMIN: continue
            Pb = recs[ib][3]; Pa = recs[ia][3]
            ca = Pa.mean(0); cb = Pb.mean(0)
            pts = [inter.representative_point()]
            try:
                geomsI = getattr(inter, 'geoms', [inter])
                for gi in geomsI:
                    if hasattr(gi, 'exterior'): pts += [type(pts[0])(c) for c in list(gi.exterior.coords)[:40]]
            except Exception: pass
            gb = 9.0
            for c2 in pts:
                base = n0 * float(ca @ n0) + u * c2.x + v * c2.y
                off = float((base - ca) @ nva) / max(1e-9, float(n0 @ nva))
                pa3 = base - n0 * off
                offb = float((pa3 - cb) @ nvb)
                gb = min(gb, abs(offb))
            if gb >= tol - 0.0002: continue
            if ar > AMIN:
                FP.append([na, fa, nb, fb, ar, ga.area, geoms[b].area, [round(float(c),4) for c in nva], da, db, ma, mb, round(gb,5)])
                k = (min(na, nb), max(na, nb))
                pairs[k] += ar
                if k not in where:
                    c = ga.intersection(geoms[b]).representative_point()
                    p3 = n0 * da + u * c.x + v * c.y
                    where[k] = [round(float(x), 2) for x in p3] + [round(abs(da - db), 4)] + [[round(float(c),2) for c in n0]]
res = sorted(pairs.items(), key=lambda x: -x[1])
print("pairs", len(res), "area m2 %.2f" % sum(a for _, a in res))
for (a, b), ar in res[:150]:
    print(f"{ar:9.3f}  {a} <> {b}  at {where[(a,b)][:3]} gap {where[(a,b)][3]} n {where[(a,b)][4]}")
json.dump({"pairs":[[a, b, ar, where[(a, b)]] for (a, b), ar in res],"faces":FP}, open(sys.argv[2], "w"))
