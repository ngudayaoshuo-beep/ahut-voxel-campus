# -*- coding: utf-8 -*-
"""50 田径场·西看台·北门·泳池·水塔（E 区之一）。本文件开头是 E 区四个模块（50/60/61/80）共用的工具，前缀 E5；四个文件要一起运行。
做法：楼用"长方体 + 贴面四边形"直接成面（顶面、墙面按 0.5 m 分块，每块深浅略不同，格线由材质按楼自身坐标画），斜楼整体旋转，格子永远和楼边平行。
依据：
 平面 数据/校内量测_v2.json（L01/L02/L02b/L04/M15/W02/N11/N23）＋ google_z20 逐条量线；
 看台 网上素材/生活区/田径场与西看台（知乎长歌梦中近照、OK论坛东面正视与北端斜视、易班航拍 2022/2023）；
 北门 小马生活 2019 正面、BV1jX4y147dt 2026 台阶刷绿；水塔 小马生活南侧、确良裤衩子、军训航拍；泳池 小马生活 3 张。
 年代取舍：北门台阶与门前按 2026 绿塑胶；横幅、开学典礼背景板不放。旗杆没有依据，不放。"""
import math
if PHASE == "early":
    def E5c(h, k=1.0): c = hexc(h) if isinstance(h, str) else h; return (min(1., c[0]*k), min(1., c[1]*k), min(1., c[2]*k))
    def E5r(*a):                                                             # 稳定的伪随机 0–1
        h = 2166136261
        for v in a: h = ((h ^ (int(round(v*10)) & 0xffffffff))*16777619) & 0xffffffff; h ^= h >> 13
        h = (h*2246822519) & 0xffffffff; h ^= h >> 16; return (h & 0xffffff)/16777216.0
    def E5in(P, x, y):
        r = False
        for a in range(len(P)):
            (x1, y1), (x2, y2) = P[a], P[a-1]
            if (y1 > y) != (y2 > y) and x < x1+(y-y1)*(x2-x1)/(y2-y1): r = not r
        return r
    def E5w(px, py, ang, u, v): a = math.radians(ang); c, s_ = math.cos(a), math.sin(a); return (px+u*c-v*s_, py+u*s_+v*c)
    def E5rect(px, py, ang, u0, v0, u1, v1): return [E5w(px, py, ang, u, v) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
    def E5band(L, w):                                                        # 折线 → 等宽带多边形（近似，折角用法线平均）
        A = []; B = []
        for q in range(len(L)):
            a, b = L[max(q-1, 0)], L[min(q+1, len(L)-1)]; dx, dy = b[0]-a[0], b[1]-a[1]; l = math.hypot(dx, dy) or 1; A.append((L[q][0]-dy/l*w/2, L[q][1]+dx/l*w/2)); B.append((L[q][0]+dy/l*w/2, L[q][1]-dx/l*w/2))
        return A+B[::-1]
    def E5walk(L, step, off=0.0, s0=0.0):                                    # 沿折线每 step 米一点，横向偏 off；返回 x,y,方向角
        out = []; rest = s0
        for (x1, y1), (x2, y2) in zip(L[:-1], L[1:]):
            l = math.hypot(x2-x1, y2-y1)
            if l < 1e-6: continue
            t = rest
            while t <= l: out.append((x1+(x2-x1)*t/l-(y2-y1)/l*off, y1+(y2-y1)*t/l+(x2-x1)/l*off, math.degrees(math.atan2(y2-y1, x2-x1)))); t += step
            rest = t-l
        return out
    E5ROAD = {r.get("id"): r for r in sd["roads"]}
    def E5rd(x, y, pad=0.0, skip=()):                                        # 是否落在道路（加 pad）上
        for r in sd["roads"]:
            if r.get("skip") or r.get("id") in skip: continue
            w = (r.get("w") or r.get("width") or 6)/2+pad; L = r["line"]
            for (x1, y1), (x2, y2) in zip(L[:-1], L[1:]):
                if min(x1, x2)-w > x or max(x1, x2)+w < x or min(y1, y2)-w > y or max(y1, y2)+w < y: continue
                dx, dy = x2-x1, y2-y1; t = min(1, max(0, ((x-x1)*dx+(y-y1)*dy)/(dx*dx+dy*dy+1e-9)))
                if math.hypot(x-x1-t*dx, y-y1-t*dy) < w: return True
        return False
    E5BP = []                                                                # 所有楼的占地（树、行人避让；树冠挖空）
    def E5bd(x, y):
        return any(b[0] <= x <= b[2] and b[1] <= y <= b[3] and E5in(b[4], x, y) for b in E5BP)
    def E5addbp(P): E5BP.append((min(p[0] for p in P), min(p[1] for p in P), max(p[0] for p in P), max(p[1] for p in P), P))
    def E5shp(P):                                                            # 清掉多边形内的影像识别树（原地改列表）
        b = (min(p[0] for p in P), min(p[1] for p in P), max(p[0] for p in P), max(p[1] for p in P))
        trees[:] = [t for t in trees if not (b[0] <= t[0] <= b[2] and b[1] <= t[1] <= b[3] and E5in(P, t[0], t[1]))]
    # ---------- 地面：0.5 m 掩码、铺装、路缘 ----------
    def E5mask(P, res=.5):
        n1, n2 = int(NX/res), int(NY/res); i0 = max(0, int((min(p[0] for p in P)-X0)/res)); i1 = min(n1, int((max(p[0] for p in P)-X0)/res)+1); j0 = max(0, int((min(p[1] for p in P)-Y0)/res)); j1 = min(n2, int((max(p[1] for p in P)-Y0)/res)+1)
        if i0 >= i1 or j0 >= j1: return None
        x = X0+(np.arange(i0, i1)+.5)*res; y = Y0+(np.arange(j0, j1)+.5)*res; gx, gy = np.meshgrid(x, y, indexing="ij"); m = np.zeros(gx.shape, bool)
        for a in range(len(P)):
            (x1, y1), (x2, y2) = P[a], P[a-1]
            if y1 == y2: continue
            m ^= ((y1 > gy) != (y2 > gy)) & (gx < x1+(gy-y1)*(x2-x1)/(y2-y1))
        return slice(i0, i1), slice(j0, j1), m, gx, gy
    def E5dist(L, pad, res=.5):
        n1, n2 = int(NX/res), int(NY/res); xs_ = [p[0] for p in L]; ys_ = [p[1] for p in L]
        i0 = max(0, int((min(xs_)-pad-X0)/res)); i1 = min(n1, int((max(xs_)+pad-X0)/res)+1); j0 = max(0, int((min(ys_)-pad-Y0)/res)); j1 = min(n2, int((max(ys_)+pad-Y0)/res)+1)
        if i0 >= i1 or j0 >= j1: return None
        gx, gy = np.meshgrid(X0+(np.arange(i0, i1)+.5)*res, Y0+(np.arange(j0, j1)+.5)*res, indexing="ij"); d = np.full(gx.shape, 1e9)
        for (x1, y1), (x2, y2) in zip(L[:-1], L[1:]):
            dx, dy = x2-x1, y2-y1; t = np.clip(((gx-x1)*dx+(gy-y1)*dy)/(dx*dx+dy*dy+1e-9), 0, 1); d = np.minimum(d, np.hypot(gx-x1-t*dx, gy-y1-t*dy))
        return slice(i0, i1), slice(j0, j1), d
    def E5noise(si, sj, k=0):
        a, b = np.meshgrid(np.arange(si.start, si.stop), np.arange(sj.start, sj.stop), indexing="ij"); h = ((a+int(round((X0+600)*2)))*73856093 ^ (b+int(round((Y0+750)*2)))*19349663 ^ (k*83492791)) & 0x7fffffff; return ((h*48271) % 2147483647 % 1000)/1000.0
    def E5paint(P, col, lift=None, var=.06, alt=None, grid=None, only=None, mat=None):   # alt=(色,比例) 散砖；grid=(间距,深度) 分格缝
        q = E5mask(P)
        if q is None: return
        si, sj, m, gx, gy = q
        if only is not None: m = m & only[si, sj]
        n_ = E5noise(si, sj); k_ = 1+(n_-.5)*2*var; c = np.empty(m.shape+(3,)); c[:] = E5c(col)
        if alt: c[E5noise(si, sj, 5) < alt[1]] = E5c(alt[0])
        if grid: k_ = np.where((np.floor(gx*2).astype(int) % int(grid[0]*2) == 0) | (np.floor(gy*2).astype(int) % int(grid[0]*2) == 0), k_*grid[1], k_)
        COL05[si, sj][m] = (c*k_[..., None])[m]
        if mat is not None: MAT05[si, sj][m] = mat
        if lift is not None: LIFT[si, sj][m] = lift
    # ---------- 贴面四边形（世界坐标）：地面标线、字 ----------
    E5Q = []
    def E5gz(x, y):
        a, b = (x-X0)*2, (y-Y0)*2; i, j = int(math.floor(a)), int(math.floor(b))
        if not (0 <= i < NX*2 and 0 <= j < NY*2): return -99.
        fu, fv = a-i, b-j; i1, j1 = min(i+1, SV.shape[0]-1), min(j+1, SV.shape[1]-1)
        return float(SV[i, j]*(1-fu)*(1-fv)+SV[i1, j]*fu*(1-fv)+SV[i, j1]*(1-fu)*fv+SV[i1, j1]*fu*fv+DZ[i, j])
    def E5ok(x, y, pad=1): return X0+pad < x < X1-pad and Y0+pad < y < Y1-pad
    def E5gq(ps, col, dz=.04):                                               # 四点贴地
        if all(E5ok(*p) for p in ps): E5Q.append(([(p[0], p[1], E5gz(*p)+dz) for p in ps], E5c(col), 0))
    def E5line(pts, w, col="#eceae2", dash=None, step=2., dz=.04):
        for (x1, y1), (x2, y2) in zip(pts[:-1], pts[1:]):
            l = math.hypot(x2-x1, y2-y1)
            if l < 1e-6: continue
            ux, uy = (x2-x1)/l, (y2-y1)/l; nx, ny = -uy*w/2, ux*w/2; t = 0.
            while t < l-1e-6:
                e = min(l, t+(dash[0] if dash else step)); a = (x1+ux*t, y1+uy*t); b = (x1+ux*e, y1+uy*e); E5gq([(a[0]-nx, a[1]-ny), (b[0]-nx, b[1]-ny), (b[0]+nx, b[1]+ny), (a[0]+nx, a[1]+ny)], col, dz); t = e+(dash[1] if dash else 0)
    def E5arc(cx, cy, r, a0, a1, w, col="#eceae2", n=None):
        n = n or max(6, int(abs(math.radians(a1-a0))*r/1.6)); P = [(cx+r*math.cos(math.radians(a0+(a1-a0)*q/n)), cy+r*math.sin(math.radians(a0+(a1-a0)*q/n))) for q in range(n+1)]; E5line(P, w, col, step=9)
    def E5zebra(x, y, ang, L, W, bar=.45, gap=.55, col="#e9e8e2"):            # 沿 ang 方向排条，条长 W
        n = int(L/(bar+gap))
        for q in range(n): u = -L/2+q*(bar+gap); E5gq(E5rect(x, y, ang, u, -W/2, u+bar, W/2), col)
    def E5bays(x, y, ang, n, w=2.5, L=5.2, col="#dcdad2", skew=0.):          # 一排停车位：沿 ang 排，车头朝 ang+90
        for q in range(n+1): a = E5w(x, y, ang, q*w, 0); b = E5w(x, y, ang, q*w+skew, L); E5line([a, b], .12, col)
        E5line([E5w(x, y, ang, 0, 0), E5w(x, y, ang, n*w, 0)], .12, col)
    def E5qout(name):
        global V, F, C, M
        if not E5Q: return
        V, F, C, M = [], [], [], []; add_quads.n = 0
        add_quads(np.array([q[0] for q in E5Q], np.float32), np.array([q[1]+(1.,) for q in E5Q], np.float32), np.array([q[2] for q in E5Q], np.int8)); make("细格_"+name, MATSBY[0.5]); E5Q.clear()
    # ---------- 高度场（树冠、瓦屋面、山体覆盖）：顶面 + 台阶侧面 ----------
    def E5hf(name, x0, y0, s_, H, Cc, drop=None, g=.5, rt_=None, m=0, seg=None):       # seg=侧面按多高分段并随机明暗（树冠用）；H[i,j] 绝对高（nan=无），Cc[i,j,3]；drop=边缘往下垂多少（数或数组）
        global V, F, C, M
        ii, jj = np.nonzero(~np.isnan(H))
        if not len(ii): return None
        V, F, C, M = [], [], [], []; add_quads.n = 0; x = x0+ii*s_; y = y0+jj*s_; z = H[ii, jj]; j_ = np.ones(len(ii))
        add_quads(np.stack([np.stack([x+a*s_, y+b*s_, z], 1) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))], 1).astype(np.float32), np.concatenate([Cc[ii, jj], j_[:, None]], 1), np.full(len(ii), m, np.int8))
        Hp = np.pad(H, 1, constant_values=np.nan); dr = np.broadcast_to(np.asarray(4. if drop is None else drop, float), H.shape)
        for di, dj, e in ((1, 0, ((1, 0), (1, 1))), (-1, 0, ((0, 1), (0, 0))), (0, 1, ((1, 1), (0, 1))), (0, -1, ((0, 0), (1, 0)))):
            nb_ = Hp[1+ii+di, 1+jj+dj]; lo = np.where(np.isnan(nb_), z-dr[ii, jj], nb_); q = lo < z-.02
            if not q.any(): continue
            xq, yq, zq, lq = x[q], y[q], z[q], lo[q]; (a0, b0), (a1, b1) = e
            cq = Cc[ii[q], jj[q]]*.86; rs_ = np.random.RandomState(7+di+3*dj); z1_ = zq
            for k in range(1 if not seg else 14):
                z0_ = lq if not seg else np.maximum(lq, z1_-seg)
                if not len(z1_): break
                ck = cq if not seg else cq*(rs_.choice((.72, .9, 1., 1.08, 1.25), len(z1_))*(1-.035*k))[:, None]
                add_quads(np.stack([np.stack([xq+a0*s_, yq+b0*s_, z0_], 1), np.stack([xq+a1*s_, yq+b1*s_, z0_], 1), np.stack([xq+a1*s_, yq+b1*s_, z1_], 1), np.stack([xq+a0*s_, yq+b0*s_, z1_], 1)], 1).astype(np.float32), np.concatenate([ck, np.ones((len(z1_), 1))], 1), np.full(len(z1_), m, np.int8))
                w_ = z0_ > lq+.02
                if not w_.any(): break
                xq, yq, lq, cq, z1_ = xq[w_], yq[w_], lq[w_], cq[w_], z0_[w_]
        o = make("细格_"+name, MATSBY[g])
        if rt_: px, py, ang = rt_; a_ = math.radians(ang); c, s2 = math.cos(a_), math.sin(a_); o.rotation_euler = (0, 0, a_); o.location = (px-(px*c-py*s2), py-(px*s2+py*c), 0)
        return o
    def E5gza(gx, gy):                                                       # 数组版地面高
        i = np.clip(np.floor(gx-X0).astype(int), 0, NX-1); j = np.clip(np.floor(gy-Y0).astype(int), 0, NY-1); i2 = np.clip(np.floor((gx-X0)*2).astype(int), 0, NX*2-1); j2 = np.clip(np.floor((gy-Y0)*2).astype(int), 0, NY*2-1)
        return np.where(NEAR[i, j], SV[i2, j2]+DZ[i2, j2], G[i, j]+1.0)
    E5LEAF = {"樟": (.085, .29, .045), "混": (.06, .235, .05), "落": (.13, .34, .055), "暗": (.045, .19, .045), "竹": (.16, .36, .07)}
    def E5canopy(name, P, sp=5.2, hmin=8., hmax=12., seed=1, kinds=("樟", "混", "落"), s_=.5, D=None, pad=1.0, holes=(), clear=1.2, near=None, trunk=True):
        """成片树林：每棵树一个圆冠，合成连续林冠面（密林里只看得见冠）；林缘露树干、刷白。near(gx,gy)→bool 只做某一部分（近处 0.5 m、远处 1 m）。"""
        x0, y0 = max(X0+2, min(p[0] for p in P)-4), max(Y0+2, min(p[1] for p in P)-4); x1, y1 = min(X1-2, max(p[0] for p in P)+4), min(Y1-2, max(p[1] for p in P)+4)
        x0, y0 = math.floor(x0), math.floor(y0)
        if x1-x0 < 4 or y1-y0 < 4: return
        n1, n2 = int((x1-x0)/s_), int((y1-y0)/s_); gx, gy = np.meshgrid(x0+(np.arange(n1)+.5)*s_, y0+(np.arange(n2)+.5)*s_, indexing="ij"); H = np.full((n1, n2), -1e3); I_ = np.zeros((n1, n2), int); K_ = np.ones((n1, n2)); T_ = []; r_ = random.Random(seed*7919)
        for a in range(int(min(p[0] for p in P)/sp)-1, int(max(p[0] for p in P)/sp)+2):
            for b in range(int(min(p[1] for p in P)/sp)-1, int(max(p[1] for p in P)/sp)+2):
                q1, q2, q3, q4 = E5r(a, b, seed, 1), E5r(a, b, seed, 2), E5r(a, b, seed, 3), E5r(a, b, seed, 4); x, y = (a+.5+(q1-.5)*.75+(b % 2)*.4)*sp, (b+.5+(q2-.5)*.75)*sp
                if not E5in(P, x, y) or any(E5in(h_, x, y) for h_ in holes) or not E5ok(x, y, 3): continue
                if E5rd(x, y, clear) or E5bd(x, y): continue
                T_.append((x, y, sp*(.56+.22*q3), hmin+(hmax-hmin)*q4, kinds[int(q3*7919) % len(kinds)], .84+.32*q1))
        cols = [(1, 1, 1)]; nb1 = np.random.RandomState(seed+5).rand(97, 89)
        for x, y, R, h, kd, br in T_:
            zg = float(E5gza(np.array([x]), np.array([y]))[0]); i0, i1 = max(0, int((x-R-x0)/s_)), min(n1, int((x+R-x0)/s_)+2); j0, j1 = max(0, int((y-R-y0)/s_)), min(n2, int((y+R-y0)/s_)+2)
            if i0 >= i1 or j0 >= j1: continue
            sx, sy = gx[i0:i1, j0:j1], gy[i0:i1, j0:j1]; d2 = ((sx-x)**2+(sy-y)**2)/(R*R); bump = (nb1[(np.floor(sx).astype(int) % 97), (np.floor(sy).astype(int) % 89)]-.5)*1.5; z = np.where(d2 < 1.0+bump*.16, zg+h-(1-np.sqrt(np.clip(1-d2*.96, 0, 1)))*R*1.05+bump, -1e3); w = z > H[i0:i1, j0:j1]
            H[i0:i1, j0:j1][w] = z[w]; I_[i0:i1, j0:j1][w] = len(cols); K_[i0:i1, j0:j1][w] = (1.10-.42*d2)[w]; c = E5LEAF[kd]; cols.append((c[0]*br, c[1]*br, c[2]*br))
        H[H < -500] = np.nan; H = np.round(H/s_)*s_
        for b in E5BP:
            if b[2]+1 < x0 or b[0]-1 > x1 or b[3]+1 < y0 or b[1]-1 > y1: continue
            i0, i1 = max(0, int((b[0]-1-x0)/s_)), min(n1, int((b[2]+1-x0)/s_)+2); j0, j1 = max(0, int((b[1]-1-y0)/s_)), min(n2, int((b[3]+1-y0)/s_)+2)
            if i0 >= i1 or j0 >= j1: continue
            sx, sy = gx[i0:i1, j0:j1], gy[i0:i1, j0:j1]; m = np.zeros(sx.shape, bool)
            for ox, oy in ((0, 0), (.8, 0), (-.8, 0), (0, .8), (0, -.8)):
                m1 = np.zeros(sx.shape, bool); P_ = b[4]
                for a in range(len(P_)):
                    (xa, ya), (xb, yb) = P_[a], P_[a-1]
                    if ya != yb: m1 ^= ((ya > sy+oy) != (yb > sy+oy)) & (sx+ox < xa+(sy+oy-ya)*(xb-xa)/(yb-ya))
                m |= m1
            H[i0:i1, j0:j1][m] = np.nan
        if near is not None: H[~near(gx, gy)] = np.nan
        n_ = np.random.RandomState(seed).rand(n1, n2); nb_ = np.kron(np.random.RandomState(seed+3).rand(n1//4+1, n2//4+1), np.ones((4, 4)))[:n1, :n2]; Cc = np.array(cols)[I_]*(K_*np.where(n_ < .18, .74, np.where(n_ > .84, 1.22, 1.0)))[..., None]
        zg = E5gza(gx, gy); E5hf(name, x0, y0, s_, H, Cc, drop=np.nan_to_num(np.maximum(1., np.minimum(H-zg-2.6, np.where(K_ < .78, .5, 1.1)+.7*nb_ if s_ < .6 else 3.2+1.6*n_)), nan=1.), g=s_, seg=.5 if s_ < .6 else 2.5)
        if trunk and D is not None:
            for x, y, R, h, kd, br in T_:                                    # 近处每棵、远处只林缘画树干
                if s_ > .6 and all(E5in(P, x+dx, y+dy) for dx, dy in ((sp*1.3, 0), (-sp*1.3, 0), (0, sp*1.3), (0, -sp*1.3))): continue
                if near is not None and not bool(near(np.array([x]), np.array([y]))[0]): continue
                z = E5gz(x, y) if E5ok(x, y, 2) and NEAR[int(x-X0), int(y-Y0)] else float(G[int(x-X0), int(y-Y0)]+1)
                D.wb(x, y, z-.3, .4, .4, 1.4, 0, "#dedacd"); D.wb(x, y, z+1.1, .4, .4, h*.55, 0, "#4a3a28")
        return T_
    # ---------- 楼：局部坐标 (u 沿长向, v 向左, z 相对地坪)，支点 (px,py) 角度 ang ----------
    class E5B:
        def __init__(s, name, px=0., py=0., ang=0., z=0., stain=0.):
            s.n, s.px, s.py, s.a, s.z, s.st = name, px, py, ang, z, stain; s.mu = None; s.ts = .5; s.L = {.5: [], .2: []}; s.Q = {.5: [], .2: []}   # L: 盒；Q: 四边形(4x3, 色, mat)
        def w(s, u, v): return E5w(s.px, s.py, s.a, u, v)
        def b(s, u0, v0, z0, u1, v1, z1, col, m=0, g=.2, bt=None, top=True, sd_="NSEW"):       # g=.5 大面分块；g=.2 构件
            if s.mu is not None: u0, u1 = s.mu-u1, s.mu-u0                                     # 左右镜像（照片是从门外往里看）
            if u1-u0 < 1e-4 or v1-v0 < 1e-4 or z1-z0 < 1e-4: return
            s.L[g].append((u0, v0, z0, u1, v1, z1, E5c(col), m, (z1-z0 <= .6) if bt is None else bt, top, sd_))
        def q(s, P, col, m=0, g=.2): s.Q[g].append((P if s.mu is None else [(s.mu-p[0], p[1], p[2]) for p in P[::-1]], E5c(col), m))                          # 任意四边形（局部坐标）
        def wb(s, x, y, z, L, W, H, ang, col, m=0, g=.2):                                      # 任意角度的小方盒（中心 x,y 底 z）
            c = [E5w(x, y, ang, u, v) for u, v in ((-L/2, -W/2), (L/2, -W/2), (L/2, W/2), (-L/2, W/2))]; k = E5c(col)
            s.Q[g].append(([(p[0], p[1], z+H) for p in c], k, m)); s.Q[g].append(([(p[0], p[1], z) for p in c[::-1]], k, m))
            for a in range(4): p, r = c[a], c[(a+1) % 4]; s.Q[g].append(([(p[0], p[1], z), (r[0], r[1], z), (r[0], r[1], z+H), (p[0], p[1], z+H)], k, m))
        def bar(s, p, r, w_, col, g=.2):                                                       # 斜杆
            d = [r[k]-p[k] for k in range(3)]; l = math.sqrt(sum(k*k for k in d)) or 1; d = [k/l for k in d]; a = (0, 0, 1) if abs(d[2]) < .9 else (1, 0, 0)
            e = [d[1]*a[2]-d[2]*a[1], d[2]*a[0]-d[0]*a[2], d[0]*a[1]-d[1]*a[0]]; n = math.sqrt(sum(k*k for k in e)); e = [k/n*w_/2 for k in e]; f = [d[1]*e[2]-d[2]*e[1], d[2]*e[0]-d[0]*e[2], d[0]*e[1]-d[1]*e[0]]; k = E5c(col)
            o = [[sg*e[t]+tg*f[t] for t in range(3)] for sg, tg in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            for a in range(4): b_ = (a+1) % 4; s.Q[g].append(([tuple(p[t]+o[a][t] for t in range(3)), tuple(p[t]+o[b_][t] for t in range(3)), tuple(r[t]+o[b_][t] for t in range(3)), tuple(r[t]+o[a][t] for t in range(3))], k, 0))
        # ---- 立面坐标 (t 沿墙, d 向外, z)；pl = 墙外皮位置 ----
        def fb(s, sd_, pl, t0, t1, z0, z1, d0, d1, col, m=0, g=.2, **k):
            if t1 < t0: t0, t1 = t1, t0
            if sd_ == "S": s.b(t0, pl-d1, z0, t1, pl-d0, z1, col, m, g, **k)
            elif sd_ == "N": s.b(t0, pl+d0, z0, t1, pl+d1, z1, col, m, g, **k)
            elif sd_ == "E": s.b(pl+d0, t0, z0, pl+d1, t1, z1, col, m, g, **k)
            else: s.b(pl-d1, t0, z0, pl-d0, t1, z1, col, m, g, **k)
        def pt(s, sd_, pl, t, d, z): return {"S": (t, pl-d, z), "N": (t, pl+d, z), "E": (pl+d, t, z), "W": (pl-d, t, z)}[sd_]
        def fq(s, sd_, pl, t0, t1, z0, z1, d, col, m=0, g=.2):                                 # 贴墙四边形
            if t1 < t0: t0, t1 = t1, t0
            a, b_ = (t0, t1) if sd_ in "SE" else (t1, t0); s.q([s.pt(sd_, pl, a, d, z0), s.pt(sd_, pl, b_, d, z0), s.pt(sd_, pl, b_, d, z1), s.pt(sd_, pl, a, d, z1)], col, m, g)
        def win(s, sd_, pl, t0, t1, z0, z1, dep=.3, fr="#d9dcdb", gl="#2b3a47", n=2, tr=.3, cur=.35, seed=0, sill=None, bars=None):
            """一樘窗（写进已留好的洞里）：框、n 扇、上亮 tr；玻璃深浅不一，约 cur 的概率拉窗帘；bars=防盗栅颜色"""
            h = s.pt(sd_, pl, (t0+t1)/2, 0, z0); sx = E5r(h[0], h[1], z0, seed, s.px)
            s.fq(sd_, pl, t0, t1, z0, z1, -dep, fr); f = .08; zt = z1-(z1-z0)*tr if tr else z1; wd = (t1-t0-f)/n
            for q in range(n):
                a, b_ = t0+f+q*wd, t0+(q+1)*wd; r_ = E5r(sx, q, z0, 7); c = E5c(gl, .7+.9*r_)
                if r_ < cur: s.fq(sd_, pl, a, b_, z0+f, zt-f/2, -dep+.03, ("#b9b4a5", "#9fb0b8", "#c8c2b4", "#8f9a96")[int(r_*97) % 4], 0)
                else: s.fq(sd_, pl, a, b_, z0+f, zt-f/2, -dep+.03, c, 1)
                if tr: s.fq(sd_, pl, a, b_, zt+f/2, z1-f, -dep+.03, E5c(gl, .75+.5*r_), 1)
            if sill: s.fb(sd_, pl, t0-.1, t1+.1, z0-.12, z0, -.05, .12, sill)
            if bars:
                k = int((t1-t0)/.28)
                for q in range(k+1): t = t0+(t1-t0)*q/k; s.fq(sd_, pl, t-.03, t+.03, z0-.05, z1+.05, .1, bars)
                for z in (z0, (z0+z1)/2, z1): s.fq(sd_, pl, t0-.03, t1+.03, z-.03, z+.03, .11, bars)
        def wall(s, sd_, pl, a0, a1, z0, z1, wins, col, th=.5, g=.5, zc=None):                 # 带洞的墙皮；wins=[(t0,t1,z0,z1)]；zc(z)→色 可按高度变
            zs = sorted({z0, z1} | {min(max(q, z0), z1) for w_ in wins for q in w_[2:4]}); run = None
            def out(r):
                if r:
                    for c0, c1 in r[2]: s.fb(sd_, pl, c0, c1, r[0], r[1], -th, 0, zc((r[0]+r[1])/2) if zc else col, g=g, bt=True)
            for za, zb in zip(zs[:-1], zs[1:]):
                if zb-za < 1e-4: continue
                ho = sorted((max(w_[0], a0), min(w_[1], a1)) for w_ in wins if w_[2] < zb-1e-6 and w_[3] > za+1e-6); iv = []; t = a0
                for h0, h1 in ho:
                    if h0 > t+1e-6: iv.append((t, h0))
                    t = max(t, h1)
                if t < a1-1e-6: iv.append((t, a1))
                if run and run[2] == iv and not zc: run[1] = zb
                else: out(run); run = [za, zb, iv]
            out(run)
        def ac(s, sd_, pl, t, z, d=0.):                                                        # 空调外机 0.85x0.6x0.32，支架
            s.fb(sd_, pl, t-.42, t+.42, z, z+.6, d+.12, d+.44, "#dcddd8"); s.fq(sd_, pl, t-.34, t+.12, z+.08, z+.52, d+.45, "#4c5257"); s.fb(sd_, pl, t-.38, t+.38, z-.06, z, d, d+.4, "#8b8f90")
        def cloth(s, sd_, pl, t0, t1, z, d, seed, dens=.7):                                    # 晾衣杆 + 衣物
            s.fb(sd_, pl, t0, t1, z, z+.04, d-.02, d+.02, "#b9bdbd"); t = t0+.1; q = 0
            while t < t1-.35:
                r_ = E5r(t, z, seed, q); wd = .28+.25*r_
                if E5r(t, z, seed, q, 3) < dens: s.fb(sd_, pl, t, t+wd, z-.45-.5*E5r(q, t, z, seed, 9), z, d-.05, d+.05, E5CLO[int(r_*997) % len(E5CLO)])
                t += wd+.07; q += 1
        def rail(s, P, z, h, col, step=.3, mid=(), th=.05):                                    # 折线栏杆（局部坐标）
            for (x1, y1), (x2, y2) in zip(P[:-1], P[1:]):
                l = math.hypot(x2-x1, y2-y1); n = max(1, int(l/step))
                for zz in (h,)+tuple(mid): s.bar((x1, y1, z+zz), (x2, y2, z+zz), th*1.3, col)
                for q in range(n+1): x, y = x1+(x2-x1)*q/n, y1+(y2-y1)*q/n; s.Q[.2].append(([(x-th/2, y, z), (x+th/2, y, z), (x+th/2, y, z+h), (x-th/2, y, z+h)], E5c(col), 0)); s.Q[.2].append(([(x, y-th/2, z), (x, y+th/2, z), (x, y+th/2, z+h), (x, y-th/2, z+h)], E5c(col), 0))
        def text(s, sd_, pl, keys, tc, zc_, H, col, d=.06, gap=1.12, vert=False, m=0, wd=None): # 招牌字：按行合并的笔画；tc,zc_ = 字串中心
            n = len(keys); P = H*gap
            for q, k in enumerate(keys):
                if k is None: continue
                w_, rows = E5G[k]; rows = rows.split("."); c = H/w_
                ot, oz = (0, -(q-(n-1)/2)*P) if vert else ((q-(n-1)/2)*P*(1 if sd_ in "SE" else -1), 0)
                for r_, hx in enumerate(rows):
                    v = int(hx or "0", 16); z1 = zc_+oz+H/2-r_*c; a = 0
                    while a < w_:
                        if v >> (w_-1-a) & 1:
                            e = a
                            while e < w_ and v >> (w_-1-e) & 1: e += 1
                            f = (1 if sd_ in "SE" else -1); s.fq(sd_, pl, tc+ot+f*(a*c-H/2), tc+ot+f*(e*c-H/2), z1-c, z1, d, col, m); a = e
                        else: a += 1
        def flat(s, u0, v0, u1, v1, z, wallc, roofc, ph=.9, pw=.35, cap=None, sides="NSEW"):   # 平屋顶：防水层分格 + 女儿墙
            s.b(u0+.05, v0+.05, z-.3, u1-.05, v1-.05, z+.02, roofc, g=.5, sd_="")
            for k in sides:
                p = {"S": (u0, v0, u1, v0+pw), "N": (u0, v1-pw, u1, v1), "W": (u0, v0, u0+pw, v1), "E": (u1-pw, v0, u1, v1)}[k]; s.b(p[0], p[1], z, p[2], p[3], z+ph, wallc, g=.5)
                if cap: s.b(p[0]-.06, p[1]-.06, z+ph, p[2]+.06, p[3]+.06, z+ph+.1, cap)
        def hip(s, u0, v0, u1, v1, z, col, slope=.5, over=.6, ends="EW", fas="#d8d2c6", maxh=99., ridge="#8d3f2c", c=.5):   # 瓦屋面：0.5 m 一级；ends 里的端是坡，其余为硬山
            u0, v0, u1, v1 = u0-over, v0-over, u1+over, v1+over; n1, n2 = int(round((u1-u0)/c)), int(round((v1-v0)/c)); a, b_ = np.meshgrid((np.arange(n1)+.5)*c, (np.arange(n2)+.5)*c, indexing="ij"); d = np.minimum(b_, n2*c-b_)
            if n2 > n1 and ends == "NS": d = np.minimum(a, n1*c-a)
            if "W" in ends: d = np.minimum(d, a)
            if "E" in ends: d = np.minimum(d, n1*c-a)
            if "S" in ends and n2 <= n1 or ends == "NSEW": d = np.minimum(d, b_)
            h_ = np.round(np.minimum(d*slope, maxh)/.1)*.1; rs = np.random.RandomState(int(abs(s.px*7+u0*13+v0*3)) % 9999).rand(n1, n2); k = .93+.14*rs; k = np.where((np.floor(a/c).astype(int) % 2) == 0, k, k*.93); cc = np.array(E5c(col))*k[..., None]
            cc[h_ >= h_.max()-1e-6] = np.array(E5c(ridge))
            s.HF = getattr(s, "HF", []); s.HF.append((s.px+u0, s.py+v0, c, s.z+z+h_, cc, .25)); s.b(u0+.1, v0+.1, z-.22, u1-.1, v1-.1, z, fas, bt=True)
        def done(s):
            global V, F, C, M
            for g in (.5, .2):
                V, F, C, M = [], [], [], []; add_quads.n = 0; big = []; sm = []
                for B_ in s.L[g]: (big if g == .5 or ((B_[3]-B_[0]) > .8 and (B_[4]-B_[1]) > .8) else sm).append(B_)
                if sm:                                                       # 小盒子：整批向量化
                    A = np.array([q[:6] for q in sm]); K = np.array([q[6] for q in sm]); m_ = np.array([q[7] for q in sm]); bt = np.array([q[8] for q in sm]); jt = 1+(np.random.RandomState(len(sm)).rand(len(sm))-.5)*.05
                    u0, v0, z0, u1, v1, z1 = A.T
                    for q, ok in (([(u0, v0, z1), (u1, v0, z1), (u1, v1, z1), (u0, v1, z1)], None), ([(u0, v1, z0), (u1, v1, z0), (u1, v0, z0), (u0, v0, z0)], bt), ([(u0, v0, z0), (u1, v0, z0), (u1, v0, z1), (u0, v0, z1)], None), ([(u1, v1, z0), (u0, v1, z0), (u0, v1, z1), (u1, v1, z1)], None), ([(u1, v0, z0), (u1, v1, z0), (u1, v1, z1), (u1, v0, z1)], None), ([(u0, v1, z0), (u0, v0, z0), (u0, v0, z1), (u0, v1, z1)], None)):
                        vs = np.stack([np.stack(p, 1) for p in q], 1); cc = np.concatenate([K*jt[:, None], np.ones((len(K), 1))], 1); mm = m_
                        if ok is not None: vs, cc, mm = vs[ok], cc[ok], mm[ok]
                        if len(vs): add_quads(vs+np.array([s.px, s.py, s.z]), cc, mm.astype(np.int8))
                for u0, v0, z0, u1, v1, z1, col, m, bt, top, sds in big:
                    def tile(o, e1, e2, l1, l2, st1, st2, seed, stain):
                        k1, k2 = max(1, int(round(l1/st1))), max(1, int(round(l2/st2))); a, b_ = np.meshgrid(np.arange(k1), np.arange(k2), indexing="ij"); a, b_ = a.ravel(), b_.ravel(); d1, d2 = l1/k1, l2/k2; o_ = np.array(o)+np.array([s.px, s.py, s.z]); e1, e2 = np.array(e1, float), np.array(e2, float)
                        P = [o_+(a+p)[:, None]*d1*e1+(b_+r)[:, None]*d2*e2 for p, r in ((0, 0), (1, 0), (1, 1), (0, 1))]
                        ga = np.floor((P[0]@np.array([12.9, 7.7, 0.]))*2).astype(np.int64); gz_ = np.floor(P[0][:, 2]*2).astype(np.int64)
                        k = 1+((((ga*73856093) ^ (gz_*19349663)) & 0xffff)/65535.-.5)*.09
                        if stain: h = ((ga*2654435761) >> 7 & 0xff)/255.; k = k*(1-stain*np.where(h < .33, 1., np.where(h < .6, .35, 0.))*(.55+.45*np.sin(gz_*.7+h*30)))
                        add_quads(np.stack(P, 1), np.concatenate([np.array(col)[None, :]*k[:, None], np.ones((len(k), 1))], 1), np.full(len(k), m, np.int8))
                    l, w_, h = u1-u0, v1-v0, z1-z0; ts = s.ts if g == .5 else 99.
                    if top: tile((u0, v0, z1), (1, 0, 0), (0, 1, 0), l, w_, .5, .5, 1, 0)
                    if bt: tile((u0, v1, z0), (1, 0, 0), (0, -1, 0), l, w_, 99., 99., 2, 0)
                    if "S" in sds: tile((u0, v0, z0), (1, 0, 0), (0, 0, 1), l, h, ts, ts, 3, s.st)
                    if "N" in sds: tile((u1, v1, z0), (-1, 0, 0), (0, 0, 1), l, h, ts, ts, 4, s.st)
                    if "E" in sds: tile((u1, v0, z0), (0, 1, 0), (0, 0, 1), w_, h, ts, ts, 5, s.st)
                    if "W" in sds: tile((u0, v1, z0), (0, -1, 0), (0, 0, 1), w_, h, ts, ts, 6, s.st)
                if s.Q[g]:
                    vs = np.array([q[0] for q in s.Q[g]], np.float64)+np.array([s.px, s.py, s.z]); add_quads(vs, np.array([q[1]+(1.,) for q in s.Q[g]]), np.array([q[2] for q in s.Q[g]], np.int8))
                if V:
                    V[:] = [v_.astype(np.float32) for v_ in V]; o = make("细格_%s_%s" % (s.n, "体" if g == .5 else "件"), MATSBY[g]); s._r(o)
            for q, h_ in enumerate(getattr(s, "HF", [])): E5hf("%s_瓦%d" % (s.n, q), *h_[:5], drop=h_[5], rt_=(s.px, s.py, s.a))
        def _r(s, o):
            if abs(s.a) > 1e-6: a_ = math.radians(s.a); c, s2 = math.cos(a_), math.sin(a_); o.rotation_euler = (0, 0, a_); o.location = (s.px-(s.px*c-s.py*s2), s.py-(s.px*s2+s.py*c), 0)
    E5CLO = ("#e9e9e6", "#3c5f9a", "#b8433f", "#2c3038", "#e3b7c0", "#7fa7c9", "#d9c36a", "#6a8f6c", "#8a6aa0", "#f2f2ee", "#454b57", "#c97f4f")
    def E5zb(P, q=.5): z = [E5gz(*p) for p in P if E5ok(*p, 2)]; return round(sum(z)/len(z)/q)*q if z else None                 # 楼的地坪高
    # ---------- 小品 ----------
    def E5park(D, x, y, ang, n, kind="b", step=.62, fill=.85, seed=1):       # 一排停车：b 单车 e 电动车 m 混；沿 ang 排
        for q in range(n):
            if E5r(q, x, y, seed) > fill: continue
            a, b = E5w(x, y, ang, q*step+.1*E5r(q, seed), .2*(E5r(q, seed, 5)-.5)); f = kind if kind != "m" else ("e" if E5r(q, x, seed, 8) < .45 else "b")
            if E5ok(a, b, 3): (ebike if f == "e" else bike)(D, a, b, ang+90+(E5r(q, seed, 2)-.5)*18)
    def E5people(D, L, n, seed=1, w=3., both=True):                          # 沿线三两成群
        T_ = sum(math.hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(L[:-1], L[1:])); q = 0; k = 0
        while q < n and k < n*3:
            k += 1; p = E5walk(L, 1e9, s0=T_*E5r(k, seed, 1)*.999)
            if not p: continue
            x, y, a = p[0]; g = 1+int(E5r(k, seed, 2)*3); off = (E5r(k, seed, 3)-.5)*w; fl = 180 if both and E5r(k, seed, 4) < .5 else 0
            for t in range(g):
                u, v = E5w(x, y, a, .35*E5r(k, t, 6)-.2, off+t*.75)
                if E5ok(u, v, 3) and not E5bd(u, v): person(D, u, v, a+fl, seed=k*31+t*7+seed*101)
                q += 1
    def E5bush(D, x, y, r=.8, col="#3f7a30", z=None):                        # 修剪球形灌木（0.2 m 格）
        z = E5gz(x, y) if z is None else z; c = E5c(col); n = int(r/.2)+1; i0, j0, k0 = int(math.floor((x-X0)/.2)), int(math.floor((y-Y0)/.2)), int(z/.2)
        for a in range(-n, n+1):
            for b in range(-n, n+1):
                for k in range(0, 2*n+1):
                    d = math.sqrt(a*a+b*b+(k-n+1)**2)*.2
                    if r-.32 < d <= r: q = (.74, .9, 1., 1.12)[int(_hsh(i0+a, j0+b, k)*4) % 4]*(.72+.3*k/(2*n)); D[(i0+a, j0+b, k0+k)] = (c[0]*q, c[1]*q, c[2]*q, 0)
    def E5thermos(D, x, y, ang, n, seed=1, step=.34):                        # 一排热水瓶 [OK论坛、大众点评：开水房前、五食堂墙根]
        for q in range(n):
            if E5r(q, seed, x) > .82: continue
            a, b = E5w(x, y, ang, q*step, .3*(E5r(q, seed, 3)-.5)); z = E5gz(a, b); c = ("#2f78c4", "#4a96d8", "#2f78c4", "#3aa6b0", "#c93a55", "#8fc95a", "#d98fb0", "#6a6fc0")[int(E5r(q, seed, 4)*8) % 8]; D.wb(a, b, z, .22, .22, .34, 0, c); D.wb(a, b, z+.34, .14, .14, .12, 0, "#dfe3e4")
    def E5shed(B_, x, y, ang, L, W, col="#c9cdca", post="#8f9698", h=2.4, rust=0.):       # 单坡车棚
        z = E5gz(x, y); n = max(2, int(L/3.6)+1)
        for q in range(n): a, b = E5w(x, y, ang, -L/2+.2+(L-.4)*q/(n-1), -W*.25); B_.wb(a, b, z, .14, .14, h, ang, post)
        for q in range(n): p, r = E5w(x, y, ang, -L/2+.2+(L-.4)*q/(n-1), -W/2), E5w(x, y, ang, -L/2+.2+(L-.4)*q/(n-1), W/2); B_.bar((p[0], p[1], z+h+.1), (r[0], r[1], z+h+.5), .12, post)
        k = int(L/.5)
        for q in range(k):
            P = [E5w(x, y, ang, -L/2+q*L/k, -W/2), E5w(x, y, ang, -L/2+(q+1)*L/k, -W/2), E5w(x, y, ang, -L/2+(q+1)*L/k, W/2), E5w(x, y, ang, -L/2+q*L/k, W/2)]; Z = (z+h+.15, z+h+.15, z+h+.6, z+h+.6)
            c = E5c(col, .93 if q % 2 else 1.04)
            if rust and E5r(q, x, y) < rust: c = E5c("#a9805c")
            for f in range(4): t0, t1 = f/4, (f+1)/4; m = lambda i_, j_, t: tuple((P[i_][o]*(1-t)+P[j_][o]*t) if o < 2 else Z[i_]*(1-t)+Z[j_]*t for o in range(3)); B_.q([m(0, 3, t0), m(1, 2, t0), m(1, 2, t1), m(0, 3, t1)], c)
    def E5street(rid, w, side=2.2, curb="#c9c5bb", pave="#b7aea0", alt=None, sides=(1, -1), L=None, col=None, both=True):    # 一条路：路面、路缘石、人行道（避开所有道路与楼）
        L = L or E5ROAD[rid]["line"]; q = E5dist(L, w/2+side+1.5)
        if q is None: return
        si, sj, d = q; m = (d > w/2) & (d <= w/2+side) & ~E5RM[si, sj] & ~E5BM[si, sj]; k = m & (d <= w/2+.5); n_ = E5noise(si, sj); c = np.empty(d.shape+(3,)); c[:] = E5c(pave); c[E5noise(si, sj, 3) < .3] = E5c(alt or pave, .9); c[k] = E5c(curb); c *= (1+(n_-.5)*.12)[..., None]
        COL05[si, sj][m] = c[m]; LIFT[si, sj][m] = .15
        if col: r_ = d <= w/2; COL05[si, sj][r_] = (np.array(E5c(col))*(1+(n_-.5)*.10)[..., None])[r_]
    # ====================== early：改底图数据 ======================
    # N12 不是房子：V02_t4、军训航拍看清是看台西北的水泥停车场 → 删楼，改铺地
    sd["buildings"][:] = [b for b in sd["buildings"] if b["id"] != 9100012]
    for _b in sd["buildings"]: E5addbp(_b["poly"])
    for _i in (9000015, 9100011): CUSTOM.add(_i)
    # 佳山山脚公路（公园路）：量测 R34 东段线位粗，x>254 改用 OSM 中线（与 google 影像吻合）；两条线重合，只留一条
    if "R34" in E5ROAD:
        E5ROAD["R34"]["line"] = [p for p in E5ROAD["R34"]["line"] if p[0] < 260]+[(290, -213), (316, -187), (346, -151), (362, -140), (379, -134), (402, -131), (469, -123), (501, -117), (532, -112)]; E5ROAD["R34"]["w"] = 10
    if 376384841 in E5ROAD: E5ROAD[376384841]["line"] = [p for p in E5ROAD[376384841]["line"] if p[0] <= -205]
    if 706315223 in E5ROAD: E5ROAD[706315223]["skip"] = True                 # 与 R25 重复
    if "R22" in E5ROAD: E5ROAD["R22"]["col"] = "#5d5f61"
    E5ZF = 24.2                                                              # 田径场面高（DEM 23–26 取中，估）
    E5TRK = [(133.2+45.9*math.cos(math.radians(a)), -161+45.9*math.sin(math.radians(a))) for a in range(0, 181, 6)]+[(133.2+45.9*math.cos(math.radians(a)), -245.2+45.9*math.sin(math.radians(a))) for a in range(180, 361, 6)]
    E5TRK2 = [(85.5, -131.5), (98.5, -127), (101, -150), (101, -282), (79.8, -282), (79.8, -256), (86.8, -256), (86.8, -150)]    # 西直道起跑区、西南整块红
    E5FLD = [(79, -296), (188, -296), (188, -240), (190, -205), (188, -160), (183, -140), (168, -120), (150, -110), (143, -106.5), (113, -106.5), (96, -118), (84, -130), (84, -156), (86.5, -157), (86.5, -256), (79, -256)]
    E5shp(E5FLD); E5shp([(44, -300), (74.5, -300), (74.5, -240), (30, -236), (28, -248), (40, -262)]); E5shp([(60, -256), (88, -256), (88, -156), (60, -156)])
    E5shp([(50, -190), (73, -190), (73, -136), (50, -136)])
    E5shp([(117, -99), (140, -87), (139, -109), (121, -109)])                # 北门门前
    E5GT = (130.2, -109.0, 0.0)                                              # 北门支点：v+ = 门外（正北）[google z20 提亮后可见：石墩在 (124.5,-110)(129,-109.5)(131.5,-109.5)，门前绿塑胶到 (119,-98)–(131,-92) 一线石球]
    E5GF = [(118.5, -98.3), (131.5, -91.8), (140, -88.5), (139.5, -108.6), (121.8, -108.6)]
    if "R04" in E5ROAD: E5ROAD["R04"]["line"] = [(122.8, -91.8) if abs(p[0]-121.3) < 1 else ((95.4, -106.3) if abs(p[0]-95.4) < 1 else p) for p in E5ROAD["R04"]["line"]]
    if "R22" in E5ROAD: E5ROAD["R22"]["line"] = E5ROAD["R22"]["line"][:-1]+[(122.8, -91.8)]
if PHASE == "ground":
    flatten(E5FLD, E5ZF, 5); _p = [(46, -246.8), (71.4, -246.8), (71.4, -297.2), (46, -297.2)]
    flatten([(30, -239), (74.8, -239), (74.8, -301), (42, -301)], 24.0, 5)
    _q = E5mask(_p, 1.0)
    if _q is not None: S1[_q[0], _q[1]][_q[2]] = 22.9
    flatten([(50, -188), (72, -188), (72, -138), (50, -138)], 23.6, 5)       # 看台西北停车场
    flatten(E5GF, 23.2, 4)
if PHASE == "ground05":
    E5RM = np.zeros((NX*2, NY*2), bool); E5BM = np.zeros((NX*2, NY*2), bool)
    for r in sd["roads"]:
        w_ = r.get("w") or ROADW.get(r["kind"])
        if not w_ or r.get("skip") or r.get("area"): continue
        q = E5dist(r["line"], w_/2)
        if q is not None: E5RM[q[0], q[1]] |= q[2] <= w_/2
    for b in E5BP:
        q = E5mask(b[4])
        if q is not None: E5BM[q[0], q[1]] |= q[2]
    # ---- 田径场 ----
    E5paint(E5FLD, "#a39e93", var=.08, alt=("#8f8b80", .15))                  # 外缘水泥地坪
    E5paint([(133.2+(p[0]-133.2)*1.0, p[1]) for p in E5TRK], "#b9482f", var=.05, alt=("#ad4229", .12)); E5paint(E5TRK2, "#b9482f", var=.05, alt=("#ad4229", .12))
    E5paint([(100, -117), (116, -112), (150, -112), (166, -122), (150, -119), (116, -119)], "#b04930", var=.06)
    for q in range(28):                                                       # 草皮横条：每条 4 m 深浅相间 [google z20 量]
        y1 = -149.8-4*q; y0 = max(-259.5, y1-4)
        if y0 < y1: E5paint([(97.5, y0), (169, y0), (169, y1), (97.5, y1)], "#3f8a35" if (q % 2 == 0) else "#5aa845", var=.07)
    for sg in (1, -1): E5paint([(133.7+sg*x, y) for x, y in ((28, -262), (4.2, -262), (4.6, -266), (6, -270), (9.8, -277.2))], "#7f8a4a", var=.14, alt=("#94905a", .3))   # 南端两块三角草地（草稀、发黄）
    E5paint([(114.5, -118), (120, -115.8), (133, -114.6), (144.5, -116), (143.8, -110), (114.5, -108.3)], "#3f9a86", var=.05)      # 门内青绿小场地 [L02b；google]
    for P in ([(181.2, -171), (184, -171), (184, -160), (181.2, -160)], [(180.4, -238), (183.2, -238), (183.2, -228), (180.4, -228)]): E5paint(P, "#d3bd8c", var=.10)                                 # 跳远沙坑
    # ---- 北门门前：绿塑胶 + 黄脚印 [BV1jX4y147dt 2026] ----
    E5paint([(114, -96), (142, -82), (142, -92), (118, -102)], "#b3a48e", var=.08, alt=("#a3937d", .3), only=~E5RM); E5paint(E5GF, "#2f9a78", var=.05, only=~E5RM)      # 石球外侧一条砖铺，再外是路
    # ---- 泳池四周旧水泥地：开裂、深浅补丁 [小马生活泳池 3 张] ----
    E5paint([(30, -239), (74.8, -239), (74.8, -301), (42, -301), (42, -262)], "#8d877c", var=.12, alt=("#77736a", .22), grid=(5, .8)); E5paint([(44.5, -245.4), (73, -245.4), (73, -298.6), (44.5, -298.6)], "#c3bcae", var=.08, alt=("#a9a396", .2)); E5paint([(46.4, -247), (71.2, -247), (71.2, -297), (46.4, -297)], "#1f4a35", var=.02, mat=2)
    E5paint([(50, -188), (72, -188), (72, -138), (50, -138)], "#9c978c", var=.08, alt=("#88847a", .15), grid=(4, .85), only=~E5BM)                        # 看台西北水泥停车场
if PHASE == "fine":
    # ====================== 场地标线 ======================
    _w = "#efeee6"
    for q in range(9):                                                        # 8 道：半圆 R=36+1.22q
        r = 36+1.22*q; wd = .11
        for x in (133.2-r, 133.2+r): E5line([(x, -245.2), (x, -161)], wd, _w, step=6)
        E5arc(133.2, -161, r, 0, 180, wd, _w); E5arc(133.2, -245.2, r, 180, 360, wd, _w)
        E5line([(133.2-r, -161), (133.2-r, -133.5)], wd, _w, step=6)           # 西直道起跑区
    E5line([(86.8, -133), (97.6, -133)], .14); E5line([(86.8, -137), (97.6, -137)], .14); E5line([(86.8, -247), (97.4, -247)], .2); E5line([(86.8, -147), (97.4, -147)], .12)
    for q in range(8): x = 133.2-36-1.22*(q+.5); E5line([(x, -134.6), (x, -133.8)], .5)          # 道号点
    E5line([(113, -144), (158, -144), (158, -145.6), (113, -145.6), (113, -144)], .1); E5line([(116, -147.5), (125, -147.5)], .5, dash=(.5, .25)); E5line([(141, -147.5), (150, -147.5)], .5, dash=(.5, .25))
    E5line([(99.5, -152), (167.5, -152), (167.5, -257.4), (99.5, -257.4), (99.5, -152)], .16); E5line([(99.5, -204.5), (167.5, -204.5)], .16); E5arc(133.5, -204.5, 9.2, 0, 360, .16); E5gq(E5rect(133.5, -204.5, 0, -.25, -.25, .25, .25), _w)
    for sg, y in ((1, -152), (-1, -257.4)):
        E5line([(113.2, y), (113.2, y-sg*16.5), (153.3, y-sg*16.5), (153.3, y)], .16); E5line([(124.2, y), (124.2, y-sg*5.5), (142.4, y-sg*5.5), (142.4, y)], .16)
        E5arc(133.3, y-sg*11, 9.2, (-90-53)*sg, (-90+53)*sg, .16); E5gq(E5rect(133.3, y-sg*11, 0, -.2, -.2, .2, .2), _w)
        for x, a in ((99.5, 0 if sg < 0 else -90), (167.5, 90 if sg < 0 else 180)): E5arc(x, y, 1., a, a+90, .16, n=4)
    P_ = E5B("田径场_构件"); W_ = E5B("看台", stain=.10)
    def _goal(x, y, ang, w, h, d, z=E5ZF, col="#eef0ee"):                      # 球门：白管框 + 稀疏白网；ang=开口朝向
        a, b, c, e = E5w(x, y, ang, 0, -w/2), E5w(x, y, ang, 0, w/2), E5w(x, y, ang, -d, -w/2), E5w(x, y, ang, -d, w/2)
        for p, r in (((*a, z), (*a, z+h)), ((*b, z), (*b, z+h)), ((*a, z+h), (*b, z+h))): P_.bar(p, r, .13, col)
        for p, r in (((*a, z+h), (*c, z+.05)), ((*b, z+h), (*e, z+.05)), ((*c, z+.06), (*e, z+.06)), ((*a, z+.06), (*c, z+.06)), ((*b, z+.06), (*e, z+.06))): P_.bar(p, r, .08, col)
        for q in range(1, int(w/.6)): t = q*.6/w; p = [a[k]+(b[k]-a[k])*t for k in (0, 1)]; r = [c[k]+(e[k]-c[k])*t for k in (0, 1)]; P_.bar((*p, z+h), (*r, z+.05), .025, "#d5dad8")
        for q in range(1, 5): t = q/5; P_.bar((a[0]+(c[0]-a[0])*t, a[1]+(c[1]-a[1])*t, z+h*(1-t)), (b[0]+(e[0]-b[0])*t, b[1]+(e[1]-b[1])*t, z+h*(1-t)), .025, "#d5dad8")
    if E5ok(133, -205, 8):
        _goal(133.4, -151.6, -90, 7.4, 2.44, 1.8); _goal(133.4, -257.8, 90, 7.4, 2.44, 1.8)
        for y in (-177.3, -229): _goal(98.9, y, 0, 5.3, 2.0, 1.3); _goal(168.1, y, 180, 5.3, 2.0, 1.3)
        _goal(113.0, -247, 0, 3., 2., 1.); _goal(153.8, -247, 180, 3., 2., 1.)
    # ---- 东、南外缘：毛石挡墙 + 三级水泥坐台，墙顶林边一排蓝白小牌 [小马生活南侧/水塔图] ----
    _L = [(183.5, -160), (185.8, -180), (186.5, -205), (185.5, -238), (182.5, -258), (176, -272), (166, -283), (153, -290), (138, -293.4), (124, -293), (110, -289)]
    for q, (x, y, a) in enumerate(E5walk(_L, 1.5)):
        if not E5ok(x, y, 4): continue
        for k in range(3): p = E5w(x, y, a, 0, .55*k*(1)); P_.wb(p[0], p[1], E5ZF, 1.52, .6, .4*(k+1), a, ("#b3ad9f", "#aba596", "#a39d8f")[k])
        p = E5w(x, y, a, 0, 1.9); P_.wb(p[0], p[1], E5ZF-.5, 1.52, .5, 2.2+.2*E5r(q, 1), a, ("#857a6b", "#93877a", "#786f62", "#8a8073")[int(E5r(q, 2)*4)])
        if q % 5 == 2: p = E5w(x, y, a, 0, 2.3); P_.wb(p[0], p[1], E5ZF+1.4, .06, .06, 1.2, a, "#c9cdd0"); P_.wb(p[0], p[1], E5ZF+2.3, .7, .08, .7, a, "#e8ecee"); P_.wb(*E5w(*p, a, 0, .06), E5ZF+2.45, .5, .06, .35, a, "#2f6db5")
    # ---- 围栏：场地北缘、东北缘绿色铁栅 [小马生活南北侧；ND 跑步照]；场边单双杠、肋木架 ----
    def _fence(L, h=2.2, col="#2b7a5e", step=2.4):
        for (x1, y1), (x2, y2) in zip(L[:-1], L[1:]):
            l = math.hypot(x2-x1, y2-y1); n = max(1, int(l/step))
            for q in range(n):
                p = [(x1+(x2-x1)*(q+t)/n, y1+(y2-y1)*(q+t)/n) for t in (0, 1)]
                if not (E5ok(*p[0], 2) and E5ok(*p[1], 2)): continue
                z = [E5gz(*k) for k in p]; P_.bar((*p[0], z[0]), (*p[0], z[0]+h), .12, col)
                for f in (.15, .62, .97): P_.bar((*p[0], z[0]+h*f), (*p[1], z[1]+h*f), .07, col)
                for k in range(1, 9): t = k/9; a = [p[0][o]+(p[1][o]-p[0][o])*t for o in (0, 1)]; zz = z[0]+(z[1]-z[0])*t; P_.bar((*a, zz+.1), (*a, zz+h*.97), .035, col)
    _gw = lambda u, v: E5w(*E5GT, u, v)
    _fence([(84, -157), (83.6, -131), (96, -118.5), (112, -108.5), (114.5, -108), (122.5, -109)]); _fence([(138.2, -109), (144.5, -110), (152, -112.5), (166, -121.5), (180, -138), (184.5, -158)])
    for x, y, a in ((104, -113.5, 28), (108, -112.4, 28), (150, -114.6, -28)):                 # 肋木架（青绿）[确良裤衩子]
        if not E5ok(x, y, 4): continue
        for u in (-1.2, 0, 1.2): p = E5w(x, y, a, u, 0); P_.bar((*p, E5ZF), (*p, E5ZF+3), .1, "#3fa896")
        for k in range(1, 15): P_.bar((*E5w(x, y, a, -1.2, 0), E5ZF+k*.2), (*E5w(x, y, a, 1.2, 0), E5ZF+k*.2), .05, "#4fb8a6")
    for q in range(4):                                                       # 单杠、双杠
        x, y = 156+q*3.0, -114.5-q*2.2
        if E5ok(x, y, 4):
            for u in (-1, 1): P_.bar((*E5w(x, y, -36, u, 0), E5ZF), (*E5w(x, y, -36, u, 0), E5ZF+2.2-.3*(q % 2)), .09, "#3a9b8a")
            P_.bar((*E5w(x, y, -36, -1, 0), E5ZF+2.2-.3*(q % 2)), (*E5w(x, y, -36, 1, 0), E5ZF+2.2-.3*(q % 2)), .07, "#c9cdd0")
    # ====================== 西看台 M15（世界坐标，南北向）======================
    # 东立面、北端、罩棚：长歌梦中近照、OK论坛东面全景与北端斜视、易班航拍；西立面无近照，按底层米黄墙+同样方窗延续
    if E5ok(75, -205, 14):
        zf = E5ZF; CR, CW, CG = "#e6dcbb", "#efeee8", "#b5ad9d"
        def _side(y0, y1, sg):                                                # 南北两翼：底层用房 + 露天座席
            wins = []; y = y0+1.6
            while y+1.3 < y1-.8: wins.append((y, y+1.25, 1.1, 2.2)); y += 3.05
            dr = [(y1-4.4, y1-.8, 0, 2.5)] if sg > 0 else []                  # 北端三扇灰铁门 [OK论坛北端斜视]
            wins = [w for w in wins if not dr or w[1] < dr[0][0]]
            W_.z = zf; W_.wall("E", 83.4, y0, y1, 0, 2.9, wins+dr, CR); W_.b(73.0, y0, 0, 82.9, y1, 2.6, CR, g=.5, sd_="NS", top=False)
            for w in wins: W_.win("E", 83.4, *w, fr="#eeeeea", gl="#33414d", n=2, tr=0, bars="#d8dad8", cur=.25)
            for w in dr:
                W_.fq("E", 83.4, w[0], w[1], w[2], w[3], -.2, "#c9ced0")
                for k in range(1, 3): t = w[0]+(w[1]-w[0])*k/3; W_.fq("E", 83.4, t-.04, t+.04, w[2], w[3], -.18, "#8d9496")
            for q, w in enumerate(wins):
                if q % 3 == 1: W_.fq("E", 83.4, w[1]+.5, w[1]+1.3, 1.6, 2.0, .04, "#2f7fc4")       # 蓝色门牌
            W_.b(82.2, y0, 2.9, 84.1, y1, 3.15, CW, bt=True); W_.rail([(84.0, y0+.1), (84.0, y1-.1)], 3.15, .95, "#c3c7c6", .45, (.5,))
            for k in range(8): x = 82.0-1.1*k; W_.b(x-1.1, y0, 2.6, x, y1, 3.15+.42*(k+1), ("#bdb6a6", "#b2ab9b")[k % 2], g=.5); W_.b(x-.16, y0, 3.15+.42*(k+1), x-.02, y1, 3.15+.42*(k+1)+.03, "#8f897b")    # 座席 8 级（近照数 7–8 级）
            zt = 3.15+.42*8; W_.b(72.8, y0, 0, 73.3, y1, zt+.5, CR, g=.5); W_.rail([(73.05, y0), (73.05, y1)], zt+.5, .8, "#b9bebd", .6)
            for y in ((y1-.35, y1) if sg > 0 else (y0, y0+.35)),:             # 端头挡墙：随座席斜下
                for k in range(8): x = 82.0-1.1*k; W_.b(x-1.1, y[0], 0, x, y[1], 3.15+.42*(k+1)+.7, CR)
            ys = (y0+y1)/2                                                    # 竖向走道：半级台阶
            for k in range(8): x = 82.0-1.1*k; W_.b(x-.55, ys-.7, 3.15+.42*k, x, ys+.7, 3.15+.42*(k+.5), "#cfc8b9")
            w2 = [(y0+2+3.05*k, y0+3.25+3.05*k, 1.2, 2.3) for k in range(int((y1-y0-4)/3.05))]
            for w in w2: W_.fq("W", 72.8, w[0], w[1], w[2], w[3], .02, "#d8dad6"); W_.fq("W", 72.8, w[0]+.1, w[1]-.1, w[2]+.1, w[3]-.1, .04, "#33404b", 1)
        _side(-187.2, -158, 1); _side(-255, -223.4, -1)
        # 中段：前沿外弧，底层三个深色门洞，上面座席、敞廊、空间网架罩棚
        def _arc(y): return 84.4+1.9*max(0., 1-((y+205.2)/18.4)**2)
        for q in range(12):                                                   # 弧面分 12 段
            y0, y1 = -223.4+36.2*q/12, -223.4+36.2*(q+1)/12; x = round(_arc((y0+y1)/2)/.1)*.1; mid = 4 <= q <= 7
            if mid and q != 7: W_.b(80, y0+.2, 0, x-1.2, y1-.2, 2.9, "#2c2b2a"); W_.b(x-1.3, y0+.5, 0, x-1.1, y1-.5, 2.5, "#3b3532"); W_.b(x-.45, y0-.22, 0, x, y0+.22, 3.0, CR); W_.b(x-.45, y1-.22, 0, x, y1+.22, 3.0, CR)
            else:
                ym = (y0+y1)/2; W_.wall("E", x, y0, y1, 0, 3.1, [(ym-.55, ym+.55, 1., 2.6)], CR); W_.win("E", x, ym-.55, ym+.55, 1., 2.6, fr="#f0f0ec", n=2, tr=.3, bars="#dfe1df"); W_.b(80, y0, 0, x-.5, y1, 3.1, CR, g=.5, sd_="NS", top=False)
            W_.b(80, y0, 3.1, x+.5, y1, 3.5, CW, bt=True); W_.b(x+.2, y0, 3.5, x+.5, y1, 4.1, CR)                                  # 白色挑台外弧、矮栏板
            W_.rail([(x+.35, y0), (x+.35, y1)], 4.1, .55, "#b7bcbb", .5)
        W_.b(73.6, -223.4, 0, 80, -187.2, 3.5, CR, g=.5, top=False)
        for k in range(7): x = 82.6-1.15*k; W_.b(x-1.15, -221.6, 3.5, x, -189, 3.5+.42*(k+1), ("#bdb6a6", "#b2ab9b")[k % 2], g=.5); W_.b(x-.16, -221.6, 3.5+.42*(k+1), x-.02, -189, 3.53+.42*(k+1), "#8f897b")
        W_.b(82.6, -223.2, 3.5, 84.2, -187.4, 3.52, "#c4bdae", g=.5)
        for sg in (1, -1):                                                   # 中段与两翼之间：阶梯状斜矮墙 + 上行梯段 [知乎近照]
            y = -187.4 if sg > 0 else -223.2
            for k in range(9): x = 83.8-1.15*k; W_.b(x-1.15, y-.25-(1.5 if sg > 0 else 0), 3.4, x, y+.25+(1.5 if sg < 0 else 0), 3.6+.45*k, "#cbc3b2"); W_.b(x-1.15, y-.18, 3.4, x, y+.18, 4.5+.45*k, CR)
        # 后部两层体块 + 上层方柱敞廊（9 开间，柱距约 4 m）
        W_.b(63.4, -222.4, -1, 74.4, -188.2, 6.4, CR, g=.5); W_.b(63.2, -222.6, 6.4, 74.6, -188, 6.7, CW, bt=True)
        for q in range(10):
            y = -221.4+q*3.58
            for x in (74.0, 69.0, 64.2): W_.b(x-.28, y-.28, 6.7, x+.28, y+.28, 10.4, CR, g=.5)
            W_.b(63.9, y-.2, 9.8, 74.3, y+.2, 10.4, CR)
        for x in (74.0, 64.2): W_.b(x-.3, -221.8, 9.9, x+.3, -188.8, 10.6, CR, g=.5, bt=True)
        W_.rail([(74.3, -221.4), (74.3, -189.2)], 6.7, .95, "#c9cdcc", .4, (.5,))
        for q in range(8):                                                   # 体块西面窗（无近照，按东面窗型延续）
            y = -219+q*4.1
            for z in (1., 4.): W_.fq("W", 63.4, y, y+1.6, z, z+1.5, .02, "#e6e8e4"); W_.fq("W", 63.4, y+.1, y+1.5, z+.1, z+1.4, .04, "#33404b", 1)
        # 罩棚：灰钢管空间网架，前端高、后端低；顶面浅灰白微弧，东缘外弧 [易班航拍、OK论坛]
        zr = lambda x, y: 10.9+(x-62.5)*.098-((y+205.2)/18.2)**2*.35
        nx, ny = 48, 74; gx, gy = np.meshgrid(62.5+(np.arange(nx)+.5)*.5, -223.3+(np.arange(ny)+.5)*.5, indexing="ij"); H_ = zf+zr(gx, gy)+.9; edge = 84.2+1.95*np.clip(1-((gy+205.2)/18.2)**2, 0, 1); H_[gx > edge] = np.nan; H_[gy > -187] = np.nan
        c_ = np.empty(H_.shape+(3,)); c_[:] = E5c("#d3cbc0"); c_ *= (1+(np.random.RandomState(5).rand(nx, ny)-.5)*.05-.05*((np.floor(gy*2).astype(int) % 6) == 0))[..., None]; E5hf("看台_罩棚", 62.5, -223.3, .5, np.round(H_/.1)*.1, c_, drop=.45)
        SL = "#9aa1a4"; N1, N2 = 9, 13; X_ = lambda q, y: 62.9+(_arc(y)-.4-62.9)*q/N1; Yq = lambda r: -222.6+35*r/N2
        for q in range(N1+1):
            for r in range(N2+1):
                y = Yq(r); x = X_(q, y); p = (x, y, zr(x, y)+.35)
                if q < N1: x2 = X_(q+1, y); W_.bar(p, (x2, y, zr(x2, y)+.35), .10, SL)
                if r < N2: y2 = Yq(r+1); x2 = X_(q, y2); W_.bar(p, (x2, y2, zr(x2, y2)+.35), .10, SL)
                if q < N1 and r < N2:
                    ym = Yq(r+.5); xm = X_(q+.5, ym); lo = (xm, ym, zr(xm, ym)-.9)
                    for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)): ya = Yq(r+b); xa = X_(q+a, ya); W_.bar(lo, (xa, ya, zr(xa, ya)+.35), .07, SL)
                    if q < N1-1: x2 = X_(q+1.5, ym); W_.bar(lo, (x2, ym, zr(x2, ym)-.9), .09, SL)
                    if r < N2-1: y2 = Yq(r+1.5); x2 = X_(q+.5, y2); W_.bar(lo, (x2, y2, zr(x2, y2)-.9), .09, SL)
        for q in range(0, 10, 1):                                            # 柱头斜撑
            y = -221.4+q*3.58
            for dx, dy in ((2.2, 1.2), (2.2, -1.2), (-1.8, 1.2), (-1.8, -1.2)): W_.bar((74, y, 10.5), (74+dx, min(max(y+dy, -222.5), -187.8), zr(74+dx, y)-.8), .1, SL)
    W_.done()
    # ====================== 田径场北门（v+ 朝外）[小马生活 2019 正面；BV1jX4y147dt 2026 绿台阶] ======================
    if E5ok(E5GT[0], E5GT[1], 16):
        g_ = E5B("田径场北门", *E5GT, z=23.2); g_.mu = 4.25; RD, GN, ST = "#6a2f28", "#2b7f68", "#2f9a78"; T_ = 1.0
        g_.b(-9, -2.6, -.6, 13, 0, T_, "#8d8779", g=.5, top=False); g_.b(-7, -2.6, T_-.06, 11, .2, T_+.02, ST, g=.5)
        def _pier(u, w, h): g_.b(u-w/2, -.45, 0, u+w/2, .45, T_+h, RD, g=.5); g_.b(u-w/2-.06, -.5, T_+h, u+w/2+.06, .5, T_+h+.12, "#7d3a31")
        for u, h in ((-3.2, 3.0), (2.6, 3.0), (5.9, 3.1), (11.2, 3.0)): _pier(u, .8, h)
        g_.b(3.0, -.3, 0, 5.5, .3, T_+2.3, RD, g=.5); g_.fq("N", .3, 3.35, 5.15, T_+1.0, T_+1.9, .04, "#c7cbc6")                                     # 两墩之间暗红石墙、铜牌
        def _leaf(a, b, dec=True):                                           # 绿铁栅门扇
            for z in (.1, 1.2, 2.3): g_.b(a, -.06, T_+z, b, .06, T_+z+.1, GN)
            for t in (a, b-.12): g_.b(t, -.06, T_+.1, t+.12, .06, T_+2.4, GN)
            n = int((b-a)/.24)
            for q in range(1, n): t = a+(b-a)*q/n; g_.b(t-.025, -.03, T_+.1, t+.025, .03, T_+2.35, GN)
        _leaf(-2.8, -.3); _leaf(-.3, 2.2); _leaf(6.3, 8.55); _leaf(8.55, 10.8)
        for t in (6.7, 9.2): g_.b(t, .06, T_+1.35, t+1.1, .1, T_+1.95, "#27509a")
        for k in range(6):                                                   # 6 级通长台阶，中间坡道
            z = T_-(k+1)*T_/6
            for a, b in ((-6.8, -1.4), (1.2, 2.6), (5.6, 11)): g_.b(a, .4+k*.34, -.3, b, .4+(k+1)*.34, z+T_/6, ("#2f9a78", "#2a8f6f")[k % 2])
        g_.q([(-1.4, .4, T_), (-1.4, 3.6, .02), (1.2, 3.6, .02), (1.2, .4, T_)][::-1], ST); g_.q([(-1.4, .4, T_), (-1.4, .4, 0), (-1.4, 3.6, .02), (-1.4, 3.6, .02)], "#26806a"); g_.q([(1.2, .4, T_), (1.2, .4, 0), (1.2, 3.6, .02), (1.2, 3.6, .02)], "#26806a")
        for a, b, d in ((-9.4, -6.9, 2.6), (2.8, 5.4, 2.5), (11.1, 14, 2.6)):     # 暗红石花坛 + 修剪绿篱
            g_.b(a, .5, -.4, b, d, .95, RD, g=.5)
            for q in range(int((b-a)/.4)): g_.b(a+.1+q*.4, .7, .95, min(b-.1, a+.5+q*.4), d-.2, 1.65+.15*E5r(q, a), ("#3f7f2e", "#4b8f38", "#356f28")[q % 3])
        g_.b(-10.6, 3.2, 0, -10.5, 3.3, 3.0, "#b9bfc2"); g_.b(-7.7, 3.2, 0, -7.6, 3.3, 3.0, "#b9bfc2"); g_.b(-10.6, 3.18, 1.2, -7.6, 3.32, 2.95, "#2456a8")          # 蓝色告示牌
        for q in range(5): g_.fq("N", 3.32, -10.3, -8.0-.5*E5r(q, 3), 2.55-q*.28, 2.63-q*.28, .02, "#dfe8f2")
        g_.done()
        D_ = {}
        for q in range(9): E5bush(D_, 119.2+q*1.95, -97.6+q*.97, r=.5, col="#c9c0b2")                    # 路边一排石球 [2019、2026；google 白点]
        fine_mesh(D_, .2, "北门石球")
        for u, v, a in ((-4, 7.2, 80), (-5.8, 9.4, 100), (4.4, 5.2, 90)):                         # 黄色脚印图案
            for p in ((0, 0, .5, .22), (.32, .12, .14, .1), (.32, -.12, .14, .1), (.45, 0, .14, .1)): x, y = g_.w(u, v); E5gq(E5rect(x, y, E5GT[2]+a, p[0]-p[2]/2, p[1]-p[3]/2, p[0]+p[2]/2, p[1]+p[3]/2), "#e3b437", dz=.05)
    # ====================== 泳池 W02 + 更衣房 N11 ======================
    if E5ok(59, -272, 32) or E5ok(59, -262, 12):
        w_ = E5B("泳池", z=24.0)
        for a in ((46, -247.2, 71.4, -246.7), (46, -297.3, 71.4, -296.8), (46, -297.3, 46.5, -246.7), (70.9, -297.3, 71.4, -246.7)): w_.b(a[0], a[1], -1.6, a[2], a[3], .35, "#cdc7b9", g=.5)
        for q in range(8):                                                   # 出发台 8→1 自东向西，朝池面 [小马生活：看台下拍，8 号在左]
            x = 70.2-q*3.1; w_.b(x-.35, -247.5, .35, x+.35, -246.8, .95, "#d6d1c4"); w_.b(x-.45, -247.7, .95, x+.45, -246.6, 1.12, "#dedacd"); w_.fq("N", -246.8, x-.1, x+.1, .5, .85, .03, "#3a3a38")
        for sg in (0, .55): w_.bar((71.1, -262+sg, .3), (71.1, -262+sg, 1.2), .07, "#d8a92c"); w_.bar((71.1, -262+sg, 1.2), (70.4, -262+sg, 1.1), .07, "#d8a92c"); w_.bar((70.4, -262+sg, 1.1), (70.4, -262+sg, -.9), .07, "#d8a92c")
        w_.b(69.2, -245.9, 0, 69.3, -245.8, .7, "#c9cdd0"); w_.b(68.8, -245.92, .5, 69.7, -245.78, 1.5, "#eceeed"); w_.fq("N", -245.78, 69.0, 69.5, .95, 1.4, .02, "#c0392b"); w_.done()
        # 更衣房：单层，墙皮斑驳、东面有黑板和橙色小牌；其余面无素材，按同样白灰墙+小高窗延续
        n_ = E5B("更衣房", 41, -230, 0, z=E5zb([(32, -230), (50, -230)]) or 24., stain=.35); WL = "#c4c2b4"
        w1 = [(-9+3.4*k, -7.4+3.4*k, 2.2, 3.0) for k in range(6)]
        for sd_, pl, a0, a1, wn in (("S", -4.5, -10.5, 10.5, w1), ("N", 4.5, -10.5, 10.5, w1), ("E", 10.5, -4.5, 4.5, [(-3.6, -2.6, 0, 2.1)]), ("W", -10.5, -4.5, 4.5, [])):
            n_.wall(sd_, pl, a0, a1, -1, 3.8, wn, WL)
            for w in wn:
                if w[2] > 0: n_.win(sd_, pl, *w, fr="#a9aca4", tr=0, cur=.2)
                else: n_.fq(sd_, pl, *w, -.25, "#7d8b90")
        n_.b(-10, -4, -1, 10, 4, 3.6, WL, g=.5, top=False); n_.flat(-10.7, -4.7, 10.7, 4.7, 3.8, WL, "#5c4c46", ph=.25); n_.fq("E", 10.5, -.6, 3.2, 1.2, 2.4, .03, "#3a413f"); n_.fq("E", 10.5, -2.2, -1., 2.3, 2.7, .03, "#d08a2e"); n_.done()
    # ====================== 水塔 N23：轴 (224,-238)；沿径 13.2 m、沿顶约 31 m [小马生活南侧两张、确良裤衩子、军训航拍；高度按与研宿、1# 的比例反算，±2 m] ======================
    if E5ok(224, -238, 9):
        zb = E5gz(224, -238); D_ = {}; ci, cj = (224-X0)/.2, (-238-Y0)/.2; kz = lambda z: int(round((zb+z)/.2)); CN, CN2 = E5c("#bdb8aa"), E5c("#a8a396")
        def ring(k, r1, r0, col, rib=0):
            n = int(r1/.2)+2
            for a in range(-n, n+1):
                for b in range(-n, n+1):
                    r = math.hypot(a+.5, b+.5)*.2
                    if r0 <= r <= r1:
                        t = math.atan2(b+.5, a+.5); f = 1+.10*(E5r(a, b, k)-.5)
                        if rib: f *= .82 if int((t+math.pi)/(2*math.pi)*rib*2) % 2 else 1.02      # 密竖肋
                        D_[(int(ci)+a, int(cj)+b, k)] = (col[0]*f, col[1]*f, col[2]*f, 0)
        for k in range(kz(-1), kz(21.8)): z = k*.2-zb; r = 1.3+.35*max(0, 1-z/6); ring(k, r, r-.45, CN2 if abs(z % 3.6) < .2 else CN)              # 筒身，约 3.6 m 一道施工缝
        for q in range(5): z = 5+q*3.6; D_.update({(int(ci)+a, int(cj)-int((1.3)/.2)-1+b, kz(z)+c): (.02, .025, .03, 0) for a in (-1, 0, 1) for b in (0, 1) for c in range(3)})  # 竖排圆孔（南面，估）
        for k in range(kz(21.4), kz(22.4)): ring(k, 1.75, 1.0, CN)             # 颈环
        for k in range(kz(22.4), kz(29.4)): z = k*.2-zb-22.4; r = 1.6+4.7*(z/7.0)**.92; ring(k, r, r-.75, CN, rib=44)                               # 倒锥水柜
        for k in range(kz(29.4), kz(30.6)): ring(k, 6.6, 6.0, CN2 if k == kz(29.4) else CN)                                                       # 柜沿
        ring(kz(30.6), 6.5, 0, E5c("#aaa595"))
        for k in range(kz(30.8), kz(31.8)):                                   # 顶沿细栏杆
            n = 72
            for q in range(n):
                t = q/n*2*math.pi
                if k in (kz(31.2), kz(31.6)) or q % 6 == 0: D_[(int(ci+6.3/.2*math.cos(t)), int(cj+6.3/.2*math.sin(t)), k)] = E5c("#8f959a")+(0,)
        for k in range(kz(30.8), kz(32.6)):                                   # 中央带窗小圆亭
            z = k*.2-zb; ring(k, 1.7, 1.3, E5c("#33404b") if 31.4 < z < 32.2 else CN)
        for k in range(kz(32.6), kz(33.0)): ring(k, 2.2, 0, CN2)
        for k in range(kz(33.0), kz(34.6)): D_[(int(ci), int(cj), k)] = E5c("#8f959a")+(0,)
        fine_mesh(D_, .2, "水塔")
    # ====================== 灯杆、看台西北停车场、人 ======================
    D_ = {}
    for x, y, a in ((104, -118, -60), (160, -120, -120), (187.5, -205, 180), (172, -278, 130), (92, -284, 50), (85, -133, -30)):
        if E5ok(x, y, 4): floodlight(D_, x, y, a, h=9)
    for q, (x, y, a) in enumerate(((66, -142, 0), (66, -145.4, 0), (66, -152.2, 0), (66, -159, 0), (66, -165.8, 0), (66, -169.2, 0), (56, -145, 90), (59, -145, 90), (56, -170, 90))):       # [军训航拍：看台西北停满车]
        if E5ok(x, y, 5) and E5r(q, 77) < .9: car(D_, x, y, a+(180 if E5r(q, 5) < .4 else 0))
    E5bays(69, -140, -90, 10, 3.4, -5.4)
    _r = [(133.2-r*1.0, y) for r in (38,) for y in (-245, -161)]
    for q in range(22):                                                       # 跑步的学生：三两成群分布在各道，逆时针 [小马生活、夜跑照]
        s_ = E5r(q, 41)*400; r = 36.6+1.22*int(E5r(q, 42)*6)
        L = [(133.2+r, -245.2), (133.2+r, -161)]+[(133.2+r*math.cos(math.radians(a)), -161+r*math.sin(math.radians(a))) for a in range(8, 181, 8)]+[(133.2-r, -161), (133.2-r, -245.2)]+[(133.2+r*math.cos(math.radians(a)), -245.2+r*math.sin(math.radians(a))) for a in range(188, 361, 8)]
        for x, y, a in E5walk(L, 1e9, s0=s_)[:1]:
            for t in range(1+int(E5r(q, 43)*2.4)): u, v = E5w(x, y, a, -1.1*t, .8*(t % 2)); E5ok(u, v, 3) and person(D_, u, v, a, z=E5ZF, seed=q*7+t)
    for q in range(18):                                                       # 草皮上踢球
        x, y = 104+58*E5r(q, 51), -165-80*E5r(q, 52)
        if E5ok(x, y, 3): person(D_, x, y, 360*E5r(q, 53), z=E5ZF, seed=300+q)
    for x, y in ((128, -196), (141, -221)): E5ok(x, y, 3) and kbox(D_, x, y, E5ZF, .3, .3, .3, 0, "#f3f3ef")
    for q in range(9):                                                        # 看台上坐着的人
        x, y = 80.4-1.1*int(E5r(q, 61)*5), (-184+24*E5r(q, 62)) if q % 2 else (-250+24*E5r(q, 62)); k = int((82-x)/1.1+.01)
        if E5ok(x, y, 3): person(D_, x, y, 0, z=E5ZF+3.15+.42*k, seed=400+q)
    E5people(D_, [(127, -106), (122, -90)], 7, seed=5, w=6)
    fine_mesh(D_, .2, "田径场_人和灯")
    P_.done(); E5qout("田径场标线")
    if BOX:                                                                  # 只为局部试建：远景大网格没被挖掉，会从整平的场地里露出来；全量构建时它会被 build_voxel 整块挖掉
        _o = bpy.data.objects.get("远景地面_卫星影像")
        if _o is not None and not _o.get("E5"):
            for v_ in _o.data.vertices:
                p_ = _o.matrix_world @ v_.co
                if X0-90 < p_.x < X1+90 and Y0-90 < p_.y < Y1+90: v_.co.z -= 14
            _o["E5"] = 1
# ---- 招牌字点阵（系统隶书/黑体/魏碑栅格化后手工取舍，近似，不是原牌字体）：(列数, 每行十六进制) ----
E5G = {'L第': (28, '0.0.0.0.60300.f07c0.18dc70.f63330.c60100.47f00.fff80.3180.fff80.e3000.183000.1ffff8.3e7038.30f030.1b060.730c0.1c3000.f83000.1e03000.2000.0.0.0.0'),
    'L三': (28, '0.0.0.0.0.0.ffe00.1ffe00.0.0.0.0.ffe00.f8000.0.0.0.0.7fff8.1fffffc.3c00038.0.0.0.0.0.0.0'),
    'L四': (28, '0.0.0.0.0.0.7fffc0.6319f0.c31030.431030.431030.421030.461030.4c10b0.5c1fa0.400720.400020.400020.400060.6007e0.7fffc0.200000.0.0.0.0.0.0'),
    'L五': (28, '0.0.0.0.0.0.1fffc0.1fffc0.6000.6000.4000.c000.1ffe00.1d8700.10600.30600.20600.60600.60600.7fffc0.1f803fc.1800038.0.0.0.0.0.0'),
    'L学': (28, '0.0.0.0.2000.c30c0.c2180.42300.42000.7fffe0.600020.c07c20.c7fe30.40c00.7800.6000.7ffff0.f81078.1000.1000.1000.3000.7f000.1c000.0.0.0.0'),
    'L生': (28, '0.0.0.0.0.6000.6000.106000.186000.1fff80.306000.606000.c06000.6000.1fff80.186000.6000.6000.6000.6000.7fffec.1fe07fc.1800038.0.0.0.0.0'),
    'L食': (28, '0.0.0.0.4000.e000.13000.6cc00.cc300.184180.7000e0.1cffe3c.18c0210.c0200.ffe00.80200.ffe00.c0180.82380.83e00.81e00.1fc380.180040.0.0.0.0.0'),
    'L堂': (28, '0.0.0.0.4000.86100.1c6300.66700.6000.7fffc0.e00070.c00030.c7fe30.c60430.20410.3fc00.6000.6000.fff00.6000.6000.f000.fffff8.1c00070.0.0.0.0'),
    'H第': (26, '0.c0180.e0180.1c0386.1fe7fe.330660.630c60.e30800.7e00f0.3ffff0.3830.1830.1ffff0.3ffff0.383800.301800.3ffffc.3ffffc.f81c.1d81c.7981c.1e18f8.fc18f0.701800.3800.0'),
    'H二': (26, '0.0.0.0.3fffe0.3fffe0.0.0.0.0.0.0.0.0.0.0.0.0.0.fffffc.fffffc.fc00fc.0.0.0.0'),
    'H三': (26, '0.0.0.3ffff0.3ffff0.3e01f0.0.0.0.0.0.1fffc0.1fffc0.0.0.0.0.0.0.fc00fc.fffffc.fffffc.0.0.0.0'),
    'H学': (26, '0.3040.1c30f0.1c30e0.e39c0.c0180.600388.fffffc.fffffc.e0000c.e0000c.cfffc0.fffc0.7c0.1e00.3800.f838fc.fffffc.fffffc.3800.3800.3800.1f800.1f000.e000.0'),
    'H生': (26, '0.0.1c00.81800.e1800.e1800.1c1800.1ffff8.1ffff8.3ffff8.701800.701800.e01800.1800.fffe0.fffe0.1800.1800.1800.1800.1800.783c7c.fffffc.fffffc.0.0'),
    'H食': (26, '0.7000.f800.fc00.1ce00.38700.773c0.1e71f0.3f43fe.fffffc.1fc00c4.1c00c0.1fffc0.1fffc0.1c00c0.1c00c0.1fffc0.1fffc0.1c3030.1c38f0.1c1fc0.1cc780.1fc3f8.3e00f8.200010.0'),
    'H堂': (26, '0.3000.830e0.1c30c0.e3180.3380.fffffc.fffffc.e0001c.e0001c.efffcc.cfffc0.c00c0.c00c0.fffc0.fffc0.3000.3000.3fffe0.1fffe0.3000.3000.7ffffc.7ffffc.0.0'),
    'H大': (26, '0.3800.3000.3000.3000.3000.3000.407008.7ffffc.7ffffc.7000.7000.7800.7800.6c00.ec00.c600.1c700.38380.701c0.1e00f8.7c007c.f80038.600010.0.0'),
    'H活': (26, '0.200070.700ff0.7dfff0.1cfe00.80e00.e00.e00.c3fffe.f3fffe.780e00.100e00.e00.fff0.30fff0.38c030.30c030.30c030.70c030.60c030.60fff0.e0fff0.e0c030.20c030.0.0'),
    'H动': (26, '0.180.180.180.7fc180.7fc180.3ffe.3ffc.38c.38c.ffe38c.ffe30c.e030c.c030c.18830c.19c30c.30c70c.30c70c.7fe60c.ff6e0c.f01c1c.3c1c.78f8.f078.6060.0'),
    'H中': (26, '0.7000.3000.3000.3000.3000.7ffff8.7ffff8.703038.703038.703038.703038.703038.703038.7ffff8.7ffff8.707038.703038.3000.3000.3000.3000.3000.7000.7000.0'),
    'H心': (26, '0.0.4000.e000.7000.3800.1c00.1c00.800.10000.318060.7180e0.718070.618038.61801c.61801c.e1800c.e18000.1c18080.180c0.180e0.1c3c0.1ffc0.ff80.0.0'),
    'H公': (26, '0.0.ff00.ff00.70380.60180.c01c0.c01c0.1800e0.384070.307078.70f03e.e0e01c.1c0c00c.1c000.38300.38700.70380.601c0.e01c0.3fffe0.3ffff0.3e0070.60.0.0'),
    'H寓': (26, '0.3000.3000.3800.fffffc.e0001c.e0000c.4fffe0.c30c0.c30c0.fffc0.fffc0.c30c0.fffe0.fffc0.303000.fffff8.7ffff8.303318.303398.33ff98.33f198.300038.300078.200060.0'),
    'H研': (26, '0.0.ff7ffc.ff7ffc.180c70.180c70.380c70.300c70.300c70.7f0c70.730c70.f37ffe.1f37ffe.1f30c70.330c70.330c70.331c70.3f1870.3f1870.733870.737070.70e070.21e070.4070.0.0'),
    'H究': (26, '0.7000.7000.3000.fffff8.fffff8.e10e38.e18618.e38618.70600.1c0670.78e7f0.70e3c0.c000.3fff00.7fff00.21c300.c300.18300.18300.30318.f031c.3e033c.f803f8.6001f0.0'),
    'H佳': (26, '0.60300.70300.e0300.c0300.cfffc.1cfffc.1c0300.3c0300.7c0300.7dfffe.fdfffe.dc0200.1c0300.1c0300.1c0300.1cfff8.1cfff8.1c0300.1c0300.1c0300.1d8704.1dfffe.1dfffe.1c0000.0'),
    'H山': (26, '0.7000.7000.7000.7000.7000.707030.607038.607038.607038.607038.607038.607038.607038.607038.607038.607038.607038.607038.607038.7ffff8.7ffff8.600038.600030.0.0'),
    'H家': (26, '0.7000.7000.7800.fffff8.fffff8.e00018.e00018.efff98.7ff80.e000.3c060.fe0f0.fc73c0.f0ff80.39f80.f3980.7c7cc0.f1cce0.438cf0.f0c78.3e1c3c.f8f81c.607808.6000.0'),
    'H餐': (26, '0.e0000.66408.7eff8.60018.3fe230.7fc7f0.f1c1e0.1dfb1f0.8e7bbc.3cfd08.f38f00.4733c0.1c31fe.fffffc.1cc00c4.fffc0.fffc0.c00c0.fffc0.c18f0.c3fc0.fc7c0.1f01f0.80020.0'),
    'H厅': (26, '0.0.1ffffc.1ffffc.180000.180000.180000.180000.1bfffc.1bfffe.1bfffc.180380.180380.180380.180380.380380.380380.300380.300380.700380.600380.e01f00.e01f00.1e00.0.0'),
    'H1': (26, '0.0.0.f000.f000.3000.3000.3000.3000.3000.3000.3000.3000.3000.3000.3000.3000.3000.3000.3000.3000.1000.0.0.0.0'),
    'H2': (26, 'fc00.3ff00.7ff80.703c0.e01c0.e00e0.1c00e0.1c00e0.e0.1c0.1c0.380.780.f00.1e00.3c00.7800.f000.e000.1c000.38000.7ffe0.fffe0.1fffe0.0.0'),
    'H3': (26, 'fc00.3fe00.7ff00.70780.f03c0.e01c0.1c0.3c0.380.1f80.7f00.7f00.3f80.3c0.1e0.e0.e0.1c00e0.1c00e0.1e01e0.e01c0.f87c0.7ff80.3fe00.7800.0'),
    'H#': (26, 'e180.c180.c180.c380.c380.1c300.1c300.1ffff0.1ffff0.18700.18700.18700.38600.1fffc0.3fffe0.1fffc0.30e00.30e00.70c00.70c00.70c00.60c00.60c00.0.0.0'),
    'H5': (26, 'ffc0.1ffc0.1ffc0.1c000.1c000.18000.38000.38000.3fc00.3ff00.3ff80.707c0.1c0.1e0.e0.e0.e0.e0.1c01e0.1e01c0.e03c0.f8f80.7ff00.3fe00.7000.0'),
    'W安': (28, '0.4000.e000.f000.f000.0.3f00.1ffc0.780e0.1000f0.30c3e0.30c000.118008.1bffc.7fffc.ff8c04.3e30800.61800.71800.7f000.f800.fe00.38f80.f0380.3e0180.80.0.0'),
    'W徽': (28, '0.0.0.c180.10c180.18c100.38d300.76db00.66d300.dbf200.1be6e0.3127e0.33ffc0.7fa980.f1fd80.a7ed80.1a5b780.323f380.626c380.20e3c0.2cf6e0.3ccc78.2ff87c.61c03e.0.0.0.0'),
    'W工': (28, '0.0.0.0.0.300.ff00.1fff80.1ee000.6000.6000.6000.6000.e000.e000.e000.fff0.ffff8.ffc0f8.1f00008.1000000.0.0.0.0.0.0.0'),
    'W业': (28, '0.0.0.0.1800.1c00.1c00.21c00.31800.71800.718c0.719e0.319c0.31b80.1f1f00.7f1c00.733800.233800.33800.3fffc.3ffffc.3ff801c.3c00000.0.0.0.0.0'),
    'W大': (28, '0.0.6000.6000.6000.6000.6000.6000.e000.ee00.fe00.1ffc00.ff000.fc000.c000.e000.1f000.1b800.31c00.60e00.c0700.1c03c0.7801f0.f001fc.8000fe.0.0.0'),
    'W学': (28, '0.0.100.3380.8e380.c4600.e0c00.e1800.7fc0.3f840.e0060.203c70.67fff0.e70c00.601800.7000.77e0.3fff0.7ff070.783000.3000.3000.3000.3f000.f000.3000.0.0'),
    'W东': (28, '0.6000.6000.e000.c000.c300.1ff80.3fff80.3fe000.130000.36000.67000.66080.cff80.3fff80.3ff800.386000.6400.46300.1861c0.3061e0.7060e0.e66040.61e040.e000.2000.0.0'),
    'W门': (28, '0.0.0.100000.180780.187fe0.1ce1c0.1c41c0.1c0.c0.3000c0.7000c0.7000c0.6000c0.6000c0.6000c0.6000c0.6000c0.6000c0.6000c0.6000c0.2038c0.fc0.3c0.40.0.0.0'),
    'W（': (28, '0.0.4.4.c.1c.18.18.38.38.38.30.30.70.70.30.30.38.38.38.18.18.1c.c.4.4.0.0'),
    'W）': (28, '0.0.2000000.2000000.3000000.3800000.1800000.1800000.1c00000.1c00000.1c00000.c00000.c00000.e00000.e00000.c00000.c00000.1c00000.1c00000.1c00000.1800000.1800000.3800000.3000000.2000000.2000000.0.0')}
