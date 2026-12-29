# -*- coding: utf-8 -*-
"""地点模块：A、B 栋门前（东南侧）的篮球场。第四轮：路线改为低空飞过这里，所以补细节。
依据：参考帧 八食堂_东区大活_A-D栋/参考帧/V07_t185_东南俯瞰_篮球场.jpg（浅灰水泥地、青绿色篮架、北段一排蓝色球台、东侧绿篱）+ 卫星图 数据/sat_z19.jpg（场地四至、篮架位置、y≈127 一条东西向深色伸缩缝/排水沟）。
第六轮：改成高空俯拍后重新核对 V07_t185 放大、V08_t25、V09_t12：场地东缘是斜的；北段是两片小场（边线 + 南侧篮架）+ 东北角一排 5 张蓝色球台；西缘还有 3 个朝东的篮架；
北侧草地上一排双杠/单杠和一个白色鞍马；东侧绿篱沿斜向的路走，南半段绿篱内侧是一排小乔木。
凡写"估"的 = 素材量不出精确值。"""
if PHASE == "early":
    B44_X0, B44_X1, B44_Y0, B44_Y1 = 244.0, 286.5, 61.5, 150.0                # 水泥地四至（卫星图量）
    # 南段 4 片场（2 列 × 2 排，长轴南北）：篮架位置取自卫星图上的篮架影子 (255.5/274.5, 66/93/98/122)
    B44_COURTS = [(248.0, 263.0, 64.5, 94.5), (267.0, 282.0, 64.5, 94.5), (248.0, 263.0, 96.5, 124.5), (267.0, 282.0, 96.5, 124.5)]
    trees[:] = [t for t in trees if not (B44_X0 <= t[0] <= B44_X1 and B44_Y0 <= t[1] <= B44_Y1)]
    def b44_paint(s, n1, n2):
        i0 = max(0, int((240-X0)/s)); i1 = min(n1, int((292-X0)/s)); j0 = max(0, int((58-Y0)/s)); j1 = min(n2, int((153-Y0)/s))
        if i0 >= i1 or j0 >= j1: return None
        XX, YY = np.meshgrid(X0+(np.arange(i0, i1)+0.5)*s, Y0+(np.arange(j0, j1)+0.5)*s, indexing="ij")
        CL = np.zeros(XX.shape + (3,), np.float32); CM = np.zeros(XX.shape, bool)
        def paint(m_, h_): CL[m_] = hexc(h_); CM[m_] = True
        b44_e = np.where(YY > 124, 281.5+(149.5-YY)*0.2, np.where(YY > 107, 286.5, 285.0))            # 东缘（卫星图）：北端 281.5，向南斜到 286.5，y<107 收到 285
        b44_in = (XX >= B44_X0) & (XX <= b44_e) & (YY >= B44_Y0) & (YY <= B44_Y1); paint(b44_in, "#cfc8b8")          # 浅灰水泥地 [V07_t185、卫星图]
        paint(b44_in & (np.abs(YY-127.0-(265-XX)*0.03) < 0.8), "#8f897c")                 # 东西向深色缝 [卫星图 y≈127；V07_t185 里同一条深色带]
        if s < 1:
            for x0_, x1_, y0_, y1_ in B44_COURTS:                              # 画线：V07_t185 能看到淡淡的边线、中圈、三分弧；这里画边线/中线/中圈/限制区
                xc, yc = (x0_+x1_)/2, (y0_+y1_)/2; ins = (XX >= x0_) & (XX <= x1_) & (YY >= y0_) & (YY <= y1_)
                ln = (XX < x0_+0.5) | (XX > x1_-0.5) | (YY < y0_+0.5) | (YY > y1_-0.5) | (np.abs(YY-yc) < 0.25) | (np.abs(np.hypot(XX-xc, YY-yc)-1.8) < 0.3)
                for ye, sg in ((y0_, 1), (y1_, -1)):
                    dd = (YY-ye)*sg; ln |= (np.abs(XX-xc) < 2.7) & (dd < 5.8) & ((np.abs(np.abs(XX-xc)-2.45) < 0.25) | (np.abs(dd-5.55) < 0.25))
                    ln |= (np.abs(np.hypot(XX-xc, dd-1.6)-6.6) < 0.25) & (dd > 0)                    # 三分弧
                paint(ins & ln, "#eeeeea")
            for x0_, x1_ in ((245.5, 258.0), (259.5, 272.0)):                  # 北段两片小场的边线、中线 [V07_t185 放大：缝以北能看到两组长方形白线；尺寸按画面比例估]
                ins = (XX >= x0_) & (XX <= x1_) & (YY >= 129.0) & (YY <= 147.5)
                paint(ins & ((XX < x0_+0.5) | (XX > x1_-0.5) | (YY < 129.5) | (YY > 147.0) | (np.abs(YY-138.25) < 0.25) | (np.abs(YY-133.25) < 0.25) | (np.abs(YY-143.25) < 0.25)), "#eeeeea")
        return slice(i0, i1), slice(j0, j1), CL, CM

