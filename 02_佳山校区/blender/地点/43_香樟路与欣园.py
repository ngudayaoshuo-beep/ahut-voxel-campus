# -*- coding: utf-8 -*-
"""D 区之四：香樟路/欣园路 R05、砺山路 R07、教一北路东段 R08、南星路东段 R04（x≤50）、继教西路 R21 与停车带、校医院东路 R30、公法楼东坡道 R31，欣园小游园，水泥球场 L06 及旧场 L06b/c，36 栋 N10。需要先运行 40_（共用工具 d4_*）。
依据：数据/校内量测_v2.json 道路中线、宽度、斑马线 Z07–Z13；影像 google_z20；V02 t42–62（香樟路、围网、水泥球场）；网上素材/生活区 香樟大道、生活区道路（t60、t78）、水泥球场（搜狐014/044/045/054、t27、t1556）；网友实拍_20190811 66–71（36 栋）。
线位改动（都在量测误差内，依据影像上看得见的斑马线和路面）：R07 在转角以东整体南移 3–5 m（Z12、Z10、Z08 三条斑马线的中点就是路中线）；R04 西段南移约 4 m（量测 ±3 m；让出塑胶篮球场东南网门前的红砖路）；R21 在成教楼西侧西移约 3 m（避开成教楼楼脚）。
道路做法：默认流程先涂底色，这里再贴一层沿中线的精确路面、标线、路缘、砖路肩，盖住锯齿边。"""
D4R = {
 "R05": ([(-44.4, -345), (-42.6, -192), (-44.4, -110), (-45.5, -10), (-44.4, 89.8), (-41.8, 126), (-42.2, 150), (-44.5, 198)], 7.0),
 "R07": ([(-41.9, 124), (-31, 109), (-24.2, 97), (-9.5, 69), (-.5, 47.9), (4.4, 37.9), (13.2, 19.5), (21.6, 3.2), (31.6, -16.3), (38.4, -31), (44.2, -38.4), (52, -41.8), (66, -39.2), (83, -33), (101, -24.6), (120, -12.6), (130, -6)], 7.0),
 "R08": ([(-52, -46.1), (-45.5, -45.9), (-15, -43), (30, -39.6), (42, -37.8)], 7.0),
 "R04": ([(-42.6, -195), (-26, -177.5), (-6, -164.5), (10, -157.3), (22, -151.2), (37, -142.4), (46.7, -134.5), (56, -126.2)], 6.0),
 "R21": ([(41, -39), (36, -48), (30.6, -58), (28.8, -68), (29.6, -80), (36.8, -96), (43.6, -112), (47, -124), (47.4, -134)], 6.0),
 "R30": ([(43, 84), (56, 58), (68, 36), (80, 20)], 3.5), "R31": ([(103, 31), (113, 13), (121.5, -.5), (125, -8)], 6.0)}
D4N10 = (19.4, -206.4, 33); D4L06 = [(-22, -187.4), (-4.2, -176.3), (29.5, -156.8), (41.6, -152.6), (47.4, -165.3), (50, -170.5), (20, -189), (11.6, -193.2), (0, -198), (2.1, -214.7), (2.6, -235.8), (1, -246), (9, -259.7), (10, -267.6), (-24.7, -267), (-25.8, -251.3), (-29.5, -235.5), (-28.4, -209.5), (-24.7, -202)]
D4GP = [[(-15, 10), (-28, 16), (-40.5, 18)], [(-15, 10), (-9, 24), (-1, 40)], [(-15, 10), (-2, 8), (11, 14)], [(-15, 10), (-12, -8), (-4, -24), (0, -38)], [(-15, 10), (-27, -4), (-40.5, -14)], [(-15, 10), (-23, 32), (-28, 58), (-30, 84), (-29, 100)]]     # 小游园放射小路（影像树缝里能见的浅色线 + 估）
def d4_smooth(L, n=2):
    for _ in range(n): L = [L[0]]+[q for a, b in zip(L[:-1], L[1:]) for q in ((a[0]*.75+b[0]*.25, a[1]*.75+b[1]*.25), (a[0]*.25+b[0]*.75, a[1]*.25+b[1]*.75))]+[L[-1]]
    return L
if PHASE == "early":
    for r in list(sd["roads"]):
        i_ = r.get("id")
        if i_ in ("R05", "R07", "R04", "R08") and not r.get("d4"):
            L_, w_ = D4R[i_]; o_ = [tuple(p) for p in r["line"]]; r["d4"] = 1
            if i_ == "R05": r["line"] = [(-44.7, 215)]+d4_smooth(L_[::-1])+[p for p in o_ if p[1] < -345.5]
            elif i_ == "R07": r["line"] = d4_smooth(L_)+[(143.6, 2.6)]+[p for p in o_ if p[0] > 150]
            elif i_ == "R04": r["line"] = d4_smooth(L_)+[p for p in o_ if p[0] > 60]
            else: r["line"] = [p for p in o_ if p[0] < -50]+d4_smooth(L_)
        elif i_ in ("R21", "R30", "R31"): r["line"] = d4_smooth(D4R[i_][0]); r["w"] = D4R[i_][1]
    for n_ in (9100010,): CUSTOM.add(n_); [CUSTOM.add((n_, q)) for q in range(6)]
    d4_notree([d4_w(D4N10, d4_rect(-1, 45, -14, 2)), D4L06, d4_rect(-30, -9, -291, -273), d4_rect(-4.5, 19, -289, -277), [(34, -40), (56, -46), (54, -53), (44, -56), (34, -62), (22, -62), (22, -84), (32, -84)]],
              [(d4_smooth(D4R["R05"][0]), 8.6), (d4_smooth(D4R["R07"][0]), 7.4), (d4_smooth(D4R["R08"][0]), 5.4), (d4_smooth(D4R["R04"][0]), 5.0), (d4_smooth(D4R["R21"][0]), 5.0), (D4R["R30"][0], 3.6), (D4R["R31"][0], 5)]+[(l_, 2.4) for l_ in D4GP]+[([(-15, 10), (-15.1, 10)], 9)])
if PHASE == "ground":
    for i_ in ("R30", "R31", "R08", "R21", "R04", "R05", "R07"): d4_grade(d4_smooth(D4R[i_][0]), D4R[i_][1]+(3.6 if i_ in ("R05", "R07") else 1), 3)
    flatten(d4_w(D4N10, d4_rect(-2, 45, -14, 2)), None, 4)
