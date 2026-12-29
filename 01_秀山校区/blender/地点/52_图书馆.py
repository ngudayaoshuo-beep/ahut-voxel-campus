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
# 振华图书馆、馆前半圆广场、西侧三层弧形台地、下段台阶与刻石花坛
# 依据：参考/地点依据/图书馆/依据.md 与参考帧；第三轮核对清单 参考/核对_第三轮/图书馆.md（下面"核N"= 清单第 N 条）
# 尺寸换算（第三轮重新量的，均为"估"）：
#   · V08 t17 正俯视里中轴两个花坛中心相距 320 px，卫星图上同两个花坛相距 31.3 m → 该镜头约 10.2 px/m；
#     同一镜头里大台阶宽 215 px → 大台阶宽约 21 m（与蓝幕墙同宽；放大_V03_t9 里台阶/幕墙宽度比扣除远近后也是约 1:1）。
#   · V08 t18 里 8 个树池落在同一个圆上：圆心在台阶脚往楼方向 16.3 m 处、半径 32.4 m；深色弧带半径约 35 m，铺装外缘约 37 m；
#     台阶（三跑）水平长约 18 m。即：圆心 PLZ 在正立面中点外 20.5 m，入口平台进深约 19 m，台阶脚在立面外约 37 m。
#     （上一版按"台阶宽 26 m、水平长 12.5 m、台阶脚 = 圆心"建，与 V08 t18 的比例不符，这里改掉。）
#   · 标高：湖面 10 m（通用流程取的水面高度）；广场 = 湖面 + 4 m（估：下段台阶约 20 多级 ≈ 3.5 m，加亲水步道高出水面约 0.5 m；
#     与 SRTM 在广场处的中位高程一致）。图书馆基座标高取广场标高（核1：台阶最下一级直接落在广场上），不再取占地内最高地面。
# ===============================================================================================================
if PHASE == "early":
    LIB_A, LIB_B = (41.0, -72.0), (168.0, -112.0); LIB_LL = math.hypot(LIB_B[0]-LIB_A[0], LIB_B[1]-LIB_A[1])
    LIB_U = ((LIB_B[0]-LIB_A[0])/LIB_LL, (LIB_B[1]-LIB_A[1])/LIB_LL); LIB_N = (LIB_U[1], -LIB_U[0])                 # N 指向湖（外）
    if LIB_N[1] > 0: LIB_N = (-LIB_N[0], -LIB_N[1])
    LIB_SC = 129.9/LIB_LL; LIB_TC = LIB_LL/2                                                                       # 立面中点（= 幕墙、台阶中线）
    LIB_PLZ = (LIB_A[0]+LIB_U[0]*LIB_TC+LIB_N[0]*20.5, LIB_A[1]+LIB_U[1]*LIB_TC+LIB_N[1]*20.5)                     # 半圆广场圆心
    LIB_PD, LIB_SD, LIB_HW = 19.0, 37.0, 10.5                                                                     # 平台进深、台阶脚离立面、台阶半宽（估，见文件头）
    LIB_RPIT, LIB_RBAND, LIB_RPAV = 32.4, 35.0, 37.0
    LIB_PITS = [(sg*th) for sg in (1, -1) for th in (25.0, 39.0, 53.0, 65.0)]                                       # 8 个树池与中轴的夹角（度，V08 t18 量；正 = 西侧）
    def lib_ab(x, y):
        dx, dy = x-LIB_PLZ[0], y-LIB_PLZ[1]; return dx*LIB_U[0]+dy*LIB_U[1], dx*LIB_N[0]+dy*LIB_N[1]             # a 沿立面向东，b 朝湖
    def lib_xy(a, b): return LIB_PLZ[0]+LIB_U[0]*a+LIB_N[0]*b, LIB_PLZ[1]+LIB_U[1]*a+LIB_N[1]*b
    def lib_tt(x, y): return ((x-LIB_A[0])*LIB_U[0] + (y-LIB_A[1])*LIB_U[1])*LIB_SC, (x-LIB_A[0])*LIB_N[0] + (y-LIB_A[1])*LIB_N[1]
    # 中轴步道坐标（与映书湖模块相同）：西缘 = OSM 湖岸直线 (60.6,-163)→(48.4,-197)，轴线在其东 17.5 m（卫星图 5 个花坛中心都落在这条线上）
    WK_D = (-0.3378, -0.9412); WK_N = (0.9412, -0.3378); WK_O = (60.6+17.5*WK_N[0], -163.0+17.5*WK_N[1])
    def wk_sl(x, y): dx, dy = x-WK_O[0], y-WK_O[1]; return dx*WK_D[0]+dy*WK_D[1], dx*WK_N[0]+dy*WK_N[1]            # s 沿轴向南，l 向东
    def wk_xy(s_, l_): return WK_O[0]+WK_D[0]*s_+WK_N[0]*l_, WK_O[1]+WK_D[1]*s_+WK_N[1]*l_
    LIB_TER = (12.0, 86.0)                                                                                        # 台地扇形范围（与中轴夹角，度，西侧）
    LIB_RST = (80.0, 63.0, 46.0, 29.0)                                                                            # 4 条放射状小台阶的角度（V08 t18 量，估）
    def lib_zone(x, y):
        """这一带的树由本模块按素材重新摆：广场、台阶、台地扇形、两翼前的香樟带、下段台阶。"""
        a, b = lib_ab(x, y); r = math.hypot(a, b); tt, d = lib_tt(x, y); s_, l_ = wk_sl(x, y)
        if r <= LIB_RPAV+1 and b > -8: return True
        if 0 < d < 26 and -2 < tt < 132: return True
        th = math.degrees(math.atan2(-a, b))
        if LIB_TER[0]-2 <= th <= LIB_TER[1]+2 and r < 75: return True
        if -27 < s_ < -3 and abs(l_) < 16: return True
        return False
    trees[:] = [t for t in trees if not lib_zone(t[0], t[1])]
