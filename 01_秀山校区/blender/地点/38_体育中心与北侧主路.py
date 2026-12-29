# -*- coding: utf-8 -*-
"""地点模块（第六轮新建）：东区田径场以北、体育路对面的市体育中心一带 —— 不在校园里，但成片 1240–1750 帧整个画面上半部都是它；
以前是贴在地上的卫星图 + 两个米黄色点窗盒子。内容：体育场（环形大屋盖、看台、场地）、三座壳形馆、方形馆与白色折线楼、小吃街白顶棚、足球场与拱形看台棚、体育路标线/路灯/林带、西北面的展览馆。
依据：[V01 t14/t17] 从西向东俯拍全貌；[V08 t27–30] 从南向北；[V03 t72] 南面；[卫星] 平面。
位置：用田径场和学院楼反算的 V01 t17 相机去量方形馆四角、壳形馆两端，与 OSM 差不到 2 m；高度由 V01/卫星倾斜量推出，±3 m。远景，体育场和壳形馆用 1 米格。
V01 比 V08、V03 旧（小吃街那块还是停车场），有冲突时以 V08、V03 为准。"""
if "v29_vol" not in globals(): exec(compile(open(os.path.join(HERE, "地点", "29_东区补建工具.py"), encoding="utf-8").read(), "29_", "exec"), globals())

