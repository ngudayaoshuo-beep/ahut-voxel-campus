# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。第三轮订正（E 组）。"""
# ---------------------------------------------------------------------------------------------------------------
# E 组公共小工具（四个模块里是同一段，各自带一份，保证单独运行某个模块也能用；只在第一次执行时定义）
# ---------------------------------------------------------------------------------------------------------------
if "E_VER" not in globals() or E_VER != 6:
    E_VER = 6
    E_SKIP = []                                                   # 因离镜头路线太近而没有加的树/物：(名称, x, y, 最近距离m, 帧号)
    E_NEARLOG = []                                                # 加了、但离路线不到 6 米的：(名称, x, y, 距离, 帧号)
    E_RFA = np.array(json.load(open(os.path.join(HERE, "..", "路线", "route_frames_v12.json"), encoding="utf-8"))["frames"], np.float32)[:, :3]
    def E_clr(x, y, z0, z1, r):
        """竖直圆柱体（中心 x,y，半径 r，高度 z0..z1）到镜头路线各帧相机位置的最近距离(米)与帧号。"""
        hd = np.maximum(np.hypot(E_RFA[:, 0]-x, E_RFA[:, 1]-y) - r, 0); vd = np.maximum(np.maximum(z0-E_RFA[:, 2], E_RFA[:, 2]-z1), 0)
        d_ = np.hypot(hd, vd); k_ = int(np.argmin(d_)); return float(d_[k_]), k_
    def E_gz(x, y):
        """该处地面顶面高度(米)：0.5 米格的 Z2（ground05 之后才有）；否则 1 米格。"""
        if "Z2" in globals():
            i2, j2 = int(math.floor((x-X0)*2)), int(math.floor((y-Y0)*2))
            if 0 <= i2 < Z2.shape[0] and 0 <= j2 < Z2.shape[1]: return Z2[i2, j2]*0.5
        return float(G[min(max(int(math.floor(x-X0)), 0), NX-1), min(max(int(math.floor(y-Y0)), 0), NY-1)] + 1)
    def E_inbox(x, y, m_=0.0): return X0+m_ <= x < X0+NX-m_ and Y0+m_ <= y < Y0+NY-m_
    def E_apply(gfn, x0, y0, x1, y1):
        """地面：gfn(x, y) → None 或 (线性rgb, 顶面高度米或None[, 材质])。ground 阶段写 1 米格，ground05 阶段写 0.5 米格。"""
        st_ = 1.0 if PHASE == "ground" else 0.5; n_ = 0
        for i_ in range(max(0, int(math.floor((x0-X0)/st_))), min(int(NX/st_), int(math.ceil((x1-X0)/st_)))):
            for j_ in range(max(0, int(math.floor((y0-Y0)/st_))), min(int(NY/st_), int(math.ceil((y1-Y0)/st_)))):
                r_ = gfn(X0+(i_+0.5)*st_, Y0+(j_+0.5)*st_)
                if r_ is None: continue
                n_ += 1
                if PHASE == "ground":
                    if WATER[i_, j_]: continue
                    if r_[0] is not None: COL[i_, j_] = r_[0]
                    if r_[1] is not None: G[i_, j_] = int(math.floor(r_[1]+1e-6))-1
                else:
                    if MAT05[i_, j_] == 2: continue
                    if r_[0] is not None: COL05[i_, j_] = r_[0]
                    if r_[1] is not None: Z2[i_, j_] = int(round(r_[1]*2))
        return n_
    def E_dwater(x0, y0, x1, y1, it=70):
        """0.5 米格上到水面的近似欧氏距离(米)，只算窗口内；返回 f(x, y)。"""
        a0, b0 = max(0, int(x0-X0)), max(0, int(y0-Y0)); a1, b1 = min(NX, int(x1-X0)), min(NY, int(y1-Y0))
        if a1 <= a0 or b1 <= b0: return lambda x, y: 99.0
        W_ = np.repeat(np.repeat(WATER[a0:a1, b0:b1], 2, 0), 2, 1); D_ = np.where(W_, 0.0, 99.0).astype(np.float32)
        for _ in range(it):
            P_ = np.pad(D_, 1, constant_values=99.0); n1, n2 = D_.shape
            for da, db, w_ in ((1, 0, .5), (-1, 0, .5), (0, 1, .5), (0, -1, .5), (1, 1, .7071), (1, -1, .7071), (-1, 1, .7071), (-1, -1, .7071)):
                D_ = np.minimum(D_, P_[1+da:1+da+n1, 1+db:1+db+n2] + w_)
        def f(x, y):
            i_, j_ = int(math.floor((x-X0-a0)*2)), int(math.floor((y-Y0-b0)*2))
            return float(D_[i_, j_]) if 0 <= i_ < D_.shape[0] and 0 <= j_ < D_.shape[1] else 99.0
        return f
    E_TREEPAL = {"camphor": ("#2f6b2a", "#3c7d2f", "#4b8f36"), "willow": ("#6f9f3c", "#86b548", "#9cc65a"), "ginkgo": ("#8fb43c", "#a6c648", "#bdd65c"),
                 "column": ("#35782f", "#448a35", "#55993c"), "ball": ("#2c6428", "#38752d", "#448433"), "shrub": ("#3a7a30", "#4a8c38", "#2f6b2a"),
                 "purple": ("#6e2a42", "#7f3350", "#5e2238")}
    def E_tree(D, s, x, y, kind, h, r, seed=0, name="树", clr=4.5, force=False):
        """在细格字典 D 里放一棵树（kind: camphor 香樟圆冠 / willow 垂柳 / ginkgo 细高 / column 柱形修剪 / ball 球形灌木 / shrub、purple 矮灌木团）。
        h 总高、r 冠半径(米)。离镜头路线不足 clr 米的不放（记入 E_SKIP）。地面高度取 E_gz。"""
        if not E_inbox(x, y, 4): return False
        g_ = E_gz(x, y); d_, f_ = E_clr(x, y, g_, g_+h, r)
        if d_ < clr and not force: E_SKIP.append((name, round(x, 1), round(y, 1), round(d_, 1), f_)); return False
        if d_ < 6.0: E_NEARLOG.append((name, round(x, 1), round(y, 1), round(d_, 1), f_))
        rr_ = random.Random(int(x*7.3+y*13.1)*31+seed); pal = [hexc(c_) for c_ in E_TREEPAL[kind]]
        i0, j0, kg = int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s)), int(round(g_/s)); R = r/s; Hk = int(round(h/s))
        def put(a, b, k, sh=1.0):
            c_ = pal[rr_.randrange(3)]; D.setdefault((i0+a, j0+b, kg+k), (c_[0]*sh, c_[1]*sh, c_[2]*sh, 0))
        if kind in ("ball", "shrub", "purple"):
            Ri = int(math.ceil(R)); hk_ = max(1.0, h/s)                      # 半球/扁球形的一团
            for a in range(-Ri, Ri+1):
                for b in range(-Ri, Ri+1):
                    for k in range(0, int(math.ceil(hk_))):
                        if (a*a+b*b)/(R*R) + ((k+0.5)/hk_)**2 <= 1.0: put(a, b, k, 0.85+0.2*k/hk_)
            return True
        if kind == "column":                                       # 修剪成柱形的行道树：短树干 + 圆柱形树冠，顶部收圆
            k0 = int(1.6/s)
            for k in range(0, k0): D[(i0, j0, kg+k)] = (0.12, 0.07, 0.035, 0)
            Ri = int(math.ceil(R))
            for k in range(k0, Hk):
                rk = R*(1.0 if k < Hk-2/s else max(0.35, math.sqrt(max(0.0, 1-((k-(Hk-2/s))/(2/s))**2))))
                for a in range(-Ri, Ri+1):
                    for b in range(-Ri, Ri+1):
                        q = (a*a+b*b)/(rk*rk) if rk > 0 else 9
                        if q <= 1.0 and (q > 0.4 or k >= Hk-2 or k == k0) and rr_.random() > 0.06: put(a, b, k, 0.82+0.3*(k-k0)/max(1, Hk-k0))
            return True
        rz = (h*0.30 if kind == "camphor" else h*0.33 if kind == "willow" else h*0.38)/s      # 树冠竖向半径
        kc = Hk - int(rz); Ri = int(math.ceil(R)); tk = ((0, 0), (1, 0), (0, 1), (1, 1)) if (r >= 3.2 and s <= 0.5) else ((0, 0),)
        for k in range(0, kc):
            for a, b in tk: D[(i0+a, j0+b, kg+k)] = (0.12, 0.07, 0.035, 0)
        for a in range(-Ri, Ri+1):
            for b in range(-Ri, Ri+1):
                for c in range(-int(rz), int(rz)+1):
                    q = (a*a+b*b)/(R*R) + (c*c)/(rz*rz)
                    if q <= 1.0 and q > 0.42 and rr_.random() > 0.09: put(a, b, kc+c, 0.78+0.3*(c/rz+1)/2)
                if kind == "willow":                               # 垂柳：树冠外圈垂下一条条枝叶，垂到离地约 1.5–2.5 米
                    q = (a*a+b*b)/(R*R)
                    if 0.55 < q <= 1.0 and rr_.random() < 0.38:
                        for k in range(int(rr_.uniform(1.5, 3.0)/s), kc): put(a, b, k, 0.8+0.2*k/max(1, kc))
        return True
    def E_line(p0, p1, step, off=0.0):
        """沿线段每 step 米取一个点（从 off 处开始）。"""
        L_ = math.hypot(p1[0]-p0[0], p1[1]-p0[1]); out = []; t_ = off
        while t_ <= L_ + 1e-6: out.append((p0[0]+(p1[0]-p0[0])*t_/L_, p0[1]+(p1[1]-p0[1])*t_/L_)); t_ += step
        return out
    def E_along(pts, step, off=0.0, side=0.0):
        """沿折线每 step 米取一个点，并向左手侧（side>0）或右手侧（side<0）平移 |side| 米。"""
        out = []; t_ = off
        for (x1, y1), (x2, y2) in zip(pts[:-1], pts[1:]):
            L_ = math.hypot(x2-x1, y2-y1)
            if L_ < 1e-6: continue
            ux, uy = (x2-x1)/L_, (y2-y1)/L_
            while t_ <= L_: out.append((x1+ux*t_-uy*side, y1+uy*t_+ux*side)); t_ += step
            t_ -= L_
        return out
    def E_pdist(x, y, pts):
        """点到折线的距离、在折线前进方向的哪一侧（+1 左 / -1 右）、沿线里程。"""
        best = (1e9, 1, 0.0); acc = 0.0
        for (x1, y1), (x2, y2) in zip(pts[:-1], pts[1:]):
            dx, dy = x2-x1, y2-y1; ll = dx*dx+dy*dy
            if ll < 1e-9: continue
            t_ = min(1.0, max(0.0, ((x-x1)*dx+(y-y1)*dy)/ll)); d_ = math.hypot(x-(x1+t_*dx), y-(y1+t_*dy))
            if d_ < best[0]: best = (d_, 1 if (dx*(y-y1)-dy*(x-x1)) > 0 else -1, acc+t_*math.sqrt(ll))
            acc += math.sqrt(ll)
        return best
    def E_clip(poly, axis, c, keep_less):
        """用直线 x=c（axis=0）或 y=c（axis=1）把多边形切开，留下小于（keep_less）或大于 c 的一半。"""
        out = []; n_ = len(poly); ins = lambda p: (p[axis] <= c) if keep_less else (p[axis] >= c)
        for k in range(n_):
            p, q = poly[k], poly[(k+1) % n_]
            if ins(p): out.append((p[0], p[1]))
            if ins(p) != ins(q) and abs(q[axis]-p[axis]) > 1e-9:
                t_ = (c-p[axis])/(q[axis]-p[axis]); out.append((p[0]+t_*(q[0]-p[0]), p[1]+t_*(q[1]-p[1])))
        return out
    def E_poly_in(x, y, poly):
        c_ = False
        for a in range(len(poly)):
            (x1, y1), (x2, y2) = poly[a], poly[(a+1) % len(poly)]
            if (y1 > y) != (y2 > y) and x < x1 + (y-y1)*(x2-x1)/(y2-y1): c_ = not c_
        return c_
    def E_report(tag):
        for lst, nm in ((E_SKIP, "离路线太近未加"), (E_NEARLOG, "已加但离路线<6m")):
            for it_ in lst: print(f"[E组·{tag}] {nm}: {it_}")