if PHASE in ("ground", "ground05"):
    def lib_ground():
        WLV = 10.0
        for (i_, j_) in ((int(20-X0), int(-150-Y0)), (int(10-X0), int(-120-Y0))):
            if inb(i_, j_) and WATER[i_, j_]: WLV = float(G[i_, j_]+1)
        LZ = WLV + 4.0; WK = WLV + 0.5
        globals()["LIB_Z"] = LZ; globals()["LIB_WLV"] = WLV
        dw = E_dwater(10, -185, 110, -55)
        hx = lambda h: hexc(h)
        C_PAV, C_LINE, C_CORE, C_BAND = hx("#c2b6b6"), hx("#a99f9d"), hx("#d0c7c5"), hx("#8f8684")
        C_BRICK, C_LAWN1, C_LAWN3, C_PATH, C_COPE, C_STEP, C_PURP, C_SOIL = hx("#dba88c"), hx("#6aad45"), hx("#5ca03e"), hx("#8d8a86"), hx("#a9a29c"), hx("#cfc9c2"), hx("#7a2f45"), hx("#4a3c2e")
        C_WOOD, C_HEDGE, C_RED = hx("#37722c"), hx("#2f6a2c"), hx("#8a4a3a")
        pits = [lib_xy(-LIB_RPIT*math.sin(math.radians(t_)), LIB_RPIT*math.cos(math.radians(t_))) for t_ in LIB_PITS]
        def gfn(x, y):
            a, b = lib_ab(x, y); r = math.hypot(a, b); tt, d = lib_tt(x, y)
            if d <= 0.3: return None
            s_, l_ = wk_sl(x, y)
            # ---- 平台与大台阶占地：地面取广场标高（上面的平台/台阶在 fine 阶段用细格建）
            if abs(a) <= LIB_HW+1.5 and d <= LIB_SD: return (C_PAV, LZ)
            # ---- 半圆广场（核1、核4）：浅灰花岗岩 #c2b6b6，约 6.3 m 方格分缝、格心一块略浅的方块、沿弧一道深色带、8 个方树池 [V08 t18 正俯视]
            if (r <= LIB_RPAV and b >= -6) or (abs(l_) <= 11.5 and -27 <= s_ < -22 and r > LIB_RPAV - 3):
                for (px, py) in pits:
                    if abs((x-px)*LIB_U[0]+(y-py)*LIB_U[1]) <= 1.1 and abs((x-px)*LIB_N[0]+(y-py)*LIB_N[1]) <= 1.1: return (C_SOIL, LZ)
                if LIB_RBAND-0.6 <= r <= LIB_RBAND+0.6: return (C_BAND, LZ)
                ga, gb = a % 6.26, (b-16.5) % 6.26
                if ga < 0.5 or gb < 0.5: return (C_LINE, LZ)
                if 1.75 <= ga < 5.0 and 1.75 <= gb < 5.0 and r < LIB_RBAND-1: return (C_CORE, LZ)
                return (C_PAV, LZ)
            # ---- 下段台阶与刻石花坛（核4）：花坛宽约 7.4 m、长约 19 m，四段色块（绿+卧石 / 紫红 / 绿 / 红褐）[V08 t17、放大_V03_t9]；两侧台阶在 fine 阶段建
            if -22.0 <= s_ <= -4.2 and abs(l_) <= 11.5:
                st = lib_low_level(s_)
                if abs(l_) <= 3.7:
                    u = s_ + 23.4                                                                                  # 花坛北端 s=-23.4
                    zb = math.floor((st+0.45)*2)/2                                                                # 花坛随台阶逐段跌落，比旁边踏面略高
                    if abs(l_) > 3.2: return (C_COPE, zb)
                    col = C_HEDGE if u < 8.0 else C_PURP if u < 11.6 else C_LAWN3 if u < 15.6 else C_RED
                    return (col, zb)
                return (C_STEP, math.floor((st-0.25)*2)/2)                                                         # 台阶下的地面略低于踏面
            if -23.4 <= s_ < -22.0 and abs(l_) <= 3.7: return (C_HEDGE if abs(l_) <= 3.2 else C_COPE, LZ+0.5)
            # ---- 西侧三层弧形台地 + 弧形亲水步道（核4；映书湖清单第 4 条）[V08 t18、V03 t14、V03 t18]
            th = math.degrees(math.atan2(-a, b))
            if LIB_TER[0] <= th <= LIB_TER[1] and r > LIB_RPAV:
                w = dw(x, y)
                if w > 40: return None
                onst = any(abs(math.radians(th-t_))*r <= 1.5 for t_ in LIB_RST)
                if w <= 3.0: return (C_BRICK, WK)                                                                  # 亲水步道：浅红砖，宽约 3 m，高出水面约 0.5 m
                lev = WLV+1 if w < 12 else WLV+2 if w < 20 else WLV+3 if w < 26.5 else LZ
                if onst:                                                                                           # 放射状小台阶：每层交界处分两级上
                    for wb in (3.0, 12.0, 20.0, 26.5):
                        if wb-1.0 <= w < wb: lev = (WLV+0.5 if wb == 3.0 else WLV+1 if wb == 12.0 else WLV+2 if wb == 20.0 else WLV+3) + (0.5 if w >= wb-0.5 else 0.0)
                    if 3.0 <= w < 3.5: lev = WLV+0.5
                    return (C_STEP, lev)
                if w < 9.0: return (C_COPE if w < 3.5 else C_LAWN1, lev)                                           # 第 1 层：草地 + 球形灌木
                if w < 12.0: return (C_PATH, lev)                                                                  # 环形小路
                if w < 17.0: return (C_COPE if w < 12.5 else C_PURP, lev)                                          # 第 2 层：紫红色灌木色块
                if w < 20.0: return (C_PATH, lev)
                if w < 26.5: return (C_COPE if w < 20.5 else C_LAWN3, lev)                                         # 第 3 层：草地 + 乔木
                return (C_PAV, LZ)
            # ---- 两翼前的香樟带（核2）：林下地面改成深绿；高度不动
            if 2.0 < d < 24 and 1 < tt < 129 and abs(a) > LIB_HW+1.5 and not (r <= LIB_RPAV and b >= -6): return (C_WOOD, None)
            return None
        n_ = E_apply(gfn, 20, -185, 180, -60)
        print(f"[E组·图书馆] 地面 {PHASE}: {n_} 格  广场标高 {LZ}  水面 {WLV}")
    def lib_low_level(s_):
        """下段台阶某处踏面高度：广场标高 → 步道（湖面+0.5）；三跑 7+5+5 级、每级 0.2 m，踏面 0.8 m；跑间平台 2.0 / 2.2 m（估，V08 t17）。"""
        LZ = LIB_Z; u = s_ + 22.0
        if u < 0: return LZ
        if u < 5.6: return LZ - 0.2*(int(u/0.8)+1)
        if u < 7.6: return LZ - 1.4
        if u < 11.6: return LZ - 1.4 - 0.2*(int((u-7.6)/0.8)+1)
        if u < 13.8: return LZ - 2.4
        if u < 17.8: return LZ - 2.4 - 0.2*(int((u-13.8)/0.8)+1)
        return LZ - 3.4
    LIB_Z = 14.0
    lib_ground()
