# -*- coding: utf-8 -*-
"""东区各地点模块（30/32/34/36/46）共用的小工具（第六轮新增）。本文件只定义函数，不建任何东西。
其他模块开头用 `if "v29_vol" not in globals(): exec(...)` 自行载入，所以局部试建时 VOX_MODS 里不写 29_ 也能用。
函数名一律带 v29_ 前缀。"""
V29_SAT_DX, V29_SAT_DY = 0.193, 0.604
# 卫星影像不是正射：越高的东西在图上越往西南偏。用材料楼 5 层北条量：檐口比墙脚偏西 4 m、偏南 12.5 m（楼高 20.7 m）
# → 屋顶上量到的点 +0.193·h（东）、+0.604·h（北）才是地面位置。地面上的东西（路、场地）没有位移，可直接用。

def v29_in(x, y): return 0 <= int(math.floor(x-X0)) < NX and 0 <= int(math.floor(y-Y0)) < NY
def v29_col(h, k=1.0, m=0): return tuple(min(1.0, c*k) for c in (hexc(h) if isinstance(h, str) else h[:3])) + (m,)

def v29_paint(box, fn):
    """按 fn(x, y) → "#rrggbb" / None 给地面上色；在 ground 阶段写 1 米格，在 ground05 阶段写 0.5 米格。"""
    x0_, x1_, y0_, y1_ = box; s_ = 1.0 if PHASE == "ground" else 0.5; cache = {}
    i0 = max(0, int(math.floor((x0_-X0)/s_))); i1 = min(int(NX/s_), int(math.ceil((x1_-X0)/s_)))
    j0 = max(0, int(math.floor((y0_-Y0)/s_))); j1 = min(int(NY/s_), int(math.ceil((y1_-Y0)/s_)))
    for i_ in range(i0, i1):
        for j_ in range(j0, j1):
            if PHASE == "ground05" and not NEARf[i_, j_]: continue
            h_ = fn(X0+(i_+0.5)*s_, Y0+(j_+0.5)*s_)
            if h_ is None: continue
            if h_ not in cache: cache[h_] = hexc(h_)
            if PHASE == "ground": COL[i_, j_] = cache[h_]
            else: COL05[i_, j_] = cache[h_]

def v29_noise(x, y, n=5):
    """0..n-1 的稳定散点（草坪里少量深浅变化用）。"""
    return ((int(math.floor(x))*73856093) ^ (int(math.floor(y))*19349663)) % n

def v29_rects(rs, x, y):
    for r_ in rs:
        if r_[0] <= x < r_[1] and r_[2] <= y < r_[3]: return r_
    return None

def v29_line_d(line, x, y):
    """点到折线的距离。"""
    d_ = 1e9
    for (x1, y1), (x2, y2) in zip(line[:-1], line[1:]):
        dx_, dy_ = x2-x1, y2-y1; t_ = min(1.0, max(0.0, ((x-x1)*dx_+(y-y1)*dy_)/((dx_*dx_+dy_*dy_) or 1e-9)))
        d_ = min(d_, math.hypot(x-(x1+t_*dx_), y-(y1+t_*dy_)))
    return d_

