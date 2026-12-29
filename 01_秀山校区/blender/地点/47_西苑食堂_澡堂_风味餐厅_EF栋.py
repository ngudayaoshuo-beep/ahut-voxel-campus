# -*- coding: utf-8 -*-
"""地点模块（第六轮新建）：六七食堂北面的西苑食堂、第一学生澡堂、风味餐厅，以及学生公寓 E、F 栋。以前没有任何模块管，是通用方盒子。
依据：[V09 t24] 从西南看三栋低层砖楼的屋面、南立面；[V07 t22.3/t23.5] E/F 南立面、东端、弧形屋面；[V03 t72] E/F 中部高塔、屋面光伏、西段；[卫星] 轮廓与北立面。
位置：OSM 比实际偏西，E/F 统一东移 8 m（V07 反算 E 栋东南角 x≈380，与卫星扣倾斜后一致）；三栋低层按卫星扣倾斜，±1.5 m。"""
if "v29_vol" not in globals(): exec(compile(open(os.path.join(HERE, "地点", "29_东区补建工具.py"), encoding="utf-8").read(), "29_", "exec"), globals())

if PHASE == "early":
    for i47 in (1231062154, 1231062155, 1231062156, 1564890639, 1564890638): CUSTOM.add(i47)
    v29_clear([(299.0, 321.0, 124.0, 156.5), (323.0, 384.0, 124.0, 158.0), (296.0, 381.0, 187.0, 211.0), (294.0, 380.0, 230.0, 253.0)], 1.5)
    # 风味餐厅北、E 栋南的密林和两排行道树 [V07 t22.3、V09 t18、卫星]：卫星识别漏掉的补齐，株距 6 m
    # F 组复核：[V08 t25.5/t26] 是树冠相接的两三排大树（冠径 6–8 m），不是稀疏小树 → 改大乔木并错开
    c47_t = random.Random(47)
    for x in range(301, 398, 6):
        for (dx_, y, k_) in ((0, 162.0, 0), (3, 171.5, 0), (0, 178.0, 0 if x > 332 else 1)):
            if y > 175 and 319 < x < 331: continue                                        # E 栋中部塔楼前留出入口小路
            v29_tree(x+dx_+c47_t.uniform(-.8, .8), y+c47_t.uniform(-.8, .8), k_, 4.0)
    for y in range(122, 226, 6): v29_tree(293.5-max(0, min(7, (y-122)*0.09))+c47_t.uniform(-.6, .6), float(y), 0, 4.0) if not 209 < y < 229 else None    # 沿路西侧一长排大树 [V08 t25.5、V09 t13、卫星 x 286–298]
    v29_tree(286.5, 236.0, 0, 3.0); v29_tree(290.0, 240.5, 0, 3.0); v29_tree(288.0, 243.5, 0, 3.0); v29_tree(291.0, 234.0, 0, 3.0); v29_tree(286.0, 230.5, 1, 3.0)          # F 栋西端前绿岛上一大丛 [V09 t13/t14、V08 t28]
    for (x, y) in ((384.0, 186.0), (385.0, 193.0), (386.0, 200.0), (384.5, 207.0), (385.0, 215.0), (384.0, 223.0), (386.0, 180.0)): v29_tree(x, y, 1, 4)

if PHASE in ("ground", "ground05"):
    def c47_ground(x, y):
        if 165.0 <= y < 169.0: return None                                                                       # 东西向小路保留
        # F 组订正：E、F 两栋之间西段是浅灰硬地，停几排电动车；北侧沿 F 栋是草坪，西北角扇形绿岛带绿篱、浅色路缘 [V09 t13/t14、V08 t28]；东段（塔楼以东）只见阴影，仍按绿地
        c_ = "#c3beb5" if v29_noise(x, y, 7) else "#bab5ab"
        if 283.0 <= x < 299.0 and 211.0 <= y < 226.0 and y < 213+(x-283)*3: return c_ if not (y >= 225.0) else "#d8d4ca"
        if 299.0 <= x < 327.0 and 211.5 <= y < 224.0: return c_ if y < 223.5 else "#d8d4ca"
        if 329.5 <= x < 332.0 and 211.0 <= y < 234.0: return "#a9a49b"                                              # 南北向小路 [卫星 x≈331、y 205–220 的浅线]
        if 283.0 <= x < 294.0 and 226.0 <= y < 229.0: return "#8f9a55" if v29_noise(x, y, 3) else "#6f9a42"
        if 322.5 <= x < 325.5 and 160.0 <= y < 187.0: return "#bfa592"                                            # 通向 E 栋中部入口的小路 [卫星]
        if 294.0 <= x < 384.0 and 158.5 <= y < 262.0: return "#5c9a40" if v29_noise(x, y) else "#4f8636"           # E、F 栋四周绿地（南侧是密林）[V07 t22.3、V08 t27]；E 与 F 之间地面画面里看不全，按绿地（大概）
        return None
    v29_paint((283.0, 384.0, 158.0, 262.0), c47_ground)

