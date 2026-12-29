# -*- coding: utf-8 -*-
"""C 区（四）：能源楼 477233606、池塘 W01 + 春光亭曲桥 N27 + 喷泉、两塘间弯桥、荷塘、I♥AHUT 牌、华冶会堂 M04、圆形小筑 N19、沿街楼 N20/N21、西北门 X02、西围墙内停车带。依赖 30、33 的工具。
依据（参考/网上素材/教学区/能源楼、池塘与春光亭、华冶会堂、西北门与北侧法桐路；官方照片）：
  能源楼东面：东面_入口塔楼、东面_塔楼与转角（5 层塔楼，六列窗、五道白竖肋、凸出的大框、竖排金字、字间 7 条小窄窗、宽白金属雨篷向北伸出、两根红褐石柱、深色玻璃门、灰砖勒脚铜牌、台阶）；转角段每层一大樘白框窗；东翼北面：东翼北面与塔楼（4 层通长带窗、底层更高）；东翼东端：东翼端墙（实墙、下段灰砖）；院子：半圆草坪、球灌木、圆绿篱、银杏、思源石（能环学院_能源楼入口_思源石）。
    南面、西面、主楼北面长边：无素材，按东翼北面带窗延续；塔楼西面高出屋面处一排窗见 V07_t181。
  池塘：春光亭、春光亭_雪_水中喷泉架、喷泉与春光亭、弯桥_仿木护栏、弯桥与荷塘、岸边_红长椅、岸边_湖石、石凳与圆树池、攻玉石；岸线 Google z20。南岸、西岸近景无素材。
  荷塘与牌：荷塘旁浅水池_爱心字牌（正面朝北，心上白字 60）、通往字牌的步道；位置 Google z20 (-261,-72)。
  华冶会堂：南面_隔池塘（米色大盒、顶部六个小花格窗、屋顶向西略降、弧形雨篷）、东面与屋面_航拍、东侧航拍全景；西侧加建 V07_t179–181。北面无素材。招牌小字不刻。
  西北门：西立面_2026现状全景、西侧_红墙与球灯柱近景（两段朱红墙、压顶、金字、多头球灯柱、石球、岗亭道闸）；东面无素材。按总负责的年代取舍，不放深灰棚架。"""
if PHASE == "early":
    C_LOTUS = [(-272.2, -81.4), (-268, -80.6), (-261, -80.8), (-253.5, -81), (-250.4, -84), (-248.6, -89), (-249, -95), (-254, -99.4), (-263, -100.4), (-268.6, -98.4), (-271.2, -93), (-271.4, -87)]
    sd["water"].append({"id": "W02C", "name": "荷塘", "poly": C_LOTUS})
    C_POND = next(w["poly"] for w in sd["water"] if w.get("id") == "W01")
    for r in sd["roads"]:
        if r.get("id") == "R27": r["line"] = [(-377, 86), (-377, 3)]         # Google z20：车位在 x -384..-380，行车道在其东侧；原线压在沿街平房上
        if r.get("id") == "R09": r["line"] = [(-280, 14), (-280, -39), (-273, -44)]; r["w"] = 4.4
        if r.get("id") == "R28": r["line"] = [(-372, -10), (-371, -76)]
    C_KEEP += [[(a+(1.5 if a > -315 else -1.5), b) for a, b in C_POND], C_LOTUS, C_rect(-380, -364, 2, 31), C_rect(-345, -311, -72, -58), C_rect(-370, -350, -98, -78), C_rect(-296, -280, -146, -119), C_rect(-289, -281, -158, -119), C_rect(-385, -379, 2, 52), C_rect(-315, -300, -127, -117), C_rect(-377, -371, 68, 108), C_rect(-264, -256, -75, -66)]
    trees[:] = [t for t in trees if not (C_BOX[0] < t[0] < C_BOX[2] and C_BOX[1] < t[1] < C_BOX[3]) or C_treeok(t[0], t[1])]
    trees[:] = [t for t in trees if not ((-415 < t[0] < -383 and 86.5 < t[1] < 100) or (-409 < t[0] < -373 and 66 < t[1] < 114))]        # 门口通湖东路的引道不种树 [Google z20 (-393,93) 斑马线]
    def C_scatter(P, step, kinds, keep=.9, gap=4.5):                         # 补树：影像与 V07_t181 里树冠连片、识别漏掉的地方
        xs, ys = [p[0] for p in P], [p[1] for p in P]; y = min(ys)
        while y < max(ys):
            x = min(xs)+(step/2 if int((y-min(ys))/step) % 2 else 0)
            while x < max(xs):
                a, b = x+C_rng.uniform(-1.4, 1.4), y+C_rng.uniform(-1.4, 1.4)
                if C_poly_in(a, b, P) and C_rng.random() < keep and C_treeok(a, b) and not any(abs(t[0]-a) < gap and abs(t[1]-b) < gap for t in trees): trees.append([a, b, C_rng.choice(kinds)])
                x += step
            y += step*.88
    C_scatter([(-357, 36), (-318, 36), (-318, 5), (-357, 5)], 7.2, (5, 5, 0)); C_scatter([(-317, 12), (-285, 12), (-285, -11), (-317, -11)], 7.0, (5, 5, 0)); C_scatter([(-276, 12), (-254, 12), (-254, -39), (-276, -39)], 8, (5, 5, 0))
    C_scatter([(-283, -50), (-266, -50), (-268, -79), (-282, -79)], 6.4, (5, 5, 0)); C_scatter([(-256, -50), (-243, -50), (-243, -72), (-250, -72)], 6.6, (5, 0)); C_scatter([(-300, -109), (-284, -104), (-284, -118), (-300, -118)], 6, (5, 0)); C_scatter([(-350, -112), (-302, -112), (-302, -124), (-350, -124)], 6.4, (5, 0, 0)); C_scatter([(-346, -146), (-327, -146), (-327, -165), (-346, -165)], 7, (5, 0)); C_scatter([(-364, 78), (-302, 78), (-302, 73), (-364, 73)], 6, (0, 1, 5))
    C_scatter([(-375, 66), (-362, 66), (-362, 34), (-375, 34)], 7, (5, 0)); C_scatter([(-370, 84), (-354, 84), (-354, 70), (-370, 70)], 6, (5, 0))
if PHASE == "ground":
    C_FL += [(C_rect(-363, -290, -64, -15), C_Z["会堂"], 6), (C_rect(-362, -282, -158, -118), C_Z["能源"], 7), (C_rect(-385, -361, -64, -12), 14.4, 5), (C_rect(-384, -365, -156, -100), 14.8, 4), (C_rect(-381, -315, -9, 4), 14.4, 4), (C_rect(-369, -351, -98, -79), 14.8, 4)]
    C_flats(C_FL)                                                            # 四个模块登记的场地一次整平
    for P_, z_ in ((C_POND, C_Z["池"]), (C_LOTUS, C_Z["荷"])):               # 水面标高；岸边 4 米内缓坡到岸
        cs_ = raster(P_)
        if cs_:
            w0 = np.zeros((NX, NY), bool); w0[np.array([c[0] for c in cs_]), np.array([c[1] for c in cs_])] = True; cur = w0.copy()
            for d_ in range(1, 6):
                n_ = cur.copy()
                for ax_ in (0, 1):
                    for sh_ in (1, -1): n_ |= np.roll(cur, sh_, ax_)
                e_ = n_ & ~cur & ~WATER; S1[e_] = np.clip(S1[e_], z_+.7, z_+.7+d_*.22); cur = n_
            S1[w0] = z_
