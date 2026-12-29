# -*- coding: utf-8 -*-
"""A 区之三：化工楼（477233608：西侧主体 + 5 层入口塔楼 + 塔楼南侧的东翼 + 低附房）、门北沿街平房、南侧校界围墙、校外高层（淡化）。
化工楼依据：教学区素材 东面_入口塔楼_V1_t490（塔楼东立面、东翼北端山墙、门前车道——有近照）；V07_t6/t7.5（西山墙、主体南立面、屋面风机风管）；
V05_t11.5–t12.25（东翼南立面底层）；Google z20（屋面每台设备的位置，东翼在塔楼南侧，官方示意图画反）。高度：主体 15.5 m（4 层）、塔楼 16.4 m（5 层，照片窗距推）、东翼 8.6 m、附房 4.6 m。
无素材、按同栋延续：主体北立面和东端、塔楼北/南/西面、东翼东立面、附房。这些面不挂风管、不写字。"""
if PHASE == "fine" and X0 < -368 and X1 > -280 and Y0 < -228 and Y1 > -192:
    HF = {}; s2 = .2; hz = 0.35+max(ground_top(x, y) for x in (-364, -340, -324, -300) for y in (-196, -208, -222))
    HI = lambda x: int(math.floor((x-X0)/s2+1e-6)); HJ = lambda y: int(math.floor((y-Y0)/s2+1e-6)); HK = lambda z: int(round((hz+z)/s2))
    HW, HT = hexc("#dcd6cb"), hexc("#eee7e0"); q_ = lambda c, f: (min(1, c[0]*f), min(1, c[1]*f), min(1, c[2]*f), 0)
    def hw_(t, z, f=1.0): return q_(HW, f*(.95+.10*float(A_noise(t, z*.6, 2.2, 71)))*(.93 if A_noise(t*2.2, z*.25, .8, 72) > .78 else 1.0))          # 旧水刷石：竖向雨痕
    def ht_(t, z, f=1.0): return q_(HT, f*(.93 if int(z/.2+99) % 2 else 1.0)*(.96+.07*float(A_h(int(t/.6+(int(z/.2) % 2)*.5+999), int(z/.2)+99, 5)))*(.96+.07*float(A_noise(t, z, 2.5, 78))))      # 白条砖，横缝明显 [V1_t490]
    def hbox(x0, x1, y0, y1, z0, z1, c, m=0):
        c = H3(c, m) if isinstance(c, str) else c
        for i in range(HI(x0), max(HI(x0)+1, HI(x1))):
            for j in range(HJ(y0), max(HJ(y0)+1, HJ(y1))):
                for k in range(HK(z0), max(HK(z0)+1, HK(z1))): HF[(i, j, k)] = c(X0+(i+.5)*s2, Y0+(j+.5)*s2, (k+.5)*s2-hz) if callable(c) else c
    def hwall(axis, pos, a, b, h, nfl, out, pattern):
        """一面 0.2 米厚的墙。axis 'x'=沿 x 走；out=外法线符号；pattern(t,zf,fl,L,w,z,fh)→颜色；返回 None=窗洞，玻璃退进一格。"""
        fh = (h-.9)/nfl; n0, n1_ = (HI(a), HI(b)) if axis == "x" else (HJ(a), HJ(b)); p = HJ(pos) if axis == "x" else HI(pos)
        for n in range(n0, n1_):
            t = (n-n0+.5)*s2; w = (X0 if axis == "x" else Y0)+(n+.5)*s2
            for k in range(HK(-1.4), HK(h)):
                z = (k+.5)*s2-hz; fl = int(max(0, z)//fh); zf = z-fl*fh; key = (n, p, k) if axis == "x" else (p, n, k); kin = (n, p-out, k) if axis == "x" else (p-out, n, k)
                c = pattern(t, zf, fl, b-a, w, z, fh)
                if c is None: HF[kin] = (.045, .085, .105, 1)
                else: HF[key] = c
    WHT, FRM = H3("#e9ebe8"), H3("#cfd5d3")
    def win(bay=3.05, w=2.0, sill=.95, top=.65, base=None):
        b_ = base or hw_
        def f(t, zf, fl, L, wp_, z, fh):
            if z < .6: return b_(wp_, z, .78)
            if zf >= fh or z > fh*round((z-zf)/fh+1): return b_(wp_, z, 1.04)
            n = max(1, round(L/bay)); bb = L/n; u = t % bb-(bb-w)/2
            if 0 <= u < w and sill <= zf < fh-top:
                e = zf-sill
                if u < .2 or u > w-.2 or abs(u-w/2) < .1 or e < .2 or zf > fh-top-.2: return WHT
                return None
            if -.2 <= u < w+.2 and sill-.2 <= zf < sill: return b_(wp_, z, 1.12)
            if zf < .2: return b_(wp_, z, .90)
            return b_(wp_, z, 1.05 if (t % bb < .3 or t % bb > bb-.3) else 1.0)
        def g(t, zf, fl, L, wp_, z, fh): return b_(wp_, z, 1.04) if fl*fh+fh*.0 >= fh*g.n else f(t, zf, fl, L, wp_, z, fh)
        g.n = 99; return g
    def W_(n, *a, **k): g = win(*a, **k); g.n = n; return g                                 # n 层以上是女儿墙，不开窗
    MX0, MX1, MY0, MY1, MH = -366.2, -322.4, -211.8, -193.8, 15.5; TX0, TX1, TY0, TY1, A_tH = -322.4, -313.4, -210.2, -196.0, 16.4; SX0, SX1, SY0, SY1, SH = -315.0, -290.0, -224.6, -206.8, 8.6; LX0, LX1, LY0, LY1, LH = -319.8, -308.2, -226.0, -217.0, 4.6
    hwall("x", MY0, MX0, MX1, MH, 4, -1, W_(4)); hwall("x", MY1-.2, MX0, MX1, MH, 4, 1, W_(4))
    def westw(t, zf, fl, L, w, z, fh):                                                     # 西山墙：实墙，正中竖向凹槽，两组白花格；每层一道分缝 [V07_t6 放大]
        u = t-L/2
        if z < .6: return hw_(w, z, .78)
        if abs(u) < 1.9 and 1.2 < z < 13.2:
            if abs(u) > 1.6 or z > 12.8: return q_(HW, .80)
            if 8.9 < z < 12.2 or 3.0 < z < 6.3: a, b = int((u+1.6)/.2), int(z/.2); return WHT if (a % 4 == 0 or b % 3 == 0 and (a//4+b//3) % 2 == 0 or (a+b) % 7 == 0) else (.10, .12, .13, 0)
            if 12.2 <= z < 12.6 or 6.3 <= z < 6.7: return (.12, .12, .12, 0)
            return q_(HW, 1.08) if z > 3 else q_(hexc("#d9bf98"), .95)
        return hw_(w, z, .84 if zf < .2 and 0 < fl else 1.02)
    hwall("y", MX0, MY0, MY1, MH, 4, -1, westw); hwall("y", MX1-.2, MY0, MY1, MH, 4, 1, lambda t, zf, fl, L, w, z, fh: hw_(w, z, .84 if zf < .2 and 0 < fl < 4 else 1))
    # ---- 入口塔楼 5 层：东立面照 V1_t490 逐项——底层敞门厅，2–4 层三联窗套白色大框，顶层六个小方窗，右侧实墙竖排“化工楼” ----
    hwall("x", TY0, TX0, TX1, A_tH, 5, -1, W_(4, 3.0, 1.8, base=ht_)); hwall("x", TY1-.2, TX0, TX1, A_tH, 5, 1, W_(4, 3.0, 1.8, base=ht_)); A_ty0, A_ty1 = -205.6, -199.8                # 大框范围 y
    hwall("y", TX0, TY0, TY1, A_tH, 5, -1, lambda t, zf, fl, L, w, z, fh: ht_(w, z))
    def towere(t, zf, fl, L, w, z, fh):
        if w > TY1-1.2: return ht_(w, z, .97)
        if A_ty0 <= w < A_ty1:
            u = w-A_ty0; W3 = A_ty1-A_ty0
            if 0 <= z < 3.3: return (.05, .055, .06, 0) if False else (None if u > .4 else ht_(w, z, .9))
            if 4.0 <= z < 13.4:
                v = (z-4.0) % 3.3
                if u < .4 or u > W3-.4 or z > 13.0: return WHT                                     # 白色大框
                a = (u-.4) % ((W3-.8)/3)
                if v < .8 or v > 3.0: return ht_(w, z, 1.02)
                if a < .2 or v < 1.0 or v > 2.8: return WHT
                return H3("#4b5254") if abs(a-.95) < .1 and v < 2.2 or 2.0 <= v < 2.2 else None
            if 14.2 <= z < 15.0:
                a = (u-.2) % .95; return None if .2 <= a < .8 and u > .2 else ht_(w, z, 1.03)
            if 13.8 <= z < 14.0: return q_(HT, 1.06)                                               # 小窗下横线脚
        return ht_(w, z, .8 if z < .5 else 1.0)
    hwall("y", TX1-.2, TY0, TY1, A_tH, 5, 1, towere)
    for y in np.arange(TY1-1.2, TY1, .2):                                                  # 右端退一小段、矮一截
        for k in range(HK(14.0), HK(A_tH)): HF.pop((HI(TX1-.2), HJ(y), k), None)
        for k in range(HK(0), HK(14.0)): HF[(HI(TX1-.6), HJ(y), k)] = ht_(y, k*.2-hz, .95); HF.pop((HI(TX1-.2), HJ(y), k), None)
    hbox(TX1, TX1+2.4, SY1, TY1-.4, 3.3, 3.9, lambda x, y, z: q_(hexc("#b4c6d0"), 1.08 if z > 3.7 else .92 if int(y*5) % 6 else .8))                                         # 浅蓝灰金属雨篷
    hbox(TX1-2.2, TX1-2.0, A_ty0+.4, A_ty1, 0, 3.3, (.05, .06, .065, 1)); hbox(TX1-2.0, TX1-.2, A_ty0+.4, A_ty1, -.1, .1, "#b8b3a8"); hbox(TX1-.6, TX1-.4, A_ty1-.5, A_ty1, .1, 2.6, "#3f7f86"); hbox(TX1-1.4, TX1-.8, A_ty1-1.6, A_ty1-.8, .1, .9, "#a4562a")      # 门厅后墙玻璃门、青色门帘、值班桌
    for a in range(3):
        for b in range(2): hbox(TX1, TX1+.2, A_ty1+.3+a*.8, A_ty1+.9+a*.8, 1.3+b*.7, 1.8+b*.7, "#c39a45")                                                                     # 六块铜牌
    for q in range(2): hbox(TX1, TX1+.6+.4*(1-q), A_ty0, A_ty1+.2, -.5+q*.2-.2, -.3+q*.2, "#b5afa3")
    # ---- 东翼 2 层：北端山墙无窗——下段蓝灰大砌块、中间一道管线、上段白条砖 [V1_t490]；南立面浅灰墙深窗 [V05_t12] ----
    def wingn(t, zf, fl, L, w, z, fh):
        if z < .4: return q_(hexc("#a08c6c"), .9)
        if z < 4.4: r = int(z/.4); return q_(hexc("#a3adb6"), (.86 if int(z/.2) % 2 == 0 else 1.0)*(.88 if int((t+(r % 2)*.6)/.2) % 6 == 0 else 1.0)*(.94+.1*float(A_h(int((t+(r % 2)*.6)/1.2), r, 8))))
        if 5.4 <= z < 5.6: return H3("#d9dad6")
        return q_(HT, (.84 if int(t/.2) % 2 else 1.0)*(.96+.07*float(A_noise(t, z, 2, 79))))
    hwall("x", SY1-.2, SX0, SX1, SH, 2, 1, wingn)
    def sewin(t, zf, fl, L, w, z, fh):
        if z < .6 or fl > 1: return hw_(w, z, .8 if z < .6 else 1.04)
        bb = L/7; u = t % bb
        if .45 < u < bb-.45 and (.9 < zf < 3.3 if fl == 0 else .8 < zf < 2.9):
            v = (u-.45) % 1.25; return FRM if (v < .2 or zf < 1.1 or (fl == 0 and 2.5 < zf < 2.7)) else None
        return hw_(w, z, 1.03 if (u < .3 or u > bb-.2) else .88 if zf < .2 else .97)
    hwall("x", SY0, SX0, SX1, SH, 2, -1, sewin); hwall("y", SX1-.2, SY0, SY1, SH, 2, 1, W_(2, 3.5)); hwall("y", SX0, SY0, SY1, SH, 2, -1, W_(2, 3.5))
    hwall("x", LY0, LX0, LX1, LH, 1, -1, W_(1, 2.9, 1.6)); hwall("y", LX0, LY0, LY1, LH, 1, -1, W_(1, 3.0, 1.4)); hwall("y", LX1-.2, LY0, SY0, LH, 1, 1, lambda t, zf, fl, L, w, z, fh: hw_(w, z)); hwall("x", LY1-.2, LX0, SX0, LH, 1, 1, W_(1, 2.4, 1.2))
    # ---- 屋面：主体分北高南低两条（高差 0.6 m，分界 y≈-202.3），深灰油毡、水渍、补丁 [V07_t6；Google] ----
    def roof(x0, x1, y0, y1, h, col="#6b6763", par=.6, base=hw_):
        for i in range(HI(x0), HI(x1)):
            for j in range(HJ(y0), HJ(y1)):
                x, y = X0+(i+.5)*s2, Y0+(j+.5)*s2; f = .82+.30*float(A_noise(x, y, 4.0, 73))+.10*float(A_noise(x, y, .8, 74))
                if A_noise(x, y, 1.5, 75) > .86: f *= 1.25
                if abs((x-x0) % 6.0) < .2: f *= .86
                HF[(i, j, HK(h))] = q_(hexc(col), f); e = min(i-HI(x0), HI(x1)-1-i, j-HJ(y0), HJ(y1)-1-j)
                if e < 1:
                    for k in range(HK(h)+1, HK(h+par)+1): HF[(i, j, k)] = base(x+y, h+(k-HK(h))*.2, 1.06 if k == HK(h+par) else .98)
    roof(MX0, MX1, MY0, MY1, MH-.4); roof(TX0, TX1-.6, TY0, TY1, A_tH-.4, "#8a8782", .6, ht_); roof(SX0, SX1, SY0, SY1, SH-.4, "#8b8883"); roof(LX0, SX0, LY0, LY1, LH-.2, "#8f8c86", .3); roof(LX0, LX1, LY0, SY0, LH-.2, "#8f8c86", .3)
    hbox(MX0+3.0, MX1-1.2, -202.6, MY1-.8, MH-.2, MH+.3, lambda x, y, z: q_(hexc("#5f5c59"), (.85+.3*float(A_noise(x, y, 4, 76)))*(.7 if y < -202.4 else 1)))
    def cap(x, y, z, h=1.5, c="#eef0ee"): hbox(x-.3, x+.3, y-.3, y+.3, z, z+h, c); hbox(x-.5, x+.5, y-.5, y+.5, z+h, z+h+.2, c); hbox(x-.7, x+.7, y-.7, y+.7, z+h+.2, z+h+.4, c)       # 伞帽风机
    def fan(x, y, z): hbox(x-.7, x+.5, y-.4, y+.4, z+.2, z+1.3, "#8fc7c4"); hbox(x+.1, x+.5, y-.6, y-.4, z+.4, z+1.1, "#a9d8d4"); hbox(x-.9, x-.7, y-.2, y+.2, z+.4, z+.9, "#6ea6a4"); hbox(x-.7, x+.5, y-.4, y+.4, z, z+.2, "#5c6062")          # 青绿离心风机
    zr = MH-.2
    for x in (-347.9, -344.9, -342.7, -332.0): cap(x, -201.4, zr+.5)                       # 分界线上一排 4 个伞帽 [Google]
    for q, x in enumerate((-362.8, -360.4, -356.6, -354.6, -351.2, -349.2, -346.9, -344.6, -342.4, -337.8, -336.0, -334.0, -332.0, -329.8, -327.8, -325.6)):
        y = -209.4+(.7 if q % 3 == 1 else 0); cap(x, y+1.0, zr, 1.4); hbox(x-.3, x+.3, y-.6, y+.4, zr+.4, zr+1.0, "#7d3a34")
        if q % 3 != 2: fan(x+.6, y+2.8, zr)
        if q % 2 == 0: fan(x-.2, y+4.6, zr)
        hbox(x-.2, x+.2, MY0-.5, y-.4, zr+.8, zr+1.2, "#eceeec"); hbox(x-.2, x+.2, MY0-.6, MY0-.2, 3.2+(q*7 % 4)*3.2, zr+1.0, lambda xx, yy, zz: H3("#e8ebea") if zz % 2.4 > .2 else H3("#b9c0c0"))         # 翻檐口、贴墙白管 [V07_t6]
    for y0, y1 in ((-209.6, -206.6), (-200.6, -198.8), (-196.6, -195.2)): hbox(MX0+.8, MX0+1.4, y0, y1, zr, zr+1.3, "#e6e4dc")                                            # 西端一排排气座 [V07_t6]
    hbox(MX0+4, MX0+5.6, -205.2, -203.8, zr, zr+1.2, "#eceeec"); hbox(MX0+5.6, MX0+7, -204.8, -204.2, zr+.5, zr+1.0, "#dfe3e2"); cap(-341.6, -195.2, zr+.5, 1.0); fan(-338.8, -196.6, zr+.5)
    zt = A_tH-.2; cap(-315.2, -198.2, zt, 1.0); cap(-317.6, -207.2, zt, .9); cap(-317.6, -208.9, zt, .9); hbox(-315.6, -315.2, -209.6, -205.2, zt, zt+1.0, "#e6e8e6")               # 塔楼屋面 [Google]
    zs = SH-.2                                                                             # 东翼：H 形风管、数台风机、南檐一排翻檐白管 [Google]
    for x, y in ((-311.6, -216.4), (-300.0, -216.0), (-296.6, -217.0), (-293.6, -215.8)): fan(x, y, zs); cap(x+1.4, y+1.2, zs, 1.0)
    hbox(-306.8, -306.2, -217.8, -213.6, zs+.3, zs+.9, "#eceeec"); hbox(-309.6, -306.6, -215.4, -214.9, zs+.3, zs+.9, "#eceeec"); hbox(-302.6, -295.8, -208.2, -207.6, zs+.4, zs+.9, "#eceeec")
    for x in (-303.0, -298.8): cap(x, -209.8, zs, .8)
    for x in (-313.6, -311.2, -309.4, -307.6, -305.4, -303.4, -301.6, -299.8, -296.6, -294.6, -292.6): hbox(x-.2, x+.2, SY0-.5, SY0+1.0, zs+.7, zs+1.1, "#eceeec"); hbox(x-.2, x+.2, SY0-.6, SY0-.2, 4.8, zs+.9, "#e8ebea"); hbox(x-.4, x+.4, SY0+.8, SY0+1.6, zs, zs+1.2, "#eef0ee")
    for q in range(14):                                                                    # 主体南墙空调外机
        x = MX0+1.6+q*3.05; fl = (q*5+2) % 4; hbox(x+.9, x+1.7, MY0-.4, MY0, .9+fl*3.65-.1, .9+fl*3.65+.5, "#e4e6e3"); hbox(x+1.1, x+1.5, MY0-.6, MY0-.4, .9+fl*3.65, .9+fl*3.65+.4, "#7d8584")
    for x in (MX0+.4, MX0+22, MX1-.6): hbox(x, x+.2, MY0-.2, MY0, 0, MH-.4, "#b9bab4"); hbox(x, x+.2, MY1, MY1+.2, 0, MH-.4, "#b9bab4")
    fine_mesh(HF, .2, "化工楼")
    # 竖排金字：2–4 层高度，每字约 1.3 m、字距 3.3 m（系统行楷近似）
    W, H, pal, dat = A_PIC["hgl"]; ix = np.frombuffer(zlib.decompress(base64.b64decode(dat)), np.uint8).reshape(H, W); p0 = (np.frombuffer(bytes.fromhex(pal), np.uint8).reshape(-1, 3).sum(1) > 380)[ix]
    GL = {}; s5 = .025; i5 = int(round(HI(TX1-.2)*s2/s5))+8; jm = int(round((-198.5-Y0)/s5)); km = int(round((hz+13.4)/s5))
    for r, c in zip(*np.nonzero(p0)):
        g = tuple(v*(.9+.2*float(A_h(r//3, c//3))) for v in hexc("#b8893f"))+(0,)
        for a in range(3): GL[(i5+a, jm-W//2+c, km-1-r)] = g                                # 从东往西看，左=南，列向 +y
    fine_mesh(GL, .025, "化工楼_金字")
    # ---- 塔楼前车道（沥青、白边线、路缘、山墙脚草带）、停着的车、警示锥、摄像球机 [V1_t490] ----
    x0_, y0_ = -313.4, -206.8; nx_, ny_ = 152, 54; XC = (x0_+(np.arange(nx_)+.5)*.2)[:, None]*np.ones((1, ny_)); YC = (y0_+(np.arange(ny_)+.5)*.2)[None, :]*np.ones((nx_, 1)); n1 = A_h(np.floor(XC*5), np.floor(YC*5), 1); n2 = A_noise(XC, YC, 3, 2)
    c_ = A_c("#6b6e72")[None, None, :]*(.92+.10*n1+.10*n2)[..., None]; l_ = np.zeros((nx_, ny_)); m = (YC < -205.4) & (XC > -312); c_[m] = A_c("#5f8a3c")*(.85+.3*n1[m])[:, None]; l_[m] = .1
    m = (YC >= -205.4) & (YC < -205.2) & (XC > -312); c_[m] = A_c("#b7b3a8"); l_[m] = .15; m = (YC > -196.6); c_[m] = A_c("#b7b3a8"); l_[m] = .15; m = (np.abs(YC+204.9) < .11) & (XC > -300); c_[m] = A_c("#dcdcd6")
    v_, k_ = A_field(x0_, y0_, .2, c_, l_, (XC > TX1) & (XC < -283.2)); A_mesh("化工楼_车道", v_, k_, [A_MROAD])
    GY = {}
    for x, y, a, c in ((-309.4, -203.6, 180, "#5a4a3e"), (-309.2, -201.0, 180, "#f2f3f3"), (-336.0, -216.6, 90, None), (-332.6, -216.8, 90, "#2b2e33"), (-329.2, -216.5, 90, "#d8dadb")): car(GY, x, y, a, c)
    for y in (-203.4, -200.8, -198.4):
        z = ground_top(-291.5, y)
        for k, (w, c) in enumerate(((.6, "#25272a"), (.4, "#d8452a"), (.4, "#e9e7df"), (.2, "#d8452a"), (.2, "#25272a"))): kbox(GY, -291.5, y, z+k*.2, w, w, .2, 0, c)
    kbox(GY, SX1-.4, SY1+.4, hz+5.0, .4, .6, .2, 0, "#e6e8e6"); kbox(GY, SX1-.4, SY1+.7, hz+4.6, .4, .4, .4, 0, "#dfe2e2")
    for x in range(-362, -322, 3): hedge(GY, x, -213.6, x+2.2, -213.6, .9, .6)
    for q in range(9): bike(GY, -324.6+(q % 2)*.2, -213.0-q*.55, 0)
    for x, y, a in ((-344.4, -214.6, 90), (-343.6, -215.2, 90), (-303, -203.4, 180), (-302.3, -202.6, 180)): person(GY, x, y, a)
    fine_mesh(GY, .2, "化工楼_院子")
    # ======================= 门北沿街一层铺面：白墙红字“自动化…” [V07_t6 左缘；Google 上 x -376.5…-369.8 的窄条屋面] =======================
    if X0 < -380:
        HF = {}; hz_ = hz; hz = ground_top(-377.5, -205); white = lambda h: (lambda t, zf, fl, L, w, z, fh: H3(h))
        hwall("y", -376.6, -213.6, -193.0, 3.9, 1, -1, lambda t, zf, fl, L, w, z, fh: (H3("#5a6266") if (t % 3.4) < .3 or z > 2.5 else None) if .2 < z < 2.7 else H3("#efece4"))
        hwall("x", -213.6, -376.6, -369.6, 3.9, 1, -1, white("#e6e2d8")); hwall("x", -193.2, -376.6, -369.6, 3.9, 1, 1, white("#e6e2d8")); hwall("y", -369.8, -213.6, -193.0, 3.9, 1, 1, white("#dcd6c8"))
        for q in range(6): hbox(-377.2, -376.6, -213.2+q*3.4, -210.2+q*3.4, 2.7, 3.1, ("#c9332c", "#2f86b8", "#c9332c", "#d8d4c6", "#c9332c", "#2f86b8")[q])
        for i in range(HI(-376.6), HI(-369.6)):
            for j in range(HJ(-213.6), HJ(-193.0)): HF[(i, j, HK(3.5))] = q_(hexc("#9b8468"), .85+.3*float(A_noise(i*.2, j*.2, 2.0, 81)))
        fine_mesh(HF, .2, "门北沿街平房"); A_PV, A_PC_ = [], []; A_pic("zdh", -376.72, -203.4, hz+2.95, 180, 4.2); A_mesh("门北沿街平房_字", np.concatenate(A_PV), np.concatenate(A_PC_), [A_MPIC])
if PHASE == "fine" and Y0 < -262 and X1 > -300 and X0 < -300:
    # ======================= 南侧校界围墙：约 2.4 m 高灰水泥墙，墙头横杆，墙前高灌木 [V05_t11.5–t12.25] =======================
    WL_ = {}; s2 = .2; xw = max(-366.0, X0+1)
    while xw < -291.0:
        g = ground_top(xw, -256.9); i = int(math.floor((xw-X0)/s2)); j = int(math.floor((-256.9-Y0)/s2)); k0 = int(round(g/s2)); post = (i+int(round(X0/s2))) % 15 == 0
        for k in range(-1, 12): f = .86+.22*float(A_noise(xw, k*.2, 1.6, 91)); WL_[(i, j, k0+k)] = tuple(c*f for c in hexc("#b0aa9d" if not post else "#c2bcae"))+(0,)
        for k in ((12, 13, 14, 15) if post else (13, 15)): WL_[(i, j, k0+k)] = H3("#5b6266")
        h_ = 1.0+2.0*float(A_noise(xw, 3.0, 2.6, 92))
        for b in range(1, 6):
            for k in range(0, int(h_/s2*(1-.09*b))):
                r_ = float(A_h(i+int(round(X0/s2)), b, k, 9))
                if r_ > .30: v = .65+.6*r_*(.5+.5*k*s2/h_); WL_[(i, j+b, k0+k)] = (.085*v, .30*v, .055*v, 0)
        xw += s2
    fine_mesh(WL_, .2, "南侧校界围墙")
    XC = (-366+(np.arange(425)+.5)*.2)[:, None]*np.ones((1, 30)); YC = (-263.4+(np.arange(30)+.5)*.2)[None, :]*np.ones((425, 1)); c_ = A_c("#8b8a86")[None, None, :]*(.88+.12*A_h(np.floor(XC*5), np.floor(YC*5), 1)+.14*A_noise(XC, YC, 3, 2))[..., None]
    v_, k_ = A_field(-366, -263.4, .2, c_, np.zeros(XC.shape), (XC > X0+1) & (YC < -257.4) & (XC < -281)); A_mesh("校外巷子", v_, k_, [A_MROAD])       # 围墙与综合体之间的巷子 [V07_t6]
    # ======================= 校外商业综合体（约 16 层，教学区素材 西立面_仰角_右侧高层、U1_t177）：淡化，只做体块、层线、窗格，不做招牌、LED 屏 =======================
    # 屋顶在 Google 上 x -342…-273、y -268…-298，按楼高 50 m 改正 → 楼脚 x -350…-281、y -293.5…-263.5。不投影：V05 里大道是亮的。
    if Y0 < -296 and X0 < -352:
        TW = {}
        def ttop(x, y):                                                       # 三座塔楼前后错开、高低不一，中间深凹缝；东北侧是裙楼 [V02_t22.5、t51；西立面_仰角_右侧高层]
            for x0, x1, y1, h in ((-350.0, -328.0, -268.5, 46.5), (-325.0, -304.0, -271.5, 52.0), (-301.0, -281.0, -268.5, 48.5)):
                if x0 <= x < x1 and y < y1: return h+(2.5 if x0+7 < x < x1-7 and -286 < y < y1-7 else 0)
            return 43.0 if y < -276.0 else 15.5
        def twall(x, y, z, nrm):
            ew = abs(nrm[0]) > abs(nrm[1]); t = y+293.5 if ew else x+350.0
            if z < 15.5:                                                       # 裙楼：深灰穿孔板 + 玻璃
                if .9 < z % 5.0 < 3.6 and .5 < t % 6.0 < 5.2: return (.20, .30, .36, 1) if (t % 6.0) % 1.5 > .25 else H3("#6d7276")
                return H3("#70716f") if (int(t*2)+int(z*2)) % 2 else H3("#7a7b79")
            top = 42.5 if z < 43 else 45.0
            if z > 46.0 and (z % 3.1) > 2.2: return H3("#c9b98f")
            zf = (z-15.5) % 3.1; u = t % 7.5
            if u < .5 or 4.0 <= u < 4.5: return H3("#a79f92")                  # 通高窄壁柱，窗带因此竖向连起来
            if u >= 6.5: return H3("#7f7b75")                                  # 竖向凹槽
            if .5 <= u < 4.0: return ((.26, .38, .47, 1) if (u-.5) % 1.5 >= .3 else H3("#dcdad4")) if .4 < zf < 2.7 else H3("#b8b0a2")
            return (.24, .35, .43, 1) if .8 < zf < 2.4 else H3("#b0a89b")
        fine_building(TW, [[(-350.0, -293.5), (-281.0, -293.5), (-281.0, -263.5), (-350.0, -263.5)]], .5, ttop, twall, lambda x, y: H3("#97938b"), parapet=H3("#c4b48e"))
        _o = fine_mesh(TW, .5, "校外综合体")
        if _o: _o.name = "方块_校外综合体"; _o.visible_shadow = False
