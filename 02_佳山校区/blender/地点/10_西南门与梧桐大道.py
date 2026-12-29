# -*- coding: utf-8 -*-
"""A 区之一：公用工具 + 整平 + 西南门牌坊、岗亭、门卫房、门外湖东路街面。（法桐、路面、小品在 11_；化工楼、围墙、校外楼在 12_；牌面点阵在 10_0_）
依据：V05_t0…t12.25（穿门全程）、V07_t6/t7.5（门外高空）、网友实拍_20190811/01、02、V04_t0–t3、官网梧桐节照片、数据/影像/google_z20.jpg。
尺寸怎么来的：
- 门：Google 上两道横梁 x≈-372.5/-368、y -236.3…-250.8（按 0.16h/-0.09h 改正）→ 梁长约 14.3 m，前/后排柱心 x -374.0/-369.5。V05_t6 相机在路中线上，
  左右净空 3.9:4.5 → 门中心比路中线偏南约 0.4 m，取 y=-242.1。实拍01 按梁长 14.3 m 定标：柱宽 1.8 m、柱心距 10.1 m、门洞净宽 8.3 m、梁底 6.7 m、梁高 1.65 m、柱总高 10.2 m。
- 门内：V05_t7.5/t9.5/t11.5 用路宽 6.1 m 定标反算（镜头高 4.45 m、等效 24 mm）：绿带鼻端 x≈-361，第一对树 x≈-356.8，斑马线 x≈-350（Google 上 -352…-348 也看得到），等等，逐项写在画线处。"""
A_RY = -241.6; A_GY = -242.1; A_XF, A_XB, A_PC = -374.0, -369.5, 5.05          # 路中线；门中心；前/后排柱心 x；柱心到门中心
A_SUN = np.array((-0.34, -0.62, 0.60)); A_SUN = A_SUN/np.linalg.norm(A_SUN)      # 与 render_final.py 一致

if PHASE == "early":
    for r in sd["roads"]:
        if r.get("id") == "R02": r["line"] = [(-366, -233.9), (-157, -233.9)]    # 北辅道只到建工楼院口 x≈-157：教学区素材 W_t32（广场口朝东）绿篱外就是红砖步道和草地
        if r.get("id") == "R29": r["line"] = [q for q in r["line"] if q[1] > -190]   # 南段在 V07_t6 里是沿街平房的屋面（12_ 里建）
    def A_keep(t):
        x, y = t[0], t[1]
        if -428 < x < -351 and -298 < y < -257 or -428 < x < -362 and -266 < y < -188: return False                     # 门前街道、门两侧：逐棵另栽
        if -353 < x < -278 and -297 < y < -257: return False                     # 校外综合体楼脚、巷子
        if -366 <= x < -288 and -262 < y < -224: return False                    # 门内两侧草地：按 V05 是开阔草地 + 一排细树
        if -300 < x < -46 and -252.5 < y < (-228.0 if x > -157 else -230.5): return False      # 大道本身、东段步道
        if -314 < x < -282 and -207 < y < -196: return False                     # 化工楼塔楼前的车道 [V1_t490]
        return True
    trees[:] = [t for t in trees if A_keep(t)]
    CUSTOM.add(477233608)

if PHASE == "ground":
    # 走廊路面比自然坡面低 0.6 m：路线规划用的是没有 +0.6 的高程，放低后镜头离路面恢复到航点里写的 3.2–4.6 m；四周 8 m 内过渡
    _x = np.arange(NX)+X0+.5; _y = np.arange(NY)+Y0+.5
    _sm = lambda v: (lambda u: u*u*(3-2*u))(np.clip(v, 0, 1))
    _wx = _sm((_x+440)/12)*_sm((-62-_x)/30); _wy = _sm((_y+263)/8)*_sm((-221-_y)/8)
    S1 -= 0.6*_wx[:, None]*_wy[None, :]
    flatten([(-383, -257), (-366, -257), (-366, -227), (-383, -227)], None, 10)  # 门楼一块整平

