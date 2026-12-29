# -*- coding: utf-8 -*-
"""地标细格（由 build_voxel.py 在同一命名空间里 exec）。每条做法后面标了依据；"估" = 素材里量不出、按比例估的。
依据表在 01_秀山校区/参考/地点依据/<地点>/依据.md"""

import mathutils
# ---- 斜放的楼/场地：rot(px, py, 角度) 之后，所有细格工具都在"绕 (px,py) 转了该角度"的局部坐标里工作（楼边与格子平行，没有锯齿）；
#      fine_mesh 输出时把物体整体转回去。w2l(点或多边形) 世界→局部，l2w 局部→世界；ground_top/satc/roof 取样会自动换算。用完必须 rot() 复位。----
ROT = None
def rot(px=None, py=0.0, ang=0.0):
    global ROT; ROT = None if px is None or abs(ang) < 1e-6 else (px, py, math.cos(math.radians(ang)), math.sin(math.radians(ang)), math.radians(ang))
def l2w(x, y=None):
    if y is None: return [l2w(*q) for q in x]
    if ROT is None: return (x, y)
    px, py, c, s_, _ = ROT; dx, dy = x-px, y-py; return (px+dx*c-dy*s_, py+dx*s_+dy*c)
def w2l(x, y=None):
    if y is None: return [w2l(*q) for q in x]
    if ROT is None: return (x, y)
    px, py, c, s_, _ = ROT; dx, dy = x-px, y-py; return (px+dx*c+dy*s_, py-dx*s_+dy*c)
def poly_angle(P_):
    """轮廓按边长加权的主方向，折算到 (-45,45] 度。"""
    a_ = b_ = 0.0
    for q in range(len(P_)):
        dx, dy = P_[(q+1) % len(P_)][0]-P_[q][0], P_[(q+1) % len(P_)][1]-P_[q][1]; l_ = math.hypot(dx, dy); t_ = math.atan2(dy, dx)*4; a_ += l_*l_*math.cos(t_); b_ += l_*l_*math.sin(t_)
    return math.degrees(math.atan2(b_, a_)/4)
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
    ob = make("细格_" + name, MATSBY[s])
    if ROT is not None: px, py, c, s_, a_ = ROT; ob.rotation_euler = (0, 0, a_); ob.location = (px-(px*c-py*s_), py-(px*s_+py*c), 0)
    return ob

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
    x, y = l2w(x, y)
    if inb(int(math.floor(x-X0)), int(math.floor(y-Y0))) and NEAR[int(math.floor(x-X0)), int(math.floor(y-Y0))]:                      # 近处：连续坡面 + 模块抬高量
        i2, j2 = int(math.floor((x-X0)*2)), int(math.floor((y-Y0)*2)); return float(SV[i2:i2+2, j2:j2+2].mean()+DZ[i2, j2])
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

satc = lambda x, y: _satc(*l2w(x, y))
_satc = lambda x, y: tuple(SATC[min(max(int(math.floor(x-X0)), 0), NX-1), min(max(int(math.floor(y-Y0)), 0), NY-1)]) + (0,)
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
s = 0.5; NBS = {}
for nbd in NEARB:                                                           # 按楼归组：同一栋、同方向的部件共用一套局部格子
    a_ = poly_angle(nbd["poly"]); a_ = 0.0 if abs(a_) < 2.0 else a_; q_ = next((k_ for k_ in NBS if k_[0] == nbd["id"] and abs(k_[1]-a_) < 2.5), None) if a_ else (0, 0.0)
    if q_ is None: q_ = (nbd["id"], a_)
    NBS.setdefault(q_, []).append(nbd)
