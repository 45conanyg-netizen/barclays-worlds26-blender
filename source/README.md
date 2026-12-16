# Barclays Center · 可重建源文件

交付的 .blend 已可独立使用。这里提供可选的离线重建源文件，供修改几何规则、标识、场馆规模和布景。

## 复现

工程生成使用 Windows x64 和 Blender 4.5.3 LTS。将 ZIP 解压到一个空文件夹。在解压目录中，用 PowerShell 运行下面的命令，按实际安装位置替换 Blender 程序路径。

```powershell
& 'C:\Program Files\Blender Foundation\Blender 4.5\blender.exe' --background --factory-startup --python-exit-code 1 --python work/handoff.py
```

运行成功后在 outputs 中生成 Barclays_Worlds26.blend。生成器从空白场景开始。中心标识需要 Windows 自带 Arial Bold 和 Georgia Bold 字体，打包工程已把它们转成网格。无需额外 Python 包或网络连接。

## 数据流

1. map.json 为按 X 轴朝地理方位角约 105° 转到球馆局部坐标的纽约市建筑与道路数据。第一组记录 BIN、高度（米）、建造年份、外轮廓，第二组记录路名、宽度、中心线与车道数量。ground.json 依次为道路、人行道、挖空看台的地面三角面和路缘线。
2. build.py 定义批量建模方法与材质，并按顺序调用 city、street、people、arena、crown、bowl、showtime、event_endzones、summoner、detail 和 finish 模块。模块共享建模上下文。route.py 通过三维控制点生成相机位置和朝向，并采样检查到场景表面的距离。flight.py 保存第 17 号相机的带时间控制点、注视方向和侧倾角，同时生成中庭通往看台的蓝色主题通道。按进场方向，右墙绑定 BLG（poster），左墙绑定 GEN.G（poster2）。第 3040–3646 帧为绕主舞台一周的镜头，收镜处比起点高 7.54 米。event_endzones.py 生成西端选手通道与东端解说区，开口和席位在 bowl.py 中预留。crown.py 单独定义上层钢带外轮廓、种植屋面、天窗与设备。showtime.py 通过 AUX_WIDTH、AUX_N、AUX_TREAD 和 AUX_LANDING 控制两部长边辅助梯，包含平台在内的整体长度以舞台中轴为中心。修改 fpv_nodes 即可调整飞行路线。handoff.py 负责整合、内嵌导览和保存。
3. sign/ 已有可用的比赛、商业和导向图形。可替换对应 PNG，保留文件名与宽高比。signs.py 是可选的排版脚本，在压缩包的解压根目录运行，需要 Python、Pillow、NumPy 与 Windows 字体。执行前请备份已修改的图形。
4. sky.hdr 是 Poly Haven 发布的 CC0 天空光。mark_blg、mark_gen、mark_worlds 三个 PNG 是 LoL Esports 发布的队标和赛事标识，相关权利归原权利方所有。参考照片和运镜参考视频均未放入压缩包。
5. 地图资料链接、时间换算、摄影参考与重建范围见 work/guide.md。街区使用经过裁切和局部简化的公开数据。座位和人流为视觉模拟，不能用于核定容量。

## 可选的成片渲染

以下命令从工程生成 57 秒的无声 MP4 和 24 幅 1080p 渲染图。此处的两个渲染脚本针对 NVIDIA OptiX 编写，其他显卡可在 Blender 中手动设置 Cycles 设备并渲染第 2281–3648 帧。视频在 work/Worlds26_V6.mp4，图像在 outputs。重新运行渲染会覆盖这两个脚本之前的渲染输出。

```powershell
& 'C:\Program Files\Blender Foundation\Blender 4.5\blender.exe' --background outputs/Barclays_Worlds26.blend --python-exit-code 1 --python work/traverse.py
& 'C:\Program Files\Blender Foundation\Blender 4.5\blender.exe' --background outputs/Barclays_Worlds26.blend --python-exit-code 1 --python work/render.py -- BC 1920 48 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24
```

