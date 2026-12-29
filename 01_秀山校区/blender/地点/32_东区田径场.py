# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。
东区田径场 —— 第三轮订正（核对清单：参考/核对_第三轮/东区田径场.md）。
素材简称：SAT = 数据/sat_z19.jpg（带坐标裁图 audit/tmp_C/sat_field.jpg、sat_k.jpg）；
V08z = 参考帧/局部_V08_t29_放大3倍.jpg；V03z = 参考帧/局部_V03_t72_放大_东侧围网与跑道.jpg。
第六轮补：北、南两侧围网，场南两排小树与绿篱，西北角混凝土入口与大门，东南角红色支路，跑道内缘白线，南跑道上的蓝灰方块，
西围网上的白色展板，北侧足球小门，环场路灯。依据 [V01 t15/t17]（从西北俯拍，北、西两侧）、[V07 t21.8]（南侧）、[V08 t29]、[卫星]。
注意：OSM 的两个 track 多边形比卫星影像偏北约 6–8 m（影像里红跑道外缘 y 286.5..399.5，OSM 内圈是 y 295..405）；
地面颜色、道路都来自卫星影像，所以场地一律按影像量的位置做。"""

if "v29_vol" not in globals(): exec(compile(open(os.path.join(HERE, "地点", "29_东区补建工具.py"), encoding="utf-8").read(), "29_", "exec"), globals())

if PHASE == "early":
    _C32_OUT = (381.0, 484.0, 279.5, 411.0)          # 场地外边界（路缘/围网线；SAT 量，±1 m）
    _C32_TRK = (390.5, 473.5, 286.5, 399.5)          # 红跑道外缘（SAT 逐格量红色像素，±1 m）
    _C32_TW = 3.5                                    # 跑道宽约 3.5 m（约 4 道；SAT）
    _C32_R = 9.5                                     # 跑道外缘圆角半径（核对清单"内缘约 8 m"；SAT 上量约 6–10 m，估）
    def _c32_early():
        n_ = 0
        for p_ in sd["pitches"]:                     # 把 OSM 的两个 track 多边形换成影像量的矩形（整平范围随之对齐）
            cx_ = sum(q_[0] for q_ in p_["poly"])/len(p_["poly"]); cy_ = sum(q_[1] for q_ in p_["poly"])/len(p_["poly"])
            if p_["kind"] == "track" and 380 < cx_ < 480 and 290 < cy_ < 410:
                x0_, x1_, y0_, y1_ = _C32_OUT if n_ == 0 else _C32_TRK; n_ += 1
                p_["poly"] = [(x0_, y0_), (x1_, y0_), (x1_, y1_), (x0_, y1_)]
        # 环场道路：OSM 的南段中线在 y≈282（影像里南侧路是 y 270..279，OSM 那条会压到跑道南缘），西段在 x≈380（影像 x 376..380）→ 按影像挪正
        for r_ in sd["roads"]:
            L_ = r_.get("line") or []
            for a in range(len(L_)):
                x, y = L_[a][0], L_[a][1]
                if 376 <= x <= 492 and 280 <= y <= 421:
                    if y < 286: y = 274.5
                    if x < 386: x = 377.5
                    L_[a] = [x, y]
        # 西北角场外的蓝色四坡顶小房（SAT：x 357..370, y 378..404，屋面有四坡折线；V08z 左上蓝顶）。
        # 1 层约 4 m（估）；墙色、立面素材里看不到（无依据，先用浅灰实墙）。
        sd["buildings"].append({"id": 9032001, "name": "田径场西北蓝顶小房", "poly": [(357.0, 378.0), (370.0, 378.0), (370.0, 404.0), (357.0, 404.0)]})
        STYLE[9032001] = dict(h=4.0, fh=4.0, roof="hip", roofcol="#43709e", wall="#d8d6d0", facade="blank", slope=0.7, rise=2.5, ridge=90)
        # 树：卫星影像是冬季，落叶树识别不到。V08z：九食堂/K1 与西围网之间是树冠连成片的高大乔木林带；场地北侧 y≈424 是一整排连续的行道树。
        def near_tree(x, y, d):
            for t_ in trees:
                if abs(t_[0]-x) < d and abs(t_[1]-y) < d and math.hypot(t_[0]-x, t_[1]-y) < d: return True
            return False
        add = []
        for k_ in range(13):                         # 西侧林带：两列交错，株距 7 m（估：冠幅 6–8 m 连成片）；x 位置 = SAT 上食堂东墙与场西小路之间的绿带
            add.append((367.0, 286.0 + k_*7.0, 0)); add.append((373.0, 289.5 + k_*7.0, 0))
        for (x, y) in ((345.0, 330.0), (352.0, 336.0), (359.0, 330.0), (346.0, 342.0), (356.0, 343.0)): add.append((x, y, 0))   # 食堂北墙与 K1 之间（SAT 深色树冠、V08z）
        for k_ in range(17): add.append((384.0 + k_*6.0, 424.0, 0))      # 北侧一排，株距 6 m（估）
        for k_ in range(15): add.append((388.0 + k_*6.1, 284.3, 2))        # 场南两排小树，株距约 6 m [卫星：y≈284.5 与 279.5 两排深色点]
        for k_ in range(12):
            if not 460 < 390.0 + k_*6.1 < 468: add.append((390.0 + k_*6.1, 279.8, 2))
        for (x, y, kk) in add:
            if 357.0-3 < x < 370.0+3 and 378.0-3 < y < 404.0+3: continue    # 不压蓝顶小房
            if not near_tree(x, y, 4.5 if y > 286 else 3.5): trees.append([x, y, kk])
    _c32_early()

if PHASE in ("ground", "ground05"):
    def _c32_rr(x, y, x0_, x1_, y0_, y1_, r_):
        """点是否在圆角矩形内。"""
        if not (x0_ <= x <= x1_ and y0_ <= y <= y1_): return False
        cx_ = min(max(x, x0_+r_), x1_-r_); cy_ = min(max(y, y0_+r_), y1_-r_)
        return (x-cx_)**2 + (y-cy_)**2 <= r_*r_ if (x != cx_ and y != cy_) else True
    def _c32_col(x, y):
        """该处地面颜色（None = 不属于场地）。"""
        ox0, ox1, oy0, oy1 = _C32_OUT; tx0, tx1, ty0, ty1 = _C32_TRK; w_ = _C32_TW
        if not (ox0 <= x < ox1 and oy0 <= y < oy1): return None
        if _c32_rr(x, y, tx0, tx1, ty0, ty1, _C32_R) and not _c32_rr(x, y, tx0+w_, tx1-w_, ty0+w_, ty1-w_, max(1.0, _C32_R-w_)):
            if PHASE == "ground05" and _c32_rr(x, y, tx0+w_-0.5, tx1-w_+0.5, ty0+w_-0.5, ty1-w_+0.5, max(1.0, _C32_R-w_)): return hexc("#e2ddd6")   # 内缘白线 [V01 t17、卫星]
            return hexc("#9e3f3a")                    # 红色塑胶跑道（V08z、V03z；核对清单取色 #a05959，渲染出来偏粉，略加深）
        if 462.8 <= x < 465.6 and y < 287.0: return hexc("#a5524a")          # 东南角一小段红色支路，从跑道通到场南的路 [卫星]
        if x < 390.6 and 387.0 <= y < 392.0: return hexc("#c4bdb2")           # 西北侧混凝土入口 [卫星、V08 t29]
        if 392.0 <= x < 476.0 and 400.5 <= y < 404.5: return hexc("#b5aea6")  # 跑道北缘外一条浅色混凝土带 [V08 t29、V01 t17]
        if y < 284.0 and x0_in(x): return hexc("#3f7a2e")       # 跑道南侧一条深绿矮篱带（SAT y 281..285 深绿；V08z 下缘）
        # 天然草：黄绿、深浅斑驳，没有白线（V08z #6c7c28、V03z #6c9628）；斑块形状是规则化的近似
        v_ = math.sin(x*0.23 + 1.9*math.sin(y*0.17)) + math.sin(y*0.29 + 1.3*math.sin(x*0.13))
        return hexc("#6c9628") if v_ > -0.3 else (hexc("#6a8f28") if v_ > -1.1 else hexc("#6c8428"))
    x0_in = lambda x: 386.0 <= x < 479.0

if PHASE == "ground":
    def _c32_ground():
        ox0, ox1, oy0, oy1 = _C32_OUT
        for xi in range(int(ox0), int(ox1)+1):
            for yj in range(int(oy0), int(oy1)+1):
                i_, j_ = xi-X0, yj-Y0
                if not inb(i_, j_): continue
                c_ = _c32_col(xi+0.5, yj+0.5)
                if c_ is not None: COL[i_, j_] = c_
    _c32_ground()

if PHASE == "ground05":
    def _c32_ground05():                              # 走廊内按 0.5 米格重画一遍：3.5 m 宽的跑道和圆角更准
        ox0, ox1, oy0, oy1 = _C32_OUT
        for a in range(int(ox0*2), int(ox1*2)+1):
            for b_ in range(int(oy0*2), int(oy1*2)+1):
                i2, j2 = a-X0*2, b_-Y0*2
                if not inb2(i2, j2) or not NEARf[i2, j2]: continue
                c_ = _c32_col(a*0.5+0.25, b_*0.5+0.25)
                if c_ is not None: COL05[i2, j2] = c_
    _c32_ground05()

if PHASE == "fine":
    def _c32_fine():
        D = {}; s_ = 0.5; WH = H3("#f2f2ee"); NET = H3("#3d756e")
        tx0, tx1, ty0, ty1 = _C32_TRK; cx_ = (tx0+tx1)/2
        def col(x, y, z0, z1, c_):
            i_, j_ = int(math.floor((x-X0)/s_)), int(math.floor((y-Y0)/s_))
            if not inb(int(math.floor(x-X0)), int(math.floor(y-Y0))): return
            g_ = ground_top(x, y)
            for k_ in range(int(round((g_+z0)/s_)), int(round((g_+z1)/s_))): D[(i_, j_, k_)] = c_
        # ---- 南北两端的白色 H 形门柱（橄榄球门；V08z 南、北端各一副，确定）。尺寸为估：柱高 9 m、两柱中距 5.5 m、横梁离地 3 m ----
        for gy in (ty1-_C32_TW-1.0, ty0+_C32_TW+1.0):                              # 端线上（跑道内缘内侧 1 m，估）
            for dx in (-2.75, 2.75): col(cx_+dx, gy, 0.0, 9.0, WH)
            x = cx_-2.75
            while x <= cx_+2.75: col(x, gy, 3.0, 3.5, WH); x += 0.5
        # ---- 东、西两侧的青绿色高围网（V08z 西侧、V03z 东侧，确定）：高 5.5 m（估：约 M/N 栋两层）；立柱间距 6 m（估，素材看不清）；
        #      网面用隔格镂空表示半透。----
        for fx in (385.25, 478.75):
            y = _C32_OUT[2]+1.5; n_ = 0
            while y <= _C32_OUT[3]-1.0:
                post = (n_ % 12 == 0)
                i_, j_ = int(math.floor((fx-X0)/s_)), int(math.floor((y-Y0)/s_))
                if inb(int(math.floor(fx-X0)), int(math.floor(y-Y0))):
                    g_ = ground_top(fx, y); k0 = int(round(g_/s_))
                    for k_ in range(k0, k0+11):
                        if post or k_ == k0+10 or (j_+k_) % 2 == 0: D[(i_, j_, k_)] = NET
                y += s_; n_ += 1
        # ---- 第六轮：北、南两侧围网（同一种青绿色网）。北侧 y≈409 [卫星深色双线、V08 t29 远端立柱]；南侧 y≈281.5 [V07 t21.8 绿篱里的网、V01 t17 青绿色带]。南侧较矮（估 3 m）----
        for fy, hk_ in ((_C32_OUT[3]-1.75, 11), (281.75, 6)):
            x = 385.25; n_ = 0
            while x <= 478.75:
                gap = hk_ == 6 and 462.0 <= x < 466.5                             # 红色支路处留口
                i_, j_ = int(math.floor((x-X0)/s_)), int(math.floor((fy-Y0)/s_))
                if not gap and inb(int(math.floor(x-X0)), int(math.floor(fy-Y0))):
                    k0 = int(round(ground_top(x, fy)/s_))
                    for k_ in range(k0, k0+hk_):
                        if n_ % 12 == 0 or k_ == k0+hk_-1 or (i_+k_) % 2 == 0: D[(i_, j_, k_)] = NET
                x += s_; n_ += 1
        for y in range(387, 392):                                                  # 西北入口的白色大门 [卫星、V08 t29：围网在此断开]（样式看不清，按平开栅门，估）
            for q_ in (0.0, 0.5):
                i_, j_ = int(math.floor((385.25-X0)/s_)), int(math.floor((y+q_-Y0)/s_))
                if inb(int(math.floor(385.25-X0)), int(math.floor(y-Y0))):
                    k0 = int(round(ground_top(385.25, y+q_)/s_))
                    for k_ in range(k0, k0+11):
                        D.pop((i_, j_, k_), None)
                        if k_ < k0+5 and (j_ % 2 == 0 or k_ in (k0, k0+4)): D[(i_, j_, k_)] = WH
        for q_ in range(9): v29_box(D, 385.5, 386.0, 352.0+q_*3.6, 354.4+q_*3.6, 1.0, 2.5, WH)      # 西围网内侧一排白色展板/横幅 [V08 t29]（内容看不清，只做白板）
        for q_ in range(5): v29_box(D, 397.0+q_*6.5, 399.0+q_*6.5, 287.5, 288.5, 0.0, 0.5, H3("#5f7f96"))     # 南跑道上等距的 5 块蓝灰色方块 [V08 t29]，用途看不出
        for (x0_, x1_, z0_, z1_) in ((428.0, 428.5, 0, 2.0), (433.0, 433.5, 0, 2.0), (428.0, 433.5, 2.0, 2.5)): v29_box(D, x0_, x1_, 385.0, 385.5, z0_, z1_, WH)      # 北端 H 门柱旁的白色小球门 [V01 t17]
        v29_hedge(D, 387.0, 461.5, 282.0, 283.5, 1.0, "#2f6a2a"); v29_hedge(D, 467.0, 478.0, 282.0, 283.5, 1.0, "#2f6a2a")
        for y in range(292, 412, 24): v29_lamp(D, 483.8, float(y), 1, 0, 8.0)                       # 环场路灯 [V01 t17 能看到成排灯杆；间距估 24 m]
        for x in range(396, 480, 24): v29_lamp(D, float(x), 414.5, 0, 1, 8.0)
        fine_mesh(D, s_, "东区田径场门柱围网")
    _c32_fine()
