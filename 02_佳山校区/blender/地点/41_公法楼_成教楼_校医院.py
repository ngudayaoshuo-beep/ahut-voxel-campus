# -*- coding: utf-8 -*-
"""D 区之二：公共管理与法学院（公法楼 M11）、继续教育学院/成教楼（M13+M14）、校医院（M10）、11# 家属楼（N01）、继教西路停车带 R21。需要先运行 40_（共用工具 d4_*）。
依据：数据/校内量测_v2.json（轮廓、楼高）；V07 t165–181（公法楼屋面、成教楼北端、停车带）；V02 t0.5–3（公法楼南面与雨篷）；BV1axUUz8EKz t106/110（成教楼入口）；
      网上素材/生活区 公法楼、成教楼、校医院 各组照片；屋面光伏按 Google z20 现状。
朝向核对：公法楼有雨篷金字的入口面，照片里前面是大台阶和砺山路、右侧东翼更长 → 对俯视图只能是南面（研究记录里写的"推定北侧"不成立）。
哪面有照片：公法楼 南面、西面；北面、东端墙按南面同开间延续。成教楼 M14 北端墙、M13 北面、东端墙；南面按影像上的壁柱白点列+北面延续；M14 西面按北面风格延续。校医院 门厅、右楼梯间、西山墙；其余按同栋延续。N01 按俯视图与旧楼照片取简单立面。"""
D4GF, D4CJ, D4XY, D4N1 = (65, -6.6, 30.5), (51.7, -78.1, 32), (19.9, 40.4, 28), (57.1, 60.3, 28)   # 局部坐标原点与朝向（量测轮廓最长边）
if PHASE == "early":
    for n_ in (9000010, 9000011, 9000013, 9000014, 9100001):
        CUSTOM.add(n_); [CUSTOM.add((n_, q)) for q in range(6)]
    d4_notree([d4_w(D4GF, d4_rect(-19, 47, -26, 13.5)), d4_w(D4GF, d4_rect(-18, -5, -5, 31)), d4_w(D4CJ, d4_rect(-20, 53, -19, 1.5)), d4_w(D4CJ, d4_rect(-20, 4, -19, 24)), d4_w(D4XY, d4_rect(-8, 39, -24, 15.5)), d4_w(D4N1, d4_rect(-1, 37, -1, 22))])
if PHASE == "ground":
    flatten(d4_w(D4XY, d4_rect(-14, 39, -23, 16)), 20.3, 6); flatten(d4_w(D4N1, d4_rect(-2, 37, -3, 22)), 21.3, 6)
    flatten(d4_w(D4CJ, d4_rect(-20, 52, -18.5, 3)), 22.0, 6); flatten(d4_w(D4CJ, d4_rect(-20, 4, -18.5, 24)), 22.0, 6)
    flatten(d4_w(D4GF, d4_rect(-17, -6, -5, 31)), 23.0, 5); flatten(d4_w(D4GF, d4_rect(-17, 46.5, -16, 13)), 23.0, 6); flatten(d4_w(D4GF, d4_rect(-13, 17, -24, -17)), 21.7, 2)
if PHASE == "ground05":
    d4_paint(d4_w(D4GF, d4_rect(-20, 49, -24, 15)), D4LAWN); d4_paint(d4_w(D4GF, d4_rect(-16.4, 45.6, -15.4, -5)), "#a9a59c"); d4_paint(d4_w(D4GF, d4_rect(-10.2, 13.7, -26.6, -15.6)), "#bdb8ad"); d4_paint(d4_w(D4CJ, d4_rect(-22, 54, -20, 26)), D4LAWN); d4_paint(d4_w(D4XY, d4_rect(-9, 40, -24, 17)), D4LAWN); d4_paint(d4_w(D4XY, [(-12.5, -18), (-6.2, -18), (-6.2, -8.2), (-3, -8.2), (-3, 14), (-10, 14)]), "#74777a"); d4_paint(d4_w(D4CJ, d4_rect(-9, 3.4, 15.4, 22)), "#6f7275"); d4_paint(d4_w(D4N1, d4_rect(-3, 38, -4, 23)), D4LAWN)
