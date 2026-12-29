# -*- coding: utf-8 -*-
"""地点模块（第六轮新增，A 组）：图书馆北面、东面、西面的场地。依赖 52_图书馆.py 里的 E_* 小工具与 LIB_Z、lib_tt（文件名排序保证它先执行）。
依据：V08 t6、t10、t16、t22、t23、t24 与卫星图。位置换算：t22、t23 接近正俯视，先按屋顶拉正，再用北台阶宽度、慧中路位置把地面比例校准
（地面坐标 x = 104.5 + (xr-99.3)*1.24，y = 2.5 + (yr+2.4)*1.22，xr/yr 是拉正图上的读数），误差约 ±2 m。"""
if PHASE == "early":
    def b53_xy(xr, yr): return 104.5+(xr-99.3)*1.24, 2.5+(yr+2.4)*1.22
    def b53_zone(x, y): return (36 < x < 199 and -19.0 < y < 38.5) or (168 < x < 199 and -116 < y <= -17) or (24 < x < 41.5 and -96 < y <= -17)
    trees[:] = [t for t in trees if not b53_zone(t[0], t[1])]
    for r_ in sd["roads"]:
        if r_["line"] and all(100 < p_[0] < 107 and -1 < p_[1] < 45 for p_ in r_["line"]): r_["skip"] = True      # 图书馆北广场那条"路"实际是 22 m 宽的柏油场地，下面自己画 [V08 t23]
        if r_.get("name") == "慧中路": r_["col"] = "#bcb7ae"; r_["w"] = 9                                          # 慧中路是浅灰水泥路，宽约 9 m [V08 t23、t24、卫星图]
    B53_TREES = []
    def b53_plan():
        """树位：(x, y, 种类, 高, 冠半径)。"""
        for (xr, yr) in ((112.5, 0.5), (117, 4), (122, 3), (128, 4), (111.8, -7), (116.5, -7), (126, -1.5), (133, 2), (137.5, 3), (142, -1), (147, -1), (152, 2), (149, -6.5), (157, 1), (162, 1), (156, -6), (163, -6), (167.5, -3)):
            B53_TREES.append(b53_xy(xr, yr)+("camphor", 10.0, 4.4))                                                  # 北墙前（广场以东）两排大香樟 [V08 t10、t23]
        for q in range(11): B53_TREES.append(b53_xy(121.5+q*4.4, 14.2-(q % 2)*2.2)+("shrubtree", 7.0, 2.9))             # 内部小路北侧一长条密树 [V08 t23]
        for (xr, yr, r) in ((119, 20, 3.6), (123, 21, 2.6), (127.5, 20, 2.4), (131, 20.5, 2.0), (137, 20.5, 4.0), (146, 21, 1.8), (153, 21, 2.0), (158.5, 19, 2.6), (163.5, 20, 2.6), (81.5, 20, 3.4), (80, 14.5, 3.4), (84.5, 13, 2.6), (77, 9.5, 2.8),
                            (79, 4.5, 3.8), (84.5, 3.5, 3.2), (74.5, 2, 3.6), (71, -2.5, 3.4), (77.5, -4.5, 3.6), (84, -3.5, 3.2)): B53_TREES.append(b53_xy(xr, yr)+("camphor", 4.5+r*1.3, r))
        for (x, y) in ((52, 21), (60, 27), (66, 20), (74, 29), (50, 28), (37, 6), (31, 13), (45, 25), (38, 30), (43, 19), (35, 21), (47, 13), (40, 12), (57, 14), (44, 4), (50, 5), (37, -5), (44, -9), (52, -11), (64, -9)):
            B53_TREES.append((x, y, "camphor", 8.5, 3.4))                                                           # 图书馆西北角到慧中路之间的树林 [V08 t10 右下、t6，棵位按反投影读，估]
        for k, y in enumerate(range(-108, -8, 8)):
            B53_TREES.append((174.5, y, "camphor", 8.5+(k % 3)*0.6, 3.3)); B53_TREES.append((180.5, y+4, "camphor", 8.0+(k % 2)*0.8, 3.1))   # 东墙外两排 + 东侧南北小路以东两排 [V08 t6 左下、t10 左侧、卫星图]
        for k, y in enumerate(range(-112, 34, 7)): B53_TREES.append((191.0, y, "camphor", 8.0+(k % 3)*0.6, 3.2)); B53_TREES.append((197.0, y+3.5, "camphor", 9.0, 3.4))
        for (x, y) in ((36, -40), (33, -31), (37.5, -24), (30.5, -23), (27.5, -36), (28, -12), (33.5, -12), (36, -47.5)): B53_TREES.append((x, y, "camphor", 8.0, 3.2))   # 西墙外、停车场以北的香樟 [V08 t16 放大、卫星图]
        for x in range(134, 226, 6): B53_TREES.append((x+0.0, 52.8, "camphor", 6.5, 2.5))                              # 慧中路北侧一排整齐的行道树 [V08 t24]
        for x in range(26, 92, 6): B53_TREES.append((x+0.0, 36.2, "camphor", 6.5, 2.3))                                # 慧中路南侧停车带里车位之间的行道树 [卫星图、V08 t10 右下]
        for x in range(26, 116, 7): B53_TREES.append((x+0.0, 50.5, "camphor", 7.0, 2.6))                               # 路北一排 [V08 t10、t23 左上]
        out = []
        for t in B53_TREES:
            if any(math.hypot(t[0]-o[0], t[1]-o[1]) < 4.2 for o in out) or any(math.hypot(t[0]-o[0], t[1]-o[1]) < 4.0 for o in trees): continue
            if any(E_poly_in(t[0], t[1], b["poly"]) for b in sd["buildings"] if b.get("poly")): continue
            out.append(t)
        B53_TREES[:] = out
    b53_plan()
