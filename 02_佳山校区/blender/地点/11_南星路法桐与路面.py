# -*- coding: utf-8 -*-
"""A 区之二：南星路（梧桐大道）——逐棵不同的法桐、按树影画出的光斑路面、绿篱路缘、标线、灯杆道旗、行人。
依据：V05_t6…t12.25（株位、断面、标线、牌子逐项反算）、网友实拍02 与 V04_t0–t2（东段，镜头朝西：水杉棕榈紧贴绿篱）、官网梧桐节照片（东段南侧毛石矮挡墙和草坡）、Google z20。
光影做法：树冠、树干、绿带都不投实时影；用树冠体素沿太阳方向求透光率，直接画进路面（光斑）、叶色、树皮和小品的颜色里，树下明亮通透、不会成黑洞。"""
if PHASE == "fine" and X1 > -366 and X0 < -46 and Y0 < -256 and Y1 > -228:
    A_x0, A_x1 = -372.0, -44.0
    # ======================= 株位 =======================
    A_TN = [-356.8, -350.9, -344.6]+[-337.3+7.25*q for q in range(41)]             # 北排：前几棵按 V05_t7.5/t9.5/t11.5 反算，往东按 7.25 m
    A_TS = [-357.0, -344.0, -336.8]+[-329.5+7.25*q for q in range(40)]             # 南排：-350 处是斑马线，绿带断开
    A_GN = [(-289.0, -274.5), (-211.5, -204.5), (-165.0, -156.6)]                  # 绿带缺口：教一南路口、建工楼西路口、建工楼院口 [Google]
    A_GS = [(-291.0, -274.5), (-211.5, -204.5), (-168.6, -151.2)]                  # 南侧：同上 + 主楼广场入口（黄网格）
    _ing = lambda x, G_, m=0.0: any(a-m < x < b+m for a, b in G_)
    # 镜头通道：航线左右 1.9 m、上下 1.6 m 内不留任何枝叶
    A_CAM = np.array([f_[:3] for f_ in RF[0:560:2]]) if RF else np.zeros((0, 3))
    def A_cam_near(x, y, z, r=1.9, rz=1.6):
        x, y, z = np.asarray(x), np.asarray(y), np.asarray(z); out = np.zeros(x.shape, bool)
        for cx, cy, cz in A_CAM: out |= ((x-cx)**2+(y-cy)**2 < r*r) & (np.abs(z-cz) < rz)
        return out
    trees_ = []
    for sg, xs_, G_ in ((1, A_TN, A_GN), (-1, A_TS, A_GS)):
        for q, x in enumerate(xs_):
            if x > -46 or _ing(x, G_, 1.0): continue
            if sg < 0 and -186.5 < x < -168: continue                               # 航线在这里斜穿南排树列（帧 430–470），让开；实际缺口只到 x=-168
            rs = np.random.RandomState(1000+q*2+(sg < 0)); x = x+(rs.uniform(-.45, .45) if q > 2 else 0); y = A_RY+(4.45 if sg > 0 else -4.65)+rs.uniform(-.18, .18)
            trees_.append((x, y, sg, 1000+q*2+(sg < 0)))
    # ======================= 树干与大枝：0.1 米体素 =======================
    A_ZB = 15.0; ws = 0.1; wy0 = -256.0; WD = np.zeros((int(round((A_x1-A_x0)/ws)), int(round(28/ws)), int(round(17.6/ws))), np.uint8)        # 0 空 1 刷白 2 下部树皮 3 上部树皮 4 瘤疤
    def tube(p0, p1, r0, r1, kind):
        p0, p1 = np.array(p0, float), np.array(p1, float); R = max(r0, r1)+.25; lo = np.minimum(p0, p1)-R; hi = np.maximum(p0, p1)+R; org = np.array((A_x0, wy0, A_ZB))
        a = np.clip(np.floor((lo-org)/ws).astype(int), 0, None); b = np.minimum(np.ceil((hi-org)/ws).astype(int), WD.shape)
        if (b <= a).any(): return
        G3 = np.stack(np.meshgrid(*[(np.arange(a[q], b[q])+.5)*ws+org[q] for q in range(3)], indexing="ij"), -1); v = p1-p0; t = np.clip(((G3-p0)@v)/max(v@v, 1e-6), 0, 1); d = np.linalg.norm(G3-(p0+t[..., None]*v), axis=-1)
        m = d <= np.maximum(r0+(r1-r0)*t, .075); w = WD[a[0]:b[0], a[1]:b[1], a[2]:b[2]]; w[m & ((w == 0) | (kind == 4))] = kind
    BL = []                                                                          # 叶团 (x, y, z, 水平半径, 竖直半径)
    for x, y, sg, sd_ in trees_:
        rs = np.random.RandomState(sd_); g = float(A_S(x, y)); U = rs.uniform; hf = U(2.0, 2.7); r = U(.36, .47); top = np.array((x+U(-.25, .25), y+U(-.15, .22)*sg, g+hf))
        tube((x, y, g-.4), (x, y, g+.35), r*1.28, r*1.05, 1); mid = (np.array((x, y, g+1.15))+(top-np.array((x, y, g)))*.35*np.array((1, 1, 0))); tube((x, y, g+.3), mid, r*1.05, r, 1); tube(mid, top, r, r*.92, 2)
        for q in range(rs.randint(1, 4)): a = U(0, 6.28); tube(top-np.array((0, 0, U(.2, 1.1)))+.8*r*np.array((math.cos(a), math.sin(a), 0)), top-np.array((0, 0, U(.2, 1.1)))+r*np.array((math.cos(a), math.sin(a), 0)), .13, .11, 4)       # 截枝留下的疤瘤
        n = rs.choice((3, 4, 4, 5)); base = -sg*math.pi/2                              # 朝路中的方位
        azs = [base+U(-.75, .75), base+math.pi+U(-.6, .6)]; azs += [base+(math.pi/2 if q % 2 else -math.pi/2)+U(-.55, .55) for q in range(n-2)]
        tips = []
        for q, az in enumerate(azs):
            inward = q == 0; p = top.copy(); L = U(7.0, 9.5) if q < 3 else U(5, 7.5); rr = U(.21, .30)*(1.0 if q < 3 else .8); el = math.radians(U(38, 58)); s_ = 0.0; fk = U(2.2, 3.8); forked = 0; k4 = U(1.2, 2.2); st = .55
            while s_ < L:
                z_ = p[2]-g; d_ = abs(p[1]+(-A_RY))
                tgt = math.radians(74 if s_ < L*.6 else (38 if inward else 58)); el += (tgt-el)*.22+U(-.07, .07); az += U(-.10, .10); e_ = el
                if d_ < 3.3 and z_ < 6.6: e_ = max(el, math.radians(82))                # 车道上空 6.5 m 以下不伸枝
                p2 = p+st*np.array((math.cos(az)*math.cos(e_), math.sin(az)*math.cos(e_), math.sin(e_))); r1 = rr*(1-.72*(s_+st)/L)
                tube(p, p2, rr*(1-.72*s_/L), r1, 2 if z_ < 4.4 else 3)
                if s_ < k4 <= s_+st: tube(p2-.02, p2+.02, r1*1.42, r1*1.42, 4)                # 截顶后的瘤状疙瘩
                if forked < 2 and s_ > fk:
                    forked += 1; fk += U(1.2, 2.4); a2 = az+rs.choice((-1, 1))*U(.6, 1.2); p3 = p2.copy(); r2 = r1*.74; e2 = math.radians(U(45, 66))
                    for t in range(rs.randint(5, 9)):
                        dd = abs(p3[1]-A_RY); e3 = max(e2, math.radians(80)) if dd < 3.2 and p3[2]-g < 6.6 else e2; p4 = p3+.6*np.array((math.cos(a2)*math.cos(e3), math.sin(a2)*math.cos(e3), math.sin(e3))); tube(p3, p4, r2, r2*.86, 3); p3 = p4; r2 *= .86; a2 += U(-.2, .2)
                    tips.append((p3, .85))
                if z_ > 5.2 and rs.rand() < .33: BL.append((p2[0]+U(-.8, .8), p2[1]+U(-.8, .8), p2[2]+U(-.2, .9), U(1.0, 1.7), U(.7, 1.1)))
                p = p2; s_ += st
            tips.append((p, 1.0))
        for p, w in tips: BL.append((p[0], p[1], min(p[2], g+12.2)+.3, U(1.7, 2.5)*w, U(1.1, 1.7)*w)); BL.append((p[0]+U(-1.4, 1.4), p[1]+U(-1.2, 1.2), min(p[2], g+12.2)+U(-1.2, .6), U(1.0, 1.6), U(.7, 1.1)))
        for q in range(2): BL.append((x+U(-2.2, 2.2), A_RY+sg*U(-.3, 2.4), g+U(8.3, 10.6), U(1.6, 2.4), U(.9, 1.4)))                           # 路中上方合拢的拱
        pt_ = max(tips, key=lambda q: q[0][2])[0]; BL.append((pt_[0], pt_[1], min(pt_[2], g+12.2)+U(.9, 1.6), U(1.7, 2.5), U(1.1, 1.7)))                                     # 冠顶叶团坐在最高的枝梢上
        for q in range(rs.randint(1, 4)): BL.append((x+U(-2.6, 2.6), y+sg*U(1.2, 3.8), g+U(4.3, 6.4), U(.8, 1.4), U(.6, 1.0)))                    # 辅道一侧低垂的叶团
        for q in range(rs.randint(1, 3)): BL.append((x+U(-2.4, 2.4), y-sg*U(.3, 1.5), g+U(4.9, 6.6), U(.7, 1.15), U(.5, .85)))                    # 靠路一侧低垂的叶团 [V05_t7、t8.5]
        if rs.rand() < .25: BL.append((top[0]+U(-.5, .5), top[1]+U(-.3, .5)*sg, top[2]+U(-.1, .7), U(.6, .85), U(.5, .7)))                        # 分叉处的萌条
    # ======================= 树冠：0.25 米体素（上层 0.5 米），噪声掏出叶缝 =======================
    ls = 0.25; ly0 = -256.0; NL = (int(round((A_x1-A_x0)/ls)), int(round(28/ls)), 74); FD = np.zeros(NL, np.float32)
    for cx, cy, cz, rh, rv in BL:
        c = (np.array((cx-A_x0, cy-ly0, cz-A_ZB))/ls); R = np.array((rh, rh, rv))/ls; a = np.maximum(np.floor(c-R*1.2).astype(int), 0); b = np.minimum(np.ceil(c+R*1.2).astype(int)+1, NL)
        if (b <= a).any(): continue
        g3 = [((np.arange(a[q], b[q])+.5-c[q])/R[q])**2 for q in range(3)]; Q = 1-(g3[0][:, None, None]+g3[1][None, :, None]+g3[2][None, None, :]); w = FD[a[0]:b[0], a[1]:b[1], a[2]:b[2]]; np.maximum(w, np.where((Q < 0) & (w < 0), np.maximum(Q, w), Q) if False else Q, out=w, where=(Q > -.5) & ((w == 0) | (Q > w)))
    def noise3(sh, L, seed):
        r_ = np.random.RandomState(seed); A_ = r_.rand(*[int(math.ceil(n_*ls/L))+2 for n_ in sh]).astype(np.float32)
        for ax in range(3): u = np.arange(sh[ax])*ls/L; i = u.astype(int); f = (u-i).astype(np.float32); f = f*f*(3-2*f); f = f.reshape([-1 if q == ax else 1 for q in range(3)]); A_ = np.take(A_, i, ax)*(1-f)+np.take(A_, i+1, ax)*f
        return A_
    N1 = noise3(NL, 1.15, 21); N2 = noise3(NL, .55, 22); OC = (FD > .06+1.14*(.62*N1+.38*N2)**1.25) & (FD > 0); _r = np.random.RandomState(8).rand(*NL); OC |= (FD > -.35) & (FD != 0) & (_r > .955); del N2, FD, _r      # 边缘散叶
    OC &= np.random.RandomState(9).rand(*NL) > .10
    lx = A_x0+(np.arange(NL[0])+.5)*ls; lyy = ly0+(np.arange(NL[1])+.5)*ls; lz = A_ZB+(np.arange(NL[2])+.5)*ls; gl = A_S(lx, A_RY+0*lx)                # 各断面路面高
    ZR = lz[None, None, :]-gl[:, None, None]; dd = np.abs(lyy-A_RY)[None, :, None]
    OC &= ~((dd < 2.7) & (ZR < 6.7)) & ~((dd < 3.5) & (ZR < 5.0)) & (ZR > 2.2) & (lx > A_XB+2.2)[:, None, None]
    for cx, cy, cz in A_CAM[(A_CAM[:, 0] > -215)]:                                    # 进广场的斜穿段
        i0, i1 = [int((cx+q-A_x0)/ls) for q in (-2.2, 2.2)]; j0, j1 = [int((cy+q-ly0)/ls) for q in (-2.2, 2.2)]; k0, k1 = int((cz-1.9-A_ZB)/ls), int((cz+2.6-A_ZB)/ls)
        if j1 > 0: OC[max(i0, 0):i1, max(j0, 0):j1, max(k0, 0):k1] = False
    for cx, cy, cz in A_CAM: 
        i, j, k = [(np.array((q0-1.9, q0+1.9))-o)/ws for q0, o in ((cx, A_x0), (cy, wy0), (cz, A_ZB))]; i, j, k = i.astype(int), j.astype(int), k.astype(int)
        if j[1] > 0: WD[max(i[0], 0):max(i[1], 0), max(j[0], 0):j[1], max(k[0], 0):k[1]] = 0
    _p = np.pad(OC, 1).astype(np.int8); OC &= (_p[2:, 1:-1, 1:-1]+_p[:-2, 1:-1, 1:-1]+_p[1:-1, 2:, 1:-1]+_p[1:-1, :-2, 1:-1]+_p[1:-1, 1:-1, 2:]+_p[1:-1, 1:-1, :-2]) >= 2; del _p                # 去掉孤零零的叶块
    # ======================= 透光率：沿太阳方向累计叶量 =======================
    O5 = OC.reshape(NL[0]//2, 2, NL[1]//2, 2, NL[2]//2, 2).mean((1, 3, 5)).astype(np.float32)
    def A_light(x, y, z, step=.5, dist=18.0, start=.5, k=.95):
        """任一点朝太阳方向的透光率 0..1（只算法桐树冠）。"""
        x, y, z = [np.asarray(q, np.float32) for q in (x, y, z)]; tau = np.zeros(x.shape, np.float32)
        for q in range(int(dist/step)):
            t = start+q*step; i = np.floor((x+A_SUN[0]*t-A_x0)*2).astype(int); j = np.floor((y+A_SUN[1]*t-ly0)*2).astype(int); kk = np.floor((z+A_SUN[2]*t-A_ZB)*2).astype(int)
            ok = (i >= 0) & (i < O5.shape[0]) & (j >= 0) & (j < O5.shape[1]) & (kk >= 0) & (kk < O5.shape[2]); tau += np.where(ok, O5[np.clip(i, 0, O5.shape[0]-1), np.clip(j, 0, O5.shape[1]-1), np.clip(kk, 0, O5.shape[2]-1)], 0)*step
        return np.exp(-k*tau)
    def A_tint(D, s, lo=.66, hi=1.10):
        """把树荫/光斑乘进一个细格字典。"""
        if not D: return D
        K = np.array(list(D.keys()), np.float64); T_ = A_light(X0+(K[:, 0]+.5)*s, Y0+(K[:, 1]+.5)*s, (K[:, 2]+.5)*s); f = lo+(hi-lo)*np.clip((T_-.10)/.4, 0, 1)
        for key, q in zip(list(D.keys()), f): c = D[key]; D[key] = (min(1, c[0]*q), min(1, c[1]*q), min(1, c[2]*q), c[3])
        return D
    # ---- 叶 ----
    LIT, MID, SHD_ = np.array((.26, .56, .032)), np.array((.12, .375, .028)), np.array((.050, .215, .030))
    def leafcol(s, org, big):
        def f(i, j, k):
            x, y, z = org[0]+(i+.5)*s, org[1]+(j+.5)*s, org[2]+(k+.5)*s; T_ = A_light(x, y, z, .5, 6.0, .45, 1.0); r1 = A_h(np.floor(x*4), np.floor(y*4), np.floor(z*4)); n_ = A_noise(x+z*.7, y-z*.4, 1.6, 31); n3_ = A_noise(x, y, 8.0, 33)
            t = np.clip(T_*(.64 if big else 1.1)+.26*(n_-.5)+.18*(r1-.5), 0, 1)[:, None]; c = np.where(t < .5, SHD_+(MID-SHD_)*(t*2), MID+(LIT-MID)*(t*2-1)); c = c*(.86+.28*r1)[:, None]; c[:, 0] *= .82+.36*n3_; return c
        return f
    UPF = (.93, .93, .90, .93, .64, 1.18)                                               # 朝下的面略提亮（太阳透过叶子），朝上的面压一点，俯瞰时不发荧光黄
    LODK = np.floor((gl+10.6-A_ZB)/.5).astype(int); K2 = np.arange(NL[2]//2)[None, None, :] >= LODK[::2][:, None, None]                                     # 路面以上 10.6 m 起用 0.5 米格
    xi = (lx > X0+1) & (lx < X1-1); OC &= xi[:, None, None]
    fine_ = OC & ~np.repeat(np.repeat(np.repeat(K2 & np.ones((NL[0]//2, NL[1]//2, 1), bool), 2, 0), 2, 1), 2, 2)
    big_ = (OC.reshape(NL[0]//2, 2, NL[1]//2, 2, NL[2]//2, 2).mean((1, 3, 5)) >= .42) & K2
    v_, c_ = A_vox(fine_, (A_x0, ly0, A_ZB), ls, leafcol(ls, (A_x0, ly0, A_ZB), 0), UPF); print("[A区] 近层叶面", len(v_)); A_mesh("南星路_法桐叶近", v_, c_, [A_MLEAF], shadow=False)
    v_, c_ = A_vox(big_, (A_x0, ly0, A_ZB), .5, leafcol(.5, (A_x0, ly0, A_ZB), 1), UPF); print("[A区] 上层叶面", len(v_)); A_mesh("南星路_法桐叶上", v_, c_, [A_MLEAF5], shadow=False)
    # ---- 树皮：橄榄灰褐、间浅米色剥落斑；上部浅些、光滑；根部刷白约 1.15 m [教学区素材 W_t32、W_t34；V05_t9] ----
    BK = np.array([A_c(h) for h in ("#b9ae8c", "#a59a78", "#8f8564", "#9fa07c", "#d2cbae", "#7a6f55")]); BU = np.array([A_c(h) for h in ("#cdc6a8", "#bab291", "#a49c7c", "#dcd6c0")])
    def barkcol(i, j, k):
        x, y, z = A_x0+(i+.5)*ws, wy0+(j+.5)*ws, A_ZB+(k+.5)*ws; kd = WD[i, j, k]; a = A_noise(x*2+y*2, z*1.1, .8, 41); b = A_noise(x*3+y*2, z*2.0, .7, 42); r1 = A_h(i, j, k, 43)
        c = BK[np.clip((a*.55+b*.45)*6, 0, 5).astype(int)]; u = BU[np.clip((a*.6+b*.4)*4, 0, 3).astype(int)]; c = np.where((kd == 3)[:, None], u, c)
        c = np.where((kd == 4)[:, None], A_c("#85785a")*(.75+.45*a)[:, None], c); wh = (kd == 1) & (r1 > .05) & (a > .08); c = np.where(wh[:, None], A_c("#f0ede2"), c); T_ = A_light(x, y, z, .5, 16, .6)
        return c*(.93+.14*r1)[:, None]*(.70+.42*np.clip((T_-.08)/.4, 0, 1))[:, None]
    WD[~((A_x0+(np.arange(WD.shape[0])+.5)*ws > X0+1) & (A_x0+(np.arange(WD.shape[0])+.5)*ws < X1-1))] = 0
    v_, c_ = A_vox(WD > 0, (A_x0, wy0, A_ZB), ws, barkcol); print("[A区] 法桐", len(trees_), "棵；干枝面", len(v_)); A_mesh("南星路_法桐干枝", v_, c_, [A_MBARK], shadow=False)
    # ======================= 地面：0.2 米高度场 =======================
    hx0, hy0 = -366.0, -258.0; nx, ny = 1600, 160; xs_ = hx0+(np.arange(nx)+.5)*.2; ys_ = hy0+(np.arange(ny)+.5)*.2; XC = xs_[:, None]*np.ones((1, ny)); YC = ys_[None, :]*np.ones((nx, 1)); d = YC-A_RY; ad = np.abs(d)
    n1 = A_h(np.floor(XC*5), np.floor(YC*5), 1); n2 = A_noise(XC, YC, 3.0, 2); n3 = A_noise(XC, YC, .8, 3); n4 = A_noise(XC, YC, 9.0, 4); col = np.zeros((nx, ny, 3)); lift = np.zeros((nx, ny)); msk = np.zeros((nx, ny), bool)
    def pt(m, h, amp=.09, big=.10): col[m] = A_c(h)[None, :]*(1+amp*(n1[m]-.5)+big*(n2[m]-.5)+.07*(n3[m]-.5))[:, None]; msk[m] = True
    def grass(m, h=("#5e9c3c", "#74b549", "#88c653"), tuft=.06):
        a = np.clip(n2*.5+n3*.3+n1*.35-.05, 0, .999)*3; ii_ = a.astype(int)[m]; col[m] = np.array([A_c(q) for q in h])[ii_]*(.92+.16*n1[m])[:, None]; msk[m] = True; lift[m] = np.maximum(lift[m], tuft*np.round(n1[m]*2)/2*(n3[m] > .35))
    def seg(G_, xa, xb): 
        out = []; 
        for a, b in sorted(G_)+[(xb, xb)]:
            if a > xa: out.append((xa, min(a, xb)))
            xa = max(xa, b)
        return out
    def strip(G_, sg, r_, off, xa=-361.0, xb=-46.0):                                      # 胶囊形绿带：两端半圆
        m = np.zeros((nx, ny), bool)
        for a, b in seg(G_, xa, xb): ex = np.maximum(0, np.maximum(a+1.25-XC, XC-(b-1.25))); m |= np.hypot(ex, d-sg*(4.3+off)) < r_
        return m
    in_n, in_s = [np.zeros((nx, ny), bool) for q in (0, 1)]
    # 沥青：主车道 6.1 m + 两侧辅道；旧沥青中灰带深色补丁、浅色磨损 [V05_t7.5–t12]
    pt((ad < 3.3), "#696d71", .10, .16); pt((d > 3.0) & (d < 10.2) & (XC < -156.6), "#6f7377", .10, .16); pt((d < -3.0) & (d > -9.95) & (XC < -168), "#6f7377", .10, .16)
    pt((d < -3) & (d > -9.3) & (XC > -169) & (XC < -151), "#85888a", .1, .1)
    for (ax0, ax1, ay0, ay1) in ((-349, -341, .3, 2.6), (-331.5, -327, -2.2, -.4), (-306, -299, .2, 2.4), (-262, -256, -2.4, .4), (-243, -238, 1.0, 2.6), (-224, -215, -2.6, -.6), (-196, -190, .3, 2.7)): pt((XC > ax0) & (XC < ax1) & (d > ay0) & (d < ay1) & (n3 > .22), "#5b5f63", .1, .1)
    m = (ad < 3.0) & (np.abs(ad-1.5) < .45); col[m] *= 1.05                                 # 车辙略浅
    pt((XC < -361) & (ad < 10.2), "#74787b", .10, .22); m = (XC < -362) & (ad < 9) & (n2 > .72); pt(m, "#a3a39e", .1, .1)                                    # 门内喇叭口：修补痕迹
    pt((XC > -290.5) & (XC < -275) & (d <= -9.9) & (d > -11.6), "#a7a297", .1, .1)
    # 绿带：灰路缘石 → 裸土落叶 → 绿篱
    for sg, G_ in ((1, A_GN), (-1, A_GS)):
        k_ = strip(G_, sg, 1.25, 0); s2 = strip(G_, sg, 1.04, 0); pt(k_, "#bcb8ad", .12, .06); lift[k_] = .15; col[k_ & (np.mod(XC, 1.0) < .2)] *= .86
        lit_ = s2; pt(lit_, "#8a6a49", .35, .2); lift[lit_] = .12; m = lit_ & (n1 > .80); col[m] = A_c("#c08a48"); m = lit_ & (n1 < .13); col[m] = A_c("#6d8a3c")
        h_ = strip(G_, sg, .84, .13*sg*sg if sg > 0 else -(-.13)) if False else (np.hypot(0, d-sg*4.42) < .84) & strip(G_, sg, 1.0, .1)
        h_ &= ~((np.abs(XC+350.0) < 1.9)) if sg < 0 else ~((np.abs(XC+350.0) < .5))
        hh_ = .52+.2*np.round(n3*1.1+n1*.5); a = np.clip((n1*.6+n3*.5)*4-.3, 0, 3.99).astype(int); col[h_] = np.array([A_c(q) for q in ("#2f7a2c", "#3c8f33", "#4aa23a", "#62b646")])[a[h_]]; lift[h_] = hh_[h_]
    pt(((np.abs(XC+350.0) < 1.7) & (d < -3.1) & (d > -5.5)), "#b5b0a5", .08, .05); lift[(np.abs(XC+350.0) < 1.7) & (d < -3.1) & (d > -5.5)] = .12                       # 南侧斑马线头的石板 [V05_t11.5]
    # 辅道外缘石、外侧草地
    WN = (XC < -156.6) & ~((XC > -281.8) & (XC < -274.6)) & ~((XC > -210.6) & (XC < -205.6)) & ~((XC > -164.6) & (XC < -157)); m = (d >= 10.2) & (d < 10.45) & WN; pt(m, "#b7b3a8"); lift[m] = .15
    m = (d >= 10.45) & (XC < -291) & (d < 14.0); grass(m); lift[m] += .08; m = (d >= 14.0) & (XC < -291); grass(m, ("#4f8c36", "#66a742", "#7dbb4d")); lift[m] += .08
    m = (d >= 10.45) & (XC >= -291) & WN & (d < 13.0); grass(m, ("#497f35", "#5c983c", "#73ae47")); lift[m] += .06; q = m & (n1 > .9); col[q] = A_c("#a97b45")                    # 香樟林边缘
    WS = (XC < -168.2) & ~((XC > -290.6) & (XC < -275)) & ~((XC > -211) & (XC < -168.2)) & ~((XC > -168.8) & (XC < -151)); m = (d <= -9.95) & (d > -10.2) & WS; pt(m, "#b7b3a8"); lift[m] = .15
    m = (d <= -10.2) & (XC < -290.6) & (YC > -256.6); grass(m); lift[m] += .08; m = (d <= -10.2) & (XC >= -275) & WS & (d > -12.6) & (XC < -211); grass(m, ("#497f35", "#5c983c", "#73ae47")); lift[m] += .06
    # 东段（x>-156）：北侧绿篱外是草地和一条红砖步道，再往北是水杉棕榈林 [教学区素材 W_t32、t34]；南侧从广场台阶起就是毛石矮挡墙 + 草坡 [W_t32、t34；网友实拍02、V04_t0、官网梧桐节 南星路_2/梧桐大道_3]
    m = (XC >= -156.6) & (d >= 5.35) & (d < 12.0) & (XC < -49); grass(m, ("#58813a", "#669a3f", "#7bb04b"), .05); lift[m] += .06; q = m & (n1 > .84); col[q] = A_c("#8a6440")
    m = (XC >= -156.6) & (d >= 6.9) & (d < 8.5) & (XC < -49); br = (np.floor(XC*2.5)+np.floor(YC*5)) % 2 == 0; pt(m & br, "#a8705a", .2, .15); pt(m & ~br, "#955f4d", .2, .15); lift[m] = .06          # 红砖步道 [W_t32]
    m = (XC >= -156.6) & (((d >= 6.7) & (d < 6.9)) | ((d >= 8.5) & (d < 8.7))) & (XC < -49); pt(m, "#a9a59a"); lift[m] = .12
    wt = np.clip((-60-XC)/14, 0, 1)*np.clip((XC+151)/2, 0, 1); hw = .35+.45*np.clip((XC+140)/30, 0, 1)*wt
    m = (XC >= -150.6) & (XC < -56) & (d <= -5.9) & (d > -14.4); grass(m, ("#5b9639", "#6aa843", "#78b54a"), .03); lift[m] += (.05+hw*np.clip((d+14.4)/8.0, 0, 1)**.7)[m]
    m = (XC >= -150.6) & (XC < -56) & (d <= -5.45) & (d > -5.9); st_ = A_h(np.floor(XC*1.6), 5); pt(m, "#a79a86", .3, .1); col[m] *= (.8+.4*st_[m])[:, None]; lift[m] = (.12+hw)[m]
    m = (XC >= -150.6) & (XC < -150.0) & (d <= -5.45) & (d > -14.4); pt(m, "#a79a86", .3, .1); col[m] *= (.8+.4*A_h(np.floor(YC*1.6), 6)[m])[:, None]; lift[m] = np.maximum(.45, lift[m])                       # 广场台阶旁的毛石墙端 [W_t32 右缘]
    # ---- 标线（位置都按 V05 反算；东段箭头位置按 Google）----
    W_, Y_ = "#efefea", "#e8b43a"; ln = lambda m, h, wear=.12: pt(m & ((n1 > wear) | (n3 > .5)), h, .06, .05)
    gapn = np.zeros((nx, ny), bool); gaps_ = gapn.copy()
    for a, b in A_GN: gapn |= (XC > a) & (XC < b)
    for a, b in A_GS: gaps_ |= (XC > a) & (XC < b)
    jn = ((XC > -290.5) & (XC < -274.5)) | ((XC > -211.5) & (XC < -204.5)); zb = (np.abs(XC+350) < 1.9)
    ln((XC > -360.6) & (np.abs(d-2.76) < .1) & ~jn, W_); ln((XC > -360.6) & (np.abs(d+2.76) < .1) & ~jn & ~((XC > -168.4) & (XC < -151.4)), W_)               # 两侧白边线
    ln((XC < -156.6) & (np.abs(d-9.75) < .1) & WN & (XC > -360), W_); ln((XC < -168) & (np.abs(d+9.55) < .1) & WS & (XC > -360), W_)
    dash = lambda a, b: (XC > a) & (XC < b); cl = np.abs(d) < .1
    ln(cl & dash(-359.6, -353.7), Y_); ln(cl & dash(-346.0, -327.0), Y_); ln(cl & dash(-327, -291.5) & (np.mod(XC, 6) < 3), Y_); ln(cl & dash(-273.5, -254), Y_); ln(cl & dash(-254, -226) & (np.mod(XC, 6) < 3), Y_); ln(cl & dash(-226, -213), Y_); ln(cl & dash(-203, -170), Y_); ln(cl & dash(-150, -50) & (np.mod(XC, 6) < 4), Y_)      # 黄中线
    for x_, sg in ((-353.7, -1), (-346.0, 1), (-291.6, -1), (-273.6, 1), (-213.0, -1), (-203.2, 1)): ln((np.abs(XC-x_) < .12) & (d*sg > 0) & (d*sg < 2.7), W_)          # 停止线
    for x_, G__ in ((-350.0, 0),): 
        for q in range(5): ln((np.abs(XC-x_) < 1.75) & (np.abs(d-(-2.05+q*1.03)) < .24), W_, .08)                                                                     # 5 条粗白杠
    ln((XC > -288.0) & (XC < -284.0) & (np.mod(d+2.7, .95) < .46) & (d > -2.8) & (d < 2.75), W_, .08); ln((XC > -288) & (XC < -284) & (np.mod(d, .95) < .46) & (d > 5.7) & (d < 9.9), W_, .08); ln((XC > -282) & (XC < -275.4) & (np.mod(XC, 1.0) < .5) & (d > 6.0) & (d < 9.3), W_, .08)   # 教一南路口 [Google]
    ln((XC > -209.8) & (XC < -206.2) & (np.mod(d+2.7, .95) < .46) & (d > -2.8) & (d < 2.75), W_, .08)
    def arrow(x_, y_, dr, turn=0):                                                        # 直行箭头 3 m；turn=±1 加一支转弯
        u = (XC-x_)*dr; w = (d-y_); ln((u > -1.5) & (u < .5) & (np.abs(w) < .15) | (u >= .4) & (u < 1.5) & (np.abs(w) < (1.5-u)*.55), W_, 0)
        if turn: ln((u > -.8) & (u < -.5+.4) & (w*turn > 0) & (w*turn < .7) & (np.abs(u+.55) < .12+.0*w) | (np.abs(u+.55) < (1.15-w*turn)*.8) & (w*turn >= .65) & (w*turn < 1.15), W_, .05)
    arrow(-359.0+.6, 1.4, -1); arrow(-359.0+.6, -1.4, 1); arrow(-296, -1.4, 1); arrow(-268, 1.4, -1); arrow(-218, -1.4, 1); arrow(-198, 1.4, -1); arrow(-191.5, 1.4, -1, 1); arrow(-176, -1.4, 1, -1); arrow(-140, 1.4, -1); arrow(-66, 1.4, -1, 1); arrow(-66, -1.4, 1)
    def diamond(x_, y_): q = np.abs(XC-x_)/1.25+np.abs(d-y_)/.62; ln((q < 1.0) & (q > .62), W_, .05)
    for x_, y_ in ((-331.7, -1.4), (-317.5, -1.4), (-323.0, 1.4), (-336.5+.0, 1.4), (-303, -1.4), (-262, 1.4), (-255, 1.4), (-229, -1.4), (-236, -1.4), (-186, 1.4)): diamond(x_, y_)                        # 菱形预告 [V05_t7.5、t11.5]
    m = (XC > -168) & (XC < -151.6) & (d < -2.9) & (d > -9.2); q1, q2 = np.mod((XC+168)+(d*1.6), 2.7), np.mod((XC+168)-(d*1.6), 2.7); ed = (np.minimum(XC+168, -151.6-XC) < .22) | (np.minimum(d+9.2, -2.9-d) < .22)
    ln(m & ((q1 < .34) | (q2 < .34) | ed), Y_, .06)                                        # 广场入口黄网格 [Google]
    for x_, sg in ((-355.6, 1), (-355.5, -1), (-300.0, 1), (-300.0, -1), (-232.0, 1), (-232.0, -1)):                 # 辅道黄黑减速带 [V05_t7.5]
        m = (np.abs(XC-x_) < .2) & (d*sg > 5.75) & (d*sg < 9.6); pt(m & (np.floor(YC*1.7) % 2 == 0), "#e6b830", .06, .04); pt(m & (np.floor(YC*1.7) % 2 == 1), "#2b2d30", .06, .04); lift[m] = .05
    for x_, y_ in ((-361.8, 2.4), (-361.8, -2.6), (-341.5, 2.5), (-341.5, -2.5), (-312, 2.5), (-312, -2.5), (-245, 2.5), (-245, -2.5), (-222, 2.5), (-180, 2.5)): m = (np.abs(XC-x_) < .5) & (np.abs(d-y_) < .3); pt(m, "#4a4c4e", .1, 0); q = m & (np.floor(XC*5) % 2 == 0) & (np.abs(d-y_) < .22); col[q] = A_c("#1c1d1f")       # 雨水箅
    for x_, y_ in ((-362.6, 3.6), (-363.2, -1.2), (-333, .7), (-276, -.6), (-240.5, .9)): m = np.hypot(XC-x_, d-y_) < .42; pt(m, "#5a5550", .15, .05); m = np.abs(np.hypot(XC-x_, d-y_)-.42) < .1; pt(m, "#8d867a", .1, .05)        # 井盖
    m = (ad < 10) & (lift < .05) & (A_h(np.floor(XC*5), np.floor(YC*5), 77) > .9965); col[m] = np.where((n2[m] > .5)[:, None], A_c("#b7a24a"), A_c("#86ab45"))                 # 零星落叶
    # 让给别的片区：广场脖子、欣园路、南北横路
    msk &= ~((XC > -168.6) & (XC < -151.2) & (YC < -250.9)) & (XC < -48.4); msk &= ~((d > 10.2) & (((XC > -281.8) & (XC < -274.6)) | ((XC > -210.6) & (XC < -205.6)) | ((XC > -164.6) & (XC < -157))))
    msk &= ~((XC > -211) & (XC < -168.6) & (d < -9.95))
    # ---- 树影与光斑：叶影按 0.25 米体素沿太阳方向投到地面，再收成边缘清楚的亮斑 ----
    def dapple(XC, YC, lift):
        zg = A_S(XC, YC)+np.minimum(lift, 1.0); tau = np.zeros(XC.shape, np.float32); OW = OC.astype(np.float32)
        for k in range(NL[2]):
            z = A_ZB+(k+.5)*ls; t = (z-zg)/A_SUN[2]; i = np.floor((XC+A_SUN[0]*t-A_x0)/ls).astype(int); j = np.floor((YC+A_SUN[1]*t-ly0)/ls).astype(int); ok = (t > 0) & (i >= 0) & (i < NL[0]) & (j >= 0) & (j < NL[1]); tau += np.where(ok, OW[np.clip(i, 0, NL[0]-1), np.clip(j, 0, NL[1]-1), k], 0)
        wd = np.zeros(XC.shape, bool)
        for k in range(0, WD.shape[2], 1):
            z = A_ZB+(k+.5)*ws; t = (z-zg)/A_SUN[2]; i = np.floor((XC+A_SUN[0]*t-A_x0)/ws).astype(int); j = np.floor((YC+A_SUN[1]*t-wy0)/ws).astype(int); ok = (t > .12) & (i >= 0) & (i < WD.shape[0]) & (j >= 0) & (j < WD.shape[1]); wd |= ok & (WD[np.clip(i, 0, WD.shape[0]-1), np.clip(j, 0, WD.shape[1]-1), k] > 0)
        P = np.pad(tau, 1, mode="edge"); tau = (P[1:-1, 1:-1]*2+P[:-2, 1:-1]+P[2:, 1:-1]+P[1:-1, :-2]+P[1:-1, 2:])/6
        return tau, wd
    def shade(XC, YC, col, lift):
        tau, wd = dapple(XC, YC, lift); nn = A_noise(XC, YC, 1.1, 61)*.55+A_noise(XC, YC, .5, 62)*.45; cov = tau > .5; S_ = np.minimum(tau, 12)/12*.9+nn*.8
        inb_ = (XC > X0+10) & (XC < X1-10); near = inb_ & (np.abs(YC-A_RY) < 10); g_ = float(np.percentile(S_[near], 38)) if near.sum() > 500 else .5
        A_TH = np.array([[.75*(float(np.percentile(S_[:, j][inb_[:, j]], 40)) if inb_[:, j].sum() > 60 else g_)+.25*g_ for j in range(S_.shape[1])]])                      # 逐行取阈值：每条纵向带里约三分之一到四成是亮斑
        L_ = np.where(cov, np.clip((A_TH-S_)/.05+.5, 0, 1), 1.0); L_ = np.where(wd, L_*.15, L_)
        lit = np.array((1.24, 1.16, .98)); sh = np.array((.52, .585, .61)); print("[A区] 光斑占比", round(float(L_[inb_ & (np.abs(YC-A_RY) < 3)].mean()), 2) if (inb_ & (np.abs(YC-A_RY) < 3)).any() else "-"); return col*(sh+(lit-sh)*L_[..., None])
    v_, c_ = A_field(hx0, hy0, .2, shade(XC, YC, col, lift), lift, msk, side=.78); print("[A区] 大道地面", len(v_)); A_mesh("南星路_路面绿带", v_, c_, [A_MROAD], shadow=False)
    if "A_STREET" in globals():
        gx_, gy_, c2, l2, m2 = A_STREET; X2 = (gx_+(np.arange(m2.shape[0])+.5)*.2)[:, None]*np.ones((1, m2.shape[1])); Y2 = (gy_+(np.arange(m2.shape[1])+.5)*.2)[None, :]*np.ones((m2.shape[0], 1))
        v_, c_ = A_field(gx_, gy_, .2, shade(X2, Y2, c2, l2), l2, m2, side=.78); A_mesh("西南门_街面", v_, c_, [A_MROAD], shadow=False)
    # ======================= 路边小品：0.2 米格 =======================
    PR = {}; s = 0.2; inx = lambda x: X0+3 < x < X1-3
    LX = [-353.6, -329.2, -305.0, -268.5, -244.5, -219.5, -195.5, -171.5, -147.0, -122.5, -98.0, -73.5]             # 路灯只在北侧绿带 [V05_t7.5–t12、V04_t0]
    for q, x in enumerate(LX):
        if not inx(x): continue
        y = A_RY+4.2; lamp(PR, x, y, -90, 7.0); z = ground_top(x, y)
        if q == 0:                                                                      # 灯杆两侧道旗，字可读 [V05_t9.5、t10.5]
            for sg, nm in ((1, "qi1"), (-1, "qi2")): A_pic(nm, x-.16, y+sg*.72, z+1.3, 180, 1.05); A_pic(nm, x+.16, y+sg*.72, z+1.3, 0, 1.05, th=.01); kbox(PR, x, y+sg*.6, z+3.6, .2, 1.2, .2, 0, "#e9ecee")
        else:
            for sg in ((1, -1) if q % 3 == 1 else (1,)): A_pic("qi3" if (q+(sg > 0)) % 2 else "qi4", x-.05, y+sg*.42, z+2.0, 180, .56); A_pic("qi3" if (q+(sg > 0)) % 2 else "qi4", x+.02, y+sg*.42, z+2.0, 0, .56, th=.01); kbox(PR, x, y+sg*.4, z+3.6, .2, .8, .2, 0, "#e9ecee")
    for x, y, a in ((-347.8, A_RY-5.1, -90), (-349.6, A_RY+5.2, 90), (-291.8, A_RY+5.0, 90), (-213.4, A_RY-5.0, -90)):       # 路口监控杆 [V05_t11.5]
        if inx(x): camera_pole(PR, x, y, a); kbox(PR, x, y, ground_top(x, y)+4.6, .2, .2, .2, 0, "#f0b91e")
    if inx(-320.6):                                                                     # 双侧长横臂卡口杆 [V05_t11.5]
        x, y = -320.6, A_RY+4.9; z = ground_top(x, y); kbox(PR, x, y, z, .2, .2, 6.6, 0, "#eef0f1"); kbox(PR, x, y, z, .2, .2, 1.2, 0, "#2458b8"); kbox(PR, x, y, z+6.4, .2, 8.0, .2, 0, "#eef0f1"); [kbox(PR, x, y+q, z+6.2, .4, .2, .2, 0, "#2c3036") for q in (-3.8, -2.2, 3.6)]
    if inx(-357):                                                                       # 南绿带端头：禁鸣+限速牌、校训立牌、红框宣传栏（面朝车道）[V05_t7.5–t10.5]
        x, y = -358.0, A_RY-4.35; z = ground_top(x, y); kbox(PR, x, y, z, .2, .2, 1.4, 0, "#b9bdc0"); A_pic("xs15", x-.05, y, z+1.3, 180, .98)
        for xx, yy, w, nm, h0 in ((-356.6, A_RY-3.62, 1.75, "xcl", .35), (-355.45, A_RY-3.62, .5, "xx", .15)): A_pic(nm, xx, yy, ground_top(xx, yy)+h0, 90, w, back="#c5c9ca" if nm == "xx" else "#a3211c", th=.16)
    for x, y, a in ((-344.0, A_RY-3.75, 180), (-62.0, A_RY-3.8, 0), (-212.6, A_RY+3.8, 180)):   # 路名牌“南星路” [网友实拍02；V05_t11.5 南侧同式样立柱]
        if inx(x): z = ground_top(x, y); kbox(PR, x, y, z, .2, .4, 2.3, 0, "#d3d7d9"); A_pic("nxl", x+(.13 if a == 0 else -.13), y, z+1.45, a, .62, back="#8f1d27")
    for x, y, a in ((-72.0, A_RY+4.9, 0), (-262.0, A_RY+4.9, 0)):                           # 全线禁停 [网友实拍02、V04_t2]
        if inx(x): z = ground_top(x, y); kbox(PR, x, y, z, .2, .2, 2.0, 0, "#b9bdc0"); A_pic("jt", x+.12, y, z+1.1, a, .8, back="#1d4fa8")
    if inx(-343):                                                                       # 北草地上的红色镂空圆形小品，细部看不清，只取圆环+底座 [V05_t6、t9.5]
        x, y = -343.0, -229.8; z = ground_top(x, y)
        for q in range(40):
            a = q*math.pi/20
            for r_ in (.85, .35): kbox(PR, x, y+r_*math.cos(a), z+1.15+r_*math.sin(a), .2, .2, .2, 0, "#d3261f")
        for q in range(6): a = q*math.pi/3; kbox(PR, x, y+.6*math.cos(a), z+1.15+.6*math.sin(a), .2, .2, .2, 0, "#d3261f")
        kbox(PR, x, y, z, .4, .9, .3, 0, "#8d8a82")
    if inx(-146):                                                                       # 蓝色“人行横道”牌 [W_t32、t34]
        x, y = -146.0, A_RY-3.75; z = ground_top(x, y); kbox(PR, x, y, z, .2, .2, 2.0, 0, "#b9bdc0"); A_pic("rx", x-.12, y, z+1.9, 180, .85, back="#1d4fa8")
    for x in (-134.0, -106.0, -80.0):                                                             # 东段林边老式水泥电杆 [网友实拍02、V04_t0]
        if inx(x):
            z = ground_top(x, A_RY+6.2); kbox(PR, x, A_RY+6.2, z, .2, .2, 9.0, 0, "#a39d92"); [kbox(PR, x, A_RY+6.2, z+h_, .2, 2.2, .2, 0, "#4b4a48") for h_ in (7.8, 8.6)]
    for x, y, a in ((-333.0, A_RY+11.3, 180), (-309.0, A_RY+11.3, 180), (-248.0, A_RY+11.2, 180), (-296, A_RY-11.0, 0), (-138, A_RY+9.4, 180), (-112, A_RY+9.4, 180)):
        if inx(x): bench(PR, x, y, a); bin_(PR, x+2.0, y, a)
    # 行人与骑车人：靠路边/辅道成组走，方向顺着“进校门→图书馆/宿舍”和反向；不站在车道中间
    PP = [(-352.6, -7.4, 0), (-351.9, -6.8, 0), (-343.5, 7.6, 180), (-343.1, 8.4, 180), (-342.4, 7.1, 180), (-334, -2.62, 0), (-333.3, -2.6, 0), (-322.5, 2.62, 180), (-316, -7.9, 0), (-315.4, -7.2, 0), (-314.9, -8.2, 0), (-303.5, 2.66, 180), (-302.6, 2.62, 180), (-293.5, 7.7, 180), (-292.9, 8.4, 180),
          (-286.4, 3.4, 270), (-285.8, 4.4, 270), (-285.2, -3.5, 90), (-279, -7.6, 0), (-266.5, -2.62, 0), (-265.8, -2.66, 0), (-258, 7.9, 0), (-257.2, 7.2, 0), (-249.5, 2.62, 180), (-248.8, 2.66, 180), (-238, -7.4, 0), (-237.2, -8.1, 0), (-227.5, 2.66, 180), (-219.0, -2.66, 0), (-218.2, -2.62, 0), (-208.4, 3.2, 270), (-207.6, 4.6, 270), (-199.5, 7.6, 180), (-198.7, 8.2, 180),
          (-192, -2.45, 0), (-183, 2.66, 180), (-182.2, 2.62, 180), (-147, 2.3, 180), (-146.2, 2.66, 180), (-133, -2.6, 0), (-145.0, 7.7, 0), (-128, 7.6, 180), (-127.2, 8.0, 180), (-96, 7.7, 0), (-118, 2.66, 180), (-117.2, 2.62, 180), (-101, -2.62, 0), (-85, 2.66, 180), (-84.3, 2.62, 180), (-83.7, 2.42, 180), (-70, -2.66, 0)]
    for q, (x, dy, a) in enumerate(PP):
        if inx(x): person(PR, x, A_RY+dy, a, seed=q*7+3)
    for x, dy, a, e in ((-327, -2.3, 0, 0), (-309.5, 7.7, 180, 1), (-272, 2.3, 180, 0), (-243, -2.3, 0, 1), (-240.6, -8.0, 0, 0), (-214.5, 7.6, 180, 0), (-126, -1.7, 0, 1), (-92, 1.7, 180, 0)):               # 骑车的
        if inx(x): (ebike if e else bike)(PR, x, A_RY+dy, a); person(PR, *_off(x, A_RY+dy, a, -.2), a, z=ground_top(x, A_RY+dy)+.55, seed=int(-x))
    for x, dy, a, c in ((-305.5, 8.7, 0, "#f2f3f3"), (-299.0-1.8, 8.7, 0, "#2b2e33"), (-262.5, -8.6, 0, "#d8dadb"), (-256.8, -8.6, 0, "#a92a2a"), (-250.9, -8.6, 0, "#f2f3f3"), (-196.5, 8.7, 0, "#8f959b"), (-190.6, 8.7, 0, "#f2f3f3"), (-184.6, 8.7, 0, "#2d4f86"), (-136, 1.5, 180, "#f2f3f3"), (-107, -1.5, 0, "#2b2e33")):       # 辅道靠边停的车 + 东段行驶的两辆
        if inx(x): car(PR, x, A_RY+dy, a, c)
    A_tint(PR, .2); fine_mesh(PR, .2, "南星路_小品")
    # ======================= 两侧其余的树：0.5 米格 =======================
    TT = {}; rs = random.Random(23); inn = lambda x, y, m=4: X0+m < x < X1-m and Y0+m < y < Y1-m
    def slim(x, y, h, whs=.9):                                                            # 南辅道外细直刷白的行道树 [V05_t11.5：y≈-254.3，株距约 3.3 m]
        i, j = int(math.floor((x-X0)/.2)), int(math.floor((y-Y0)/.2)); k0 = int(round(ground_top(x, y)/.2))
        for k in range(-2, int(h*.86/.2)): 
            for a, b in (((0, 0), (1, 0), (0, 1), (1, 1)) if k < 22 else ((0, 0),)): SL[(i+a, j+b, k0+k)] = H3("#efece2") if k*.2 < whs else tuple(c*(.85+.3*float(A_h(a, b, k, i))) for c in hexc("#8c7358"))+(0,)
        g_ = ground_top(x, y); cb = rs.uniform(3.4, 5.8); cr = rs.uniform(.95, 1.55); ox = rs.uniform(-.3, .3)
        for q in range(int(cb/.2), int(h/.2)):
            f = (q*.2-cb)/(h-cb); R = (cr*(1-f)**.7*min(1, .45+f*4)+.25)*(1.0 if q % 5 < 3 else .55); Ri = int(R/.4)+1
            for a in range(-Ri, Ri+1):
                for b in range(-Ri, Ri+1):
                    if math.hypot(a, b)*.4 <= R and rs.random() < .42: i5, j5, k5 = int(math.floor((x-X0)/.4))+a, int(math.floor((y-Y0)/.4))+b, int((g_+q*.2)/.4); SF[(i5, j5, k5)] = tuple(c*(.75+.5*rs.random()) for c in (.13, .40, .07))+(0,)
    SL, SF = {}, {}
    for q in range(23):
        x = -364.0+q*3.3+rs.uniform(-.3, .3)
        if inn(x, -254.3) and x < -291: slim(x, -254.4+rs.uniform(-.2, .2), rs.uniform(9.5, 12.5))
    def cedar(x, y, h):                                                                   # 雪松：层层平展、蓝绿 [V07_t6 化工楼西南角两株；实拍01 门左一株]
        i, j = int(math.floor((x-X0)/.5)), int(math.floor((y-Y0)/.5)); g_ = ground_top(x, y); k0 = int(g_/.5)
        for k in range(0, int(h/.5)-1): TT[(i, j, k0+k)] = (.16, .11, .07, 0)
        for k in range(int(2.4/.5), int(h/.5)+1):
            f = (k*.5-2.4)/(h-2.4); R = (3.4*(1-f)**.85+.3)*(1.0 if k % 3 == 0 else .72 if k % 3 == 1 else .42); Ri = int(R/.5)+1
            for a in range(-Ri, Ri+1):
                for b in range(-Ri, Ri+1):
                    if math.hypot(a, b)*.5 <= R*(.85+.3*rs.random()) and rs.random() < .82: v = .72+.5*rs.random()*(.5+.5*f)+(.12 if k % 3 == 0 else 0); TT.setdefault((i+a, j+b, k0+k), (.085*v, .27*v, .13*v, 0))
    for x, y, h in ((-364.6, -226.4, 14.5), (-359.5, -220.5, 13.0), (-352.5, -221.5, 14.0)):
        if inn(x, y): cedar(x, y, h)
    for x, y, h, kk in ((-346, -221.8, 9, 5), (-339, -223.0, 8.5, 1), (-333.0, -221.6, 9.5, 5), (-326.5, -222.0, 8, 1), (-320.5, -228.4, 7, 2), (-303, -228.2, 7.5, 1), (-296.0, -228.0, 9.5, 5), (-288.6, -227.4, 9, 5), (-357, -215, 10, 5)):           # 草地北缘到化工楼南墙之间 [V05_t7.5–t12、V07_t6]
        if inn(x, y): put_tree(TT, x, y, kk, rt=rs, hgt=h)
    for x, y, h in ((-296, -251.6, 8.5), (-204, -254.4, 9), (-197, -256.5, 9.5), (-190.5, -258.2, 9), (-146, -256.5, 8), (-138, -257.5, 8.5), (-129, -256, 8), (-112, -254.6, 9), (-103, -255.5, 9), (-93, -254.4, 9.5), (-83, -255.5, 9), (-73, -254.8, 9)):        # 广场两侧和图书馆北草坡上的树 [Google；官网 梧桐大道_3]
        if inn(x, y) and not A_cam_near(np.array([x]), np.array([y]), np.array([22.]), 6, 9)[0]: put_tree(TT, x, y, 5 if int(-x) % 3 else 1, rt=rs, hgt=h)
    for q in range(24):                                                                  # 步道北侧草地上的刷白行树 [W_t32 左]
        x = -153.0+q*4.4+rs.uniform(-.8, .8); y = A_RY+(10.4 if q % 2 else 12.6)+rs.uniform(-.3, .3)
        if x < -52 and inn(x, y): slim(x, y, rs.uniform(9.5, 12.0), 1.1)
    for x in range(-118, -52, 7):                                                        # 棕榈：水杉林边 [网友实拍02、官网 金色梧桐节_1]
        y = A_RY+11.4+rs.uniform(-.8, 1.6); i, j = int(math.floor((x-X0)/.2)), int(math.floor((y-Y0)/.2)); 
        if not inn(x, y): continue
        k0 = int(ground_top(x, y)/.2); hp = int(rs.uniform(2.6, 3.8)/.2)
        for k in range(hp): SP = SL; SL_ = None; PR2 = globals().setdefault("A_PALM", {}); [PR2.__setitem__((i+a, j+b, k0+k), tuple(c*(.8+.4*rs.random()) for c in hexc("#5d4630"))+(0,)) for a in (0, 1) for b in (0, 1)]
        for q in range(16):
            a = q*.393+rs.uniform(-.1, .1); el = rs.uniform(-.2, .9)
            for t in range(1, 8): u = t*.18; A_PALM[(i+int(round(u*math.cos(a)*math.cos(el)*5)), j+int(round(u*math.sin(a)*math.cos(el)*5)), k0+hp+int(round((u*math.sin(el)-u*u*.42)*5)))] = tuple(c*(.8+.5*rs.random()) for c in (.13, .40, .08))+(0,)
    fine_mesh(SL, .2, "南星路_细树干"); MATSBY.setdefault(.4, [mk("方块_0.4", .85, .4, .12)]*4); _o = fine_mesh(SF, .4, "南星路_细树叶")
    if _o: _o.name = "方块_南星路_细树叶"; _o.visible_shadow = False
    if globals().get("A_PALM"): fine_mesh(A_PALM, .2, "南星路_棕榈"); del A_PALM
    fine_mesh(TT, .5, "南星路_两侧树")
    A_mesh("南星路_牌面", np.concatenate(A_PV), np.concatenate(A_PC_), [A_MPIC])
    del OC, WD, big_, fine_, N1
    print(f"[A区] 大道完成 {time.time()-T0:.0f}s")
