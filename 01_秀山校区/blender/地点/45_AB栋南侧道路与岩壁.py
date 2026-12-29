# -*- coding: utf-8 -*-
"""地点模块（第六轮新增，B 组）：AB 栋篮球场南侧的慧中路东段，以及路南那段红褐色裸露岩壁——同学们叫它"假山"。
依据：现场影像（抽帧 q_XXXXX.jpg，下面写作 [q XXXXX]；另按秒抽的写作 [q tNN]），平面位置按卫星图：
  · 岩壁：路南一条 1–2 m 宽的草带和矮绿篱之后就是岩壁，表面是大块不规则的红褐/暗紫褐色岩石，竖向裂隙、深色水渍，西段是一道道弯曲的竖向凸棱 [q t10.75、00361、00406、t13.55]
    高度按 00406（人眼高 1.6 m、岩脚距镜头约 15 m）推约 5–7 m，西段、中段高，东端向下收 [估]；东西范围约 x 218–308：西端由 [q t10.75] 的视角推（岩壁在视点以西约 55 m 处接上树林），±8 m；东端按卫星图——x 308–332、y 23–40 是一块浅色铺装地，不再有岩壁，[q 00406] 左缘的白杆就在 (307.5,33)
  · 顶上黑色铁栏杆、一排灌木和大树，东端一棵深绿色塔形树 [q 00406、t13.55]；栏杆后是裸土坡 [卫星 x 256–292 的橙褐色地面]
  · 6 号、7 号、8 号公寓在山上（视频字幕原话；画面里它们的首层在岩壁顶以上）→ 30 米格的公开高程分辨不出这道坎，这里把 y<28 的台地抬到岩壁顶的高度，再向南、东、西缓缓接回原地形（坡的长短为估）
  · 路面：浅灰水泥路，黄色虚线中线，两条车道上的白色菱形，南侧白框停车位，路口前的斑马线、停止线；北侧红褐色砖铺人行道、灰白路缘石，白色单臂路灯、灯杆旁灰色垃圾桶、蓝色道旗 [q 00496–00991]
  · 球场南缘草地：一排红褐色叶子的乔木（树干下半截刷白）、青绿色细立柱和单杠、矮石条凳 [q 00001、00136、00226]"""