if PHASE in ("ground", "ground05"):
    def b53_ground():
        LZ = LIB_Z; hx = hexc
        C_ASPH, C_CONC, C_YEL, C_SOIL, C_GR1, C_GR2, C_KERB, C_BIKE, C_WHT, C_PATH, C_LOT = hx("#7f858c"), hx("#aaa69e"), hx("#d9b338"), hx("#93844f"), hx("#5f9238"), hx("#739a3e"), hx("#cfcac2"), hx("#b39a90"), hx("#ecebe6"), hx("#c3b59f"), hx("#8b8884")
        crts = [[(67.26, -45.25), (66.89, -53.29), (97.01, -63.99), (97.2, -45.76)], [(118.84, -46.12), (110.91, -68.07), (139.13, -76.94), (150.37, -46.65)]]
        def base(x, y):
            i, j = min(max(int(math.floor(x-X0)), 0), NX-1), min(max(int(math.floor(y-Y0)), 0), NY-1)
            dst = math.hypot(max(41.0-x, 0, x-168.0), max(0, y+17.5)); dst -= 17.0*max(0.0, min(1.0, 1.0-(abs(x-105.0)-16.0)/14.0)) if y > -19 else 0; e = float(E[i, j])+0.5
            return math.floor(min(e, LZ+max(0.0, dst-6.0)*0.12)*2)/2                                               # 楼脚一圈与广场同高，往外缓缓接到原地形（SRTM 在东侧高出楼脚 4 m，实拍里楼脚完整露出 [V08 t6]）
        inner_w = [(97, 15.0), (80, 14.5), (68, 6.0), (52, -4.5)]; inner_e = [(117, 14.6), (150, 14.2), (186, 11.8)]
        def grass(x, y): v = math.sin(x*0.31+1.3*math.sin(y*0.17))+math.sin(y*0.37+1.1*math.sin(x*0.21)); return C_SOIL if v > 1.05 else C_GR2 if v > 0.1 else C_GR1     # 林下是黄绿草地夹裸土 [V08 t10、t23、t24]
        def gfn(x, y):
            if -80 < y < -44 and any(E_poly_in(x, y, c) for c in crts): return (hx("#6f7174"), LZ-1)                  # 天井里：把自然地形压到地坪以下（地坪在 52 模块用细格铺）
            if 121 < x < 232 and 36.5 <= y < 38.5 or 121 < x < 232 and 47.5 <= y < 50: return (C_BIKE, None)              # 慧中路两侧浅红褐色铺装带 [V08 t24]
            if 95 < x < 137 and 38.5 <= y <= 50:                                                                   # 路口三道斑马线 [V08 t23、t24]
                if (99.5 <= x < 103 or 119 <= x < 122.5) and 39 <= y < 47 and int(y*2) % 3 != 2: return (C_WHT if int(y) % 2 else None, None) if int(y) % 2 else None
                if 124 <= x < 136 and 47.5 <= y < 50 and int(x) % 2: return (C_WHT, None)
            if 41 <= x <= 168.2 and y <= -17-(x-41.59)*0.01306:                                                       # 馆身占地：东半边自然地形比楼脚高，会从立面凹槽里冒出来，压平到楼脚
                return (hx("#6f7174"), LZ) if lib_tt(x, y)[1] < -0.2 and float(E[min(max(int(x-X0), 0), NX-1), min(max(int(y-Y0), 0), NY-1)]) > LZ-0.6 else None
            if not b53_zone(x, y): return None
            if y <= -17 and x < 41.5:                                                                              # ---- 西面 [卫星图、V08 t16 放大]
                if 27 <= x and -72 <= y <= -50: return (C_LOT, LZ-1)                                                  # 楼西侧小停车场（灰褐色地砖），与石拱桥引道相接
                if 27 <= x < 31 and y < -72: return (C_LOT, LZ-1)
                if x < 27 and -64 <= y <= -60: return (C_LOT, LZ-1)
                return (grass(x, y), None)
            z = base(x, y)
            if 184 <= x < 187.5: return (C_CONC, z)                                                                # 东侧南北向小路，宽约 3.5 m [卫星图 x≈182–185]
            if x > 168 and (-65 < y < -58 or -101 < y < -93) and x < 184: return (C_LOT, z)                            # 东墙两处通向小路的铺装 [卫星图]
            if y > -19:
                xl, xr = 94.0 if y < 12 else 96.5, 118.0 if y > 8 else 116.8
                if y > 34: xl -= (y-34)*0.7; xr += (y-34)*0.7
                if 2.4 <= y and xl <= x <= xr:                                                                     # 北广场：灰色柏油，宽约 22 m，台阶脚一直到慧中路 [V08 t6、t10、t22、t23]
                    if y > 18 and y < 34 and (xl+1 <= x < xl+1.5 or xr-1.5 <= x < xr-1): return (C_YEL, z)
                    return (C_ASPH, z)
                if 2.4 <= y and (xl-0.5 <= x < xl or xr < x <= xr+0.5): return (C_KERB, z)
                if 117.3 < x < 123.5 and 3.0 <= y < 8.0: return (C_KERB if y >= 7.5 or x < 117.8 else C_BIKE, z)         # 台阶脚东侧一小块红砖停车地，浅色路缘 [V08 t10 放大反投影]
                for pl, w in ((inner_e, 2.6), (inner_w, 2.2)):
                    dd = E_pdist(x, y, pl)[0]
                    if dd <= w: return (C_CONC, z)                                                                 # 广场两侧的内部小路/停车位 [V08 t10、t23]
                if 143.0 <= x < 146.5 and y < 13: return (C_CONC, z)                                                 # 通到北墙一层的小路 [V08 t23、t10 左下]
                if 24 < x < 92 and 32.5 <= y: return (hx("#a5a29b"), z)                                              # 慧中路南侧的停车带 [卫星图]
            return (grass(x, y), z)
        n_ = E_apply(gfn, 20, -118, 234, 52); print(f"[A6·图书馆四周] 地面 {PHASE}: {n_} 格")
    b53_ground()
