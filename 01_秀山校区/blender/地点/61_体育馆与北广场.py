# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。第六轮（xs6 E 组）新建：体育馆整栋重做 + 北广场大台阶 + 平台连桥。
须与 60_西区田径场与体育馆.py 一起加载（用它的局部坐标 f60_uv / f60_xy 和小工具 f60_box / f60_tree / f60_car）。

位置：卫星影像不是正射，越高的东西越向南偏（校内宿舍、教工楼的影像屋顶都比地面轮廓偏南十几米）。用球场上的地面点反解 V03 t50、V07 t182 两帧相机，
  两帧一致得出体育馆墙脚比影像上的屋顶位置向北 7 m、向西约 2 m → 楼身用 g61_uv / g61_xy（= 局部坐标平移 (-2,+7)），地面铺装仍用影像坐标 f60_uv。
坐标：体育馆局部坐标 u 东、v 北，长轴自正北向东偏 20.5°，原点 (-500,-60)；高度 z 从田径场地面算起。
尺寸来源：[卫星] sat_z19 旋转 20.5° 后量；[V03 t39.5] 西北面全景、[V03 t50] 东面正视两帧做了相机反解和立面拉正，与下面的尺寸残差大多 ≤3 像素。
  （旧模型的 145 m 长、15° 是把北侧影子也算进楼身造成的；真实约 75 × 119 m。）
