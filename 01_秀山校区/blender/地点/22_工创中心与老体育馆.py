# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。
工创中心 A/B/C 栋 + 老体育馆（风雨操场）。第三轮：对照素材订正。
依据：参考/地点依据/工创中心与老体育馆/（依据.md、参考帧）+ 参考/核对_第三轮/工创中心与老体育馆.md
第六轮：按 V08 t37/t38/t43/t44 的放大图重做工创 A 主楼、老体育馆西/北面、停车场和小绿地。立面细节把握普遍是"大概"；凡写"估"的数字 = 按注明的办法估的。"""
if PHASE == "early":
    B22_GYM = 1219030447; B22_A = 1219030448
    CUSTOM.add(B22_GYM)                                                        # 老体育馆：自己建（缓双坡 + 挑檐 + 檐下高侧带形窗）
    B22_GYMP = next(b for b in sd["buildings"] if b["id"] == B22_GYM)["poly"]
    # ---- 工创 A 栋：主楼约 3 层（西南向长立面在树冠以上能分出上下两排窗，下面一层被树挡住；檐口与老体育馆接近）[V08_t43 局部放大、V08_t41 局部放大]
    #      建筑表 4 层 17.2 m 是估算值 → 改 3 层约 13 m（大概）。东南的弧边附楼比主楼矮得多，约 2 层 7 m（估）[卫星图、V08_t43 局部放大] ----
    def b22_split():
        for k_, b_ in enumerate(sd["buildings"]):
            if b_["id"] != B22_A: continue
            main = dict(b_); main["poly"] = [(602, -50), (561, -87), (578, -107), (619, -69)]
            ann = dict(b_); ann["id"] = 9_022_001; ann["name"] = "工创中心A栋附楼"
            ann["poly"] = [p for p in b_["poly"] if not any(abs(p[0]-q[0]) < 1.5 and abs(p[1]-q[1]) < 1.5 for q in ((602, -50), (561, -87), (578, -107), (619, -69)))]
            sd["buildings"][k_] = main; sd["buildings"].append(ann); return
    b22_split()
    for r_ in sd["roads"]:                                                     # 工创 A、老体育馆前两条小路是浅色水泥，不是沥青 [V08 t38/t44]
        if r_.get("id") in (1219030454, 1219030455): r_["col"] = "#c9c3b8"; r_["w"] = 4
    # 主楼：白墙；平屋顶 + 女儿墙，屋面现在铺满深灰蓝色光伏板（V08_t43、V08_t41；较旧的 V01 和卫星图里是光秃灰屋面，按新貌）；
    # 朝东南的长立面约 12 个开间，每开间一条上下贯通的竖向长窗、窗间白色墙垛 [V08_t43 局部放大]（开间 55 m ÷ 12 ≈ 4.6 m）；其余三面无依据，沿用同一做法。左上角的蓝色字看不清，不做。
    CUSTOM.add(B22_A)                                                          # 第六轮：主楼改为自己建（见 fine 阶段）
    STYLE[9_022_001] = dict(h=7.0, fh=3.5, wall="#f0f0f0", facade="point", roofcol="#a89c90")   # 屋顶是褐灰色露台、白色女儿墙 [V08 t43/t44 放大]
    # 停车场四周、工创 A 前的树 [V08 t37/t38/t44]：位置按卫星图和画面相对关系估
    B22_TR = [(588.0, -131.0, 0), (594.0, -137.0, 0), (584.0, -113.0, 0), (590.0, -108.0, 0), (572.0, -114.5, 1), (565.0, -108.0, 0), (593.0, -160.0, 0), (597.0, -165.5, 0), (560.0, -146.0, 2), (565.0, -139.0, 2), (570.5, -136.5, 2)]
    # ---- 工创 B / C2 / C1：三栋东西向长条厂房，白墙 + 缓坡彩钢屋顶，檐口约 8–10 m [V01_t0 局部放大右上角、V03_t70 局部放大]；
    #      V01/V03 里是两栋鲜蓝色屋顶（C2、C1）+ 一栋白灰屋顶（最南的 B）（大概）；立面无依据 ----
    for q_ in (1219030449, 1219030450, 1219030451): CUSTOM.add(q_)              # 第六轮：工创 B、C1、C2 改为自己建 [V01 t0 放大]
    try: B22_RF = json.load(open(os.path.join(HERE, "..", "路线", "route_frames_v11.json"), encoding="utf-8"))["frames"][::4]
    except Exception: B22_RF = []
    # ---- A 栋西北到小球场之间、两块球场之间：成片高大乔木 [V08_t41 局部放大、V08_t43 局部放大；卫星图上 x 545–562 / y -70…-48 一带是连片深色树冠] ----
    # 小球场本身（x 562–600, y -47…-10）是硬地，不种树（核对清单第 5 条写的补树范围与小球场重叠，以卫星图为准只补球场南侧和西侧）
    def b22_trees():
        n0 = len(trees)
        for (x_, y_) in [(566 + 7.5*q, -56 - (3 if q % 2 else 0)) for q in range(5)] + [(552 + 6.5*q, -66 - (4 if q % 2 else 0)) for q in range(5)] + [(556, -30), (556, -42), (553, -18)]:
            if any((t[0]-x_)**2+(t[1]-y_)**2 < 20 for t in trees): continue
            if any((f[0]-x_)**2+(f[1]-y_)**2 < 36 and f[2] < 36 for f in B22_RF): continue
            trees.append([x_, y_, 0])
        def lot(x_, y_): return 552 <= x_ <= 604 and -172 <= y_ <= -108 and -0.5*(x_-552)-150 < y_ + 0.0 and (x_-585)**2+(y_+138)**2 < 34**2
        trees[:] = [t for t in trees if not lot(t[0], t[1])]                    # 停车场和小绿地上自动识别出来的树去掉，按素材重放
        for (x_, y_, k_) in B22_TR: trees.append([x_, y_, k_])
        print("[22] 补树", len(trees)-n0)
    b22_trees()
    B22_E1 = (0.935, 0.356); B22_E2 = (-0.346, 0.938); B22_O = (606.0, -162.0); B22_L = 67.4; B22_W = 40.5   # 老体育馆自身坐标：长轴 e1（西南西→东北东）、短轴 e2
    def b22_flat(s, nat, keep, polys):
        """楼脚整平：占地范围取现有地面的中位高度，四周按 1:3 接回原地形（不然坡地上低的一侧会露出几米高的墙脚）。"""
        out = []
        for poly in polys:
            px = [p[0] for p in poly]; py = [p[1] for p in poly]; n1, n2 = nat.shape
            i0 = max(0, int((min(px)-14-X0)/s)); i1 = min(n1, int((max(px)+14-X0)/s)); j0 = max(0, int((min(py)-14-Y0)/s)); j1 = min(n2, int((max(py)+14-Y0)/s))
            if i0 >= i1 or j0 >= j1: continue
            XX, YY = np.meshgrid(X0+(np.arange(i0, i1)+0.5)*s, Y0+(np.arange(j0, j1)+0.5)*s, indexing="ij"); ins = np.zeros(XX.shape, bool)
            for a in range(len(poly)):
                (x1, y1), (x2, y2) = poly[a], poly[(a+1) % len(poly)]
                if y1 == y2: continue
                ins ^= ((y1 > YY) != (y2 > YY)) & (XX < x1 + (YY-y1)*(x2-x1)/(y2-y1))
            if not ins.any(): continue
            w = nat[i0:i1, j0:j1]; lvl = float(np.round(np.median(w[ins]))); dist = np.where(ins, 0, 999); cur = ins.copy()
            for d_ in range(1, int(12/s)+1):
                nx_ = cur.copy(); nx_[1:, :] |= cur[:-1, :]; nx_[:-1, :] |= cur[1:, :]; nx_[:, 1:] |= cur[:, :-1]; nx_[:, :-1] |= cur[:, 1:]
                dist[nx_ & ~cur] = d_; cur = nx_
            val = np.round(np.clip(w, lvl - dist*s/3.0, lvl + dist*s/3.0)/s)*s; ok = (dist < 999) & ~keep[i0:i1, j0:j1]
            out.append((slice(i0, i1), slice(j0, j1), val, ok, lvl))
        return out
    B22_FLATP = [B22_GYMP, [(602, -50), (561, -87), (578, -107), (595, -91), (611, -109), (612, -113), (625, -107), (619, -69)]]

    # ---- 第六轮：工创 A 与老体育馆前的浅色水泥停车场、小绿地、小路 [V08 t37/t38/t41/t44；范围按卫星图描] ----
    B22_LOT = [(560.0, -154.0), (566.0, -147.0), (592.0, -138.5), (597.0, -146.0), (601.0, -158.0), (575.0, -166.0), (571.0, -163.0), (565.0, -166.0)]
    B22_PATH = [(553.0, -141.0), (556.0, -145.5), (595.0, -119.5), (592.0, -115.0)]      # 工创 A 南面、宣传栏北侧的东西向小路
    B22_GRN = [(561.0, -147.5), (565.0, -146.0), (590.0, -138.0), (594.0, -121.0), (558.5, -145.0)]
    B22_GRN2 = [(553.0, -139.0), (590.0, -115.5), (583.0, -109.0), (577.0, -110.0), (560.0, -93.0), (553.0, -118.0)]
    B22_GRN3 = [(546.0, -90.0), (560.0, -90.0), (577.0, -108.0), (584.0, -109.0), (556.0, -124.0), (552.0, -112.0)]
    B22_DIRT = [(549.0, -90.0), (551.5, -90.0), (556.0, -104.0), (561.5, -121.0), (558.5, -122.0), (553.5, -105.0)]      # 草地中间踩出来的土路 [V08 t44 放大]
    def b22_paint(s, C_, n1, n2):
        for poly, col in ((B22_GRN3, "#6f8f42"), (B22_GRN2, "#7f9a48"), (B22_DIRT, "#b59f80"), (B22_GRN, "#83a04a"), (B22_PATH, "#c9c3b8"), (B22_LOT, "#d3cdc3")):       # 草坪偏黄 [V08 t44]
            px = [p[0] for p in poly]; py = [p[1] for p in poly]
            for i in range(max(0, int((min(px)-X0)/s)), min(n1, int((max(px)-X0)/s)+1)):
                for j in range(max(0, int((min(py)-Y0)/s)), min(n2, int((max(py)-Y0)/s)+1)):
                    x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s; ins = False
                    for q in range(len(poly)):
                        (x1, y1), (x2, y2) = poly[q], poly[(q+1) % len(poly)]
                        if (y1 > y) != (y2 > y) and x < x1+(y-y1)*(x2-x1)/(y2-y1): ins = not ins
                    if ins: C_[i, j] = hexc(col)

if PHASE == "ground":
    b22_paint(1.0, COL, NX, NY)
    B22_LVL = []
    for b22_r in b22_flat(1.0, (G+1).astype(float), WATER | BANK, B22_FLATP):
        G[b22_r[0], b22_r[1]][b22_r[3]] = (b22_r[2][b22_r[3]]).astype(int)-1; B22_LVL.append(b22_r[4])

if PHASE == "ground05":
    b22_paint(0.5, COL05, NX*2, NY*2)
    for b22_r in b22_flat(0.5, Z2*0.5, up(WATER | BANK), B22_FLATP):
        Z2[b22_r[0], b22_r[1]][b22_r[3]] = np.round(b22_r[2][b22_r[3]]*2).astype(int)

if PHASE == "fine":
    def b22_fine():
        # ====================== 老体育馆（风雨操场）[参考帧 V08_t43 局部放大、V08_t43 东南高空、V01_t0 局部放大、V03_t32、V08_t38；卫星图] ======================
        # 一栋斜向的大长方体单层大空间（约 67×40 m，OSM 轮廓）；浅灰白色金属板缓双坡屋顶，屋脊沿长轴，四周挑檐（V03_t32 檐下有深阴影）；白墙。
        # 檐口高约 12 m（估：V08_t43 里与 A 栋檐口接近；建筑表 15.2 m 是估算值，偏高）；屋脊比檐口高约 2 m（估）；挑檐 1.5 m（估）。
        s = 0.5; D = {}; K = lambda z: int(round(z/0.5)); HE = 12.0; RISE = 2.0; OV = 1.5
        cells = set(raster_s(B22_GYMP, s))
        if not cells: return
        base = float(np.median([ground_top(X0+(i+0.5)*s, Y0+(j+0.5)*s) for (i, j) in cells])); kb = K(base)
        WALL = H3("#f0f0f2"); ROOF = H3("#dfdee4"); GL = H3("#1c2a3a", 1)
        def ab(i, j):
            x, y = X0+(i+0.5)*s-B22_O[0], Y0+(j+0.5)*s-B22_O[1]; return x*B22_E1[0]+y*B22_E1[1], x*B22_E2[0]+y*B22_E2[1]
        def wall(a, b, z):
            d = {"S": b, "N": B22_W-b, "W": a, "E": B22_L-a}; f = min(d, key=d.get); t = a if f in "SN" else b
            if z < 0.6: return H3("#c9c7c4")
            if HE-3.5 <= z < HE-1.5: return WALL if (t % 6.0) < 0.5 else GL     # 檐下一条通长高侧带形窗，白色竖梃分格（约 6 m 一格）：朝南偏东的长立面 [V08_t43] 和西端 [V03_t32] 看得到
            if f == "S" and 1.5 <= z < 6.0 and 1.5 <= (t % 6.0) < 5.0: return GL             # 南长立面下部一排同开间的大窗/门洞 [V08_t43 局部放大]
            if f == "W" and 0.6 <= z < 7.5 and 7.0 <= t < 13.5: return WALL if (t % 3.25) < 0.5 else GL     # 西端靠南：两层高的玻璃大门 [V08 t37 放大、V03_t32]
            if f == "W" and 1.0 <= z < 4.5 and 14.5 <= t < 32.0: return WALL if (t % 5.8) < 0.6 else GL      # 西端挑檐板下的一排长窗 [V08 t37 放大]
            if f == "N" and 2.0 <= z < 6.0 and t > 16.0 and 1.0 <= (t % 6.0) < 5.2: return GL                 # 北长立面：高侧窗下面也有一排大窗，靠西角改成两组小窗 [V08 t37 放大左侧]
            if f == "N" and 4.0 <= z < 6.5 and (4.0 <= t < 5.0 or 6.0 <= t < 7.0 or 9.5 <= t < 10.5 or 11.5 <= t < 12.5): return GL
            return WALL                                                                       # 东面：卫星图只看得出有竖向分格，沿用檐下高侧窗，下部留白墙
        for (i, j) in cells:
            a, b = ab(i, j)
            if any((i+dx, j+dy) not in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                zt = HE + RISE*(1-abs(min(max(b, 0), B22_W)-B22_W/2)/(B22_W/2))
                for k in range(-2, K(zt)): D[(i, j, kb+k)] = wall(a, b, (k+0.5)*s)
        ext = [B22_O[0]-OV*B22_E1[0]-OV*B22_E2[0], B22_O[1]-OV*B22_E1[1]-OV*B22_E2[1]]
        for i in range(int((580-X0)/s), int((682-X0)/s)):
            for j in range(int((-176-Y0)/s), int((-88-Y0)/s)):
                a, b = ab(i, j)
                if -OV <= a < B22_L+OV and -OV <= b < B22_W+OV:
                    kz = kb + K(HE + RISE*(1-abs(min(max(b, 0), B22_W)-B22_W/2)/(B22_W/2)))
                    D[(i, j, kz)] = ROOF if (a % 3.0) >= 0.5 else H3("#cfced6")                  # 金属板屋面，略示板肋
                    if not (0 <= a < B22_L and 0 <= b < B22_W): D[(i, j, kz-1)] = H3("#8d8c90")   # 挑檐底面在阴影里
        for i in range(int((575-X0)/s), int((612-X0)/s)):                                      # 西端门厅上方通长的白色挑板/栏板，约挑出 2.5 m、厚 2 m；两根落地方柱 [V08 t37 放大]
            for j in range(int((-170-Y0)/s), int((-115-Y0)/s)):
                a, b = ab(i, j)
                if -2.6 <= a < 0 and 6.0 <= b < 33.0 and (i, j) not in cells:
                    for k in range(K(5.6), K(7.6)):
                        if a < -2.0 or k == K(5.6) or b < 6.6 or b >= 32.4: D[(i, j, kb+k)] = WALL
                    if a < -2.0 and (6.0 <= b < 6.8 or 13.0 <= b < 13.8 or 32.2 <= b < 33.0):
                        for k in range(-2, K(5.6)): D[(i, j, kb+k)] = WALL
        for (i, j) in [(i, j) for (i, j) in cells if abs(ab(i, j)[1]-B22_W*0.62) < 0.3 or abs(ab(i, j)[1]-B22_W*0.12) < 0.3]:   # 屋面上两道顺长向的深色折缝 [V08 t43/t44 放大]
            b = ab(i, j)[1]; D[(i, j, kb + K(HE + RISE*(1-abs(min(max(b, 0), B22_W)-B22_W/2)/(B22_W/2))))] = H3("#8f8e93")
        fine_mesh(D, s, "老体育馆")
        # ====================== 工创 A 栋主楼 [V08 t43/t44 放大；V08 t37 左下；V01 t0；卫星图] ======================
        A_ = {}; AP = [(602, -50), (561, -87), (578, -107), (619, -69)]; ue = (0.742, 0.670); ve = (0.670, -0.742)      # ue 沿长轴向东北、ve 朝东南（朝老体育馆的一面）
        ac = lambda x, y: ((x-561)*ue[0]+(y+87)*ue[1], (x-561)*ve[0]+(y+87)*ve[1])
        cs_ = set(raster_s(AP, s))
        if cs_:
            La = max(ac(X0+(i+0.5)*s, Y0+(j+0.5)*s)[0] for i, j in cs_); Lc = max(ac(X0+(i+0.5)*s, Y0+(j+0.5)*s)[1] for i, j in cs_)
            gb = float(np.median([ground_top(X0+(i+0.5)*s, Y0+(j+0.5)*s) for (i, j) in cs_]))
            WA = H3("#f4f4f4"); GA = H3("#24364e", 1); SPN = H3("#7f93b5"); FRM = H3("#e4e9f2")
            def awall(x, y, z, nrm):
                a, c = ac(x, y); fa = nrm[0]*ue[0]+nrm[1]*ue[1]; fc = nrm[0]*ve[0]+nrm[1]*ve[1]
                t, L = (a, La) if abs(fc) >= abs(fa) else (c, Lc)
                if z < 0.6: return H3("#c9c7c4")
                if z > 11.4: return WA
                if L > 40:                                                      # 长立面：12 个开间的竖向长窗（上窗、蓝灰窗间板、下窗），两端实墙上有几道横百叶 [V08 t44 放大]；西北长面只在 V08 t37 斜看到同样的竖向分格，沿用
                    if t < 5.0 or t > L-5.0:
                        tt = min(t, L-t); return H3("#3d4a66") if 1.0 < tt < 4.0 and any(z0 <= z < z0+0.5 for z0 in (2.5, 3.5, 6.0, 7.0, 9.0, 10.0)) else WA
                    ph = (t-5.0) % ((L-10.0)/12.0)
                    if not 0.8 <= ph < 3.0: return WA
                else:                                                           # 两端短面：3 个开间 [V08 t44 放大左侧]
                    ph = (t-3.0) % 7.0
                    if t < 3.0 or t > L-2.0 or not 1.6 <= ph < 4.4: return WA
                zz = z % 4.0
                if 2.9 <= zz < 4.0: return SPN
                return FRM if 1.4 <= zz < 1.9 or abs(ph-1.9) < 0.2 else GA
            def aroof(x, y):                                                    # 屋面：西端约 5 m 一条裸露的褐灰屋面，其余满铺光伏；靠西北有一道长缝 [V08 t43/t44 放大]
                a, c = ac(x, y)
                if a < 5.5 or min(c, Lc-c, La-a) < 1.5: return H3("#a89c90")
                if a > La*0.5 and abs(c-8.0) < 0.5: return H3("#1d2126")
                return H3("#8d9ab4") if (c % 2.0) < 0.5 or (a % 6.0) < 0.5 else H3("#56627e")
            fine_building(A_, [AP], s, lambda x, y: 13.0, awall, aroof, base=gb, parapet=WA)
            for (a0, a1, c0, c1, h_) in ((-3.0, 0.0, 3.0, 9.0, 4.0),):          # 西南短面靠西角一个白色小门斗 [V08 t44 放大左缘]
                for i in range(int((550-X0)/s), int((575-X0)/s)):
                    for j in range(int((-105-Y0)/s), int((-80-Y0)/s)):
                        a, c = ac(X0+(i+0.5)*s, Y0+(j+0.5)*s)
                        if a0 <= a < a1 and c0 <= c < c1:
                            for k in range(-2, K(h_)):
                                if k == K(h_)-1 or min(a-a0, c-c0, c1-c) < 0.6: A_[(i, j, K(gb)+k)] = GA if (k > 0 and k < K(h_)-2 and 4.5 < c < 7.5) else WA
            for i in range(int((598-X0)/s), int((604-X0)/s)):                   # 附楼屋顶上的白色楼梯间 [V08 t43/t44]
                for j in range(int((-97-Y0)/s), int((-92-Y0)/s)):
                    for k in range(K(7.0), K(9.6)): A_[(i, j, K(gb)+k)] = WA
            fine_mesh(A_, s, "工创A栋")
            # 屋檐下西端的蓝色字"工程师学院"[V08 t43/t44 放大可辨 5 个字；字体近似]
            t0_ = next((o for o in bpy.data.objects if o.name.startswith("东南门_校名金字")), None)
            if t0_ is not None:
                o_ = t0_.copy(); o_.data = t0_.data.copy(); o_.name = "工创A_工程师学院"; o_.data.body = "工程师学院"
                m_ = bpy.data.materials.new("工创A_蓝字"); m_.use_nodes = True; m_.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.02, 0.06, 0.25, 1)
                o_.data.materials.clear(); o_.data.materials.append(m_); bpy.context.scene.collection.objects.link(o_); o_.hide_render = o_.hide_viewport = False
                o_.scale = (1, 1, 1); o_.rotation_euler = (math.pi/2, 0, math.atan2(ue[1], ue[0])); bpy.context.view_layer.update()
                sc_ = 7.5/max(o_.dimensions.x, 0.1); o_.scale = (sc_, sc_, sc_); bpy.context.view_layer.update()
                bb_ = [o_.matrix_world @ mathutils.Vector(c_) for c_ in o_.bound_box]; mid = [sum(v[q] for v in bb_)/8 for q in range(3)]
                tx_, ty_ = 561+ue[0]*5.6+ve[0]*(Lc+0.75), -87+ue[1]*5.6+ve[1]*(Lc+0.75)
                o_.location.x += tx_-mid[0]; o_.location.y += ty_-mid[1]; o_.location.z += gb+12.0-mid[2]
        # ====================== 停车场北侧：两段宣传栏、长条绿篱花坛 [V08 t38/t44 放大、V08_t41 局部放大；宣传栏位置 = 卫星图上的两段白线] ======================
        G_ = {}
        def seg(p, q, w, z0, z1, col, sk=None):
            L_ = math.hypot(q[0]-p[0], q[1]-p[1]); ux, uy = (q[0]-p[0])/L_, (q[1]-p[1])/L_
            for i in range(int((min(p[0], q[0])-3-X0)/s), int((max(p[0], q[0])+3-X0)/s)):
                for j in range(int((min(p[1], q[1])-3-Y0)/s), int((max(p[1], q[1])+3-Y0)/s)):
                    x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s; t = (x-p[0])*ux+(y-p[1])*uy; o = (y-p[1])*ux-(x-p[0])*uy
                    if 0 <= t < L_ and abs(o) < w/2 and 1 <= x-X0 < NX-1 and 1 <= y-Y0 < NY-1 and (sk is None or sk(t, o)):
                        kg = K(ground_top(x, y))
                        for k in range(K(z0), K(z1)): G_[(i, j, kg+k)] = col(t, k) if callable(col) else col
        for p, q in (((556.5, -142.0), (570.5, -133.0)), ((573.0, -131.0), (590.5, -119.5))):
            seg(p, q, 0.6, 0.5, 2.5, lambda t, k: H3("#8f979f") if (t % 3.0) < 0.5 else (H3("#2b4f8f") if (int(t/3) % 2) else H3("#c8ccd2"))); seg(p, q, 1.6, 2.5, 3.0, H3("#cfd2d6")); seg(p, q, 0.6, 0.0, 0.5, H3("#8f979f"), lambda t, o: (t % 3.0) < 0.5)
        seg((556.0, -131.0), (565.5, -125.0), 3.2, 0.0, 0.5, H3("#8a4a38")); seg((556.5, -130.7), (565.0, -125.3), 2.2, 0.5, 1.0, lambda t, k: H3("#2f5f26") if int(t*2) % 3 else H3("#3b7030"))
        fine_mesh(G_, s, "工创前宣传栏花坛")
        # ====================== 工创 B、C2、C1：两栋蓝顶白墙长车间 + 一栋褐色平顶楼 [V01 t0 右侧放大：南立面和西端；卫星图：平面]。北面、东端无画面依据：白墙 ======================
        for id_, hh, kind in ((1219030451, 8.0, "shed"), (1219030450, 8.0, "shed"), (1219030449, 9.0, "flat")):
            pb = next((b["poly"] for b in sd["buildings"] if b["id"] == id_), None)
            if not pb: continue
            x0_, x1_ = min(p[0] for p in pb), max(p[0] for p in pb); y0_, y1_ = min(p[1] for p in pb), max(p[1] for p in pb); ym = (y0_+y1_)/2; S_ = {}
            if not (x0_ > X0+5 and x1_ < X0+NX-5 and y0_ > Y0+5 and y1_ < Y0+NY-5): continue
            WS, GS = H3("#eef0f3"), H3("#2b3a4c", 1)
            def swall(x, y, z, n, x0_=x0_, x1_=x1_, y0_=y0_, hh=hh, kind=kind):
                if z < 0.5: return H3("#c4c4c4")
                if n[1] < 0 and abs(n[1]) >= abs(n[0]):
                    if kind == "shed": return GS if 4.6 <= z < 6.0 and 2.0 < (x-x0_) % 6.2 < 4.6 else WS      # 檐下一排扁窗
                    if x > x0_+12: return GS if (1.0 <= z < 3.0 or 5.0 <= z < 7.0) and (x % 3.6) < 2.0 else WS  # B 栋南面两层成排窗
                if n[0] < 0 and kind == "shed" and x < x0_+2 and 3.0 <= z < 5.0 and abs(y-ym) < 1.2: return GS
                return WS
            def sroof(x, y, kind=kind, y0_=y0_, y1_=y1_, ym=ym, x0_=x0_):
                if kind == "flat": return H3("#6e5a50") if x > x0_+12 else H3("#8c7466")
                return H3("#2a7fc8") if (x % 6.2) < 0.5 or abs(y-ym) < 0.4 else H3("#3f97dd")
            hf = (lambda x, y, ym=ym, y0_=y0_, y1_=y1_: 8.0+2.0*(1-min(1.0, abs(y-ym)/((y1_-y0_)/2)))) if kind == "shed" else (lambda x, y, x0_=x0_: 11.0 if x < x0_+12 else 9.0)
            fine_building(S_, [pb], s, hf, swall, sroof, parapet=None if kind == "shed" else WS)
            fine_mesh(S_, s, "工创%d" % id_)
    b22_fine()