# ===============================================================================================================
# 汇文楼（教A–D）、机械楼、电气楼（第六轮按 V08 俯拍重做：每个立面、屋顶、连廊、楼间场地）
# 依据：参考/地点依据/汇文楼机械楼电气楼/依据.md 与参考帧；V08 t9（东北俯视）、t12–t15（西南俯视）、t32–t34（北侧俯视电气楼）、t58–t60（西侧俯视）、t72–t76（南侧俯视）、V07 t188、卫星图。
# OSM 里 16821686 = 汇文楼 11 块轮廓，16821687 = 电气楼 5 块，16821688 = 机械楼 7 块；全部登记为 CUSTOM，由本模块自己建。
# 层数：西山墙的横缝和阳台、长立面的窗都数得 5 层 [V08 t12、t60] → 5 层 × 3.9 m = 19.5 m（层高为估）；两端端头块高出约一层。
# ===============================================================================================================
if PHASE == "early":
    HW_IDS = {16821686: 9_054_000, 16821687: 9_054_300, 16821688: 9_054_600}
    HW_LANE = [(-164, 4), (-159, -73), (-158, -86), (-144, -183), (-137, -231), (-130, -285)]                          # 楼群西侧辅道
    def hw_roadpts():
        r = next((r for r in sd["roads"] if r.get("name") == "凤鸣路" and r["line"] and any(math.hypot(p[0]+22, p[1]-42) < 3 for p in r["line"])), None)
        return r
    def hw_setup():
        new = []; n_ = 0
        for b in sd["buildings"]:
            if b.get("id") not in HW_IDS: continue
            n_ += 1; b2 = dict(b); b2["hw_src"] = b["id"]; b2["id"] = HW_IDS[b["id"]]+n_; CUSTOM.add(b2["id"]); new.append(b2)
        sd["buildings"][:] = [b for b in sd["buildings"] if b.get("id") not in HW_IDS] + new
        r = hw_roadpts()
        if r:                                                                                                       # 朝湖那条路（凤鸣路）是浅灰水泥路，宽约 7 m [V08 t9、t10、卫星图]
            globals()["HW_ROAD"] = [tuple(p) for p in r["line"] if p[0] < 15 and p[1] > -262]; r["col"] = "#b7b1a8"; r["w"] = 7
    HW_ROAD = [(-9, -230), (-25, -211), (-36, -184), (-44, -140), (-41, -109), (-29, -70), (-20, 7), (-22, 42), (-33, 102), (-54, 178), (-60, 214)]
    hw_setup()
    HW_BLD = [b for b in sd["buildings"] if b.get("hw_src")]
    def hw_near_bld(x, y, m):
        for b in HW_BLD:
            P = b["poly"]
            if E_poly_in(x, y, P) or E_pdist(x, y, list(P)+[P[0]])[0] < m: return True
        return False
    def hw_zone(x, y): return -172 < x < -14 and -330 < y < 212 and E_pdist(x, y, HW_LANE)[1] >= 0
    HW_ROADS = [(r["line"], (r.get("w") or 7)/2) for r in sd["roads"] if r["line"] and not r.get("skip") and any(-190 < p[0] < 60 and -400 < p[1] < 260 for p in r["line"])]
    def hw_onroad(x, y, m=0.0): return any(E_pdist(x, y, L_)[0] < w_+m for L_, w_ in HW_ROADS)
    trees[:] = [t for t in trees if not hw_zone(t[0], t[1])]
    HW_TREES = []
    def hw_plan():
        """树位（香樟为主，树冠连成片）[V08 t9、t12、t58、t60、t72、t76、卫星图]；行列位置按图读，间距 6–7 m 为估。"""
        rr = random.Random(54); C = []
        def grid(x0, x1, y0, y1, st, h, r, j=1.2, sk=()):
            y = y0; q = 0
            while y <= y1:
                x = x0 + (st/2 if q % 2 else 0)
                while x <= x1:
                    X, Y = x+rr.uniform(-j, j), y+rr.uniform(-j, j)
                    if not any(a <= X <= b and c <= Y <= d for a, b, c, d in sk): C.append((X, Y, h+rr.uniform(-0.8, 0.8), r+rr.uniform(-0.4, 0.4)))
                    x += st
                y += st*0.9; q += 1
        grid(-43, -24, -178, 30, 6.6, 9.0, 3.6, sk=((-60, -20, -92, -67), (-43, -33, -37, -25)))                     # 楼群与凤鸣路之间两三排大香樟，入口路和小铺装处空开
        grid(-62, -48, -176, -100, 6.6, 9.0, 3.6)                                                                    # 三、四排墙廊外侧到路边 [卫星图、V08 t9]
        grid(-62, -46, -98, -96, 6.5, 8.5, 3.4); grid(-66, -46, -66, -66, 7, 8.0, 3.2)
        grid(-130, -96, -34, -18, 7.2, 8.5, 3.6); grid(-82, -58, -35, -18, 7.2, 8.5, 3.6)                             # 汇文楼一、二排之间的院子
        grid(-122, -96, -144, -128, 7.2, 8.5, 3.6); grid(-83, -74, -144, -128, 7.0, 8.0, 3.3)                         # 三、四排之间
        grid(-156, -46, 17, 35, 7.0, 8.8, 3.6, sk=((-94, -74, 0, 45),))                                               # 北面到慧中路
        grid(-150, -76, -180, -178, 6.5, 8.0, 3.2); grid(-125, -50, -199, -191, 6.8, 8.5, 3.5)                        # 汇文楼与电气楼之间
        grid(-133, -122, -230, -200, 6.5, 8.5, 3.5); grid(-127, -122, -290, -232, 6.5, 8.5, 3.5)                      # 电气楼西侧
        grid(-120, -20, -326, -308, 6.4, 8.5, 3.6, sk=((-60, -10, -309, -290),)); grid(-120, -62, -303, -296, 6.4, 8.0, 3.4)   # 电气楼南侧密林带
        grid(-92, -52, -272, -246, 8.0, 8.5, 3.6, sk=((-60, -40, -262, -240), (-70, -40, -280, -268)))                # 电气楼内院 [V08 t32]
        grid(-40, -12, -236, -212, 7.0, 7.5, 3.0)                                                                    # 弧形柱廊外侧
        grid(-60, -30, 50, 205, 7.0, 8.5, 3.5)                                                                       # 机械楼与凤鸣路之间
        grid(-126, -100, 94, 118, 7.5, 8.0, 3.4); grid(-130, -112, 154, 172, 7.5, 7.5, 3.2)                           # 机械楼两个院子 [卫星图]
        grid(-160, -145, 47, 60, 6.5, 8.5, 3.5); grid(-168, -164, 66, 200, 6.5, 8.0, 3.2)
        for x in range(-140, -28, 7): C.append((x, 36.8, 7.5, 3.0)); C.append((x, 46.6, 7.5, 3.0))                      # 慧中路两侧行道树 [V08 t58 路两边树冠几乎合拢]
        for x, y in E_along(HW_LANE[:4], 6.5, 2.0, 9.3): C.append((x, y, 8.8, 3.5))                                   # 西山墙外第二排大树 [V08 t60]
        for x, y in ((-131, -70), (-122, -69), (-113, -70), (-106, -69), (-134, -99), (-126, -100), (-117, -99.5), (-108, -99.5), (-120, -84), (-112, -84.5)): C.append((x, y, 6.5, 2.6))   # 停车院里的小树 [V08 t60]
        for (x, y, h, r) in C:
            if x > -62 and E_pdist(x, y, HW_ROAD)[1] < 0: continue                                                     # 路以东（湖边、水道边）的树归 50 模块；HW_ROAD 自南向北，左手侧 = 西
            if hw_onroad(x, y, 1.2) or hw_near_bld(x, y, 2.6) or not hw_zone(x, y): continue
            if any(math.hypot(x-o[0], y-o[1]) < 4.6 for o in HW_TREES): continue
            HW_TREES.append((x, y, h, r))
    hw_plan()
