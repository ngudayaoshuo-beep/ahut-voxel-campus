# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。第六轮新增（C 组，按成片机位逐帧核对后补）。
东南门内外的地面画线、灯杆标牌；门内大道外缘的修剪球；东池北岸和东岸的草坪、沿岸小路。
依据：V09 t0/t2/t3、V03 t21/t24、V11 t4、V08 t37/t38、卫星图。"""
if PHASE == "early":
    C18_LAWN = [(372, -243), (377, -230), (440, -262), (436, -270), (424, -300), (416, -322), (406, -322), (402, -303), (396, -292), (394, -280), (400, -268), (396, -258), (384, -254), (374, -255)]   # 东池北岸、东岸的草坪和树下绿地 [V03 t24、V08 t38 右侧、卫星图]
    C18_LAWN2 = [(459, -291), (466, -288), (484, -287), (500, -282), (506, -290), (496, -345), (464, -345), (462, -330), (456, -315), (452, -303)]                                                   # 大道东侧、环路南的草坪 [V03 t24 右侧、V11 t4 右上、卫星图]
    C18_PATHS = [([(375, -255), (384, -255), (393, -258), (400, -264), (403, -271), (400, -280), (396, -288), (398, -297), (401, -303)], 2.2), ([(402, -263), (418, -262), (433, -261)], 1.8), ([(366, -262), (362, -268), (356, -276)], 2.0)]   # 沿岸弯曲小路 [V08 t38 右下、卫星图]
    C18_TREES = [(408, -285, 0), (416, -291, 0), (410, -300, 0), (413, -312, 0), (408, -319, 1), (427, -268, 0), (428, -277, 1), (412, -269, 1), (407, -245, 0), (398, -238, 0), (380, -243, 1), (386, -236, 0), (424, -252, 0), (419, -246, 0), (430, -256, 0), (404, -292, 1), (416, -280, 1),
                 (468, -305, 0), (476, -312, 0), (469, -319, 0), (481, -308, 0), (466, -331, 0), (478, -327, 0), (488, -316, 0), (493, -301, 0), (486, -336, 0)]   # 单株位置按卫星图树冠点取 [V03 t24 两侧大树、V08 t38 右侧]
    for x_, y_, k_ in C18_TREES:
        if not any((t[0]-x_)**2+(t[1]-y_)**2 < 16 for t in trees): trees.append([float(x_), float(y_), k_])
    def c18_in(x, y, poly):
        c = False
        for q in range(len(poly)):
            (x1, y1), (x2, y2) = poly[q], poly[(q+1) % len(poly)]
            if (y1 > y) != (y2 > y) and x < x1+(y-y1)*(x2-x1)/(y2-y1): c = not c
        return c
    def c18_ds(x, y, a, b):
        dx, dy = b[0]-a[0], b[1]-a[1]; t = min(1, max(0, ((x-a[0])*dx+(y-a[1])*dy)/((dx*dx+dy*dy) or 1e-9))); return math.hypot(x-a[0]-t*dx, y-a[1]-t*dy)
    def c18_green(C_, WT, s, n1, n2):
        for i in range(max(0, int((354-X0)/s)), min(n1, int((508-X0)/s))):
            for j in range(max(0, int((-347-Y0)/s)), min(n2, int((-228-Y0)/s))):
                if WT[i, j]: continue
                x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s
                if any(min(c18_ds(x, y, L_[q], L_[q+1]) for q in range(len(L_)-1)) < w_/2 for L_, w_ in C18_PATHS): C_[i, j] = hexc("#cfc6b8")
                elif c18_in(x, y, C18_LAWN) or c18_in(x, y, C18_LAWN2): C_[i, j] = hexc("#4f8a34")

if PHASE == "ground": c18_green(COL, WATER, 1.0, NX, NY)

if PHASE == "ground05":
    def c18_marks():
        c18_green(COL05, MAT05 == 2, 0.5, NX*2, NY*2)
        if "GT_P" not in globals(): return
        W_, Y_, K_ = "#eeeeea", "#d9b53a", "#2b2b2b"
        def put(x, y, c):
            i, j = int(math.floor((x-X0)/0.5)), int(math.floor((y-Y0)/0.5))
            if inb2(i, j) and MAT05[i, j] != 2: COL05[i, j] = hexc(c)
        def line(p, q, c, dash=0.0, alt=None):
            n = int(math.hypot(q[0]-p[0], q[1]-p[1])/0.25)+1
            for e in range(n+1):
                on = not dash or (e*0.25) % (2*dash) < dash
                if on or alt: put(p[0]+(q[0]-p[0])*e/n, p[1]+(q[1]-p[1])*e/n, c if on else alt)
        tb_ = GT_L*0.5+1.4
        # 花坛南面的黄色网格禁停区：上边一道横线、下面交叉斜线，约 24×9 m [V09 t0 正面；范围用卫星图上发黄的一块定]
        f0, f1 = 28.0, 37.0; ta_, tz_ = tb_-12.0, tb_+12.0
        for a_, b_ in ((GT_P(ta_, f0), GT_P(tz_, f0)), (GT_P(tz_, f0), GT_P(tz_, f1)), (GT_P(tz_, f1), GT_P(ta_, f1)), (GT_P(ta_, f1), GT_P(ta_, f0))): line(a_, b_, Y_)
        for q in range(-2, 6):
            for sg in (1, -1):
                pts = []
                for e in range(37):
                    f_ = f0+(f1-f0)*e/36; t_ = ta_+q*4.8+(f_-f0)*1.5 if sg > 0 else tz_-q*4.8-(f_-f0)*1.5
                    if ta_ <= t_ <= tz_: put(*GT_P(t_, f_), Y_)
        for sg in (-1, 1):                                                       # 车道外侧白线从门口向外绕过花坛的弧线 [V03 t21、V09 t0/t3]
            pr = GT_P(tb_+sg*5.2, 8.0)
            for e in range(1, 25):
                u = e/24.0; nx_ = GT_P(tb_+sg*(5.2+10.5*math.sin(u*math.pi/2)), 8.0+18.0*u); line(pr, nx_, W_); pr = nx_
        for a_, b_ in ((0.5, tb_-5.6), (tb_-4.8, tb_-1.8), (tb_+1.8, tb_+4.8), (tb_+5.6, GT_L-0.5)):                # 门线外的黄黑相间减速带 [V03 t21]
            line(GT_P(a_, 4.0), GT_P(b_, 4.0), Y_, 1.0, K_)
        p, q = (332.5, -475.5), (377.5, -497.5); L_ = math.hypot(q[0]-p[0], q[1]-p[1]); ux, uy = (q[0]-p[0])/L_, (q[1]-p[1])/L_       # 门外马路边的人行横道：约 50×3 m [卫星图]
        for e in range(int(L_*4)):
            for o in range(-6, 7):
                if (e*0.25) % 2.5 < 1.25: put(p[0]+ux*e*0.25-uy*o*0.25, p[1]+uy*e*0.25+ux*o*0.25, W_)
    c18_marks()

if PHASE == "fine":
    def c18_fine():
        s = 0.5; D = {}; K = lambda z: int(round(z/s))
        def ok(x, y): return 3 <= x-X0 < NX-3 and 3 <= y-Y0 < NY-3
        def ij(x, y): return int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s))
        # 下面两组镜头经过时只有十几米远，用 0.2 m 格
        N_ = {}; c_ = 0.2
        def nb(x, y, x0, x1, y0, y1, z0, z1, col):
            i, j = int(math.floor((x-X0)/c_)), int(math.floor((y-Y0)/c_)); kg = int(round(ground_top(x, y)/c_)); r = lambda v: int(round(v/c_))
            for p in range(r(x0), r(x1)):
                for e in range(r(y0), r(y1)):
                    for k in range(r(z0), r(z1)): N_[(i+p, j+e, kg+k)] = H3(col)
        # ---- 门内两侧：白色单臂路灯（约 8 m）、灯杆上的白色竖牌、矮的蓝白标牌 [V09 t2/t3、V03 t21] 位置按画面相对关系估 ----
        for x, y, dx, brd in ((353.5, -436.0, 1, "#f1f1ee"), (365.5, -399.5, 1, "#f1f1ee"), (400.0, -421.0, -1, "#f1f1ee"), (403.5, -402.0, -1, "#c23a34")):      # 东侧远处一根挂红旗 [V03 t21]
            if not ok(x, y): continue
            nb(x, y, 0, 0.2, 0, 0.2, 0, 8.0, "#d9dbdd"); nb(x, y, min(0, dx*2.0), max(0.2, dx*2.0), 0, 0.2, 7.8, 8.0, "#e8e8e6"); nb(x, y, -0.6, 0.8, -0.2, 0, 2.0, 3.8, brd)
        for x, y in ((354.5, -427.0), (398.5, -433.0)):
            if ok(x, y): nb(x, y, 0, 0.2, 0, 0.2, 0, 1.4, "#8f979f"); nb(x, y, -0.4, 0.6, 0, 0.2, 1.4, 2.6, "#2f62b8")
        # ---- 门内西侧路边一排共享单车 [V03 t21 左侧]：两个轮子 + 车架 + 车把车座 ----
        for q in range(30):
            x, y = 352.5+q*0.31, -433.0+q*0.73
            if not ok(x, y): continue
            c = "#2fb3a4" if q % 5 < 3 else ("#3f7fc0" if q % 5 == 3 else "#3a3f45")
            nb(x, y, -0.8, -0.2, 0, 0.2, 0, 0.6, "#24272b"); nb(x, y, 0.4, 1.0, 0, 0.2, 0, 0.6, "#24272b"); nb(x, y, -0.4, 0.6, 0, 0.2, 0.4, 0.6, c); nb(x, y, -0.4, -0.2, 0, 0.2, 0.6, 1.0, c); nb(x, y, 0.4, 0.6, -0.2, 0.4, 0.8, 1.0, "#24272b"); nb(x, y, 0.4, 0.6, 0, 0.2, 0.6, 0.8, c)
        fine_mesh(N_, c_, "门内灯牌单车")
        # ---- 大道两侧车道外缘：一个接一个的修剪球，间距约 6.5 m、直径约 1.8 m [V11 t4 两侧、V03 t24] ----
        ax = (0.40, 0.917); c0 = (407.5, -370.0); r_ = 0.95
        for q in range(14):
            for o in (-13.2, 13.2):
                x, y = c0[0]+ax[0]*(q*6.5-12)+ax[1]*o, c0[1]+ax[1]*(q*6.5-12)-ax[0]*o
                if not ok(x, y) or math.hypot(x-424.0, y+332.5) < 9: continue
                i, j = ij(x, y); kg = K(ground_top(x, y))
                for p in range(-2, 3):
                    for e in range(-2, 3):
                        for k in range(4):
                            if (p*s)**2+(e*s)**2+((k-1)*s)**2 <= r_*r_+0.1: D[(i+p, j+e, kg+k)] = H3("#2f5f2c") if (p+e+k) % 3 else H3("#3d7034")
        fine_mesh(D, s, "大道修剪球")
    c18_fine()
