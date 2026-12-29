# -*- coding: utf-8 -*-
"""地标细格（由 build_voxel.py 在同一命名空间里 exec）。每条做法后面标了依据；"估" = 素材里量不出、按比例估的。
依据表在 01_秀山校区/参考/地点依据/<地点>/依据.md"""

import mathutils
def fine_mesh(D, s, name):
    """D: {(i,j,k): (r,g,b,mat)}，格子边长 s 米，i/j 相对 X0/Y0，k 为绝对高度/s。"""
    global V, F, C, M
    V, F, C, M = [], [], [], []; add_quads.n = 0
    vs = []; cs = []; ms = []
    for (i, j, k), (r, g, b, m) in D.items():
        jt = 1 + ((i*73856093 ^ j*19349663 ^ k*83492791) % 100 - 50)/1300.0
        for (dx, dy, dz), q, sh in DIRS:
            if (i+dx, j+dy, k+dz) in D: continue
            vs.append([(X0+(i+a)*s, Y0+(j+bq)*s, (k+c)*s) for a, bq, c in q]); cs.append((r*jt, g*jt, b*jt, 1)); ms.append(m)
    if not vs: return None
    add_quads(np.array(vs, np.float32), np.array(cs, np.float32), np.array(ms, np.int8))
    return make("细格_" + name, MATSBY[s])

def raster_s(poly, s):
    px = [p[0] for p in poly]; out = []
    for i in range(int(math.floor((min(px)-X0)/s)), int(math.floor((max(px)-X0)/s))+1):
        x = X0+(i+0.5)*s; cr = []
        for a in range(len(poly)):
            (x1, y1), (x2, y2) = poly[a], poly[(a+1) % len(poly)]
            if (x1 > x) != (x2 > x): cr.append(y1 + (x-x1)*(y2-y1)/(x2-x1))
        cr.sort()
        for a in range(0, len(cr)-1, 2):
            for j in range(int(math.ceil((cr[a]-Y0)/s-0.5)), int(math.floor((cr[a+1]-Y0)/s-0.5))+1): out.append((i, j))
    return out

def ground_top(x, y):
    return float(G[min(max(int(math.floor(x-X0)), 0), NX-1), min(max(int(math.floor(y-Y0)), 0), NY-1)] + 1)

def fine_building(D, polys, s, hfn, wallfn, rooffn, base=None, parapet=None):
    """polys 合并成一栋；hfn(x,y)→相对基座的高度(米)；wallfn(x,y,z相对,外法线近似)→颜色或 None(镂空)；rooffn(x,y)→颜色。"""
    cells = set()
    for p in polys: cells.update(raster_s(p, s))
    if not cells: return None
    if base is None: base = max(ground_top(X0+(i+0.5)*s, Y0+(j+0.5)*s) for i, j in cells)
    kb = int(round(base/s)); H = {c: int(round(hfn(X0+(c[0]+0.5)*s, Y0+(c[1]+0.5)*s)/s)) for c in cells}
    for (i, j), hk in H.items():
        x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s
        kg = int(math.floor((ground_top(x, y)-1.0)/s))
        lo = hk; nrm = [0.0, 0.0]
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nh = H.get((i+dx, j+dy))
            if nh is None: lo = min(lo, kg-kb); nrm[0] += dx; nrm[1] += dy
            elif nh < hk: lo = min(lo, nh)
        col = rooffn(x, y)
        if col is not None: D[(i, j, kb+hk-1)] = col
        if parapet is not None and (nrm[0] or nrm[1]): D[(i, j, kb+hk)] = parapet; D[(i, j, kb+hk+1)] = parapet        # 平屋顶四周约 1 米高的女儿墙
        for k in range(kb+lo, kb+hk-1):
            c = wallfn(x, y, (k-kb+0.5)*s, nrm)
            if c is not None: D[(i, j, k)] = c
    return base

satc = lambda x, y: tuple(SATC[min(max(int(math.floor(x-X0)), 0), NX-1), min(max(int(math.floor(y-Y0)), 0), NY-1)]) + (0,)
H3 = lambda h, m=0: hexc(h) + (m,)

# ====================== 路线走廊内的普通建筑：0.5 米细格 ======================
# 位置/占地 = OSM；楼高、层高、墙色、屋顶形式和颜色 = 建筑对应表，可被 STYLE[编号] 覆盖（见 地点/说明.md）。
# 默认的"点窗"是按层高和 3 米开间画的规则图案，不代表真实开窗；有依据的楼用 STYLE 指定立面类型。
GLASSC = (0.045, 0.10, 0.18, 1)
def _axis(poly, st):
    """屋脊/长轴方向单位向量：STYLE 里 ridge（度，0=东西向，90=南北向）优先，否则取轮廓最长边方向。"""
    if "ridge" in st: a_ = math.radians(st["ridge"]); return (math.cos(a_), math.sin(a_))
    e = max(range(len(poly)), key=lambda k: math.hypot(poly[(k+1) % len(poly)][0]-poly[k][0], poly[(k+1) % len(poly)][1]-poly[k][1]))
    dx, dy = poly[(e+1) % len(poly)][0]-poly[e][0], poly[(e+1) % len(poly)][1]-poly[e][1]; l_ = math.hypot(dx, dy) or 1.0; return (dx/l_, dy/l_)
