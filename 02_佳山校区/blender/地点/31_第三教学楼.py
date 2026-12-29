# -*- coding: utf-8 -*-
"""C 区（二）：第三教学楼 = 教三北 M07（5 层）+ 教三南 M08（4 层）+ 东翼（2 层）+ 西面架空连廊与弧墙，围成"口"字内院；中轴东路。依赖 30_第一教学楼.py 里的 C_ 工具。
依据（参考/网上素材/教学区/教三、教一、航拍）：
  西面正门：西面_正门与题字、西面_教三北西端墙与连廊（架空连廊：白栏板 + 5 道白百叶 + 顶带小方孔；4 根红褐方柱；右侧弧墙竖排"第三教学楼"；左侧台阶坡道、不锈钢扶手；水泥地、白线车位、红砖块）。
  弧墙与教三南西端：教一/北侧航拍_全长_雪 左下角（弧墙两排窄竖窗各 7 扇、白檐平顶；山墙正中三角形玻璃凸窗、两侧成对小窗；连廊屋面顶到三层的一个凹口；北面大窗 + 空调）。
  内院：内院_南望、外廊与窗墙、教三南北立面、低连廊与石、通道（教三南北面：左段 4 层开敞外廊黑栏杆、两列窄竖窗、六列带亮子宽窗；连廊东面二层大玻璃窗下段绿板、红褐柱穿出、白落水管、底层台阶架空；东翼二层窗带通长遮阳板；草坪、大桂花丛、竹丛、湖石、石凳、砖道）。
  教三北北面：北立面与屋面_航拍_ZS_t68（主段 12 列双联窗、西端一列宽窗、东端窄窗列 + 圆角、屋顶一圈设备）、教三北_北侧路（底层高柱、深凹玻璃，草坪、步石、斜列停车）。
  教三南南面、教三北南面东段：V02_t63.5。东翼东面、两楼东端墙：无素材，按同栋窗型延续。屋面光伏：Google z20。"""
if PHASE == "ground":
    C_FL += [(C_rect(-118, -53, -27, 66), C_Z["教三"], 8)]
if PHASE == "ground05":
    C_paint(C_rect(-118, -53, -27, 66), "#5a9f3c", 0, None, .10)
    # 内院：草坪（Google z20 的浅黄是冬季枯草，夏季按绿草）、沿楼灰砖道红边 [内院_通道、内院_南望]
    C_paint(C_rect(-103.8, -73.4, -2.4, 41.8), LAWN, 0, None, .12)
    C_paint(C_rect(-103.8, -99.4, 5.8, 41.8), "#a59f98", 0, None, .08); C_paint(C_rect(-99.4, -74, 38.2, 41.0), "#b3a99c", 0, None, .07); C_paint(C_rect(-99.4, -74, 5.8, 7.4), "#b3a99c", 0, None, .07); C_paint(C_rect(-83.6, -74, -2.4, 7.4), "#b3a99c", 0, None, .07)
    C_paint(C_rect(-99.4, -74, 38.0, 38.4), "#b0705c", 0, None, .05); C_paint(C_rect(-99.6, -99.2, 8, 38), "#b0705c", 0, None, .05)
    C_paint(C_rect(-118, -56, 79.6, 82.2), "#a39d95", .1, None, .07); C_paint(C_rect(-92.8, -91.2, 65.4, 79.6), "#8fae62", 0, None, .12)       # 路边砖铺人行道、步石小径 [教三北_北侧路]
    C_paint(C_rect(-117.5, -53.5, 63.4, 65.4), "#a9a599", .1); C_paint(C_rect(-113, -53.5, -26.6, -24.4), "#a9a599", .1); C_paint(C_rect(-56.8, -54.8, -26.6, 54), "#a9a599", .1)
    # 正门前：水泥地 + 红砖拼块 + 车位 [西面_正门与题字]
    C_paint(C_rect(-127.4, -112, -27, 66), "#bdb6aa", 0, None, .04); C_paint(C_rect(-120.6, -115.4, 42, 62), LAWN, .15, None, .1); C_paint(C_rect(-120.6, -117.4, -22, 16), LAWN, .15, None, .1); C_paint([(-117.4, 1), (-117.4, 16), (-115.6, 20), (-113.4, 21.4), (-111, 21.4), (-111, 1)], LAWN, .15, None, .1)
    for q in range(5): C_paint(C_rect(-127.0, -122.2, 23+q*2.9, 24.9+q*2.9), "#a8695a", 0, None, .06)
    for x0_, y0_ in ((-119.6, 38.4), (-119.6, 30.2)): C_paint(C_rect(x0_, x0_+3.4, y0_, y0_+1.6), "#a8695a", 0, None, .06)
