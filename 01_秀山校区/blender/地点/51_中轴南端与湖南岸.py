# -*- coding: utf-8 -*-
"""地点模块（第六轮新增，A 组）：映书湖南岸、中轴步道南端、步道以南的停车场和两排行道树。依赖 50 模块的 E_* 小工具（文件名排序保证先执行）。
依据：V08 t72–t78（南侧俯拍，t77 最清楚）、V07 t188、卫星图。坐标都是从卫星图上量的，误差约 ±1.5 m；树高、棚高为估。"""
if PHASE == "early":
    B51_ZONE = [(-12, -262), (4, -246), (27, -254), (31, -259), (52, -270), (52, -284), (58, -337), (28, -337), (-16, -324)]
    B51_LOT = [(27.5, -268.0), (50.0, -277.0), (46.0, -284.0), (48.0, -297.0), (42.0, -311.0), (31.0, -337.0), (5.0, -331.0)]
    B51_ISL = ([(30.0, -282.0), (41.0, -286.0), (34.0, -305.0), (24.5, -301.5)], [(23.0, -306.0), (32.5, -309.5), (25.5, -330.0), (15.0, -326.0)])
    B51_STRIP = [(13.0, -262.0), (25.5, -268.0), (3.5, -331.0), (-9.0, -327.0)]
    # 图书馆广场以东、东侧小池以东到教学楼北边的密林：树冠连成一片、看不到地面 [V08 t16 右半、t17 右半、t77、V07 t188、卫星图]；单株位置、间距 6.4 m、树高为估
    B51_WOOD = [(126, -146), (137, -138), (160, -142), (166, -124), (182, -133), (198, -136), (198, -162), (224, -163), (224, -203), (128, -204), (126, -262), (112, -262), (112, -232), (106, -205), (106, -181), (110, -160), (119, -156), (121, -178), (129, -178)]
    trees[:] = [t for t in trees if not (E_poly_in(t[0], t[1], B51_ZONE) or E_poly_in(t[0], t[1], B51_WOOD))]
    for r_ in sd["roads"]:
        if r_.get("id") in (1231092194, 1231092195, 1231092196): r_["skip"] = True                                         # 停车场内部的车道：下面整块按柏油场地画
if PHASE in ("ground", "ground05"):
    def b51_ground():
        hx = hexc; ASP, CON, SOIL, GRS, KRB, RED, WHT = hx("#7b7f84"), hx("#b9b2a7"), hx("#8c6f4e"), hx("#7d9a3e"), hx("#cfcac2"), hx("#b8685a"), hx("#a9abab")
        road = globals().get("HW_ROAD_ALL") or next((r["line"] for r in sd["roads"] if r.get("name") == "凤鸣路" and any(abs(p[0]-48) < 2 and abs(p[1]+267) < 2 for p in r["line"])), None)
        red = [(47.5, -297.5), (51.0, -311.0), (46.0, -318.0), (41.5, -312.5)]
        def gfn(x, y):
            if E_poly_in(x, y, B51_WOOD): return (hx("#5f6f35") if (int(x*0.5)*7+int(y*0.5)*11) % 4 else SOIL, None)      # 林下：暗草与裸土
            if E_poly_in(x, y, [(80, -201), (93, -166), (106, -160), (110, -166), (105, -181), (99, -178.5), (95, -182), (90, -193)]): return (hx("#9a8a4e") if (int(x)+int(y)) % 3 else hx("#8c6f4e"), None)     # 小池西北岸的黄褐土坡 [V08 t17、卫星图]
            if not E_poly_in(x, y, B51_ZONE): return None
            if road and E_pdist(x, y, road)[0] < 3.6: return None
            if E_poly_in(x, y, globals().get("YS_BRKP") or [(0, 0), (0, 0), (0, 0)]): return None                            # 红砖场归 16 模块
            if "YS_BRKP" not in globals() and E_poly_in(x, y, red): return (RED, None)                                                               # 教学楼西北角的红砖铺地 [V08 t77]
            if E_poly_in(x, y, B51_LOT):
                for I in B51_ISL:
                    if E_poly_in(x, y, I): return (KRB if E_pdist(x, y, I+[I[0]])[0] < 0.6 else SOIL if (int(x)+int(y)) % 5 else GRS, None)
                if PHASE == "ground05" and E_pdist(x, y, [(28.5, -270.5), (6.5, -331.0)])[0] < 0.3: return (WHT, None)                         # 停车场西边一道路缘线
                d_, _, a_ = E_pdist(x, y, [(24.0, -283.0), (10.5, -324.0)])
                if d_ < 0.3 and a_ % 6 < 3: return (WHT, None)
                return (ASP, None)
            if E_poly_in(x, y, B51_STRIP): return (KRB if E_pdist(x, y, B51_STRIP+[B51_STRIP[0]])[0] < 0.6 else SOIL if (int(x*0.7)+int(y*0.6)) % 3 else GRS, None)     # 两排树之间的裸土树带
            if x < 16: return (CON, None)                                                                            # 电气楼东侧浅灰水泥路 [V08 t77、V07 t188]
            return (GRS, None) if x > 34 and y < -300 else (CON, None)
        n_ = E_apply(gfn, -20, -340, 60, -244)+E_apply(gfn, 104, -264, 226, -122)+E_apply(gfn, 80, -202, 104, -158); print(f"[A6·中轴南端] 地面 {PHASE}: {n_} 格")
    b51_ground()
