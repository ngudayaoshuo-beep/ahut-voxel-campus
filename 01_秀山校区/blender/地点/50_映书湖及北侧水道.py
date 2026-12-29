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
# 映书湖及北侧水道：水面订正、中轴步道（花坛、行道树）、西岸树与亲水平台、北岸毛石挡墙、石拱桥、I♥AHUT
# 依据：参考/地点依据/映书湖及北侧水道/依据.md 与参考帧；第三轮核对清单 参考/核对_第三轮/映书湖及北侧水道.md（"核N"= 清单第 N 条）
# 东北岸的弧形亲水步道、矮桩、三层台地（核4）与图书馆广场连成一体，做在 52_图书馆.py 里。
# ===============================================================================================================
if PHASE == "early":
    WK_D = (-0.3378, -0.9412); WK_N = (0.9412, -0.3378); WK_O = (60.6+17.5*WK_N[0], -163.0+17.5*WK_N[1])        # 中轴步道坐标：见 52_图书馆.py
    def wk_sl(x, y): dx, dy = x-WK_O[0], y-WK_O[1]; return dx*WK_D[0]+dy*WK_D[1], dx*WK_N[0]+dy*WK_N[1]
    def wk_xy(s_, l_): return WK_O[0]+WK_D[0]*s_+WK_N[0]*l_, WK_O[1]+WK_D[1]*s_+WK_N[1]*l_
    LAKE_BEDS = (17.5, 34.8, 66.1, 83.9)                                                                         # 中轴上 4 个方花坛中心的 s（卫星图量取；最北那个带卧石的长花坛在图书馆模块）
    LAKE_SEND = 92.0
    def lake_fix_water():
        """核2、核5：OSM"映书湖"主轮廓里带着两段地面上并不存在的水：
           ① 横穿中轴步道、把主湖和东侧小池连起来的一条带（顶点 (48.4,-197)→(79.4,-207.5) 与 (73.1,-226.6)→(42,-214.8)）
              —— 卫星图、V08 t17、V08 t76 里步道铺装是连续的；这里把轮廓拆成"主湖"和"东侧小池"两块。
           ② 穿过慧中路的 3.4 m 宽细水道（x 14.4–17.8，y 22–61）—— 卫星图上是树林和路，没有明水；这里把这两个顶点去掉。"""
        near = lambda P, q: min(range(len(P)), key=lambda k: math.hypot(P[k][0]-q[0], P[k][1]-q[1]))
        for w in list(sd["water"]):
            P = w.get("poly")
            if not P or w.get("name") != "映书湖" or len(P) < 100: continue
            cs_ = raster(P)                                                                                      # 记下拆分前通用流程会取的水面高度，拆分后仍用它（否则水面会抬高 1 m、镜头离水面更近）
            if cs_: globals()["LAKE_LVL"] = int(np.percentile(G[np.array([c[0] for c in cs_]), np.array([c[1] for c in cs_])], 25))
            P = [tuple(p) for p in P if not (13.5 < p[0] < 18.5 and 55 < p[1] < 62)]                             # ②
            if math.hypot(P[0][0]-P[-1][0], P[0][1]-P[-1][1]) < 0.01: P = P[:-1]
            ia, ib = near(P, (3.5, -65.6)), near(P, (14.8, -67.4))
            if ia < ib and all(p[1] > -68 for p in P[ia:ib+1]): P = P[:ia]+LAKE_NARM+P[ib+1:]; print("[A6·映书湖] 北侧水道加宽到卫星图的宽度")   # 第六轮：OSM 这段只有 8–10 m 宽，卫星图和 V08 t10 里是 14–17 m，北端圆头收在 y≈19
            a, b, c, d = near(P, (48.4, -197.0)), near(P, (79.4, -207.5)), near(P, (73.1, -226.6)), near(P, (42.0, -214.8))
            ok = all(math.hypot(P[k][0]-q[0], P[k][1]-q[1]) < 3 for k, q in ((a, (48.4, -197.0)), (b, (79.4, -207.5)), (c, (73.1, -226.6)), (d, (42.0, -214.8)))) and a < b < c < d
            if ok:
                w["poly"] = P[:a+1] + P[d:]                                                                      # 主湖：东岸直接从 (48.4,-197) 连到 (42,-214.8)
                sd["water"].append({"id": 9_050_001, "name": "映书湖东侧小池", "poly": P[b:c+1]})
                print("[E组·映书湖] 水面轮廓已拆分：主湖", len(w["poly"]), "点，小池", c-b+1, "点")
            else:
                w["poly"] = P; print("[E组·映书湖] 没找到连接带的四个顶点，水面未拆分")
        for w in sd["water"]:                                                                                  # 慧中路以北那一段也按卫星图水边重描（北头的池子 OSM 只画了一半）
            if w.get("name") == "映书湖" and w.get("poly") and max(p[1] for p in w["poly"]) > 150: w["poly"] = list(LAKE_NPOND)
    LAKE_LVL = None
    LAKE_NARM = [(-3.5, -65.6), (-4.0, -58.0), (-1.5, -48.0), (1.5, -40.0), (3.5, -32.0), (4.0, -26.0), (2.5, -19.0), (0.5, -12.0), (-0.8, -4.0), (-1.0, 3.0), (0.0, 9.0), (2.5, 14.5), (6.5, 18.0), (11.5, 19.2),
                 (15.8, 18.0), (17.2, 13.0), (16.5, 7.0), (15.2, 1.0), (14.9, -5.0), (15.0, -10.0), (16.0, -17.0), (17.6, -24.0), (18.6, -31.0), (19.0, -38.0), (18.2, -44.0), (17.0, -50.0), (16.3, -57.0), (16.2, -67.4)]
    LAKE_NPOND = [(-26, 199), (-10, 200), (-8, 192), (-6, 183), (-4, 178), (-7, 171), (2, 165), (7, 158), (10, 150), (10, 140), (7, 131), (5, 122), (4, 112), (4, 103), (6, 95), (10, 87), (16, 81), (24, 78), (31, 74), (33, 66), (30, 60), (20, 56), (10, 57),
                  (3, 62), (-2, 70), (-5, 80), (-6, 92), (-7, 105), (-7, 118), (-5, 128), (-2, 137), (-1, 148), (-3, 156), (-8, 163), (-14, 168), (-24, 173), (-33, 177), (-36, 185), (-32, 194)]
    LAKE_EPATH = [(28.0, 27.0), (25.5, 16.0), (21.5, 7.0), (19.6, -2.0), (19.6, -15.0), (21.6, -30.0), (24.0, -43.0), (27.5, -54.0)]     # 水道东岸小路 [卫星图、V08 t10]
    lake_fix_water()
    trees[:] = [t for t in trees if not (-5 < wk_sl(t[0], t[1])[0] < LAKE_SEND+2 and abs(wk_sl(t[0], t[1])[1]) < 17)]   # 中轴步道上的树由本模块按素材重排
    def lake_north_trees():
        """核1：北侧水道两岸成片的树 [V08 t8、卫星图]。沿 OSM 北段水面轮廓外 5 m，每约 9 m 一棵中等乔木（棵数为估）。"""
        P = next((w["poly"] for w in sd["water"] if w.get("name") == "映书湖" and w.get("poly") and max(p[1] for p in w["poly"]) > 150), None)
        if not P: return
        ar = sum(P[k][0]*P[(k+1) % len(P)][1] - P[(k+1) % len(P)][0]*P[k][1] for k in range(len(P)))
        pts = E_along(list(P)+[P[0]], 9.0, 2.0, -5.0 if ar > 0 else 5.0); n_ = 0
        for (x, y) in pts:
            if E_poly_in(x, y, P) or not (62 < y < 200): continue
            if any(E_poly_in(x, y, b["poly"]) for b in sd["buildings"]): continue
            continue                                                                                           # 第六轮：这一段的树改在 fine 阶段逐棵种
            trees.append([x, y, 1]); n_ += 1
        print("[E组·映书湖] 北侧水道岸边补树", n_)
    lake_north_trees()
    trees[:] = [t for t in trees if not (-62 < t[0] < 36 and -58 < t[1] < 207 and not (t[0] > 13 and t[1] > 100))]   # 两岸的树由本模块按素材重排
