# -*- coding: utf-8 -*-
"""校园共用小品（所有地点模块的 fine 阶段都能直接调用）。原创方块造型；尺寸按素材或常规。
用法：D = {}；lamp(D, x, y, 朝向度) …；最后 fine_mesh(D, 0.2, "地点名_小品")。除注明外格子边长 s=0.2，朝向 0=东 90=北，x,y 为米。
  kbox(D, x, y, z, 长, 宽, 高, 朝向, 颜色, mat=0)  旋转方盒：x,y 中心，z 底面绝对高度
  lamp / camera_pole / bench / bin_ / hedge / bike / ebike / car / person / sign_board / notice_board / fence_mesh / bball_hoop / tree_pit / ac_unit / bollard / planter
  put_tree(T, x, y, 树种)  树（s=0.5 的字典，单独 fine_mesh(T, 0.5, …)）：3 法桐 4 水杉 5 大香樟 0–2 常绿阔叶"""
KS = 0.2
def _hsh(*a):
    h = 1469598103
    for v in a: h = ((h ^ (int(v)*2654435761 & 0xffffffff))*16777619) & 0xffffffff
    return (h >> 8 & 0xffff)/65535.0
def kbox(D, x, y, z, L, W, H, ang, col, mat=0, s=KS):
    c = col if isinstance(col, tuple) else H3(col, mat); c = (c[0], c[1], c[2], mat or (c[3] if len(c) > 3 else 0))
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); R = (abs(L*ca)+abs(W*sa))/2+s, (abs(L*sa)+abs(W*ca))/2+s
    k0 = int(round(z/s)); k1 = max(k0+1, int(round((z+H)/s))); hl, hw = max(L/2, s*.5), max(W/2, s*.5)
    for i in range(int(math.floor((x-R[0]-X0)/s)), int(math.ceil((x+R[0]-X0)/s))+1):
        for j in range(int(math.floor((y-R[1]-Y0)/s)), int(math.ceil((y+R[1]-Y0)/s))+1):
            dx, dy = X0+(i+.5)*s-x, Y0+(j+.5)*s-y; u, v = dx*ca+dy*sa, -dx*sa+dy*ca
            if -hl-1e-6 <= u < hl-1e-6 and -hw-1e-6 <= v < hw-1e-6:
                for k in range(k0, k1): D[(i, j, k)] = c
def _off(x, y, ang, u, v=0.0):
    a = math.radians(ang); return x+u*math.cos(a)-v*math.sin(a), y+u*math.sin(a)+v*math.cos(a)
def lamp(D, x, y, ang=0, h=7.0, blue=True):                                  # 白杆、下段刷蓝约 1 米、单臂、蓝白扁灯头 [V05 t8–t11]
    z = ground_top(x, y); kbox(D, x, y, z, .2, .2, h, 0, "#e9ecee")
    if blue: kbox(D, x, y, z, .2, .2, 1.1, 0, "#2458b8")
    for u in (0.3, 0.6, 0.9, 1.2, 1.5): a, b = _off(x, y, ang, u); kbox(D, a, b, z+h-.2+u*.12, .3, .2, .2, ang, "#e9ecee")
    a, b = _off(x, y, ang, 1.8); kbox(D, a, b, z+h, .8, .4, .2, ang, "#dfe6ee"); kbox(D, a, b, z+h+.2, .4, .4, .2, ang, "#4f7fc8")
def camera_pole(D, x, y, ang=0):                                             # 监控杆：白杆蓝脚、水平横臂、白箱 [V05 t10–t12]
    z = ground_top(x, y); kbox(D, x, y, z, .2, .2, 4.6, 0, "#eef0f1"); kbox(D, x, y, z, .2, .2, 1.4, 0, "#2458b8")
    a, b = _off(x, y, ang, 1.4); kbox(D, a, b, z+4.4, 2.8, .2, .2, ang, "#eef0f1"); a, b = _off(x, y, ang, 2.7); kbox(D, a, b, z+4.2, .4, .2, .2, ang, "#30343a")
    kbox(D, *_off(x, y, ang, .3), z+2.6, .4, .4, .7, ang, "#e6e9ea")
def bench(D, x, y, ang=0, col="#9c6a3c"):
    z = ground_top(x, y)
    for v in (-.2, 0, .2): kbox(D, *_off(x, y, ang, 0, v), z+.4, 1.6, .16, .2, ang, col)
    for u in (-.6, .6): kbox(D, *_off(x, y, ang, u), z, .2, .5, .4, ang, "#5c6064")
    kbox(D, *_off(x, y, ang, 0, .4), z+.6, 1.6, .2, .5, ang, col)
def bin_(D, x, y, ang=0):
    z = ground_top(x, y)
    for u, c in ((-.35, "#2f6fb5"), (.35, "#4a4f55")): kbox(D, *_off(x, y, ang, u), z, .6, .5, 1.0, ang, c); kbox(D, *_off(x, y, ang, u), z+1.0, .6, .5, .2, ang, "#d9dcdd")