if PHASE == "fine":
    def lib_build():
        LIB = {}; s = 0.5; H3_ = H3
        FH = 4.8; H_LIB = 34.8                                        # 7 层 × 4.8（层数确定；总高为估）
        U_, N_, SC = LIB_U, LIB_N, LIB_SC; LZ = LIB_Z; tcs = LIB_TC*SC   # tcs: 幕墙中线的 tt
        C_WHITE, C_GREY, C_GREYS, C_LOUV, C_GLS = H3_("#f1f0f2"), H3_("#6f7781"), H3_("#8c939d"), H3_("#523239"), H3_("#1c2a3a", 1)
        C_WH2, C_DARK, C_DEEP, C_TERR, C_TERRL = H3_("#e6e5e8"), H3_("#2b313a"), H3_("#241d22"), H3_("#dcc9a8"), H3_("#b9ab95")
        # ==== 第六轮：按 V08 t6、t10、t16、t20–t23 重做北、东、西立面、屋顶、露台、天井（正立面不变）====
        # 尺寸由来：用轮廓四角（OSM/卫星图）反求 V08 t6、t10 两帧的相机，再把像素反投影到北墙面 / 东墙面 / 屋面上量出来（误差约 ±1.5 m）。
        SLAB = 18.0                                                   # 正面斜楼顶那块挑板的进深（t10 反投影；其后是露天露台）
        def lib_full(x, y, tt, d):
            """该处是不是做到屋顶（7 层）的实体；否则是 6 层顶的露台（挑板下的柱廊也属于这一层）。[V08 t10、t21、卫星图]"""
            if tt < 2 or tt > 127.9: return True                      # 两端白框
            if y > -45.4: return True                                 # 北楼
            return (x < 61.5 or x > 155.0) and d < -5.0               # 西端、东楼（正面一侧退进 5 m，留出开敞柱廊）
        def lib_h(x, y):
            tt, d = lib_tt(x, y); return H_LIB if lib_full(x, y, tt, d) else FH*6
        def lib_wall(x, y, z, nrm):
            tt, d = lib_tt(x, y); outer = bool(nrm[0] or nrm[1])
            front = d > -1.6 and (nrm[0]*N_[0] + nrm[1]*N_[1]) > 0.3
            if not front:
                if not outer: return H3_("#9aa0a8") if z < FH*6+3.4 else C_WH2                 # 七层朝露台的内墙：灰墙、白色压顶 [V08 t21、t10]；窗看不清，不做
                if lib_court(x, y):                                                           # 天井内壁：灰墙、方窗网格，柱网 3.87 m [V08 t20、t21]
                    if z >= FH*6-0.6: return C_WH2
                    t = x if abs(nrm[1]) >= abs(nrm[0]) else y
                    if nrm[0] < 0 and x > 130: return H3_("#a9bccd") if (z % FH) < 1.2 else H3_("#dfe6ec") if (y % 3.87) < 0.5 else H3_("#5d7488", 1)   # 东天井东壁是浅蓝白色带窗 [V08 t21 右侧]
                    return C_DARK if (t % 3.87) < 2.4 and 0.9 <= (z % FH) < 3.5 else H3_("#8c939d")
                return C_WH2                                                                  # 白色石材；开窗、内凹在后面统一开
            if tt < 2 or tt > 127.9: return C_WHITE                                     # 两端白框（核2b：白框一直落到基座，西端可见段基座是白色石材 [V03 t14]）
            if z < FH: return H3_("#6a6d72")                                            # 基座层（两翼中段被香樟挡住，颜色无近景依据，沿用深灰）
            tw = (tt-6.7) if tt < 54.2 else (tt-75.7); ph = tw % 3.96; zf = (z-FH) % FH; row = int((z-FH)//FH)   # 两翼灰墙：12 列 × 5 排，列距约 3.9 m
            if 0.75 <= ph < 3.15 and 1.0 <= zf < 3.6:
                left = ph < 1.95
                return C_LOUV if (left == (row % 2 == 0)) else C_GLS                    # 每窗半边暗红褐百叶，逐排左右交替
            return C_GREY                                                               # 灰墙压暗（核8），与白框拉开
        CO_W = [(67.26, -45.25), (66.89, -53.29), (97.01, -63.99), (97.2, -45.76)]; CO_E = [(118.84, -46.12), (110.91, -68.07), (139.13, -76.94), (150.37, -46.65)]   # 西、东天井（OSM 轮廓内凹点）
        def lib_court(x, y): return 62 < x < 155 and -80 < y < -44.0
        def lib_roof(x, y):
            tt, d = lib_tt(x, y)
            if not lib_full(x, y, tt, d):                                               # 露台：米色地砖 + 灰色分格线，间距约 3.9 m [V08 t20、t21]
                return C_TERRL if (tt % 3.9) < 0.5 or (d % 3.9) < 0.5 else C_TERR
            if x < 94.5 and y > -46: return H3_("#b3a596")                              # 北楼屋面以变形缝 x≈94.5 为界：西半偏灰褐、东半浅 [V08 t22]
            return H3_("#cdc6bb") if (int(x/3)*7+int(y/3)*5) % 4 else H3_("#c4bcb0")
        libpolys = [b["poly"] for b in sd["buildings"] if "图书馆" in (b.get("name") or "")]
        if not libpolys: return
        if fine_building(LIB, libpolys, s, lib_h, lib_wall, lib_roof, base=LZ) is None: return
        kb = int(round(LZ/s)); lc = set()
        for p_ in libpolys: lc.update(raster_s(p_, s))
        isb = lambda i, j: any((i+a, j+b) not in lc for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        K6, KT, KR = int(FH*6/s), int((H_LIB-1.5)/s), int(round(H_LIB/s))
        def kz(z): return kb + int(round(z/s))
        def lbox(x0, x1, y0, y1, z0, z1, col, top=None):
            for i in range(int(round((x0-X0)/s)), int(round((x1-X0)/s))):
                for j in range(int(round((y0-Y0)/s)), int(round((y1-Y0)/s))):
                    for k in range(kz(z0), kz(z1)): LIB[(i, j, k)] = top if (top and k == kz(z1)-1) else col
        for (i, j) in lc:
            x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s; tt, d = lib_tt(x, y); full = lib_full(x, y, tt, d)
            # ---- 正面斜楼顶的挑板（进深 18 m）与下面的开敞柱廊（核3）：白色方柱、柱距约 7.8 m，前后通透 [V03 t9、V03 t14、V08 t10、t20]
            if not full and d > -SLAB:
                pv = 14.0 < tt < 117.5 and -15.5 < d < -1.0                              # 光伏铺在挑板上：两端各留约 12 m，前后各留一条梁头带 [V08 t10、t19、t20]
                if pv: tc = H3_("#1a2230") if 53.9 <= tt < 54.4 else H3_("#8296b8") if (d % 2.0) < 0.5 and (tt % 4.0) < 2.0 else H3_("#59739b") if int(tt/0.5) % 4 else H3_("#6d86ac")   # 中间一道变形缝
                elif d >= -1.0 or d < -SLAB+1.0 or not 14.0 < tt < 117.5: tc = C_WHITE
                else: tc = C_WHITE if (tt % 2.0) < 1.0 else H3_("#6a7079")               # 挑板后沿一排露空的梁头 [V08 t10、卫星图]
                LIB[(i, j, kb+KR-1)] = tc
                for k in (KR-2, KR-3): LIB[(i, j, kb+k)] = C_WHITE
                if d < -0.6:                                                             # 板底与横梁用自发光材质提亮（否则背光的板底渲染成一片黑，实拍里板底是亮的白色梁格）
                    LIB[(i, j, kb+KT-1)] = H3_("#b9b8bc", 3)
                    if (tt % 3.9) < 0.5: LIB[(i, j, kb+KT-2)] = H3_("#e9e8ea", 3)
                if (tt % 7.8) < 0.5 and (d > -0.6 or -8.5 < d <= -8.0 or -SLAB+0.5 < d <= -SLAB+1.0):
                    for k in range(K6, KT): LIB[(i, j, kb+k)] = C_WHITE
            # ---- 女儿墙：屋顶四周、露台朝天井一侧，约 1 m 高、浅色 [V08 t10、t21]
            if (isb(i, j) and not (d > -1.6 and 2 <= tt <= 127.9)) or (full and any(not lib_full(X0+(i+a+0.5)*s, Y0+(j+b+0.5)*s, *lib_tt(X0+(i+a+0.5)*s, Y0+(j+b+0.5)*s)) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (i+a, j+b) in lc) and d < -4.9):
                hk = KR if full else K6
                for k in (hk, hk+1): LIB[(i, j, kb+k)] = H3_("#e9e6e4")
            # ---- 中央幕墙比两翼退进 4 m（核7，估）[V03 t14 能看到幕墙侧的灰墙转角面]；两端玻璃条退 1 m（核8，估）[放大_V08_t16]
            for (t0, t1, dep) in ((54.2, 75.7, 4.0), (2.0, 6.7, 1.0), (123.2, 127.9, 1.0)):
                if t0 <= tt <= t1 and d > -dep:
                    for k in range(0, K6-1): LIB.pop((i, j, kb+k), None)
                    if dep > 2: LIB[(i, j, kb+int(4.5/s)-1)] = H3_("#9d928c")             # 退进处的平台楼面
                if (t0-0.5 <= tt < t0 or t1 < tt <= t1+0.5) and -dep-0.5 < d <= -0.5:
                    for k in range(0, K6-1): LIB[(i, j, kb+k)] = C_WHITE if (tt < 2.5 or tt > 127.4) else C_GREYS   # 退进处两侧露出的侧面
                if dep < 2 and t0 <= tt <= t1 and -dep-0.5 < d <= -dep:
                    for k in range(0, K6-1):
                        z = (k+0.5)*s; LIB[(i, j, kb+k)] = H3_("#6a6d72") if z < FH else C_GREYS if (z % FH) < 0.9 else C_GLS   # 两端通高带形窗
            if 54.2 <= tt <= 75.7 and -5.0 < d <= -4.5:                                   # 幕墙后面垫一层深色实体（幕墙本身在 0.2 米细格里）
                for k in range(0, K6-1): LIB[(i, j, kb+k)] = H3_("#0f2f55")
            # ---- 入口门斗（核5）：落地的深灰色盒子，宽约 8 m、高约 4 m、凸出幕墙约 3 m，两侧实壁，正面深色玻璃门 [放大_V08_t16、放大_V03_t9]
            t = tt/SC - LIB_TC
            if abs(t) <= 4.0 and -4.5 < d <= -1.0:
                for k in range(int(4.5/s), int(8.5/s)):
                    z = k*s - 4.5; side = abs(t) > 3.5; frontc = d > -1.5
                    if z >= 3.5 or side: LIB[(i, j, kb+k)] = H3_("#45434c")
                    elif frontc: LIB[(i, j, kb+k)] = H3_("#45434c") if (int((t+4)/0.5) % 4 == 0) else H3_("#1c2a3a", 1)   # 4 扇门（扇数为估）
            if 5.0 <= t <= 6.5 and -2.5 < d <= -2.0:                                     # 门斗东侧的立牌：V08 里是亮蓝色 #2ac5eb（内容看不清，不写字）
                for k in range(int(4.5/s), int(6.5/s)): LIB[(i, j, kb+k)] = H3_("#2ac5eb")
        # ---------------- 立面开凹：把外壳挖掉、在退进处重砌一层 ----------------
        def carve(uvn, u0, u1, z0, z1, dep, colfn, side, floor=None):
            """uvn(x,y) → (沿墙坐标 u, 离外墙面的深度 n)。u0–u1、z0–z1 范围内挖进 dep 米；背墙 colfn(u, z)，侧壁/顶/底用 side 色。"""
            for (i, j) in lc:
                u, n = uvn(X0+(i+0.5)*s, Y0+(j+0.5)*s)
                if not (-0.6 <= n < dep+0.5) or not (u0-0.5 <= u < u1+0.5): continue
                inside = u0 <= u < u1
                for k in range(kz(z0), kz(z1)):
                    z = (k-kb+0.5)*s
                    if inside and n < dep:
                        LIB.pop((i, j, k), None)
                    elif inside: LIB[(i, j, k)] = colfn(u, z)
                    elif n < dep and (i, j, k) not in LIB: LIB[(i, j, k)] = side
                if inside and n < dep:
                    LIB.setdefault((i, j, kz(z1)), side)
                    if z0 > 0.1: LIB[(i, j, kz(z0)-1)] = floor or side
        def paint(uvn, u0, u1, z0, z1, colfn):
            for (i, j) in lc:
                u, n = uvn(X0+(i+0.5)*s, Y0+(j+0.5)*s)
                if u0 <= u < u1 and n < 1.1:
                    for k in range(kz(z0), kz(z1)):
                        if (i, j, k) in LIB and isb(i, j):
                            c = colfn(u, (k-kb+0.5)*s)
                            if c: LIB[(i, j, k)] = c
        # ================= 北立面 [V08 t6、t10；卫星图里北墙也看得见，左右对称] =================
        # u = 离东北角的距离（向西为正）。自东向西：白墙 0–12.5 | 内凹玻璃条 –18.9 | 灰墙 –52.9 | 北入口 –72.9 | 灰墙 –106.9 | 内凹玻璃条 –113 | 白墙 –126.3
        nN = lambda x, y: (167.9-x, -17.0-(x-41.59)*0.01306-y)
        PIT = 3.865; TOPW = H3_("#55605f", 1)
        paint(nN, 12.5, 113.0, FH*6+0.7, FH*6+3.3, lambda u, z: TOPW if 0.8 <= (u-12.5) % PIT < 3.0 else None)          # 七层 26 个密排方窗（V08 t10 数得 26 个）
        for uc in (6.3, 119.6):                                                                                      # 两端白墙正中各一列小竖窗，三至七层各一个
            paint(nN, uc-0.5, uc+0.5, FH*2, FH*7, lambda u, z: C_DARK if 1.0 <= (z % FH) < 3.2 else None)
        glassrow = lambda u, z: H3_("#8c939d") if (z % FH) < 1.2 else H3_("#6b7480") if (u % 1.94) < 0.5 else H3_("#263039", 1)
        carve(nN, 12.5, 113.0, FH*5, FH*6, 3.0, lambda u, z: glassrow(u, z), C_WH2, H3_("#9aa3b0"))                        # 六层退进成一条外廊，后面是带形窗
        for (i, j) in lc:                                                                                            # 外廊口：每两个窗一根白柱，灰墙顶一道浅蓝白色矮栏 [V08 t10]
            u, n = nN(X0+(i+0.5)*s, Y0+(j+0.5)*s)
            if 12.5 <= u < 113.0 and 0.5 <= n < 1.0:
                if (u-12.5) % (2*PIT) < 0.5:
                    for k in range(kz(FH*5), kz(FH*6)): LIB[(i, j, k)] = C_WHITE
                for k in (kz(FH*5), kz(FH*5)+1): LIB[(i, j, k)] = H3_("#c9d5e4")
        for (a, b) in ((12.5, 18.9), (106.9, 113.0)): carve(nN, a, b, 0, FH*5, 3.5, glassrow, C_GREYS)                 # 白墙与灰墙之间的通高内凹玻璃条
        for (a, b, ug) in ((18.9, 52.9, 20.5), (72.9, 106.9, 74.95)):                                                 # 灰墙：8 列 × 4 排方窗（二至五层），一层是两窗一跨的深色敞口 [V08 t10]
            def grey(u, z, ug=ug):
                t = u-ug; c = int(t//PIT); ph = t % PIT; zf = z % FH
                if not 0 <= t < 8*PIT: return C_GREYS
                if z < FH: return C_GREYS if (t % (2*PIT)) < 1.0 or z > 3.6 else H3_("#20242b")
                if 0.7 <= ph < 3.1 and 1.0 <= zf < 3.6: return H3_("#565f6a") if 1.7 <= ph < 2.0 else H3_("#45525b")
                if c % 2 == 1 and 0.7 <= ph < 1.6 and 0.3 <= zf < 1.0: return H3_("#dfe3e8")                          # 隔列窗下的白色空调外机
                return C_GREYS
            carve(nN, a, b, 0, FH*5, 0.5, grey, C_GREYS)
        # ---- 北入口（学生叫"前门"）[V08 t10、t8、t6 反投影，两机位取平均，±1 m；与楼中线对称] ----
        # 洞口宽 21.2 m（u 52.55–73.75），灰色门框两侧墙垛各宽约 2 m、洞顶高 21.3 m；上半段是退进约 4 m 的两层带形窗（中间夹一道走廊栏板），下半段是离平台高约 8 m 的深色门洞，再退进约 7 m（进深看不到底，估）
        carve(nN, 52.9, 72.9, 0, FH*5, 0.5, lambda u, z: C_GREYS, C_GREYS)
        yw = -17.85                                                                                                  # 入口处外墙面的 y
        NX0, NX1, C_RAIL = 94.15, 115.35, H3_("#a9b1bf")
        def nent(u, z):
            if z >= 16.3: return H3_("#8b95a3") if (u-52.55) % 2.35 < 0.4 else H3_("#4c5a62")                          # 上层带形窗，竖梃间距约 2.3 m [V08 t10 提亮放大]
            if z >= 15.0: return C_RAIL
            if z >= 13.4: return H3_("#6d7680") if (u-52.55) % 4.7 < 0.4 else H3_("#48555c")
            return H3_("#8f99a8")
        carve(nN, 52.55, 73.75, 12.0, 21.3, 4.0, nent, C_GREYS)
        carve(nN, 52.55, 73.75, 0, 12.0, 11.0, lambda u, z: H3_("#5b4038") if abs(u-63.15) < 8.5 and ((u-63.15+8.5) % 2.85 < 0.5 or 7.0 <= z < 7.5) else H3_("#1c1d24", 1) if abs(u-63.15) < 8.5 and z < 9.0 else H3_("#2c2a31"), H3_("#565a66"), H3_("#4a4a4e"))
        for (i, j) in lc:                                                                                            # 去掉洞口前半截（带形窗前面）多出来的那层顶板，横梁外面是敞开的
            u, n = nN(X0+(i+0.5)*s, Y0+(j+0.5)*s)
            if 52.55 <= u < 73.75 and n < 3.4: LIB.pop((i, j, kz(12.0)), None)
        lbox(NX0, NX1, yw-4.0, yw-3.0, 15.0, 15.5, H3_("#c3cad6")); lbox(NX0, NX1, yw-3.5, yw-3.0, 16.0, 16.5, H3_("#c3cad6"))                 # 走廊栏板上下两道浅色横线
        lbox(NX0, NX1, yw-4.0, yw-3.5, 12.0, 13.5, H3_("#9aa4b3"))                                                     # 门洞上方的横梁
        # ================= 东立面 [V08 t6 反投影到东墙面] =================
        # y：白墙 −18.7…−40 | 窄敞口 –42.2 | 墙 –43.2 | 深槽 –49 | 宽墙垛 –53 | 深槽 –60.5 | 竖肋 –62 | 每层带窗的宽槽 –74 | 灰墙 –84.3 | 内凹玻璃条 –90.5 | 白墙 –112
        nE = lambda x, y: (y, 167.87-x)
        paint(nE, -89.0, -42.6, FH*6+0.6, FH*6+3.2, lambda u, z: C_DARK if (u+89.0) % 2.3 < 0.9 else None)                 # 七层约 20 个窄竖窗，间距约 2.3 m，最北另有一个宽窗
        paint(nE, -42.0, -39.8, FH*6+0.6, FH*6+3.2, lambda u, z: C_DARK)
        HE = 25.5
        carve(nE, -90.5, -84.3, 0, HE, 2.0, glassrow, C_WH2)
        carve(nE, -84.3, -74.0, 0, HE, 0.5, lambda u, z: C_GREYS, C_GREYS)
        carve(nE, -74.0, -62.0, 0, HE, 3.0, lambda u, z: H3_("#a3a9b0") if (z % FH) < 0.6 else H3_("#27303a", 1), C_GREYS)
        carve(nE, -60.5, -53.0, 0, HE, 5.0, lambda u, z: H3_("#2b2a33"), C_GREYS)
        carve(nE, -49.0, -43.2, 0, HE, 5.0, lambda u, z: H3_("#35272b"), C_GREYS)
        carve(nE, -42.2, -40.0, 0, HE, 5.0, lambda u, z: H3_("#2b2a33"), C_GREYS)
        # ================= 西立面 [V08 t16、V03 t14] =================
        # 中段内凹（OSM 轮廓自带）：三至七层 3 列 × 5 排暗红褐水平百叶，列间白竖肋、层间白横带；两侧凸块顶层各 4 条竖缝窗；一层整个内收，灰墙 + 顶部一条深色窗带 + 白柱
        for (i, j) in lc:
            x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s
            if x > 48.5 or not isb(i, j) or (i-1, j) in lc or y < -71.6 or (x > 44 and not -61.3 < y < -29.8): continue
            for k in range(kz(FH), kz(FH*7)):
                z = (k-kb+0.5)*s
                if x > 44:
                    u = -30.4-y; zr = (z-12.0)/4.3
                    if 0 <= zr < 5 and (u % 10.2) >= 1.0 and (zr % 1) > 0.2: LIB[(i, j, k)] = H3_("#6f5a5f") if k % 2 else H3_("#5a454a")
                else:
                    u = (-17.0-y-3.5) if y > -30 else (-61.0-y-2.0)
                    if FH*6.15 <= z < FH*6.8 and 0 <= u < 7.0 and (u % 2.0) < 0.5: LIB[(i, j, k)] = C_DARK
        nW = lambda x, y: (y, x-(41.1 if (y > -29.8 or y < -61.3) else 46.3))
        for (a, b) in ((-71.4, -61.4), (-61.2, -30.0), (-29.7, -17.6)):
            carve(nW, a, b, 0, FH-0.4, 3.0, lambda u, z: H3_("#23272e", 1) if z > 3.0 else H3_("#a7a9ac"), C_WH2)
        for y in range(-68, -17, 7):
            xw = 41.5 if (y > -29.8 or y < -61.3) else 46.7
            lbox(xw, xw+1.0, y, y+1.0, 0, FH-0.4, C_WH2)
        # ================= 屋顶上的东西 [V08 t10、t21、t22 反投影到屋面] =================
        def pvrow(x0, x1, y0, y1, z=H_LIB):
            """一排朝南倾斜的光伏板：南低北高，分三级抬起；板下北侧留暗空。"""
            for i in range(int(round((x0-X0)/s)), int(round((x1-X0)/s))):
                jn = max(1, int(round((y1-y0)/s)))
                for q in range(jn):
                    j = int(round((y0-Y0)/s))+q; k = kz(z)+1+int(3*q/jn)
                    LIB[(i, j, k)] = H3_("#7f97bd") if (i % 8 == 0 or q % 4 == 0) else H3_("#48628f")
                    if q == jn-1:                                                                                        # 板背面（朝北）是一道黑影 [V08 t10]
                        for kk in range(kz(z), k): LIB[(i, j, kk)] = H3_("#2b2e34")
        for (x0, x1, y0, y1) in ((52, 87, -28, -23.5), (52, 93.5, -36, -31.5), (66, 93.5, -44, -39.5),                    # 变形缝以西三长排
                                 (95.5, 114, -21.3, -19), (95.5, 109.5, -28, -23.5), (95.5, 109, -36, -31.5), (95.5, 111.5, -44, -39.5),   # 缝东、设备间以西四排（最北一排窄）
                                 (130, 158, -22.3, -20), (128.5, 148, -28.5, -24), (149, 160, -27, -24.7), (129, 148, -36, -31.5), (128, 151, -44.2, -39.7)): pvrow(x0, x1, y0, y1)
        for q, yc in enumerate((-48.0, -56.0, -64.0, -71.5, -78.5, -86.0, -93.5, -101.0)): pvrow(159.5 if q < 5 else 161.5, 165.5, yc-4.8, yc-0.4)      # 东楼 8 排，南面 3 排略短
        for (x0, x1, y0, y1, h) in ((155.5, 163.5, -42.0, -32.5, 4.0), (119.0, 123.5, -28.5, -21.5, 4.0), (114.5, 119.0, -43.5, -35.5, 4.0), (48.5, 53.5, -54.0, -46.5, 4.0)):   # 4 个楼梯间/设备间
            lbox(x0, x1, y0, y1, H_LIB, H_LIB+h, H3_("#9c9791"), H3_("#aaa49c"))
            lbox(x0, x1, y0, y0+0.5, H_LIB+h, H_LIB+h+0.5, H3_("#c9c5be")); lbox(x0, x1, y1-0.5, y1, H_LIB+h, H_LIB+h+0.5, H3_("#c9c5be"))
        lbox(87.5, 90.0, -24.5, -22.5, H_LIB, H_LIB+1.5, H3_("#e8eaec")); lbox(86.5, 87.5, -24.5, -23.0, H_LIB, H_LIB+1.0, H3_("#35b5dc"))              # 白色小设备 + 蓝罩 [V08 t22]
        # ================= 天井底 [V08 t21] =================
        # 东天井西侧约 55% 是一块中间高度的灰色平屋面（约 3 层高，估）；其东到底：八角形铺装、圆形树池、草地、白色斜梁
        for (i, j) in raster_s(CO_E, s):
            if (i, j) in lc: continue
            x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s; f = (-46.1-y)/24.0; xw = 118.84-7.93*min(1, max(0, f)); fr_ = (x-xw)/29.5
            if fr_ < 0.55:
                LIB[(i, j, kz(FH*3)-1)] = H3_("#8f8a84") if (x % 7.0) < 0.5 else H3_("#a39d95")
                if fr_ > 0.53:
                    for k in range(kb-1, kz(FH*3)+1): LIB[(i, j, k)] = H3_("#b9bcc0")
            else:
                r = math.hypot(x-133.0, y+58.5)
                LIB[(i, j, kb-1)] = H3_("#7a5f3c") if r < 1.5 else H3_("#a9a49c") if r < 6.0 else H3_("#b5ada0") if y < -70 or y > -49 else H3_("#5f9340")
                LIB[(i, j, kb-2)] = H3_("#6b6b6b")
        for (i, j) in raster_s(CO_W, s):                                                                             # 西天井底全在阴影里，看不清，只封一层深灰地面
            if (i, j) not in lc: LIB[(i, j, kb-1)] = H3_("#6f7174"); LIB[(i, j, kb-2)] = H3_("#6b6b6b")
        for y in (-52.0, -60.0): lbox(136.0, 143.0 if y > -55 else 141.0, y, y+1.0, FH*2, FH*2+1.0, C_WHITE)
        E_tree(LIB, s, 133.0, -58.5, "ball", 2.0, 1.4, 3, "天井圆树池"); E_tree(LIB, s, 141.5, -52.5, "shrub", 2.0, 1.2, 4, "天井灌木")
        # ================= "前门"大台阶（0.1 米格）[V08 t10、t8、t6 反投影；卫星图量得总宽 17 m]：升 3.9 m = 26 级 × 0.15（t10 放大数得下跑 13–14 级、上跑 11–12 级）；
        # 楼外平台深 6 m → 上跑 12 级 5.4 m → 休息平台 2.4 m → 下跑 14 级 6.3 m，总长约 20 m；两侧实心侧墙随台阶折线下降、高出踏面 1 m；侧墙与门洞两壁之间各空约 2 m =================
        LN = {}; sn = 0.1; kn = int(round(LZ/sn)); SX0, SX1 = 96.1, 113.1; H0 = 3.9
        def nst(m):
            """离外墙 m 米处的踏面高、侧墙顶高。"""
            if m < 6.0: return H0, H0+1.0
            if m < 11.4: q = int((m-6.0)/0.45)+1; return H0-0.15*q, H0+1.0-(m-6.0)/3.0
            if m < 13.8: return 2.1, 3.1
            if m < 20.1: q = int((m-13.8)/0.45)+1; return 2.1-0.15*q, 3.1-(m-13.8)/3.0
            return 0.0, 1.0
        for i in range(int((SX0-X0)/sn), int((SX1-X0)/sn)+1):
            for j in range(int((yw-11.0-Y0)/sn), int((yw+20.7-Y0)/sn)):
                x, y = X0+(i+0.5)*sn, Y0+(j+0.5)*sn; m = y-yw; lv, wt = nst(m); wall = (x < SX0+0.5 or x > SX1-0.5) and -5.0 < m < 20.1
                if m >= 20.1:                                                                                        # 台阶脚一道浅色路缘
                    LN[(i, j, kn)] = H3_("#d9cdc6"); continue
                edge = False if m < 6.0 or 11.4 <= m < 13.8 else ((m-(6.0 if m < 11.4 else 13.8)) % 0.45) > 0.3
                top = wt if wall else lv; kt = int(round(top/sn))
                for k in range(0 if x < SX0+0.2 or x > SX1-0.2 or m > 19.6 else max(0, int(round(lv/sn))-3), max(1, kt)):
                    LN[(i, j, kn+k)] = H3_("#dccabf") if wall and k >= kt-2 else H3_("#b9a99f") if wall else H3_("#827d7c") if edge else H3_("#b4b0ae") if m < 6.0 else H3_("#d6cfca")
        def lsn(x0, x1, y0, y1, z0, z1, c):
            for i in range(int((x0-X0)/sn), int((x1-X0)/sn)):
                for j in range(int((y0-Y0)/sn), int((y1-Y0)/sn)):
                    for k in range(int(round(z0/sn)), int(round(z1/sn))): LN[(i, j, kn+k)] = c
        for xp in (108.9, 106.8, 102.4, 100.3):                                                                      # 门前四根深褐色立柱，高约 4.3 m，柱顶白色灯笼 [V08 t10、t6、t8]
            lsn(xp-0.2, xp+0.2, yw-4.35, yw-3.95, H0, H0+4.3, H3_("#5a4038")); lsn(xp-0.35, xp+0.35, yw-4.5, yw-3.8, H0+4.3, H0+5.4, H3_("#fbf8ee", 3))
        lsn(102.7, 106.5, yw-4.3, yw-4.0, H0+3.8, H0+4.5, H3_("#e4e2df"))                                              # 中间两柱之间的白色横牌（字看不清，不写）
        lsn(103.3, 103.9, yw-4.3, yw-4.1, H0+1.2, H0+1.8, H3_("#eef0f2"))                                              # 门口一块白色小牌
        lsn(97.7, 102.5, yw-3.15, yw-3.0, H0, H0+2.8, H3_("#1f6fb4"))                                                  # 蓝框展板，三块：浅蓝、玫红、青（内容看不清，只做色块）
        for q, cs in enumerate(("#59b8ea", "#d94a78", "#2bb3b4")): lsn(102.3-1.5*(q+1)+0.1, 102.3-1.5*q-0.1, yw-3.0, yw-2.85, H0+0.2, H0+2.4, H3_(cs))
        MATSBY.setdefault(sn, MATSBY[0.2])                                                                           # 0.1 米格没有现成材质，借用 0.2 米格的
        fine_mesh(LN, sn, "图书馆北台阶")
        # ---- 入口平台（0.5 米格）：进深约 19 m，与台阶同宽，顶面 = 广场 + 4.5 m；两侧实心侧墙高出平台 1 m（侧墙见 V08 t16，高度估）
        for i in range(int((40-X0)/s), int((175-X0)/s)):
            for j in range(int((-140-Y0)/s), int((-70-Y0)/s)):
                x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s; a, b = lib_ab(x, y); tt, d = lib_tt(x, y)
                if not (-0.3 < d <= LIB_PD and abs(a) <= LIB_HW+1.0): continue
                wall = abs(a) > LIB_HW
                for k in range(0, int(4.5/s) + (2 if wall else 0)): LIB[(i, j, kb+k)] = H3_("#b5ada6") if wall else H3_("#9d928c")
        # ---- 馆名石（第四轮，按用户提供的照片重做）：花坛北端一块米黄色花岗岩卧石，朝南（朝湖、朝台阶下方）一面刻红色繁体"振華圖書館" ----
        # 依据：用户 2026-12-21 发的照片（石头在台阶上方的花坛里、背后是图书馆、石前一排绿篱）；位置沿用 [放大_V03_t9、V08 t17] 的卧石位置。
        # 尺寸估：照片里石宽约为字高的 6 倍、石高约为字高的 2.2 倍，按花坛宽 7.4 m 取石宽 6.4 m、高 2.2 m、厚 1.4 m；原字是行楷，这里用宋体 20 像素点阵近似（字体不是原样）。
        NS_ROWS = ['...##........................##....##.........#................##.............##...............##.......#..........', '...##...#.......##...........##....##...#.....####################............##....#..........###......##.........', '...##...###########..........##....##..###....##...#......##...##.......##############.........#####.....##........', '...##...##..............##################....##...#########...##.............##...##.##.......##.####...##..##....', '...##.####......#............##....##.........##...##.....##...##....####################.....####.#############...', '##################...........##....##.###.....##...#########...##.............##...###........#..#..##.......#.....', '...##...##...............#.###..##..###.......##...#..##....#..##.......#############........##..#.###########.....', '...##...##..................##..##..##........##.#############.##.............##...##........#######.##....###.....', '...##.#.##.......##.........##..##..##..###...##..#........#...##.............##....##......#.##..##.##.....#......', '...####.###########....####################...##..############.##.............##..............##..##.##....##......', '..###...####.#..............##..##..##........##..##.#..##.##..##.............##......##......######.########......', '#####...#.##.##..##.........##..##..##..##....##..##.#####.##..##.....###################.....##..##.##............', '.#.##...#.##..#.##......###################...##..##.#..##.##..##...................#.........######.##.....##.....', '...##...#.##..##................##............##..##.#####.##..##.......##############........##..##.#########.....', '...##..##.##..##................##.....##.....##..##.#.....##..##.......##..........##........##.....##.....##.....', '...##..##.##...##........################.....##..###########..##.......##############........##..##.##.....##.....', '...##..#..##...###..............##............##..#........##..##.......###.........##........##..#####.....##.....', '.#.##.#...####..###.............##............###..............##.......###........###........####.###########.....', '.#####...###....####............##............###.###############.......##############.......###.....##.....##.....', '..##......#.....................##............##...............##.......##..........#.........#......##.....#......']
        NS = {}; sN = 0.05; MATSBY.setdefault(sN, MATSBY[0.2])
        cx, cy = wk_xy(-21.8, 0.0); gzN = E_gz(cx, cy)
        def ns_in(s_, l_, z_):                                                     # 石头外形：正面、背面较平，顶部和两端圆角
            if z_ < 0: return False
            return (abs(l_)/3.2)**4 + (z_/2.2)**4 <= 1.0 and abs(s_+21.8) <= 0.7*(1-0.25*(z_/2.2)**2)
        nW = len(NS_ROWS[0]); pxN = 5.4/nW                                         # 五个字总宽约 5.4 m
        for i in range(int(math.floor((cx-3.6-X0)/sN)), int(math.floor((cx+3.6-X0)/sN))+1):
            for j in range(int(math.floor((cy-3.6-Y0)/sN)), int(math.floor((cy+3.6-Y0)/sN))+1):
                s_, l_ = wk_sl(X0+(i+0.5)*sN, Y0+(j+0.5)*sN)
                if abs(l_) > 3.25 or abs(s_+21.8) > 0.8: continue
                for k in range(0, int(2.25/sN)):
                    z_ = (k+0.5)*sN
                    if not ns_in(s_, l_, z_): continue
                    if ns_in(s_-0.12, l_, z_) and ns_in(s_+0.12, l_, z_) and ns_in(s_, l_-0.12, z_) and ns_in(s_, l_+0.12, z_) and ns_in(s_, l_, z_+0.12) and z_ > 0.12: continue   # 只留外壳
                    col = H3_("#cdbb9f") if (i//3+j//3+k//3) % 4 else H3_("#bfae93")
                    if not ns_in(s_+0.12, l_, z_):                                 # 朝南的正面：刻红字（从南面看，自左向右 = 自西向东）
                        c_ = int((l_+2.7)/pxN); r_ = int((1.72-z_)/pxN)            # 字顶离地约 1.72 m
                        if 0 <= c_ < nW and 0 <= r_ < len(NS_ROWS) and NS_ROWS[r_][c_] == "#": col = H3_("#d3221c")
                    NS[(i, j, int(round(gzN/sN))+k)] = col
        fine_mesh(NS, sN, "馆名石")
        fine_mesh(LIB, s, "图书馆")
        # ================= 0.2 米细格：蓝色幕墙、大台阶（三跑）、下段台阶 =================
        LG = {}; s2 = 0.2; k0 = int(round(LZ/s2))
        P2 = lambda x, y: (int(math.floor((x-X0)/s2)), int(math.floor((y-Y0)/s2)))
        # 幕墙（核7）：深蓝反射玻璃 #12406f，每 1.7 m 一道细白线（约 14 道），两边各一条较亮竖边 [V03 t14、放大_V08_t16]
        bx = [lib_xy(a_, b_) for a_ in (-LIB_HW-2, LIB_HW+2) for b_ in (-26.0, LIB_SD-20.5+0.5)]
        for i in range(P2(min(p[0] for p in bx), 0)[0], P2(max(p[0] for p in bx), 0)[0]+1):
            for j in range(P2(0, min(p[1] for p in bx))[1], P2(0, max(p[1] for p in bx))[1]+1):
                x, y = X0+(i+0.5)*s2, Y0+(j+0.5)*s2; tt, d = lib_tt(x, y); a = tt/SC - LIB_TC
                if 54.2 <= tt <= 75.7 and -4.45 < d <= -4.0:
                    edge = tt < 54.6 or tt > 75.3
                    for k in range(int(4.5/s2), int(FH*6/s2)):
                        LG[(i, j, k0+k)] = H3_("#2f67a0", 1) if edge else H3_("#8ea9c4") if ((k*s2) % 1.7) < 0.2 else H3_("#0d3a6b", 1)
                    continue
                # 大台阶（核6）：宽约 21 m；3 跑 7+7+8 级（每级高 0.2 m、踏面 0.6 m），跑间平台各 2.4 m；灰色花岗岩 #9d928c，平台略浅；
                #   两侧阶梯状石砌侧墙（每跑一级跌落）+ 白色石栏杆（望柱 + 上下横杆）[放大_V03_t9、V07 t84、V08 t16、V08 t18]
                if not (LIB_PD < d <= LIB_SD and abs(a) <= LIB_HW+1.0): continue
                u = d - LIB_PD
                if u < 4.2: lv, tr, flat = 4.4 - 0.2*(int(u/0.6)+1), 0, False
                elif u < 6.6: lv, tr, flat = 3.0, 1, True
                elif u < 10.8: lv, tr, flat = 3.0 - 0.2*(int((u-6.6)/0.6)+1), 1, False
                elif u < 13.2: lv, tr, flat = 1.6, 2, True
                else: lv, tr, flat = 1.6 - 0.2*(int((u-13.2)/0.6)+1), 2, False
                if abs(a) <= LIB_HW:
                    for k in range(0, int(round(lv/s2))): LG[(i, j, k0+k)] = H3_("#b3aaa4") if flat else H3_("#9d928c") if k % 2 else H3_("#958a84")
                else:
                    kt = int(round(((4.4, 3.0, 1.6)[tr]+0.4)/s2))
                    for k in range(0, kt): LG[(i, j, k0+k)] = H3_("#b5ada6")
                    if abs(a) > LIB_HW+0.7:
                        post = (u % 2.0) < 0.25
                        for k in range(kt, kt+(6 if post else 5)):
                            if post or k == kt or k == kt+4: LG[(i, j, k0+k)] = H3_("#eeeeee")
        # 下段台阶（核4）：刻石花坛两侧各一跑，宽约 7.8 m，从广场下到湖边步道 [V08 t17、放大_V03_t9]
        bx = [wk_xy(s_, l_) for s_ in (-22.5, -3.8) for l_ in (-12.0, 12.0)]
        for i in range(P2(min(p[0] for p in bx), 0)[0], P2(max(p[0] for p in bx), 0)[0]+1):
            for j in range(P2(0, min(p[1] for p in bx))[1], P2(0, max(p[1] for p in bx))[1]+1):
                x, y = X0+(i+0.5)*s2, Y0+(j+0.5)*s2; s_, l_ = wk_sl(x, y)
                if not (-22.0 <= s_ <= -4.2 and 3.7 < abs(l_) <= 11.5): continue
                lv = lib_low_level(s_); kg = int(round(E_gz(x, y)/s2)); kt = int(round(lv/s2)); u = s_ + 22.0; flat = (5.6 <= u < 7.6) or (11.6 <= u < 13.8)
                for k in range(min(kg, kt-1), kt): LG[(i, j, k)] = H3_("#b3aaa4") if flat else H3_("#9d928c") if k % 2 else H3_("#958a84")
        fine_mesh(LG, s2, "图书馆台阶与幕墙")
        # ================= 树（0.5 米格）=================
        TR = {}
        # 广场树池里的细高小树（银杏，高约 6–7 m，估）[V08 t18、V07 t84]
        for n_, t_ in enumerate(LIB_PITS):
            x, y = lib_xy(-LIB_RPIT*math.sin(math.radians(t_)), LIB_RPIT*math.cos(math.radians(t_))); E_tree(TR, s, x, y, "ginkgo", 7.0, 1.2, n_, "广场树池银杏")
        # 两翼前的高大香樟（核2）：两排错开，间距约 8 m，树高约 11–12 m（树冠顶到第 1–2 排窗），冠径约 9 m（估）[V03 t14、V08 t16、V08 t3]
        for (t0, t1) in ((3.0, 51.0), (79.0, 127.0)):
            n_ = 0; al = t0
            while al <= t1:
                for (dd, off) in ((8.0, 0.0), (15.5, 4.0), (23.0, 0.0)):                            # 第六轮加第三排：实拍楼前树丛纵深约 20 m 以上 [V08 t16、V03 t16]
                    x, y = LIB_A[0]+U_[0]*(al+off)+N_[0]*dd, LIB_A[1]+U_[1]*(al+off)+N_[1]*dd; a, b = lib_ab(x, y)
                    if abs(a) < LIB_HW+5.5 or (math.hypot(a, b) < LIB_RPAV+3.5 and b >= -6) or al+off > t1+1: continue
                    E_tree(TR, s, x, y, "camphor", 11.0+(n_ % 3)*0.7, 4.4, n_, "图书馆前香樟"); n_ += 1
                al += 8.0
        # 台地上的树与灌木（映书湖清单第 1、4 条）[V08 t18、V03 t14]：第 3 层大乔木、第 2 层中等乔木 + 紫红灌木、第 1 层球形灌木
        dw = E_dwater(10, -185, 110, -55)
        def polar(th, w_target):
            """沿角度 th 的射线，找到离水 w_target 米处的点。"""
            for r10 in range(int(LIB_RPAV*10), 760):
                r = r10/10.0; x, y = lib_xy(-r*math.sin(math.radians(th)), r*math.cos(math.radians(th)))
                if dw(x, y) <= w_target: return x, y
            return None
        for n_, th in enumerate((73, 55, 38, 21)):
            p = polar(th, 23.0)
            if p: E_tree(TR, s, p[0], p[1], "camphor" if n_ % 2 == 0 else "ginkgo", 9.0 if n_ % 2 == 0 else 8.0, 3.6 if n_ % 2 == 0 else 1.6, n_, "台地第3层乔木", clr=7.0)
        for n_, th in enumerate((70, 57, 51, 40, 34, 23, 17)):
            p = polar(th, 14.5)
            if p: E_tree(TR, s, p[0], p[1], "ginkgo" if n_ % 2 else "camphor", 6.0, 1.3 if n_ % 2 else 2.2, n_, "台地第2层小乔木", clr=7.0)
        for n_, (th, w_, k_, h_, r_) in enumerate(((80, 23, "ginkgo", 7.5, 1.6), (65, 22, "camphor", 7.0, 2.6), (47, 22, "camphor", 7.5, 2.8), (30, 22.5, "camphor", 7.0, 2.6), (14, 21, "ginkgo", 7.0, 1.5), (62, 17, "camphor", 5.5, 2.0), (45, 17, "ginkgo", 6.0, 1.3), (28, 16.5, "camphor", 5.5, 2.0),
                                                  (74, 13.5, "ginkgo", 5.5, 1.2), (54, 12.5, "camphor", 5.0, 1.8), (37, 12.5, "ginkgo", 5.5, 1.2), (20, 12.5, "camphor", 5.0, 1.8))):
            p = polar(th, w_)                                                                                       # 第六轮：台地上的树实际密得多，几乎盖住二、三层台地 [V08 t17、t77、V03 t16]
            if p: E_tree(TR, s, p[0], p[1], k_, h_, r_, 40+n_, "台地加密小乔木", clr=7.0)
        for n_, th in enumerate((76, 70, 57, 52, 40, 35, 23, 17)):
            p = polar(th, 6.0)
            if p: E_tree(TR, s, p[0], p[1], "ball", 1.2, 1.0, n_, "台地球形灌木")
        # 广场东侧成片的大香樟 [V08 t18 右半、V08 t16]：沿广场东缘两圈，间距约 9 m（估）
        for n_, (th, r) in enumerate(((-20, 43), (-33, 42), (-46, 42), (-59, 42), (-72, 42), (-85, 43), (-27, 52), (-40, 51), (-53, 51), (-66, 51), (-79, 52))):
            x, y = lib_xy(-r*math.sin(math.radians(th)), r*math.cos(math.radians(th))); s_, l_ = wk_sl(x, y)
            if abs(l_) < 13.0 and s_ > -27: continue
            E_tree(TR, s, x, y, "camphor", 10.0+(n_ % 3)*0.8, 4.0, n_, "广场东侧香樟", clr=7.0)
        # 刻石花坛里的灌木团（绿 / 紫红）
        for n_, (u, kind) in enumerate(((3.5, "shrub"), (6.0, "shrub"), (9.8, "purple"), (13.5, "shrub"), (17.2, "purple"))):
            for l_ in (-1.6, 1.6):
                x, y = wk_xy(-23.4+u, l_); E_tree(TR, s, x, y, kind, 1.0, 1.5, n_, "花坛灌木")
        fine_mesh(TR, s, "图书馆广场树木")
        # 亲水步道临水一侧的棕红色矮桩（高约 0.8 m、间距约 2.5 m）[V03 t14、V08 t18]
        PO = {}
        for th10 in range(int(LIB_TER[0]*10), int(LIB_TER[1]*10)):
            th = th10/10.0
            for r10 in range(int(LIB_RPAV*10), 760, 2):
                r = r10/10.0; x, y = lib_xy(-r*math.sin(math.radians(th)), r*math.cos(math.radians(th)))
                if dw(x, y) <= 0.6:
                    if int(r*math.radians(th)/2.5) != int(r*math.radians(th-0.1)/2.5):
                        i, j = P2(x, y); kg = int(round(E_gz(x, y)/s2))
                        for k in range(0, 4): PO[(i, j, kg+k)] = H3_("#8a4a38")
                    break
        fine_mesh(PO, s2, "亲水步道矮桩")
        E_report("图书馆"); del E_SKIP[:]; del E_NEARLOG[:]
    lib_build()
