# -*- coding: utf-8 -*-
"""D 区之一：塑胶篮球场 L05（5 片）+ 围网、开网门、告示牌、标语牌；同时放 D 区四个文件共用的工具（名字都以 d4 / D4 开头，41/42/43 依赖本文件先运行）。
依据：数据/校内量测_v2.json 的 pitches/facilities（场地、标线、灯杆、单双杠位置，±0.4 m）；照片 网友实拍_20190811/39、40、72、73、74；
      生活区/塑胶篮球场/（搜狐116、t390、美篇022/023、JX t44、SL4 t186）；V07 t165–172；V04 t43–44.5；影像 google_z20。
网门在哪一侧（照片背景推断）：图73 隔着门向里看，正前方是一片场的长轴（远端篮架正对镜头）、场右缘一排灯杆、右边和远处篮架左侧各有一组蓝色单双杠、尽头停着车 →
  只有"东场(L05-E)、站在它南面朝北看"同时满足（右缘灯杆 x≈29.6、东草坪和北草坪各有单双杠 D02、尽头是继教西路停车带）。用近/远篮架的像素差反算：镜头约 (23.3,−149.5)，门约 (22,−144.5)。
  V04 t43（右缘门柱、近处东场南篮架、背后两组背靠背篮架）和 V07 t170（东场东南角外踩出的土路通向围网）与此一致。砖路朝西北斜进（图73），与影像上 (15,−139) 一带的裸地相合。
标语牌在哪一侧：图74 站在网外、场地在右手、网内先见蓝色单双杠、尽头是白灰色楼（成教楼）→ 只能是北侧围网、朝东看；围网约 y=−66（影像上 y≈−67 南北地面颜色不同）。±3 m。"""
import mathutils as _mu
D4G = {"黑健": "0000000601800701800ffffc0ff7fc0c619c1c6ffe1ccffe3dc19c3df1dc7ffffc7c71c03d31c01f6ffc1fe7fc1de1801dfffe1cfffe1df1801dfd001fbffe1f0ffe1c0000000000", "黑康": "000000000800001c001ffffe1ffffe1c0e001dfff81dfff81c0e381ffffe1ffffe1c0e381dfff81ffff81dcf1819cf1c18eff8387ff038fee03fee7877fe3e327e1c003c04000000", "黑源": "00000000000018fffe3cfffe0ee1c404c18000dffc10dffc38dc1c3cdffc1cdffc0cdc1c00dc1c01dffc0ddffc0dc9c01dddd81999dc1bb9cc3bb9ce3377c63327c0000700000000", "黑于": "0000000000001ffff81ffff8003c10001c00001c00001c00001c003ffffc3ffffc3ffffc001c00001c00001c00001c00001c00001c00001c00001c0001fc0001f800000000000000", "黑运": "000000000000187ff83c7ffc1e7ff80f000006000000fffe00fffe00fffe3e0c007e1c603e1c700e18300e38f80e7ffc0e7ffc0e7c0c1f00083fc0007bfffe30fffe000000000000", "黑动": "0000000000c00000c01ff0c01ff0c00000c0000ffc000ffc3ffddc3ff9cc3ff9cc0701cc0661cc0e618c0e718c0e738c0c739c1ffb1c3fff1c1e0e1c001ef8000cf8000000000000", "黑需": "0000000000001ffff81ffff80038003ffffc3ffffc339bcc37dbec30984c07dbe00018007ffffc3ffffc0038001ffff81ffff81ce7381ce6381ce6381ce6f81ce6f8180070000000", "黑要": "0000000000003ffffc3ffffc00e6001ffff81ffff81ce7381ce6381ffff81ffff80070000070003ffffc3ffffc03838007c38007ff00007f8001fff03ff1f81f8038000000000000", "黑毅": "0000000300000707f03ff7f03ff7701ce7300cc6303ff63e7ffe3e3ffc1c0f20003f7ff833effc07c7381dc7387bf37037fbf00fd9e03ddbf079c7f8279f3e079c1c001004000000", "黑力": "0000000018000038000038000038000038001ffffc1ffffc0ffffc00381c00381c00381c00701c00701c00701c00e01c01e01c03c01807c0380f86381e07f80c03f0000000000000", "黑拼": "0000000400000e18380e1c300e0e700e0c603ffffc3ffffc0e7ffc0e0c700e0c700f8c700ffffc7ffffe3e7ffe2e1c700e1c700e1c700e38700e78703ef0703ee0703c4070000000", "黑搏": "0000000c03200e03380cfffc0cfffe0e87843f7ff83f7ffc0e631c0c7ffc0c7ffc0f631c1f7ffc7f779c3e633c0c80700dfffe0cfffe0c18300c3c303e1f703c09f03c01e0000000", "黑钢": "0000000000000e7ffc0e3ffc1fb00c1fb0ec3830ec3834ec3fbecc1fb7cc0633cc0633cc1ff1cc3ff3cc3ff3ec0633ec06377c06366c07be0c0fbc0c0f307c04707c003000000000", "黑城": "0000000001801c01f80c01980c01d80cfffc0cfffc3fe1c07fe1c03effcc0cffdc0cfedc0ce6f80ce6f80feef01fcef03feee07dfcf671fdf60387be038f3e030e1c000008000000", "黑百": "0000000000003ffffc3ffffc0038000038000038000ffff00ffff00ffff00e00700e00700e00700ffff00ffff00e00700e00700e00700e00700ffff00ffff00e00700c0030000000", "黑味": "0000000003000003007f03007f3ff87f7ff8737ff873030073030073030073fffc73fffc730f80730f80730fc07f1fe07f3b7077733873f33c31e31c01c30c000300000300000000", "黑佳": "000000020300030300070300077ffc0e7ffc0e7ffc1c03001e03003cfffe7dfffe3cfffc2c03000c03000cfffc0cfffc0cfffc0c03000c03000e07800ffffe0ffffe0e0000000000", "黑雨": "0000000000003ffffc3ffffc0038000018001ffff81ffffc1ffff81918181b9b981bf9d818f8f81818181a1b181f9f981bf9d819f8d81898181818181819f83838f8000000000000", "黑轩": "000000060000060ffc0e0ffc3feffc3fe0e00c00e01c00e01d80e01980e03b8ffe3ffffe1ffffc0180e00180e003f0e03ff0e03fe0e03b80e00180e00180e00180e00180e0000000", "黑餐": "00000001800001fff801fffc0f86381ff7f03ce3f07dc7f8079f3c0f7e0c7cef8033dbe01ffffe7ffffe3700cc07ffe00700e007fff8070f78070fe007e3f807e07c060008000000", "黑厅": "0000000000000ffffe0ffffe0e00000c00000c00000dfffe0dfffe0dfffc0c03000c03001c03001c03001c03001c03001c0300380300380300383700303f00103f00000000000000", "黑上": "000000000000003800003800003800003800003800003800003bf8003ff8003ff80038000038000038000038000038000038000038000038002038043ffffe3ffffe000000000000", "黑海": "0000000030001838003c78041e7ffe06fffe00e00001fff833fff83d77381c67180c639801fffe03fffe09fffc0ce7380ee3b81cfffc1cfffc19fffc3801703801f01001e0000000", "黑联": "0000000000007fee387fee3039c77019c66019dffc1fdffc1fd3c819c18019c1801fdffc1ffffc19dffc19c3c019e3c03fe7e07fc7707dce7821fe3c01fc1e01f80c01d004000000", "黑华": "00000000000001dc00038c18038c7c070ff80f3fe01f7f003f3c0e370c0e170ffc070ffc0707f8001800001c003ffffc3ffffe3ffffe001c00001c00001c00001c00001c00000000", "黑超": "000000030000030ffc030ffc3feffc3fe39c07831c03071c27bf783ffef83fec70030ffc1b0ffc1bee1c1bee1c1bee1c3b0ffc3f8ffc3f0ff837800073fffe30fffc000000000000", "黑市": "0000000010000078000038003ffffc7ffffe3ffffc0038000038001ffff81ffff81ffff81c38381c38381c38381c38381c38381c38381c39f81c39f01c38e0003800003800000000", "黑停": "00000002030007038007fffe07fffe0e00000e7ff81e7ff81e70383e7ff87e7ff83e00002cfffe0cfffe0cc00e0efffe0e7ffc0e03800e03800e03800e1f800e1f800e0e00000000", "黑车": "00000000800000e00000e0003ffffc3ffffc33c00c038000071c00071c000e1c001ffff01ffff00ffff0001c00001c003ffffc3ffffc3ffffc001c00001c00001c00001c00000000", "黑场": "0000000000000e3fe00e7ff00e7ff00e01e00e07803f8f003fbe4c3ffffc0e3ffc0e06ec0e0eec0e1ccc0e39cc0ff39c0fe39c3f071c3e0e1c303c1c0079f80071f80000c0000000", "黑P": "00000000000000000007ff0007ff8007ffc00701e00700e00700e00700e00701e00703e007ffc007ff8007fe00070000070000070000070000070000070000000000000000000000", "黑让": "0000000000000607000f03000783000383000103000003000003007f03fc7f03fc0703fc07030007030007030007430007c30007c30007c3000f830006fffe04fffe000000000000", "黑学": "0000000000000e30700738e00718e03ffffc3ffffc38001c30001c33ffdc33ffcc000380000f00001e003ffffc3ffffc3ffffc00180000180000180001f80001f80000f800000000", "黑生": "000000000800021c00031c00071c00071c0007fffc0ffffc0e1c081c1c00381c00381c00101c0007fff807fff8001c00001c00001c00001c00001c003ffffe3ffffe000000000000", "黑通": "00000000000030fff838fff81c18700e1fe00cfffc00fffc00e71c00e71c7cfffc7efffc3cc31c0cfffc0cfffc0ce71c0ce31c0ce77c1ec3383f80067bfffe30fffc000000000000", "黑道": "0000000000001038703818e03cfffc1efffc0e8704040700007ff8007ff80070383e7ff83e7ff80e60380e7ff80e7ff80e60380e7ff80e7ff81f80007bfffe31fffe001ffc000000", "黑减": "0000000000d80000fc3000cc39fffc1dfffc1f81c00d80c001ffcc01ffdc0180dc01bed801bef80db6f00fb6f01db6701bbe603bbff63bbff67333be37073e170e1c020400000000", "黑速": "0000000002003007003887041cfffc0efffc0e070004fffc00fff800e7183ee7187efff83efffc0e0f800e1fe00e7ff80ff73c0ec71c1e07003f82007bfffe31fffe001ffc000000", "黑行": "00000002000003bff8073ffc0e3ffc3c000038000033800003fffe077ffe0e7ffe1e00e03e00e03e00e02600e00600e00600e00600e00600e00600e0060fe00e07e0060780000000", "黑3": "000000000000003c0000ff8001ffc003c3c00381e00001e00001e00003c0003f80007f00007f800003c00001e00000e00300e00781e003c3e003ffc001ff80003c00000000000000", "黑6": "000000000000001c00007f8001ffc001e3c003c1e0038000078000073f00077f8007ffc007c1e00780e00780e00780e00380e00381e003e3c001ffc000ff00001c00000000000000", "黑成": "0000000007200007700007300007381ffffe0ffffe0c07000c07000c07180ff3381ff3381c73701c73f01c73e01c71c01c71c41fe3e63befe639de7e387c3c30381c000000000000", "黑教": "000000030100030180071d803fd9803ffbfc0333fc0777fc7fff383fff38038f381fdf301feb303de3f039c1f003b1e03ff9e07ff1e02387f0038f3c0fbe3e0f9c1c0e1800000000", "黑楼": "000000060300063398063bb8061b303f9bb43ffffe3ffffe0f0fe00f3ff80ffbbe1fe30c1e07003efffe76fffe361e70261c70063ee0061fc00607f006fffc06fc3c066008000000", "黑课": "0000000000000c7ffc1e7ffc0f739c07739c007ffc007ffc7e639c7e7ffc7e7ffc0e3ff80e03800efffc0efffc0e0fc00e8fe00f9ff00fbbb80ff39e0e638c084384000380000000", "黑时": "0000000000600000703f80703f807033807031fffe31fffe31bffc3380703f98703f9c70339c70318e70318e703186703184703f80703f80703380703187f03007e00003c0000000", "黑间": "0000000800001c7ffc0e7ffc077ffc07001c3a001c38001c39ff9c39ff9c39c39c39839c39ff9c39ff9c39ff9c39839c39c39c39ff9c39ff9c38001c3800fc3800f8380060000000", "黑严": "0000000000001ffffc1ffffc0073000673380773380773700273200ffffe1ffffe1ffffe1c00001c00001c00001c00001c0000180000380000380000380000300000000000000000", "黑禁": "0000000100800301c03feffc3ffffc3feffc07c3e01fe7f83bffdc3b1dce2300c404f6200ffff007fff00000003ffffc3ffffc031ce0071cf00f1c783ebc3c3cf81c10f800000000", "黑入": "00000000000000c00001f00000f800003800001c00001c00003e00003e00007e0000770000770000e78001e38001c3c00381c00781e00f00f81e007c3c003e38001c100000000000", "黑内": "000000001800001800001800003c003ffffc3ffffc38381c38381c383c1c387e1c38771c38e39c39e3dc3bc1fc3f80fc3b005c38001c38001c38001c3801fc3801f83800f0000000", "黑谢": "0000000018001838183c38181efe180efe1800c7fe00fffe00febc7cc6187cfe980cff980cc6d80dfed80dfef80c1ef80d3e180f3e181fe6181fe61809cef800bef8001cf0000000", "黑合": "000000001800003c00007e0000ff0001e78007c3c00f81f03ffffc7ffffe33ffcc0000000000000ffff00ffff00e00700e00700e00700e00700ffff00ffff00ffff00e0070000000", "黑作": "000000030c00038e00038c00071ffc071ffe0e3ffe0e3f001e77003ee7007ee7fc36c7fc2607000607000607000607fc0607fc0607000607000607000607000e0700060700000000", "黑告": "000000001c00039c00071c0007fff80ffff81ffff83c1c00181c00383c043ffffc3ffffc0000000000000ffff00ffff00e00700e00700e00700ffff00ffff00ffff00e0070000000", "黑大": "0000000018000038000038000038000038003ffffc3ffffc3ffffc003c00003c00003c00007e0000760000e70001e38001c3c007c1e00f80f83f007e3c003c38000c000000000000", "行公": "00000000000000000000000000000000c0f000e07801e0f801c3800300000e08000018000018000038000071000061c000ffc000fee000e0c0000000000000000000000000000000", "行共": "00000000000000020000030000038000e30000f3000073c00077e0007fc001f70003e60001e7f8007ff800fe0007e0001f80801e30c000e0e003c1e00180e0018040000000000000", "行管": "0000000000000006000007800187c001af0003e30007e300003fc000f86007f0f0065ff00cff000cc6000cfe0000f00000c60000ff0000e30000c70000fe00007600000000000000", "行理": "0000000000000000000000000003f0038f1807f3980f97f8079ff00197b00393f007cfe01f8fc003038003c7c0039fc00787800f07f00c3ff8001e10000000000000000000000000", "行与": "00000000000000000000780000c60000c700007f00007c00006800006000006f8000ffe000fce000e070000c60007e6003f8e007c0c00371c0001f80000f00000000000000000000", "行法": "0000000000000000000003800401c007818003c38003c3f00607c0081f00083e000c4f800c8fe00d8dc00983801907401b0e600b1ff00f1fb8071c10070000000000000000000000", "行学": "0000000001000001800039c0003980019b80019f0001cfe001ff7006f8f80dc3f00e1f000cff001cee00181e00081fc000ffc001c38001030001070000ee00007e00001c00000000", "行院": "000000000000000000001c00030e000f8fc00f1fe0037cf00be1c01bcf001fbe001b1e001b3f00127e00107e001436001466001ccc181d8c181d0ff80807f8000000000000000000", "行继": "00000000000000000000038000818001c18003c1e00703e01f0fe01f8dc01fadc00723f00e37c00fbf800fbf8003b7e00327e0072f00072120063ff8061f00000000000000000000", "行续": "00000000000000020000030001838001c3e003c7e0079f001e07f01e0ff81f3c70077bc0067f801e87801f9d801f1ff00307f0061f00067b40060670061c38001018000000000000", "行教": "00000000000000c00000e10000f10001fd8007fd8003f10001fb0001e2e007e7c01de7807bed802771800cfd000ce70019e30033e7c0377cf020407e01c03e00c000000000000000", "行育": "000000001000001c00000e00000ff800fe781fd8001e3f8000fd8001ef8001df00007300006300007f00004b00007f00007b0000d30000cb00018f00018700000300000200000000", "行佳": "00000000000000000000030001838001c18003c1c003c3e0078f800f3f001e2f801f0fc00b1f8003bb0003a780038f80038f80030f00031ff0033ff8013000000000000000000000", "行雨": "000000000000000000000c00003e0001fe0000f80001f000003bc0003ff008f87009ff300f3e300ff6700fff7007f37007b0600616600603e00001c00000c0000000000000000000", "行轩": "00000000000000800001c00003e3c003e7c01fcf800f09800689800dd1f00f83f81fbff81fdf800b81800701801f01801901800f0180070180010180000100000000000000000000", "行明": "0000000000000000200001f803cfb807e2380876b01c67f00f66f00feeb00defb019e7b01be4f00fccf00fcdb006cf30000e300019300019f00030f0002070000020000000000000", "行大": "000000000000000000001000003800001c00001800001800001fc0001fc0003f00007c0003f80003f00001e00000600000e78000c3e001c0f00f80700f0030000000000000000000", "行德": "0000000000000004000006000003000187c003dfc0079e000787e001df6003fae0072fc0063f800e39801e1fc0327e300373f8037bbc025bc0024c600247f00201f0000000000000", "宋继": "0000000000000601c00f21800e71900c79bc19fdb01bffb033ffe03f71d8367ffc0673c00c73c01873f03ff7b83c7798307d9801f9983f71807c719838719c207ffe000000000000", "宋续": "0000000002000407000f07300e07780c3ff81c070019071833fffc7f999e3f1df0260fc00c3dc00839c03f99983e1bfc10fffc0003800387e03e0e78381838307038000010000000", "宋教": "0000000300000381c0031dc003ff801ffb8003339c03ebfe3fff3c01c23801a6381ff638067f7009c37011c16001f9e03fc1c03fc1c019c1f001c37c07ce7c039838032010000000", "宋育": "000000007000003c00003c183ffffe00fb0001e1c00380f00ffff00fe0780600f007ffe00700e00701e007ffe00700e007ffe0077fe00700e00701e00707e00703e0000180000000", "宋学": "0000000020800638e0039df0039dc0039d80038b101907381ffffc38003c7803a033ffc00003c0001c10001c3c3ffffe001c00001c00001c00003c0000fc00007800003000000000", "宋院": "000000000c002107003fc7803be730337ffc33703c32e0603660e0341fe03200003b003839fffc399fc0339d803f9d803f99803339883039883031d83061fc31c1fc2600f0000000"}
class D4Q:
    """精确四边形网格（细线、围网、篮架、路面、字）：坐标与当前 rot() 一致，make() 时随局部坐标系整体转回。"""
    def __init__(self): self.v, self.c, self.m = [], [], []
    def quad(self, p, col, mat=0, sh=1.0):
        c = col if isinstance(col, tuple) else H3(col); self.v.append(p); self.c.append((c[0]*sh, c[1]*sh, c[2]*sh, 1.0)); self.m.append(mat or (c[3] if len(c) > 3 else 0))
    def box(self, x, y, z, L, W, H, ang=0, col="#cccccc", mat=0, bottom=False):          # x,y 中心，z 底面，ang 度
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); P = [(x+u*ca-v*sa, y+u*sa+v*ca) for u, v in ((-L/2, -W/2), (L/2, -W/2), (L/2, W/2), (-L/2, W/2))]
        for a in range(4):
            p, q = P[a], P[(a+1) % 4]; self.quad([(p[0], p[1], z), (q[0], q[1], z), (q[0], q[1], z+H), (p[0], p[1], z+H)], col, mat, .84 if a % 2 else .92)
        self.quad([(p[0], p[1], z+H) for p in P], col, mat)
        if bottom: self.quad([(p[0], p[1], z) for p in reversed(P)], col, mat, .6)
    def bx(self, x0, x1, y0, y1, z0, z1, col, mat=0, bottom=False): self.box((x0+x1)/2, (y0+y1)/2, z0, abs(x1-x0), abs(y1-y0), z1-z0, 0, col, mat, bottom)
    def beam(self, p0, p1, w, col, mat=0, h=None):                                        # 两点之间的方杆
        a, b = _mu.Vector(p0), _mu.Vector(p1); d = b-a
        if d.length < 1e-4: return
        d.normalize(); up = _mu.Vector((0, 0, 1)) if abs(d.z) < .95 else _mu.Vector((1, 0, 0)); r = d.cross(up).normalized()*(w/2); t = r.cross(d).normalized()*((h or w)/2)
        A = [a-r-t, a+r-t, a+r+t, a-r+t]; B_ = [q+(b-a) for q in A]
        for k in range(4): l = (k+1) % 4; self.quad([tuple(A[k]), tuple(A[l]), tuple(B_[l]), tuple(B_[k])], col, mat, (.7, .88, 1.0, .88)[k])
        self.quad([tuple(q) for q in reversed(A)], col, mat, .85); self.quad([tuple(q) for q in B_], col, mat, .85)
    def flat(self, x0, y0, x1, y1, z, col, mat=0): self.quad([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], col, mat)
    def line(self, x1, y1, x2, y2, w, col, z):                                           # 平地上的画线
        L = math.hypot(x2-x1, y2-y1) or 1e-6; nx, ny = -(y2-y1)/L*w/2, (x2-x1)/L*w/2; self.quad([(x1+nx, y1+ny, z), (x1-nx, y1-ny, z), (x2-nx, y2-ny, z), (x2+nx, y2+ny, z)], col)
    def arc(self, cx, cy, r, a0, a1, w, col, z, n=None):
        n = n or max(4, int(abs(a1-a0)/6)); P = [(math.cos(math.radians(a0+(a1-a0)*k/n)), math.sin(math.radians(a0+(a1-a0)*k/n))) for k in range(n+1)]; s0 = 1 if a1 > a0 else -1
        for (c0, s0_), (c1, s1_) in zip(P[:-1], P[1:]):
            q = [(cx+(r-w/2)*c0, cy+(r-w/2)*s0_, z), (cx+(r+w/2)*c0, cy+(r+w/2)*s0_, z), (cx+(r+w/2)*c1, cy+(r+w/2)*s1_, z), (cx+(r-w/2)*c1, cy+(r-w/2)*s1_, z)]; self.quad(q if s0 > 0 else q[::-1], col)
    def disc(self, cx, cy, r, col, z, n=20):
        for k in range(0, n, 2):
            a = [math.radians(360*(k+q)/n) for q in range(3)]; self.quad([(cx, cy, z)]+[(cx+r*math.cos(t), cy+r*math.sin(t), z) for t in a], col)
    def make(self, name, s=0.2):
        global V, F, C, M
        if not self.v: return None
        V, F, C, M = [], [], [], []; add_quads.n = 0; add_quads(np.array(self.v, np.float32), np.array(self.c, np.float32), np.array(self.m, np.int8)); ob = make("细格_"+name, MATSBY[s])
        if ROT is not None: px, py, c, s_, a_ = ROT; ob.rotation_euler = (0, 0, a_); ob.location = (px-(px*c-py*s_), py-(px*s_+py*c), 0)
        return ob