if PHASE == "early":
    def b45_ss(v, a, b): t_ = np.clip((v-a)/(b-a), 0, 1); return t_*t_*(3-2*t_)
    def b45_H(x):                                                             # 岩壁顶比路面高多少（米）[q 00361、00406、t10.75 推，估]
        return np.interp(x, [208, 216, 224, 238, 252, 290, 300, 308, 330, 366, 396], [0.0, 1.5, 4.0, 5.5, 6.5, 6.5, 5.8, 4.8, 4.0, 3.5, 0.0])
    def b45_raise(X, Y, E0, road):
        """台地抬高量：北缘 y=28 处为岩壁顶（东段 x>308 没有岩壁，7 号楼前放成 y 17–23 的草坡），向南到 y=-60 接回原地形。"""
        edge = np.where(X < 216, 1-b45_ss(Y, 18.0, 33.5), np.where(X < 308, (Y < 28.0)*1.0, np.where(X < 334, 1-b45_ss(Y, 17.0, 23.0), 1-b45_ss(Y, 17.0, 33.0))))
        return np.maximum(0, (road + b45_H(X) - E0))*edge*b45_ss(Y, -60.0, -16.0)
    for r_ in sd["roads"]:                                                    # 慧中路东段（路口 x≈308 以东）同样是浅灰水泥路 [卫星 x 320–440、y 40–46]
        if any(312 < q_[0] < 425 and 36 < q_[1] < 50 for q_ in r_["line"]) and r_["kind"] in ("residential", "service", "unclassified", "tertiary", "living_street") and not r_.get("col"): r_["col"] = "#bdb9b1"
    trees[:] = [t for t in trees if not (203 < t[0] < 322 and 12 < t[1] < 45)]    # 岩壁和路上的通用树去掉，坡顶的树在 fine 段按位置种
    # 分工：山上的公寓和坡上的树由 F 组的 48_*.py 负责——只要那个文件存在，下面这几栋和坡上（y<20）的树就自动不建，避免重复。
    # 台地抬高（B45_HILL）留在本模块，岩壁顶、栏杆要靠它；48 若要自己做山体，在它的 early 段写 B45_HILL = False 即可（岩壁本身的高度按路面算，不受影响）。
    B45_HILL = True; B45_DORM = not any(os.path.basename(m_).startswith("48_") for m_ in MODS)
    # ---- 山坡上的老宿舍：卫星图上全是平顶（浅灰褐色水泥屋面），北立面 5 排窗；屋顶相对楼脚的视差约 10 m → 高约 15.5 m（表里按 6 层灰瓦坡顶写的，不对）----
    # 7 号米黄色外墙 [q t13.55、00406]；6 号两端各有一个凸出、略高的灰白楼梯塔（东塔顶上有天线）[卫星；q 00406]；8 号浅灰白 [卫星]
    if B45_DORM:
        for b45_i, b45_w in ((1565100315, "#cdcbc4"), (1565100316, "#d6d7d4"), (1219030436, "#e4d6b8"), (1564892818, "#cdcbc4"), (1564892820, "#cdcbc4"), (1564892821, "#cdcbc4")):
            STYLE[b45_i] = dict(h=15.5, fh=3.0, roof="flat", wall=b45_w, roofcol="#a99e8e")
        def b45_bld(i_, x0, x1, y0, y1, h_, w_, rc_, **k_):
            sd["buildings"].append(dict(id=i_, name="", poly=[(x0, y0), (x1, y0+(x1-x0)*0.07), (x1, y1+(x1-x0)*0.07), (x0, y1), (x0, y0)])); STYLE[i_] = dict(h=h_, fh=3.0, roof="flat", wall=w_, roofcol=rc_, **k_)
        b45_bld(9_045_001, 246.5, 254.3, -8.0, 6.0, 18.0, "#c9c7c0", "#8d877d"); b45_bld(9_045_002, 291.0, 299.0, -5.5, 9.0, 18.0, "#c9c7c0", "#8d877d")      # 6 号两端的楼梯塔 [卫星 x 250–258、294–302 减去视差]，高为估
        # OSM 里漏掉、卫星图上清清楚楚的楼（位置已减去视差）：8 号南面一栋、4 号南面一栋、3 号南面一条双坡顶平房；层数按屋顶视差和影子估
        b45_bld(9_045_003, 211.5, 246.0, -41.5, -32.0, 15.5, "#cdcbc4", "#a99e8e"); b45_bld(9_045_004, 255.5, 290.5, -57.0, -47.0, 12.5, "#cdcbc4", "#7d7468")
        b45_bld(9_045_005, 310.5, 344.0, -56.0, -48.5, 4.0, "#cdcbc4", "#8f8a82"); STYLE[9_045_005].update(roof="gable", ridge=0, slope=0.4, rise=1.5)
        b45_bld(9_045_006, 245.6, 249.4, 8.5, 13.5, 3.0, "#e8e8e6", "#eeeeec", facade="blank"); b45_bld(9_045_007, 305.0, 309.0, -31.0, -21.0, 3.0, "#d5d5d0", "#5f7fae", facade="blank")   # 白顶小屋、蓝顶棚 [卫星]
if PHASE == "ground":
    b45_X, b45_Y = np.meshgrid(np.arange(NX)+X0+0.5, np.arange(NY)+Y0+0.5, indexing="ij")
    b45_j = int(np.clip(38-Y0, 0, NY-1)); b45_road = E[:, b45_j].copy()             # 各 x 处的路面高
    b45_R = b45_raise(b45_X, b45_Y, E, b45_road[:, None]) if B45_HILL and Y0 < 38 < Y0+NY else np.zeros((NX, NY))
    b45_m = b45_R > 0.05
    E = np.where(b45_m, E+b45_R, E); G = np.where(b45_m & ~WATER, np.floor(E).astype(int), G)