if PHASE == "fine":
    def b53_build():
        s = 0.5; TR = {}; H3_ = H3
        pals = (E_TREEPAL["camphor"], ("#5f8f2b", "#74a235", "#88b53f"), ("#4b8230", "#5b9437", "#6ca63e"), ("#6f9a2e", "#86ae3a", "#9bc04a"))       # 春天香樟新叶偏黄绿，深浅夹杂 [V08 t6、t10]
        for n_, (x, y, kind, h, r) in enumerate(B53_TREES): E_TREEPAL["camphor"] = pals[(int(x*3.1)+int(y*5.3)) % 4]; E_tree(TR, s, x, y, "camphor", h+(n_ % 3)*0.4-0.4, r, n_, "图书馆四周树木")
        E_TREEPAL["camphor"] = pals[0]
        # 绿篱：慧中路南侧一条，高约 1 m [V08 t23、t24]；石拱桥东头到台地之间沿挡墙一条 [V08 t16 放大]
        def hedge(x0, x1, y0, y1, h, col=("#6f9f32", "#5f8f2c")):
            for i in range(int((x0-X0)/s), int((x1-X0)/s)):
                for j in range(int((y0-Y0)/s), int((y1-Y0)/s)):
                    x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s
                    if not E_inbox(x, y, 2): continue
                    kg = int(round(E_gz(x, y)/s))
                    for k in range(int(h/s)): TR[(i, j, kg+k)] = H3_(col[(i*7+j*3+k) % 2])
        hedge(123, 196, 35.0, 36.5, 1.0); hedge(25.5, 26.5, -88, -66, 1.0, ("#3f7a30", "#35692a")); hedge(24, 38, -49.5, -48.5, 1.0, ("#3f7a30", "#35692a"))
        # 修剪成球的红叶/绿色灌木 [V08 t6 右下、t16、t23、t24]
        for n_, (x, y, kd) in enumerate([b53_xy(114.8, 23.5)+("red",), b53_xy(118, 24)+("red",), b53_xy(113.6, 20.5)+("red",), b53_xy(113.4, 18)+("red",), b53_xy(113.8, 9.2)+("ball",), b53_xy(115.5, 21.5)+("red",), b53_xy(126, -8)+("red",), b53_xy(136, -7)+("ball",), b53_xy(140, -5)+("red",),
                                        b53_xy(86.5, 22)+("ball",), b53_xy(87.5, 20)+("red",), b53_xy(86.5, 10)+("red",), b53_xy(85, 24)+("ball",), (25.5, -90, "red"), (25.5, -83, "red"), (25.5, -76, "red"), (25.5, -69, "red"), (22, -57, "red"), (24, -53, "ball"), (21, -68, "ball"), (19, -45, "red"), (18, -33, "red")]):
            if kd == "ball": E_tree(TR, s, x, y, "ball", 1.8, 1.4, n_, "修剪灌木"); continue
            if not E_inbox(x, y, 3): continue
            i0, j0, kg = int((x-X0)/s), int((y-Y0)/s), int(round(E_gz(x, y)/s))
            for a in range(-2, 3):
                for b in range(-2, 3):
                    for k in range(3):
                        if a*a+b*b+k*k*1.4 <= 6: TR[(i0+a, j0+b, kg+k)] = H3_(("#7a3a30", "#8a4436", "#6c332c")[(a*3+b*5+k) % 3])
        fine_mesh(TR, s, "图书馆四周树木")
        CA = {}; sc = 0.2
        def car(x, y, along_y, col):
            if not E_inbox(x, y, 4): return
            kg = int(round(E_gz(x, y)/sc)); i0, j0 = int((x-X0)/sc), int((y-Y0)/sc)
            for a in range(-11, 11):
                for b in range(-4, 5):
                    i, j = (i0+b, j0+a) if along_y else (i0+a, j0+b)
                    for k in range(1, 7):
                        cab = k >= 4
                        if cab and not (-6 <= a <= 5 and abs(b) <= 3): continue
                        wh = k == 1 and abs(a) in (6, 7) and abs(b) == 4
                        CA[(i, j, kg+k-1)] = H3_("#1b1c1f") if wh or k == 1 else H3_("#20262e", 1) if cab and k < 6 else H3_(col)
        W, B, K, S = "#eef0f2", "#2f5fa8", "#23262b", "#b9bec4"
        for (x, y, ay, c) in ((100.3, 24, True, B), (128.0, 16.0, True, W), (133.0, 16.4, True, S), (151, 15.8, True, "#2f7a63"), (163.5, 13.6, True, B), (85.5, 14.8, True, B), (62, -3.5, False, W), (66.5, 1.5, False, K),      # [V08 t10、t23]
                              (33.0, -53.0, True, W), (35.8, -53.0, True, "#a9c3d6"), (38.6, -53.0, True, W), (38.0, -62.0, False, W), (31.0, -69.0, False, K),                                                            # 西侧停车场 [V08 t16 放大]
                              (152, 41.0, False, "#2a3f66"), (171, 40.5, False, W)): car(x, y, ay, c)                                                                                                                                      # 慧中路上 [V08 t6]
        for q, x in enumerate(range(29, 90, 3)):                                                                    # 慧中路南侧一排垂直停放的车 [卫星图、V08 t10 右下]
            if (q*7) % 5 != 2 and (x-26) % 6 > 1: car(x, 35.6, True, (W, S, K, W, B)[q % 5])
        for q in range(17):                                                                                         # 广场东缘一排停放的电动车 [V08 t23、t24]
            x, y = 118.0, 19.0+q*0.9
            if E_inbox(x, y, 4):
                i0, j0, kg = int((x-X0)/sc), int((y-Y0)/sc), int(round(E_gz(x, y)/sc))
                for a in range(-4, 4):
                    for k in range(5 if a > 1 else 3): CA[(i0+a, j0, kg+k)] = CA[(i0+a, j0+1, kg+k)] = H3_(("#2b2d33", "#b03a34", "#3c6fae", "#d8d9db")[q % 4])
        if E_inbox(119, 5, 4):                                                                                      # 红砖地上的浅蓝立牌和三四辆电动车 [V08 t10 放大]
            kg = int(round(E_gz(119, 4)/sc))
            for q in range(12):
                for k in range(11): CA[(int((118.2-X0)/sc)+q, int((3.6-Y0)/sc), kg+k)] = H3_("#a9c8ea")
            for n_, x in enumerate((118.6, 119.6, 120.8, 122.0)):
                i0, j0 = int((x-X0)/sc), int((6.0-Y0)/sc)
                for a in range(-4, 4):
                    for k in range(5 if a > 1 else 3): CA[(i0, j0+a, kg+k)] = CA[(i0+1, j0+a, kg+k)] = H3_(("#2b2d33", "#b03a34", "#3c6fae", "#33363c")[n_])
        for (x, y) in ((119.2, -0.4), (92.8, 2.5)):                                                                   # 台阶两侧各一根高杆灯：杆高约 14 m（估），顶上四个白色灯头 [V08 t10、t23]
            if E_inbox(x, y, 4):
                i0, j0, kg = int((x-X0)/sc), int((y-Y0)/sc), int(round(E_gz(x, y)/sc))
                for k in range(70): CA[(i0, j0, kg+k)] = H3_("#c9ced4")
                for a in range(-6, 7):
                    for (p, q) in ((a, 0), (0, a)): CA[(i0+p, j0+q, kg+70)] = H3_("#f4f5f6") if abs(a) >= 4 else H3_("#c9ced4")
        fine_mesh(CA, sc, "图书馆四周车辆灯杆")
        E_report("图书馆四周"); del E_SKIP[:]; del E_NEARLOG[:]
    b53_build()
    def b53_sink():
        """场景里原有的写实地面"地面_卫星影像"藏在方块地面下约 3 m；馆东侧楼脚压低了约 4 m，它会透出来 → 把这一小片的顶点再压低 6 m。"""
        o_ = bpy.data.objects.get("地面_卫星影像")
        if not o_: return
        mw = o_.matrix_world; n_ = 0
        for v in o_.data.vertices:
            p = mw @ v.co
            if 30 < p.x < 215 and -130 < p.y < 50: v.co.z -= 6.0; n_ += 1
        o_.data.update(); print("[A6·图书馆四周] 写实地面压低", n_, "个顶点")
    b53_sink()
