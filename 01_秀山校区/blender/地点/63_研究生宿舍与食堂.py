# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。第六轮（xs6 E 组）新建：田径场北面的四栋"工"字形研究生宿舍和研究生食堂。
原来没有任何模块管它们，通用流程建成灰顶白盒子，而成片 128–145 秒一直在画面右侧。须排在 60、62 之后加载。
依据：[V07 t182] 自东南东俯看（南面、东山墙、屋顶全清楚）；[V03 t50] 右下角南面近景；位置用 OSM 轮廓（V07 t182 相机反解核对，差 ≤5 m）；[卫星]。北面、西山墙没有近景 → 北面按南面的窗、西山墙做平墙。"""
if PHASE == "early":
    W63 = {"X": [(-466.0, -408.0, 50.5, 66.5, 92.0, 110.0, -423.0, -412.0), (-393.0, -343.0, 51.0, 66.0, 94.0, 110.0, -386.0, -376.0),
                 (-394.0, -338.5, 138.5, 154.0, 179.5, 198.0, -354.0, -344.0), (-323.0, -271.5, 139.0, 154.0, 181.5, 198.0, -314.0, -302.0)]}      # x0,x1,南楼 y0,y1,北楼 y0,y1,连廊 x0,x1（OSM 1565104913–16）
    for i_ in (1565104913, 1565104914, 1565104915, 1565104916, 1216773030): CUSTOM.add(i_)
    trees[:] = [t for t in trees if not (-470 < t[0] < -245 and 48 < t[1] < 200)]                          # 楼影里误认的树；楼间的树下面按影像补
    for (x_, y0_, y1_) in ((-402.5, 52, 196), (-396.0, 52, 196), (-333.0, 52, 196), (-327.0, 52, 196), (-471.0, 45, 110)):      # 楼间南北向小路两侧的行道树 [卫星：x -402…-394、-333…-326 两条绿带]
        for q in range(int((y1_-y0_)/7)): trees.append([x_, y0_+q*7.0, 2])
    for x_, y_ in ((-368, 74), (-360, 78), (-352, 74), (-350, 84), (-366, 86), (-440, 76), (-452, 80), (-432, 82), (-448, 72), (-300, 112), (-292, 120), (-284, 114), (-272, 118), (-262, 112), (-242, 96), (-238, 84), (-240, 72), (-236, 60), (-243, 108)): trees.append([x_, y_, 1])      # 楼间院子、食堂东侧和北侧的树 [V07 t182、卫星]
if PHASE == "fine":
    def w63_dorm(D, x0, x1, y0, y1, base, tx):
        """一栋六层宿舍：东西向，檐口 19.5 m，双坡灰瓦顶，南坡铺光伏板。tx = 楼梯间塔楼中心 x。"""
        s = 0.5; EV = 19.5; ym, hw = (y0+y1)/2, (y1-y0)/2; WALL, RIB, WIN, FRM, GAB, TILE, PV, PVL = H3("#ddd8cd"), H3("#efece4"), H3("#33404f", 1), H3("#f4f4f2"), H3("#94969b"), H3("#8b837c"), H3("#3d4b63", 1), H3("#c5c9ce")
        rise = lambda y: 3.8*max(0.0, 1-abs(y-ym)/hw)
        def wall(x, y, z, n):
            if z > EV: return GAB                                                      # 山墙三角：灰色 [V07 t182]
            if abs(n[1]) > 0.5 and not (abs(n[0]) > 0.5):                               # 南（北）面：每开间约 3.6 m，竖向白肋 + 每层一个白框窗，窗下空调格暗
                t = (x-x0) % 3.6; f = z % 3.25
                if t < 0.5: return RIB
                if f < 0.5: return RIB
                if 1.0 <= t < 2.9 and 1.2 <= f < 2.75: return FRM if (t < 1.4 or f < 1.6) else WIN
                return H3("#b9b4ab") if t >= 2.9 and f < 1.6 else WALL
            if n[0] > 0.5 and y > ym-0.5:                                              # 东山墙北半：灰色格构面板 + 白色层间线，旁边一条竖排小窗 [V07 t182]
                f = z % 3.25; t = y-ym
                if 0.6 <= t < 1.6: return WIN if 1.0 <= f < 2.4 else H3("#e9e1d2")
                if 2.2 <= t < hw-0.8 and 1.0 < z < EV-3.5: return FRM if f < 0.6 else H3("#85888f")
            return H3("#e9e1d2") if abs(n[0]) > 0.5 else WALL
        def roof(x, y):
            t = y-y0                                                                    # 南坡：四组 × 三排光伏板，檐口一条灰瓦 [V07 t182、V03 t50]
            if 1.5 <= t < hw-0.8 and x0+4 < x < x1-6 and abs(x-tx) > 3.5: return PVL if ((x-x0-4) % 11.0) < 0.6 or ((t-1.5) % 2.0) < 0.3 else PV
            return TILE
        fine_building(D, [[(x0, y0), (x1, y0), (x1, y1), (x0, y1)]], s, lambda x, y: EV+rise(y), wall, roof, base)
        for (cx, cy, lx, ly, h) in ((tx, y0+1.5, 5.0, 4.0, 22.5), (x1-6.0, y1-1.0, 9.0, 5.0, 22.5), (x0+3.0, y1-1.0, 5.0, 4.0, 22.0)):      # 高出屋面的白色楼梯间/水箱间 [V07 t182；西端一个按卫星]
            for i in range(max(0, int((cx-lx/2-X0)*2)), min(NX*2, int((cx+lx/2-X0)*2))):
                for j in range(max(0, int((cy-ly/2-Y0)*2)), min(NY*2, int((cy+ly/2-Y0)*2))):
                    ed = min(i-int((cx-lx/2-X0)*2), int((cx+lx/2-X0)*2)-1-i, j-int((cy-ly/2-Y0)*2), int((cy+ly/2-Y0)*2)-1-j) == 0
                    for k in range(0, int(h*2)):
                        if ed or k == int(h*2)-1: D[(i, j, int(round(base*2))+k)] = WIN if (cy < ym and ed and 4 <= k < 40 and k % 6 in (2, 3) and abs(i-int((cx-X0)*2)) <= 1) else H3("#ece6da")
    def w63_all():
        s = 0.5; D = {}
        for (x0, x1, ya, yb, yc, yd, la, lb) in W63["X"]:
            if not (X0+20 < x0 and x1 < X0+NX-20 and Y0+20 < ya and yd < Y0+NY-20): continue
            base = max(ground_top(x, y) for x in (x0, (x0+x1)/2, x1) for y in (ya, yb, yc, yd)); tx = (la+lb)/2
            w63_dorm(D, x0, x1, ya, yb, base, tx); w63_dorm(D, x0, x1, yc, yd, base, tx)
            # 两栋之间三层高的平顶连接体，奶油色，屋顶有女儿墙和小机房 [V07 t182]
            fine_building(D, [[(la, yb), (lb, yb), (lb, yc), (la, yc)]], s, lambda x, y: 10.5, lambda x, y, z, n: H3("#33404f", 1) if (abs(n[0]) > 0.5 and (z % 3.4) > 1.2 and (z % 3.4) < 2.6 and ((y-yb) % 3.2) > 1.6) else H3("#e6d9c8"), lambda x, y: H3("#c2b8ac"), base, H3("#efe6d8"))
        fine_mesh(D, s, "研究生宿舍")
        # ---- 研究生食堂：粉色墙、壁柱、竖长窗；屋顶灰色分格 [V07 t182 南面与东面、卫星] ----
        C = {}; cx0, cx1, cy0, cy1 = -318.0, -249.0, 64.0, 102.0
        if X0+20 < cx0 and cx1 < X0+NX-20 and Y0+20 < cy0 and cy1 < Y0+NY-20:
            PK, PKL, GL_, FR = H3("#d9ab9a"), H3("#e6c0b0"), H3("#2c3a48", 1), H3("#8f6f64"); HC = 13.0
            def cw(x, y, z, n):
                if n[0] > 0.5 and x > cx1-2:                                             # 东面：上沿一排横向小方洞，下面 3 窗 + 中间大玻璃门厅 + 3 窗
                    t = y-cy0
                    if 10.0 <= z < 11.0: return FR if (3 < t < 13 and (t % 3.3) < 2.4) or (14.5 < t < 25.5) or (27 < t < 36 and (t % 3.1) < 2.3) else PK
                    if 14.0 < t < 26.0 and z < 8.0: return PKL if z > 7.4 or abs(z-4.0) < 0.3 else GL_
                    if z < 8.0 and (3 < t < 13 or 27 < t < 36) and ((t-3) % 3.4) < 2.4: return GL_ if z > 0.5 else PK
                    return PK
                if n[1] < -0.5:                                                        # 南面：壁柱间竖长窗，上沿一排小方洞
                    t = (x-cx0) % 4.3
                    if t < 1.2: return PKL
                    if 10.0 <= z < 11.0: return FR
                    if 1.0 <= z < 8.5: return GL_ if (z % 4.0) > 0.6 else PK
                    return PK
                if n[1] > 0.5: return PKL if ((x-cx0) % 4.3) < 1.2 else PK                  # 北面：卫星可见一排壁柱；窗没有依据 → 平墙
                return PK                                                                # 西面没拍到 → 平墙
            pat = lambda x, y: -285.0 < x < -266.0 and 71.0 < y < 80.0                      # 屋面偏东的下沉小天井 [V07 t182、卫星]
            b0 = fine_building(C, [[(cx0, cy0), (cx1, cy0), (cx1, cy1), (cx0, cy1)]], s, lambda x, y: 9.0 if pat(x, y) else HC, lambda x, y, z, n: cw(x, y, z, n) if (n[0] or n[1]) else H3("#e2b3a2"),
                               lambda x, y: H3("#a86f5c") if pat(x, y) else (H3("#6f6b66") if (x-cx0) % 5.0 < 0.5 or (y-cy0) % 5.0 < 0.5 else H3("#a9a299")), None, H3("#e9d6ca"))
            for (x, y, lx, ly, h, c) in ((-313.0, 68.0, 8.0, 7.0, 3.5, "#d9ab9a"), (-288.0, 70.0, 5.0, 2.5, 1.5, "#d9d9d6"), (-264.5, 76.0, 3.0, 6.0, 2.5, "#c9c6c0"), (-253.0, 90.0, 5.0, 2.0, 1.2, "#7f8890"), (-275.0, 81.5, 18.0, 1.0, 1.5, "#efe9e2")):
                f60_box(C, x, y, b0+HC, lx, ly, h, 0, c)                                    # 西南角高出屋面的楼梯间、天井边的风机和白墙 [V07 t182]
            # 食堂西北角后面的单层附属小平房：官网总平面图上有（疑为配电房），[V07 t182] 食堂右后方可见浅色平屋顶小房，[卫星] (-318…-299, 97…112)；层高 4.5 m 为估，窗没拍到 → 平墙
            b1 = fine_building(C, [[(-318.0, 104.0), (-299.0, 104.0), (-299.0, 115.5), (-318.0, 115.5)]], s, lambda x, y: 4.5, lambda x, y, z, n: H3("#dcc3b6"), lambda x, y: H3("#bcb2a8"), None, H3("#e6d8cc"))
            fine_mesh(C, s, "研究生食堂")
    w63_all()
