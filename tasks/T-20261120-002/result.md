# 像素水面 + 木筏效果复刻

- id: T-20261120-002
- status: done
- finished: 2026-11-20T13:02:24
- log: `~/.cc-connect/tasks/done/T-20261120-002/worker.log`

## Result

已完成并自测通过，效果图与视频已成功发送到当前飞书会话（2 图 + 1 视频）。

## 1. 配方逐项实现

| # | 视频配方 | 实现 |
|---|---|---|
| 1 | 一张网 | `PlaneMesh` 140×140 / 219 细分，48,841 顶点 |
| 2 | 叠几道浪 | 3 道 Gerstner 式波：λ 15/7/4.6，方向 -0.38/+0.72/+1.90 rad，速度 1.0/1.25/1.5 |
| 3 | 拉长 + 拧弯 + 浪群 | x 压缩 `stretch=0.35`、低频相位弯曲、低频振幅包络 `grouping=0.55` |
| 4 | 浪尖挤尖 | 水平位移 + Jacobian `(1-J)*3.0`，被挤紧处浪尖变尖 |
| 5 | 木筏五点 | 中心 + 四角高度；平均定 y，前后差定 pitch，左右差定 roll，`1-exp(-7dt)` 平滑 |
| 6 | 像素水纹 | 两层世界空间滚动短横线 + 4 档水色 + 像素 dither + 20 级量化，随顶点位移一起动 |
| 7 | 上色/逆光 | 深/中/亮/浪脊四色；受光面亮、背光暗；逆光浪脊提亮 |
| 8 | 白沫 | 压缩值 + 坡度 + 低频斑块切碎；木筏边缘圆角矩形 SDF 泡沫圈，随波扭动 |
| 9 | 夜晚/晚霞 | 0–24h 调色板插值；太阳高度/色温/环境光/星空/云带/灯笼联动 |
| 10 | 镜面/倒影 | 320×180 镜像相机 SubViewport 共享 World3D；水面按屏幕 UV x 翻转采样 |
| 11 | 碎金 | 窄太阳高光带 + 稀疏世界网格 sparkle，随太阳/月光变化 |
| 12 | 透明 | 水 alpha 混合，fresnel 控制观感；面板“透明”0–1 可调 |

## 2. 关键参数 / 结构

- **分辨率**：窗口 1280×720；3D 内部 640×360、2× 最近邻放大；倒影 320×180；HUD 1280×720。
- **材质**：水面 `unshaded + blend_mix + depth_draw_never`；手机/集显友好 GL Compatibility。
- **倒影**：相机位置 `(x,-y,z)`、forward/up 同时翻转，采样 `vec2(1-u, v)`；权重 `fres^3*1.15 + 0.24`，乘太阳色暖冷 tint。
- **浮力**：采样偏移 `(0,0)/(0,±1.55)/(±1.15,0)`，木筏随浪起伏、俯仰、侧倾。
- **可调**：波高、浪向、泡沫、透明、倒影、碎金、时间；`1/2/3` 正午/晚霞/夜；`O` 五点标记，`H` 面板，鼠标拖拽 orbit / 滚轮缩放。

## 3. 文件与验证结果

新增项目 `godot-pixel-ocean/`（未改其他项目）：
- 代码：`scripts/{main,ocean,raft,orbit_camera,hud}.gd`
- Shader：`shaders/{water,sky,seabed}.gdshader`
- 工具：`tools/{smoke_pixel_ocean.gd,screenshot_pixel_ocean.gd,capture_pixel_ocean.gd,probe_pixel_ocean.gd,verify.sh,build_media.sh}`
- 文档：`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`assets/CREDITS.md`
- 截图：`docs/shots/01..09` 共 9 张 GPU 实拍
- 视频：`docs/pixel_ocean.mp4`（1280×720 / 9.0s / 15fps）；`docs/pixel_ocean.gif`（800×450 / 9.0s / 12fps）

实测输出：
```
PIXEL_OCEAN_SMOKE_OK
boot clean (600 frames, no SCRIPT ERROR/ERROR)
PIXEL_OCEAN_SHOTS_OK (9 shots)
default_640x360_refl_on: avg=92.2 min=58.0
refl_off:               avg=128.8 min=107.0
PRIMITIVES=104604 DRAW_CALLS=88
PIXEL_OCEAN_PROBE_OK
PIXEL_OCEAN_VERIFY_OK
```
（截图 HUD 里 FPS 偏低是截图脚本每帧 `save_png()` 的开销，实际交互帧率以探针为准。）

## 4. 差距 / 下一步

- 倒影无斜裁剪面，离水面极近的几何可能轻微漏影；帆影因透明混合和水波扰动较淡。
- 泡沫低频斑块在个别大浪上仍可能形成较大白块，可再加“浪峰线”距离场约束。
- 像素水纹是程序化短划线，视频更接近手绘水纹；可换水纹图集，但会增加素材依赖。
- 无折射/水深吸收、无阴影/泛光；透明只是 alpha 混合海床。
- 下一步优先：斜裁剪面倒影 → 浪峰线泡沫 → 低频手绘水纹层 → 更强的夜光/月光路径。

实现说明按任务约束写在 `godot-pixel-ocean/docs/` 内；飞书附件已发送成功。