if PHASE == "ground":
    b44_r = b44_paint(1.0, NX, NY)
    if b44_r: COL[b44_r[0], b44_r[1]][b44_r[3]] = b44_r[2][b44_r[3]]
    b44_i0, b44_i1, b44_j0, b44_j1 = int(243-X0), int(288-X0), int(60-Y0), int(151-Y0)     # 整块水泥地是平的：取同一高度（中位数）
    if b44_i0 >= 0 and b44_j0 >= 0 and b44_i1 < NX and b44_j1 < NY: G[b44_i0:b44_i1, b44_j0:b44_j1] = int(np.median(G[b44_i0:b44_i1, b44_j0:b44_j1]))

if PHASE == "ground05":
    b44_r = b44_paint(0.5, NX*2, NY*2)
    if b44_r: COL05[b44_r[0], b44_r[1]][b44_r[3]] = b44_r[2][b44_r[3]]

if PHASE == "fine":
    def b44_fine():
        s = 0.5; D = {}; K = lambda z: int(round(z/0.5)); cell = lambda x, y: (int(math.floor((x-X0)/0.5)), int(math.floor((y-Y0)/0.5)))
        inr = lambda x, y: 2 <= x-X0 < NX-2 and 2 <= y-Y0 < NY-2
        rt = random.Random(44)
        # ---- 篮架：青绿色立柱 + 伸臂 + 白篮板 [V07_t185：青绿色架子，每片场两端各一个] ----
        for x0_, x1_, y0_, y1_ in B44_COURTS:
            xc = (x0_+x1_)/2
            for ye, sg in ((y0_, 1), (y1_, -1)):
                if not inr(xc, ye): continue
                i0, j0 = cell(xc, ye-sg*0.6); kg = K(ground_top(xc, ye))
                for k in range(K(3.0)): D[(i0, j0, kg+k)] = H3("#2a9d8f")
                for q in (1, 2): D[(i0, j0+sg*q, kg+K(3.0)-1)] = H3("#2a9d8f")
                for a in (-1, 0, 1):
                    for k in (K(3.0)-1, K(3.0), K(3.0)+1): D[(i0+a, j0+sg*3, kg+k)] = H3("#f0f0f0")
        def hoop(x, y, dx, dy, col):                                             # 单个篮架：底座在 (x, y)，伸臂朝 (dx, dy)
            if not inr(x, y): return
            i0, j0 = cell(x, y); kg = K(ground_top(x, y))
            for a in (-1, 0, 1):
                for b in (-1, 0, 1): D[(i0+a, j0+b, kg)] = H3(col)
            for k in range(K(3.0)): D[(i0, j0, kg+k)] = H3(col)
            for q in (1, 2): D[(i0+dx*q, j0+dy*q, kg+K(3.0)-1)] = H3(col)
            for a in (-1, 0, 1):
                for k in (5, 6, 7): D[(i0+dx*3+a*abs(dy), j0+dy*3+a*abs(dx), kg+k)] = H3("#f0f0f0")
        # ---- 场地西缘 3 个朝东的篮架 [V07_t185 放大]；北段：西北角 1 个朝南、缝边 2 个朝北 [V07_t185 放大；卫星 (251.5,134)(264,133)]；位置按卫星图和画面比例定，±2 m ----
        for x, y, dx, dy, c in ((244.8, 83.0, 1, 0, "#2a9d8f"), (244.8, 88.5, 1, 0, "#2a9d8f"), (244.8, 110.0, 1, 0, "#2a9d8f"), (251.7, 149.0, 0, -1, "#2a9d8f"), (251.7, 128.5, 0, 1, "#7fa9c9"), (265.7, 128.5, 0, 1, "#7fa9c9")): hoop(x, y, dx, dy, c)
        # ---- 东北角一排 5 张蓝色球台，东西向排开、台面长边南北向 [V07_t185 放大、V08_t25、V09_t12] ----
        for q in range(5):
            x, y = 263.5+q*4.1, 144.5
            if not inr(x, y): continue
            i0, j0 = cell(x, y); kg = K(ground_top(x, y))
            for a in range(-1, 2):
                for b in range(-2, 3): D[(i0+a, j0+b, kg+1)] = H3("#2f6fd0") if b else H3("#dfe6ee")
            for a, b in ((-1, -2), (1, -2), (-1, 2), (1, 2)): D[(i0+a, j0+b, kg)] = H3("#555555")
        # ---- 球场北侧草地上的一排器械：4 副双杠、若干单杠、1 个白色鞍马 [V07_t185 放大、V09_t12] ----
        zt = lambda x, y: int(Z2[int((x-X0)*2), int((y-Y0)*2)])
        W_ = H3("#dfe3e4")
        for x in (248.0, 251.5, 255.0, 258.5):
            if not inr(x, 153.5): continue
            i0, j0 = cell(x, 153.5); kg = zt(x, 153.5)
            for a in (0, 2):
                for b in range(-2, 3): D[(i0+a, j0+b, kg+3)] = W_
                for b in (-2, 2):
                    for k in range(3): D[(i0+a, j0+b, kg+k)] = W_
        for x in (263.0, 267.0, 275.0, 279.0):
            if not inr(x, 153.5): continue
            i0, j0 = cell(x, 153.5); kg = zt(x, 153.5)
            for a in range(4): D[(i0+a, j0, kg+4)] = W_
            for k in range(4): D[(i0, j0, kg+k)] = W_; D[(i0+3, j0, kg+k)] = W_
        if inr(271, 153.5):
            i0, j0 = cell(271, 153.5); kg = zt(271, 153.5)
            for a in range(4):
                for b in (0, 1): D[(i0+a, j0+b, kg+1)] = H3("#f2f2f0")
            D[(i0, j0, kg)] = D[(i0+3, j0, kg)] = W_
        # ---- 东侧绿篱：沿斜向的路从 (283.5,150) 到 (293,100)，高约 2.5 m [V08_t25、V07_t185 右下、V09_t12；卫星]；南半段内侧 x 285–290 一排黄绿色小乔木 [V08_t25；卫星] ----
        def leaf(c0):
            c = hexc(c0); sh = rt.choice((0.8, 0.92, 1.0, 1.1)); return (c[0]*sh, c[1]*sh, c[2]*sh, 0)
        n_ = 240
        for q in range(n_+1):
            y = 150.0-50.0*q/n_; xc = 283.5+(150.0-y)*0.19
            for a in range(-2, 3):
                x = xc+a*0.5
                if not inr(x, y): continue
                i0, j0 = cell(x, y); kg = zt(x, y)
                for k in range(-1, 5):
                    if rt.random() > 0.04: D.setdefault((i0, j0, kg+k), leaf("#3a8033"))
        for q in range(9):
            x, y = 287.3+rt.uniform(-.4, .4), 63.5+q*4.9
            if not inr(x-3, y-3): continue
            i0, j0 = cell(x, y); kg = zt(x, y); hh = 10+rt.choice((-1, 0, 1))
            for k in range(-1, hh-2): D[(i0, j0, kg+k)] = (0.12, 0.07, 0.035, 0)
            for a in range(-5, 6):
                for b in range(-5, 6):
                    for c in range(-4, 5):
                        if (a*a+b*b)/27.0+c*c/17.0 <= 1 and rt.random() > 0.08: D.setdefault((i0+a, j0+b, kg+hh-3+c), leaf("#6f9f38"))
        # 场地南侧草地上的红叶树在 45_AB栋南侧道路与岩壁.py
        fine_mesh(D, s, "AB栋篮球场")
    b44_fine()