def v29_vol(D, parts, wall, roof, base=None, q=50, s=0.5):
    """一栋由若干高低不同的体块组成的楼。parts = [(形状, 高度, 标签, 女儿墙颜色或None), …]，后面的覆盖前面的；
    形状 = (x0,x1,y0,y1) 矩形或多边形点列；高度 = 米或 h(x,y)。
    wall(标签, x, y, z, 朝向, 本格高度) → 颜色 / None（镂空）；朝向 = 较低一侧（外墙、体块间的高差墙都有朝向）；roof(标签, x, y) → 颜色。"""
    H = {}; tag = {}; par = {}
    for (shp, h_, tg, pc) in parts:
        poly = shp if isinstance(shp, list) else [(shp[0], shp[2]), (shp[1], shp[2]), (shp[1], shp[3]), (shp[0], shp[3])]
        for c in raster_s(poly, s):
            x, y = X0+(c[0]+0.5)*s, Y0+(c[1]+0.5)*s
            if not v29_in(x, y): continue
            H[c] = int(round((h_(x, y) if callable(h_) else h_)/s)); tag[c] = tg; par[c] = pc
    if not H: return None
    if base is None: base = float(np.percentile([ground_top(X0+(c[0]+0.5)*s, Y0+(c[1]+0.5)*s) for c in H], q))
    kb = int(round(base/s))
    for (i, j), hk in H.items():
        x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s; kg = int(math.floor((ground_top(x, y)-1.0)/s)) - kb
        nb_ = [(sd_, H.get((i+a, j+b), kg)) for sd_, a, b in (("S", 0, -1), ("N", 0, 1), ("W", -1, 0), ("E", 1, 0))]
        c_ = roof(tag[(i, j)], x, y)
        if c_ is not None: D[(i, j, kb+hk-1)] = c_
        if par[(i, j)] is not None and any(n_ <= hk-2 for _, n_ in nb_): D[(i, j, kb+hk)] = par[(i, j)]; D[(i, j, kb+hk+1)] = par[(i, j)]
        lo = min(n_ for _, n_ in nb_)
        for k in range(min(lo, hk-1), hk-1):
            sd_ = next(sn for sn, n_ in nb_ if n_ <= k)
            c_ = wall(tag[(i, j)], x, y, (k+0.5)*s, sd_, hk*s)
            if c_ is not None: D[(i, j, kb+k)] = c_
    return base

def v29_box(D, x0_, x1_, y0_, y1_, z0_, z1_, col, base=None, s=0.5):
    """实心小体块；z 相对 base（缺省取中心点地面）。"""
    if not v29_in((x0_+x1_)/2, (y0_+y1_)/2): return
    if base is None: base = ground_top((x0_+x1_)/2, (y0_+y1_)/2)
    r_ = lambda v, o: int(round((v-o)/s))
    for i in range(r_(x0_, X0), max(r_(x0_, X0)+1, r_(x1_, X0))):
        for j in range(r_(y0_, Y0), max(r_(y0_, Y0)+1, r_(y1_, Y0))):
            for k in range(int(round((base+z0_)/s)), max(int(round((base+z0_)/s))+1, int(round((base+z1_)/s)))): D[(i, j, k)] = col

_v29_leaf = lambda col, i, j, k: v29_col(col, (0.80, 0.92, 1.0, 1.10)[((i*73856093) ^ (j*19349663) ^ (k*83492791)) % 4])
def v29_ball(D, x, y, r, col, h=None, trunk=0.0, s=0.5):
    """球形灌木 / 圆冠小树（trunk = 树干高）。"""
    if not v29_in(x, y): return
    h = h or 2*r; g_ = ground_top(x, y); i0, j0 = int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s)); n_ = int(math.ceil(r/s))
    for k in range(int(round(trunk/s))): D[(i0, j0, int(round(g_/s))+k)] = (0.12, 0.07, 0.035, 0)
    for a in range(-n_, n_+1):
        for b in range(-n_, n_+1):
            for c in range(int(round(h/s))):
                zc = (c+0.5)*s - h/2
                if (a*a+b*b)*s*s/(r*r) + zc*zc/(h*h/4) <= 1.0:
                    k = int(round((g_+trunk)/s)) + c; D[(i0+a, j0+b, k)] = _v29_leaf(col, i0+a, j0+b, k)

def v29_hedge(D, x0_, x1_, y0_, y1_, h, col="#2f6a2a", s=0.5):
    for i in range(int(round((x0_-X0)/s)), int(round((x1_-X0)/s))):
        for j in range(int(round((y0_-Y0)/s)), int(round((y1_-Y0)/s))):
            x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s
            if not v29_in(x, y): continue
            kg = int(round(ground_top(x, y)/s))
            for k in range(kg-1, kg+int(round(h/s))): D[(i, j, k)] = _v29_leaf(col, i, j, k)

