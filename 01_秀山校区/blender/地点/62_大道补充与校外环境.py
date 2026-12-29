# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。第六轮（xs6 E 组）新建。须排在 56、60、61 之后加载。
成片 128–152 秒镜头里体育馆四周看得到、原来没做的东西：马向路（分隔绿篱、护栏、停车带、红砖人行道）、西侧南北路与跨河桥、慈湖河两座桥、
河西厂房、马向路南的红瓦住宅小区、南面山坡的密林、霍里山大道的车道线。
依据：[卫星] sat_z19（楼顶位置已按影像倾斜改正：每高 1 m 约偏南 0.6 m、偏东 0.3 m）；[V07 t182] 自东南东俯瞰全区；[V03 t39.5] 体育馆背后的小区和山。
校外房子只做轮廓、层数、墙色、瓦色；门窗为规则化图案（点窗），不代表真实开窗。"""
if PHASE == "early":
    Q62 = {"C": [(-130.0, -124.5), (-90.0, -125.0), (50.0, -128.0), (215.0, -130.5), (330.0, -131.2)]}            # 马向路中央护栏的走向（体育馆局部坐标 u,v）[卫星 rot 20.5°]
    def q62_c(u): return np.interp(u, [p[0] for p in Q62["C"]], [p[1] for p in Q62["C"]])
    # 通用流程把马向路画成 26 m 宽的一整块灰板 → 本段（x -665…-205）不用它，自己画；两头接回原路
    for r in list(sd["roads"]):
        if r.get("id") == 423034378:
            a, b = dict(r), dict(r); a["line"] = r["line"][:4]; a["id"] = 9062001; b["line"] = [(-188.0, -314.0)]+[p for p in r["line"] if p[0] > -160]; b["id"] = 9062002; r["skip"] = True; sd["roads"] += [a, b]
        elif r.get("id") == 423036224:
            a, b = dict(r), dict(r); a["line"] = [p for p in r["line"] if p[0] > -160]+[(-188.0, -303.0)]; a["id"] = 9062003; b["line"] = [p for p in r["line"] if p[0] < -660]; b["id"] = 9062004; r["skip"] = True; sd["roads"] += [a, b]
        elif r.get("id") in (376384775, 837717682): r["skip"] = True                                             # 西侧南北路南段与桥：双幅带绿化带，下面自己画
        elif r.get("id") == 837717681: r["w"] = 13; r["col"] = "#8d8b86"
        elif r.get("id") == 817229785: r["line"] = [(-224.0, 38.0), (-206.0, 34.0), (-174.0, 34.0), (-160.0, 38.0), (-153.0, 41.0)]; r["w"] = 10      # 跨线桥中线按卫星影像移到 y=34
    # ---- 红瓦住宅小区：每排一条 = 影像上南檐口的两端点 [卫星]；向北 11.5 m 深；整体按 12 m 楼高改正 (-4,+7) ----
    Q62["R"] = [((-711, -186), (-664, -203)), ((-661, -205), (-618, -224)), ((-613, -222), (-566, -241)), ((-541, -251), (-492, -271)), ((-486, -273), (-430, -296)), ((-727, -218), (-682, -237)), ((-677, -237), (-631, -252)),
        ((-626, -252), (-581, -271)), ((-824, -250), (-775, -265)), ((-835, -288), (-775, -302)), ((-830, -328), (-786, -338)), ((-835, -361), (-800, -373)), ((-838, -400), (-805, -409)), ((-852, -443), (-819, -451)),
        ((-688, -273), (-665, -290)), ((-655, -285), (-597, -328)), ((-711, -298), (-688, -318)), ((-678, -310), (-642, -343)), ((-551, -286), (-508, -302)), ((-499, -305), (-441, -329)), ((-590, -325), (-554, -338)),
        ((-544, -330), (-499, -350)), ((-489, -343), (-446, -363)), ((-750, -315), (-726, -335)), ((-715, -340), (-675, -371)), ((-768, -350), (-710, -396)), ((-778, -392), (-741, -420)), ((-795, -449), (-742, -458)),
        ((-798, -484), (-747, -496)), ((-812, -520), (-765, -532)), ((-860, -480), (-823, -488))]
    Q62["P"] = []
    for n_, (p_, q_) in enumerate(Q62["R"]):
        l_ = math.hypot(q_[0]-p_[0], q_[1]-p_[1]); nx_, ny_ = -(q_[1]-p_[1])/l_*11.5, (q_[0]-p_[0])/l_*11.5
        Q62["P"].append([(p_[0]-4, p_[1]+7), (q_[0]-4, q_[1]+7), (q_[0]-4+nx_, q_[1]+7+ny_), (p_[0]-4+nx_, p_[1]+7+ny_)])
    def q62_add(i_, name, poly, **st):
        sd["buildings"].append({"id": i_, "name": name, "poly": [list(p) for p in poly]}); STYLE[i_] = st
    for n_, P_ in enumerate(Q62["P"]):                                             # 4 层 + 坡顶阁楼、米黄色墙、红褐瓦、双坡 [V07 t182、V03 t39.5]
        q62_add(9062100+n_, "马向路南住宅", P_, h=12.0, fh=3.0, wall="#e2d6c2", roofcol="#85584f", roof="gable", rise=2.5, bay=4.5)
    q62_add(9062150, "住宅区会所", [(-818, -216), (-782, -222), (-782, -198), (-818, -196)], h=8.0, fh=4.0, wall="#d9cbb4", roofcol="#8c5a50", roof="hip")      # 大片红瓦四坡顶 [卫星、V07 t182]
    q62_add(9062151, "住宅区会所东楼", [(-744, -202), (-759, -180), (-739, -166), (-726, -172)], h=8.0, fh=4.0, wall="#d9cbb4", roofcol="#8c5a50", roof="hip")
    q62_add(9062152, "河西灰顶厂房", [(-662, 49), (-650, 84), (-638, 80), (-650, 44)], h=6.0, fh=6.0, wall="#c9ccd0", roofcol="#cfd2d8", facade="blank", parapet=False)                          # [卫星]
    q62_add(9062153, "河西蓝顶厂房", [(-650, 44), (-638, 80), (-626, 76), (-639, 38)], h=6.0, fh=6.0, wall="#c9ccd0", roofcol="#6f8fd0", facade="blank", parapet=False)                          # [卫星、V07 t182 蓝色屋顶]
    q62_add(9062154, "河南长平房西", [(-758, 48), (-754, 53), (-728, 29), (-732, 24)], h=4.0, fh=4.0, wall="#cdc6ba", roofcol="#c9c3b8", facade="blank", parapet=False)                          # [卫星、V07 t182 树后灰白平房]
    q62_add(9062155, "河南长平房东", [(-731, 21), (-727, 24), (-707, 6), (-711, 2)], h=4.0, fh=4.0, wall="#cdc6ba", roofcol="#c9c3b8", facade="blank", parapet=False)
    Q62["B"] = Q62["P"] + [b_["poly"] for b_ in sd["buildings"] if 9062150 <= (b_.get("id") or 0) <= 9062155]
    Q62["n0"] = len(trees)
    def q62_fill(poly, step, kinds, seed):
        """成片林地补树，避开房子。"""
        rds = [r for r in sd["roads"] if not r.get("skip") and r.get("line") and r.get("kind") != "motorway"]
        def onrd(t):
            for r in rds:
                w = (r.get("w") or {"primary": 18, "tertiary": 10, "residential": 7}.get(r["kind"], 3))/2+1.0
                for (x1, y1), (x2, y2) in zip(r["line"][:-1], r["line"][1:]):
                    if not (min(x1, x2)-w <= t[0] <= max(x1, x2)+w and min(y1, y2)-w <= t[1] <= max(y1, y2)+w): continue
                    dx, dy = x2-x1, y2-y1; k = min(1.0, max(0.0, ((t[0]-x1)*dx+(t[1]-y1)*dy)/(dx*dx+dy*dy or 1e-9)))
                    if math.hypot(t[0]-x1-k*dx, t[1]-y1-k*dy) < w: return True
            return False
        n0 = len(trees); f60_fill(poly, step, kinds, seed); keep = [t for t in trees[n0:] if not onrd(t) and not any(min(p[0] for p in P_)-2 < t[0] < max(p[0] for p in P_)+2 and min(p[1] for p in P_)-2 < t[1] < max(p[1] for p in P_)+2 and f60_in(t[0], t[1], P_) for P_ in Q62["B"])]
        del trees[n0:]; trees.extend(keep); return len(keep)
    q62_u = lambda L: [f60_xy(a, b) for a, b in L]
    q62_fill(q62_u([(-125, -99), (-128, -72), (-95, -72), (-45, -78), (20, -80), (62, -78), (62, -96), (20, -97)]), 6.5, (0, 1, 1), 621)      # 体育馆与马向路之间的林带 [卫星、V07 t182：连成一片]
    q62_fill([(-722, -178), (-560, -232), (-430, -276), (-428, -372), (-560, -352), (-640, -352), (-712, -408), (-735, -470), (-742, -540), (-862, -560), (-858, -240), (-826, -190), (-770, -230)], 9.0, (0, 1, 1), 622)      # 小区楼间树 [卫星、V07 t182]
    q62_fill([(-428, -378), (-560, -362), (-640, -365), (-705, -420), (-728, -480), (-735, -560), (-700, -620), (-430, -620)], 8.5, (0, 0, 1), 623)                              # 南山坡密林 [卫星、V03 t39.5：满山树]
    q62_fill([(-425, -300), (-215, -372), (-215, -470), (-300, -520), (-428, -560)], 9.0, (0, 0, 1), 624)                                                                             # 山坡东段 [卫星]
    q62_fill([(-775, 5), (-720, 8), (-700, 0), (-650, -40), (-645, -115), (-700, -112), (-790, -90), (-800, -40)], 7.5, (0, 0, 1), 625)                                                  # 河南岸大片林地 [卫星、V07 t182]
    q62_fill([(-206, -100), (-196, -100), (-186, -262), (-204, -262)], 7.0, (0, 1), 626); q62_fill([(-300, -243), (-210, -262), (-190, -272), (-215, -284), (-300, -262)], 7.0, (0, 1), 627)      # 小楼东、南面的林子 [卫星 s_hs、V07 t182]
    q62_fill([(-515, 37), (-470, 31), (-470, 100), (-482, 108), (-512, 60)], 6.5, (0, 0, 1), 628)                    # 体育馆北停车场与宿舍之间一片大香樟 [V03 t50 右侧、V07 t182、卫星]
    q62_fill([(-612, 92), (-583, 118), (-566, 112), (-558, 150), (-575, 172), (-620, 178), (-640, 262), (-622, 262), (-560, 215), (-548, 215), (-556, 110), (-575, 90)], 7.0, (0, 0, 1), 629)      # 教工住宅东侧到河边的树 [V07 t182、V03 t50、卫星]
    q62_fill([(-748, 262), (-748, 120), (-690, 100), (-618, 100), (-612, 130), (-640, 262)], 8.0, (0, 1), 630)          # 教工住宅楼间树 [卫星、V07 t182]
    q62_fill([(-462, 128), (-405, 198), (-399, 190), (-399, 124), (-430, 124)], 7.5, (1, 2), 631)                        # 宿舍西侧三角形小花园 [卫星]
    # 教工住宅 1–9 号楼：建筑对应表按 11 层 34 m 建，V03 t50 相机反解（脊高约 20 m）和 V07 t182 数层都是 6 层双坡顶；11 层以上的只有河边 10–14 号 → 改为檐高 17 m
    for i_ in (1564906062, 1564906063, 1564906064, 1564906065, 1564906066, 1564906068, 1564906071, 1564906074, 1564906075):
        STYLE[i_] = {"h": 17.0, "fh": 2.85, "wall": "#eae2d0", "roofcol": "#7f7b78", "roof": "gable", "rise": 3.0, "bay": 4.0, "facades": {"S": "balcony", "N": "point", "E": "blank", "W": "blank"}}      # 南面白框阳台、米黄色山墙 [V03 t50、V07 t182]
    for i_ in (1564906070, 1564906072): STYLE[i_] = {"h": 34.2, "fh": 3.0, "wall": "#dcd3c2", "roofcol": "#77757a", "roof": "gable", "rise": 3.0, "bay": 4.0, "facades": {"S": "balcony", "N": "point", "E": "blank", "W": "blank"}}      # 河边两栋高的：南面阳台、东山墙实墙 [V07 t182、V03 t50]
    for (u0, v0, u1, v1, st) in ((-137.5, 22, -137.5, 45, 7), (-119.5, 24, -119.5, 60, 7), (-117, -45, -117, -15, 7), (-138, -90, -138, -16, 7), (-128, 100, -100, 100, 7)):                      # 西侧南北路两旁的行道树 [卫星]
        for x_, y_ in ((f60_xy(u0+(u1-u0)*q/max(1, int(math.hypot(u1-u0, v1-v0)/st)), v0+(v1-v0)*q/max(1, int(math.hypot(u1-u0, v1-v0)/st)))) for q in range(int(math.hypot(u1-u0, v1-v0)/st)+1)): trees.append([x_, y_, 1])
    print("[E组·校外] 补树", len(trees)-Q62["n0"], "栋", len(Q62["B"]))

if PHASE in ("ground", "ground05"):
    def q62_paint(A, s):
        n1, n2 = A.shape[0], A.shape[1]; C_ = lambda h: np.array(hexc(h), np.float32); WA = WATER if s == 1 else np.repeat(np.repeat(WATER, 2, 0), 2, 1)
        def win(x0, x1, y0, y1):
            i0, i1 = max(0, int((x0-X0)/s)), min(n1, int((x1-X0)/s)); j0, j1 = max(0, int((y0-Y0)/s)), min(n2, int((y1-Y0)/s))
            if i0 >= i1 or j0 >= j1: return None
            XX, YY = np.meshgrid(X0+(np.arange(i0, i1)+0.5)*s, Y0+(np.arange(j0, j1)+0.5)*s, indexing="ij"); return A[i0:i1, j0:j1], XX, YY, WA[i0:i1, j0:j1]
        ASP, RED, GRN, PAL, WHT, YEL = C_("#7d7f82"), C_("#c08a72"), C_("#438433"), C_("#c9c2b5"), C_("#e8e8e4"), C_("#d9b26a")
        w_ = win(-690, -190, -345, -95)
        if w_:                                                                      # ---- 马向路断面，自北向南（到中央护栏的距离 d，北为正）[卫星 rot_m a/b/c] ----
            S, XX, YY, WW = w_; u, v = f60_uv(XX, YY); d = v - q62_c(u); on = (u > -146) & (u < 316) & ~WW; sg = np.floor((u+400)/2.0).astype(int) % 4
            S[on & (d > 13.5) & (d < 28.5)] = C_("#4f9238")                            # 路北林带脚下
            S[on & (d > 21.5) & (d < 27.5) & (u < 65)] = RED                          # 北侧红砖人行道
            S[on & (d > -24.5) & (d < 21.5)] = ASP                                     # 主路 + 两侧辅路、停车带
            S[on & (d <= -24.5) & (d > -28.5)] = PAL                                   # 南侧人行道
            hN = (np.abs(d-13.0) < 1.5); hS = (np.abs(d+11.5) < 1.4); gap = np.zeros(u.shape, bool)
            for a, b in ((-28, -18), (0, 24), (68, 85), (123, 143), (186, 194), (242, 250)): gap |= (u > a) & (u < b) & (d > 0)
            for a, b in ((-24, 2), (60, 73), (120, 142), (217, 238), (275, 286), (330, 340)): gap |= (u > a) & (u < b) & (d < 0)
            Q62["gap"] = 1; S[on & (hN | hS) & ~gap] = GRN                            # 主辅路之间的绿篱带，路口断开
            S[on & (np.abs(d) < 0.45)] = PAL                                            # 中央护栏基座
            if s < 1: S[on & (sg < 2) & ((np.abs(d-6.0) < 0.26) | (np.abs(d+5.5) < 0.26))] = WHT      # 车道分界虚线（可见双向各约 2–3 车道；画一道，估）
            S[(u > 316) & (u < 352) & (d > -24) & (d < 22) & ~WW & (XX < -188)] = ASP                 # 与霍里山大道的路口
            S[f60_pin([(-452, -193), (-425, -198), (-426, -168), (-442, -166), (-462, -178)], XX, YY)] = C_("#cfc8b8")      # 田径场南端外的一块水泥场地 [卫星]；上面的小构筑物看不清，不做
        w_ = win(-720, -560, -145, 60)
        if w_:                                                                      # ---- 西侧南北路：双幅、中间绿化带 [卫星 rot_w] ----
            S, XX, YY, WW = w_; u, v = f60_uv(XX, YY); on = (v > -104) & (v < 34)
            S[on & (u > -135) & (u < -122)] = C_("#8d8b86")
            S[on & (u > -131.8) & (u < -128) & ((v > -12) | (v < -55))] = GRN
        if s < 1:                                                                   # ---- 霍里山大道车道线、南段分隔带 [V08 t58.5、卫星 s_hs] ----
            w_ = win(-235, -130, -300, 200)
            if w_:
                S, XX, YY, WW = w_
                for L_ in (HL_E, HL_W):
                    for (x1, y1), (x2, y2) in zip(L_[:-1], L_[1:]):
                        l = math.hypot(x2-x1, y2-y1); a = ((XX-x1)*(x2-x1)+(YY-y1)*(y2-y1))/l; c = np.abs((XX-x1)*(y2-y1)-(YY-y1)*(x2-x1))/l; seg = (a >= 0) & (a < l) & (YY > -290) & ((YY < 25) | (YY > 43))
                        S[seg & (c < 0.26) & (np.floor(YY/2.0).astype(int) % 4 < 2)] = WHT; S[seg & (np.abs(c-3.6) < 0.26)] = WHT
        w_ = win(-178, -140, -294, -160)
        if w_:
            S, XX, YY, WW = w_; ys = [-294.0, -250.0, -200.0, -160.0]; m = np.interp(YY, ys, [-153.8, -158.0, -165.0, -170.5]); hw = np.interp(YY, ys, [2.0, 2.4, 2.8, 2.3]); S[np.abs(XX-m) < hw] = GRN
        w_ = win(-470, -232, 20, 60)
        if w_:                                                                      # ---- 宿舍南面主路两侧的人行道、绿篱 [卫星、V07 t182] ----
            S, XX, YY, WW = w_; r_ = (YY > 26.5) & (YY < 38.5) & (XX > -408); S[r_] = C_("#cfc8ba"); S[(YY > 22.5) & (YY < 26.5) & (XX > -356) & (XX < -238) & ~((XX > -297) & (XX < -289))] = GRN
    q62_paint(COL if PHASE == "ground" else COL05, 1.0 if PHASE == "ground" else 0.5)

if PHASE == "fine":
    def q62_build():
        s = 0.5; D = {}
        ok = lambda x, y: X0+8 <= x < X0+NX-8 and Y0+8 <= y < Y0+NY-8
        # ---- 马向路：绿篱 1 m 高、中央白色护栏、路灯、停着的车 ----
        def inseg(u, L): return any(a < u < b for a, b in L)
        GN = ((-28, -18), (0, 24), (68, 85), (123, 143), (186, 194), (242, 250)); GS = ((-24, 2), (60, 73), (120, 142), (217, 238), (275, 286), (330, 340))
        for q in range(int(446/0.5)):
            u = -132 + q*0.5; c = float(q62_c(u))
            if u > 306: break
            for off, w, G_ in ((13.0, 2.0, GN), (-11.5, 1.8, GS)):
                if inseg(u, G_): continue
                for k in range(int(w/0.5)):
                    x, y = f60_xy(u, c+off-w/2+0.25+k*0.5)
                    if not ok(x, y): continue
                    g = int(round(ground_top(x, y)*2)); i, j = int(math.floor((x-X0)*2)), int(math.floor((y-Y0)*2)); col = H3(("#2f6b2a", "#38772f", "#447f34")[(q//3+k) % 3]); D[(i, j, g)] = col; D[(i, j, g+1)] = col
            x, y = f60_xy(u, c)
            if ok(x, y):
                g = int(round(ground_top(x, y)*2)); i, j = int(math.floor((x-X0)*2)), int(math.floor((y-Y0)*2)); D[(i, j, g+1)] = H3("#eef0f0")
                if q % 5 == 0: D[(i, j, g)] = H3("#eef0f0")                            # 中央白色隔离护栏 [V07 t182、卫星细白线]
        for q in range(15):                                                         # 两侧白色双臂/单臂路灯，约每 30 m [V07 t182 沿路一排灯杆]
            u = -120+q*30.0
            for off, sg in ((11.0, -1), (-9.8, 1)):
                x, y = f60_xy(u, float(q62_c(u))+off)
                if not ok(x, y): continue
                g = ground_top(x, y); f60_box(D, x, y, g, 0.5, 0.5, 10.0, 0, "#e6e8ea"); f60_box(D, *f60_xy(u, float(q62_c(u))+off+sg*1.2), g+9.5, 0.5, 3.0, 0.5, -20.5, "#e6e8ea")
        CC = ("#f0f0f0", "#f0f0f0", "#c9ccd0", "#2b3038", "#f0f0f0", "#8a2f2f", "#4a5a78"); r_ = random.Random(62)
        for q in range(100):                                                        # 南侧辅路停车带几乎停满、北侧零星 [卫星、V07 t182]
            u = -128+q*3.4
            if u > 160: break
            if not inseg(u, ((-24, -18), (70, 95), (140, 170))) and r_.random() < 0.8: x, y = f60_xy(u, float(q62_c(u))-20.5); ok(x, y) and f60_car(D, x, y, 69.5, CC[r_.randrange(7)])
            if inseg(u, ((-78, -58), (-42, -30), (-24, -10), (160, 200))) and r_.random() < 0.7: x, y = f60_xy(u, float(q62_c(u))+20.0); ok(x, y) and f60_car(D, x, y, 69.5, CC[r_.randrange(7)])
        for (u, d, c) in ((-60, -8, "#e4e6e8"), (15, 4, "#f0f0f0"), (95, 6, "#30343a"), (134, 5, "#a03030"), (250, 6, "#f0f0f0"), (222, -6, "#a03030")):       # 路上几辆车 [卫星]
            x, y = f60_xy(u, float(q62_c(u))+d); ok(x, y) and f60_car(D, x, y, -20.5, c)
        # ---- 两座跨河桥 [卫星]：西侧南北路桥（u -141…-118.5、v -7…21，两侧浅色人行道宽约 4 m）；体育馆北端西北角的桥 (-565,86)→(-526,54)，两侧浅色宽护栏 ----
        def bridge(p, q, w, side_w, road):
            L = math.hypot(q[0]-p[0], q[1]-p[1]); ex, ey = (q[0]-p[0])/L, (q[1]-p[1])/L; z = max(ground_top(*p), ground_top(*q)); kt = int(round(z*2))
            for i in range(max(0, int((min(p[0], q[0])-w-X0)*2)), min(NX*2, int((max(p[0], q[0])+w-X0)*2))):
                for j in range(max(0, int((min(p[1], q[1])-w-Y0)*2)), min(NY*2, int((max(p[1], q[1])+w-Y0)*2))):
                    dx, dy = X0+(i+0.5)/2-p[0], Y0+(j+0.5)/2-p[1]; a, b = dx*ex+dy*ey, -dx*ey+dy*ex
                    if not (0 <= a <= L and abs(b) <= w/2): continue
                    e = w/2-abs(b); D[(i, j, kt-1)] = H3(road) if e > side_w else H3("#ddd6c8"); D[(i, j, kt-2)] = H3("#c2bdb2")
                    if e < 0.6: D[(i, j, kt)] = D[(i, j, kt+1)] = H3("#ddd6c8")
                    if (a % 9.0) < 1.0 and abs(b) < w/2-1:
                        for k in range(int(round((ground_top(X0+(i+0.5)/2, Y0+(j+0.5)/2)-1)*2)), kt-2): D[(i, j, k)] = H3("#b9b4a8")
        if ok(*f60_xy(-130, 7)): bridge(f60_xy(-129.8, -8.5), f60_xy(-129.8, 22.0), 22.5, 4.0, "#8d8b86")
        if ok(-545, 68): bridge((-566.0, 87.0), (-524.0, 53.0), 15.0, 2.5, "#b9b3a6")
        # ---- 住宅屋顶上的白色楼梯间小塔 [V07 t182、V03 t39.5：每个单元一个] ----
        for P_ in Q62["P"]:
            (ax, ay), (bx, by), (cx, cy), (dx, dy) = P_; L = math.hypot(bx-ax, by-ay); n = max(2, int(round(L/16)))
            for q in range(n):
                t = (q+0.5)/n; x, y = ax+(bx-ax)*t+(dx-ax)*0.62, ay+(by-ay)*t+(dy-ay)*0.62
                if ok(x, y): b0 = max(ground_top(*p) for p in P_); f60_box(D, x, y, b0+11.0, 3.5, 3.0, 5.0, math.degrees(math.atan2(by-ay, bx-ax)), "#e9e4da"); f60_box(D, x, y, b0+16.0, 4.5, 4.0, 0.5, math.degrees(math.atan2(by-ay, bx-ax)), "#85584f")
        # ---- 宿舍南面主路两侧的行道树和路灯 [卫星：两排树冠 y≈28、35；V07 t182 右侧] ----
        for q in range(26):
            x = -400+q*6.4
            for y, h, r in ((29.0, 6.0, 2.1), (36.0, 7.0, 2.5)):
                if not (-298 < x < -288): f60_tree(D, x+(1.5 if y > 30 else 0), y, h, r, 63)
            if q % 4 == 0 and ok(x, 38.6): g = ground_top(x, 38.6); f60_box(D, x, 38.6, g, 0.5, 0.5, 8.0, 0, "#e6e8ea"); f60_box(D, x, 39.6, g+7.5, 0.5, 2.5, 0.5, 0, "#e6e8ea")
        for q in range(9): f60_tree(D, -462+q*6.0, 31.0, 6.0, 2.2, 64)                 # 停车场北缘与宿舍之间 [卫星]
        fine_mesh(D, s, "大道与校外环境")
    q62_build()
