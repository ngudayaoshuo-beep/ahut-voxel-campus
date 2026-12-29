# -*- coding: utf-8 -*-
"""总装补充：水泥球场两侧、泳池西侧、小房南侧到山脚路之间的林带。依据：Google z20（x −36..60、y −365..−219 一片深色香樟带和杂木林）。只补树，不动别人的东西。"""
if PHASE == "early":
    def T4_in(P, x, y):
        c = False; n = len(P)
        for a in range(n):
            (x1, y1), (x2, y2) = P[a], P[a-1]
            if (y1 > y) != (y2 > y) and x < (x2-x1)*(y-y1)/(y2-y1)+x1: c = not c
        return c
    T4_r = random.Random(441)
    T4_b = [[p[:2] for p in b["poly"]] for b in sd["buildings"] if b.get("poly") and any(-60 < p[0] < 80 and -380 < p[1] < -200 for p in b["poly"])]
    def T4_free(x, y):
        return not any(T4_in(P, x+a, y+b) for P in T4_b for a, b in ((0, 0), (2.6, 0), (-2.6, 0), (0, 2.6), (0, -2.6))) and not any((t[0]-x)**2+(t[1]-y)**2 < 13 for t in trees)
    T4_n = len(trees)
    for P, st, kinds in (([(-35.5, -345), (-28.5, -345), (-28, -219), (-35.5, -219)], 4.6, (5, 5, 0)),
                         ([(7, -262), (21, -262), (21, -222), (7, -222)], 4.8, (5, 5, 0)),
                         ([(29, -303), (43, -303), (43, -246), (29, -246)], 4.8, (5, 5, 0)),
                         ([(-14, -322), (1, -322), (5, -301), (25, -301), (58, -302), (58, -307), (35, -316), (18, -330), (5, -347), (-3, -362), (-14, -345)], 5.0, (0, 1, 5, 1))):
        xs, ys = [p[0] for p in P], [p[1] for p in P]; y = min(ys)
        while y <= max(ys):
            x = min(xs)
            while x <= max(xs):
                a, b = x+T4_r.uniform(-1.2, 1.2), y+T4_r.uniform(-1.2, 1.2)
                if T4_in(P, a, b) and T4_free(a, b): trees.append((a, b, T4_r.choice(kinds)))
                x += st
            y += st
    print("[44] 林带补树", len(trees)-T4_n, "棵；避让楼", len(T4_b))
if PHASE == "ground05":
    T4_s = S1[int(-32-X0):int(12-X0), int(-146-Y0):int(-79-Y0)]; print("[44] 篮球场地面高 %.2f…%.2f（场面 %.2f）" % (T4_s.min(), T4_s.max(), D4BZ))
if PHASE == "fine":                                                         # 1# 与研究生公寓之间一排高水杉，高过屋檐 [V02_t1.5]
    T4_T = {}; T4_q = random.Random(77)
    def T4_c(x, y, H_, R_):                                                  # 饱满的长圆锥，一层层枝团（公用 4 号树放高后像竹竿）
        i0, j0 = int(math.floor((x-X0)/.5)), int(math.floor((y-Y0)/.5)); kg = int(math.floor((ground_top(x, y)-.5)/.5)); n = int(H_/.5); br = T4_q.uniform(.86, 1.12); ph = T4_q.uniform(0, 6.28)
        for k in range(int(n*.7)): T4_T[(i0, j0, kg+k)] = (.17, .085, .045, 0)
        for k in range(7, n+1):
            f = 1-(k-7)/(n-7.); r = max(.9, R_/.5*f**.72*(1.0, 1.0, .9, .78)[k % 4]); m = int(r)+2
            for a in range(-m, m+1):
                for b in range(-m, m+1):
                    d = math.hypot(a, b); rr = r*(1+.13*math.sin(3*math.atan2(b, a)+ph+k*.55))
                    if d <= rr and (d > rr-2.2 or k > n-3):
                        g = br*T4_q.choice((.78, .9, 1., 1., 1.12))*(.62+.3*min(1, d/max(r, 1))+.18*k/n); T4_T.setdefault((i0+a, j0+b, kg+k), (.085*g, .27*g, .05*g, 0))
    for q in range(13): T4_c(222+58*q/12+T4_q.uniform(-.6, .6), -190+24*q/12+T4_q.uniform(-.6, .6), T4_q.uniform(22, 25.5), T4_q.uniform(2.6, 3.1))
    fine_mesh(T4_T, 0.5, "一号楼北水杉")