def hedge(D, x1, y1, x2, y2, w=1.6, h=0.7, col="#3f8a2e", s=KS):             # 修剪绿篱：顶面平，表面深浅叶块
    L = math.hypot(x2-x1, y2-y1) or 1e-6; ux, uy = (x2-x1)/L, (y2-y1)/L; c = H3(col); hw = w/2; n = int(round(h/s))
    for i in range(int((min(x1, x2)-hw-X0)/s)-1, int((max(x1, x2)+hw-X0)/s)+2):
        for j in range(int((min(y1, y2)-hw-Y0)/s)-1, int((max(y1, y2)+hw-Y0)/s)+2):
            dx, dy = X0+(i+.5)*s-x1, Y0+(j+.5)*s-y1; t = min(max(dx*ux+dy*uy, 0), L)
            if math.hypot(dx-t*ux, dy-t*uy) > hw: continue
            k0 = int(round(ground_top(X0+(i+.5)*s, Y0+(j+.5)*s)/s))
            for k in range(k0-1, k0+n):
                q = (.72, .86, 1, 1.08, 1.24)[int(_hsh(i, j, k)*5) % 5]*(.72+.28*(k-k0+1)/n); D[(i, j, k)] = (c[0]*q, c[1]*q, c[2]*q, 0)
CARC = ("#f2f3f3", "#f2f3f3", "#d8dadb", "#2b2e33", "#8f959b", "#a92a2a", "#2d4f86", "#c9b48a")
def car(D, x, y, ang=0, col=None):                                           # 普通轿车/SUV，无品牌特征
    z = ground_top(x, y); col = col or CARC[int(_hsh(x*7, y*7)*len(CARC)) % len(CARC)]
    kbox(D, x, y, z+.3, 4.4, 1.8, .7, ang, col); kbox(D, *_off(x, y, ang, -.2), z+1.0, 2.4, 1.6, .45, ang, "#1f2a35", 1); kbox(D, *_off(x, y, ang, -.2), z+1.45, 2.0, 1.5, .2, ang, col)
    for u in (-1.4, 1.4):
        for v in (-.85, .85): kbox(D, *_off(x, y, ang, u, v), z, .7, .25, .6, ang, "#1c1d1f")
    for v in (-.6, .6): kbox(D, *_off(x, y, ang, 2.2, v), z+.6, .2, .4, .2, ang, "#fff3c8"); kbox(D, *_off(x, y, ang, -2.2, v), z+.6, .2, .4, .2, ang, "#c22a22")
def bike(D, x, y, ang=0, col=None):
    z = ground_top(x, y); col = col or ("#3a78c9", "#e0b02a", "#c94236", "#e8e8e8", "#46a35a")[int(_hsh(x*9, y*9)*5) % 5]
    for u in (-.5, .5): kbox(D, *_off(x, y, ang, u), z, .6, .15, .6, ang, "#25272a")
    kbox(D, x, y, z+.5, .9, .15, .2, ang, col); kbox(D, *_off(x, y, ang, -.3), z+.7, .3, .2, .2, ang, "#25272a"); kbox(D, *_off(x, y, ang, .45), z+.7, .15, .5, .25, ang, "#9aa0a6")
def ebike(D, x, y, ang=0, col=None):
    z = ground_top(x, y); col = col or ("#e9e9e6", "#3d5f8f", "#b9403a", "#5b6a5b", "#2e3136", "#d9c08a")[int(_hsh(x*11, y*5)*6) % 6]
    for u in (-.6, .6): kbox(D, *_off(x, y, ang, u), z, .5, .2, .5, ang, "#222427")
    kbox(D, *_off(x, y, ang, -.2), z+.4, 1.0, .35, .4, ang, col); kbox(D, *_off(x, y, ang, -.25), z+.8, .8, .3, .15, ang, "#26282b"); kbox(D, *_off(x, y, ang, .5), z+.4, .25, .4, .7, ang, col)
