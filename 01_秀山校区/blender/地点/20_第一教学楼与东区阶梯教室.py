# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。
第一教学楼 + 东区阶梯教室（弧形楼）+ 南入口门架/方塔 + 圆形内庭 + 南广场。第三轮：对照素材订正。
依据：参考/地点依据/第一教学楼与东区阶梯教室/（依据.md、参考帧）+ 参考/核对_第三轮/第一教学楼与东区阶梯教室.md
坐标约定：弧楼圆心 C=(486,-198)；方位角 az = 从 C 看出去、正北 0°、顺时针（西北端 -37°，南端 172°）；
教一自身坐标 a = 沿长轴（西北西→东南东）、b = 垂直长轴（朝北偏东为正）：a = x*0.897 - y*0.441，b = x*0.441 + y*0.897。
凡写"估"的数字 = 素材里量不出精确值，按注明的办法估的。"""
if PHASE == "early":
    B20_C = (486.0, -198.0); B20_U = (0.897, -0.441); B20_V = (0.441, 0.897)
    def b20_ab(x, y): return x*B20_U[0]+y*B20_U[1], x*B20_V[0]+y*B20_V[1]
    def b20_xy(a, b): return a*B20_U[0]+b*B20_V[0], a*B20_U[1]+b*B20_V[1]
    def b20_pol(x, y):
        dx, dy = x-B20_C[0], y-B20_C[1]; az = math.degrees(math.atan2(dx, dy))
        return math.hypot(dx, dy), (az+360 if az < -160 else az)
    CUSTOM.add(1231062121)                                                     # 教一主楼：自己建（"回"字形 + 内院 + 屋顶光伏）
    B20_ARCB = next(b for b in sd["buildings"] if (b.get("name") or "") == "东区阶梯教室")
    # OSM 轮廓里从弧楼南端伸到教一东南角的细长条（宽 3.5 m、长 58 m）不是楼，是开敞门架 [V03_t26]：从弧楼轮廓里切掉，门架单独建
    B20_ARCPOLY = [p for p in B20_ARCB["poly"] if not (b20_ab(*p)[0] < 556 and -15 < b20_ab(*p)[1] < -5)]
    B20_J1POLY = next(b for b in sd["buildings"] if b["id"] == 1231062121)["poly"]
    try: B20_RF = json.load(open(os.path.join(HERE, "..", "路线", "route_frames_v11.json"), encoding="utf-8"))["frames"][::4]
    except Exception: B20_RF = []
    def b20_clear(x, y, ztop, d=6.0):
        """离镜头路线是否够远：水平距离 < d 且镜头高度 < ztop+4 视为挡路。"""
        return not any((f[0]-x)**2+(f[1]-y)**2 < d*d and f[2] < ztop+4 for f in B20_RF)
    # ---- 树：卫星影像是斜拍的（屋顶向南偏移约 0.77×高度），楼顶和内庭里识别出的"树"位置不可信 → 这几个范围内的自动识别树去掉，按素材重放 ----
    def b20_mine(x, y):
        a, b = b20_ab(x, y); r, az = b20_pol(x, y)
        return r < 75 or (405 <= a <= 506 and -20 <= b <= 67) or (488 <= a <= 557 and -44 <= b <= -5) or (458 <= a <= 520 and 60 <= b <= 100) or (425 <= a < 458 and 60 <= b <= 95)
    trees[:] = [t for t in trees if not b20_mine(t[0], t[1])]
    # 教一南楼前到东湖之间：草坪 + 密植的高大常绿乔木，从湖边看教一下面 2–3 层基本被挡住 [tmp_B/V03_t24、V03_t34；参考帧 V03_t26、V03_t30]
    # 位置：卫星图上教一南墙外是一条连片树冠带（数据/sat_z19.jpg，x 385–445, y -238…-262）；排距、株距 7–9 m 为估（按冠幅约 8–10 m 连成片）
    B20_N0 = len(trees)
    for b_, a0_, a1_, st_ in ((-27.0, 414.0, 488.0, 7.0), (-35.0, 411.0, 486.0, 7.5), (-43.0, 414.0, 480.0, 8.0), (-51.0, 418.0, 460.0, 9.0)):
        a_ = a0_
        while a_ <= a1_:
            x_, y_ = b20_xy(a_ + (2.0 if int(a_) % 2 else -1.5), b_ + (1.5 if int(a_) % 3 == 0 else -1.0)); a_ += st_
            if any((t[0]-x_)**2+(t[1]-y_)**2 < 25 for t in trees) or not b20_clear(x_, y_, 32.0): continue
            trees.append([x_, y_, 0])
    # 弧楼外侧与环路之间的一排乔木 [参考帧 V08_t41（南、东南侧连成一排大树）、V07_t41（东侧沿路零星）]；半径 78 m = 楼外缘(67–72)与环路(84–88)之间，株距为估
    for az_ in list(range(112, 172, 6)) + list(range(30, 100, 5)):
        x_, y_ = B20_C[0]+78*math.sin(math.radians(az_)), B20_C[1]+78*math.cos(math.radians(az_))
        if not any((t[0]-x_)**2+(t[1]-y_)**2 < 25 for t in trees) and b20_clear(x_, y_, 34.0): trees.append([x_, y_, 0 if az_ >= 112 or az_ % 2 == 0 else 1])
    print("[20] 补树", len(trees)-B20_N0)
    for r_ in sd["roads"]:                                                     # 弧楼外围环路：沥青，宽约 6 m [依据.md 6 节，V08_t41、V07_t41]
        if r_["kind"] == "living_street" and any(abs(p[0]-574) < 2 and abs(p[1]+195) < 2 for p in r_["line"]): r_["w"] = 6.5; r_["col"] = "#b9b4aa"   # 浅灰水泥路，不是黑沥青 [V07 t41.5、V08 t38/t41/t44、卫星图]
    B20_RING = [(465, -279), (479, -280), (500, -279), (516, -275), (536, -265)]   # 环路经过南广场东南角的那一段（OSM）

    def b20_raster(poly, s):                                                   # 同 voxel_landmarks.raster_s（那个要到 fine 阶段才有）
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
    def b20_shift(A_, sh, ax, fill):
        O_ = np.full(A_.shape, fill, A_.dtype); s1 = [slice(None)]*2; s2 = [slice(None)]*2
        if sh > 0: s1[ax] = slice(sh, None); s2[ax] = slice(None, -sh)
        else: s1[ax] = slice(None, sh); s2[ax] = slice(-sh, None)
        O_[tuple(s1)] = A_[tuple(s2)]; return O_
    def b20_ground(s, nat, keep):
        """按格子边长 s（1 或 0.5 米）算这一片的地面高度和铺装颜色。nat = 现有顶面高度(米)，keep = 不许动的格子（水面、岸坡）。
        返回 (i切片, j切片, LV 顶面高度(米, nan=不动), CL 颜色, CM 哪些格子上色)。
        高度（相对关系有依据，绝对值取 SRTM 这一片的中间值）：内庭 20 m；南广场、教一四周、北侧场地 19 m ——
        门架下有 5–6 级通长台阶从南广场上到内庭 [V03_t26]，北端架空层下约 10 级台阶上到内庭 [V11_t1]，各按 1 m 高差（两级半米台阶）做。"""
        n1, n2 = nat.shape
        i0 = max(0, int((335-X0)/s)); i1 = min(n1, int((600-X0)/s)); j0 = max(0, int((-335-Y0)/s)); j1 = min(n2, int((-85-Y0)/s))
        if i0 >= i1 or j0 >= j1: return None
        XX, YY = np.meshgrid(X0+(np.arange(i0, i1)+0.5)*s, Y0+(np.arange(j0, j1)+0.5)*s, indexing="ij")
        A = XX*B20_U[0]+YY*B20_U[1]; B = XX*B20_V[0]+YY*B20_V[1]; DX = XX-B20_C[0]; DY = YY-B20_C[1]
        R = np.hypot(DX, DY); AZ = np.degrees(np.arctan2(DX, DY)); AZ = np.where(AZ < -160, AZ+360, AZ)
        AM = np.zeros(XX.shape, bool)
        for (i, j) in b20_raster(B20_ARCPOLY, s):
            if i0 <= i < i1 and j0 <= j < j1: AM[i-i0, j-j0] = True
        dE = np.where(AM, 99.0, 0.0); cur = AM.copy()                           # 弧楼轮廓内各格离轮廓外的距离(米)
        for d_ in range(1, int(8/s)+1):
            cur = cur & b20_shift(cur, 1, 0, False) & b20_shift(cur, -1, 0, False) & b20_shift(cur, 1, 1, False) & b20_shift(cur, -1, 1, False)
            dE[AM & ~cur & (dE > 98)] = d_*s
        LV = np.full(XX.shape, np.nan)
        LV[(R < 60) | ((R < 74) & (AZ > 40) & (AZ < 185))] = 20.0
        LV[(A >= 407) & (A <= 497) & (B >= -22) & (B <= 69)] = 19.0             # 教一四周
        PLZ = (A >= 488) & (A <= 557) & (B >= -44) & (B < -15)                  # 南广场（范围：V07_t41 正俯视，约 57×28 m，与门架平行）
        LV[PLZ] = 19.0; PLZ = PLZ & (A >= 491.0+(B+40.0)*0.32)                     # 广场西边沿是斜的，里侧是草地和树 [V07 t41.5]
        STEP = (A >= 488) & (A <= 557) & (B >= -15) & (B < -14)                 # 门架南侧通长台阶 [V03_t26、tmp_B/crop_gate27b.jpg]
        LV[STEP] = 19.5 if s < 1 else 20.0
        NF = (((A >= 458) & (A <= 520) & (B >= 60) & (B <= 100)) | ((A >= 425) & (A < 458) & (B >= 66) & (B <= 94))) & ~AM & (R > 58)  # 弧楼北端外的场地（自行车停放带、草坪）[V11_t1]
        LV[NF] = 19.0
        LV[AM] = 20.0; LV[AM & (AZ > 99.5) & (AZ < 108) & (R > 44)] = 19.5 if s < 1 else 19.0
        UND = AM & (AZ > -37.6) & (AZ < 16) & (R > 50)                          # 北端架空层下的通长大台阶 [V11_t1]
        LV[UND & (dE < 1.5)] = 19.0
        if s < 1: LV[UND & (dE >= 1.5) & (dE < 3.0)] = 19.5
        else: LV[UND & (dE < 2.5)] = 19.0
        core = ~np.isnan(LV)
        lvp = np.where(core, LV, -1e9); dist = np.where(core, 0, 999)          # 四周：按 1:4 的坡接回原地形
        for d_ in range(1, int(26/s)+1):
            best = np.maximum(np.maximum(b20_shift(lvp, 1, 0, -1e9), b20_shift(lvp, -1, 0, -1e9)), np.maximum(b20_shift(lvp, 1, 1, -1e9), b20_shift(lvp, -1, 1, -1e9)))
            m_ = (lvp < -1e8) & (best > -1e8); lvp[m_] = best[m_]; dist[m_] = d_
        natw = nat[i0:i1, j0:j1]; bl = (dist > 0) & (dist < 999)
        val = np.round(np.clip(natw, lvp - dist*s/4.0, lvp + dist*s/4.0)/s)*s
        LV[bl] = val[bl]; LV[keep[i0:i1, j0:j1]] = np.nan
        # ---------------- 铺装颜色 ----------------
        CL = np.zeros(XX.shape + (3,), np.float32); CM = np.zeros(XX.shape, bool)
        def paint(m_, h_): CL[m_] = hexc(h_); CM[m_] = True
        lw = max(0.5, s)
        # 圆形内庭：同心圆环 + 放射线格子铺装，每格正中一个深色小方块 [参考帧 V08_t45；tmp_B/V08_t47.jpg]
        # 环距 3.5 m、放射线每 10.67° 一条：按 V08_t47 量（红叶花池占 2 个扇格、池间隔 1 个扇格、5 个花池中心相隔 32°），圈数为估
        ENC = ((R < 36) | ((B > -14) & (B < 66) & (A >= 496) & (R < 64) & ((AZ > 172) | (AZ < -29)))) & ~AM
        rr = (R-7.0) % 3.5; ta = (AZ-18.0) % (32.0/3); tw = np.radians(np.minimum(ta, 32.0/3-ta))*R
        paint(ENC, "#d2cfcb")
        paint(ENC & (R >= 7) & ((rr < max(0.72, s)) | (tw < max(0.36, s/2))), "#8a8a8a")
        if s < 1: paint(ENC & (R >= 7.5) & (np.abs(rr-2.1) < 0.36) & (np.abs(np.radians(ta-16.0/3)*R) < 0.36), "#77736d")
        paint(ENC & (R < 7.0), "#8a4a38"); paint(ENC & (R < 6.5), "#5f9a3c")   # 圆心花池：直径约 13–14 m，红褐矮沿，草坪 [V08_t45、卫星图]
        # 梯形红叶花池：5 个，中心方位角 34/66/98/133/165°，半径 14–21 m（V08_t47、V07_t41、卫星图三处互证；核对清单写 9–10 个，按图是 5 个大的）
        for azc in (34, 66, 98, 133, 165): paint(ENC & (R >= 14) & (R < 21) & (np.abs(AZ-azc) < 10.4), "#a05a42")
        # 弧楼墙脚的草坪花池（红褐矮沿），直跑台阶从花池之间穿过 [V07_t39、V08_t47]
        LAWN = ENC & (R >= 30.5) & (R < 36) & (AZ > 47) & (AZ < 171)
        for azc in B20_STAIR_AZ: LAWN &= ~(np.abs(np.radians(AZ-azc)*R) < 4.0)
        paint(LAWN, "#8a4a38"); paint(LAWN & (R >= 31.2), "#5f9a3c")
        # 南广场：方格铺装，浅色大方格边长约 4.5 m + 深灰格线 + 每格中心一个深色小方块 [V03_t26、V07_t41、卫星图量格距]
        dr = np.full(XX.shape, 1e9)
        for (x1, y1), (x2, y2) in zip(B20_RING[:-1], B20_RING[1:]):
            ll = (x2-x1)**2+(y2-y1)**2; t_ = np.clip(((XX-x1)*(x2-x1)+(YY-y1)*(y2-y1))/ll, 0, 1); dr = np.minimum(dr, np.hypot(XX-(x1+t_*(x2-x1)), YY-(y1+t_*(y2-y1))))
        PZ = (PLZ | STEP | ((A >= 488) & (A <= 557) & (B >= -14) & (B < -7) & ~AM & ~ENC)) & (dr > 3.5)
        ga = (A-497.0) % 4.5; gb = (B+15.0) % 4.5
        paint(PZ, "#d9d3cb"); paint(PZ & ((ga < max(0.72, s)) | (gb < max(0.72, s))), "#7d8791")            # 格线蓝灰色、格心淡红褐 [V08 t46/t48 放大]
        if s < 1: paint(PZ & (np.abs(ga-2.6) < 0.55) & (np.abs(gb-2.6) < 0.55), "#b5938a")
        paint(STEP & (dr > 3.5), "#b9b2a8")
        # 教一内院：草坪 + 十字小路 + 一个花瓣形花坛 [参考帧 V07_t41；tmp_B/V07_t42.jpg]；位置按 V07_t41 屋顶层比例换算（估）
        # 第六轮按 V07 t41.5 放大重画：南北向直路（两端是汀步）+ 东西向路 + 一条弧形斜路 + 六瓣深红花坛 + 东侧圆形砖铺地 + 西北角一小块砖铺地
        YD = (A >= 424) & (A < 486.5) & (B >= 8) & (B < 39.6); YP = "#a88f88"
        paint(YD, "#5f9a3c")
        ycv = 18.8 + np.clip((444.0-A)/8.0, 0, 1)*0.0
        paint(YD & (((np.abs(A-457.0) < 2.0)) | ((np.abs(B-ycv) < 1.8) & (A < 457)) | ((np.abs(B-18.8-(A-457)*0.06) < 0.9) & (A >= 457) & (A < 474))), YP)
        paint(YD & (np.abs(B-(20.0+(A-438.0)*1.05)) < 1.4) & (A > 437.5) & (A < 451.0), YP)
        paint(YD & (np.abs(A-457.0) < 2.0) & ((B < 13.5) | (B > 33.0)) & ((B % 1.5) < 0.75), "#d9d5cc")
        fr = np.hypot(A-449.9, B-25.5); fa = np.arctan2(B-25.5, A-449.9)
        paint(YD & (fr < 5.0+0.9*np.cos(6*fa)), "#4a2a30"); paint(YD & (fr < 1.2), "#3f7a2c")
        paint(YD & (np.hypot(A-473.4, B-20.5) < 5.0), "#a3766c"); paint(YD & (np.abs(A-444.0) < 3.8) & (np.abs(B-33.0) < 3.0), "#a3766c")
        # 北端外：灰色硬地（自行车停放带）+ 架空层前的一块草坪 [V11_t1、tmp_B/crop_north33.jpg]
        # 第六轮：草坪岛改到楼梯西侧（方位角 1–17°）、浅色路缘 [V07 t41.5、V08 t38、V11 t1]；南北向红砖步道（宽约 3.7 m）穿过停车带 [V07 t41.5]
        paint(NF, "#c3beb5"); paint(NF & (A >= 455.2) & (A < 458.9) & (B > 70), "#a8786c")
        ISL = (AZ > 1) & (AZ < 17.5) & (R > 68.5) & (R < 81) & ~AM
        paint(ISL, "#d2cec6"); paint(ISL & (AZ > 1.6) & (AZ < 16.9) & (R > 69.2) & (R < 80.3), "#5f9a3c")
        paint(AM & (AZ > -37.6) & (AZ < 16), "#c4beb4")
        paint(AM & (AZ > 99.5) & (AZ < 108) & (R > 42), "#a7a199")                 # 东侧大缺口的地面
        CM &= ~keep[i0:i1, j0:j1]
        return slice(i0, i1), slice(j0, j1), LV, CL, CM
    B20_STAIR_AZ = (51, 82, 113, 144)       # 从内庭上二层的直跑大台阶：113°、144° 两处由 V08_t47 换算得到（确定）；另两处按 31° 等距往北推（估，素材只能确认"约 4 处"）

if PHASE == "ground":
    def b20_g1():
        r_ = b20_ground(1.0, (G+1).astype(float), WATER | BANK)
        if not r_: return
        si, sj, lv, cl, cm = r_; g_ = G[si, sj]; ok = ~np.isnan(lv); g_[ok] = np.floor(lv[ok]).astype(int)-1
        c_ = COL[si, sj]; c_[cm] = cl[cm]
    b20_g1()

if PHASE == "ground05":
    def b20_g05():
        r_ = b20_ground(0.5, Z2*0.5, up(WATER | BANK))
        if not r_: return
        si, sj, lv, cl, cm = r_; z_ = Z2[si, sj]; ok = ~np.isnan(lv); z_[ok] = np.round(lv[ok]*2).astype(int)
        c_ = COL05[si, sj]; c_[cm] = cl[cm]
    b20_g05()

if PHASE == "fine":
    def b20_fine():
        s = 0.5
        b20_K = lambda z: int(round(z/0.5))
        b20_cell = lambda x, y: (int(math.floor((x-X0)/0.5)), int(math.floor((y-Y0)/0.5)))
        b20_ctr = lambda i, j: (X0+(i+0.5)*0.5, Y0+(j+0.5)*0.5)
        def b20_col(D, x, y, z0, z1, col, w=1):
            i, j = b20_cell(x, y)
            for a_ in range(w):
                for b_ in range(w):
                    for k in range(b20_K(z0), b20_K(z1)): D[(i+a_, j+b_, k)] = col
        def b20_rbox(D, a0, a1, b0, b1, z0, z1, col):
            """教一坐标系里的长方体（斜放），按 0.5 米格填实。"""
            cs = [b20_xy(a_, b_) for a_ in (a0, a1) for b_ in (b0, b1)]
            for i in range(int(math.floor((min(c[0] for c in cs)-X0)/0.5)), int(math.floor((max(c[0] for c in cs)-X0)/0.5))+1):
                for j in range(int(math.floor((min(c[1] for c in cs)-Y0)/0.5)), int(math.floor((max(c[1] for c in cs)-Y0)/0.5))+1):
                    a_, b_ = b20_ab(*b20_ctr(i, j))
                    if a0 <= a_ < a1 and b0 <= b_ < b1:
                        for k in range(b20_K(z0), b20_K(z1)): D[(i, j, k)] = col
        def b20_tree(D, x, y, zg, h, rad, col, seed=0, trunk=1):
            rt_ = random.Random(int(x*7+y*13)+seed); i0_, j0_ = b20_cell(x, y); kg = b20_K(zg); R_ = rad/0.5; kc = kg+int((h-rad*0.8)/0.5); Ri = int(math.ceil(R_))
            for k in range(kg, kc):
                for a_ in range(trunk):
                    for b_ in range(trunk): D[(i0_+a_, j0_+b_, k)] = (0.12, 0.07, 0.035, 0)
            for a_ in range(-Ri, Ri+1):
                for b_ in range(-Ri, Ri+1):
                    for c_ in range(-int(Ri*0.8), int(Ri*0.8)+1):
                        q = (a_*a_+b_*b_)/(R_*R_) + (c_*c_)/((R_*0.8)**2)
                        if 0.45 < q <= 1.0 and rt_.random() > 0.10:
                            sh = rt_.choice((0.78, 0.9, 1.0, 1.0, 1.12))*(0.8+0.25*(c_/(R_*0.8)+1)/2)
                            D.setdefault((i0_+a_, j0_+b_, kc+c_), (col[0]*sh, col[1]*sh, col[2]*sh, 0))
        WHT = H3("#e4dfd9"); WH2 = H3("#d2cacf"); DRK = H3("#2a2d33"); RAIL = H3("#30343a")

        # ====================== 一、教一弧形楼（东区阶梯教室）======================
        ARCD = {}; kb = b20_K(20.0)
        _am = set(raster_s(B20_ARCPOLY, s)); _rout = {}
        for (i, j) in _am:
            r, az = b20_pol(*b20_ctr(i, j)); q = int(math.floor(az)); _rout[q] = max(_rout.get(q, 0), r)
        def b20_rout(az):
            q = int(math.floor(az)); return _rout.get(q) or _rout.get(q-1) or _rout.get(q+1) or 66.0
        def b20_zroof(r, az):
            """屋面：钢网架 + 蓝色压型板，向内庭扬起（内缘高、外缘低）[V07_t39、V03_t30]。内缘约 20 m（以门塔 21 m 为尺，V03_t26）；
            外缘北段约 17 m（露台 12.6 + 柱高 4–5，crop_north33）；南段整体压低，外缘约 13 m [V03_t26、V03_t30 局部放大]。数值均为估。"""
            zo = 17.0 if az <= 108 else (13.0 if az >= 140 else 17.0-4.0*(az-108)/32.0)
            return 20.0 - min(1.0, max(0.0, (r-38.0)/max(1.0, b20_rout(az)-38.0)))*(20.0-zo)
        def b20_body(r, az, inpoly):
            """楼体剖面：朝内庭一侧低、逐层后退 [V07_t33、V07_t36、V03_t30 局部放大]：
            二层环廊 r 36–39（楼面 4.2）、三层环廊 r 39–42（8.4）、r≥42 为屋面下的露天平台（12.6）；层高 4.2 沿用建筑表；
            退台每步 3 m 为估（V07_t41 俯视里屋面内缘之内还露出一圈约 2–3 m 宽的白色廊板）。
            南段（方位角 >108°，以外缘错台为界）只有 2 层房间，8.4 m 以上是露台 [V03_t26、V03_t30]。
            北端（-37°…10°）外侧 8 m 进深底层架空 [V11_t1]（进深为估）。"""
            if r < 36 or (not inpoly and (r >= 40 or az < -29 or az > 172.5)): return None
            hi = 4.2 if r < 39 else (8.4 if (az > 108 or r < 42) else 12.6)
            # 第六轮：外墙不与屋檐齐平，而是退在屋檐里面，露出一圈阴影 [V08 t41/t42/t44]；退进量 3.5/2.5 m 为按画面比例估
            ro_ = b20_rout(az)
            if 20.0 <= az < 58.0 or 78.0 <= az <= 99.5:
                if r > ro_-3.5: return None
            if 99.5 < az <= 108.0 and r >= 42: return None                             # 错台处是一道通到地面的大缺口（楼体断开、只有屋面盖着，底下可穿行）[V08 t41/t44、V03 t96]
            if 58.0 <= az < 78.0 and r > ro_-0.4: return None                          # 这一段是凸到檐口的白色实墙体块 [V08 t41/t44]
            if az > 108.0 and r > ro_-2.5: return None                                 # 南段：矮楼 + 大露台，屋面挑出 [V03 t30、V08 t41]
            lo = 4.2 if (-37.6 < az < 16 and r >= 42 and r > ro_-8.0) else 0.0
            return b20_K(lo), b20_K(hi)
        HT = {}
        for i in range(int((B20_C[0]-76-X0)/s), int((B20_C[0]+76-X0)/s)):
            for j in range(int((B20_C[1]-76-Y0)/s), int((B20_C[1]+76-Y0)/s)):
                r, az = b20_pol(*b20_ctr(i, j))
                if 35 < r < 76:
                    h_ = b20_body(r, az, (i, j) in _am)
                    if h_: HT[(i, j)] = h_
        SKY = (0, 26, 52, 79, 110, 143)          # 6 条采光带的中心方位角（V07_t41 正俯视换算，±5°）
        def b20_roofcol(r, az):
            t_ = math.radians(1.0)*r
            if any(abs(az-c_)*t_ < 2.25 for c_ in SKY) and 42.5 <= r <= 57.0: return H3("#d7dfe7")   # 采光带：宽约 4.5 m、长约 14.5 m，在每个扇形中间、紧贴内侧窄环之外、不到外缘 [V07_t41、V08_t45]
            if abs(r-42.0) < 0.3: return H3("#3581ca")                                               # 内侧窄环与外侧宽环之间的环向缝（屋面上量在内缘外约 4 m）[V07_t33、V07_t41]
            if any(abs(az-c_)*t_ < 0.3 for c_ in (13, 39, 65.5, 94.5, 126.5, 158)): return H3("#4a8fd0")   # 扇形块之间的径向接缝：只是细缝，不是白色
            return H3("#469bdf")                                                                     # 蓝屋面（V03 t30 #3581ca / V03 t32 #76bbf1 / V07 t41 #69bad5 的中间值）
        def b20_arcwall(x, y, z, r, az, face):
            t_ = math.radians(az)*r; zf = z % 4.2
            if z < 0: return H3("#c4beb6")
            if face == "in":                                                        # 朝内庭：白墙；底层方窗成组 [V07_t36]，二三层廊后是白墙 + 深色门窗 [V07_t38]
                if z < 4.0: return H3("#1c2a3a", 1) if (1.0 <= zf < 2.8 and (t_ % 3.0) < 2.0 and (t_ % 12.0) < 9.0) else WHT
                return H3("#3a3d42") if (0.3 <= zf < 2.7 and (t_ % 4.0) < 1.5) else WHT
            if face == "end": return WH2
            if -37.6 < az < 16 and z >= 4.0:                                       # 北端：连续的米白色弧形大实墙，只开两个上下叠放的横向大洞口（洞里是外廊）[V11_t1、crop_north33]
                if -25.5 < az < -13.5 and (5.5 <= z < 8.0 or 9.7 <= z < 12.0): return H3("#16181c") if (z < 6.0 or 9.7 <= z < 10.2) else H3("#33363b")   # 洞口宽约 13 m、高 2.5 m（估）；下沿一道深色栏杆
                return WH2
            if 58.0 <= az < 78.0:                                                   # 凸出的白色实墙体块：每层一道深色腰线，转角开小方窗，中段一组横窗 [V08 t41 放大]
                if zf >= 3.6: return H3("#8f98ab")
                if 1.4 <= zf < 3.0 and (59.5 <= az < 61.0 or 68.0 <= az < 72.0): return H3("#1c2a3a", 1)
                return WHT
            if 16.0 <= az < 40.0:                                                   # 楼梯旁的北面：米白墙 + 每层一排窗 [V03 t33、V11 t1 左侧]
                return H3("#1c2a3a", 1) if (1.2 <= zf < 3.2 and (t_ % 4.0) < 2.6) else WH2
            if 20.0 <= az <= 99.5:                                                  # 东面：每层是敞开的外廊——白色栏板、廊子里是阴影和白墙、深色门窗 [V08 t41 放大]（此前误做成蓝色带形窗）
                if zf < 1.4 or zf >= 3.8: return WHT
                return H3("#6d7788") if (t_ % 9.0) < 2.5 else H3("#2a2e36")
            if az > 160.0:                                                          # 南端：米色墙，二层一排四格大窗 [V03 t30、V03 t24]
                return H3("#1c2a3a", 1) if (1.0 <= zf < 3.2 and z > 4.2 and (t_ % 4.5) < 3.2) else H3("#e6dcc8")
            if zf < 1.2 or zf >= 3.8: return WHT                                    # 南段外侧：白栏板 + 阴影里的外廊，下半截被树挡 [V08 t41 放大]
            return H3("#626b7a") if (t_ % 10.0) < 2.5 else H3("#2a2e36")
        DECK = H3("#bdb8b0"); TERR = H3("#cfcac6")
        for (i, j), (klo, khi) in HT.items():
            x, y = b20_ctr(i, j); r, az = b20_pol(x, y); sa, ca = math.sin(math.radians(az)), math.cos(math.radians(az))
            ARCD[(i, j, kb+khi-1)] = TERR if khi >= 17 else DECK
            if klo: ARCD[(i, j, kb+klo)] = H3("#b5b0aa")
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nb_ = HT.get((i+dx, j+dy)); dot = dx*sa+dy*ca
                face = "end" if ((az < -35.0 or az > 170.5) and abs(dot) < 0.75 and r > 40) else ("out" if dot > 0 else "in")
                if nb_ is None: k0, k1 = (klo if klo else -2), khi-1
                elif nb_[1] < khi: k0, k1 = max(klo, nb_[1]), khi-1
                elif nb_[0] > klo: k0, k1 = klo, nb_[0]                             # 架空层的后墙、侧墙（在阴影里）
                else: continue
                for k in range(k0, k1):
                    c_ = H3("#6f6b66") if (nb_ and nb_[0] > klo and nb_[1] >= khi) else b20_arcwall(x, y, (k+0.5)*s, r, az, face)
                    ARCD[(i, j, kb+k)] = c_
                    if face == "out" and nb_ is None and k >= 0 and (40.0 <= az < 58.0 or 78.0 <= az <= 99.5 or 108.0 < az <= 160.0) and (((k+0.5)*s) % 4.2 < 1.3 or ((k+0.5)*s) % 4.2 >= 3.8):
                        ARCD[(i+dx, j+dy, kb+k)] = WHT                              # 每层楼板+栏板比凹进去的外廊多挑出一格，形成连续的横向白带 [V08 t41/t42 放大]
                if (nb_ is None or nb_[1] < khi) and face != "end":                 # 栏杆：朝内庭的每层廊边 = 白色实心栏板 + 上面一道深色金属栏杆 [V07_t38、V07_t39]；露台外缘 = 深色栏杆 [V03_t32、crop_north33]
                    if face == "in": ARCD[(i, j, kb+khi)] = WHT; ARCD[(i, j, kb+khi+1)] = WHT; ARCD[(i, j, kb+khi+2)] = RAIL
                    elif khi >= 17: ARCD[(i, j, kb+khi)] = RAIL; ARCD[(i, j, kb+khi+1)] = RAIL
        for (i, j) in _am:                                                          # 屋面：蓝板 + 底下一层深灰（裸露的钢网架底面 [V07_t39]）；内缘一圈略浅的上翘封檐板 [V07_t33、V03_t30]
            x, y = b20_ctr(i, j); r, az = b20_pol(x, y); kr = kb+b20_K(b20_zroof(r, az))
            ARCD[(i, j, kr)] = b20_roofcol(r, az); ARCD[(i, j, kr-1)] = H3("#3c4046")
            if r < 42 and any((i+dx, j+dy) not in _am for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))) and -36 < az < 171: ARCD[(i, j, kr+1)] = H3("#a9cbea"); ARCD[(i, j, kr)] = H3("#a9cbea")
        def b20_post(az, r, z0, col=H3("#f2f2f2"), w=1):                            # 白色细圆柱，从楼面一直顶到网架
            x, y = B20_C[0]+r*math.sin(math.radians(az)), B20_C[1]+r*math.cos(math.radians(az)); i, j = b20_cell(x, y)
            if (i, j) not in _am: return
            b20_col(ARCD, x, y, 20.0+z0, 20.0+b20_zroof(r, az)-0.5, col, w)
        az_ = -34.0                                                                 # 露台上的细白圆柱：外圈每约 7 m 一根、内圈（r≈44）每约 7 m 一根 [V03_t32、V07_t39、V03_t30]（间距 6–8 m 为目测）
        while az_ < 171:
            ro = b20_rout(az_); b20_post(az_, ro-1.5, 8.4 if az_ > 108 else 12.6); az_ += math.degrees(7.0/ro)
        az_ = -27.0
        while az_ < 171: b20_post(az_, 44.0, 8.4 if az_ > 108 else 12.6); az_ += 9.0
        # ---- 北端架空层：外缘一排 7 根白色圆柱（V03 t33 数得 7 根），柱径约 0.8–1 m、柱高一层；后面再一排（V11_t1 里隐约可见，位置估）----
        for q in range(7):
            az_ = -33.0 + q*6.2; ro = b20_rout(az_)
            for rr_, z0_ in ((ro-1.2, 19.0), (ro-5.5, 20.0)):
                x, y = B20_C[0]+rr_*math.sin(math.radians(az_)), B20_C[1]+rr_*math.cos(math.radians(az_)); b20_col(ARCD, x, y, z0_, 24.5, H3("#f2f2f2"), 2)
        b20_col(ARCD, 448.6, -145.6, 19.0, 20.0+17.0, H3("#f2f2f2"), 2)             # 与教一北楼相接的转角处：一根通高的粗白圆柱（直径约 1 m，从地面到网架）[V11_t1、crop_north33]
        # ---- 内庭一侧：两座外露的白色混凝土框架楼梯间（4 层高，凸进内庭）[V07_t33、V07_t36、V08_t45]；位置由 V07_t41 俯视换算（方位角 13°、39°）----
        def b20_stairtower(D, az0, r0, r1, wid, zb, ztop, levels):
            sa, ca = math.sin(math.radians(az0)), math.cos(math.radians(az0)); cx, cy = B20_C[0]+(r0+r1)/2*sa, B20_C[1]+(r0+r1)/2*ca
            for i in range(int((cx-8-X0)/s), int((cx+8-X0)/s)+1):
                for j in range(int((cy-8-Y0)/s), int((cy+8-Y0)/s)+1):
                    x, y = b20_ctr(i, j); rr_ = (x-B20_C[0])*sa+(y-B20_C[1])*ca; tt_ = (x-B20_C[0])*ca-(y-B20_C[1])*sa
                    if not (r0 <= rr_ < r1 and abs(tt_) < wid/2): continue
                    edge = rr_ < r0+0.6 or rr_ >= r1-0.6 or abs(tt_) >= wid/2-0.6; corner = (rr_ < r0+0.6 or rr_ >= r1-0.6) and abs(tt_) >= wid/2-0.6
                    for lv in levels:
                        D[(i, j, b20_K(zb+lv)-1)] = WHT                              # 各层平台板
                        if edge and lv < ztop-0.1: D[(i, j, b20_K(zb+lv))] = WHT; D[(i, j, b20_K(zb+lv)+1)] = WHT   # 实心白栏板
                    if corner:
                        for k in range(b20_K(zb), b20_K(zb+ztop)): D[(i, j, k)] = WHT                              # 框架柱
                    if abs(tt_) < 0.3 and r0+1.5 <= rr_ < r1-1.5:                                                   # 中间的梯段隔墙
                        for k in range(b20_K(zb), b20_K(zb+ztop-1.5)): D[(i, j, k)] = H3("#d5d0ca")
        for az_ in (13.0, 39.0): b20_stairtower(ARCD, az_, 29.5, 36.5, 5.0, 20.0, 16.0, (4.2, 8.4, 12.6, 16.0))   # 约 5×7 m、高 16 m（估）
        # ---- 外圈的四座白色框架楼梯间：方位角 42°、94°、131°、154° [V07 t41.5 正俯视檐口外露出的 4 个小构件，V08 t41/t42 斜视；高度：北、东两座 3 层，南段两座 2 层（估）] ----
        for az_, zt_, lv_ in ((42.0, 13.0, (4.2, 8.4, 12.6)), (94.0, 13.0, (4.2, 8.4, 12.6)), (131.0, 9.5, (4.2, 8.4)), (154.0, 9.5, (4.2, 8.4))):
            b20_stairtower(ARCD, az_, b20_rout(az_)-3.0, b20_rout(az_)+3.0, 5.0, 20.0 if az_ < 100 else 19.5, zt_, lv_)
        # ---- 北端东侧：一组室外楼梯（白色实心栏板，从地面上到二层平台），楼梯前一个白色混凝土门式框架 [V11_t1 画面左侧、crop_north33 左侧]；具体尺寸量不出，按一跑直梯 3.5 m 宽估 ----
        _az = 20.5; _sa, _ca = math.sin(math.radians(_az)), math.cos(math.radians(_az)); _r0 = b20_rout(_az)
        for i in range(int((B20_C[0]+_r0*_sa-16-X0)/s), int((B20_C[0]+_r0*_sa+16-X0)/s)):
            for j in range(int((B20_C[1]+_r0*_ca-4-Y0)/s), int((B20_C[1]+_r0*_ca+16-Y0)/s)):
                x, y = b20_ctr(i, j); rr_ = (x-B20_C[0])*_sa+(y-B20_C[1])*_ca - _r0; tt_ = (x-B20_C[0])*_ca-(y-B20_C[1])*_sa
                if (i, j) in HT: continue
                if -1.0 <= rr_ < 10.5 and abs(tt_) < 2.0:
                    zt = 24.0 - max(0.0, math.floor(rr_))*0.5                        # 每 1 m 降 0.5 m：从二层平台（24 m）降到场地（19 m）
                    if zt > 19.0:
                        for k in range(b20_K(max(19.0, zt-1.5)), b20_K(zt)): ARCD[(i, j, k)] = H3("#cfcac4")
                        if abs(tt_) >= 1.5:
                            for k in range(b20_K(zt), b20_K(zt+1.0)): ARCD[(i, j, k)] = WHT
                if 11.0 <= rr_ < 11.6 and abs(tt_) < 3.0 and (abs(tt_) >= 2.4):      # 门式框架：两根柱
                    for k in range(b20_K(19.0), b20_K(24.0)): ARCD[(i, j, k)] = WHT
                if 11.0 <= rr_ < 11.6 and abs(tt_) < 3.0:
                    ARCD[(i, j, b20_K(24.0))] = WHT
        # ---- 从内庭上二层的直跑大台阶：垂直于弧面、朝圆心方向下来，宽约 4.5 m，中间一道深色扶手 [V07_t39、V08_t47] ----
        for _az in B20_STAIR_AZ:
            _sa, _ca = math.sin(math.radians(_az)), math.cos(math.radians(_az))
            for i in range(int((B20_C[0]+33*_sa-6-X0)/s), int((B20_C[0]+33*_sa+6-X0)/s)+1):
                for j in range(int((B20_C[1]+33*_ca-6-Y0)/s), int((B20_C[1]+33*_ca+6-Y0)/s)+1):
                    x, y = b20_ctr(i, j); rr_ = (x-B20_C[0])*_sa+(y-B20_C[1])*_ca; tt_ = (x-B20_C[0])*_ca-(y-B20_C[1])*_sa
                    if 29.0 <= rr_ < 36.3 and abs(tt_) < 2.25 and (i, j) not in HT:
                        zt = 0.5*min(8, int((rr_-29.0)/0.875)+1)                      # 8 级半米台阶升 4 m（真实约 15–20 级小台阶）
                        for k in range(kb, kb+b20_K(zt)): ARCD[(i, j, k)] = H3("#c9c4bc") if k < kb+b20_K(zt)-1 else H3("#d8d3cc")
                        if abs(tt_) < 0.26 or abs(tt_) >= 2.0: ARCD[(i, j, kb+b20_K(zt))] = RAIL
        fine_mesh(ARCD, s, "教一弧形楼")

        # ====================== 二、南入口：开敞门架（一排柱子）+ 方塔 [参考帧 V03_t26、V03_t30 局部放大；tmp_B/crop_gate27b.jpg、V08_t47.jpg] ======================
        # 这里没有墙、没有屋顶，是一座可以穿行的混凝土门架。门架与教一平行，从教一东南角 (a=496.8) 伸到方塔 (a=544.5)，b = -13…-9（OSM 细长条的位置）。
        # 4 榀门柱：位置按卫星图上 4 根柱的投影量得 a = 507.9/518.7/529.5/540.3（柱距约 10.8 m；核对清单估 9 m，卫星图直接量更可信）。
        # 每榀柱 = 并排两片薄壁柱、中间留缝；俯视有进深（两道纵梁 + 柱顶横梁），进深约 4 m（V08_t47）。梁顶约 12 m、系梁约 9 m（V03_t26 以方塔 21 m 为尺量）。
        GT = {}; CONC = H3("#9a938f")
        for a_ in (507.9, 518.7, 529.5, 540.3):
            for da_ in (-0.9, 0.35): b20_rbox(GT, a_+da_, a_+da_+0.55, -13.0, -9.5, 19.5, 32.0, CONC)
            b20_rbox(GT, a_-0.9, a_+0.9, -13.2, -9.3, 31.0, 32.0, CONC)
        for b0_ in (-13.3, -9.9):
            b20_rbox(GT, 496.8, 544.6, b0_, b0_+0.7, 30.8, 32.0, CONC)             # 顶上通长大梁（前后两道）
            b20_rbox(GT, 496.8, 544.6, b0_, b0_+0.6, 28.5, 29.0, CONC)             # 梁下约 3 m 的通长系梁
        # 方塔：门架东端、弧楼南端内角处；平面约 7.5×7.5 m（V07_t41 俯视量 6–7 m，V03_t26 正面与柱距比约 8–9 m，取中）、高约 21 m；
        # 下部实墙，南面中上部（约 13.6 m）一个圆形浮雕，顶部约 4.5 m 是四面开方洞的镂空框架。塔身 #b3adab [V03_t30]。
        TW = H3("#b3adab"); _ta0, _ta1, _tb0, _tb1 = 544.5, 552.0, -15.0, -7.5
        for (i, j) in [(i, j) for i in range(int((480-X0)/s), int((496-X0)/s)) for j in range(int((-260-Y0)/s), int((-244-Y0)/s))]:
            a_, b_ = b20_ab(*b20_ctr(i, j))
            if not (_ta0 <= a_ < _ta1 and _tb0 <= b_ < _tb1): continue
            ea = min(a_-_ta0, _ta1-a_); eb = min(b_-_tb0, _tb1-b_); edge = min(ea, eb) < 0.6; pier = ea < 1.6 and eb < 1.6
            for k in range(b20_K(18.5), b20_K(41.0)):
                z = k*0.5-20.0
                if z < 16.5:
                    if not edge: continue
                    c_ = TW
                    if b_-_tb0 < 0.6 and (a_-(_ta0+_ta1)/2)**2 + (z+0.25-13.6)**2 < 1.25**2: c_ = H3("#7f7976")     # 圆形浮雕
                    GT[(i, j, k)] = c_
                elif z < 17.0: GT[(i, j, k)] = TW                                    # 镂空框架的底板
                elif z < 20.0:
                    if pier and edge: GT[(i, j, k)] = TW                             # 四角墩
                elif edge: GT[(i, j, k)] = TW                                        # 顶圈梁
        fine_mesh(GT, s, "教一南门架与方塔")
        # 旗杆：门架正前方南广场中轴上，红色基座 [V03_t26、crop_gate27b.jpg]；位置 = 第 2、3 榀柱之间正前方约 5 m；杆高约 16 m（V03_t26 以方塔为尺，估）
        FP = {}; _fx, _fy = b20_xy(524.0, -20.5); _fi, _fj = int(math.floor((_fx-X0)/0.2)), int(math.floor((_fy-Y0)/0.2)); _fk = int(19.0/0.2)
        for a_ in range(-6, 7):
            for b_ in range(-6, 7):
                for k in range(0, 3): FP[(_fi+a_, _fj+b_, _fk+k)] = H3("#b0282a")
        for k in range(3, int(16.0/0.2)): FP[(_fi, _fj, _fk+k)] = H3("#e9e9e9")
        for a_ in range(1, 9):
            for k in range(int(14.4/0.2), int(15.8/0.2)): FP[(_fi+a_, _fj, _fk+k)] = H3("#d2201f")
        fine_mesh(FP, 0.2, "教一南广场旗杆")

        # ====================== 三、教一主楼（第六轮按正俯视/西北高空/东南高空三个方向重做）======================
        # 平面分块全部由 V07 t41.5 正俯视量出（屋顶层比例 4.48 px/m，以 OSM 轮廓东西两端、南北檐口对齐；误差约 ±1 m）；a、b 为教一自身坐标。
        J1 = {}; kb1 = b20_K(19.0); ROOF1 = 23.4                                    # 6 层 × 3.9 m
        # 屋面高低：端部塔块比主屋面高一截、外侧小块略低 [V08 t37/t38 西端、V03 t28 与 V08 t44 东端]；高差 2.5–3 m、楼梯塔 6–7 m 为按层高目估
        J1BOX = ((480.5, 491.0, 20.3, 27.2, 29.5), (421.0, 430.0, 20.3, 27.0, 30.0),      # 东、西连接体正中凸进内院的楼梯塔（顶上是两级空框架）[V08 t37/t38]
                 (489.3, 499.0, 39.7, 51.7, 26.4), (489.6, 499.0, -4.1, 7.7, 26.4),      # 东端南、北两个高塔块 [V03 t28、V08 t44]
                 (409.0, 419.2, 42.7, 51.2, 25.9), (409.0, 419.2, -4.1, 4.4, 25.9),      # 西端两个高的白色实墙塔块 [V08 t37]
                 (409.0, 418.6, 53.7, 63.0, 22.4), (409.0, 418.6, -14.4, -5.7, 22.4))    # 西端外侧两个略低、带屋面栏杆的块 [V08 t37]
        def b20_j1h(a, b):
            for (a0, a1, b0, b1, h_) in J1BOX:
                if a0 <= a < a1 and b0 <= b < b1: return h_
            if 424.0 <= a < 486.5 and 8.0 <= b < 39.6: return None                      # 内院：62×31 m [V07 t41.5]
            if a >= 498.3 and 14 < b < 40: return 8.8                                   # 东面正中两层高的深色玻璃门厅 [V08 t41、V03 t28]
            return ROOF1
        J1H = {}
        for (i, j) in set(raster_s(B20_J1POLY, s)):
            h_ = b20_j1h(*b20_ab(*b20_ctr(i, j)))
            if h_: J1H[(i, j)] = b20_K(h_)
        for i in range(b20_cell(*b20_xy(409, 66))[0]-90, b20_cell(*b20_xy(500, 0))[0]+60):       # 两座楼梯塔凸进内院的部分不在 OSM 轮廓里，补上
            for j in range(b20_cell(0, -260)[1], b20_cell(0, -110)[1]):
                if (i, j) in J1H: continue
                a, b = b20_ab(*b20_ctr(i, j))
                if (480.5 <= a < 488 and 20.3 <= b < 27.2) or (422 <= a < 430 and 20.3 <= b < 27.0): J1H[(i, j)] = b20_K(b20_j1h(a, b))
        J1W = H3("#f0e8d8"); J1BEIGE = H3("#ddcfb6"); J1GL = H3("#1c2a3a", 1); J1GL2 = H3("#39424c"); J1PV = H3("#33425c"); J1PV2 = H3("#6f7f99"); J1RF = H3("#a9a59c"); J1RF2 = H3("#8b8782"); J1BL = H3("#98a4c0")
        def b20_j1wall(a, b, z, fa, fb, hh):
            if z < 0: return H3("#a9a59f")
            zf = z % 3.9; fl = int(z // 3.9)
            east, west = fa > 0.7, fa < -0.7
            end_ = (a >= 489.0 or a < 419.3) and not 7.7 <= b < 39.7                                              # 东、西两端的实墙塔块
            if (480.5 <= a < 491.2 or 421 <= a < 430.3) and 20 <= b < 27.4 and (abs(fb) > 0.7 or (a < 440 and east) or (a > 470 and west)):   # 内院楼梯塔：两侧实墙，正面一排排水平条缝窗 [V08 t37/t38]
                if z > ROOF1: return J1W
                if abs(fb) <= 0.7 and 21.6 <= b < 25.8 and (z % 1.95) < 1.0: return J1GL2
                return J1W if zf >= 0.5 else J1BEIGE
            if z >= min(hh, ROOF1+0.3) - 0.5 and hh <= ROOF1: return J1W                 # 檐口
            if hh < 10 and a >= 498:                                                    # 门厅：深色玻璃，上沿一道挑出的浅色檐板 [V08 t44、V03 t28 玻璃门厅]；门楣字"第一教学楼"太小，只做一道浅色字带示意 [V08 t44]
                if z >= 8.0: return J1W
                if east and 6.3 <= z < 7.3 and 22.5 <= b < 29.5 and (b % 1.5) < 1.0: return H3("#d9d4c6")
                return H3("#2b3036") if (b % 2.0) < 0.5 or z >= 6.0 else H3("#26323f", 1)
            if end_ and not (418.7 <= a < 489.0):
                sl_b = (-6.6 <= b < -4.1) or (51.7 <= b < 53.7) if west else ((-6.6 <= b < -4.1) or (51.7 <= b < 52.9))
                if (east or west) and sl_b: return J1W if zf < 0.6 else J1GL2            # 两块之间的竖缝：一层层小阳台 [V08 t37 西端、V03 t28 东端]
                if zf >= 3.4 and not west: return J1BL                                  # 每层一道灰蓝色水平腰线 [V03 t28、V08 t44]
                w_ = 1.2 <= zf < 2.9 and z < ROOF1
                if east:
                    if -4.1 <= b < 7.7: return J1GL if (0.8 <= zf < 3.2 and z < ROOF1 and 1.0 <= b < 5.0) else J1W        # 南塔块：每层一个宽窗
                    if 39.7 <= b < 51.7: return J1GL if (0.8 <= zf < 3.2 and z < ROOF1 and 42.5 <= b < 46.5) else J1W     # 北塔块：同
                    return J1GL if w_ and any(b0 <= b < b0+1.1 for b0 in (-12.6, -9.4, 54.4, 58.4)) else J1W              # 外侧块：每层两个小方窗
                if west:                                                                # 西端：高塔块是整面白实墙，外侧低块每层两个小方窗 [V08 t37]
                    return J1GL if w_ and any(b0 <= b < b0+1.2 for b0 in (-12.4, -9.2, 55.8, 59.4)) else J1W
                if a >= 489.0 and (b < -10 or b > 58): return J1GL if (w_ and 493.8 <= a < 495.0) or (0.8 <= zf < 3.2 and 490.2 <= a < 492.0) else J1W   # 东端块的南、北面：一个大窗 + 一个小方窗 [V03 t28]
                return J1GL if w_ and (a % 4.0) < 1.5 else J1W                           # 其余转角小面：每层小窗 [V08 t37 南塔块北侧面有一列窗]
            if abs(fb) > 0.7 and 452.4 <= a < 454.4: return J1BEIGE if zf > 0.6 else J1W   # 南、北楼正中的伸缩缝（上下通高的实墙窄条）[V07 t41.5、V03 t28、V11 t4]
            p_ = a if abs(fb) > 0.7 else b                                              # 南、北楼内外长立面和连接体：每层 窗台线 + 米黄窗下墙 + 通长窗（每 3 m 一根细柱、中间深色窗框）[V03 t28、V11 t1 右侧、V08 t37/t38 内院、V08 t44 东面]
            if zf < 0.5: return J1W
            if zf < 1.5: return J1BEIGE
            if zf < 3.4: return J1BEIGE if (p_ % 6.0) < 0.6 else (J1GL2 if (p_ % 1.5) < 0.5 else J1GL)
            return J1W
        for (i, j), hk in J1H.items():
            x, y = b20_ctr(i, j); a, b = b20_ab(x, y); base_roof = hk == b20_K(ROOF1); out = False; edge_ = False
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nh = J1H.get((i+dx, j+dy))
                if nh is not None and nh >= hk: continue
                edge_ = True
                fa, fb = dx*B20_U[0]+dy*B20_U[1], dx*B20_V[0]+dy*B20_V[1]
                for k in range(-2 if nh is None else nh, hk-1): J1[(i, j, kb1+k)] = b20_j1wall(a, b, (k+0.5)*s, fa, fb, hk*0.5)
                if nh is None: out = True
            J1[(i, j, kb1+hk-1)] = J1RF2 if (hk*0.5 > ROOF1 or hk*0.5 < 23) else J1RF     # 塔块屋面更深更旧 [V07 t41.5]
            if edge_ and hk*0.5 > 10 and hk*0.5 < 28: J1[(i, j, kb1+hk)] = J1W; J1[(i, j, kb1+hk+1)] = J1W          # 女儿墙
        def b20_j1cells(a0, a1, b0, b1):
            cs = [b20_xy(a_, b_) for a_ in (a0, a1) for b_ in (b0, b1)]
            i0_, j0_ = b20_cell(min(c[0] for c in cs), min(c[1] for c in cs)); i1_, j1_ = b20_cell(max(c[0] for c in cs), max(c[1] for c in cs))
            for i in range(i0_, i1_+1):
                for j in range(j0_, j1_+1):
                    a_, b_ = b20_ab(*b20_ctr(i, j))
                    if a0 <= a_ < a1 and b0 <= b_ < b1: yield i, j, a_, b_
        kc_ = kb1+b20_K(ROOF1+2.5)
        # 南、北楼外侧半边：一整条架空的大棚架（原来是混凝土格栅 V07 t41.5/V01 t0，现在顶上满铺光伏 V08 t37/t38、V03 t96），挑出外墙约 1 m，正中断开；下面是短柱和阴影
        for b0_, b1_, sg in ((52.4, 66.4, 1), (-19.4, -4.9, -1)):
            for i, j, a, b in b20_j1cells(419.2, 489.6, b0_, b1_):
                gap = 452.9 <= a < 454.6
                rim = a < 420.0 or a >= 488.8 or b < b0_+0.6 or b >= b1_-0.6 or 452.3 <= a < 452.9 or 454.6 <= a < 455.2
                if gap: continue
                J1[(i, j, kc_-1)] = J1W if rim else H3("#6c6a66")
                if not rim: J1[(i, j, kc_)] = J1PV2 if ((b-b0_) % 2.0) < 0.5 else J1PV
                mid = abs(b-(b0_+b1_)/2) < 0.3
                if (a % 4.5) < 0.5 and (abs(b-(65.0 if sg > 0 else -18.0)) < 0.3 or abs(b-(53.0 if sg > 0 else -5.5)) < 0.3 or mid):
                    for k in range(kb1+b20_K(ROOF1), kc_-1): J1.setdefault((i, j, k), J1W)
        # 内侧半边（低一级的平屋面）：每半段三条纵向光伏板 [V08 t37/t38、V08 t47 右缘]
        for bs in ((41.6, 43.4), (44.4, 46.2), (47.2, 49.0), (-2.6, -0.8), (0.2, 2.0), (3.0, 4.8)):
            for a0_, a1_ in ((425.0, 449.5), (458.0, 485.0)):
                for i, j, a, b in b20_j1cells(a0_, a1_, *bs):
                    J1[(i, j, kb1+b20_K(ROOF1)+1)] = J1PV2 if ((a-a0_) % 3.0) < 0.5 else J1PV
        for b0_, b1_ in ((39.8, 52.4), (-4.9, 7.6)):                                    # 内侧屋面正中的分缝矮墙 [V07 t41.5]
            for i, j, a, b in b20_j1cells(453.0, 454.0, b0_, b1_):
                for k in range(3): J1[(i, j, kb1+b20_K(ROOF1)+k)] = J1W
        # 东、西连接体屋顶的混凝土花架（方框 + 横梁）[V07 t41.5、V08 t37 近景、V08 t44]
        for a0_, a1_ in ((413.0, 423.4), (486.5, 497.3)):
            for i, j, a, b in b20_j1cells(a0_, a1_, 12.8, 34.8):
                if min(a-a0_, a1_-a, b-12.8, 34.8-b) < 1.6 or ((b-12.8) % 4.4) < 0.6: J1[(i, j, kb1+b20_K(ROOF1+1.5))] = J1W; J1[(i, j, kb1+b20_K(ROOF1+1.5)-1)] = J1W
        # 两座楼梯塔顶上再叠一级空框架 [V08 t37 近景：下级空框 + 上级小框]
        for (a0_, a1_, b0_, b1_, h_) in J1BOX[:2]:
            c0, c1 = (a0_+4.5, a1_-0.3) if a0_ > 450 else (a0_+0.3, a1_-4.0)
            for i, j, a, b in b20_j1cells(c0, c1, b0_, b1_):
                m_ = min(a-c0, c1-a, b-b0_, b1_-b)
                if m_ < 0.7:
                    crn = min(a-c0, c1-a) < 0.8 and min(b-b0_, b1_-b) < 0.8
                    for k in range(b20_K(h_), b20_K(h_+3.0)):
                        if crn or k >= b20_K(h_+3.0)-2: J1[(i, j, kb1+k)] = J1W
        for x_a, x_b in ((451.0, 41.0), (486.0, 41.5), (456.0, 6.5)):                   # 屋面上两三个蓝色小水箱 [V07 t41.5、V08 t38]
            i, j = b20_cell(*b20_xy(x_a, x_b))
            for p in range(3):
                for q in range(3):
                    for k in range(3): J1[(i+p, j+q, kb1+b20_K(ROOF1)+k)] = H3("#4f9fd6")
        # 门厅前地面两侧：修剪绿篱带（宽约 3 m）和一排蓝色展板 [V07 t41.5、V08 t41/t44]
        for b0_, b1_ in ((41.0, 61.0), (-8.0, 13.5)):
            for i, j, a, b in b20_j1cells(500.2, 502.8, b0_, b1_):
                for k in range(2): J1.setdefault((i, j, kb+k), H3("#3f7a2c") if (i*3+j*5+k) % 4 else H3("#4d8a35"))
        for b0_, b1_ in ((40.0, 51.0), (0.5, 12.0)):
            for i, j, a, b in b20_j1cells(505.0, 505.6, b0_, b1_):
                for k in range(1, 5): J1[(i, j, kb+k)] = H3("#2f62c8") if ((b-b0_) % 1.5) >= 0.5 and k < 4 else H3("#e8ecf2")
        fine_mesh(J1, s, "教一主楼")

        # ====================== 四、内庭、北端场地的树和花池 ======================
        PL = {}
        b20_tree(PL, B20_C[0], B20_C[1], 20.0, 6.5, 3.0, (0.07, 0.24, 0.06), 3)    # 圆心花池正中一棵圆球形常绿乔木，冠幅约 6 m [V08_t45、V07_t36]
        for az_ in (41, 58, 75, 92, 109, 126, 142, 159, 176):                       # 红叶花池外侧一圈落叶乔木：9 棵，半径约 26 m，冠幅 6–8 m，嫩黄绿色 [V08_t47 逐棵换算（92°–176° 六棵），其余按同一间距 17° 往北排；V07_t41 可见北到约 40°]
            b20_tree(PL, B20_C[0]+26*math.sin(math.radians(az_)), B20_C[1]+26*math.cos(math.radians(az_)), 20.0, 8.0, 3.3, (0.30, 0.46, 0.10), az_)
        for azc in (34, 66, 98, 133, 165):                                          # 红叶灌木修剪成半米高的一整块，每池里两三个绿色球形灌木 [V08_t45、V07_t36]
            for i in range(int((B20_C[0]-22-X0)/s), int((B20_C[0]+22-X0)/s)):
                for j in range(int((B20_C[1]-22-Y0)/s), int((B20_C[1]+22-Y0)/s)):
                    r, az = b20_pol(*b20_ctr(i, j))
                    if 14 <= r < 21 and abs(az-azc) < 10.4: PL[(i, j, kb)] = H3("#a05a42")
            for dz_, rr_ in ((-5.0, 16.0), (4.0, 18.5)):
                x, y = B20_C[0]+rr_*math.sin(math.radians(azc+dz_)), B20_C[1]+rr_*math.cos(math.radians(azc+dz_)); i, j = b20_cell(x, y)
                for a_ in (0, 1):
                    for b_ in (0, 1): PL[(i+a_, j+b_, kb+1)] = H3("#3f7a2c")
        for az_, rr_, h_, cr_ in ((6.0, 74.0, 6.5, 3.2), (10.5, 75.0, 7.0, 3.4), (8.5, 72.0, 6.5, 3.0)):   # 草坪岛上连成一大团的紫红叶小乔木 [V08 t37/t38、V07 t41.5、V03 t33]（春季开粉白花 V11 t1；全片按夏季做）
            b20_tree(PL, B20_C[0]+rr_*math.sin(math.radians(az_)), B20_C[1]+rr_*math.cos(math.radians(az_)), 19.0, h_, cr_, (0.17, 0.045, 0.065), int(az_))
        x, y = b20_xy(434.0, 34.8); b20_tree(PL, x, y, 19.0, 9.0, 4.2, (0.07, 0.25, 0.06), 5, 2)      # 内院西北角一棵大树 [V07 t41.5]
        for a_, b_ in ((430.5, 10.5), (441.0, 10.5), (451.5, 10.5), (451.5, 34.0), (451.5, 36.5)):    # 内院草地上的几个修剪球 [V07 t41.5]
            i, j = b20_cell(*b20_xy(a_, b_))
            for p in range(3):
                for q in range(3):
                    for k in range(2): PL[(i+p, j+q, b20_K(19.0)+k)] = H3("#2c4a2a")
        fine_mesh(PL, s, "教一内庭树与花池")
    b20_fine()
