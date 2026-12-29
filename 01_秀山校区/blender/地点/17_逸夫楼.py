# -*- coding: utf-8 -*-
"""地点模块（由 build_voxel.py 在各阶段 exec；用法见 地点/说明.md）。第六轮新增（C 组）：计科楼（逸夫楼）。
依据：V06 t0–t3 自北向南俯瞰（北立面、西端、屋面）、V07 t190 自西南俯瞰（南立面、东侧塔块）、V09 t5–t7（西北角）、V03 t96（东立面远景）、卫星图（平面分块）。
高低分块的高度按 OSM 6 层 × 3.9 m 和画面比例估。"""
if PHASE == "early":
    C17_ID = 1231092242
    C17_OK = C17_ID not in STYLE and C17_ID not in CUSTOM                      # 若别的模块已经接手这栋楼就让开
    if C17_OK: CUSTOM.add(C17_ID)
if PHASE == "fine" and C17_OK:
    def c17_fine():
        poly = next((b["poly"] for b in sd["buildings"] if b["id"] == C17_ID), None)
        if not poly: return
        D = {}; s = 0.5; W = H3("#e2d6c0"); W2 = H3("#cdbfa7"); GL = H3("#22303c", 1); RF = H3("#8f8a82"); RL = H3("#5f5b56"); FR = H3("#e9dfcd")
        def h(x, y):
            if y > -224.0: return 22.0 if x < 158.6 else 25.5                   # 北楼：西段低一层、东段高 [V06 t0、V09 t5]
            if y > -237.3 and x >= 158.0: return 22.0                           # 中段：带花架屋面的高体块 [卫星图、V06 t0]
            if x >= 170.0 and y > -249.5: return 24.0                           # 东南的实墙塔块 [V07 t190]
            return 19.5                                                         # 南楼
        def wall(x, y, z, n):
            hh = h(x, y); zf = z % 3.9
            if z > hh-1.2: return W
            if z < 0.6: return H3("#a39c90")
            if abs(n[1]) >= abs(n[0]):
                if n[1] > 0 and y > -209:                                       # 北立面：西端实墙上两道竖向通高玻璃槽，其余每层通长窗 + 浅色横栏 [V06 t0 放大]
                    if x < 143: return GL if (132.0 <= x < 134.0 or 136.5 <= x < 139.5) and z > 3 else W
                    if x > 211: return W
                    if zf < 1.0 or zf >= 3.3: return W
                    return W2 if (x % 7.0) < 0.6 or 1.7 <= zf < 2.0 else GL
                if n[1] < 0 and y < -255:                                       # 南立面：大白框里 4 排通长玻璃 + 横向白栏，右边一组方窗 [V07 t190 放大]
                    if 138.0 <= x < 162.0 and z < 17.5: return FR if zf < 0.9 else GL
                    if 164.0 <= x < 173.0: return GL if (1.0 <= zf < 3.0 and (x % 3.0) >= 0.6) else W
                    return W
                if zf < 1.0 or zf >= 3.2: return W                              # 其余朝南、朝内的面：每层通长窗 [V07 t190 上排、V06 t0 中排]
                return W2 if (x % 6.0) < 0.6 else GL
            if n[0] > 0 and x > 210: return GL if (zf >= 0.9 and -221.5 < y < -209.0) else FR                # 东端：白框里深色玻璃、每层一道白栏 [V03 t96 放大]
            if n[0] < 0 and x < 131: return GL if (-214.6 <= y < -213.0 or -250.2 <= y < -248.6) and z > 3 else W     # 西端：大片实墙，中间一道竖缝窗 [V09 t5 放大]
            return GL if (1.2 <= zf < 2.8 and (y % 5.0) < 1.6) else W
        def roof(x, y):                                                         # 深灰屋面 + 约 5 m 见方的分格缝 [V06 t0 放大、V09 t5]
            return RL if (x % 5.0) < 0.5 or (y % 5.0) < 0.5 else RF
        base = fine_building(D, [poly], s, h, wall, roof, parapet=W)
        kb = int(round(base/s))
        def box(x0, x1, y0, y1, z0, z1, c, fn=None):
            for i in range(int((x0-X0)/s), int((x1-X0)/s)):
                for j in range(int((y0-Y0)/s), int((y1-Y0)/s)):
                    if fn is None or fn(X0+(i+0.5)*s, Y0+(j+0.5)*s):
                        for k in range(int(z0/s), int(z1/s)): D[(i, j, kb+k)] = c
        box(162, 211, -221.5, -209.0, 26.5, 27.0, FR, lambda x, y: (x-162) % 4.5 < 0.6 or x > 210.3 or y < -220.8 or y > -209.7)    # 北楼东段屋顶混凝土花架 [卫星图、V07 t190、V09 t5]
        box(161, 202, -236.0, -226.0, 23.0, 23.5, FR, lambda x, y: (x-161) % 4.5 < 0.6 or y < -235.3 or y > -226.7)                  # 中段花架 [卫星图、V06 t0]
        box(131, 137, -258.0, -251.0, 19.5, 22.5, W); box(152, 156, -215.0, -211.0, 22.0, 24.5, W)                                   # 屋顶楼梯间 [V06 t0、卫星图]
        fine_mesh(D, s, "逸夫楼")
    c17_fine()
