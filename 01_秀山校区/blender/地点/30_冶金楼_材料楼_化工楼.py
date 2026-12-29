# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。
冶金楼 / 材料楼 / 化工楼 / 化工实验楼 —— 第六轮重做：四个立面、屋顶、内院、周边地面。
依据简称：
  [V07 t21.8] / [V07 t22.3] 从南向北俯拍，西端楼梯间、南立面、低连廊屋面最清楚；
  [V01 t15] [V01 t17] 从西北俯拍，**北立面、西立面、院子西口的柱廊、东连接体朝院子的一面**全部可见（以前的依据.md 写"无依据"，有误）；
  [V03 t72] 最新屋面；[V08 t26] 西南远景；[卫星] 数据/sat_z19.jpg（同时能看到北立面和屋面）。
位置：OSM 轮廓比卫星地面偏西约 7 m；这里按卫星影像量屋顶、再扣掉倾斜位移（见 29_ 工具）得到地面位置，误差约 ±1.5 m；
用 [V07 t21.8] 反算相机后的地面正射图复核过（楼西端 x≈507，与路东人行道间距吻合）。"""
if "v29_vol" not in globals(): exec(compile(open(os.path.join(HERE, "地点", "29_东区补建工具.py"), encoding="utf-8").read(), "29_", "exec"), globals())

if PHASE == "early":
    for _i in (21485488, 21485489, 21486276, 1565100313): CUSTOM.add(_i)
    # 每栋梳子形楼：主条 x 范围、南/北两条的 y 范围、东连接体 x 范围、西端楼梯间 x 范围与南/北两座的 y 范围、低柱廊 x 范围
    C30_L = {"材料楼": dict(x=(514.0, 577.0), S=(196.0, 213.5), N=(240.5, 258.0), E=(577.0, 585.0), t=(507.0, 514.0), tS=(199.0, 216.0), tN=(243.5, 260.5), p=(513.5, 522.0)),
             "化工楼": dict(x=(513.5, 577.0), S=(290.5, 310.0), N=(336.0, 355.5), E=(577.0, 585.0), t=(506.5, 513.5), tS=(293.5, 312.5), tN=(339.0, 358.0), p=(513.5, 522.0)),
             "冶金东南块": dict(x=(601.0, 662.0), S=(57.5, 75.0), N=(103.0, 121.0), E=(662.0, 671.5), t=(594.0, 601.0), tS=(60.5, 77.5), tN=(106.0, 123.5), p=(600.0, 609.0))}
    C30_SHED = [(598.0, 601.0, 214.0, 240.0), (597.0, 600.0, 307.0, 332.0)]           # 楼东侧两条白色长棚 [卫星]
    v29_clear([(594.0, 672.0, 57.0, 124.0), (507.0, 625.0, 144.0, 174.0), (507.0, 585.0, 196.0, 261.0), (506.5, 585.0, 290.0, 358.5), (505.0, 568.0, 386.0, 397.5),
               (492.5, 507.0, 177.5, 187.5), (492.5, 507.0, 216.5, 237.5), (492.5, 507.0, 312.0, 336.0)])
    # 楼西侧与人行道之间的绿地：靠楼梯间的几棵大树 + 靠人行道一排细高小树 [V07 t21.8 正射；V01 t15]（逐棵位置按正射图量，±2 m）
    for (x, y, k_) in ((501.5, 194.0, 0), (505.0, 192.0, 1), (502.0, 206.0, 1), (505.0, 211.0, 1), (501.5, 244.0, 1), (500.5, 254.0, 0), (503.5, 261.0, 0), (502.0, 268.0, 1), (506.0, 270.5, 1),
                       (502.5, 285.0, 1), (506.0, 284.0, 2), (503.0, 296.0, 1), (503.0, 305.0, 1), (503.0, 341.0, 1), (503.5, 350.0, 0), (501.0, 160.0, 1), (502.5, 167.0, 0), (503.0, 152.0, 1)): v29_tree(x, y, k_, 2.5)
    for y in (150.0, 158.0, 166.0, 174.0, 191.0, 198.0, 206.0, 213.0, 242.0, 249.0, 257.0, 265.0): v29_tree(498.0, y, 2, 2.5)
    # 楼东侧、长棚西边的树带 [卫星：x 585–592 深绿色带]
    for y in (222.0, 227.5, 233.0, 238.5, 244.0): v29_tree(589.0, y, 1, 3)
    for y in (305.0, 311.0, 317.0): v29_tree(589.5, y, 2, 3)
    # 化工楼与化工实验楼之间靠楼的一排、实验楼北面四棵 [卫星；V01 t15]
    for x in (508.0, 516.0, 524.0, 532.0): v29_tree(x, 361.5, 2, 3)
    for x in (504.0, 526.0, 543.5, 563.0): v29_tree(x, 404.0, 1, 3)

if PHASE in ("ground", "ground05"):
    def c30_ground(x, y):
        # ---- 内院：沥青停车院 [V07 t21.8、V01 t15 从西口能看到沥青地面；卫星上院子朝西敞开]；靠东一半是绿地（[卫星] 院内 x>530 有绿色 —— 大概）
        for L_ in C30_L.values():
            if L_["p"][0] <= x < L_["E"][0] and L_["S"][1] <= y < L_["N"][0]:
                return "#5f6266" if x < 540 or x > 600 and x < 625 else ("#4f9238" if v29_noise(x, y) else "#438433")
        # ---- 楼梯间西侧的院子入口、停车位（垂直停车，白线）[V07 t21.8 正射：y 217–237、178–187；V01 t15：化工楼院口 y 312–336]
        for (y0_, y1_) in ((216.8, 237.4), (312.0, 336.0)):
            if 495.0 <= x < 514.0 and y0_ <= y < y1_:
                if PHASE == "ground05" and (y > y1_-5 or y < y0_+5) and (x-497.0) % 3.0 < 0.5: return "#dcdcd8"
                return "#5f6266"
        if 495.0 <= x < 606.0 and 178.0 <= y < 187.2: return "#5f6266"                  # 冶金北长条与材料楼之间的东西向通道 [卫星、V07 t21.8]
        if 499.0 <= x < 508.0 and (202.0 <= y < 205.0 or 243.5 <= y < 247.0): return "#c0ab98"   # 人行道通向楼梯间的浅色小路 [V07 t21.8 正射]
        if 495.3 <= x < 507.0 and 137.0 <= y < 360.0: return "#5ca03e" if v29_noise(x, y) else "#79a83f"        # 楼西绿地 [V07 t21.8]
        if 522.0 <= x < 577.0 and 187.2 <= y < 196.0: return "#4f9238" if v29_noise(x, y) else "#6aad45"        # 材料楼南墙根绿带 [V07 t22.3]
        # ---- 楼东侧：小路、草地 [卫星]
        if 585.0 <= x < 603.0 and (196.0 <= y < 262.0 or 281.0 <= y < 345.0):
            if 585.0 <= x < 587.0 or 593.5 <= x < 595.0: return "#cbbfae"
            if 208.0 <= y < 210.5 or 251.5 <= y < 253.5 or 299.5 <= y < 303.0: return "#cbbfae"
            return "#5ca03e" if v29_noise(x, y) else "#8f8a58"
        return None
    v29_paint((495.0, 672.0, 75.0, 360.0), c30_ground)

if PHASE == "fine":
    def c30_lab(D, name, pv, fans):
        """梳子形学院楼。5 层、檐口 20.7 m（[V07 t21.8] 楼梯间东侧第一跨能数出 5 排窗，确定）；开间 7.85 m（[卫星] 北立面窗组间距 7.6–7.9 m；主条 63 m = 8 跨）。"""
        L_ = C30_L[name]; hh, fh_, bay = 20.7, 4.0, 7.85
        X_a, X_b = L_["x"]; t0, t1 = L_["t"]
        WL, GR = "#e6e8ea", "#b4bdc6"                                                   # 白墙 / 南立面灰蓝色框架墙 [V07 t22.3]
        GL = v29_col("#17343f", 1, 1); GLB = v29_col("#132236", 1, 1); WH = v29_col("#f3f5f6")
        def wall(tg, x, y, z, sd_, H_):
            if z < 0: return v29_col(WL, 0.7)
            f_ = min(4, int(z // fh_)); zf = z-f_*fh_
            if tg == "box": return v29_col("#2f6f78", 1, 1) if (z-hh) < 3.0 else v29_col("#5d8f94")            # 楼梯间屋顶的墨绿色玻璃小房 [V07 t21.8、t22.3；V01 t17]
            if tg == "stair":                                                            # 西端楼梯间
                ys0, ys1 = (L_["tS"] if y < L_["N"][0] else L_["tN"]); u = x-t0
                if sd_ in "SN":                                                          # 南、北面都是一条通高深色玻璃带（中间一道白线），两侧白墙 [V07 t21.8 南面；V01 t17、卫星 北面]
                    if 1.5 <= u < 6.0 and z < hh-0.7: return v29_col("#dfe5ea") if 3.5 <= u < 4.0 else GLB
                    return v29_col(WL, 1.04)
                if sd_ == "W":                                                           # 西面：北半通高深蓝玻璃，南半白墙 + 每层一个楼梯间洞口 [V01 t15、t17]
                    v = (y-ys0)/(ys1-ys0)
                    if v > 0.52: return GLB if z < hh-0.7 else v29_col(WL, 1.04)
                    if 0.18 <= v < 0.36 and 1.0 <= z % 4.0 < 3.0: return GL
                    return v29_col(WL, 1.06)
                return v29_col(WL)
            if tg == "conn":                                                             # 东连接体
                if sd_ == "W":                                                           # 朝院子：米白墙 + 每层一排小方窗，约 3.2 m 一个 [V01 t15、t17]
                    if z < hh-0.7 and 1.0 <= zf < 2.5 and (y % 3.2) < 1.5: return GL
                    return v29_col("#efe6da")
                if sd_ == "N" or sd_ == "S": return v29_col(WL, 1.02)                      # 北端是整面白墙 [V01 t17、卫星]；南端没有画面，同样做成白墙（中性）
                return facade_color("point", y, max(z, 0.0), hh, fh_, hexc(WL), {})        # 东立面：没有任何画面，中性点窗
            # ---- 南、北两条主楼 ----
            if z > hh-0.7: return WH                                                       # 外挑檐口线
            u = x-X_a; n_ = int(u // bay); ph = u-n_*bay
            if sd_ == "S":
                if n_ == 0:                                                                # 第一跨：5 排通长窗 + 浅色窗下墙（空调在上面）[V07 t21.8]
                    if ph < 1.0 or ph > bay-0.5: return v29_col("#cfd4d8")
                    return GL if zf >= 1.5 else v29_col("#dcd3cf")
                if f_ == 4: return (v29_col("#e9edf0") if ph < 0.5 else GL) if zf >= 1.0 else v29_col(GR, 1.05)      # 顶层退进的通长深色窗带，细柱分格 [V07]
                if ph < 1.5: return v29_col(GR)                                             # 通高灰蓝壁柱
                g_ = int((ph-1.5)/0.5)                                                      # 白色竖线条格栅，下面 4 层连成一片 [V07 t21.8、V03 t72]
                if z > 15.5: return v29_col(GR)
                if g_ % 3 == 2: return WH
                if zf < 0.5: return WH if g_ % 2 else v29_col("#39424a")                    # 层间一排小方孔
                return v29_col("#cdbfba") if zf < 1.5 else GL                               # 窗下墙（粉白）+ 深色窗
            if sd_ == "N":                                                                 # 北立面：每跨一对深色窗，顶层窗小一些；窗间白色竖线 [V01 t15、t17；卫星]
                if ph < 1.0: return v29_col("#cdd1d6")
                w_ = (1.5 <= ph < 4.0) or (4.75 <= ph < 7.25)
                if f_ == 4: return GL if w_ and 1.5 <= zf < 3.0 else v29_col("#c3c9cf")
                if w_ and 1.0 <= zf < 3.0: return GL
                return v29_col("#f0f1f2") if zf < 0.5 else v29_col("#d6d9dd")
            if sd_ == "W" and z > 17: return v29_col(WL)
            return v29_col(WL) if sd_ == "W" else facade_color("point", y, z, hh, fh_, hexc(WL), {})
        def roof(tg, x, y):
            if tg == "box": return v29_col("#6fa3a8")
            if tg == "stair": return v29_col("#c9cbcd")
            if tg == "main":
                for (y0_, y1_) in (L_["S"], L_["N"]):
                    if pv and y0_+2.5 <= y < y1_-2.5 and X_a+3 <= x < X_b-2:                # 成排光伏 [V03 t72：材料楼两条屋面都有]
                        if (y-y0_-2.5) % 4.0 < 3.0 and (x-X_a) % 12.0 < 11.5: return v29_col("#2c3556") if (x-X_a) % 2.0 >= 0.5 else v29_col("#465072")
            return v29_col("#c7b9ae") if v29_noise(x*0.5, y*0.5, 9) else v29_col("#b8aa9f")                       # 米褐色旧防水层 [V07]
        W6 = v29_col("#f4f6f7")
        parts = [((X_a, X_b, *L_["S"]), hh, "main", W6), ((X_a, X_b, *L_["N"]), hh, "main", W6), ((*L_["E"], L_["S"][0], L_["N"][1]), hh, "conn", W6)]
        for ts in (L_["tS"], L_["tN"]):
            ym = ts[0]+(ts[1]-ts[0])*0.5
            parts += [((t0, t1, *ts), hh, "stair", W6), ((t0+0.5, t0+5.0, ym, ym+7.0), hh+3.5, "box", None)]        # 玻璃小房 4.5×7 m [卫星上屋面浅灰方块]
        b_ = v29_vol(D, parts, wall, roof, q=40)
        if b_ is None: return
        for (y0_, y1_) in (L_["S"], L_["N"]):                                              # 檐口四周外挑 1 m 的白色薄板 [V07 t21.8、V01 t17]
            v29_box(D, X_a, X_b, y0_-1.0, y0_, hh-0.5, hh+0.5, WH, base=b_); v29_box(D, X_a, X_b, y1_, y1_+1.0, hh-0.5, hh+0.5, WH, base=b_)
            if fans:                                                                       # 化工楼屋面两排排风机/风帽，间距约 7.3 m [卫星；V01 t15 屋面上的白色小件；V08 t26]
                x = X_a+4.0
                while x < X_b-2:
                    for yy in (y0_+4.5, y1_-5.5): v29_box(D, x, x+1.5, yy, yy+2.5, 0, 1.5, H3("#e8eaec"), base=b_+hh); v29_box(D, x+0.5, x+1.0, yy-2.0, yy, 0.5, 1.0, H3("#c9cdd0"), base=b_+hh)
                    x += 7.3
        for ts in (L_["tS"], L_["tN"]):                                                    # 楼梯间西南角每层一个外挑小阳台 [V07 t21.8 西缘、V01 t17]
            for f_ in range(1, 5): v29_box(D, t0-1.0, t0, ts[0], ts[0]+3.0, f_*4.0, f_*4.0+1.0, WH, base=b_)
        c30_portico(D, L_["p"][0], L_["p"][1], L_["S"][1], L_["N"][0], b_)
    def c30_portico(D, x0_, x1_, y0_, y1_, b_):
        """两条楼之间的低柱廊：褐色平屋面 + 白边梁，西侧一排柱，下面架空 [V07 t21.8、t22.3 看到屋面；V01 t15、t17 看到柱子和梁]。梁底约 4 m（估：对比楼层）。"""
        v29_box(D, x0_, x1_, y0_, y1_, 4.0, 4.5, H3("#a58f80"), base=b_)
        for xx in (x0_, x1_-0.5): v29_box(D, xx, xx+0.5, y0_, y1_, 4.0, 5.5, H3("#f3f5f6"), base=b_)
        y = y0_+0.5
        while y < y1_:
            for xx in (x0_, x1_-1.0): v29_box(D, xx, xx+1.0, y, y+1.0, -1.0, 4.0, H3("#e6e8ea"), base=b_)
            y += 6.5
    def c30_strip(D, parts, hh, nfl, roofc, over, wall_c="#dfe2e6", cream=None):
        """带窗长条楼（冶金北长条、化工实验楼）：每层通长深色带窗 + 6.5 m 一根浅色柱 + 层间浅色横带；四周外挑厚檐口。
        南面 [V07 t21.8、V03 t72]；北面 [卫星、V01 t15/t17] 同款；西端 [V01 t17] 屋面外挑、下面深色；东端没有画面，同款推定。"""
        GL = v29_col("#1a2c38", 1, 1); fh_ = (hh-1.5)/nfl
        def wall(tg, x, y, z, sd_, H_):
            if z > hh-1.5: return v29_col("#f0f2f4")
            if z < 0.5: return v29_col(wall_c, 0.75)
            t_ = y if sd_ in "EW" else x; zf = z % fh_
            if (t_-0.5) % 6.5 < 0.75: return v29_col(wall_c)
            return GL if zf >= 1.2 else v29_col(wall_c, 0.95)
        b_ = v29_vol(D, [(p_, hh, "s", v29_col("#f0f2f4")) for p_ in parts], wall, lambda tg, x, y: v29_col(roofc) if (x % 4.0 >= 0.5) else v29_col(roofc, 1.25), q=40)
        if b_ is None: return None
        (x0_, x1_, y0_, y1_) = parts[0]; C_ = v29_col("#eef1f3")
        for r_ in ((x0_-over, x1_+0.5, y0_-over, y0_), (x0_-over, x1_+0.5, y1_, y1_+over), (x0_-over, x0_, y0_, y1_)): v29_box(D, *r_, hh-1.0, hh+0.5, C_, base=b_)
        return b_
    def c30_fine():
        D = {}
        c30_lab(D, "材料楼", True, False); c30_lab(D, "化工楼", False, True)
        c30_lab(D, "冶金东南块", False, False)                                             # 屋面没有光伏的画面，保持旧防水层 [卫星、V01 t17]
        b_ = c30_strip(D, [(507.0, 605.0, 144.0, 174.0), (605.0, 625.0, 151.0, 171.0)], 12.6, 3, "#2b3043", 1.5)       # 冶金北长条；深色屋面 [V03 t72]
        if b_ is not None: c30_portico(D, 513.5, 522.0, 174.0, 196.0, b_)                     # 北长条与材料楼之间的低连廊 [V07 t21.8、卫星]
        if b_ is not None: c30_portico(D, 596.0, 604.0, 121.0, 144.0, b_)                     # 北长条与冶金东南块之间的低连廊 [卫星 x 593–602；V01 t17]
        c30_strip(D, [(505.0, 568.0, 386.5, 397.0)], 11.7, 3, "#8f8f93", 1.0, "#e8e6e0")      # 化工实验楼：同款带窗、灰平顶 [V01 t15 北面与西端、V08 t26 南面]；3 层
        for (x0_, x1_, y0_, y1_) in C30_SHED:                                                 # 楼东白色长棚：高 3 m 为估（大概是自行车棚）[卫星]
            if not v29_in(x0_, y0_): continue
            g_ = max(ground_top(x0_, y0_), ground_top(x0_, y1_)); v29_box(D, x0_, x1_, y0_, y1_, 2.5, 3.0, H3("#f4f4f2"), base=g_); y = y0_+0.5
            while y < y1_: v29_box(D, x0_+0.5, x0_+1.0, y, y+0.5, -1.0, 2.5, H3("#c9cdd0"), base=g_); y += 5.0
        # 冶金北长条北侧、材料楼南墙前的蓝色长条棚：[V07 t21.8、t22.3] 画面右侧只露出西端（x≈541 起），东端在画外，长度按 20 m 估
        v29_box(D, 541.0, 561.0, 188.0, 191.0, 2.5, 3.0, H3("#2f7fc4"))
        for x in (541.5, 547.5, 553.5, 560.0): v29_box(D, x, x+0.5, 189.5, 190.0, 0, 2.5, H3("#c9cdd0"))
        # 院口停的车、通道边成排的电动车 [V07 t21.8 正射]
        for n_, (x, y) in enumerate(((498.0, 234.5), (502.5, 234.5), (505.5, 234.5), (498.0, 219.5), (501.0, 219.5), (504.0, 220.0), (508.0, 220.5), (498.0, 332.5), (503.5, 332.0))): v29_car(D, x, y, True, n_)
        v29_bikes(D, 497.0, 186.0, 509.0, 186.0, 1.0); v29_bikes(D, 501.0, 179.0, 507.0, 179.0, 1.0)
        fine_mesh(D, 0.5, "冶金材料化工楼")
    c30_fine()