def v29_lamp(D, x, y, dx, dy, h=8.0, arm=2.0, s=0.5):
    """单臂路灯：杆 + 朝 (dx,dy) 方向的灯臂。"""
    if not v29_in(x, y): return
    c_ = H3("#c9cdd0"); v29_box(D, x, x+0.5, y, y+0.5, 0, h, c_)
    b_ = ground_top(x, y); n_ = int(arm/s)
    for q_ in range(1, n_+1): v29_box(D, x+dx*q_*s, x+dx*q_*s+0.5, y+dy*q_*s, y+dy*q_*s+0.5, h-0.5, h, c_ if q_ < n_ else H3("#f4f4ee"), base=b_)

V29_CARS = ("#f2f2f0", "#22262c", "#8d9298", "#f2f2f0", "#2d3f52", "#8e2a2a", "#c9cdd0")
def v29_car(D, x, y, ns, n_):
    """停着的小汽车 4.5×2×1.5 m；ns=True 车头朝南北。"""
    a, b = (1.0, 2.25) if ns else (2.25, 1.0); c_ = H3(V29_CARS[n_ % len(V29_CARS)])
    v29_box(D, x-a, x+a, y-b, y+b, 0.0, 1.0, c_)
    a2, b2 = (1.0, 1.25) if ns else (1.25, 1.0); v29_box(D, x-a2, x+a2, y-b2, y+b2, 1.0, 1.5, H3("#1c2a33", 1))
def v29_bikes(D, x0_, y0_, x1_, y1_, gap=1.0, across=None, reds=False):
    """沿一条线成排停放的电动车：每辆 0.5×1.5 m、高 1 m。"""
    L_ = math.hypot(x1_-x0_, y1_-y0_); n_ = int(L_/gap); cs_ = ("#23262b", "#3a3f46", "#8e2a30", "#2d3f52", "#d8dade") if not reds else ("#8e2a30", "#6d2229", "#23262b", "#a53a3c", "#3a3f46")
    ns = abs(y1_-y0_) > abs(x1_-x0_)
    for q_ in range(n_+1):
        x, y = x0_+(x1_-x0_)*q_/max(n_, 1), y0_+(y1_-y0_)*q_/max(n_, 1)
        if (q_*7919) % 11 == 0: continue
        if ns: v29_box(D, x-0.75, x+0.75, y, y+0.5, 0, 1.0, H3(cs_[(q_*31) % 5]))
        else: v29_box(D, x, x+0.5, y-0.75, y+0.75, 0, 1.0, H3(cs_[(q_*31) % 5]))

def v29_clear(rs, pad=1.5):
    """early 阶段：去掉落在这些矩形里的树（卫星识别的树有的压在新楼、广场上）。"""
    trees[:] = [t_ for t_ in trees if not any(r_[0]-pad <= t_[0] < r_[1]+pad and r_[2]-pad <= t_[1] < r_[3]+pad for r_ in rs)]
def v29_tree(x, y, kind, d=3.0):
    if all((t_[0]-x)**2+(t_[1]-y)**2 >= d*d for t_ in trees): trees.append([float(x), float(y), kind])

def v29_ridge(r_, hh, slope, cap, hip=False):
    """东西向屋脊坡顶的高度函数；hip=True 四坡，False 双坡（东西山墙到顶）。"""
    x0_, x1_, y0_, y1_ = r_
    def h_(x, y):
        d_ = min(y-y0_, y1_-y)
        if hip: d_ = min(d_, x-x0_, x1_-x)
        return hh + min(cap, max(0.0, d_-0.25)*slope)
    return h_
