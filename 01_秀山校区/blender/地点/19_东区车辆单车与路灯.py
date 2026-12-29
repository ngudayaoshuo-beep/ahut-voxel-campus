# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。第六轮新增（C 组）。
东半区俯拍时看得见的地面小物：停着的汽车、共享单车停放带、单车棚、路灯。位置由正俯视帧 V07 t41.5 按地面比例 4.1 px/m（以内庭圆花池中心 (486,-198) 对齐）换算，
或由 V08 t38/t41/t44 与卫星图的相对关系估；车是流动的，数量和位置取"画面里那一刻"的样子。"""
if PHASE == "early":
    C19_U = (0.897, -0.441); C19_V = (0.441, 0.897)
    def c19_xy(a, b): return a*C19_U[0]+b*C19_V[0], a*C19_U[1]+b*C19_V[1]
    def c19_px(px, py): return c19_xy(523.3+(px-651)/4.1, 36.7+(347-py)/4.1)     # V07 t41.5（1280×720）像素 → 本地米
    C19_CARCOL = ("#eef0f2", "#eef0f2", "#23272e", "#d9dcdf", "#eef0f2", "#3b5f92", "#2a2d33", "#b9bdc2")
    C19_CARS = []                                                              # (x, y, 朝向角度, 颜色)
    for q, (px, py, an) in enumerate(((595, 650, 64), (617, 650, 64), (628, 650, 64), (647, 650, 64), (667, 648, 64), (689, 648, 64), (658, 626, 64), (699, 626, 64), (741, 581, -5), (750, 602, -5), (755, 613, -5))):   # 南广场 11 辆 [V07 t41.5]
        C19_CARS.append(c19_px(px, py) + (an, C19_CARCOL[q % 8]))
    for q, (px, py, an) in enumerate(((388, 30, 40), (353, 66, 5), (366, 80, 5), (370, 90, 5), (785, 75, -55), (800, 82, -50), (889, 152, -70), (966, 290, -26))):   # 来路南端西侧 4 辆、弧楼北侧和东侧环路边 [V07 t41.5]
        C19_CARS.append(c19_px(px, py) + (an, C19_CARCOL[(q+2) % 8]))
    C19_CARS += [(571.5, -157.5, 20, "#23272e"), (570.5, -143.0, 70, "#23272e"), (574.5, -141.6, 70, "#eef0f2"), (578.5, -140.2, 70, "#eef0f2"), (592.5, -150.0, 70, "#eef0f2"), (590.0, -157.5, 70, "#2a2d33")]   # 老体育馆前停车场 [V08 t37/t38/t44]
    C19_CARS += [(557.5, -211.0, 80, "#5f9ad0"), (555.0, -165.0, 60, "#eef0f2"), (552.5, -168.5, 60, "#eef0f2")]                                                   # 弧楼东侧 [V08 t44]
    C19_CARS += [(383.5, -472.5, -60, "#eef0f2"), (383.0, -467.0, -60, "#2a2d33")]   # 东南门外东侧路边 [V10 t2、卫星图]
    C19_CARS += [(205.3-0.75*q, -323.0-2.8*q, 15, ("#eef0f2", "#23272e", "#eef0f2", "#b9bdc2", "#eef0f2", "#a33a36")[q % 6]) for q in range(8)]   # 艺设楼东侧停车场 8 辆 [V07 t190、卫星图]
    C19_CARS += [(212.5, -243.0-2.9*q, 0, "#eef0f2" if q % 3 else "#5a6068") for q in range(8)]      # 逸夫楼东侧停车场一排 [卫星图]
    C19_CARS += [(447.5, -66.0, 102, "#eef0f2"), (451.0, -83.0, 102, "#2a2d33"), (437.5, -74.0, 12, "#2a2d33")]                                                     # 北侧来路 [V08 t38、V11 t3]

if PHASE == "fine":
    def c19_fine():
        s = 0.5; D = {}; CD = {}; K = lambda z: int(round(z/0.5)); inr = lambda x, y: 3 <= x-X0 < NX-3 and 3 <= y-Y0 < NY-3
        def car(x, y, an, col):                                                # 汽车 4.5×1.8×1.5 m：车身 2 格高、深色车窗座舱
            if not inr(x, y): return
            ca, sa = math.cos(math.radians(an)), math.sin(math.radians(an)); kg = K(ground_top(x, y)); body = H3(col); gl = H3("#1b2430", 1)
            c_ = 0.2; i0, j0 = int((x-X0)/c_), int((y-Y0)/c_); kg = int(round(ground_top(x, y)/c_))
            for i in range(i0-13, i0+14):
                for j in range(j0-13, j0+14):
                    dx, dy = X0+(i+0.5)*c_-x, Y0+(j+0.5)*c_-y; u, v = dx*ca+dy*sa, -dx*sa+dy*ca
                    if abs(u) > 2.25 or abs(v) > 0.92: continue
                    for k in range(8):
                        z = (k+0.5)*c_
                        if z < 0.3: c = H3("#16181b") if 1.0 < abs(u) < 1.75 and abs(v) > 0.6 else None
                        elif z < 0.9: c = body
                        elif z < 1.4: c = gl if -1.7 <= u <= 0.9 and abs(v) < 0.85 else None
                        else: c = body if -1.3 <= u <= 0.4 and abs(v) < 0.75 else None
                        if c: CD[(i, j, kg+k)] = c
        for c in C19_CARS: car(*c)
        # ---- 共享单车（青绿色为主、夹杂深色私人单车）：弧楼北端外、红砖步道两侧成排 [V07 t41.5 左上、V08 t38 右下、V11 t1]；草坪岛外沿一圈 [同上] ----
        def bike(x, y, tx, ty, q):
            if not inr(x, y): return
            kg = K(ground_top(x, y)); r = (q*7919) % 10; c = H3("#2fb3a4") if r < 6 else (H3("#2b2e33") if r < 8 else H3("#3f7fc0"))
            for t in (-0.5, 0.0, 0.5):
                i, j = int(math.floor((x+tx*t-X0)/s)), int(math.floor((y+ty*t-Y0)/s)); D[(i, j, kg)] = H3("#24272b") if t else c
                if t >= 0: D[(i, j, kg+1)] = c
        n = 0
        for b_ in (77.0, 80.5, 84.0, 87.5, 91.0):
            a_ = 438.0 + (b_-77)*0.6
            while a_ < 474.0:
                if not (454.0 < a_ < 460.0) and (a_ < 459 or b_ > 82) and (n*37) % 11 < 9: bike(*c19_xy(a_, b_), C19_V[0], C19_V[1], n)
                a_ += 1.0; n += 1
        for q in range(0, 34):
            az = math.radians(1.0+q*0.5); bike(486+82.0*math.sin(az), -198+82.0*math.cos(az), math.sin(az), math.cos(az), q+500)
        for q in range(16):
            r_ = 69.0+q*0.8; az = math.radians(-0.2); bike(486+r_*math.sin(az), -198+r_*math.cos(az), 1, 0, q+700)
        for q in range(26): bike(*c19_xy(490.6+(25.0-q)*0.32, -15.0-1.0*q), 0.9, -0.44, q+900)       # 南广场西边沿一排单车 [V07 t41.5]
        # ---- 教一北墙外的单车棚：白色拱顶，两段连着、共约 28×4 m [V07 t41.5 上缘、V08 t37 左下] ----
        for i in range(int((420-X0)/s), int((455-X0)/s)):
            for j in range(int((-150-Y0)/s), int((-115-Y0)/s)):
                x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s; a, b = x*C19_U[0]+y*C19_U[1], x*C19_V[0]+y*C19_V[1]
                if 426.0 <= a < 454.0 and 69.3 <= b < 73.3 and not 439.7 <= a < 440.2 and inr(x, y):
                    e = abs(b-71.3); kg = K(ground_top(x, y)); D[(i, j, kg+K(3.0)-(1 if e > 1.4 else 0))] = H3("#e9e7e2")
                    if (a-426.0) % 4.5 < 0.5 and e > 1.5:
                        for k in range(K(2.5)): D[(i, j, kg+k)] = H3("#c9ccd0")
        # ---- 环路和南广场边的白色单臂路灯 [V03 t28、V08 t41/t44、V10 t44]：高约 8 m，间距约 28 m 为估 ----
        lam = [(486+83.0*math.sin(math.radians(a_)), -198+83.0*math.cos(math.radians(a_)), a_) for a_ in (32, 52, 72, 92, 112, 132, 150)] + [c19_xy(491.0, -40.0) + (200,), c19_xy(553.0, -22.0) + (260,)]
        for x, y, a_ in lam:
            if not inr(x, y): continue
            i, j = int((x-X0)/s), int((y-Y0)/s); kg = K(ground_top(x, y))
            for k in range(K(8.0)): D[(i, j, kg+k)] = H3("#e8e8e6")
            for p in range(5): D[(i+int(round(p*math.sin(math.radians(a_)))), j+int(round(p*math.cos(math.radians(a_)))), kg+K(8.0))] = H3("#e8e8e6")
        fine_mesh(D, s, "东区单车棚灯"); fine_mesh(CD, 0.2, "东区停放车辆")
    c19_fine()
