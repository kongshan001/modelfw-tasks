# 《青岚杯》真实感汽车 Tripo 重建（T-001 follow-up）

- id: T-20261125-002
- status: done
- finished: 2026-11-25T09:16:26
- log: `~/.cc-connect/tasks/done/T-20261125-002/worker.log`

## Result

## 结果：已完成 T-20261125-002（H3.1 真实感跑车替换 P2 卡丁车）

已用 Tripo H3.1 生成原创无品牌双座跑车，替换 P2 卡丁车车体；玩法、赛道、状态机、相机、加速带、AI、HUD 未改。实际消耗 **40 credits**，余额 **65 → 25**。

### 实现计划（已执行）

1. **dry-run 比价** → 20k/50k/100k 显式 PBR+detailed 均为 40；game-pc 同价但 pbr=false 且多一步 FBX convert → 选 100k + PBR + detailed（GLB）。
2. **原创多视图参考** → Blender 从零建模跑车 + Cycles 渲染 front/side/3q/rear3q + 2×2 总览图，轮拱留空。
3. **生成 + 降面** → H3.1 源 94,256 tris → Blender Decimate 到 30,000 tris；Color/ORM/NormalGL 保留，导入降为 2048²。
4. **接入** → 车体 `Body/TripoCarBody`，目标 3.25×0.95×1.80m，`rotation.y=+90°`，offset `(0,0.595,0)`；程序化轮胎/轮圈/辐条/转向/尾焰/尾灯/尾旗/Fox 保留；新增 PBR 车队色 shader。
5. **验收** → smoke/autopilot/9 张真 GPU 截图/1080p+720p perf/10s MP4。
6. **文档与媒体** → 更新 README/TECH/迭代记录/CREDITS/source.json，写 `docs/agency/T-20261125-002-realistic-car.md`，已 `cc-connect send` 发 3 图 + 1 MP4。

### 关键参数

| 项 | 值 |
|---|---|
| Tripo task | `856e0f6e-f6aa-49ff-bdd5-c056c3d662ff`（H3.1，face_limit=100000，PBR，detailed） |
| 源 → 集成三角面 | 94,256 → **30,000**（Blender Decimate COLLAPSE，ratio 0.3182） |
| 源 AABB | 1.0000 × 0.2749 × 0.5178m（长×高×宽，车头 +X） |
| 缩放 / 朝向 / 偏移 | `(3.25, 3.4557, 3.4762)` / `rotation.y=+90°` / `(0, 0.595, 0)` |
| 车轮 | r=0.345m，宽 0.24m；轮距 ±0.735m；轴距 ±0.95m；前轮转向 + 全轮滚动 |
| 驾驶员 | Fox 缩放 0.0078，`Run`，`(0,0.80,0.42)`；方向盘 `(0,0.86,0.10)` |
| 车队色 | `shaders/tripo_car.gdshader`，PBR + 亮度/饱和度蒙版；玩家奶油/青绿、AI 珊瑚/奶油、金/藏蓝 |
| 参考图 | `assets/ai/tripo/refs/realistic_car/`（原创 Blender 概念，多视图；无真实车/车标） |

### 真实自测输出

```text
godot --headless --path godot-ai-3d-game --quit-after 600      → EXIT=0，无 SCRIPT ERROR
godot --path godot-ai-3d-game --resolution 1280x720 --quit-after 600 → EXIT=0，无 SCRIPT ERROR

smoke      → AI_3D_GAME_SMOKE_OK checks=68
autopilot  → AUTOPILOT_PLAYTEST_OK, 13.45s, 第 1 名, 3 boost,
             player=334.5m, rivalA=275.2m, rivalB=281.9m
screenshots→ RACE_SHOTS_OK count=9 (1920×1080)
perf 1080p → avg 62.34 / 57.11（两次），median 64.76 / 62.48，p95 99.90 / 86.74
perf 720p  → avg 65.11，median 71.11，p95 104.67
video      → 1920×1080 / 30fps / 10.000s / 300 帧 / 4.5MB
tripo      → {"balance":25,"frozen":0}
```

> 1080p/720p 平均仍远高于 Intel HD ≥30 目标；6 秒采样在赛道 ~200m 处有一次 0.3–0.5s hitch。临时禁用 `TripoCarBody` 后同一 hitch 仍复现（avg 58.6，worst 292.9ms），判断为既有场景/引擎事件而非跑车资产，已如实记录为风险。

### 改动文件

- 代码/Shader：`scripts/kart_visual.gd`、`shaders/tripo_car.gdshader`（新）
- 工具：`tools/blender/realistic_car_refs.py`、`tools/blender/decimate_car.py`（新）；`inspect_tripo_assets.gd`、`tripo_turntable.gd`、`perf_ai_3d_game.gd`、`screenshot_race.gd`、`smoke_ai_3d_game.gd`
- 资产：`assets/ai/tripo/car/`（GLB + Color/ORM/NormalGL + source.json + preview）、`assets/ai/tripo/refs/realistic_car/`
- 文档：`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md`、`assets/ai/README.md`、`assets/ai/tripo/README.md`、`docs/agency/T-20261125-002-realistic-car.md`
- 媒体：`docs/shots/01–09`（新增 07/09）、`docs/media/qinglan_cup_10s.mp4`、`docs/shots/tripo_car_preview.png`

未手动 commit；变更均在 `godot-ai-3d-game/`，可交给 `git_publisher` 按 commit_paths 提交。

### 媒体发送

已 `cc-connect send` 成功发送：
- `01_start_grid.png`（三车队色）
- `07_car_closeup.png`（H3.1 车体/轮组/Fox）
- `09_car_rear3q.png`（侧后/AI 车队色）
- `qinglan_cup_10s.mp4`（10s 真实 GPU 整圈）

### 已知风险 / 未做

- Tripo 输出单网格，车轮不能拆出独立旋转；参考图隐藏车轮，游戏用程序化轮组填补轮拱。车体轮拱边缘/后翼子板折线有轻微 AI 拓扑瑕疵。
- 跑车 PBR 贴图源 4096²→导入 2048²；30k decimate 后未做手工重拓扑。
- ~200m 处的引擎/场景 hitch 未定位到根因；禁用 Tripo 车体后仍复现，父任务未记录。
- P2 卡丁车资产与 `shaders/tripo_kart.gdshader` 归档保留，不再加载。
- 余额 25，不足以再做一次同档 40-credit 生成；后续需充值或降档。