if PHASE == "early":
    for i38 in (1190313684, 1410561269, 676547291, 676547290, 676547289, 732247988): CUSTOM.add(i38)
    C38_ST = (293.5, 831.0)                                                     # 体育场中心：跑道内场 x 257–330, y 776–885 [卫星]
    C38_HALL = {b_["id"]: [(p_[0]+4.0, p_[1]+9.0) for p_ in b_["poly"]] for b_ in sd["buildings"] if b_["id"] in (676547291, 676547290, 676547289)}      # OSM 描的是屋面，扣倾斜得地面
    C38_MAIN = [(250.0, 516.0), (224.0, 536.0), (280.0, 611.0), (307.0, 590.0)]        # 方形馆 [V01 t17 反算四角与 OSM 一致]
    C38_HEX = [(264.0, 631.0), (247.0, 607.5), (191.7, 600.0), (160.0, 622.0), (171.0, 641.0), (186.0, 652.5), (230.0, 656.5)]      # 白色折线环形楼外圈 / 内院
    C38_HIN = [(245.0, 630.5), (235.5, 619.5), (187.0, 619.0), (178.0, 626.0), (195.5, 636.5), (227.5, 641.5)]
    C38_S = [(224.5, 536.5), (215.0, 528.0), (189.7, 546.0), (163.0, 565.0), (173.5, 583.5), (194.0, 569.0), (229.0, 543.0)]            # 南翼
    C38_BOX = [(200.0, 578.0), (192.0, 569.5), (178.5, 578.5), (185.0, 590.0)]
    # 展览馆三条屋面：东南坡（白）、中条、西北大平顶；卫星量屋面，按高约 25 m 扣倾斜 (+5, +15) [卫星]
    _c38s = lambda P: [(x+5.0, y+15.0) for x, y in P]
    C38_XC = _c38s([(-152, 470), (-145, 495), (-130, 540), (-103, 600), (-65, 655), (-27, 697), (25, 738), (83, 778), (97, 717), (40, 677), (26, 699), (-36, 632), (-85, 565), (-112, 480), (-100, 467)])
    C38_XB = _c38s([(-111, 480), (-83, 565), (-36, 630), (26, 690), (41, 671), (-6, 622), (-17, 606), (-51, 549), (-62, 525), (-85, 472)])
    C38_XA = _c38s([(-85, 468), (-52, 549), (-17, 603), (45, 667), (71, 641), (30, 603), (-2, 560), (-25, 520), (-41, 465)])
    C38_XW = [_c38s(P) for P in ([(-5, 613), (18, 598), (12, 588), (-18, 600)], [(-49, 549), (-23, 537), (-27, 527), (-58, 533)], [(-14, 627), (-5, 620), (-18, 606), (-28, 610)], [(-60, 558), (-50, 553), (-57, 536), (-70, 540)])]
    C38_RD = next((r_["line"] for r_ in sd["roads"] if r_.get("id") == 676547286), [])
    for r38 in sd["roads"]:
        if r38.get("id") == 676547286: r38["w"] = 14.0                            # 体育路：双向四车道，约 14 m 宽 [卫星、V01 t17]
    def c38_pip(P, x, y):
        c_ = False
        for (x1, y1), (x2, y2) in zip(P, P[1:]+P[:1]):
            if (y1 > y) != (y2 > y) and x < x1+(y-y1)*(x2-x1)/(y2-y1): c_ = not c_
        return c_
    C38_STREET = [(276.0, 489.0), (302.0, 477.0), (337.0, 468.0), (363.0, 516.0), (321.0, 549.0)]
    C38_GREEN = [[(372.0, 463.0), (500.0, 460.0), (500.0, 560.0), (480.0, 585.0), (420.0, 545.0), (405.0, 498.0), (378.0, 500.0)],                    # 壳形馆东南侧到体育路之间的林地 [V08 t30]
                 [(262.0, 500.0), (274.0, 492.0), (322.0, 553.0), (368.0, 522.0), (372.0, 535.0), (330.0, 590.0), (312.0, 590.0), (255.0, 516.0)],      # 方形馆与小吃街之间 [V08 t30]
                 [(505.0, 640.0), (530.0, 645.0), (600.0, 660.0), (610.0, 740.0), (560.0, 740.0), (540.0, 700.0), (505.0, 690.0)]]                     # 足球场北侧 [V08 t30、卫星]
    def c38_early():
        def bad(x, y):
            if ((x-C38_ST[0])/130)**2+((y-C38_ST[1])/154)**2 < 1 or 494 < x < 622 and 458 < y < 640: return True
            if 376 < x < 494 and 268 < y < 412: return True                       # 田径场
            if v29_line_d(C38_RD, x, y) < 9.5 or 628 < x < 648: return True
            return any(c38_pip(P_, x, y) for P_ in list(C38_HALL.values())+[C38_MAIN, C38_HEX, C38_S, C38_STREET, C38_XA, C38_XB, C38_XC])
        seen = set((int(t_[0]//5), int(t_[1]//5)) for t_ in trees)
        def put(x, y, k_):
            c_ = (int(x//5), int(y//5))
            if c_ in seen or bad(x, y) or not v29_in(x, y): return
            seen.add(c_); trees.append([x, y, k_])
        S_ = np.clip(SAT, 0, 1)**(1/2.2)
        for gx in range(-168, 940, 6):                                            # 卫星影像上深绿色处逐格种树（6 m 一格）[卫星]
            for gy in range(406, 792, 6):
                if gy < 470 and gx < 370 or gx < 168 and v29_line_d(C38_RD, gx, gy) < 25 and gy < 500 or not v29_in(gx, gy): continue           # K 栋、L 栋一侧由各自模块管
                A = S_[max(0, int(gy-Y0)-1):int(gy-Y0)+2, max(0, int(gx-X0)-1):int(gx-X0)+2].reshape(-1, 3).mean(0)
                if A.mean() < 0.42 and A[1] > A[0]*0.98 and A[1] > A[2]*1.05: put(gx+(v29_noise(gx, gy, 5)-2)*0.5, gy+(v29_noise(gy, gx, 5)-2)*0.5, 1 if v29_noise(gx, gy, 3) else 0)
        for P_ in C38_GREEN:                                                     # 卫星拍摄时是小苗，V08 里已长成密林：按 6.5 m 间距补满 [V08 t30]
            for a in range(int(min(p_[0] for p_ in P_)), int(max(p_[0] for p_ in P_)), 7):
                for b_ in range(int(min(p_[1] for p_ in P_)), int(max(p_[1] for p_ in P_)), 7):
                    if c38_pip(P_, a, b_) and v29_noise(a, b_, 6): put(a+(v29_noise(b_, a, 5)-2)*0.6, float(b_), 1)
        for (x1, y1), (x2, y2) in zip(C38_RD[:-1], C38_RD[1:]):                    # 体育路两侧各两排连续行道树 [V01 t17、V08 t30]
            L_ = math.hypot(x2-x1, y2-y1); nx, ny = -(y2-y1)/L_, (x2-x1)/L_; q_ = 0.0
            while q_ < L_:
                x, y = x1+(x2-x1)*q_/L_, y1+(y2-y1)*q_/L_
                if x > 120:
                    for o_ in ((-10.5, -16.0, 13.5) if x > 250 else (13.5,)): put(x+nx*o_, y+ny*o_, 1)
                q_ += 5.6
    if C38_RD: c38_early()

if PHASE in ("ground", "ground05"):
    def c38_ground(x, y):
        # 足球场 [V08 t30、V01 t14/t17、卫星]
        if 512 <= x < 618 and 462 <= y < 640:
            cx_ = min(max(y, 516.0), 586.0); o_ = math.hypot((x-565.0)/52.0, (y-cx_)/53.0)
            if o_ < 1.0 or x < 520 and 480 <= y < 622:
                if 532 <= x < 604 and 497 <= y < 604:
                    if abs(x-532) < .6 or x >= 603.4 or abs(y-497) < .6 or y >= 603.4 or abs(y-550.5) < .5 or abs(math.hypot(x-568, y-550.5)-9.15) < .5 or (548 <= x < 588 and min(abs(y-513.5), abs(y-587.5)) < .5) or (min(abs(x-548), abs(x-588)) < .5 and (y < 513.5 or y > 587.5)): return "#e6ece2"
                    return "#4f8a3c" if int((y-497)//9) % 2 else "#478036"
                if abs(x-566) + (y-618)*1.4 < 13 and y > 612: return "#d9b9a2"                                  # 北端浅色扇形投掷区
                return "#a8392f"
        if 66 < x < 640 and C38_RD:
            d_ = v29_line_d(C38_RD, x, y)
            if PHASE == "ground05" and d_ < 7.0:
                if d_ < 0.3 or 6.3 <= d_ < 6.7: return "#e8e8e2"
                if 3.3 <= d_ < 3.7 and int(x+y) % 10 < 4: return "#e8e8e2"                                      # 车道虚线 [V01 t17]
                return None
            if 7.0 <= d_ < 8.0: return "#d5d1c8"                                                                # 路缘
            if 16.5 <= d_ < 19.5 and y > 455 and x < 500: return "#cdc6ba"                                      # 路北人行道 [卫星、V01 t17]
            if d_ < 23 and x > 300: return "#5c9a40" if v29_noise(x, y) else "#4f8636"
        if c38_pip(C38_STREET, x, y): return "#d6d2ca"                                                        # 小吃街地坪
        if any(c38_pip(P_, x, y) for P_ in C38_GREEN): return "#5c9a40" if v29_noise(x, y) else "#6f8a45"
        if 163 < x < 262 and 536 < y < 620 and c38_pip([(224.0, 540.0), (178.0, 578.0), (190.0, 600.0), (247.0, 607.0), (266.0, 600.0)], x, y): return "#8f9ad0" if abs(math.hypot(x-228, y-578)-12) < .6 or abs(math.hypot(x-215, y-585)-8) < .6 else "#2f3a5e"    # 内院深蓝塑胶操场、浅色弧线 [V01 t17]
        return None
    v29_paint((66.0, 660.0, 422.0, 645.0), c38_ground)

if PHASE == "fine":
    def c38_stadium():
        """体育场：外圈浅灰金属环形屋盖 + 内侧一圈红色（北端红色铺满，开口被一条直边切掉）；东西两侧白色网架外墙向外张开；南面敞开，露出立柱、大屏和红色看台 [V01 t14、V03 t72、V08 t30]。"""
        cx_, cy_ = C38_ST
        if not (v29_in(cx_, 745.0) or v29_in(cx_, 690.0)): return
        D = {}; base = float(ground_top(cx_, 760.0)) if v29_in(cx_, 760.0) else float(ground_top(cx_, 690.0)); kb = int(round(base))
        MT = v29_col("#c3cdd3"); RED = v29_col("#dc4258"); WH = v29_col("#e9ebea"); POD = v29_col("#bfaea0"); GL = v29_col("#31404a", 1, 1)
        for i in range(int(cx_-140-X0), int(cx_+140-X0)):
            for j in range(int(cy_-165-Y0), int(cy_+165-Y0)):
                x, y = X0+i+0.5, Y0+j+0.5; dx_, dy_ = x-cx_, y-cy_
                ro = math.hypot(dx_/121.0, dy_/145.0); ri = math.hypot(dx_/80.0, dy_/122.0); rw = math.hypot(dx_/106.0, dy_/130.0); rp = math.hypot(dx_/131.0, dy_/155.0); rb = math.hypot(dx_/64.0, dy_/95.0)
                opening = ri < 1.0 and dy_ < 78.0                                                             # 北端直边
                if ro < 1.0 and not opening:                                                                  # 屋盖：外沿 34 m，向里升到 41 m
                    t_ = min(1.0, max(0.0, (1.0-ro)/0.30)); k = kb+int(round(33.0+8.0*t_**0.6)); rr = math.hypot(dx_/92.0, dy_/134.0)
                    c_ = RED if rr < 1.0 or dy_ > 78.0 and ro < 0.93 else MT
                    if ro > 0.985: c_ = WH
                    D[(i, j, k)] = c_; D[(i, j, k-1)] = c_
                    if ro > 0.97: D.update({(i, j, k-q_): WH for q_ in range(2, 5)})
                if rp < 1.0 and rw >= 0.90:                                                                   # 二层环形平台
                    D[(i, j, kb+6)] = POD
                    if rp > 0.985: D.update({(i, j, kb+q_): v29_col("#a59a90") for q_ in range(-3, 6)}); D[(i, j, kb+7)] = WH
                if rb < 1.0:                                                                                  # 场内：草坪、红跑道、绿色周边 [V01 t14]
                    st = math.hypot(dx_/45.0, (dy_-max(-42.0, min(42.0, dy_)))/45.0)
                    D[(i, j, kb)] = v29_col("#77894a" if v29_noise(x/4, y/4, 4) else "#6d7f42") if abs(dx_) < 36.5 and abs(dy_) < 54.5 else (v29_col("#a83b3b") if st < 1.0 else v29_col("#2f8a72"))
                elif rw < 1.0:                                                                                # 看台：分两层，红座椅夹白点；北端只有下层
                    t_ = min(1.0, (rb-1.0)/0.55); up_ = t_ > 0.5
                    h_ = 2+t_*18 if not up_ else 14+(t_-0.5)*2*16
                    if dy_ > 78 and up_: h_ = 7.0
                    ang = math.degrees(math.atan2(dy_/130, dx_/106)); aisle = (ang % 7.5) < 0.7
                    seat = v29_col("#77787c") if aisle or 0.46 < t_ < 0.54 else (WH if v29_noise(x, y, 9) < (3 if up_ else 1) else v29_col("#d2263f"))
                    if dy_ > 78 and up_: seat = v29_col("#b9b2a8")
                    k = kb+int(round(h_)); D[(i, j, k)] = seat; D[(i, j, k-1)] = seat; D[(i, j, k-2)] = v29_col("#8f8a84")
        n_ = 720                                                                                               # 外墙网架：由平台处的 106×130 向外张到屋盖下 119×143
        for q_ in range(n_):
            th = 2*math.pi*q_/n_; ct, st = math.cos(th), math.sin(th); south = st < -0.72                       # 南面敞开，只有立柱
            for k in range(6, 33):
                f_ = (k-6)/27.0; x, y = cx_+(106+13*f_)*ct, cy_+(130+13*f_)*st; c_ = (int(math.floor(x-X0)), int(math.floor(y-Y0)), kb+k)
                if south: on = q_ % 24 < 3 or k in (14, 31)
                else: on = q_ % 6 < 2 or k % 5 == 0
                if on: D[c_] = WH
                elif not south and k < 12: D[c_] = GL
        for x in range(int(cx_-14-X0), int(cx_+14-X0)):                                                        # 南看台上方的大屏，背面朝南 [V03 t72]
            for k in range(20, 30): D[(x, int(cy_-124-Y0), kb+k)] = v29_col("#22272c")
        fine_mesh(D, 1.0, "体育场")

    def c38_hall(D, P, a_, b_, hc, base):
        """壳形馆：长轴 a_→b_（低尖端→高端），中间一条浅蓝绿凹槽，两侧白/浅灰曲面向外落到玻璃墙顶 [V08 t30、V01 t17、V03 t72]。"""
        Lx, Ly = b_[0]-a_[0], b_[1]-a_[1]; L_ = math.hypot(Lx, Ly); ux, uy = Lx/L_, Ly/L_
        cells = raster_s(P, 1.0); W_ = {}
        loc = lambda c: ((X0+c[0]+0.5-a_[0])*ux+(Y0+c[1]+0.5-a_[1])*uy, -(X0+c[0]+0.5-a_[0])*uy+(Y0+c[1]+0.5-a_[1])*ux)
        for c in cells:
            t_, v_ = loc(c); q_ = int(t_//2); m_ = W_.get(q_, (0.0, 0.0)); W_[q_] = (min(m_[0], v_), max(m_[1], v_))
        W_ = {q_: tuple(sum(W_.get(q_+o_, W_[q_])[e_] for o_ in range(-3, 4))/7 for e_ in (0, 1)) for q_ in W_}      # 边线抹平
        kb = int(round(base)); S_ = set(cells); GLS = v29_col("#2f4a5c", 1, 1); CON = v29_col("#8d8f92")
        for c in cells:
            t_, v_ = loc(c); lo, hi = W_[int(t_//2)]; f_ = min(1.0, max(0.0, t_/L_)); u = max(-1.0, min(1.0, v_/(hi if v_ > 0 else -lo))) if (hi if v_ > 0 else lo) else 0.0
            crest = hc["tip"]+(hc["top"]-hc["tip"])*math.sin(min(1.0, f_/hc["pk"])*math.pi/2) - max(0.0, f_-hc["pk"])/(1-hc["pk"])*hc["end"]
            edge = 4.0+(crest-4.0)*0.42; h_ = edge+(crest-edge)*(1-abs(u)**1.7)
            band = abs(u) < 0.17
            if band: h_ -= 1.5
            k = kb+int(round(h_)); col = v29_col("#9fc3c4" if abs(u) % 0.1 > 0.03 else "#7fa3a6") if band else (v29_col("#e3e8eb") if u < 0 else v29_col("#cfd7dc"))
            if 0.17 <= abs(u) < 0.21: col = v29_col("#a9b3b9")
            D[(c[0], c[1], k)] = col; D[(c[0], c[1], k-1)] = col; D[(c[0], c[1], k-2)] = col; D[(c[0], c[1], k-3)] = col
            if any((c[0]+p_, c[1]+q_) not in S_ for p_, q_ in ((2, 0), (-2, 0), (0, 2), (0, -2))):                  # 屋檐下 2 m 退进的玻璃幕墙；底层架空深色 [V08 t30、V03 t72]
                continue
            if any((c[0]+p_, c[1]+q_) not in S_ for p_, q_ in ((3, 0), (-3, 0), (0, 3), (0, -3))):
                for z in range(-2, max(0, k-kb-3)): D[(c[0], c[1], kb+z)] = CON if z in (5, 6) else (v29_col("#4a4f55") if z < 5 else (v29_col("#7f98a6") if (c[0]+c[1]) % 4 == 0 else GLS))

    def c38_school(D):
        """方形馆（灰蓝金属板、低处一排窗、拱形屋面，西南端有大屏和红旗）+ 白色折线环形楼 + 南翼 [V08 t30、V03 t72、V01 t17]。"""
        GL = v29_col("#2b3a48", 1, 1); WH = v29_col("#eef0f1"); PN = v29_col("#9db0ba"); PN2 = v29_col("#8da1ac"); ux, uy = 0.6, 0.8
        if not v29_in(262.0, 560.0): return
        def along(x, y): return (x-250.0)*0.598+(y-516.0)*0.801, (x-250.0)*-0.79+(y-516.0)*0.61
        def hm(x, y):
            a_, v_ = along(x, y); return 20.0+(3.0*max(0.0, 1-((v_-16.4)/14.0)**2) if 14 < a_ < 62 and 2.5 < v_ < 30.5 else 0.0)
        def wall(tg, x, y, z, sd_, H_):
            if z < 0: return v29_col("#a9a69f")
            a_, v_ = along(x, y)
            if tg == "M":
                if z > 19.9: return WH
                if a_ < 2.5 and 1.5 < v_ < 31:                                                                # 西南端墙：红旗、深色大屏、竖线图案，下面一排玻璃
                    if 24.0 < v_ < 29.5 and 13.0 < z < 17.0: return v29_col("#d8222e")
                    if 12.0 < v_ < 22.5 and 9.0 < z < 17.0: return v29_col("#6d6f68")
                    if 2.5 < z < 6.5: return WH if v_ % 7.5 < 0.8 else GL
                    return PN
                if 1.0 < z < 5.5: return GL if (a_ % 4.0) < 2.8 else WH                                         # 低处成排的窗 [V08 t30、V03 t72]
                return PN if int(a_*0.7+z*0.2) % 3 else PN2
            if z > H_-1.0: return WH
            zf = z % 4.0; t_ = x*0.7+y*0.7 if tg != "S" else (x*0.8-y*0.6)
            if tg == "S": return GL if 1.0 <= zf < 3.0 and (x > 168 and x < 212) else WH                         # 南翼：通长深蓝带窗、白色横带 [V08 t30]
            if 1.0 <= zf < 3.2 and t_ % 4.5 < 3.4: return v29_col("#b5303a") if int(t_*3+z*7) % 13 == 0 else GL     # 折线楼：成组竖窗、零星红色百叶 [V01 t17]
            return WH
        def roof(tg, x, y):
            if tg == "M":
                a_, v_ = along(x, y); return v29_col("#a7bcc9") if hm(x, y) > 20.3 or 62 < a_ < 92 else v29_col("#d5d6d3")   # 拱形浅灰蓝金属屋面 [V08 t30]（V01 旧画面里是亮蓝色，以新画面为准）
            return v29_col("#e4e3df")
        G38 = v29_col("#f2f3f3")
        v29_vol(D, [(C38_HEX, 17.5, "H", G38), (C38_HIN, 0.0, "Y", None), (C38_S, 16.5, "S", G38), (C38_BOX, 8.0, "B", G38), (C38_MAIN, hm, "M", None)], wall, lambda tg, x, y: None if tg == "Y" else roof(tg, x, y), q=40)

    def c38_expo():
        """展览馆：弧形三条。东南条白色单坡屋面（外低内高）、两块灰色天窗带；墙面深蓝玻璃与约 40 m 一块的红砖实墙相间；东北端低一截的灰平顶 + 玻璃厅 [V03 t72、V08 t27、V01 t17、卫星]。高度估：檐口 20 m、脊 30 m（对比 6 层宿舍）。"""
        if not (v29_in(0.0, 560.0) or v29_in(60.0, 660.0)): return
        D = {}; g_ = float(ground_top(0.0, 545.0)); WH = v29_col("#eef0ef"); GR = v29_col("#7f98a8"); RD = v29_col("#9c4036"); GL = v29_col("#24313f", 1, 1); MT = v29_col("#c9ced0")
        EA = [(p_[0], p_[1]) for p_ in C38_XA[4:]]                                                              # 东南檐口线
        def hA(x, y): return 20.0+min(10.0, v29_line_d(EA, x, y)*0.28)
        def hB(x, y): return 30.0-min(6.0, max(0.0, v29_line_d(C38_XA[:4], x, y))*0.2)
        def wall(tg, x, y, z, sd_, H_):
            if z > H_-1.5: return WH
            t_ = x*0.6+y*0.8
            if tg == "A" and z < 16.0 and (t_ % 62.0) < 40.0: return RD if z > 1.0 else v29_col("#5b2f2a")          # 红砖实墙 [V03 t72]
            if tg == "C" and z < 14.0 and (t_ % 50.0) < 26.0: return RD
            return GL if (int(t_) % 6 and int(z) % 5) else v29_col("#51606d")
        def roof(tg, x, y):
            if tg in "AB" and any(c38_pip(P_, x, y) for P_ in C38_XW): return GR
            return {"A": WH, "B": v29_col("#e6e4de")}.get(tg, MT)
        # 只在方块范围内建（局部试建时不越界）
        parts = [(C38_XC, 23.0, "C", None), (C38_XB, hB, "B", None), (C38_XA, hA, "A", None)]
        v29_vol(D, parts, wall, roof, base=g_, s=1.0)
        if D: fine_mesh(D, 1.0, "展览馆")

    def c38_street(D):
        """体育路小吃街：两组 × 两排 × 3 条 = 12 条白顶长棚，端头红/黄招牌；东南角白色平顶小房和白篷 [V08 t27–30]。"""
        if not v29_in(320.0, 510.0): return
        g_ = ground_top(320.0, 505.0); WH = v29_col("#f1efec")
        for n_, v0 in enumerate((3.0, 10.0, 17.0, 27.0, 34.0, 41.0)):
            for q_, (u0, u1) in enumerate(((4.0, 28.0), (33.0, 57.0))):
                u0 += v0*0.12; u1 += v0*0.12-(3 if v0 > 30 and q_ else 0)
                P = [(280.0+0.6*u+0.8*v, 491.0+0.8*u-0.6*v) for u, v in ((u0, v0), (u1, v0), (u1, v0+5.0), (u0, v0+5.0))]
                for (i, j) in raster_s(P, 0.5):
                    x, y = X0+(i+0.5)*0.5, Y0+(j+0.5)*0.5; u = (x-280)*0.6+(y-491)*0.8; v = (x-280)*0.8-(y-491)*0.6
                    kb = int(round(g_/0.5)); edge = u < u0+0.7 or u > u1-0.7 or v < v0+0.7 or v > v0+4.3
                    D[(i, j, kb+7)] = v29_col("#5a5c60") if abs(v-v0-2.5) < 0.3 and int(u) % 4 == 0 else WH
                    if edge:
                        for k in range(-1, 7):
                            end_ = u < u0+0.7 or u > u1-0.7
                            D[(i, j, kb+k)] = (v29_col(("#cf3040", "#e0b52c", "#cf3040")[(n_+q_) % 3]) if k >= 4 else v29_col("#e9e5e0")) if end_ else (v29_col("#c9404c") if k == 6 else v29_col("#5d6068"))
        v29_box(D, 340.0, 351.0, 480.0, 489.0, 0, 3.5, H3("#f0eeea"), base=g_); v29_box(D, 342.0, 345.0, 482.0, 487.0, 3.5, 4.0, H3("#33363b"), base=g_); v29_box(D, 347.0, 350.0, 482.0, 487.0, 3.5, 4.0, H3("#33363b"), base=g_)
        v29_box(D, 350.0, 359.0, 499.0, 509.0, 3.5, 4.5, H3("#f5efe6"), base=g_)
        for (x, y) in ((350.5, 499.5), (358.0, 499.5), (350.5, 508.0), (358.0, 508.0)): v29_box(D, x, x+0.5, y, y+0.5, 0, 3.5, H3("#c9cdd0"), base=g_)

    def c38_fine():
        c38_stadium(); c38_expo(); D = {}
        A = C38_HALL.get(676547291); B = C38_HALL.get(676547290); C_ = C38_HALL.get(676547289)
        if A and v29_in(440.0, 600.0): c38_hall(D, A, (372.0, 533.0), (480.0, 681.0), dict(tip=7.0, top=27.0, pk=0.72, end=7.0), ground_top(440.0, 560.0))
        if B and v29_in(525.0, 760.0): c38_hall(D, B, (527.0, 735.0), (527.0, 850.0), dict(tip=9.0, top=25.0, pk=0.6, end=8.0), ground_top(525.0, 730.0))
        if C_ and v29_in(540.0, 790.0): c38_hall(D, C_, (538.0, 1062.0), (538.0, 904.0), dict(tip=9.0, top=27.0, pk=0.6, end=8.0), ground_top(540.0, 790.0))
        if D: fine_mesh(D, 1.0, "体育中心壳形馆")
        D = {}; c38_school(D); c38_street(D)
        if v29_in(510.0, 560.0):                                                                              # 足球场西看台：白色半拱膜顶，下面看台；四角灯塔 [V08 t30、V01 t17]
            g_ = ground_top(520.0, 560.0); W_ = v29_col("#f6f6f4")
            for q_ in range(190):
                y = 510.0+q_*0.5
                for a in range(33):
                    x = 501.0+a*0.5; z = 3.0+8.0*math.sin(min(1.0, (a+2)/22.0)*math.pi/2)-max(0, a-22)*0.12
                    v29_box(D, x, x+0.5, y, y+0.5, z, z+0.8, W_, base=g_)
                for a in range(7): v29_box(D, 506.0+a, 507.0+a, y, y+0.5, 0, 4.0-a*0.5, v29_col("#8f9296") if a % 2 else v29_col("#a7aaad"), base=g_)
                if q_ % 20 == 0: v29_box(D, 501.0, 501.5, y, y+0.5, 0, 4.0, W_, base=g_); v29_box(D, 505.0, 505.5, y, y+0.5, 0, 9.0, W_, base=g_)
            for (x, y) in ((510.0, 498.0), (510.0, 614.0), (618.0, 490.0), (618.0, 622.0)):
                v29_box(D, x, x+0.5, y, y+0.5, 0, 28.0, H3("#e6e8ea"), base=g_); v29_box(D, x-1.5, x+2.0, y, y+0.5, 26.5, 28.5, H3("#f4f4f0"), base=g_)
            for y in (497.5, 603.0):
                v29_box(D, 564.0, 564.5, y, y+0.5, 0, 2.5, W_); v29_box(D, 571.5, 572.0, y, y+0.5, 0, 2.5, W_); v29_box(D, 564.0, 572.0, y, y+0.5, 2.5, 3.0, W_)
        for (x1, y1), (x2, y2) in zip(C38_RD[:-1], C38_RD[1:]):                                                # 体育路两侧路灯，间距约 32 m [V01 t17]
            L_ = math.hypot(x2-x1, y2-y1); nx, ny = -(y2-y1)/L_, (x2-x1)/L_; q_ = 12.0
            while q_ < L_:
                x, y = x1+(x2-x1)*q_/L_, y1+(y2-y1)*q_/L_
                if x > 70:
                    for s_ in (-1, 1): v29_lamp(D, x+nx*7.6*s_, y+ny*7.6*s_, -nx*s_, -ny*s_, 9.0, 2.5)
                q_ += 32.0
        if D: fine_mesh(D, 0.5, "体育中心配套")
    c38_fine()