def _erode(cells, n):
    dist = {}; cur = cells
    for d_ in range(1, n+1):
        cur = {c for c in cur if all(q in cur for q in ((c[0]-1, c[1]), (c[0]+1, c[1]), (c[0], c[1]-1), (c[0], c[1]+1)))}
        if not cur: break
        for c in cur: dist[c] = d_
    return dist
def facade_color(kind, t, z, hh, fh_, wall_, st):
    """一格墙面的颜色。t = 沿墙面方向的坐标(米)，z = 离基座高度(米)。kind: point 点窗 / band 横向带窗 / balcony 凹阳台格 / vert 竖向长窗 / curtain 玻璃幕墙 / blank 实墙。"""
    W = lambda k=1.0: tuple(min(1.0, c*k) for c in wall_) + (0,)
    if z > hh - 0.6: return W(1.06)                                             # 女儿墙/檐口
    if z < 0.6: return W(0.72)                                                  # 勒脚
    zf = z % fh_; bay = st.get("bay", 3.0)
    if kind == "blank": return W(0.9) if zf < 0.3 else W()
    if kind == "band":                                                          # 每层一条通长带形窗，窗下墙；每 bay_p 米一根通高壁柱
        if (t % st.get("pier", 8.0)) < 0.5: return W(1.05)
        if 1.0 <= zf < min(fh_-0.6, 2.8): return GLASSC
        return W(1.08) if zf < 0.3 else W()
    if kind == "balcony":                                                       # 凹阳台：白色楼板带 + 栏板 + 深色凹洞，每开间一道分户墙
        if (t % st.get("bay", 3.6)) < 0.5: return W(1.04)
        if zf < 0.5: return W(1.08)
        if zf < 1.5: return W(0.93)
        return hexc(st.get("recess", "#3b4148")) + (0,)
    if kind == "vert":                                                          # 竖向长窗：每开间一条，从窗台到梁底
        ph = t % bay
        if bay*0.3 <= ph < bay*0.7 and 0.6 <= zf < fh_-0.5: return GLASSC
        return W(0.9) if zf < 0.3 else W()
    if kind == "curtain":
        if (t % bay) < 0.5 or zf < 0.5: return hexc(st.get("mullion", "#c9ccd0")) + (0,)
        return hexc(st.get("glass", "#27466b")) + (1,)
    ph = t % bay                                                                # point
    if 0.9 <= zf < 2.4 and bay*0.25 <= ph < bay*0.75: return GLASSC
    if 0.6 <= zf < 0.9 and bay/6 <= ph < bay*5/6: return W(1.12)                # 窗台线
    if zf < 0.3: return W(0.9)                                                  # 楼板线
    return W()
def side_of(nrm):
    if not (nrm[0] or nrm[1]): return ""
    return ("E" if nrm[0] > 0 else "W") if abs(nrm[0]) >= abs(nrm[1]) else ("N" if nrm[1] > 0 else "S")