for (gid_, ang_), grp_ in NBS.items():
  NB = {}
  if ang_: rot(sum(p[0] for p in grp_[0]["poly"])/len(grp_[0]["poly"]), sum(p[1] for p in grp_[0]["poly"])/len(grp_[0]["poly"]), ang_)
  else: rot()
  for nbd in grp_:
    wpoly_ = nbd["poly"]; nbd = dict(nbd, poly=w2l(nbd["poly"])); st = nbd.get("st") or {}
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
    rf_ = (lambda f_: (lambda x, y: (lambda q: f_(int(math.floor(q[0]-X0)), int(math.floor(q[1]-Y0))))(l2w(x, y))))(roof_fn(wpoly_, nbd["h"])); pvd = _erode(cells_, 4) if st.get("pv") else None; pvc = hexc(st["pv"]) if isinstance(st.get("pv"), str) else hexc("#27374f")
    def rfn(x, y, roofc_=roofc_, rf_=rf_, pvd=pvd, pvc=pvc, ax_=ax_, st=st):
        if pvd is not None and pvd.get((int(math.floor((x-X0)/0.5)), int(math.floor((y-Y0)/0.5))), 0) >= 3:      # 屋面光伏：沿长轴成排，排间留检修走道（排距/块长为规则化近似）
            a_ = x*ax_[0]+y*ax_[1]; p_ = -x*ax_[1]+y*ax_[0]
            if (p_ % st.get("pv_row", 4.0)) < st.get("pv_row", 4.0)-1.0 and (a_ % st.get("pv_len", 14.0)) < st.get("pv_len", 14.0)-1.0: return pvc + (0,)
        return rf_(x, y) + (0,) if roofc_ is None else roofc_ + (0,)
    fine_building(NB, [nbd["poly"]], s, hfn, wfn, rfn, parapet=None if (roofk != "flat" or st.get("parapet") is False) else tuple(min(1.0, c*1.06) for c in wall_) + (0,))
  fine_mesh(NB, s, f"走廊建筑_{gid_}_{int(ang_)}")
rot()
# ====================== 路线走廊内的树：0.5 米细格；位置 = 卫星影像树冠识别；树冠颜色 = 该处影像颜色与绿色混合 ======================
TR = {}; s = 0.5; rt = random.Random(11); THF = {0: (10.0, 3.0), 1: (8.0, 2.2), 2: (6.0, 1.8)}
def tree_leaf(kk, v):                                                        # 各树种叶色（夏季；依据 V05/V07 正常色画面）：3 法桐亮黄绿 4 水杉翠绿 5 香樟深绿带黄
    return {3: (0.16+.05*v, 0.40+.10*v, 0.055), 4: (0.075+.03*v, 0.27+.07*v, 0.07), 5: (0.075+.06*v, 0.28+.09*v, 0.045)}.get(kk, (0.07, 0.27, 0.045))
