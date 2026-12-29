# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。
第三轮订正（A 组）：荟灵湖。核对清单：参考/核对_第三轮/荟灵湖.md；订正记录：参考/核对_第三轮/订正记录_A.md"""
if "A_TOOLS" not in globals():                                                  # 公用小工具在 10_ 模块开头；本模块单独运行时从那里取
    exec(compile(open(os.path.join(HERE, "地点", "10_东南门与校名石.py"), encoding="utf-8").read().split("# ==== A组公用工具结束 ====")[0], "A组公用工具", "exec"), globals())

# 廊亭岛轮廓：按卫星图描（西侧边线被树冠遮挡，为估）；OSM 的湖面轮廓没有岛的内环，原来整座岛被当成了水。
HL_ISL = [(257, -333.5), (263, -338), (269, -342), (270, -350), (268, -357), (262, -362), (254, -365), (246, -369), (240.5, -372), (238.5, -368.5), (244, -362), (248, -354), (249.5, -345), (252, -338)]
HL_HEAD = [(247, -314), (254.5, -313), (254, -320.5), (249.5, -321.5), (246, -318)]      # 北曲桥北端的岸（卫星图上桥头小路岔口是陆地，OSM 湖面轮廓把它画进了水里）
HL_TI = (301.0, -392.0, 6.0)                                                    # 湖心小树岛：中心和半径按卫星图树冠量取（V10 t29/t31/t2 可见）
HL_BOX = (214, -428, 346, -292)                                                 # 本模块改地面颜色的范围
HL_PATHS = (1216773019, 1231062143, 1216773022, 1216773024)                     # OSM 环湖小路、通北桥的小路
HL_ISLPATH = 1216773023                                                         # OSM 岛上小路（穿过廊亭，连两座桥）

if PHASE == "ground":
    HL_LAND = set(raster(HL_ISL)) | set(raster(HL_HEAD))
    for i in range(int(HL_TI[0]-8-X0), int(HL_TI[0]+9-X0)):
        for j in range(int(HL_TI[1]-8-Y0), int(HL_TI[1]+9-Y0)):
            if math.hypot(X0+i+0.5-HL_TI[0], Y0+j+0.5-HL_TI[1]) <= HL_TI[2]: HL_LAND.add((i, j))
    for (i, j) in HL_LAND:
        if inb(i, j) and WATER[i, j]:
            WATER[i, j] = False; MAT[i, j] = 0; COL[i, j] = hexc("#5ca03e") if (i*7+j*13) % 3 else hexc("#4f9238")     # 草地（与通用草坪色一致）；高度留在水面那一格，0.5 米格里再抬高

if PHASE == "ground05":
    i2a, j2a = max(0, int((HL_BOX[0]-X0)*2)), max(0, int((HL_BOX[1]-Y0)*2)); i2b, j2b = min(NX*2, int((HL_BOX[2]-X0)*2)), min(NY*2, int((HL_BOX[3]-Y0)*2))
    if i2a < i2b and j2a < j2b:
        ipath = next((r["line"] for r in sd["roads"] if r.get("id") == HL_ISLPATH), None)
        # 岛面：比水面高 0.5 m，离岸 2.5 m 以内再高 0.5 m（V10 t26：亭子立在高出水面约 0.6–1 m 的缓坡草地上）；岛上石板小路宽约 2 m（V07 t100、V10 t33）
        for i2 in range(i2a, i2b):
            for j2 in range(j2a, j2b):
                x, y = X0+(i2+0.5)*0.5, Y0+(j2+0.5)*0.5; ti = math.hypot(x-HL_TI[0], y-HL_TI[1]) <= HL_TI[2]
                if MAT05[i2, j2] == 2: continue
                if A_inpoly(x, y, HL_ISL):
                    d_ = A_dpoly(x, y, HL_ISL); Z2[i2, j2] += 2 if d_ > 2.5 else 1
                    if ipath and A_dline(x, y, ipath) <= 1.0: COL05[i2, j2] = hexc("#a39d92") if (i2*5+j2*3) % 7 else hexc("#8f897f")
                elif ti: Z2[i2, j2] += 1; COL05[i2, j2] = hexc("#55702c") if (i2+j2) % 2 else hexc("#476a2a")
                elif A_inpoly(x, y, HL_HEAD): Z2[i2, j2] += 1
        # 环湖小路：宽约 2 m 的浅色水泥嵌卵石路 #c6bbb2（V07 t96、V10 t33、卫星图）
        for r in sd["roads"]:
            if r.get("id") in HL_PATHS:
                L_ = r["line"]
                for (x1, y1), (x2, y2) in zip(L_[:-1], L_[1:]):
                    for i2 in range(max(i2a, int((min(x1, x2)-1.5-X0)*2)), min(i2b, int((max(x1, x2)+1.5-X0)*2)+1)):
                        for j2 in range(max(j2a, int((min(y1, y2)-1.5-Y0)*2)), min(j2b, int((max(y1, y2)+1.5-Y0)*2)+1)):
                            if MAT05[i2, j2] != 2 and A_dseg(X0+(i2+0.5)*0.5, Y0+(j2+0.5)*0.5, x1, y1, x2, y2) <= 1.0:
                                COL05[i2, j2] = hexc("#c6bbb2") if (i2*3+j2*5) % 6 else hexc("#b3a89f")
        # 驳岸压顶：水边一圈浅灰色矮石沿（V10 t26、t33；实际宽约 0.3 m、高出水面约 0.2 m，这里是一格 0.5 m）
        Wt = MAT05[i2a:i2b, j2a:j2b] == 2; nb_ = np.zeros_like(Wt)
        nb_[1:, :] |= Wt[:-1, :]; nb_[:-1, :] |= Wt[1:, :]; nb_[:, 1:] |= Wt[:, :-1]; nb_[:, :-1] |= Wt[:, 1:]
        rim = nb_ & ~Wt; sub = COL05[i2a:i2b, j2a:j2b]; sub[rim] = hexc("#a39f95")

if PHASE == "fine":
    # ====================== 两座平曲桥 + 岛上双方亭（依据：荟灵湖/依据.md 第 2、3 节；V07 t98–t108、V10 t26/t31/t33、卫星图）======================
    HL = {}; s = 0.2
    def flat_bridge(p0_, p1_, bulge, width=2.5):
        mx_, my_ = (p0_[0]+p1_[0])/2 + bulge[0], (p0_[1]+p1_[1])/2 + bulge[1]; n_ = 160
        pts = [((1-t)**2*p0_[0] + 2*t*(1-t)*mx_ + t*t*p1_[0], (1-t)**2*p0_[1] + 2*t*(1-t)*my_ + t*t*p1_[1]) for t in [q/n_ for q in range(n_+1)]]
        wl = min(ground_top(x, y) for x, y in pts); kd = int(round((wl+0.5)/s)); run = 0.0
        for q in range(n_):
            (xa_, ya_), (xb_, yb_) = pts[q], pts[q+1]; dl = math.hypot(xb_-xa_, yb_-ya_); tx_, ty_ = (xb_-xa_)/dl, (yb_-ya_)/dl; run0 = run; run += dl
            post = int(run/3.0) != int(run0/3.0) or q == 0
            for w_ in range(-7, 8):
                x, y = xa_ - ty_*w_*s*0.9, ya_ + tx_*w_*s*0.9; i, j = int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s))
                for k in (kd-2, kd-1): HL[(i, j, k)] = H3("#b4ada7") if (i*5+j*3) % 7 else H3("#9a938c")      # 冰裂纹石板（用深浅两色点缀表示）
                if abs(w_) >= 6:
                    HL[(i, j, kd)] = H3("#c9c4bc"); HL[(i, j, kd+1)] = H3("#8f8b86") if not post else H3("#c9c4bc")    # 条石收边 + 下横杆
                    if post: HL[(i, j, kd+2)] = H3("#c9c4bc")                                                  # 约 0.5 m 高圆头石柱，约 3 m 一根
    flat_bridge((251.0, -319.5), (257.0, -335.5), (8.0, 2.0))                # 北曲桥：自北岸小路岔口起，向东鼓出约 4 m 的弧，落到岛北尖（卫星图；V04 t16 放大_艺设楼朝湖东端、V10 t33；OSM 小路也是这条线）
    flat_bridge((242, -370), (231, -372), (0.3, -1.6))                       # 西南桥（弧向为估，位置与卫星图相符）
    HL_UP = 1.0                                                              # 亭子处岛面高出水面 1 m（见 ground05）
    for (pcx, pcy) in ((257.6, -351.4), (254.6, -354.6)):                    # 两个角对角相连的方亭，各约 3.6 × 3.6 m（位置、大小按卫星图上两块浅棕色屋面；V10 t31/t33 确认两亭并排）
        kg = int(round((ground_top(pcx, pcy)+HL_UP)/s)); i0, j0 = A_c(pcx, pcy, s); hf = 9
        for a_ in range(-hf-2, hf+2):
            for b_ in range(-hf-2, hf+2):
                ins = -hf <= a_ < hf and -hf <= b_ < hf; edge = ins and (a_ in (-hf, hf-1) or b_ in (-hf, hf-1))
                if -hf-1 <= a_ < hf+1 and -hf-1 <= b_ < hf+1:
                    for k in (kg-2, kg-1, kg): HL[(i0+a_, j0+b_, k)] = H3("#9f998e") if (a_*3+b_*5) % 7 else H3("#8c867b")   # 灰色石板地面（V07 t102）
                if ins and a_ in (-hf, hf-1) and b_ in (-hf, hf-1):
                    for k in range(kg+1, kg+13): HL[(i0+a_, j0+b_, k)] = H3("#7a3028")                         # 细的红褐色木柱（约 0.2 m，V10 t26 取色）
                if edge:
                    HL[(i0+a_, j0+b_, kg+12)] = H3("#7a3028"); HL[(i0+a_, j0+b_, kg+13)] = H3("#6a2f25")       # 檐下额枋
                    if a_ in (-hf, hf-1) and abs(b_+0.5) > 3: HL[(i0+a_, j0+b_, kg+3)] = H3("#7a3028"); HL[(i0+a_, j0+b_, kg+4)] = H3("#7a3028")   # 东西两侧的木栏杆/坐凳（V10 t26 临水一侧可见；南北两侧供穿行，留空）
                    if a_ in (-hf, hf-1) and abs(b_+0.5) > 3 and b_ % 3 == 0:
                        for k in (kg+1, kg+2): HL[(i0+a_, j0+b_, k)] = H3("#7a3028")
                d_ = min(a_+hf+2, hf+1-a_, b_+hf+2, hf+1-b_)                                                   # 四坡攒尖顶：坡度缓（每 0.4 m 升 0.2 m，约 27°），顶上小平台收头；浅棕木板屋面、红褐色四条脊和檐口（V10 t26/t31）
                kz = kg + 14 + min(d_//2, 5); diag = abs(abs(a_+0.5) - abs(b_+0.5)) < 1.0
                HL[(i0+a_, j0+b_, kz)] = H3("#6a2f25") if (diag or d_ == 0) else (H3("#c9a985") if d_ % 2 else H3("#b3977e"))
                if d_ % 2 == 1 and d_//2 < 5: HL[(i0+a_, j0+b_, kz+1)] = H3("#6a2f25") if diag else H3("#c9a985")
    fine_mesh(HL, s, "荟灵湖桥亭"); A_clear(HL, s, "荟灵湖两桥与廊亭")

    # ====================== 景石（0.2 米格）======================
    HR = {}; s = 0.2; wl = ground_top(280, -360)                               # 水面高度
    # 廊亭西侧岸边 2–3 块半浸水的褐红色大景石（V10 t26、t31、t33）
    for x, y, la, lb, hh, an in ((250.2, -351.5, 3.4, 2.2, 1.2, 70), (248.6, -355.0, 2.2, 1.6, 0.9, 40), (250.6, -348.6, 1.6, 1.2, 0.7, 10)):
        A_rock(HR, s, x, y, la, lb, hh, an, "#8a7068", gz=wl+0.2)
    # 东岸中段全湖最大的一组圆润褐色景石：整组宽约 12 m、最高约 2.5 m（估），最大一块朝湖面刻红色横排字（V03 t36 全景与放大_东岸题字石；位置 = OSM 岸线的出水口缺口）。字的内容无依据，只做一条红色字带示意。
    for x, y, la, lb, hh, an in ((332.6, -364.8, 5.2, 3.6, 2.5, 100), (331.2, -360.2, 3.4, 2.6, 1.6, 80), (333.4, -369.4, 3.6, 2.8, 1.7, 110), (330.0, -367.6, 2.6, 2.0, 1.0, 60), (329.6, -362.6, 2.2, 1.8, 0.8, 30), (334.8, -361.4, 2.8, 2.2, 1.3, 120), (335.2, -371.6, 2.4, 2.0, 1.0, 90)):
        A_rock(HR, s, x, y, la, lb, hh, an, "#6c554b", gz=wl+0.2)
    i0, j0 = A_c(332.6, -364.8, s)
    for b_ in range(-4, 5):                                                    # 红色字带：约 1.8 × 0.4 m，在最大一块朝湖（西）一面的中上部
        for k in (int(round((wl+1.5)/s)), int(round((wl+1.7)/s))):
            for a_ in range(-14, 0):
                if (i0+a_, j0+b_, k) in HR and (i0+a_-1, j0+b_, k) not in HR:
                    if b_ % 2 == 0 or k % 2: HR[(i0+a_, j0+b_, k)] = H3("#c0392b")
                    break
    fine_mesh(HR, s, "荟灵湖景石"); A_clear(HR, s, "荟灵湖景石")

    # ====================== 岛上和岸边的树（0.5 米格；树位按卫星图树冠，树种按实拍；离路线不足 4 m 的自动不种）======================
    HT = {}; s = 0.5; gi = wl + HL_UP
    # 廊亭岛（V10 t31、t33、t26）：北半边 1 株紫叶李、2 株圆冠树、1 株落叶枯枝树；亭北 2 株棕榈；亭南到东岸是连成片的树冠和藤蔓；西南端 1 株大垂柳
    for x, y, h, r, kd_, cl in ((254.5, -340.5, 5.5, 2.4, "round", "#4a2f3e"), (258.5, -340.0, 7.5, 2.8, "round", "#2f6b2a"), (262.5, -343.5, 8.0, 3.0, "round", "#34722c"),
                                (265.5, -347.5, 8.5, 3.0, "bare", "#6a5a4a"), (264.5, -353.5, 8.0, 3.4, "round", "#3a7a2c"), (261.5, -358.0, 7.5, 3.2, "round", "#2f6b2a"),
                                (266.5, -350.5, 7.0, 2.8, "round", "#417f30"), (251.0, -362.5, 10.0, 4.2, "willow", "#86a83c"), (245.0, -367.0, 6.5, 2.6, "willow", "#7fa23a")):
        A_tree(HT, s, x, y, h, r, kd_, cl, "廊亭岛", gz=gi)
    for x, y in ((255.5, -346.5), (258.5, -345.0)): A_tree(HT, s, x, y, 5.0, 1.5, "palm", "#3f7a2e", "廊亭岛棕榈", gz=gi)   # 亭北 2 株棕榈（V10 t26、t33；高约 5 m 为估）
    # 湖心小树岛（V10 t29、t31、t2）：整岛一丛密树，高约 10 m（估），中间深绿、外圈黄绿，贴水一圈芦苇状高草
    tx_, ty_, tr_ = HL_TI; gt_ = wl + 0.5
    for dx, dy, h, r, kd_, cl in ((0, 0.5, 11.0, 2.6, "cone", "#2a5a2a"), (-2.2, -1.2, 9.0, 3.0, "round", "#6f9a35"), (2.2, -1.6, 9.5, 3.0, "round", "#4d8a30"), (1.6, 2.4, 8.5, 2.8, "willow", "#86a83c"), (-2.0, 2.6, 8.0, 2.6, "round", "#3a7a2c")):
        A_tree(HT, s, tx_+dx, ty_+dy, h, r, kd_, cl, "湖心小树岛", gz=gt_)
    i0, j0 = A_c(tx_, ty_, s)
    for a_ in range(-14, 15):
        for b_ in range(-14, 15):
            d_ = math.hypot(a_, b_)*s
            if tr_-1.6 <= d_ <= tr_+0.3 and A_rnd(a_, b_, 11) > 0.6:
                for k in range(int(gt_/s), int((gt_ + 1.0 + 1.2*A_rnd(a_, b_, 12))/s)): HT.setdefault((i0+a_, j0+b_, k), A_mix("#7f9438", 0.8+0.4*A_rnd(a_, b_, k)))
    # 东岸、东北岸（V03 t36、V10 t29、V10 t36、V04 t16）：沿湖东主路一排圆冠大树（树干刷白）+ 垂柳（枝条垂到水面）；东北岸到主路之间是连片的大树冠（卫星图 X 300–318、Y -310~-345）
    for x, y, h, r, kd_, cl in ((323.0, -349.5, 9.0, 3.4, "willow", "#86a83c"), (327.5, -356.0, 9.0, 3.4, "willow", "#7fa23a"), (318.5, -342.5, 9.5, 3.6, "round", "#3f7a2e"),
                                (337.5, -372.5, 8.5, 3.0, "round", "#3f7a2e"), (340.0, -379.0, 9.5, 3.6, "round", "#2f6b2a"), (340.5, -388.0, 8.0, 3.0, "round", "#417f30"), (342.0, -397.0, 8.0, 3.0, "round", "#3f7a2e"),
                                (305.5, -313.0, 9.5, 3.6, "round", "#34722c"), (310.5, -320.5, 10.0, 3.8, "round", "#2f6b2a"), (313.5, -329.5, 10.0, 3.8, "round", "#3a7a2c"), (309.0, -336.5, 9.0, 3.4, "round", "#34722c"),
                                (316.0, -336.0, 8.5, 3.0, "round", "#417f30"), (303.5, -323.5, 9.0, 1.6, "cone", "#24502a"), (318.5, -316.5, 6.0, 2.4, "round", "#4a2f3e"), (316.5, -323.0, 8.5, 3.0, "round", "#3f7a2e")):
        A_tree(HT, s, x, y, h, r, kd_, cl, "湖东岸", white=(kd_ == "round"))
    # 西岸、西南岸水边（V10 t29 右侧、V10 t2 左侧）：水边成排的垂柳，后面是原有的密林
    for x, y, h, r in ((233.5, -377.0, 8.5, 3.2), (239.5, -391.5, 9.0, 3.4), (246.0, -404.0, 8.5, 3.2), (222.0, -349.0, 8.5, 3.2)):
        A_tree(HT, s, x, y, h, r, "willow", "#8aa83a", "湖西岸垂柳")
    fine_mesh(HT, s, "荟灵湖树"); A_clear(HT, s, "荟灵湖树（含两岛）")
    for m_ in A_LOG: print(m_)
