# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。
西区田径场、看台/主席台、网球场/篮球场、体育馆。第三轮订正：依据 参考/核对_第三轮/西区田径场与体育馆.md，
第六轮（xs6 E 组）：体育馆整栋重做，移到 61_体育馆与北广场.py；本文件只剩田径场、看台、主席台、球场。看台分段、主席台位置按卫星图（旋转 20.5° 后量）重定。
参考帧在 参考/地点依据/西区田径场与体育馆/参考帧/（下文简写：V03_t50 = V03_t50_体育馆东立面正视_看台主席台.jpg，"放大" = 放大_*.jpg）。"""
if PHASE == "early":
    CUSTOM.add("运动场看台"); CUSTOM.add("运动场主席台")                    # 看台、主席台在 fine 阶段单独建（主席台不再当普通楼画点窗）
    F60 = {"skip": []}                                                     # 本模块跨阶段共用的数据
    F60["PB"] = {p["id"]: p["poly"] for p in sd["pitches"]}
    F60["rt"] = np.array(json.load(open(os.path.join(HERE, "..", "路线", "route_frames_v12.json"), encoding="utf-8"))["frames"], np.float32)[2900:, :3]   # 现行路线（高飞）；旧低空路线留下的围网/树木缺口随之补上
    def f60_near(x, y, z, lim):
        """这个点离镜头路线是否不到 lim 米（新加的东西要离路线 4 米以上）。"""
        d = F60["rt"] - np.array((x, y, z), np.float32); k = int(np.argmin((d*d).sum(1))); dd = float(np.sqrt((d[k]*d[k]).sum()))
        if dd < lim: F60["skip"].append((2901+k, round(dd, 1)))
        return dd < lim
    # 两套局部坐标（长轴自正北向东偏 20.5°，卫星图量；V03 t39.5、t50 相机反解核对）：体育馆 (u 东, v 北) 原点 (-500,-60)；田径场 原点 (-385,-75)
    def f60_uv(x, y, o=(-500.0, -60.0)): return 0.9367*(x-o[0]) - 0.3502*(y-o[1]), 0.3502*(x-o[0]) + 0.9367*(y-o[1])
    def f60_xy(u, v, o=(-500.0, -60.0)): return o[0] + 0.9367*u + 0.3502*v, o[1] - 0.3502*u + 0.9367*v
    F60["OT"] = (-385.0, -75.0)
    def f60_txy(u, v): return f60_xy(u, v, F60["OT"])
    def f60_mod(name, uvs, o):
        """只在内存里改手描轮廓 manual（不动数据文件）。"""
        for m_ in manual:
            if m_["label"] == name: m_["poly"] = [list(f60_xy(u, v, o)) for u, v in uvs]
    # 看台朝球场一侧的边线（田径场坐标，自南向北；[卫星] rot 20.5° 后量，再向北改正 4 m），看台进深 10 m
    #   卫星影像不是正射：每高 1 m 约向南偏 0.55–0.65 m。用球场地面点反解 V03 t50、V07 t182 两帧相机后，体育馆、主席台顶棚都要比影像上的屋顶位置北移约 7 m，看台顶约 5 m
    F60["SF"] = [(-18.5, -90.0), (-22.0, -86.0), (-29.0, -76.0), (-33.0, -66.0), (-36.0, -54.0), (-36.0, 34.0), (-36.5, 54.0), (-34.5, 66.0), (-31.0, 74.0), (-24.0, 84.0), (-20.5, 89.0)]
    def f60_off(L, d):
        out = []
        for q, (x, y) in enumerate(L):
            a, b = L[max(0, q-1)], L[min(len(L)-1, q+1)]; l = math.hypot(b[0]-a[0], b[1]-a[1]); out.append((x-(b[1]-a[1])/l*d, y+(b[0]-a[0])/l*d))
        return out
    f60_mod("运动场看台", F60["SF"][::-1] + f60_off(F60["SF"], 10.0), F60["OT"])
    f60_mod("运动场主席台", [(-56.0, 10.0), (-36.5, 10.0), (-36.5, -14.5), (-56.0, -14.5)], F60["OT"])      # 西北(后)/东北(前)/东南(前)/西南(后) [V03 t50 反解：顶棚 v -14.2…+10.0；卫星：进深 19.5 m]
    f60_mod("体育馆", [(-35.0, -60.0), (40.0, -60.0), (40.0, 59.0), (-35.0, 59.0)], (-500.0, -60.0))      # 旧轮廓 74×145 m 把北侧的影子也描进去了，角度也偏 5°
    # 田径场东围网与网球场之间那排小乔木（V08_t54：围网外紧挨一排树；卫星图 x≈-292、y 0…-115 可见成排树冠）。间距 10 米为估。路线穿过处留空。
    # 篮球场东南角的橙米色小楼（OSM 里没有）：在 fine 阶段自己建。旧版按卫星图上的深色块描在 y -219…-201，那块其实是它投向北面的影子；
    #   真楼身在其南：V07 t182 相机反解得东墙脚 y -243…-211（y -234 处分成北高南矮两截）[V07 t182 东面与屋顶、V09 t33 西面与北面；高度按两帧量约 9.5 / 7 m]
    F60["H1"] = [(-233.5, -234.0), (-214.0, -234.0), (-214.0, -212.0), (-233.5, -212.0)]; F60["H2"] = [(-231.0, -243.0), (-214.0, -243.0), (-214.0, -234.0), (-231.0, -234.0)]
    # OSM 1216773031（篮球场西南、5×11 m）：建筑表按 3 层 11.1 m 估算，但卫星图和 V09_t28 该处只见树冠和一个小棚，没有 3 层楼 → 改为 1 层（估）
    STYLE[1216773031] = {"h": 3.3, "fh": 3.3}
    # 球场与田径场之间的南北向浅色小路（OSM 只标成步行道，通用流程不画）[卫星：x -294→-291，宽约 4.5 m，南端拐进球场南侧的水泥院子]
    F60["PATH"] = [(-293.5, 38.0), (-293.5, -20.0), (-292.0, -120.0), (-291.0, -224.0), (-287.0, -230.0), (-278.0, -233.0)]
    sd["roads"].append({"id": 9060010, "kind": "service", "line": F60["PATH"], "w": 4.5, "col": "#cfc6b4"})
    F60["trees"] = [(x_, float(yy)) for yy in range(-216, -4, 8) for x_ in (-296.8, -288.4)]      # 小路两侧各一排小乔木 [V08 t54、卫星；间距 8 m 为估]
    def f60_in(x, y, poly):
        c_ = False
        for a in range(len(poly)):
            (x1, y1), (x2, y2) = poly[a], poly[(a+1) % len(poly)]
            if (y1 > y) != (y2 > y) and x < x1 + (y-y1)*(x2-x1)/(y2-y1): c_ = not c_
        return c_
    def f60_fill(poly, step, kinds, seed):
        """成片林地：在多边形里按错开的网格补树，已有树的 0.75 步长内不重复加。"""
        r_ = random.Random(seed); xs = [q[0] for q in poly]; ys = [q[1] for q in poly]; n = 0; row = 0; y = min(ys)
        near = [t for t in trees if min(xs)-9 < t[0] < max(xs)+9 and min(ys)-9 < t[1] < max(ys)+9]
        while y < max(ys):
            x = min(xs) + (row % 2)*step/2
            while x < max(xs):
                tx, ty = x+r_.uniform(-0.38, 0.38)*step, y+r_.uniform(-0.38, 0.38)*step
                if f60_in(tx, ty, poly) and not any(math.hypot(tx-t[0], ty-t[1]) < step*0.62 for t in near):
                    q = [round(tx, 1), round(ty, 1), r_.choice(kinds)]; trees.append(q); near.append(q); n += 1
                x += step
            y += step*0.87; row += 1
        return n
    # 田径场南面、东南面的密林 [卫星；V07 t182、V09 t28：树冠连成一片]
    F60["n"] = f60_fill([(-424, -176), (-404, -176), (-372, -190), (-338, -200), (-318, -172), (-306, -110), (-300, -110), (-298, -232), (-330, -243), (-420, -212)], 6.5, (0, 1, 1), 601)
    F60["n"] += f60_fill([(-288, -238), (-262, -244), (-240, -250), (-206, -250), (-206, -262), (-250, -268), (-288, -250)], 6.5, (0, 1, 1), 602)      # 小楼和水泥院子南面的林带 [卫星]
    print("[E组·田径场] 南侧林地补树", F60["n"])
    trees[:] = [t for t in trees if not (-242 < t[0] < -206 and -248 < t[1] < -199)]                      # 小楼院子里没有树 [卫星]

if PHASE in ("ground", "ground05"):
    def f60_pin(poly, XX, YY):
        ins = np.zeros(XX.shape, bool)
        for a in range(len(poly)):
            (x1, y1), (x2, y2) = poly[a], poly[(a+1) % len(poly)]
            if y1 == y2: continue
            ins ^= ((y1 > YY) != (y2 > YY)) & (XX < x1 + (YY-y1)*(x2-x1)/(y2-y1))
        return ins
    def f60_pd(poly, XX, YY):
        d = np.full(XX.shape, 1e9, np.float32)
        for a in range(len(poly)):
            (x1, y1), (x2, y2) = poly[a], poly[(a+1) % len(poly)]; dx_, dy_ = x2-x1, y2-y1; ll = dx_*dx_+dy_*dy_ or 1e-9
            t = np.clip(((XX-x1)*dx_ + (YY-y1)*dy_)/ll, 0, 1); d = np.minimum(d, np.hypot(XX-(x1+t*dx_), YY-(y1+t*dy_)))
        return d
    def f60_paint(A, s, fine):
        """田径场与球场的地面颜色。s=0.5（fine）画 0.5 米白线；s=1（离路线 90 米以外：北弯道、篮球场南排）线宽取 1 格、颜色按线宽占比混淡，免得远处线断掉。"""
        n1, n2 = A.shape[0], A.shape[1]; PB = F60["PB"]; C_ = lambda h: np.array(hexc(h), np.float32); WHT = np.array((0.85, 0.85, 0.85), np.float32) if fine else np.array((0.62, 0.66, 0.60), np.float32); lw = 0.33 if fine else 0.5; tl = 0.26 if fine else 0.5; ed = 0.5 if fine else 1.0
        def win(x0, y0, x1, y1):
            i0 = max(0, int(math.floor((x0-X0)/s))); i1 = min(n1, int(math.ceil((x1-X0)/s))); j0 = max(0, int(math.floor((y0-Y0)/s))); j1 = min(n2, int(math.ceil((y1-Y0)/s)))
            if i0 >= i1 or j0 >= j1: return None
            XX, YY = np.meshgrid(X0+(np.arange(i0, i1)+0.5)*s, Y0+(np.arange(j0, j1)+0.5)*s, indexing="ij"); return A[i0:i1, j0:j1], XX.astype(np.float32), YY.astype(np.float32)
        # ---- 田径场（依据表 A；V08_t52、V08_t54、V03_t50）----
        MG, YL, CY, PT = PB[376384804], PB[376384778], PB[376494473], PB[376384779][:4]     # 场地外框 / 塑胶外缘 / 跑道中线 / 足球场
        w_ = win(-456, -200, -292, 34)
        if w_:
            S, XX, YY = w_
# 跑道外形按卫星影像重量：两个半圆 + 直道，圆心线 u=22、直段 v -44…+40，内沿半径 36.5、外沿 46.3 m（OSM 的 track 线只有十来个折点，弯道成了多边形）
            in_mg = f60_pin(MG, XX, YY); ut_, vt_ = f60_uv(XX, YY, F60["OT"]); sdc = np.hypot(ut_-22.0, np.maximum(np.abs(vt_+2.0)-42.2, 0)) - 41.4; in_cy = sdc < 0
            in_yl = in_cy | (ut_ > -36.5) & (ut_ < -8.0) & (vt_ > -80.0) & (vt_ < 74.0)          # 西直道外侧到看台脚下的红色塑胶区 [卫星]
            cx = sum(p[0] for p in PT)/4; cy = sum(p[1] for p in PT)/4
            e0 = (PT[1][0]-PT[0][0], PT[1][1]-PT[0][1]); e1 = (PT[2][0]-PT[1][0], PT[2][1]-PT[1][1]); l0, l1 = math.hypot(*e0), math.hypot(*e1)
            ax = (e0[0]/l0, e0[1]/l0) if l0 > l1 else (e1[0]/l1, e1[1]/l1); pp = (-ax[1], ax[0]); a_ = max(l0, l1)/2; b_ = min(l0, l1)/2
            ul = (XX-cx)*ax[0] + (YY-cy)*ax[1]; ut = (XX-cx)*pp[0] + (YY-cy)*pp[1]; sw = 1.0 if ((-433-cx)*pp[0] + (-70-cy)*pp[1]) > 0 else -1.0
            F60["pitch"] = (cx, cy, ax, pp, a_, b_)
            ring = np.abs(sdc) <= 4.9                                              # 跑道：OSM 的 track 线是跑道中线，8 道 × 1.22 m ≈ 9.8 m 宽（道数"约 8"见依据表）
            S[in_mg & ~in_yl & ~ring & (ut*sw < b_+8)] = C_("#4a7a3a")              # 跑道外到围网：绿色人造草带（V08_t54）；西侧看台脚下不涂
            S[in_yl | ring] = C_("#a74843")                                        # 砖红塑胶（V03_t50），含两端半圆区和西直道外侧助跑区
            inf = in_cy & (sdc < -4.9) & (np.abs(ul) <= a_+3.0)                    # 草皮铺到跑道内沿；球门线外约 3 m 起是红色半圆区（V08_t52）
            st_ = (np.floor((ul+a_+100)/5.0).astype(int) % 2) == 0                 # 深浅两种绿、约 5 米一条、垂直于长轴（V08_t52）
            S[inf & st_] = C_("#527b2d"); S[inf & ~st_] = C_("#3e6127")
            if True:
                m = np.zeros(XX.shape, bool)
                for v in (-4.88, -2.44, 0.0, 2.44, 4.88): m |= np.abs(sdc - v) < tl          # 白色分道线：0.5 米格画不出 1.22 m 一条，隔一道画一条（规则化）
                S[m & ~inf] = np.array(hexc("#e6dcd8" if fine else "#cfa29c"), np.float32)
                aul, aut = np.abs(ul), np.abs(ut); dl = a_ - aul; inp = (aul <= a_+lw) & (aut <= b_+lw)
                m = ((np.abs(aut-b_) < lw) | (np.abs(aul-a_) < lw) | (aul < lw)) & inp                   # 边线、球门线、中线
                m |= np.abs(np.hypot(ul, ut) - 9.15) < lw                                               # 中圈（V08_t52 可见；尺寸取标准值，素材量不出）
                m |= ((np.abs(dl-16.5) < lw) & (aut <= 20.15+lw)) | ((np.abs(aut-20.15) < lw) & (dl >= 0) & (dl <= 16.5))   # 大禁区
                m |= ((np.abs(dl-5.5) < lw) & (aut <= 9.15+lw)) | ((np.abs(aut-9.15) < lw) & (dl >= 0) & (dl <= 5.5))       # 小禁区
                m |= (np.abs(np.hypot(dl-11.0, ut) - 9.15) < lw) & (dl > 16.5)                          # 罚球弧
                S[m] = WHT
        # ---- 卫星图上的零碎地面：西直道外侧两块沙色地、跳高区的橙色助跑道；南端水泥院子、小楼院子、北侧两块停车场 ----
        w_ = win(-460, -262, -200, 40)
        if w_:
            S, XX, YY = w_; ut, vt = f60_uv(XX, YY, F60["OT"]); box_ = lambda a0, a1, b0, b1: (ut >= a0) & (ut < a1) & (vt >= b0) & (vt < b1)
            S[box_(-34.0, -28.0, 36.0, 59.0) | box_(-33.5, -28.5, -56.0, -42.0)] = C_("#d8c09a")                 # [卫星；V03 t50 前景右侧可见一块浅色]
            S[box_(17.0, 27.0, -70.0, -68.0)] = C_("#c9714a")
            S[f60_pin([(-287, -226.5), (-240, -226.5), (-240, -246), (-262, -240), (-283, -233)], XX, YY)] = C_("#c9c3b6")
            S[f60_pin([(-240, -201), (-215, -201), (-207, -208), (-205, -240), (-212, -247), (-236, -247), (-240, -230)], XX, YY)] = C_("#cfc8ba")
            S[f60_pin([(-238.5, -201), (-222, -201), (-222, -212), (-238.5, -212)], XX, YY)] = C_("#5ca03e")      # 小楼北面、围栏里的草地 [V09 t33]
            S[f60_pin([(-345, 9), (-330, 6), (-297, -2), (-297, 25), (-345, 25)], XX, YY)] = C_("#b9b4a8")        # 田径场北侧停车场 [卫星、V07 t182]
            S[f60_pin([(-289, 5), (-238, 5), (-238, 22), (-289, 22)], XX, YY)] = C_("#8f8d89")                     # 网球场北侧停车场 [卫星]
        def rect_uv(poly, XX, YY):
            xs = [p[0] for p in poly]; ys = [p[1] for p in poly]; xa, xb, ya, yb = min(xs), max(xs), min(ys), max(ys)
            if yb-ya >= xb-xa: return YY-(ya+yb)/2, XX-(xa+xb)/2, (yb-ya)/2, (xb-xa)/2      # u 沿长边、v 沿短边、半长、半宽
            return XX-(xa+xb)/2, YY-(ya+yb)/2, (xb-xa)/2, (yb-ya)/2
        # ---- 网球场 11 片（依据表 C；V08_t54、卫星）：褪色红场地 + 灰绿边区 + 白线 ----
        w_ = win(-287, -116, -236, 4)
        if w_:
            S, XX, YY = w_; S[f60_pin(PB[376384780], XX, YY)] = C_("#8fa08c")
            for p in sd["pitches"]:
                if p.get("sport") != "tennis": continue
                u, v, hu, hv = rect_uv(p["poly"], XX, YY); au, av = np.abs(u), np.abs(v); inr = (au <= hu) & (av <= hv); S[inr] = C_("#cc929b")
                if True:                                                           # 白线：外框、球网线、发球线和中线（位置取标准比例；素材只能确认"有线"）
                    S[inr & ((hu-au < ed) | (hv-av < ed) | (au < ed/2) | ((np.abs(au-6.4) < ed/2) & (hu > 8)) | ((av < ed/2) & (au < 6.4) & (hu > 8)))] = WHT
        # ---- 篮球场 8 片（依据表 C；V09_t30、卫星：3+3+2 片，东南角那块是小楼）：绿场地、红色边带/三秒区/中圈、白线 ----
        w_ = win(-287, -222, -222, -120)
        if w_:
            S, XX, YY = w_; S[f60_pin(PB[376384781], XX, YY)] = C_("#c8504a")
            for p in sd["pitches"]:
                if p.get("sport") != "basketball": continue
                u, v, hu, hv = rect_uv(p["poly"], XX, YY); au, av = np.abs(u), np.abs(v); inr = (au <= hu) & (av <= hv); S[inr] = C_("#3f8f5a")
                key = inr & (hu-au <= 5.8) & (av <= 2.45); S[key] = C_("#c8504a"); S[inr & (np.hypot(u, v) < 1.8)] = C_("#c8504a")
                if True:
                    rh = np.hypot(hu-1.575-au, v)                                  # 到篮筐的距离
                    S[inr & ((hu-au < ed) | (hv-av < ed) | (au < ed/2) | (np.abs(np.hypot(u, v)-1.8) < tl+0.01) | (key & ((np.abs(hu-au-5.8) < tl+0.01) | (np.abs(av-2.45) < tl+0.01))) | ((np.abs(rh-6.75) < tl+0.01) & (hu-au > 1.0)))] = WHT
if PHASE == "ground":
    for pid_ in (376384804, 376384780, 376384781):                                  # 田径场外框、网球场区、篮球场区各自整平成一个高度（否则跑道与草带之间会有 1 米台阶）
        cs_ = raster(F60["PB"][pid_])
        if len(cs_) > 30:
            ii = np.array([c[0] for c in cs_]); jj = np.array([c[1] for c in cs_]); G[ii, jj] = int(np.median(G[ii, jj]))
    f60_paint(COL, 1.0, False)
if PHASE == "ground05":
    f60_paint(COL05, 0.5, True)

if PHASE == "fine":
    # ====================== 西区看台 + 主席台（依据：依据.md B 节；V03_t50、V08_t62、V08_t66）======================
    SD = {}; s = 0.5
    sp = next(m_ for m_ in manual if m_["label"] == "运动场看台")["poly"]
    EE = [f60_txy(u, v) for u, v in F60["SF"]]                                    # 朝球场一侧的边线，自南向北
    cumE = [0.0]
    for q in range(len(EE)-1): cumE.append(cumE[-1] + math.hypot(EE[q+1][0]-EE[q][0], EE[q+1][1]-EE[q][1]))
    def stand_td(x, y):
        best = (1e9, 0.0)
        for q in range(len(EE)-1):
            (x1, y1), (x2, y2) = EE[q], EE[q+1]; dx_, dy_ = x2-x1, y2-y1; ll = dx_*dx_+dy_*dy_
            t = min(1.0, max(0.0, ((x-x1)*dx_ + (y-y1)*dy_)/ll)); d = math.hypot(x-(x1+t*dx_), y-(y1+t*dy_))
            if d < best[0]: best = (d, cumE[q] + t*math.sqrt(ll))
        return best[1], best[0]
    zt_ = next(m_ for m_ in manual if m_["label"] == "运动场主席台")["poly"]          # 顺序：西北(后) / 东北(前) / 东南(前) / 西南(后)
    ZA, ZB_, ZC = zt_[0], zt_[1], zt_[2]; ZW = math.hypot(ZC[0]-ZB_[0], ZC[1]-ZB_[1]); ZD = math.hypot(ZA[0]-ZB_[0], ZA[1]-ZB_[1])
    zf = ((ZC[0]-ZB_[0])/ZW, (ZC[1]-ZB_[1])/ZW); zd = ((ZA[0]-ZB_[0])/ZD, (ZA[1]-ZB_[1])/ZD)      # zf 沿台口（向南）、zd 进深（向西）
    def stage_au(x, y): return (x-ZB_[0])*zf[0] + (y-ZB_[1])*zf[1], (x-ZB_[0])*zd[0] + (y-ZB_[1])*zd[1]
    T_C = stand_td((ZB_[0]+ZC[0])/2, (ZB_[1]+ZC[1])/2)[0]
    F60["SEG"] = ((-90.0, -69.0), (-65.0, -44.4), (-39.2, -22.5), (17.6, 33.0), (37.0, 61.5), (66.5, 90.0))      # 六段看台沿长轴的起止（田径场坐标 v，米）[V03 t50 反解后量；最外两段的外端按卫星]
    def stand_v(t):
        """里程 → 田径场坐标 v。"""
        q = max(0, min(len(cumE)-2, next((k-1 for k in range(1, len(cumE)) if cumE[k] >= t), len(cumE)-2))); w = (t-cumE[q])/(cumE[q+1]-cumE[q])
        return F60["SF"][q][1] + (F60["SF"][q+1][1]-F60["SF"][q][1])*w
    def stand_seg(t):
        v = stand_v(t); return any(a_ <= v < b_ for a_, b_ in F60["SEG"])
    def stand_h(x, y):
        t, d = stand_td(x, y); return 3.75 + (min(4.5, 0.5 + 0.5*int(d/1.0)) if stand_seg(t) else 0.0)     # 约 9 排、每排高 0.5 宽 1 m（排数为估）
    def stage_front(a, z):                                                          # 主席台台下正面：灰白实墙 + 3 个带橙色百叶的栅栏窗（V08_t62；约 2.5×1.5 m，估）
        if 1.25 <= z < 2.75 and min(abs(a-ZW/2), abs(a-ZW/2+9.5), abs(a-ZW/2-9.5)) < 1.25: return H3("#c98a5a")
        return H3("#dbd8db")
    def stand_wall(x, y, z, nrm):
        t, d = stand_td(x, y); u = abs(t-T_C); v = stand_v(t)
        if d > 8.0 and v > 61.5:                                                      # 北端看台背面：看台下的治安岗亭，蓝底长招牌、一门两窗、蓝色墙裙、绿色门洞 [V09 t26]
            if 69.5 <= v < 79.5 and 3.0 <= z < 4.4: return H3("#3a45a8")
            if 67.0 <= v < 68.8 and z < 3.0: return H3("#4f8a6a")
            if 72.5 <= v < 75.0 and z < 2.6: return H3("#3b4650", 1)
            if (69.8 <= v < 70.8 or 79.0 <= v < 80.2) and 1.2 <= z < 2.4: return H3("#2f3338")
            if 69.5 <= v < 78.5 and z < 0.7: return H3("#5a78c0")
            if v < 66.0 and 5.2 <= z < 6.2: return H3("#d23a4a")                       # 相邻一段背面顶部的红色横幅 [V09 t26]
            return H3("#ddd0c2")
        if d > 8.0 or z > 3.75 and (v < -88.5 or v > 88.0): return H3("#ddd0c2") if z < 7.6 else H3("#bfe3dc")          # 看台背墙、端墙：米色实墙，顶上一道浅青收边 [V09 t26]；南段背面没拍到，按同色
        if z > 3.75: return H3("#7bdbee")
        if d < 1.5 and u < ZW/2: return stage_front(stage_au(x, y)[0], z)
        if d < 1.5 and (abs(v+18.0) < 1.5 or abs(v-14.0) < 1.5) and z < 2.75: return H3("#6e2f2c")          # 主席台两侧通往场内的暗红色门洞（V03_t50）
        if 1.5 <= z < 2.5 and (t % 7.5) < 1.5: return H3("#3b4650", 1)                    # 看台前墙一排深色小窗、窗下白色空调外机 [V03 t50、V07 t182；间距约 7.5 m 为估]
        if z < 0.8 and 3.0 <= (t % 7.5) < 4.0: return H3("#f2f2f2")
        return H3("#dbd8db")
    sbase = fine_building(SD, [sp], s, stand_h, stand_wall, lambda x, y: H3("#7bdbee") if stand_h(x, y) > 3.8 else H3("#c9c7c8"))
    if sbase is not None:
        # ---- 主席台：敞开的舞台，不是楼（V08_t62、V08_t66、V03_t50）。自台口向后：走道+白栏杆 → 红色台阶 → 台面 → 灰白背墙（后面是实心的后台）；上面是红褐色桁架 + 银白顶棚 ----
        kb = int(round(sbase/s)); Z_FL, Z_BK, U_BK = 5.25, 11.25, 14.0             # 台面高 5.25（墙顶走道 3.75 + 3 级台阶，估）；背墙高约 6 m；台面进深约 9 m（估，V08_t66）
        def stage_top(a, u):
            if u < 2.0: return 3.75
            if u < 5.0: return 4.25 + 0.5*int(u-2.0)
            return Z_FL if u < U_BK else Z_BK
        for (i, j) in raster_s(zt_, s):
            x, y = X0+(i+0.5)*s, Y0+(j+0.5)*s; a, u = stage_au(x, y); tp = stage_top(a, u)
            for k in range(int(math.floor((ground_top(x, y)-1.0)/s)) + 1 - kb, int(tp/s)):
                z = (k+0.5)*s
                if z < 3.75: c = stage_front(a, z) if u < 0.75 else H3("#dbd8db")
                elif u < 2.0: c = H3("#c9c7c8")
                elif u < 5.0: c = H3("#b5433f")                                     # 台前通长红色台阶（V08_t62、V08_t66；做 3 级，每级高 0.5 宽 1 m）
                elif u < U_BK: c = H3("#9fb4c4") if u < 6.0 else H3("#c9c9c9")      # 台面浅灰砖，台口一条蓝灰色砖带（V08_t66）
                elif u < U_BK+0.75 and z < Z_FL+2.5 and (1.0 <= a < 2.5 or ZW-2.5 <= a < ZW-1.0): c = H3("#4a4540")      # 背墙两端各一个门洞（V08_t62）
                else: c = H3("#c9c9c9")                                             # 灰白背墙；后台其余各面没拍到 → 同色平墙
                SD[(i, j, kb+k)] = c
            if u < 0.5:                                                            # 台口白色栏杆
                SD[(i, j, kb+int(4.25/s))] = H3("#f0f0f0")
                if int(a/s) % 4 == 0: SD[(i, j, kb+int(3.75/s))] = H3("#f0f0f0")
            if U_BK-1.0 <= u < U_BK and (1.5 <= a < 2.5 or ZW-2.5 <= a < ZW-1.5):    # 背墙两侧各吊一组黑色音箱（V08_t66）
                for k in range(int(8.25/s), int(10.75/s)): SD[(i, j, kb+k)] = H3("#1c1c1e")
        cv = {}
        for qa in range(int((ZW+2.0)/0.25)):                                        # 顶棚：两侧各挑出 1 m，前沿挑到台阶上方（台口整面敞开，没有柱和侧墙——素材里看不到）
            for qu in range(int((ZD-1.0)/0.25)):
                a, u = -1.0 + qa*0.25, 1.0 + qu*0.25; x, y = ZB_[0] + zf[0]*a + zd[0]*u, ZB_[1] + zf[1]*a + zd[1]*u
                cv.setdefault((int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s))), (a, u))
        for (i, j), (a, u) in cv.items():
            ia, iu = int((a+1.0)/s), int((u-1.0)/s); k0 = kb + int(Z_BK/s); edge = u < 1.6 or a < -0.4 or a > ZW+0.4 or u > ZD-0.6
            if ia % 4 == 0 or iu % 4 == 0: SD[(i, j, k0)] = H3("#7a4a3a")           # 红褐色钢管空间桁架，厚约 1.5 m（3 层方块：下弦格 / 腹杆 / 上弦格）
            if (ia % 4 == 0 or iu % 4 == 0) and (ia+iu) % 2 == 0: SD[(i, j, k0+1)] = H3("#7a4a3a")
            if ia % 4 == 2 or iu % 4 == 2 or edge: SD[(i, j, k0+2)] = H3("#7a4a3a")
            up_ = min(2, int(min(u-1.0, ZD-u)/3.2))                                     # 前后两块浅坡，中间高约 1 m [卫星：顶棚中线一道折线；V03 t50 檐口约 13、顶约 14.3]
            for q_ in range(1, up_+1): SD[(i, j, k0+3+q_)] = H3("#f7fdfd")
            SD[(i, j, k0+3)] = H3("#94583f") if edge else H3("#f7fdfd")             # 银白色压型钢板屋面，檐口一圈锈色（V08_t66）；单坡方向只是"大概"，做成平的
    fine_mesh(SD, s, "西区看台")

    # ====================== 围网、篮架（0.5 米格）======================
    FN = {}; s = 0.5
    def f60_fence(pts, h=4.0):
        """深绿色铁丝围网，高约 4 m（V08_t52、V08_t54）：立柱 + 顶横杆 + 隔格镂空的网。离镜头路线不到 4.5 m 的格子不建。"""
        seen = set(); n = 0
        for (x1, y1), (x2, y2) in zip(pts[:-1], pts[1:]):
            m = int(math.hypot(x2-x1, y2-y1)/0.25) + 1
            for q in range(m+1):
                x, y = x1 + (x2-x1)*q/m, y1 + (y2-y1)*q/m; c = (int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s)))
                if c in seen: continue
                seen.add(c); n += 1; g = ground_top(x, y)
                if f60_near(x, y, g+h, 4.5): continue
                for k in range(int(h/s)):
                    if n % 6 == 0 or k == int(h/s)-1 or (n+k) % 2 == 0: FN[(c[0], c[1], int(round(g/s))+k)] = H3("#2f5f43")
    PB = F60["PB"]; MG = PB[376384804]
    f60_fence([MG[0], MG[1], MG[2], MG[3]])                                         # 田径场东北、东、东南三边（东边确定；东南一段 V09_t30 可见一道线，大概）
    f60_fence(PB[376384780]); f60_fence([(-285.2, -44.0), (-237.4, -44.0)]); f60_fence([(-262.0, 1.0), (-262.0, -44.0)])         # 网球场四周 + 北 2 片与南 9 片之间那道（V08_t54、卫星）
    f60_fence(PB[376384781])                                                        # 篮球场四周
    for p in sd["pitches"]:                                                         # 白色篮架，每片两端各一个（V09_t30、卫星；高 3 m 余，尺寸为估）
        if p.get("sport") != "basketball": continue
        xs_ = [q[0] for q in p["poly"]]; ys_ = [q[1] for q in p["poly"]]; xm = (min(xs_)+max(xs_))/2
        for yb_, sg in ((min(ys_), 1), (max(ys_), -1)):
            g = int(round(ground_top(xm, yb_)/s)); i = int(math.floor((xm-X0)/s)); j = int(math.floor((yb_-sg*0.75-Y0)/s))
            for k in range(7): FN[(i, j, g+k)] = H3("#e8e8e8")
            FN[(i, j+sg, g+6)] = H3("#e8e8e8"); FN[(i, j+sg*2, g+6)] = H3("#e8e8e8")
            for di in (-1, 0, 1):
                for k in (5, 6, 7): FN[(i+di, j+sg*3, g+k)] = H3("#e8e8e8")
    F60["PAL"] = [hexc(c_) for c_ in ("#2f6b2a", "#3c7d2f", "#4b8f36")]
    def f60_tree(D, tx, ty, h, r, seed=0, cone=False, pal=None, g=None):
        """0.5 米格的小树：树干 + 椭球冠（cone=True 为塔形针叶树）。"""
        if not (X0+6 <= tx < X0+NX-6 and Y0+6 <= ty < Y0+NY-6): return
        r_ = random.Random(int(tx*7.3+ty*13.1)*31+seed); P_ = pal or F60["PAL"]; i0, j0 = int(math.floor((tx-X0)*2)), int(math.floor((ty-Y0)*2)); kg = int(round((ground_top(tx, ty) if g is None else g)*2)); H_ = int(h*2); R_ = r*2; Ri = int(math.ceil(R_))
        k0 = int(H_*(0.12 if cone else 0.3)); kc, rz = (H_+k0)/2, (H_-k0)/2
        for k in range(0, int(kc)): D[(i0, j0, kg+k)] = (0.12, 0.07, 0.035, 0)
        for k in range(k0, H_):
            rk = R_*(1-(k-k0)/(H_-k0))+0.4 if cone else R_*math.sqrt(max(0.0, 1-((k+0.5-kc)/rz)**2))
            for a in range(-Ri, Ri+1):
                for b_ in range(-Ri, Ri+1):
                    q = a*a+b_*b_
                    if q <= rk*rk and (q > (rk-1.5)**2 or k > H_-3 or k == k0) and r_.random() > 0.08:
                        c_ = P_[r_.randrange(3)]; sh = 0.8+0.3*(k-k0)/max(1, H_-k0); D.setdefault((i0+a, j0+b_, kg+k), (c_[0]*sh, c_[1]*sh, c_[2]*sh, 0))
    def f60_box(D, x, y, z0, lx, ly, lz, ang, col, s_=0.5, mat=0):
        """以 (x,y) 为中心、长 lx 沿 ang 度（自正东逆时针）的长方体。"""
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); R_ = math.hypot(lx, ly)/2+s_
        for i in range(int((x-R_-X0)/s_), int((x+R_-X0)/s_)+1):
            for j in range(int((y-R_-Y0)/s_), int((y+R_-Y0)/s_)+1):
                if not (0 <= i < NX/s_ and 0 <= j < NY/s_): continue
                dx, dy = X0+(i+0.5)*s_-x, Y0+(j+0.5)*s_-y
                if abs(dx*ca+dy*sa) <= lx/2 and abs(-dx*sa+dy*ca) <= ly/2:
                    for k in range(int(round(z0/s_)), max(int(round(z0/s_))+1, int(round((z0+lz)/s_)))): D[(i, j, k)] = H3(col, mat)
    def f60_car(D, x, y, ang, col, g=None):
        g = ground_top(x, y) if g is None else g
        f60_box(D, x, y, g, 4.5, 1.9, 1.0, ang, col); f60_box(D, x, y, g+1.0, 2.4, 1.7, 0.5, ang, "#2b3038", mat=1)
    for tx, ty in F60["trees"]: f60_tree(FN, tx, ty, 6.0, 2.0, 61)                 # 小路两侧小乔木：高约 6 m、冠径约 4 m（尺寸估）
    for q in range(19):                                                            # 田径场北缘一排塔形针叶树 [卫星：u -14…60、v 95…103 一排带长影的尖冠树]，间距 4 m、高 8 m 为估
        f60_tree(FN, *f60_txy(-14+q*4.0, 98.0 + (q % 2)*1.5), 8.0, 1.7, 62, True, [hexc(c_) for c_ in ("#24552a", "#2d6430", "#376f35")])
    gT = ground_top(*f60_txy(20.0, 0.0))
    f60_box(FN, *f60_txy(19.8, -62.0), gT, 7.5, 5.0, 1.0, -20.5, "#4f7fd0")          # 南端半圆区的蓝色跳高垫 [卫星；V07 t182、V08 t52]
    for q in range(4): f60_box(FN, *f60_txy(-33.5, -45.5-q*0.8), gT, 2.5, 0.8, 0.8+q*0.7, -20.5, "#5cc7dc")      # 可移动的青色登高梯 [V03 t43、t50，V07 t182]
    for q in range(6):                                                             # 东侧草带北段一排单双杠：白色立柱、蓝色横杆 [V08 t55.5；卫星 (70,13) 附近]，个数间距为估
        for dv in (-1.0, 1.0): f60_box(FN, *f60_txy(71.0, 4.0+q*4.0+dv), gT, 0.5, 0.5, 2.5, 0, "#e8eaee")
        f60_box(FN, *f60_txy(71.0, 4.0+q*4.0), gT+2.0, 0.5, 2.5, 0.5, -20.5, "#4a78c8")
    for (u_, v_) in ((-6.0, 30.0), (-6.0, -35.0), (52.0, 28.0), (52.0, -30.0)):      # 场边几个活动小球门 [V08 t52、V03 t43]，位置为估
        for dv in (-1.5, 1.5): f60_box(FN, *f60_txy(u_, v_+dv), gT, 0.5, 0.5, 2.0, 0, "#f2f2f2")
        f60_box(FN, *f60_txy(u_, v_), gT+1.5, 0.5, 3.0, 0.5, -20.5, "#f2f2f2")
    for (x_, y_, dx_) in ((-286.0, -57.0, 0), (-286.0, -80.0, 0), (-286.0, -103.0, 0), (-238.0, -25.0, 0), (-286.0, -145.0, 0), (-286.0, -183.0, 0), (-225.0, -150.0, 0), (-225.0, -170.0, 0), (-225.0, -183.0, 0)):
        g_ = ground_top(x_, y_)                                                      # 球场边的蓝顶小凉棚，约 1.5×7 m [卫星；V08 t54]，高 2.5 m 为估
        for dy_ in (-3.0, 0.0, 3.0): f60_box(FN, x_, y_+dy_, g_, 0.5, 0.5, 2.5, 0, "#e8eaee")
        f60_box(FN, x_, y_, g_+2.5, 1.6, 7.0, 0.5, 0, "#5f86cc")
    for (x_, y_) in ((-287.5, -122.0), (-287.5, -172.0), (-287.5, -224.0), (-241.5, -224.0), (-223.0, -122.0), (-223.0, -172.0), (-286.5, 2.0), (-236.5, 2.0), (-236.5, -60.0), (-286.5, -60.0), (-262.0, -118.0)):
        g_ = ground_top(x_, y_); f60_box(FN, x_, y_, g_, 0.5, 0.5, 12.0, 0, "#eceef0"); f60_box(FN, x_, y_, g_+11.5, 2.0, 0.5, 0.5, 0, "#f6f6f2")      # 球场四周白色高杆灯 [V08 t54、V09 t33]，具体位置为估
    for q, (x_, y_) in enumerate(((-333.0, 20.0), (-326.0, 20.0), (-309.0, 18.0), (-304.0, 6.0), (-280.0, 17.0), (-275.0, 17.0), (-266.0, 17.0), (-252.0, 17.0), (-246.0, 17.0))):
        f60_car(FN, x_, y_, 90, ("#f0f0f0", "#e4e6e8", "#3a3d42", "#f0f0f0", "#8a2f2f")[q % 5])      # 两块停车场里的车 [卫星、V07 t182 以白车为主]
    # ---- 篮球场东南角小楼 [V09 t33 西面与北面、V07 t182 东面与屋顶、卫星]：橙米色抹灰；南面没有拍到 → 平墙 ----
    HS = {}; WL_, SH_, DK_ = "#eab795", "#eef0f0", "#4a4a4c"
    def f60_hw(x, y, z, n):
        if n[0] < -0.5 and y > -234.0:                                               # 西面：两扇白色卷帘门 + 上方带栏杆的小阳台 + 成对的百叶窗 + 檐下小圆孔
            for yc in (-218.0, -227.0):
                if abs(y-yc) < 2.6 and z < 3.6: return H3(SH_)
                if abs(y-yc) < 3.0 and 4.4 <= z < 5.2: return H3("#c98f70")
                if 0.6 <= abs(y-yc) < 1.7 and 5.2 <= z < 7.0: return H3("#b98a72")
                if 0.9 <= abs(y-yc) < 1.4 and 8.0 <= z < 8.5: return H3(DK_)
        if n[0] > 0.5 and x > -216 and min(abs(y-c) for c in (-236.5, -231.0, -225.5, -220.0)) < 0.7:                    # 东面：下部 4 个方窗、上方小圆孔 [V07 t182]
            if 2.0 <= z < 3.6: return H3(DK_, 1)
            if 4.6 <= z < 5.1 and y > -234: return H3(DK_)
        if n[0] > 0.5 and x < -220 and z > 8.4 and ((y+240) % 2.7) < 2.0: return H3("#8f9aa5", 1)                      # 屋顶中间高差处一排 8 个百叶高窗，朝东 [V07 t182]
        if n[1] > 0.5 and abs(x+219.0) < 0.6 and 4.6 <= z < 7.4: return H3(DK_, 1)                                       # 北面：一道竖长窗
        return H3(WL_)
    hb_ = fine_building(HS, [F60["H1"]], s, lambda x, y: 9.8 if x < -224.5 else 8.2, f60_hw, lambda x, y: H3("#c9bdb2"), None, H3(WL_))
    if hb_ is not None:
        fine_building(HS, [F60["H2"]], s, lambda x, y: 6.5, f60_hw, lambda x, y: H3("#c9c1b6"), hb_, H3(WL_))
        for q in range(16):                                                         # 北面室外楼梯：白色柱 + 踏步 + 2 层小平台 [V09 t33]
            f60_box(HS, -219.0-q*0.5, -210.9, hb_+4.0-q*0.25, 0.5, 1.6, 0.5, 0, "#f0ece6")
        f60_box(HS, -217.5, -210.9, hb_+4.0, 3.0, 2.0, 0.5, 0, "#f0ece6")
        for x_ in (-216.5, -219.0): f60_box(HS, x_, -210.0, hb_, 0.5, 0.5, 6.0, 0, "#f0ece6")
        f60_box(HS, -217.5, -210.9, hb_+6.0, 3.0, 2.0, 0.5, 0, "#f0ece6")
    for (p_, q_) in (((-240.5, -226.0), (-240.5, -200.5)), ((-240.5, -200.5), (-215.0, -200.5)), ((-215.0, -200.5), (-206.5, -208.0)), ((-206.5, -208.0), (-204.5, -240.0))):
        m = int(math.hypot(q_[0]-p_[0], q_[1]-p_[1])*2)                            # 小楼院子四周的白色宝瓶栏杆围栏，高约 1.8 m [V09 t33]
        for a in range(m+1):
            x, y = p_[0]+(q_[0]-p_[0])*a/m, p_[1]+(q_[1]-p_[1])*a/m; g_ = int(round(ground_top(x, y)*2)); i, j = int(math.floor((x-X0)*2)), int(math.floor((y-Y0)*2))
            if not (0 <= i < NX*2 and 0 <= j < NY*2): continue
            for k in range(4):
                if k in (0, 3) or a % 2 == 0 or a % 8 == 1: HS[(i, j, g_+k)] = H3("#ece8df")
    fine_mesh(HS, s, "篮球场东南角小楼")
    fine_mesh(FN, s, "西区围网篮架")

    # ====================== 0.2 米细部：球门、主席台校徽、体育馆馆名金字 ======================
    DT = {}; s = 0.2
    def f60_put(x, y, z, col):
        DT[(int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s)), int(math.floor(z/s)))] = col
    if "pitch" in F60:                                                              # 两端各一个白色标准球门 7.32×2.44 m（V08_t52；场边的小球门是活动的，不做）
        cx, cy, ax, pp, a_, b_ = F60["pitch"]
        for sg in (1, -1):
            gx_, gy_ = cx + ax[0]*a_*sg, cy + ax[1]*a_*sg; g = ground_top(gx_, gy_)
            for q in range(-37, 38):
                v = q*0.1; f60_put(gx_ + pp[0]*v, gy_ + pp[1]*v, g+2.3, H3("#f2f2f2"))
            for v in (-3.66, 3.66):
                for q in range(25): f60_put(gx_ + pp[0]*v, gy_ + pp[1]*v, g + q*0.1, H3("#f2f2f2"))
                for q in range(16): f60_put(gx_ + pp[0]*v + ax[0]*sg*q*0.1, gy_ + pp[1]*v + ax[1]*sg*q*0.1, g+0.05, H3("#f2f2f2"))
    if sbase is not None:                                                           # 背墙正中圆形校徽：蓝圈白底、直径约 3.8 m（V08_t62/t66、V03 t50 量）；图案在方块里画不出，只做蓝圈 + 白底 + 中间一块浅蓝
        for qa in range(-19, 20):
            for qz in range(-19, 20):
                r_ = math.hypot(qa, qz)*0.1
                if r_ > 1.9: continue
                c = H3("#2f6fc0") if r_ > 1.65 else (H3("#6fb7dd") if (abs(qa) <= 5 and abs(qz) <= 5) else H3("#f4f6f8"))
                for u in (U_BK-0.35, U_BK-0.55):
                    a = ZW/2 + qa*0.1; f60_put(ZB_[0] + zf[0]*a + zd[0]*u, ZB_[1] + zf[1]*a + zd[1]*u, sbase + Z_FL + 3.3 + qz*0.1, c)
    fine_mesh(DT, s, "西区细部")
    if os.environ.get("DBG_F"):                                                     # 自查：各部分离路线的最近距离、因离路线太近而没建的围网格子
        print("[F60] sbase", sbase, "fence skipped frames", sorted(set(f for f, _ in F60["skip"]))[:40], len(F60["skip"]))
        for nm_, D_, s_ in (("看台", SD, 0.5), ("围网", FN, 0.5), ("细部", DT, 0.2)):
            if not D_: continue
            P_ = (np.array(list(D_.keys()), np.float32) + 0.5)*s_ + np.array((X0, Y0, 0), np.float32); best = (1e9, 0)
            for q in range(0, len(F60["rt"]), 2):
                d_ = float(np.sqrt(((P_ - F60["rt"][q])**2).sum(1).min()))
                if d_ < best[0]: best = (d_, 2901+q)
            print("[F60] 最近距离", nm_, round(best[0], 1), "帧", best[1])
