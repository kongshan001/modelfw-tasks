# 用 Tripo 重建《青岚杯》赛车资产（T-004 follow-up）

- id: T-20261125-001
- status: done
- finished: 2026-11-25T08:12:28
- log: `~/.cc-connect/tasks/done/T-20261125-001/worker.log`

## Result

已完成 **T-20261125-001**。相对父任务 T-20261124-004，本次把「全程序化车辆 + CC0 Fox」升级为 **真实 Tripo 图生 3D 卡丁车车体 + 风车塔身**，玩法、相机、状态机、3 加速带、1 圈制、AI 与 HUD 均未改。

## 相对父任务新增

- 新增 2 个 Tripo GLB（父任务实际消耗 0 credits）：
  - 卡丁车车体：P2-20260801，task `f7ef8737-d179-451a-b858-8ad024d14183`，18,857 tris，**120 credits**。
  - 风车塔身：H3.1 (v3.1-20260211)，task `cbdc4d8b-e6e1-43f9-9838-932b78f5c26d`，18,758 tris，**40 credits**。
- 实际消耗 **160 credits**（dry-run 预估 160）；余额 **225 → 65**，无失败/退款/重试。
- 参考图由新增 `tools/tripo_refs.gd` 用真实 GPU 渲染当前 demo 的原创车体/风车，不含参考视频或原作素材。
- 保留：程序化车轮滚动/前轮转向、boost 尾焰、尾灯、尾旗；Fox 驾驶员 + `Run` 动画；程序化风车四叶转子；缺图自动回退。
- 新增车队色 shader：同一张 Tripo 贴图重新映射成玩家奶油/青绿、AI 珊瑚/奶油、金/藏蓝，恢复三车可读性。

## 关键参数

| 项 | 值 |
| --- | --- |
| 卡丁车源 AABB | 0.9995 × 0.2778 × 0.6753m（长×高×宽，车头朝 +X） |
| 卡丁车目标 | 3.25m 长 / 0.95m 高 / 1.80m 宽 |
| 卡丁车缩放 | (3.2516, 3.4193, 2.6655) |
| 卡丁车朝向 | `rotation.y = +90°`，车头对准游戏 -Z；offset `(0, 0.645, -0.03)` |
| 风车 | 源高 1.0m → 目标 10.7m，`scale=10.7`，底部 y=0.20，`rotation.y=0` |
| 驾驶员 | Fox 缩放 0.0078，动画 `Run`；Tripo 座舱位置 `(0, 0.78, 0.40)` |
| 玩法相机 | 追尾 7.2m / 2.65m，倒计时 8.2m / 3.15m（未改） |
| 新截图机位 | 车辆 3/4 前侧 3.4/3.6m + 1.65m；风车 `(16,7.4,-0.4)` 看向 `(2,4.9,-8)` |

## 真实自测输出

```text
godot --headless --path godot-ai-3d-game --quit-after 600     → EXIT=0, NO_ERRORS_OR_WARNINGS
godot --path godot-ai-3d-game --resolution 1280x720 --quit-after 600 → EXIT=0, NO_ERRORS_OR_WARNINGS
smoke               → AI_3D_GAME_SMOKE_OK checks=66
autopilot           → AUTOPILOT_PLAYTEST_OK, 13.45s, 第 1 名, 3 boost,
                      player=334.6m, rivalA=275.2m, rivalB=281.9m
screenshots         → RACE_SHOTS_OK count=8 fps=43（1080p）
perf 1920×1080      → avg 66.47, median 67.39, p95 94.97, min 39.39
perf 1280×720       → avg 72.09, median 73.58, p95 106.30, min 36.18
video               → 1920×1080, 30fps, 300 帧, 10.000s, 4,625,685 bytes
tripo balance       → {"balance":65,"frozen":0}
```

> 车辆特写截图右上角 FPS 读数为截图 PNG 编码期间的瞬时值，不作为性能结论；真实性能以上面 perf 结果为准，仍高于 Intel HD ≥30 目标。Tripo 接入后平均 FPS 与父任务基本持平，瞬时最低由 46.9/42.3 降到 39.4/36.2。

## 改动文件

- 代码：`scripts/kart_visual.gd`、`scripts/race_world.gd`、`shaders/tripo_kart.gdshader`（新）
- 工具：`tools/tripo_refs.gd`、`tools/inspect_tripo_assets.gd`、`tools/tripo_turntable.gd`（新）；`tools/screenshot_race.gd`、`tools/smoke_ai_3d_game.gd`
- 资产：`assets/ai/tripo/kart/kart.glb`、`assets/ai/tripo/windmill/windmill.glb`、抽取贴图、`source.json`、原创参考图、`assets/ai/tripo/README.md`
- 文档：`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md`、`assets/ai/README.md`
- 媒体：`docs/shots/01–06` 重新渲染、`07_kart_closeup.png`、`08_windmill_closeup.png`、Tripo 预览图、`docs/media/qinglan_cup_10s.mp4` 重新编码
- `docs/.gdignore`：避免 Godot 导入文档截图

未手动 git commit；任务 `commit_paths` 为 `godot-ai-3d-game/`，以上新增资产均在该目录内，可直接交给 `git_publisher`。

## 媒体发送

已通过 `cc-connect send` 成功发送：
- `01_start_grid.png`（三车队色）
- `07_kart_closeup.png`（Tripo 车体/程序化轮组/Fox）
- `08_windmill_closeup.png`（Tripo 塔身/旋转叶片）
- `qinglan_cup_10s.mp4`（10s 真实 GPU 整圈）

## 已知风险 / 未做

- P2 车体是单网格，车轮不能独立旋转，因此游戏内保留程序化轮组；车体有侧裙长条、尾翼支撑略碎等 AI 拓扑瑕疵，未做二次重拓扑。
- H3.1 风车屋顶纹理有烘焙明暗渐变。
- 未生成第三个 Tripo 道具/驾驶员：预算优先核心两件资产，Fox 继续使用 CC0/CC-BY + `Run`。
- GLB 纹理在 Godot 导入时抽成同目录 `*_Color_*.jpg`，发布时需与 GLB 一起保留。
- Tripo key 仅由已登录 CLI 的 `cn` profile 读取；项目/文档/仓库中没有 key，未输出明文 key。
