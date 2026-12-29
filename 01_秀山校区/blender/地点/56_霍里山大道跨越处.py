# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。第三轮订正（E 组）。"""
# ---------------------------------------------------------------------------------------------------------------
# E 组公共小工具（四个模块里是同一段，各自带一份，保证单独运行某个模块也能用；只在第一次执行时定义）
# ---------------------------------------------------------------------------------------------------------------
if "E_VER" not in globals() or E_VER != 6:
    E_VER = 6
    E_SKIP = []                                                   # 因离镜头路线太近而没有加的树/物：(名称, x, y, 最近距离m, 帧号)
    E_NEARLOG = []                                                # 加了、但离路线不到 6 米的：(名称, x, y, 距离, 帧号)
    E_RFA = np.array(json.load(open(os.path.join(HERE, "..", "路线", "route_frames_v11.json"), encoding="utf-8"))["frames"], np.float32)[:, :3]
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
# 霍里山大道跨越处（镜头在 y≈-90 处横越这条市政路；跨线桥在其北约 130 m）
# 依据：参考/地点依据/霍里山大道跨越处/依据.md 与参考帧；第三轮核对清单 参考/核对_第三轮/霍里山大道跨越处.md（"核N"= 清单第 N 条）
# 断面（自西向东，垂直于路）：密林带 | 西挡墙 | 西幅车行道 8 m | 中央绿化分隔带约 3 m | 东幅车行道 8 m | 东挡墙 + 绿色护栏 |
#   绿化带（一排小树）| 窄的深色辅道（OSM 校内路）| 红砖人行道约 4 m | 一排球形修剪的香樟 | 大香樟林带 | 汇文楼西山墙   [V07 t188、V08 t58、放大_V08_t60]
# 路堑深度没有实测：全段只做到 2.5 m（y≈-100 以北），向南到 y≈-165 归零、向北到 y≈185 归零（都是估）。按能过车，跨线桥下实际应约 5 m，
#   但场景里原有的"地面_卫星影像"物体就在原地面下 3–4 m，挖得再深它会从路面上透出来（试过 3.5 m 和 5 m 都透）——需要通用流程配合才能再加深。
# ===============================================================================================================
if PHASE == "early":
    HL_E = [(-141.0, -321.0), (-145.0, -290.0), (-149.0, -250.0), (-156.5, -200.0), (-170.0, -90.0), (-183.0, 20.0), (-205.0, 209.0)]      # 东幅中线，自南向北（第六轮按卫星影像重描；OSM 南段折线太粗，偏 3–7 m）
    HL_W = [(-217.0, 212.0), (-210.0, 146.0), (-195.0, 20.0), (-183.0, -100.0), (-173.5, -200.0), (-166.5, -250.0), (-160.5, -290.0), (-156.0, -317.0)]   # 西幅中线，自北向南（同上）
    HL_L = [(-153.0, 41.0), (-152.0, 30.0), (-153.0, 26.0), (-153.0, 22.0), (-155.0, 19.0), (-157.0, 16.0), (-160.0, 14.0), (-162.0, 11.0), (-164.0, 7.0), (-164.0, 4.0),
            (-159.0, -73.0), (-158.0, -86.0), (-144.0, -183.0)]                                       # 路东侧的窄辅道（OSM 376384769 的北段）
    HL_Y = (-165.0, 185.0)
    def hl_depth(y):
        for (y0_, d0), (y1_, d1) in zip(((-165.0, 0.0), (-100.0, 2.5), (100.0, 2.5)), ((-100.0, 2.5), (100.0, 2.5), (185.0, 0.0))):
            if y0_ <= y <= y1_: return d0 + (d1-d0)*(y-y0_)/(y1_-y0_)
        return 0.0
    def hl_sec(x, y):
        """返回 (部位, 到东幅中线的有符号距离[东为正], 到西幅中线的有符号距离[西为正])；部位：road 车行道 / median 分隔带 / wallE / wallW / stripE 墙顶绿化带 / None。"""
        if not (HL_Y[0]-20 <= y <= HL_Y[1]+20) or not (-240 < x < -130): return None, 0, 0
        dE, sE, _ = E_pdist(x, y, HL_E); dW, sW, _ = E_pdist(x, y, HL_W); eo = -sE*dE; wo = -sW*dW                # 东幅向北走，左 = 西；西幅向南走，左 = 东
        if dE <= 4.0 or dW <= 4.0: return "road", eo, wo
        if eo < 0 and wo < 0: return "median", eo, wo
        if eo > 0 and dE <= 5.0: return "wallE", eo, wo
        if wo > 0 and dW <= 5.0: return "wallW", eo, wo
        if eo > 0 and dE <= 9.0: return "stripE", eo, wo
        return None, eo, wo
    def hl_setup():
        for r in sd["roads"]:
            if r.get("id") in (831109731, 831116371): r["w"] = 8; r["line"] = list(HL_E if r["id"] == 831109731 else HL_W)                                       # 核1：双幅路，每幅约 2 车道 8 m（通用流程按 primary 默认 18 m，两幅叠成一块 30 m 的灰板）
        lane = next((r for r in sd["roads"] if r.get("id") == 376384769), None)
        if lane and len(lane["line"]) > 14:                                                            # 核3：路东侧那条是窄的深色辅道（约 4 m），只改汇文楼西侧这一段的宽度，南段不动
            k = min(range(len(lane["line"])), key=lambda q: math.hypot(lane["line"][q][0]+144, lane["line"][q][1]+183))
            a = dict(lane); a["line"] = lane["line"][:k+1]; a["w"] = 4; a["id"] = 9_056_001
            b = dict(lane); b["line"] = lane["line"][k:]; b["id"] = 9_056_002
            lane["skip"] = True; sd["roads"] += [a, b]
        # 路面、分隔带、墙顶绿化带、人行道上不要通用流程识别出来的树（核3：有的树站在路面的灰色里）；这些位置的树由本模块按素材重排
        def onroad(t):
            k, eo, wo = hl_sec(t[0], t[1])
            if k and HL_Y[0] <= t[1] <= HL_Y[1]: return True
            if -190 < t[1] < 20 and -175 < t[0] < -135:
                d, sgn, _ = E_pdist(t[0], t[1], HL_L)
                if d <= 2.0 or (sgn > 0 and d <= 8.5): return True                                    # 辅道及其东侧的人行道、球形树带（辅道折线自北向南，左手侧 = 东）
            return False
        trees[:] = [t for t in trees if not onroad(t)]
        # 核5：路西侧 25–35 m 宽的密林带（第六轮：南端延到马向路口、V07 t182 可见连成一片），香樟树冠连成一片 [V08 t58]：沿西挡墙外侧 4 排、每 6 m 一棵、错开（已有的树旁边不重复加）
        n_ = 0
        for q, off in enumerate((8.5, 14.5, 20.5, 26.5, 32.5)):
            for (x, y) in E_along(HL_W, 6.0, 3.0*(q % 2), -off):                                         # 西幅向南走，右手侧 = 西
                if not (-262 <= y <= 24) or (-242 < x < -204 and -248 < y < -199) or any(math.hypot(x-t[0], y-t[1]) < 4.5 for t in trees): continue
                if any(E_poly_in(x, y, p["poly"]) for p in sd["pitches"] if p.get("poly")) or any(E_poly_in(x, y, b["poly"]) for b in sd["buildings"] if b.get("poly")): continue
                trees.append([x, y, 0 if q % 2 else 1]); n_ += 1
        print("[E组·霍里山大道] 西侧林带补树", n_)
    hl_setup()
