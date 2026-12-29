# -*- coding: utf-8 -*-
"""C 区（三）：第二教学楼 M06 + 南连廊、连廊楼 M26（西南角过街洞）、综合楼 M05（马克思主义学院）、三栋阶梯教室 M03 + 长廊、方砖停车场 S03、北辰路、中轴绿地与小路。依赖 30 的 C_ 工具。
依据（参考/网上素材/教学区/教二、综合楼与连廊楼、阶梯教室、西北门与北侧法桐路、教一航拍）：
  教二西面：西立面_门头（红石门框两层高、金字"第二教学楼"、银灰弧形金属雨篷、白框玻璃门）、西立面_入口塔楼（左侧一列窗、通高蓝绿玻璃幕、顶上 4 个小方窗、下段灰砖、台阶、棕榈、球灌木）、V07_t179–181。北面：ZS_t68（东段两列窗+深色多层敞口+两组窗、主段 8 列带空调、西塔 1 列、屋顶白顶机房）。东面大块深玻璃：V02_t63.5。南面无素材，按北面窗型延续。
  连廊楼北面：连廊楼_北立面与广场、教二/西侧庭院（四层凸玻璃盒、两层高玻璃幕、过车洞、成对窗、2–3 层窗上另有窄条窗）。南面、西端无素材，延续。
  综合楼：综合楼_北立面与东端（4 层、11 列、通高壁柱、厚实墙檐口、东端转角平雨篷三根红褐方柱、白色建行 ATM 小屋）。西面两组窗 V07_t179；南面延续。
  阶梯教室：两栋平顶小楼与长廊_航拍、西侧_教室窗、东廊_月洞窗、廊道_全长（西侧墙带圆月洞窗与门、东侧方柱、白平顶）；北、南端立面无素材。
  广场：米色石板 + 深灰条石方格、中央两层绿篱红石边。北辰路：黄色分段中线、斑马线、黄网格、家属院铁栅砖柱（西北门与北侧法桐路 各图）。车位、屋面：Google z20。"""
if PHASE == "ground":
    C_FL += [(C_rect(-264, -200, 49.5, 77), C_Z["教二"], 6), (C_rect(-318, -243, 14, 50), C_Z["连廊"], 6), (C_rect(-302, -263.5, 48, 84), C_Z["连廊"], 5), (C_rect(-361, -302, 39, 62), C_Z["综合"], 6), (C_rect(-226, -200, -30, 49), C_Z["阶梯"], 5)]
def C_roadmask(pred, extra=0.0):
    A_ = np.zeros((NX*2, NY*2), bool)
    for r in C_SD["roads"]:
        if not pred(r) or r.get("skip"): continue
        w = (r.get("w") or ROADW.get(r["kind"]) or 0)+extra*2
        for (x1, y1), (x2, y2) in zip(r["line"][:-1], r["line"][1:]):
            i0, i1 = max(0, int((min(x1, x2)-w-X0)*2)), min(NX*2, int((max(x1, x2)+w-X0)*2)+1); j0, j1 = max(0, int((min(y1, y2)-w-Y0)*2)), min(NY*2, int((max(y1, y2)+w-Y0)*2)+1)
            if i0 >= i1 or j0 >= j1: continue
            gx = (np.arange(i0, i1)+.5)*.5+X0; gy = (np.arange(j0, j1)+.5)*.5+Y0; dx, dy = x2-x1, y2-y1; t = np.clip(((gx[:, None]-x1)*dx+(gy[None, :]-y1)*dy)/((dx*dx+dy*dy) or 1e-9), 0, 1)
            A_[i0:i1, j0:j1] |= np.hypot(gx[:, None]-(x1+t*dx), gy[None, :]-(y1+t*dy)) <= w/2
    return A_
C_NOC = [C_rect(-226, -96, -48.5, -9), C_rect(-300.5, -265, 47, 88), C_rect(-164, -152, -14, 88), C_rect(-122, -111, -27, 66), C_rect(-294, -280, 82, 88), C_rect(-286, -274, 10, 34), C_rect(-296, -283, -127, -119)]
if PHASE == "ground05":
    # ---- 北辰路两侧：南侧树间垂直停车带、北侧人行道 [Google z20]；中轴路 ----
    C_paint(C_rect(-352, -52, 82.2, 88), "#a5a198", .02, None, .05); C_paint(C_rect(-346, -52, 96, 98.4), "#b4afa5", .15, None, .05)
    C_paint(C_rect(-163.6, -152.4, -13, 88), CONC, 0, None, .03)              # 中轴路 [实拍82]
    for y0_, y1_ in ((-3, 20), (26, 50), (56, 78)): C_paint(C_rect(-159.6, -156.4, y0_, y1_), "#4f9238", .3, None, .12)
    # 中轴绿地：林下草地浅，几条小路（高德 x=-167.7 细线）
    C_paint(C_rect(-168.6, -167.0, -9, 84), "#c2b69e", 0, None, .05); C_path([(-191, 40), (-164, 40)], 1.6, "#c2b69e"); C_path([(-152, 40), (-124, 40)], 1.6, "#c2b69e"); C_path([(-152, 12), (-124, 12)], 1.6, "#c2b69e")
    C_paint(C_rect(-140.6, -124, 26.5, 40.5), "#b9b4aa", 0, None, .04); C_paint(C_rect(-187, -181, 6, 39), "#b9b4aa", 0, None, .04)           # 林间停车场地 [Google z20 (-145..-120, 30..40)、(-185, 10..38)]
    # ---- S03 方砖停车场 ----
    C_paint(C_rect(-300.5, -263.6, 48.8, 82), "#cfc5b0", 0, None, .04); C_paint(C_rect(-300.5, -262, 31, 48.8), "#8d8b86", 0, None, .04); C_paint(C_rect(-285.5, -278.4, 52, 64), "#4f9238", .3, None, .1)
    C_paint(C_rect(-283.2, -276.8, 10, 34), "#b1aca1", 0, None, .03); C_paint(C_rect(-318, -243, 17.6, 19.4), "#a9a599", .1); C_paint(C_rect(-276.4, -243, 13.8, 17.4), LAWN, 0, None, .1)
    C_paint(C_rect(-262, -257.6, 31.2, 49), LAWN, .2, None, .1)              # 连廊前绿化 [V07_t181；校友会_第二教学楼]
    C_paint(C_rect(-274, -262, 33, 46), LAWN, .15, None, .1)
    C_paint(C_rect(-262, -201, 74.6, 76.4), "#a9a599", .1); C_paint(C_rect(-249.6, -201, 50.2, 52), "#a9a599", .1)
    C_paint(C_rect(-304, -300.5, 41, 64), "#b8b3a8", 0)
    C_paint(C_rect(-357, -304, 60, 72), LAWN, 0, None, .1); C_paint(C_rect(-346, -308, 68, 76), "#b1aca1", 0, None, .04)                       # 综合楼北侧车位 [Google z20 y 70 一排车位线]
    # 阶梯教室四周：长廊东侧铺装、楼间小院
    C_paint(C_rect(-204.4, -197.2, -10, 48), "#c9bfab", 0, None, .05); C_paint(C_rect(-222, -209.4, 14.2, 26.4), LAWN, .0, None, .1); C_paint(C_rect(-223, -209.4, -11, 1), LAWN, .0, None, .1)
    # ---- 路缘石：本片区所有沥青路和水泥路 ----
    RM = C_roadmask(lambda r: str(r.get("id", "")).startswith("R") and r.get("id") not in ("R05", "R32", "R33", "R04", "R07")); RA = C_roadmask(lambda r: r.get("id") in ("R05", "R04", "R07", "R01") or not str(r.get("id", "")).startswith("R"))
    no_ = np.zeros_like(RM)
    for P_ in C_NOC:
        q_ = C_mask(P_)
        if q_: no_[q_[0], q_[1]] |= q_[2]
    dl = RM.copy()
    for ax_, sh_ in ((0, 1), (0, -1), (1, 1), (1, -1)): dl |= np.roll(RM, sh_, ax_)
    ii_, jj_ = np.nonzero(dl & ~RM & ~RA & ~no_); ok_ = (ii_*.5+X0 > -386) & (ii_*.5+X0 < -53) & (jj_*.5+Y0 > -189) & (jj_*.5+Y0 < 134) & (MAT05[ii_, jj_] != 2); ii_, jj_ = ii_[ok_], jj_[ok_]
    COL05[ii_, jj_] = np.array(hexc("#c3c0b8"), np.float32); LIFT[ii_, jj_] = .15; LIFT[RM] = 0
