# 复刻 LDtk 式 2D 关卡编辑器（Godot 工具）

- id: T-20261125-012
- status: done
- finished: 2026-11-25T22:04:11
- log: `~/.cc-connect/tasks/done/T-20261125-012/worker.log`

## Result

**结论：已完成并通过闭环验收；已发送 3 张截图 + 10s MP4 到当前飞书会话。**

## 交付文件

| 类别 | 文件 |
| --- | --- |
| 工程 | `godot-level-editor/project.godot`、`scenes/editor.tscn`、`icon.svg` |
| 核心代码 | `scripts/level_data.gd`、`tile_art.gd`、`editor_canvas.gd`、`editor.gd`、`level_preview.gd` |
| 数据/工具 | `levels/demo_level.json`、`tools/{smoke,screenshot,capture_sequence,probe,make_demo_level}.gd` |
| 文档 | `README.md`、`CREDITS.md`、`docs/schema.md`、`docs/TECH.md`、`docs/VERIFY.md`、`docs/迭代记录.md`、`docs/agency/T-20261125-012.md` |
| 视觉 | `docs/shots/01..06_*.png`（6×1920×1080）、`docs/media/level_editor_10s.mp4/.gif` |

参考视频只抽帧到 `/tmp` 确认工作流；未使用 LDtk 源码/素材/品牌/UI。未修改其他项目，无第三方运行时依赖。

## 关键参数

- 示例地图 **36×20**，格子基准 **16px**；UI 支持格子 **16/32/48**、整数缩放 **×1–×4**、8–96 格调整。
- 三层：地形 / 碰撞 / 实体，支持显示、隐藏、锁定；工具：选择、画笔、橡皮、矩形、直线、取色。
- 自动铺砖：四邻掩码 `N=1,E=2,S=4,W=8`；草/土共享地面组，石墙连接/转角，水面岸线；支持自动开关、重算、手动变体覆盖/清除。
- 实体默认：出生点 `facing=up`；敌人 `kind=苔团,hp=30,damage=5,facing=left,patrol=3`；宝箱 `loot=金币,amount=25`。
- 撤销上限 80 步；保存编辑器 JSON，导出 `mossgarden.level.runtime`；预览从导出 JSON 重新解析成可走场景。
- 1920×1080 截图通过 1920 SubViewport + 1280×720 2D 覆盖生成；视频 1280×720 @20fps、200 帧、10.0s；GIF 960×540、10s。

## 自测输出（真实执行）

```text
LEVEL_EDITOR_SMOKE_OK
checks=134 failures=0

headless --quit-after 600         -> 无 ERROR / SCRIPT ERROR / WARNING
real GPU --quit-after 300         -> 无 ERROR / SCRIPT ERROR / WARNING
Intel HD Graphics 6000 / GL 4.1 Compatibility

SHOT 01..06                       1920x1080
LEVEL_EDITOR_SHOTS_OK n=6

SEQ progress 200/200
LEVEL_EDITOR_SEQ_OK frames=200
MP4: 1280x720, 20fps, 10.000s
GIF: 960x540, 12.5fps, 10.000s

PROBE editor  avg=89.8 p5=62.5 min=50.0 frames=342
PROBE preview avg=105.6 p5=66.7 min=43.5 frames=297
LEVEL_EDITOR_FPS avg=97.7 min=43.5 target_avg=30 OK
```

另验证：移除 `.godot/` 后重跑 smoke 仍为 `134/0`，说明不依赖全局类缓存。媒体已发送：`01_editor_overview.png`、`03_entity_properties.png`、`06_preview_walk.png` + `level_editor_10s.mp4`。

## 已知风险

- 整图快照撤销在极端大图上不是最优；当前 96×96 上限可用。
- 中文 UI 依赖系统 CJK 字体，不随项目分发字体。
- schema 允许的尺寸范围比编辑器 UI 更宽（1–256 格 / 8–64px），外部文件可能显示为最近 UI 选项。
- 预览是校验场景，不是完整玩法；敌人不移动、不战斗。
- 1920×1080 截图由 1280 逻辑覆盖拉伸，文字有轻微插值；画布内缩放仍为整数倍。
- 图层显隐/锁定与关卡名不进入撤销栈（会随保存保留）。

Git 提交未由我手动执行；按任务约定留给 dispatcher 的 `git_publisher` 按 `commit_paths` 处理。
