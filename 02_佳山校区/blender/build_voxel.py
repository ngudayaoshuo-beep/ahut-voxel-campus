"""佳山校区 · 体素建模流程。需自备基础场景和数据，详见 README。"""
import bpy, json, os, csv, math, random, time
import numpy as np
from mathutils import Vector
T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, "..", os.environ.get("VOX_DATA", "建模数据_v2"))
import glob, traceback
J = lambda n: json.load(open(os.path.join(DATA, n), encoding="utf-8"))
sd, trees, dem_meta, manual, gm = J("scene.json"), J("trees.json"), J("dem.json"), J("manual_buildings.json"), J("地面色_1m.json")
SAT = np.load(os.path.join(DATA, "地面色_1m.npy"))                       # [j(南→北), i(西→东), 3] 线性色
X0, X1, Y0, Y1 = gm["X0"], gm["X1"], gm["Y0"], gm["Y1"]; NX, NY = X1-X0, Y1-Y0
FX0, FY0, FNX, FNY = X0, Y0, NX, NY                                         # 全校区范围（局部试建时 X0… 会被改成局部范围）
# ---- 调色板：从卫星影像自身聚类出 28 个颜色（在裁剪之前用全图算，保证局部试建与整体颜色一致）----
def _kmeans(P, k=28, it=14):
    r_ = np.random.RandomState(3); Cn = P[r_.choice(len(P), k, replace=False)].copy()
    for _ in range(it):
        lab = np.argmin(((P[:, None, :] - Cn[None, :, :])**2).sum(-1), 1)
        for q in range(k):
            if np.any(lab == q): Cn[q] = P[lab == q].mean(0)
    return Cn
_g = lambda A: np.clip(A, 0, 1)**(1/2.2)                                           # 在感知空间里聚类
_cf = SAT.transpose(1, 0, 2).copy(); _m = _cf.mean(-1, keepdims=True); _cf = np.clip(_m + (_cf-_m)*1.35, 0, 1)*0.92
PAL = _kmeans(_g(_cf.reshape(-1, 3)[np.random.RandomState(1).choice(NX*NY, 60000, replace=False)]).astype(np.float32)); del _cf
# ---- 局部试建：VOX_BOX="x0,y0,x1,y1"（本地米制坐标）只建这个矩形范围，全部用 0.5 米细格；几秒钟建完，用来快速试看单个地点 ----
BOX = os.environ.get("VOX_BOX"); CROP = (0, 0)
if BOX:
    _b = [int(float(v)) for v in BOX.split(",")]; _b = [max(X0, _b[0]), max(Y0, _b[1]), min(X1, _b[2]), min(Y1, _b[3])]
    CROP = (_b[0]-X0, _b[1]-Y0); SAT = SAT[_b[1]-Y0:_b[3]-Y0, _b[0]-X0:_b[2]-X0]; X0, Y0, X1, Y1 = _b[0], _b[1], _b[2], _b[3]; NX, NY = X1-X0, Y1-Y0
ONLY = os.environ.get("VOX_MODS")                                           # 只运行文件名里含这些字样的地点模块（逗号分隔）
MODS = sorted(glob.glob(os.path.join(HERE, "地点", "*.py")))
PROTECT = ("sd meta STYLE CUSTOM X0 X1 Y0 Y1 NX NY FX0 FY0 FNX FNY G S1 SV DZ Z2 LIFT COL COL05 MAT MAT05 NEAR NEARf WATER SATC SATR RF BOX CROP TH THF TR NEARB NEART VX MATS MATSBY DIRS J DATA HERE T0 PHASE MODS ONLY "
           "math np json os time random bpy raster raster_s inb inb2 hexc H3 make mk add_quads fine_mesh fine_building ground_top flatten rot w2l l2w poly_angle satc roof_fn put_tree facade_color side_of kbox lamp hedge person car bike ebike KS").split()
def run_phase(ph):
    """依次执行 地点/*.py；每个模块里用 if PHASE == "early"/"ground"/"ground05"/"fine": 分段。"""
    global PHASE; PHASE = ph
    for f_ in MODS:
        if ONLY and not any(k_ in os.path.basename(f_) for k_ in ONLY.split(",")): continue
        keep_ = {k_: globals()[k_] for k_ in PROTECT if k_ in globals()}
        try:
            exec(compile(open(f_, encoding="utf-8").read(), f_, "exec"), globals())
            bad_ = [k_ for k_, v_ in keep_.items() if globals().get(k_) is not v_ and not (isinstance(v_, np.ndarray) and isinstance(globals().get(k_), np.ndarray) and globals()[k_].shape == v_.shape)]
            if bad_: print("[注意] 模块改写了公用名，已恢复：", os.path.basename(f_), ph, bad_); globals().update({k_: keep_[k_] for k_ in bad_})
            if globals().get("ROT") is not None: print("[注意] 模块没有复位 rot()：", os.path.basename(f_), ph); globals()["ROT"] = None
        except Exception:
            if BOX: traceback.print_exc(); print("[地点模块出错，局部试建继续]", f_, ph)
            else: raise
STYLE = {}                                                                  # 普通楼的做法修正：OSM 编号(int) 或手描标签(str) → dict，见 地点/说明.md
CUSTOM = set()                                                              # 这些楼不走通用做法，由地点模块在 fine 阶段自己建
meta = {}
for r in csv.DictReader(open(os.path.join(DATA, "建筑对应表.csv"), encoding="utf-8-sig")):
    if r["OSM编号"].strip().isdigit(): meta[int(r["OSM编号"])] = r
_dem = np.clip(np.load(os.path.join(DATA, "dem.npy")), 0, None)
for _ in range(3):
    p = np.pad(_dem, 2, mode="edge"); _dem = sum(p[i:i+_dem.shape[0], j:j+_dem.shape[1]] for i in range(5) for j in range(5))/25