def d4_text(Q, txt, x, y, ztop, size, face, col, font="黑", vertical=False, gap=1.08, off=.03, wr=1.0, only_board=None):
    """墙面字：face=外法线方向（度）；x,y = 整行（或整列）中心在墙面上的位置，ztop=第一行顶。点阵 24×24，逐行合并成横条。"""
    n = math.radians(face); nx, ny = math.cos(n), math.sin(n); ux, uy = -ny, nx; N = len(txt)
    for q, ch in enumerate(txt):
        g = D4G.get(font+ch) or D4G.get("黑"+ch)
        if not g: continue
        u0 = -size*wr/2 if vertical else (q-(N-1)/2)*size*gap*wr-size*wr/2; zt = ztop-(q*size*gap if vertical else 0); px = size/24
        for r in range(24):
            b = format(int(g[r*6:r*6+6], 16), "024b"); a = 0
            while a < 24:
                if b[a] == "1":
                    e = a
                    while e < 24 and b[e] == "1": e += 1
                    ua, ub = u0+a*px*wr, u0+e*px*wr; za, zb = zt-(r+1)*px, zt-r*px; f = lambda u, z: (x+ux*u+nx*off, y+uy*u+ny*off, z); Q.quad([f(ua, za), f(ub, za), f(ub, zb), f(ua, zb)], col); a = e
                else: a += 1
