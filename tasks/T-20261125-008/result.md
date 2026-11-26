# 复刻 2D 像素法线受光 + 零额外相机水面夜景反射

- id: T-20261125-008
- status: done
- finished: 2026-11-25T13:49:24
- log: `~/.cc-connect/tasks/done/T-20261125-008/worker.log`

## Result

## 完成：T-20261125-008 · 静水回廊

已交付可运行的 Godot 4.6 项目：`godot-pixel-normal-water/`。  
共 **2D 单 Camera2D、0 额外 Viewport**；倒影为 1 个 ArrayMesh surface / 6 quads / 1 draw call，无第二相机、无抓屏、无后处理。

### 关键实现与参数

| 项 | 实现/参数 |
| --- | --- |
| 世界/机位 | 320×180 美术；Camera2D `zoom=4`；1280 为 4×，1920 为 6× |
| 法线受光 | 11 个受光物件；albedo + normal + roughness + emission；shader 正交基重组 |
| 大形法线 | 屋顶左右坡、墙面凸面、树冠外法线、石头圆顶 normal bias |
| 倒影 | 512×128 图集、6 quads / 36 verts / 1 surface；共享 320×180 1-bit mask |
| 量化水波 | `round(phase*amp/step)*step`；默认波幅 2px、量化格 1px |
| 暖灯点光 | 灯芯 (113,78)/(185,78)；能量 2.0、半径 60、灯高 22 |
| 交互 | 光角/强度/光色、法线、波速/波幅/量化格、倒影、暖灯、时流、暂停、重置 |
| 调试 | 光向量、mask 岸线、倒影线框、量化刻度、法线 RGB 视图 |
| 媒体 | 8 张原生 1920×1080 PNG；10.0s 1920×1080 MP4 + 960×540 GIF |

### 自测输出（真实运行）

- `NORMAL_WATER_SMOKE_OK checks=160`
- `NORMAL_WATER_VERIFY_OK`
- 编辑器导入：无 `SCRIPT ERROR` / `Parse Error`
- headless 600 帧、真实 GPU 600 帧：0 ERROR
- `NORMAL_WATER_SHOTS_OK count=8 size=(1920, 1080)`
- 1280×720：世界层 **314.9 FPS**，含 HUD **246.8 FPS**
- 1920×1080：世界层 **119.0 FPS**，含 HUD **109.7 FPS**
- Draw calls：世界层 **17**；含 HUD **81**；`cameras=1`、`viewports=0`
- 视频：1920×1080 / 30fps / 300 帧 / 10.0s；GIF：960×540 / 15fps / 10.0s

### 主要文件

- `scenes/main.tscn`
- `scripts/main.gd`、`pixel_art.gd`、`pixel_surface.gd`、`reflection_field.gd`、`debug_overlay.gd`、`hud.gd`、`scene_layout.gd`
- `shaders/lit_sprite.gdshader`、`reflection.gdshader`、`water_overlay.gdshader`
- `tools/smoke_normal_water.gd`、`screenshot_normal_water.gd`、两个 probe、Movie Maker capture、`build_media.sh`、`verify.sh`
- `README.md`、`CREDITS.md`、`docs/TECH.md`、`docs/迭代记录.md`、`docs/verification.txt`、`docs/agency/T-20261125-008.md`
- `docs/shots/01..08`、`docs/normal_water.mp4`、`docs/normal_water.gif`
- 更新：`docs/task-plans/game-demos.md`（T-20261125-008 → done）

### 已知风险 / 限制

- 倒影是 2D 平面 cheat：仅 6 个近岸物件；透明 quads 按固定顺序绘制，挪动物件需重排。
- 法线为程序化高度场 + 大形 bias，非手绘/DCC 烘焙；极端光角下可能出现近似硬边。
- 水面 mask 为 1-bit 硬裁切，无软岸线/浑浊深度吸收。
- 1080 截图与 probe 使用 macOS borderless 根窗口放到屏幕外；仍无 SubViewport。
- 视频源用 Movie Maker 在 1280×720 录制，再最近邻放大到 1920×1080；8 张截图是原生 1920。
- UI 依赖系统 CJK 字体，无音频；共享 task-plans 文件存在其他 worker 的并行改动。

媒体已通过 `cc-connect send` 发送：`01_night_wide.png`、`04_reflection_closeup.png`、`06_debug_normals_mesh.png`、`normal_water.mp4`。  
未自行 commit；等待 `git_publisher` 按 `commit_paths` 发布。
