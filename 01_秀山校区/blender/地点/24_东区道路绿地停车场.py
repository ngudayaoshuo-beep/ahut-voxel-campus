# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。
东区道路、绿地、球场、停车场（教一北侧来路、大篮球场、北面东西向路、冶金楼南面的园林停车场）。第三轮：对照素材订正。
依据：参考/地点依据/东区道路绿地停车场/（依据.md、参考帧）+ 参考/核对_第三轮/东区道路绿地停车场.md + 卫星图 数据/sat_z19.jpg。
注意：这一片 OSM 道路中线比卫星影像上的实际路面偏东/偏北约 5–6 m（地面上的东西卫星图没有倾斜位移，可信），所以这几条路按卫星图重新定位。
凡写"估"的数字 = 素材里量不出精确值，按注明的办法估的。"""
if PHASE == "early":
    # ================= 一、教一北侧来路：两条车道 + 中央绿岛（矮棕榈）+ 两侧成排行道树 [参考帧 V11_t3；卫星图] =================
    # 中央绿岛中线（卫星图量）：从 (452.5,-19) 到 (471,-105) 的一条直线；绿岛宽约 5 m，分两段（t=0–40、49–88 m），中间是人行横道。
    # （核对清单写"分 3 段"，卫星图和 V11_t3 都只看到 2 段，按图。）
    B24_O = (452.5, -19.0); B24_D = (0.2103, -0.9776); B24_N = (0.9776, 0.2103)      # 沿路方向（向南）、垂直方向（向东）
    B24_SEG = ((0.0, 40.0), (49.0, 88.0))
    def b24_pt(t, o): return (B24_O[0]+t*B24_D[0]+o*B24_N[0], B24_O[1]+t*B24_D[1]+o*B24_N[1])
    for b24_r in sd["roads"]:                                                  # OSM 的两条中线（一条正压在绿岛上，一条压在东侧人行道上）不用，按卫星图重画
        b24_l = b24_r["line"]
        if b24_r["kind"] == "living_street" and all(440 < p[0] < 490 and -115 < p[1] < -5 for p in b24_l) and (len(b24_l) >= 6 or (len(b24_l) == 2 and abs(b24_l[0][1]+59) < 2)): b24_r["skip"] = True
        # ================= 二、北面东西向路：北车道 + 密植行道树的分隔带 + 南车道 [卫星图；依据.md 第 7 节] =================
        # 卫星图量：南车道中线 y≈31、分隔带 y 34.5–40、北车道中线 y≈43.5；OSM 两条线在 y≈37.5 和 48，南边那条正压在分隔带上 → 平移
        if b24_r["kind"] == "residential" and any(abs(p[0]-650) < 1.5 and abs(p[1]-37) < 1.5 for p in b24_l):
            b24_r["line"] = [(p[0], p[1]-6.5) if (500 <= p[0] <= 666 and p[1] > 30) else tuple(p) for p in b24_l]
        if b24_r["kind"] == "residential" and any(abs(p[0]-586) < 1.5 and abs(p[1]-49) < 1.5 for p in b24_l) and any(abs(p[0]-440) < 1.5 for p in b24_l):
            b24_r["line"] = [(p[0], p[1]-4.5) if p[0] >= 495 else tuple(p) for p in b24_l]
        # ================= 三、冶金楼南面的园林停车场：环形车道按卫星图定位（中间东西向车道 y≈88，北车道 y≈128，东侧车道 x≈581.5）=================
        if b24_r["kind"] == "residential" and len(b24_l) == 3 and abs(b24_l[0][0]-489) < 1.5 and abs(b24_l[0][1]-94) < 1.5:
            b24_r["line"] = [(489, 88), (581.5, 88), (581.5, 43.5)]; b24_r["w"] = 6.5
        if b24_r["kind"] == "residential" and len(b24_l) == 3 and abs(b24_l[0][0]-585) < 1.5 and abs(b24_l[0][1]-95) < 1.5:
            b24_r["line"] = [(581.5, 88), (581.5, 128), (489, 128)]; b24_r["w"] = 6.0
    sd["roads"].append({"id": 9024001, "kind": "living_street", "line": [b24_pt(-9.0, -6.3), b24_pt(93.0, -6.3)], "w": 7.8, "col": "#a9a6a0"})     # 西车道（宽 7.8 m，卫星图量）
    sd["roads"].append({"id": 9024002, "kind": "living_street", "line": [b24_pt(-9.0, 6.9), b24_pt(93.0, 6.9)], "w": 8.8, "col": "#a9a6a0"})       # 东车道（宽 8.8 m，卫星图量）
    try: B24_RF = json.load(open(os.path.join(HERE, "..", "路线", "route_frames_v11.json"), encoding="utf-8"))["frames"][::4]
    except Exception: B24_RF = []
    def b24_add(x_, y_, kind, ztop=34.0):
        if any((t[0]-x_)**2+(t[1]-y_)**2 < 12 for t in trees): return
        if any((f[0]-x_)**2+(f[1]-y_)**2 < 36 and f[2] < ztop+4 for f in B24_RF): return      # 离镜头路线水平不到 6 m 且镜头不够高的不加
        trees.append([x_, y_, kind])
    def b24_trees():
        n0 = len(trees)
        def onroad(t):
            tt = (t[0]-B24_O[0])*B24_D[0]+(t[1]-B24_O[1])*B24_D[1]; oo = (t[0]-B24_O[0])*B24_N[0]+(t[1]-B24_O[1])*B24_N[1]
            return -12 < tt < 95 and -11.0 < oo < 11.8
        trees[:] = [t for t in trees if not onroad(t) and not (486 <= t[0] <= 542 and -83 <= t[1] <= 2.5)
                    and not (492 <= t[0] <= 586 and 25 <= t[1] <= 133 and (abs(t[1]-31) < 4 or abs(t[1]-43.5) < 4 or abs(t[1]-88) < 4 or abs(t[1]-128) < 3.5 or t[0] > 577))]
        for q in range(15):                                                    # 两侧成排圆冠行道树，间距约 6 m [V11_t3]；离车道边约 1.5 m（卫星图）
            b24_add(*b24_pt(2.0+q*6.0, 12.8), 1); b24_add(*b24_pt(2.0+q*6.0, -13.4), 1)
        # 第六轮：大篮球场四周的树带 [V08 t42/t43 放大、V11 t3 左侧、卫星图深色带]：西侧两行、北侧两行圆冠树，南侧一片大树，株距 5–5.5 m 为估（冠幅相接）
        for q in range(17): b24_add(482.8+(q % 2)*0.8, -81.0+q*5.2, 1); b24_add(477.5+(q % 3)*0.7, -78.0+q*5.2, 1 if q % 2 else 0)
        for q in range(12): b24_add(487.0+q*5.2, 5.5+(q % 2)*0.8, 1); b24_add(489.5+q*5.2, 11.5, 0 if q % 2 else 1)
        for q in range(9): b24_add(488.0+q*6.4, -87.5-(q % 2)*1.5, 0); b24_add(491.0+q*6.4, -95.0-(q % 3), 0)
        for q in range(10): b24_add(497.0+q*6.0, 18.5+(q % 2)*2.0, 0)
        for x_ in range(508, 650, 6): b24_add(float(x_), 37.3, 1)              # 东西向路分隔带：一排密植行道树（卫星图上是连续的深色树带）；株距 6 m 为估
        # 园林停车场 [V07 t23.2/t23.5/t23.9 画面右侧（夏季）、V01_t0（秋季）；卫星图]：树很多的花园式停车场，目测 30 棵以上；每棵位置为估
        for x_ in range(508, 576, 8): b24_add(float(x_), 135.5, 1)             # 紧贴冶金北长条南墙一整排圆冠乔木，约 9 棵
        for x_ in range(512, 572, 8): b24_add(float(x_), 94.5, 1); b24_add(float(x_)+4, 81.5, 1)    # 中间车道两侧各一排（树下是垂直车位）
        for (x_, y_) in ((507, 114), (517, 108), (526, 119), (534, 110), (548, 113), (561, 108), (572, 117), (541, 122),   # 车道之间的草坪上零散乔木
                         (507, 70), (519, 61), (533, 68), (546, 59), (559, 70), (570, 61), (526, 53)): b24_add(float(x_), float(y_), 1)
        print("[24] 补树", len(trees)-n0)
    b24_trees()
    B24_COURTS = [p["poly"] for p in sd["pitches"] if p.get("sport") == "basketball" and all(480 < q[0] < 550 and -90 < q[1] < 20 for q in p["poly"])]
    def b24_paint(s, n1, n2):
        i0 = max(0, int((425-X0)/s)); i1 = min(n1, int((660-X0)/s)); j0 = max(0, int((-116-Y0)/s)); j1 = min(n2, int((142-Y0)/s))
        if i0 >= i1 or j0 >= j1: return None
        XX, YY = np.meshgrid(X0+(np.arange(i0, i1)+0.5)*s, Y0+(np.arange(j0, j1)+0.5)*s, indexing="ij")
        CL = np.zeros(XX.shape + (3,), np.float32); CM = np.zeros(XX.shape, bool)
        def paint(m_, h_): CL[m_] = hexc(h_); CM[m_] = True
        fine = s < 1
        # ---- 大篮球场：整块浅灰水泥地 #c8c1b0，9 片（3 列 × 3 排，OSM），长轴南北 [卫星图、V08_t41、V01_t0] ----
        paint((XX >= 487) & (XX <= 541) & (YY >= -82) & (YY <= 2), "#c8c1b0")
        if fine:
            for poly in B24_COURTS:
                x0_, x1_ = min(p[0] for p in poly), max(p[0] for p in poly); y0_, y1_ = min(p[1] for p in poly), max(p[1] for p in poly); xc, yc = (x0_+x1_)/2, (y0_+y1_)/2
                ins = (XX >= x0_) & (XX <= x1_) & (YY >= y0_) & (YY <= y1_)
                ln = (XX < x0_+0.5) | (XX > x1_-0.5) | (YY < y0_+0.5) | (YY > y1_-0.5) | (np.abs(YY-yc) < 0.25) | (np.abs(np.hypot(XX-xc, YY-yc)-1.8) < 0.3)
                for ye, sg in ((y0_, 1), (y1_, -1)):                           # 两端的限制区（标准篮球场画线；卫星图上能看到淡淡的线）
                    dd = (YY-ye)*sg; ln |= (np.abs(XX-xc) < 2.7) & (dd < 5.8) & ((np.abs(np.abs(XX-xc)-2.45) < 0.25) | (np.abs(dd-5.55) < 0.25))
                paint(ins & ln, "#f2f2f0")
        # ---- 小球场（x 562–600, y -47…-10）：卫星图上是一块长方形硬地；用途、画线无依据，只把形状改成长方形 ----
        paint((XX >= 562.5) & (XX <= 600) & (YY >= -47) & (YY <= -10), "#b9b5ad")
        # ---- 来路西侧行道树外的一条停车带（深灰、白色车位线）[V11 t3 右侧；卫星图 x 425–445 的浅色带] ----
        T0_ = (XX-B24_O[0])*B24_D[0]+(YY-B24_O[1])*B24_D[1]; O0_ = (XX-B24_O[0])*B24_N[0]+(YY-B24_O[1])*B24_N[1]
        PKW = (T0_ > 0) & (T0_ < 92) & (O0_ > -23.0) & (O0_ < -15.5); paint(PKW, "#96938d")
        if fine: paint(PKW & (O0_ < -18.0) & ((T0_ % 2.7) < 0.5), "#dedcd6")
        paint((T0_ > -6) & (T0_ < 93) & (((O0_ >= -15.5) & (O0_ < -10.2)) | ((O0_ >= 11.3) & (O0_ < 14.5))), "#b89c8c")     # 两侧红褐色砖人行道 [V11 t3、V08 t44]
        # ---- 来路北端的大路口：整片浅色水泥，一直铺到北面 [V01 t3 放大、V08 t44 放大、卫星图]；沥青路从 x≈456 才开始 ----
        NJ = [(429, 25), (432, -16), (461, -16), (457, 22), (455, 45), (441, 48), (436, 70), (430, 92), (418, 92), (428, 48)]
        NM = np.zeros(XX.shape, bool)
        for q in range(len(NJ)):
            (x1, y1), (x2, y2) = NJ[q], NJ[(q+1) % len(NJ)]
            if y1 != y2: NM ^= ((y1 > YY) != (y2 > YY)) & (XX < x1+(YY-y1)*(x2-x1)/(y2-y1))
        paint(NM, "#bdb6ab"); paint(NM & (YY > 24) & (YY < 28) & ((XX % 1.6) < 0.8), "#e4e2dc")
        # ---- 来路的中央绿岛、车道线、人行横道 ----
        T_ = (XX-B24_O[0])*B24_D[0]+(YY-B24_O[1])*B24_D[1]; O_ = (XX-B24_O[0])*B24_N[0]+(YY-B24_O[1])*B24_N[1]
        for t0, t1 in B24_SEG:
            isl = (T_ >= t0) & (T_ < t1) & (np.abs(O_) < 2.5)
            paint(isl, "#b9b5ad"); paint(isl & (T_ >= t0+0.5) & (T_ < t1-0.5) & (np.abs(O_) < 2.0), "#5f9a3c")
        if fine:
            road = ((O_ > -10.2) & (O_ < -2.4)) | ((O_ > 2.5) & (O_ < 11.3))
            for ta, tb in ((41.5, 47.5), (-8.0, -3.0), (89.0, 93.0)): paint(road & (T_ >= ta) & (T_ < tb) & ((O_ % 1.5) < 0.75), "#ecece8")    # 人行横道（卫星图上三处）
            dash = ((np.abs(O_+6.3) < 0.25) | (np.abs(O_-6.9) < 0.25)) & ((T_ % 6.0) < 3.0) & (((T_ > -2) & (T_ < 40)) | ((T_ > 49) & (T_ < 88)))
            paint(dash, "#ecece8")                                             # 白色车道线 [V11_t3]
        # ---- 东西向路分隔带：草带（上面一排树）----
        paint((XX >= 497) & (XX <= 652) & (YY >= 34.7) & (YY < 39.8), "#4f9238")
        # ---- 园林停车场：草坪 + 车道两侧的垂直车位 [V07 t23.x；卫星图] ----
        PK = (XX >= 496) & (XX <= 577)
        paint(PK & (YY >= 96.5) & (YY < 124.5), "#5f9a3c"); paint(PK & (YY >= 52) & (YY < 80), "#5f9a3c")
        for y0_, y1_ in ((91.5, 96.5), (80.0, 84.5)):
            bay = PK & (XX >= 508) & (XX <= 572) & (YY >= y0_) & (YY < y1_)
            paint(bay, "#a5a29c")
            if fine: paint(bay & ((XX % 2.5) < 0.5), "#e4e4e0")
        return slice(i0, i1), slice(j0, j1), CL, CM

if PHASE == "ground":
    b24_r = b24_paint(1.0, NX, NY)
    if b24_r: COL[b24_r[0], b24_r[1]][b24_r[3]] = b24_r[2][b24_r[3]]

if PHASE == "ground05":
    b24_r = b24_paint(0.5, NX*2, NY*2)
    if b24_r: COL05[b24_r[0], b24_r[1]][b24_r[3]] = b24_r[2][b24_r[3]]

if PHASE == "fine":
    def b24_fine():
        s = 0.5; D = {}; K = lambda z: int(round(z/0.5)); cell = lambda x, y: (int(math.floor((x-X0)/0.5)), int(math.floor((y-Y0)/0.5)))
        rt = random.Random(24)
        def cone(x, y, h, rad, col):                                           # 塔形针叶树
            if not inr(x, y): return
            i0, j0 = cell(x, y); kg = K(ground_top(x, y)); n = int(h/0.5)
            for k in range(n):
                if k < 3: D[(i0, j0, kg+k)] = (0.12, 0.07, 0.035, 0); continue
                R = max(0.3, rad*(1-(k-3)/(n-3.0)))/0.5; Ri = int(math.ceil(R))
                for a in range(-Ri, Ri+1):
                    for b in range(-Ri, Ri+1):
                        if a*a+b*b <= R*R and rt.random() > 0.08:
                            sh = rt.choice((0.8, 0.92, 1.0, 1.1)); D[(i0+a, j0+b, kg+k)] = (col[0]*sh, col[1]*sh, col[2]*sh, 0)
        inr = lambda x, y: 2 <= x-X0 < NX-2 and 2 <= y-Y0 < NY-2                # 局部试建时范围外的不建
        # ---- 大篮球场东侧：一排 15 m 以上的塔形针叶树 [V08_t41；V01_t0 里是橙红色的一排（秋季，水杉类）；卫星图 x 541–548 深色带]；株距 5 m、冠径为估 ----
        for q in range(17): cone(545.0+rt.uniform(-0.6, 0.6), -79.0+q*5.0, 15.0+rt.uniform(-1.5, 1.5), 2.4, (0.06, 0.24, 0.07))
        # ---- 第六轮：球场西、北两面不是绿篱，而是连成一条线的圆冠阔叶树（树冠下是空的）[V08 t42/t43 放大、V11 t3 左侧]，改在 early 阶段按树种 ----
        # ---- 小球场的绿色围网：西边一段斜看得很清楚、北边中段还剩一片，场中央一道南北向的分隔网 [V08 t42/t42.5 放大；V01 t0 放大；卫星图 x≈581 的中线]。大篮球场四周在所有素材里都看不到围网，不建 ----
        def net(x0_, y0_, x1_, y1_, h_):
            n_ = int(max(abs(x1_-x0_), abs(y1_-y0_))/s)
            for q in range(n_+1):
                x, y = x0_+(x1_-x0_)*q/n_, y0_+(y1_-y0_)*q/n_
                if not inr(x, y): continue
                i, j = cell(x, y); kg = K(ground_top(x, y))
                for k in range(K(h_)):
                    if q % 8 == 0: D[(i, j, kg+k)] = H3("#2f6b52")
                    elif k == K(h_)-1 or (q+k) % 2 == 0: D[(i, j, kg+k)] = H3("#4f8f78")
        net(562.0, -47.0, 562.0, -10.0, 3.5); net(572.0, -9.5, 588.0, -9.5, 3.5); net(581.0, -46.0, 581.0, -11.0, 2.0)
        # ---- 篮球架：每片场两端各一个。样式无依据，只立简单立柱 + 篮板；颜色青绿取自 V11_t3 画面左侧那个篮架 ----
        for poly in B24_COURTS:
            x0_, x1_ = min(p[0] for p in poly), max(p[0] for p in poly); y0_, y1_ = min(p[1] for p in poly), max(p[1] for p in poly); xc = (x0_+x1_)/2
            for ye, sg in ((y0_, 1), (y1_, -1)):
                if not inr(xc, ye): continue
                i0, j0 = cell(xc, ye+sg*0.3); kg = K(ground_top(xc, ye))
                for k in range(K(3.0)): D[(i0, j0, kg+k)] = H3("#2a9d8f")
                for a in (-1, 0, 1):
                    for k in (K(3.0), K(3.0)+1): D[(i0+a, j0+sg, kg+k)] = H3("#f0f0f0")
        # ---- 来路东侧树下一排约 3 m 高的塔形柏 [V11_t3 画面左侧]；只在北段绿岛旁看得到，株距 3.5 m 为估 ----
        for q in range(10):
            x, y = b24_pt(4.0+q*3.5, 15.5); cone(x, y, 3.2, 0.9, (0.05, 0.19, 0.07))
        # ---- 停车带西边一道齐平的绿篱（高约 1.5 m）[V11 t3 右侧、V08 t38 右下] ----
        for q in range(180):
            x, y = b24_pt(2.0+q*0.5, -23.8)
            if not inr(x, y): continue
            i, j = cell(x, y); kg = K(ground_top(x, y))
            for p in (0, 1):
                for k in range(3): D[(i+p, j, kg+k)] = H3("#2c5a22") if (q+k) % 3 else H3("#3a6d2c")
        # ---- 路灯 + 成对的红/蓝道旗，两侧各一排，间距约 20 m [V11 t3]；灯杆高约 8 m（估）----
        for q in range(5):
            for o_, sg in ((-11.3, 1), (12.3, -1)):
                x, y = b24_pt(6.0+q*20.0, o_)
                if not inr(x, y): continue
                i, j = cell(x, y); kg = K(ground_top(x, y))
                for k in range(K(8.0)): D[(i, j, kg+k)] = H3("#e8e8e6")
                for p in range(5): D[(i+sg*p, j, kg+K(8.0))] = H3("#e8e8e6")
                for p in (-1, 1):
                    for k in range(K(2.5), K(4.5)): D[(i, j+p, kg+k)] = H3("#c22a26") if q % 2 == 0 else H3("#2546a8")
        # ---- 中央绿岛上的矮棕榈：每段 3–5 株、高约 3 m [V11_t3]；每段放 4 株，位置为估 ----
        for t in (6.0, 15.0, 25.0, 34.0, 55.0, 64.0, 73.0, 82.0):
            x, y = b24_pt(t, 0.0)
            if not inr(x, y): continue
            i0, j0 = cell(x, y); kg = K(ground_top(x, y))
            for k in range(K(2.0)): D[(i0, j0, kg+k)] = (0.20, 0.13, 0.07, 0)
            for a, b, dz in ((0, 0, 1), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (2, 0, -1), (-2, 0, -1), (0, 2, -1), (0, -2, -1), (1, 1, 0), (-1, -1, 0), (1, -1, 0), (-1, 1, 0)):
                D[(i0+a, j0+b, kg+K(2.0)+1+dz)] = (0.10, 0.33, 0.08, 0)
        fine_mesh(D, s, "东区球场与来路绿化")
    b24_fine()

# ---- 第六轮：大篮球场、小球场各自取一个高度整平（原来地形台阶斜穿场地，俯拍时成了一条条白色碎块）；小球场北侧是荒草和灌木，不是灰地 [V08 t42/t43 放大、V01 t0 放大] ----
if PHASE in ("ground", "ground05"):
    def b24_level():
        px = [q[0] for p in B24_COURTS for q in p]; py = [q[1] for p in B24_COURTS for q in p]
        for (xa, xb, ya, yb) in ([(min(px)-2, max(px)+2, min(py)-2, max(py)+2)] if px else []) + [(561.0, 601.0, -48.0, -9.0)]:
            i0, i1, j0, j1 = max(0, int(xa-X0)), min(NX, int(xb-X0)), max(0, int(ya-Y0)), min(NY, int(yb-Y0))
            if i1 <= i0 or j1 <= j0: continue
            if PHASE == "ground": G[i0:i1, j0:j1] = int(np.median(G[i0:i1, j0:j1]))
            else: Z2[2*i0:2*i1, 2*j0:2*j1] = (int(np.median(G[i0:i1, j0:j1]))+1)*2
        s, C_ = (1.0, COL) if PHASE == "ground" else (0.5, COL05)
        i0, i1, j0, j1 = max(0, int((553-X0)/s)), min(C_.shape[0], int((628-X0)/s)), max(0, int((-7-Y0)/s)), min(C_.shape[1], int((25-Y0)/s))
        for i in range(i0, i1):
            for j in range(j0, j1): C_[i, j] = hexc("#6f8f42" if ((i*s)//3*7+(j*s)//3*5) % 4 else "#83904e")
    b24_level()