if PHASE == "ground05":
    PATHC = "#c9bfaa"
    # ---- 能源楼前院：沥青院、弧形草坪、浅灰路缘 [航拍全景] ----
    C_paint(C_rect(-309.4, -279, -148.2, -119.6), "#5b5d60", 0, None, .03); C_paint(C_rect(-362, -310, -126.2, -124.6), "#a9a599", .1); C_paint(C_rect(-360, -326, -144.4, -142.6), "#a9a599", .1); C_paint(C_rect(-309.6, -288, -148.2, -147.0), "#a9a599", .1)
    C_ISL = [(-288.6, -157.4), (-288.6, -148.4), (-294.6, -147.4)]+[(-288.0+9.0*math.cos(math.radians(a)), -140.4+8.4*math.sin(math.radians(a))) for a in range(200, 80, -10)]+[(-282.4, -131.6), (-281.6, -133), (-281.6, -157.4)]
    C_paint(C_ISL, LAWN, .15, None, .1)
    C_paint(C_rect(-362, -326, -165, -144.4), "#a7a296", 0, None, .04); C_paint(C_rect(-311, -281.6, -165, -157.4), LAWN2, 0, None, .1)      # 楼后水泥院 [Google z20]
    # ---- 池塘周围：两塘间弯桥（水泥，宽约 3 米）、沿岸小路、草地 ----
    C_BRG = [(-277.6, -79.6), (-276.4, -83), (-275.2, -86.4), (-274.4, -90), (-274.2, -94), (-275.2, -98.5), (-278, -103)]
    C_path([(-279, -79), (-262, -79.0), (-252, -79.4), (-249.0, -82), (-246.6, -89), (-246.4, -97), (-251, -102), (-264, -103), (-276, -102)], 1.7, PATHC, .05)
    for P_ in ([(-263.4, -60), (-259, -68), (-252.4, -77), (-250.4, -80)], [(-250.4, -80), (-243, -77), (-236.4, -76)], [(-263.4, -60), (-268, -52), (-270, -48)], [(-279, -79), (-284.6, -66), (-288.6, -60), (-289.6, -50)], [(-278, -103), (-290, -106), (-305, -108), (-318, -110.5), (-331, -113), (-344, -111)]): C_path(P_, 1.7, PATHC, .05)
    C_path(C_BRG, 3.0, "#cfc6b4", .3); C_paint(C_rect(-283, -276.6, -81.6, -76.6), PATHC, .05)
    C_paint(C_rect(-279.3, -227, -48.6, -43), "#b9a893", 0, None, .05)      # 教一北路西段：砖面，北侧一排树池 [Google z20]
    # ---- 会堂四周、西停车场、小筑 ----
    C_paint(C_rect(-384, -360, -64, -8.6), "#c9c0ae", 0, None, .04); C_paint(C_rect(-363, -290, -17.6, -8.2), "#8d8b86", 0, None, .04); C_paint(C_rect(-357, -297, -61.2, -52), "#b5b0a4", 0, None, .05); C_paint(C_rect(-291, -288.6, -60, -18), "#a9a599", 0)
    C_paint(C_rect(-374, -350.6, -101, -76), "#b7a78e", .0, None, .08); C_paint(C_rect(-384, -380, 2, 50), "#9a978f", 0, None, .04)
    # ---- 西北门 ----
    C_paint(C_rect(-390, -386, 60, 112), "#a7a29a", .0, None, .04); C_paint(C_rect(-414, -364, 87, 99), "#6b6d70", 0, None, .03)      # 引道接湖东路; C_paint([(-381, 91.9), (-379.4, 93), (-371.6, 93), (-370, 91.9), (-371.6, 90.8), (-379.4, 90.8)], "#c9c6bd", .15); C_paint(C_rect(-386, -367, 100.6, 111), "#a7a29a", .1, None, .04); C_paint(C_rect(-386, -372.6, 66, 86), "#a7a29a", .1, None, .04); C_paint(C_rect(-374.6, -372.6, 69, 85), LAWN, .15, None, .1)