if PHASE == "fine":
    z6, z26, z5, zs = C_Z["教二"], C_Z["连廊"], C_Z["综合"], C_Z["阶梯"]; A6 = {}; R6 = {}; G6 = {}; T6 = {}
    S6 = {"wall": "#e8dac7", "pil": "#ecdfcd", "band": "#b3a89a", "cap": "#efe5d6", "frame": "#b9c0bf", "glass": "#3a626a", "sill": "#f0e8da", "base": "#a69a8a", "low": "#c1af9d", "lowz": 4.6, "bandh": 1, "curt": .2, "sash": 1, "jgap": 0}
    TEAL, TEAL2, RED6 = "#46a7ab", "#246f74", "#a5392c"
    def pair6(u0, n, P_=4.0): return [w_ for q in range(n) for w_ in ((u0+q*P_+.6, u0+q*P_+1.8, .9, 2.9, 1, .6), (u0+q*P_+2.2, u0+q*P_+3.4, .9, 2.9, 1, .6))]       # 成对窗，上带亮子 [校友会_第二教学楼]
    def glasswall(D, side, a0, a1, p, z0_, z1_, col=TEAL, mu="#9fb4b4", gx=5, gz=5, out=1):                                              # 玻璃幕：分格 1 米
        put = C_put(D, side, a0, p, 0.0); n = int(round((a1-a0)*5)); k0, k1 = cK(z0_), cK(z1_)
        for iu in range(n):
            for k in range(k0, k1):
                fr = iu in (0, n-1) or k in (k0, k1-1) or (k-k0) % gz == 0 or iu % gx == 0
                c = cH(mu) if fr else cH(col, 1, (.8, .92, 1.0, 1.1, 1.25)[int(cR(iu//gx, (k-k0)//gz, int(p))*5) % 5])
                for q in range(-2, out+(1 if fr else 0)): put(iu, k, q, c)
    def gallery(D, side, a0, a1, p, zb_, nf, fh, dep=2.2, cs=4.4, rail="#f0ede6", wallc="#dad5ca", roof=True, doorc="#8a5a40"):            # 开敞外廊：楼板、栏板、柱、后墙门窗
        put = C_put(D, side, a0, p, zb_); n = int(round((a1-a0)*5)); dn = int(round(dep*5)); H_ = int(round((nf*fh+.6)*5)); ncs = int(round(cs*5))
        W0, W1, SL, RL, CO, FL_ = cH(wallc), cH(wallc, 0, .93), cH("#c9c5ba"), cH(rail), cH("#f3f1ea"), cH("#b3aea2")
        for iu in range(n):
            col_ = iu % ncs < 2 or iu >= n-2
            for f_ in range(nf+1):
                k0 = int(round((f_*fh+.4)*5)) if f_ else 0
                for q in range(dn+1):                                        # 楼板
                    for k in (k0, k0+1): put(iu, k, -q, SL if q == 0 else FL_)
                if f_ < nf:
                    if f_ > 0:
                        for k in range(k0+2, k0+4): put(iu, k, 0, RL)
                        for k in range(k0+4, k0+8):
                            if iu % 2 == 0 or k == k0+7: put(iu, k, 0, cH("#2f3134"))
                    m_ = iu % ncs; kk = int(round(fh*5))
                    for k in range(k0+2, k0+kk+2):                           # 后墙
                        zf = (k-k0-2)/5; c = W0
                        if 4 <= m_ < 9 and zf < 2.2: c = cH(doorc)
                        elif 11 <= m_ < 19 and .9 <= zf < 2.5: c = cH("#54636a", 1) if m_ != 15 else cH("#d7d7d2")
                        elif zf > 2.6: c = W1
                        put(iu, k, -dn, c); put(iu, k, -dn-1, c)
            if col_:
                for k in range(0, H_):
                    for q in (0, 1): put(iu, k, -q, CO)
        for iu in range(n):
            if roof:
                for k in range(H_-1, H_+4):
                    for q in (0, 1): put(iu, k, 1-q, cH("#e6e3da"))
    # ============ 教二主体（6 层）============
    F6, H6, H6W = 3.4, 22.0, 23.0; MX0, MX1, MY0 = -249.6, -202.2, 52.0; s6 = dict(S6, capz=21.0)
    C_facade(A6, "S", MX0, MX1, MY0, z6, H6, s6, pair6(.0, 11, 4.3)[:22], [(q*4.3-.1 if q else .2, .4, 1) for q in range(12)], 6, F6, .6, 61)
    wN = [(q*3.0+.7, q*3.0+2.5, .9, 2.8, 2, .6) for q in range(8)]+[(25.0, 26.2, .9, 2.8, 1, .6), (27.2, 28.4, .9, 2.8, 1, .6)]
    C_facade(A6, "N", MX0, -220.4, 74.4, z6, H6, s6, wN, [(q*3.0+.1, .4, 1) for q in range(9)], 6, F6, .6, 62)
    LON = (1.4, 6.8); C_facade(A6, "N", -220.4, MX1, 73.4, z6, H6, s6, [(10.2, 11.8, .9, 2.8, 2, .6), (13.4, 15.0, .9, 2.8, 2, .6)], (), 6, F6, .6, 63, skip=lambda u, z: LON[0] < u < LON[1] and .6 < z < .6+6*F6); C_loggia(A6, "N", -220.4, LON, 73.4, z6, 6, F6, 2.2, None, "#e8dac7")
    for q in range(8):
        for f_ in range(1, 6):
            if cR(q, f_, 62) < .6: C_ac(A6, "N", 74.4, MX0+q*3.0+1.6, z6+.6+f_*F6+.1, .2)
    C_facade(A6, "E", 72.8, 74.4, -220.4, z6, H6, s6, (), (), 6, F6, .6, 64); C_facade(A6, "W", 71.0, 74.4, MX0, z6, H6, s6, (), (), 6, F6, .6, 65)
    C_facade(A6, "E", MY0, 73.4, MX1, z6, H6, s6, [(2.0, 3.4, .9, 2.9, 1, .6), (18.0, 19.4, .9, 2.9, 1, .6)], (), 6, F6, .6, 66); glasswall(A6, "E", 58.6, 66.6, MX1, z6+4.0, z6+19.4, TEAL2)          # 东端大块深玻璃 [V02_t63.5]
    cbox(A6, MX1, MX1+2.6, 59.6, 65.6, z6+3.2, z6+3.6, "#dedad0"); cbox(A6, MX1-.2, MX1+.2, 60.6, 64.6, z6+.2, z6+3.2, cH("#33464d", 1)); cbox(A6, MX1, MX1+3.0, 59.6, 65.6, z6-.4, z6+.2, "#b9b4a8")
    # ---- 西端楼梯塔：蓝绿玻璃、砖红门框、左侧一列小窗；墙顶北高南低 ----
    TX0, TY0, TY1 = -262.0, 52.0, 71.6; sW = dict(S6, capz=H6W-.8, bandh=0)
    ww = [(10.6, 12.2, 1.0, 2.5, 2, None)]                                   # 小窗列 y≈62.6–64.2 [V07_t181 量比例]
    C_facade(A6, "W", TY0, TY1, TX0, z6, H6W, sW, ww, (), 6, F6, .6, 67)
    glasswall(A6, "W", 53.6, 61.0, TX0, z6+6.8, z6+18.0, TEAL)
    for q in range(4): cbox(A6, TX0-.2, TX0+.2, 54.0+q*1.7, 54.8+q*1.7, z6+19.2, z6+20.2, cH("#33464d", 1))                # 顶上 4 个小方窗
    PXO = TX0-3.4                                                            # 红石门框：两根方柱 + 厚横梁，挑出墙面 3.4 米，两层高
    for y_ in (53.2, 60.6): cbox(A6, PXO, PXO+1.2, y_, y_+1.2, z6, z6+7.4, RED6)
    cbox(A6, PXO, PXO+.6, 53.2, 61.8, z6+5.6, z6+7.4, RED6)
    for y_ in (53.2, 61.2): cbox(A6, PXO, TX0, y_, y_+.6, z6+5.6, z6+7.4, RED6)
    cbox(A6, PXO+.6, TX0, 53.8, 61.2, z6+7.0, z6+7.2, "#8f8a84"); cbox(A6, PXO+.6, TX0, 53.8, 61.2, z6+5.6, z6+5.8, "#bfe0dd")
    for k in range(1, 9):                                                    # 石板分缝
        for y_ in (53.2, 60.6): cbox(A6, PXO-.0, PXO+.2, y_, y_+1.2, z6+k*.8, z6+k*.8+.2, "#96332a") if k*.8 < 5.5 else None
    for y_ in range(54, 62): cbox(A6, PXO, PXO+.2, y_+.2, y_+.4, z6+5.6, z6+7.4, "#9d362b")
    C_text("C_教二_金字", "第二教学楼", PXO-.02, 60.3, z6+7.0, .92, "W", .3, "#e8bb4c")
    glasswall(A6, "W", 53.6, 61.0, TX0, z6+.4, z6+6.8, TEAL2, "#7f9698")
    cbox(A6, TX0-.6, TX0-.4, 56.2, 59.4, z6+.4, z6+3.4, "#eef0ee"); cbox(A6, TX0-.8, TX0-.6, 56.6, 59.0, z6+.4, z6+3.0, cH("#3a565c", 1)); cbox(A6, TX0-.8, TX0-.6, 57.7, 57.9, z6+.4, z6+3.0, "#c9cfd0")
    for i in range(cI(PXO-1.6), cI(TX0)):                                    # 银灰弧形金属雨篷：从玻璃墙穿过门框向外伸，外缘下圆上平
        t = 1-(i-cI(PXO-1.6))/8.0; dz = 1.1*(math.sqrt(max(0, 1-t*t)) if t > 0 else 1)
        for j in range(cJ(54.6), cJ(60.4)):
            for k in range(cK(z6+4.7-max(.2, dz)), cK(z6+4.7)):
                if k <= cK(z6+4.7-max(.2, dz))+1 or k == cK(z6+4.7)-1 or j in (cJ(54.6), cJ(60.4)-1) or i < cI(PXO-1.6)+2: A6[(i, j, k)] = cH("#d3d8da", 0, .95 if ((j-cJ(54.6)) % 6 == 0) else 1.03)
    cbox(A6, TX0-4.6, TX0, 52.0, 63.0, z6-1.0, z6+.2, "#d0cabd")             # 平台与台阶（约 6 级）
    for q in range(5): cbox(A6, TX0-4.6-(q+1)*.4, TX0-4.6-q*.4, 52.0, 63.0, z6-1.4, z6+.2-(q+1)*.2, "#d8d3c7" if q % 2 else "#c6c0b3")
    for y_, r_ in ((64.2, .9), (65.8, .8), (50.9, 1.0), (49.0, .9)): C_ball(A6, -264.6, y_, r_, 0, "#4c8f33")
    C_facade(A6, "N", TX0, MX0, TY1, z6, H6W, sW, pair6(.2, 3, 4.0), (), 6, F6, .6, 68); C_facade(A6, "S", TX0, MX0, TY0, z6, H6W, sW, [(1.0, 2.2, .9, 2.9, 1, .6, (3, 4, 5))], (), 6, F6, .6, 69); C_facade(A6, "E", TY0, TY1, MX0, z6, H6W, sW, (), (), 1, F6, 21.4, 70, bottom=-20.4)
    zr6 = C_roof(R6, [[(MX0+.4, MY0+.5), (MX1-.5, MY0+.5), (MX1-.5, 72.9), (-220.9, 72.9), (-220.9, 73.9), (MX0+.4, 73.9)]], z6+21.2, C_conc("#87867f", 21, 0)); zr6w = C_roof(R6, [C_rect(TX0+.5, MX0-.4, TY0+.5, TY1-.5)], z6+22.0, C_conc("#b9b4a8", 22, 0))
    C_pv(A6, -248.4, -204.0, 53.2, 72.4, zr6, 3.35, 2.3); cbox(A6, -259.6, -252.0, 63.4, 70.4, zr6w, zr6w+2.6, "#d4d0c6"); cbox(A6, -259.8, -251.8, 63.2, 70.6, zr6w+2.6, zr6w+3.0, "#e2dfd6"); cbox(A6, -256.4, -254.0, 61.0, 63.0, zr6w, zr6w+1.0, "#e9ebe9")      # 楼梯机房、设备 [Google z20 (-256,66)]
    for b_ in range(11):
        for f_ in range(6):
            if cR(b_, f_, 61) < .3: C_ac(A6, "S", MY0, MX0+b_*4.3+2.0, z6+.6+f_*F6+.1, .0)
    # ============ 南连廊 3 层 ============
    LX0, LX1, LY0, LY1 = -257.4, -247.8, 30.8, 52.0; FL6 = 3.6
    gallery(A6, "W", LY0, LY1, LX0, z26, 3, FL6, 2.2, 4.2); C_facade(A6, "E", LY0, LY1, LX1, z26, 12.2, dict(S6, capz=11.4), pair6(.6, 5, 4.1), (), 3, FL6, .6, 71)
    zrl = C_roof(R6, [C_rect(LX0+.2, LX1-.4, LY0-.4, LY1-.1)], z26+11.6, C_conc("#b0aca1", 23, 0)); cbox(A6, -250.6, -249.2, 47.6, 49.6, zrl, zrl+1.2, "#eceae4")
    # ============ 连廊楼 M26（4 层，过街洞）============
    KX0, KX1, KY0, KY1, F26, H26 = -315.0, -243.2, 19.4, 30.8, 3.5, 15.6; s26 = dict(S6, capz=14.6); PX0, PX1 = -283.0, -277.0; ps0 = PX0-KX0; ps1 = PX1-KX0
    hole = lambda u, z: ps0 < u < ps1 and z < 3.9
    base26 = [(q, q+3.2, .3, 2.9, 4, .6, (0,)) for q in (1.0, 5.4, 9.8, 14.2, 18.6, 23.0, 27.4, 39.0, 43.4, 47.8, 52.2)]
    up26 = [w_[:2]+(.9, 2.3, 2, None, (1, 2)) for w_ in pair6(.6, 7, 4.4)+pair6(38.8, 4, 4.4)]+[w_[:2]+(2.7, 3.1, 1, None, (1, 2)) for w_ in pair6(.6, 7, 4.4)+pair6(38.8, 4, 4.4)]+[w_[:2]+(.9, 2.7, 2, .6, (3,)) for w_ in pair6(.6, 7, 4.4)+pair6(38.8, 4, 4.4)]
    C_facade(A6, "N", KX0, KX1, KY1, z26, H26, s26, base26+up26+[(56.4+.6, 56.4+1.8, .9, 2.9, 1, .6)], [(q, .2, 1) for q in (31.6, 38.4)], 4, F26, .6, 72, skip=hole)
    glasswall(A6, "N", PX0+.4, PX1-.4, KY1, z26+4.2, z26+10.6, TEAL, gx=5, gz=6); glasswall(A6, "N", PX0+1.0, PX1-1.0, KY1, z26+11.6, z26+13.6, TEAL, gx=5, gz=5, out=4)      # 过街洞上方玻璃 + 四层凸窗 [校友会_第二教学楼]
    C_facade(A6, "S", KX0, -247.8, KY0, z26, H26, s26, [w_ for w_ in pair6(.6, 15, 4.4) if not (ps0-1.4 < w_[0] < ps1 and False)], (), 4, F26, .6, 73, skip=hole); C_facade(A6, "S", -247.8, KX1, 23.2, z26, H26, s26, [(1.4, 3.0, .9, 2.9, 1, .6)], (), 4, F26, .6, 74)
    C_facade(A6, "W", KY0, KY1, KX0, z26, H26, dict(s26, bandh=1), (), (), 4, F26, .6, 75); C_facade(A6, "E", 23.2, KY1, KX1, z26, H26, s26, (), (), 4, F26, .6, 76); C_facade(A6, "E", KY0, 23.2, -247.8, z26, H26, s26, (), (), 4, F26, .6, 77)
    for x_ in (PX0-.2, PX1): cbox(A6, x_, x_+.2, KY0+.2, KY1-.2, z26-.4, z26+3.9, "#cbc6bb")                                                        # 洞内侧墙、顶板
    cbox(A6, PX0, PX1, KY0+.2, KY1-.2, z26+3.9, z26+4.1, "#e3e0d7")
    z26r = C_roof(R6, [C_rect(KX0+.5, -248.3, KY0+.5, KY1-.5), C_rect(-248.5, KX1-.5, 23.7, KY1-.5)], z26+14.9, C_conc("#8d8b86", 24, 0)); C_pv(A6, KX0+1.6, -286.0, 20.6, 30.0, z26r, 2.9, 2.2); C_pv(A6, -282.2, -251.0, 20.6, 30.0, z26r, 2.9, 2.2)
    cbox(A6, -284.4, -283.8, KY0+.4, KY1-.4, z26r, z26r+1.0, "#dedad0"); cbox(A6, -250.6, -245.0, 24.6, 27.0, z26r, z26r+.8, "#cfc7b4")
    for b_ in range(15):
        for f_ in range(1, 4):
            if cR(b_, f_, 72) < .32 and not 6 < b_ < 9: C_ac(A6, "N" if b_ % 2 else "S", KY1 if b_ % 2 else KY0, KX0+.6+b_*4.4+2.0 if b_ < 13 else -300, z26+.6+f_*F26+.1, 0)
    # ============ 综合楼 M05（4 层 11 列，通高壁柱，厚檐口）[综合楼_北立面与东端]；南面、西面按同窗型延续（西面两组窗 V07_t179） ============
    QX0, QX1, QY0, QY1, F5, H5 = -358.8, -304.0, 41.8, 60.0, 4.0, 18.6; s5_ = dict(S6, wall="#dcd5c8", pil="#e6e0d3", band="#c2bbae", cap="#dcd5c8", capz=17.0, capd=2, frame="#c9cdca", glass="#3d5862", low="#a49d92", lowz=2.2)
    P5 = 4.96; b5 = [(q*P5+.9, q*P5+4.1, .9, 3.2, 4, .8) for q in range(11)]; p5 = [(q*P5+.1 if q else .2, .6, 2, 17.0) for q in range(12)]
    C_facade(A6, "N", QX0, QX1, QY1, z5, H5, s5_, b5, p5, 4, F5, .6, 81); C_facade(A6, "S", QX0, QX1, QY0, z5, H5, s5_, b5, p5, 4, F5, .6, 82)
    C_facade(A6, "W", QY0, QY1, QX0, z5, H5, dict(s5_, capd=1), [(3.2, 6.4, .9, 3.2, 4, .8), (11.6, 14.8, .9, 3.2, 4, .8)], (), 4, F5, .6, 83); C_facade(A6, "E", QY0, QY1, QX1, z5, H5, dict(s5_, capd=1), [(9.4, 11.6, .9, 3.2, 3, .8, (1, 2, 3)), (12.6, 14.4, .1, 3.0, 2, .6, (0,))], (), 4, F5, .6, 84)
    for b_ in range(11):
        for f_ in range(4):
            if cR(b_, f_, 81) < .75: C_ac(A6, "N", QY1, QX0+b_*P5+3.4, z5+.6+f_*F5+.1, .1)
            if cR(b_, f_, 82) < .5: C_ac(A6, "S", QY0, QX0+b_*P5+3.4, z5+.6+f_*F5+.1, .1)
    # 东北转角平雨篷，三根红褐方柱；雨篷南侧建行自助银行白色小屋
    cbox(A6, -316.4, -300.6, QY1, 63.4, z5+4.0, z5+4.6, "#d8cfc0"); cbox(A6, QX1, -300.6, 54.6, QY1, z5+4.0, z5+4.6, "#d8cfc0"); cbox(A6, -316.4, -300.4, 63.4, 63.6, z5+3.9, z5+4.8, "#e6ddcf"); cbox(A6, -300.6, -300.4, 54.6, 63.6, z5+3.9, z5+4.8, "#e6ddcf")
    for x_, y_ in ((-301.8, 62.2), (-308.8, 62.2), (-315.6, 62.2), (-301.8, 55.6)): cbox(A6, x_, x_+.8, y_, y_+.8, z5-.4, z5+4.0, "#a85a40")
    cbox(A6, -317, -300.6, QY1, 63.8, z5-.6, z5+.6, "#bdb8ab"); cbox(A6, QX1, -300.6, 54.6, QY1, z5-.6, z5+.6, "#bdb8ab"); cbox(A6, -300.6, -300.2, 54.6, 63.8, z5-.6, z5+.4, "#cbc6ba"); cbox(A6, -300.2, -299.8, 54.6, 63.8, z5-.6, z5+.2, "#bdb8ab")
    cbox(A6, -314.4, -309.8, QY1-.2, QY1+.2, z5+.6, z5+3.8, cH("#33464d", 1)); [cbox(A6, -314.4+q*1.5, -314.2+q*1.5, QY1+.2, QY1+.4, z5+.6, z5+3.8, "#8a9092") for q in range(4)]
    cbox(A6, QX1, -299.4, 49.6, 54.4, z26-.4, z26+3.0, "#f3f3f0"); cbox(A6, QX1, -299.0, 49.4, 54.6, z26+3.0, z26+4.0, "#f8f8f6"); cbox(A6, QX1, -298.8, 49.2, 54.8, z26+4.0, z26+4.2, "#1f4f9c"); cbox(A6, -299.4, -299.2, 50.8, 52.8, z26, z26+2.4, cH("#3a565c", 1)); cbox(A6, -299.4, -299.2, 53.2, 54.0, z26+.9, z26+2.2, cH("#3a565c", 1))
    C_text("C_综合楼_建行", ["H"+c_ for c_ in "中国建设银行"], -299.0, 49.75, z26+3.72, .62, "E", .1, "#1a4fa0")
    for x_, y_ in ((-330, 52), (-311, 54)): cbox(A6, x_, x_+.8, y_, y_+.8, z5+17.8, z5+20.2, "#b9b3a8")                      # 两根小烟道
    z5r = C_roof(R6, [C_rect(QX0+.5, QX1-.5, QY0+.5, QY1-.5)], z5+17.8, C_conc("#7f7e79", 25, 0)); C_pv(A6, -357.0, -322.6, 50.4, 59.4, z5r, 4.6, 3.0); C_pv(A6, -345.4, -322.6, 46.4, 48.8, z5r, 3.0, 2.2); C_pv(A6, -315.6, -305.2, 54.8, 59.4, z5r, 4.6, 3.0)
    cbox(A6, -315.4, -304.6, 42.2, 49.2, z5r-.4, z5r+3.0, "#dcd5c8"); cbox(A6, -315.6, -304.4, 42.0, 49.4, z5r+3.0, z5r+3.6, "#e6e3da"); cbox(A6, -313.6, -308.0, 49.2, 49.4, z5r+1.0, z5r+2.0, cH("#3d5862", 1))                     # 东南角高出一块 [V07_t181]
    # 南接段 4 层外廊 [V07_t181：白楼板、砖红色门]
    gallery(A6, "W", 30.8, QY0, -315.2, z26, 4, 3.6, 2.0, 3.6, doorc="#93392c"); C_facade(A6, "E", 30.8, QY0, -307.8, z26, 15.6, dict(S6, capz=14.8), pair6(.8, 2, 4.6), (), 4, 3.6, .6, 85); C_roof(R6, [C_rect(-315, -308.2, 30.4, QY0+.4)], z26+15.0, C_conc("#a5a197", 26, 0))
    # ============ 阶梯教室 阶一/阶二/阶三 + 长廊 ============
    sj = {"wall": "#f3ecdf", "pil": "#efece3", "cap": "#f2efe7", "frame": "#5f7482", "glass": "#3f5b6a", "base": "#b5ac9c", "bandh": 0, "sill": "#f6f1e6", "curt": .2, "capd": 1}
    def lecture(x0_, x1_, y0_, y1_, H_, sd_):
        L = x1_-x0_; n = int(L//3.6); m0 = (L-n*3.6)/2; ws_ = [(m0+q*3.6+.8, m0+q*3.6+2.8, 1.8, 5.0, 2, 1.0) for q in range(n)]; ps_ = [(m0+q*3.6 if 0 < q < n else (.2 if q == 0 else L-.2), .4, 1) for q in range(n+1)]; st_ = dict(sj, capz=H_-.8)
        for s_, p_ in (("N", y1_), ("S", y0_)): C_facade(A6, s_, x0_, x1_, p_, zs, H_, st_, ws_, ps_, 1, 5.6, .6, sd_)
        LW_ = y1_-y0_; C_facade(A6, "W", y0_, y1_, x0_, zs, H_, st_, [(q*LW_/3+.7, (q+1)*LW_/3-.7, 1.2, 4.4, 4, 1.4) for q in range(3)], [(q*LW_/3 if q % 3 else (.2 if q == 0 else LW_-.2), .6, 1) for q in range(4)], 1, 5.6, .6, sd_+1); C_facade(A6, "E", y0_, y1_, x1_, zs, H_, st_, [(1.4, 3.2, .0, 2.8, 2, .6), (y1_-y0_-3.2, y1_-y0_-1.4, .0, 2.8, 2, .6)], (), 1, 5.6, .4, sd_+2)
        z_ = C_roof(R6, [C_rect(x0_+.5, x1_-.5, y0_+.5, y1_-.5)], zs+H_-.5, C_conc("#8f8b84", sd_, 0)); cbox(A6, x0_+1.6, x0_+2.6, y0_+1.6, y0_+2.6, z_, z_+.8, "#cfccc3"); cbox(A6, x1_-3.4, x1_-1.8, y1_-3, y1_-2, z_, z_+.6, "#dfe2e1"); cbox(A6, x0_+.5, x1_-.5, (y0_+y1_)/2-.1, (y0_+y1_)/2+.1, z_, z_+.2, "#77736c")
        SOLJ.append((x0_+.6, x1_-.6, y0_+.6, y1_-.6, zs-3, z_-.6))
    SOLJ = []
    lecture(-221.8, -210.8, 26.6, 39.2, 6.8, 91); lecture(-223.2, -210.8, 1.4, 14.0, 6.8, 94); lecture(-224.6, -208.2, -26.0, -11.2, 7.2, 97)
    YE, YE2 = "#e6cf9f", "#d9bf8c"
    def arcade(x0_, x1_, y0_, y1_, H_, moons=(), doors=()):                  # 长廊：西侧黄墙开圆月洞窗和门、东侧方柱、白平顶（屋面一排小方孔、矮女儿墙）[东廊_月洞窗、廊道_全长；雪航拍]
        cbox(A6, x0_, x1_, y0_, y1_, zs-.4, zs+.2, "#a9a59c"); cbox(A6, x0_, x1_+.4, y0_, y1_, zs+3.4, zs+3.6, "#f4f2ec")
        for x_ in (x0_, x1_+.2): cbox(A6, x_, x_+.2, y0_, y1_, zs+3.4, zs+H_, "#f1ead9")
        for y_ in (y0_, y1_-.2): cbox(A6, x0_, x1_+.4, y_, y_+.2, zs+3.4, zs+H_, "#f1ead9")
        cbox(A6, x0_+.2, x1_+.2, y0_+.2, y1_-.2, zs+3.8, zs+4.0, "#d5d0c4")
        for y_ in np.arange(y0_+1.6, y1_-1, 2.3): cbox(A6, x1_-1.4, x1_-.8, y_, y_+.6, zs+4.0, zs+4.2, "#8f8b82")
        y = y0_
        while y < y1_-.4: cbox(A6, x1_-.6, x1_, y, y+.6, zs+.2, zs+3.4, YE2); cbox(A6, x1_-.7, x1_+.1, y, y+.6, zs+.2, zs+.4, "#3f3d3b"); y += 4.6
        for j in range(cJ(y0_), cJ(y1_)):
            y_ = Y0+(j+.5)*.2
            for k in range(cK(zs+.2), cK(zs+3.4)):
                z_ = (k+.5)*.2-zs; md = min([math.hypot(y_-m, z_-1.85) for m in moons] or [9])
                if any(abs(y_-d_) < .6 for d_ in doors) and z_ < 2.5: A6[(cI(x0_), j, k)] = cH("#5a7480", 1); continue
                if md < 1.15:
                    if z_ < 1.5 and (j % 2 == 0 or 1.3 < z_ < 1.5): A6[(cI(x0_), j, k)] = cH("#6f6a62")
                    continue
                for q in range(2): A6[(cI(x0_)+q, j, k)] = cH("#fbf3dd") if md < 1.4 else cH("#4a4642") if z_ < .5 else cH(YE, 0, .97 if k % 5 == 0 else 1.0)
    arcade(-209.2, -204.4, -11.0, 47.8, 4.4, (-6.4, -1.2, 16.6, 20.2, 23.8, 41.6, 45.0), (3.2, 12.0, 28.4, 37.2)); arcade(-207.6, -201.6, -29.4, -11.6, 4.4, (-27.6,), (-24.0, -13.6))
    cbox(A6, -209.0, -204.6, 47.4, 47.6, zs+.2, zs+3.4, cH("#5a7a84", 1)); [cbox(A6, -209.0+q*1.1, -208.8+q*1.1, 47.6, 47.8, zs+.2, zs+3.4, "#dfe3e2") for q in range(5)]           # 北端玻璃门厅 [廊端玻璃门厅]
    hedge(A6, -203.6, -9.6, -203.6, 47, .8, .6)                              # 廊外绿篱
    for q in range(10): cbox(A6, -226.4, -226.2, -10+q*5.4, -9.8+q*5.4, zs-.2, zs+1.0, "#cfd4d6")      # 西侧坡道不锈钢栏杆 [西侧坡道与栏杆_水杉]
    cbox(A6, -226.4, -226.2, -10, 39, zs+.9, zs+1.1, "#dfe3e5")
    SOL6 = [(MX0-.6, MX1-.6, MY0+.6, 71.0, z6-3, zr6-.6), (MX0+.6, -221, 70, 73.6, z6-3, zr6-.6), (-213, MX1-.6, 70, 72.6, z6-3, zr6-.6), (TX0+.6, MX0, TY0+.6, TY1-.6, z6-3, zr6w-.6), (LX0+2.8, LX1-.6, LY0, LY1, z26-3, zrl-.6), (KX0+.6, PX0-.2, KY0+.6, KY1-.6, z26-3, z26r-.6), (PX1+.2, -248.4, KY0+.6, KY1-.6, z26-3, z26r-.6), (PX0-.4, PX1+.4, KY0+.6, KY1-.6, z26+4.2, z26r-.6), (-248.6, KX1-.6, 23.8, KY1-.6, z26-3, z26r-.6), (QX0+.6, QX1-.6, QY0+.6, QY1-.6, z5-3, z5r-.6), (-312.6, -308.4, 31, 41, z26-3, z26+14)]+SOLJ
    C_mesh(A6, .2, "C_教二综合楼阶梯教室", SOL6); C_mesh(R6, .5, "C_教二综合楼阶梯教室_屋面")
    print("[C区] 教二等格数", len(A6))
    # ============ 小品 ============
    # S03：1.8 米方砖缝、车位线、花坛两棵圆冠树、汽车 [Google z20]
    for q in range(21): C_line(-300.5+q*1.8, 49, -300.5+q*1.8, 82, .16, "#7d7468")
    for q in range(19): C_line(-300.5, 49.2+q*1.8, -263.8, 49.2+q*1.8, .16, "#7d7468")
    for q in range(8): C_line(-271.6, 58+q*3.0, -266.6, 58+q*3.0, .12)
    for q in range(4): C_line(-290.4, 52.4+q*3.0, -285.6, 52.4+q*3.0, .12); C_line(-278.2, 52.4+q*3.0, -273.4, 52.4+q*3.0, .12)
    for q in range(6): C_line(-291, 32.4+q*3.0, -286, 32.4+q*3.0, .12); C_line(-276, 34+q*2.6, -274.4, 34+q*2.6, .12)
    for y_, c_ in ((59.5, "#f2f3f3"), (62.5, None), (68.5, "#f2f3f3"), (74.5, None)): car(G6, -269.1, y_, 180, c_)
    for y_, c_ in ((53.9, "#a92a2a"), (59.9, "#f2f3f3")): car(G6, -288.0, y_, 0, c_)
    for y_ in (57.0, 60.0): car(G6, -275.8, y_, 180)
    for y_, c_ in ((33.9, None), (39.9, "#a92a2a"), (42.9, "#f2f3f3")): car(G6, -288.5, y_, 0, c_)
    for x_, y_ in ((-298.2, 76), (-298.2, 79)): car(G6, x_, y_, 0)
    for x_ in (-285.5, -278.6): cbox(G6, x_, x_+.2, 52, 64, z26-.2, z26+.4, "#a8553f")
    for y_ in (52.0, 63.8): cbox(G6, -285.5, -278.4, y_, y_+.2, z26-.2, z26+.4, "#a8553f")
    for x0_, x1_, y0_, y1_, h_ in ((-285.2, -278.7, 52.3, 63.7, .9), (-283.6, -280.3, 54.6, 61.4, 1.5)):          # 中央两层修剪绿篱、红石边 [连廊楼_北立面与广场]
        for i in range(cI(x0_), cI(x1_)):
            for j in range(cJ(y0_), cJ(y1_)):
                e_ = i in (cI(x0_), cI(x1_)-1) or j in (cJ(y0_), cJ(y1_)-1); kt = cK(z26+h_)
                for k in (range(cK(z26), kt) if e_ else (kt-1,)): G6[(i, j, k)] = cH(("#4b8a35", "#5c9a3f", "#3f7a2d")[int(cR(i, j, k)*3)])
    for q in range(40): kbox(G6, -285.0+cR(q, 1)*6.0, (52.2, 63.4)[q % 2]+cR(q, 2)*.3, z26+.8, .3, .3, .3, 0, ("#e8c21f", "#d8301f")[(q//2) % 2])     # 黄花红花 [教二/西侧庭院]
    for x_, y_ in ((-284.8, 50.0), (-279.0, 50.0)): sign_board(G6, x_, y_, -90, .7, .9, .3, "#f2f2ee")                  # 折叠禁停牌
    for x_, y_ in ((-266.0, 50.6), (-263.8, 47.4), (-262.8, 44.0)): C_palm(G6, x_, y_)
    for q in range(10): C_ball(G6, -260.6+(q % 2)*1.6, 32.6+q*1.7, .75, .2, ("#4c8f33", "#5b9d3a", "#3b7f2c")[q % 3])
    for x_, y_ in ((-260.4, 36), (-260.4, 42.6), (-270, 40)): put_tree(T6, x_, y_, 2)
    for x_, y_, h_ in ((-324, 36.5, 13), (-331, 34, 12), (-320.5, 28, 11)): C_cedar(T6, x_, y_, h_, 3.4)                     # 综合楼南侧深色针叶树 [V07_t181]
    # 北辰路标线：中心虚线、边线、斑马线、黄网格、树间车位
    C_line(-352, 92, -56, 91.7, .18, "#e3ab2c", (4.0, 5.0))        # 黄色分段中线 [北路_朝西 两张]
    for y_ in (88.3, 95.6): C_line(-352, y_, -56, y_, .12, "#e6e6e0")
    for f_ in C_SD["v2"]["facilities"]:
        xs_ = [p[0] for p in f_.get("poly", [])]; ys_ = [p[1] for p in f_.get("poly", [])]
        if "北辰路" in f_["名称"] and max(xs_) < -55: C_zebra(min(xs_), max(xs_), 88.5, 95.6, "y", .45, .5)
        if f_["id"] == "Y02":
            C_rectline(-294, -280, 82.2, 88, .15, "#e8b91e")
            for q in range(-3, 8): 
                a, b = -294+q*2, -294+q*2+5.8
                for (xa, ya), (xb, yb) in (((a, 82.2), (b, 88)), ((b, 82.2), (a, 88))):
                    t0 = max(0, min(1, (-294-xa)/(xb-xa))) if xb > xa else max(0, (-280-xa)/(xb-xa)) if xa > -280 else 0; t1 = min(1, (-280-xa)/(xb-xa)) if xb > xa else (min(1, (-294-xa)/(xb-xa)) if xb < -294 else 1)
                    if t1 > t0: C_line(xa+(xb-xa)*t0, ya+(yb-ya)*t0, xa+(xb-xa)*t1, ya+(yb-ya)*t1, .12, "#e8b91e")
    for x_ in (-292.0, -250.0, -187.5, -130.5):                              # 斑马线前停止线、菱形预告、直行箭头 [北路_朝西_左为综合楼]
        C_line(x_-2.0, 88.5, x_-2.0, 91.8, .3); C_line(x_+7.6, 92.0, x_+7.6, 95.4, .3)
        for a_, b_ in (((-14, 90.1), (-12.2, 90.7)), ((-12.2, 90.7), (-10.4, 90.1)), ((-10.4, 90.1), (-12.2, 89.5)), ((-12.2, 89.5), (-14, 90.1))): C_line(x_+a_[0], a_[1], x_+b_[0], b_[1], .15)
        C_line(x_-7.4, 90.1, x_-4.4, 90.1, .18); C_line(x_-4.4, 89.5, x_-3.5, 90.1, .18); C_line(x_-4.4, 90.7, x_-3.5, 90.1, .18)
    for a_, b_ in ((-352, -304), (-262, -252), (-244, -232)): hedge(G6, a_, 87.3, b_, 87.3, 1.2, .8)                 # 综合楼、教二前路边绿篱 [门内法桐路_朝东]
    x_ = -232.0
    while x_ < -56:                                                          # 北侧教职工住宅深色铁栅 + 砖柱 [北路_朝西_左教三北_右家属院铁栅]
        cbox(G6, x_, x_+.6, 101.2, 101.8, C_gz(x_, 101.5)-.4, C_gz(x_, 101.5)+2.4, "#8a6a58"); cbox(G6, x_-.1, x_+.7, 101.1, 101.9, C_gz(x_, 101.5)+2.4, C_gz(x_, 101.5)+2.6, "#b9a898")
        if x_ < -62: fence_mesh(G6, x_+.6, 101.5, x_+5.8, 101.5, 2.0, "#26282b", 5.2)
        x_ += 5.8
    kbox(G6, -128, 87.6, C_gz(-128, 87.6), .3, 1.2, 2.6, 0, "#b23a2c"); kbox(G6, -124, 97.4, C_gz(-124, 97.4), .3, .3, 3.0, 0, "#f2f2ee"); kbox(G6, -124, 97.4, C_gz(-124, 97.4)+2.4, .4, .4, .5, 0, "#c9302a")    # 路口红色立牌、白杆红头指示牌
    tx_ = sorted(t[0] for t in trees if t[2] == 3 and abs(t[1]-86) < 2 and -352 < t[0] < -54)
    for a, b in zip(tx_[:-1], tx_[1:]):
        if 6 < b-a < 9.5 and not (-296 < (a+b)/2 < -262) and not (-166 < (a+b)/2 < -150) and not -199 < (a+b)/2 < -178 and not -134 < (a+b)/2 < -112:
            m_ = (a+b)/2; C_line(m_-1.4, 82.4, m_-1.4, 87.6, .12); C_line(m_+1.4, 82.4, m_+1.4, 87.6, .12)
            if cR(m_, 7) < .6: car(G6, m_, 85, 90)
    for x_, a_, y_ in ((-236, 0, 90.0), (-96, 0, 90.0), (-172, 180, 93.8), (-318, 180, 93.8)): car(G6, x_, y_, a_)
    for q in range(12): lamp(G6, -340+q*25, 96.9, -90, 7.0, False)
    for q in range(5): notice_board(G6, -240+q*38, 97.8, -90, 3.2)
    # 中轴路：绿篱岛、两侧停车、路灯 [实拍82；校友会_第一教学楼：岛上红花]
    for y0_, y1_ in ((-3, 20), (26, 50), (56, 78)):
        hedge(G6, -158, y0_+1.6, -158, y1_-1.6, 2.6, .8)
        for q in range(int((y1_-y0_)*2.2)): kbox(G6, -158+(cR(q, y0_)-.5)*2.4, y0_+1+cR(q, 3, y0_)*(y1_-y0_-2), C_gz(-158, y0_+2)+1.0, .2, .2, .2, 0, ("#e2432f", "#ef7f8d", "#e2432f")[q % 3])
    for q in range(10):
        y_ = 2+q*6.4
        if cR(q, 11) < .75: car(G6, -162.2, y_, 90)
        if cR(q, 12) < .6: car(G6, -153.6, y_, 90)
    for q in range(6): C_line(-139+q*2.8, 27, -139+q*2.8, 32, .12); (car(G6, -137.6+q*2.8, 29.4, 90) if cR(q, 13) < .7 and q < 5 else None)
    for q in range(11): C_line(-186.8, 6.6+q*3, -181.4, 6.6+q*3, .12); (car(G6, -184.1, 8.1+q*3, 0) if cR(q, 14) < .5 and q < 10 else None)
    for y_ in (-4, 22, 52, 76): C_globe(G6, -164.6, y_, 90); C_globe(G6, -151.4, y_, 90)
    for x_, y_, a_ in ((-166.4, 18, 0), (-166.4, 46, 0), (-149.8, 30, 180), (-196.6, 0, 90), (-200, 30, 0)): bench(G6, x_, y_, a_-90)
    for q in range(3): bench(G6, -200.2, 4+q*13, 90)
    C_people(G6, [(-155, 33, 85), (-161, 62, -90), (-195, 12, 92), (-193, 44, -88), (-201, 22, 90), (-267, 57, 15), (-272, 80, -70), (-295, 72, 20), (-280, 24, -90), (-279, 38, 95), (-120, 66, -90), (-230, 98, 0), (-280, 97.6, 180), (-150, 97.6, 178), (-90, 97.6, 0), (-206.8, 8, 90), (-206.6, 34, -90), (-204.6, -20, 90), (-300, 57, 180), (-340, 97.4, 180)], 6)
    for q in range(22):
        if cR(q, 21) < .8: (ebike if q % 4 else bike)(G6, -264.8, 64.4+q*.75 if q < 12 else 40+q*.45, 180)
    for q in range(16):
        if cR(q, 22) < .75: (bike if q % 3 else ebike)(G6, -199.4, -8+q*.9, 0)
    C_mesh(G6, .2, "C_教二小品"); fine_mesh(T6, .5, "C_教二树"); C_flush("C_教二标线")
