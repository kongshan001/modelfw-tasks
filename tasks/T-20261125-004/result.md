# 复刻 Unity 雨天积水（Godot 2D 像素雨/水洼）

- id: T-20261125-004
- status: done
- finished: 2026-11-25T12:43:21
- log: `~/.cc-connect/tasks/done/T-20261125-004/worker.log`

## Result

已完成。`godot-rain-puddles/` 可直接运行；3 张代表截图 + 10s MP4 已通过 `cc-connect send` 发送。

## 交付内容

| 项 | 路径 |
| --- | --- |
| 可运行项目 | `godot-rain-puddles/`（Godot 4.6，GL Compatibility，2D） |
| 文档 | `README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md` |
| 实现报告 | `godot-rain-puddles/docs/agency/T-20261125-004.md`（按“不改其他项目”未写进 `godot-garden/`） |
| 1920×1080 截图 | `docs/shots/01…09_*.png`（9 张） |
| 10s 演示 | `docs/rain_puddles.mp4`（1280×720@30）、`docs/rain_puddles.gif`（800×450@15） |
| 验收工具 | `tools/smoke_rain_puddles.gd`、`tools/verify.sh`、`tools/build_media.sh` |

## 关键实现与参数

- **画面**：世界 640×360 → 1280×720 2× / 1920×1080 3× 最近邻放大；2D 固定机位，无骨骼动画。
- **雨丝**：默认 **360 条**（60–600），每条 4 顶点动态 `ArrayMesh`，尾部透明→头部亮；风速 -0.6–0.6（×300 px/s）、速度 0.4–2.0×、长度 0.5–1.8×；**无粒子节点**，雨丝 1 draw call。
- **积水**：320×180 RGBA 低洼场（R 高度 / G 遮挡 / B 灯柱标记 / A 边缘噪声），6 个盆地 + FBM；**100% 雨强 22s 满水**，雨停 **75s 渗干**；水线 `pow(wet, 0.40)` 缓动。默认 85% 雨强约 26s 满。
- **灯柱规则**：16×16 规则格，**两根 1×1 细灯柱放行积水**，满水时脚下 mask 均为 1.0；石头/石岸共 28 格挡水；F3 红/绿调试叠加。
- **涟漪**：固定池 **72**，`MultiMesh`（1 draw call），寿命 1.1–2.1s，双环贴图，目标数量 = 72 × 雨强；雨强控制生成频率。
- **倒影**：启动时烘焙 640×360 镜像图集（红枫/松树/双灯 + 平滑暖光），水面 shader 采样 + 像素吸附扰动，由**同一份 `rp_water_mask`** 裁切；无 BackBufferCopy/screen_texture，GL Compatibility 安全。
- **UI**：中文面板，7 个滑杆、涟漪/倒影/网格开关、暂停/重置、FPS、总 draw calls、雨丝/涟漪/水位/状态；Space/R/H/F3。

## 自测结果（真实执行）

```text
RAIN_PUDDLES_SMOKE_OK checks=73
headless boot clean (4 log lines)
GPU boot clean (5 log lines)
RAIN_PUDDLES_VERIFY_OK
```

- headless / 真实 GPU 600 帧日志均无 `SCRIPT ERROR` / `ERROR` / `Parse Error`。
- 9 张截图全部为 **1920×1080**（`file`/PIL 校验）。
- smoke 覆盖：雨丝数量/无粒子/22s+75s/速度倍率/灯柱 1×1 规则/两灯脚下 mask=1/72 双环/涟漪生命周期/雨强频率/倒影开关与统一裁切/暂停/重置/HUD 滑杆接线。
- MP4 10.0s，GIF 10.0s。

### 性能（Intel HD 6000，VSync off）

| 场景 | 平均 FPS | 最低 FPS | Draw calls |
| --- | --- | --- | --- |
| 1280×720 世界层，360 雨丝 | 217.9 | 211.4 | 11 |
| 1280×720 世界层，600 雨丝 | 207.9 | 207.9 | 11 |
| 1280×720 含 HUD | 180.8 | 178.8 | 59 |
| 1920×1080 离屏世界层 | 153.8 | 134.7 | 11 |
| 1920×1080 离屏含 HUD | 141.0 | 140.6 | 59 |

> 世界 11 calls = 地面 1 + 水面合成 1 + 涟漪 1 + 4 道具 + 灯笼辉光 1 + 雨丝 1 + 前景 1 + WorldDisplay blit 1。参考里说的“2 DrawCall”对应**雨丝 1 + 涟漪 1**，未把整个世界吹成 2。HUD 总计 59；调试网格全开约 121。1080p 因 macOS 钳制大窗口，用 1920×1080 SubViewport 离屏实测。

## 已知风险 / 限制

1. 倒影是**离线镜像图集**，不是实时平面反射；动态角色不会自动入水。
2. 水洼 mask 为固定 seed 静态生成；改地形/摆放需重建 `PuddleField`。
3. 1×1 灯柱规则是简化 16px 规则格实现，不是完整 TileMap 占用系统。
4. HUD 控件 draw calls 偏高（总 59，世界层仅 11），后续可用自绘面板压缩。
5. 录制媒体时隐藏实时 FPS 统计（逐帧存 PNG 会拉低实时帧率）；运行态与截图仍显示 FPS/draw calls。
6. 未手动 commit；等待 `git_publisher` 按 `commit_paths` 发布。未修改其他项目。
