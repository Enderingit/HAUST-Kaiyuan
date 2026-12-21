# 河南科技大学 · 开元校区

**[下载 Blender 校园模型（699 MiB）](https://github.com/Enderingit/HAUST-Kaiyuan/releases/download/sources-v1/HAUST-Kaiyuan-M7.blend)** · [版本与校验值](https://github.com/Enderingit/HAUST-Kaiyuan/releases/tag/sources-v1) · [素材与许可](CREDITS.md)

![河南科技大学开元校区大北门](docs/gate.jpg)

从大北门沿太学路走到国旗广场，绕过校训鼎，再去剑河桥下看看。这些地方都在同一份可编辑的 Blender 场景里。

这是 Ender 与 AI 协作完成的河南科技大学开元校区三维重建项目。本次公开的是短片制作使用的 **M7 校园模型**，包含建筑、路网、水系、植被、材质和几何节点。模型按现实尺度搭建，以外景为主。部分区域根据照片、航拍与公开资料推演，细节可能与实景有差异。非校方项目，不作测绘或工程依据。

## 打开工程

1. 下载上面的 **`HAUST-Kaiyuan-M7.blend`**。GitHub 的 `Download ZIP` 只包含说明、图片及下载工具。
2. 使用 **Blender 5.3.1** 打开。贴图已打包，无须另装素材库。初次加载请耐心等待。
3. 在实体视图中浏览全校。选中建筑按小键盘 `.` 聚焦，按 `Home` 查看全部物体。工程没有预设相机，需要出图时请自行添加。

模型包含 **418 个网格数据块、132 个内嵌图像数据块**。为了便于编辑，部分植被在视口使用简化显示；切换到渲染视图会增加内存与显存占用。建议先另存工作副本，再修改材质或几何节点。

## 校园一览

| 图书馆 | 校训鼎 |
| :---: | :---: |
| ![图书馆](docs/library.jpg) | ![校训鼎](docs/ding.jpg) |
| **剑河石拱桥** | **华佗像** |
| ![剑河石拱桥](docs/bridge.jpg) | ![华佗像](docs/huatuo.jpg) |

![开元校区全景](docs/campus.jpg)

<details>
<summary>展开查看全校白模</summary>

![开元校区白模](docs/clay.jpg)

</details>

上图来自短片渲染帧，用于展示模型。发布副本保留 M7 的屋面、校训鼎、华佗像、北门立体校名、柏油路、中心广场和绿化调整，不含摄影时间线、配乐、成片或参考照片。打开后的默认视口与成片光色不同。

## 命令行下载（可选）

模型放在 GitHub Releases，不需要 Git LFS。已手动下载的用户把文件放在仓库根目录后，可直接执行第二条命令。校验失败不会覆盖本地修改。

```sh
python fetch.py --master
python fetch.py --verify
```

校验的是公开副本，大小 `733174677` 字节，SHA-256：

```text
48a3abb82d753961d5786c59a88c00d90ca3c3c1f18f54bc66dbe3e6c68308d0
```

## 参与完善

发现建筑或道路与实景有出入，欢迎提交 [Issue](https://github.com/Enderingit/HAUST-Kaiyuan/issues)，附地点、拍摄方向和大致日期。请只上传有权分享且已处理个人信息的图片。

制作：**Ender** · 艺术署名：**GPT 6.3 astra**。程序采用 MIT；可授权的原创模型及渲染图采用 CC BY 4.0。校名校徽、第三方资产和地图数据另计，使用前请阅读[完整署名与使用范围](CREDITS.md)。

枫树：[LOLIPOP](https://sketchfab.com/3d-models/maple-trees-pack-lowpoly-game-ready-lods-b5d2833c258f4054a01ee2b4ef85adf0)（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，已修改） · Poly Haven（CC0） · OpenFreeMap / © OpenMapTiles / [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright)（ODbL 1.0）。
