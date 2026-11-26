# 格间牌战独立美术评审（T-013 follow-up）

- id: T-20261121-018
- status: done
- finished: 2026-11-21T16:16:54
- log: `~/.cc-connect/tasks/done/T-20261121-018/worker.log`

## Result

## T-20261121-018 完成：格间牌战独立美术评审

**结论先行：5.0/10（可玩 demo 档 5–6），Verdict = CONCERNS。** 内部 vertical slice 可玩性成立；按外放硬门槛 7.0 不通过——P0 未清前，作为公开 demo/商店页素材视同 REJECT。

### 关键证据（均为实测，非实现者自评）
- **单位/格面**：11 个单位中 **9 个**的中位对比 <3:1；灯笼狐、日石骑士 **52%** 像素 <1.5:1；单位无常驻阵营标记；100px 帧×1.22 对 88px 格溢出 34px；同行 z 序不稳定。
- **手牌**：类型/描述 8px（1280）/12px（1920）；名称亮斑 **1.62:1**、描述亮斑 **4.22:1**；悬停中卡底部超出屏幕 16px，状态提示被卡面遮住（只剩「放 凤火」）。
- **高亮层次**：青移动格整格染色（格面 ΔL* **+24.4**）压过 2.5px 红攻击环（格面 ΔL* **0.0**）；攻击/法术同半径仅靠色相；金色选中环与金色单位同色。
- **状态文案**：AI 行动过渡与胜利覆盖层期间，顶栏/右栏仍显示「你的回合」；4 处调试/演示文案进入玩家 UI。
- **VFX**：凤火火焰包围盒 1.87×1.05 格、总 1.58s，是 AI 动作间隔（0.68s）的 2.3 倍；召唤 1.08s vs 0.48s；命中红闪仅 0.06s。
- **合规**：CC0 LICENSE + 仓库/commit + 60 文件清单 + 商标边界齐全；未用 Duelyst 名称/Logo/官方素材品牌；扣分项为系统字体未随包分发、原创世界辨识度依赖借用资产。

### 交付物（已在 `commit_paths` 内）
- `docs/art-review/gridbound-art-review.md` — 结论/评分表/逐项证据/Top 5 gaps/P0–P2 可执行参数/8 项验收/风险/仍不足。
- `docs/art-review/gridbound/01_unit_value_separation.png`、`02_hand_legibility.png`、`03_highlight_vfx.png` — 3 张标注代表图（只用自有截图）。
- `docs/art-review/gridbound/support/` — 5 张原截图、4 张补拍、AI 回合证据、25% 缩略、补拍脚本与量化脚本（`measure_gridbound.py` 可复现上述数值）。
- `docs/task-plans/game-demos.md` — T-018 更新为 done + 结论，供 T-019 整改直接使用。

### 相对父任务新增（T-013 → T-018）
父任务只有 game-engineer，没有美术角色/评审。本次新增：3 个此前未拍的交互态（单位选中、召唤高亮、1280 原生悬停）、7 维评分与量化指标、外放硬门槛判定、P0–P2 参数与验收、合规核对；**未修改 `godot-card-tactics/` 代码/资产**（补拍在 `/tmp` 副本用公开 demo 接口完成）。评审全文与任务规划均已落盘；媒体已通过 `cc-connect send` 发送（3 张代表图 + 简短结论）。

### 边界说明
本任务 `commit_paths` 仅含 `docs/art-review/` 与任务规划；且 T-016 已提交同一项目 README/迭代记录，为避免跨任务冲突，未在原项目 docs 留未提交改动。项目 README/TECH/迭代记录的整改记录将由 T-019（美术整改，已按本 brief 计划）落地。