def d4_board(Q, x, y, z, w, h, face, col, t=.06, frame=None):                            # 竖牌：中心 x,y，底 z，朝向 face
    Q.box(x, y, z, t, w, h, face, col, 0, True)
    if frame:
        for dz in (0, h-.06): Q.box(x, y, z+dz, t+.04, w+.06, .06, face, frame)
def d4_seg(line, step):                                                                 # 折线按步长取点 [(x,y,方向度,累计距离)]
    out = []; acc = 0.0; nxt = 0.0
    for (x1, y1), (x2, y2) in zip(line[:-1], line[1:]):
        L = math.hypot(x2-x1, y2-y1)
        while nxt <= acc+L+1e-6 and L > 0: t = (nxt-acc)/L; out.append((x1+(x2-x1)*t, y1+(y2-y1)*t, math.degrees(math.atan2(y2-y1, x2-x1)), nxt)); nxt += step
        acc += L
    return out
def d4_fence(Q, line, h, col="#2f6b4a", rail=None, step=2.8, g=.36, w=.03, zf=None, base=0.0, mid=False, post=.09, mesh=True):
    """菱形网围网：管框立柱 + 上下（中）横杆 + 双向斜丝（真的能透过去看）。"""
    rail = rail or col; c = H3(col); gt = zf or ground_top; cm = (c[0]*1.25, c[1]*1.25, c[2]*1.25, 0)
    for (x1, y1), (x2, y2) in zip(line[:-1], line[1:]):
        L = math.hypot(x2-x1, y2-y1); n = max(1, int(round(L/step))); ux, uy = (x2-x1)/L, (y2-y1)/L; l = L/n
        for k in range(n+1):
            x, y = x1+ux*l*k, y1+uy*l*k; Q.box(x, y, gt(x, y)+base-.1, post, post, h+.1, math.degrees(math.atan2(uy, ux)), col)
            if k == n: break
            xa, ya = x, y; xb, yb = x+ux*l, y+uy*l; za, zb = gt(xa, ya)+base, gt(xb, yb)+base; zz = lambda u: za+(zb-za)*u/l
            for hh in ((.08, h/2, h) if mid else (.08, h)): Q.beam((xa, ya, za+hh), (xb, yb, zb+hh), .07, rail)
            if not mesh: continue
            for sg in (1, -1):
                u = -h if sg > 0 else 0.0
                while u < (l if sg > 0 else l+h):
                    a0, b0 = (max(u, 0), min(u+h, l)) if sg > 0 else (max(u-h, 0), min(u, l))
                    if b0-a0 > .05:
                        f = (lambda q: q-u) if sg > 0 else (lambda q: u-q); p, q_ = (xa+ux*a0, ya+uy*a0, zz(a0)+f(a0)), (xa+ux*b0, ya+uy*b0, zz(b0)+f(b0))
                        Q.quad([(p[0], p[1], p[2]-w*.7), (q_[0], q_[1], q_[2]-w*.7), (q_[0], q_[1], q_[2]+w*.7), (p[0], p[1], p[2]+w*.7)], cm)
                    u += g
