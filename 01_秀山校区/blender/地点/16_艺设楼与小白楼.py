# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。
第三轮订正（A 组）：艺设楼、校史馆位置的砖红矮楼、小白楼、学生公寓 9 号楼（红檐白楼）。核对清单：参考/核对_第三轮/艺设楼与小白楼.md；订正记录：参考/核对_第三轮/订正记录_A.md"""
if "A_TOOLS" not in globals():                                                  # 公用小工具在 10_ 模块开头；本模块单独运行时从那里取
    exec(compile(open(os.path.join(HERE, "地点", "10_东南门与校名石.py"), encoding="utf-8").read().split("# ==== A组公用工具结束 ====")[0], "A组公用工具", "exec"), globals())

YS_ID, YS_SOUTH, YS_BRICK, YS_WHITE, YS_NINE = 16821685, 9100001, 1231092191, 1231092246, 1564894151

if PHASE == "early":
    # 艺设楼：OSM 两块同号；南翼（轮廓最西到 X≈49 的那块）另给一个假编号，两翼分别设高度。
    # 立面是"浅米灰墙 + 通长横向带形窗"（V07 t190 放大、V04 t16 放大_艺设楼朝湖东端），不是点窗；墙色 #b3af9b 是 V10 阴天取样，晴天略提亮。
    # 高度：V04 里北翼朝南一面约 7 排窗（与 OSM 7 层一致）→ 28.5 m；南翼东端屋面只到北翼约 2/3 → 5 层 19.5 m（估，远景数窗有 ±1 层误差）。
    for b in sd["buildings"]:
        if b["id"] == YS_ID and min(p[0] for p in b["poly"]) < 60: b["id"] = YS_SOUTH
    # 第六轮：两翼改为自己建（见 fine）。北翼按视频 5 排窗 + 底层 = 6 层取 24 m（OSM 写 7 层；V10 t15/t16、V06 t0、V03 t96 都数出 5 排 + 底层）。
    CUSTOM.add(YS_ID); CUSTOM.add(YS_SOUTH)
    # 南翼西端外的砖红色铺装三角场、白顶车棚、东侧停车场 [V06 t8/t11 正俯视、V07 t190、卫星图]
    YS_BRKP = [(46.8, -296.5), (52.5, -301.5), (52.5, -316.5), (47.2, -317.5), (41.2, -315.0)]                              # 西边线沿停车场路缘，南接车棚北端 [卫星图、V06 t8]
    YS_GDN = [(43.6, -317.0), (47.2, -318.0), (52.8, -317.5), (57.5, -339.5), (51.5, -341.5), (37.6, -335.6)]      # 西车棚与楼之间的绿地，种一棵棵修剪灌木 [V06 t8、卫星图]
    YS_LOT = [(191.0, -313.0), (210.0, -319.0), (203.0, -342.0), (197.5, -368.0), (184.0, -364.0), (182.5, -350.0), (186.0, -332.0)]
    # 两翼东端之间的矮楼（OSM"校史纪念馆"）：深红褐色面砖 #643d35（V10 t28 近景；受光面提亮），平顶浅灰屋面，高度只到北翼一半左右 → 3 层约 11 m（估）；朝东立面有深色横向玻璃带
    STYLE[YS_BRICK] = dict(h=11.0, fh=3.6, wall="#7a463c", facade="band", pier=99.0, roofcol="#b5b2aa")
    CUSTOM.add(YS_WHITE); CUSTOM.add(YS_NINE)

if PHASE == "ground":
    for (i, j) in raster(YS_BRKP): COL[i, j] = hexc("#a8553f")
    for (i, j) in raster(YS_GDN): COL[i, j] = hexc("#55853a")
    for (i, j) in raster(YS_LOT): COL[i, j] = hexc("#6f7276")

if PHASE == "ground05":
    for i2 in range(max(0, int((34-X0)*2)), min(NX*2, int((212-X0)*2))):
        for j2 in range(max(0, int((-372-Y0)*2)), min(NY*2, int((-296-Y0)*2))):
            x, y = X0+(i2+0.5)*0.5, Y0+(j2+0.5)*0.5
            if x < 58 and A_inpoly(x, y, YS_GDN): COL05[i2, j2] = hexc("#55853a")
            elif x < 55 and A_inpoly(x, y, YS_BRKP) and ((y+300) % 3.5) < 0.5: COL05[i2, j2] = hexc("#d8c9bd")      # 砖场上的浅色分缝/台阶边 [V06 t8]
            elif x > 180 and A_inpoly(x, y, YS_LOT):
                b_ = (y+318)*0.96-(x-206)*0.28; a_ = (x-206)*0.96+(y+318)*0.28                                         # 白线车位：沿停车场东缘一排、南段一排 [V07 t190、卫星图]
                if (-6.0 < a_ < 1.0 and -28 < b_ < -3 and (b_ % 2.7) < 0.5): COL05[i2, j2] = hexc("#dcdcd8")

if PHASE == "fine":
    YS = {}; s = 0.5
    # ====================== 艺设楼南、北两翼（第六轮重做）======================
    # 米黄墙；每层一长排"窄墙垛 + 深色竖窗"，楼板处是宽实墙带；两端和折角处留大片实墙；平屋顶浅米色、带约 8 m 见方的深色分格缝，四周高女儿墙 [V06 t0/t8、V07 t190、V10 t15/t16]。北翼屋面现在有光伏 [V03 t96]。
    YW = H3("#e0d5bf"); YWD = H3("#cbbfa8"); YG = H3("#232d36", 1); YRF = H3("#d2c4b0"); YRL = H3("#85796a"); YPV = H3("#5b7596")
    def ys_wing(poly, hh, ax_n, frames, glass=None, solidE=False, pv=False):
        import_edges = [(poly[q], poly[(q+1) % len(poly)]) for q in range(len(poly))]
        def wall(x, y, z, n):
            best = min(import_edges, key=lambda e: A_dseg(x, y, e[0][0], e[0][1], e[1][0], e[1][1])); (x1, y1), (x2, y2) = best
            L = math.hypot(x2-x1, y2-y1); t = ((x-x1)*(x2-x1)+(y-y1)*(y2-y1))/max(L, 0.1); zf = z % 3.9; my = (y1+y2)/2; mx = (x1+x2)/2
            if z > hh-1.3: return YW
            if z < 0.6: return YWD
            for fx, fy in frames:                                               # 端面：四周厚白框，里面每层满宽大玻璃、薄楼板 [V10 t15/t16；V06 t0/t8 西端]
                if math.hypot(mx-fx, my-fy) < 4:
                    if t < 2.5 or t > L-2.5 or z < 4.2 or z > hh-2.0: return YW if not (z < 3.4 and L*0.4 < t < L*0.75) else H3("#b9b9b4")
                    return YWD if zf < 1.1 else (YW if (t % 4.5) < 0.6 else YG)
            if solidE and mx > 180: return YW
            if L < 9: return YG if (1.0 <= zf < 2.9 and (t % 3.0) < 1.6) else YW
            if glass and glass[0] <= x < glass[1] and y < glass[2] and n[1] < 0 and 0.6 < z < hh-3.5: return H3("#2a3b48", 1) if (z % 2.0) >= 0.5 else H3("#6b7780")   # 南立面中部通高的深色玻璃门厅 [V07 t190]
            if t < 3.0 or t > L-3.0: return YW
            if 1.0 <= zf < 3.0: return YW if (t % 1.9) < 0.6 else YG
            return YW
        cc = raster_s(poly, s); er = _erode(set(cc), 6)
        def roof(x, y):
            u = x*ax_n[0]+y*ax_n[1]; v = -x*ax_n[1]+y*ax_n[0]; d = er.get((int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s))), 0)
            if pv and d >= 6 and (v % 4.0) < 2.8 and (u % 9.0) > 0.8: return YPV
            return YRL if d >= 2 and ((u % 8.0) < 0.5 or (v % 8.0) < 0.5) else YRF
        return fine_building(YS, [poly], s, lambda x, y: hh, wall, roof, parapet=YW)
    for b in sd["buildings"]:
        if b["id"] == YS_ID: ys_kn = ys_wing(b["poly"], 24.0, (0.99, -0.1), [], None, True, True)
        elif b["id"] == YS_SOUTH: ys_ks = ys_wing(b["poly"], 19.5, (0.97, -0.26), [(59.5, -299.7), (174.0, -372.7)], (84.0, 97.0, -338.0))
    A_obox(YS, s, (107.0, -347.5), (0.96, -0.27), (-0.27, -0.96), 0, 8.5, 0, 6.5, ys_ks+19.5, ys_ks+22.3, YW); A_obox(YS, s, (171.5, -316.5), (0.98, 0.17), (0.17, -0.98), 0, 5.0, -3.0, 4.0, ys_kn+24.0, ys_kn+26.8, YW)   # 屋顶楼梯间 [卫星图、V07 t190]
    for x_, y_ in ((46.0, -321.0), (49.5, -322.0), (44.5, -325.0), (48.5, -326.5), (43.0, -329.5), (46.5, -331.0), (50.5, -331.5), (41.5, -334.0), (45.5, -336.0), (50.0, -337.0), (53.5, -335.5)):   # 单株位置按 V06 t8 相对关系估
        A_tree(YS, s, x_, y_, 2.2, 1.2, "ball", "#3b6b2c", "艺设楼西灌木")
    # 南翼西侧（与停车场东边线平行）、东侧两条白顶停车棚，位置和长度按卫星图 z19 裁图直接量 [V06 t8/t11、V07 t190、卫星图]
    for (ox, oy, ux_, uy_, L_, w_) in ((40.3, -315.6, -0.332, -0.943, 20.5, 2.8), (192.5, -367.3, -0.30, -0.954, 12.0, 3.0)):
        zg = ground_top(ox, oy)
        A_obox(YS, s, (ox, oy), (ux_, uy_), (-uy_, ux_), 0, L_, 0, w_, zg+2.5, zg+3.0, H3("#efeeea"))
        for q in range(0, int(L_)+1, 4):
            for o_ in (0.0, w_-0.5): A_obox(YS, s, (ox, oy), (ux_, uy_), (-uy_, ux_), q, q+0.5, o_, o_+0.5, zg, zg+2.5, H3("#c9ccd0"))
    bw = next((b["poly"] for b in sd["buildings"] if b["id"] == YS_WHITE), None); b9 = next((b["poly"] for b in sd["buildings"] if b["id"] == YS_NINE), None)
    # ====================== 小白楼（V03 t36 与 V10 t2 放大_小白楼南立面、V04 t16 放大_小白楼与红檐楼、V10 t6 放大_小白楼屋顶）======================
    # 3 层旧长条楼，层高 3.3 m：南立面窗间是发灰的白色竖墙垛（开间约 3.4 m，约 9–10 开间）、窗洞深色，二三层窗下各一排红瓦小披檐，檐口通长一圈红瓦檐；屋面风化发黄的灰色 #a48f73。
    # 北、西立面没有素材：做成同色白墙点窗 + 同一圈红檐。北侧 4 个凸出小体块已含在 OSM 轮廓的凹凸里，不另加。
    if bw:
        WW = hexc("#c8c4bc"); RT = H3("#a8463c"); RT2 = H3("#8e3a33")
        def w_wall(x, y, z, nrm):
            if z > 9.9: return RT
            if nrm[1] < 0 and abs(nrm[1]) >= abs(nrm[0]):                       # 南立面
                zf = z % 3.3; pier = (x % 3.4) < 1.0
                if z > 3.3 and zf < 1.0 and not pier: return RT if zf > 0.5 else RT2      # 窗下红瓦披檐（一开间一片）
                if zf >= 2.9 or pier or z < 0.5: return WW + (0,)
                return H3("#2e3338") if zf >= 1.0 or z < 3.3 else WW + (0,)
            return facade_color("point", x if abs(nrm[1]) >= abs(nrm[0]) else y, min(z, 9.2), 99.0, 3.3, WW, {"bay": 3.4})
        fine_building(YS, [bw], s, lambda x, y: 10.5, w_wall, lambda x, y: H3("#a48f73"))
        cells = set(raster_s(bw, s)); kb = None
        for (i, j) in cells:                                                    # 披檐和檐口向南挑出一格（0.5 m）
            if (i, j-1) not in cells:
                if kb is None: kb = int(round(max(ground_top(X0+(a+0.5)*s, Y0+(b+0.5)*s) for a, b in cells)/s))
                x = X0+(i+0.5)*s
                for z_ in (3.5, 6.8):
                    if (x % 3.4) >= 1.0: YS[(i, j-1, kb+int(z_/s))] = RT
                YS[(i, j-1, kb+20)] = RT; YS[(i, j-1, kb+19)] = RT2
    # ====================== 学生公寓 9 号楼 = 湖北岸的"红檐白楼"（V04 t16 放大_小白楼与红檐楼、V10 t22、V10 t2、V03 t36 左缘）======================
    # 白墙、平屋顶，女儿墙一圈大红色，各层窗下栏板是红色横带；层数取 4 层（依据表；V04 能数出 3 条红带 + 红女儿墙，底层被树挡）→ 13.2 m（估）。
    # 建筑表原来写的 6 层灰瓦坡顶与实拍不符。红色 #c23a3a 为目视估（V10 t22 取样 #bf6563 偏淡）。红带只在南、东立面有素材，北、西立面只做红女儿墙。
    if b9:
        W9 = hexc("#e8e6e0"); R9 = H3("#c23a3a")
        def n_wall(x, y, z, nrm):
            if z > 12.4: return R9
            south = nrm[1] < 0 and abs(nrm[1]) >= abs(nrm[0]); east = nrm[0] > 0 and abs(nrm[0]) > abs(nrm[1])
            if (south or east) and z > 3.3 and (z % 3.3) < 0.7: return R9
            return facade_color("point", y if abs(nrm[0]) > abs(nrm[1]) else x, z, 99.0, 3.3, W9, {"bay": 3.3})
        fine_building(YS, [b9], s, lambda x, y: 13.2, n_wall, lambda x, y: H3("#b5b2aa"), parapet=R9)
    # ====================== 艺设楼东端细部（V04 t16 放大_艺设楼朝湖东端、V10 t28、V10 t2）======================
    # 北翼东端墙角底部的橙色色块 #e77616（约 3 × 3 m）；砖红矮楼北侧通到两翼之间平台的红褐色大台阶（宽约 8 m、升约 4 m，估）和台阶上方的灰色平顶雨篷。
    zg = ground_top(187, -313)
    for q in range(4):                                                         # 北翼东端实墙上一列 4 个凹廊：深色洞口 + 浅色水平栏板（V04 放大图；每个约 7 × 2.4 m 为估。方块里做成贴在墙面外一格的深色块）
        A_obox(YS, s, (188.6, -313.0), (0.18, 0.98), (0.98, -0.18), 4.5, 12.0, 0.0, 0.6, zg+7.8+q*3.9, zg+11.2+q*3.9, lambda a, b, z: H3("#d5d1c2") if z < 1.0 else H3("#33383d"))
    A_obox(YS, s, (188.0, -313.0), (0.18, 0.98), (0.98, -0.18), 0.0, 3.5, 0.0, 0.8, zg, zg+3.5, H3("#e77616"))
    O_, u_, v_ = (184.0, -321.5), (-0.98, 0.18), (0.18, 0.98)                   # 台阶自东向西升
    A_obox(YS, s, O_, u_, v_, 0.0, 10.0, -4.0, 4.0, zg-1.0, zg+4.0, lambda a, b, z: A_mix("#8a4a3c", 1.0 if int(a/0.5) % 2 else 0.9) if z-1.0 <= a*0.4 else None)
    A_obox(YS, s, O_, u_, v_, 9.0, 15.0, -3.0, 3.0, zg+7.0, zg+7.5, H3("#9a9a96"))
    for a_, b_ in ((9.2, -2.8), (9.2, 2.6), (14.6, -2.8), (14.6, 2.6)): A_obox(YS, s, O_, u_, v_, a_, a_+0.5, b_, b_+0.5, zg+3.0, zg+7.0, H3("#be6335"))   # 橙色钢架门廊柱（V10 t28）
    fine_mesh(YS, s, "小白楼九号楼艺设楼细部"); A_clear(YS, s, "小白楼、9号楼、艺设楼东端细部")
    # ====================== 把楼半遮住的大树（V04 t16：小白楼四周树冠高过屋面；V10 t2、t22：北岸连片高树）======================
    # 树位按卫星图树冠估，高 11–13 m（高过小白楼 10.5 m 的檐口）。原有的树（卫星识别，6–10 m）不动。
    YT = {}
    for x, y, h, r in ((288.5, -288.5, 12, 4.0), (297.0, -290.5, 12.5, 4.2), (305.5, -292.5, 12, 4.0), (314.5, -294.0, 11.5, 3.8), (340.5, -276.5, 12, 4.0), (342.5, -285.5, 11, 3.6), (289.0, -271.5, 12, 4.0),
                       (318.0, -262.0, 13, 4.2), (306.0, -261.0, 13, 4.2), (270.0, -240.0, 13, 4.2), (282.0, -238.5, 12, 4.0), (296.0, -236.5, 12.5, 4.0), (256.0, -242.0, 12, 4.0), (308.0, -242.0, 12, 4.0),
                       (196.0, -318.0, 10, 3.6), (194.5, -333.0, 10, 3.6), (191.5, -348.0, 9.5, 3.4), (198.0, -304.0, 10, 3.6)):       # 最后 4 株：艺设楼东端与湖之间路边的一排大树（V04 放大图）
        A_tree(YT, s, x, y, h, r, "round", "#34722c", "北岸/西岸大树")
    fine_mesh(YT, s, "北岸大树"); A_clear(YT, s, "北岸与艺设楼前大树")
    for m_ in A_LOG: print(m_)