if PHASE in ("ground", "ground05"):
    def lake_ground():
        if PHASE == "ground" and globals().get("LAKE_LVL") is not None:
            a0, a1, b0, b1 = max(0, int(-30-X0)), min(NX, int(112-X0)), max(0, int(-263-Y0)), min(NY, int(24-Y0))
            if a1 > a0 and b1 > b0: G[a0:a1, b0:b1][WATER[a0:a1, b0:b1]] = LAKE_LVL
        WLV = 10.0
        for (i_, j_) in ((int(20-X0), int(-150-Y0)), (int(10-X0), int(-120-Y0))):
            if inb(i_, j_) and WATER[i_, j_]: WLV = float(G[i_, j_]+1)
        WK = WLV + 0.5; globals()["LAKE_WK"] = WK
        dw = E_dwater(-45, -265, 100, -50); hx = hexc
        C_PAV, C_STRIPE, C_CURB, C_BED, C_GRASS, C_DECK, C_STONE, C_SLAB = hx("#c1b6b0"), hx("#d6cdc6"), hx("#a9a29c"), hx("#2f6a2c"), hx("#5ca03e"), hx("#b8ab9c"), hx("#9a887e"), hx("#eeeeec"); C_STONE2 = hx("#877569")
        def gfn(x, y):
            s_, l_ = wk_sl(x, y)
            # ---- 中轴步道（核2、核3）：浅灰花岗岩 #c1b6b0，宽约 23 m，每约 6.2 m 一道横向浅色分格带；中线上 4 个约 8.5×10.5 m 的方花坛 [卫星图、V08 t17、V08 t76]
            if -4.2 < s_ <= LAKE_SEND and abs(l_) <= 11.5:
                for sc in LAKE_BEDS:
                    if abs(s_-sc) <= 5.25 and abs(l_) <= 4.25:
                        return (C_CURB if (abs(s_-sc) > 4.75 or abs(l_) > 3.75) else C_BED, WK+0.5)
                return (C_STRIPE if (s_ % 6.2) < 1.0 else C_PAV, WK)
            if -27 < s_ <= LAKE_SEND and 11.5 < abs(l_) <= (19.0 if l_ < 0 else 15.5): return (C_GRASS, WK)   # 步道两侧种行道树的草带（西侧一直到湖边）
            if x < 3 and -212 < y < -143:                                                                        # ---- 西岸折线亲水平台（核9）：沿 OSM 岸线三个折角，宽约 6 m 的平整台面 [卫星图、V08 t1 右侧]
                w = dw(x, y)
                if w <= 6.0: return (C_DECK, WK)
            if 10 < x < 36 and -97 < y < -58:                                                                    # ---- 北岸毛石挡墙（核9）：桥东头到弧形步道起点，高约 2 m 的直立毛石墙 [V03 t14、V03 t18]
                a, b = x-LAKE_PLZ[0], y-LAKE_PLZ[1]
                th = math.degrees(math.atan2(-(a*LAKE_U[0]+b*LAKE_U[1]), a*LAKE_N[0]+b*LAKE_N[1]))
                if th > 86.0 or y > -85:
                    w = dw(x, y)
                    if w <= 1.2: return (C_STONE if (int(x*2)+int(y*2)) % 3 else C_STONE2, WLV+2.0)
                    if w <= 6.0 and E_gz(x, y) < WLV+2.0: return (None, WLV+2.0)
            if -34.5 < x < -29.0 and -160.5 < y < -149.5: return (C_SLAB if (-31.6 < x < -30.4 and -159.8 < y < -150.4) else C_GRASS, None)   # I♥AHUT：立在草地上，下面一条白色薄底板（核8）[V08 t1]
            return None
        n_ = E_apply(gfn, -45, -265, 110, -50)
        print(f"[E组·映书湖] 地面 {PHASE}: {n_} 格")
    def lake_north_ground():
        """第六轮：北侧水道两岸与慧中路以北那段水边的地面。原来是卫星影像分类出来的灰一块绿一块。"""
        hx = hexc; WLV = LAKE_WK-0.5; dw = E_dwater(-40, -64, 60, 42, 60); road = globals().get("HW_ROAD") or [(-29, -70), (-27, -58), (-23, -42), (-20, 7), (-22, 42), (-33, 102), (-54, 178), (-60, 214)]
        C1, C2, C3, C4, ST1, ST2, PTH, CONC = hx("#7d9a3e"), hx("#8f9a48"), hx("#a08f56"), hx("#5f9238"), hx("#9a8a74"), hx("#857663"), hx("#cbbfa8"), hx("#bdb5a8")
        foot = [(r["line"], 1.0) for r in sd["roads"] if r["line"] and r["kind"] == "footway" and any(-60 < q[0] < 40 and 45 < q[1] < 215 for q in r["line"])]
        def grass(x, y): v = math.sin(x*0.27+1.3*math.sin(y*0.15))+math.sin(y*0.29+1.1*math.sin(x*0.25)); return C3 if v > 0.95 else C2 if v > 0.2 else C1 if v > -0.7 else C4     # 黄绿草地夹枯黄 [V08 t10、t23]
        def gfn(x, y):
            ez = float(E[min(max(int(math.floor(x-X0)), 0), NX-1), min(max(int(math.floor(y-Y0)), 0), NY-1)])+0.5
            if y > 47:                                                                                         # 慧中路以北
                d_, sg_, _ = E_pdist(x, y, road)
                if sg_ > 0 or d_ < 3.6 or x > 11.5: return None                                                  # road 自南向北，左手侧 = 西
                if -30 < x < -7 and 199 <= y < 207: return (hx("#d8bd7d"), None)                                    # 北头池边一片浅黄色铺地 [卫星图]
                if any(E_pdist(x, y, L_)[0] < w_ for L_, w_ in foot): return (PTH, None)
                return (grass(x, y), None)
            d_, sg_, _ = E_pdist(x, y, road)
            if sg_ > 0 or d_ < 3.6: return None
            if y > 37.5 or (y > 30 and x > 24): return None
            if y > 31 and x > -14: return (CONC, None)                                                         # 慧中路南侧停车带 [卫星图、V08 t10 右下]
            w = dw(x, y); west = x < 8
            if y < -52 and west and -64 < y < -56: return (CONC, None) if x < -4.5 else None                     # 桥头到路边的铺装 [V08 t10]
            if y < -56: return None
            if west or y > 19.5:
                if w <= 1.2: return (ST1 if (int(x*2)+int(y*2)) % 3 else ST2, WLV+1.5)                             # 西岸是一道毛石驳岸 [V08 t10]
                z = min(ez, WLV+1.5+(w-1.2)*0.22)
                if 6.0 <= d_ < 7.6 and y < 24: return (PTH, None)                                                  # 路东侧行道树外一条窄步道 [卫星图]
                return (grass(x, y), math.floor(z*2)/2 if d_ > 6 else None)
            if x > 36: return None
            z = math.floor(min(ez, WLV+0.5+w*0.25)*2)/2
            if E_pdist(x, y, LAKE_EPATH)[0] < 1.2: return (PTH, z)
            if w <= 0.6: return (ST2, WLV+0.5)
            if x > 30 and y < -19: return None
            return (grass(x, y), z)
        n_ = E_apply(gfn, -62, -64, 40, 212); print(f"[A6·映书湖] 北侧水道两岸地面 {PHASE}: {n_} 格")
    LAKE_U = (0.9538, -0.3004); LAKE_N = (-0.3004, -0.9538); LAKE_PLZ = (41.0+LAKE_U[0]*66.58+LAKE_N[0]*20.5, -72.0+LAKE_U[1]*66.58+LAKE_N[1]*20.5)   # 图书馆广场圆心（同 52 模块）
    lake_ground(); lake_north_ground()