def d4_hoop(Q, x, y, ang, reach=2.6, z=None, double=False, reach2=None, col="#7fd8ac"):
    """薄荷绿单臂箱式篮架：箱底座、方立柱、两根斜拉杆、折臂、透明篮板（只做白框、内框）、橙圈白网 [V04 t43.5；搜狐116；t390；V07 t170]。ang=伸臂方向。"""
    z = ground_top(x, y) if z is None else z; W = "#f3f6f5"
    Q.box(x, y, z, 2.3 if double else 2.0, 1.05, .34, ang, col); Q.box(x, y, z+.34, .7, .7, .3, ang, col)
    for a, rc, o in (((ang, reach, .55), (ang+180, reach2 or reach, .55)) if double else ((ang, reach, .35),)):
        P = lambda u, v, h_: (x+u*math.cos(math.radians(a))-v*math.sin(math.radians(a)), y+u*math.sin(math.radians(a))+v*math.cos(math.radians(a)), z+h_)
        Q.beam(P(o, 0, .3), P(o, 0, 2.55), .26, col); Q.beam(P(o, 0, 2.5), P(o+.75, 0, 3.02), .24, col); Q.beam(P(o+.7, 0, 3.0), P(rc, 0, 3.08), .2, col)
        for v in (-.32, .32): Q.beam(P(-o if double else -.85, v, .34), P(o-.05, v*.4, 2.35), .08, col)
        Q.beam(P(o+.5, 0, 2.9), P(o+.35, 0, 3.7), .07, col); Q.beam(P(o+.35, 0, 3.7), P(rc, 0, 3.95), .06, col)
        for v in (-.5, .5): Q.beam(P(o+.8, 0, 3.05), P(rc, v, 3.85), .05, col)
        for h_ in (2.93, 3.98): Q.beam(P(rc, -.92, h_), P(rc, .92, h_), .09, W)
        for v in (-.9, .9): Q.beam(P(rc, v, 2.93), P(rc, v, 3.98), .09, W)
        for h_ in (3.1, 3.55): Q.beam(P(rc+.03, -.32, h_), P(rc+.03, .32, h_), .06, W)
        for v in (-.3, .3): Q.beam(P(rc+.03, v, 3.1), P(rc+.03, v, 3.55), .06, W)
        R = [(rc+.42+.24*math.cos(t*math.pi/4), .24*math.sin(t*math.pi/4)) for t in range(9)]
        for (u0, v0), (u1, v1) in zip(R[:-1], R[1:]):
            Q.beam(P(u0, v0, 3.05), P(u1, v1, 3.05), .05, "#e8642a"); Q.beam(P(u0, v0, 3.03), P(rc+.42+(u0-rc-.42)*.55, v0*.55, 2.62), .025, "#ffffff")
        Q.beam(P(rc, 0, 3.05), P(rc+.2, 0, 3.05), .08, "#e8642a")
def d4_flood(Q, x, y, ang, h=8.0, n=3, z=None, pole="#8f979c", foot="#a5533f"):          # 灰色圆杆、顶横臂 2–4 个方形投光灯、砖红底座
    z = ground_top(x, y) if z is None else z; Q.box(x, y, z, .55, .55, .22, 0, foot); Q.box(x, y, z+.2, .17, .17, h, 0, pole); a = math.radians(ang); W = (n-1)*.62
    Q.beam((x-math.sin(a)*-W/2, y+math.cos(a)*-W/2, z+h+.1), (x-math.sin(a)*W/2, y+math.cos(a)*W/2, z+h+.1), .1, pole)
    for q in range(n):
        v = (q-(n-1)/2)*.62; px, py = x-math.sin(a)*v, y+math.cos(a)*v
        Q.beam((px-.22*math.cos(a), py-.22*math.sin(a), z+h+.42), (px+.24*math.cos(a), py+.24*math.sin(a), z+h+.2), .5, "#4b5258", 0, .14); Q.beam((px-.2*math.cos(a), py-.2*math.sin(a), z+h+.32), (px+.24*math.cos(a), py+.24*math.sin(a), z+h+.11), .42, "#eef3f4", 0, .06)
def d4_lamp(Q, x, y, ang, h=7.5, banner=None):                                         # 路灯：白杆、下段刷蓝、单臂蓝白灯头；可挂红色竖幅 [V02 t42–49；t222]
    z = ground_top(x, y); a = math.radians(ang); Q.box(x, y, z, .2, .2, h, 0, "#eef1f3"); Q.box(x, y, z, .23, .23, 1.3, 0, "#2a62bd")
    Q.beam((x, y, z+h-.1), (x+1.9*math.cos(a), y+1.9*math.sin(a), z+h+.35), .1, "#e4e8ea"); Q.beam((x+1.6*math.cos(a), y+1.6*math.sin(a), z+h+.32), (x+2.5*math.cos(a), y+2.5*math.sin(a), z+h+.46), .32, "#cfe0f2", 0, .1)
    Q.beam((x+1.6*math.cos(a), y+1.6*math.sin(a), z+h+.4), (x+2.4*math.cos(a), y+2.4*math.sin(a), z+h+.53), .2, "#4d86cf", 0, .07)
    if banner is not None:                                                             # 红底竖幅，照片能读出"明大德"[V02 t46–49]
        b = math.radians(banner); cx, cy = x+.55*math.cos(b), y+.55*math.sin(b); Q.box(cx, cy, z+2.9, .85, .05, 2.3, banner, "#c9231f", 0, True)
        for f in (banner+90, banner-90): d4_text(Q, "明大德", cx, cy, z+4.95, .46, f, "#f4d9a0", "行", True, 1.2, .04)
def d4_person(D, x, y, ang=0, z=None, sport=0, top=None, leg=None, sit=False, arms=0, umb=None):
    """方块学生：可坐、可举手投篮、可打伞；球衣短裤。"""
    z = ground_top(x, y) if z is None else z; q = int(_hsh(x*31, y*37)*991); top = top or ("#f4f4f0", "#c33a34", "#2f3338", "#f0c23c", "#2f6fc0", "#e9e9e9", "#5aa07a", "#d98aa0")[q % 8]
    leg = leg or (("#23262b", "#c33a34", "#f2f2f0", "#2f4f9a") if sport else ("#2c3a55", "#3a3b3f", "#8a8f97", "#c8b792"))[q//8 % 4]; skin = "#e2b28a"
    if sit:
        for v in (-.14, .14): kbox(D, *_off(x, y, ang, .2, v), z+.2, .6, .2, .2, ang, leg); kbox(D, *_off(x, y, ang, .5, v), z-.1, .2, .2, .4, ang, leg)
        kbox(D, x, y, z+.2, .3, .5, .6, ang, top); kbox(D, x, y, z+.8, .3, .3, .3, ang, skin); kbox(D, *_off(x, y, ang, -.05), z+1.0, .35, .35, .2, ang, "#211c1a"); return
    st = (.25, -.25) if sport else (.12, -.12)
    for v, u in ((-.13, st[0]), (.13, st[1])):
        if sport: kbox(D, *_off(x, y, ang, u, v), z, .2, .2, .4, ang, skin); kbox(D, *_off(x, y, ang, u*.6, v), z+.4, .25, .2, .4, ang, leg)
        else: kbox(D, *_off(x, y, ang, u, v), z, .2, .2, .8, ang, leg)
    kbox(D, x, y, z+.8, .25, .5, .6, ang, top); kbox(D, x, y, z+1.4, .3, .3, .3, ang, skin); kbox(D, *_off(x, y, ang, -.05), z+1.6, .35, .35, .2, ang, ("#2a2320", "#3b2a20", "#191919")[q % 3])
    if arms == 2:
        for v in (-.32, .32): kbox(D, *_off(x, y, ang, .2, v), z+1.3, .2, .2, .7, ang, skin)
    elif arms == 1: kbox(D, *_off(x, y, ang, .35, .3), z+1.1, .6, .2, .2, ang, skin); kbox(D, *_off(x, y, ang, .1, -.35), z+.8, .2, .2, .5, ang, skin)
    else:
        for v in (-.35, .35): kbox(D, *_off(x, y, ang, 0, v), z+.8, .2, .2, .5, ang, skin if sport or q % 3 else top)
    if not sport and q % 5 < 3: kbox(D, *_off(x, y, ang, -.25), z+.9, .2, .4, .45, ang, ("#30343c", "#a6473f", "#3f6a8c")[q//3 % 3])
    if umb: kbox(D, x, y, z+1.6, .2, .2, .5, 0, "#c0c4c8"); kbox(D, x, y, z+2.1, 1.2, 1.2, .2, 0, umb); kbox(D, x, y, z+2.25, .7, .7, .2, 0, umb)
def d4_pip(P, x, y):
    r = False
    for a in range(len(P)):
        (x1, y1), (x2, y2) = P[a], P[(a+1) % len(P)]
        if (y1 > y) != (y2 > y) and x < x1+(y-y1)*(x2-x1)/(y2-y1): r = not r
    return r
def d4_dl(line, x, y):
    b = 1e9
    for (x1, y1), (x2, y2) in zip(line[:-1], line[1:]):
        dx, dy = x2-x1, y2-y1; t = min(1, max(0, ((x-x1)*dx+(y-y1)*dy)/((dx*dx+dy*dy) or 1e-9))); b = min(b, math.hypot(x-x1-t*dx, y-y1-t*dy))
    return b
def d4_cells2(P):                                                                      # 多边形内的 0.5 米格下标（ground05 用）
    px, py = [q[0] for q in P], [q[1] for q in P]; out = []
    for i in range(max(0, int((min(px)-X0)*2)), min(NX*2, int((max(px)-X0)*2)+1)):
        x = X0+(i+.5)*.5; cr = sorted(y1+(x-x1)*(y2-y1)/(x2-x1) for (x1, y1), (x2, y2) in zip(P, P[1:]+P[:1]) if (x1 > x) != (x2 > x))
        for a in range(0, len(cr)-1, 2):
            for j in range(max(0, int(math.ceil((cr[a]-Y0)*2-.5))), min(NY*2, int(math.floor((cr[a+1]-Y0)*2-.5))+1)): out.append((i, j))
    return out
def d4_paint(P, cols, z2=None, lift=None, seed=0):                                      # 地面着色：cols 为单色或一组随机散点色
    cols = [np.array(hexc(c), np.float32) for c in ([cols] if isinstance(cols, str) else cols)]
    for i, j in d4_cells2(P):
        if WATER[i//2, j//2]: continue
        COL05[i, j] = cols[int(d4_h(i, j, seed)*len(cols)) % len(cols)]
        if z2 is not None: Z2[i, j] = z2
        if lift is not None: LIFT[i, j] = lift
def d4_h(*a):
    h = 1469598103
    for v in a: h = ((h ^ (int(v)*2654435761 & 0xffffffff))*16777619) & 0xffffffff
    return (h >> 8 & 0xffff)/65536.0
def d4_ns(x, y, f, sd_=0):                                                              # 平滑噪声 0–1，用来做磨损、草地深浅
    x, y = x*f, y*f; i, j = math.floor(x), math.floor(y); u, v = x-i, y-j; u, v = u*u*(3-2*u), v*v*(3-2*v)
    return (d4_h(i, j, sd_)*(1-u)+d4_h(i+1, j, sd_)*u)*(1-v)+(d4_h(i, j+1, sd_)*(1-u)+d4_h(i+1, j+1, sd_)*u)*v
D4LAWN = ("#4f9238", "#5ca03e", "#5ca03e", "#66a942", "#57993a")
D4SHADE = ("#3f7f30", "#478a34", "#4f9238", "#5a8a3c")
D4DIRT = ("#a98a63", "#b59770", "#a08058", "#b39a78")
def d4_poplar(T_, x, y, H=16.0, seed=1):                                                # 杨树：高直干、分层竖长冠，叶色亮绿偏灰 [V07 t170；图72；搜狐116]
    r = random.Random(int(x*17+y*31+seed)); s = .5; i0, j0 = int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s)); k0 = int(math.floor((ground_top(x, y)-.4)/s))
    for k in range(int(H*.86/s)):
        for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)) if k < H*.5/s else ((0, 0),): T_[(i0+a, j0+b, k0+k)] = (.8, .78, .72, 0) if k*s < 1.2 else (.20, .17, .12, 0)
    for q in range(7):
        an = r.uniform(0, 6.28); d = r.uniform(.6, 2.3)*(1.1-q*.1); cz = H*(.42+.085*q)+r.uniform(-.4, .4); R = (2.5-q*.17)*r.uniform(.85, 1.1); cx, cy = i0+math.cos(an)*d/s, j0+math.sin(an)*d/s; n = int(R/s)+1
        for t in range(int(d/s)+1): T_.setdefault((int(i0+math.cos(an)*t), int(j0+math.sin(an)*t), k0+int((cz-R*.6-(d-t*s)*.8)/s)), (.24, .20, .14, 0))
        for a in range(-n, n+1):
            for b in range(-n, n+1):
                for c in range(-n, n+1):
                    e = (a*a+b*b)*s*s/(R*R)+(c*c)*s*s/(R*R*1.1)
                    if .4 < e <= 1+r.uniform(-.2, .08) and r.random() < .74:
                        f = r.choice((.74, .9, 1, 1.1, 1.22))*(.78+.3*(c*s/R+1)/2); T_.setdefault((int(cx)+a, int(cy)+b, k0+int(cz/s)+c), (.135*f, .335*f, .085*f, 0))