if PHASE in ("ground", "ground05"):
    def hl_ground():
        C_MED, C_WALL, C_RED, C_STRIP = hexc("#3f7a36"), hexc("#b9b7b2"), hexc("#c08f86"), hexc("#438433")
        def gfn(x, y):
            k, eo, wo = hl_sec(x, y)
            if k and HL_Y[0] <= y <= HL_Y[1]:
                if k in ("road", "median"):                                                            # 核2：下沉的路堑
                    z = float(HL_G0[min(max(int(math.floor(x-X0)), 0), NX-1), min(max(int(math.floor(y-Y0)), 0), NY-1)] + 1) - hl_depth(y)   # 原地面（1 米格）往下挖
                    return (C_MED if k == "median" else None, z)                                       # 核1：中央绿化分隔带
                if k in ("wallE", "wallW"): return (C_WALL, None)                                      # 混凝土直立挡墙的墙顶（墙面 = 这一格的侧面）
                if k == "stripE": return (C_STRIP, None)
            if -190 < y < 20 and -175 < x < -135:                                                      # 核3：辅道东侧的红砖人行道，宽约 4 m，受光 #d0a5a8，这里略压暗
                d, sgn, _ = E_pdist(x, y, HL_L)
                if sgn > 0 and 2.0 < d <= 6.0: return (C_RED, None)                                    # 辅道折线自北向南，左手侧 = 东
            return None
        n_ = E_apply(gfn, -240, HL_Y[0]-2, -130, HL_Y[1]+2)
        print(f"[E组·霍里山大道] 地面 {PHASE}: {n_} 格")
    if PHASE == "ground": HL_G0 = G.copy()
    hl_ground()