if PHASE == "fine":
    def lake_build():
        H3_ = H3; WK = LAKE_WK
        # ====================== I♥AHUT（依据.md 第 5 节；OSM 位置；核8）======================
        SIGN = {}; s = 0.2
        GLY = {"I": ["XXXX", "XXXX", ".XX.", ".XX.", ".XX.", ".XX.", "XXXX", "XXXX"],
               "A": ["..XX..", "..XX..", ".XXXX.", ".X..X.", "XX..XX", "XXXXXX", "XX..XX", "XX..XX"],
               "H": ["XX..XX"]*3 + ["XXXXXX"]*2 + ["XX..XX"]*3, "U": ["XX..XX"]*6 + ["XXXXXX", ".XXXX."], "T": ["XXXXXX"]*2 + ["..XX.."]*6,
               "♥": [".XX...XX.", "XXXX.XXXX", "XXXXXXXXX", "XXXXXXXXX", "XXXXXXXXX", ".XXXXXXX.", "..XXXXX..", "...XXX...", "....X...."]}
        yy = -155.0 + 4.2; xs_ = -31.0                                  # 南北向一字排开，正面朝西，自北向南 I ♥ A H U T，总长约 8.2 m，字高约 1.6 m
        if E_inbox(xs_, -155.0, 8):
            kg = int(round(E_gz(xs_, -155.0)/s))
            for ch in "I♥AHUT":
                g_ = GLY[ch]; col = H3_("#e02020") if ch == "♥" else H3_("#f4f4f4")
                for r_, rowp in enumerate(g_):
                    for c_, v_ in enumerate(rowp):
                        if v_ == "X":
                            for t_ in (0, 1): SIGN[(int(math.floor((xs_-X0)/s))+t_, int(math.floor((yy-Y0)/s))-c_, kg + len(g_)-1-r_)] = col
                yy -= (len(g_[0])+1)*s
            # 字背后（东侧）紧贴一排修剪整齐的绿篱：高约 1.2 m、宽约 1 m，绿带红梢 [V08 t1]
            for i in range(int(math.floor((-30.2-X0)/s)), int(math.floor((-29.2-X0)/s))):
                for j in range(int(math.floor((-160.0-Y0)/s)), int(math.floor((-150.0-Y0)/s))):
                    for k in range(0, 6):
                        if i in (int(math.floor((-30.2-X0)/s)), int(math.floor((-29.2-X0)/s))-1) or k == 5 or j % 50 in (0, 49):
                            SIGN[(i, j, kg+k)] = H3_("#7a4a35") if (k == 5 and (i*7+j*3) % 5 == 0) else H3_("#3f6b2f") if (i+j+k) % 3 else H3_("#35602a")
            # "I"后面一根灰色庭院灯（高约 3.6 m，估）[V08 t1]
            li, lj = int(math.floor((-30.6-X0)/s)), int(math.floor((-151.6-Y0)/s))
            for k in range(0, 18): SIGN[(li, lj, kg+k)] = H3_("#8a8f96")
            for a in (-1, 0, 1):
                for b in (-1, 0, 1): SIGN[(li+a, lj+b, kg+18)] = H3_("#e8e6da", 3); SIGN[(li+a, lj+b, kg+19)] = H3_("#6f747a")
        fine_mesh(SIGN, s, "I♥AHUT")
        # ====================== 映书湖北端石拱桥（依据.md 第 3 节；位置 = OSM 人行桥；核7）======================
        # 单孔小圆拱：拱跨约 5.6 m，只占桥长的约 1/4（V03 t18 像素比 150/630）；拱两侧是大面积毛石实墙 #917f75；桥面微拱；
        # 两侧白色石栏杆 = 望柱（每约 1.9 m 一根，每侧约 12 格）+ 上扶手 + 下槛，中间镂空；桥宽约 3.5 m（估）
        AB = {}; s = 0.2
        bA, bB = (20.0, -61.0), (-5.5, -60.0); bL = math.hypot(bB[0]-bA[0], bB[1]-bA[1]); bu = ((bB[0]-bA[0])/bL, (bB[1]-bA[1])/bL); bn = (-bu[1], bu[0])
        if E_inbox(8.0, -60.5, 14):
            kw = int(round(LIB_WLV_/s))
            for i in range(int(math.floor((-7-X0)/s)), int(math.floor((22-X0)/s))+1):
                for j in range(int(math.floor((-64-Y0)/s)), int(math.floor((-57-Y0)/s))+1):
                    x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s; tt = (x-bA[0])*bu[0]+(y-bA[1])*bu[1]; w_ = (x-bA[0])*bn[0]+(y-bA[1])*bn[1]
                    if not (0 <= tt <= bL and abs(w_) <= 1.9): continue
                    deck = 2.0 + 0.9*(1-(2*tt/bL-1)**2); kd = kw + int(round(deck/s)); post = (tt % 1.9) < 0.2   # 桥面高出水面约 2–2.9 m（估，V03 t18）
                    for k in range(kw-4, kd):
                        if math.hypot(tt-bL/2, (k-kw+0.5)*s + 0.4) < 2.8: continue                             # 拱洞：圆拱，拱顶高出水面约 2.4 m
                        AB[(i, j, k)] = H3_("#917f75") if (i*3+j*7+k*5) % 6 else H3_("#7d6c63")
                    if abs(w_) >= 1.6:
                        for k in range(kd, kd+(6 if post else 5)):
                            if post or k == kd or k == kd+4: AB[(i, j, k)] = H3_("#f0f0ee")
        fine_mesh(AB, s, "映书湖石拱桥")
        # ====================== 西岸亲水平台边的橙色木桩（核9）：沿台面临水一边，间距约 2.5 m（借用东北岸矮桩的间距，估）[V08 t1 右侧] ======================
        PO = {}
        dw = E_dwater(-45, -265, 100, -50); last = None
        for y10 in range(-2110, -1440, 2):
            y = y10/10.0
            for x10 in range(30, -400, -2):
                x = x10/10.0
                if dw(x, y) > 0.3 and dw(x, y) < 0.9:
                    if last is None or math.hypot(x-last[0], y-last[1]) >= 2.5:
                        last = (x, y); i, j = int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s)); kg = int(round(E_gz(x, y)/s))
                        if E_inbox(x, y, 2):
                            for k in range(0, 4): PO[(i, j, kg+k)] = H3_("#c9722e")
                    break
        fine_mesh(PO, s, "西岸木桩")
        # ====================== 树（0.5 米格）======================
        TR = {}; s = 0.5
        # 中轴步道两侧各一排修成柱形的行道树（核3）：间距约 6 m、高约 7 m、冠径约 4 m [V08 t17、V08 t76、卫星图]；离镜头路线不足 4.5 m 的不放
        n_ = 0
        for sg in (-1, 1):
            s_ = -21.0
            while s_ <= LAKE_SEND:
                x, y = wk_xy(s_, sg*13.8); E_TREEPAL["camphor"] = (("#6f9a2e", "#86ae3a", "#9bc04a"), ("#7fa234", "#93b53e", "#a7c64e"), ("#5f8f2b", "#74a235", "#88b53f"))[n_ % 3]
                E_tree(TR, s, x, y, "camphor", 6.6+(n_ % 3)*0.4, 2.7, n_, "中轴行道树", clr=7.0); n_ += 1; s_ += 5.2      # 第六轮：不是修剪成柱形，是一棵挨一棵的黄绿色圆冠 [V08 t17、t77、V03 t16]
        E_TREEPAL["camphor"] = ("#2f6b2a", "#3c7d2f", "#4b8f36")
        # 中轴方花坛里的灌木和小树 [V08 t17：每个花坛里一丛丛黄绿色小树/灌木]
        for q, sc in enumerate(LAKE_BEDS):
            for n_, (ds, dl, kind, h, r) in enumerate(((-2.6, -1.8, "shrub", 1.2, 1.4), (-2.6, 1.8, "ginkgo", 3.6, 1.0), (0.0, 0.0, "ginkgo", 4.2, 1.1), (0.2, -2.2, "shrub", 1.0, 1.2),
                                                        (0.3, 2.2, "shrub", 1.2, 1.3), (2.7, -1.7, "ginkgo", 3.4, 1.0), (2.7, 1.7, "shrub", 1.2, 1.4))):
                x, y = wk_xy(sc+ds, dl); E_tree(TR, s, x, y, kind, h, r, q*10+n_, "中轴花坛植物")
        # 西岸（核1）：水边一排垂柳（高 8–10 m）+ 路东侧一排香樟 [V03 t18、V08 t1、V08 t12、卫星图]；位置按卫星图，间距为估
        SHORE = [(3.5, -65.6), (-2.0, -76.5), (-13.6, -99.6), (-19.5, -113.6), (-24.0, -130.0), (-26.3, -145.3)]          # OSM 西岸线（自北向南）
        for n_, (x, y) in enumerate(E_along(SHORE, 9.0, 6.0, -5.0)): E_tree(TR, s, x, y, "willow", 8.5+(n_ % 3)*0.7, 3.4, n_, "西岸垂柳")
        for n_, (x, y) in enumerate(((-31.5, -147.0), (-29.0, -166.0), (-25.5, -178.0), (-22.5, -189.0), (-19.0, -200.0), (-14.0, -211.0))):   # 亲水平台背后的垂柳（卫星图树冠位置；I♥AHUT 正后方按 V08 t1 留空）
            E_tree(TR, s, x, y, "willow", 8.5+(n_ % 2), 3.2, n_, "西岸平台后垂柳")
        ROAD = [(-28.0, -60.0), (-35.5, -88.0), (-42.0, -108.0), (-44.0, -140.0), (-40.5, -170.0), (-30.0, -205.0)]         # OSM 西岸道路中线
        for n_, (x, y) in enumerate(E_along(ROAD, 7.0, 12.0, 6.0)): E_tree(TR, s, x, y, "camphor", 7.5+(n_ % 3)*0.6, 2.6, n_, "西岸路东香樟")
        # 石拱桥两端各 2 棵垂柳 [V03 t18]
        for n_, (x, y) in enumerate(((-9.0, -55.0), (-9.5, -65.5), (24.0, -56.5), (25.5, -65.5))): E_tree(TR, s, x, y, "willow", 9.0, 3.4, n_, "桥头垂柳")
        # 北侧水道两岸 [V08 t10 逐棵读、V08 t9、卫星图]：西岸一溜垂柳（南段四五棵挤在一起），东岸北头两三棵垂柳；凤鸣路东侧一排小行道树；东岸小路边香樟和球形灌木
        for n_, (x, y, h, r) in enumerate(((-6.0, -50.5, 9.0, 3.4), (-4.5, -45.5, 9.5, 3.6), (-3.0, -40.0, 9.0, 3.5), (-1.5, -35.0, 9.0, 3.4), (-1.5, -24.5, 8.5, 3.2), (-3.0, -13.0, 8.5, 3.3), (-4.8, -8.0, 9.0, 3.5), (-5.0, 2.5, 8.0, 3.0), (-6.5, 7.5, 7.0, 2.8),
                                           (-4.0, 13.5, 8.5, 3.3), (0.0, 19.5, 8.5, 3.3), (19.8, 13.5, 8.5, 3.2), (18.6, 8.0, 8.5, 3.2), (21.5, 18.5, 7.5, 2.8))): E_tree(TR, s, x, y, "willow", h, r, n_, "北侧水道垂柳")
        LR = globals().get("HW_ROAD") or [(-29, -70), (-27, -58), (-23, -42), (-20, 7), (-22, 42)]
        pal_ = E_TREEPAL["camphor"]; E_TREEPAL["camphor"] = ("#7fa234", "#93b53e", "#a7c64e")
        for n_, (x, y) in enumerate(E_along([q for q in LR if -72 < q[1] < 45], 5.6, 2.0, -5.0)):
            if y < 27 and not -64 < y < -55: E_tree(TR, s, x, y, "camphor", 5.4+(n_ % 3)*0.4, 2.1, n_, "凤鸣路东侧小行道树")
        for x in range(-12, 24, 6): E_tree(TR, s, x, 36.2, "camphor", 6.0, 2.2, x, "慧中路南侧行道树")
        E_TREEPAL["camphor"] = pal_
        for n_, (x, y, r) in enumerate(((24.5, -37, 3.2), (26.5, -27, 3.4), (25.5, -17, 3.4), (24.5, -7, 3.0), (27.0, 3, 3.4), (30.0, 12, 3.0), (31.5, 21, 2.8), (-11.0, -32, 2.6), (-12.0, -4, 2.4))):
            if all(math.hypot(x-t[0], y-t[1]) > 4.4 for t in globals().get("B53_TREES", [])): E_tree(TR, s, x, y, "camphor", 5.0+r, r, n_, "水道边香樟")
        for n_, (x, y) in enumerate(((18.0, -8), (18.2, -14), (18.3, -20), (20.0, -27), (21.5, -34), (22.0, -41), (18.0, -2), (-9, 24), (-6, 26), (-11, 27), (-8, 21), (24, 24), (22.5, 21), (-9.5, -56), (-13, -52), (-15.5, -50))): E_tree(TR, s, x, y, "ball", 1.5, 1.2, n_, "水道边球形灌木")
        for n_, (x, y) in enumerate(E_along([(24, 160), (13, 130), (10, 105), (16, 90), (24, 84)], 8.0, 3.0, 3.5)): E_tree(TR, s, x, y, "camphor", 7.5, 3.0, n_, "慧中路北水道东岸树")
        NP = LAKE_NPOND
        for n_, (x, y) in enumerate(E_along([(-1, 66), (-9, 90), (-10, 118), (-6, 135), (-5, 152), (-16, 172), (-36, 180)], 7.0, 2.0, 2.0)): E_tree(TR, s, x, y, "willow" if n_ % 3 else "camphor", 8.0, 3.1, n_, "慧中路北水道西岸树")
        for n_, (x, y) in enumerate(((-14, 60), (-20, 66), (-13, 74), (-22, 80), (-14, 88), (-24, 92), (-17, 101), (-27, 104), (-18, 112), (-28, 122), (-18, 126), (-33, 134), (-24, 140), (-14, 143), (-36, 148), (-22, 153), (-40, 160), (-30, 164), (-44, 172), (-9, 56), (-3, 53), (6, 51.5), (14, 51.5), (24, 52))):
            E_tree(TR, s, x, y, "camphor", 7.5+(n_ % 3)*0.7, 2.9+(n_ % 2)*0.5, n_, "慧中路北草坡上的树")                 # 草坡上零散的树 [V08 t6 右、V07 t188 远处、卫星图]，棵位按卫星图树冠读
        fine_mesh(TR, s, "映书湖树木")
        E_report("映书湖"); del E_SKIP[:]; del E_NEARLOG[:]
    def lake_sink():
        """原场景里的写实地面"地面_卫星影像"在水面附近比方块水面还高，会盖住加宽后的水道 → 把这一片顶点压低 6 m（只动已建场景里的这个物体）。"""
        o_ = bpy.data.objects.get("地面_卫星影像")
        if not o_: return
        mw = o_.matrix_world; n_ = 0
        for v in o_.data.vertices:
            p = mw @ v.co
            if -70 < p.x <= 30 and -75 < p.y < 225 or 30 < p.x < 50 and 50 <= p.y < 225: v.co.z -= 6.0; n_ += 1
        o_.data.update(); print("[A6·映书湖] 写实地面压低", n_, "个顶点")
    lake_sink()
    LIB_WLV_ = globals().get("LIB_WLV", 10.0)
    for (i_, j_) in ((int(20-X0), int(-150-Y0)), (int(10-X0), int(-120-Y0)), (int(8-X0), int(-58-Y0))):
        if inb(i_, j_) and WATER[i_, j_]: LIB_WLV_ = float(G[i_, j_]+1)
    lake_build()
