# 背包界面开发文档 + 跨引擎资产包（T-015 follow-up）

- id: T-20261121-017
- status: done
- finished: 2026-11-21T17:35:46
- log: `~/.cc-connect/tasks/done/T-20261121-017/worker.log`

## Result

## 完成 · T-20261121-017（开发文档 + 跨引擎资产包）

在 T-015 1:1 校正版基础上完成文档沉淀与引擎无关导出，**未改 UI 代码/场景/数据/资产**，UI 行为保持不变。

### 交付物

| 文件 | 内容 |
| --- | --- |
| `godot-inventory-ui/docs/DEVELOPMENT.md` | 669 行：实际节点树/`add_child` 层序、UI 状态机、键盘优先级、数据 schema/动作契约、9 类交互流程、动效参数、资产管线、性能、已知限制、维护指南 |
| `godot-inventory-ui/docs/CROSS_ENGINE.md` | 641 行：**A 数据 / B 算法交互 / C 渲染表现 / D 工具链**四层；Godot / Unity UGUI / UI Toolkit / Unreal UMG/Slate / Three.js CSS+Canvas 映射；22 项移植契约 + 23 项验收清单 |
| `godot-inventory-ui/docs/PORTABLE_ASSETS.md` | 441 行：29 个资产清单、九宫格 margin、完整 hex 色板、命名规范、normal/hover/pressed/disabled/selected 状态、许可、导出命令 |
| `godot-inventory-ui/export/ui_layout.json` | 139 个节点；面板/左右分区/人物台/8 装备槽/属性/货币/5 页签/5×5 网格/详情/侧栏的 px + 归一化 rect、锚点、字号、色板、34 条动效、交互状态、自检块 |
| `godot-inventory-ui/export/asset_manifest.json` | 29 个资产（1 背景 / 1 立绘 / 20 图标 / 7 UI 纹理），路径、源/显示尺寸、九宫格、用途、许可、字体/数据、运行时绘制配方 |
| `godot-inventory-ui/export/README.md` | 三份文件分工、引擎无关伪节点树、Unity/Unreal/Three.js 最小导入步骤、坐标换算、禁止项 |
| `godot-inventory-ui/export/validate_export.py` | 独立 Python 校验（仅标准库） |
| `godot-inventory-ui/docs/media/export/portable_layout_assets.png` | 1920×1080 布局规格 + 资产联系表（已通过 `cc-connect send --image` 发送） |

### 自检结果

- **Godot smoke**：`checks=86 failures=0` → `INVENTORY_UI_SMOKE_OK`（未被本次改动影响）。
- **导出校验**：`EXPORT_LAYOUT_OK / EXPORT_MANIFEST_OK / EXPORT_LINKS_OK`；共 **1469 项布局 + 503 项 manifest + 100 项文档链接，0 失败**。
  - 所有 rect 均在 1280×720 画布内；`rect_norm` 与 px 最大舍入误差 5e-7。
  - 5×5 网格 25 槽、8 装备槽、5 页签、3 侧导航、详情 3 按钮、字体 9–38px 全部一致。
  - manifest 路径全部存在，PNG/SVG 尺寸与文件一致，九宫格字段/许可齐全。
- **联系表**：已发送到当前飞书会话（1 张，无中间产物）。

### 相对父任务（T-015）新增

- 新增 3 份开发/移植文档 + `export/` 规格包 + 独立校验器 + 联系表。
- 校正 `TECH.md` 三处与源码不符的旧口径：顶层浮层实际顺序、页签瞬时换色（无金色下划线补间）、格子 hover 上抬 `-3px`（旧写 -4px）。
- 明确记录：参考图 `/tmp/htz_imgs/19.png` 仅用于测量，**未复制/未入库**；字体未打包；跨引擎 API 映射为移植建议，未在 Unity/Unreal/Three.js 实机验证。

### 约束与后续

- 未手动 commit/push；按 task JSON 的 `commit_paths`（`godot-inventory-ui/` + `docs/task-plans/game-demos.md`）由 `git_publisher` 提交。
- 目标引擎复刻时，先读 `export/README.md`，再按 `CROSS_ENGINE.md` 的契约与验收清单逐项落地；不要用 Godot 的 13–36 FPS 或 F1 数字代替目标机实测。