D4GX = []                                                                              # 各片区登记"不许长树"的多边形
def d4_notree(polys=(), lines=()):
    """early：把落在这些多边形内、或离这些折线太近的通用树去掉（树干不许长在路上、场上、楼里）。"""
    bx = [(min(p[0] for p in P)-1, min(p[1] for p in P)-1, max(p[0] for p in P)+1, max(p[1] for p in P)+1, P) for P in polys]
    trees[:] = [t for t in trees if not (any(b[0] < t[0] < b[2] and b[1] < t[1] < b[3] and d4_pip(b[4], t[0], t[1]) for b in bx) or any(d4_dl(l_, t[0], t[1]) < w_ for l_, w_ in lines))]
def d4_wall(D, side, a0, a1, c, z0, z1, fn, s=.2, th=2):
    """竖墙一面（局部坐标横平竖直）。side=外法线 N/S/E/W；沿墙坐标 t 从 a0 到 a1（世界 x 或 y）；c=外墙面坐标。fn(t,z)→(颜色, 进深格数) 或 None。进深正=外凸，负=内凹。"""
    ax = side in "NS"; o = X0 if ax else Y0; oc = Y0 if ax else X0; sg = 1 if side in "NE" else -1
    c0 = int(round((c-oc)/s)); c0 = c0-1 if sg > 0 else c0
    for i in range(int(round((a0-o)/s)), int(round((a1-o)/s))):
        t = o+(i+.5)*s
        for k in range(int(round(z0/s)), int(round(z1/s))):
            r = fn(t, (k+.5)*s)
            if r is None: continue
            col, d = r
            for q in range(d+1, 2 if d < 0 else 0): D.pop((i, c0+sg*q, k) if ax else (c0+sg*q, i, k), None)     # 凹进去的窗洞门洞要把前面已有的格子挖掉
            for q in range(min(d, 0)-th+1, d+1): n = c0+sg*q; D[(i, n, k) if ax else (n, i, k)] = col
def d4_slab(D, x0, x1, y0, y1, z0, z1, col, s=.2, fn=None):
    for i in range(int(round((x0-X0)/s)), int(round((x1-X0)/s))):
        for j in range(int(round((y0-Y0)/s)), int(round((y1-Y0)/s))):
            c = fn(X0+(i+.5)*s, Y0+(j+.5)*s) if fn else col
            if c is None: continue
            for k in range(int(round(z0/s)), max(int(round(z0/s))+1, int(round(z1/s)))): D[(i, j, k)] = c
def d4_ac(Q, x, y, z, face):                                                            # 空调外机：白箱、黑风口、支架
    a = math.radians(face); px, py = x+.2*math.cos(a), y+.2*math.sin(a); Q.box(px, py, z, .36, .85, .6, face, "#eceeed", 0, True); Q.box(px+.16*math.cos(a)-.1*-math.sin(a), py+.16*math.sin(a)-.1*math.cos(a), z+.08, .07, .44, .44, face, "#5a6064")
def d4_stairs(D, side, a0, a1, c, ztop, zbot, tread, col, col2, s=.2):
    """台阶：从 c（顶边）向 side 方向下行，每级一格 0.2？太陡时按 rise 分级。"""
    n = max(1, int(round((ztop-zbot)/.2))); sg = 1 if side in "NE" else -1
    for q in range(n):
        z = ztop-.2*(q+1); u0, u1 = c+sg*tread*q, c+sg*tread*(q+1); u0, u1 = min(u0, u1), max(u0, u1); b = (a0, a1, u0, u1) if side in "NS" else (u0, u1, a0, a1)
        d4_slab(D, b[0], b[1], b[2], b[3], zbot-.6, z+.2, col); e = (a0, a1, c+sg*tread*(q+1)-(.2 if sg > 0 else 0), c+sg*tread*(q+1)+(0 if sg > 0 else .2)) if side in "NS" else (c+sg*tread*(q+1)-(.2 if sg > 0 else 0), c+sg*tread*(q+1)+(0 if sg > 0 else .2), a0, a1)
        d4_slab(D, e[0], e[1], e[2], e[3], z, z+.2, col2)
def d4_w(o, P):                                                                        # 局部(原点+角度)→世界；o=(px,py,角度)，P 点或点列
    c, s = math.cos(math.radians(o[2])), math.sin(math.radians(o[2])); f = lambda q: (o[0]+q[0]*c-q[1]*s, o[1]+q[0]*s+q[1]*c); return f(P) if isinstance(P[0], (int, float)) else [f(q) for q in P]
def d4_rect(x0, x1, y0, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def d4_area(Q, P, col, dz=.04, st=1.0, z=None, jit=.05):
    """任意多边形铺面：按 st 米一行精确裁边（斜边是直线，不出锯齿）；col 颜色或函数 (x,y)→颜色；贴地形。"""
    ys = [p[1] for p in P]; E_ = list(zip(P, P[1:]+P[:1])); n = max(1, int(math.ceil((max(ys)-min(ys))/st))); lv = sorted(set([round(min(ys)+(max(ys)-min(ys))*k/n, 4) for k in range(n+1)]+[round(q, 4) for q in ys]))
    gz = (lambda x, y: z) if z is not None else (lambda x, y: ground_top(x, y)+dz); cf = col if callable(col) else (lambda x, y, c=H3(col) if isinstance(col, str) else col: c)
    for ya, yb in zip(lv[:-1], lv[1:]):
        if yb-ya < 1e-3: continue
        ym = (ya+yb)/2; cr = sorted(((x1+(ym-y1)*(x2-x1)/(y2-y1)), (x1, y1, x2, y2)) for (x1, y1), (x2, y2) in E_ if (y1 > ym) != (y2 > ym)); f = lambda e, y: e[0]+(y-e[1])*(e[2]-e[0])/(e[3]-e[1])
        for a in range(0, len(cr)-1, 2):
            e0, e1 = cr[a][1], cr[a+1][1]; m = max(1, int(round((cr[a+1][0]-cr[a][0])/st))); L = lambda t, y: f(e0, y)*(1-t)+f(e1, y)*t
            for k in range(m):
                p = [(L(k/m, ya), ya), (L((k+1)/m, ya), ya), (L((k+1)/m, yb), yb), (L(k/m, yb), yb)]; cx, cy = sum(q[0] for q in p)/4, sum(q[1] for q in p)/4
                Q.quad([(q[0], q[1], gz(*q)) for q in p], cf(cx, cy), 0, 1-jit/2+jit*d4_h(int(cx*7), int(cy*7), 1))
def d4_shrub(D, x, y, r=.7, col="#3f8a2e", z=None, s=.2, top=None):                    # 修剪球形灌木
    z = ground_top(x, y) if z is None else z; c = H3(col); n = int(r/s)+1; i0, j0, k0 = int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s)), int(round((z+r*.75)/s))
    for a in range(-n, n+1):
        for b in range(-n, n+1):
            for k in range(-n, n+1):
                e = math.sqrt(a*a+b*b+k*k)*s
                if r-.32 < e <= r and (k0+k)*s > z-.3: q = (.72, .88, 1, 1.12, 1.28)[int(d4_h(i0+a, j0+b, k0+k)*5) % 5]*(.75+.25*k/n+.1); D[(i0+a, j0+b, k0+k)] = (c[0]*q, c[1]*q, c[2]*q, 0)