if PHASE == "ground05":
    d4_paint([(-33, -273), (16, -273), (16, -232), (14, -198), (52, -176), (54, -168), (43, -149), (28, -154), (-5, -173), (-24, -185), (-33, -208)], D4SHADE)
    d4_paint([(-40, -41), (32, -36), (30, -14), (20, 4), (3, 37), (-11, 68), (-26, 96), (-36, 110), (-40.5, 110)], D4SHADE); d4_paint([(-40, -50), (24, -46), (23, -61), (-40, -61.5)], D4SHADE)
    d4_paint([(-40, -199), (-24, -184), (-4, -171), (10, -164), (10, -166), (-4.2, -176), (-22, -187), (-25, -202), (-28.6, -209), (-30, -235), (-26, -251), (-25, -267), (-25, -345), (-40, -345)], D4SHADE)
    for i_, (L_, w_) in D4R.items():                                                   # 路面底下的格子也涂成路面色，贴层边缘不露草
        for x, y, a, s_ in d4_seg(d4_smooth(L_), .5):
            for q in range(1-int(w_), int(w_)): i2, j2 = int((x-math.sin(math.radians(a))*q*.5-X0)*2), int((y+math.cos(math.radians(a))*q*.5-Y0)*2); COL05[min(max(i2, 0), NX*2-1), min(max(j2, 0), NY*2-1)] = hexc("#5c5f62" if i_ not in ("R30", "R31") else "#b9b5aa")
    d4_paint([(35, -41.6), (46, -41.6), (55.8, -46), (53.6, -50), (45, -52.4), (39.6, -58), (30.4, -61.4), (29.6, -54)], "#5c5f62"); d4_paint([(-39.6, 139.6), (-39.6, 157.4), (-31.4, 162), (-25.6, 151.2), (-33.7, 141.6)], "#5f6265")
    d4_paint(d4_w(D4N10, d4_rect(-8, 50, -20, 16)), D4SHADE); d4_paint(d4_w(D4N10, d4_rect(-3, 48, 2.6, 12.6)), "#77797b"); 