def put_tree(T_, tx, ty, kk, s=0.5, rt=rt, hgt=None):
    """一棵树写进细格字典。3 法桐：粗干刷白、2.5 米处分叉、宽冠；4 水杉：直干、塔形、层层水平枝；5 大香樟：圆厚团簇冠；0–2 常绿阔叶大中小。"""
    i0, j0 = int(math.floor((tx-X0)/s)), int(math.floor((ty-Y0)/s)); kg = int(math.floor((ground_top(tx, ty)-0.5)/s)); v0 = rt.uniform(-1, 1)
    base = tree_leaf(kk, v0) if kk >= 3 else None
    if base is None: sc = satc(tx, ty); base = (0.4*sc[0]+0.6*0.055, 0.4*sc[1]+0.6*0.27, 0.4*sc[2]+0.6*0.04)
    def leaf(i, j, k, top): 
        sh = rt.choice((0.74, 0.88, 1.0, 1.0, 1.1, 1.2))*(0.72+0.36*top); T_.setdefault((i, j, k), (base[0]*sh, base[1]*sh, base[2]*sh, 0))
    def blob(ci, cj, ck, R, Rz, keep=0.9):
        Ri, Zi = int(math.ceil(R)), int(math.ceil(Rz))
        for a in range(-Ri, Ri+1):
            for b_ in range(-Ri, Ri+1):
                e = (a*a+b_*b_)/(R*R)
                if e > 1.05: continue
                for c in range(-Zi, Zi+1):
                    q = e+(c*c)/(Rz*Rz)
                    if 0.42 < q <= 1.0+rt.uniform(-.12, .08) and rt.random() < keep: leaf(ci+a, cj+b_, ck+c, (c/Rz+1)/2)
    if kk == 4:
        H = (hgt or rt.uniform(15, 19)); n = int(H/s); R = rt.uniform(1.9, 2.5)/s
        for k in range(int(n*.8)): T_[(i0, j0, kg+k)] = (0.17, 0.085, 0.045, 0)
        for k in range(int(2.6/s), n+1):
            f = 1-(k*s-2.6)/(H-2.6); r = max(1.0, R*(f**0.8))*(1.0 if k % 3 else 0.72); ri = int(math.ceil(r))
            for a in range(-ri, ri+1):
                for b_ in range(-ri, ri+1):
                    q = a*a+b_*b_
                    if q <= r*r and (q > (r-1.6)**2 or r < 2) and rt.random() < 0.86: leaf(i0+a, j0+b_, kg+k, 0.35+0.65*k/n)
        return
    if kk == 3:
        H = hgt or rt.uniform(13, 16); fk = int(2.5/s)
        for k in range(0, fk+1):
            for a in (0, 1):
                for b_ in (0, 1): T_[(i0+a, j0+b_, kg+k)] = (0.80, 0.78, 0.72, 0) if k*s < 1.1 else rt.choice(((.46, .40, .28, 0), (.36, .30, .20, 0), (.40, .40, .29, 0)))
        nb_ = rt.choice((3, 4, 4, 5)); a0 = rt.uniform(0, 6.28); tops = []
        for q in range(nb_):
            an = a0+q*6.283/nb_+rt.uniform(-.3, .3); L = rt.uniform(2.4, 4.0)/s; up_ = (H*0.62-2.5)/s
            for t in range(int(up_)+1):
                f = t/up_; T_[(int(round(i0+.5+math.cos(an)*L*f**.8)), int(round(j0+.5+math.sin(an)*L*f**.8)), kg+fk+t)] = rt.choice(((.52, .47, .36, 0), (.44, .39, .28, 0), (.50, .49, .38, 0)))
            tops.append((i0+math.cos(an)*L, j0+math.sin(an)*L))
        for x_, y_ in tops: blob(int(x_), int(y_), kg+int(H*.68/s), rt.uniform(2.3, 3.0)/s, rt.uniform(1.8, 2.4)/s, .80)
        blob(i0, j0, kg+int(H*.82/s), 3.0/s, 2.3/s, .82); return
    if kk == 5:
        H = hgt or rt.uniform(10.5, 13.5)
        for k in range(int(H*.5/s)):
            for a, b_ in ((0, 0), (1, 0), (0, 1), (1, 1)): T_[(i0+a, j0+b_, kg+k)] = (0.80, 0.78, 0.72, 0) if k*s < 1.0 else (0.15, 0.10, 0.06, 0)
        for q in range(4):
            an = q*1.57+rt.uniform(0, 1.2); d_ = rt.uniform(1.3, 2.1)/s; blob(int(i0+math.cos(an)*d_), int(j0+math.sin(an)*d_), kg+int((H*.58+rt.uniform(-.6, .8))/s), rt.uniform(2.3, 2.9)/s, 2.0/s)
        blob(i0, j0, kg+int(H*.78/s), 2.7/s, 2.1/s); return
    H, rad = THF.get(kk, (8.0, 2.2)); H = hgt or H+rt.uniform(-1, 1.2); rad *= rt.uniform(0.85, 1.15); kc = kg+int((H-rad*.8)/s)
    for k in range(kg, kc):
        for a, b_ in ((0, 0), (1, 0), (0, 1), (1, 1)) if kk == 0 else ((0, 0),): T_[(i0+a, j0+b_, k)] = (0.13, 0.08, 0.045, 0)
    blob(i0, j0, kc, rad/s, rad*.8/s); blob(i0+rt.choice((-1, 1)), j0+rt.choice((-1, 1)), kc+int(rad*.5/s), rad*.7/s, rad*.6/s)
for tx, ty, kk in NEART: put_tree(TR, tx, ty, kk)
fine_mesh(TR, s, "走廊树")
print(f"[方块] 走廊建筑 {len(NEARB)}  走廊树 {len(NEART)}  {time.time()-T0:.0f}s")

print(f"[方块] 走廊建筑 {len(NEARB)}  走廊树 {len(NEART)}  {time.time()-T0:.0f}s")
exec(compile(open(os.path.join(HERE, "共用件.py"), encoding="utf-8").read(), "共用件.py", "exec"), globals())
run_phase("fine")                                                           # 地点模块：地标细格、小品、特殊的楼
print(f"[方块] 细格地标完成  {time.time()-T0:.0f}s")