if PHASE == "fine":
    def hl_build():
        H3_ = H3; s = 0.5; TR = {}
        # 核1：分隔带里每约 7 m 一棵矮树（高约 4 m）[V07 t188]
        for n_, (x, y) in enumerate(E_along(HL_E, 7.0, 0.0, 5.7)):                                     # 东幅向北走，左手侧 = 西
            if HL_Y[0]+5 <= y <= HL_Y[1]-5 and hl_sec(x, y)[0] == "median" and not (23 <= y <= 45): E_tree(TR, s, x, y, "camphor", 4.0, 1.3, n_, "分隔带矮树", force=True)      # 现行路线在 50 m 以上，不再按旧低空路线避让
        # 核3：东挡墙顶绿化带里一排小树；人行道东侧一排间距约 6 m、修成球形的香樟（树高约 6 m、冠径约 4.5 m）[放大_V08_t60]
        for n_, (x, y) in enumerate(E_along(HL_E, 6.0, 1.0, -7.0)):
            if -160 <= y <= 25: E_tree(TR, s, x, y, "camphor", 3.6, 1.2, n_, "墙顶小树", force=True)
        for n_, (x, y) in enumerate(E_along(HL_L, 6.0, 2.0, 7.5)):
            if -185 <= y <= 15 and not any(E_poly_in(x, y, b["poly"]) for b in sd["buildings"] if b.get("poly")): E_tree(TR, s, x, y, "camphor", 6.0, 2.2, n_, "球形行道树", force=True)
        fine_mesh(TR, s, "霍里山大道树木")
        # 0.2 米细格：东挡墙顶的绿色护栏、西挡墙顶的矮护栏、白色单臂路灯（约每 30 m 一根，高约 8 m）、一根高出 5 层楼的灰色钢管杆 [放大_V08_t60、V08 t58]
        RL = {}; s2 = 0.2
        P2 = lambda x, y: (int(math.floor((x-X0)/s2)), int(math.floor((y-Y0)/s2)))
        for (line, side, col) in ((HL_E, -4.6, "#4f7f55"), (HL_W, -4.6, "#c2c0bb")):
            for n_, (x, y) in enumerate(E_along(line, 0.2, 0.0, side)):
                if not (HL_Y[0] <= y <= HL_Y[1]) or not E_inbox(x, y, 1): continue
                i, j = P2(x, y); kg = int(round(E_gz(x, y)/s2)); post = n_ % 10 == 0
                for k in range(0, 5):
                    if post or k in (2, 4): RL[(i, j, kg+k)] = H3_(col)
        for n_, (x, y) in enumerate(E_along(HL_L, 30.0, 6.0, 2.4)):
            if not (-185 <= y <= 15) or not E_inbox(x, y, 3): continue
            i, j = P2(x, y); kg = int(round(E_gz(x, y)/s2))
            for k in range(0, 40): RL[(i, j, kg+k)] = H3_("#e9e9e6")
            for a in range(1, 8): RL[(i-a, j, kg+39)] = H3_("#e9e9e6")                               # 灯臂伸向车行道一侧（西）
            RL[(i-7, j, kg+38)] = H3_("#fff6d8", 3)
        px, py = -163.5, -112.0                                                                       # 第六轮改：卫星影像上几条杆影、拉线影汇到 (-164,-107) 附近；放大_V08_t60 里它在第三条板楼西山墙的正前方、人行道边
        if E_inbox(px, py, 3) :
            i, j = P2(px, py); kg = int(round(E_gz(px, py)/s2))
            for k in range(0, 150):
                for a in (0, 1):
                    for b in (0, 1): RL[(i+a, j+b, kg+k)] = H3_("#8e9399")
        fine_mesh(RL, s2, "霍里山大道护栏与灯杆")
        # 核4：慧中路跨线桥（OSM 标 bridge，(-220,41)→(-174,41)）：（第六轮：桥中线按卫星影像移到 y=34）桥面保持原地面标高，宽约 15 m（卫星图桥面连平台 13–20 m，取小值），下面两个洞口、中间一个约 2 m 宽的中墩；
        #   灰白色混凝土 #c9c7c2，两侧矮护栏 [放大_V07_t188、放大_V08_t58，大概]。成片里看不到。
        BR = {}
        if E_inbox(-190, 34, 30):
            xe = max(x for x, y in E_along(HL_E, 0.5, 0.0, -5.0) if 23 < y < 45); xw = min(x for x, y in E_along(HL_W, 0.5, 0.0, -5.0) if 23 < y < 45)
            zt = max(E_gz(xe+1.5, 34.0), E_gz(xw-1.5, 34.0)); kt = int(round(zt/s))
            for i in range(int(math.floor((xw-X0)/s)), int(math.floor((xe-X0)/s))+1):
                for j in range(int(math.floor((26.5-Y0)/s)), int(math.floor((42-Y0)/s))):
                    x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s; edge = y < 28.5 or y > 40.0      # 两侧各约 2 m 宽的浅色护栏带 [卫星]
                    BR[(i, j, kt-1)] = H3_("#4d5054") if not edge else H3_("#c9c7c2"); BR[(i, j, kt-2)] = H3_("#c9c7c2")
                    if edge: BR[(i, j, kt)] = H3_("#e2ddd2"); BR[(i, j, kt+1)] = H3_("#e2ddd2") if y < 27.1 or y > 41.4 else H3_("#e2ddd2")
                    kk, eo, wo = hl_sec(x, y)
                    if kk == "median" and min(-eo, -wo) > 4.6:                                         # 中墩
                        for k in range(int(round(E_gz(x, y)/s)), kt-2): BR[(i, j, k)] = H3_("#c9c7c2")
        fine_mesh(BR, s, "慧中路跨线桥")
        E_report("霍里山大道"); del E_SKIP[:]; del E_NEARLOG[:]
    hl_build()
