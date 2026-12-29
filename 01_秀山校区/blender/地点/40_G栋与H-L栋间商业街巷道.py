# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。
G1–G4、H1–H3、L1–L2 宿舍与其间的"商业街"巷道。第三轮订正：依据 = 参考/地点依据/G栋与H-L栋间商业街巷道/依据.md 与 参考帧/；
核对清单 = 参考/核对_第三轮/G栋与H-L栋间商业街巷道.md（下文"清单 n"指其条目号）。"估" = 素材量不出、按比例估的。
各楼矩形坐标抄自 OSM 轮廓（数据/scene.json），只是把 L 形拆成几个矩形。"""
_ID40 = dict(G1=376384812, G2=376384811, G3=376384810, G4=376384809, H1=376384818, H2=376384817, H3=376384816, L1=376384814, L2=376384813)
_AN40 = (1216689246, 1216689245, 1216689247)                                  # G 栋之间东端的 3 个附楼
# G 栋：m = 双坡顶主楼，b = 东端白色平顶块，sl = 主楼南沿伸进平顶块的那一小段（OSM 轮廓的台阶，按平顶做）
_G40 = {"G1": dict(m=(3.6, 67.4, 272.5, 287.0), b=(67.4, 89.7, 278.2, 294.8), sl=(67.4, 70.5, 272.0, 278.2)),
        "G2": dict(m=(13.8, 76.2, 312.5, 328.0), b=(76.2, 100.0, 318.5, 334.8), sl=(76.2, 83.6, 312.2, 318.5)),
        "G3": dict(m=(24.8, 81.3, 352.2, 367.2), b=(81.3, 110.7, 358.2, 374.2), sl=(81.3, 91.8, 352.0, 358.2)),
        "G4": dict(m=(29.5, 90.6, 390.6, 410.6), b=(90.6, 115.6, 401.2, 417.3), sl=(90.6, 96.7, 390.4, 401.2))}
_H40 = {"H1": (144.7, 211.4, 274.5, 292.2), "H2": (145.0, 211.8, 315.8, 333.5), "H3": (144.7, 211.4, 355.8, 373.5),
        "L1": (146.6, 213.4, 396.8, 414.5), "L2": (147.8, 214.6, 436.6, 454.3)}
_SHOP40 = (139.0, 144.5, 272.0, 355.0)                                        # 商铺条（卫星图量取；清单 2）

if PHASE == "early":
    P40 = {b["id"]: [tuple(q) for q in b["poly"]] for b in sd["buildings"] if b["id"] in set(_ID40.values()) | set(_AN40)}
    CUSTOM.update(P40.keys())                                                 # 这 9 栋宿舍 + 3 个附楼改由本模块在 fine 阶段建
    # ---- 清单 6：车行路。卫星图上路中线 x≈123.5、宽约 5 m（OSM 中线 x≈125、默认 7 m）----
    _new = []
    for r in sd["roads"]:
        L_ = r["line"]
        if r.get("name") == "凤翔路" and len(L_) == 3 and abs(L_[0][1]-260) < 3 and L_[-1][1] > 500:
            r["skip"] = True; _new.append({"id": 9_040_000 + len(_new), "kind": "residential", "name": "凤翔路", "line": [(123.5, 260.0), (123.5, 382.0), (123.0, L_[-1][1])], "w": 5, "col": "#bdb9b1"})
    sd["roads"].extend(_new)
    for r in sd["roads"]:                                                     # 第六轮：D 栋以南这一段凤翔路同样是浅灰水泥路（卫星图；V03 t88–90 里树隙露出的浅色路面）
        if r.get("id") == 1216689253 and not r.get("col"): r["w"] = 5; r["col"] = "#bdb9b1"
    # ---- 清单 1：行道树。位置按卫星图（参考帧/卫星_巷道南段、北段）量取，株距 6 m 为估；实拍 V03 t88/t90 树冠连成片 ----
    # 用通用大乔木（高 9–11.2 m、冠径约 6 m）：依据表"树顶到宿舍 3–4 层，约 10–13 m"，取下限，因为镜头离地 15.5 m 贴着树梢飞。
    def _pin40(poly, x, y):
        c = False
        for a in range(len(poly)):
            (x1, y1), (x2, y2) = poly[a], poly[(a+1) % len(poly)]
            if (y1 > y) != (y2 > y) and x < x1 + (y-y1)*(x2-x1)/(y2-y1): c = not c
        return c
    trees[:] = [t for t in trees if not (_SHOP40[0]-0.5 <= t[0] <= _SHOP40[1]+0.5 and _SHOP40[2]-0.5 <= t[1] <= _SHOP40[3]+0.5)]
    _near40 = [(t[0], t[1]) for t in trees if 85 < t[0] < 150 and 255 < t[1] < 465]
    def _row40(x, ya, yb, step, kind):
        y = ya
        while y <= yb:
            ok = all((x-a)**2 + (y-b)**2 > 20 for a, b in _near40)
            ok = ok and not any(_pin40(p, x+dx, y+dy) for p in P40.values() for dx, dy in ((0, 0), (3.4, 0), (-3.4, 0), (0, 3.4), (0, -3.4)))
            if ok: trees.append([x, y, kind]); _near40.append((x, y))
            y += step
    _row40(117.0, 266.0, 455.0, 6.0, 0)                                       # 西排：车行路西侧，全长（卫星图树冠带 x 114..120）
    _row40(129.5, 266.0, 455.0, 6.0, 0)                                       # 中排/东排：车行路与步行街之间的树带（卫星图 x 125..133.7），H3 以北为路东一排
    _row40(132.8, 269.0, 353.0, 6.0, 1)                                       # 南段树带宽约 8.7 m（卫星图 x 125..133.7），实拍里树冠盖满：靠步行街一侧再补一列中乔木，与中排错开半个株距（估）
    _row40(110.5, 272.0, 326.0, 6.0, 1)                                       # 南段第三排：小停车场东缘（卫星图 x 108..113）
    _row40(97.5, 272.0, 338.0, 6.0, 1)                                        # 小停车场西缘（卫星图 x 94.5..101）

    # 第六轮：H、L 列东端外、G 列东端外、L 列西端外的零散大树（卫星图树冠；V09 t12–16、V03 t88–90 放大里同位置也是树）
    for x, y, k in ((216.5, 266, 0), (220, 270, 1), (217, 326, 0), (218.5, 320, 0), (216.5, 351, 0), (218, 345.5, 1), (217, 386, 1), (217.5, 393, 0), (216.5, 428, 0), (217, 435, 0), (217, 456, 1), (105.5, 358, 0), (110.5, 354, 0), (105, 347.5, 0), (110.5, 345.5, 0), (106.5, 379, 1),
                    (134.5, 387, 1), (135, 393, 1), (135, 402, 1), (142.5, 366, 1), (142, 372, 1), (139, 268, 0), (137.5, 262.5, 1)):
        if all((x-t_[0])**2 + (y-t_[1])**2 > 12 for t_ in trees): trees.append([x, y, k])

if PHASE == "ground":
    # ---- 清单 6：东侧贴商铺的步行街（卫星图 x 133..139、y 262..355，浅灰）；路西小停车场（x 99..109、y 268..340） ----
    for i in range(int(133-X0), int(139-X0)):
        for j in range(int(262-Y0), int(355-Y0)):
            if inb(i, j): COL[i, j] = hexc("#cfccc4")                          # 估：依据表路面 #e4e1d9 为过曝读数，压暗
    for i in range(int(99-X0), int(109-X0)):
        for j in range(int(268-Y0), int(340-Y0)):
            if inb(i, j): COL[i, j] = hexc("#6f7174")                          # 沥青灰（卫星图上比周围铺地深）
if PHASE == "ground05":
    # 第六轮：H、L 各栋东端外的硬地（V09 t12、t16：门前一块灰色硬地停电动车）
    for x0_, x1_, y0_, y1_ in ((211.4, 224.0, 293.0, 313.5), (211.4, 224.0, 334.0, 356.0), (125.5, 146.0, 376.0, 382.0), (125.5, 146.0, 418.0, 424.0)):
        for i2 in range(int((x0_-X0)*2), int((x1_-X0)*2)):
            for j2 in range(int((y0_-Y0)*2), int((y1_-Y0)*2)):
                if inb2(i2, j2) and NEARf[i2, j2]: COL05[i2, j2] = hexc("#b4b0a8")
    # 车位线：卫星图上车停成南北一列、车头朝东西（x≈101.5..106.5）；车位宽 2.5 m 为标准值（估），第六轮按卫星图上能数到的位置摆了 9 辆车（见 fine 段）
    for j2 in range(int((270-Y0)*2), int((338.5-Y0)*2)):
        if (j2 - int((270-Y0)*2)) % 5: continue
        for i2 in range(int((101.5-X0)*2), int((106.5-X0)*2)):
            if inb2(i2, j2) and NEARf[i2, j2]: COL05[i2, j2] = hexc("#e6e6e2")

if PHASE == "fine":
    s = 0.5
    def d_box(D, x0, x1, y0, y1, h, face, roof=None, base=None, par=None, deep=""):
        """轴对齐矩形体块的外壳（0.5 m 格）。face(side, t, z, L) → 颜色 / None(镂空) / ("in", 颜色)(退进一格)；
        side ∈ S N W E，t 沿墙面(米，自西/自南起)，z 相对基座(米)，L 墙面长。roof: 颜色(平顶) 或 roof(x, y) → (抬高米数, 颜色)。
        par: 女儿墙颜色。deep: 这些朝向的墙做双层（有退进的凹阳台时防止看穿）。"""
        i0, i1 = int(round((x0-X0)/s)), int(round((x1-X0)/s)); j0, j1 = int(round((y0-Y0)/s)), int(round((y1-Y0)/s))
        if i1 <= i0 or j1 <= j0: return base
        if base is None: base = max(ground_top(x, y) for x in (x0, (x0+x1)/2, x1) for y in (y0, (y0+y1)/2, y1))
        kb = int(round(base/s)); nh = int(round(h/s)); INW = {"S": (0, 1), "N": (0, -1), "W": (1, 0), "E": (-1, 0)}
        for i in range(i0, i1):
            for j in range(j0, j1):
                x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s
                dz, rc = roof(x, y) if callable(roof) else (0.0, roof)
                kt = kb + nh + int(round(dz/s))
                if rc is not None: D[(i, j, kt-1)] = rc
                sd_ = "S" if j == j0 else "N" if j == j1-1 else "W" if i == i0 else "E" if i == i1-1 else None
                if sd_ is None: continue
                if par is not None and not dz: D[(i, j, kt)] = par; D[(i, j, kt+1)] = par
                kg = int(math.floor((ground_top(x, y)-1.0)/s)); di, dj = INW[sd_]
                t = (x-x0) if sd_ in "SN" else (y-y0); L = (x1-x0) if sd_ in "SN" else (y1-y0)
                for k in range(min(kg, kb), kt-1):
                    c = face(sd_, t, (k-kb+0.5)*s, L)
                    if c is None: continue
                    if c[0] == "in": D[(i+di, j+dj, k)] = c[1]
                    else:
                        D[(i, j, k)] = c
                        if sd_ in deep: D.setdefault((i+di, j+dj, k), c)
        return base
    WH40 = H3("#eef0f0"); GL40 = GLASSC; WRGB40 = hexc("#eef0f0"); H40 = 20.4          # 白色涂料墙（V03 t90 受光 #edeff0）；总高沿用建筑表 20.4 m（6 层）
    RF40 = H3("#6a625e"); RFD40 = H3("#433e3c"); EAVE40 = H3("#e4e4e2")                # 屋面深灰褐瓦（V03 t76、t88；原来取 #8e888a，成片机位下晒得发白，第六轮压深）；通长凹缝取深一档；白色挑檐
    def f_balc40(bay, panel):
        """南立面凹阳台格（V03 t80、局部_V03_t90_G1南立面数层）：白色框架柱 + 楼板带；栏板白色实心板居中、两侧浅蓝灰铁栏杆 #8eadc5；
        阳台里墙米黄（阴影实测 #968f6e，目视浅米黄，取 #d9cf9e 为估）、一门一窗、每间一台白色空调外机。层高按 0.5 m 格取 3.0 m × 6 层。"""
        nb_ = int(round(bay/s))
        def f(t, z):
            if z < 1.4: return H3("#c9cbcb") if z < 0.5 else WH40
            if z >= 19.4: return WH40
            zc = int((z-1.4)/s) % 6; ci = int(t/s) % nb_
            if ci == 0 or zc == 0: return WH40
            if zc in (1, 2): return H3("#8eadc5") if ci in (1, nb_-1) else H3(panel)
            if ci == 2 or (ci in (4, 5) and zc in (3, 4)): return ("in", GL40)
            if ci == nb_-1 and zc == 5: return ("in", H3("#f4f4f4"))
            return ("in", H3("#d9cf9e"))
        return f
    def r_gable40(y0, y1, cap=4.0):
        """东西向屋脊的缓坡双坡顶（V03 t76/t80/t90、卫星图）；坡度 1:2、起坡上限 4 m 为估（V03 t80 山尖约 1.3 层高）；南坡中上部一条通长水平凹缝。"""
        def r(x, y):
            d = min(y-y0, y1-y); dz = min(cap, 0.5*d)
            if d < 0.5: return dz, EAVE40
            return dz, (RFD40 if (y-y0) < (y1-y) and 2.75 <= 0.5*d < 3.25 else RF40)
        return r
    def f_tower40(sd_, t, z, L):
        """白色楼梯塔（V03 t90 放大、局部_V03_t90_G1至G4）：高出檐口到屋脊附近，朝南一条通高玻璃窗带，塔顶南面开方洞。"""
        if sd_ == "S" and 1.0 <= t < L-1.0:
            if H40+1.5 <= z < H40+3.0: return H3("#4a5058")
            if 1.4 <= z < H40-0.5: return WH40 if int((z-1.4)/s) % 6 == 0 else GL40
        return WH40
    def f_block40(sd_, t, z, L):
        """东端白色平顶块（V03 t76、局部_V03_t90_G1至G4）：大片白墙；南面靠西一竖列窗（6 层）、近顶一个小方风口；朝东面两三列小窗（大概）。北面无依据，沿用通用点窗。"""
        if z < 0.5: return H3("#c9cbcb")
        zc = int((z-1.4)/s) % 6 if 1.4 <= z < 19.4 else -1
        if sd_ == "S":
            if 1.5 <= t < 3.0 and zc in (2, 3, 4): return GL40
            if abs(t - L*0.62) < 0.5 and 17.4 <= z < 18.4: return H3("#4a5058")
            if 1.0 <= t < 4.5 and zc in (0, 1): return H3("#8eadc5") if zc == 1 else WH40   # 每层一个小挑台（V03 t78 放大、V09 t16）
        elif sd_ == "E" and L < 14.5:                                                 # H 列东端块的东面：靠南一组竖向窄窗，中北部一大片浅灰色凹面板 + 每层两扇小窗（V03 t76–78 放大）
            if t < 3.0: return GL40 if (0.5 <= t < 2.5 and int(t/s) % 2 and zc in (1, 2, 3, 4)) else WH40
            if 4.0 <= t < L-1.5 and 3.0 <= z < 18.5: return GL40 if (zc in (2, 3) and (abs(t-L*0.45) < 0.5 or abs(t-L*0.62) < 0.5)) else H3("#a3a6aa")
        elif sd_ == "E":
            if zc in (2, 3, 4) and any(abs(t - L*q) < 0.5 for q in (0.25, 0.5, 0.75)): return GL40
        elif sd_ == "N": return facade_color("point", t, z, H40, 3.0, WRGB40, {})
        return WH40
    DM = {}
    def dorm40(x0, x1, y0, y1, bay, panel, tower_x, gableW=True, gs="W"):
        """一栋宿舍的双坡顶主楼 + 楼梯塔；返回基座高度。"""
        base = max(ground_top(x, y) for x in (x0, (x0+x1)/2, x1) for y in (y0, y1)); fb = f_balc40(bay, panel); Ld = y1-y0
        def face(sd_, t, z, L):
            if z >= H40: return WH40                                                # 山墙升到屋脊
            if sd_ == "S": return WH40 if (t < 0.5 or t > L-0.5) else fb(t-0.5, z)
            if sd_ == "N":                                                          # 北立面（第六轮，卫星图斜视能看清排列）：每开间一扇宽窗，开间之间细白墙垛，窗间墙带较窄
                zc = int((z-1.4)/s) % 6 if 1.4 <= z < 19.4 else -1; tb = t % 3.5
                if z < 0.5: return H3("#c9cbcb")
                return GL40 if (zc in (2, 3, 4) and 0.5 <= tb < 3.0) else H3("#dfe2e3") if (zc == 1 and 0.5 <= tb < 3.0) else WH40
            if sd_ == gs and gableW and 1.4 <= z < 19.4:                            # 西山墙（V03 t80，H1 确定，其余同款为大概）：正中一竖列窗、窗下深灰窗间板（依据表 #3d4e69，V03 t80 目视比玻璃浅，取 #5a6577）；北侧边上一竖列带栅小窗
                zc = int((z-1.4)/s) % 6
                if abs(t - L/2) < 0.75: return WH40 if zc == 0 else (H3("#5a6577") if zc in (1, 2) else GL40)
                if L-2.5 <= t < L-2.0 and zc in (2, 3, 4): return H3("#5a6a78")
            return WH40
        def face2(sd_, t, z, L):
            c = face(sd_, t, z, L)
            if sd_ == gs and gableW and H40+1.5 <= z < H40+3.0 and (abs(t - (Ld/2-1.0)) < 0.25 or abs(t - (Ld/2+1.0)) < 0.25): return H3("#4a5058")   # 山尖下 2 个竖向小通风口
            return c
        d_box(DM, x0, x1, y0, y1, H40, face2, r_gable40(y0, y1), base=base, deep="S")
        d_box(DM, x0+tower_x, x0+tower_x+4.0, y0-1.0, y0+5.0, H40+4.0, f_tower40, WH40, base=base)   # 塔宽 4 m、凸出南立面 1 m、进深 6 m 为估
        return base
    # ---- H1–H3、L1–L2（清单 3、4）：主楼西端人字山墙朝巷道；东端 12 m 白色平顶块；南面楼梯塔在 x≈155..160（卫星图）----
    # 第六轮订正：L1、L2 与 H 列左右相反——白色平顶块在西端（卫星图 x 137.5–146）、楼梯塔靠东（x≈195–199）、东端是人字山墙 [卫星、V09 t16 左上]；
    # 平顶块比主楼南立面退进约 5 m、比北立面退进约 1 m（V03 t78：主楼东山墙南半截露在外面；卫星），屋面是深色防水层 + 白女儿墙（V03 t76–78）。
    for nm_, (x0, x1, y0, y1) in _H40.items():
        if nm_[0] == "L":
            b_ = dorm40(x0, x1, y0, y1, 3.5, "#e5eef6", 48.5, gs="E")
            d_box(DM, x0-8.5, x0, y0+1.0, y1-5.0, H40, f_block40, H3("#5c5956"), base=b_, par=WH40); continue
        b_ = dorm40(x0, x1-12.0, y0, y1, 3.5, "#e5eef6", 10.5)                       # 开间 3.5 m 为估（V03 t80 开间宽约 1.15 层高）
        d_box(DM, x1-12.0, x1, y0+5.0, y1-1.0, H40, f_block40, H3("#4a4a4d"), base=b_, par=WH40)
        if nm_ == "H2":                                                              # 拉线式通信铁塔立在 H 列某栋的平顶块上（V03 t76；哪一栋为大概，取 H2）；塔高 8 m 为估
            i_, j_ = int((x1-6.0-X0)/s), int(((y0+y1)/2-Y0)/s); k0_ = int(round((b_+H40)/s))
            for k in range(k0_, k0_+16):
                DM[(i_, j_, k)] = H3("#e8eaec")
                if k >= k0_+11 and k % 2 == 0:
                    for a, bq in ((1, 0), (-1, 0), (0, 1), (0, -1)): DM[(i_+a, j_+bq, k)] = H3("#f4f4f4")
    # ---- G1–G4（清单 3、4）：主楼自西数 3 开间后是楼梯塔，再 11 开间（局部_V03_t90_G1南立面数层）；东端（朝巷道）白色平顶块；西端无依据，按同款山墙（估）----
    for nm_, g_ in _G40.items():
        x0, x1, y0, y1 = g_["m"]
        b_ = dorm40(x0, x1, y0, y1, 4.0, "#d0d5db", 12.5, gableW=False)              # 开间 4 m：主楼 63.7 m ≈ 14 开间 + 塔 4 m
        d_box(DM, *g_["b"], H40, f_block40, H3("#565558"), base=b_, par=WH40)        # 平屋面深灰（依据表）
        d_box(DM, *g_["sl"], H40, f_block40, H3("#565558"), base=b_, par=WH40)
    # ---- 第六轮：H1–H2、H2–H3、L1–L2 楼间的 1 层附楼 + 门廊（卫星图：深灰平顶、浅色压边，端头一个白框门廊；V03 t78 右下看到白墙深色平顶的矮附楼）。高 4.5 m、开窗为估 ----
    def f_low40(sd_, t, z, L): return GL40 if (1.5 <= z < 3.0 and (t % 3.0) >= 1.5 and 1.0 < t < L-1.0) else WH40
    def f_porch40(sd_, t, z, L): return WH40 if (t < 1.0 or t > L-1.0 or z >= 3.5) else H3("#3f474f")
    for x0, x1, y0, y1, px0, px1, py0, py1 in ((194.0, 210.0, 292.2, 300.5, 204.5, 213.0, 300.5, 306.0), (194.0, 210.0, 333.5, 341.5, 204.5, 213.0, 341.5, 347.0), (147.5, 159.0, 414.5, 424.5, 139.5, 147.5, 420.5, 426.0)):
        b_ = max(ground_top((x0+x1)/2, y1), ground_top((x0+x1)/2, y0))
        d_box(DM, x0, x1, y0, y1, 4.5, f_low40, H3("#6a6864"), base=b_, par=WH40)
        d_box(DM, px0, px1, py0, py1, 5.0, f_porch40, H3("#6a6864"), base=b_, par=WH40)
    # ---- 第六轮：白顶长车棚（卫星图上逐个量的位置；V09 t12/t16 看到 H1 东侧那座，底下停满电动车）+ 小停车场的车 ----
    BK40 = [H3(c_) for c_ in ("#22262b", "#2b3036", "#4a4f57", "#c9ccd0", "#7c2f33", "#2f4a7a")]; r40_ = random.Random(40)
    for x0, x1, y0, y1 in ((213.0, 222.0, 311.0, 314.0), (103.0, 112.0, 369.0, 372.0), (87.0, 90.0, 275.5, 291.5), (220.0, 222.5, 402.0, 418.0), (220.0, 222.5, 422.0, 438.0), (132.0, 134.0, 428.0, 448.0)):
        if not (inb(int(x0-X0)-1, int(y0-Y0)-1) and inb(int(x1-X0)+1, int(y1-Y0)+1)): continue
        zg = max(ground_top(x0, y0), ground_top(x1, y1)); kg_ = int(zg/s)
        for i in range(int((x0-X0)/s), int((x1-X0)/s)):
            for j in range(int((y0-Y0)/s), int((y1-Y0)/s)):
                DM[(i, j, kg_+5)] = H3("#f3f4f3")
                lx, ly = i-int((x0-X0)/s), j-int((y0-Y0)/s)
                if (ly % 8 == 0 and lx == 0) if (y1-y0) > (x1-x0) else (lx % 8 == 0 and ly == 0):
                    for k in range(kg_-2, kg_+5): DM[(i, j, k)] = H3("#b9bcbf")
                elif ((ly if (y1-y0) > (x1-x0) else lx) % 2 == 0) and 0 < (lx if (y1-y0) > (x1-x0) else ly) < 4:
                    DM[(i, j, kg_)] = r40_.choice(BK40)
    for ya, yb in ((263, 292), (297, 309), (316, 380), (386, 398), (404, 450)):        # H/K 之间南北路两侧的成排电动车（V09 t12–16；卫星 x≈221、224）
        for xb in (220.8, 227.5):
            y = float(ya)
            while y < yb:
                if inb(int(xb-X0), int(y-Y0)) and inb(int(xb+2-X0), int(y+1-Y0)) and r40_.random() < 0.8:
                    i, j = int((xb-X0)/s), int((y-Y0)/s); k = int(Z2[i, j]); c_ = r40_.choice(BK40)
                    for a in range(3): DM.setdefault((i+a, j, k), BK40[a % 3])
                    DM.setdefault((i+1, j, k+1), c_)
                y += 1.0
    for yc_, c_ in ((277.0, "#e9ebec"), (279.6, "#3a3e44"), (282.2, "#c4c8cb"), (284.8, "#e9ebec"), (294.5, "#22262b"), (313.0, "#c4c8cb"), (316.0, "#e9ebec"), (319.0, "#24344a"), (322.0, "#e9ebec")):   # 小停车场（卫星图上能数到的车位，车头朝东西）
        if not (inb(int(100-X0), int(yc_-2-Y0)) and inb(int(108-X0), int(yc_+2-Y0))): continue
        i0, j0 = int((101.5-X0)/s), int((yc_-0.75-Y0)/s); k = int(Z2[i0, j0])
        for a in range(9):
            for bq in range(4):
                for c in (0, 1): DM[(i0+a, j0+bq, k+c)] = H3(c_)
                if 2 <= a < 7: DM[(i0+a, j0+bq, k+2)] = H3("#20262c", 1)
    fine_mesh(DM, s, "G-H-L宿舍")
    # ---- 清单 5：G 栋之间东端的 3 个附楼。2 层平顶（约 7 m），东南角四分之一圆弧（半径 6 m 为估），弧面带形窗；浅黄 #f0efbf 配浅绿色带 #99af89（V03 t90 放大）----
    AX = {}
    for id_ in _AN40:
        if id_ not in P40: continue
        xs_ = [q[0] for q in P40[id_]]; ys_ = [q[1] for q in P40[id_]]; ax0, ax1, ay0, ay1 = min(xs_), max(xs_), min(ys_), max(ys_); R_ = 6.0
        pl_ = [(ax0, ay0)] + [(ax1-R_+R_*math.sin(math.radians(a)), ay0+R_-R_*math.cos(math.radians(a))) for a in range(0, 91, 10)] + [(ax1, ay1), (ax0, ay1)]
        def ann_wall(x, y, z, nrm, ax1=ax1, ay0=ay0, R_=R_):
            arc = x > ax1-R_ and y < ay0+R_; sd_ = side_of(nrm)
            if z >= 6.0 or 3.0 <= z < 3.5: return H3("#99af89") if (arc or sd_ == "S") else H3("#f0efbf")
            if (arc or sd_ == "S") and (1.0 <= z < 2.5 or 4.0 <= z < 5.5):
                return H3("#f0efbf") if int((x+y)/s) % 4 == 0 else GL40
            return H3("#f0efbf")                                                    # 东面是整片浅黄墙（V03 t90）；西、北面无依据，做素墙
        fine_building(AX, [pl_], s, lambda x, y: 7.0, ann_wall, lambda x, y: H3("#8a857f"), parapet=H3("#f0efbf"))
        kb_ = int(round(max(ground_top(X0+(i+0.5)*s, Y0+(j+0.5)*s) for i, j in raster_s(pl_, s))/s))                 # 东侧北半段浅黄实墙升出屋面约 2 m（V03 t88–90 放大）
        for j in range(int((ay0+R_+2-Y0)/s), int((ay1-Y0)/s)):
            for k in range(kb_, kb_+18): AX[(int((ax1-0.5-X0)/s), j, k)] = H3("#f0efbf")
    fine_mesh(AX, s, "G栋附楼")
    # ---- 清单 2：贴 H1、H2 西山墙外的商铺条（x 139..144.5，y 272..355）。平顶、屋面深灰 #59545f；朝西一排门面 + 檐口通长招牌带 ----
    # 南端一间 2 层（约 7 m，估）是"中国移动"营业厅：南面和西面各一块蓝底招牌 #03308d，招牌下白墙小窗，西面底层上方一条红色招牌；其余段高度无依据，取 4.5 m（估）。
    # 门面分间（4 m，估）、招牌分段颜色只按 V03 t90 放大里"蓝、红、白为主"做色块，不写字；第六轮：门前成排的红、蓝、白遮阳棚按 V03 t88–90 放大补上（只能看出颜色和成排，尺寸、分段为估）。
    SH = {}; sx0, sx1, sy0, sy1 = _SHOP40; ymob = sy0 + 12.0; SIGN40 = ("#2f5fb0", "#e9e9e6", "#c8343a", "#2f5fb0", "#e9e9e6")
    def f_shop(sd_, t, z, L):
        if sd_ == "W":
            if z >= 3.5: return H3(SIGN40[int(t/4.0) % len(SIGN40)])
            if z < 0.5 or (t % 4.0) < 0.5: return H3("#dcdcd8")
            return H3("#2b3138", 1)
        return H3("#dcdcd8")
    def f_mob(sd_, t, z, L):
        if sd_ in "SW":
            if z >= 5.5: return H3("#03308d")
            if z >= 3.5: return GL40 if (3.9 <= z < 4.9 and int(t/s) % 4 == 2) else H3("#eef0f0")
            if sd_ == "W" and 2.8 <= z < 3.5: return H3("#c8343a")
            if z < 0.5 or (t % 4.0) < 0.5 or t > L-0.5: return H3("#eef0f0")
            return H3("#2b3138", 1)
        return H3("#eef0f0")
    sb_ = max(ground_top(sx0, y) for y in (sy0, (sy0+sy1)/2, sy1))
    d_box(SH, sx0, sx1, ymob, sy1, 4.5, f_shop, H3("#59545f"), base=sb_)
    d_box(SH, sx0, sx1, sy0, ymob, 7.0, f_mob, H3("#59545f"), base=sb_)
    ra_ = random.Random(41); y = sy0 + 3.0                                          # 遮阳棚：一段段 2.5–4 m 长、外伸 2.5 m、离地 2.5–3 m，颜色红/白/蓝（V03 t88、t90 放大）
    while y < sy1 - 4:
        l_ = ra_.choice((2.5, 3.0, 4.0)); c_ = H3(ra_.choice(("#c8343a", "#e9ecee", "#e9ecee", "#3f7fc4", "#7fb6dc", "#c8343a"))); zb = int(round((sb_+2.5)/s))
        if ra_.random() < 0.8:
            for i in range(int((sx0-2.5-X0)/s), int((sx0-X0)/s)):
                for j in range(int((y-Y0)/s), int((y+l_-Y0)/s)): SH[(i, j, zb+(1 if i >= int((sx0-1.0-X0)/s) else 0))] = c_
            for j in (int((y-Y0)/s), int((y+l_-Y0)/s)-1):
                for k in range(zb-6, zb): SH[(int((sx0-2.5-X0)/s), j, k)] = H3("#b9bcbf")
        y += l_ + ra_.choice((0.5, 1.0))
    for y in np.arange(sy0+1, sy1-1, 0.5):                                             # 屋顶东侧通长的双道管线/栏杆（V03 t88 放大）
        SH[(int((sx1-0.5-X0)/s), int((y-Y0)/s), int(round((sb_+(7.0 if y < ymob else 4.5))/s))+1)] = H3("#d5d9dc")
    # 屋顶银白色通信杆 + 杆顶不锈钢圆球（V03 t78/t80/t82）；杆高 6 m 为估
    i_, j_ = int((sx0+2.5-X0)/s), int((sy0+3.0-Y0)/s); k0_ = int(round((sb_+7.0)/s))
    for k in range(k0_, k0_+13): SH[(i_, j_, k)] = H3("#cfd5da")
    for a in (-1, 0, 1):
        for bq in (-1, 0, 1):
            for c in (-1, 0, 1):
                if abs(a)+abs(bq)+abs(c) < 3: SH[(i_+a, j_+bq, k0_+9+c)] = H3("#dfe5ea", 1)       # 圆球按 0.5 m 格只能做成约 1.5 m 的削角方块（实物更小）
    # ---- 清单 8：树带里的灰色双臂路灯（V03 t90 放大），只做视频里看得到的 H1–H3 段；间距 22 m、杆高 8 m 为估 ----
    for ly in (280.0, 302.0, 324.0, 346.0):
        i_, j_ = int((127.0-X0)/s), int((ly-Y0)/s); k0_ = int(round(ground_top(127.0, ly)/s))
        for k in range(k0_, k0_+16): SH[(i_, j_, k)] = H3("#9a9ea2")
        for a in (-2, -1, 1, 2): SH[(i_+a, j_, k0_+15)] = H3("#c9cdd0")
    fine_mesh(SH, s, "商业街商铺条")
    # ---- 自检：本模块新加的东西（树、路灯、商铺条、通信杆）与镜头路线的最小距离 ----
    try:
        _rf = np.array([f_[:3] for f_ in RF[1650:2300]], np.float32)
        def _mind40(P_):
            best = (1e9, -1)
            for a0 in range(0, len(P_), 4000):
                d_ = np.sqrt(((P_[a0:a0+4000, None, :] - _rf[None, :, :])**2).sum(-1)); m_ = float(d_.min())
                if m_ < best[0]: best = (m_, 1650 + int(np.unravel_index(d_.argmin(), d_.shape)[1]))
            return best
        _tr = np.array([((i+0.5)*s+X0, (j+0.5)*s+Y0, (k+0.5)*s) for (i, j, k) in TR if 105 < i*s+X0 < 140 and 262 < j*s+Y0 < 460], np.float32)
        _sh = np.array([((i+0.5)*s+X0, (j+0.5)*s+Y0, (k+0.5)*s) for (i, j, k) in SH], np.float32)
        _dm = np.array([((i+0.5)*s+X0, (j+0.5)*s+Y0, (k+0.5)*s) for (i, j, k) in list(DM)[::7]], np.float32)
        for nm_, P_ in (("巷道行道树", _tr), ("商铺条/路灯/通信杆", _sh), ("宿舍楼", _dm)):
            if len(P_): print("[D组40] 与路线最小距离 %s: %.1f m（帧 %d）" % ((nm_,) + _mind40(P_)))
        print("[D组40] 地面高度 巷道中段 %.1f  八食堂 %.1f" % (ground_top(125, 345), ground_top(70, 190)))
    except Exception as e_: print("[D组40] 自检失败", e_)
