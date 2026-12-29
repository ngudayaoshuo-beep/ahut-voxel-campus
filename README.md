# 方块安工大 · AHUT Voxel Campus

从秀山的映书湖到佳山的梧桐大道，用 Blender 方块模型记录安徽工业大学的两个校区。你可以直接打开场景，选一栋熟悉的楼调整细节，也可以沿着建模脚本看看树冠、窗格和校门上的字是怎样拼出来的。

**[模型分卷与校验清单](https://github.com/ngudayaoshuo-beep/ahut-voxel-campus/releases/tag/v1.0.0)** · [秀山建模脚本](01_秀山校区/blender/) · [佳山建模脚本](02_佳山校区/blender/)

| 秀山校区 · 图书馆 | 佳山校区 · 西南门 |
| --- | --- |
| ![秀山图书馆前的台阶与行道树](previews/xiushan.jpg) | ![佳山校门与梧桐大道](previews/jiashan.jpg) |
| 秀山 v05 · 926 MiB · 305 个网格 | 佳山 v04 · 952 MiB · 726 个网格 |

上图来自配套网页漫游。Blender 公开版保留了校园几何，移除了卫星底图、天空贴图、外部字体和附带图像，光照、远景和文字显示会有差异。

## 下载与打开

1. 下载 [download.py](https://raw.githubusercontent.com/ngudayaoshuo-beep/ahut-voxel-campus/main/download.py) 或解压仓库的 **Code → Download ZIP**。需要 Python 3.8 或更新版本，无需安装第三方包。
2. 在脚本所在目录打开终端，选一条命令执行。Windows 可用 `py` 替换 `python3`。

```bash
python3 download.py xiushan   # 秀山
python3 download.py jiashan   # 佳山
python3 download.py all       # 两个校区
```

3. 看到 **SHA-256 OK** 后，在 Blender 4.5 LTS 打开生成的 `.blend` 文件。每个校区有约 8,000 万个顶点，建议一次只打开一个，先使用实体视图。在大纲视图里选中物体后，按小键盘句点聚焦。

脚本从 Releases 获取分卷，秀山 39 卷、佳山 40 卷。中断后重复原命令即可复用已校验的分卷。每个校区请预留约 2.5 GB 空间。确认模型能打开后可自行清理 `parts/` 下对应的分卷。

已手动下载分卷？把同一校区的所有编号文件放进 `parts/`，运行 `python3 download.py xiushan --offline` 或 `python3 download.py jiashan --offline`。分卷和完整模型都会进行 SHA-256 校验。遇到同名且校验不同的文件时，脚本会停止。

## 阅读建模代码

每个校区都有自己的 `blender/` 目录。先看 `build_voxel.py` 如何组织地形、建筑和植被，再看 `voxel_landmarks.py` 和 `地点/` 下的局部细节。

- [秀山图书馆](01_秀山校区/blender/地点/52_图书馆.py) · [映书湖及北侧水道](01_秀山校区/blender/地点/50_映书湖及北侧水道.py)
- [佳山西南门与梧桐大道](02_佳山校区/blender/地点/10_西南门与梧桐大道.py) · [体育场与水塔](02_佳山校区/blender/地点/50_体育场与水塔.py)

脚本供研究建模方法。完整重建还需要原始基础场景，以及各校区的场景描述、树木坐标、高程、人工修订轮廓和地面色采样等数据。仓库未附这些输入，也未收录私人参考照片、航拍视频和配乐。

## 来源与说明

这是个人创作的校园漫游项目。建筑细节经过体素化和艺术处理，位置与尺度为近似值。欢迎在 Issues 附上校区、地点、模型版本和截图，指出需要修正的细节。

地图数据 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)，按 ODbL 提供。地形参考 NASA SRTM 高程数据。第三方标识等权利归原权利人所有。

## 使用许可

| 内容 | 许可 |
| --- | --- |
| Python 建模脚本 | [MIT](LICENSE-MIT) |
| Blender 模型、预览图中的原创内容 | [CC BY-NC 4.0](LICENSE-MODELS.md) · 须署名，仅限非商业使用，改编请注明修改 |

**English** · Two editable voxel scenes of Anhui University of Technology, tested in Blender 4.5 LTS. Run `python3 download.py all` to download, verify and assemble both scenes from Release assets. Scripts are MIT licensed. Original models and previews are CC BY-NC 4.0. The raw inputs for a full rebuild are not included.