没有任何素材正面拍到南立面（查过 V01、V03、V04、V07、V08、V09、V11 全片），只有侧面能看到南端同样有一排弧形肋和百叶 → 肋、百叶照做，后面的墙保持中性灰。"""
if PHASE == "early":
    G61 = {}
    def g61_uv(x, y): u, v = f60_uv(x, y); return u+2.0, v-7.0
    def g61_xy(u, v): return f60_xy(u-2.0, v+7.0)
    trees[:] = [t for t in trees if not (lambda q: -48 < q[0] < 58 and -70 < q[1] < 100)(f60_uv(t[0], t[1]))]      # 楼身、广场、环路上不要通用流程认出来的树（多半是影子）；真的树在下面补
    G61["AS"] = [(-519, 26), (-505, 31), (-480, 25), (-455, 21.5), (-424, 22), (-416, 29), (-431, -14), (-446, -14), (-452, 8), (-512, 30)]
if PHASE in ("ground", "ground05"):
    def g61_paint(A, s, zset):
        """体育馆四周地面。A 颜色数组；zset(切片, 掩码外距离) 写高度。"""
        n1, n2 = A.shape[0], A.shape[1]; C_ = lambda h: np.array(hexc(h), np.float32)
        i0, i1 = max(0, int((-680-X0)/s)), min(n1, int((-395-X0)/s)); j0, j1 = max(0, int((-185-Y0)/s)), min(n2, int((90-Y0)/s))
        if i0 >= i1 or j0 >= j1: return
        XX, YY = np.meshgrid(X0+(np.arange(i0, i1)+0.5)*s, Y0+(np.arange(j0, j1)+0.5)*s, indexing="ij"); u, v = f60_uv(XX, YY); S = A[i0:i1, j0:j1]
        bx = lambda a0, a1, b0, b1: (u >= a0) & (u < a1) & (v >= b0) & (v < b1)
        ASP, PALE, KERB, GRS, PARK, WHT = C_("#6b6e72"), C_("#c4bfb4"), C_("#d5d0c4"), C_("#5ca03e"), C_("#b3b39c"), C_("#e8e8e4")
        if zset: zset((slice(i0, i1), slice(j0, j1)), np.maximum(np.maximum(-47-u, u-57), np.maximum(-72-v, v-100)))
        # ---- 楼的四周 [卫星] ----
        S[bx(-49, 57, -76, -61)] = GRS; S[bx(42, 57, -62, 60)] = GRS
        S[bx(-47, 50, -70, -66.5)] = C_("#b5b0a5")                                     # 南侧环路（浅色水泥）
        S[bx(-36, 41, -66.5, 63)] = C_("#8a8d90")
        S[bx(-38, -33, -68, 60)] = PALE; S[bx(-47, -38, -70, 100)] = ASP               # 西侧：浅色步道 + 沥青车道
        S[bx(-38.4, -38, -66, 76) | bx(-47, -46.6, -28, 90)] = WHT
        if s < 1:                                                                     # 西侧车道靠楼一边的白色车位线 [V03 t39.5、卫星]
            S[bx(-43.2, -42.8, -30, 50)] = WHT; S[bx(-43, -38.4, -30, 50) & (np.floor((v+100)/0.5).astype(int) % 11 == 0)] = WHT
        S[bx(41, 45.5, -66, 51)] = PALE; S[bx(41, 46, 60, 100)] = PALE                 # 东侧窄车道
        S[bx(-47, 41, 63, 78)] = C_("#a9a69e")
        S[f60_pin(G61["AS"], XX, YY)] = ASP; S[bx(-46, 36, 77.5, 90)] = ASP              # 北面的沥青停车场 [卫星、V07 t71–73]
        S[bx(47, 63, 60, 93)] = C_("#b9705c")                                          # 看台北端背后的红砖小广场 [卫星、V09 t26]
        S[bx(41, 47, 60, 84)] = C_("#9b978d")
        # ---- 西侧两块停车场（浅色嵌草砖车位 + 沥青通道 + 树篱）[卫星，坐标 U=u+85、W=v+15] ----
        U, W = u+85, v+15; bw = lambda a0, a1, b0, b1: (U >= a0) & (U < a1) & (W >= b0) & (W < b1)
        S[bw(-33, 39, -20, -15) | bw(-23, -18.5, -49, -15) | bw(-19, 41, -35, -30.5) | bw(-19, 51, -53, -48) | bw(41, 51, -56, -15) | bw(26, 31, -15, 26.5) | bw(31, 39, 21, 26.5)] = ASP
        S[bw(-18, 38, -30.5, -24) | bw(-18, 37, -40.5, -35) | bw(-8, 37, -47.5, -41.5) | bw(-9, 37, -57, -53) | bw(-30, -24, -48, -24) | bw(20, 26, -9.5, 17.5) | bw(31, 37, -10, 20)] = PARK
        S[bw(-18, 39, -24, -20) | bw(-18, 37, -41.5, -40.5) | bw(38, 41, -47, -35) | bw(-33, 26, -15, -10) | bw(37, 39, -10, 20)] = C_("#438433")
        if s < 1: S[(bw(-18, 38, -30.5, -24) | bw(-18, 37, -40.5, -35) | bw(-8, 37, -47.5, -41.5) | bw(-9, 37, -57, -53)) & (np.floor((U+100)/0.5).astype(int) % 5 == 0)] = C_("#cfcdbd")
        S[bw(-33, 26, -15.4, -14.8) | bw(25.4, 26, -15, 26.8) | bw(25.4, 39, 26.2, 26.8)] = KERB
        for L_ in ([(-32, -5.5), (-20, 0.5), (-8, 9), (0, 17), (6, 26), (12, 38), (18, 51), (24, 66)], [(-28, -1), (-18, 9), (-11, 19), (-10, 27)]):      # 河边草坡上的两条浅色弯路 [卫星、V03 t39.5 右下]
            P_ = [f60_xy(a-85, b-15) for a, b in L_]
            for (x1, y1), (x2, y2) in zip(P_[:-1], P_[1:]):
                dx_, dy_ = x2-x1, y2-y1; t = np.clip(((XX-x1)*dx_+(YY-y1)*dy_)/(dx_*dx_+dy_*dy_), 0, 1); S[(np.hypot(XX-x1-t*dx_, YY-y1-t*dy_) < 1.2) & (U < 39)] = C_("#d3c4a8")
if PHASE == "ground":
    _c61 = f60_xy(113+20, 26)                                                         # 田径场内一点（60 号模块已把田径场整平）
    G61["g"] = int(G[min(max(int(math.floor(_c61[0]-X0)), 0), NX-1), min(max(int(math.floor(_c61[1]-Y0)), 0), NY-1)])
    def g61_z1(sl, dist):
        """楼与广场整平到田径场同一高度，外圈 24 米内按 1:3 接回原地形。"""
        q = G[sl]; g_ = G61["g"]; lim = np.ceil(np.maximum(dist, 0)/3.0); n = np.where(dist <= 0, g_, np.clip(q, g_-lim, g_+lim)).astype(q.dtype)
        xx, yy = np.meshgrid(X0+np.arange(sl[0].start, sl[0].stop)+0.5, Y0+np.arange(sl[1].start, sl[1].stop)+0.5, indexing="ij")
        k = (~WATER[sl]) & (dist < 24) & ~f60_pin(F60["PB"][376384804], xx, yy); q[k] = n[k]
    g61_paint(COL, 1.0, g61_z1)
if PHASE == "ground05": g61_paint(COL05, 0.5, None)

if PHASE == "fine":
    def g61_gym():
        s = 0.5; D = {}; z0 = G61["g"]+1.0; k0 = int(round(z0/s))
        METAL, METL, METD, RED, GLS, MUL, RIBT, RIBS = H3("#8494a8"), H3("#9fb0c4"), H3("#5f6e82"), H3("#e85c70"), H3("#1f2c40", 1), H3("#5d6b7e"), H3("#a3abb0"), H3("#465262")
        REDW = H3("#fb7d8d")                                                          # 西、北两面在成片光照下背阴，颜色提亮一点，好与 V03 t39.5 的粉红接近
        WHITE, NEUT, BASE_, ROOFW = H3("#dfe2e8"), H3("#9a9c9e"), H3("#cdbfae"), H3("#e6e9ec")
        # 金属带中心线（v, z）：东、西立面相同 [V03 t39.5/t50 拉正后量]
        arc = lambda cv, cz, r, a0, a1, n=8: [(cv+r*math.cos(math.radians(a0+(a1-a0)*q/n)), cz+r*math.sin(math.radians(a0+(a1-a0)*q/n))) for q in range(n+1)]
        B_S = [(-63.0, -0.5), (-66.0, 13.0)] + arc(-61.0, 13.0, 5.0, 180, 90) + [(-33.5, 18.0)]
        B_U = [(-33.5, 18.0), (-11.0, 22.4), (43.0, 22.4)]
        B_N = arc(43.0, 14.6, 7.8, 90, 0) + [(50.6, 13.0), (46.0, 4.0)]
        B_B = [(46.0, 3.8), (-6.0, 3.8), (-33.5, 17.6)]
        def pd(v, z, L):
            b_ = 1e9
            for (x1, z1), (x2, z2) in zip(L[:-1], L[1:]):
                dx, dz = x2-x1, z2-z1; t = min(1.0, max(0.0, ((v-x1)*dx+(z-z1)*dz)/(dx*dx+dz*dz or 1e-9))); b_ = min(b_, math.hypot(v-x1-t*dx, z-z1-t*dz))
            return b_
        def ztop(v): return 18.0 if v < -33.5 else 18.0+4.4*min(1.0, (v+33.5)/22.5)
        # 棋盘格红板（v 起止；自上而下 4 排，每排高 3.85 m；东西两面同一布局）[V03 t39.5 西面、t50 东面拉正后逐块读]
        ROWS = (((-24.0, -22.6), (-20.3, -19.1), (-15.4, -13.1), (-9.7, -8.5), (-4.1, -2.9), (-0.9, 0.2), (4.5, 5.7), (7.8, 8.9), (9.9, 12.1), (15.3, 16.4), (19.6, 20.7), (21.7, 22.8)),
                ((-27.7, -26.5), (-25.2, -24.0), (-22.7, -21.4), (-19.1, -18.0), (-16.7, -15.5), (-10.8, -9.7), (-6.4, -4.1), (-2.0, -0.9), (2.4, 3.5), (5.6, 6.7), (8.9, 9.9), (13.2, 14.3), (18.5, 20.7), (22.8, 23.9)),
                ((-17.9, -16.7), (-15.4, -14.2), (-13.1, -10.9), (-7.4, -6.3), (-4.1, -3.0), (-0.9, 1.3), (3.4, 4.5), (7.8, 8.9), (12.1, 13.2), (15.3, 16.4), (17.5, 18.5), (20.7, 21.8)),
                ((-9.7, -8.5), (-6.3, -5.2), (-1.9, -0.8), (2.5, 3.5), (10.0, 12.2), (14.3, 15.4), (18.55, 19.6), (22.8, 23.9)))
        fl = lambda a: int(math.floor(a))
        def curtain(t, z):                                                            # 深色方格玻璃幕墙：真实竖梃约 1.2 m 一根，0.5 米格里 1.5 m 一根
            return MUL if (fl(t*2) % 3 == 0 and fl(z*2) % 2) or fl(z*2) % 6 == 0 else GLS
        def side(v, z, east):
            """东、西立面某点的颜色；None = 没有墙。"""
            if z > ztop(v) or v < -61.0 or v > 46.0: return None
            if z > 12.5 and v > 40.0+(22.6-z)*0.60: return None
            diag = 17.6-13.8*(v+33.5)/27.5                                             # 下斜带的高度
            if v < -33.0 or (v < -6.0 and z < diag):                                   # 低馆及斜带下方：连成一片的玻璃幕墙 + 4 根白方柱
                if z < 0.5: return NEUT
                if not east and v > -34.0 and z < 2.8: return BASE_ if not (1.0 <= z < 2.0 and (v % 5.0) < 1.5) else GLS
                if any(abs(v-c) < 1.05 for c in (-33.2, -42.0, -51.0, -59.7)): return WHITE
                if east:
                    if -30.0 <= v < -25.0 and 5.2 <= z < 8.5: return H3("#6b5447") if z < 8.0 else METD       # 东面主入口：棕色门 + 一道雨篷 [V03 t50]
                    if 8.0 <= z < 9.0 and any(a <= v < a+1.3 for a in (-22.8, -19.2, -15.6)): return H3("#4f8fd6")      # 三块蓝色横牌 [V03 t50]
                elif 4.0 <= z < 5.0 and any(a <= v < a+1.0 for a in (-40.0, -38.0, -48.5, -46.5, -56.5)): return H3("#e8e8e4")      # 玻璃上贴的白纸牌 [V03 t39.5]
                return curtain(v, z)
            if z < 3.0:                                                                # 底带以下：西面米色基座层 + 小窗、门、白色空调外机 [V03 t39.5、V09 t26]
                if east: return H3("#b9b1a5")                                         # 东面基座被看台和平台挡住 → 同色平墙
                if 0.8 <= z < 2.2 and (v % 4.5) < 1.2: return H3("#2b3440", 1)
                if z < 2.2 and (v % 18.0) > 16.6: return H3("#4a4e54")
                if z < 0.9 and 2.6 <= (v % 4.5) < 3.4: return H3("#f0f0f0")
                return BASE_
            if v >= 24.0:                                                             # 北段整面红色板墙
                if not east:
                    for (a, z_, w_) in ((45.0, 16.0, .7), (45.0, 9.0, .7), (31.0, 19.0, .6), (37.5, 10.5, .5), (27.0, 14.0, .5)):
                        if abs(v-a) < w_ and abs(z-z_) < w_: return H3("#e6dccb") if a < 45 else H3("#39424c")      # 两个小窗、三块浅色小牌 [V03 t39.5]
                else:
                    for (a, z_) in ((42.0, 18.0), (44.8, 12.0)):
                        if abs(v-a) < 0.7 and abs(z-z_) < 0.7: return H3("#39424c")                               # 两个小百叶窗 [V03 t50]
                    if abs(v-34.0) < 0.6 and abs(z-19.0) < 0.5: return H3("#e6dccb")
                return (RED if east else REDW) if not (fl(v*2) % 5 == 0 or fl(z*2) % 6 == 0) else (H3("#dd5266") if east else H3("#ee6b7c"))      # 板缝略深一点
            if z < 5.2: return MUL
            if z > 20.8: return METD
            row = min(3, max(0, int((20.8-z)/3.85)))
            if any(a <= v < b_ for a, b_ in ROWS[row]): return RED if east else REDW
            return H3("#76849a") if (abs((20.8-z) % 3.85) < 0.5 and row) else (MUL if fl(v*2) % 4 == 0 else GLS)
        i0, i1 = int((-548-X0)/s), int((-432-X0)/s); j0, j1 = int((-138-Y0)/s), int((16-Y0)/s)
        RU = (-25.5, -20.0, -14.5, -9.0, -3.7, 1.2, 6.7, 12.0, 17.5, 23.0, 28.5, 33.5)      # 12 道弧形肋的 u 位置 [卫星、V03 t39.5]
        PN = [(38.5, 22.4)] + B_N; PS = [(-60.0, 18.0)] + B_S[::-1][1:]                       # 南北两端肋的走向，与金属带同一轮廓
        def along(L, step):
            out = []; t = 0.0
            for (x1, z1), (x2, z2) in zip(L[:-1], L[1:]):
                l = math.hypot(x2-x1, z2-z1)
                while t <= l and l > 0: out.append((x1+(x2-x1)*t/l, z1+(z2-z1)*t/l)); t += step
                t -= l
            return out
        BLN = [p for p in along(PN, 3.0) if p[1] > 12.6][1:]; BLS = [p for p in along(PS, 2.6) if p[1] > 9.0][1:]          # 肋间横向百叶片：北端自屋檐到红墙下沿约 8–9 道 [V07 t72]，真实叶片很薄；0.5 米格里只做 4 道、间距 3 m，免得把红墙全遮住；南端做到 z≈9 为估
        cache = {}
        def endcell(v, z, north):
            """南北端某 (v,z) 处：离肋轮廓的距离、离最近百叶片的距离。"""
            key = (round(v*4), round(z*4), north)
            if key not in cache: cache[key] = (pd(v, z, PN if north else PS), min(math.hypot(v-a, z-b_) for a, b_ in (BLN if north else BLS)))
            return cache[key]
        for i in range(max(0, i0), min(NX*2, i1)):
            for j in range(max(0, j0), min(NY*2, j1)):
                x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s; u, v = g61_uv(x, y)
                if not (-33.2 <= u <= 42.2 and -67.5 <= v <= 52.8): continue
                def put(z, c): D[(i, j, k0+int(math.floor(z/s)))] = c
                west, east = u < -30.0, u > 39.2; wallW, wallE = -31.3 <= u < -30.5, 39.6 <= u < 40.4
                if west or east:                                                      # 金属带（外挑约 2 m）+ 东西墙
                    for q in range(-1, 48):
                        z = (q+0.5)*s; d = min(pd(v, z, B_S), pd(v, z, B_U), pd(v, z, B_N), pd(v, z, B_B))
                        if d < 1.1: put(z, METL if d > 0.75 else (METAL if (fl(v/2.5)+q//4) % 2 else H3("#7b8ba0")))
                        elif wallW or wallE:
                            c = side(v, z, wallE)
                            if c is not None: put(z, c)
                    if west and -8.0 < v < 46.0 and u < -32.4:                         # 西面底带顶上一圈白色栏杆 [V03 t39.5]
                        put(5.6, H3("#eceef0"))
                        if fl(v*2) % 4 == 0: put(5.1, H3("#eceef0"))
                    if west and -30.0 < v < -24.0: put(6.0, H3("#c9ccd0"))             # 西面次入口雨篷
                    continue
                # ---- 屋面 ----
                if -19.5 <= v <= 40.0:
                    put(22.7, H3("#5fb9a4") if abs(v-9.7) < 0.35 else ROOFW if fl((u+100)/3.0) % 2 else H3("#dde1e5"))      # 高馆浅灰白金属屋面、正中一道青绿色细缝 [卫星、V09 t26]
                    if v < -18.9:
                        for q in range(29, 45): put(q*s, H3("#b5a896"))               # 高馆南墙（朝设备带）
                elif -61.0 <= v < -34.0:
                    put(17.7, ROOFW if fl((u+100)/3.0) % 2 else H3("#dde1e5"))
                elif -34.0 <= v < -24.0:                                              # 灰蓝色低屋面 + 两排小风帽 [V09 t26、t28；卫星]
                    put(15.7, H3("#8296ab"))
                    if -26 <= u <= 34 and min(abs(v+25.3), abs(v+27.0)) < 0.35 and ((u+26) % 4.6) < 0.8: put(16.2, H3("#d5d9dd"))
                    if v < -33.4:
                        for q in range(31, 36): put(q*s, H3("#b5a896"))
                elif -24.0 <= v < -19.5: put(14.7, H3("#8f8f8c"))                     # 设备平台
                if -61.6 <= v < -61.0:                                                 # 南端墙：中性灰，无依据
                    for q in range(0, 36): put(q*s, NEUT)
                # ---- 北端：斜红墙 + 下部玻璃 [V03 t39.5、V07 t71–73] ----
                if v > 39.5:
                    for q in range(24, 46):
                        z = (q+0.5)*s; vw = 40.0+(22.6-z)*0.60
                        if z >= 12.0 and abs(v-vw) < 0.55: put(z, H3("#c9b4b0") if (fl(u/1.4)*7+int(z/1.5)*13) % 41 == 0 else (H3("#ee6b7c") if fl((u+100)*2) % 5 == 0 else REDW))
                    if 45.6 <= v < 46.2:
                        for q in range(0, 24):
                            z = (q+0.5)*s; put(z, H3("#c9cdd2") if min(abs(u-c) for c in RU) < 0.5 else (H3("#2a2d31") if z < 5.2 else curtain(u, z)))
                # ---- 弧形肋 + 肋间横百叶（两端） ----
                if v > 38.4 or v < -60.0:
                    north = v > 0; rib = min(abs(u-c) for c in RU) < 0.36
                    for q in range(-1, 47):
                        z = (q+0.5)*s; d, bl = endcell(v, z, north)
                        if rib and d < 0.85: put(z, RIBT if d < 0.4 else RIBS)
                        elif not rib and bl < 0.36: put(z, RIBS if q % 2 else H3("#5b6a7c"))
        # ---- 设备 [V09 t26、t28；卫星]：自西向东 浅色箱、深色冷却机组、白罐 + 橙罐、成排黑色外机、褐色百叶箱、东端米色小间；位置按卫星，尺寸为估 ----
        for (u, v, lu, lv, h, c) in ((-27.5, -21.8, 5, 3.6, 3.5, "#d8d2c6"), (-20.0, -21.8, 6, 3.6, 2.5, "#3a3d42"), (-15.6, -23.0, 1.6, 1.6, 4.0, "#eef0f0"), (-13.2, -23.0, 1.6, 1.6, 3.0, "#d98a3c"),
                                     (-3.0, -21.6, 9, 3.4, 4.0, "#7a5a48"), (9.0, -21.6, 9, 3.4, 4.0, "#7a5a48"), (18.5, -21.6, 6, 3.0, 2.0, "#33363b"), (26.5, -21.8, 5, 4.0, 5.0, "#cbbba5"), (35.0, -21.6, 6, 3.6, 2.0, "#33363b")):
            f60_box(D, *g61_xy(u, v), z0+15.0, lu, lv, h, -20.5, c)
        fine_mesh(D, s, "体育馆")
        # ---- 0.2 米：西面红墙左上金字"安徽工业大学 / 体育馆"、北面玻璃上方金字"体育馆" [V03 t39.5、V11 t5；V07 t73]；字形为 11/9 行点阵近似 ----
        NM1 = ['.....#............#........................##.#..........##...........#..#....', '.....##........#.##.###.....#########......#..#..........#..........#..#.#....', '..#..#...##...########.........##..........#..#..........#..........#..###.#..', '.##..#.........#...#.###.......##..........#..#.##...##########...##......##..', '....##....#...##.####.##.......##........#.#..#.#........##.......#.#######...', '...###.####...##.###.##........##........###..#.#........#..............##....', '...##..##......#.###.##........##........###..##........##.#..........##...#..', '...##.##.......#.##..##........##..........#..#.........#..##.........##......', '.....####......##.##.##........##...#......#..#........#....##.........#......', '...###..##.....#.##.#.##...##########...##########....#......##......###......', '......................................................................#.......']
        NM2 = ['..#..#.........#........#...#....', '..#..#..#......##..#...#.#..#.#..', '.##..##.......#..##....#.##...#..', '.##..##.....#####.##....#.##.##..', '..#.##.#.....#....#.....#..#.#...', '..##.#.##....#...##.....#.##..#..', '..#..####....#...##.....##.#..#..', '..#..#.......#....#....##..#.##..', '.....#.......#...#...............']
        L2 = {}; s2 = 0.2; GOLD = H3("#c79a3a")
        def pl(u, v, z): x, y = g61_xy(u, v); L2[(int(math.floor((x-X0)/s2)), int(math.floor((y-Y0)/s2)), int(math.floor((z0+z)/s2)))] = GOLD
        for rows_, ztop_, v_ in ((NM1, 17.6, 43.2), (NM2, 12.4, 42.6)):                 # 上行字高约 2.2 m、长约 15.6 m
            for r_, line in enumerate(rows_):
                for c_, ch in enumerate(line):
                    if ch == "#":
                        for dq in (0.0, 0.1): pl(-31.55, v_-(c_+0.5)*0.2-dq, ztop_-(r_+0.5)*0.2)
        for r_, line in enumerate(NM2):                                                # 北面三个字跨三个开间、每字约 2.5 m 见方
            for c_, ch in enumerate(line):
                if ch != "#": continue
                g_, cc = divmod(c_, 11)
                for a in (0.05, 0.2):
                    for b_ in (0.05, 0.2): pl((9.4, 3.95, -1.25)[g_] - (cc-5)*0.27 - a, 46.6, 12.3-(r_*0.27)-b_)
        fine_mesh(L2, s2, "体育馆金字")
    def g61_plaza():
        """北广场大台阶、东侧连桥和看台背后的长平台 [卫星 rot 20.5°（影子提亮后量）、V07 t71–73 俯看、V03 t39.5]。平台面高约 5 m（V03 反解），台阶分两跑、中间一段歇台。"""
        s = 0.5; D = {}; z0 = G61["g"]+1.0; k0 = int(round(z0/s)); CONC, STEP, STP2, GRN, DARK, RAIL = H3("#bdb8ae"), H3("#c6c1b7"), H3("#a8a39a"), H3("#4f8a3a"), H3("#2c2f33"), H3("#e2e4e6")
        def stairz(v):
            if v < 63.4: return 5.0
            if v < 67.8: return 5.0-0.5*math.ceil((v-63.4)/0.9)                           # 上跑 5 级（每级做成 0.5 高 1 深，真实踏步更细）
            if v < 70.6: return 2.5
            return max(0.0, 2.5-0.5*math.ceil((v-70.6)/1.3))
        def hz(u, v):
            """→ (高度, 顶面颜色) 或 None。"""
            if -34.0 <= u <= 40.8 and 52.6 <= v < 63.0: return 5.0, H3("#b1ada4") if (int(u*2)+int(v*2)) % 9 else CONC
            if not (63.0 <= v < 77.5 and -35.0 <= u <= 36.0): return None
            for a, b_ in ((-31.5, -21.5), (-5.5, 9.5), (26.5, 33.0)):                    # 三组台阶
                if a <= u < b_: h = stairz(v); return h, (STP2 if h not in (2.5, 5.0) and h != stairz(v+0.5) else STEP)
            for a, b_ in ((-35.0, -31.5), (-21.5, -19.5), (-8.5, -5.5), (9.5, 13.0), (23.5, 26.5), (33.0, 36.0)):      # 台阶之间的跌落花坛
                if a <= u < b_: return max(0.5, math.ceil(5.0*(77.0-v)/14.0/1.5)*1.5-0.5), (GRN if min(u-a, b_-u) > 0.5 else CONC)
            return None                                                                # 其余是下沉的车位凹口，保持地面
        cells = {}
        for i in range(max(0, int((-540-X0)/s)), min(NX*2, int((-425-X0)/s))):
            for j in range(max(0, int((-40-Y0)/s)), min(NY*2, int((35-Y0)/s))):
                u, v = f60_uv(X0+(i+0.5)*s, Y0+(j+0.5)*s); r_ = hz(u, v)
                if r_ and r_[0] > 0: cells[(i, j)] = (int(round(r_[0]/s)), r_[1], u, v)
        for (i, j), (h, c, u, v) in cells.items():
            lo = min(cells.get((i+a, j+b_), (0,))[0] for a, b_ in ((1, 0), (-1, 0), (0, 1), (0, -1))); pocket = h == 10 and v > 62.3 and (-19.5 <= u < -8.5 or 13.0 <= u < 23.5)
            for k in range(min(lo, h-1), h):
                if v < 53.4 and k < h-1: continue
                D[(i, j, k0+k)] = c if k == h-1 else (DARK if pocket and k < 8 and ((u+100) % 5.4) > 0.8 else CONC)      # 车位凹口里侧通向平台底下的暗处，留柱 [V03 t39.5、V07 t72]
            if pocket or (h == 10 and u < -33.4):                                       # 平台临空边的栏杆
                D[(i, j, k0+h+1)] = RAIL
                if (i+j) % 3 == 0: D[(i, j, k0+h)] = RAIL
        def cel(x, y): return int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s))
        for u in (-0.5, 4.5):                                                         # 中间大台阶上的两道扶手 [V07 t72]
            for q in range(34):
                r_ = hz(u, 63.2+q*0.4); i, j = cel(*f60_xy(u, 63.2+q*0.4))
                if not r_: continue
                h = k0+int(round(r_[0]/s)); D[(i, j, h+1)] = RAIL
                if q % 4 == 0: D[(i, j, h)] = RAIL
        for a in (-7.0, 11.2, 25.0, -33.2, -20.5):                                      # 花坛里的红叶球 [V07 t72]
            for q in range(6):
                v = 64.5+q*2.3; r_ = hz(a, v)
                if r_: f60_box(D, *f60_xy(a, v), z0+r_[0], 1.4, 1.4, 1.0, 0, "#8c4a36" if q % 3 == 0 else "#5f8a3a")
        f60_box(D, *f60_xy(13.0, 63.5), z0, 4.0, 3.0, 8.0, -20.5, "#9fb8c4", mat=1); f60_box(D, *f60_xy(13.0, 63.5), z0+8.0, 4.5, 3.5, 0.5, -20.5, "#d5d9dd")      # 玻璃电梯间 [V07 t72 下方、卫星]
        # ---- 连桥与长平台：桥面 z≈5，浅米色 [卫星；V08 t58.5、V07 t182]；下面是地面车道 ----
        DK_, WLL = H3("#d2c8b8"), H3("#d8cdbd")
        def deck(u0, u1, v0, v1, solid, rail):
            pts = [f60_xy(a, b_) for a in (u0, u1) for b_ in (v0, v1)]
            for i in range(max(0, int((min(p[0] for p in pts)-X0)/s)), min(NX*2, int((max(p[0] for p in pts)-X0)/s)+1)):
                for j in range(max(0, int((min(p[1] for p in pts)-Y0)/s)), min(NY*2, int((max(p[1] for p in pts)-Y0)/s)+1)):
                    u, v = f60_uv(X0+(i+0.5)*s, Y0+(j+0.5)*s)
                    if not (u0 <= u < u1 and v0 <= v < v1): continue
                    D.setdefault((i, j, k0+9), DK_); D.setdefault((i, j, k0+8), WLL)
                    e = {"W": u-u0, "E": u1-u, "S": v-v0, "N": v1-v}
                    if solid and min(e.values()) < 0.6:
                        for k in range(0, 8): D.setdefault((i, j, k0+k), WLL if not (e["W"] < 0.6 and 2 <= k < 5 and ((v+200) % 6.0) < 1.5) else H3("#3b4650", 1))      # 长平台下的房间，西面几个小窗 [V03 t39.5 只看到一小段，间距为估]
                    if any(e[c] < 0.6 for c in rail):
                        D[(i, j, k0+11)] = RAIL
                        if (i+j) % 3 == 0: D[(i, j, k0+10)] = RAIL
        deck(38.4, 56.0, 54.0, 63.0, False, "NS"); deck(38.4, 56.0, -24.0, -13.0, False, "NS")
        deck(56.0, 66.8, -39.5, 11.5, True, "S"); deck(56.0, 66.8, 38.0, 71.0, True, "")
        for vv in (56.0, 61.0, -22.0, -15.0): f60_box(D, *f60_xy(50.5, vv), z0, 1.0, 1.0, 4.0, -20.5, "#cfc6b6")
        for q in range(30):                                                           # 平台北端下到红砖广场的台阶 + 西侧白墙、墙上红色图案和字 [V03 t39.5 左侧]
            f60_box(D, *f60_xy(61.0, 71.2+q*0.45), z0, 8.0, 0.6, max(0.5, 5.0-q*0.17), -20.5, "#c6c1b7")
        for q in range(26):
            f60_box(D, *f60_xy(56.4, 65.0+q*0.5), z0, 0.5, 0.6, 4.0 if q < 24 else 3.0, -20.5, "#ece9e4")
            if 4 <= q < 20: f60_box(D, *f60_xy(55.9, 65.0+q*0.5), z0+2.0+0.5*(q % 7 == 0)+(q-4)*0.05, 0.5, 0.5, 0.5, -20.5, "#cf3b3b")
        # ---- 车、灯、绿化 ----
        for (u, v, c) in ((-14.5, 71.0, "#f0f0f0"), (16.0, 72.0, "#23272d"), (21.0, 71.5, "#f0f0f0"), (12.0, 86.5, "#f4f4f2"), (17.0, 86.5, "#e8e8e8"), (44.0, 75.0, "#f0f0f0"), (44.8, 13.0, "#f0f0f0"), (44.8, 46.0, "#f0f0f0"),
                          (44.8, 22.0, "#2b3038"), (44.8, 28.0, "#30343a"), (-15.0, 82.0, "#f0f0f0"), (-41.0, -5.0, "#f0f0f0"), (-41.0, 11.0, "#c9ccd0"), (-41.0, 33.0, "#2b3038")):      # [卫星、V07 t71–73；西侧三辆位置为估]
            f60_car(D, *f60_xy(u, v), 69.5, c)
        for (U, W, c) in ((-14, -28, "#f0f0f0"), (12, -28, "#f0f0f0"), (22, -28, "#e6d5d0"), (36, -28, "#f0f0f0"), (-17, -38, "#2b3038"), (-10, -38, "#f0f0f0"), (-3, -38, "#30343a"), (6, -38, "#4a4038")):      # 西南停车场的车 [卫星]
            f60_car(D, *f60_xy(U-85, W-15), 69.5, c)
        for (u, v0, v1, st) in ((-47.8, -10.0, 90.0, 25.0), (-39.0, -62.0, 0.0, 30.0), (45.8, -60.0, 50.0, 27.0)):                    # 白色单臂路灯 [V03 t39.5、t50 右侧]，间距为估
            v = v0
            while v <= v1:
                x, y = f60_xy(u, v); g_ = ground_top(x, y); f60_box(D, x, y, g_, 0.5, 0.5, 8.0, 0, "#e9ebec"); f60_box(D, *f60_xy(u+1.0, v), g_+7.5, 2.5, 0.5, 0.5, -20.5, "#e9ebec"); v += st
        for U in range(-17, 38, 5): f60_tree(D, *f60_xy(U-85, -37.0), 5.0, 1.8, 7)       # 停车场北侧一排树 [卫星；V03 t39.5 前景]
        for W in range(-9, 21, 5): f60_tree(D, *f60_xy(38.0-85, W-15), 5.0, 1.8, 8)
        for q, (U, W) in enumerate(((-30, -12), (-22, -12), (-14, -12), (-6, -12), (2, -12), (10, -12), (18, -12), (15, 32), (24, 40), (27, 50), (30, 33), (20, 25), (5, 10), (12, 4), (30, 60), (-2, 2), (-14, -4))):
            f60_tree(D, *f60_xy(U-85, W-15), 6.0 if q < 7 else 4.5, 2.2 if q < 7 else 1.4, 9)                                       # 草坡上零星的树 [V03 t39.5 右下：几棵大香樟 + 带支架的小树]，位置大概
        for (u, v, h, r) in ((-52, 62, 9, 4), (-54, 72, 10, 4.5), (-51, 80, 9, 4), (-53, 90, 9, 4), (-52, 46, 8, 3.5), (-53, 34, 8, 3.5), (-20, 97, 8, 3.5), (-8, 98, 7, 3), (-32, 97, 8, 3.5), (50, 88, 6, 2.5), (53, 92, 6, 2.5)):
            f60_tree(D, *f60_xy(u, v), h, r, 10)                                        # 楼西北角和北停车场边的大树 [V03 t39.5 前景、卫星]
        for v in range(-24, 50, 6):
            if not (-28 < v < -14): f60_tree(D, *f60_xy(48.5, v), 3.0, 1.2, 11)          # 东侧车道旁绿带 [卫星]
        fine_mesh(D, s, "体育馆北广场与平台")
    if X0+60 < -500 < X0+NX-60 and Y0+80 < -60 < Y0+NY-60: g61_gym()
    g61_plaza()