if PHASE == "fine":
    # ======================= 公用工具 =======================
    def A_S(x, y):
        """连续地面高度（向量化）。"""
        u = np.clip(np.asarray(x, np.float64)-X0-.5, 0, NX-1.001); v = np.clip(np.asarray(y, np.float64)-Y0-.5, 0, NY-1.001)
        i = u.astype(int); j = v.astype(int); fu = u-i; fv = v-j
        return S1[i, j]*(1-fu)*(1-fv)+S1[i+1, j]*fu*(1-fv)+S1[i, j+1]*(1-fu)*fv+S1[i+1, j+1]*fu*fv
    def A_h(*a):
        """与全局整数坐标绑定的伪随机 0..1（向量化）。"""
        h = np.uint64(1469598103)
        with np.errstate(over="ignore"):
            for k, v in enumerate(a): h = (h ^ (np.asarray(v).astype(np.int64).astype(np.uint64)*np.uint64(2654435761+k*40503))) * np.uint64(1099511628211); h = h ^ (h >> np.uint64(29))
        return ((h >> np.uint64(11)) & np.uint64(0xfffff)).astype(np.float64)/1048575.0
    def A_noise(x, y, L, seed=0):
        """二维平滑噪声 0..1，L=尺度（米）。"""
        u = np.asarray(x)/L; v = np.asarray(y)/L; i = np.floor(u); j = np.floor(v); a = u-i; b = v-j; a = a*a*(3-2*a); b = b*b*(3-2*b)
        return (A_h(i, j, seed)*(1-a)+A_h(i+1, j, seed)*a)*(1-b)+(A_h(i, j+1, seed)*(1-a)+A_h(i+1, j+1, seed)*a)*b
    A_c = lambda h: np.array(hexc(h), np.float64)
    def A_mesh(name, vs, cols, mats, mi=None, shadow=True):
        """四边形数组 → 物体（方块_…，不参与投影烘焙）。"""
        global V, F, C, M
        if not len(vs): return None
        V, F, C, M = [], [], [], []; add_quads.n = 0
        add_quads(np.asarray(vs, np.float32), np.concatenate([np.clip(cols, 0, 1), np.ones((len(cols), 1))], 1).astype(np.float32), np.zeros(len(vs), np.int8) if mi is None else np.asarray(mi, np.int8))
        ob = make("方块_"+name, mats); ob.visible_shadow = shadow; return ob
    A_FACE = [((1, 0, 0), ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1))), ((-1, 0, 0), ((0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1))), ((0, 1, 0), ((1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1))),
              ((0, -1, 0), ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1))), ((0, 0, 1), ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1))), ((0, 0, -1), ((0, 1, 0), (1, 1, 0), (1, 0, 0), (0, 0, 0)))]
    def A_vox(occ, org, s, colfn, up=(1, 1, 1, 1, 1, 1)):
        """布尔体素数组 → (四边形, 颜色)。colfn(i,j,k)→(n,3)；up=六个朝向的亮度系数。"""
        vs, cs = [], []; P = np.pad(occ, 1)
        for q, ((dx, dy, dz), cr) in enumerate(A_FACE):
            nb = P[1+dx:P.shape[0]-1+dx, 1+dy:P.shape[1]-1+dy, 1+dz:P.shape[2]-1+dz]; i, j, k = np.nonzero(occ & ~nb)
            if not len(i): continue
            b = np.stack([i, j, k], 1).astype(np.float64); vs.append(np.stack([(b+np.array(c))*s+np.array(org) for c in cr], 1).astype(np.float32)); cs.append(colfn(i, j, k)*up[q])
        return (np.concatenate(vs), np.concatenate(cs)) if vs else (np.zeros((0, 4, 3)), np.zeros((0, 3)))
    def A_field(x0, y0, s, col, lift, mask, eps=0.04, side=0.80):
        """高度场（贴着连续坡面 + lift）→ (四边形, 颜色)：顶面 + 高差侧面。自动裁到当前构建范围。"""
        nx, ny = mask.shape; xs = x0+np.arange(nx+1)*s; ys = y0+np.arange(ny+1)*s; mask = mask.copy()
        mask &= ((xs[:-1] > X0+.6) & (xs[1:] < X1-.6))[:, None] & ((ys[:-1] > Y0+.6) & (ys[1:] < Y1-.6))[None, :]
        Z = A_S(xs[:, None]*np.ones((1, ny+1)), ys[None, :]*np.ones((nx+1, 1)))+eps; i, j = np.nonzero(mask); L = lift[i, j]; c = col[i, j]
        P = lambda a, b, l: np.stack([xs[i+a], ys[j+b], Z[i+a, j+b]+l], 1)
        vs = [np.stack([P(0, 0, L), P(1, 0, L), P(1, 1, L), P(0, 1, L)], 1)]; cs = [c]
        LP = np.pad(np.where(mask, lift, -0.3), 1, constant_values=-0.3)
        for (dx, dy), (e0, e1) in {(1, 0): ((1, 0), (1, 1)), (-1, 0): ((0, 1), (0, 0)), (0, 1): ((1, 1), (0, 1)), (0, -1): ((0, 0), (1, 0))}.items():
            n_ = LP[i+1+dx, j+1+dy]; w = L > n_+0.012
            if w.any():
                ii, jj, l1, l0 = i[w], j[w], L[w], n_[w]; Q = lambda e, l: np.stack([xs[ii+e[0]], ys[jj+e[1]], Z[ii+e[0], jj+e[1]]+l], 1)
                vs.append(np.stack([Q(e0, l0), Q(e1, l0), Q(e1, l1), Q(e0, l1)], 1)); cs.append(c[w]*side)
        return np.concatenate(vs), np.concatenate(cs)
    # 本区专用材质：路面（方块边线很淡）、叶（自带少量透光感）、牌面（无边线）、树皮
    A_MROAD = mk("方块_南星路面", 0.92, 0.2, 0.05); A_MLEAF = mk("方块_法桐叶", 0.75, 0.25, 0.10, 0.0, 0.30); A_MLEAF5 = mk("方块_法桐叶大", 0.75, 0.5, 0.10, 0.0, 0.30)
    A_MPIC = mk("方块_牌面", 0.6, 0.2, 0.0, 0.0, 0.12); A_MBARK = mk("方块_法桐皮", 0.9, 0.2, 0.08, 0.0, 0.05); A_MSTONE = mk("方块_门石", 0.85, 0.1, 0.06)
    MATSBY[0.1] = [A_MSTONE, mk("方块玻璃_0.1", 0.06, 0.1, 0.12, 0.35), MATSBY[0.2][2], MATSBY[0.2][3]]
    MATSBY[0.025] = [mk("方块_金字", 0.32, 0.025, 0.0, 0.55, 0.10)]*4
    # ---- 牌面：点阵图 → 小四边形贴片。(x,y,z)=左下角，ang=牌面朝向（度），宽 w 米（高按比例）----
    import zlib, base64
    A_PV, A_PC_ = [], []
    def A_pic(name, x, y, z, ang, w, back="#d9dcdd", th=0.06):
        """(x,y)=牌面中心，z=底边。背面和侧面做一块薄板。"""
        W, H, pal, dat = A_PIC[name]; ix = np.frombuffer(zlib.decompress(base64.b64decode(dat)), np.uint8).reshape(H, W); pal = (np.frombuffer(bytes.fromhex(pal), np.uint8).reshape(-1, 3)/255.0)**2.2
        a = math.radians(ang); n = np.array((math.cos(a), math.sin(a), 0)); u = np.array((-math.sin(a), math.cos(a), 0)); p = w/W; o = np.array((x, y, z))-u*w/2+n*0.012   # 正对牌面看，左→右 = +u
        r, c = np.nonzero(np.ones_like(ix)); q = lambda dc, dr: o+u*((c+dc)*p)[:, None]+np.array((0, 0, 1))*((H-1-r+dr)*p)[:, None]
        A_PV.append(np.stack([q(0, 0), q(1, 0), q(1, 1), q(0, 1)], 1)); A_PC_.append(pal[ix[r, c]])
        B = np.array((x, y, z))-u*w/2; h_ = H*p; b = lambda s_, t_, d_: B+u*w*s_+np.array((0, 0, h_*t_))-n*d_
        A_PV.append(np.array([[b(1, 0, th), b(0, 0, th), b(0, 1, th), b(1, 1, th)], [b(0, 0, th), b(0, 0, 0), b(0, 1, 0), b(0, 1, th)], [b(1, 0, 0), b(1, 0, th), b(1, 1, th), b(1, 1, 0)], [b(0, 1, 0), b(1, 1, 0), b(1, 1, th), b(0, 1, th)], [b(0, 0, th), b(1, 0, th), b(1, 0, 0), b(0, 0, 0)]])); A_PC_.append(np.repeat(A_c(back)[None], 5, 0)); return h_