def v29_dorm(D, blocks, towers, hh=20.4, nfl=6, bay=3.5, wall_c="#eeedea", tower_up=3.0):
    """东区外廊阳台式宿舍（K 栋、E/F 栋共用；做法见各模块注释里的依据）。
    blocks: dict(r=矩形, roof="gable"/"hip"/"flat", col=屋面色, S=(阳台段 x 起, 止), N=(洞口段起, 止), E=/W=山墙做法, pv=是否南坡光伏)；
    towers: dict(r=矩形, side="S"/"N", grid=窗格宽, col2=是否另有一列小窗)。"""
    fh_ = hh/nfl; GL = v29_col("#1f2b36", 1, 1); REC = v29_col("#39424a"); W = lambda k=1.0: v29_col(wall_c, k); SP = v29_col("#8f959b")
    def small(t_, zf, c_, w_=0.75): return abs(t_-c_) < w_ and 1.1 <= zf < 2.6
    def wall(tg, x, y, z, sd_, H_):
        kind_, B = tg; x0_, x1_, y0_, y1_ = B["r"]
        if z < 0.5: return W(0.8)
        if kind_ == "T":
            cx_ = (x0_+x1_)/2 + B.get("off", 0.0); g_ = B.get("grid", 2.0)/2
            if sd_ == B.get("side", "S"):
                if z > hh+0.5: return GL if B.get("eye", True) and abs(x-cx_) < 1.0 and z < hh+2.0 else W(1.03)       # 塔顶方洞
                if abs(x-cx_) < g_ and z < hh-0.5: return W(1.05) if (z % 1.7) < 0.5 or (g_ > 1.2 and abs(x-cx_) < 0.25) else GL   # 竖向窗串，白色窗格
                if B.get("col2") is not None and small(x, z % fh_, B["col2"]): return GL
            return W(1.03)
        if z > hh: return W() if sd_ in "EW" and B["roof"] == "gable" else (W() if B["roof"] == "flat" else v29_col(B["col"], 0.9))
        if z > hh-0.4: return W(1.03)
        f_ = min(nfl-1, int(z//fh_)); zf = z-f_*fh_
        if sd_ in "SN":
            a_, b_ = B.get(sd_) or (x0_, x1_)
            if a_ <= x < b_:
                n_ = max(1, int(round((b_-a_)/bay))); ph = (x-a_) % ((b_-a_)/n_)
                if ph < 0.5: return W(1.04)
                if zf < 1.1: return W(1.05)
                return (REC if sd_ == "S" else GL) if zf < 2.8 else W()
            lo, hi = (x0_, a_) if x < a_ else (b_, x1_); n_ = max(1, int((hi-lo)//3.4)); st = (hi-lo)/n_
            return GL if small((x-lo) % st, zf, st/2, 0.75) else W()
        k_ = B.get(sd_)
        if k_ == "strip":                                                            # 山墙中间约三分之一是缩进的灰色竖带，每层一窗
            ym = (y0_+y1_)/2; w_ = (y1_-y0_)/6
            if abs(y-ym) < w_: return GL if 1.0 <= zf < 2.7 and abs(y-ym) < w_-0.5 else SP
            return W()
        if k_ == "col":                                                              # 中间一列小窗，窗下灰色
            ym = (y0_+y1_)/2
            return (GL if 1.1 <= zf < 2.6 else SP) if abs(y-ym) < 0.75 else W()
        return W()
    def roof(tg, x, y):
        kind_, B = tg; x0_, x1_, y0_, y1_ = B["r"]
        if kind_ == "T": return v29_col("#6d6f72") if min(x-x0_, x1_-x, y-y0_, y1_-y) > 0.6 else W(1.05)         # 塔顶是四面矮墙围着的敞口
        if B["roof"] == "flat": return v29_col(B["col"])
        ym = (y0_+y1_)/2
        if B.get("pv") and y0_+1.5 <= y < ym-0.6 and x0_+4 <= x < x1_-6: return v29_col("#3a4468") if (x-x0_) % 2.0 < 0.5 or (y-y0_) % 2.0 < 0.5 else v29_col("#252c4a")
        if B.get("slot") and y0_+1.5 <= y < y0_+2.0 and x0_+2 < x < x1_-2: return v29_col(B["col"], 0.45)        # 近檐口一条深色天沟线
        return v29_col(B["col"], 1.0 if v29_noise(x*0.7, y*0.7, 6) else 0.93)
    parts = []
    for B in blocks:
        h_ = hh if B["roof"] == "flat" else v29_ridge(B["r"], hh, B.get("slope", 0.3), B.get("rise", 2.5), B["roof"] == "hip")
        parts.append((B["r"], h_, ("B", B), W(1.05) if B["roof"] == "flat" else None))
    for B in towers: parts.append((B["r"], hh+tower_up, ("T", B), W(1.05)))
    return v29_vol(D, parts, wall, roof, q=30)
