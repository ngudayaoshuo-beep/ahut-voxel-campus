# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。第六轮新增（C 组）。
教一四周成片的树林和两个小池塘。俯拍素材里这些地方树冠连成一整片、看不到地面 [V07 t41.5、V08 t37/t38/t41/t43/t44、V03 t96、V10 t44；卫星图]，
而自动识别的树只有稀疏的单株 → 在下列范围内按 6.2 m 间距补大乔木。范围按卫星图描，单株位置和间距为估。"""
if PHASE == "early":
    C25_WOODS = [
        [(388, -16), (427, -16), (424, 24), (424, 38), (404, 40), (396, 10)],                                                                                            # 北端路口西侧到老宿舍之间 [V01 t3 放大、V08 t44 左后方、卫星图]
        [(372, -18), (428, -18), (420, -60), (430, -108), (420, -120), (392, -118), (356, -196), (338, -226), (326, -214), (356, -165), (366, -120), (366, -70)],   # 教一西北、西面到老宿舍之间 [V08 t41/t44 右后方、V07 t41.5 左侧]
        [(575, -222), (586, -178), (603, -170), (672, -146), (684, -112), (720, -100), (720, -250), (640, -262), (566, -262)],                                       # 环路东侧、老体育馆南侧的山林 [V07 t41.5 右侧、V08 t37/t43]
        [(547, -50), (561, -50), (598, -54), (560, -88), (549, -92)],                                                                                                   # 工创 A 西北到小球场之间 [V08 t42 放大、卫星图]
        [(604, -46), (604, 24), (670, 24), (674, -30), (650, -62), (626, -62)],                                                                                          # 小球场东侧 [V08 t43 右上、卫星图]
        [(489, -100), (545, -90), (549, -112), (520, -109), (498, -104)],                                                                                                # 篮球场南到环路之间 [V08 t38/t43]
        [(505, -276), (522, -272), (526, -292), (512, -330), (480, -345), (468, -300), (484, -290)],                                                                     # 南广场东南、池塘西侧 [V03 t24、V10 t44、卫星图]
        [(565, -266), (640, -264), (640, -345), (566, -345), (564, -318)]]                                                                                               # 池塘东侧 [V07 t41.5 右下、V10 t44]
    # 东侧山坡：南半边是密林，北半边是稀疏灌草 [V08 t37/t38/t44、V03 t24 远山、V11 t4；卫星图]；间距放大到约 8 m（只在远景里看）
    C25_HILL = [(684, -64), (760, -64), (880, -100), (905, -190), (860, -240), (800, -250), (790, -345), (640, -345), (640, -264), (720, -250), (720, -100)]
    C25_SCRUB = [(700, 40), (760, 34), (760, -60), (880, -95), (930, -60), (930, 140), (730, 150), (690, 90)]
    C25_CLIFF = [(706.0, -230.0), (711.0, -208.0), (722.0, -192.0), (744.0, -179.0)]    # 采石留下的红褐色岩壁，朝西北，长约 65 m、高约 10 m [V08 t37/t38 左上、V11 t4 右上；位置按卫星图上的裸岩]
    C25_POND1 = [(530, -297), (538, -289), (552, -289), (560, -300), (563, -318), (560, -334), (540, -337), (522, -334), (520, -320), (531, -316), (533, -305)]          # 弧楼东南的浅塘，长满浮萍 [V07 t41.5 右下、V08 t37/t40；轮廓按卫星图]
    C25_POND2 = [(462, -356), (470, -347), (478, -350), (479, -372), (468, -382), (455, -378), (450, -372), (460, -366)]                                                # 弧形石板场东侧的深色小塘 [V03 t24 右下、V11 t4 右侧；轮廓按卫星图]
    def c25_in(x, y, poly):
        c = False
        for q in range(len(poly)):
            (x1, y1), (x2, y2) = poly[q], poly[(q+1) % len(poly)]
            if (y1 > y) != (y2 > y) and x < x1+(y-y1)*(x2-x1)/(y2-y1): c = not c
        return c
    def c25_dseg(x, y, a, b):
        dx, dy = b[0]-a[0], b[1]-a[1]; t = min(1, max(0, ((x-a[0])*dx+(y-a[1])*dy)/((dx*dx+dy*dy) or 1e-9))); return math.hypot(x-a[0]-t*dx, y-a[1]-t*dy)
    def c25_early():
        if not any("id" in w and w.get("id") == 9_025_001 for w in sd["water"]):
            sd["water"].append({"id": 9_025_001, "name": "", "poly": C25_POND1}); sd["water"].append({"id": 9_025_002, "name": "", "poly": C25_POND2})
        trees[:] = [t for t in trees if not (c25_in(t[0], t[1], C25_POND1) or c25_in(t[0], t[1], C25_POND2))]
        rt = random.Random(25); n0 = len(trees)
        blds = [b["poly"] for b in sd["buildings"] if any(320 < p[0] < 730 and -350 < p[1] < 40 for p in b["poly"])]
        rds = [(r["line"], r.get("w", 5)) for r in sd["roads"] if not r.get("skip") and any(320 < p[0] < 730 and -350 < p[1] < 40 for p in r["line"])]
        wts = [w["poly"] for w in sd["water"] if "poly" in w and any(320 < p[0] < 730 and -350 < p[1] < 40 for p in w["poly"])]
        G_ = {}
        for t in trees: G_.setdefault((int(t[0]//8), int(t[1]//8)), []).append(t)
        for w_ in C25_WOODS:
            y = min(p[1] for p in w_); row = 0
            while y < max(p[1] for p in w_):
                x = min(p[0] for p in w_) + (3.1 if row % 2 else 0)
                while x < max(p[0] for p in w_):
                    px, py = x+rt.uniform(-1.3, 1.3), y+rt.uniform(-1.3, 1.3); x += 6.2
                    if not c25_in(px, py, w_): continue
                    if any((t[0]-px)**2+(t[1]-py)**2 < 21 for a in (-1, 0, 1) for b in (-1, 0, 1) for t in G_.get((int(px//8)+a, int(py//8)+b), ())): continue
                    if any(c25_in(px, py, p) or min(c25_dseg(px, py, p[q], p[(q+1) % len(p)]) for q in range(len(p))) < 4.0 for p in blds+wts): continue
                    if any(min(c25_dseg(px, py, l[q], l[q+1]) for q in range(len(l)-1)) < w/2+3.0 for l, w in rds): continue
                    t = [px, py, 0 if rt.random() < 0.72 else 1]; trees.append(t); G_.setdefault((int(px//8), int(py//8)), []).append(t)
                y += 5.4; row += 1
        for w_, dx_, big in ((C25_HILL, 8.0, 0.8), (C25_SCRUB, 13.0, 0.12)):
            y = min(p[1] for p in w_); row = 0
            while y < max(p[1] for p in w_):
                x = min(p[0] for p in w_) + (dx_/2 if row % 2 else 0)
                while x < max(p[0] for p in w_):
                    jt = 2.0 if big > 0.5 else 6.0; px, py = x+rt.uniform(-jt, jt), y+rt.uniform(-jt, jt); x += dx_
                    if big < 0.5 and rt.random() < 0.35: continue
                    if not c25_in(px, py, w_) or min(c25_dseg(px, py, C25_CLIFF[q], C25_CLIFF[q+1]) for q in range(3)) < 9: continue
                    if any((t[0]-px)**2+(t[1]-py)**2 < 25 for a in (-1, 0, 1) for b in (-1, 0, 1) for t in G_.get((int(px//8)+a, int(py//8)+b), ())): continue
                    if any(c25_in(px, py, b["poly"]) for b in sd["buildings"] if abs(b["poly"][0][0]-px) < 90 and abs(b["poly"][0][1]-py) < 90): continue
                    t = [px, py, 0 if rt.random() < big else (1 if big > 0.5 else 2)]; trees.append(t); G_.setdefault((int(px//8), int(py//8)), []).append(t)
                y += dx_*0.87; row += 1
        print("[25] 林地补树", len(trees)-n0)
    c25_early()

if PHASE == "ground05":
    def c25_weed():                                                            # 浮萍：弧楼东南浅塘几乎盖满，黄绿色 [V07 t41.5、V08 t37/t40]
        for i2 in range(max(0, int((515-X0)*2)), min(NX*2, int((566-X0)*2))):
            for j2 in range(max(0, int((-340-Y0)*2)), min(NY*2, int((-286-Y0)*2))):
                if MAT05[i2, j2] == 2:
                    h = (i2//5*7 + j2//5*13 + (i2//5)*(j2//5)*3) % 11
                    if h < 9: COL05[i2, j2] = hexc("#93a45a") if (i2*3+j2*7) % 5 else hexc("#a4b06a"); MAT05[i2, j2] = 0
    c25_weed()

if PHASE == "fine":
    def c25_cliff():                                                           # 岩壁：竖向裂隙 + 横向色带，顶上长草，凹凸为估 [V08 t38 左上放大]
        s = 0.5; D = {}; tot = 0.0; CC = ("#a98570", "#b89a86", "#8d6a58", "#9c7863", "#c4ab98")
        for (x1, y1), (x2, y2) in zip(C25_CLIFF[:-1], C25_CLIFF[1:]):
            L_ = math.hypot(x2-x1, y2-y1); ux, uy = (x2-x1)/L_, (y2-y1)/L_
            for a in range(int(L_*2.5)):
                t = a/2.5; T_ = tot+t; w = 0.5+0.5*math.sin(T_*0.37)+0.5*math.sin(T_*1.1+1.3); h_ = (10.0+1.5*math.sin(T_*0.21+0.8))*min(1.0, (T_+3)/12.0, (68-T_)/12.0)
                for o in range(0, 18):
                    d_ = o*0.4-w; x, y = x1+ux*t+uy*d_, y1+uy*t-ux*d_                # 崖面朝西北，厚度往东南
                    if not (3 <= x-X0 < NX-3 and 3 <= y-Y0 < NY-3) or h_ < 1: continue
                    i, j = int((x-X0)/s), int((y-Y0)/s); kg = int(round(ground_top(x, y)/s)); top = int(h_/s)-max(0, (o-10)//2)
                    for k in range(-2, top+1):
                        if k == top: D[(i, j, kg+k)] = H3("#6f8a45")
                        elif o < 3 or k > top-2 or o == 17: D[(i, j, kg+k)] = H3(CC[(int(T_*0.8)*7+(k//3)*3+(a % 3 == 0)) % 5])
            tot += L_
        fine_mesh(D, s, "东山岩壁")
    c25_cliff()

if PHASE in ("ground", "ground05"):
    def c25_scrub(C_, s, n1, n2):                                              # 东北坡：裸土夹稀疏灌草，黄绿与土褐相间，不是整片绿草 [V01 t0/t3 右上（秋，偏橙褐）、V08 t44 右上（春，黄绿）；卫星图]
        for i in range(max(0, int((688-X0)/s)), min(n1, int((932-X0)/s))):
            for j in range(max(0, int((-97-Y0)/s)), min(n2, int((152-Y0)/s))):
                x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s
                if not c25_in(x, y, C25_SCRUB): continue
                n = math.sin(x*0.13+1.1*math.sin(y*0.09))+math.sin(y*0.17+0.8*math.sin(x*0.11))+0.8*(((int(x//2)*73856093) ^ (int(y//2)*19349663)) % 100)/100.0
                C_[i, j] = hexc("#728c40" if n > 0.4 else ("#8a8c50" if n > -0.7 else "#a0845a"))
    c25_scrub(COL, 1.0, NX, NY) if PHASE == "ground" else c25_scrub(COL05, 0.5, NX*2, NY*2)