def d4_cypress(T_, x, y, H=8.0, R=1.3, col="#2f6b34", s=.5):                            # 柏树：塔形
    i0, j0, k0 = int(math.floor((x-X0)/s)), int(math.floor((y-Y0)/s)), int(math.floor(ground_top(x, y)/s)); c = H3(col)
    for k in range(int(H/s)):
        t = k*s/H; r = R*(min(1, t*6+.35) if t < .15 else (1-(t-.15)/.85)**.7); n = int(r/s)+1
        for a in range(-n, n+1):
            for b in range(-n, n+1):
                e = math.hypot(a, b)*s
                if e <= max(r, .3)+.1 and (e > r-.7 or t > .85) and d4_h(i0+a, j0+b, k) < .93: q = .7+.6*d4_h(i0+a, j0+b, k+9); T_[(i0+a, j0+b, k0+k)] = (c[0]*q, c[1]*q, c[2]*q, 0)
D4GL = ((.045, .10, .16, 1), (.06, .13, .20, 1), (.035, .075, .12, 1), (.09, .17, .23, 1))
def d4_fac(wins, floors, wall, frame, fr=1, head=None, curtain=.25, seed=0, dep=-1, rail=None):
    """带窗墙面的颜色函数。wins=[(t0,t1,扇数)]，floors=[(窗台z,窗顶z)…]；wall(t,z)→(颜色,进深)；窗凹 1 格，窗框、分扇、窗台都做。"""
    fr_ = H3(frame); cu = (H3("#cfc7b4"), H3("#a9b7bd"), H3("#d9d6cd"))
    def fn(t, z):
        for a, (z0, z1) in enumerate(floors):
            if z0-.2 <= z < z1:
                for b, (t0, t1, n) in enumerate(wins):
                    if t0 <= t < t1:
                        if z < z0: return (H3(head or "#dcd9d0"), 0)
                        w = (t1-t0)/n; u = (t-t0) % w; e = min(t-t0, t1-t)
                        if e < .2 or z-z0 < .2 or z1-z < .2 or (u < .2 and t-t0 > .3): return (fr_, dep)
                        p = int((t-t0)/w); q = d4_h(a, b, p, seed)
                        if rail and z-z0 < .9 and int((z-z0)/.2) % 2 == 1: return (H3(rail), dep)
                        return (cu[int(q*40) % 3] if q < curtain and z-z0 > (z1-z0)*(.15+q) else D4GL[int(q*97) % 4], dep)
        return wall(t, z)
    return fn
def d4_ivy(t, z, H, cover=.6, seed=0):                                                  # 爬山虎：夏季翠绿，成片、越往上越稀，边缘参差 [成教楼满墙藤]
    q = d4_ns(t, z*.6, .28, seed)*.62+d4_ns(t, z, 1.1, seed+3)*.38
    if q > cover+.22*(.5-z/H): return None
    k = .62+.75*d4_h(int(t*5), int(z*5), seed)*(.6+.4*d4_ns(t, z, .9, seed+7)); return (.105*k, .285*k, .06*k, 0)
def d4_rot(px, py, ang):
    """局部坐标系：原点就是 (px,py)、x 轴转 ang 度（共用的 rot() 是绕点转、局部坐标仍带偏移，这里换算出等效的旋转中心）。"""
    a = math.radians(ang); c, s = 1-math.cos(a), math.sin(a); k = c*c+s*s; rot((c*px-s*py)/k, (s*px+c*py)/k, ang)