if PHASE == "fine":
    ze = C_Z["能源"]; A4 = {}; R4 = {}; G4 = {}; T4 = {}; TW = {}; LOWE = "#a3a19c"
    SE = {"wall": "#e4dccd", "pil": "#e8e1d3", "band": "#cdc4b5", "cap": "#e4dccd", "frame": "#e3e6e2", "glass": "#4d6a75", "sill": "#e9e3d6", "base": "#97948f", "low": LOWE, "lowz": 1.4, "bandh": 1, "curt": .3, "jgap": 0, "sash": 1}
    FE = 3.65; big = lambda u0, n, P_=4.2, m=.1, nx=5: [(u0+q*P_+m, u0+(q+1)*P_-m, .8 if f_ else .5, 3.15 if f_ else 3.35, nx, .8, (f_,) if f_ == 0 else (1, 2, 3)) for q in range(n) for f_ in (0, 1)]
    # ============ 能源楼 ============
    # 东翼（4 层）北面：几乎通长带窗，底层更高 [东翼北面与塔楼]；东端整面实墙，下段灰砖，底层西北角小门 [东翼端墙]
    WX0, WX1, WY0, WY1, HW = -310.2, -288.8, -156.6, -148.2, 16.0; sw_ = dict(SE, capz=15.0)
    C_facade(A4, "N", WX0, WX1, WY1, ze, HW, sw_, big(.2, 5), [], 4, FE, .6, 101); C_facade(A4, "S", WX0, WX1, WY0, ze, HW, sw_, big(.2, 5), [], 4, FE, .6, 102)
    C_facade(A4, "E", WY0, WY1, WX1, ze, HW, dict(sw_, lowz=4.4), [(7.0, 8.0, .0, 3.35, 1, 1.0, (0,))], (), 4, FE, .6, 103); C_facade(A4, "W", WY0, -149.6, WX0, ze, HW, sw_, (), (), 4, FE, .6, 104)
    LXa, LXb, LYa, LYb = -316.0, -310.0, -149.6, -141.6                      # 转角段东面：每层一大樘多格白框窗
    C_facade(A4, "E", WY1, LYb, LXb, ze, HW, sw_, [(.3, 6.2, .8, 3.15, 6, .8)], (), 4, FE, .6, 105); C_facade(A4, "W", LYa, LYb, LXa, ze, HW, sw_, [(1.0, 6.6, .8, 3.15, 6, .8)], (), 4, FE, .6, 106); C_facade(A4, "S", LXa, WX0, LYa, ze, HW, sw_, (), (), 4, FE, .6, 107)
    BX0, BX1, BY0, BY1, HB = -360.0, -320.8, -142.6, -126.2, 15.8; sb_ = dict(SE, capz=15.0)
    C_facade(A4, "N", BX0, BX1, BY1, ze, HB, sb_, big(.6, 9), [], 4, FE, .6, 108); C_facade(A4, "S", BX0, BX1, BY0, ze, HB, sb_, big(.6, 9), [], 4, FE, .6, 109)
    C_facade(A4, "W", BY0, BY1, BX0, ze, HB, sb_, [(6.6, 9.8, .8, 3.15, 3, .8)], (), 4, FE, .6, 110); C_facade(A4, "E", -129.4, BY1, BX1, ze, HB, sb_, (), (), 4, FE, .6, 118)
    # 塔楼（5 层）东面：按入口塔楼照片逐项量（u 自南向北，全宽 12.8 米）
    VX0, VX1, VY0, VY1, HV = -320.8, -309.6, -141.6, -128.8, 20.2; sv_ = dict(SE, capz=19.6, bandh=1, capd=0)
    slit = (16.2, 15.2, 12.7, 11.9, 9.3, 8.4, 5.4); rows4 = ((4.6, 6.8), (8.0, 10.2), (11.8, 14.0), (15.8, 18.0)); fin = [6.3+q*1.07 for q in range(5)]; WL, WR = 5.3, 11.7
    def ovT(u, z):
        if .2 < z < 4.0 and u < 4.8: return (0, cH(LOWE, 0, 1.0 if (int(z/.8)+int(u/1.2)) % 2 else .94) if (z % .8) > .2 else cH("#8b8984"))                                # 灰砖勒脚
        if 1.8 < u < 3.2 and any(abs(z-s_) < .2 for s_ in slit): return (-1, cH("#2e3d45", 1))
        if any(abs(u-f_) < .2 for f_ in fin) and 4.2 < z < 18.4: return (4, cH("#fbfcfa"))                                                                                  # 五道白竖肋
        if WL < u < WR and 4.4 < z < 18.4:
            for a_, b_ in rows4:
                if a_ < z < b_: return (-1, cH("#e6e8e4")) if (abs(z-(a_+1.5)) < .1 or abs(z-a_) < .11 or abs(z-b_) < .11) else (-2, cH("#2f7fb8", 1) if (a_ < 5 and u > fin[2] and cR(int(u*2)) < .8) else C_glass(SE, int(u/1.07), int(a_), z-a_, 9))
            return (-1, cH("#ddd4c4"))
        if 4.7 < u < 12.2 and 4.4 < z < HV: return (1, cH("#ebe4d6", 0, .93 if (int(z*5) % 4 == 0) else 1.0))                                                              # 凸出的大框（高到檐口）
        return None
    C_facade(A4, "E", VY0, VY1, VX1, ze, HV, sv_, (), (), 5, FE, .6, 111, over=ovT); cbox(A4, VX1-.4, VX1+.4, VY0+4.7, VY0+12.2, ze+HV, ze+HV+.6, "#ebe4d6")
    C_facade(A4, "N", VX0, VX1, VY1, ze, HV, sv_, [(1.0, 3.6, .8, 2.9, 3, .8), (5.0, 7.6, .8, 2.9, 3, .8)], (), 5, FE, .6, 112); C_facade(A4, "S", VX0, VX1, VY0, ze, HV, sv_, [(1.0, 3.6, .8, 2.9, 3, .8, (4,)), (6.6, 9.4, .8, 2.9, 3, .8, (4,))], (), 5, FE, .6, 113)
    C_facade(A4, "W", VY0, VY1, VX0, ze, HV, sv_, [(q*2.0+.6, q*2.0+2.2, .6, 2.4, 2, .6, (4,)) for q in range(6)], (), 5, FE, .6, 114)                                       # 塔楼西面高出北楼的一排窗 [V07_t181]
    C_text("C_能源楼_金字", "能源楼", VX1, VY0+1.7, ze+18.2, 1.6, "E", 1.85, "#f2b93c", vertical=True)
    # 入口：宽而平的白色金属雨篷（向北伸出塔楼）、红褐石柱、深色玻璃门、铜牌、宽台阶
    cy0, cy1 = VY0+1.6, VY0+16.4
    for j in range(cJ(cy0), cJ(cy1)):
        y_ = Y0+(j+.5)*.2; t = (y_-cy0)/(cy1-cy0); xe = VX1+4.6+.5*math.sin(math.pi*t)
        for i in range(cI(VX1 if y_ < VY1 else VX1-3.0), cI(xe)):
            f_ = i >= cI(xe)-2 or j < cJ(cy0)+2 or j >= cJ(cy1)-2 or (y_ > VY1 and i < cI(VX1-2.6))
            for k in range(cK(ze+3.8), cK(ze+5.0) if f_ else cK(ze+4.2)): A4[(i, j, k)] = cH("#e9eef0" if (j-cJ(cy0)) % 7 else "#b4bdc1") if f_ else cH("#c9c4ba")
            if not f_: A4[(i, j, cK(ze+4.7))] = cH("#8d9295")
    for y_ in (VY0+3.6, VY0+11.4):
        cbox(A4, VX1+.2, VX1+1.4, y_, y_+1.1, ze+.6, ze+3.8, "#b5836c")
        for k in range(1, 4): cbox(A4, VX1+1.4, VX1+1.6, y_+.1, y_+1.0, ze+.6+k*.8, ze+.8+k*.8, "#a57560")
    cbox(A4, VX1+.2, VX1+1.0, VY0+12.8, VY0+13.8, ze+.6, ze+3.8, "#a9a7a2"); cbox(A4, VX1+1.0, VX1+1.2, VY0+12.1, VY0+12.6, ze+1.2, ze+3.4, "#3d4347")                      # 右侧灰墩、竖牌
    for q in range(4):
        for k in range(2): cbox(A4, VX1+.2, VX1+.4, VY0+1.0+q*.7, VY0+1.6+q*.7, ze+2.0+k*.6, ze+2.4+k*.6, "#c7bfae" if q < 3 else "#6b9a8a")                                  # 一组铜牌（字小不刻）
    cbox(A4, VX1-.4, VX1+.2, VY0+4.8, VY0+11.4, ze+.6, ze+3.8, cH("#1f2b30", 1))
    for q in range(5): cbox(A4, VX1+.2, VX1+.4, VY0+4.8+q*1.6, VY0+5.0+q*1.6, ze+.6, ze+2.8, "#4a5256")
    cbox(A4, VX1+.2, VX1+.6, VY0+4.8, VY0+11.4, ze+2.8, ze+3.2, "#c9cfd0"); cbox(A4, VX1+.4, VX1+.6, VY0+6.6, VY0+7.4, ze+1.8, ze+2.1, "#d9402c")
    for q, w_ in enumerate((0, .4, .8)): cbox(A4, VX1-.2, VX1+5.4+w_, VY0+2.6-w_, VY0+18.0+w_, ze-.6, ze+.6-q*.2, ("#d6cfc1", "#c4bcae", "#d6cfc1")[q])
    cbox(A4, VX1+3.6, VX1+5.6, VY0-.6, VY0+1.6, ze-.2, ze+.5, "#b4ada0"); C_ball(A4, VX1+4.6, VY0+.5, .7, .9, "#3f7a2d"); C_ac(A4, "E", VX1, VY0+12.4, ze+5.4, .0); ebike(A4, VX1+2.6, VY0+15.4, 0); kbox(A4, VX1+5.0, cy1-.6, ze+5.0, .5, .5, .3, 0, "#e0b84a")
    # 低附房
    C_facade(A4, "S", -325.6, -310.4, -156.4, ze, 4.0, dict(SE, capz=3.4), [(q*3.6+1.0, q*3.6+3.0, .9, 2.6, 2, None) for q in range(4)], (), 1, 3.0, .4, 115); C_facade(A4, "N", -325.6, -316.0, -151.0, ze, 4.0, dict(SE, capz=3.4), [(1.0, 3.0, .9, 2.6, 2, None), (4.6, 6.6, .9, 2.6, 2, None)], (), 1, 3.0, .4, 116); C_facade(A4, "W", -156.4, -151.0, -325.6, ze, 4.0, dict(SE, capz=3.4), (), (), 1, 3.0, .4, 117)
    zE = {}
    zE["w"] = C_roof(R4, [C_rect(WX0-.4, WX1-.5, WY0+.5, WY1-.5), C_rect(LXa+.5, LXb-.5, WY0+7.4, LYb+.4)], ze+15.2, C_conc("#77726c", 31, 0)); zE["b"] = C_roof(R4, [C_rect(BX0+.5, BX1-.1, BY0+.5, BY1-.5)], ze+15.0, C_conc("#77726c", 32, 0)); zE["v"] = C_roof(R4, [C_rect(VX0+.5, VX1-.5, VY0+.5, VY1-.5)], ze+19.6, C_conc("#77726c", 33, 0)); C_roof(R4, [C_rect(-325.2, -310.6, -156, -151.4)], ze+3.6, C_conc("#6f6d6a", 34, 0))
    C_pv(A4, WX0+1.2, WX1-1.4, WY0+1.2, WY1-.8, zE["w"], 3.3, 2.6); C_pv(A4, BX0+1.4, -325.6, BY0+1.4, BY1-1.0, zE["b"], 3.5, 2.4); C_pv(A4, VX0+1.6, VX1-2.0, VY0+1.0, VY1-.8, zE["v"], 3.0, 2.2)
    for b_ in range(9):
        for f_ in range(4):
            if cR(b_, f_, 111) < .3: C_ac(A4, "S" if b_ % 2 else "N", BY0 if b_ % 2 else BY1, BX0+.6+b_*4.2, ze+.6+f_*FE+.1)
    print("[C区] 能源楼格数", len(A4))
    # 院子
    for x_, c_ in ((-300.8, "#f2f3f3"), (-297.6, "#f2f3f3"), (-304, None)): car(G4, x_, -144.0, 90, c_)
    for x_ in (-305.6, -302.4, -299.2, -296.0): C_line(x_, -146.8, x_, -141.4, .14)
    C_line(-305.6, -141.4, -296, -141.4, .14)
    for q in range(4): (bike if q == 0 else ebike)(G4, -308.6, -147.0+q*.9, 0)
    for q in range(8): (bike if q % 3 == 0 else ebike)(G4, -302.8, -125.2+q*.7, 180)
    C_scol = "#cfa98a"; sx, sy = -292.4, -142.6; zg = C_gz(sx, sy)
    cbox(G4, sx-1.0, sx+1.0, sy-1.6, sy+1.6, zg-.2, zg+.4, "#7d4a45"); cbox(G4, sx-.8, sx+.8, sy-1.3, sy+1.3, zg+.4, zg+.6, "#8f5953")
    for j in range(-6, 6):
        h_ = 2.0-.0108*(j+1)**2-(.25 if j < -4 else 0); w_ = 2 if abs(j) < 5 else 1
        for i in range(-w_, w_):
            for k in range(int(h_*5)): G4[(cI(sx)+i, cJ(sy)+j, cK(zg+.6)+k)] = cH(C_scol, 0, .94+.1*cR(i, j, k))
    C_text("C_能源楼_思源", "思源", sx+.4, sy-.36, zg+2.36, .72, "E", .1, "#b3261e", vertical=True)
    for q in range(90):
        a_ = cR(q, 1)*6.28; r_ = 1.7+cR(q, 2)*1.1; kbox(G4, sx+math.cos(a_)*r_*.8, sy+math.sin(a_)*r_*1.15, zg, .3, .3, .3+.2*(q % 2), 0, ("#8d2a5a", "#b8417e", "#5d2140", "#c25a9a")[q % 4])
    def ginkgo(T, x, y, H=8.5):                                              # 院内银杏：直干、窄塔形，夏季黄绿
        i0, j0, k0 = cI(x), cJ(y), cK(ground_top(x, y)); n = int(H*5)
        for k in range(n-4):
            for a in range(2): T[(i0+a, j0, k0+k)] = cH("#efece4" if k < 6 else "#7a6a55")
        for q in range(520):
            f = cR(q, 1); z = 2.0+(H-2.0)*f; R = 1.9*(1-f)**.6*(.55+.6*cR(q, 2)); a = cR(q, 3)*6.283; x_, y_, z_ = int(i0+math.cos(a)*R*5), int(j0+math.sin(a)*R*5), int(k0+z*5)
            for da, db, dc in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1), (1, 0, 1)): T.setdefault((x_+da, y_+db, z_+dc), C_leafcol("#8dbb42", .75+.5*cR(q, da, db)))
    ginkgo(G4, -291.4, -137.6)
    for i in range(-13, 14):                                                 # 圆形修剪绿篱 + 球灌木 [东翼端墙 右下]
        for j in range(-13, 14):
            if i*i+j*j < 170:
                for k in (range(0, 5) if i*i+j*j > 130 else (4,)): G4[(cI(-286.4)+i, cJ(-138.8)+j, cK(C_gz(-286.4, -138.8))+k)] = cH(("#4a5a34", "#5b6b3a", "#6a4a3c")[int(cR(i, j)*3)])
    C_ball(G4, -286.4, -138.8, 1.1, .9, "#3f7a2d")
    for x_, y_ in ((-284.4, -146), (-285, -152), (-283.4, -135.0)): C_ball(G4, x_, y_, .9, 0, "#4c8f33")
    hedge(G4, -309, -119.0, -297, -119.0, 1.0, .7); put_tree(T4, -286.6, -145.6, 1, hgt=6)
    C_shed(G4, -314.6, -307.4, -124.0, -121.8, "#eef0ee", "#b9bec0", 2.4)
    C_people(G4, [(-300, -133, 10), (-294, -127, 190), (-303.0, -131.6, 0), (-288, -124.4, 180)], 4)
    person(G4, -307, -134.6, 0, ze+.6); person(G4, -306.4, -128, 90, ze+.6)
    # ============ 池塘驳岸 ============
    zp_ = C_Z["池"]; cR2 = ("#b98a74", "#a9705c", "#c7a184", "#8f6a55", "#bfa27c")                     # 红褐、黄褐乱石 [岸边_湖石]
    def rocks(P, zw, dens=1.0, hmx=1.2):
        for (x1, y1), (x2, y2) in zip(P, P[1:]+P[:1]):
            L = math.hypot(x2-x1, y2-y1); n = max(1, int(L/.85*dens))
            for q in range(n):
                t = (q+.5)/n; x_, y_ = x1+(x2-x1)*t+(cR(x1*9, q, 1)-.5)*.7, y1+(y2-y1)*t+(cR(y1*9, q, 2)-.5)*.7
                if -279.5 < x_ < -272.8 and -101 < y_ < -80: continue        # 弯桥两侧是直立石墙
                kbox(G4, x_, y_, zw-.6, .7+cR(q, x1, 3)*.9, .6+cR(q, x1, 4)*.7, .9+cR(q, y1, 5)*hmx*.75, cR(q, x2, 6)*90, cR2[int(cR(q, x1, 7)*5) % 5])
    wallN = [(-343.4, -69.4), (-331.6, -69.0), (-327.4, -62.2), (-318.6, -61.8)]
    rocks(C_POND, zp_, 1.0, 1.2)
    for (x1, y1), (x2, y2) in zip(wallN[:-1], wallN[1:]):                    # 北岸米白矮挡墙 [东侧航拍全景]
        L = math.hypot(x2-x1, y2-y1); a_ = math.degrees(math.atan2(y2-y1, x2-x1)); kbox(G4, (x1+x2)/2, (y1+y2)/2+.8, zp_-.2, L+.3, .3, 1.6, a_, "#ddd6c8"); kbox(G4, (x1+x2)/2, (y1+y2)/2+.8, zp_+1.4, L+.4, .5, .2, a_, "#b08a72")
        for q in range(int(L/2.4)+1): t = min(1, q*2.4/L); kbox(G4, x1+(x2-x1)*t, y1+(y2-y1)*t+.8, zp_-.2, .5, .5, 2.0, a_, "#e6e0d3")
    # 两塘之间的弯桥：西沿仿木护栏 + 方墩 + 灌木槽，东沿石砌矮边 [弯桥_仿木护栏、弯桥与荷塘、仿木护栏与喷泉]
    WOOD, WOOD2 = "#a08a6c", "#8a7458"; bd = []
    for (x1, y1), (x2, y2) in zip(C_BRG[:-1], C_BRG[1:]):
        L = math.hypot(x2-x1, y2-y1)
        for q in range(int(L/.4)): t = q*.4/L; bd.append((x1+(x2-x1)*t, y1+(y2-y1)*t, (y2-y1)/L, -(x2-x1)/L))
    zbr = max(C_gz(x_, y_) for x_, y_, _, _ in bd[len(bd)//3:2*len(bd)//3])
    for q, (x_, y_, nx_, ny_) in enumerate(bd):                              # (nx,ny) 指向西侧池面
        xa, ya = x_+nx_*1.6, y_+ny_*1.6; xb, yb = x_-nx_*1.6, y_-ny_*1.6; zz_ = C_gz(x_, y_); an_ = math.degrees(math.atan2(-nx_, ny_))
        kbox(G4, xa+nx_*.2, ya+ny_*.2, zp_-.8, .5, .4, zz_-zp_+.9, an_, cR2[q % 5]); kbox(G4, xb, yb, zp_-.8, .5, .4, zz_-zp_+1.0, an_, "#c2b8a4")
        if q % 7 == 0: kbox(G4, xa, ya, zz_, .5, .5, 1.1, an_, "#8f7d68"); kbox(G4, xa, ya, zz_+1.1, .6, .6, .2, an_, "#a08d76")
        elif (q//7) % 3 != 2: kbox(G4, xa, ya, zz_+.7, .5, .3, .2, an_, WOOD)
        else: kbox(G4, xa, ya, zz_, .5, .7, .5, an_, "#b9b1a2"); kbox(G4, xa, ya, zz_+.5, .5, .9, .7, an_, ("#5b9340", "#4b8a35", "#6aa24b")[q % 3])
    # ============ 春光亭 N27 ============
    P7 = {}; hx, hy = -324.5, -78.4; zb7 = zp_+.8; RD7 = "#b5342a"; TL7, TL8 = "#cf6238", "#b14e2c"
    def hexd(x, y): return max(abs(x*math.cos(math.radians(a))+y*math.sin(math.radians(a))) for a in (90, 30, 150))
    for i in range(-24, 25):
        for j in range(-24, 25):
            x_, y_ = (i+.5)*.2, (j+.5)*.2; d = hexd(x_, y_); an = math.degrees(math.atan2(y_, x_)) % 60; cn = 1-abs(an if an < 30 else 60-an)/30.0; r_ = math.hypot(x_, y_)
            if d < 2.9:
                for k in range(cK(zb7-.4), cK(zb7)): P7[(cI(hx)+i, cJ(hy)+j, k)] = cH("#aaa598" if d > 2.6 else "#c4beb0")
            lim = 3.1+.75*max(0, cn)**6                                      # 翼角挑出
            if d < lim:
                e = d/3.1; h_ = 3.3+2.5*(1-min(e, 1))**1.55+(.55*max(0, cn)**5*max(0, e-.62)/.38 if e > .62 else 0); rib = cn > .93 and d > .3; k0 = cK(zb7+h_)
                for k in range(k0-1, k0+(2 if rib else 1)): P7[(cI(hx)+i, cJ(hy)+j, k)] = cH(TL8 if rib else TL7, 0, .9 if (int((an if an < 30 else 60-an)*r_*.12) % 2) else 1.05)
                if 2.9 < d <= 3.1: P7[(cI(hx)+i, cJ(hy)+j, k0-2)] = cH("#8b3a26")
                if 2.1 < d < 2.45:
                    for k in range(cK(zb7+2.7), cK(zb7+3.1)): P7[(cI(hx)+i, cJ(hy)+j, k)] = cH(RD7 if k % 2 else "#3f6f5a")       # 额枋挂落
    cbox(P7, hx-.3, hx+.3, hy-.3, hy+.3, zb7+5.6, zb7+6.2, TL8); cbox(P7, hx-.2, hx+.2, hy-.2, hy+.2, zb7+6.2, zb7+6.6, "#c4502e"); cbox(P7, hx-.1, hx+.1, hy-.1, hy+.1, zb7+6.6, zb7+7.0, "#c4502e")
    for q in range(6):
        a = math.radians(q*60); x_, y_ = hx+2.55*math.cos(a), hy+2.55*math.sin(a); kbox(P7, x_, y_, zb7, .4, .4, 3.1, 0, RD7); kbox(P7, x_, y_, zp_-.8, .4, .4, .9, 0, "#7f7b72")
    def rail(x1, y1, x2, y2, c1=WOOD, c2=WOOD2):                             # 坐凳栏
        L = math.hypot(x2-x1, y2-y1); a_ = math.degrees(math.atan2(y2-y1, x2-x1)); kbox(P7, (x1+x2)/2, (y1+y2)/2, zb7+.6, L, .4, .2, a_, c1)
        for q in range(int(L/.9)+1): t = min(1, (q*.9+.1)/max(L, .1)); kbox(P7, x1+(x2-x1)*t, y1+(y2-y1)*t, zb7, .2, .2, .6, a_, c2)
    hv = [(hx+2.9*math.cos(math.radians(q*60)), hy+2.9*math.sin(math.radians(q*60))) for q in range(6)]
    for q in range(6):
        if q not in (0, 5): rail(*hv[q], *hv[(q+1) % 6], RD7, "#9c2d24")
    BR = [(-321.8, -78.7), (-317.5, -78.7), (-317.5, -76.5), (-313.0, -76.5), (-313.0, -72.5), (-311.0, -72.5), (-311.0, -66.8)]                     # 曲桥折线 [Google z20 量]
    for (x1, y1), (x2, y2) in zip(BR[:-1], BR[1:]): cbox(P7, min(x1, x2)-.8, max(x1, x2)+.8, min(y1, y2)-.8, max(y1, y2)+.8, zb7-.4, zb7, "#b9b3a6")
    for q, ((x1, y1), (x2, y2)) in enumerate(zip(BR[:-1], BR[1:])):
        for x_, y_ in ((x1, y1), ((x1+x2)/2, (y1+y2)/2)): cbox(P7, x_-.2, x_+.2, y_-.2, y_+.2, zp_-.8, zb7-.4, "#7f7b72")
        for sg in (-1, 1):
            if abs(y1-y2) < .1: rail(min(x1, x2)+(1.0 if q else 1.2), y1+sg*.7, max(x1, x2)-1.0, y1+sg*.7)
            elif abs(y1-y2) > 2.1: rail(x1+sg*.7, min(y1, y2)+1.0, x1+sg*.7, max(y1, y2)-1.0)
    G4.update(P7); person(G4, hx+.8, hy+.6, 200, zb7); person(G4, hx-1.0, hy-.6, 40, zb7); person(G4, -315, -76.5, 180, zb7)
    # 圆形喷泉架：十几股水柱成一圈向外落 [喷泉与春光亭、春光亭_雪_水中喷泉架]
    fx, fy = -312.0, -85.0; WJ = cH("#eaf5f7")
    for R_ in (3.6, 2.4):
        for q in range(140): a = q/140*6.283; G4[(cI(fx+math.cos(a)*R_), cJ(fy+math.sin(a)*R_), cK(zp_))] = cH("#6d5a48")
    for q in range(16):
        a = q*math.pi/8
        for t_ in range(46):
            t = t_/45; r_ = 1.0+2.4*t; z_ = 4.0*(1-(1.55*t-.55)**2) if t > .0 else 2.8
            if z_ > 0 and cR(q, t_) < .9: G4[(cI(fx+math.cos(a)*r_), cJ(fy+math.sin(a)*r_), cK(zp_+z_))] = cF(WJ, .9+.12*(t_ % 2))
    for q in range(60): a = cR(q)*6.28; r_ = 3.0+cR(q, 1)*1.0; G4[(cI(fx+math.cos(a)*r_), cJ(fy+math.sin(a)*r_), cK(zp_))] = cH("#d6e8e8")
    # 睡莲片（弯桥西侧水面）[弯桥与荷塘]
    for q in range(130):
        x_, y_ = -279.6-cR(q, 1)*7*cR(q, 4), -84-cR(q, 2)*12; i, j = cI(x_), cJ(y_)
        for a, b in ((0, 0), (1, 0), (0, 1), (1, 1), (-1, 0)): G4.setdefault((i+a, j+b, cK(zp_)), cH(("#6f9a4a", "#5b8a3f", "#86a855")[q % 3]))
    # 攻玉石：黄褐卧石红字，旁有垂柳喷泉（准确位置未确认，放在东岸小广场边）
    gx, gy = -281.6, -78.6; zg2 = C_gz(gx, gy)
    for i in range(-3, 4):
        for j in range(-6, 6):
            h_ = 2.1-.04*(j+.5)**2-.05*max(0, i-1)**2+(.2 if j < 0 else 0)
            for k in range(int(h_*5)): G4[(cI(gx)+i, cJ(gy)+j, cK(zg2)+k-1)] = cH("#b99a72", 0, .88+.2*cR(i, j, k//2))
    C_text("C_攻玉石", "攻玉", gx+.8, gy-.4, zg2+1.8, .72, "E", .1, "#b3261e", vertical=True)
    # ============ 荷塘 ============
    LT = {}; zl = C_Z["荷"]; rocks(C_LOTUS, zl, 1.0, .9); gk = ("#4f9a63", "#3f8a55", "#5aa66a", "#3a7f4e", "#6bb074")
    for q in range(1500):
        x_, y_ = -272.5+cR(q, 1)*24.5, -101+cR(q, 2)*21
        if not C_poly_in(x_, y_, C_LOTUS): continue
        i, j = cI(x_), cJ(y_); k = cK(zl)+1+int(cR(q, 3)*5); r_ = 1.5+cR(q, 4)*1.2; c = cH(gk[int(cR(q, 5)*5) % 5])
        for a in range(-3, 4):
            for b in range(-3, 4):
                if a*a+b*b <= r_*r_: LT[(i+a, j+b, k+(1 if a*a+b*b > r_*r_-2.2 and cR(q, 6) < .5 else 0))] = cF(c, .9 if (a+b) % 2 else 1.05)
        for kk in range(cK(zl)-1, k): LT.setdefault((i, j, kk), cH("#4a6b3a"))
        if q % 13 == 0:
            for kk in range(k, k+3): LT[(i+2, j, kk)] = cH("#5d8a48")
            for a, b, c_, h_ in ((0, 0, 0, "#f6efe2"), (1, 0, 0, "#f3c9d4"), (-1, 0, 0, "#f3c9d4"), (0, 1, 0, "#f6e3e6"), (0, -1, 0, "#f6e3e6"), (0, 0, 1, "#f3c9d4" if q % 2 else "#fbf8ee")): LT[(i+2+a, j+b, k+3+c_)] = cH(h_)
    C_mesh(LT, .2, "C_荷塘")
    # I♥AHUT 牌：白字红心，心上白字 60，牌面朝北（背对荷塘）
    IA = {}; gx0, gy0 = -258.0, -72.8; zi = C_gz(-261, -72.8); W5 = cH("#fbfbf8"); K0 = cK(zi); FNT = {"I": ("###", ".#.", ".#.", ".#.", ".#.", ".#.", ".#.", "###"), "A": ("..##..", "..##..", ".####.", ".#..#.", ".#..#.", "######", "##..##", "##..##"), "H": ("##..##", "##..##", "##..##", "######", "######", "##..##", "##..##", "##..##"), "U": ("##..##", "##..##", "##..##", "##..##", "##..##", "##..##", "######", ".####."), "T": ("######", "######", "..##..", "..##..", "..##..", "..##..", "..##..", "..##.."), "@": ("..##...##..", ".####.####.", "###########", "###########", "###########", ".#########.", "..#######..", "...#####...", "....###....", ".....#.....")}
    u = 0
    for ch in "I@AHUT":                                                      # 从北看自左(东)向右(西)
        rows = FNT[ch]
        for r_, row in enumerate(rows):
            for a, t in enumerate(row):
                if t == "#":
                    for d in range(2): IA[(cI(gx0)-u-a, cJ(gy0)+d, K0+2+len(rows)-1-r_)] = cH("#e0242a") if ch == "@" else W5
        if ch == "@": C_text("C_字牌_60", ["H60"], X0+(cI(gx0)-u-2)*.2, Y0+(cJ(gy0)+2)*.2, (K0+2+9)*.2-.1, 1.5, "N", 0, "#ffffff")
        u += len(rows[0])+1
    for a in range(-1, u+1):
        for d in range(-1, 3): IA[(cI(gx0)-a, cJ(gy0)+d, K0+1)] = cH("#d9d6cd"); IA[(cI(gx0)-a, cJ(gy0)+d, K0)] = cH("#c9c5ba")
    C_mesh(IA, .2, "C_IloveAHUT")
    for x_, y_ in ((-266, -76.6), (-255.6, -77.4), (-249.8, -74), (-264.4, -76.8), (-257.4, -77.2)): C_ball(G4, x_, y_, .7, 0, "#5b9d3a")
    for x_, y_, a_ in ((-262, -77.6, 0), (-254, -77.6, 0), (-245.2, -85, 90), (-281.8, -74.6, 90)): kbox(G4, x_, y_, C_gz(x_, y_), .3, .5, .4, a_, "#8f8a80"); kbox(G4, x_, y_, C_gz(x_, y_)+.4, 1.9, .5, .2, a_, "#b9cf5a")      # 刷绿石条凳
    for x_, y_, a_ in ((-300, -105.6, 90), (-316, -108.6, 90), (-332, -111.6, 90), (-283.4, -70, 180)): bench(G4, x_, y_, a_, "#b5342a")                    # 沿岸红长椅
    for x_, y_ in ((-279.6, -75.4), (-272.6, -76.2)):                        # 水刷石圆树池、刷白树干
        for i in range(-6, 7):
            for j in range(-6, 7):
                if i*i+j*j <= 38: G4[(cI(x_)+i, cJ(y_)+j, cK(C_gz(x_, y_))+1)] = cH("#4b8a35"); G4[(cI(x_)+i, cJ(y_)+j, cK(C_gz(x_, y_)))] = cH("#cfc9bd")
                if 24 < i*i+j*j <= 38: G4[(cI(x_)+i, cJ(y_)+j, cK(C_gz(x_, y_))+2)] = cH("#d9d4c8")
        put_tree(T4, x_, y_, 5, hgt=8)
    C_people(G4, [(-259.5, -69.6, -90), (-262.8, -69.8, -80), (-257, -70.6, 180), (-275.0, -87, 95), (-274.4, -93.6, -80), (-247.4, -86, -80), (-268, -45.6, 0), (-245, -46, 180), (-281, -20, 85), (-300, -107.2, 10)], 9)
    lamp(G4, -266, -78.2, 90, 4.6, True); lamp(G4, -253.6, -77.6, 90, 4.6, True)
    for q in range(8): C_ball(G4, -271+q*2.9, -41.4, .8, 0, "#4c8f33")       # 路北一排圆灌木 [Google z20 y=-41.5]
    hedge(G4, -279, -49.6, -241, -49.6, 1.0, .7)
    for x_, y_, h_ in ((-346.6, -83, 9.5), (-350, -99.6, 9), (-336.5, -66.0, 8), (-314.6, -63.6, 8), (-304.6, -69.6, 9.5), (-297.0, -61.2, 9), (-286.2, -61.8, 8.5), (-281.4, -100.4, 9), (-293, -104.4, 9), (-311, -107.8, 8.5), (-322.6, -109.8, 9), (-338, -110.8, 9)): C_willow(TW, x_, y_, h_, 3.6+cR(x_, 1)*.8)
    # ============ 华冶会堂 M04 ============
    zh = C_Z["会堂"]; B4 = {}; TAN = {"wall": "#e2cdb4", "pil": "#ead8c1", "band": "#cfb898", "cap": "#d8c2a6", "frame": "#5a5148", "glass": "#39434a", "bandh": 0, "base": "#b9a58b", "sill": "#d9c3a5", "curt": 0}
    OX0, OX1, OY0, OY1, HO_ = -314.6, -299.0, -52.4, -26.8, 18.4
    topS = [4.6+q*1.45 for q in range(6)]; topE = [q*4.24+1.4+t*.9 for q in range(6) for t in range(3)]
    def ovS(u, z):                                                           # 顶部六个小花格窗、底部小方洞 [南面_隔池塘]；屋顶向西略降用檐口线表现
        if 14.6 < z < 15.6 and any(0 < u-q < .7 for q in topS): return (-1, cH("#7a5d50" if (int(z*5)+int(u*5)) % 2 else "#c9b39a"))
        if 1.4 < z < 2.6 and any(0 < u-q < 1.2 for q in (1.4, 3.6, 12.8)): return (-2, cH("#38434a", 1))
        return (-3, None) if z > 17.0+u*.09 else None
    ovE = lambda u, z: (-1, cH("#6e6458")) if (15.8 < z < 16.4 and any(0 < u-q < .4 for q in topE)) else ((-1, cH("#c3ab90")) if (1.0 < z < 14.8 and (u-.2) % 4.24 > .5 and (u-.2) % 4.24 < 3.8) else None)      # 柱间深凹 [东面与屋面_航拍]
    st4 = dict(TAN, capz=17.8, capd=1)
    C_facade(B4, "S", OX0, OX1, OY0, zh, HO_, dict(st4, capd=0), (), (), 1, 5, .6, 121, skip=lambda u, z: z > 17.0+u*.09, over=lambda u, z: (0, cH("#cbb498")) if z > 16.6+u*.09 else ovS(u, z)); C_facade(B4, "E", OY0, OY1, OX1, zh, HO_, st4, (), [(q*4.24+.2, .8, 2, 15.0) for q in range(7)], 1, 5, .6, 122, over=ovE)
    C_facade(B4, "N", OX0, OX1, OY1, zh, HO_, dict(st4, capd=0), (), (), 1, 5, .6, 123, skip=lambda u, z: z > 17.0+u*.09); C_facade(B4, "W", OY0, OY1, OX0, zh, 17.0, dict(st4, capz=16.4), (), (), 1, 5, .6, 124)
    for i in range(cI(OX0+.6), cI(OX1-.4)):                                  # 屋面自东向西略降
        k = cK(zh+16.4+(i-cI(OX0))*.2*.09)
        for j in range(cJ(OY0+.4), cJ(OY1-.4)): B4[(i, j, k)] = cH("#7f8a94", 0, .92 if j % 12 == 0 else 1.0); B4[(i, j, k-1)] = cH("#7f8a94")
    zo = zh+17.4; C_pv(B4, -308.4, -302.4, -51.0, -28.0, zo, 2.6, 2.1)
    for i in range(cI(-311.6), cI(-304.4)):                                  # 南面中部弧形雨篷
        t = (i-cI(-311.6))/36*2-1; k = cK(zh+4.2+.9*(1-t*t))
        for j in range(cJ(-54.6), cJ(OY0)): B4[(i, j, k)] = cH("#8c5a4a"); B4[(i, j, k-1)] = cH("#6f463a")
    for x_ in (-311.4, -304.8): cbox(B4, x_, x_+.2, -54.4, -54.2, zh-.2, zh+4.2, "#a55a4c")
    IX0, IX1, IY0, IY1, HI = -345.2, -314.6, -50.6, -27.4, 12.4; WHT = {"wall": "#efede7", "cap": "#e3e1da", "base": "#c9c5bb", "bandh": 0, "frame": "#7a8082", "glass": "#40525a"}
    C_facade(B4, "S", IX0, IX1, IY0, zh, HI, dict(WHT, capz=11.8, capd=0), [(q*5.1+1.2, q*5.1+3.8, 6.4, 8.0, 3, None) for q in range(6)], [(q*5.1, .4, 1, 11.8) for q in range(1, 6)], 1, 11, .6, 125); C_facade(B4, "N", IX0, IX1, IY1, zh, HI, dict(WHT, capz=11.8, capd=0), (), (), 1, 5, .6, 126)
    for i in range(cI(IX0), cI(IX1)):                                        # 深灰金属缓坡顶（屋脊东西向）
        for j in range(cJ(IY0-.6), cJ(IY1+.6)):
            t = min(j-cJ(IY0-.6), cJ(IY1+.6)-1-j); k = cK(zh+12.0)+t//7; c = cH("#66737d", 0, .88 if (i % 5 == 0) else 1.0)
            if abs(i-cI(-333.4)) < 1: c = cH("#4d565d")
            B4[(i, j, k)] = c; B4[(i, j, k-1)] = c
            if i < cI(IX0)+3:
                for kk in range(cK(zh+HI)-6, k): B4[(i, j, kk)] = cH("#e3cfb4")
    C_facade(B4, "W", IY0, IY1, IX0, zh, HI, dict(WHT, wall="#e3cfb4", capz=11.8, capd=0), (), (), 1, 5, .6, 127)
    # 西侧加建（三层白墙、红招牌）[V07_t179–181；东侧航拍全景]
    WS = {"wall": "#e9e7e1", "pil": "#efede7", "band": "#d2cfc7", "cap": "#dedbd3", "glass": "#4b5f69", "frame": "#8d9496", "base": "#8f8c86", "capz": 11.2, "bandh": 1, "curt": .15, "sash": 1, "sill": "#efede7", "jgap": 0}
    C_facade(B4, "W", -62.2, -24.4, -359.2, zh-.6, 12.4, dict(WS, capz=11.8), [(q*4.2+.4, q*4.2+3.8, .2, 2.8, 3, None, (0,)) for q in range(9)]+[(q*4.2+.9, q*4.2+3.3, 1.0, 2.8, 2, .6, (1, 2)) for q in range(9)], [(q*4.2, .4, 1) for q in range(10)], 3, 3.7, .4, 128)
    C_facade(B4, "S", -359.2, -345.0, -62.2, zh, 8.4, dict(WS, capz=7.8), [(1.0, 4.2, .9, 2.8, 3, .6), (5.4, 8.6, .9, 2.8, 3, .6), (9.8, 13.0, .9, 2.8, 3, .6)], (), 2, 3.7, .4, 129); C_facade(B4, "E", -62.2, -50.6, -345.0, zh, 8.4, dict(WS, capz=7.8), [(1.0, 4.0, .9, 2.8, 3, .6), (5.4, 8.6, .9, 2.8, 3, .6)], (), 2, 3.7, .4, 130)
    C_facade(B4, "S", -359.2, -345.0, -50.6, zh, 11.8, dict(WS, capz=11.2), [(1.0, 4.2, .9, 2.8, 3, .6, (2,)), (5.4, 8.6, .9, 2.8, 3, .6, (2,)), (9.8, 13.0, .9, 2.8, 3, .6, (2,))], (), 3, 3.7, .4, 131); C_facade(B4, "N", -359.2, -345.0, -24.4, zh, 11.8, dict(WS, capz=11.2), [(1.0, 4.2, .9, 2.8, 3, .6), (5.4, 8.6, .9, 2.8, 3, .6)], (), 3, 3.7, .4, 132)
    zq = C_roof(R4, [C_rect(-358.8, -344.8, -50.2, -24.8)], zh+11.2, C_conc("#b9bcbb", 36, 0)); zq2 = C_roof(R4, [C_rect(-358.8, -345.4, -61.8, -50.2)], zh+8.0, C_conc("#c3b9a6", 37, 0))
    cbox(B4, -356, -350, -40, -33, zq, zq+2.6, "#eceae5"); cbox(B4, -356.2, -349.8, -40.2, -32.8, zq+2.6, zq+2.8, "#9fb7c2"); cbox(B4, -353, -348, -30, -26, zq, zq+1.6, "#cfd3d3"); cbox(B4, -349.6, -347.6, -46, -44, zq, zq+1.8, "#8fc1d4")
    cbox(B4, -357, -350, -59.6, -53, zq2, zq2+2.4, "#a9764c"); cbox(B4, -357.4, -349.6, -60, -52.6, zq2+2.4, zq2+2.6, "#e6e3dc")
    for q, (y0_, y1_, c_) in enumerate(((-60.4, -53, "#3b5f86"), (-52.4, -44.6, "#c5281f"), (-44, -36.6, "#c5281f"), (-36, -30.8, "#2d7a55"), (-30.2, -25, "#d9a127"))): cbox(B4, -359.8, -359.2, y0_, y1_, zh+2.4, zh+3.6, c_); cbox(B4, -360.0, -359.8, y0_+1.0, y1_-1.0, zh+2.8, zh+3.2, "#f4f1ea")
    cbox(B4, -359.8, -359.2, -45, -39.4, zh+7.2, zh+10.4, "#cf2b22"); cbox(B4, -360.0, -359.8, -43.4, -41, zh+7.8, zh+9.8, "#f6efe6")
    cbox(B4, -343.6, -316, -54.4, -50.8, zh+3.4, zh+3.8, "#2f6b4c"); [cbox(B4, x_, x_+.4, -54.4, -54.0, zh-.2, zh+3.4, "#e6e3da") for x_ in range(-343, -316, 5)]
    def low(x0_, x1_, y0_, y1_, H_, st_, nf, fh, n1, sd_):
        for q, s_ in enumerate("NSEW"):
            a0, a1 = (x0_, x1_) if s_ in "NS" else (y0_, y1_); C_facade(B4, s_, a0, a1, {"N": y1_, "S": y0_, "E": x1_, "W": x0_}[s_], zh, H_, dict(st_, capz=H_-.6), [(m_+.8, m_+2.6, .9, 2.5, 2, None) for m_ in np.arange(.4, a1-a0-3.0, n1)], (), nf, fh, .4, sd_+q)
    low(-298.0, -291.2, -56.8, -27.6, 5.0, WS, 1, 3.4, 5.6, 140); low(-344.6, -315.2, -26.8, -18.0, 7.6, dict(WS, wall="#d9d5cb"), 2, 3.4, 4.2, 145); low(-361.2, -345.4, -23.8, -18.0, 7.6, dict(WS, wall="#d9d5cb"), 2, 3.4, 4.2, 150); low(-314.8, -305.0, -26.4, -14.8, 13.0, dict(WS, wall="#efcdb8", band="#e2bca6", cap="#f3dccd"), 3, 3.8, 4.4, 155); low(-304.6, -290.4, -26.6, -18.0, 11.0, WS, 3, 3.4, 4.4, 160)
    C_roof(R4, [C_rect(-297.6, -291.6, -56.4, -28)], zh+4.6, C_conc("#8f8d88", 38, 0)); C_roof(R4, [C_rect(-344.2, -315.6, -26.4, -18.4), C_rect(-360.8, -345.8, -23.4, -18.4)], zh+7.2, C_conc("#a4a39e", 39, 0)); C_roof(R4, [C_rect(-314.4, -305.4, -26, -15.2)], zh+12.6, C_conc("#e4e6e4", 40, 0)); C_roof(R4, [C_rect(-304.2, -290.8, -26.2, -18.4)], zh+10.6, lambda x, y: cH("#dcdfdc", 0, .84 if int(y*1) % 2 else 1.0))
    # ============ 圆形小筑 N19 [Google z20]；墙面被树遮，只做木柱与玻璃围合 ============
    nx, ny, zn = -359.8, -88.3, 14.8
    for i in range(-42, 42):
        for j in range(-42, 42):
            x_, y_ = (i+.5)*.2, (j+.5)*.2; r_ = math.hypot(x_, y_)
            if r_ < 8.0:
                k = cK(zn+3.0+2.0*(1-r_/8.0)); a_ = math.atan2(y_, x_); c = cH(("#9a8468", "#8a7458", "#ab9575")[(int(r_*1.6)+int(a_*7+r_)) % 3]); B4[(cI(nx)+i, cJ(ny)+j, k)] = c; B4[(cI(nx)+i, cJ(ny)+j, k-1)] = c
            if 6.6 < r_ < 6.85:
                post = abs(((math.degrees(math.atan2(y_, x_)) % 20)-10)) < 2
                for k in range(cK(zn-.4), cK(zn+3.2)): B4[(cI(nx)+i, cJ(ny)+j, k)] = cH("#6f5236") if post or k > cK(zn+2.6) else (cH("#8a6a48") if k < cK(zn+.8) else cH("#4b5f62", 1))
    # ============ 沿街楼 N20 a/b/c、N21 转角楼与平房排、沿街小店 ============
    zs2 = 14.8; ST2 = dict(WS, wall="#dedad0", glass="#465a64", frame="#9aa1a2", base="#9b978e")
    def shop(x0_, x1_, y0_, y1_, zb_, H_, nf, fh, st_, sd_, wsign=True):
        for q, s_ in enumerate("NSEW"):
            L = (x1_-x0_) if s_ in "NS" else (y1_-y0_); n = max(1, int(L//3.7)); p_ = L/n; a0, a1 = (x0_, x1_) if s_ in "NS" else (y0_, y1_); ws1 = s_ == "W" and wsign
            w_ = [(m*p_+.7, (m+1)*p_-.7, .9, 2.7, 2, .6, tuple(range(1 if ws1 else 0, nf))) for m in range(n)]+([(m*p_+.3, (m+1)*p_-.3, .1, 2.7, 3, None, (0,)) for m in range(n)] if ws1 else [])
            C_facade(B4, s_, a0, a1, {"N": y1_, "S": y0_, "E": x1_, "W": x0_}[s_], zb_, H_, dict(st_, capz=H_-.7), w_, (), nf, fh, .4, sd_+q)
            if ws1:
                for m in range(n): cbox(B4, x0_-.6, x0_, y0_+m*p_+.1, y0_+(m+1)*p_-.1, zb_+2.9, zb_+3.7, ("#c5281f", "#e9e6dd", "#2d6aa8", "#d9a127", "#2d7a55", "#c5281f")[int(cR(m, sd_)*6) % 6])
        return C_roof(R4, [C_rect(x0_+.4, x1_-.4, y0_+.4, y1_-.4)], zb_+H_-.5, C_conc(("#a7a294", "#94928c", "#b1a894")[sd_ % 3], sd_, 0))
    za = shop(-381.8, -367.2, -134.0, -102.4, zs2, 11.6, 3, 3.6, ST2, 170); shop(-382.2, -368.6, -153.8, -134.0, zs2, 8.0, 2, 3.5, dict(ST2, wall="#cfc8ba"), 175); shop(-381.6, -361.6, -162.2, -157.6, 14.8, 4.0, 1, 3.0, ST2, 180)
    cbox(B4, -377, -372, -118, -112, za, za+2.4, "#dedad0"); cbox(B4, -371, -369.4, -128, -126, za, za+1.2, "#cfd3d3")
    zc2 = 14.4                                                               # N21 西端半圆转角 [Google z20]
    for i in range(cI(-378.8), cI(-360.8)):
        for j in range(cJ(-6.6), cJ(2.6)):
            x_, y_ = X0+(i+.5)*.2, Y0+(j+.5)*.2; r_ = math.hypot(x_+374.2, y_+2.0)
            if not (x_ > -374.2 or r_ < 4.6): continue
            if (x_ <= -374.2 and r_ > 4.2) or y_ > 2.2 or y_ < -6.2 or x_ > -361.2:
                for k in range(cK(zc2-.6), cK(zc2+5.2)):
                    z_ = k*.2-zc2; g_ = .8 < z_ < 2.8 and (int((x_+y_*1.3)*5) % 12) > 2; B4[(i, j, k)] = cH("#46606a", 1) if g_ else cH("#c94a2e" if 3.0 < z_ < 3.9 else "#e6e2d8")
            else: B4[(i, j, cK(zc2+4.4))] = cH("#8f8d88")
    shop(-355.4, -317.6, -7.6, .4, zc2, 4.0, 1, 3.0, dict(ST2, wall="#d3cdc0"), 185, False); shop(-373.0, -366.2, 4.6, 29.4, 14.2, 4.2, 1, 3.2, dict(ST2, wall="#d9d3c6"), 190)
    for q in range(7): cbox(B4, -372.4+cR(q, 1)*4, -371+cR(q, 1)*4, 6+q*3.3, 7.6+q*3.3, 17.8, 18.4+cR(q, 2)*.6, ("#5b8f4a", "#c9ccc8", "#8fb3c9")[q % 3])
    # ============ 西北门 X02：两段朱红墙、压顶、金字、多头球灯柱、石球、岗亭道闸 ============
    zt4 = C_gz(-376, 92); RW, RW2 = "#c4574c", "#b24b41"; wx = -374.6
    for y0_, y1_, h_ in ((101.0, 108.6, 3.4), (69.6, 85.0, 4.4)):
        cbox(B4, wx, wx+.8, y0_, y1_, zt4-.8, zt4+h_, RW); cbox(B4, wx-.2, wx+1.0, y0_-.2, y1_+.2, zt4+h_, zt4+h_+.4, "#d9cfc0")
        for q in range(int((y1_-y0_)/1.2)): cbox(B4, wx, wx+.2, y0_+q*1.2, y0_+q*1.2+.2, zt4-.4, zt4+h_, RW2)
    cbox(B4, wx+.2, wx+.8, 62.0, 69.6, zt4-.8, zt4+1.8, RW2); cbox(B4, wx, wx+1.0, 62.0, 69.6, zt4+1.8, zt4+2.0, "#d9cfc0")                                                 # 南端降低的一段 [西侧_红墙与球灯柱近景 右]
    C_text("C_西北门_字", "西北门", wx-.02, 107.0, zt4+2.6, 1.0, "W", .7, "#4a3524"); C_text("C_西北门_校名", "安徽工业大学", wx-.02, 83.6, zt4+3.2, 1.3, "W", .75, "#c48f30")
    def globes(x, y):                                                        # 米白灯柱：两层球灯 + 顶球
        kbox(G4, x, y, zt4-.2, .5, .5, .8, 0, "#e9e2cf"); kbox(G4, x, y, zt4+.6, .2, .2, 5.4, 0, "#ece6d6")
        for r_, n_, z_ in ((1.0, 6, 4.6), (.6, 4, 5.4), (0, 1, 6.2)):
            for q in range(n_): a = q*6.283/n_; kbox(G4, x+math.cos(a)*r_, y+math.sin(a)*r_, zt4+z_, .4, .4, .4, 0, "#f5e9c4"); (kbox(G4, x+math.cos(a)*r_*.5, y+math.sin(a)*r_*.5, zt4+z_-.2, .2, .2, .2, 0, "#c9a94e") if r_ else None)
    globes(-377.0, 71.6); globes(-376.4, 110.2)
    for q in range(6): x_, y_ = -383.4+q*1.6, 100.2; kbox(G4, x_, y_, C_gz(x_, y_), .6, .6, .6, 0, "#c9c6bf"); kbox(G4, x_, y_, C_gz(x_, y_)+.1, .8, .4, .4, 0, "#c9c6bf"); kbox(G4, x_, y_, C_gz(x_, y_)+.1, .4, .8, .4, 0, "#c9c6bf")       # 石球一排 [z20 (-381..-374,100)]
    cbox(B4, -376.8, -374.2, 91.0, 92.8, zt4, zt4+2.6, "#dfe3e4"); cbox(B4, -376.9, -374.1, 90.8, 93.0, zt4+1.0, zt4+2.0, cH("#2f4b57", 1)); cbox(B4, -377.2, -373.8, 90.6, 93.2, zt4+2.6, zt4+2.8, "#5a6a72")
    for y0_, y1_, yb_ in ((87.4, 90.8, 90.6), (93.2, 96.8, 93.2)):
        cbox(B4, -372.6, -372.2, yb_, yb_+.4, zt4, zt4+1.2, "#e08a1e")
        for q in range(int((y1_-y0_)/.4)): cbox(B4, -372.5, -372.3, y0_+q*.4, y0_+q*.4+.4, zt4+1.0, zt4+1.2, "#d8231e" if q % 2 else "#f4f4f0")
    cbox(B4, -372.6, -368.4, 102.4, 108.4, zt4, zt4+3.0, "#e6e2d8"); cbox(B4, -373.0, -368.0, 102.0, 108.8, zt4+3.0, zt4+3.4, "#b9a24a"); cbox(B4, -371.8, -369.4, 102.3, 102.5, zt4+.9, zt4+2.3, cH("#3f5b66", 1))      # 门卫房 [Google z20]
    C_zebra(-397, -391, 88.4, 97.6, "y", .45, .55)
    hedge(G4, -375.8, 70, -375.8, 84.6, .9, .7); C_rectline(-383, -366, 93.6, 95.7, .14); C_line(-352, 88.6, -384, 88.6, .12); C_line(-352, 91.6, -368, 91.6, .16, "#e3ab2c")
    # ============ 西侧停车 ============
    for q in range(13): C_line(-384, 5+q*2.9, -380.2, 5+q*2.9, .12); (car(G4, -382, 6.5+q*2.9, 0) if cR(q, 51) < .7 and q < 12 else None)
    for a in range(4): C_line(-384, 43+a*1.8, -380.2, 44.8+a*1.8, .12, "#e3ab2c"); C_line(-380.2, 43+a*1.8, -384, 44.8+a*1.8, .12, "#e3ab2c")
    for q in range(16):
        y_ = -60+q*3.0
        if y_ < -14: C_line(-383, y_, -378, y_, .12); C_line(-368.6, y_, -364, y_, .12)
        if y_ < -17 and cR(q, 52) < .75: car(G4, -380.4, y_+1.5, 0)
        if y_ < -17 and cR(q, 53) < .6: car(G4, -366.2, y_+1.5, 180)
    car(G4, -352, -12.8, 0); car(G4, -334, -12.8, 180)
    for x_, y_ in ((-358, -154), (-357, -160)): car(G4, x_, y_, 0, "#f2f3f3")
    lamp(G4, -371.6, -30, 180, 6, False)
    SOL4 = [(WX0+.6, WX1-.6, WY0+.6, WY1-.6, ze-3, zE["w"]-.6), (LXa+.6, LXb-.6, -149, LYb+.6, ze-3, zE["w"]-.6), (BX0+.6, BX1, BY0+.6, BY1-.6, ze-3, zE["b"]-.6), (VX0+.6, VX1-.6, VY0+.6, VY1-.6, ze-3, zE["v"]-.6)]
    C_mesh(A4, .2, "C_能源楼", SOL4)
    SOLH = [(OX0+.6, OX1-.6, OY0+.6, OY1-.6, zh-3, zh+16), (IX0+.6, IX1-.6, IY0+.6, IY1-.6, zh-3, zh+11.6), (-358.6, -345.6, -50, -25, zh-3, zq-.6), (-358.6, -345.6, -61.6, -51, zh-3, zq2-.6), (-381.2, -367.8, -133.4, -103, zs2-3, za-.6)]
    C_mesh(B4, .2, "C_会堂与西沿街", SOLH); C_mesh(R4, .5, "C_西片屋面"); C_mesh(G4, .2, "C_池塘小品"); C_mesh(TW, .5, "C_垂柳"); fine_mesh(T4, .5, "C_西片树"); C_flush("C_西片标线")
    print("[C区] 会堂格数", len(B4), "池塘小品", len(G4))