if PHASE == "fine":
    D4RS = {k: (d4_smooth(L), w) for k, (L, w) in D4R.items()}; D4RX = dict(D4RS); D4RX["R06"] = ([(-120, 91.8), (-45, 91.7)], 8.1); D4RX["R14"] = ([(-44.4, -108.8), (-123.7, -111)], 5); D4RX["R01"] = ([(-120, -241.6), (-45, -241.6)], 6.1); D4RX["R17"] = ([(-120, -272.9), (-44.4, -272.7)], 5)
    D4GAP = [d4_w((-11.7, 151.1, 27), [(-40, 0), (-24, 0), (-24, 18), (-40, 18)]), d4_w((65, -6.6, 30.5), d4_rect(-10, 13.5, -30, -19)), d4_w((19.9, 40.4, 28), d4_rect(-16, -5, -19, 14)), d4_w((51.7, -78.1, 32), d4_rect(-13, 3.4, 15.4, 24)), [(34, -39.5), (43, -41), (57, -43.4), (58, -48), (53, -53), (44, -56), (33, -62), (26, -62), (27, -52)], [(20.6, -151), (26.2, -148), (25, -144), (19.5, -147)], d4_w((-5.7, 76.2, 27.2), d4_rect(-8, 0, -20, -8.4))]
    def d4_open(k, x, y): return any(n != k and d4_dl(L, x, y) < w/2+.35 for n, (L, w) in D4RX.items()) or any(d4_pip(P, x, y) for P in D4GAP)
    class D4Road:
        """沿中线 1 m 一站的路面：strip(左右偏移, 颜色, 抬高) / dash 虚线 / curb 路缘。"""
        def __init__(self, k, st=1.0):
            self.k = k; L, self.w = D4RS[k]; self.P = [(x, y, -math.sin(math.radians(a)), math.cos(math.radians(a)), s) for x, y, a, s in d4_seg(L, st)]
            for i in range(1, len(self.P)-1):                                            # 用前后点求法线，弯道不出缝
                a, b = self.P[i-1], self.P[i+1]; l = math.hypot(b[0]-a[0], b[1]-a[1]); x, y, _, _, s = self.P[i]; self.P[i] = (x, y, -(b[1]-a[1])/l, (b[0]-a[0])/l, s)
        def at(self, p, o, dz): x, y = p[0]+p[2]*o, p[1]+p[3]*o; return (x, y, ground_top(x, y)+dz)
        def strip(self, Q, a, b, col, dz, n=1, brk=False, s0=-1, s1=1e9, jit=.05):
            c = H3(col) if isinstance(col, str) else None
            for p, q in zip(self.P[:-1], self.P[1:]):
                if not s0 <= p[4] < s1: continue
                m = (a+b)/2; mx, my = (p[0]+q[0])/2+p[2]*m, (p[1]+q[1])/2+p[3]*m
                if brk and d4_open(self.k, mx, my): continue
                for t in range(n):
                    u, v = a+(b-a)*t/n, a+(b-a)*(t+1)/n; cc = c or col(p[4], (u+v)/2); Q.quad([self.at(p, u, dz), self.at(q, u, dz), self.at(q, v, dz), self.at(p, v, dz)][::-1] if v > u else [self.at(p, u, dz), self.at(q, u, dz), self.at(q, v, dz), self.at(p, v, dz)], cc, 0, 1-jit/2+jit*d4_h(int(p[4]), t, 3))
        def dash(self, Q, o, w, on, off, col, dz, brk=True):
            s = off/2
            while s < self.P[-1][4]-on:
                i = min(len(self.P)-2, int(s+on/2)); p = self.P[i]
                if not (brk and (d4_open(self.k, p[0], p[1]) or any(math.hypot(p[0]-a, p[1]-b) < 4 for a, b in ((-44.3, -103.6), (39.6, -34.4), (51.6, -43.2), (83, -33), (101, -25.4), (-44.2, -198.6))))): self.strip(Q, o-w/2, o+w/2, col, dz, s0=s-.5, s1=s+on-.5, jit=0)
                s += on+off
        def curb(self, Q, o, col="#b9b6ae", w=.16, h=.13):
            for p, q in zip(self.P[:-1], self.P[1:]):
                if d4_open(self.k, (p[0]+q[0])/2+p[2]*o, (p[1]+q[1])/2+p[3]*o): continue
                A, B_, A2, B2 = self.at(p, o-w/2, .02), self.at(q, o-w/2, .02), self.at(p, o+w/2, .02), self.at(q, o+w/2, .02); up = lambda v: (v[0], v[1], v[2]+h)
                Q.quad([up(A), up(B_), up(B2), up(A2)], col, 0, .97+.05*d4_h(int(p[4]), 5)); Q.quad([A, B_, up(B_), up(A)], col, 0, .8); Q.quad([B2, A2, up(A2), up(B2)], col, 0, .85)
    def d4_zebra(Q, x, y, ang, span, depth, dz=.095, n=None):                            # 斑马线：ang=行人行进方向，span=沿行进方向总长，depth=白条长度
        n = n or int(span/1.0); ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        for k in range(n):
            u = -span/2+(k+.5)*span/n; P = [(x+ca*(u+a)-sa*b, y+sa*(u+a)+ca*b) for a, b in ((-.24, -depth/2), (.24, -depth/2), (.24, depth/2), (-.24, depth/2))]; Q.quad([(p[0], p[1], ground_top(*p)+dz) for p in P], "#f0f2ef")
    def d4_hatch(Q, A, B, w, step=2.0, dz=.095, slant=1.2):                              # 斜纹导流带：沿 A→B，宽 w
        L = math.hypot(B[0]-A[0], B[1]-A[1]); ux, uy = (B[0]-A[0])/L, (B[1]-A[1])/L
        f = lambda s, v: (A[0]+ux*s-uy*v, A[1]+uy*s+ux*v); g = lambda p: (p[0], p[1], ground_top(*p)+dz)
        for k in range(int((L-slant)/step)): s = k*step; Q.quad([g(f(s, 0)), g(f(s+.45, 0)), g(f(s+.45+slant, w)), g(f(s+slant, w))], "#e9ebe7")
        for v in (0, w):
            for k in range(int(L)): Q.quad([g(f(k, v-.06)), g(f(k+1, v-.06)), g(f(k+1, v+.06)), g(f(k, v+.06))], "#e9ebe7")
    D4AS = lambda s, o: (lambda k: (.112*k, .118*k, .124*k, 0))(.86+.22*d4_ns(s, o*2, .12, 7)+(.05 if abs(o) > 1 and abs(abs(o)-1.8) < .5 else 0))
    D4BRK = lambda s, o: H3(("#8f8c86", "#99968f", "#86837d", "#a19d95")[int(d4_h(int(s), int(o*6), 4)*4)])
    D4WLK = lambda s, o: H3(("#b9b2a5", "#aea799", "#c2bbae")[int(d4_h(int(s), int(o*3), 6)*3)])
    def d4_camphor(T_, x, y, H=12.5, seed=0, R=4.6):                                      # 大香樟：深褐粗干分叉、下 1.2 m 刷白、宽冠在路上方合拢 [香樟大道 t6、t35；V02 t43]
        r = random.Random(int(x*13+y*7)+seed); s = .5; i0, j0, k0 = int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s)), int(math.floor((ground_top(x, y)-.3)/s))
        for k in range(int(4.6/s)):
            for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)) if k < 6 else ((0, 0), (1, 0)): T_[(i0+a, j0+b, k0+k)] = (.72, .71, .66, 0) if k < 3 else (.085, .06, .042, 0)
        for q in range(6):
            an = q*1.05+r.uniform(-.3, .3); d = r.uniform(1.8, 3.1); cz = H*r.uniform(.6, .74); rr = r.uniform(1.9, 2.6)*R/4.6; cx, cy = x+math.cos(an)*d, y+math.sin(an)*d
            for t in range(8): u = t/8; T_.setdefault((int(math.floor((x+math.cos(an)*d*u-X0)/s)), int(math.floor((y+math.sin(an)*d*u-Y0)/s)), k0+int((4.2+(cz-4.2)*u)/s)), (.09, .065, .045, 0))
            d4_blob(T_, cx, cy, k0, cz, rr, r)
        d4_blob(T_, x, y, k0, H*.82, 2.5*R/4.6, r)
    def d4_blob(T_, cx, cy, k0, cz, R, r, s=.5):
        ci, cj = int(math.floor((cx-X0)/s)), int(math.floor((cy-Y0)/s)); n = int(R/s)+1; tint = r.uniform(.85, 1.15)
        for a in range(-n, n+1):
            for b in range(-n, n+1):
                for c in range(-n, n+1):
                    e = (a*a+b*b+c*c*1.5)*s*s/(R*R)
                    if .5 < e <= 1+r.uniform(-.16, .06): f = tint*r.choice((.74, .88, 1, 1.12, 1.26))*(.72+.4*(c*s/R+1)/2); T_.setdefault((ci+a, cj+b, k0+int(cz/s)+c), (.10*f, .275*f, .05*f, 0))
    def d4_street(T_, x, y, H=8, seed=0):                                                # 行道小树：细干刷白、圆冠 [t60、t78]
        s = .5; i0, j0, k0 = int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s)), int(math.floor((ground_top(x, y)-.3)/s)); r = random.Random(int(x*13+y*7)+seed)
        for k in range(int(H*.55/s)): T_[(i0, j0, k0+k)] = (.74, .73, .69, 0) if k < 3 else (.12, .09, .065, 0)
        d4_blob(T_, x, y, k0, H*.62, H*.27, r); d4_blob(T_, x+r.uniform(-.9, .9), y+r.uniform(-.9, .9), k0, H*.8, H*.2, r)
    # ==================== 道路 ====================
    def d4_roads():
        Q, D, TT = D4Q(), {}, {}; R = {k: D4Road(k) for k in D4RS}
        for q, (k, r) in enumerate(R.items()):                                           # 不同路错开 4 mm，路口重叠处不闪面
            if k in ("R30", "R31"): r.strip(Q, -r.w/2, r.w/2, lambda s, o: H3(("#b9b5aa", "#c1bdb1", "#b0aca1")[int(d4_h(int(s/4), int(o/2+9), 8)*3)]), .05+q*.004, 2)
            else: r.strip(Q, -r.w/2, r.w/2, D4AS, .05+q*.004, 6)
        A, B_ = R["R05"], R["R07"]; Y, W, Z1 = "#e3b23a", "#e8ebe8", .085
        d4_area(Q, [(34.5, -41), (46, -41), (56.5, -46), (54, -50.5), (45, -53), (40, -58.5), (30, -62), (29, -54)], "#5c5f62", .062)     # 继教西路口的大片沥青 [影像 Z12、Z13 之间]
        d4_area(Q, [(-40, 139), (-40, 158), (-31, 163), (-25, 151), (-33.5, 141)], "#5f6265", .05)                                       # 佳雨轩停车场出入口
        # 香樟路：黄虚中线、两侧双道浅灰石缘、灰砖路肩 [香樟大道 t6、t35；V02 t43–49]
        A.dash(Q, 0, .16, 2, 4, Y, Z1)
        for sg in (1, -1): A.strip(Q, sg*3.42, sg*3.56, "#d4d3cd", Z1, brk=True, jit=0); A.strip(Q, sg*3.5, sg*3.95, "#8b8a86", .066, brk=True); A.strip(Q, sg*3.92, sg*4.1, "#cfcdc6", .10, brk=True); A.strip(Q, sg*4.1, sg*5.0, D4BRK, .085, 3, brk=True)
        B_.dash(Q, 0, .15, 3, 4.5, Y, Z1+.01)                                              # 砺山路：黄虚中线、白边线、路缘 [t78；V07 t179]
        for sg in (1, -1): B_.strip(Q, sg*3.12, sg*3.24, W, Z1+.01, brk=True, jit=0); B_.curb(Q, sg*3.6)
        B_.strip(Q, 3.7, 5.6, D4WLK, .10, 4, brk=True, s0=22); B_.strip(Q, -5.0, -3.7, D4WLK, .10, 3, brk=True, s0=128)                       # 东侧（左手）人行道
        for k in ("R08", "R04", "R21"):
            for sg in (1, -1): R[k].curb(Q, sg*(R[k].w/2+.08))
        R["R08"].dash(Q, 0, .14, 2, 4, W, Z1+.01); R["R08"].strip(Q, 3.75, 5.0, D4WLK, .09, 2, brk=True); R["R04"].strip(Q, -4.4, -3.2, D4WLK, .09, 2, brk=True, s1=70)
        for k in ("R30", "R31"):
            for sg in (1, -1): R[k].curb(Q, sg*(R[k].w/2+.08), "#c9c5bb", .14, .1)
        # 斑马线 [量测 Z07–Z13；影像 (−40,136)、V02 t45 教一南路口]
        for a in ((-51, 93, 90, 8, 3.6), (-40.5, 136, 0, 6, 3.6), (-44.3, -103.6, 0, 7, 3.4), (-47.6, -108.9, 90, 5, 3), (39.6, -34.4, 14, 7.5, 3.4), (51.6, -43.2, -64, 9.5, 3.2), (40.4, -50.4, -72, 9, 3), (83, -33, -52, 9.5, 3.4), (101, -25.4, -57, 9.5, 3.4), (92.8, -35, 26, 10, 3.2), (-44.2, -198.6, 0, 7, 3.4)): d4_zebra(Q, *a)
        for y, d in ((-88, 1), (-126, -1), (-182, -1), (120, -1), (70, 1)):                       # 路口前的菱形预告标线
            for o, yy in ((1.7 if d < 0 else -1.7, y), (1.7 if d < 0 else -1.7, y+d*6)):
                x = -44.3+o; P = [(0, -1.4), (.6, 0), (0, 1.4), (-.6, 0)]
                for (a, b), (c, e) in zip(P, P[1:]+P[:1]): l = math.hypot(c-a, e-b); nx, ny = -(e-b)/l*.07, (c-a)/l*.07; Q.quad([(x+u, yy+v, ground_top(x+u, yy+v)+Z1) for u, v in ((a+nx, b+ny), (a-nx, b-ny), (c-nx, e-ny), (c+nx, e+ny))][::-1], W); 
        d4_hatch(Q, (-26.2, 95.5), (-37.6, 116.5), 2.7); d4_hatch(Q, (-9.6, 61.5), (-15.8, 74.5), 2.4, 1.3, slant=.5); d4_hatch(Q, (32.4, -25), (27.4, -15.5), 2.2, 1.3, slant=.5)       # 北口导流带、砺山路两段斜纹 [Google z20]
        for y in (-32, -168, 40):                                                                  # 黄黑减速带
            for k in range(14): Q.box(-47.3+.5*k-(1 if y == 40 else 0)*.0, y, ground_top(-44, y)+.03, .5, .36, .09, 0, ("#e2b12e", "#26282a")[k % 2])
        # 行道树：香樟两排，株距约 6.8 m；避开路口、出入口
        for sg in (1, -1):
            for x, y, a, s_ in d4_seg(D4RS["R05"][0], 6.8):
                px, py = x-math.sin(math.radians(a))*sg*5.9, y+math.cos(math.radians(a))*sg*5.9
                if any(n != "R05" and d4_dl(L, px, py) < w/2+1.6 for n, (L, w) in D4RX.items()) or d4_pip(D4GAP[0], px, py) or (px > -44 and 100 < py < 126): continue
                d4_camphor(TT, px, py, 11.6+1.8*d4_h(int(px), int(py), 2))
        for x, y, a, s_ in d4_seg(D4RS["R07"][0], 7.5):                                            # 砺山路两侧刷白行道树 [t60、t78；SL4 t531]
            for o in (6.3, -5.9):
                px, py = x-math.sin(math.radians(a))*o, y+math.cos(math.radians(a))*o
                if s_ < 24 or x > 118 or any(n != "R07" and d4_dl(L, px, py) < w/2+1.5 for n, (L, w) in D4RX.items()) or any(d4_pip(P, px, py) for P in D4GAP) or d4_pip(d4_w((-5.7, 76.2, 27.2), d4_rect(-4.6, 48, -7, 31)), px, py) or d4_pip([(34, -40), (60, -46), (54, -56), (40, -60)], px, py): continue
                d4_street(TT, px, py, 7.5+1.5*d4_h(int(px), int(py), 4))
        for x, y, a, s_ in d4_seg(D4RS["R08"][0], 7):
            for o in (5.8, -5.0):
                px, py = x-math.sin(math.radians(a))*o, y+math.cos(math.radians(a))*o
                if px < -37 or px > 30: continue
                d4_camphor(TT, px, py, 10.5+1.5*d4_h(int(px), int(py), 2), R=3.8)
        for x, y, a, s_ in d4_seg(D4RS["R04"][0], 7):
            for o in (4.6, -5.2):
                px, py = x-math.sin(math.radians(a))*o, y+math.cos(math.radians(a))*o
                if px < -36 or (o > 0 and px > 12) or px > 38: continue
                d4_street(TT, px, py, 8.5+1.5*d4_h(int(px), int(py), 4))
        # 砺山路东侧毛石挡墙、西侧混凝土小墩+米白矮管栏+绿篱 [t78；公法楼端墙 G t6；V07 t179]
        for x, y, a, s_ in d4_seg(D4RS["R07"][0], .62):
            if not (70 < s_ < 168): continue
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); px, py = x-sa*6.95, y+ca*6.95
            if any(d4_pip(P, px, py) for P in D4GAP) or d4_pip(d4_w((19.9, 40.4, 28), d4_rect(-8, 1, -17, 16)), px, py): continue
            zr = ground_top(x-sa*5.6, y+ca*5.6); n_ = int(s_/.62); h = 1.25
            for b in range(5): q = d4_h(n_, b, 33); Q.box(px+(ca*.3 if b % 2 else 0), py+(sa*.3 if b % 2 else 0), zr-.2+b*.29, .6, .5+.08*q, .28, a, ("#8f8272", "#a08d76", "#7c7264", "#ad9a80", "#6f6759")[int(q*5)])
            Q.box(px, py, zr+h, .64, .56, .1, a, "#b5afa3")
        pts = [p for p in d4_seg(D4RS["R07"][0], 2.4) if 40 < p[3] < 142]
        off = lambda p, o: (p[0]-math.sin(math.radians(p[2]))*o, p[1]+math.cos(math.radians(p[2]))*o)
        for p, q in zip(pts[:-1], pts[1:]):
            a, b = off(p, -4.0), off(q, -4.0)
            if d4_open("R07", *a) or d4_open("R07", *b): continue
            za, zb = ground_top(*a), ground_top(*b); i_ = int(p[3]/2.4)
            if i_ % 3 == 0: Q.box(a[0], a[1], za-.1, .34, .34, .85, p[2], "#b3aea2")
            for h in (.25, .6): Q.beam((*a, za+h), (*b, zb+h), .06, "#ded3b6")
            for t in range(1, 6): u = t/6; x, y = a[0]*(1-u)+b[0]*u, a[1]*(1-u)+b[1]*u; Q.beam((x, y, za*(1-u)+zb*u+.05), (x, y, za*(1-u)+zb*u+.6), .035, "#ded3b6")
            a, b = off(p, -4.7), off(q, -4.7); hedge(D, *a, *b, .8, .7)
        # 路灯（白杆蓝脚、挂"明大德"红竖幅）、标牌、垃圾桶、行人与车
        for q, (x, y, a, s_) in enumerate(d4_seg(D4RS["R05"][0], 27.2)):
            sg = 1 if q % 2 else -1; px, py = x-math.sin(math.radians(a))*sg*4.75, y+math.cos(math.radians(a))*sg*4.75
            if d4_open("R05", px, py): continue
            d4_lamp(Q, px, py, a-90*sg, 7.0, a+90 if q % 3 else None)
            if q % 3 == 0: kbox(D, px, py+2.2, ground_top(px, py+2.2), .6, .6, 1.0, 0, "#2f6fb5"); kbox(D, px, py+2.2, ground_top(px, py+2.2)+.9, .7, .7, .2, 0, "#2a5f9c")
        for q, (x, y, a, s_) in enumerate(d4_seg(D4RS["R07"][0], 29)):
            px, py = x-math.sin(math.radians(a))*-4.2, y+math.cos(math.radians(a))*-4.2
            if s_ > 30 and x < 112 and not d4_open("R07", px, py): d4_lamp(Q, px, py, a+90, 7.2, a+90 if q % 2 else None)
        for x, y, f in ((-39.4, -97, 90), (-49.4, -116, -90)):                                       # 蓝底"学生通道 减速让行"
            z = ground_top(x, y); Q.box(x, y, z, .1, .1, 2.2, 0, "#c9cdd0"); d4_board(Q, x, y, z+2.0, 1.3, .95, f, "#1f5cb8"); n_ = math.sin(math.radians(f))*.05; d4_text(Q, "学生通道", x, y+n_, z+2.9, .27, f, "#ffffff"); d4_text(Q, "减速让行", x, y+n_, z+2.45, .27, f, "#ffffff")
        z = ground_top(26.0, -55); Q.box(25.6, -55, z, .1, .1, 2.4, 0, "#c9cdd0"); d4_board(Q, 25.6, -55, z+1.9, 1.0, 1.4, 60, "#1f5cb8"); d4_text(Q, "P", 25.6+.03, -55+.05, z+3.2, .8, 60, "#ffffff"); d4_text(Q, "停车场", 25.6+.03, -55+.05, z+2.35, .3, 60, "#ffffff")
        # 继教西路停车带：靠围网一侧植草砖斜车位 [V07 t165–168]
        for k in range(8):
            y = -57.5-2.75*k; x = 24.3
            if y < -77: break
            for i in range(9):
                for j in range(6): px, py = 22.8+i*.36, y-1.1+j*.4; Q.flat(px, py, px+.32, py+.36, ground_top(px, py)+.055, ("#b3ab92", "#a59d84", "#8fa364", "#7f9a55")[int(d4_h(i+k*9, j, 6)*4)])
            if k in (0, 1, 3, 4, 6): d4_car(Q, 24.4, y, 168)
        sh = [(0, 1), (0, -1)]
        for q, (x, y, a, s_) in enumerate(d4_seg(D4RS["R05"][0], 17.3)):                              # 路肩上走路的学生（不上车道中间）
            sg = (1, -1)[q % 2]; px, py = x-math.sin(math.radians(a))*sg*4.5, y+math.cos(math.radians(a))*sg*4.5
            if d4_open("R05", px, py): continue
            d4_person(D, px, py, a+(180 if q % 3 else 0), umb="#3f6fb0" if q % 11 == 5 else None)
            if q % 4 == 0: d4_person(D, px, py+.9, a+(180 if q % 3 else 0))
        for q, (x, y, a, s_) in enumerate(d4_seg(D4RS["R07"][0], 19)):
            px, py = x-math.sin(math.radians(a))*4.6, y+math.cos(math.radians(a))*4.6
            if s_ > 26 and x < 114 and not d4_open("R07", px, py): d4_person(D, px, py, a+(180 if q % 2 else 0))
        for x, y in ((38.4, -34.6), (41.0, -34.0), (82.4, -31.8), (84.6, -35.0), (-43.0, -103.8)): d4_person(D, x, y, 20 if x > 0 else 0)
        d4_car(Q, -46.2, -60, -90, "#f2f3f3"); d4_car(Q, -42.5, 22, 90, "#2b2e33"); d4_car(Q, 18.9, 12.6, -62, "#f2f3f3"); d4_car(Q, 71, -35.3, 200, "#d8dadb"); d4_car(Q, -46.3, -222, -90, "#a92a2a"); [(ebike(D, x, y, a), d4_person(D, *_off(x, y, a, -.25), a, ground_top(x, y)+.7, sit=True)) for x, y, a in ((-42.0, -140, 90), (6.6, 28.8, 116), (-46.6, 60, -90), (60.6, -38.4, 8))]
        for q in range(12): t = q/12; d4_shrub(D, 46.5+26*t+2.6, 82-46*t+1.2, .8)                       # 校医院东路东侧一排球形灌木 [Google z20]
        # 路口树岛 [影像 (37,−58) 一带]
        for a in range(0, 360, 20): m = math.radians(a); x, y = 38.2+2.1*math.cos(m), -56.4+2.1*math.sin(m); Q.box(x, y, ground_top(x, y)-.1, .2, .76, .35, a, "#c9c5bb")
        for x, y in ((38.2, -56.4), (37.2, -57), (39.2, -55.8)): d4_shrub(D, x, y, .9)
        d4_street(TT, 38.2, -56.4, 8)
        Q.make("香樟路砺山路_路面", 0.5); fine_mesh(D, 0.2, "香樟路砺山路_小品"); fine_mesh(TT, 0.5, "香樟路砺山路_行道树")
    d4_roads()
    # ==================== 欣园小游园：林下中心圆场 + 放射小路 + 长椅 ====================
    def d4_garden():
        Q, D = D4Q(), {}; cx, cy = -15, 10; PV = ("#b9ae9b", "#aea28e", "#c4b9a5", "#a59a88")
        for l_ in D4GP:
            L = d4_smooth(l_); w = 1.8
            for p, q in zip(d4_seg(L, .6)[:-1], d4_seg(L, .6)[1:]):
                f = lambda p, o, dz=.055: (lambda x, y: (x, y, ground_top(x, y)+dz))(p[0]-math.sin(math.radians(p[2]))*o, p[1]+math.cos(math.radians(p[2]))*o)
                for k in range(3): u, v = -w/2+w*k/3, -w/2+w*(k+1)/3; Q.quad([f(p, v), f(p, u), f(q, u), f(q, v)][::-1][::-1], PV[int(d4_h(int(p[3]*2), k, 5)*4)]) if False else Q.quad([f(p, u), f(q, u), f(q, v), f(p, v)][::1], PV[int(d4_h(int(p[3]*2), k, 5)*4)])
        z = ground_top(cx, cy)
        for r0, r1, c in ((0, 1.6, 0), (1.6, 3.2, 1), (3.2, 4.8, 2), (4.8, 5.2, 3)):
            n = max(12, int(r1*5))
            for k in range(n):
                a, b = 2*math.pi*k/n, 2*math.pi*(k+1)/n; f = lambda r, t: (cx+r*math.cos(t), cy+r*math.sin(t), ground_top(cx+r*math.cos(t), cy+r*math.sin(t))+.065+(.06 if c == 3 else 0)); Q.quad([f(r0, a), f(r1, a), f(r1, b), f(r0, b)], PV[(k+c) % 4] if c < 3 else "#8f8a7e")
        for a in (35, 100, 170, 235, 300): bench(D, cx+5.9*math.cos(math.radians(a)), cy+5.9*math.sin(math.radians(a)), a-90)
        for a in range(0, 360, 24): d4_shrub(D, cx+7.4*math.cos(math.radians(a)), cy+7.4*math.sin(math.radians(a)), .7) if all(d4_dl(l_, cx+7.4*math.cos(math.radians(a)), cy+7.4*math.sin(math.radians(a))) > 1.7 for l_ in D4GP) else None
        for x, y, a in ((-29, 18.2, -60), (-6, 30.4, 150), (-24.6, 45, 10), (-8.6, -13, 200), (-29.8, -5, 130), (-28.4, 72, 0)): bench(D, x, y, a)
        for x, y, a in ((-12.6, 12.4, 200), (-13.6, 11.2, 30), (-10.8, 25, 60), (-24, 33, 100), (-33, 16.6, 190), (-8.4, -14.5, 70)): d4_person(D, x, y, a)
        Q.make("欣园_小路", 0.5); fine_mesh(D, 0.2, "欣园_长椅灌木")
    d4_garden()
    # ==================== 水泥球场 L06、旧场 L06b/L06c ====================
    def d4_cement():
        Q, D, TT = D4Q(), {}, {}; base = hexc("#cbbfa6")
        def col(x, y):
            u, v = (x, y) if y < -200 else ((x+4)*.87+(y+176)*.5, -(x+4)*.5+(y+176)*.87); t = d4_h(int(math.floor(u/5.2)), int(math.floor(v/5.2)), 8); k = .86+.16*t+.12*(d4_ns(x, y, .13, 5)-.5)
            if d4_ns(x, y, .09, 12) > .74: k *= .86
            return (base[0]*k, base[1]*k, base[2]*k, 0)
        d4_area(Q, D4L06, col, .07, 1.3, jit=.03)
        g = lambda x, y, dz=.086: (x, y, ground_top(x, y)+dz)
        def ln(a, b, w, c):
            L = math.hypot(b[0]-a[0], b[1]-a[1]); n = max(1, int(L/2)); nx, ny = -(b[1]-a[1])/L*w/2, (b[0]-a[0])/L*w/2
            for k in range(n):
                p, q = (a[0]+(b[0]-a[0])*k/n, a[1]+(b[1]-a[1])*k/n), (a[0]+(b[0]-a[0])*(k+1)/n, a[1]+(b[1]-a[1])*(k+1)/n)
                if d4_pip(D4L06, (p[0]+q[0])/2, (p[1]+q[1])/2): Q.quad([g(p[0]+nx, p[1]+ny), g(p[0]-nx, p[1]-ny), g(q[0]-nx, q[1]-ny), g(q[0]+nx, q[1]+ny)], c)
        for y in range(-266, -198, 6): ln((-30, y), (10, y), .07, "#9d9280")                          # 大块分缝
        for x in range(-28, 10, 6): ln((x, -267), (x, -199), .07, "#9d9280")
        for y in (-203, -236.6): ln((-30, y), (4, y), .22, "#7f7565")
        for k in range(-2, 13): a = (-22+5.2*k, -187.4+3.0*k); ln((a[0]+1, a[1]+3), (a[0]+15, a[1]-22), .07, "#9d9280")
        for k in range(1, 5): ln((-22+3*k, -187.4-4.4*k), (44+3*k, -149.5-4.4*k), .07, "#9d9280")
        r = random.Random(5)
        for _ in range(16):                                                                       # 旧裂纹
            x, y, a = r.uniform(-24, 0), r.uniform(-262, -204), r.uniform(0, 6.28)
            for _ in range(7): x2, y2 = x+1.6*math.cos(a), y+1.6*math.sin(a); ln((x, y), (x2, y2), .06, "#8d826f"); x, y = x2, y2; a += r.uniform(-.7, .7)
        for x, y in ((-20, -204), (-1, -204), (-20, -236), (-1, -236)): d4_hoop(Q, x, y, 90, 2.9, None, True, 2.9, "#39a77c")      # 绿色双面篮架 [t27、t1556；V02 t59]
        # 围网：沿路 3 m 深绿；东端约 0.8 m 混凝土矮挡墙上立网、转角挂蓝牌；场中一道分隔网 [搜狐045；t27；t1556]
        GP = "#234f3b"
        d4_fence(Q, [(-24.7, -266.6), (-26.2, -251.3), (-29.9, -235.5), (-28.8, -209.5), (-25.1, -202), (-22.4, -187.2), (-4.4, -175.9), (12, -166.4)], 3, GP, step=3.2, g=.45); d4_fence(Q, [(15.5, -164.4), (29.3, -156.4), (41.6, -152.2)], 3, GP, step=3.2, g=.45)
        E_ = [(41.6, -152.2), (47.8, -165.3), (50.4, -170.7), (34, -180.8)]
        for (x1, y1), (x2, y2) in zip(E_[:-1], E_[1:]): a = math.degrees(math.atan2(y2-y1, x2-x1)); L = math.hypot(x2-x1, y2-y1); z0 = min(ground_top(x1, y1), ground_top(x2, y2)); Q.box((x1+x2)/2, (y1+y2)/2, z0-.5, L, .3, 1.4, a, "#9a958a")
        d4_fence(Q, E_, 2.4, GP, step=3.2, g=.45, base=.85); d4_fence(Q, [(-10.8, -180.8), (-.4, -198.4)], 2.8, GP, step=3.2, g=.45)
        z = ground_top(41.6, -152.2); d4_board(Q, 41.9, -151.9, z+2.2, 1.2, .8, 60, "#1f5cb8"); [Q.box(41.96, -151.8, z+2.36+.17*k, .02, .9, .08, 60, "#e8eef8") for k in range(3)]
        for q in range(3):                                                                         # 东北臂：排球网 [搜狐044/045]
            cx, cy = 10+12.5*q, -178+7.2*q; ax, ay = cx-4*.5, cy+4*.87; bx_, by = cx+4*.5, cy-4*.87
            for x, y in ((ax, ay), (bx_, by)): Q.box(x, y, ground_top(x, y), .1, .1, 2.45, 0, "#8a9298")
            za, zb = ground_top(ax, ay), ground_top(bx_, by); Q.beam((ax, ay, za+2.4), (bx_, by, zb+2.4), .05, "#f2f2ee", 0, .09); Q.beam((ax, ay, za+1.5), (bx_, by, zb+1.5), .03, "#e4e4de")
            for k in range(25): u = k/25; x, y = ax+(bx_-ax)*u, ay+(by-ay)*u; Q.beam((x, y, za+1.5), (x, y, za+2.4), .018, "#4a4f55")
            for h in (1.72, 1.95, 2.18): Q.beam((ax, ay, za+h), (bx_, by, zb+h), .018, "#4a4f55")
        for x, y, a in ((.8, -221, 0), (.6, -245, 0)):                                               # 青蓝色台阶座 [搜狐054]
            z = ground_top(x, y)
            for k in range(4): Q.box(x-1.2+.45*k+.2, y, z-.1, .45, 6, .35+.35*k, 0, ("#5fa9b0", "#6fb7bd")[k % 2])
        for x, y, a, r_ in ((-19.4, -211, 90, 2), (-17.8, -213, 100, 0), (-21.4, -214.6, 70, 1), (-1.6, -229.5, -90, 2), (-3.4, -227, -60, 0), (.4, -226, -110, 1), (-20, -243.4, 90, 1), (-18, -245.6, 100, 0), (9.0, -181.4, 60, 2), (12.6, -174.6, 240, 1), (20.6, -174, 60, 1), (24.4, -168.0, 240, 2)): d4_person(D, x, y, a, None, 1, arms=r_)
        for x, y, a in ((0, -219.4, 180), (0, -222, 180), (0, -243.6, 180)): d4_person(D, x+.4, y, a, ground_top(x, y)+.95, sit=True)
        for q in range(9): bike(D, -23.4+.35*(q % 2), -199+1.0*q*.62, 10)
        # 旧场：西块四周蓝白矮围栏、底部积水发绿；东块米灰旧水泥 [V02 t62.5；Google z20]
        d4_area(Q, d4_rect(-29.5, -9.5, -290, -274), lambda x, y: (.10, .135, .075, 0) if d4_ns(x, y, .16, 3) > .42 else (.20, .20, .15, 0), .04); F_ = [(-29.5, -290), (-9.5, -290), (-9.5, -274), (-29.5, -274), (-29.5, -290)]
        for (x1, y1), (x2, y2) in zip(F_[:-1], F_[1:]):
            n = int(math.hypot(x2-x1, y2-y1)/.5)
            for k in range(n+1): x, y = x1+(x2-x1)*k/n, y1+(y2-y1)*k/n; Q.box(x, y, ground_top(x, y)-.1, .08, .08, 1.1, 0, ("#3f7fc4", "#f0f3f5")[k % 2])
            for h in (.3, .95): Q.beam((x1, y1, ground_top(x1, y1)+h), (x2, y2, ground_top(x2, y2)+h), .07, "#3f7fc4" if h > .5 else "#f0f3f5")
        d4_area(Q, [(-3.7, -277.6), (18.4, -277.6), (18.4, -288), (-3.7, -288)], lambda x, y: tuple(v*(.8+.2*d4_ns(x, y, .2, 4)) for v in hexc("#bdb096"))+(0,), .045)
        for x, y in ((6, -206), (6.4, -214), (6.8, -222), (6.6, -230), (6.4, -238), (6, -249), (12.6, -255), (13.4, -263), (-28.6, -199), (-32.6, -214), (-33.4, -226), (-33.8, -243), (-30.4, -256), (-29, -265), (12.6, -207), (15, -216), (16, -226), (15.4, -236), (15.8, -246), (20, -257), (22, -268), (-30, -298), (-22, -302), (-14, -299), (-35.5, -308), (-33, -330), (-12, -326), (-4, -331), (5, -322), (8, -300), (15, -296), (24, -291), (10, -335), (-14, -338), (20, -308), (-19, -311)): d4_street(TT, x, y, 10+2*d4_h(int(x), int(y), 4))
        Q.make("水泥球场_面与围网", 0.5); fine_mesh(D, 0.2, "水泥球场_人物"); fine_mesh(TT, 0.5, "水泥球场_香樟")
    d4_cement()
    # ==================== 36 栋（红砖外廊筒子楼，3 层） ====================
    def d4_n10():
        d4_rot(*D4N10); D, Q = {}, D4Q(); Z = max(ground_top(x, y) for x in (0, 20, 44) for y in (-8, 0))+.1; H = 9.8; FH = 3.2
        def bk(t, z): r = int(z*5); k = .82+.26*d4_h(int(t*2.5+(r % 2)*.5), r, 7); c = hexc("#a05a44"); return (c[0]*k, c[1]*k, c[2]*k, 0)
        CC = H3("#b7b1a4")
        def nf(t, z): return (CC, 1) if any(abs(z-Z-FH*k) < .16 for k in (1, 2, 3)) else ((H3("#8f8a80"), 0) if z < Z+.5 else (bk(t, z), 0))
        fl = [(Z+1.0+FH*k, Z+2.6+FH*k) for k in range(3)]; P = 3.5
        d4_wall(D, "N", 0, 35, 0, Z-1.5, Z+H, d4_fac([(P*k+.9, P*k+2.5, 2) for k in range(10)], fl, nf, "#5a4436", head="#c9c3b6", seed=61)); d4_wall(D, "N", 35, 44, .4, Z-1.5, Z+H, d4_fac([(36.2, 37.6, 2), (40.4, 41.8, 2)], fl, nf, "#5a4436", head="#c9c3b6", seed=62))
        d4_wall(D, "W", -9, 0, 0, Z-1.5, Z+H, nf); d4_wall(D, "E", -7, .4, 44, Z-1.5, Z+H, d4_fac([(-4.2, -3.0, 1)], fl, nf, "#5a4436", head="#c9c3b6", seed=63))
        # 南面外廊：白墙、各色木门、窗、黑铁栏杆；西端砖砌楼梯间 [图 66–71]
        def rm(t, z):
            u = t % P; h = (z-Z) % FH
            if .5 < u < 1.4 and h < 2.1: return (H3(("#7a4a32", "#3f6a56", "#8a3b30", "#50687a")[int(d4_h(int(t//P), int((z-Z)//FH), 9)*4)]), -1)
            if 1.8 < u < 3.1 and 1.0 < h < 2.3: return (H3("#5a4436"), -1) if u < 2.0 or u > 2.9 or abs(u-2.45) < .1 or h > 2.1 else (D4GL[int(t) % 4], -1)
            return (H3("#e3ddd0") if h > 1.0 else H3("#a9b7a6"), 0)
        d4_wall(D, "S", 3.6, 35, -7.4, Z, Z+H-.4, rm); d4_wall(D, "S", 0, 3.6, -9, Z-1.5, Z+H, d4_fac([(1.2, 2.4, 1)], [(Z+2.4+FH*k, Z+3.6+FH*k) for k in range(2)], nf, "#5a4436", seed=64)); d4_wall(D, "E", -9, -7.4, 3.6, Z, Z+H, lambda t, z: (bk(t, z), 0))
        d4_wall(D, "S", 35, 44, -7, Z-1.5, Z+H, d4_fac([(36.4, 37.8, 2), (40.6, 42.0, 2)], fl, nf, "#5a4436", head="#c9c3b6", seed=65))
        for k in range(3):
            d4_slab(D, 3.6, 35, -9, -7.4, Z+FH*k-(.2 if k else 1.8), Z+FH*k, CC)
            if k: Q.bx(3.6, 35, -9.05, -8.95, Z+FH*k+.95, Z+FH*k+1.02, "#23262a"); [Q.bx(3.7+.28*q, 3.74+.28*q, -9.02, -8.98, Z+FH*k, Z+FH*k+.95, "#23262a") for q in range(112)]
        for k in range(1, 10): d4_slab(D, P*k+.0, P*k+.4, -9, -8.6, Z, Z+H-.4, None, fn=None) if False else [D.__setitem__((int(round((P*k-X0)/.2))+a, int(round((-9-Y0)/.2))+b, kk), bk(a*.2, kk*.2)) for a in (0, 1) for b in (0, 1) for kk in range(int(round(Z/.2)), int(round((Z+H-.4)/.2)))]
        d4_slab(D, -.6, 35.2, -9.6, .6, Z+H, Z+H+.4, CC); d4_slab(D, 35.2, 44.6, -7.6, 1, Z+H, Z+H+.4, CC); d4_slab(D, -.2, 35.2, -9.2, .2, Z+H+.4, Z+H+.6, H3("#7d776c")); d4_slab(D, 35.2, 44.2, -7.2, .6, Z+H+.4, Z+H+.6, H3("#7d776c"))
        for x in (3.4, 17.5, 34.6): Q.box(x, .1, Z, .14, .14, H, 0, "#8d9296")
        n = 28                                                                               # 山墙蓝色圆牌"36"
        for k in range(n): a, b = 2*math.pi*k/n, 2*math.pi*(k+1)/n; Q.quad([(-.05, -4.5, Z+7.4), (-.05, -4.5-.75*math.cos(a), Z+7.4+.75*math.sin(a)), (-.05, -4.5-.75*math.cos(b), Z+7.4+.75*math.sin(b)), (-.05, -4.5, Z+7.4)], "#1f5cb8")
        d4_text(Q, "36", 0, -4.5, Z+7.86, .9, 180, "#ffffff", wr=.75, gap=.86, off=.09)
        for k in range(20): Q.quad([(4+1.35*k, -12.6, Z+2.5), (5.35+1.35*k, -12.6, Z+2.5), (5.35+1.35*k, -10.2, Z+3.0), (4+1.35*k, -10.2, Z+3.0)], ("#3f6fae", "#4b7dbd")[k % 2])     # 南侧蓝棚
        for k in range(10): Q.box(4.1+2.95*k, -12.5, Z-.6, .1, .1, 3.1, 0, "#8d949a"); ebike(D, 5.2+2.6*k, -11.4, 90) if k % 3 != 2 else None
        d4_area(Q, d4_rect(-1, 44, -13.4, -9), "#a9a498", .04, 1.5); d4_area(Q, d4_rect(-3, 48, 2.6, 12.6), lambda x, y: H3(("#77797b", "#707274", "#7e8082")[int(d4_ns(x, y, .25, 3)*2.99)]), .045, 1.5)      # 北侧沥青通道 [Google z20]
        d4_car(Q, 31, 6.2, 4, "#f2f3f3"); d4_car(Q, 10, 10.6, 180, "#8f959b")
        for x, y, a, f in ((8, -8.2, 0, 1), (19, -8.2, 180, 2), (28, -8.2, 90, 1)): d4_person(D, x, y, a, Z+FH*f)
        fine_mesh(D, 0.2, "36栋"); Q.make("36栋_栏杆棚子"); rot()
    d4_n10()