if PHASE == "fine":
    def d4_nz(t, z, a=.05, s=5): return 1-a+2*a*d4_h(int(t*s), int(z*s), 11)
    def d4_mul(c, k): return (c[0]*k, c[1]*k, c[2]*k, c[3])
    def d4_pv(Q, x0, x1, y0, y1, z, rows, tilt=.35, col="#1d2f52"):                       # 成排斜置光伏板，朝南（局部 −y）
        d = (y1-y0)/rows; n = max(1, int((x1-x0)/1.15)); w = (x1-x0)/n
        for r in range(rows):
            ya, yb = y0+d*r+.15, y0+d*(r+1)-.35
            for k in range(n):
                xa, xb = x0+w*k+.04, x0+w*(k+1)-.04; Q.quad([(xa, ya, z+.25), (xb, ya, z+.25), (xb, yb, z+.25+tilt), (xa, yb, z+.25+tilt)], ("#1d2f52", "#223761", "#1a2a4a")[(k*3+r) % 3] if col else col, 1); Q.quad([(xb, yb, z), (xa, yb, z), (xa, yb, z+.25+tilt), (xb, yb, z+.25+tilt)], "#aeb4b8")
            Q.line(x0, ya, x1, ya, .06, "#d3d8db", z+.262)
    # ==================== 公共管理与法学院 M11 ====================
    def d4_gongfa():
        d4_rot(*D4GF); D, Q = {}, D4Q(); Z = 23.0; CR, GY, GY2, FRM = H3("#ebd3a2"), H3("#a3a8ae"), H3("#7f878d"), "#2f363d"; WH = H3("#e6d2a8")
        def tile(t, z, c=CR): g = .9 if (int(math.floor(t*5)) % 6 == 0 or int(z*5) % 5 == 0) else 1; return d4_mul(c, g*d4_nz(t, z, .035))
        W0, W1, S0, N0 = -7.0, 7.2, -4.4, 12.4; FL = [Z+4.2+3.6*k for k in range(4)]; TW = Z+18.6
        # 西块南面 [入口立面_角度2 t70、台阶_2024]：米黄大块面砖留边，中间一圈细灰框；两根通高灰壁柱分三开间，中间开间一大两小，窗有上亮；窗间墙米黄
        gw = [(-5.2, -3.0, 2), (-1.9, -1.3, 1), (-.9, 1.1, 2), (1.5, 2.1, 1), (3.2, 5.4, 2)]; fl = [(z+.9, z+2.9) for z in FL]; TF = Z+17.3
        def ws(t, z):
            if (-5.6 <= t < -5.4 or 5.6 <= t < 5.8) and z < TF or (-5.6 <= t < 5.8 and TF <= z < TF+.2): return (GY, 1)
            if (-2.7 <= t < -2.1 or 2.3 <= t < 2.9) and z < TF: return (d4_mul(GY, d4_nz(t, z, .03)), 1)
            if t > W1-.4: return (d4_mul(GY, d4_nz(t, z, .03)), 1)
            return (tile(t, z), 0)
        def tr(fn, fls):                                                                # 窗的上亮横档
            def f(t, z):
                r = fn(t, z); return (H3(FRM), r[1]) if r and r[1] < 0 and any(b-.65 <= z < b-.45 for a, b in fls) else r
            return f
        d4_wall(D, "S", W0, W1, S0, Z+.2, TW, tr(d4_fac(gw, fl, ws, FRM, head="#cdbb92", seed=1), fl)); fn_ = [(Z+1.2, Z+3.2)]+fl
        d4_wall(D, "N", W0, W1, N0, Z-1.5, TW, tr(d4_fac(gw, fn_, ws, FRM, head="#cdbb92", seed=2), fn_))       # 北面无照片：按南面同开间延续
        # 西端墙 [端墙_公法楼竖字 G t6/t30；航拍_屋面光伏]：左（北）三列窗套一圈灰框、4 层，右（南）整片实墙，上部竖排金色行书"公法楼"
        def we(t, z):
            if (4.6 <= t < 4.8 or 11.0 <= t < 11.2) and z < TF or (4.6 <= t < 11.2 and TF <= z < TF+.2): return (GY, 1)
            return (tile(t, z), 0)
        d4_wall(D, "W", S0, N0, W0, Z-1.5, TW, tr(d4_fac([(5.0, 6.6, 2), (7.1, 8.7, 2), (9.2, 10.8, 2)], fl, we, FRM, head="#cdbb92", seed=3), fl))
        d4_text(Q, "公法楼", W0, 1.0, TW-1.4, 1.5, 180, "#c9982f", "行", True, 1.12, .08)
        d4_wall(D, "E", S0, N0, W1, Z+14, TW, lambda t, z: (tile(t, z), 0))
        d4_slab(D, W0, W1, S0, N0, TW-.4, TW, H3("#8d8f90"))
        for a in ((W0, W1, S0, S0+.4), (W0, W1, N0-.4, N0), (W0, W0+.4, S0, N0), (W1-.4, W1, S0, N0)): d4_slab(D, *a, TW, TW+1.2, WH)
        d4_pv(Q, W0+2, W1-1.4, S0+2, N0-2.2, TW, 6)                                         # 屋面光伏内缩 2 m [Google z20]
        for x in (3.2, 5.0): Q.box(x, N0-1.1, TW, .09, .09, 6.5, 0, "#d9dcde")              # 东北角两根细杆 [V07 t179]
        # 东翼：4 层，开间约 3.86 m，米黄墙、每层窗台线窗楣线外凸、顶层窗上百叶槽 [台阶_2024、横幅；V02 t2–3]
        E0, E1, ES, EN = W1, 45.8, -4.8, 12.0; FE = [Z, Z+4.2, Z+7.9, Z+11.6]; TE = Z+15.6; B = (E1-E0)/10
        ew = [(E0+B*k+.85, E0+B*k+3.05, 2) for k in range(10)]; fe = [(z+(1.0 if q else 1.1), z+(2.9 if q else 3.1)) for q, z in enumerate(FE)]
        def wt(t, z, x0=E0, b=B):
            u = (t-x0) % b
            if z > TE-.4: return (GY, 1)
            if FE[3]+3.0 <= z < FE[3]+3.4 and .7 < u < b-.7: return (H3("#3a3d3e") if int(math.floor(t*5)) % 2 else CR, -1)   # 顶层窗上一条竖格百叶槽 [台阶_2024]
            if any(0 <= z-f-q < .2 for f in FE[1:] for q in (.6, 3.0)) and z < FE[3]+2.9: return (d4_mul(CR, .96), 1)            # 窗台线、窗楣线外凸
            if u < .2: return (d4_mul(CR, .88), 0)
            if z < Z+.5: return (d4_mul(GY2, .95), 0)
            return (tile(t, z), 0)
        d4_wall(D, "S", E0, E1, ES, Z-.6, TE, d4_fac(ew, fe, wt, FRM, head="#cdbb92", seed=4)); d4_wall(D, "N", E0, E1, EN, Z-1.5, TE, d4_fac(ew, fe, wt, FRM, head="#cdbb92", seed=5))
        d4_wall(D, "E", ES, EN, E1, Z-1.5, TE, d4_fac([(2.6, 4.8, 2)], fe, lambda t, z: wt(t, z, ES, 8.4), FRM, head="#cdbb92", seed=6))         # 东端墙无照片：只留走廊端窗（估）
        d4_slab(D, E0, E1, ES, EN, TE-.4, TE, H3("#96989a"))
        for a in ((E0, E1, ES, ES+.4), (E0, E1, EN-.4, EN), (E1-.4, E1, ES, EN)): d4_slab(D, *a, TE, TE+.8, WH)
        d4_pv(Q, 22, 44, 5, 10.4, TE, 3); d4_pv(Q, 22, 44, -3.2, 2.4, TE, 3)                  # 东翼屋面两组光伏；西段裸屋面上白色长条天窗 [Google z20]
        for y in (-1.5, 2.6, 6.7): Q.bx(9.5, 20, y, y+1.1, TE, TE+.45, "#e7e9ea")
        for k in range(10):                                                                 # 空调外机挂在壁柱边 [照片]
            for q, f in enumerate(FE):
                if d4_h(k, q, 21) > .3: d4_ac(Q, E0+B*k+3.4, ES, f+.55, -90)
                if d4_h(k, q, 22) > .45: d4_ac(Q, E0+B*k+3.4, EN, f+.55, 90)
        for q, f in enumerate(FL):
            [d4_ac(Q, x, S0, f+.15, -90) for x in ((-5.0,) if q in (1, 2) else (3.7,) if q == 3 else ())] or None
        # 西侧一层矮房：灰色厚檐绕一圈、米黄墙、深灰勒脚；南头两樘带铁栅高窗，西墙北段一排竖窄窗 [端墙 G t6]
        L0, L1, LS, LN = -16.4, -7.0, -4.4, 30.0; TL = Z+4.0; lf = [(Z+1.0, Z+2.9)]; lw = lambda t, z: (tile(t, z) if z > Z+1.0 else d4_mul(GY2, .95), 0)
        d4_wall(D, "S", L0, L1, LS, Z-.6, TL, d4_fac([(-15.6, -14.4, 1), (-13.7, -12.5, 1)], [(Z+1.0, Z+3.5)], lw, FRM, seed=7, rail="#23282c")); d4_wall(D, "N", L0, L1, LN, Z-2.5, TL, d4_fac([(-13, -10.4, 2)], lf, lw, FRM, seed=8))
        d4_wall(D, "W", LS, LN, L0, Z-2.5, TL, d4_fac([(LS+9+1.5*k, LS+9.6+1.5*k, 1) for k in range(16)], [(Z+1.6, Z+3.3)], lw, FRM, seed=9)); d4_wall(D, "E", N0, LN, L1, Z-2.5, TL, d4_fac([(N0+1.6+4.2*k, N0+4.2+4.2*k, 2) for k in range(4)], lf, lw, FRM, seed=10))
        d4_slab(D, L0-.8, L1+.0, LS-.8, LN+.8, TL, TL+.6, H3("#7f878d")); d4_slab(D, L1, L1+.8, N0, LN+.8, TL, TL+.6, H3("#7f878d")); d4_slab(D, L0-.2, L1-.2, LS-.2, LN+.2, TL+.4, TL+.8, H3("#6f7376"))
        # ---- 入口：雨篷、灰石侧墙、电子屏、三组玻璃门、门阶 [V02 t0.5–3；照片] ----
        ST = H3("#8b9198"); stone = lambda t, z: d4_mul(ST, .86 if (int(z*5) % 6 == 0 or int(math.floor(t*5)) % 7 == 0) else d4_nz(t, z, .03, 2))
        def door(t, z):                                                                 # 三樘黑框玻璃门，中间一樘宽、有上亮，之间灰壁柱，两侧米黄墙；门上一整条黑色电子屏（字在变，不写）
            h = z-Z
            if h > 3.9: return (tile(t, z), 0)
            if 3.3 < h < 3.9: return (H3("#14171c"), 1)
            for a, b in ((-5.4, -3.0), (-2.2, 2.0), (2.8, 5.2)):
                if a <= t < b and h < 3.2:
                    m = (a+b)/2; return (H3("#1d2125"), -1) if (t-a < .2 or b-t <= .2 or h > 3.0 or 2.3 < h < 2.5 or abs(t-m) < .1 or (b-a > 3 and abs(abs(t-m)-1.1) < .1)) else ((.05, .075, .09, 1) if t < 2 else (.16, .02, .03, 1), -2) if not (abs(abs(t-m)-.35) < .11 and 1.0 < h < 1.8) else (H3("#c9ced0"), -1)
            if -3.0 <= t < -2.2 or 2.0 <= t < 2.8: return (stone(t, z), 1)
            return (tile(t, z), 0)
        d4_wall(D, "S", W0, W1-.4, S0, Z+.2, Z+4.2, door); Q.box(0, S0-.42, Z+3.5, 9.0, .02, .2, 0, "#c22a1e")
        d4_slab(D, -10.4, 7.8, S0-4.6, S0-.0, Z+3.95, Z+4.8, None, fn=lambda x, y: stone(x, 1.3)); d4_slab(D, -10.2, 7.6, S0-4.4, S0, Z+4.8, Z+5.0, H3("#7f878d"))
        d4_slab(D, -8.4, -7.6, S0-4.2, S0, Z-.4, Z+4.0, None, fn=lambda x, y: stone(y, .7)); d4_slab(D, 6.4, 7.2, S0-4.2, S0, Z-.4, Z+4.0, None, fn=lambda x, y: stone(y, .7))      # 两侧整片灰墙托着雨篷
        d4_text(Q, "公共管理与法学院", -.6, S0-4.6, Z+4.72, .68, -90, "#d2a640", "行", gap=1.62, off=.05)
        d4_slab(D, -7.6, 6.4, S0-3.4, S0, Z-.4, Z+.2, H3("#b9b7b0")); [d4_slab(D, -7.8, 6.6, S0-3.4-.4*q, S0-3.4, Z-.6, Z+.2-.1*q, H3("#a9a79f")) for q in (1,)]
        for x in (-4.2, 0, 4.0): Q.box(x, S0-3.0, Z+3.86, .5, .5, .05, 0, "#fff6dc")
        # ---- 前场车道、九级花岗岩宽台阶、右侧石板坡道、毛石挡墙、到砺山路的铺地 [照片；S08；V02 t1] ----
        d4_area(Q, d4_rect(-17, 46, -15.8, S0-4.6), lambda x, y: H3("#a9a59c") if x > 9 or x < -10.5 else d4_mul(H3("#c9c4b8"), .92 if (int(math.floor(x)) % 3 == 0) else 1), z=Z+.05)
        for q in range(9):
            y1 = -15.8-.36*q; z = Z-.145*(q+1); Q.bx(-9, 8, y1-.36, y1, z-.8, z, ("#c9c4b9", "#bfbab0")[q % 2]); Q.bx(-9, 8, y1-.37, y1-.30, z-.02, z+.012, "#dcd8cd")
        for x in (-9.4, 8.4, 12.4): Q.bx(x-.35, x+.35, -19.5, -15.6, Z-2, Z+.35, "#b6b2a8")
        Q.quad([(8.75, -19.6, Z-1.28), (12.05, -19.6, Z-1.28), (12.05, -15.8, Z+.04), (8.75, -15.8, Z+.04)], "#a8a49a")
        for q in range(12): y = -15.9-.31*q; Q.quad([(8.75, y-.05, Z+.05-.108*q-.03), (12.05, y-.05, Z+.05-.108*q-.03), (12.05, y, Z+.05-.108*q-.005), (8.75, y, Z+.05-.108*q-.005)], "#8f8b82")
        d4_area(Q, d4_rect(-10, 13.5, -26.6, -19.1), lambda x, y: d4_mul(H3("#bdb8ad"), .93 if (int(math.floor(x/1.2))+int(math.floor(y/1.2))) % 2 else 1.03), .04)
        for x0, x1 in ((-17, -9.8), (12.8, 46)):                                             # 毛石挡墙
            n = int((x1-x0)/.6)
            for a in range(n):
                for b in range(5):
                    q = d4_h(a, b, 31); zz = Z-1.5+b*.32; Q.box(x0+(a+.5)*.6+(.3 if b % 2 else 0), -16.0-.06*q, zz, .58, .4, .3, 0, ("#a8906c", "#97815f", "#b59d78", "#8b7a60", "#a39683")[int(q*5)])
            Q.bx(x0, x1, -16.25, -15.75, Z+.08, Z+.2, "#bdb6a6")
        for q in range(7): x = -8.2+q*2.7; Q.line(x-1.3, -15.1, x-1.3, -10.2, .1, "#eef0ee", Z+.065)
        d4_car(Q, -4.4, -12.7, 90, "#f2f3f3"); d4_car(Q, 3.4, -12.6, -90, "#f2f3f3"); d4_car(Q, 24, -12.4, 0); d4_car(Q, 33, -12.4, 180)
        for x, y, r in ((-15.2, -14.2, 1.0), (-9.6, -8.4, .8), (14.2, -14.7, 1.1), (16.8, -14.7, .9), (19.2, -14.8, 1.0), (22, -14.8, .9), (13, -7.9, .9), (13.6, -8.1, .8), (17.5, -7.9, .9), (21.5, -8, 1.0), (25.4, -7.9, .8), (29.6, -8, .9), (34, -8, 1.0), (38.6, -7.8, .9), (43, -8, .9)): d4_shrub(D, x, y, r)
        for q, (x, y) in enumerate(((-15.6, -7.4), (-13.6, -8.6), (-14.4, -11.0), (-12.2, -11.6))): d4_palm(D, x, y, 4.2+.35*(q % 3), seed=q)      # 端墙与路口之间四棵棕榈 [G t6]
        for q in range(8): ebike(D, -9.7, -15.2+.0*q, 0) if q == 0 else ebike(D, 9.6+q*.9, -6.9, 92)
        hedge(D, 17, -5.9, 45, -5.9, 1.0, .6)
        for x, y, a in ((-1.2, -10.4, 70), (-.2, -10.1, 250), (2.0, -17.2, 90), (5.4, -21.6, 80), (4.2, -22.0, 60), (-5.6, -21.2, -60), (.4, -6.6, 90), (17, -10.4, 180)): d4_person(D, x, y, a, z=Z-.145*int(max(0, (-15.8-y)/.36)+1) if -19 < y < -15.8 else (Z+.2 if y > S0-4.2 else None))
        fine_mesh(D, 0.2, "公法楼"); Q.make("公法楼_线脚")
        T_ = {}; d4_cypress(T_, 10.6, -10.2, 10.0, 1.9); put_tree(T_, -9.8, -13.6, 0, hgt=10.5)       # 雨篷右侧一棵大塔柏 [t70、台阶_2024]；雨篷左前一棵大玉兰（用深绿大冠常绿树）[G t6]
        put_tree(T_, 30, -10.8, 5, hgt=8); put_tree(T_, 41, -11, 5, hgt=8); put_tree(T_, 8, 18, 5, hgt=9); put_tree(T_, 20, 18.5, 5, hgt=9); put_tree(T_, 33, 18, 5, hgt=9); fine_mesh(T_, 0.5, "公法楼_树"); rot()
    d4_gongfa()
    # ==================== 继续教育学院（成教楼）M13 + M14：水泥灰墙、满墙爬山虎 ====================
    def d4_chengjiao():
        d4_rot(*D4CJ); D, Q = {}, D4Q(); Z = 22.0; CE, RB, FR = H3("#aeaba3"), H3("#8f9191"), "#eceeea"; TA, TB = Z+13.8, Z+12.5
        def cem(t, z, c=CE): return d4_mul(c, (.93+.1*d4_ns(t, z, .5, 5))*(.9 if int(z*5) % 17 == 0 else 1)*d4_nz(t, z, .03))
        fA = [(Z+1.0+3.4*k, Z+2.9+3.4*k) for k in range(4)]; fB = [(Z+1.0+4.1*k, Z+3.2+4.1*k) for k in range(3)]
        def ivyw(base, H, cover, seed, zmin=0):
            def fn(t, z):
                c = d4_ivy(t, z-Z, H, cover, seed) if z > Z+zmin else None; r = base(t, z)
                if r is None: return None
                if r[1] < 0 and c is not None and d4_ns(t, z, 1.6, seed+20) < .62: return r                       # 窗只被遮住一部分
                return (c, max(r[1], 0)+1) if c is not None else r
            return fn
        # M14 北端墙 = 入口 [V07 t167；BV1axUUz8EKz t106/110]：从北看，左边大片实墙竖排金字，中间窗带夹在两道高出女儿墙的混凝土肋里，底下是铁栅门
        def nb(t, z):
            if -8.3 <= t < -7.9 or -5.7 <= t < -5.3: return (d4_mul(RB, 1.02), 2)
            if z < Z+1.4: return (d4_mul(H3("#d3cfc4"), .86 if (int(math.floor(t*5)) % 5 == 0 or int((z-Z)*5) == 6) else 1), 1 if int((z-Z)*5) == 6 else 0)
            if -7.9 <= t < -5.7 and Z+2.7 <= z < Z+3.4: return (cem(t, z), 0)
            return (cem(t, z), 0)
        w_ = d4_fac([(-7.9, -5.7, 2)], [(z0, z1) for z0, z1 in fA[1:]], nb, FR, rail="#f2f3f0", seed=31)
        def nd(t, z):
            if -7.8 <= t < -5.8 and z < Z+2.6: return (H3("#2f9a86") if int(math.floor(t*5)) % 2 == 0 or int((z-Z)*5) in (0, 6, 12) else H3("#23302f"), -1)
            return w_(t, z)
        iv = ivyw(nd, 13.8, .54, 41, 2.2)
        d4_wall(D, "N", -13.2, 2.4, 15.2, Z-.6, TA+.2, lambda t, z: nd(t, z) if (-5.6 <= t < -3.0 or -8.4 < t < -5.2) else iv(t, z))
        for t in (-8.1, -5.5): D.update(); d4_slab(D, t-.2, t+.2, 14.6, 15.8, TA, TA+1.5, RB)
        d4_text(Q, "继续教育学院", -4.3, 15.2, Z+12.6, 1.18, 90, "#d9a62c", "宋", True, 1.28, .07)
        Q.box(-6.8, 15.25, Z+2.72, 2.3, .06, .62, 0, "#f3f3ef"); d4_text(Q, "继续教育学院", -6.8, 15.29, Z+3.2, .33, 90, "#16181a", "宋")
        Q.box(-8.9, 15.25, Z+1.5, .5, .05, .75, 0, "#7d1f24"); Q.box(-1.6, 15.25, Z+2.6, 1.7, .05, .6, 0, "#1f5cb8"); d4_text(Q, "成教楼", -1.6, 15.29, Z+3.12, .44, 90, "#f4f6f8")
        # M14 西面、南面、东面（无近照：按北端的窗和藤延续）
        wA = [(-16.8+1.1+3.55*k, -16.8+3.1+3.55*k, 2) for k in range(9)]; bA = lambda t, z: (cem(t, z), 1 if (t+16.7) % 3.55 < .35 else 0)
        d4_wall(D, "W", -16.8, 15.2, -13.2, Z-.6, TA+.2, ivyw(d4_fac(wA, fA, bA, FR, seed=32), 13.8, .62, 42)); d4_wall(D, "E", 0, 15.2, 2.4, Z-.6, TA+.2, ivyw(d4_fac([(1.2+3.55*k, 3.2+3.55*k, 2) for k in range(4)], fA, bA, FR, seed=33), 13.8, .64, 43))
        d4_wall(D, "S", -13.2, 2.4, -16.8, Z-.6, TA+.2, ivyw(d4_fac([(-12.0+3.7*k, -9.9+3.7*k, 2) for k in range(4)], fA, bA, FR, seed=34), 13.8, .6, 44)); d4_wall(D, "E", -16.8, 0, 2.4, TB-.4, TA+.2, lambda t, z: (cem(t, z), 0))
        d4_slab(D, -13.2, 2.4, -16.8, 15.2, TA-.4, TA, H3("#5f6264"))
        for a in ((-13.2, 2.4, 14.8, 15.2), (-13.2, 2.4, -16.8, -16.3), (-13.2, -12.8, -16.8, 15.2), (2.0, 2.4, -16.8, 15.2)): d4_slab(D, *a, TA, TA+.8, H3("#b9b6ad"))
        # M13：等距壁柱高出檐口、壁柱间大窗、藤蔓 [t262；Google 白点列]
        P = 51/14; wB = [(P*k+.75, P*k+P-.45, 3) for k in range(14)]
        def pb(t, z):
            if (t+.15) % P < .45: return (d4_mul(H3("#c4c1b8"), d4_nz(t, z)), 2)
            for a, (z0, z1) in enumerate(fB):
                if z1 <= z < z1+.4: return (d4_mul(CE, .82), 1)
            return (cem(t, z), 0)
        d4_wall(D, "N", 2.4, 51, 0, Z-1.5, TB, ivyw(d4_fac(wB, fB, pb, FR, seed=35), 12.5, .60, 45)); 
        def sb(t, z):                                                                       # 南面：同北面；南门在中间一跨（位置不明，按居中，照片只见门头：灰石墙、金铜牌、红黄防撞条）
            if abs(t-P*7.55) < 1.7 and z < Z+3.4:
                u = t-P*7.55
                if abs(u) < 1.2 and z < Z+2.6: return (H3("#c73a2c") if Z+1.0 < z < Z+1.2 else H3("#e0b93a") if Z+1.2 <= z < Z+1.4 else (H3("#d5d8d9") if abs(u) > 1.0 or abs(u) < .1 or z > Z+2.4 else (.06, .1, .14, 1)), -1)
                return (d4_mul(H3("#a6a49d"), .92 if int(z*5) % 4 == 0 else 1), 1)
            return s_(t, z)
        s_ = ivyw(d4_fac(wB, fB, pb, FR, seed=36), 12.5, .56, 46); d4_wall(D, "S", 2.4, 51, -15.4, Z-1.5, TB, sb); Q.box(P*7.55-1.45, -15.6, Z+1.5, .4, .04, .6, 0, "#c79f4a")
        d4_wall(D, "E", -15.4, 0, 51, Z-1.5, TB, ivyw(lambda t, z: (cem(t, z), 0), 12.5, .74, 47))                # 东端实墙满藤 [照片]
        d4_slab(D, 2.4, 51, -15.4, 0, TB-.4, TB, H3("#595c5e"))
        for a in ((2.4, 51, -.4, 0), (2.4, 51, -15.4, -14.9), (50.6, 51, -15.4, 0)): d4_slab(D, *a, TB, TB+.6, H3("#b9b6ad"))
        for k in range(15):
            for y in (.2, -15.5): Q.box(min(P*k+.08, 50.8), y, TB-.1, .5, .55, 1.0, 0, "#dedbd2")                   # 高出檐口的壁柱头（白色成排 [影像 y≈−17.5]）
        for k in range(6): Q.box(5+8.5*k, -1.6, TB, .9, .7, .7, 0, "#e9ebeb")
        for k in range(4): Q.box(-12.2, -13+8.5*k, TA, .7, .9, .7, 0, "#e9ebeb")
        for a, b, c in ((8, .55, 1), (16, .55, 4.7), (29, .55, 1), (36, .55, 8.8), (44, .55, 4.7)): d4_ac(Q, a, .2, Z+c, 90)
        # 楼前停车位与地面 [BV1axUUz8EKz t106]
        d4_area(Q, d4_rect(-9, 3.4, 15.4, 22), "#6f7275", z=Z+.045); [Q.line(-8.6+2.6*k, 17, -8.6+2.6*k, 21.8, .11, "#eef0ee", Z+.06) for k in range(5)]
        d4_car(Q, -7.3, 19.5, 90, "#f2f3f3"); d4_car(Q, -2.1, 19.5, -90, "#2b2e33"); d4_car(Q, .5, 19.5, 90, "#d8dadb"); hedge(D, 6, 2.2, 50, 2.2, 1.0, .6); hedge(D, 4, -17.6, 24, -17.6, 1, .6); hedge(D, 31, -17.6, 50, -17.6, 1, .6)
        for x, y, a in ((-7, 16.6, -90), (-6.2, 17.2, 100), (.4, 16.4, 200)): d4_person(D, x, y, a)
        fine_mesh(D, 0.2, "成教楼"); Q.make("成教楼_线脚"); T_ = {}
        for x, y, h in ((9, 6, 9), (18, 6.5, 10), (28, 6, 9), (38, 6.5, 10), (47, 6, 9)): put_tree(T_, x, y, 5, hgt=h)
        fine_mesh(T_, 0.5, "成教楼_树"); rot()
    d4_chengjiao()
    # ==================== 校医院 M10 ====================
    def d4_yiyuan():
        d4_rot(*D4XY); D, Q = {}, D4Q(); Z = 20.3; CR, BL, BL2, WHF = H3("#f0e8da"), H3("#a9adae"), H3("#8b98a4"), "#eef1f2"
        def wl(H, corners=()):
            def fn(t, z):
                h = z-Z
                if h < .8: return (d4_mul(BL2, d4_nz(t, z)), 0)
                if any(abs(t-c) < .32 for c in corners): return (BL, 0)
                if h > H-.5 or any(abs(h-3.3*k) < .15 for k in range(1, 4)): return (BL, 1 if h > H-.5 else 0)
                return (d4_mul(CR, d4_nz(t, z, .03)), 0)
            return fn
        f3 = [(Z+1.1+3.3*k, Z+2.8+3.3*k) for k in range(3)]; W = lambda a0, a1, b=3.4, n=2, w=1.8: [(a0+(b-w)/2+b*k, a0+(b+w)/2+b*k, n) for k in range(int((a1-a0)/b+.01))]
        def block(x0, x1, y0, y1, H, skip="", seed=0, roof="#8f8068", fl=f3, par="#e9e4d8"):
            for sd_, a0, a1, c in (("S", x0, x1, y0), ("N", x0, x1, y1), ("W", y0, y1, x0), ("E", y0, y1, x1)):
                if sd_ in skip: continue
                d4_wall(D, sd_, a0, a1, c, Z-1.2, Z+H, d4_fac(W(a0+(a1-a0-3.4*int((a1-a0)/3.4))/2, a1), fl, wl(H, (a0+.3, a1-.3)), WHF, head="#a9adae", seed=seed+ord(sd_)))
            d4_slab(D, x0, x1, y0, y1, Z+H-.4, Z+H, H3(roof))
            for a in ((x0, x1, y0, y0+.4), (x0, x1, y1-.4, y1), (x0, x0+.4, y0, y1), (x1-.4, x1, y0, y1)): d4_slab(D, *a, Z+H, Z+H+.6, H3(par))
        # 西北翼（3 层）：西山墙米白底+灰蓝框线、窗楣、灰蓝勒脚、绿铁门 [照片]
        def gable(t, z):
            h = z-Z
            if 1.6 < t < 2.8 and h < 2.3: return (H3("#3f7a5a") if int(t*5) % 3 else H3("#326449"), -1)
            return g_(t, z)
        g_ = d4_fac([(5.8, 8.0, 2), (10.6, 12.4, 2)], f3, wl(10, (.3, 4.6, 13.7)), WHF, head="#a9adae", seed=51)
        block(0, 37.4, 0, 14, 10, "W", 60); d4_wall(D, "W", 0, 14, 0, Z-1.2, Z+10, gable)
        for k in range(9): Q.box(3+4*k, 4.2, Z+10, .6, .6, .5, 0, "#33373a"); Q.box(4.5+4*k, 10, Z+10, .6, .6, .5, 0, "#33373a")
        # 东南两段（H 9.5，浅灰屋面白女儿墙）与白色半圆楼梯间 [Google z20；照片]
        fe = [(Z+1.0+3.1*k, Z+2.7+3.1*k) for k in range(3)]; block(1.6, 24, -14.8, -7, 9.6, "", 70, "#b4b6b6", fe); block(27.6, 37.8, -14, -5.2, 9.6, "", 80, "#b4b6b6", fe); d4_slab(D, 24, 27.6, -13.4, -7.4, Z, Z+3.4, H3("#e9e4d8"))
        for a in range(-40, 41):
            for b in range(-40, 41):
                r = math.hypot(a, b)*.2
                if r <= 3.0 and a*.2 <= 1.8 and -1.8 <= a*.2:
                    x, y = 25.8+a*.2, -7.4+abs(b)*.2
                    for k in range(int(round(Z/.2)), int(round((Z+10.4)/.2))):
                        h = k*.2-Z
                        if r > 2.55 or h > 10.1: D[(int(round((x-X0)/.2)), int(round((y-Y0)/.2)), k)] = H3("#f3f2ee") if h % 3.1 < 1.3 or h > 9.6 or (a % 5 == 0) else (.07, .13, .18, 1)
        # 门厅（2 层，朝西略凹）+ 右侧 4 层整面玻璃楼梯间 [照片]
        TH = Z+7.2; glass = lambda t, z, m=1.0: H3("#eef1f2") if (t % m) < .2 or ((z-Z) % 1.6) < .2 else D4GL[int(d4_h(int(t/m), int((z-Z)/1.6), 8)*4)]
        def hall(t, z):
            h = z-Z
            if h < .6: return (H3("#c2bfb6"), 0)
            if -6.6 < t < -1.4 and h < 3.4: return (H3("#dfe3e4") if abs((t+4) % 1.3) < .2 or 2.8 < h < 3.0 else (.07, .12, .16, 1), -1)
            if -6.9 < t < -1.1 and 4.1 < h < 6.3: return (glass(t+7, z, 1.45), -1)
            return (BL if h > 6.7 or abs(h-3.7) < .15 else d4_mul(CR, d4_nz(t, z, .03)), 1 if h > 6.7 else 0)
        d4_wall(D, "W", -8.0, 0, .6, Z-1, TH, hall); d4_slab(D, .6, 14, -8.0, 0, TH-.4, TH, H3("#a4a19a")); d4_slab(D, .6, 1.0, -8.0, 0, TH, TH+.6, H3("#e9e4d8")); d4_wall(D, "E", -7, 0, 14, Z-1, TH, lambda t, z: (CR, 0))
        Sx0, Sx1, Sy0, Sy1, TS = -6, 1.8, -16, -8.4, Z+11.6
        def stair(t, z, a0, a1):
            h = z-Z
            if h < .8: return (BL2, 0)
            if t < a0+.7 or t > a1-.7 or h > 10.9: return (d4_mul(BL2, 1.06), 1 if h > 10.9 else 0)
            if abs(h-3.2*int(h/3.2+.5)) < .2 and h > 1: return (H3("#dfe3e4"), 0)
            return (glass(t-a0, z, 1.1), -1)
        for sd_, a0, a1, c in (("W", Sy0, Sy1, Sx0), ("S", Sx0, Sx1, Sy0), ("N", Sx0, Sx1, Sy1)): d4_wall(D, sd_, a0, a1, c, Z-1, TS, lambda t, z, a0=a0, a1=a1: stair(t, z, a0, a1))
        d4_wall(D, "E", Sy0, Sy1, Sx1, Z-1, TS, lambda t, z: (d4_mul(CR, 1), 0)); d4_slab(D, Sx0, Sx1, Sy0, Sy1, TS-.4, TS, H3("#b4b6b6"))
        for a in ((Sx0, Sx1, Sy0, Sy0+.4), (Sx0, Sx1, Sy1-.4, Sy1), (Sx0, Sx0+.4, Sy0, Sy1), (Sx1-.4, Sx1, Sy0, Sy1)): d4_slab(D, *a, TS, TS+.6, H3("#e9e4d8"))
        d4_slab(D, -1.4, .6, -7.4, -.6, Z-.6, Z+.6, H3("#c9c5bb")); d4_stairs(D, "W", -7.4, -.6, -1.4, Z+.6, Z, .4, H3("#c2beb4"), H3("#d8d4ca"))       # 约 4 级台阶
        for q in range(6): Q.beam((.6, -7.2+1.25*q, Z+4.0), (-2.6, -7.2+1.25*q, Z+3.75), .1, "#dfe3e5")
        Q.quad([(-2.7, -7.5, Z+3.82), (.6, -7.5, Z+4.08), (.6, -.6, Z+4.08), (-2.7, -.6, Z+3.82)], "#8fb0bd", 1); Q.box(.52, -4, Z+3.45, .05, 5.2, .5, 0, "#cf2a22"); Q.box(.5, -.95, Z+1.6, .05, .42, .6, 0, "#c79f4a")     # 玻璃雨篷、红横幅（字读不出）、金牌
        # 前场沥青、电动车、蓝垃圾桶、架空电缆 [照片]
        d4_area(Q, [(-12.5, -18), (-6.2, -18), (-6.2, -8.2), (-3, -8.2), (-3, 14), (-10, 14)], "#74777a", z=Z+.045)
        for q in range(8): ebike(D, -2.0, 1.4+q*.8, 0)
        for y in (9.0, 9.9): kbox(D, -1.4, y, Z, .7, .7, 1.1, 0, "#2f6fb5"); kbox(D, -1.4, y, Z+1.0, .8, .8, .2, 0, "#2a5f9c")
        for a, b in (((-9.6, 13.4, Z+7.6), (0, 9, Z+8.6)), ((-9.6, 13.4, Z+7.3), (-6, -9, Z+9.6))): Q.beam(a, b, .04, "#26292b")
        Q.box(-9.6, 13.4, Z-.3, .26, .26, 8.2, 0, "#a9a79f"); d4_car(Q, -8.6, -4.2, 90, "#f2f3f3"); d4_car(Q, -8.4, 2.4, 90, "#2b2e33")
        for x, y, a in ((-3.6, -4.2, 0), (-4.6, -3.4, 190), (-5.6, 8, 90)): d4_person(D, x, y, a)
        for x in range(4, 36, 5): d4_shrub(D, x+.0, -3.2 if x > 15 and not 21 < x < 30 else 15.2, .7)
        fine_mesh(D, 0.2, "校医院"); Q.make("校医院_线脚"); T_ = {}
        for x, y, h in ((20, -3.4, 7), (33, -2.6, 7), (6, 18.4, 8), (18, 18.2, 8)): put_tree(T_, x, y, 5, hgt=h)
        fine_mesh(T_, 0.5, "校医院_树"); rot()
    d4_yiyuan()
    # ==================== 11# 家属楼 N01（无近照：米粉旧墙三层、北侧四个小凸房、灰褐屋面上一段白彩钢棚按俯视图；窗为按层规则排列） ====================
    def d4_n01():
        d4_rot(*D4N1); D, Q = {}, D4Q(); Z = 21.3; PK = H3("#d9c3b0"); H = 9.2; f = [(Z+.9+3*k, Z+2.4+3*k) for k in range(3)]
        w = lambda t, z: (d4_mul(PK, .8 if z < Z+.6 else (.9 if abs((z-Z) % 3) < .2 else 1)*(.94+.1*d4_ns(t, z, .4, 3))), 1 if z > Z+H-.4 else 0)
        for s_, a0, a1, c in (("S", 0, 35.6, 0), ("N", 0, 35.6, 17), ("W", 0, 17, 0), ("E", 0, 17, 35.6)):
            n = int((a1-a0)/3.55); d4_wall(D, s_, a0, a1, c, Z-1.2, Z+H, d4_fac([(a0+.95+3.55*k, a0+2.6+3.55*k, 2) for k in range(n)] if s_ in "SN" else [(7.6, 9.2, 2)], f, w, "#e6e8e6", head="#c4b3a2", seed=90+ord(s_)))
        d4_slab(D, 0, 35.6, 0, 17, Z+H-.4, Z+H, H3("#8d8271"))
        for a in ((0, 35.6, 0, .4), (0, 35.6, 16.6, 17), (0, .4, 0, 17), (35.1, 35.6, 0, 17)): d4_slab(D, *a, Z+H, Z+H+.6, H3("#cbb8a6"))
        d4_slab(D, 12, 18, 2, 15, Z+H, Z+H+2.2, H3("#e6e8e8")); d4_slab(D, 11.8, 18.2, 1.8, 15.2, Z+H+2.2, Z+H+2.4, H3("#f3f4f4"))
        for x in (2.5, 11.5, 20.5, 29.5): d4_slab(D, x, x+3.4, 17, 21, Z-.8, Z+2.8, PK); d4_slab(D, x-.2, x+3.6, 17, 21.2, Z+2.8, Z+3.0, H3("#8d8271")); d4_slab(D, x+1.2, x+2.2, 20.8, 21, Z, Z+2, H3("#4f5a55"))
        for k in range(10):
            for q in range(3):
                if d4_h(k, q, 91) > .45: d4_ac(Q, 3.3+3.55*k, 0, Z+.4+3*q, -90)
        fine_mesh(D, 0.2, "11号楼"); Q.make("11号楼_线脚"); rot()
    d4_n01()
