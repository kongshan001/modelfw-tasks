# 续跑 Flow Field 流场寻路 Demo（T-008 重试）

- id: T-20261121-009
- status: done
- finished: 2026-11-21T13:40:23
- log: `~/.cc-connect/tasks/done/T-20261121-009/worker.log`

## Result

## 完成情况

T-20261121-009 已完成：复用 T-008 半成品，修复绘制/渲染错误，补齐正式工具、文档、媒体与 Git 入库。

- **提交**：`60d713bab6733528dda82326397183a5fb23bf84`（短 `60d713b`）
- **分支**：`feat/ai-slice`
- **远端**：已 push，`origin/feat/ai-slice` 与本地一致
- **飞书**：已发送 3 张 1920×1080 截图 + 10 秒 MP4（`cc-connect send` 返回成功）

## 改动文件（21 个，全部在 `godot-flowfield/`）

| 类型 | 文件 |
| --- | --- |
| 工程 | `project.godot`、`scenes/main.tscn`、`.gitignore` |
| 核心 | `scripts/flow_field_grid.gd`、`flow_sim.gd`、`flow_view.gd`、`flow_ui.gd`、`main.gd` |
| 工具 | `tools/smoke_flowfield.gd`、`bench_flowfield.gd`、`capture_flowfield.gd` |
| 文档 | `README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md` |
| 媒体 | `docs/screenshots/01–05_*.png`（5 张 1920×1080）、`docs/video/flowfield_demo.mp4`（1920×1080 / 30fps / 10.0s / 4.4MB） |

删除：临时 `tools/_bench*.gd`、`_dev_check.gd`，以及未被引用且调用不存在方法的 `flow_overlay_layer.gd`、`flow_trail_layer.gd`。

## 关键修复与参数

- **绘制层错误**：`_draw_trails` / `_draw_overlay` 改为接收 `CanvasItem`，通过 `draw.connect(_draw_*.bind(layer))` 在子层绘制，消除 headless 刷屏 `Drawing is only allowed inside this node's _draw()`。
- **智能体不可见**：MultiMesh 补 `QuadMesh(64×64)`，消除 `mesh.is_null()`。
- **性能**：>700 智能体时方向/分离/拖尾降为 10Hz；拖尾关闭抗锯齿并按 2 取 1 绘制。1000 智能体平均 FPS 由 19.7 → 47.0。
- 地图：24×16 / 36×24 / 48×32；群数 200/500/1000（上限 1200）；样例种子 421；单位半径 `cell*0.17`，速度 `cell*2.9`；固定 30Hz 逻辑。

## 自测结果

1. `godot --path godot-flowfield --headless --quit-after 600` → **0 ERROR**。
2. `godot ... --headless -s tools/smoke_flowfield.gd` → 28 条 PASS，末行 **`FLOWFIELD_SMOKE_OK`**：
   - 835 格积分场有限值与独立 BFS 完全一致；
   - 流场单调、无斜穿墙角、目标零向量；
   - 500 智能体 180 步无 NaN、无穿墙；
   - 同地图同目标积分场/流场逐位相同，位置偏差 0.000000 px。
3. 真实 GPU 基准（`tools/bench_flowfield.gd`，1280×720，关垂直同步）：
   - 200 → **65.0 FPS**（逻辑 2.85 ms）
   - 500 → **49.0 FPS**（逻辑 7.15 ms）
   - 1000 → **47.0 FPS**（逻辑 7.89 ms，最差帧 45.1 ms）
   - 另一轮 1080p 窗口启动：1000 → 34.1 FPS，仍 ≥30。

## 已知风险

- 1000 智能体偶发最差帧 >33 ms，平均 FPS 达标但有瞬时卡顿。
- BFS 为均匀步长，加权地形需改 Dijkstra；地图编辑为整场重建（中图 6–14 ms），未做增量。
- 采集模式逐帧保存 1080p PNG，界面 FPS 栏显示“采集”，非实时帧率；实时 FPS 请跑主场景或 bench。

## 无关既有问题（未改动）

仓库工作区存在其他项目的未提交改动/未跟踪目录（`godot-battle/`、`ark-examples/`、`bench_dll_split/` 等），与本任务无关，未触碰；本次提交只包含 `godot-flowfield/`。
