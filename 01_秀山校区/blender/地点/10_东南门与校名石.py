# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。
第三轮订正（A 组）：东南门与校名石。核对清单：参考/核对_第三轮/东南门与校名石.md；订正记录：参考/核对_第三轮/订正记录_A.md"""
if "A_TOOLS" not in globals():
    # ---- A 组四个模块（10/12/14/16）公用的小工具；其他三个模块在本模块没被加载时会从这里取这一段 ----
    A_TOOLS = True; A_LOG = []; A_RFA = None; A_DONE = set()
    def A_c(x, y, s): return int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s))
    def A_inpoly(x, y, poly):
        c = False
        for q in range(len(poly)):
            (x1, y1), (x2, y2) = poly[q], poly[(q+1) % len(poly)]
            if (y1 > y) != (y2 > y) and x < x1 + (y-y1)*(x2-x1)/(y2-y1): c = not c
        return c
    def A_dseg(x, y, x1, y1, x2, y2):
        dx, dy = x2-x1, y2-y1; ll = dx*dx+dy*dy or 1e-9; t = min(1.0, max(0.0, ((x-x1)*dx+(y-y1)*dy)/ll)); return math.hypot(x-(x1+t*dx), y-(y1+t*dy))
    def A_dline(x, y, line): return min(A_dseg(x, y, line[q][0], line[q][1], line[q+1][0], line[q+1][1]) for q in range(len(line)-1))
    def A_dpoly(x, y, poly): return A_dline(x, y, list(poly) + [poly[0]])
    def A_rnd(*a):                                                              # 与位置绑定的伪随机数 0..1（不依赖调用顺序，局部试建与全量构建结果一致）
        h = 2166136261
        for v in a: h = ((h ^ (int(v) & 0xffffffff))*16777619) & 0xffffffff
        return ((h ^ (h >> 15))*2246822519 & 0xffffffff)/4294967296.0
    def A_route_d(x, y, z0, z1, r):
        """竖直线段 (x,y,z0..z1)、半径 r 的"胶囊"到镜头路线各帧机位的最小净距（米）和帧号（从 1 起）。"""
        global A_RFA
        if A_RFA is None: A_RFA = np.array(RF, np.float64)[:, :3]
        dz = np.clip(A_RFA[:, 2], z0, z1) - A_RFA[:, 2]; d = np.sqrt((A_RFA[:, 0]-x)**2 + (A_RFA[:, 1]-y)**2 + dz*dz) - r
        k = int(np.argmin(d)); return float(d[k]), k+1
    def A_clear(D, s, label):
        """细格字典里所有方块到路线的最小净距；不足 4 米的记进 A_LOG（订正记录要列出）。"""
        if not D: return
        P = np.array([((i+0.5)*s+X0, (j+0.5)*s+Y0, (k+0.5)*s) for (i, j, k) in D], np.float32); global A_RFA
        if A_RFA is None: A_RFA = np.array(RF, np.float64)[:, :3]
        lo = P.min(0)-12; hi = P.max(0)+12; idx = np.nonzero(np.all((A_RFA >= lo) & (A_RFA <= hi), 1))[0]; best = (99.0, 0)
        for q in idx:
            d = float(np.sqrt(((P - A_RFA[q].astype(np.float32))**2).sum(1)).min()) - s*0.7
            if d < best[0]: best = (d, int(q)+1)
        fr = sorted({int(q)+1 for q in idx if float(np.sqrt(((P - A_RFA[q].astype(np.float32))**2).sum(1)).min()) - s*0.7 < 4.0}) if best[0] < 4.0 else []
        msg = f"[A净距] {label}: 最小 {best[0]:.1f} m（帧 {best[1]}）" + (f"  不足4米的帧 {fr[0]}–{fr[-1]}" if fr else ""); print(msg); A_LOG.append(msg)
    def A_obox(D, s, O, u, v, a0, a1, b0, b1, z0, z1, colfn):
        """有向长方体：水平位置 P = O + u·a + v·b（a∈[a0,a1)、b∈[b0,b1)），绝对高度 z∈[z0,z1) 米。colfn 可以是颜色，或 f(a, b, 离 z0 的高度) → 颜色/None。"""
        cs = [(O[0]+u[0]*a+v[0]*b, O[1]+u[1]*a+v[1]*b) for a in (a0, a1) for b in (b0, b1)]
        i0, j0 = A_c(min(c[0] for c in cs), min(c[1] for c in cs), s); i1, j1 = A_c(max(c[0] for c in cs), max(c[1] for c in cs), s)
        k0, k1 = int(round(z0/s)), int(round(z1/s))
        for i in range(i0, i1+1):
            for j in range(j0, j1+1):
                x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s; a = (x-O[0])*u[0]+(y-O[1])*u[1]; b = (x-O[0])*v[0]+(y-O[1])*v[1]
                if a0 <= a < a1 and b0 <= b < b1:
                    for k in range(k0, k1):
                        c = colfn(a, b, (k-k0+0.5)*s) if callable(colfn) else colfn
                        if c is not None: D[(i, j, k)] = c
    def A_mix(h1, f, m=0):
        c = hexc(h1); return (min(1.0, c[0]*f), min(1.0, c[1]*f), min(1.0, c[2]*f), m)
    def A_tree(D, s, x, y, h, r, kind="round", col="#3f7a2e", label="树", white=False, gz=None, force=False):
        """自建的树（细格）。kind: round 圆冠乔木 / willow 垂柳（枝条下垂）/ cone 塔形（柏、杉）/ palm 棕榈 / bare 落叶枯枝 / ball 修剪灌木球。
        h 总高、r 冠半径（米）。离镜头路线不足 4 米的自动不种，并记进 A_LOG。white=树干下段刷白（素材里行道树都刷白）。"""
        if not (X0+r+1 < x < X1-r-1 and Y0+r+1 < y < Y1-r-1): return False
        if gz is None: gz = ground_top(x, y)
        d, fr = A_route_d(x, y, gz, gz+h, r)
        if d < 4.0 and not force:
            A_LOG.append(f"[A净距] 没种：{label}({kind}) @({x:.0f},{y:.0f}) 高{h:.0f} 冠半径{r:.1f} —— 离路线只有 {d:.1f} m（帧 {fr}）"); return False
        if d < 6.0: A_LOG.append(f"[A净距] 提示：{label}({kind}) @({x:.0f},{y:.0f}) 离路线 {d:.1f} m（帧 {fr}）")
        i0, j0 = A_c(x, y, s); kg = int(math.floor((gz-1.5)/s)); kt = int(round((gz+h)/s)); R = r/s; base = hexc(col)
        def leaf(i, j, k, f=1.0):
            q = 0.78 + 0.44*A_rnd(i, j, k, 7); D.setdefault((i, j, k), (base[0]*q*f, base[1]*q*f, base[2]*q*f, 0))
        tk = hexc("#5b4a3a") + (0,); wk = hexc("#d9d5c9") + (0,)
        def trunk(k1, w=1):
            for k in range(kg, k1):
                for a_ in range(w):
                    for b_ in range(w): D[(i0+a_, j0+b_, k)] = wk if (white and gz+0.1 <= k*s < gz+1.3) else tk
        if kind == "ball":
            Ri = int(math.ceil(R))
            for a_ in range(-Ri, Ri+1):
                for b_ in range(-Ri, Ri+1):
                    for c_ in range(0, int(math.ceil(h/s))):
                        zc = (c_+0.5)*s
                        if (a_*a_+b_*b_)/(R*R) + ((zc-h*0.45)/(h*0.6))**2 <= 1.0: leaf(i0+a_, j0+b_, int(round(gz/s))+c_)
            return True
        if kind == "palm":                                                      # 细干 + 顶端一圈下垂的羽状叶
            for k in range(kg, kt-1): D[(i0, j0, k)] = hexc("#6e6252") + (0,)
            n_ = max(3, int(R))
            for q in range(8):
                an = q*math.pi/4 + 0.2
                for t_ in range(1, n_+1):
                    zz = kt-1 + int(round(1.6*math.sin(math.pi*t_/n_*0.8) - 2.2*(t_/n_)**2))
                    leaf(i0+int(round(math.cos(an)*t_)), j0+int(round(math.sin(an)*t_)), zz)
                    if t_ > 1: leaf(i0+int(round(math.cos(an)*t_)), j0+int(round(math.sin(an)*t_)), zz-1, 0.85)
            leaf(i0, j0, kt-1); leaf(i0, j0, kt)
            return True
        if kind == "bare":                                                      # 落叶树：细干 + 稀疏的枝梢（只留三成方块），梢上零星黄叶
            kc = int(round((gz+h-r)/s)); trunk(kc); Ri = int(math.ceil(R))
            for a_ in range(-Ri, Ri+1):
                for b_ in range(-Ri, Ri+1):
                    for c_ in range(-Ri, Ri+1):
                        q = (a_*a_+b_*b_+c_*c_)/(R*R)
                        if q <= 1.0 and A_rnd(i0+a_, j0+b_, kc+c_) > (0.72 if q > 0.3 else 0.5): D.setdefault((i0+a_, j0+b_, kc+c_), hexc("#7a6a4c" if A_rnd(a_, b_, c_, 3) > 0.3 else "#a8963e") + (0,))
            return True
        if kind == "cone":
            trunk(int(round((gz+h*0.2)/s)))
            for k in range(int(round((gz+h*0.15)/s)), kt):
                rr = R*(1.0 - ((k*s-gz)-h*0.15)/(h*0.85))**0.8; Ri = int(math.ceil(rr))
                for a_ in range(-Ri, Ri+1):
                    for b_ in range(-Ri, Ri+1):
                        if a_*a_+b_*b_ <= rr*rr+0.3 and (a_*a_+b_*b_ >= (rr-1.6)**2 or k >= kt-2): leaf(i0+a_, j0+b_, k, 0.8+0.3*(k*s-gz)/h)
            return True
        rv = r*(0.85 if kind == "round" else 1.0); zc = gz+h-rv; kc = int(round(zc/s)); Rv = rv/s; Ri = int(math.ceil(R)); Rvi = int(math.ceil(Rv))
        trunk(kc, 2 if (r >= 3 and s <= 0.5) else 1)
        for a_ in range(-Ri, Ri+1):
            for b_ in range(-Ri, Ri+1):
                for c_ in range(-Rvi, Rvi+1):
                    q = (a_*a_+b_*b_)/(R*R) + (c_*c_)/(Rv*Rv)
                    if 0.42 < q <= 1.0 and A_rnd(i0+a_, j0+b_, kc+c_) > 0.09: leaf(i0+a_, j0+b_, kc+c_, 0.82+0.26*(c_/Rv+1)/2)
                if kind == "willow" and 0.35 < (a_*a_+b_*b_)/(R*R) <= 1.0 and A_rnd(i0+a_, j0+b_, 3) > 0.45:      # 垂柳：外圈枝条成串垂下
                    kb = kc - int(Rv*math.sqrt(max(0.0, 1-(a_*a_+b_*b_)/(R*R)))); k1 = int(round((gz + 0.8 + 2.5*A_rnd(i0+a_, j0+b_, 5))/s))
                    for k in range(k1, kb): leaf(i0+a_, j0+b_, k, 0.9)
        return True
    def A_rock(D, s, x, y, la, lb, hh, ang=0.0, col="#6c554b", gz=None):
        """圆润的景石：半个椭球，长 la、宽 lb、高 hh（米），ang 为长轴方向（度）。"""
        if gz is None: gz = ground_top(x, y)
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); n_ = int(math.ceil(max(la, lb)/2/s))+1; i0, j0 = A_c(x, y, s); kg = int(round(gz/s))
        for a_ in range(-n_, n_+1):
            for b_ in range(-n_, n_+1):
                dx, dy = a_*s, b_*s; p_ = dx*ca+dy*sa; q_ = -dx*sa+dy*ca; e = (p_/(la/2))**2 + (q_/(lb/2))**2
                if e <= 1.0:
                    for k in range(-3, int(math.ceil(hh*math.sqrt(1-e)*(0.85+0.3*A_rnd(i0+a_//2, j0+b_//2, 9))/s))):
                        D[(i0+a_, j0+b_, kg+k)] = A_mix(col, 0.82+0.36*A_rnd(i0+a_, j0+b_, kg+k, 4))
    def A_fix_roads():
        """入口一带的车行道订正（10 和 12 两个模块都要用，只做一次）。依据：V03 t21、V10 t36、卫星图——门内、入口大道、湖东主路都是浅灰水泥路面，不是深色沥青。"""
        if "roads" in A_DONE: return
        A_DONE.add("roads"); CONC = "#c4c0b9"                                   # 浅灰水泥（估：V10 t36 路面受光面，压暗一点留给日照）
        for r in list(sd["roads"]):
            if r.get("id") == 376384755 and not r.get("_a"):                    # 凤鸣路：OSM 是一整条绕校区的线，只改湖东这一段
                L = r["line"]; q = min(range(len(L)), key=lambda t_: math.hypot(L[t_][0]-316, L[t_][1]+290))
                sd["roads"].append(dict(r, line=L[1:q+1], w=9, col=CONC, _a=1))  # (407,-400)…(316,-290)：湖东主路，宽约 9 m（V10 t36）
                sd["roads"].append(dict(r, line=L[:2], skip=True, _a=1))        # (361,-503)→(407,-400)：OSM 简化线斜穿东门体和草坪，实际没有这条路（卫星图），门前硬地用卫星底色
                r["line"] = L[q:]; r["_a"] = 1
            elif r.get("id") == 1216773026: r["skip"] = True                    # 穿门的中线：门内硬地在 ground 阶段按卫星图整片上色，不再画成一条带
            elif r.get("id") in (1216773025, 376384759): r["w"] = 8; r["col"] = CONC     # 入口大道东西两条车行道，各宽约 8 m（估：卫星图浅色带宽）
    # ==== A组公用工具结束 ====

# 门线的两端（两侧小雨棚靠车道一端），门内硬地范围。位置来自卫星图上伸缩门的暗线 (352,-441.5)—(386,-454.5) 与 OSM 门体轮廓。
GT_OW, GT_OE = (348.6, -443.1), (385.2, -460.2)                                 # 两个门体"朝外、靠车道"的那个角（OSM 16821284）
GT_AW, GT_BW = (-0.932, 0.362), (0.362, 0.932)                                  # 西门体：a 背离车道，b 由外向内（进深）
GT_AE, GT_BE = (0.911, -0.411), (0.411, 0.911)                                  # 东门体
GT_GW = (GT_OW[0]+GT_AW[0]*-5.2+GT_BW[0]*2.9, GT_OW[1]+GT_AW[1]*-5.2+GT_BW[1]*2.9)
GT_GE = (GT_OE[0]+GT_AE[0]*-5.2+GT_BE[0]*4.4, GT_OE[1]+GT_AE[1]*-5.2+GT_BE[1]*4.4)
GT_L = math.hypot(GT_GE[0]-GT_GW[0], GT_GE[1]-GT_GW[1]); GT_U = ((GT_GE[0]-GT_GW[0])/GT_L, (GT_GE[1]-GT_GW[1])/GT_L); GT_N = (GT_U[1], -GT_U[0])   # GT_N 朝校外
GT_P = lambda t, f: (GT_GW[0]+GT_U[0]*t+GT_N[0]*f, GT_GW[1]+GT_U[1]*t+GT_N[1]*f)
GT_APRON = [(351.5, -441.0), GT_P(0, 0.5), GT_P(GT_L, 0.5), (387.5, -453.5), (397, -440), (399, -425), (402, -408), (405, -398), (370, -396), (366, -408), (360, -423), (355, -434)]
GT_FLAT = [(320, -436), (344, -429), (360, -423), (370, -396), (405, -398), (399, -425), (398, -448), (408, -470), (408, -480), (386, -484), (350, -484), (336, -462), (320, -444)]   # 门口这片硬地是平的（V03 t21）：SRTM 30 米高程在这里有 2 m 的假台阶，取中位数整平
GT_CONC = "#b8b1a8"                                                             # 门内浅色水泥地（V03 t21 取样 #dacdc3，略压暗）

if PHASE == "early":
    A_fix_roads()

if PHASE == "ground":
    # 门内喇叭口硬地：一整片浅色水泥（V03 t21 全景；范围按卫星图描）。原来按 OSM 中线画的深色沥青带已在 A_fix_roads 里取消。
    for (i, j) in raster(GT_APRON): COL[i, j] = hexc(GT_CONC)
    GT_FC = [c for c in raster(GT_FLAT) if not WATER[c]]
    if GT_FC:
        GT_LV = int(np.median([G[c] for c in GT_FC]))
        for c in GT_FC: G[c] = GT_LV

if PHASE == "ground05":
    # 岗亭前的白色斜线导流带、门内通向大道分隔带两角的白色虚线（V03 t21 全景与放大_岗亭）。线宽 0.5 m 是格子大小，实际约 0.15 m。
    WHT = hexc("#eeeeea")
    if GT_FC:
        for (i, j) in GT_FC: Z2[2*i:2*i+2, 2*j:2*j+2] = (GT_LV+1)*2
    def gt_line(p0_, p1_, dash=0.0):
        n_ = int(math.hypot(p1_[0]-p0_[0], p1_[1]-p0_[1])/0.25)+1
        for q in range(n_+1):
            if dash and (q*0.25) % (2*dash) >= dash: continue
            i2, j2 = A_c(p0_[0]+(p1_[0]-p0_[0])*q/n_, p0_[1]+(p1_[1]-p0_[1])*q/n_, 0.5)
            if inb2(i2, j2): COL05[i2, j2] = WHT
    tb = GT_L*0.5 + 1.4                                                         # 岗亭中心在门线上的位置（见 fine 阶段）
    c1, c2, c3, c4 = GT_P(tb-1.6, 2.6), GT_P(tb+1.6, 2.6), GT_P(tb+3.6, 10.0), GT_P(tb-3.6, 10.0)
    for a_, b_ in ((c1, c2), (c2, c3), (c3, c4), (c4, c1)): gt_line(a_, b_)
    for q in range(1, 6):                                                       # 梯形里的斜线
        f_ = 2.6 + q*1.25; wd = 1.6 + 2.0*(f_-2.6)/7.4; gt_line(GT_P(tb-wd, f_), GT_P(tb+wd*0.2, min(10.0, f_+1.6)))
    gt_line(GT_P(tb-1.8, -3.0), (387.0, -393.5), 2.0); gt_line(GT_P(tb+1.8, -3.0), (402.5, -399.5), 2.0)
    for t_ in (tb-5.2, tb+5.2):                                                 # 两条车道外侧的白实线
        gt_line(GT_P(t_, -7.0), GT_P(t_, 8.0))

if PHASE == "fine":
    # ====================== 东南门（依据：东南门与校名石/依据.md 第 2、3 节；V03 t21 全景与两张放大、V09 t0 放大_两侧门体暮色、卫星图）======================
    GATED = {}; s = 0.2
    ST1, ST2, STJ = "#cdd0d5", "#c2c5cb", "#a9adb4"                              # 浅灰石材（V03 受光 #dadce1 / 暮色 #8f9199 之间），STJ 为水平分缝
    GLD = H3("#2c4253", 1); GLB = H3("#57748b", 1); MUL = H3("#8f9aa6")          # 柱间深色玻璃 #395569 压暗；内侧玻璃盒 #57748b；铝框
    def gt_body(O, ua, ub, La, Lb, zg):
        """门体：外圈每面 3 根约 2 m 宽的石材扁柱（柱面约 10 道水平缝）+ 柱间通高深色玻璃窄缝，柱顶一圈石檐板，总高 8 m（建筑表）。屋面中间按卫星图是深灰色。"""
        def cf(a, b, z):
            da, db = min(a, La-a), min(b, Lb-b); m_ = min(da, db)
            if z >= 7.8: return H3(ST1) if m_ < 0.8 else H3("#5d6066")
            if m_ > 0.5: return None
            if z >= 7.0: return H3(ST2) if m_ <= 0.25 else None                 # 檐板（约 1 m 高）
            c, L = (a, La) if db <= da else (b, Lb); sl = (L-6.0)/2
            pier = c < 2.0 or (2.0+sl <= c < 4.0+sl) or c >= 4.0+2*sl
            if pier: return (H3(STJ) if (z % 0.7) < 0.2 and z > 0.3 else H3(ST1)) if m_ <= 0.25 else None
            return GLD if m_ > 0.25 else None                                   # 玻璃缝退进 0.2 m
        A_obox(GATED, s, O, ua, ub, 0, La, 0, Lb, zg-0.6, zg+8.0, lambda a, b, z: cf(a, b, z-0.6))
    def gt_glassbox(O, ua, ub, zg):
        """朝车道一侧凸出的玻璃盒：比石柱矮（约 6 m），朝车道面 6 列 × 5 行分格（V03 t21 放大图）。凸出约 2 m 为估。"""
        def cf(a, b, z):
            if z >= 5.8: return H3("#9aa0a6")
            m_ = min(a+2.0, b, 6.2-b)                                           # 三个露明的面（第四面贴着石柱）
            if m_ > 0.25: return None
            grid = (b % 1.033) < 0.2 if a+2.0 <= m_ + 1e-6 else ((a+2.0) % 1.0) < 0.2
            return MUL if grid or (z % 1.16) < 0.2 else GLB
        A_obox(GATED, s, O, ua, ub, -2.0, 0, 0, 6.2, zg-0.6, zg+6.0, lambda a, b, z: cf(a, b, z-0.6))
    def gt_canopy(O, ua, ub, b0, zg):
        """人行闸机通道的小雨棚：蓝色弧顶，高约 3 m、长约 3.2 m（沿门线）、宽 2.8 m，棚下蓝色闸机（V03 t21 放大图；尺寸按岗亭比例估）。"""
        def cf(a, b, z):
            bb_ = (b-b0)/2.8; arch = 2.5 + 0.2*int(round(2.4*(1-(2*bb_-1)**2)))  # 弧顶：两边低中间高，方块化成台阶
            if arch <= z < arch+0.2: return H3("#2f6fc0", 1)
            if z < arch:
                corner = (a < -4.95 or a > -2.25) and (bb_ < 0.09 or bb_ > 0.91)
                if corner: return H3("#8a8f96")
                if a < -4.95 and 0.2 < z < 2.3: return H3("#8fb3d1", 1) if (int(b/0.2)+int(z/0.2)) % 5 else H3("#8a8f96")   # 靠车道一端的玻璃挡板
                if z < 1.0 and bb_ > 0.3 and bb_ < 0.7 and (int((a+5.2)/0.2) % 5) in (1, 2): return H3("#1f4fa0")           # 闸机
            return None
        A_obox(GATED, s, O, ua, ub, -5.2, -2.0, b0, b0+2.8, zg, zg+3.4, cf)
    zW, zE = ground_top(GT_OW[0]-3, GT_OW[1]+4), ground_top(GT_OE[0]+3, GT_OE[1]+4)
    gt_body(GT_OW, GT_AW, GT_BW, 8.6, 9.1, zW); gt_glassbox(GT_OW, GT_AW, GT_BW, zW); gt_canopy(GT_OW, GT_AW, GT_BW, 2.7, ground_top(*GT_GW))
    gt_body(GT_OE, GT_AE, GT_BE, 8.5, 9.0, zE); gt_glassbox(GT_OE, GT_AE, GT_BE, zE); gt_canopy(GT_OE, GT_AE, GT_BE, 4.2, ground_top(*GT_GE))
    # 弧形翼墙（OSM 轮廓的弧形部分）：与门体同高的石柱 + 柱间较矮的深色玻璃（V09 t0 左缘：玻璃顶约在柱高的 8 成）。柱距 5 m（柱 2 m + 玻璃 3 m）为估，素材只能确认"至少 4 根柱"。
    WINGS = (([(341.4, -437.7), (338.8, -437.5), (335.7, -437.3), (333.2, -437.2), (330.5, -437.4), (327.4, -437.9), (324.8, -438.5), (322.8, -439.1), (323.0, -440.9), (325.3, -440.3), (327.9, -439.7), (330.7, -439.3), (333.2, -439.1), (335.7, -439.1), (338.4, -439.3), (340.8, -440.0)], (341.1, -438.9), zW),
             ([(394.1, -461.7), (396.0, -463.5), (398.2, -465.5), (400.0, -467.2), (401.8, -469.4), (403.5, -472.0), (404.9, -474.2), (405.9, -476.1), (404.4, -477.2), (403.3, -475.1), (401.9, -472.8), (400.3, -470.5), (398.7, -468.6), (396.9, -466.8), (394.9, -464.9), (392.7, -463.8)], (393.4, -462.8), zE))
    for wpoly, w0, zg in WINGS:
        dist = lambda x, y, w0=w0: math.hypot(x-w0[0], y-w0[1])
        pier = lambda x, y, dist=dist: (dist(x, y) % 5.0) >= 3.0
        fine_building(GATED, [wpoly], s, lambda x, y, pier=pier: 8.0 if pier(x, y) else 6.2,
                      lambda x, y, z, nrm, pier=pier: (H3(STJ) if (z % 0.7) < 0.2 and z > 0.3 else H3(ST1)) if pier(x, y) else (H3("#46596a") if (z % 3.0) < 0.2 else GLD),
                      lambda x, y, pier=pier: H3(ST1) if pier(x, y) else H3("#5d6066"), base=zg)
    # 门线上的东西：伸缩门、白护栏、岗亭岛、道闸（V03 t21 全景与两张放大；沿门线的分段长度按岗亭宽 2.8 m 的比例估）
    U, N = GT_U, GT_N; tb = GT_L*0.5 + 1.4; SIL = "#8d8a8d"
    for t0_, t1_, hd in ((0.0, tb-5.7, tb-5.7), (tb+5.7, GT_L, tb+5.7)):        # 两道不锈钢伸缩门：高约 1.5 m，菱形格栅（方块化成隔格镂空）
        zg = ground_top(*GT_P((t0_+t1_)/2, 0))
        A_obox(GATED, s, GT_GW, U, N, t0_, t1_, -0.15, 0.15, zg, zg+1.6,
               lambda a, b, z: A_mix(SIL, 1.15) if z > 1.4 else (A_mix(SIL, 1.0) if (int(a/0.2)+int(z/0.2)) % 2 == 0 else None))
        A_obox(GATED, s, GT_GW, U, N, hd - (0.7 if t0_ == 0 else 0.0), hd + (0.0 if t0_ == 0 else 0.7), -0.3, 0.3, zg, zg+1.5, A_mix(SIL, 0.85))   # 门头机箱
    for t_ in (tb-5.2, tb+5.2):                                                 # 车道外侧各一排约 1.1 m 高的白色护栏，顺着车道方向
        zg = ground_top(*GT_P(t_, -2))
        A_obox(GATED, s, GT_GW, U, N, t_-0.14, t_+0.14, -7.0, 2.4, zg, zg+1.2,
               lambda a, b, z: H3("#f1f1ee") if (z > 1.0 or 0.2 < z < 0.4 or int((b+7.0)/0.2) % 3 == 0) else None)
    zg = ground_top(*GT_P(tb, 0))
    A_obox(GATED, s, GT_GW, U, N, tb-1.8, tb+1.8, -3.6, 4.6, zg, zg+0.2, H3("#a9a8a4"))                        # 岗亭下的小岛（路缘高度 0.2 m）
    def booth(a, b, z):                                                         # 灰色金属岗亭约 2.8 × 4 m、高 2.6 m，平顶略出挑
        a -= tb
        if z >= 2.4: return H3("#b7bbc0")
        if abs(a) > 1.4 or abs(b) > 2.0: return None
        if abs(a) < 1.2 and abs(b) < 1.8: return None
        if 1.0 <= z < 1.8 and not (abs(a) > 1.2 and abs(b) > 1.8): return H3("#5f86a8", 1) if (int((a+b)/0.2) % 6) else H3("#8d9196")
        return H3("#8d9196")
    A_obox(GATED, s, GT_GW, U, N, tb-1.6, tb+1.6, -2.2, 2.2, zg+0.2, zg+2.8, booth)
    for sg in (-1, 1):                                                          # 岛头 2 个石球
        bx, by = GT_P(tb+sg*1.0, 4.1); i0, j0 = A_c(bx, by, s); kg = int(round((zg+0.2)/s))
        for a_ in range(-1, 2):
            for b_ in range(-1, 2):
                for c_ in range(3):
                    if abs(a_)+abs(b_)+abs(c_-1) <= 2: GATED[(i0+a_, j0+b_, kg+c_)] = H3("#b9b4aa")
    for t0_, t1_, f_ in ((tb-5.0, tb-1.9, -2.6), (tb+1.9, tb+5.0, 1.2)):         # 两根红白道闸杆（西侧车道在门线内侧、东侧在外侧，V03 t21 放大图）
        A_obox(GATED, s, GT_GW, U, N, t0_, t1_, f_-0.14, f_+0.14, zg+0.9, zg+1.1, lambda a, b, z: H3("#d8322a") if int(a/0.4) % 2 else H3("#f1f1ee"))
        tt = t1_ if t0_ < tb-3 else t0_; A_obox(GATED, s, GT_GW, U, N, tt-0.2, tt+0.2, f_-0.3, f_+0.3, zg+0.2, zg+1.2, H3("#c9442e"))
    fine_mesh(GATED, s, "东南门"); A_clear(GATED, s, "东南门（门体、伸缩门、岗亭、护栏）")

    # ====================== 校名石（依据：依据.md 第 4 节；V09 t0 放大_校名石正面、V10 t0、V03 t21 画面底部；位置按卫星图花坛中心）======================
    # 横卧长条花岗岩，长约 8 m、最高约 2.1 m：正面看最高点偏左约 1/3，左端陡、右侧长缓坡（V09 放大图量取，比例尺按石长 8 m）。厚约 1.1 m 为估；背面无素材，做成与正面相同的石面。
    ST = {}; s = 0.2
    txt = next(o for o in bpy.data.objects if o.name.startswith("东南门_校名金字"))
    th = txt.rotation_euler.z; su = (math.cos(th), math.sin(th)); sn = (math.sin(th), -math.cos(th))          # su 沿石长（正面看从左到右），sn 朝正面（朝校门外）
    scx, scy = 361.3, -468.6; gz = ground_top(scx, scy); kg = int(round(gz/s))  # 花坛中心：卫星图量取
    PROF = [(0.0, 0.75), (0.3, 1.25), (1.2, 1.85), (2.6, 2.1), (3.6, 2.1), (5.0, 1.9), (6.5, 1.5), (7.6, 1.05), (8.0, 0.75)]   # (离左端的距离, 高出花面) 米
    def st_top(a):
        for (a0, h0), (a1, h1) in zip(PROF[:-1], PROF[1:]):
            if a0 <= a <= a1: return h0 + (h1-h0)*(a-a0)/(a1-a0)
        return 0.0
    KF = kg + 2                                                                 # 花面高度（路缘 0.2 m + 花 0.2 m）
    for i in range(int((scx-8-X0)/s), int((scx+8-X0)/s)):
        for j in range(int((scy-8-Y0)/s), int((scy+8-Y0)/s)):
            x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s; a_ = (x-scx)*su[0] + (y-scy)*su[1]; b_ = (x-scx)*sn[0] + (y-scy)*sn[1]
            e = (a_/6.75)**2 + (b_/3.25)**2
            if e <= 1.0:                                                         # 椭圆花坛约 13.5 × 6.5 m：浅色路缘约 0.2–0.3 m 高；V09 的状态 = 红色草花 #832631 + 外圈黄色草花（三段素材三种花色都有据，取最鲜艳的一种）
                rim = e > 0.90
                for k in range(kg-4, kg+1): ST[(i, j, k)] = H3("#b9b5ad") if rim else H3("#3d2a1c")
                if not rim:
                    r_ = A_rnd(i, j, 1)
                    if e > 0.66: ST[(i, j, kg+1)] = H3("#e2b21c") if r_ > 0.25 else H3("#5f8f2c")
                    else: ST[(i, j, kg+1)] = H3("#b3202f") if r_ > 0.3 else (H3("#8c1b2a") if r_ > 0.08 else H3("#3f7d2c"))
            al = a_ + 4.0
            if 0.0 <= al <= 8.0:
                hw = 0.55*min(1.0, (al+0.25)/0.7, (8.25-al)/0.7)
                if abs(b_) <= hw:
                    top = st_top(al) - 0.22*(abs(b_)/0.55)**2
                    for k in range(kg+1, KF+int(round(top/s))):
                        r_ = A_rnd(i, j, k, 2); ST[(i, j, k)] = H3("#aaa399") if r_ > 0.3 else (H3("#989186") if r_ > 0.08 else H3("#b9b3a8"))   # 浅灰偏暖的花岗岩颗粒
    for al, bf, rr, hh in ((-1.4, 0.5, 0.8, 0.9), (-0.2, 1.2, 0.85, 1.0), (7.9, 1.1, 0.85, 1.0), (9.1, 0.5, 0.8, 0.9)):   # 石头两端各 2 丛苏铁：贴地的大丛、高约 1–1.2 m、没有明显的干（V09 t0）
        cx_, cy_ = scx + su[0]*(al-4.0) + sn[0]*bf, scy + su[1]*(al-4.0) + sn[1]*bf; i0, j0 = A_c(cx_, cy_, s); n_ = int(rr/s)+1
        for a_ in range(-n_, n_+1):
            for b_ in range(-n_, n_+1):
                d_ = math.hypot(a_, b_)*s
                if d_ > rr: continue
                zt = hh*math.cos(d_/rr*1.35)**0.6 if d_/rr*1.35 < 1.5 else 0.0; spoke = (math.atan2(b_, a_)*10/math.pi) % 2 < 1.15   # 羽叶向四周披散：外圈隔一条留空
                for k in range(KF, KF+max(1, int(round(zt/s)))):
                    if d_ < rr*0.55 or spoke: ST[(i0+a_, j0+b_, k)] = A_mix("#2c5f2a", 0.8+0.5*A_rnd(i0+a_, j0+b_, k))
    fine_mesh(ST, s, "校名石"); A_clear(ST, s, "校名石与花坛")
    bpy.data.objects["东南门_校名石"].hide_render = True; bpy.data.objects["东南门_校名石"].hide_viewport = True
    # 金字：上排"安徽工业大学"字串长约为石长的 65%（V09 放大图：石 415–1320 px，字 555–1150 px）→ 5.2 m，字心高出花面约 0.95 m；
    # 下排小号英文 ANHUI UNIVERSITY OF TECHNOLOGY（V10 t0 读出 ANHUI UNIVERSITY OF、V03 t21 读出 …UNIVERSITY OF TECHNOLOGY），与上排等宽、字心高出花面约 0.45 m。字体是近似（实物为手写体/衬线体）。
    def st_place(o, width, zc):
        sc_ = width/max(o.dimensions.x, 0.1); o.scale = (o.scale[0]*sc_, o.scale[1]*sc_, o.scale[2]*sc_); o.rotation_euler.x = math.pi/2
        bpy.context.view_layer.update()
        bb = [o.matrix_world @ mathutils.Vector(c) for c in o.bound_box]; bx = sum(v.x for v in bb)/8; by = sum(v.y for v in bb)/8; bz = sum(v.z for v in bb)/8
        o.location.x += scx + sn[0]*0.74 - bx; o.location.y += scy + sn[1]*0.74 - by; o.location.z += KF*s + zc - bz   # 石面是方块台阶（石头斜放），字浮在最外一格之外约 0.05 m
    st_place(txt, 5.2, 0.98)
    en = txt.copy(); en.data = txt.data.copy(); en.name = "东南门_校名金字_英文行"; en.data.body = "ANHUI UNIVERSITY OF TECHNOLOGY"
    for c_ in (txt.users_collection or [bpy.context.scene.collection]): c_.objects.link(en)
    bpy.context.view_layer.update(); st_place(en, 5.0, 0.42)

    # ====================== 门内两侧的大树（V03 t21、V09 t0：门内两侧是成片的圆冠大树，树干刷白；树位按卫星图树冠，株数为估）======================
    GT_TR = {}; s = 0.5
    for x, y, h, r in ((333, -430, 10, 3.8), (340.5, -426, 9, 3.3), (346, -421.5, 9, 3.3), (336, -421, 8, 3.0), (361, -402, 10, 3.8), (357.5, -414, 9, 3.3), (362.5, -423, 8, 3.0), (352, -398, 8, 3.0),   # 西侧：门卫房后、单车停放点旁、门内花坛里
                       (404, -436, 10, 3.8), (409, -446, 9, 3.5), (402.5, -451, 8, 3.0), (407, -424, 9, 3.3), (410, -412, 9, 3.3)):                                                                     # 东侧草坪沿路
        A_tree(GT_TR, s, x, y, h, r, "round", "#3f7a2e", "门内大树", white=True)
    fine_mesh(GT_TR, s, "东南门树")
    for m_ in A_LOG: print(m_)
    print("[A] 地面高度 门体", zW, zE, "石", gz, "门线", [ground_top(*GT_P(t_, 0)) for t_ in (0, 8, 16, 24, 30)])