if PHASE == "ground05":
    b45_X2, b45_Y2 = np.meshgrid(np.arange(NX*2)*0.5+X0+0.25, np.arange(NY*2)*0.5+Y0+0.25, indexing="ij")
    if B45_HILL and Y0 < 38 < Y0+NY:
        b45_r5 = E05[:, int((38-Y0)*2)][:, None]; b45_R5 = b45_raise(b45_X2, b45_Y2, E05, b45_r5)
        b45_m5 = (b45_R5 > 0.05) & NEARf & ~FLATf; Z2 = np.where(b45_m5, np.floor((E05+b45_R5)*2).astype(int)+1, Z2)
    def b45_p(m_, c_): COL05[m_ & NEARf] = hexc(c_)
    def b45_rc(x0, x1, y0, y1): return (b45_X2 >= x0) & (b45_X2 < x1) & (b45_Y2 >= y0) & (b45_Y2 < y1)
    b45_n = ((np.floor(b45_X2*2).astype(np.int64)*7919) ^ (np.floor(b45_Y2*2).astype(np.int64)*104729)) % 11
    b45_v = np.sin(b45_X2*0.33+1.7*np.sin(b45_Y2*0.29))+np.sin(b45_Y2*0.41+1.3*np.sin(b45_X2*0.23))
    b45_g = lambda m_: [b45_p(m_ & (b45_n < 4), "#6f8f3c"), b45_p(m_ & (b45_n >= 4) & (b45_n < 8), "#7d9a44"), b45_p(m_ & (b45_n >= 8), "#668536")]
    # 坡顶：x 250–296 裸土夹草，其余林下草地；岩壁脚下草带 [卫星；q 00406]
    b45_t = b45_rc(210, 304, 9, 28); b45_g(b45_t); b45_p(b45_t & (b45_v > 0.5) & (b45_n < 8), "#84784e"); b45_p(b45_rc(252, 296, 14, 28) & (b45_v > -0.6) & (b45_n < 9), "#b08a66")
    b45_g(b45_rc(203, 308.5, 28, 35)); b45_g(b45_rc(308.5, 372, 14, 34)); b45_p(b45_rc(308.5, 332, 23.5, 35), "#a9a69f"); b45_p(b45_rc(332, 332.5, 23.5, 35) | b45_rc(308.5, 332.5, 23, 23.5), "#cfccc4")      # 岩壁东头的铺装空地 [卫星 x 308–332、y 23–40，阴影里能看出浅色边界]，用途看不出，不画车位
    # 路面与标线 [q t10.75、00496、00901]
    b45_p(b45_rc(206, 312, 35, 45), "#b4b1aa"); b45_p(b45_rc(216, 308.5, 26, 28), "#7d675c"); b45_p(b45_rc(203, 308.5, 34.5, 35), "#cfccc4")
    for b45_x in np.arange(246, 306, 6.0): b45_p(b45_rc(b45_x, b45_x+2.5, 40.5, 41), "#d8a83a")
    b45_p(b45_rc(246, 306, 37.5, 38), "#ecebe6")
    for b45_x in np.arange(246, 307, 6.0): b45_p(b45_rc(b45_x, b45_x+0.5, 35.5, 38), "#ecebe6")
    for b45_x, b45_y in ((254, 43), (272, 43), (290, 43), (262, 39.25), (280, 39.25)):    # 菱形标线，长轴顺着路；间距估
        b45_d = np.abs(b45_X2-b45_x)/2.4+np.abs(b45_Y2-b45_y)/1.2; b45_p((b45_d <= 1.0) & (b45_d > 0.52), "#ecebe6")
    b45_p(b45_rc(242.5, 243, 41, 45), "#ecebe6")
    for b45_y in np.arange(35.5, 45, 1.0): b45_p(b45_rc(238, 241, b45_y, b45_y+0.5), "#ecebe6")
    b45_p(b45_rc(243.5, 306, 44.5, 45), "#ecebe6"); b45_p(b45_rc(237.5, 306, 45, 45.5), "#d2cfc8")
    b45_p(b45_rc(237.5, 304, 45.5, 49) & (b45_n < 6), "#9a7a70"); b45_p(b45_rc(237.5, 304, 45.5, 49) & (b45_n >= 6), "#8d6e66")