def person(D, x, y, ang=0, z=None, seed=None):                               # 原创方块学生，约 1.7 米，背双肩包的居多
    z = ground_top(x, y) if z is None else z; q = int((_hsh(x*13, y*17) if seed is None else _hsh(seed, 3))*997)
    top = ("#f4f4f0", "#4f86c6", "#e8b84a", "#d7685c", "#7fb48a", "#33383f", "#b9a4cf")[q % 7]; leg = ("#2c3a55", "#3a3b3f", "#8a8f97", "#c8b792")[q//7 % 4]
    for v, u in ((-.12, .1), (.12, -.1)): kbox(D, *_off(x, y, ang, u, v), z, .2, .2, .8, ang, leg)
    kbox(D, x, y, z+.8, .25, .5, .6, ang, top); kbox(D, x, y, z+1.4, .3, .3, .3, ang, "#e9bf98"); kbox(D, *_off(x, y, ang, -.05), z+1.6, .35, .35, .2, ang, ("#2a2320", "#3b2a20", "#191919")[q % 3])
    if q % 5 < 3: kbox(D, *_off(x, y, ang, -.25), z+.9, .2, .4, .45, ang, ("#30343c", "#a6473f", "#3f6a8c")[q//3 % 3])
def sign_board(D, x, y, ang=0, w=.8, h=1.0, post=1.6, col="#f2f4f5", band="#c62f2b"):
    z = ground_top(x, y); kbox(D, x, y, z, .2, .2, post, 0, "#c9cdd0"); kbox(D, x, y, z+post, .2, w, h, ang, col); kbox(D, x, y, z+post+h-.3, .2, w, .2, ang, band)
def notice_board(D, x, y, ang=0, w=3.2, col="#c4302b", face="#5f9f63"):      # 红框宣传栏 [V05 t8]；ang = 板面朝向
    z = ground_top(x, y)
    for v in (-w/2, w/2): kbox(D, *_off(x, y, ang, 0, v), z, .2, .2, 2.4, ang, "#e9e9e6")
    kbox(D, x, y, z+.8, .2, w, 1.5, ang, col); kbox(D, *_off(x, y, ang, .1), z+1.0, .2, w-.5, 1.1, ang, face)
def fence_mesh(D, x1, y1, x2, y2, h=1.8, col="#1f5a3a", step=3.0, s=KS):     # 勾花围网：立柱+上下横杆+隔格网丝（可透视）
    L = math.hypot(x2-x1, y2-y1); c = H3(col); n = int(L/s); m = int(round(h/s)); st = max(1, int(round(step/s)))
    for q in range(n+1):
        x, y = x1+(x2-x1)*q/max(n, 1), y1+(y2-y1)*q/max(n, 1); i, j = int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s)); k0 = int(round(ground_top(x, y)/s))
        for k in range(m+1):
            if q % st == 0 or q == n or k in (0, m) or (q+k) % 4 == 0: D[(i, j, k0+k)] = c
def bball_hoop(D, x, y, ang=0, double=False, col="#8fcfb4"):                 # 浅绿弯臂篮架、玻璃板白框 [V07 t170；V04 t43.5]；ang=篮筐伸出方向
    z = ground_top(x, y); kbox(D, x, y, z, 1.6, .9, .5, ang, col); kbox(D, x, y, z+.5, .3, .3, 2.2, ang, col)
    for a in ((ang, ang+180) if double else (ang,)):
        for q in range(7): kbox(D, *_off(x, y, a, .2+q*.25), z+2.6+min(q, 3)*.15, .3, .2, .25, a, col)
        kbox(D, *_off(x, y, a, 1.9), z+2.9, .2, 1.8, 1.1, a, "#f4f6f6"); kbox(D, *_off(x, y, a, 1.95), z+3.1, .2, 1.4, .7, a, "#a9c6cf", 1)
        for u, v in ((2.15, -.2), (2.15, .2), (2.5, -.2), (2.5, .2), (2.35, .2), (2.35, -.2), (2.5, 0)): kbox(D, *_off(x, y, a, u, v), z+3.05, .2, .2, .2, a, "#e2602c")
def floodlight(D, x, y, ang=0, h=8.0, n=2):                                  # 球场灯杆：灰白细杆、砖红小底座、方形投光灯 [V07 t170]
    z = ground_top(x, y); kbox(D, x, y, z, .6, .6, .4, 0, "#a5533f"); kbox(D, x, y, z+.4, .2, .2, h, 0, "#d9dcdc"); kbox(D, x, y, z+h, .2, n*.8, .2, ang, "#d9dcdc")
    for q in range(n): kbox(D, *_off(x, y, ang, .2, (q-(n-1)/2)*.8), z+h+.1, .3, .6, .5, ang, "#f3f5f2")
def bollard(D, x, y, h=.7, col="#b9b6ae"): kbox(D, x, y, ground_top(x, y), .4, .4, h, 0, col)
def tree_pit(D, x, y, w=1.6, col="#a9a69e"):
    z = ground_top(x, y)
    for a in (0, 90, 180, 270): kbox(D, *_off(x, y, a, w/2), z, .2, w, .2, a, col)
def planter(D, x, y, L, W, ang=0, h=.5, col="#b3aea4", leafc="#4b9336", flower=None):
    z = ground_top(x, y); kbox(D, x, y, z, L, W, h, ang, col); kbox(D, x, y, z+h-.2, L-.6, W-.6, .5, ang, leafc)
    if flower:
        for q in range(int(L*W*1.5)): u, v = (_hsh(q, x, 1)-.5)*(L-.9), (_hsh(q, y, 2)-.5)*(W-.9); kbox(D, *_off(x, y, ang, u, v), z+h+.3, .2, .2, .2, 0, flower)