if PHASE == "fine":
    def c47_fine():
        D = {}; BR = "#b2654f"; GL = v29_col("#26343c", 1, 1); WH = v29_col("#dedcd6")
        def wall(tg, x, y, z, sd_, H_):
            if z < 0: return v29_col("#8b8a86")
            if z > H_-0.9: return WH                                                                            # 白色檐口带 [V09 t24]
            b_ = v29_col(BR if v29_noise(x+z, y+z, 4) else "#9c4e3e")
            t_ = y if sd_ in "EW" else x
            if tg == "X" and sd_ == "S":                                                                        # 西苑食堂南面：上层 4 扇窗，下层灰色门面，东端绿、红招牌玻璃楼梯间
                if x >= 317.0: return v29_col("#1f8a4c") if 4.6 <= z < 6.0 else (v29_col("#c23a35") if 2.8 <= z < 3.8 else GL)
                if z < 3.6: return v29_col("#9b9a98") if 308 <= x < 316 and z > 2.6 else (GL if (x-305) % 4 > 1.0 else b_)
            if tg == "Y": return WH if 2.6 <= z < 3.4 and (t_ % 9.0) < 5.0 and sd_ == "S" else b_                     # 澡堂：高处条形百叶，砖墙为主
            if tg == "F": return GL if 1.2 <= z % 4.0 < 3.0 and t_ % 4.0 < 1.6 else b_                                # 风味餐厅东墙砖红带窗 [V07 t22.3]；其余面被树挡住，同款推定
            return GL if 1.2 <= z % 4.0 < 2.8 and 1.0 <= t_ % 4.0 < 2.6 else b_
        def roof(tg, x, y):
            if tg == "F": return v29_col("#e6eff1") if x % 6.0 >= 0.5 else v29_col("#d8e5e9")                         # 近白色光滑弧形屋面，只有很淡的接缝 [V08 t25.5/t26、V03 t73、V07 t23.5]
            if tg == "X": return v29_col("#a9a7a3") if (abs(x-313) < 4.5-abs(y-143)*0.25 or abs(x-311.5) < 1.2 and y < 138) else v29_col("#5b5b62")   # 深色防水 + 中间一片浅灰补痕 [V09 t24、卫星]
            if tg == "Y2": return v29_col("#a49d92")
            if tg == "Y4": return v29_col("#4a5054") if y % 1.5 >= 0.5 else v29_col("#5d6468")                        # 深色瓦条屋面 [V07 t23.5]
            return v29_col("#6d6d70") if v29_noise(x*0.5, y*0.5, 6) else v29_col("#77777a")
        arch = lambda x, y: 8.0 + 2.4*(1-((x-372.5)/11.0)**2)
        v29_vol(D, [([(304.5, 124.0), (321.0, 124.0), (321.0, 156.5), (299.0, 156.5)], 8.5, "X", WH)], wall, roof, q=30)
        b2 = v29_vol(D, [((324.0, 345.0, 124.0, 146.0), 5.5, "Y", WH), ((333.0, 351.0, 151.0, 158.0), 5.5, "Y", WH), ((350.5, 361.5, 146.0, 158.0), 5.5, "Y4", WH),
                         ((324.0, 333.0, 145.0, 158.0), 7.0, "Y2", WH)], wall, roof, q=30)
        v29_vol(D, [((361.5, 383.5, 132.0, 156.5), arch, "F", None)], wall, roof, q=30)
        if b2 is not None:                                                                                     # 澡堂屋顶两只带锈的白水箱，支在架子上 [V09 t24]
            for x in (333.0, 336.5): v29_box(D, x, x+3.0, 138.5, 141.5, 7.0, 9.5, H3("#d6d2cc"), base=b2); v29_box(D, x, x+3.0, 138.5, 141.5, 9.5, 10.0, H3("#a8644a"), base=b2)
            for (x, y) in ((333.0, 138.5), (339.0, 138.5), (333.0, 141.0), (339.0, 141.0)): v29_box(D, x, x+0.5, y, y+0.5, 5.5, 7.0, H3("#8d6a5a"), base=b2)
        # 西苑食堂屋顶满铺光伏：两大片、中间一条南北向通道，四周留边 [V08 t25.5/t26]（V09、卫星拍得早，还没有）
        g47 = float(np.percentile([ground_top(x, y) for x in range(303, 321, 3) for y in range(126, 156, 4)], 30)) if v29_in(310, 140) else None
        if g47 is not None:
            for i in range(int((301-X0)*2), int((319-X0)*2)):
                for j in range(int((126-Y0)*2), int((154.5-Y0)*2)):
                    x, y = X0+(i+0.5)*0.5, Y0+(j+0.5)*0.5; xl = 304.5-(y-124.0)*5.5/32.5+1.5
                    if x < xl or 310.5 <= x < 311.0 or x >= 317.0 and y > 132 or x >= 318.5 or (y-126) % 9.5 > 9.0: continue
                    ln = (i % 3 == 0) or (j % 4 == 0); D[(i, j, int(round((g47+9.5)/0.5)))] = v29_col("#7c879c" if ln else "#3b4663", 1, 0 if ln else 1)
        # ---- E、F 栋：6 层，南北两面都是一排排凹阳台/洞口（3.5–3.6 m 一格），东端 7 m 白墙两列小窗，中部高出一层的白塔（南面白格大窗 + 一列小窗），四坡顶；
        # V07 是砖红瓦、没有光伏；最新的 [V03 t72] 屋面偏深褐、南坡铺满光伏 —— 以最新为准
        RF = "#8a5f55"
        bE47 = v29_dorm(D, [dict(r=(329.0, 378.0, 195.0, 211.0), roof="hip", col=RF, S=(329.0, 371.5), N=(333.0, 378.0), pv=True, slope=0.4, rise=3.0),
                     dict(r=(378.0, 381.0, 195.0, 203.0), roof="flat", col="#8f8a84"),
                     dict(r=(296.0, 321.0, 190.0, 203.5), roof="hip", col=RF, S=(301.0, 321.0), N=(296.0, 321.0), pv=True, slope=0.4, rise=2.6)],
                 [dict(r=(321.0, 329.0, 187.0, 203.5), side="S", grid=3.6, off=1.8, col2=322.6, eye=False)], tower_up=3.4)
        bF47 = v29_dorm(D, [dict(r=(331.0, 377.5, 237.0, 252.5), roof="hip", col=RF, S=(331.0, 371.0), N=(335.0, 377.5), pv=True, slope=0.4, rise=3.0),
                     dict(r=(377.5, 380.5, 237.0, 244.5), roof="flat", col="#8f8a84"),
                     dict(r=(294.0, 325.0, 230.0, 245.0), roof="hip", col=RF, S=(299.0, 325.0), N=(294.0, 325.0), pv=True, slope=0.4, rise=2.8)],
                 [dict(r=(325.0, 331.0, 234.0, 249.0), side="S", grid=0.0, off=0.0, col2=326.6, eye=False)], tower_up=3.4)
        # F 组补：F 栋塔楼南面是两列小窗、没有玻璃格 [V08 t28/t28.5]；E、F 西端白墙每层一扇小窗 [V09 t13]；塔楼东侧墙上层每层两扇小窗 [V03 t74]
        def c47_win(x0_, x1_, y0_, y1_, bz):
            for f_ in range(6):
                for i in range(int(math.floor((x0_-X0)*2)), int(math.ceil((x1_-X0)*2))):
                    for j in range(int(math.floor((y0_-Y0)*2)), int(math.ceil((y1_-Y0)*2))):
                        for k in range(3):
                            c = (i, j, int(round(bz/0.5))+int(round((f_*3.4+1.1)/0.5))+k)
                            if c in D: D[c] = v29_col("#1f2b36", 1, 1)
        bF = [bF47, bE47]
        if bF47 is not None and bE47 is not None:
            c47_win(328.6, 330.0, 234.0, 234.5, bF[0]); c47_win(294.0, 294.5, 233.0, 234.5, bF[0]); c47_win(296.0, 296.5, 193.0, 194.5, bF[1])
            for (y0_, b0_) in ((237.0, bF[0]), (195.0, bF[1])): c47_win(380.5 if y0_ > 200 else 381.0, 381.0, y0_+3, y0_+4.5, b0_)
        # E、F 之间硬地上三排电动车 [V09 t14]，西北绿岛边的绿篱、F 栋南门前棕榈（小冠）；两栋之间东端的灰蓝顶小棚 [卫星 (370–377,213–217)]
        v29_bikes(D, 300.0, 222.0, 326.0, 222.0, 0.9); v29_bikes(D, 298.0, 218.5, 324.0, 218.5, 1.0); v29_bikes(D, 303.0, 213.0, 326.0, 213.0, 1.2)
        for q_ in range(22):
            t_ = q_/21*1.6; v29_ball(D, 295.0-12.0*math.sin(t_), 239.0-13.0*math.cos(t_), 0.8, "#4d8a2f", h=1.2)
        v29_ball(D, 303.5, 228.0, 1.6, "#3a6b2c", h=1.5, trunk=1.8)
        v29_box(D, 370.5, 378.5, 214.0, 219.0, 2.5, 3.0, H3("#8d99ab")); [v29_box(D, x, x+0.5, y, y+0.5, 0, 2.5, H3("#b9bcc0")) for x in (370.5, 378.0) for y in (214.0, 218.5)]
        fine_mesh(D, 0.5, "西苑澡堂风味EF栋")
    c47_fine()