if PHASE == "fine":
    def b51_build():
        s = 0.5; TR = {}; H3_ = H3; keep = E_TREEPAL["camphor"]; Y1, Y2 = ("#6f9a2e", "#86ae3a", "#9bc04a"), ("#5f8f2b", "#74a235", "#88b53f")
        n_ = 0
        for ln in ([(13.0, -265.0), (-6.5, -326.0)], [(22.5, -270.5), (3.5, -329.0)]):                               # 两排大小一致的行道树，每排约 11 棵 [V08 t77、V07 t188]
            for (x, y) in E_along(ln, 6.0, 0.5): E_TREEPAL["camphor"] = Y1 if n_ % 3 else Y2; E_tree(TR, s, x, y, "camphor", 7.5, 2.8, n_, "停车场西两排行道树"); n_ += 1
        for (x, y, r) in ((32.5, -286, 2.6), (36.5, -290, 2.4), (30.5, -293, 2.4), (33.5, -298, 2.2), (25.5, -311, 2.5), (28.0, -315, 2.4), (22.5, -319, 2.5), (23.0, -325, 2.2)):      # 两个树岛，各四棵
            E_TREEPAL["camphor"] = Y2; E_tree(TR, s, x, y, "camphor", 6.0, r, n_, "停车场树岛"); n_ += 1
        for (x, y, k) in ((29.0, -300.5, "purple"), (31.5, -302.0, "purple"), (18.5, -324.5, "purple"), (24.0, -308.5, "purple")): E_tree(TR, s, x, y, k, 1.2, 1.2, n_, "树岛红叶灌木"); n_ += 1
        for (x, y) in ((-3.5, -224.0), (3.0, -229.0), (9.5, -233.5), (17.0, -238.5), (24.0, -243.0)): E_tree(TR, s, x, y, "willow", 8.5, 3.3, n_, "湖南岸垂柳"); n_ += 1         # 湖南岸五棵垂柳 [V08 t77]
        for (x, y) in ((-1.0, -229.5), (7.0, -235.0), (14.5, -241.0), (21.5, -246.0), (28.5, -250.5)): E_TREEPAL["camphor"] = Y1; E_tree(TR, s, x, y, "camphor", 5.0, 2.0, n_, "湖南岸路边小树"); n_ += 1
        for (x, y, k, h, r) in ((66.5, -263.5, "camphor", 6.5, 2.6), (72.5, -266.0, "camphor", 7.0, 2.8), (80.0, -264.0, "willow", 8.5, 3.2), (87.0, -266.5, "camphor", 7.0, 2.8), (93.5, -266.0, "camphor", 6.5, 2.6), (100.0, -265.0, "camphor", 7.0, 2.8), (68.0, -271.0, "camphor", 5.5, 2.4)):
            E_TREEPAL["camphor"] = Y1; E_tree(TR, s, x, y, k, h, r, n_, "东侧小池南岸树"); n_ += 1                              # [V08 t77]
        for (x, y, k, h, r) in ((100.5, -172.0, "willow", 9.0, 3.6), (103.5, -165.5, "camphor", 8.0, 3.2), (96.0, -174.5, "camphor", 5.5, 2.2)): E_TREEPAL["camphor"] = Y2; E_tree(TR, s, x, y, k, h, r, n_, "小池北端树"); n_ += 1     # [V08 t17]
        rw = random.Random(51); blds = [b["poly"]+[b["poly"][0]] for b in sd["buildings"] if any(90 < p[0] < 240 and -275 < p[1] < -100 for p in b["poly"])]
        pals = (("#4f7a2a", "#5f8d31", "#739f3c"), ("#3f6d2b", "#4c7d31", "#5e8f39"), ("#6f9a2e", "#86ae3a", "#9bc04a"), ("#4a7430", "#5a8637", "#6c9842")); m_ = 0; yy = -262.0; row = 0
        while yy < -122:
            xx = 106.0+(3.2 if row % 2 else 0)
            while xx < 226:
                x, y = xx+rw.uniform(-1.2, 1.2), yy+rw.uniform(-1.2, 1.2); xx += 6.4
                if not E_poly_in(x, y, B51_WOOD) or any(E_poly_in(x, y, p) or E_pdist(x, y, p)[0] < 4.0 for p in blds): continue
                a_, b_ = lib_ab(x, y)
                if math.hypot(a_, b_) < LIB_RPAV+3.0: continue
                E_TREEPAL["camphor"] = pals[(int(x*0.13)*3+int(y*0.17)*5+m_ % 2) % 4]; E_tree(TR, s, x, y, "camphor", 9.5+rw.uniform(0, 3.0), 3.7+rw.uniform(0, 0.7), m_, "广场东侧密林"); m_ += 1
            yy += 5.6; row += 1
        print("[A6·中轴南端] 密林", m_, "棵")
        E_TREEPAL["camphor"] = keep; fine_mesh(TR, s, "中轴南端树木")
        D = {}; sc = 0.2; cols = ("#eef0f2", "#23262b", "#2f5fa8", "#b9bec4", "#eef0f2", "#23262b")
        def car(x, y, col):
            if not E_inbox(x, y, 4): return
            kg = int(round(E_gz(x, y)/sc)); i0, j0 = int((x-X0)/sc), int((y-Y0)/sc)
            for a in range(-11, 11):
                for b in range(-4, 5):
                    for k in range(1, 7):
                        cab = k >= 4
                        if cab and not (-6 <= a <= 5 and abs(b) <= 3): continue
                        D[(i0+a, j0+b, kg+k-1)] = H3_("#1b1c1f") if k == 1 else H3_("#20262e", 1) if cab and k < 6 else H3_(col)
        for q in range(6): car(9.0-q*0.9, -274.0-q*2.8, cols[q])                                                      # 树带西边一溜斜停的车 [卫星图、V08 t77]
        car(36.0, -311.5, cols[0]); car(-9.5, -312.0, cols[3]); car(-11.0, -318.0, cols[2])
        for q in range(9):                                                                                          # 步道南口一排白色石球 [V08 t77]
            x, y = wk_xy(LAKE_SEND-0.8, -9.6+q*2.4)
            if E_inbox(x, y, 4):
                i0, j0, kg = int((x-X0)/sc), int((y-Y0)/sc), int(round(E_gz(x, y)/sc))
                for a in range(-1, 2):
                    for b in range(-1, 2):
                        for k in range(3): D[(i0+a, j0+b, kg+k)] = H3_("#eceae6")
        # 停车场东边的白顶长棚由 16 模块做，这里不重复
        bx, by = -7.0, -168.0                                                                                       # 湖面上的白色太阳能清洁船，四角黄色 [V08 t4、t13、t17]；停的位置按 t13 估
        if E_inbox(bx, by, 6):
            i0, j0, kw = int((bx-X0)/sc), int((by-Y0)/sc), int(round((LAKE_WK-0.5)/sc))
            for a in range(-8, 9):
                for b in range(-5, 6):
                    D[(i0+a, j0+b, kw)] = H3_("#eef1f4")
                    if abs(a) <= 5 and abs(b) <= 3: D[(i0+a, j0+b, kw+1)] = H3_("#33466a")
                    if abs(a) >= 7 and abs(b) >= 4: D[(i0+a, j0+b, kw+1)] = D[(i0+a, j0+b, kw+2)] = H3_("#e8c12c")
        fine_mesh(D, sc, "中轴南端车辆小品")
        E_report("中轴南端"); del E_SKIP[:]; del E_NEARLOG[:]
    b51_build()