if PHASE == "fine" and X0 < A_XF-3 and X1 > A_XB+3 and Y0 < A_GY-16 and Y1 > A_GY+16:
    # ======================= 牌坊：0.1 米格 =======================
    GT = {}; s = 0.1; A_GZ = float(A_S(A_XF+2, A_GY)); K0 = int(round(A_GZ/s)); I_ = lambda x: int(math.floor((x-X0)/s+1e-6)); J_ = lambda y: int(math.floor((y-Y0)/s+1e-6)); GX, GYY = int(round(X0/s)), int(round(Y0/s))
    STONE = hexc("#e2dacb")                                                      # 米白石材 [V05_t0/t3]，压顶和梁顶积尘发黄褐
    def A_st(i, j, k, f=1.0, warm=0.0):
        r = float(A_h(i+GX, j+GYY, k)); q = float(A_noise((i+GX)*.1, (j+GYY)*.1+k*.13, 1.7, 5)); g = f*(0.94 if r < .10 else 1.03 if r > .93 else 1.0)*(0.95+0.09*q); w = warm*(.6+.8*q)
        return (min(1, STONE[0]*g*(1-.10*w)), min(1, STONE[1]*g*(1-.24*w)), min(1, STONE[2]*g*(1-.42*w)), 0)
    def A_box(D, x0, x1, y0, y1, z0, z1, c):
        for i in range(I_(x0), I_(x1)):
            for j in range(J_(y0), J_(y1)):
                for k in range(K0+int(round(z0/s)), K0+int(round(z1/s))): D[(i, j, k)] = c(i, j, k-K0) if callable(c) else c
    HB0, HB1, HC = 67, 84, 102                                                   # 梁底 6.7、梁顶 8.4、柱顶 10.2 m（格数）
    def A_pier(px, py, hc, front, HB0=HB0, HB1=HB1, faces="W"):
        """方柱：毛面石座 + 收分柱身（每面中央通高凹槽、两侧窄条略退）+ 柱帽两级线脚。[V05_t0 放大；实拍01]"""
        ic, jc = I_(px+.05), J_(py+.05)
        for k in range(0, hc):
            z = k/10.0
            if k < 11: n = 10
            elif k < 13: n = 11 if k == 11 else 10                               # 石座顶一道线脚
            elif k >= hc-5: n = 9
            elif k >= hc-7: n = 8
            else: n = 9 if z < 6.7 else 8
            for a in range(-n, n+1):
                for b in range(-n, n+1):
                    m = max(abs(a), abs(b))
                    if m < n-1 and 0 < k < hc-1: continue
                    if 13 <= k < hc-7:
                        t = min(abs(a), abs(b)) if m == n else 99
                        if t <= 1 and k < hc-10: continue                        # 中央竖槽（凹 0.1 米）
                        if m == n and t >= 6 and t < n and k < HB0-1 and hc > 60: continue      # 两侧窄条在梁以下退进 0.1 米
                        f = 0.80 if (m == n-1 and min(abs(a), abs(b)) <= 1) else 0.95 if (k % 9 == 0) else 1.0
                    elif k < 11: f = 0.72 if (k % 4 == 0 or (a*3+b*5+(k//4)*7) % 11 == 0) else 0.86+0.12*float(A_h(a//5, b//5, k//4, px*7))   # 毛面石块 [实拍01]
                    else: f = 1.0
                    GT[(ic+a, jc+b, K0+k)] = A_st(ic+a, jc+b, k, f, 1.0 if k == hc-1 else 0.18 if k < 11 else 0)
    for px in (A_XF, A_XB):
        for sg in (1, -1): A_pier(px, A_GY+sg*A_PC, HC, px == A_XF)
    # 横梁：底线脚 0.3 + 字板 0.95 + 压顶 0.4（外挑、分块，顶面积尘）；两端悬出柱外约 1.2 m
    jb0, jb1 = J_(A_GY-7.15), J_(A_GY+7.15)
    for px in (A_XF, A_XB):
        ic = I_(px+.05)
        for j in range(jb0, jb1):
            e_ = j in (jb0, jb1-1)
            for k in range(HB0, HB1):
                n = 6 if k >= HB1-4 else 5 if k < HB0+3 else 4
                if e_ and HB0+3 <= k < HB1-4: continue                           # 端面字板也略退
                for a in range(-n, n+1):
                    if abs(a) < n-1 and HB0 < k < HB1-1 and jb0+1 < j < jb1-2: continue
                    seam = (j-jb0) % 9 == 0 and k >= HB1-4
                    GT.setdefault((ic+a, j, K0+k), A_st(ic+a, j, k, 0.80 if seam else 0.97 if k < HB0+3 else 1.0, 1.0 if k == HB1-1 else 0.35 if k >= HB1-4 else 0))
    for sg in (1, -1):                                                           # 前后柱间连梁 [V05_t0、t5]
        jc = J_(A_GY+sg*A_PC+.05)
        for i in range(I_(A_XF), I_(A_XB)):
            for k in range(HB0+1, HB1-1):
                for b in range(-4, 5):
                    if abs(b) < 3 and HB0+1 < k < HB1-2: continue
                    GT.setdefault((i, jc+b, K0+k), A_st(i, jc+b, k, 0.97, 0.9 if k == HB1-2 else 0))
    for sg in (1, -1):                                                           # 前排柱正面、字板高度处每柱两枚铜色方钉帽 [V05_t0/t3]
        for dy in (-0.55, 0.55):
            jc = J_(A_GY+sg*A_PC+dy)
            for b in (-1, 0, 1, 2):
                for k in range(HB0+8, HB0+12): r_ = b in (-1, 2) or k in (HB0+8, HB0+11); GT[(I_(A_XF)-9 if r_ else I_(A_XF)-10, jc+b, K0+k)] = H3("#cbb9a4") if r_ else H3("#8a4f2e")
    for q in range(8):                                                           # 梁顶一排小圆灯 [V05_t0/t3]
        j = J_(A_GY-3.9+q*1.11); 
        for k in (0, 1): GT[(I_(A_XF)-3, j, K0+HB1+k)] = H3("#dcdcd6")
    # 两侧副柱（同式样，矮一截）+ 门卫房/围墙相接 [V05_t0 左右下角；V07_t6]
    for sg in (1, -1): A_pier(A_XF-0.1, A_GY+sg*11.3, 50, True, HB0=99, HB1=99)
    for sg in (1, -1):                                                           # 副柱上的铜饰
        jc = J_(A_GY+sg*11.3)
        for b in (0, 1):
            for k in (36, 37, 38): GT[(I_(A_XF-.1)-9, jc+b, K0+k)] = H3("#8a4f2e")
    # 柱脚四周的水泥台边
    for sg in (1, -1): A_box(GT, A_XF-1.5, A_XB+1.3, A_GY+sg*A_PC-1.25, A_GY+sg*A_PC+1.25, 0, 0.1, lambda i, j, k: A_st(i, j, k, 0.62))
    # ---- 两侧玻璃岗亭：在前后柱之间，深茶玻璃、红褐框、灰顶积灰，屋角小摄像机 [V05_t3/t5/t6] ----
    for sg in (1, -1):
        x0_, x1_ = A_XF+1.05, A_XB-1.0; yc = A_GY+sg*(A_PC-0.15); i0, i1, j0, j1 = I_(x0_), I_(x1_), J_(yc-.95), J_(yc+.95)
        for i in range(i0-2, i1+2):
            for j in range(j0-2, j1+2):
                q = 0.75+0.5*float(A_h(i+GX, j+GYY, 5)); GT[(i, j, K0+27)] = tuple(c*q for c in hexc("#8b8f8d"))+(0,); GT[(i, j, K0+26)] = H3("#b8bcbc")
                if not (i0 <= i < i1 and j0 <= j < j1) or not (i in (i0, i1-1) or j in (j0, j1-1)): continue
                t = (i-i0) if j in (j0, j1-1) else (j-j0); L_ = (i1-i0) if j in (j0, j1-1) else (j1-j0)
                for k in range(1, 26): fr = t in (0, L_-1) or t % 8 == 0 or k in (1, 2, 10, 18, 25); GT[(i, j, K0+k)] = H3("#7c5f5c") if fr else (.035, .035, .04, 1)
        for q in range(3): GT[(i1+q, j0 if sg > 0 else j1-1, K0+28)] = H3("#30343a")
    # ---- 门洞正中岛：圆头、黄黑边；椭圆不锈钢岗亭（灰顶、米色窗帘）；黄色取卡机；红白警示柱 [V05_t0/t3/t6] ----
    ix0, ix1 = A_XF-3.0, A_XB-1.2; YI = A_RY-0.35                                # 岛中心线比路中线略偏南：镜头在 y=-241.6 从亭顶上方飞过
    for i in range(I_(ix0), I_(ix1)):
        for j in range(J_(YI-1.05), J_(YI+1.05)):
            x, y = X0+(i+.5)*s, Y0+(j+.5)*s; ex = max(0.0, ix0+1.0-x, x-(ix1-1.0)); q = math.hypot(ex, y-YI)
            if q > 1.0: continue
            for k in (0, 1): GT[(i, j, K0+k)] = (H3("#e6b91e") if ((i+j)//4) % 2 else H3("#26272a")) if q > .82 else tuple(c*(.9+.2*float(A_h(i+GX, j+GYY, 3))) for c in hexc("#a19d92"))+(0,)
    bx = A_XF+1.7
    for i in range(I_(bx-1.6), I_(bx+1.6)):
        for j in range(J_(YI-1.0), J_(YI+1.0)):
            x, y = X0+(i+.5)*s, Y0+(j+.5)*s; dx = x-bx; ex = max(0.0, -.45-dx) if dx < 0 else max(0.0, dx-1.15)*8       # 西端圆头、东端平齐 [V05_t3 俯视]
            q = math.hypot(ex, (y-YI)) if dx < 0 else max(abs(y-YI), ex)
            if q <= .92:
                GT[(i, j, K0+25)] = H3("#c3c6c4", 1); g_ = .8+.4*float(A_h(i+GX, j+GYY, 9)); GT[(i, j, K0+26)] = tuple(c*g_ for c in hexc("#5b5d5c"))+(0,)
            if q > .80 or q < .62: continue
            for k in range(2, 25):
                if k < 9 or k >= 21: c = H3("#c0c4c4", 1) if k % 6 else H3("#8f9494", 1)
                else: c = tuple(v*(.92+.12*float(A_noise(j*.3, k*.05, 1, 2))) for v in hexc("#dcd5ae"))+(0,) if dx < .2 and abs(y-YI) < .72 else (.05, .06, .065, 1)
                GT[(i, j, K0+k)] = c
    A_box(GT, A_XF-.35, A_XF+.05, YI-.95, YI-.55, 0.2, 1.8, lambda i, j, k: H3("#2f6fc0") if 11 <= k <= 14 and i == I_(A_XF-.35) else H3("#e8b51d"))         # 取卡机
    A_box(GT, A_XF-2.3, A_XF-1.8, YI-.2, YI+.3, .2, 1.2, H3("#ea6a22")); A_box(GT, A_XF-1.5, A_XF-1.3, YI-.1, YI+.1, .2, 1.1, lambda i, j, k: H3("#d8261f") if (k//3) % 2 else H3("#f1efe8"))
    A_box(GT, bx+.9, bx+1.3, YI-1.05, YI-.75, .1, 1.1, H3("#e8b51d"))
    # 道闸杆：成片要从门洞穿过，两根杆都抬起（贴着岗亭两侧斜立，不进镜头通道）；北杆红白、南杆黄蓝 [V05_t3–t6 的杆色]
    for (bx_, by_, sg, c1, c2) in ((A_XF-2.05, YI+.35, 1, "#d8261f", "#f3f0e6"), (bx+1.1, YI-.9, -1, "#e8c21c", "#2b57b4")):
        for q in range(0, 36): u = q*.1; GT[(I_(bx_), J_(by_+sg*(u*.70+.1)), K0+10+int(u*.72*10))] = H3(c1) if (q//5) % 2 else H3(c2)
    # 反光锥、白盒、北侧人行门的闸机（折叠伸缩门收拢）与南侧拉开的伸缩门 [V05_t0/t3]
    for (cx, cy) in ((A_XB-.2, A_GY-A_PC+1.6), (A_XB+.4, A_GY-A_PC+1.7), (A_XF-1.5, A_GY-3.4), (A_XF-1.6, A_GY+3.7)):
        for k in range(0, 8):
            r_ = 2 if k == 0 else 1 if k < 5 else 0
            for a in range(-r_, r_+1):
                for b in range(-r_, r_+1): GT[(I_(cx)+a, J_(cy)+b, K0+k)] = H3("#25272a") if k == 0 else H3("#f4f2ec") if k in (3, 6) else H3("#e2401f")
    for q in range(0, 40):                                                       # 南侧伸缩门：不锈钢菱形格，拉开约 4 m
        y = A_GY-A_PC-1.1-q*.1
        for k in range(1, 13):
            if k in (1, 12) or (q+k) % 7 == 0 or (q-k) % 7 == 0 or q % 14 == 0: GT[(I_(A_XF+.6), J_(y), K0+k)] = H3("#c9cdcf", 1); GT.setdefault((I_(A_XF+.9), J_(y), K0+k), H3("#aeb3b6", 1)) if k in (1, 12) or q % 14 == 0 else None
    for q in range(0, 12):                                                       # 北侧伸缩门收拢在主柱外侧
        for k in range(1, 12):
            if k in (1, 11) or q % 2 == 0: GT[(I_(A_XF-1.2)+(q % 2), J_(A_GY+A_PC+1.2+q*.1), K0+k)] = H3("#cfd3d5", 1)
    # 门内两侧白色市政护栏：从后排柱内脚斜收到绿带鼻端 [V05_t5–t7.5]
    for sg in (1, -1):
        xa, ya, xb, yb = A_XB+1.2, A_GY+sg*4.3, -361.6, A_RY+sg*4.1; n = int(math.hypot(xb-xa, yb-ya)/s)
        for q in range(n+1):
            i, j = I_(xa+(xb-xa)*q/n), J_(ya+(yb-ya)*q/n); z_ = int(round((float(A_S(X0+i*s, Y0+j*s))-A_GZ)/s)); post = q % 27 < 2 or q >= n-1
            for k in range(0, 12 if post else 11):
                if post or k in (2, 10) or (q % 3 == 0 and 2 < k < 10): GT[(i, j, K0+z_+k)] = H3("#f3f4f3") if q % 6 or post or k in (2, 10) else H3("#c9d3ea")
    # ---- 门卫房（警务室）：白墙、灰石勒脚、深色铝窗、灰瓦状平顶、蓝牌；与北副柱之间留小门 [V05_t0 左；实拍01 左；Google (-372…-368.5, -232…-225)] ----
    gx0, gx1, gy0, gy1 = -373.4, -368.6, -232.2, -225.2
    def gd(i, j, k):
        x, y = X0+(i+.5)*s, Y0+(j+.5)*s; z = k*.1; w_ = x < gx0+.15; so = y < gy0+.15; t = (y-gy0) if w_ else (x-gx0)
        if z < .9: return A_st(i, j, k, .66 if (k % 3 == 0 or (i*2+j*3+(k//3)*4) % 9 == 0) else .8)
        if so and 1.0 <= z < 2.5 and .5 < t < 3.6: return H3("#e8eaea") if (int(t*10) % 8 == 5 or k in (10, 24, 17)) else (.05, .10, .10, 1)
        if w_ and 1.0 <= z < 2.4 and 3.2 < t < 5.6: return H3("#e8eaea") if (int(t*10) % 8 == 2 or k in (10, 23)) else (.05, .10, .10, 1)
        return tuple(c*(.95+.08*float(A_noise(t, z, .8, 7))) for c in hexc("#dedad0"))+(0,)
    for i in range(I_(gx0), I_(gx1)):
        for j in range(J_(gy0), J_(gy1)):
            if i in (I_(gx0), I_(gx1)-1) or j in (J_(gy0), J_(gy1)-1):
                for k in range(0, 30): GT[(i, j, K0+k)] = gd(i, j, k)
    for i in range(I_(gx0)-4, I_(gx1)+4):
        for j in range(J_(gy0)-4, J_(gy1)+4): sm = (i % 9 == 0 or j % 9 == 0); GT[(i, j, K0+30)] = H3("#cfd2d1"); GT[(i, j, K0+31)] = tuple(c*(.85+.3*float(A_h(i//9+GX, j//9+GYY, 2))) for c in hexc("#4e5355" if sm else "#7f8a8c"))+(0,)
    A_pic("mw", gx0-.05, gy0+1.7, A_GZ+2.35, 180, 2.4); A_pic("jws", gx0+.4, gy0-.45, A_GZ+2.2, 180, .8)
    # 蓝色四角帐篷 [V05_t0、V07_t6 两次都在]
    tx, ty = -371.0, -234.2
    for a in (-1.4, 1.4):
        for b in (-1.4, 1.4): A_box(GT, tx+a-.05, tx+a+.05, ty+b-.05, ty+b+.05, 0, 2.2, H3("#3b3f45"))
    for lv in range(0, 9):
        r_ = 1.6-lv*.17
        for i in range(I_(tx-r_), I_(tx+r_)):
            for j in range(J_(ty-r_), J_(ty+r_)): q = 1.0+.12*((i+j) % 2)-(.12 if abs(i-I_(tx)) > abs(j-J_(ty)) else 0); GT[(i, j, K0+(20 if lv == 0 else 21)+lv)] = tuple(c*q for c in hexc("#4a47b4"))+(0,)
    _o = fine_mesh(GT, 0.1, "西南门_牌坊")
    # ======================= 金字“安徽工业大学”：0.025 米格浮雕，字距 1.23 m、字高约 0.85 m [实拍01、V05_t3 定标]；行楷近似，非原字 =======================
    W, H, pal, dat = A_PIC["gold"]; ix = np.frombuffer(zlib.decompress(base64.b64decode(dat)), np.uint8).reshape(H, W); p0 = (np.frombuffer(bytes.fromhex(pal), np.uint8).reshape(-1, 3).sum(1) > 380)[ix]
    GL = {}; s5 = 0.025; er = p0.copy()
    for ax in (0, 1):
        for sh in (1, -1): er &= np.roll(p0, sh, ax)
    jm = int(round((A_GY-Y0)/s5)); km = int(round((A_GZ+7.05)/s5)); i5 = int(round((I_(A_XF+.05)-4)*s/s5))
    for r, c in zip(*np.nonzero(p0)):
        q = .90+.2*float(A_h(r//3, c//3)); g = tuple(min(1, v*q) for v in hexc("#dfa52c"))+(0,)
        for a in range(1, 4 if er[r, c] else 3): GL[(i5-a, jm+W//2-1-c, km+H-1-r)] = g
    fine_mesh(GL, 0.025, "西南门_金字")
    # ======================= 门外街面、门下场地：0.2 米高度场（路面、标线、绿化带、人行道）=======================
    gx, gy = -428.0, -296.0; nx, ny = int(round((-350.0-gx)/.2)), int(round((-188.0-gy)/.2)); XC = (gx+(np.arange(nx)+.5)*.2)[:, None]*np.ones((1, ny)); YC = (gy+(np.arange(ny)+.5)*.2)[None, :]*np.ones((nx, 1))
    n1 = A_h(np.floor(XC*5), np.floor(YC*5), 1); n2 = A_noise(XC, YC, 3.0, 2); n3 = A_noise(XC, YC, .7, 3); col = np.zeros((nx, ny, 3)); lift = np.zeros((nx, ny)); msk = np.ones((nx, ny), bool)
    def pt(m, h, amp=.10, big=.12): col[m] = (A_c(h)[None, :]*(1+amp*(n1[m]-.5)+big*(n2[m]-.5)+.08*(n3[m]-.5))[:, None])
    aG = np.abs(YC-A_GY)
    pt(XC > -999, "#8c8f90"); pt((XC > -399) & (XC < -389), "#45494e")                                     # 老沥青 / 新铺黑沥青 [V07_t6]
    tile = ((np.floor(XC*2.5)+np.floor(YC*2.5)) % 2 == 0)
    side_ = (XC < -420.5) | ((XC >= -389) & (XC < -375.6) & (aG > 15.2)); pt(side_ & tile, "#b9b3a8"); pt(side_ & ~tile, "#aba59a"); lift[side_] = .14          # 人行道方砖
    m = (XC >= -389) & (XC < -375.5) & (aG <= 15.2); pt(m, "#3f4347")                                       # 门前场地黑沥青，与门内旧路面在前排柱处有接缝 [V05_t0]
    m = (XC >= -375.5) & (aG <= 10.4); pt(m, "#7e8183", .10, .20); m = (XC >= -375.5) & (aG > 10.4); pt(m, "#9b978d", .1, .2)
    m = (XC >= -375.5) & (XC < -371) & (aG < 4); pt(m, "#8f9395", .08, .10); m = np.abs(XC+375.5) < .12; pt(m & (aG < 10), "#c4bfb2")
    for x0_, x1_ in ((-412.8, -411.0), (-400.0, -398.8)):                                                   # 两条绿化隔离带，正对校门和斑马线处断开
        m = (XC > x0_) & (XC < x1_) & ((YC > -233.5) | (YC < -254.5)); pt(m, "#b3aea2"); lift[m] = .16
        m2 = m & (XC > x0_+.25) & (XC < x1_-.25); pt(m2, "#3f8b32", .5, .3); lift[m2] = .55+.2*np.round(n1[m2]*.8+n3[m2]*.4)
    W_ = "#eceeec"
    m = (np.abs(XC+405.6) < .1) & (np.floor(YC/3) % 2 == 0) & (YC > -244); pt(m, W_, .05, .03); m = (np.abs(XC+416.6) < .1) & (np.floor(YC/3) % 2 == 0); pt(m, W_, .05, .03)
    for x_ in (-420.3, -413.2, -410.6, -400.4): pt((np.abs(XC-x_) < .1), W_, .05, .03) if x_ in (-420.3,) else pt((np.abs(XC-x_) < .1) & ((YC > -240) | (YC < -254)), W_, .05, .03)
    pt((np.abs(XC+387.6) < .1) & (aG > 6) & (aG < 15.2), W_, .05, .03)
    for x0_, x1_, y0_, y1_ in ((-398.2, -390.4, -248.8, -242.8), (-405.6, -399.4, -252.4, -246.4), (-411.2, -406.4, -257.4, -251.4)):   # 斑马线：条纹顺街向，三段依次南错 [Google；V07_t6]
        pt((XC > x0_) & (XC < x1_) & (YC > y0_) & (YC < y1_) & (np.mod(XC-x0_, 1.08) < .56), W_, .06, .04)
    q1, q2 = np.mod(XC+YC, 2.2), np.mod(XC-YC, 2.2); m = (XC > -389) & (XC < -382.6) & (YC > -247.6) & (YC < -237.0); ed = (np.minimum(XC+389, -382.6-XC) < .22) | (np.minimum(YC+247.6, -237-YC) < .22)
    pt(m & ((q1 < .28) | (q2 < .28) | ed), "#e3b83a", .1, .06)                                               # 黄色网状线 [Google]
    pt((XC > -380.8) & (XC < -375.8) & ((np.abs(YC+245.4) < .1) | (np.abs(YC+237.9) < .1)), W_, .05, .03)
    m = (np.abs(XC-(A_XF+1.1)) < .3) & (YC > A_RY+1.0) & (YC < A_GY+4.0); pt(m & (np.floor(YC*2) % 2 == 0), "#e2b422", .08, .05); pt(m & (np.floor(YC*2) % 2 == 1), "#26282b", .08, .05); lift[m] = .05    # 北车道减速带 [V05_t3]
    m = (np.abs(XC-(A_XF-.4)) < .25) & (YC > A_GY+6.4) & (YC < A_GY+10); pt(m & (np.floor(YC*1.6) % 2 == 0), "#e2b422", .08, .05); pt(m & (np.floor(YC*1.6) % 2 == 1), "#26282b", .08, .05); lift[m] = .05
    m = (XC > -368) & (XC < -366) & (aG > 11.5); pt(m, "#69a845", .3, .3); lift[m] = .06+.1*n1[m]
    m = (XC >= -375.6) & (YC < -257.4); pt(m, "#8b8d8c", .10, .22); lift[m] = 0; m = m & (XC > -371.5) & (XC < -371.3+.1); pt(m, W_, .06, .04)                      # 门南商业前场：灰色旧沥青 [V07_t6；Google]
    m = (XC > -371.4) & (XC < -365.8) & (YC < -268) & (np.mod(YC+268, 2.7) < .2); pt(m, W_, .06, .04)                                                                # 停车位
    el = ((XC+373.5)/2.4)**2+((YC+263.2)/2.0)**2; m = el < 1; pt(m, "#b3aea2"); lift[m] = .16; m = el < .72; pt(m, "#69a845", .3, .3); lift[m] = .22                     # 旗杆绿岛
    m = (XC > -389.6) & (XC < -382.4) & (YC > -265.8) & (YC < -259.2); ed = (np.minimum(XC+389.6, -382.4-XC) < .22) | (np.minimum(YC+265.8, -259.2-YC) < .22); pt(m, "#55595d"); lift[m] = 0; pt(m & ((q1 < .28) | (q2 < .28) | ed), "#e3b83a", .1, .06)
    msk &= ~((XC > -376.7) & (YC > -224.0)) & ~((XC > -366.0) & (YC > -257.4)); m = (XC >= -376.7-3.2) & (XC < -376.7) & (YC > -222); pt(m, "#8d8b85", .1, .15); lift[m] = .1
    A_STREET = (gx, gy, col, lift, msk)                                          # 着影子后在 11_ 里出网格
    # ======================= 街上的灯、车、人、单车 =======================
    ST = {}
    HM = {}
    hx, hy = -399.4, -252.4; zz = ground_top(hx, hy); kbox(HM, hx, hy, zz, .4, .4, 1.2, 0, "#d9dcdc"); kbox(HM, hx, hy, zz+1.2, .2, .2, 13.4, 0, "#eceeed")               # 环形高杆灯 [V07_t6；Google]
    for q in range(24): a, b = _off(hx, hy, q*15, 1.5); kbox(HM, a, b, zz+14.0, .3, .2, .2, q*15+90, "#eceeed")
    for q in range(6): a, b = _off(hx, hy, q*60, 1.1); kbox(HM, a, b, zz+14.2, 2.2, .2, .2, q*60, "#eceeed"); a, b = _off(hx, hy, q*60, 2.4); kbox(HM, a, b, zz+14.2, .9, .4, .2, q*60, "#d4dbe2")
    _o = fine_mesh(HM, 0.2, "西南门_高杆灯")
    if _o: _o.name = "方块_西南门_高杆灯"; _o.visible_shadow = False
    for x, y, a, c in ((-394, -227.5, 90, None), (-402.6, -228.5, 90, "#f2f3f3"), (-408.2, -256.6, 90, "#8f959b"), (-416, -231, 270, "#2b2e33"), (-418.6, -247, 270, "#f2f3f3"), (-392.0, -258.5, 90, "#a92a2a")): car(ST, x, y, a, c)
    car(ST, -384.5, -249.6, 8, "#6f7a70")                                         # 门南侧停着的轿车 [V07_t6]
    for q in range(9): (ebike if q % 3 else bike)(ST, -387.6+(q % 2)*.25, -250.6-q*.75, 180)                 # 街边树下一排电动车 [V07_t6]
    for q in range(4): ebike(ST, -376.6, A_GY+13.6+q*.7, 180)
    for x, y, a in ((-396.2, -244.6, 0), (-395.4, -245.6, 0), (-393.0, -246.8, 180), (-385.6, -233.0, 90), (-385.0, -232.3, 90), (-379.0, -235.6, 20), (-378.0, -249.3, 10), (-378.6, -250.2, 10), (-386, -254.5, 270), (-364.6, -233.6, 0), (-363.8, -234.4, 0)): person(ST, x, y, a)
    person(ST, -377.6, A_GY+4.7, 180, seed=5)                                      # 门岗保安
    bin_(ST, -386.6, -247.9, 90)
    fine_mesh(ST, 0.2, "西南门_街面小品")
    for q in range(3): kbox(ST, -374.6+q*1.1, -263.2, ground_top(-373.5, -263.2), .2, .2, 11.0, 0, "#dfe2e2")
    for q, c in enumerate(("#f2f3f3", "#2b2e33", "#f2f3f3", "#d8dadb", "#23262b", None)): car(ST, -368.6, -269.4-q*2.7, 0, c)
    for q in range(16): (ebike if q % 4 else bike)(ST, -364.2+(q % 3)*.1, -268.4-q*.8, 0)
    for x, y, a in ((-380.5, -213, 90), (-381.2, -212.2, 90), (-380.8, -204, 270), (-362, -266, 180), (-361.2, -266.6, 180)): person(ST, x, y, a)
    # 街树：门前正中敞开，两侧是新叶黄绿的大香樟，门南副柱旁一株深绿大树 [V07_t6]
    SG = {}; rs = random.Random(5)
    for x, y in ((-399.4, -226), (-399.4, -258), (-411.9, -227), (-411.9, -259.5), (-388.8, -227.8), (-388.6, -251.6), (-388.4, -257.4)): put_tree(SG, x, y, 5, rt=rs, hgt=rs.uniform(9.5, 11.5))
    for q in range(6): put_tree(SG, -399.4, -219+q*5.2, 5, rt=rs, hgt=rs.uniform(9, 11)); put_tree(SG, -411.9, -220+q*5.2, 5, rt=rs, hgt=rs.uniform(9, 11)); put_tree(SG, -388.4, -221.0+q*5.6, 5, rt=rs, hgt=rs.uniform(8.5, 10.5))
    for q in range(4): put_tree(SG, -399.4, -265-q*6.5, 5, rt=rs, hgt=rs.uniform(9, 11)); put_tree(SG, -388.4, -269-q*6.0, 5, rt=rs, hgt=rs.uniform(8.5, 10.5))
    for k_, v_ in list(SG.items()): SG[k_] = (v_[0]*1.75, v_[1]*1.35, v_[2]*.9, 0) if v_[1] > v_[0]*1.6 else v_
    for x, y, h in ((-379.0, -258.6, 10.0), (-372.0, -258.4, 9.0), (-378.6, -224.6, 9.5)): put_tree(SG, x, y, 5, rt=rs, hgt=h)
    for q in range(7): put_tree(SG, -383.4, -221.5+q*4.6, 4, rt=rs, hgt=rs.uniform(11, 14))                      # 铺面前一排水杉 [V07_t6]
    fine_mesh(SG, 0.5, "西南门_街树")
    print("[A区] 牌坊", len(GT), "金字", len(GL), "街面小品", len(ST), "街树", len(SG), "门地面高", round(A_GZ, 2))