def d4_palm(D, x, y, H=4.5, z=None, seed=0, R=1.5):                                            # 棕榈：毛糙细干、枯叶裙、扇形叶团 [公法楼端墙 G t6]
    z = ground_top(x, y) if z is None else z; kbox(D, x, y, z-.2, .3, .3, H+.2, 0, "#7a6a54"); kbox(D, x, y, z+H-1.1, .7, .7, .9, 0, "#9a8560")
    for q in range(22 if R > 1.2 else 15):
        a = q*137.5+seed*40; e = 65-q*5.2; r = R*(1+.2*d4_h(q, seed, 4))
        for t in range(1, 9):
            u = r*t/8; h = u*math.sin(math.radians(e))-(.32*(u/r)**2*r); kbox(D, *_off(x, y, a, u*math.cos(math.radians(max(e, -20)))), z+H+h, .22, .2 if t < 4 else .4 if t < 7 else .2, .2, a, ("#3f7d2c", "#4c8f34", "#356b27", "#5a9a3c")[(q+t//3) % 4])
def d4_car(Q, x, y, ang=0, col=None):                                                   # 轿车/SUV：任意朝向的精确方盒（共用 car 是网格拼的，斜放会出锯齿）
    z = ground_top(x, y)+.05; col = col or CARC[int(_hsh(x*7, y*7)*len(CARC)) % len(CARC)]; o = lambda u, v=0: _off(x, y, ang, u, v); suv = d4_h(int(x*3), int(y*3), 8) > .45
    Q.box(*o(0), z+.28, 4.5, 1.8, .62, ang, col); Q.box(*o(-.25), z+.9, 2.7 if suv else 2.4, 1.62, .5, ang, "#1f2a35", 1); Q.box(*o(-.25), z+1.4, 2.5 if suv else 2.0, 1.56, .12, ang, col); Q.box(*o(1.5), z+.88, 1.3, 1.6, .06, ang, col)
    for u in (-.25, .95, -1.45): [Q.box(*o(u, v), z+.9, .1, .06, .5, ang, col) for v in (-.8, .8)]
    for u in (-1.4, 1.4):
        for v in (-.82, .82): Q.box(*o(u, v), z-.05, .66, .24, .64, ang, "#1c1d1f"); Q.box(*o(u, v*1.13), z+.14, .3, .05, .28, ang, "#b9bdc0")
    for v in (-.62, .62): Q.box(*o(2.25, v), z+.6, .06, .4, .16, ang, "#fff3c8"); Q.box(*o(-2.25, v), z+.62, .06, .36, .16, ang, "#c22a22")
    Q.box(*o(-2.26), z+.45, .05, .5, .14, ang, "#2f66c4")
def d4_grade(line, w, fe=3):
    """ground 阶段：沿路中线把横断面压平（纵坡取 S1 滑动平均），两侧 fe 米过渡，路面不会被草坡顶穿。"""
    P = d4_seg(line, 1.0); ij = [(min(max(int(p[0]-X0), 0), NX-1), min(max(int(p[1]-Y0), 0), NY-1)) for p in P]; h = np.array([float(S1[a, b]) for a, b in ij]); n = len(h); h = np.array([h[max(0, k-7):k+8].mean() for k in range(n)]); best = {}
    R = w/2+fe
    for k, p in enumerate(P):
        for i in range(max(0, int(p[0]-R-X0)), min(NX, int(p[0]+R-X0)+2)):
            for j in range(max(0, int(p[1]-R-Y0)), min(NY, int(p[1]+R-Y0)+2)):
                d = math.hypot(X0+i+.5-p[0], Y0+j+.5-p[1])
                if d <= R and d < best.get((i, j), (9e9,))[0]: best[(i, j)] = (d, h[k])
    for (i, j), (d, z) in best.items(): t = 1 if d <= w/2+1 else .5+.5*math.cos(math.pi*(d-w/2-1)/max(fe-1, .5)); S1[i, j] = S1[i, j]*(1-t)+z*t

# ======================================================== 塑胶篮球场 ========================================================
D4BZ = 21.35                                                                             # 场面标高：东侧草坡下来、西侧高出欣园路约 0.7 m（V07 t168–169、V02 t42）；自然地面 20.6–22.1 的中值
D4OUT = [(-25, -80.9), (10.7, -80.9), (10.7, -102.9), (29.3, -102.9), (29.3, -136.8), (10.7, -136.8), (10.7, -145.1), (-25, -145.1)]
D4CT = [(-23, -8, -112.4, -84.3), (-5.7, 8.9, -112.4, -84.3), (-22.7, -7.9, -144.3, -116.2), (-5.7, 9.1, -144.3, -116.2), (12.1, 26.8, -134.3, -106)]    # 五片：西北 东北 西南 东南 东（pitches L05-*）
D4GA, D4GB = (20.4, -145.7), (23.5, -144.0)                                              # 开网门两侧门柱（见文件头推断）
D4FW = [(-32.5, -158.5), (-32.5, -66)]; D4FN = [(23.5, -66), (-32.5, -66)]
D4FE = [(23.5, -66), (21.6, -78.5), (37.5, -107.5), (40, -118), (36.5, -136.6), (23.5, -144.0)]
D4FS = [(-32.5, -158.5), (-9.5, -158.5), (8.5, -152.2), (20.4, -145.7)]                  # 南侧墙线 H03（y −159）之后与路平行
D4LOOP = [(-32.5, -158.5), (-9.5, -158.5), (8.5, -152.2), (20.4, -145.7), (23.5, -144.0), (36.5, -136.6), (40, -118), (37.5, -107.5), (21.6, -78.5), (23.5, -66), (-32.5, -66)]
if PHASE == "early":
    D4SD = sd                                                                            # 留一份引用：有的模块在顶层用 sd 当循环变量，会把全局 sd 盖掉
    d4_notree([[(-27, -147.5), (12.5, -147.5), (31.5, -139), (39, -118), (31, -101), (30, -84), (24, -79), (12.5, -79), (-27, -79)], [(10, -150), (28, -146), (30, -136), (10, -136)], [(-10, -61), (24, -61), (24, -67.5), (-10, -67.5)]])
if PHASE == "ground":
    flatten([(-32.5, -146.5), (12, -146.5), (31, -138.5), (31, -101), (24, -80), (12, -78), (-32.5, -78)], D4BZ, 7)
if PHASE == "ground05":
    d4_paint(D4LOOP, D4LAWN)
    d4_paint([(-31, -157), (-9.5, -157), (8, -151), (20, -145), (31, -139.5), (31, -137.2), (11, -137.2), (11, -145.6), (-31, -145.6)], D4DIRT+D4SHADE[:2], seed=3)   # 南侧裸土带（影像 y −146..−157、图73）
    d4_paint([(29.8, -137), (33, -137.5), (31.5, -122), (30, -121)], D4DIRT, seed=4)                                                                             # 东南角踩出的土路（V07 t170）
    d4_paint([(-31.5, -80), (-25.4, -80), (-25.4, -146), (-31.5, -146)], D4SHADE+D4DIRT[:1], seed=5)                                                              # 西侧树下：草地夹裸土
    d4_paint([(-32, -61.5), (23, -61.5), (23.5, -65.6), (-32, -65.6)], D4DIRT, seed=6)                                                                           # 北网外土路（图74）
    d4_paint(D4OUT, "#d9634a")
if PHASE == "fine":
    def d4_ball():
        Q = D4Q(); Z = D4BZ; RED, RED2, GRN, WHT = hexc("#de6549"), hexc("#d2583f"), hexc("#12806c"), "#f4f7f4"; mix = lambda a, b, t: tuple(a[k]*(1-t)+b[k]*t for k in range(3))
        WORN, KEY = hexc("#c9d6d2"), hexc("#d3d7d4")
        def col(x, y):
            for n, (x0, x1, y0, y1) in enumerate(D4CT):
                if x0 <= x <= x1 and y0 <= y <= y1:
                    yc, xc = (y0+y1)/2, (x0+x1)/2; e = min(y-y0, y1-y); v = abs(x-xc); c = mix(GRN, hexc("#0c6b60"), d4_ns(x, y, .22, n)*.75); c = mix(c, hexc("#3b9a86"), max(0, d4_ns(x, y, .5, 40+n)-.62)*1.1)
                    q = math.hypot((e-3.4)/5.4, v/4.3)+(d4_ns(x, y, .9, 7+n)-.5)*.75+(d4_ns(x, y, 2.4, 17+n)-.5)*.45; w = min(1, max(0, (1.02-q)/.55))        # 篮下磨白：边缘不规则（V07 t170；影像）
                    if e < 5.8 and v < 2.45: return mix(mix(RED, KEY, .72), KEY, min(1, w*1.1))                                                                    # 三秒区原为砖红，已磨成灰白，边上还露一点红（V07 t170；搜狐116）
                    return mix(c, WORN, w*.86)
            k = d4_ns(x, y, .35, 3); return mix(mix(RED, RED2, k), hexc("#e58d74"), max(0, d4_ns(x, y, 1.3, 9)-.7)*1.2)
        st = .4
        for (x0, x1, y0, y1) in ((-25, 10.7, -145.1, -80.9), (10.7, 29.3, -136.8, -102.9)):
            nx, ny = int(round((x1-x0)/st)), int(round((y1-y0)/st)); dx, dy = (x1-x0)/nx, (y1-y0)/ny
            for i in range(nx):
                for j in range(ny): Q.flat(x0+i*dx, y0+j*dy, x0+(i+1)*dx, y0+(j+1)*dy, Z+.05, col(x0+(i+.5)*dx, y0+(j+.5)*dy)+(0,))
        S = D4Q(); L = Z+.068; w = .1
        for (x0, x1, y0, y1) in D4CT:                                                    # 白线：边线、中线、罚球区、三分线、中圈（尺寸按标准，外框按量测）
            xc, yc = (x0+x1)/2, (y0+y1)/2
            for a in ((x0, y0, x1, y0), (x0, y1, x1, y1), (x0, y0, x0, y1), (x1, y0, x1, y1), (x0, yc, x1, yc)): S.line(*a, w, WHT, L)
            Q.disc(xc, yc, 1.85, "#d85a49", Z+.058); S.arc(xc, yc, 1.85, 0, 360, w, WHT, L, 28)
            for sg, ye in ((1, y0), (-1, y1)):
                S.line(xc-2.45, ye, xc-2.45, ye+sg*5.8, w, WHT, L); S.line(xc+2.45, ye, xc+2.45, ye+sg*5.8, w, WHT, L); S.line(xc-2.45, ye+sg*5.8, xc+2.45, ye+sg*5.8, w, WHT, L)
                a0 = 0 if sg > 0 else 180; S.arc(xc, ye+sg*5.8, 1.8, a0, a0+180, w, WHT, L, 14); r = 6.6; h_ = math.degrees(math.acos(6.45/r))
                S.arc(xc, ye+sg*1.575, r, a0+h_, a0+180-h_, w, WHT, L, 26); y_ = 1.575+r*math.sin(math.radians(h_))
                for q in (-6.45, 6.45): S.line(xc+q, ye, xc+q, ye+sg*y_, w, WHT, L)
        CB = "#cfcabe"                                                                   # 混凝土台边：宽 0.35、高出场面约 0.25，人可以坐（图72、美篇023、V07 t170）
        for k in range(len(D4OUT)):
            (xa, ya), (xb, yb) = D4OUT[k], D4OUT[(k+1) % len(D4OUT)]; Q.box((xa+xb)/2, (ya+yb)/2, Z-.4, abs(xb-xa)+.35 if xa != xb else .35, abs(yb-ya)+.35 if ya != yb else .35, .68, 0, CB)
        for x0, x1, y0, y1 in ((10.95, 13.4, -98.8, -96.4), (29.55, 31.8, -119.4, -117)):    # 台边外两处红砖小平台（V07 t170、影像 (12,−97)）
            for i in range(int((x1-x0)/.3)):
                for j in range(int((y1-y0)/.15)): Q.flat(x0+i*.3, y0+j*.15, x0+i*.3+.28, y0+j*.15+.135, Z+.1, ("#a8604c", "#b36b55", "#9b5646")[(i*7+j*3+i*j) % 3])
        for x, y, a, r1, r2 in ((-15.5, -82, -90, 3.35, 0), (1.6, -82, -90, 3.35, 0), (-15.4, -145.0, 90, 1.9, 0), (1.7, -145.0, 90, 1.9, 0), (19.6, -103.7, -90, 3.4, 0), (19.6, -136.0, 90, 2.8, 0)): d4_hoop(Q, x, y, a, r1, Z+.05)
        for x in (-15.5, 1.65): d4_hoop(Q, x, -114.2, 90, 3.0, Z+.05, True, 3.2)          # 中间红走道上的背靠背双架（V07 t170）
        for x, y in next(f["点"] for f in D4SD["v2"]["facilities"] if f["id"] == "D01"):       # 灯杆 D01：中间一排朝两边，东缘一排朝西
            d4_flood(Q, x, y, 180, 8.0, 4 if x < 15 and -130 < y < -103 else 3, Z+.02)
        for x, y in ((-26.2, -90), (-26.2, -104), (-26.2, -122), (-26.2, -138)): d4_flood(Q, x, y, 0, 8.0, 3, Z)      # 西缘灯杆：图72/JX t44 远处可见一排，位置按对称推
        for x, y in ((18, -88), (21.5, -95), (33.5, -111), (35.2, -121)):                    # 单双杠：蓝柱黄杠（V07 t170；图39；美篇022）
            z = ground_top(x, y)
            for q in range(4):
                for v in (-.9, .9): Q.box(x+v*(1 if x > 30 else 1), y-2.4+q*1.6, z-.1, .1, .1, (2.3 if q % 2 else 1.7), 0, "#2f63b8")
                if q < 3: Q.beam((x-.9, y-2.4+q*1.6, z+(2.1 if q % 2 else 1.55)), (x-.9, y-.8+q*1.6, z+1.55+(.55 if q % 2 == 0 else 0)*0), .07, "#e6b72f"); Q.beam((x+.9, y-2.4+q*1.6, z+1.55), (x+.9, y-.8+q*1.6, z+1.55), .07, "#e6b72f")
                Q.beam((x-.9, y-2.4+q*1.6, z+(2.15 if q % 2 else 1.6)), (x+.9, y-2.4+q*1.6, z+(2.15 if q % 2 else 1.6)), .07, "#e6b72f")
        # ---- 围网：高约 2.1 m（图73：上横杆比 1.6 m 视平线高约 0.5 m），深绿立柱、旧白铁管横杆 ----
        GP, RL = "#2c6a48", "#8c958d"
        for l_ in (D4FN, D4FE, D4FS): d4_fence(Q, l_, 2.1, GP, RL)
        for (x1, y1), (x2, y2) in zip(D4FN[:-1], D4FN[1:]): Q.box((x1+x2)/2, y1, min(ground_top(x1, y1), ground_top(x2, y2))-.3, abs(x2-x1), .3, .1, 0, "#a9a69c")
        # 西侧：两级毛石矮墙 + 围网（V02 t42–45；t42.5 放大：下级约 0.6 m 石砌花池、上级约 0.5 m 石墙，墙顶立网约 2.3 m）
        n = 0
        for x, y, a, s_ in d4_seg(D4FW, .55):
            zr = ground_top(-35.5, y)-.05; zt = max(zr+1.0, ground_top(-31.8, y)+.12)
            for h_ in range(int((zt-zr+.3)/.28)+1):
                q = d4_h(n, h_, 5); Q.box(-32.55+(.05*q), y+(.27 if h_ % 2 else 0), zr-.2+h_*.28, .5+.1*q, .53, min(.27, zt-(zr-.2+h_*.28)) if zt-(zr-.2+h_*.28) > .05 else .02, 0, ("#a8906c", "#97815f", "#b59d78", "#8b7a60", "#a39683")[int(q*5)])
            for h_ in range(2): q = d4_h(n, h_, 9); Q.box(-33.75+.05*q, y+(.2 if h_ else 0), zr-.15+h_*.26, .32, .53, .25, 0, ("#9c8563", "#8c795b", "#ab9470", "#84745c")[int(q*4)])
            Q.box(-32.55, y, zt, .56, .56, .08, 0, "#bdb6a6")
            if n % 2 == 0 and d4_h(n, 1, 2) > .25: Q.box(-33.2, y, zr+.3, .7, 1.0, .3+.25*d4_h(n, 7, 7), 0, ("#4b8f34", "#3f7f2e", "#5a9a3c")[n % 3])
            n += 1
        d4_fence(Q, D4FW, 2.2, GP, RL, zf=lambda x, y: max(ground_top(-35.5, y)+.95, ground_top(-31.8, y)+.12)+.05, mid=True)
        zf_ = ground_top(-31.5, -126); Q.box(-32.68, -126, zf_+1.0, .05, 7.5, .8, 0, "#c8322b", 0, True)                                          # 沿路围网上的红底横幅（SL4 t186，字读不出，不写）
        # ---- 蓝底白字标语牌：每字一块，朝网外（北）；18 字"健康源于运动 运动需要毅力 毅力源于拼搏"（图74：后 14 字清楚，最前"健康源"按放大残形读）----
        TX = "健康源于运动运动需要毅力毅力源于拼搏"
        for q, ch in enumerate(TX):
            x = 21.0-q*1.72-(q//6)*.5; z = ground_top(x, -66)+.72; Q.box(x, -65.9, z, 1.12, .05, 1.36, 0, "#1c5fc4", 0, True); d4_text(Q, ch, x, -65.87, z+1.2, 1.02, 90, "#ffffff", off=.02)
        # ---- 门：开网门（上横杆连通、两扇向内打开）、深蓝"通告"牌、"上课时间严禁入内 谢谢合作"黑牌两块（图72、73）----
        (ax, ay), (bx_, by) = D4GA, D4GB; ga = math.degrees(math.atan2(by-ay, bx_-ax)); fo = ga-90; ux, uy = math.cos(math.radians(ga)), math.sin(math.radians(ga)); zg = ground_top(22, -144.5)
        for x, y in (D4GA, D4GB): Q.box(x, y, zg-.2, .16, .16, 2.5, ga, "#1f5a3c")
        Q.beam((ax, ay, zg+2.2), (bx_, by, zg+2.2), .09, RL)
        for (x, y), a in ((D4GA, ga+112), (D4GB, ga+58)):
            x2, y2 = x+1.7*math.cos(math.radians(a)), y+1.7*math.sin(math.radians(a)); d4_fence(Q, [(x, y), (x2, y2)], 2.0, "#1f5a3c", RL, step=1.7, zf=lambda *_: zg)
        P_ = lambda t: (ax+ux*t, ay+uy*t); nx, ny = math.cos(math.radians(fo)), math.sin(math.radians(fo))
        x, y = P_(-1.35); d4_board(Q, x+nx*.09, y+ny*.09, zg+.35, 1.5, 1.95, fo, "#17305f"); d4_text(Q, "通告", x+nx*.12, y+ny*.12, zg+2.2, .3, fo, "#e9eef8", gap=1.5)
        for k in range(9): Q.box(x+nx*.13+ux*(.0 if k < 8 else .35), y+ny*.13+uy*(.0 if k < 8 else .35), zg+1.68-k*.13, .012, 1.2-(.45 if k in (3, 8) else 0), .045, fo, "#aebbd6")      # 正文小字看不清，只做字行
        for t, w_, h_ in ((4.9, 1.5, .95), (6.9, .9, .6)):
            x, y = P_(t); z = zg+(.95 if w_ > 1 else 1.3); d4_board(Q, x+nx*.09, y+ny*.09, z, w_, h_, fo, "#1b1f27")
            if w_ > 1: d4_text(Q, "上课时间严禁入内", x+nx*.12, y+ny*.12, z+.87, .17, fo, "#e8ecef", gap=1.04); d4_text(Q, "谢谢合作", x+nx*.12, y+ny*.12, z+.64, .19, fo, "#e8ecef"); [Q.box(x+nx*.13, y+ny*.13, z+.12+.14*k, .012, 1.1, .05, fo, "#aab2bd") for k in range(2)]
        pth = [(23.5, -147.6), (21.9, -144.9), (18, -140.5), (13.2, -138.6)]                    # 红砖路：从路边穿过网门斜向场地（图73）
        for x, y, a, s_ in d4_seg(pth, .3):
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            for v in range(12):
                o = (v-5.5)*.24; cx, cy = x-sa*o, y+ca*o; q = d4_h(int(s_*10), v, 3); z = ground_top(cx, cy)+.045; h1, h2 = .14, .112
                Q.quad([(cx+u_*ca-w_*sa, cy+u_*sa+w_*ca, z) for u_, w_ in ((-h1, -h2), (h1, -h2), (h1, h2), (-h1, h2))], ("#9c6a5e", "#8d5d54", "#a87568", "#7f554d", "#a16f5c")[int(q*5)])
        Q.make("塑胶篮球场_面", 0.5); S.make("塑胶篮球场_线", 0.5)
        # ---- 场上打球的人、场边坐着看球的人、书包水瓶、靠台边的单车电动车（V07 t170；美篇023；t390）----
        D = {}; zc = Z+.05
        for x, y, a, r_ in ((-15.0, -90.5, 90, 2), (-13.6, -91.6, 100, 0), (-16.8, -93.2, 80, 1), (-12.2, -94.2, 140, 0), (-14.5, -108.5, -90, 1), (-16.2, -106.2, -60, 0), (-13.4, -105.2, -110, 2), (2.4, -108, -90, 2), (.4, -106.6, -70, 0), (3.6, -104.6, -120, 1), (5.2, -102.2, -140, 0),
                           (1.2, -89, 90, 0), (-14.6, -120.4, 90, 1), (-16.8, -122.6, 60, 0), (-12.8, -123.6, 120, 2), (-15.6, -126.4, 90, 0), (2.2, -119.6, 90, 2), (.6, -121.8, 70, 0), (3.8, -122.8, 120, 1), (4.9, -125.6, 130, 0), (18.4, -110.6, 90, 1), (20.6, -111.8, 110, 0), (19.2, -114.2, 85, 2), (22.6, -116, 130, 0), (18.8, -129.4, -90, 0), (20.6, -127.4, -100, 2), (17.6, -125.8, -70, 1), (2.6, -137.8, -90, 0), (.6, -135.8, -70, 2)):
            d4_person(D, x, y, a, zc, 1, arms=r_)
        for x, y, z in ((-15.1, -88.2, 3.3), (2.2, -110.2, 2.9), (1.9, -117.4, 3.1), (19.4, -108.2, 3.4), (20.3, -129.6, 2.6), (.7, -138.6, 2.7), (4.4, -125.4, .1)): kbox(D, x, y, zc+z, .25, .25, .25, 0, "#d9662b")
        for x, y, a in ((10.7, -86.5, 180), (10.7, -87.4, 180), (10.7, -92.8, 180), (15, -102.9, -90), (16.1, -102.9, -90), (29.3, -111, 180), (29.3, -112, 180), (29.3, -124.6, 180), (14.4, -136.8, 90), (23.8, -136.8, 90), (24.9, -136.8, 90), (-25, -99, 0), (-25, -100.1, 0), (-25, -127, 0), (-20, -80.9, -90)): d4_person(D, x, y, a, Z+.1, 0, sit=True)
        for x, y in ((10.6, -88.3), (10.6, -93.6), (17.0, -102.9), (29.3, -113.2), (29.3, -125.4), (15.4, -136.8), (15.9, -136.8), (26, -136.8), (-25, -101.2), (-25, -128.1), (-21, -80.9), (10.6, -91.2)): kbox(D, x, y, Z+.3, .4, .3, .4, 30, ("#2b2f36", "#8d3a34", "#33567e", "#4b5a46")[int(_hsh(x*3, y*7)*4)]); kbox(D, x+.4, y+.1, Z+.3, .2, .2, .3, 0, ("#d8e6ee", "#c9453b")[int(_hsh(x, y)*2)])
        for x, y, a in ((31.2, -108, 200), (31.6, -109.2, 170), (13, -100.8, -100), (32, -116, 180), (15.2, -141.8, 45), (16.6, -142.4, 45)): d4_person(D, x, y, a)
        for q in range(7): bike(D, 24.6+q*.62, -139.4+q*.12, 74)
        for q in range(6): ebike(D, 13.6+q*.85, -138.4 if q > 2 else -139.8, 96)
        fine_mesh(D, 0.2, "塑胶篮球场_人物小品")
        T_ = {}                                                                         # 场边高大杨树：量测单株 T16 + 西、南两侧（V07 t170 前景、图72–73 背景；间距估，西南角留出视线）
        for x, y, h_ in ((-6, -78.6, 17), (-16.8, -78.8, 17), (13.6, -83.6, 16), (14.6, -77.4, 17), (-26, -75, 15), (4, -74, 16), (-9.6, -151.5, 14), (-20.5, -152, 13), (-29.3, -88, 15), (-29.6, -99.5, 14), (-29.3, -132, 12), (3.5, -149.6, 12)): d4_poplar(T_, x, y, h_)
        fine_mesh(T_, 0.5, "塑胶篮球场_杨树")
    d4_ball()