if PHASE in ("ground", "ground05"):
    HW_LV = {0: 13.0, 1: 12.5, 2: 12.0, 3: 11.5}
    def hw_base(b):
        """各楼的室内地坪标高：楼心处地形取 0.5 m 的整倍。"""
        P = b["poly"]; cx = (max(p[0] for p in P)+min(p[0] for p in P))/2; cy = (max(p[1] for p in P)+min(p[1] for p in P))/2
        if b["hw_src"] == 16821686: return 13.0 if cy > -14 else 12.5 if cy > -60 else 12.0
        if b["hw_src"] == 16821687: return 11.0
        return 13.5 if cy < 100 else 12.5 if cy < 160 else 11.0
    def hw_ground():
        hx = hexc
        C1, C2, C3, CON, ASP, PNK, LOT, KRB = hx("#5f9238"), hx("#739a3e"), hx("#8f8650"), hx("#b9b2a7"), hx("#6d7177"), hx("#c4a79a"), hx("#8b8884"), hx("#cfcac2")
        BL = [(b, hw_base(b), min(p[0] for p in b["poly"])-4, max(p[0] for p in b["poly"])+4, min(p[1] for p in b["poly"])-4, max(p[1] for p in b["poly"])+4) for b in HW_BLD]
        path = [(-44, 6), (-45.5, -12), (-46.5, -40), (-49, -62), (-52, -78)]
        def grass(x, y): v = math.sin(x*0.29+1.3*math.sin(y*0.19))+math.sin(y*0.33+1.1*math.sin(x*0.23)); return C3 if v > 1.25 else C2 if v > 0.1 else C1
        def gfn(x, y):
            if not hw_zone(x, y): return None
            d_, sg_, _ = E_pdist(x, y, HW_LANE)
            if -190 < y < 20 and d_ < 6.2: return None                                                               # 辅道和红砖人行道归 56 模块
            z = None
            for b, lv, a0, a1, b0, b1 in BL:                                                                         # 楼脚一圈 3 m 找平到室内地坪
                if a0 < x < a1 and b0 < y < b1 and hw_near_bld_(x, y, b): z = lv; break
            if hw_onroad(x, y): return None
            if -91 <= x < -77 and 0 < y < 42: return (CON, z)                                                         # 汇文楼北门的甬道 [卫星图]
            if -91 <= x < -77 and 42 < y < 66: return (CON, z)                                                        # 机械楼南门的甬道
            if 46.5 <= y < 53.5 and (-140 < x < -96 or -77 < x < -56): return (ASP, z)                                # 机械楼南侧停车带 [卫星图、V08 t72]
            if -141 < x < -99 and -98 <= y < -73: return (hx("#cfd2d4") if (int(x) % 3 == 0 and (y < -93 or y > -77.5)) else ASP, z)   # 汇文楼二、三排之间的停车院 [V08 t60、卫星图]
            if x <= -141 and (abs(y+73) < 2.5 or abs(y+86) < 2.5): return (ASP, z)
            if -76 < x < -27 and -88.5 <= y < -69.5: return (PNK if (int(x) % 6 == 0 or int(y) % 6 == 0) else CON, z)    # 东侧入口浅色铺装 [V08 t9、卫星图]
            if -43 <= x < -34 and -36 <= y < -26: return (PNK, z)                                                     # 路边一小块红褐铺装 [卫星图]
            if E_pdist(x, y, path)[0] < 1.4: return (CON, z)                                                          # 柱廊东侧小路 [卫星图]
            if -72 < x < -40 and -198 <= y < -176: return (CON, z)                                                    # 四排南侧入口小广场 [V08 t12]
            if (-20 < x < -2 and -300 < y < -262): return (CON, z)                                                    # 电气楼东门前铺装 [V07 t188、V08 t34]
            if -62 < x < -46 and 48 < y < 90: return (LOT, z)
            if -80 < x < -62 and 96 < y < 124: return (ASP, z)                                                        # 机械楼东院停车地 [卫星图]
            return (grass(x, y), z)
        n_ = E_apply(gfn, -172, -330, -13, 212); print(f"[E组·汇文楼] 地面 {PHASE}: {n_} 格")
    def hw_near_bld_(x, y, b):
        P = b["poly"]; return E_poly_in(x, y, P) or E_pdist(x, y, list(P)+[P[0]])[0] < 3.0
    hw_ground()