if PHASE == "fine":
    zt = C_Z["教三"]; A3 = {}; R3 = {}; G3 = {}; T3 = {}
    TILE, TLOW = "#e6dccb", "#b9ae9f"
    S3 = {"wall": TILE, "pil": "#ece4d5", "band": "#c3b9aa", "cap": "#ece4d5", "frame": "#c3cac9", "glass": "#3f5b66", "sill": "#f0e9dc", "base": "#a69c8e", "low": TLOW, "lowz": 4.4, "bandh": 1, "bandd": 0, "curt": .24, "sash": 1, "capd": 1, "jgap": 0}
    PW, F3 = 3.2, 3.9; RB = "#b0603f"
    def bays3(u0, n, wd=2.4, fl=None): return [(u0+q*PW+.4, u0+q*PW+.4+wd, .9, 3.0, 2, .7)+((fl,) if fl else ()) for q in range(n)]
    def pils3(u0, n): return [(u0+q*PW, .4, 1) for q in range(n+1)]
    def ledge3(D, side, a0, a1, p, zb_, floors, fh=F3, out=2, sill=.9, col="#efe8db"):       # 亮子下通长遮阳板 [内院_低连廊与石]
        for f_ in floors:
            z_ = zb_+.6+f_*fh+2.2
            if side in "NS": cbox(D, a0, a1, p-(out*.2 if side == "S" else 0), p+(out*.2 if side == "N" else 0), z_, z_+.2, col)
            else: cbox(D, p-(out*.2 if side == "W" else 0), p+(out*.2 if side == "E" else 0), a0, a1, z_, z_+.2, col)
    # ============ M07 北楼 ============
    NX0, NX1, NY0, NY1, H7 = -114.6, -56.8, 41.8, 63.4, 21.4; s7 = dict(S3, capz=20.2)
    LOG7 = (3.4, 8.6)
    w7 = bays3(9.0, 12)+[(48.0, 49.4, 1.2, 2.8, 1, None)]; p7 = [(3.2, .4, 1), (8.8, .4, 1)]+[(9.0+q*PW, .4, 1) for q in range(1, 13)]
    skL = lambda lo, H_, nf: (lambda u, z: lo[0] < u < lo[1] and .6 < z < .6+nf*F3 and True)
    C_facade(A3, "S", NX0, NX1, NY0, zt, H7, s7, w7, p7, 5, F3, .6, 31, skip=skL(LOG7, H7, 5)); C_loggia(A3, "S", NX0, LOG7, NY0, zt, 5, F3, 1.8, None, TILE); ledge3(A3, "S", NX0+9.2, NX0+47.2, NY0, zt, range(5), out=3)
    # 北面：12 列双联窗；底层高柱、深凹大玻璃 [教三北_北侧路]
    C_facade(A3, "N", -110.8, -69.4, NY1, zt, H7, s7, [(1.4+q*PW+.4, 1.4+q*PW+2.8, .9, 3.0, 2, .7, (1, 2, 3, 4)) for q in range(12)]+[(1.4+q*PW+.4, 1.4+q*PW+2.8, .1, 3.5, 2, .9, (0,)) for q in range(12)], [(1.4+q*PW, .6, 3, 4.6) for q in range(13)], 5, F3, .6, 32); ledge3(A3, "N", -109.2, -71.0, NY1, zt, range(1, 5))
    C_facade(A3, "N", -69.4, -63.4, 61.8, zt, H7, s7, [(1.4, 2.6, .4, 3.4, 1, .9), (4.0, 5.2, .4, 3.4, 1, .9)], (), 5, F3, .6, 33); C_facade(A3, "E", 61.2, NY1, -69.4, zt, H7, s7, (), (), 5, F3, .6, 34)
    C_facade(A3, "N", NX0, -110.8, 61.4, zt, H7, s7, [(.6, 3.4, .5, 3.4, 3, .9)], (), 5, F3, .6, 35); C_facade(A3, "W", 60.8, NY1, -110.8, zt, H7, s7, (), (), 5, F3, .6, 36)
    def westwall(D, y0_, y1_, p, H_, nf, ys, ylist, sd_, corner=False):       # 山墙：每层成对小窗 + 三角玻璃凸窗 + 转角竖条玻璃
        ws_ = []
        for yy in ylist: ws_ += [(yy-y0_-1.0, yy-y0_-.2, 1.4, 2.4, 1, None), (yy-y0_+.2, yy-y0_+1.0, 1.4, 2.4, 1, None)]
        ov = (lambda u, z: ((0, cH("#d9d6cc")) if (int(z*5) % 7 == 0) else (-1, cH("#35505a", 1))) if (.2 < u < 1.2 and .8 < z < H_-1.4) else None) if corner else None
        C_facade(D, "W", y0_, y1_, p, zt, H_, dict(S3, capz=H_-1.0, capd=0), ws_, (), nf, F3, .6, sd_, skip=lambda u, z: ys-y0_-1.0 < u < ys-y0_+1.0 and .8 < z < H_-1.6, over=ov); C_vbay(D, ys, p, zt+.8, zt+H_-1.4, 1.2)
    westwall(A3, NY0, 61.4, NX0, H7, 5, 54.6, (48.0, 58.8), 37, True)
    C_facade(A3, "E", NY0, 53.8, NX1, zt, H7, s7, (), (), 5, F3, .6, 38)
    for y_ in (42.6, 52.8): cbox(A3, NX1, NX1+.2, y_, y_+.2, zt, zt+20.4, "#f2eee4")                 # 东山墙雨水管（两角，常规）
    # ============ M08 南楼 ============
    SX0, SX1, SY0, H8 = -111.0, -57.2, -24.4, 17.2; s8 = dict(S3, capz=16.2)
    LOG8 = (14.2, 20.2); w8 = [(.6, 2.6, .9, 3.0, 2, .7)]+bays3(4.2, 3)+bays3(20.6, 10); p8 = [(3.0, .4, 1)]+[(4.2+q*PW, .4, 1) for q in range(3)]+[(13.8, .6, 1), (20.4, .6, 1)]+[(20.6+q*PW, .4, 1) for q in range(1, 11)]
    C_facade(A3, "S", SX0, SX1, SY0, zt, H8, s8, w8, p8, 4, F3, .6, 41, skip=skL(LOG8, H8, 4)); C_loggia(A3, "S", SX0, LOG8, SY0, zt, 4, F3, 1.8, None, TILE); ledge3(A3, "S", SX0+20.8, SX1-.6, SY0, zt, range(4), out=3)
    westwall(A3, -18.0, 1.4, -115.2, H8, 4, -7.6, (-1.8, -13.4), 42)
    C_facade(A3, "S", -115.2, SX0, -18.0, zt, H8, s8, [(1.2, 3.2, 1.2, 2.8, 2, None)], (), 4, F3, .6, 43); C_facade(A3, "W", SY0, -17.4, SX0, zt, H8, s8, [(2.4, 4.6, .9, 3.0, 2, .7)], (), 4, F3, .6, 44)
    C_facade(A3, "N", -115.2, SX0, 1.4, zt, H8, s8, (), (), 4, F3, .6, 45); C_facade(A3, "W", .8, 5.8, SX0, zt, H8, s8, [(1.0, 4.4, .3, 3.6, 3, 1.0)], (), 4, F3, .6, 46)       # 折角处通高大窗 [雪航拍]
    # 北面西段：六列宽窗 + 两列窄竖窗；三层西头被连廊屋面顶成一个凹口
    NOT = lambda u, z: 0.6 < u < 6.4 and 8.4 < z < 12.0
    C_facade(A3, "N", SX0, -83.6, 5.8, zt, H8, s8, [(q*3.3+.9, q*3.3+3.3, .9, 3.0, 2, .7, (0, 1, 3) if q < 2 else (0, 1, 2, 3)) for q in range(6)]+[(21.8, 22.6, .8, 3.2, 1, 1.0), (24.0, 24.8, .8, 3.2, 1, 1.0)], [(q*3.3+.4, .4, 1) for q in range(1, 7)], 4, F3, .6, 47, skip=NOT); ledge3(A3, "N", SX0+7.2, SX0+20.2, 5.8, zt, range(4)); ledge3(A3, "N", SX0+.8, SX0+7.2, 5.8, zt, (3,))
    cbox(A3, SX0+.4, SX0+6.6, 3.0, 3.2, zt+8.4, zt+12.0, "#cfc4b2"); cbox(A3, SX0+.4, SX0+6.6, 3.2, 5.2, zt+11.8, zt+12.0, "#d8cfbf"); cbox(A3, SX0+.4, SX0+6.6, 3.2, 5.8, zt+8.2, zt+8.4, "#8a7a66"); [cbox(A3, x_, x_+.2, 3.2, 5.4, zt+8.4, zt+12.0, "#d8cfbf") for x_ in (SX0+.4, SX0+6.4)]; cbox(A3, SX0+2.6, SX0+3.8, 3.0, 3.4, zt+8.4, zt+10.6, "#5a4438")
    C_facade(A3, "E", -2.4, 5.8, -83.6, zt, H8, s8, (), (), 4, F3, .6, 48)
    # 北面东段：4 层开敞外廊，黑栏杆 [内院_外廊与窗墙]
    LOE = (.4, 26.0); C_facade(A3, "N", -83.6, SX1, -2.4, zt, H8, s8, (), (), 4, F3, .6, 49, skip=skL(LOE, H8, 4)); C_loggia(A3, "N", -83.6, LOE, -2.4, zt, 4, F3, 2.0, 5.2, TILE)
    C_facade(A3, "E", SY0, -2.4, SX1, zt, H8, s8, [(4.6, 5.4, 1.4, 2.4, 1, None), (5.8, 6.6, 1.4, 2.4, 1, None), (16.0, 16.8, 1.4, 2.4, 1, None), (17.2, 18.0, 1.4, 2.4, 1, None), (10.0, 12.0, .5, 3.5, 2, 1.0)], (), 4, F3, .6, 50)
    # ============ 东翼 2 层：白砖、二层窗带通长遮阳板 [内院_低连廊与石] ============
    EX0, EX1, EY0, EY1, H9 = -73.4, -57.2, -2.4, 41.8, 9.4; s9 = dict(S3, capz=8.2, wall="#ebe4d6")
    TH = lambda u, z: 39.6 < u < 43.8 and .2 < z < 7.6                       # 东北角通道口 [内院_通道]
    C_facade(A3, "W", EY0, EY1, EX0, zt, H9, s9, [(q*3.2+1.2, q*3.2+3.6, .9, 3.0, 2, .7) for q in range(12)], [], 2, F3, .6, 51, skip=TH); ledge3(A3, "W", EY0+1, EY0+39, EX0, zt, (0, 1), out=3)
    C_facade(A3, "E", EY0, EY1, EX1, zt, H9, s9, [(q*3.2+1.2, q*3.2+3.6, .9, 3.0, 2, .7) for q in range(12)], [], 2, F3, .6, 52, skip=TH); ledge3(A3, "E", EY0+1, EY0+39, EX1, zt, (0, 1))
    cbox(A3, EX0, EX1, 37.2, 41.6, zt-.2, zt+.2, "#a39c92"); cbox(A3, EX0, EX1, 37.2, 41.6, zt+3.6, zt+4.0, "#dcd6ca"); cbox(A3, EX0, EX1, 37.0, 37.2, zt, zt+7.8, "#e2dacb"); cbox(A3, EX0, EX1, 37.2, 41.6, zt+7.6, zt+7.8, "#b7a892")
    for x_ in (EX0, EX1-.2):
        cbox(A3, x_, x_+.2, 37.2, 41.6, zt+3.4, zt+4.8, "#f3eee3"); cbox(A3, x_, x_+.2, 37.2, 41.6, zt+5.4, zt+5.6, "#8f9698")
        for q in range(11): cbox(A3, x_, x_+.2, 37.4+q*.4, 37.6+q*.4, zt+4.8, zt+5.4, "#8f9698")
    # ============ 西面架空连廊 + 弧墙 ============
    WX0, WX1, WY0, WY1, HL = -111.0, -103.8, 5.8, 41.8, 8.8; WH = "#fbf7ee"; YA = 20.4        # YA：弧墙北端
    cbox(A3, WX0-.6, WX1, YA, WY1, zt-.6, zt+.6, "#cfc8bc")
    for q in range(2): cbox(A3, WX0-1.0-q*.4, WX0-.6-q*.4, YA, WY1, zt-.6, zt+.4-q*.2, "#d8d2c6" if q % 2 else "#c9c2b5"); cbox(A3, WX1+q*.4, WX1+.4+q*.4, YA, WY1, zt-.6, zt+.4-q*.2, "#a9897c" if q % 2 else "#b7998b")
    cbox(A3, WX0, WX1, YA, WY1, zt+3.6, zt+4.0, "#ece7dc")
    cbox(A3, WX0, WX0+.4, YA, WY1, zt+3.4, zt+5.0, WH)                       # 白栏板
    for q in range(5): cbox(A3, WX0, WX0+.4, YA, WY1, zt+5.3+q*.4, zt+5.5+q*.4, WH)        # 5 道百叶
    C_facade(A3, "W", YA, WY1, WX0, zt, HL, dict(s9, capz=8.4, capd=0, low=TILE), (), (), 1, 3, .6, 53, skip=lambda u, z: z < 7.2, over=lambda u, z: (-2, cH("#57504a")) if (7.6 < z < 8.0 and any(abs(u-c_) < .22 for c_ in (1.8, 5.4, 9.0, 12.6, 16.2, 19.8))) else None)
    for y_ in (24.0, 28.4, 32.8, 37.2): cbox(A3, WX0-1.0, WX0-.2, y_, y_+.8, zt-.6, zt+7.6, RB); cbox(A3, WX0-1.0, WX0+.2, y_+.2, y_+.6, zt+7.2, zt+7.6, RB)
    # 东面：二层大窗下段绿板，红褐柱通高穿出，白落水管 [内院_南望]
    GRN = cH("#5fae8d", 1); evU = [1.2+q*4.4 for q in range(8)]
    def ovE(u, z):
        for q, u0_ in enumerate(evU):
            if u0_ < u < u0_+3.4 and 5.0 < z < 7.0:
                t = u-u0_; return (-1, cH("#d8dedb")) if (abs(t-.7) < .11 or abs(t-2.7) < .11 or abs(z-6.3) < .1) else ((-2, GRN) if (.7 < t < 2.7 and z < 6.3) else (-2, C_glass(S3, q, 1, z-5, 54)))
        return (-1, cH("#6a625a")) if (7.7 < z < 8.1 and u % 4.4 < .4) else None
    C_facade(A3, "E", WY0, WY1, WX1, zt, HL, dict(s9, capz=8.4, capd=0), (), (), 1, 3, .6, 54, skip=lambda u, z: u > YA-WY0 and z < 3.6, over=ovE)
    for q in range(8):
        y_ = WY0+.3+q*4.4; cbox(A3, WX1, WX1+.8, y_, y_+.6, zt-.4, zt+8.0, RB)
        if q % 2: cbox(A3, WX1, WX1+.2, y_+.9, y_+1.1, zt, zt+8.4, "#f4f2ec")
    for y_ in (YA+.6, 30.4, 40.8): cbox(A3, -107.6, -107.0, y_, y_+.6, zt+.6, zt+3.6, RB)                                   # 廊内柱
    cbox(A3, WX0, WX1, YA-.2, YA, zt, zt+HL-.8, "#ddd3c2")
    # 弧墙：两排窄竖窗，白檐平顶；北端一段平直，题字在此
    AR = [(-115.4, .6), (-116.3, 4.0), (-116.7, 7.5), (-116.5, 11.0), (-115.6, 14.2), (-114.6, 16.2)]; ar = []
    for q in range(len(AR)-1):
        p0, p1, p2, p3 = AR[max(0, q-1)], AR[q], AR[q+1], AR[min(len(AR)-1, q+2)]
        for t_ in range(40):
            t = t_/40; ar.append(tuple(.5*((2*p1[a])+(-p0[a]+p2[a])*t+(2*p0[a]-5*p1[a]+4*p2[a]-p3[a])*t*t+(-p0[a]+3*p1[a]-3*p2[a]+p3[a])*t**3) for a in (0, 1)))
    ar.append(AR[-1]); L_ = [0]
    for a, b in zip(ar[:-1], ar[1:]): L_.append(L_[-1]+math.hypot(b[0]-a[0], b[1]-a[1]))
    slit = lambda s_, z, off=1.2: any(abs(s_-(off+q*2.3)) < .3 for q in range(7)) and (2.0 < z < 3.8 or 5.4 < z < 7.0)
    for (x_, y_), s_ in zip(ar, L_):
        for q in range(4):
            i, j = cI(x_+q*.2), cJ(y_)
            for k in range(cK(zt-1.0), cK(zt+HL)):
                z_ = k*.2-zt+.1; key = (i, j, k)
                if z_ > HL-.4: A3[key] = cH("#f3eee3")
                elif slit(s_, z_): (A3.pop(key, None) if q < 2 else A3.__setitem__(key, cH("#2f454e", 1)))
                elif key not in A3: A3[key] = cH(TLOW if z_ < 3.4 else TILE, 0, .92 if (k % 3 == 0) else 1.0)
    rot(-113.6, 18.2, -26.57); Q4 = {}
    C_facade(Q4, "W", 15.8, 20.6, -113.6, zt, HL, dict(S3, capz=HL-.4, capd=0, lowz=3.4), (), (), 1, 8, .2, 55, over=lambda u, z: (-2, cH("#2f454e", 1)) if (.5 < u < 1.1 and (2.0 < z < 3.8 or 5.4 < z < 7.0)) else None); C_mesh(Q4, .2, "C_教三_弧墙北段")
    C_text("C_教三_题字", "第三教学楼", -113.62, 19.2, zt+7.4, .74, "W", .1, "#23332f", vertical=True); rot()
    cbox(A3, -112.8, -111.0, 20.0, 20.4, zt-1, zt+HL, TILE)
    # ============ 屋面 ============
    poly7 = [(NX0+.5, NY0+.5), (NX1-.5, NY0+.5), (NX1-.5, 53.4), (-63.9, 61.2), (-69.9, 61.2), (-69.9, NY1-.5), (-110.3, NY1-.5), (-110.3, 60.9), (NX0+.5, 60.9)]
    z7 = C_roof(R3, [poly7], zt+20.6, lambda x, y: C_conc("#d2c3a0", 7, 0)(x, y) if (x > -66 and y < 53) or x < -112 else C_conc("#8b8a86", 7, 0)(x, y))
    C_pv(A3, -110.0, -59.4, 42.4, 63.0, z7, 3.55, 2.4, gaps=[(-70.6, -50, 53, 70), (-68.4, -50, 49, 53), (-120, -105.4, 41, 44.6), (-120, -107, 60, 70)])
    cbox(A3, -67.4, -62.6, 48.4, 53.4, z7-.6, z7+2.6, TILE); cbox(A3, -67.6, -62.4, 48.2, 53.6, z7+2.6, z7+3.0, "#ece4d5"); cbox(A3, -65.6, -64.4, 48.2, 48.4, z7, z7+2.2, "#6f7d80")
    # 东北角屋顶一圈设备：两排空调机组 + 钢架 [ZS_t68；Google z20]
    for a in range(4):
        for b in range(2): x_, y_ = -69.0+b*2.6, 54.4+a*1.7; cbox(A3, x_, x_+1.8, y_, y_+1.2, z7+.6, z7+2.0, "#d9dedf"); cbox(A3, x_+.4, x_+1.4, y_+.2, y_+1.0, z7+2.0, z7+2.2, "#59636a"); cbox(A3, x_, x_+1.8, y_+.4, y_+.6, z7, z7+.6, "#7d8688")
    for x_ in (-69.6, -64.2):
        for y_ in (54.0, 57.4, 60.6): cbox(A3, x_, x_+.2, y_, y_+.2, z7, z7+3.0, "#aeb7ba")
        cbox(A3, x_, x_+.2, 54.0, 60.8, z7+2.8, z7+3.0, "#c3cacc")
    for y_ in (54.0, 60.6): cbox(A3, -69.6, -64.0, y_, y_+.2, z7+2.8, z7+3.0, "#c3cacc")
    for q in range(4): cbox(A3, -113.6+q*.0, -111.6, 52.4+q*1.4, 52.6+q*1.4, z7+1.0, z7+1.2, "#b9c1c4")              # 西端凸窗上方金属架 [西面_教三北西端墙]
    for x_, y_ in ((-113.6, 52.4), (-113.6, 56.6), (-111.8, 52.4), (-111.8, 56.6)): cbox(A3, x_, x_+.2, y_, y_+.2, z7, z7+1.0, "#b9c1c4")
    poly8 = [(-114.7, -17.5), (SX0+.5, -17.5), (SX0+.5, SY0+.5), (SX1-.5, SY0+.5), (SX1-.5, -2.9), (-84.1, -2.9), (-84.1, 5.3), (SX0+.5, 5.3), (SX0+.5, .9), (-114.7, .9)]
    z8 = C_roof(R3, [poly8], zt+16.6, C_conc("#85847f", 8, 0))
    C_pv(A3, -107.6, -59.0, -23.4, -18.0, z8, 2.75, 2.0); C_pv(A3, -112.6, -59.0, -17.0, -3.4, z8, 2.75, 2.0); C_pv(A3, -109.4, -85.2, -2.6, 4.8, z8, 2.75, 2.0)
    z9 = C_roof(R3, [C_rect(EX0+.5, EX1-.5, EY0-.5, EY1+.4)], zt+8.6, C_conc("#77767a", 9, 0))
    C_pv(A3, -70.6, -60.0, 10.0, 39.0, z9, 2.75, 2.0); cbox(A3, -73.2, -70.4, 32.2, 36.8, z9, z9+1.4, "#efe9da")
    C_roof(R3, [C_rect(WX0+.5, WX1-.4, WY0-.4, WY1+.4)], zt+HL-.5, C_conc("#cdb59a", 10, 0)); C_roof(R3, [[(x_+.7, y_) for x_, y_ in ar]+[(-112.2, 20.0), (WX0, 20.0), (WX0, .8)]], zt+HL-.5, C_conc("#d9d5cc", 11, 0))
    cbox(A3, WX0, WX0+.4, WY0, YA, zt+HL-.8, zt+HL, "#efe8db")               # 弧墙屋面与连廊屋面之间的矮墙 [雪航拍]
    # 空调外机 [雪航拍 教三南北面；V02_t63.5]
    for q in range(1, 6):
        for f_ in range(4):
            if cR(q, f_, 9) < .55 and not (q < 3 and f_ == 2): C_ac(A3, "N", 5.8, SX0+q*3.3+.4, zt+.6+f_*F3+.2, .2)
    for q in range(12):
        for f_ in range(5):
            if cR(q, f_, 5) < .5: C_ac(A3, "S", NY0, NX0+9.0+(q+1)*PW, zt+.6+f_*F3+.2, .2)
            if q and f_ and cR(q, f_, 8) < .4: C_ac(A3, "N", NY1, -110.8+1.4+q*PW, zt+.6+f_*F3+.2, .2)
    for q in range(1, 10):
        for f_ in range(4):
            if cR(q, f_, 6) < .55: C_ac(A3, "S", SY0, SX0+20.6+q*PW, zt+.6+f_*F3+.2, .2)
    # 门：两楼通内院（位置随连廊；常规做法）
    for x_, y_, sg in ((-96.4, NY0, -1), (-88.6, -2.4, 1)): cbox(A3, x_-1.2, x_+1.2, y_-.4, y_+.4, zt+.4, zt+3.0, cH("#33464d", 1)); cbox(A3, x_-1.8, x_+1.8, min(y_, y_+sg*1.6), max(y_, y_+sg*1.6), zt-.2, zt+.4, "#bdb8ab"); cbox(A3, x_-1.8, x_+1.8, min(y_, y_+sg*1.4), max(y_, y_+sg*1.4), zt+3.2, zt+3.4, "#efe8db")
    # 正门台阶北侧：坡道与不锈钢扶手 [西面_正门与题字 左]
    for q in range(28):
        z_ = zt+.6-q*.022; y_ = 40.6; cbox(A3, WX0-.8-q*.2, WX0-.6-q*.2, 40.0, 41.6, zt-.4, max(zt+.05, z_), "#c9c2b5") if q < 28 else None
        for y_ in (40.0, 41.4): cbox(A3, WX0-.8-q*.2, WX0-.6-q*.2, y_, y_+.2, z_+.8, z_+1.0, "#dfe3e5"); (cbox(A3, WX0-.8-q*.2, WX0-.6-q*.2, y_, y_+.2, zt, z_+.8, "#cfd4d6") if q % 6 == 0 else None)
    SOL3 = [(NX0+.6, NX1-.6, NY0+2.4, 53.0, zt-3, z7-.6), (NX0+.6, -70, 53, 60.8, zt-3, z7-.6), (-110.2, -70, 60, 62.8, zt-3, z7-.6), (SX0+.6, SX1-.6, SY0+2.4, -5.0, zt-3, z8-.6), (SX0+7, -84.2, -6, 5.2, zt-3, z8-.6), (SX0+.6, SX0+7, -6, 2.8, zt-3, z8-.6), (-114.6, SX0+1, -17.4, .8, zt-3, z8-.6), (EX0+.6, EX1-.6, -4, 36.8, zt-3, z9-.6), (NX0+9, NX1-.6, NY0+.6, 45, zt-3, z7-.6)]
    C_mesh(A3, .2, "C_教三", SOL3); C_mesh(R3, .5, "C_教三_屋面", [(NX0+1, NX1-1, NY0+1, 53, zt, z7-.5)])
    rot(-56.8, 53.8, 39.1); Q3 = {}                                          # 东北抹角：竖向窄窗列 + 空调 [ZS_t68 左端]
    C_facade(Q3, "E", 53.8, 64.2, -56.8, zt, H7, s7, [(1.4, 2.8, .4, 3.6, 1, 1.0), (4.4, 5.8, .4, 3.6, 1, 1.0), (7.4, 8.8, .4, 3.6, 1, 1.0)], (), 5, F3, .6, 39)
    for f_ in range(5): C_ac(Q3, "E", -56.8, 57.4, zt+.6+f_*F3+.4, 0)
    C_mesh(Q3, .2, "C_教三_抹角", [(-70, -57.4, 54.0, 64.0, zt-3, zt+20.8)]); rot()
    print("[C区] 教三格数", len(A3))
    # ============ 内院 [内院_* 5 张] 与门前 ============
    for x_, y_, r_ in ((-76.6, 30.4, 1.9), (-78.8, 27.4, 1.7), (-76.4, 24.6, 1.8), (-79.6, 32.6, 1.6), (-76.0, 20.6, 1.5), (-76.2, 3.4, 1.7), (-78.4, 5.0, 1.5), (-75.6, 6.0, 1.4)): C_ball(G3, x_, y_, r_, .7, ("#2f6f2b", "#3a7d31", "#5b9b3c")[int(cR(x_)*3)])        # 桂花丛（东翼前）、竹丛（东南角）
    put_tree(T3, -96.0, 13.4, 1, hgt=5.5); put_tree(T3, -89.6, 10.0, 5, hgt=5.0); put_tree(T3, -80.6, 34.4, 5, hgt=9.5)
    zc3 = C_gz(-88, 22)
    for q, (x_, y_) in enumerate(((-80.4, 24.8), (-81.0, 26.6), (-81.8, 28.6), (-80.6, 22.6), (-82.4, 30.0), (-81.6, 23.6))): kbox(G3, x_, y_, zc3-.2, 1.2+cR(q)*.8, .8+cR(q, 1)*.5, .7+cR(q, 2)*.7, cR(q, 3)*90, ("#cfccc4", "#b8b5ad", "#dddad2")[q % 3])      # 湖石
    for x_, y_, a_ in ((-94.6, 16.4, 30), (-93.0, 17.0, 20), (-84.0, 8.4, 0), (-81.8, 8.6, 0)): kbox(G3, x_, y_, zc3, 1.8, .5, .3, a_, "#8f8a80"); kbox(G3, x_, y_, zc3+.3, 2.0, .6, .2, a_, "#d3cfc4")            # 石凳
    for q in range(11): C_ball(G3, -118.6+.9*(q % 2), 44+q*1.7, .8, .2, ("#4c8f33", "#5b9d3a", "#3b7f2c")[q % 3])
    bin_(G3, -113.4, 42.6, 90)
    C_people(G3, [(-101.6, 20, 80), (-86, 16, 200), (-90, 26, -60), (-113.4, 26, 90), (-116.6, 31, 0), (-119, 52, 90), (-120, -6, 95), (-116, 36, 5), (-86, 39.4, 0)], 3)
    for q in range(12):
        if cR(q, 31) < .85: (bike if q % 3 else ebike)(G3, -114.2, 45+q*.8, 0)
    for q in range(5): car(G3, -124.6, 24+q*2.9, 0)
    for q in range(7): C_line(-127.2, 22.6+q*2.9, -122.2, 22.6+q*2.9, .12)
    C_line(-122.2, 20, -122.2, 42, .14); C_line(-119.6, 20, -119.6, 42, .1, "#d98a2e", (1.0, .8))
    # 教三北北侧：绿草、步石、球灌木、斜列停车 [教三北_北侧路]
    for q in range(12): C_ball(G3, -108.6+q*3.4, 66.2, .7, .1, "#2f6b35")
    for q in range(9): kbox(G3, -92.0, 67.6+q*1.2, C_gz(-92, 70)-.1, 1.6, .6, .18, 0, "#c9c6be")
    hedge(G3, -118, 79.0, -94, 79.0, .9, .6); hedge(G3, -90, 79.0, -57, 79.0, .9, .6)
    for q, x_ in enumerate((-111, -103.5, -98, -84, -77.5, -70, -63)): C_ball(G3, x_, 73.6+(q % 3)*1.3, (1.2, .9, 1.4)[q % 3], .3, ("#4c8f33", "#3b7f2c", "#5b9d3a")[q % 3])
    for y_ in (-20, 8, 62): lamp(G3, -121.4, y_, 180, 6.0, False)
    C_mesh(G3, .2, "C_教三小品"); fine_mesh(T3, .5, "C_教三院树"); C_flush("C_教三标线")