NB = {}; s = 0.5
for nbd in NEARB:
    st = nbd.get("st") or {}
    cells_ = set(raster_s(nbd["poly"], s))
    if not cells_: continue
    roofk = st.get("roof", "hip" if nbd["hip"] else "flat"); ax_ = _axis(nbd["poly"], st); pp_ = (-ax_[1], ax_[0]); dist = {}
    if roofk == "hip": dist = _erode(cells_, 8)
    elif roofk == "gable":                                                      # 双坡顶：屋脊沿长轴，两端是人字形山墙；离檐口（垂直屋脊方向）越远越高
        for c in cells_:
            dd = 99
            for sg in (1, -1):
                n_ = 0
                while n_ < 60 and (int(math.floor(c[0]+0.5+sg*pp_[0]*(n_+1))), int(math.floor(c[1]+0.5+sg*pp_[1]*(n_+1)))) in cells_: n_ += 1
                dd = min(dd, n_)
            dist[c] = dd
    slope_ = st.get("slope", 1.0 if roofk == "hip" else 0.5); cap_ = st.get("rise", 3.0 if roofk == "hip" else 4.5)
    hh, fh_, wall_, roofc_ = float(nbd["h"]), max(2.8, nbd["fh"]), nbd["wall"], nbd["roofc"]
    fmap = st.get("facades", {}); fdef = st.get("facade", "point")
    def hfn(x, y, dist=dist, hh=hh, slope_=slope_, cap_=cap_):
        return hh + min(cap_, dist.get((int(math.floor((x-X0)/0.5)), int(math.floor((y-Y0)/0.5))), 0)*0.5*slope_)
    def wfn(x, y, z, nrm, hh=hh, fh_=fh_, wall_=wall_, roofc_=roofc_, st=st, roofk=roofk, ax_=ax_, fmap=fmap, fdef=fdef):
        if z > hh:
            if roofk == "gable" and (nrm[0] or nrm[1]) and abs(nrm[0]*ax_[0]+nrm[1]*ax_[1]) > abs(nrm[0]*ax_[1]-nrm[1]*ax_[0]): return wall_ + (0,)   # 山墙
            return (roofc_ or wall_) + (0,)
        sd_ = side_of(nrm); t = y if abs(nrm[0]) >= abs(nrm[1]) else x
        if abs(ax_[0]) < 0.97 and abs(ax_[1]) < 0.97 and (nrm[0] or nrm[1]):     # 斜放的楼：沿长轴/短轴量开间，立面朝向按楼自身的"前后左右"换算成最接近的东南西北
            t = x*ax_[0]+y*ax_[1] if abs(nrm[0]*ax_[0]+nrm[1]*ax_[1]) < abs(nrm[0]*ax_[1]-nrm[1]*ax_[0]) else -x*ax_[1]+y*ax_[0]
        return facade_color(fmap.get(sd_, fdef), t, z, hh, fh_, wall_, st)
    rf_ = roof_fn(nbd["poly"]); pvd = _erode(cells_, 4) if st.get("pv") else None; pvc = hexc(st["pv"]) if isinstance(st.get("pv"), str) else hexc("#27374f")
    def rfn(x, y, roofc_=roofc_, rf_=rf_, pvd=pvd, pvc=pvc, ax_=ax_, st=st):
        if pvd is not None and pvd.get((int(math.floor((x-X0)/0.5)), int(math.floor((y-Y0)/0.5))), 0) >= 3:      # 屋面光伏：沿长轴成排，排间留检修走道（排距/块长为规则化近似）
            a_ = x*ax_[0]+y*ax_[1]; p_ = -x*ax_[1]+y*ax_[0]
            if (p_ % st.get("pv_row", 4.0)) < st.get("pv_row", 4.0)-1.0 and (a_ % st.get("pv_len", 14.0)) < st.get("pv_len", 14.0)-1.0: return pvc + (0,)
        return rf_(int(math.floor(x-X0)), int(math.floor(y-Y0))) + (0,) if roofc_ is None else roofc_ + (0,)
    fine_building(NB, [nbd["poly"]], s, hfn, wfn, rfn, parapet=None if (roofk != "flat" or st.get("parapet") is False) else tuple(min(1.0, c*1.06) for c in wall_) + (0,))
fine_mesh(NB, s, "走廊建筑")
# ====================== 路线走廊内的树：0.5 米细格；位置 = 卫星影像树冠识别；树冠颜色 = 该处影像颜色与绿色混合 ======================
TR = {}; s = 0.5; rt = random.Random(11); THF = {0: (10.0, 3.0), 1: (8.0, 2.2), 2: (6.0, 1.8)}
for tx, ty, kk in NEART:
    hgt, rad = THF.get(kk, (8.0, 2.2)); hgt += rt.uniform(-1, 1.2); rad *= rt.uniform(0.85, 1.15)
    i0, j0 = int(math.floor((tx-X0)/s)), int(math.floor((ty-Y0)/s)); kg = int(math.floor((ground_top(tx, ty)-1.0)/s))
    sc = satc(tx, ty); base_g = (0.5*sc[0]+0.5*0.05, 0.5*sc[1]+0.5*0.26, 0.5*sc[2]+0.5*0.04)
    kc = kg + int((hgt-rad*0.8)/s); R = rad/s
    for k in range(kg, kc):
        for a, bq in ((0, 0), (1, 0), (0, 1), (1, 1)) if kk == 0 else ((0, 0),): TR[(i0+a, j0+bq, k)] = (0.12, 0.07, 0.035, 0)
    Ri = int(math.ceil(R))
    for a in range(-Ri, Ri+1):
        for bq in range(-Ri, Ri+1):
            for c in range(-int(Ri*0.8), int(Ri*0.8)+1):
                q = (a*a + bq*bq)/(R*R) + (c*c)/((R*0.8)**2)
                if q <= 1.0 and q > 0.45 and rt.random() > 0.10:
                    sh = rt.choice((0.78, 0.9, 1.0, 1.0, 1.12)) * (0.8 + 0.25*(c/(R*0.8)+1)/2)
                    TR.setdefault((i0+a, j0+bq, kc+c), (base_g[0]*sh, base_g[1]*sh, base_g[2]*sh, 0))
fine_mesh(TR, s, "走廊树")
print(f"[方块] 走廊建筑 {len(NEARB)}  走廊树 {len(NEART)}  {time.time()-T0:.0f}s")

print(f"[方块] 走廊建筑 {len(NEARB)}  走廊树 {len(NEART)}  {time.time()-T0:.0f}s")
run_phase("fine")                                                           # 地点模块：地标细格、小品、特殊的楼
print(f"[方块] 细格地标完成  {time.time()-T0:.0f}s")
