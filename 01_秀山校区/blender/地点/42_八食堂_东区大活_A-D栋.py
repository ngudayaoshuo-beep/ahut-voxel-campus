# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。
第八食堂、东区大学生活动中心（新大活）、A–D 栋宿舍。第三轮订正：依据 = 参考/地点依据/八食堂_东区大活_A-D栋/依据.md 与 参考帧/；
核对清单 = 参考/核对_第三轮/八食堂_东区大活_A-D栋.md（下文"清单 n"指其条目号）。"估" = 素材量不出、按比例估的。
占地一律用 OSM 轮廓；轮廓内部怎么分块（礼堂/内院/高块）是按 V07 t183–184.5 斜俯和卫星图对着轮廓换算的，均为估。"""
_CAN42, _DH42 = 1216689243, 1216773034
_AD42 = (376496433, 376496432, 376496431, 376496430)
# 大活分块（米）：礼堂 = OSM 西南叶西段；低平台 = 西南叶东段（1 层）；3 层回字楼围着内院 x 65..85、y 121..135.6（卫星图量取，估）
_HALL42 = (25.5, 53.5, 96.3, 118.8); _LOW42 = (53.5, 75.0, 96.5, 112.2)
_ARC42 = [(25.5, 96.3), (25.5, 89.5), (30.0, 86.8), (36.0, 85.2), (42.0, 84.8), (48.0, 85.6), (53.0, 87.6), (57.0, 90.3), (61.0, 92.5), (75.0, 92.5), (75.0, 96.5)]   # 礼堂南侧弧形柱廊外沿：按卫星图上那条弧形边界描（屋面线，已扣斜拍偏移约 3 m，估）
_SCR42 = [(29.0, 88.5), (35.0, 86.0), (42.0, 84.8), (48.0, 85.4), (53.0, 87.4), (57.5, 89.8), (62.0, 91.2), (70.0, 91.0), (77.5, 88.5)]   # 弧形屏墙（6 m 高，比后面 1 层屋面高）：卫星图屋面线加回 4 m 斜拍偏移；东端伸出成一道独立的端墙 [V09 t10.5–11、V03 t67、V07 t185]
_R3 = lambda x0, x1, y0, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
_WING42 = [_R3(53.5, 93.4, 112.2, 121.0), _R3(53.5, 65.0, 121.0, 135.6), _R3(45.4, 104.3, 135.6, 145.4), _R3(85.0, 104.4, 112.2, 135.6), _R3(93.4, 104.4, 102.2, 112.2)]

if PHASE == "early":
    P42 = {b["id"]: [tuple(q) for q in b["poly"]] for b in sd["buildings"] if b["id"] in (_CAN42, _DH42) + _AD42}
    CUSTOM.update(P42.keys())                                                 # 这 6 栋改由本模块在 fine 阶段建
    trees[:] = [t for t in trees if not (25 <= t[0] <= 75.5 and 84.5 <= t[1] <= 97)]     # 弧形柱廊占地内不种树

if PHASE == "ground05":
    # ---- 清单 5：大活南广场方格铺装（V07 t184 放大、卫星图）：深灰方块 + 浅灰分格带；格距卫星图量得约 3.3 m，按 0.5 m 格取 3.5 m ----
    def _pin42(poly, x, y):
        c = False
        for a in range(len(poly)):
            (x1, y1), (x2, y2) = poly[a], poly[(a+1) % len(poly)]
            if (y1 > y) != (y2 > y) and x < x1 + (y-y1)*(x2-x1)/(y2-y1): c = not c
        return c
    for i2 in range(int((45-X0)*2), int((100-X0)*2)):
        for j2 in range(int((76-Y0)*2), int((112.2-Y0)*2)):
            if not (inb2(i2, j2) and NEARf[i2, j2]): continue
            x, y = X0+(i2+0.5)*0.5, Y0+(j2+0.5)*0.5
            if y > 97 and not (75 <= x < 93.4): continue                          # 97 以北只有两翼之间的缺口是广场
            if y < 92.5 and x < 62 and _pin42(_ARC42, x, y): continue
            COL05[i2, j2] = hexc("#c4c1bd") if (int(x*2) % 7 < 2 or int(y*2) % 7 < 2) else hexc("#908d8b")

if PHASE == "fine":
    s = 0.5
    def d_box(D, x0, x1, y0, y1, h, face, roof=None, base=None, par=None, deep=""):
        """轴对齐矩形体块的外壳（0.5 m 格）。face(side, t, z, L) → 颜色 / None(镂空) / ("in", 颜色)(退进一格)；
        side ∈ S N W E，t 沿墙面(米，自西/自南起)，z 相对基座(米)，L 墙面长。roof: 颜色(平顶) 或 roof(x, y) → (抬高米数, 颜色)。
        par: 女儿墙颜色。deep: 这些朝向的墙做双层（有退进的凹阳台时防止看穿）。"""
        i0, i1 = int(round((x0-X0)/s)), int(round((x1-X0)/s)); j0, j1 = int(round((y0-Y0)/s)), int(round((y1-Y0)/s))
        if i1 <= i0 or j1 <= j0: return base
        if base is None: base = max(ground_top(x, y) for x in (x0, (x0+x1)/2, x1) for y in (y0, (y0+y1)/2, y1))
        kb = int(round(base/s)); nh = int(round(h/s)); INW = {"S": (0, 1), "N": (0, -1), "W": (1, 0), "E": (-1, 0)}
        for i in range(i0, i1):
            for j in range(j0, j1):
                x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s
                dz, rc = roof(x, y) if callable(roof) else (0.0, roof)
                kt = kb + nh + int(round(dz/s))
                if rc is not None: D[(i, j, kt-1)] = rc
                sd_ = "S" if j == j0 else "N" if j == j1-1 else "W" if i == i0 else "E" if i == i1-1 else None
                if sd_ is None: continue
                if par is not None and not dz: D[(i, j, kt)] = par; D[(i, j, kt+1)] = par
                kg = int(math.floor((ground_top(x, y)-1.0)/s)); di, dj = INW[sd_]
                t = (x-x0) if sd_ in "SN" else (y-y0); L = (x1-x0) if sd_ in "SN" else (y1-y0)
                for k in range(min(kg, kb), kt-1):
                    c = face(sd_, t, (k-kb+0.5)*s, L)
                    if c is None: continue
                    if c[0] == "in": D[(i+di, j+dj, k)] = c[1]
                    else:
                        D[(i, j, k)] = c
                        if sd_ in deep: D.setdefault((i+di, j+dj, k), c)
        return base
    route_chk = {}
    # ====================== 第八食堂（清单 1、4）======================
    # 第六轮：正立面在 y≈171，只有西南角高块向南凸到 y≈162（V07 t184 放大、卫星图）；OSM 轮廓把入口平台也圈进去了，这里改掉
    CANP42 = [(103.6, 222.0), (105.1, 171.0), (69.5, 171.0), (69.5, 162.5), (59.5, 162.3), (59.3, 171.9), (27.9, 171.1), (26.8, 208.5), (46.9, 209.1), (46.6, 220.7), (61.9, 220.9)]
    CA = {}; CW = hexc("#bcb3a9"); CWH = H3("#bcb3a9"); HC = 14.7                     # 墙土黄/卡其 #bcb3a9（V07）；3 层、总高沿用建筑表
    PV42 = [(72, 102, 167, 206), (31, 53, 174, 186), (31, 43, 190, 204), (47, 64, 211, 219)]   # 蓝色光伏板片区（V03 t88 自南向北斜视按立面宽度换算，估）：东大片、西南片、西中片、北条
    def can_pv(x, y):
        for a, (x0, x1, y0, y1) in enumerate(PV42):
            if x0 <= x < x1 and y0 <= y < y1 and not (a == 0 and x < 80 and y < 181): return True       # 东大片西南角缺一块，呈 L 形
        return False
    can_hi = lambda x, y: 59.0 <= x < 69.5 and y < 187.0                              # 西南角比主体高约一层的土黄色高块（V07 t184、V03 t88；+3.5 m 为估）
    can_ne = lambda x, y: 96.0 <= x and 212.5 <= y                                    # 东北角土黄色出屋面楼梯间（V03 t88；+3 m 为估）
    def can_h(x, y): return HC + (3.5 if can_hi(x, y) else 3.0 if can_ne(x, y) else 0.0)
    def can_wall(x, y, z, nrm):
        sd_ = side_of(nrm)
        if z > HC:
            if can_hi(x, y) and x > 68.5 and 15.7 <= z < 17.2 and int(y/s) % 4: return GLASSC   # 高块朝东一排高窗（V07 t184）
            return CWH
        if sd_ == "S" and 71 <= x < 96 and y > 170 and z < 11.5: return None            # 南立面凹进约 5 m 的通高入口（玻璃在下面另建）[V07 t184 放大]
        if sd_ == "S" and x >= 96:                                                    # 入口东侧实墙：两道竖向细窗 + 白底方形标志 [V07 t184 放大]
            if 10.0 <= z < 12.0 and 99.5 <= x < 101.5: return H3("#f2f2f0") if not (10.5 <= z < 11.5 and 100 <= x < 101) else H3("#3a4046")
            return GLASSC if (3.0 <= z < 10.0 and x < 98.5 and int(x/s) % 2) else CWH
        if can_hi(x, y) and y < 171:                                                  # 高块：南面实墙、东侧边一列窄窗；东面 3 排大窗 [V07 t184 放大]
            if sd_ == "S": return GLASSC if (67.0 <= x < 68.0 and (z % 4.5) > 1.0) else CWH
            if sd_ == "E": return GLASSC if (164.5 <= y < 168.5 and 1.2 < (z % 4.5) < 3.8) else CWH
            return CWH
        if sd_ == "E" and y < 174.5: return GLASSC if (4.0 <= z < 9.0 and int(y/s) % 2 and y > 172) else CWH   # 东立面最南端两道细窗
        return facade_color("point", y if sd_ in ("E", "W") else x, z, HC, 4.5, CW, {"bay": 4.4})   # 东立面 3 排方形点窗约 12 列（V07）；北、西立面无依据，沿用点窗
    can_roof = lambda x, y: H3("#a9a59c")                                              # 混凝土平屋面
    can_base = fine_building(CA, [CANP42], s, can_h, can_wall, can_roof, parapet=H3("#c4bbb1")) if _CAN42 in P42 else None
    if can_base is not None:
        kb = int(round(can_base/s)); kr = kb + int(round(HC/s))
        for (i, j) in raster_s(CANP42, s):
            x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s
            if can_pv(x, y) and not can_hi(x, y) and (i, j, kr+1) not in CA:              # 光伏板：深蓝 + 浅色细分格，板面高出屋面半米；不压女儿墙
                CA[(i, j, kr)] = H3("#5f74ab") if (int(x/s) % 6 == 0 or int(y/s) % 8 == 0) else (H3("#22346e") if (i+j) % 2 else H3("#2a3f80"))
        for tx_ in (63.0, 66.5, 70.0):                                                # 北侧中部一排方形不锈钢水箱（V03 t88 看到 3 个；每个 3×3×2.5 m 为估）
            for i in range(int((tx_-X0)/s), int((tx_+3.0-X0)/s)):
                for j in range(int((201.0-Y0)/s), int((204.0-Y0)/s)):
                    for k in range(kr, kr+5): CA[(i, j, k)] = H3("#c9cdd0") if (i+j+k) % 3 else H3("#aeb4b9")
        def can_put(x0, x1, y0, y1, z0, z1, fn):                                       # 屋面/入口小品：fn(x, y, z相对基座) → 颜色
            for i in range(int((x0-X0)/s), int((x1-X0)/s)):
                for j in range(int((y0-Y0)/s), int((y1-Y0)/s)):
                    for k in range(kb+int(z0/s), kb+int(z1/s)):
                        c_ = fn(X0+(i+0.5)*s, Y0+(j+0.5)*s, (k-kb+0.5)*s)
                        if c_: CA[(i, j, k)] = c_
        can_put(71, 96, 176, 176.5, -1, 11.5, lambda x, y, z: H3("#dfe2e4") if (int(x/s) % 7 == 0 or int((z+9)/s) % 7 == 0) else H3("#2c3f50", 1))   # 退进的玻璃幕墙、白色分格 [V07 t184 放大]
        can_put(70.5, 71, 171, 176.5, -1, 11.5, lambda x, y, z: CWH); can_put(96, 96.5, 171, 176.5, -1, 11.5, lambda x, y, z: CWH)
        can_put(80, 93, 172, 176, 5.0, 5.5, lambda x, y, z: H3("#e8eaea"))              # 入口白色雨篷（V07、V09 t11 凹口内的浅色横板，位置估）
        can_put(74, 94, 171.8, 174.2, HC, HC+0.5, lambda x, y, z: H3("#8fa3ad") if int(x/s) % 6 else H3("#f1f3f3"))    # 屋面南缘一条白框采光带 [V07 t184 放大；卫星]
        can_put(66, 90, 213.5, 216.5, HC, HC+0.5, lambda x, y, z: H3("#8fa3ad") if int(x/s) % 6 else H3("#f1f3f3"))    # 屋面北缘的长采光带 [V07 t184 放大；卫星]
        can_put(45, 60, 193, 200, HC, HC+2.5, lambda x, y, z: H3("#c4bbb1") if (z > HC+1.9 or int(x/s) % 3 == 0) else H3("#5a5f63"))   # 中部设备间/百叶棚 [V07 t184、V03 t88；卫星，尺寸估]
        rc_ = random.Random(42)
        can_put(46, 59, 201, 204, HC, HC+1.5, lambda x, y, z: H3("#b4babd") if rc_.random() < 0.6 else None)           # 成组冷却塔、风管 [V07 t184 放大]，形状估
        TW = {}
        for tx_, ty_ in ((59.5, 176.0), (65.5, 174.0)):                               # 高块上两座格构式通信铁塔（V03 t88；塔高 11 m 为估：约为高块高度的 3 倍）
            i_, j_ = int((tx_-X0)/s), int((ty_-Y0)/s); k0_ = kb + int(round((HC+3.5)/s))
            for k in range(k0_, k0_+22):
                TW[(i_, j_, k)] = H3("#e8eaec")
                if (k-k0_) % 4 == 3:
                    for a, bq in ((1, 0), (-1, 0), (0, 1), (0, -1)): TW[(i_+a, j_+bq, k)] = H3("#d5d9dc") if k < k0_+15 else H3("#f4f4f4")
        CA.update(TW); route_chk["八食堂铁塔"] = TW
    fine_mesh(CA, s, "八食堂")
    # ====================== 东区大学生活动中心（清单 2）======================
    DH = {}; DW = hexc("#c0ad9f"); DWH = H3("#c0ad9f")                                 # 土黄/卡其涂料（V07 两处读数 #b6a69b、#c5b1a4 的中间值）
    dh_base = max(ground_top(x, y) for x in (30, 50, 70, 90, 100) for y in (100, 115, 130, 142))
    def dh_wing(x, y, z, nrm):                                                         # 3 层回字楼（V07 t184 放大）：每开间一窗，窗间凸出的竖向墙垛（3 m 一道为估；墙垛只用浅一档的颜色表示，没做凸出）
        sd_ = side_of(nrm); t = y if sd_ in ("E", "W") else x
        if x > 93 and y < 112.2:                                                       # 东南角体块：西面、南面基本是实墙，西面靠南一列 3 个大窗，南面一个小方窗，底层浅灰 [V03 t67 放大、V07 t184 放大]
            if sd_ == "W" and 103.5 <= y < 106.5 and 0.8 < (z % 4.4) < 3.6: return H3("#3b4046")
            if sd_ == "S" and 97 <= x < 98.5 and 9.0 <= z < 10.5: return H3("#3b4046")
            if sd_ in ("W", "S"): return H3("#c9c6c0") if z < 4.2 else DWH
        if sd_ == "W" and 84 < x < 86 and 121 < y < 131 and z < 12.6: return H3("#d5d8d8") if (int(y/s) % 5 == 0 or int(z/s) % 5 == 0) else H3("#33485a", 1)   # 内院东墙的玻璃幕墙 [V03 t67 放大]
        if sd_ == "E" and x > 103 and y < 112 and 11.4 <= z < 12.4: return H3("#c8242b")   # 东南角体块东立面顶部红底横幅式招牌（V07；只做色块）
        if z >= 12.8: return H3("#c9b8ab")
        if (t % 3.0) < 0.5: return H3("#cdbcae")
        return GLASSC if 1.2 <= (z % 4.2) < 3.0 else H3("#b5a294")
    dh_lo = lambda x, y: (53.5 <= x < 65 and 112 < y < 135.6) or (65 <= x < 85 and 112 < y < 121)   # 内院西侧、南侧两段比北翼、东翼矮一层 [V07 t184 放大、V09 t10.5、V03 t67]；9.5 m 为估
    def dh_roof(x, y):                                                                 # 新状态：北翼、东翼屋面铺满深蓝光伏板 [V03 t67]；北缘一条白色采光带 [V07 t184、卫星]
        if dh_lo(x, y): return H3("#98948c")
        if y > 143.5 and 47 <= x < 92: return H3("#eceeee")
        if (46.5 <= x < 103 and 136.8 <= y < 143) or (86.5 <= x < 103 and 104 <= y < 136.8): return H3("#5f74ab") if (int(x/s) % 8 == 0 or int(y/s) % 7 == 0) else (H3("#22346e") if (int(x)+int(y)) % 2 else H3("#2a3f80"))
        return H3("#98948c")
    fine_building(DH, _WING42, s, lambda x, y: 9.5 if dh_lo(x, y) else 13.8, dh_wing, dh_roof, base=dh_base, parapet=H3("#c9b8ab"))   # 灰色混凝土平屋面；3 层 13.8 m（HFIX 现值）
    def dh_hall(sd_, t, z, L):                                                         # 礼堂大厅（V07 t183 放大）：高出其余部分的大方盒子，米黄、竖向分缝、基本无窗；18 m 为估（比 3 层屋面高约 1.3 层）
        if z >= 17.0: return H3("#d3c4ad")
        return H3("#6f6455") if ((t+2.0) % 4.5) < 0.5 and 1.0 < z < 15.5 else H3("#c8b79f")   # 竖向深色分缝，间距约 4.5 m [V03 t67、V09 t10.5 西立面 6–7 道]
    ymid_ = (_HALL42[2]+_HALL42[3])/2
    d_box(DH, *_HALL42, 18.0, dh_hall, lambda x, y: (0.0, H3("#7a3038") if (26 <= x < 33 and 107 <= y < 108) else H3("#7d7a76") if (x > 52.5 or y > 117.8 or y < 97.3) else H3("#b9c2c6") if abs(y-ymid_) < 0.25 else H3("#e2e8ea")), base=dh_base)   # 白/浅灰金属板缓坡顶 #d7dfe2；坡度量不出，做平顶 + 一条东西向脊线
    def dh_low(sd_, t, z, L):                                                          # 礼堂东侧 1 层低块（V07 t183/t184）：朝东 5 个深色洞口；4.5 m 为估
        if sd_ == "E" and z < 3.5 and 0.5 <= z and (t % (L/5)) >= 0.6: return H3("#3a3d42")
        return DWH
    d_box(DH, *_LOW42, 4.5, dh_low, H3("#9d9990"), base=dh_base)
    def dh_arc(x, y, z, nrm):                                                          # 礼堂南侧 1 层弧形裙房（在屏墙后面）：4.5 m 为估
        return None if (side_of(nrm) == "N" and y > 95.5) else DWH
    fine_building(DH, [_ARC42], s, lambda x, y: 4.5, dh_arc, lambda x, y: H3("#8f8b83"), base=dh_base)
    kbd_ = int(round(dh_base/s)); Ls_ = 0.0                                            # 弧形屏墙：西段是整片浅色实墙，东段有方柱洞口和一条长招牌，最东端是独立端墙（带深色展板）[V09 t10.5–11、V03 t67、V07 t185]；高 6 m 为估
    for (xa_, ya_), (xb_, yb_) in zip(_SCR42[:-1], _SCR42[1:]):
        L_ = math.hypot(xb_-xa_, yb_-ya_); n_ = int(L_/0.2)
        for q in range(n_+1):
            x, y = xa_+(xb_-xa_)*q/n_, ya_+(yb_-ya_)*q/n_; t_ = Ls_+L_*q/n_; i, j = int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s))
            for k in range(kbd_-4, kbd_+12):
                z = (k-kbd_+0.5)*s; c_ = H3("#d2c5b2")
                if 26 < t_ < 41 and z < 3.5 and (t_ % 3.0) > 0.7: continue              # 东段洞口
                if 26 < t_ < 47 and 4.0 <= z < 5.5: c_ = H3("#2a5aa6")                  # 蓝底长招牌（V07）；字看不清，只做色块
                if t_ > 44 and 1.0 <= z < 3.5: c_ = H3("#3c3f42")                       # 端墙上的深色展板 [V03 t67 放大]
                for dj in (0, 1): D_ = DH; D_[(i, j+dj, k)] = c_
        Ls_ += L_
    def dh_lift(sd_, t, z, L):                                                         # 礼堂东北角白色钢框架玻璃电梯塔（V07 t183 放大）
        if t < 0.5 or t > L-0.5 or int(z/s) % 6 == 0: return H3("#f2f3f3")
        return H3("#a9c3d2", 1)
    d_box(DH, 59.0, 63.0, 108.0, 112.0, 18.5, dh_lift, H3("#f2f3f3"), base=dh_base)
    d_box(DH, 59.0, 63.0, 108.0, 112.0, 21.5, lambda sd_, t, z, L: H3("#f2f3f3") if (z >= 18.5 and (t < 0.5 or t > L-0.5 or z >= 21.0)) else None, None, base=dh_base)   # 顶部空的白色框架，高出礼堂屋面约 3.5 m（估）
    def dh_stair(sd_, t, z, L):                                                        # 紧挨在电梯塔北面的土黄色楼梯间塔，西、南面上部一组竖向细长窗 [V03 t67、V09 t10.5、V07 t184]；电梯塔和它的位置按卫星图屋面加回斜拍偏移重新量（第三轮偏西 5 m）
        if sd_ in "SW" and 12.0 <= z < 16.0 and 1.0 <= t < L-1.0 and int(t/s) % 2: return GLASSC
        return DWH
    d_box(DH, 59.5, 65.0, 112.2, 118.0, 18.0, dh_stair, H3("#98948c"), base=dh_base)
    i_, j_ = int((88.0-X0)/s), int((116.0-Y0)/s); k0_ = int(round((dh_base+13.8)/s))   # 屋顶一根细拉线天线杆（V07 t184 放大；位置、6 m 高为估）
    for k in range(k0_, k0_+12): DH[(i_, j_, k)] = H3("#d8dcdf")
    fine_mesh(DH, s, "东区大活")
    # ====================== A–D 栋宿舍（清单 3）======================
    # 第六轮重做：A、C 是一个样式，B、D 是另一个样式（旋转 180° 的关系），第三轮四栋做成了一样。逐面依据：
    # 南面 V07 t184.5 放大、V03 t88 放大、V09 t13 放大；西端 V09 t10.5、V03 t67；东端 V07 t185 放大；北面 卫星图斜视（能看到开窗排列）。
    AD = {}; AWH = H3("#eef0f0"); HA = 20.4; RED = H3("#a94a41"); GUT = H3("#4f4044")      # 砖红机瓦（V07 #cd7d77、V09 #ad656a、V03 #9d6a6f 的中间值，略加深）；深色檐沟
    CLO42 = [H3(c_) for c_ in ("#4d565f", "#434b53", "#4d565f", "#59626a", "#4d565f", "#8f8c80", "#c9c3ad", "#dfe2e4", "#5f7fa8", "#8a5a62", "#4d565f", "#3c434a", "#434b53", "#4d565f", "#59626a")]   # 阳台里的深色洞口、米色里墙、晾的衣物（V09 t13 放大）
    def ad_hip(x0, x1, y0, y1, vents=False, cap=4.5):
        def r(x, y):
            d = min(x-x0, x1-x, y-y0, y1-y); c_ = GUT if d < 0.5 else RED
            if vents and 3.0 <= d < 3.5 and (x-x0) > 6 and (x1-x) > 5 and ((x-x0) % 7.0) < 1.0: c_ = H3("#3b3236")   # 只有 D 栋屋面有小通风口 [卫星、V09 t13、V03 t88]
            return min(cap, 0.5*d), c_
        return r
    def ad_zc(z): return int((z-1.4)/s) % 6 if 1.4 <= z < 19.4 else -1
    def ad_bay(t, z, L, nb_, seed):                                                    # 满铺凹阳台：白色竖墙垛、每层通长浅蓝灰栏板（V07/V09）
        zc = ad_zc(z); w = L/nb_
        if zc < 0: return H3("#c9cbcb") if z < 0.5 else H3("#55504f") if z >= 19.9 else AWH     # 檐下一条深色阴影
        if (t % w) < 0.5 or zc == 0: return AWH
        if zc in (1, 2): return H3("#ccd6e0")
        q = (int(t/s)*7919 ^ int((z+3)/s)*104729 ^ seed*31) % 97
        return ("in", CLO42[q % len(CLO42)])
    def ad_two(t, z, L):                                                               # 白墙上两列双扇窗
        return GLASSC if (ad_zc(z) in (2, 3, 4) and (abs(t-L*0.32) < 0.75 or abs(t-L*0.70) < 0.75)) else H3("#c9cbcb") if z < 0.5 else AWH
    OUT_ = 7.0                                                                         # 每块外端 7 m 不是阳台（V07 t184.5：阳台 8–9 开间之外是一段白墙）
    def ad_main(typ, west, seed):
        def f(sd_, t, z, L):
            zc = ad_zc(z)
            if sd_ in "SN":
                to = t if west else L-t                                                # 离外端的距离
                if to < OUT_:
                    if (sd_ == "S") == (typ == "AC"): return ad_two(to, z, OUT_)         # A/C 的南面、B/D 的北面：两列窗
                    if sd_ == "S" and 4.5 <= to < 6.5: return AWH if zc in (0, -1) else GLASSC   # B/D 南面：楼梯间竖向玻璃窗带 + 白墙
                    return H3("#c9cbcb") if z < 0.5 else AWH                            # A/C 北面外端：整片白墙（卫星）
                ti = to-OUT_; Li = L-OUT_
                if sd_ == "S": return ad_bay(ti, z, Li, 8 if west else 9, seed)
                w = Li/(8 if west else 9)
                if typ == "AC":                                                        # A/C 北面：每层一条通长深色洞口带 + 细墙垛（卫星斜视；是外廊还是大窗分不清，按图案做）
                    return AWH if (zc in (-1, 0, 1) or (ti % w) < 0.5) else H3("#5a636c")
                return GLASSC if (zc in (2, 3, 4) and 0.75 <= (ti % w) < 2.75) else H3("#c9cbcb") if z < 0.5 else AWH   # B/D 北面：每开间一扇大窗（卫星斜视）
            near = (L-t) if typ == "AC" else t                                         # 山墙：楼梯塔贴在 A/C 的北端、B/D 的南端；塔旁一列小窗，其余整片白墙 [V09 t10.5、V07 t185 放大]
            return GLASSC if (zc in (3, 4) and 8.0 <= near < 9.0) else H3("#c9cbcb") if z < 0.5 else AWH
        return f
    def ad_stair(side):                                                                # 山墙外的楼梯塔：顶上一圈带窗，下面每层一道横向小窗
        def f(sd_, t, z, L):
            if 17.4 <= z < 18.9 and 0.5 <= t < L-0.5: return GLASSC
            if sd_ == side and ad_zc(z) == 1 and L*0.55 <= t < L*0.55+1.5: return H3("#4a5058")
            return H3("#c9cbcb") if z < 0.5 else AWH
        return f
    def ad_flat(sd_, t, z, L):                                                         # 白色平顶块：两列窗的一面朝外（A/C 朝南、B/D 朝北），其余白墙
        return ad_two(t, z, L) if sd_ in "SN" else AWH
    def ad_turret(sd_, t, z, L):                                                       # 小四坡红瓦方塔：南面一列窗 + 东侧一列横向小窗（V03 t88、V09 t13 放大）
        if sd_ in "SN" and z > 1.4 and ((z-1.4) % 3.0) >= 1.0 and 1.5 <= t < 3.0: return GLASSC
        if sd_ == "S" and z > 1.4 and int(((z-1.4) % 3.0)/s) == 1 and L-2.0 <= t < L-0.5: return H3("#4a5058")
        return AWH
    def ad_conn(sd_, t, z, L):                                                         # 平顶连接体：南面一列窗，顶上一组竖向细长窗
        if sd_ == "S":
            if HA <= z < HA+1.5 and 0.5 <= t < L-0.5: return GLASSC if int(t/s) % 2 else AWH
            if ad_zc(z) in (2, 3, 4) and abs(t-L/2) < 1.0: return GLASSC
        return AWH
    for n42, id_ in enumerate(_AD42):
        if id_ not in P42: continue
        typ = "AC" if n42 % 2 == 0 else "BD"
        xs_ = sorted(q[0] for q in P42[id_][:-1]); ys_ = sorted(q[1] for q in P42[id_][:-1])
        xw0, xe1, xj = xs_[0], xs_[-1], sum(xs_[3:5])/2; ys, ye0, yw1, ye1 = sum(ys_[0:2])/2, sum(ys_[2:4])/2, sum(ys_[4:6])/2, ys_[-1]
        b_ = max(ground_top(x, y) for x in (xw0, xj, xe1) for y in (ys, ye1)); FL = H3("#8f8b84")
        mw, me = xw0+2.0, xe1-3.5                                                       # OSM 轮廓把山墙外的楼梯塔圈在内，主体山墙往里收（卫星图红瓦边线）
        d_box(AD, mw, xj-5.5, ys, yw1, HA, ad_main(typ, True, n42*2), ad_hip(mw, xj-5.5, ys, yw1, n42 == 3), base=b_, deep="S")
        d_box(AD, xj+5.0, me, ye0, ye1, HA, ad_main(typ, False, n42*2+1), ad_hip(xj+5.0, me, ye0, ye1, n42 == 3), base=b_, deep="S")
        d_box(AD, xj-5.5, xj, ys+8.5, yw1, HA, lambda sd_, t, z, L: AWH, FL, base=b_, par=AWH)
        d_box(AD, xj, xj+5.0, ye0, ye1, HA+2.0, ad_conn, FL, base=b_, par=AWH)
        p1 = (xj-5.5, xj+1.5, ys, ys+8.5); p2 = (xj-0.5, xj+6.5, ye1-8.0, ye1+0.5)      # 两个角块的位置：西块东南角、东块西北角（卫星图屋面加回偏移）
        pf, pt = (p1, p2) if typ == "AC" else (p2, p1)
        d_box(AD, *pf, HA+1.0, ad_flat, FL, base=b_, par=AWH)
        d_box(AD, *pt, HA+3.0, ad_turret, lambda x, y, p=pt: (min(2.0, 0.5*min(x-p[0], p[1]-x, y-p[2], p[3]-y)), GUT if min(x-p[0], p[1]-x, y-p[2], p[3]-y) < 0.5 else RED), base=b_)
        tw = (yw1-7.5, yw1-0.5) if typ == "AC" else (ys+0.5, ys+7.5); te = (ye1-7.5, ye1-0.5) if typ == "AC" else (ye0+0.5, ye0+7.5)
        d_box(AD, xw0-0.5, mw, *tw, HA-0.5, ad_stair("W"), H3("#5a5856"), base=b_)
        d_box(AD, me, xe1, *te, HA-0.5, ad_stair("E"), H3("#5a5856"), base=b_)
    # ---- 单层入口门厅：A–B 之间、C–D 之间，东端、西端各一个（东端 V07 t185 放大；西端 V09 t10.5、V03 t67 看到红瓦小方顶和白墙）；尺寸按卫星图加回约 3 m 偏移，高度估 ----
    def ad_hall(x0, x1, y0, y1, yc, front):
        b_ = max(ground_top((x0+x1)/2, yc), ground_top(x1 if front == "E" else x0, yc))
        def wing(sd_, t, z, L):                                                        # 两翼：白墙，朝外的一面一排竖向小洞
            return H3("#4a5058") if (sd_ == front and 2.0 <= z < 3.5 and int(t/s) % 4 == 2) else AWH
        d_box(AD, x0+0.5, x1-0.5, y0, y1, 4.5, wing, H3("#77736d"), base=b_, par=AWH)
        def mid(sd_, t, z, L):
            if sd_ == front:
                if 1.5 <= t < L-1.5 and z < 4.0: return H3("#34424e", 1) if int(t/s) % 4 else H3("#c9c9c6")   # 深色玻璃门
                if 4.5 <= z < 5.0 and 2.0 <= t < L-2.0 and int(t/s) % 3: return H3("#6b7076")               # 门头一行字（看不清，只做色点）
            return AWH
        def mroof(x, y):
            d = min(x-x0-2, x1-2-x, y-yc+4, yc+4-y); return (max(0.0, min(2.0, 0.5*d)) if d > 0 else 0.0), (RED if d > 0 else H3("#3f3f40"))
        d_box(AD, x0, x1, yc-5.0, yc+5.0, 6.0, mid, mroof, base=b_, par=AWH)
    if all(k_ in P42 for k_ in _AD42):
        ad_hall(206.5, 219.5, 102.5, 126.0, 113.5, "E"); ad_hall(206.5, 219.5, 191.5, 216.0, 200.5, "E")
        ad_hall(134.5, 147.0, 94.0, 118.0, 100.5, "W"); ad_hall(134.5, 147.0, 182.5, 208.0, 190.5, "W")
    fine_mesh(AD, s, "A-D宿舍")
    # ---- 自检：高出屋面的新东西与镜头路线的最小距离 ----
    try:
        _rf = np.array([f_[:3] for f_ in RF[1900:2300]], np.float32)
        for nm_, D_ in (("八食堂铁塔", route_chk.get("八食堂铁塔", {})), ("八食堂整体", CA), ("大活整体", DH)):
            P_ = np.array([((i+0.5)*s+X0, (j+0.5)*s+Y0, (k+0.5)*s) for (i, j, k) in list(D_)[::(1 if len(D_) < 5000 else 9)]], np.float32)
            if not len(P_): continue
            best = (1e9, -1)
            for a0 in range(0, len(P_), 4000):
                d_ = np.sqrt(((P_[a0:a0+4000, None, :] - _rf[None, :, :])**2).sum(-1)); m_ = float(d_.min())
                if m_ < best[0]: best = (m_, 1900 + int(np.unravel_index(d_.argmin(), d_.shape)[1]))
            print("[D组42] 与路线最小距离 %s: %.1f m（帧 %d）" % ((nm_,) + best))
    except Exception as e_: print("[D组42] 自检失败", e_)
