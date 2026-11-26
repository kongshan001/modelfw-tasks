# 复刻《幻唐志》手游道具背包界面（Godot UI）

- id: T-20261121-014
- status: done
- finished: 2026-11-21T15:45:47
- log: `~/.cc-connect/tasks/done/T-20261121-014/worker.log`

## Result

## 交付完成 · T-20261121-014

已在 `godot-inventory-ui/` 交付可运行、可交互的 Godot 4.6 原创背包 UI demo，并已通过飞书发送 3 张 1920×1080 截图 + 12s MP4。

### 核心参数
- 逻辑分辨率 1280×720（窗口 1920×1080）；GL Compatibility；纯 GDScript 自绘 UI。
- 面板 `(44,52) 1172×654`；左区约 45%/右区约 55%；网格 5×5，格子 104×84；8 个 96×96 装备槽；页签 5×104×40。
- 数据 35 件物品：第1页 25、第2页 7、第3页 2、第4页 0（空态）、第5页 1；6 个分类；容量 `35/216`。
- 20 个原创 SVG 图标、原创灵狐立绘、程序化夜景与冰蓝金边面板；4 档品质边框色。

### 已验证
- **自测**：`godot --headless --path . -s tools/smoke_inventory_ui.gd` → `checks=79 failures=0`，末行 `INVENTORY_UI_SMOKE_OK`。
- **真实 GPU**：console 0 错误；1920×1080 截图 12 张；12s / 30fps / 1920×1080 MP4 + 960 宽 GIF。
- **FPS**：1920×1080 空闲采样 45 avg / min 43；共享主机二次采样 36 avg / min 27；401 draw calls（Intel HD 6000）。逐帧视频回读额外开销已与交互帧率分开记录。
- 已发送：`01_overview`、`03_selected_detail`、`07_use_feedback` + `inventory_ui_demo.mp4`。

### 文件
- 工程/资产/数据：`godot-inventory-ui/`
- 文档：`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md`
- 截图：`docs/media/screenshots/`（12 张）
- 视频/GIF：`docs/media/inventory_ui_demo.mp4` / `.gif`
- 性能：`docs/media/fps.txt`

### 交接 / 未解决项
- **给 T-015（1:1 校正）**：参考图为约 4:3，本作做了 16:9 适配；建议优先量化面板边界、左右分区、装备槽尺寸/环半径、页签宽高、网格格子比例、标题与关闭钮位置。差异与依据见 `docs/TECH.md §8`、`docs/迭代记录.md`。
- **给 game-engineer**：如需稳定 60fps，可进一步做角标/锁/标签图集批处理、减少文字描边 draw call；当前 36–45fps 已覆盖 30fps 目标。
- **给 game-qa-lead**：按 README 跑 smoke；触屏双击不保证系统识别，稳妥链路是详情卡「使用/丢弃/出售」。
- **给 game-art-director**：请对原创视觉方向与 1:1 校正口径做最终确认。参考图未入库，全部素材原创。

Git 提交由 dispatcher 的 `git_publisher` 按 commit_paths（`godot-inventory-ui/` + `docs/task-plans/game-demos.md`）自动执行。