xs = (np.arange(NX)+X0+0.5 - dem_meta["west_m"])/(dem_meta["east_m"]-dem_meta["west_m"])*(_dem.shape[1]-1)
ys = (dem_meta["north_m"] - (np.arange(NY)+Y0+0.5))/(dem_meta["north_m"]-dem_meta["south_m"])*(_dem.shape[0]-1)
c0 = np.clip(xs.astype(int), 0, _dem.shape[1]-2); r0 = np.clip(ys.astype(int), 0, _dem.shape[0]-2); fc = (xs-c0)[:, None]; fr = (ys-r0)[None, :]
E = (_dem[r0][:, c0].T*(1-fc)*(1-fr) + _dem[r0][:, c0+1].T*fc*(1-fr) + _dem[r0+1][:, c0].T*(1-fc)*fr + _dem[r0+1][:, c0+1].T*fc*fr)     # [i, j] 米
G = np.floor(E).astype(int)                                              # 每格地面方块的 z（顶面在 G+1）
COL = SAT.transpose(1, 0, 2).copy()                                      # [i, j, 3]
_m = COL.mean(-1, keepdims=True); COL = np.clip(_m + (COL-_m)*1.35, 0, 1)*0.92   # 卫星影像偏灰，略提饱和度
def quant(A):
    out = np.empty_like(A); flat = A.reshape(-1, 3); o = out.reshape(-1, 3)
    for a0 in range(0, len(flat), 400000):
        gch = _g(flat[a0:a0+400000]); o[a0:a0+400000] = PAL[np.argmin(((gch[:, None, :] - PAL[None, :, :])**2).sum(-1), 1)]**2.2
    return out
COL = quant(COL.astype(np.float32))
SATC = COL.copy()                                                                # 树冠取色用（[i, j, 3]）
_r = np.load(os.path.join(DATA, "影像原色_1m.npy"))[CROP[1]:CROP[1]+NY, CROP[0]:CROP[0]+NX].transpose(1, 0, 2).copy(); _m = _r.mean(-1, keepdims=True)
SATR = quant((np.clip(_m + (_r-_m)*1.35, 0, 1)*0.92).astype(np.float32)); LEAN = 0.8   # 屋顶取色用：未填补的原始影像；影像斜拍，屋顶在影像上比楼脚向南偏 LEAN×楼高
hexc = lambda h: tuple(((int(h[k:k+2], 16)/255)**2.2) for k in (1, 3, 5))
# ---- 地面颜色：类别来自卫星影像（硬质铺装 / 植被 / 冬季枯草），明暗来自影像亮度；每类用一组干净的颜色 ----
# 影像是冬季拍的，草是枯黄的；用户的实拍视频是夏季，草地为绿色，所以枯草类也显示为草绿色（比树荫下的植被浅）。
CLS05 = np.load(os.path.join(DATA, "地表类别_0.5m.npy")).T[CROP[0]*2:CROP[0]*2+NX*2, CROP[1]*2:CROP[1]*2+NY*2]                                # [i2, j2]
P_HARD = np.array([hexc(h_) for h_ in ("#77797c", "#8f8d89", "#a5a29c", "#b9b5ad", "#cbc6bc", "#dad5ca")], np.float32)
P_VEG = np.array([hexc(h_) for h_ in ("#2c5f27", "#37722c", "#438433", "#51953a")], np.float32)
P_LAWN = np.array([hexc(h_) for h_ in ("#4f9238", "#5ca03e", "#6aad45", "#79b94e")], np.float32)
def box(A_, r):
    P_ = np.pad(A_, r, mode="edge").astype(np.float32); c_ = np.cumsum(np.cumsum(P_, 0), 1); c_ = np.pad(c_, ((1, 0), (1, 0))); w_ = 2*r+1
    return (c_[w_:, w_:] - c_[:-w_, w_:] - c_[w_:, :-w_] + c_[:-w_, :-w_])/(w_*w_)
def semantic(A, cls):
    r_ = 5 if A.shape[0] > NX else 2                                              # 先把类别做多数滤波、亮度做平滑：去掉碎斑，色块成片
    cls = np.argmax(np.stack([box((cls == k_).astype(np.float32), r_) for k_ in range(3)], -1), -1)
    L = box(_g(A).mean(-1), r_+2); n1, n2 = L.shape; ii, jj = np.meshgrid(np.arange(n1), np.arange(n2), indexing="ij")
    dz = ((((ii*2654435761) ^ (jj*40503)) >> 3) % 8 == 0).astype(int) - ((((ii*97) ^ (jj*8191)) >> 2) % 8 == 0).astype(int)   # 少量相邻色阶的散点，避免大片死板
    out = np.empty_like(A)
    for k_, pal, lo, hi in ((0, P_HARD, 0.38, 0.86), (1, P_VEG, 0.22, 0.52), (2, P_LAWN, 0.40, 0.80)):
        lv = np.clip(((L-lo)/(hi-lo)*len(pal)).astype(int) + (dz if k_ else 0), 0, len(pal)-1); m_ = cls == k_; out[m_] = pal[lv[m_]]
    return out
COL = semantic(COL, CLS05[::2, ::2][:NX, :NY]); BASE0 = COL.copy()
MAT = np.zeros((NX, NY), np.int8)                                        # 0 普通 1 玻璃 2 水
def raster(poly):
    px = [p[0] for p in poly]; py = [p[1] for p in poly]; out = []
    for i in range(max(0, int(min(px))-X0), min(NX, int(max(px))-X0+1)):
        x = X0+i+0.5; cr = []
        for a in range(len(poly)):
            (x1, y1), (x2, y2) = poly[a], poly[(a+1) % len(poly)]
            if (x1 > x) != (x2 > x): cr.append(y1 + (x-x1)*(y2-y1)/(x2-x1))
        cr.sort()
        for a in range(0, len(cr)-1, 2):
            for j in range(max(0, int(math.ceil(cr[a]-Y0-0.5))), min(NY, int(math.floor(cr[a+1]-Y0-0.5))+1)): out.append((i, j))
    return out
hexc = lambda h: tuple(((int(h[k:k+2], 16)/255)**2.2) for k in (1, 3, 5))
inb = lambda i, j: 0 <= i < NX and 0 <= j < NY
run_phase("early")                                                          # 地点模块：改 sd（建筑/水面/道路/球场轮廓）、trees、STYLE、CUSTOM
# ---- 水面 ----
WATER = np.zeros((NX, NY), bool)
for w in sd["water"]:
    if "poly" in w:
        cells = raster(w["poly"])
        if not cells: continue
        ii = np.array([c[0] for c in cells]); jj = np.array([c[1] for c in cells]); lvl = int(np.percentile(G[ii, jj], 25))       # 水面比岸低半格到一格（依据：缓坡草岸，不是深坑）
        G[ii, jj] = lvl; WATER[ii, jj] = True