if PHASE == "fine":
    b45_RK = {}; b45_VG = {}; b45_r = random.Random(45); b45_s = 0.5
    def b45_in(x, y): return X0+3 < x < X0+NX-3 and Y0+3 < y < Y0+NY-3
    def b45_c(c0, a=0.88, b=1.1): c = hexc(c0); q = b45_r.uniform(a, b); return (c[0]*q, c[1]*q, c[2]*q, 0)
    # ---- 岩壁：把立面分成大小不一的岩块（0.5 米格），每块有自己的进退和颜色；块与块之间是凹进去的深色裂隙 ----
    b45_sd = []
    x = 214.0
    while x < 322:
        w_ = b45_r.uniform(2.6, 5.2); z = -0.5
        while z < 8.5:
            h_ = b45_r.uniform(1.8, 4.4); b45_sd.append((x+w_/2+b45_r.uniform(-.9, .9), z+h_/2, b45_r.choice((-1.5, -1.0, -0.5, 0.0, 0.0, 0.5, 0.5, 1.0)), b45_r.randrange(100))); z += h_
        x += w_
    b45_PE = ("#a87a66", "#9a6d5a", "#b08a70", "#8b6558", "#bd9d80", "#a07663"); b45_PW = ("#92605e", "#875656", "#9e6b66", "#7a5354")      # 东段红褐、西段暗紫红 [q 00406 / t10.75]
    for i in range(int((214-X0)*2), int((308.5-X0)*2)):
        x = X0+(i+0.5)*0.5
        if not b45_in(x, 30): continue
        zr = b43_zt(x, 36.0); H_ = float(b45_H(x))*float(b45_ss(x, 213, 219))*float(1-0.45*b45_ss(x, 302, 308.5))
        top_ = H_ + 0.55*math.sin(x*0.55)+0.45*math.sin(x*1.27+1.0)+0.3*math.sin(x*2.3)            # 顶缘起伏的圆丘 [q 00361]
        yb = 31.3 + 0.7*math.sin(x*0.21)+0.4*math.sin(x*0.63+2)                                    # 岩脚线
        for k in range(-3, int(top_*2)+1):
            z = k*0.5
            q = sorted(((x-a)**2+((z-b)*1.15)**2, d, n) for a, b, d, n in b45_sd if abs(x-a) < 7)[:2]
            gap = math.sqrt(q[1][0])-math.sqrt(q[0][0]); d, n = q[0][1], q[0][2]
            we = 1 if x < 262 else 0                                                                  # 西段弯曲竖棱 [q t10.75]
            rib = math.sin(x*1.5+1.9*math.sin(z*0.75+x*0.13)) if we else 0
            crack = gap < 0.42 or (we and rib < -0.72)
            yf = yb - 0.28*max(0, z) + d*(0.6 if we else 1.0) + (0.8*rib if we else 0) - (1.2 if crack else 0) - 1.6*max(0, z-top_+1.0)
            if z < 1.0: yf += 0.6*(1.0-z)                                                              # 岩脚略外摊
            j1 = int((yf-Y0)*2); j0 = int((26.5-Y0)*2)
            pal = b45_PW if we else b45_PE; c0 = pal[n % len(pal)]
            stain = (math.sin(x*0.9+n) + 0.5*math.sin(x*3.1)) > 0.95 and z > top_*0.25                    # 自上而下的深色水渍
            if crack: c0 = "#46352f"
            elif stain: c0 = "#6d5750"
            elif z > top_-1.0: c0 = "#77625a" if n % 3 else "#877064"                                     # 顶面风化发黑 [q 00361]
            for j in range(j0, j1+1):
                if j < j1-3 and k < int(top_*2)-1: continue
                b45_RK[(i, j, int(round(zr*2))+k)] = b45_c(c0)
            if not crack and k > 1 and b45_r.random() < (0.05 if d > 0.4 else 0.015):                      # 石缝、石台上的草和小灌木
                for q_ in range(b45_r.choice((1, 2, 2))): b45_VG[(i, j1+1, int(round(zr*2))+k+q_)] = b45_c(b45_r.choice(("#5f7f36", "#4f6f32", "#7a8a3f")))
            if not crack and b45_r.random() < 0.02 and z > 2:                                              # 垂下来的枯藤 [q 00406 右侧]
                for q_ in range(b45_r.randrange(2, 5)): b45_VG.setdefault((i, j1+1, int(round(zr*2))+k-q_), b45_c("#6b553f"))
    for i in range(int((306.5-X0)*2), int((309-X0)*2)):                                                   # 东端头转过来的一小段侧面 [q 00406 左缘；转角以南被挡，估]
        for j in range(int((20-Y0)*2), int((30-Y0)*2)):
            x, y = X0+(i+0.5)*0.5, Y0+(j+0.5)*0.5
            if not b45_in(x, y): continue
            kz = int(round(b43_zt(312, 30)*2)); hh = 4.0+0.6*math.sin(y*0.9)-1.6*max(0, x-307.4)-0.12*(30-y)
            for k in range(-2, int(hh*2)): b45_RK.setdefault((i, j, kz+k), b45_c(b45_PE[int(y*0.45+k*0.23) % 6] if int(y*2+k) % 9 else "#46352f"))
    for k in range(-1, 14):                                                                                 # 白色斜杆 [q 00406 左缘；卫星 (307.5,33) 的细白条]
        if b45_in(308, 33): b45_VG[(int((308.0-X0)*2)-k//5, int((32.6-Y0)*2), int(round(b43_zt(310, 34)*2))+k)] = H3("#e2e4e3")
    fine_mesh(b45_RK, b45_s, "假山岩壁")
    # ---- 岩壁顶：黑色铁栏杆（立杆密、上下两道横杆）[q 00406、t13.55] ----
    b45_K = H3("#1d1e20")
    for i in range(int((220-X0)*2), int((307-X0)*2)):
        x = X0+(i+0.5)*0.5
        if not b45_in(x, 27): continue
        j = int((26.3-Y0)*2); kg = int(round(b43_zt(x, 26.3)*2))
        b45_VG[(i, j, kg+2)] = b45_K
        if i % 2 == 0:
            for k in (0, 1): b45_VG[(i, j, kg+k)] = b45_K
    b45_pk = lambda *P_: (lambda: b45_c(b45_r.choice(P_)))
    b45_GN = b45_pk("#4f7f38", "#5c8a40", "#476f34"); b45_DN = b45_pk("#3d6634", "#466f38", "#365a30"); b45_RD = b45_pk("#75453a", "#855243", "#674039", "#8d6248", "#5d4236")
    # ---- 岩壁顶上的灌木和大树 [q 00406、t10.75：栏杆后密密一层灌木再加中等乔木；卫星：x 205–248 成片树冠，x 258–276 一丛，x 276–292 是裸土]，棵位估 ----
    for x in np.arange(222, 304, 2.1):
        if 276 < x < 291 and b45_r.random() < 0.6: continue
        if b45_in(x-3, 25): b43_blob(b45_VG, x, 24.6+b45_r.uniform(-.5, .5), b43_zt(x, 24.6)+0.8, b45_r.uniform(1.0, 1.5), b45_r.uniform(0.9, 1.4), b45_GN)
    b45_T = [(214, 24, 7, 2.8), (219, 21, 8, 3.0), (225, 23, 7.5, 2.8), (231, 21.5, 8, 3.0), (237, 23, 7, 2.8), (242, 20, 7.5, 2.8), (249, 22.5, 7, 2.6), (255, 21, 6.5, 2.5), (260, 22, 7.5, 2.9), (264.5, 17.5, 8, 3.0), (269.5, 21, 7.5, 2.9), (274, 16, 7.5, 2.8),
             (212, 17, 8, 3.0), (222, 14.5, 8, 3.0), (229, 14, 8.5, 3.2), (236, 15, 8, 3.0), (261, 12, 7.5, 2.8), (268, 12, 7.5, 2.8), (294, 21.5, 6.5, 2.5), (299.5, 22, 7, 2.7), (207, 21, 6.5, 2.6), (208, 28, 6, 2.4), (212, 31, 6, 2.3), (205.5, 14, 7, 2.8)]
    for x, y, h, r in b45_T:
        if y < 20 and not B45_DORM: continue
        if b45_in(x-4, y-4): b43_tree(b45_VG, x, y, h, r, b45_GN if b45_r.random() < 0.6 else b45_DN)
    if b45_in(302.5, 23): b43_cedar(b45_VG, 303.0, 21.5, 8.5, 1.5)
    # ---- 岩脚的矮绿篱：不整齐，高约 1 m [q t10.75、00406] ----
    for i in range(int((218-X0)*2), int((307-X0)*2)):
        x = X0+(i+0.5)*0.5
        if not b45_in(x, 33): continue
        for j in range(int((32.6-Y0)*2), int((34.0-Y0)*2)):
            kg = int(round(b43_zt(x, 33.5)*2))
            for k in range(2 + (1 if math.sin(x*1.3)+math.sin(x*0.47) > 0.5 else 0)):
                if b45_r.random() < 0.94: b45_VG[(i, j, kg+k)] = b45_c(b45_r.choice(("#3f6a30", "#4a7634", "#365c2c")))
    # ---- 球场南缘一排红褐色叶子的乔木，树干下半截刷白 [q 00001、00136、00226]；棵位按卫星图树冠 (245,54)(251,54)(262,54)(281–286,55)(297,53) 补成一排，间距估 ----
    for q, x in enumerate((244.5, 250.8, 256.8, 262.6, 269.0, 275.5, 281.5, 287.5, 293.5, 299.0)):
        y = 53.2+b45_r.uniform(-.5, .5)
        if not b45_in(x-4, y-4): continue
        b43_blob(b45_VG, x, y, b43_zt(x, y)+5.2+b45_r.uniform(-.3, .5), 2.9, 1.9, b45_RD); kg = int(round(b43_zt(x, y)*2))
        for k in range(-1, 9): b45_VG[(int((x-X0)*2), int((y-Y0)*2), kg+k)] = H3("#dcdcd6") if k < 3 else H3("#57473d")
    # ---- 草地上的青绿色细立柱和单杠 [q 00001、00226]：球场南边一线高立柱约 4 m，两副矮的约 2.3 m；位置估 ----
    b45_B = {}; b45_TL = H3("#4e8f92")
    def b45_post(x, y, h):
        kg = int(round(b43_zt(x, y)/0.2))
        for k in range(int(h/0.2)): b45_B[(int((x-X0)/0.2), int((y-Y0)/0.2), kg+k)] = b45_TL
        return kg
    for x in np.arange(247, 285, 4.6):
        if b45_in(x, 59.5): b45_post(x, 59.5, 4.0)
    for x0 in (285.5, 290.0, 294.5):
        for a in (0, 2.4):
            if b45_in(x0+a, 58): kg = b45_post(x0+a, 58.0, 2.4)
        if b45_in(x0, 58) and b45_in(x0+3, 58):
            for i in range(int((x0-X0)/0.2), int((x0+2.4-X0)/0.2)+1): b45_B[(i, int((58.0-Y0)/0.2), kg+11)] = H3("#3a3d3f")
    # 人行道与草地之间的矮石条凳 [q 00001、00136 右下]；灯杆旁灰色垃圾桶、灯杆上蓝色道旗 [q 00901]
    for x0 in (268.0, 284.0):
        if b45_in(x0, 49.6):
            kg = int(round(b43_zt(x0, 49.6)/0.2))
            for i in range(int((x0-X0)/0.2), int((x0+3.0-X0)/0.2)):
                for j in range(int((49.3-Y0)/0.2), int((49.9-Y0)/0.2)): b45_B[(i, j, kg+1)] = b45_B[(i, j, kg)] = H3("#8b8780")
    if b45_in(244.2, 46):
        kg = int(round(b43_zt(244.2, 46)/0.2))
        for i in range(3):
            for j in range(3):
                for k in range(5): b45_B[(int((244.9-X0)/0.2)+i, int((46.2-Y0)/0.2)+j, kg+k)] = H3("#6c7073")
    # 白色单臂路灯，臂朝路面（南）[q 00901、t10.75：路口前一根，往东再有]；间距估
    for x in (243.8, 270.0, 296.0):
        if not b45_in(x, 42): continue
        i, j, kg = int((x-X0)/0.2), int((45.9-Y0)/0.2), int(round(b43_zt(x, 45.9)/0.2))
        for k in range(45):
            for a in (0, 1): b45_B[(i+a, j, kg+k)] = H3("#e4e7e9")
        for b in range(1, 12): b45_B[(i, j-b, kg+42+min(2, b//4))] = H3("#e4e7e9")
        for b in range(9, 14): b45_B[(i, j-b, kg+44)] = b45_B[(i+1, j-b, kg+44)] = H3("#c9ced2")
        if x < 250:
            for a in (-3, -2, -1, 2, 3, 4):
                for k in range(16, 22): b45_B[(i+a, j, kg+k)] = H3("#2f62ad")
    fine_mesh(b45_B, 0.2, "假山路段小件"); fine_mesh(b45_VG, b45_s, "假山路段植被")
