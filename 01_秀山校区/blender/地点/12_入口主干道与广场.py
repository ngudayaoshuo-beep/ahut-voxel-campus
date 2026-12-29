# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。
第三轮订正（A 组）：入口主干道、湖东主路、东池亲水广场、环岛绿雕。核对清单：参考/核对_第三轮/入口主干道与广场.md；订正记录：参考/核对_第三轮/订正记录_A.md"""
if "A_TOOLS" not in globals():                                                  # 公用小工具在 10_ 模块开头；本模块单独运行时从那里取
    exec(compile(open(os.path.join(HERE, "地点", "10_东南门与校名石.py"), encoding="utf-8").read().split("# ==== A组公用工具结束 ====")[0], "A组公用工具", "exec"), globals())

EN_POND, EN_PLAZA, EN_W99, EN_E20 = 1216773027, 1231062135, 1216773025, 376384759   # OSM：东池水面、池西亲水广场（步行区）、入口大道西/东两条车行道
EN_RI = (424.0, -332.5)                                                         # 圆形环岛（草地 + 一棵树 + 一圈修剪球）圆心，卫星图量取
EN_SC = (412.6, -356.4)                                                         # 绿雕：第六轮改正——不在环岛中心，而是立在环岛南面那块长条铺装的北端 [V11 t4 清楚看到前后关系；V03 t24 下缘]
EN_SLAB = ([(394.0, -388.5), (403.5, -393.0), (421.0, -352.0), (412.0, -346.5)], [(425.0, -315.0), (437.5, -320.0), (453.5, -284.0), (442.0, -279.5)])   # 中轴上两块长条铺装，卫星图描
EN_CRES = [(435.5, -365.5), (446.0, -361.5), (454.5, -354.5), (459.5, -344.0), (460.0, -333.0), (457.0, -323.0), (451.0, -317.5), (449.0, -320.5), (452.0, -327.0), (452.5, -337.0), (450.0, -346.0), (443.0, -354.5), (432.0, -361.0)]   # 东侧弧形石板场 [卫星图、V11 t4、V03 t24]
EN_PITS = [(337.5, -306.5), (341.5, -308.5), (345.5, -310.5), (338.5, -312.5), (342.5, -314.5), (346.5, -316.5), (340.5, -319.5), (344.5, -321.5), (348.0, -324.0), (343.5, -327.5), (347.0, -330.0), (349.5, -334.0)]   # 12 个树池：位置按卫星图上的小点估，3 排错落（V04 t16 放大图）
def en_road(rid): return next((r["line"] for r in sd["roads"] if r.get("id") == rid and not r.get("skip")), None)
def en_main(): return next((r["line"] for r in sd["roads"] if r.get("id") == 376384755 and r.get("w") == 9), None)   # 湖东主路（A_fix_roads 切出来的那一段）

if PHASE == "early":
    A_fix_roads()

if PHASE == "ground":
    pl = next((r["line"] for r in sd["roads"] if r.get("id") == EN_PLAZA), None)
    if pl:                                                                      # 东池亲水广场：浅粉灰方砖 #b3a8a5（V04 t16 放大图、V10 t37）
        for (i, j) in raster(pl):
            if not WATER[i, j]: COL[i, j] = hexc("#b9aeaa")
    for sl_ in EN_SLAB:                                                         # 中轴两块长条铺装：浅灰石材 [V11 t4]
        for (i, j) in raster(sl_): COL[i, j] = hexc("#cdc6bc")
    for (i, j) in raster(EN_CRES): COL[i, j] = hexc("#9b979a")                  # 弧形石板场：灰紫色碎石板 [V03 t24]
    for i in range(int(EN_RI[0]-9-X0), int(EN_RI[0]+10-X0)):
        for j in range(int(EN_RI[1]-9-Y0), int(EN_RI[1]+10-Y0)):
            if inb(i, j) and math.hypot(X0+i+0.5-EN_RI[0], Y0+j+0.5-EN_RI[1]) <= 6.5: COL[i, j] = hexc("#5f9a3c")

if PHASE == "ground05":
    pl = next((r["line"] for r in sd["roads"] if r.get("id") == EN_PLAZA), None); pw = next((w["poly"] for w in sd["water"] if w.get("id") == EN_POND and "poly" in w), None); mr = en_main()
    i2a, j2a = max(0, int((318-X0)*2)), max(0, int((-400-Y0)*2)); i2b, j2b = min(NX*2, int((402-X0)*2)), min(NY*2, int((-250-Y0)*2))
    for i2 in range(i2a, i2b):
        for j2 in range(j2a, j2b):
            x, y = X0+(i2+0.5)*0.5, Y0+(j2+0.5)*0.5
            if MAT05[i2, j2] == 2:
                # 东池很浅，北半边大片浮萍/水草，黄绿色（V04 t16 全景与放大：取色 #adbe98；南半边是露出的水面）。浮萍的范围随季节变，这里按 V04 的样子做成北密南疏。
                if pw and x > 350 and A_inpoly(x, y, pw):
                    dens = 0.04 + 0.34*min(1.0, max(0.0, (y+335)/60.0))        # 第六轮：V03 t24、V11 t4、V08 t37 和卫星图里东池都以深色水面为主，只有零星浮叶 → 由 0.9 降到最多约 0.38
                    if A_rnd(i2//3, j2//3, 21)*0.6 + A_rnd(i2, j2, 22)*0.4 < dens: COL05[i2, j2] = hexc("#55753a") if A_rnd(i2, j2, 23) > 0.4 else hexc("#67854a"); MAT05[i2, j2] = 0
                continue
            if pl and A_inpoly(x, y, pl):                                       # 广场铺装：深色砖带分约 3 m 大格
                u_ = x*0.92+y*0.38; v_ = -x*0.38+y*0.92
                if (u_ % 3.0) < 0.5 or (v_ % 3.0) < 0.5: COL05[i2, j2] = hexc("#8f8581")
            if mr:                                                              # 湖东主路：两侧白色边线；路东侧（靠东池广场一侧）约 3 m 宽的红褐色透水砖人行道（V10 t36、t37：砖带在画面近处 = 路的东侧，清单写"靠湖一侧"与图不符，以图为准）
                best = (99, 0)
                for (x1, y1), (x2, y2) in zip(mr[:-1], mr[1:]):
                    d_ = A_dseg(x, y, x1, y1, x2, y2)
                    if d_ < best[0]: best = (d_, (x2-x1)*(y-y1) - (y2-y1)*(x-x1))
                if 4.0 <= best[0] < 4.5 and y > -388: COL05[i2, j2] = hexc("#eeeeea")
                elif 5.5 <= best[0] < 8.5 and best[1] < 0 and -385 < y < -296: COL05[i2, j2] = hexc("#8a5a48") if (i2+j2*3) % 5 else hexc("#7a5042")

    # 第六轮：中轴铺装的纹样——深灰边框、中线，每块上两三个"回"字形方格（外框约 5 m、中心深色方块约 1.4 m）[V11 t4；位置按卫星图上的深色小点]
    for sl_, sq_ in ((EN_SLAB[0], ((407.7, -370.5), (402.0, -383.5))), (EN_SLAB[1], ((433.8, -311.0), (445.0, -288.3)))):
        c0 = [sum(p[q] for p in sl_)/4 for q in (0, 1)]
        for i2 in range(max(0, int((min(p[0] for p in sl_)-X0)*2)), min(NX*2, int((max(p[0] for p in sl_)-X0)*2)+1)):
            for j2 in range(max(0, int((min(p[1] for p in sl_)-Y0)*2)), min(NY*2, int((max(p[1] for p in sl_)-Y0)*2)+1)):
                x, y = X0+(i2+0.5)*0.5, Y0+(j2+0.5)*0.5
                if not A_inpoly(x, y, sl_): continue
                d_ = A_dpoly(x, y, sl_); v_ = -(x-c0[0])*0.917+(y-c0[1])*0.4; col = None
                if 0.9 <= d_ < 1.5: col = "#9b958c"
                elif abs(v_) < 0.4: col = "#a19a90"
                for qx, qy in sq_:
                    u1 = abs((x-qx)*0.4+(y-qy)*0.917); v1 = abs(-(x-qx)*0.917+(y-qy)*0.4); m_ = max(u1, v1*0.8)
                    if m_ < 0.8: col = "#5a5650"
                    elif m_ < 2.0: col = "#cdc6bc"
                    elif m_ < 2.6: col = "#8f887e"
                if col: COL05[i2, j2] = hexc(col)
    for i2 in range(max(0, int((430-X0)*2)), min(NX*2, int((462-X0)*2))):
        for j2 in range(max(0, int((-367-Y0)*2)), min(NY*2, int((-316-Y0)*2))):
            if A_inpoly(X0+(i2+0.5)*0.5, Y0+(j2+0.5)*0.5, EN_CRES): COL05[i2, j2] = hexc(("#9b979a", "#8a868b", "#aaa5a6")[int(A_rnd(i2//2, j2//2, 61)*3)])
    for i2 in range(max(0, int((EN_RI[0]-8-X0)*2)), min(NX*2, int((EN_RI[0]+8-X0)*2))):      # 环岛路缘
        for j2 in range(max(0, int((EN_RI[1]-8-Y0)*2)), min(NY*2, int((EN_RI[1]+8-Y0)*2))):
            if 6.0 <= math.hypot(X0+(i2+0.5)*0.5-EN_RI[0], Y0+(j2+0.5)*0.5-EN_RI[1]) < 6.6: COL05[i2, j2] = hexc("#d6d1c8")

if PHASE == "fine":
    # ====================== 东池亲水广场（V04 t16 放大_东池亲水广场、V10 t36/t37、卫星图）======================
    EP = {}; s = 0.2; EW = {}
    for (px_, py_) in EN_PITS:                                                  # 方形抬高树池约 1.6 m 见方、高约 0.4 m，浅色石材；每池 1 株小棕榈（高约 3.5 m，估）
        zg = ground_top(px_, py_)
        A_obox(EP, s, (px_, py_), (0.92, 0.38), (-0.38, 0.92), -0.8, 0.8, -0.8, 0.8, zg-0.4, zg+0.4, lambda a, b, z: H3("#c9c4ba") if max(abs(a), abs(b)) > 0.55 or z < 0.6 else H3("#4f8a35"))
        A_tree(EP, s, px_, py_, 3.6, 1.1, "palm", "#3f7a2e", "东池广场棕榈", gz=zg+0.4)
    # 临水的波浪形矮挡墙：沿池西岸，高约 0.6 m（V04 放大图：两三道大弧一直延伸到北端；岸线用 OSM 的波浪线）
    s5 = 0.5
    for i in range(max(1, int(345-X0)), min(NX-1, int(376-X0))):
        for j in range(max(1, int(-346-Y0)), min(NY-1, int(-283-Y0))):
            if not WATER[i, j] and (WATER[i+1, j] or WATER[i, j+1] or WATER[i, j-1] or WATER[i-1, j]) and X0+i < 372 - max(0, (Y0+j+300))*0.4:
                kg = int(round(ground_top(X0+i+0.5, Y0+j+0.5)/s5))
                for a_ in (0, 1):
                    for b_ in (0, 1): EW[(2*i+a_, 2*j+b_, kg)] = H3("#a8a49c"); EW[(2*i+a_, 2*j+b_, kg-1)] = H3("#a8a49c")
    wl = ground_top(370, -320)
    for x, y, la, lb, hh, an in ((354.5, -341.5, 4.5, 3.2, 1.8, 30), (351.8, -338.6, 3.2, 2.4, 1.4, 80), (357.2, -344.6, 3.4, 2.6, 1.3, 10), (353.0, -344.4, 2.6, 2.0, 1.0, 60), (356.6, -340.4, 2.4, 1.8, 0.9, 120)):
        A_rock(EP, s, x, y, la, lb, hh, an, "#75605a", gz=wl+0.1)               # 广场西南角伸进水里的一大组圆润褐色叠石（V04 放大图左下、V10 t36/t37）
    # 东池东岸的 3 榀白色门形框架：高约 3 m、每榀宽约 2 m（V03 t36、V04 t16 全景；位置按卫星图上的构筑物影子，尺寸和排列方向为估）
    zg = ground_top(393, -319)
    for q in range(3):
        A_obox(EP, s, (393.0, -316.0-q*3.0), (0.0, -1.0), (1.0, 0.0), 0.0, 2.2, -0.14, 0.14, zg, zg+3.0, lambda a, b, z: H3("#eeeeea") if (a < 0.2 or a >= 2.0 or z >= 2.8) else None)
    fine_mesh(EP, s, "东池广场小品"); fine_mesh(EW, s5, "东池挡墙"); A_clear(EP, s, "东池广场树池棕榈叠石门架")

    # ====================== 绿雕与环岛（V11 t4、V03 t24 下缘、V03 t21 放大）======================
    # 深绿植物雕塑：绿毯台座约 6×6 m、扁球形罐身（直径约 5.2 m）、比罐身宽的平帽檐、半球盖、盖上一个方形提梁；朝南（朝校门）一面有金黄色心形和卷草花纹。总高约 7.5 m（以旁边 8 m 高的树为尺，估）。
    SC = {}; s = 0.5; cx_, cy_ = EN_SC; zg = ground_top(cx_, cy_); kg = int(round(zg/s)); i0, j0 = A_c(cx_, cy_, s)
    for a_ in range(-9, 9):
        for b_ in range(-9, 9):
            x_, y_ = (a_+0.5)*s, (b_+0.5)*s; d_ = math.hypot(x_, y_); pu = x_*0.917 - y_*0.4; pv_ = x_*0.4 + y_*0.917      # pv_ 沿中轴朝北
            if max(abs(pu), abs(pv_)) <= 3.4: SC[(i0+a_, j0+b_, kg)] = H3("#1f8a3a")
            for k in range(1, 16):
                z = (k-0.5)*s; body = z <= 3.6 and d_*d_/(2.7*2.7) + (z-1.9)**2/(2.0*2.0) <= 1.0
                lid = (3.5 < z <= 4.1 and d_ <= 3.1) or (4.1 < z <= 5.6 and d_ <= 2.3*math.sqrt(max(0.0, 1-((z-4.1)/1.6)**2)))
                hnd = abs(pv_) < 0.3 and ((abs(abs(pu)-1.75) < 0.3 and 4.0 < z <= 7.2) or (abs(pu) < 2.0 and 6.9 < z <= 7.4))
                if body or lid or hnd:
                    gold = body and pv_ < -1.2 and 1.0 < z < 3.0 and (abs(pu) < 0.8 or (1.2 < abs(pu) < 2.0 and z < 2.4)) and (k+int(abs(pu)*2)) % 3 != 0
                    SC[(i0+a_, j0+b_, kg+k)] = H3("#e0b72c") if gold else A_mix("#2c9a36" if lid or hnd else "#23842e", 0.85+0.3*A_rnd(a_, b_, k))
    fine_mesh(SC, s, "环岛绿雕"); A_clear(SC, s, "绿雕")
    RI = {}                                                                     # 环岛：正中偏北一棵灰绿色橄榄状小乔木，外圈 9 个修剪球 [V11 t4、V03 t24；卫星图]
    A_tree(RI, s, EN_RI[0], EN_RI[1], 5.5, 2.4, "round", "#5f7a4c", "环岛小乔木")
    for q in range(9): A_tree(RI, s, EN_RI[0]+4.9*math.cos(q*0.698), EN_RI[1]+4.9*math.sin(q*0.698), 1.1, 0.8, "ball", "#2f5f2c", "环岛球")
    for sl_ in EN_SLAB:                                                         # 铺装两侧树带下的矮绿篱和蘑菇头庭院灯（高约 3.5 m）[V11 t4、V03 t24]
        for (xa, ya), (xb, yb), off in ((sl_[0], sl_[3], -1.0), (sl_[1], sl_[2], 1.0)):
            L_ = math.hypot(xb-xa, yb-ya); ux_, uy_ = (xb-xa)/L_, (yb-ya)/L_; nx_, ny_ = -uy_*off*-1, ux_*off*-1
            for q in range(int(L_/0.5)):
                x, y = xa+ux_*q*0.5+nx_*2.6, ya+uy_*q*0.5+ny_*2.6; i, j = A_c(x, y, s)
                if not inb(int(x-X0), int(y-Y0)): continue
                k0 = int(round(ground_top(x, y)/s))
                for e_ in (0, 1): RI.setdefault((i+e_, j, k0), H3("#4c7f2e") if (q+e_) % 5 else H3("#8a8a3a"))
                if q % 26 == 13:
                    x, y = xa+ux_*q*0.5+nx_*1.2, ya+uy_*q*0.5+ny_*1.2; i, j = A_c(x, y, s)
                    for k in range(7): RI[(i, j, k0+k)] = H3("#dcd8cf")
                    for e_ in (-1, 0, 1):
                        for g_ in (-1, 0, 1): RI[(i+e_, j+g_, k0+7)] = H3("#efe6c8")
    fine_mesh(RI, s, "环岛与中轴绿篱庭院灯")

    # ====================== 行道树（V03 t21/t23、V04 t16、V10 t36、V03 t36：大道两侧和分隔带两边是连续成排的圆冠常绿大树，树干刷白，树下一排绿篱球）======================
    # 位置：沿两条车行道各偏出 5.5–6.5 m 成排；株距 9 m（估：冠幅相接）。株数是估的，"成排"有据。离路线不足 4 m 的自动不种。
    ET = {}; s = 0.5
    def en_row(line, off, sp, y0, y1, hh, rr, balls):
        run = 0.0; nxt = sp*0.5; q = 0
        for (x1, y1_), (x2, y2) in zip(line[:-1], line[1:]):
            dl = math.hypot(x2-x1, y2-y1_); tx_, ty_ = (x2-x1)/dl, (y2-y1_)/dl
            while nxt <= run + dl:
                t_ = nxt - run; x, y = x1+tx_*t_ + ty_*off, y1_+ty_*t_ - tx_*off; nxt += sp; q += 1
                if not (y0 < y < y1) or math.hypot(x-EN_RI[0], y-EN_RI[1]) < 12: continue
                i, j = int(x-X0), int(y-Y0)
                if not inb(i, j) or WATER[i, j]: continue
                A_tree(ET, s, x, y, hh + (q % 3)*0.6, rr + (q % 2)*0.3, "round", "#3f7a2e" if q % 2 else "#377228", "入口大道行道树", white=True)
                if balls: A_tree(ET, s, x+tx_*sp*0.5, y+ty_*sp*0.5, 1.2, 0.75, "ball", "#2f6b2a", "绿篱球")
            run += dl
    w99, e20 = en_road(EN_W99), en_road(EN_E20)
    if w99: en_row(w99, -6.5, 9.0, -392, -272, 8.5, 3.2, True); en_row(w99, 5.5, 9.0, -385, -280, 8.5, 3.2, False)
    if e20: en_row(e20, -5.5, 9.0, -392, -285, 8.5, 3.2, False); en_row(e20, 6.5, 9.0, -396, -285, 8.5, 3.2, True)
    # 东池东岸、北岸的树丛（V04 t16 全景、卫星图树冠）
    for x, y, h, r in ((390.5, -338.5, 9, 3.4), (396.5, -331.0, 8.5, 3.2), (385.5, -352.5, 8, 3.0), (372.0, -356.5, 8, 3.0), (401.0, -292.0, 8.5, 3.2), (366.5, -278.0, 9, 3.4), (360.5, -270.5, 9, 3.4)):
        A_tree(ET, s, x, y, h, r, "round", "#3a7a2c", "东池岸边树")
    fine_mesh(ET, s, "入口大道树"); A_clear(ET, s, "入口大道行道树")
    for m_ in A_LOG: print(m_)