WCOL = hexc("#2c5a4c")                                                        # 水色：实拍里湖水是不透明的青绿色（各地点依据表）
COL[WATER] = WCOL; MAT[WATER] = 2
# ---- 湖岸、河岸：缓坡入水（依据：实拍里是缓坡草岸；SRTM 30 米高程分辨不出湖盆，直接用会在岸边形成几米高的直壁）----
WL = np.where(WATER, G, -10**6); DIST = np.where(WATER, 0, 99)
for d_ in range(1, 29):
    best = np.full((NX, NY), -10**6)
    for ax_, sh_ in ((0, 1), (0, -1), (1, 1), (1, -1)): best = np.maximum(best, np.roll(WL, sh_, ax_))
    m_ = (DIST == 99) & (best > -10**6); WL[m_] = best[m_]; DIST[m_] = d_
BANK = (DIST > 0) & (DIST < 99)
G = np.where(BANK, np.minimum(G, WL + (DIST+3)//4), G)                       # 每 4 米升 1 米
# ---- 运动场是平的：把每块场地内的地面高度取成同一个值（中位数）----
for p in sd["pitches"]:
    cs_ = raster(p["poly"])
    if len(cs_) > 30:
        ii = np.array([c[0] for c in cs_]); jj = np.array([c[1] for c in cs_]); G[ii, jj] = int(np.median(G[ii, jj]))
def cells_of(pred):
    return [p for p in sd["pitches"] if pred(p)]
def bbx(p): xs_ = [q[0] for q in p["poly"]]; return min(xs_), max(xs_)
S1 = E.copy() + 0.6                                                          # 连续地面高程（1 米格中心），近处地面用它做平滑坡面；ground_top() 也读它
def flatten(poly, z=None, feather=8):
    """把一块场地整平成同一高度，四周 feather 米内过渡到自然坡面。只能在 ground 阶段调用。返回高度。"""
    cs_ = raster(poly)
    if not cs_: return None
    m_ = np.zeros((NX, NY), np.float32); ii = np.array([c[0] for c in cs_]); jj = np.array([c[1] for c in cs_]); m_[ii, jj] = 1
    z = float(np.median(S1[ii, jj])) if z is None else z; w_ = m_.copy(); cur = m_ > 0
    for d_ in range(1, int(feather)+1):
        nx_ = cur.copy()
        for ax_ in (0, 1):
            for sh_ in (1, -1): nx_ |= np.roll(cur, sh_, ax_)
        w_[nx_ & ~cur] = 0.5+0.5*math.cos(math.pi*d_/(feather+1)); cur = nx_
    S1[:] = S1*(1-w_) + z*w_; return z
for p in sd["pitches"]: flatten(p["poly"], None, 8)
for p in sd.get("v2", {}).get("plazas", []): flatten(p["poly"], None, 10)
S1[BANK] = np.minimum(S1, WL+1+0.15+DIST/4.0)[BANK]; S1[WATER] = (G+1)[WATER]
run_phase("ground")                                                         # 地点模块：按 1 米格改地面颜色 COL / 高度 G（改过颜色的格子在走廊里保持平整）
# ---- 路线两侧 90 米内用 0.5 米方块（地面、建筑、树），其余 1 米 ----
ROUTE = os.path.join(HERE, "..", "路线", "route_frames_%s.json" % os.environ.get("VOX_ROUTE", "v4"))
RF = json.load(open(ROUTE, encoding="utf-8"))["frames"] if os.path.exists(ROUTE) else []
NEAR = np.zeros((NX, NY), bool); RN = 90
_yy, _xx = np.ogrid[-RN:RN+1, -RN:RN+1]; _disk = (_xx*_xx + _yy*_yy <= RN*RN).T
for fr in RF[::10]:
    ci, cj = int(fr[0]-X0), int(fr[1]-Y0)
    if RN < ci < NX-RN-1 and RN < cj < NY-RN-1: NEAR[ci-RN:ci+RN+1, cj-RN:cj+RN+1] |= _disk
if not BOX and os.path.basename(DATA.rstrip("/")) == "建模数据_v2":          # 校园核心区整块用细格，避免走廊边缘的粗地面冒进场地
    _n0 = int(NEAR.sum())
    for x0_, y0_, x1_, y1_ in ((-420, -260, 60, 100), (-280, -400, 60, -110), (60, -300, 340, 60)): NEAR[int(x0_-X0):int(x1_-X0), int(y0_-Y0):int(y1_-Y0)] = True
    print("[方块] 细格范围 %.1f → %.1f 公顷" % (_n0/1e4, NEAR.sum()/1e4))
if BOX: NEAR[:] = True
OVR = np.any(np.abs(COL - BASE0) > 1e-6, -1)                                 # 被专门上色的格子（水面、跑道、草皮条纹、内庭铺装）
FLAT = WATER | OVR
for p in sd["pitches"]:
    for c in raster(p["poly"]): FLAT[c] = True
# ---- 车行道：OSM 道路中线 + 按道路等级取的宽度（宽度是等级默认值，非实测），沥青深灰（实拍里校内车行道为深色沥青）----
ROADW = {"residential": 7, "tertiary": 10, "primary": 18, "living_street": 5, "service": 5, "unclassified": 7, "motorway": 22}
ASPH = np.array(hexc("#4d5054"), np.float32)
def paint_roads(A, s_):
    n1, n2 = A.shape[0], A.shape[1]
    for r in sd["roads"]:
        w = r.get("w") or ROADW.get(r["kind"])
        if not w or r.get("area") or r.get("skip"): continue
        rc_ = np.array(hexc(r["col"]), np.float32) if r.get("col") else ASPH
        L_ = r["line"]
        for (x1, y1), (x2, y2) in zip(L_[:-1], L_[1:]):
            i0 = max(0, int((min(x1, x2)-w-X0)/s_)); i1 = min(n1, int((max(x1, x2)+w-X0)/s_)+1); j0 = max(0, int((min(y1, y2)-w-Y0)/s_)); j1 = min(n2, int((max(y1, y2)+w-Y0)/s_)+1)
            if i0 >= i1 or j0 >= j1: continue
            gx = (np.arange(i0, i1)+0.5)*s_+X0; gy = (np.arange(j0, j1)+0.5)*s_+Y0; dx_, dy_ = x2-x1, y2-y1; ll = dx_*dx_+dy_*dy_ or 1e-9
            t = np.clip(((gx[:, None]-x1)*dx_ + (gy[None, :]-y1)*dy_)/ll, 0, 1)
            dd = np.hypot(gx[:, None]-(x1+t*dx_), gy[None, :]-(y1+t*dy_))
            A[i0:i1, j0:j1][dd <= w/2] = rc_
paint_roads(COL, 1.0)
COL[WATER] = WCOL
# ---- 地形网格（向量化）：顶面 + 高差处的侧面 ----
V = []; F = []; C = []; M = []
def add_quads(vs, col, mat):
    n = sum(len(v) for v in V) if False else add_quads.n
    V.append(vs.reshape(-1, 3)); k = len(vs); F.append((np.arange(k*4).reshape(k, 4) + add_quads.n)); add_quads.n += k*4; C.append(col); M.append(mat)
add_quads.n = 0
I, Jx = np.meshgrid(np.arange(NX), np.arange(NY), indexing="ij"); x = (I+X0).ravel().astype(np.float32); y = (Jx+Y0).ravel().astype(np.float32); z = (G+1).ravel().astype(np.float32)
jit = (1 + (((I*73856093) ^ (Jx*19349663)) % 100 - 50)/1700.0).ravel()[:, None]
top = np.stack([np.stack([x, y, z], 1), np.stack([x+1, y, z], 1), np.stack([x+1, y+1, z], 1), np.stack([x, y+1, z], 1)], 1)
_far = ~NEAR.ravel()
add_quads(top[_far], np.concatenate([COL.reshape(-1, 3)*jit, np.ones((NX*NY, 1))], 1)[_far], MAT.ravel()[_far])
DIRT = np.array([0.20, 0.14, 0.08])
for (di, dj, shade) in ((1, 0, .8), (-1, 0, .8), (0, 1, .9), (0, -1, .9)):
    nb = np.full((NX, NY), 10**6); 
    a = slice(max(0, -di), NX-max(0, di)); b = slice(max(0, -dj), NY-max(0, dj)); a2 = slice(max(0, di), NX-max(0, -di)); b2 = slice(max(0, dj), NY-max(0, -dj))
    nb[a, b] = G[a2, b2]; d = G - nb
    nbn = np.ones((NX, NY), bool); nbn[a, b] = NEAR[a2, b2]; d = np.where(NEAR | nbn, 0, d)      # 走廊内及交界处的侧面由细格那一遍生成
    for lev in range(1, 14):
        ii, jj = np.nonzero(d >= lev)
        if not len(ii): break
        zt = (G[ii, jj] + 2 - lev).astype(np.float32); xa = (ii+X0).astype(np.float32); ya = (jj+Y0).astype(np.float32); zb = zt - 1
        if di == 1:    q = [(xa+1, ya, zb), (xa+1, ya+1, zb), (xa+1, ya+1, zt), (xa+1, ya, zt)]
        elif di == -1: q = [(xa, ya+1, zb), (xa, ya, zb), (xa, ya, zt), (xa, ya+1, zt)]
        elif dj == 1:  q = [(xa+1, ya+1, zb), (xa, ya+1, zb), (xa, ya+1, zt), (xa+1, ya+1, zt)]
        else:          q = [(xa, ya, zb), (xa+1, ya, zb), (xa+1, ya, zt), (xa, ya, zt)]
        vs = np.stack([np.stack(t, 1) for t in q], 1)
        cc = np.where((lev == 1)[..., None] if False else np.full((len(ii), 1), lev == 1), COL[ii, jj]*shade, DIRT[None, :]*shade)   # 最上一格侧面沿用顶面颜色，往下是土色
        add_quads(vs, np.concatenate([cc, np.ones((len(ii), 1))], 1), np.full(len(ii), 3, np.int8))
def make(name, mats):
    me = bpy.data.meshes.new(name); vv = np.concatenate(V); ff = np.concatenate(F)
    me.vertices.add(len(vv)); me.vertices.foreach_set("co", vv.ravel()); me.loops.add(ff.size); me.loops.foreach_set("vertex_index", ff.ravel().astype(np.int32))
    me.polygons.add(len(ff)); me.polygons.foreach_set("loop_start", np.arange(0, ff.size, 4, dtype=np.int32)); me.polygons.foreach_set("loop_total", np.full(len(ff), 4, np.int32))
    me.update(); me.validate()
    ca = me.color_attributes.new("颜色", "FLOAT_COLOR", "FACE"); ca.data.foreach_set("color", np.concatenate(C).astype(np.float32).ravel())
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set("material_index", np.concatenate(M).astype(np.int32))
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); print(f"[方块] {name}: {len(ff)} 面  {time.time()-T0:.0f}s"); return ob
def mk(name, rough, size, line=0.22, metal=0.0, emit=0.0):
    """方块材质：面颜色来自"颜色"属性；按世界坐标在每个方块的边缘画一圈细暗线（远处自动淡出，避免闪烁）。"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt_ = m.node_tree; N = nt_.nodes; L = nt_.links; bs = N["Principled BSDF"]
    a = N.new("ShaderNodeAttribute"); a.attribute_name = "颜色"; geo_ = N.new("ShaderNodeTexCoord")      # 物体坐标：斜放的楼整体旋转后，方块边线跟着楼转
    def vm(op, *ins):
        n = N.new("ShaderNodeVectorMath"); n.operation = op
        for k, v in enumerate(ins):
            if isinstance(v, (tuple, float, int)): n.inputs[k].default_value = v if isinstance(v, tuple) else (v, v, v)
            else: L.new(v, n.inputs[k])
        return n.outputs[0]
    def ma(op, x, y):
        n = N.new("ShaderNodeMath"); n.operation = op
        for k, v in enumerate((x, y)):
            if isinstance(v, (float, int)): n.inputs[k].default_value = v
            else: L.new(v, n.inputs[k])
        return n.outputs[0]
    f = vm("FRACTION", vm("MULTIPLY", geo_.outputs["Object"], (1/size, 1/size, 1/size)))
    b_ = vm("SUBTRACT", vm("ABSOLUTE", vm("SUBTRACT", f, (0.5, 0.5, 0.5))), vm("ABSOLUTE", geo_.outputs["Normal"]))
    sp = N.new("ShaderNodeSeparateXYZ"); L.new(b_, sp.inputs[0]); mx = ma("MAXIMUM", ma("MAXIMUM", sp.outputs[0], sp.outputs[1]), sp.outputs[2])
    mr = N.new("ShaderNodeMapRange"); L.new(mx, mr.inputs[0]); mr.inputs[1].default_value = 0.455; mr.inputs[2].default_value = 0.475
    cam_ = N.new("ShaderNodeCameraData"); fd = N.new("ShaderNodeMapRange"); L.new(cam_.outputs["View Z Depth"], fd.inputs[0])
    fd.inputs[1].default_value = 90*size; fd.inputs[2].default_value = 320*size; fd.inputs[3].default_value = 1; fd.inputs[4].default_value = 0
    k_ = ma("SUBTRACT", 1.0, ma("MULTIPLY", ma("MULTIPLY", mr.outputs[0], fd.outputs[0]), line))
    col = vm("SCALE", a.outputs["Color"]); N[col.node.name].inputs[3].default_value = 1.0; L.new(k_, col.node.inputs[3])
    L.new(col, bs.inputs["Base Color"]); bs.inputs["Roughness"].default_value = rough; bs.inputs["Metallic"].default_value = metal
    if emit: L.new(col, bs.inputs["Emission Color"]); bs.inputs["Emission Strength"].default_value = emit     # 台阶侧面补光：背阳的小侧面夹在缝里会渲染成黑线
    return m
MATSBY = {sz: [mk(f"方块_{sz}", 0.88, sz), mk(f"方块玻璃_{sz}", 0.06, sz, 0.35, 0.35), mk(f"方块水_{sz}", 0.04, sz, 0.04), mk(f"方块台阶_{sz}", 0.9, sz, 0.0, 0.0, 0.6)] for sz in (1.0, 0.5, 0.2)}
MATS = MATSBY[1.0]
make("方块_地形_远", MATS).visible_shadow = False                     # 地面自身不投影（半米台阶的影子会变成一圈圈黑线）；楼和树照常投影到地面
# ---- 走廊内的 0.5 米地形：颜色取卫星影像 0.5 米平均色，高度按半米取整 ----
SAT05 = np.load(os.path.join(DATA, "地面色_0.5m.npy")).astype(np.float32).transpose(1, 0, 2)       # [i2, j2, 3]
SAT05 = np.load(os.path.join(DATA, "地面色_0.5m.npy")).astype(np.float32).transpose(1, 0, 2)[CROP[0]*2:CROP[0]*2+NX*2, CROP[1]*2:CROP[1]*2+NY*2]       # [i2, j2, 3]
_m = SAT05.mean(-1, keepdims=True); SAT05 = semantic(np.clip(_m + (SAT05-_m)*1.35, 0, 1)*0.92, CLS05[:NX*2, :NY*2])
paint_roads(SAT05, 0.5)
up = lambda A: np.repeat(np.repeat(A, 2, 0), 2, 1)
NEARf = up(NEAR); FLATf = up(FLAT); OVRf = up(OVR)
xs2 = (np.arange(NX*2)*0.5+X0+0.25 - dem_meta["west_m"])/(dem_meta["east_m"]-dem_meta["west_m"])*(_dem.shape[1]-1)
ys2 = (dem_meta["north_m"] - (np.arange(NY*2)*0.5+Y0+0.25))/(dem_meta["north_m"]-dem_meta["south_m"])*(_dem.shape[0]-1)
c0 = np.clip(xs2.astype(int), 0, _dem.shape[1]-2); r0 = np.clip(ys2.astype(int), 0, _dem.shape[0]-2); fc = (xs2-c0)[:, None]; fr = (ys2-r0)[None, :]
E05 = (_dem[r0][:, c0].T*(1-fc)*(1-fr) + _dem[r0][:, c0+1].T*fc*(1-fr) + _dem[r0+1][:, c0].T*(1-fc)*fr + _dem[r0+1][:, c0+1].T*fc*fr)
Z2 = up((G+1)*2)                                                            # 顶面高度（半米单位）；走廊外沿用 1 米格的高度
Z2 = np.where(NEARf & ~FLATf, np.floor(E05*2).astype(int) + 1, Z2)
Z2 = np.where(up(BANK) & ~FLATf, np.minimum(Z2, up((WL+1)*2 + (DIST+1)//2)), Z2)   # 岸坡：每 2 米升半米
COL05 = np.where(OVRf[..., None], up(COL), SAT05); MAT05 = up(MAT)
_p = np.pad(S1, 1, mode="edge"); _a = np.arange(NX*2+1)/2-0.5+1; _b = np.arange(NY*2+1)/2-0.5+1                    # 0.5 米格的角点高度（双线性）
_i = np.clip(_a.astype(int), 0, NX); _j = np.clip(_b.astype(int), 0, NY); _u = (_a-_i)[:, None]; _v = (_b-_j)[None, :]
SV = (_p[_i][:, _j]*(1-_u)*(1-_v)+_p[_i+1][:, _j]*_u*(1-_v)+_p[_i][:, _j+1]*(1-_u)*_v+_p[_i+1][:, _j+1]*_u*_v)
Z2 = np.zeros((NX*2, NY*2), int)                                            # 第二版：Z2 只表示相对连续坡面的抬高/降低（半米单位），模块里用 Z2[i2, j2] = 1 / += 1
LIFT = np.zeros((NX*2, NY*2), np.float32)                                  # 更细的抬高（米），路缘石、花池边等用：LIFT[i2, j2] = 0.15
inb2 = lambda i, j: 0 <= i < NX*2 and 0 <= j < NY*2
run_phase("ground05")                                                       # 地点模块：按 0.5 米格改走廊内地面颜色 COL05 / 高度 Z2（半米单位）/ 材质 MAT05
V, F, C, M = [], [], [], []; add_quads.n = 0
DZ = Z2*0.5 + LIFT; ii, jj = np.nonzero(NEARf); xa = (ii*0.5+X0).astype(np.float32); ya = (jj*0.5+Y0).astype(np.float32); dz_ = DZ[ii, jj]
jt = (1 + (((ii*73856093) ^ (jj*19349663)) % 100 - 50)/1500.0)[:, None]; h_ = np.float32(0.5)
P4 = lambda a_, b_, d_: (SV[ii+a_, jj+b_] + d_).astype(np.float32)
top = np.stack([np.stack([xa, ya, P4(0, 0, dz_)], 1), np.stack([xa+h_, ya, P4(1, 0, dz_)], 1), np.stack([xa+h_, ya+h_, P4(1, 1, dz_)], 1), np.stack([xa, ya+h_, P4(0, 1, dz_)], 1)], 1)
add_quads(top, np.concatenate([COL05[ii, jj]*jt, np.ones((len(ii), 1))], 1), MAT05[ii, jj])
N2X, N2Y = NX*2, NY*2; FARZ = up((G+1).astype(np.float32))
for (di, dj) in ((1, 0), (-1, 0), (0, 1), (0, -1)):                         # 侧面：只在抬高量不同处，或与远处 1 米方块地面交界处
    a = slice(max(0, -di), N2X-max(0, di)); b = slice(max(0, -dj), N2Y-max(0, dj)); a2 = slice(max(0, di), N2X-max(0, -di)); b2 = slice(max(0, dj), N2Y-max(0, -dj))
    nd = np.full((N2X, N2Y), 1e6, np.float32); nn_ = np.zeros((N2X, N2Y), bool); nf = np.full((N2X, N2Y), 1e6, np.float32); nd[a, b] = DZ[a2, b2]; nn_[a, b] = NEARf[a2, b2]; nf[a, b] = FARZ[a2, b2]
    e0, e1 = {(1, 0): ((1, 0), (1, 1)), (-1, 0): ((0, 1), (0, 0)), (0, 1): ((1, 1), (0, 1)), (0, -1): ((0, 0), (1, 0))}[(di, dj)]
    for far_ in (False, True):
        ii, jj = np.nonzero(NEARf & ((nn_ & (DZ > nd+1e-3)) if not far_ else (~nn_ & (nf < 1e5))))
        if not len(ii): continue
        xa = (ii*0.5+X0).astype(np.float32); ya = (jj*0.5+Y0).astype(np.float32); d1 = DZ[ii, jj]
        za_, zb_ = P4(*e0, d1), P4(*e1, d1)
        lo0, lo1 = (P4(*e0, nd[ii, jj]), P4(*e1, nd[ii, jj])) if not far_ else (np.minimum(za_, nf[ii, jj])-1, np.minimum(zb_, nf[ii, jj])-1)
        c3 = lambda e_, z_: np.stack([xa+e_[0]*h_, ya+e_[1]*h_, z_.astype(np.float32)], 1)
        add_quads(np.stack([c3(e0, lo0), c3(e1, lo1), c3(e1, zb_), c3(e0, za_)], 1), np.concatenate([COL05[ii, jj]*0.92, np.ones((len(ii), 1))], 1), np.full(len(ii), 3, np.int8))
make("方块_地形_近", MATSBY[0.5]).visible_shadow = False
del SAT05, E05, COL05, top
# ---- 建筑与树：体素字典，再剔除被遮挡的面 ----
VX = {}
rnd = random.Random(7); nb = 0; NEARB = []; NEART = []
HFIX = {}     # 按实拍数层数修正（依据表）：艺设楼 6 层、大活约 3 层、九食堂约 2 个大层；层高沿用对应表
SKIP = (); NOT_IN_SAT = (); FINE = ()
SKIP = (); NOT_IN_SAT = (); FINE = ()
def roof_fn(poly, h=0.0):
    """平屋顶颜色：取该楼占地范围内卫星影像的中位色，再按影像明暗分成 3 档（暗处多为设备、天井阴影）。"""
    cs_ = raster(poly); cx_, cy_ = sum(q[0] for q in poly)/len(poly), sum(q[1] for q in poly)/len(poly)
    dj_, di_ = (int(round(0.09*h)), int(round(0.16*h))) if (-595 < cx_ < 615 and -555 < cy_ < 455) else (int(round(LEAN*h)), 0)      # 校区内取 Google 近正射（屋顶偏东 0.16h、南 0.09h）；外围仍是 Esri 斜拍
    if not cs_: return lambda i, j: (0.5, 0.5, 0.5)
    A_ = np.array([SATR[min(max(c[0]+di_, 0), NX-1), min(max(c[1]-dj_, 0), NY-1)] for c in cs_]); med = np.median(A_, 0); lm = float(med.mean()) or 1e-3; med = med*0.35 + lm*0.65   # 混凝土屋面：降低影像带来的偏色
    def f(i, j):
        r_ = float(SATR[min(max(i+di_, 0), NX-1), min(max(j-dj_, 0), NY-1)].mean())/lm
        k_ = 0.78 if r_ < 0.72 else (1.08 if r_ > 1.22 else 1.0); return (float(med[0])*k_, float(med[1])*k_, float(med[2])*k_)
    return f
def put_building(poly, h, wall, roofc, name, floor_h=3, gate=False, hip=False, st=None, bid=None):
    cells = raster(poly)
    if not cells: return 0
    if any(NEAR[c] for c in cells):                           # 在路线走廊内：改用 0.5 米细格（voxel_landmarks.py 里统一建）
        NEARB.append(dict(poly=poly, h=h, wall=wall, roofc=roofc, name=name, fh=float(floor_h), hip=hip, st=st or {}, id=bid)); return 1
    S = set(cells); base = max(int(G[c]) for c in cells) + 1; rf_ = roof_fn(poly, h); h = max(2, int(round(h)))
    if hip:                                                   # 坡屋顶：从檐口每向内 2 格抬高 1 格，最多 3 格（风格化的坡度）
        cur = S; lvl = {}
        for d_ in range(1, 7):
            cur = {c for c in cur if all(n in cur for n in ((c[0]-1, c[1]), (c[0]+1, c[1]), (c[0], c[1]-1), (c[0], c[1]+1)))}
            for c in cur: lvl[c] = min(3, d_//2)
        for c, l_ in lvl.items():
            for q in range(1, l_+1): VX[(c[0], c[1], base+h-1+q)] = roofc + (0,)
    for (i, j) in cells:
        edge = not all(n in S for n in ((i-1, j), (i+1, j), (i, j-1), (i, j+1)))
        VX[(i, j, base+h-1)] = (rf_(i, j) if roofc is None else roofc) + (0,)
        if edge:
            for k in range(int(G[i, j])+1, base+h-1):
                if gate:
                    pillar = ((i+j) % 4 == 0) or k >= base+h-2          # 灰石材方柱 + 蓝灰玻璃幕墙（依据：东南门依据表）
                    VX[(i, j, k)] = (0.55, 0.55, 0.53, 0) if pillar else (0.16, 0.26, 0.36, 1)
                else:
                    win = (k-base) % max(3, int(round(floor_h))) == 1 and k > base and k < base+h-2 and ((i+j) % 3 > 0 or (st or {}).get("facade") == "band")
                    VX[(i, j, k)] = (0.09, 0.15, 0.23, 1) if win else wall + (0,)
    return 1
for b in sd["buildings"]:
    m = meta.get(b["id"]); st = dict(STYLE.get(b["id"], {})); st.update(STYLE.get((b["id"], b.get("part")), {}))      # STYLE[id]=整栋，STYLE[(id, 部件序号)]=单个部件
    if b["id"] in CUSTOM or (b["id"], b.get("part")) in CUSTOM or (b.get("name") or "") in CUSTOM: continue
    if not m and "h" not in st: continue
    if m is None: m = {"OSM名称": b.get("name") or "", "总高m": st["h"], "墙色": "", "屋顶色": "", "你的地图标注": "", "层高m": "3.2", "屋顶": ""}
    if any(s in m["OSM名称"] for s in SKIP): continue
    try: h = float(m["总高m"])
    except Exception: continue
    h = st.get("h", b.get("h", HFIX.get(m["OSM名称"], h)))
    gate = False
    wall = hexc(m["墙色"]) if m["墙色"].startswith("#") else hexc("#e8e4da")
    if st.get("wall"): wall = hexc(st["wall"])
    roofc = hexc(m["屋顶色"]) if (m["你的地图标注"] in NOT_IN_SAT and m["屋顶色"].startswith("#")) else None
    if gate: roofc = (0.10, 0.25, 0.55)                                   # 蓝色弧顶玻璃雨棚（V03）
    try: fh = max(3, int(round(float(m["层高m"])))); FHREAL = float(m["层高m"])
    except Exception: fh = 3; FHREAL = 3.2
    if gate or any(k_ in m["OSM名称"] for k_ in FINE): continue                 # 这些地标用更小的格子单独做
    hip = "坡" in m["屋顶"] and m["屋顶色"].startswith("#")
    if hip: roofc = hexc(m["屋顶色"])
    if st.get("roof"): hip = st["roof"] in ("hip", "gable")
    if st.get("roofcol"): roofc = hexc(st["roofcol"])
    nb += put_building(b["poly"], h, wall, roofc, m["OSM名称"], st.get("fh", FHREAL if st else fh), False, hip, st, b["id"])
for mb in manual:
    if mb["label"] == "体育馆" or mb["label"] in CUSTOM: continue
    st = STYLE.get(mb["label"], {})
    wall = hexc(st.get("wall") or mb.get("wall") or "#d9d6cf")
    roofc = None if mb.get("roof") == "sat" else hexc(mb.get("rc") or "#cccccc")
    nb += put_building(mb["poly"], st.get("h", mb["h"]), wall, roofc, mb["label"], 4, False, False, st, mb["label"])
TH = {0: (10, 3), 1: (8, 2), 2: (6, 2), 3: (15, 4), 4: (17, 2), 5: (12, 4)}; nt = 0      # 3 法桐 4 水杉 5 大香樟
for tx, ty, kk in trees:
    i, j = int(math.floor(tx-X0)), int(math.floor(ty-Y0))
    if not (3 < i < NX-4 and 3 < j < NY-4) or WATER[i, j]: continue
    hgt, rad = TH.get(kk, (8, 2)); g = int(G[i, j])
    if any((i, j, g+q) in VX for q in (2, 3, 4)): continue
    if NEAR[i, j]: NEART.append((tx, ty, kk)); continue
    nt += 1; hgt += rnd.choice((-1, 0, 0, 1))
    for k in range(g+1, g+(4 if kk == 4 else hgt-rad)): VX[(i, j, k)] = (0.13, 0.075, 0.035, 0)
    if kk == 4:                                                              # 远处水杉：塔形
        for k in range(3, hgt+1):
            r_ = max(0.4, 2.3*(1-(k-3)/(hgt-2.5)))
            for a in range(-2, 3):
                for bq in range(-2, 3):
                    if a*a+bq*bq <= r_*r_+0.3: VX[(i+a, j+bq, g+k)] = (0.06, 0.25+rnd.uniform(-.04, .04), 0.06, 0)
        continue
    cz = g+hgt-rad; s = rnd.uniform(0.8, 1.12)
    for a in range(-rad, rad+1):
        for bq in range(-rad, rad+1):
            for c in range(-rad+1, rad+1):
                if a*a + bq*bq + c*c*1.3 <= rad*rad + 0.6 and rnd.random() > 0.07:
                    VX.setdefault((i+a, j+bq, cz+c), (0.06*s, (0.27 + rnd.uniform(-.03, .03))*s, 0.045*s, 0))
print(f"[方块] 建筑 {nb}  树 {nt}  体素 {len(VX)}  {time.time()-T0:.0f}s")
V, F, C, M = [], [], [], []; add_quads.n = 0
DIRS = [((1, 0, 0), [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], .80), ((-1, 0, 0), [(0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1)], .80),
        ((0, 1, 0), [(1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)], .90), ((0, -1, 0), [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)], .90),
        ((0, 0, 1), [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)], 1.0), ((0, 0, -1), [(0, 1, 0), (1, 1, 0), (1, 0, 0), (0, 0, 0)], .6)]
vs = []; cs = []; ms = []
for (i, j, k), (r, g, b, m) in VX.items():
    jt = 1 + ((i*73856093 ^ j*19349663 ^ k*83492791) % 100 - 50)/900.0
    for (dx, dy, dz), q, _ in DIRS:
        if (i+dx, j+dy, k+dz) in VX or (dz == -1 and k-1 <= G[min(max(i, 0), NX-1), min(max(j, 0), NY-1)]): continue
        vs.append([(X0+i+a, Y0+j+bq, k+c) for a, bq, c in q]); cs.append((r*jt, g*jt, b*jt, 1)); ms.append(m)
add_quads(np.array(vs, np.float32), np.array(cs, np.float32), np.array(ms, np.int8))
make("方块_建筑与树", MATS)
exec(open(os.path.join(HERE, "voxel_landmarks.py"), encoding="utf-8").read())
# ---- 日照投影：按太阳方向在方块高度图上逐格求影子，烘焙进地面顶面颜色 ----
# （这台机器上 EEVEE 后台渲染不出实时阴影；太阳方向必须与 render_final.py 的 SUND 默认值一致）
SUNV = (-0.34, -0.62, 0.60); _hh = math.hypot(SUNV[0], SUNV[1]); _ux, _uy = SUNV[0]/_hh, SUNV[1]/_hh; _rise = 0.5*SUNV[2]/_hh
N2X, N2Y = NX*2, NY*2
def _tops(me):
    n_ = len(me.polygons); c_ = np.empty(n_*3, np.float32); me.polygons.foreach_get("center", c_); nn = np.empty(n_*3, np.float32); me.polygons.foreach_get("normal", nn)
    return c_.reshape(-1, 3), nn.reshape(-1, 3)[:, 2] > 0.5
def _topsw(o):
    c_, t_ = _tops(o.data); mw = np.array(o.matrix_basis, np.float32); return c_ @ mw[:3, :3].T + mw[:3, 3], t_
def _splat(H_, c_, offs):
    for ox, oy in offs:
        i_ = np.floor((c_[:, 0]+ox-X0)*2).astype(np.int64); j_ = np.floor((c_[:, 1]+oy-Y0)*2).astype(np.int64); ok = (i_ >= 0) & (i_ < N2X) & (j_ >= 0) & (j_ < N2Y)
        np.maximum.at(H_, (i_[ok], j_[ok]), c_[ok, 2])
_O4 = [(-.25, -.25), (.25, -.25), (-.25, .25), (.25, .25)]
HO = np.full((N2X, N2Y), -1e4, np.float32); ZG = np.full((N2X, N2Y), -1e4, np.float32)
for o in bpy.data.objects:
    if o.type != "MESH" or not (o.name.startswith("细格_") or o.name == "方块_建筑与树"): continue
    c_, t_ = _topsw(o); _splat(HO, c_[t_], _O4 if o.name == "方块_建筑与树" else [(-.12, -.12), (.12, .12)] if abs(o.rotation_euler.z) > 1e-4 else [(0, 0)])
for nm_, offs in (("方块_地形_远", _O4), ("方块_地形_近", [(0, 0)])):
    c_, t_ = _tops(bpy.data.objects[nm_].data); _splat(ZG, c_[t_], offs)
SHD = np.zeros((N2X, N2Y), bool)
for k_ in range(1, 140):
    di = int(round(k_*_ux)); dj = int(round(k_*_uy))
    a_ = slice(max(0, -di), N2X-max(0, di)); b_ = slice(max(0, -dj), N2Y-max(0, dj)); a2 = slice(max(0, di), N2X-max(0, -di)); b2 = slice(max(0, dj), N2Y-max(0, -dj))
    SHD[a_, b_] |= HO[a2, b2] > ZG[a_, b_] + k_*_rise + 0.35
for nm_ in ("方块_地形_远", "方块_地形_近"):
    me_ = bpy.data.objects[nm_].data; c_, t_ = _tops(me_); mi = np.empty(len(me_.polygons), np.int32); me_.polygons.foreach_get("material_index", mi)
    i_ = np.clip(np.floor((c_[:, 0]-X0)*2).astype(np.int64), 0, N2X-1); j_ = np.clip(np.floor((c_[:, 1]-Y0)*2).astype(np.int64), 0, N2Y-1)
    hit = t_ & SHD[i_, j_]; print([x.name for x in me_.attributes]); ca_ = next(x for x in me_.attributes if x.data_type == "FLOAT_COLOR"); cc_ = np.empty(len(me_.polygons)*4, np.float32); ca_.data.foreach_get("color", cc_); cc_ = cc_.reshape(-1, 4)
    w_ = hit & (mi != 2); cc_[w_, :3] *= np.array((0.50, 0.55, 0.68), np.float32); w2 = hit & (mi == 2); cc_[w2, :3] *= 0.80
    ca_.data.foreach_set("color", cc_.ravel()); me_.update(); print(f"[方块] 投影 {nm_}: {int(hit.sum())} 面在影子里  {time.time()-T0:.0f}s")
del HO, ZG
# ---- 隐藏原来的写实建筑/树/水（范围内），保留地形、远景、校名石与金字 ----
import bmesh                                                                # 远景地面：挖掉方块范围内的部分（否则低清影像会从方块地面下透出来），其余略微压低
_fo = bpy.data.objects["远景地面_卫星影像"]; _bm = bmesh.new(); _bm.from_mesh(_fo.data); _mw = _fo.matrix_world
_del = [f for f in _bm.faces if all(X0+12 < (_mw @ v.co).x < X1-12 and Y0+12 < (_mw @ v.co).y < Y1-12 for v in f.verts)]
print("[方块] 远景地面挖掉", len(_del), "/", len(_bm.faces), "面"); bmesh.ops.delete(_bm, geom=_del, context="FACES"); _bm.to_mesh(_fo.data); _bm.free(); _fo.location.z -= 2.0

scn = bpy.context.scene
for o in scn.objects:
    if o.name == "地面_卫星影像":                                             # 方块地面只铺到 y=800，再往北要靠这块写实地面托底（否则露出天空，远看像一条蓝色大河）；压低 3 米藏在方块地面之下
        o.location.z -= 3.0; continue
    if o.name.startswith("方块_") or o.type != "MESH" or o.name.startswith(("地形", "远景")) or "校名" in o.name or o.name.startswith("细格_"): continue
    o.hide_render = True; o.hide_viewport = True
bpy.ops.wm.save_as_mainfile(filepath=os.environ.get("VOX_OUT") or os.path.join(HERE, "jiashan_voxel_v02.blend"))
print(f"[方块] 完成  {time.time()-T0:.0f}s")