if PHASE == "fine":
    def hw_build():
        s = 0.5; H3_ = H3; D = {}; FL = 3.9
        WALL, WAL2, JNT, WHT, PAR = H3_("#d6d2c9"), H3_("#c7c3bb"), H3_("#a9a59e"), H3_("#ebe9e4"), H3_("#e4e2dc")
        GL, GLM, DK, RF, RF2, PV1, PV2, BLU, FIN = H3_("#3b4852"), H3_("#26323c", 1), H3_("#23262b"), H3_("#a39c92"), H3_("#8f8a83"), H3_("#48628f"), H3_("#7f97bd"), H3_("#c9d6e2"), H3_("#c9c6be")
        def IJ(x, y): return int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s))
        def shell(cells, base, h, wall, roof=None, par=1.0, parc=PAR, down=2.0, z0=0.0):
            """空心壳：wall(x, y, z, dx, dy) 返回颜色 / None（空）/ ("in", n, 颜色)（退进 n 格）；屋面 roof(x, y)；四周女儿墙高 par。"""
            cs = set(cells); kb = int(round(base/s)); kt = kb+int(round(h/s)); k0 = kb+int(round(z0/s)) if z0 else kb-int(down/s)
            ins = []
            for (i, j) in cs:
                x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s; e = [(a, b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (i+a, j+b) not in cs]
                if roof is not None: D[(i, j, kt-1)] = roof(x, y) if callable(roof) else roof
                if not e: continue
                for k in range(k0, kt):
                    z = (k-kb+0.5)*s; got = None; rec = []
                    for a, b in e:
                        c = wall(x, y, max(z, 0.05), a, b)
                        if c is None: continue
                        if c[0] == "in": rec.append((a, b, c[1], c[2]))
                        else: got = c
                    if got is not None: D[(i, j, k)] = got
                    else:
                        if k < kt-1: D.pop((i, j, k), None)
                        for a, b, n, c in rec: ins.append((i-a*n, j-b*n, k, c))
                for k in range(kt, kt+int(round(par/s))): D[(i, j, k)] = parc
            for i, j, k, c in ins:
                if (i, j) in cs: D.setdefault((i, j, k), c)
            return kb, kt
        def rect(x0, x1, y0, y1): (a, b), (c, d) = IJ(x0+0.01, y0+0.01), IJ(x1-0.01, y1-0.01); return [(i, j) for i in range(a, c+1) for j in range(b, d+1)]
        def box(x0, x1, y0, y1, z0, z1, c, top=None):
            k0, k1 = int(round(z0/s)), int(round(z1/s))
            for (i, j) in rect(x0, x1, y0, y1):
                for k in range(k0, k1): D[(i, j, k)] = (top if top is not None and k == k1-1 else c)
        def pv(x0, x1, ys, z, dep=3.0, ok=None):
            """朝南斜的光伏排（与图书馆同一做法）：南低北高三级。"""
            for y0 in ys:
                a, j0 = IJ(x0, y0); b, _ = IJ(x1, y0); jn = int(dep/s)
                for i in range(a, b):
                    if ok and not ok(X0+(i+0.5)*s, y0): continue
                    for q in range(jn):
                        k = int(round(z/s))+int(3*q/jn); D[(i, j0+q, k)] = PV2 if (i % 8 == 0 or q % 3 == 0) else PV1
                        if q == jn-1:                                                                                # 板背面（朝北）是一道黑影 [V08 t9、t10]
                            for kk in range(int(round(z/s)), k): D[(i, j0+q, kk)] = H3_("#2b2e34")
        # ------------------------------------------------ 汇文楼四条板楼 ------------------------------------------------
        def win_main(u, z):
            """长立面 [V08 t12、t13]：3.9 m 一开间；顶层每开间两个窄高窗；下面四层每开间一个约 3 m 宽的窗，窗下一条白栏板。"""
            f = int(z/FL); zf = z-f*FL; p = u % FL
            if f >= 4: return ("in", 1, GL) if (0.5 <= p < 1.6 or 2.4 <= p < 3.5) and 0.6 <= zf < 3.0 else WALL
            if 0.5 <= p < 3.5 and 1.0 <= zf < 3.2: return ("in", 1, H3_("#5a6670") if 1.8 <= p < 2.2 else GL)
            if 0.5 <= p < 3.5 and 0.5 <= zf < 1.0: return WHT
            return WALL
        def win_link(u, z):
            """中段内凹的玻璃走廊：每层一条深色大玻璃 + 白色楼板带，竖向白肋约 3.9 m 一道 [V08 t9、t13]。"""
            zf = z % FL
            if u % FL < 0.6 or z > 18.6: return WHT
            return WAL2 if zf < 0.9 else GLM
        def end_ns(kind):
            def f_(u, z, L):
                """东端头块的南北立面 [V08 t9、t13]：上面一排成组/均布的窄窗，下面四层是 4 开间的深凹大窗 + 白栏板。u 自西向东 0..L。"""
                if z >= 15.8:
                    if z >= 19.9: return JNT if 20.8 <= z < 21.3 else WALL
                    if kind == "row": return ("in", 1, GL) if (u-1.2) % 2.0 < 1.0 and 16.4 <= z < 18.9 and 1.2 <= u < L-1.0 else WALL
                    g = (u-1.0) % (max(8.0, L-2.0)/4); return ("in", 1, GL) if g < 3.0 and g % 1.0 < 0.5 and (16.2 <= z < 18.0 or 18.5 <= z < 19.0) and 1.0 <= u < L-1 else WALL
                p = (u-1.2) % ((L-2.4)/4); zf = z % FL
                if u < 1.2 or u > L-1.2 or p < 0.6: return WALL
                return ("in", 1, WHT) if zf < 1.0 else ("in", 2, H3_("#6b7680") if int(p/0.5) % 3 == 0 else GL)
            return f_
        SL = [dict(P=lambda y: y > -20, y0=-13.4, y1=11.8, x0=-151.6, a=-97.0, b=-76.5, x1=-51.6, side=1, back=1, base=13.0, kd="row"),
              dict(P=lambda y: -70 < y < -36, y0=-63.6, y1=-39.8, x0=-147.4, a=-96.2, b=-80.5, x1=-54.4, side=-1, back=0, base=12.5, kd="row"),
              dict(P=lambda y: -127 < y < -100, y0=-124.4, y1=-103.2, x0=-139.8, a=-97.4, b=-87.0, x1=-72.4, side=1, back=0, base=12.0, kd="grp"),
              dict(P=lambda y: -175 < y < -146, y0=-173.2, y1=-147.8, x0=-137.0, a=-95.6, b=-87.7, x1=-73.3, side=-1, back=-1, base=11.5, kd="grp")]
        polys = [b["poly"] for b in HW_BLD if b["hw_src"] == 16821686]; used = set()
        def bbox(P): return min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P)
        for S in SL:
            P = next((P for P in polys if bbox(P)[1]-bbox(P)[0] > 55 and S["P"]((bbox(P)[2]+bbox(P)[3])/2)), None)
            if P is None: continue
            used.add(id(P)); cells = raster_s(P, s)
            if not cells: continue
            B, a, b, x0, x1, y0, y1, sd_ = S["base"], S["a"], S["b"], S["x0"], S["x1"], S["y0"], S["y1"], S["side"]
            if S["back"] == -1: cells = list(set(cells) | set(rect(-126.3, a, -173.2, -167.5)))
            ytA, ytB = (y1-10.5, y1) if sd_ > 0 else (y0, y0+10.5); ysA, ysB = (ytA-3.5, ytA) if sd_ > 0 else (ytB, ytB+3.5)      # 西端高块、阳台凹槽的 y 范围
            cxy = lambda c: (X0+(c[0]+0.5)*s, Y0+(c[1]+0.5)*s)
            main, link, east = [], [], []
            for c in cells:
                x, y = cxy(c)
                (main if x < a else link if x < b else east).append(c)
            main = [c for c in main if not (cxy(c)[0] < x0+7 and ytA <= cxy(c)[1] <= ytB)]
            step = set()
            if S["back"]:
                lo, hi = (y1-5.5, y1+1) if S["back"] > 0 else (y0-1, y0+5.6)
                step = set(c for c in main if lo <= cxy(c)[1] <= hi and x0+7 < cxy(c)[0] < a)
            def mw(x, y, z, dx, dy):
                if dx < 0 and x < x0+2:                                                                              # 西山墙低的那半：实墙 + 横缝，靠外侧一列小窗；中间阳台凹槽 [V08 t60]
                    if ysA <= y <= ysB: return ("in", 4, DK) if z % FL > 1.0 else WHT
                    yo = (y-y0) if sd_ > 0 else (y1-y)
                    if 1.2 <= yo < 2.4 and 1.0 <= z % FL < 2.8: return ("in", 1, GL)
                    return JNT if z % FL < 0.5 and z > 1 else WALL
                if dx: return WALL
                return win_main(x-x0, z)
            hi_ = [c for c in main if c not in step]
            shell(hi_, B, 19.5, mw, lambda x, y: RF)
            if step: shell(step, B, 15.6, mw, lambda x, y: RF2)                                                       # 顶层退台：下一层屋面上再铺一排光伏 [V08 t12 最南一排、t76；t6 右侧、卫星图最北一排]
            shell(link, B, 19.5, lambda x, y, z, dx, dy: win_link(x-a, z) if dy else WALL, lambda x, y: H3_("#988d84") if (x % 5 < 0.5 or y % 5 < 0.5) else H3_("#a3968c"))
            L = x1-b; fE = end_ns(S["kd"])
            def ew(x, y, z, dx, dy):
                if dy: return fE(x-b, z, L)
                if dx < 0: return (GLM if (y % 5.5) > 0.8 else WALL) if 20.3 <= z < 22.4 else WALL                        # 顶上朝西一条带形敞口，三四格 [V08 t12、t13]
                yo = (y-y0) % 6.5
                if 16.3 <= z < 18.4 and yo < 1.6: return ("in", 1, GL)                                                # 朝湖山墙：顶上三四个方窗，其余实墙 [V08 t9]
                if 20.3 <= z < 22.4 and y % 5.5 > 0.8: return GLM
                return JNT if 15.3 <= z < 15.7 else WALL
            shell(east, B, 23.4, ew, lambda x, y: H3_("#b9b5ae"), par=1.0, parc=BLU)
            # 西端高块：实墙横缝，比屋面高约 3.5 m，向西凸出约 3 m
            shell(rect(x0-3.0, x0+7.0, ytA, ytB), B, 23.0, lambda x, y, z, dx, dy: (JNT if z % FL < 0.5 and z > 1 else WALL) if dx < 0 else WALL, lambda x, y: RF, par=1.0, parc=BLU)
            for f in range(1, 5): box(x0-1.5, x0+0.5, ysA, ysB, B+f*FL-0.3, B+f*FL+0.9, WHT)                            # 凹槽里每层一个白色阳台板
            yc = (y0+y1)/2
            if not S["back"]: ys = [yc-7.0, yc-2.0, yc+3.0]
            elif S["back"] > 0: ys = [y0+1.5, y0+6.5, y0+11.5]; pv(x0+10, a-2, [y1-4.6], B+15.6)
            else: ys = [y1-14.0, y1-9.0, y1-4.5]; pv(x0+12, a-2, [y0+1.0], B+15.6)
            pv(x0+(17 if S["kd"] == "grp" else 14), a-3, ys, B+19.5)                                                    # 屋面中段三长排光伏 [V08 t9、t60、卫星图]
            pv(b+3.5, x1-3.0, [yc-7.0, yc-3.2, yc+1.0, yc+4.6] if y1-y0 > 22 else [yc-6.0, yc-2.4, yc+1.6, yc+5.0], B+23.4)      # 端头块屋面上满铺两大块
            for q in range(5): box(x0+9+q*2.4, x0+9.5+q*2.4, yc+8, yc+8.5, B+19.5, B+21.0, WHT)                            # 屋面上几根白色排气短管 [V08 t60]
        # 屋顶细高桅杆（二排中段屋面，白色底座 + 约 26 m 高的格构杆，高度估）[V08 t9、t10、t13]
        mx, my, mz = -86.0, -50.0, 12.5+19.5
        box(mx-1, mx+1, my-1, my+1, mz, mz+1.5, WHT)
        # ---- 西侧两块 2 层矮楼、三条连廊、半圆厅、两条朝湖墙廊
        for P in polys:
            if id(P) in used: continue
            bx0, bx1, by0, by1 = bbox(P); w, h = bx1-bx0, by1-by0; cells = raster_s(P, s)
            if not cells: continue
            base = 13.0 if (by0+by1)/2 > -40 else 12.0
            if w < 11 and h > 60 and bx0 > -75:                                                                       # 朝湖墙廊 [V08 t9、t13、t60]：每条板楼东头前面是一片高约 16 m 的实墙，两楼之间断成三个高敞口，上面一道横梁连通
                gap = (-39.0, -15.0) if by1 > 0 else (-146.0, -126.0); rows = {}
                for (i, j) in cells: rows.setdefault(j, []).append(i)
                g_ = 12.5 if by1 > 0 else 11.5
                for j, ii in rows.items():
                    y = Y0+(j+0.5)*s; i1 = max(ii); ks, kt = int(round((g_-2)/s)), int(round((g_+16.0)/s)); t = (y-gap[0])/(gap[1]-gap[0])
                    op = 0 < t < 1 and (t*3) % 1 > 0.09 and (t*3) % 1 < 0.91
                    for i in (i1-1, i1, i1+1):
                        for k in range(ks, kt):
                            z = k*s-g_
                            if op and z < 12.2: continue
                            sl = not (0 < t < 1) and (y % 7.0) < 0.5 and 9.0 < z < 11.0
                            D[(i, j, k)] = DK if sl and i == i1+1 else PAR if k == kt-1 else JNT if 7.8 <= z < 8.3 and not op and i == i1+1 else WALL
            elif w > 15 and h > 40:                                                                                 # 半圆厅 [V08 t60、t13、卫星图]：朝西平立面，上层一排小方窗、下层红褐色门面；朝东是半圆，屋面上立一圈白色弧形墙
                def fh(x, y, z, dx, dy):
                    if z >= 7.4: return PAR
                    if x < -96 and dx < 0: return (("in", 1, GL) if 4.8 <= z < 6.3 and (y % 4.2) < 1.5 else WALL) if z >= 3.6 else H3_("#8a4a40") if (y % 3.0) < 0.5 or z > 3.0 else GLM
                    if -91.9 > x or x > -87.5 or -87 < y < -70:
                        return ("in", 1, GL) if 4.8 <= z < 6.3 and ((x+y) % 4.0) < 1.5 else GLM if 0.8 <= z < 3.0 and ((x+y) % 4.0) > 0.8 else WALL
                    return ("in", 1, GL) if 4.8 <= z < 6.6 else DK if z < 3.0 else WALL
                shell(cells, base, 8.0, fh, lambda x, y: RF)
                for deg10 in range(-900, 901, 8):
                    t = math.radians(deg10/10); X, Y = -86.0+10.3*math.cos(t), -78.7+8.9*math.sin(t)
                    for k in range(int((base+8.0)/s), int((base+11.0)/s)): D[IJ(X, Y)+(k,)] = PAR; D[IJ(X-0.45*math.cos(t), Y-0.45*math.sin(t))+(k,)] = H3_("#cfd3d6")
            elif bx0 < -120:                                                                                        # 西侧矮楼：2 层，朝西上层一排约 8 组方窗，下层深色 [V08 t60]
                shell(cells, base-0.5 if by1 < -100 else base, 8.0, lambda x, y, z, dx, dy: ("in", 1, H3_("#6d7a80") if int((x+y)*2) % 3 == 0 else GL) if (4.8 <= z < 7.0 and ((x+y) % 2.7) > 0.6) or (0.8 <= z < 3.2 and ((x+y) % 2.7) > 0.6) else WALL, lambda x, y: H3_("#a2948a"))
            else:                                                                                                   # 连廊：2 层，上层带形窗，下层透空柱廊；廊顶有白栏板 [V08 t9、t60]
                shell(cells, base, 8.0, lambda x, y, z, dx, dy: (("in", 1, GL) if 4.8 <= z < 6.8 and (y % 4.0) > 0.5 else WALL) if z >= 4.0 else (WALL if (y % 5.0) < 0.8 else ("in", 1, DK)), lambda x, y: H3_("#b9b0a6"), par=1.0, parc=WHT)
        # ------------------------------------------------ 机械楼 ------------------------------------------------
        def mech_s(u, z, L):
            """南立面 [V08 t58 放大]：自西向东：实墙边 2 m → 7 列 × 4 排窄高窗（约 14 m）→ 内凹玻璃楼梯 5 m → 白色竖墙 → 长段：顶层带形窗、四层密排窄窗、下三层成对方窗 → 正中偏东一个三层半高的玻璃门厅 → 东头 1 m 竖墙收边。"""
            f = int(z/FL); zf = z-f*FL
            if u < 2 or u > L-1.5: return WALL
            if u < 16: return ("in", 1, GL) if (u-2) % 2.0 < 1.0 and 0.8 <= zf < 3.2 and z < 19 else WALL
            if u < 21: return ("in", 3, GLM if zf > 0.5 else WAL2)
            if u < 22: return WHT
            if 68 <= u < 79 and z < 14.5: return ("in", 3, H3_("#8fa3b8") if int(u*2) % 5 == 0 or zf < 0.5 else H3_("#33526f", 1))
            if f >= 4: return ("in", 2, H3_("#6d7a85") if u % 4 < 0.5 else GLM) if 0.4 <= zf < 2.9 else WALL
            if f == 3: return ("in", 1, GL) if u % 1.5 < 1.0 and 0.5 <= zf < 3.2 else FIN
            return ("in", 1, GL) if (u % 4.0) % 1.9 < 1.4 and u % 4.0 < 3.4 and 0.9 <= zf < 3.2 else FIN
        for b in HW_BLD:
            if b["hw_src"] != 16821688: continue
            P = b["poly"]; bx0, bx1, by0, by1 = bbox(P); cells = raster_s(P, s); w = bx1-bx0; cy = (by0+by1)/2
            if not cells: continue
            if w > 95:                                                                                              # 南楼
                B = 13.5; L = bx1-bx0
                def mw2(x, y, z, dx, dy):
                    if dy < 0: return mech_s(x-bx0, z, L)
                    if dy > 0: return win_main(x-bx0, z)
                    if dx < 0: return ("in", 4, DK) if 78 <= y < 81 and z % FL > 1.0 else WHT if 78 <= y < 81 else JNT if z % FL < 0.5 and z > 1 else WALL
                    if 70 <= y < 73.5: return ("in", 4, GLM if z % FL > 0.6 else WAL2)                                # 东端 [V08 t6 右边缘放大]：一道深色竖槽 + 南侧两排三个窄窗
                    return ("in", 1, GL) if y < 70 and (y-66.5) % 1.2 < 0.6 and (15.8 <= z < 17.0 or 12.0 <= z < 14.6) else WALL
                shell(cells, B, 20.5, mw2, lambda x, y: H3_("#b3aa9d"))
                box(-60.0, -49.0, 74.0, 75.0, B+20.5, B+25.0, H3_("#9aa1a8"))                                          # 东端高出屋面的片墙 [V08 t6 右边缘]，高度估
                shell(rect(-162.0, -151.0, 81.0, 90.0), B, 23.5, lambda x, y, z, dx, dy: JNT if z % FL < 0.5 and z > 1 else WALL, lambda x, y: RF, parc=BLU)   # 西北角高块 [V08 t58]
                pv(-150, -100, [68.5, 72.0, 76.0, 79.5], B+20.5); pv(-98, -62, [68.5, 72.0, 76.0, 79.5], B+20.5)             # 屋面两大片光伏，中间留一道走道 [V08 t58、t6]
            elif w < 12 and by1 > 185:                                                                              # 东北角细长斜墙廊
                rows = {}
                for (i, j) in cells: rows.setdefault(j, []).append(i)
                for j, ii in rows.items():
                    y = Y0+(j+0.5)*s; col = (y % 9.0) < 1.5
                    for i in ii:
                        for k in range(int(9/s), int((11.5+16)/s)):
                            if col or k*s-11.5 > 12.5: D[(i, j, k)] = WALL
            elif cells:
                B = 13.5 if cy < 100 else 12.5 if cy < 160 else 11.0
                if bx0 < -160: B, H, rf, wl = 11.5, 14.0, (lambda x, y: H3_("#b9bdc1") if y % 2.5 < 0.5 or abs(x+152) < 0.6 else H3_("#a3a8ad")), (lambda x, y, z, dx, dy: ("in", 1, GL) if 9.5 <= z < 12.0 and ((x+y) % 4) > 0.6 else WALL)   # 西侧实训大厅：银灰压型钢板屋面 [卫星图、V07 t188]
                elif bx1 < -125 and cy < 130: B, H, rf, wl = 13.0, 14.0, (lambda x, y: H3_("#cdbfa9") if x % 4 >= 0.5 else H3_("#bdb09c")), (lambda x, y, z, dx, dy: ("in", 1, GL) if z % FL > 1.0 and z % FL < 3.0 and ((x+y) % 3.9) > 1.0 and z < 12 else WALL)   # 西南侧浅米色平屋面大厅 [卫星图]
                elif w < 13: H, rf, wl = 15.6, (lambda x, y: H3_("#cdbfa9")), (lambda x, y, z, dx, dy: ("in", 1, GL) if z % FL > 1.0 and z % FL < 3.0 and (y % 3.9) > 0.8 else WALL)      # 中间南北向连楼
                else: H, rf, wl = 19.5, (lambda x, y: RF), (lambda x, y, z, dx, dy: win_main(x if dy else y, z))
                shell(cells, B, H, wl, rf)
                if w > 50 and cy > 160: pv(-134, -92, [183.5, 187.0], B+H); box(-104, -92, 190, 197, B+H, B+H+3.5, WALL, RF)
                elif w > 50: box(-131, -127, 133, 138, B+H, B+H+3.0, WALL, RF)
        for (ax, ay), (bx, by) in zip([(-50, 77), (-52, 90), (-57.5, 108)], [(-52, 90), (-57.5, 108), (-66, 129)]):         # 机械楼东院临路的弧形墙廊：卫星图上一条细弧线，V08 t6 右边缘看到横梁和下面的大敞口
            n = int(math.hypot(bx-ax, by-ay)/0.4)
            for q in range(n):
                X, Y = ax+(bx-ax)*q/n, ay+(by-ay)*q/n; col = (Y % 9.0) < 1.5; i, j = IJ(X, Y)
                for k in range(int(10/s), int((13+16)/s)):
                    if col or k*s-13 > 12.5 or Y < 86:
                        for a_ in (0, 1): D[(i+a_, j, k)] = WALL
        # ------------------------------------------------ 电气楼 ------------------------------------------------
        def elec(u, z):
            """[V08 t32 放大]：顶层在挑檐下是一整条带形窗；四层是密排的窄高竖窗；一至三层每 4 m 一对方窗。"""
            f = int(z/FL); zf = z-f*FL
            if f >= 4: return ("in", 2, H3_("#8b949b") if u % 4 < 0.6 else GLM) if 0.4 <= zf < 2.6 else WALL
            if f == 3: return ("in", 1, GL) if u % 1.5 < 1.0 and 0.5 <= zf < 3.4 else FIN
            p = u % 4.0; return ("in", 1, GL) if (0.4 <= p < 1.8 or 2.3 <= p < 3.7) and 0.9 <= zf < 3.2 else FIN
        def deepw(u, z):
            """东楼 [V08 t32、t76、V07 t188]：一格一格深凹的窄高方窗，约 1.9 m 一列，每层一排，墙面米黄色。"""
            zf = z % FL; return ("in", 1, H3_("#4a4440")) if u % 2.0 < 1.0 and 0.8 <= zf < 3.2 and z < 19 else WALL
        eT = lambda x, y: (x+32.2)*0.936-(y+247.9)*0.353                                                             # 东楼的横向坐标：0（内院一侧）→ 23（朝路一侧）
        eS = lambda x, y: -(x+32.2)*0.353-(y+247.9)*0.936                                                            # 东楼的纵向坐标：0（北端）→ 约 50（南端）
        wU = lambda x, y: (x+93.5)*0.932-(y+285.6)*0.362                                                             # 西翼斜段沿南墙的里程
        B = 11.0; flat = lambda c: (("in", 1, c[2]) if False else c[2]) if c is not None and c[0] == "in" else c          # 斜墙上不做退进，只上色（否则阶梯状的墙会漏空）
        for b in HW_BLD:
            if b["hw_src"] != 16821687: continue
            P = b["poly"]; bx0, bx1, by0, by1 = bbox(P); cells = raster_s(P, s); cx, cy = (bx0+bx1)/2, (by0+by1)/2
            if not cells: continue
            if bx1-bx0 > 60 and cy > -230:                                                                          # 北楼（东头向南拐出一段）
                def en(x, y, z, dx, dy):
                    if dy > 0 and -62 <= x < -58.5: return ("in", 2, H3_("#7d8790") if z % FL < 0.7 else GLM)              # 旗墙旁一条通高玻璃楼梯
                    if dx < 0 and x < -114: return WALL if not (212 < -y < 216) else ("in", 2, GLM if z % FL > 0.7 else WAL2)
                    return elec(x if dy else y, z)
                shell(cells, B, 20.0, en, lambda x, y: RF)
                pv(-113, -84, [-224.5, -221.0, -217.0, -213.5, -210.0], B+20.0); pv(-82, -63, [-224.5, -221.0, -217.0, -213.5, -210.0], B+20.0)      # 屋面两大片光伏，中间一道走道；东头向南再两片 [V08 t12、t32]
                pv(-69, -59.5, [-239.5, -236.0, -232.5, -229.0], B+20.0); pv(-57.5, -49, [-229.0, -225.5, -222.0, -218.5, -215.0, -211.5], B+20.0)
                box(-61.0, -60.0, -213.0, -202.0, B-1, B+25.5, H3_("#b9c0c7"))                                         # 高出屋面约 5 m 的灰白旗墙，南北向立着，北边伸出墙面 1 m [V08 t12、t32、t72]
                box(-52.0, -48.5, -241.0, -237.5, B+20.0, B+23.0, H3_("#7fb2e0"), H3_("#e9eef2")); box(-57.5, -53.0, -241.0, -238.5, B+20, B+21.5, H3_("#9a5a4c"))    # 屋面南端的浅蓝白小亭和旁边红褐色小棚 [V08 t12、t76]
                for q, x in enumerate((-53.0, -51.0, -49.5)): box(x, x+1.0, -205.0, -204.5, B+20.5, B+22.0, H3_("#2f55b5"))                                         # 东头朝北女儿墙上三个蓝色大字（看不清，只做色块）[V08 t32]
            elif cx > -45 and cy > -230:                                                                            # 弧形柱廊：高约 4 层处一道白色弧形横梁，下面细柱 [V08 t12、t32、t76]
                for (i, j) in cells:
                    x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s; an = math.degrees(math.atan2(y+205, x+14)); col = an % 9.0 < 1.6
                    for k in range(int((B-1)/s), int((B+15.5)/s)):
                        z = k*s-B
                        if z >= 12.8 or col: D[(i, j, k)] = PAR if z >= 15 else WHT
            elif cy > -236 or bx1 < -95:                                                                            # 西侧连楼：3 层，平屋面 [V08 t32 右下、卫星图]
                shell(cells, B, 12.0, lambda x, y, z, dx, dy: elec(x if dy else y, min(z, 11.6)) if z < 11.0 else WALL, lambda x, y: H3_("#b1a395"))
            else:                                                                                                   # 南楼：西翼（平行于路，斜着向东南）+ 东楼（转 20°）
                E_ = [c for c in cells if eT(X0+(c[0]+0.5)*s, Y0+(c[1]+0.5)*s) >= 0]; W_ = [c for c in cells if c not in set(E_)]
                def wsw(x, y, z, dx, dy):
                    u = wU(x, y)
                    if dy < 0 and 34 <= u < 40: return H3_("#93a2ae") if z % FL < 0.6 else H3_("#6d7d88") if u % 2 < 0.4 else GLM      # 通高玻璃楼梯 [V08 t76 放大]
                    if dy < 0 and u >= 40: return flat(deepw(u-0.5, z))                                                # 楼梯以东 8 列 × 4–5 排深窗
                    c = elec(u if dy else y, z); return c if x < -94 else flat(c)
                shell(W_, B, 20.0, wsw, lambda x, y: RF)
                def ese(x, y, z, dx, dy):
                    t, u = eT(x, y), eS(x, y)
                    if dy < 0 and u > 38: return WALL                                                                  # 南端实墙 [V08 t76]
                    if u < 6 and dy > 0: return H3_("#3b4852") if t % 3.5 > 1.4 and 0.8 < z % FL < 3.0 and z < 19 and t > 11 else WALL        # 北端：半边实墙半边窗 [V08 t32]
                    if t > 15 and 6 < u < 16 and z < 4.5: return GLM if t % 1.5 > 0.4 or z % 1.5 > 0.4 else WHT           # 朝路一侧的玻璃门厅 [V07 t188]
                    return flat(deepw(u, z))
                shell(E_, B, 20.0, ese, lambda x, y: H3_("#77706a") if (int(x*2)*7+int(y*2)*3) % 11 else H3_("#6b655f"))
                okw = lambda x, y: x < -46 and (x < -93.5 and y > -283 or x >= -93.5 and wU(x, y) >= 0 and (y+285.6)+(x+93.5)*0.389 > 3.0) and ((y+262.9)+(x+89.2)*0.389 < -4.5 if x > -89.2 else y < -267.5) and not 28 < wU(x, y) < 29.5
                pv(-116, -46, [y_*1.0 for y_ in range(-300, -264, 4)], B+20.0, ok=okw)                                 # 西翼屋面光伏，按屋面形状铺满 [V08 t72、t76]
                pv(-34, -24, [-297.0, -293.5], B+20.0); pv(-31, -25, [-277.5], B+20.0, dep=1.5)                          # 东楼只有南端一小片和中间两窄条 [V08 t76 放大、卫星图]
                box(-42.0, -35.0, -288.5, -283.0, B+20, B+23.5, H3_("#8f8c89"), H3_("#807b76")); box(-38.0, -36.5, -290.5, -289.0, B+20, B+22, H3_("#e9ebed")); box(-41.0, -38.5, -290.5, -289.0, B+20, B+22, H3_("#33363b"))   # 楼梯间盒子 + 黑、白两台空调机组 [V08 t76]
                for (x, y0_) in ((-104.0, -272.0), (-98.5, -272.0)): box(x, x+1.0, y0_, y0_+10.0, B-1, B+25.0, H3_("#b9c0c7"))     # 西端楼梯两侧的两片旗墙，高出屋面约 5 m [V08 t32 右、t72 左]
                wx, wy, wz = -22.0, -263.5, B+20                                                                      # 屋顶小风力发电机：约 7 m 高的杆，三片白色叶片 [V08 t12、t72、t76]
                for k in range(int(wz/s), int((wz+7)/s)): D[IJ(wx, wy)+(k,)] = H3_("#e6e9ec")
                for d in (90, 210, 330):
                    for q in range(1, 8): D[IJ(wx+0.4*q*math.cos(math.radians(d)), wy)+(int(round((wz+7+0.4*q*math.sin(math.radians(d)))/s)),)] = H3_("#f4f6f8")
                # 南端转角的玻璃楼梯盒（比屋面低一层半）[V08 t76 放大]
                shell([c for c in rect(-42.5, -36.5, -305.5, -300.0) if c not in set(cells)], B, 15.5, lambda x, y, z, dx, dy: H3_("#93a2ae") if z % FL < 0.6 else GLM, lambda x, y: RF, par=0.5)
        # 北楼东头与南楼东楼之间的三层玻璃连接体（OSM 没有，按 V08 t12、卫星图补；尺寸估）
        J = raster_s([(-62.0, -241.6), (-47.6, -241.6), (-35.0, -252.0), (-38.0, -260.0), (-50.0, -252.0), (-62.0, -250.0)], s)
        shell(J, B, 12.0, lambda x, y, z, dx, dy: WALL if z % FL < 0.9 or (x*1.0+y) % 3.0 < 0.5 or z > 11.2 else GLM, lambda x, y: H3_("#b1a395"))
        fine_mesh(D, s, "汇文楼机械楼电气楼")
        # ------------------------------------------------ 树、车、车棚 ------------------------------------------------
        TR = {}; keep = E_TREEPAL["camphor"]; pals = (keep, ("#5f8f2b", "#74a235", "#88b53f"), ("#4b8230", "#5b9437", "#6ca63e"), ("#6f9a2e", "#86ae3a", "#9bc04a"))
        for n_, (x, y, h, r) in enumerate(HW_TREES): E_TREEPAL["camphor"] = pals[(int(x*3.1)+int(y*5.3)) % 4]; E_tree(TR, s, x, y, "camphor", h, r, n_, "汇文楼一带香樟")
        E_TREEPAL["camphor"] = keep; fine_mesh(TR, s, "汇文楼一带树木")
        CA = {}; sc = 0.2; W, Bl, K, S_, R = "#eef0f2", "#2f5fa8", "#23262b", "#b9bec4", "#a8322e"
        def car(x, y, along_y, col):
            if not E_inbox(x, y, 4): return
            kg = int(round(E_gz(x, y)/sc)); i0, j0 = int((x-X0)/sc), int((y-Y0)/sc)
            for a in range(-11, 11):
                for b_ in range(-4, 5):
                    i, j = (i0+b_, j0+a) if along_y else (i0+a, j0+b_)
                    for k in range(1, 7):
                        cab = k >= 4
                        if cab and not (-6 <= a <= 5 and abs(b_) <= 3): continue
                        CA[(i, j, kg+k-1)] = H3_("#1b1c1f") if k == 1 else H3_("#20262e", 1) if cab and k < 6 else H3_(col)
        cs_ = (W, K, S_, W, Bl, W, R, S_)
        for q, (x, y) in enumerate(E_along([(-27, -58), (-23, -42), (-20.8, -12)], 5.6, 1.0, -2.4)): car(x, y, True, cs_[(q*3+1) % 8])        # 凤鸣路西边沿路停的一排车 [V08 t9、t10、卫星图]
        for q, (x, y) in enumerate(((-33.4, -84), (-31.6, -78.5), (-36.8, -96), (-38.0, -101.5), (-20.8, 14), (-21.3, 20))): car(x, y, True, cs_[q])
        for q in range(15):
            if q % 5 != 3: car(-137+q*2.8, 50.0, True, cs_[(q*5) % 8])                                                # 机械楼南侧停车带 [卫星图]
        for q in range(7):
            if q != 3: car(-75+q*2.8, 50.0, True, cs_[(q*3+2) % 8])
        for q in range(12):
            if q % 4 != 2: car(-137+q*3.0, -95.5, True, cs_[(q*7) % 8])                                               # 停车院南边一排、北边零星 [V08 t60、卫星图]
            if q in (1, 4, 5, 8): car(-137+q*3.0, -75.6, True, cs_[(q*3) % 8])
        car(-76, 112, True, W); car(-73, 112, True, S_)
        for (x0, x1, y0, y1) in ((-121.0, -111.0, -72.5, -69.5), (-108.0, -99.5, -101.5, -98.0), (-66.0, -52.0, -181.0, -178.0)):              # 白色平顶车棚 [V08 t60 两处、t12 一处]
            if not E_inbox(x0, y0, 4): continue
            kg = int(round(E_gz((x0+x1)/2, (y0+y1)/2)/sc))
            for i in range(int((x0-X0)/sc), int((x1-X0)/sc)):
                for j in range(int((y0-Y0)/sc), int((y1-Y0)/sc)):
                    CA[(i, j, kg+13)] = H3_("#f1f1ee")
                    if (i % 15 == 0) and (j % 14 == 0):
                        for k in range(13): CA[(i, j, kg+k)] = H3_("#9aa0a6")
        for k in range(int(mz/sc), int((mz+26)/sc)):                                                                # 桅杆：0.2 米格，下半段 0.4 m 见方、上半段单杆
            for a, b_ in (((0, 0), (1, 1), (0, 1), (1, 0)) if k*sc < mz+14 else ((0, 0),)): CA[(int((mx-X0)/sc)+a, int((my-Y0)/sc)+b_, k)] = H3_("#d3d8de") if k % 10 < 7 else H3_("#aeb6bf")
        fine_mesh(CA, sc, "汇文楼一带车辆车棚")
        E_report("汇文楼一带"); del E_SKIP[:]; del E_NEARLOG[:]
    hw_build()
