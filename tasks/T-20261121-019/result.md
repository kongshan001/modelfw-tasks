# 格间牌战美术整改（T-018 follow-up）

- id: T-20261121-019
- status: done
- finished: 2026-11-21T18:24:11
- log: `~/.cc-connect/tasks/done/T-20261121-019/worker.log`

## Result

## T-20261121-019 完成：格间牌战美术整改（P0 + 优先 P1）

**结论先行：P0 主指标已落地。** 单位中位对比 **2/11 → 11/11 ≥3:1**；卡面名称对比 **1.83:1 → 10.20:1**、描述 **4.97:1 → 7.20:1**，悬停 0 裁切；高亮改为形状双编码；AI/胜利态文案与 HUD 去重完成；凤火/召唤时长按动作节奏收紧。`CARD_TACTICS_SMOKE_OK`（65 checks）、console 0 错误、真实 GPU 截图与 10.43s 视频均通过。**仍不足：`<1.5:1` 像素占比 2/11、系统字体未内置、未做 5 人盲测。**

### 改动文件（只改视觉/UI/VFX）

- `scripts/unit_view.gd`：队伍色基座环 + 4 方向 2px 队伍色外轮廓（将军 3px）+ 将军冠饰/双基座；亮琥珀/亮绿攻血徽章（22/24px，深色数字，z+100）；同行稳定 z；命中 0.03s 白闪 + 0.10s 红闪；20px 冲刺；三张过暗 CC0 图逐图提亮。
- `scripts/card_view.gd`：名称/规则区深色内衬；名称 12 / 类型 10 / 描述 10（≤16 字、2 行）；悬停 1.24；选中近白描边（提到卡框之上）；费用不足转红 + 卡面 72% 亮；`SHORT_DESC` 去掉关键词重复。
- `scripts/board_view.gd`：格面 +3.5 L*；去掉整行紫/橄榄，改上绯下金 3px 边线；移动青框+刻度、召唤金圈+“+”、法术虚线+符心、选中近白双环、攻击 4px 红环+4 箭头+24%+呼吸；绘制顺序 移动<召唤<法术<选中<攻击。
- `scripts/main.gd`：手牌基线 564→546；状态提示移到顶栏 y=62；顶栏单一回合状态机；删除右栏重复回合/底部 Seed/调试文案；日志 12px；AI 回合手牌 α0.60 + 不可点 + 按钮“对手行动中…”；FX 缩放/时长/并发；原创程序化命中闪光；伤害数字弹出/停留。
- `scripts/atlas_anim.gd`：新增 `frame_count()`。
- `tools/screenshot_card_tactics.gd`：5→11 张（新增 AI 回合、单位/召唤高亮、1280 原生悬停/高亮、不可出牌）；`tools/measure_artfix.py` 新增 before/after 量化。
- `README.md` / `docs/TECH.md` / `docs/迭代记录.md` / `CREDITS.md`：视觉/UI/VFX 参数、实测数据与剩余项。
- **未改** `battle_core.gd`、`battle_ai.gd`、`data/cards.json`、`export/`、T-016 的 `DEVELOPMENT.md`/`CROSS_ENGINE.md`/`PORTABLE_ASSETS.md`；`_action_delay` 仅调整 UI 播放节奏，不改 AI 决策。

### Before / after 关键数值（1920×1080，同 seed/同机位）

| 指标 | Before T-018 | After T-019 |
| --- | ---: | ---: |
| 单位中位对比 ≥3:1 | 2/11 | **11/11** |
| 单位 `<1.5:1` ≤10% | 0/11 | 2/11（剩余为原画黑描边/接触影/徽章深色数字） |
| 卡面名称对比 | 1.83:1 | **10.20:1** |
| 卡面描述对比 | 4.97:1 | **7.20:1** |
| 移动/攻击/选中格 ΔL* | +24.4 / 0.0 / +7.6 | +13.5 / **+7.8** / +39.5 |
| 凤火 / 召唤时长 | 1.58s / 1.08s | **1.10s / 0.60s** |
| 手牌悬停裁切 | 底部 16px | **0 像素** |

完整数据：`godot-card-tactics/docs/shots/artfix/metrics.txt`；对照图：`artfix/compare_{board,hand,highlight,attack,spell,win}_1920.png` 与 `_25pct.png`；25% 缩略：`docs/shots/thumb25/01..08.png`。

### 回归 / 验证

| 项目 | 结果 |
| --- | --- |
| 冒烟 | `checks=65` + `CARD_TACTICS_SMOKE_OK` |
| Headless 600 帧 | exit 0，console 0 ERROR |
| 真实 GPU 600 帧 | exit 0，console 无错误 |
| 截图 | `CARD_TACTICS_SHOTS_OK`：8×1920×1080 + 3×1280×720 |
| 视频 | 10.43s / 1280×720 / 30fps，MP4 2.0MB / GIF 2.2MB |
| FPS（Intel HD 6000，load 10–24） | idle avg **85.1** / action avg **51.2**（≥30）；load 25–52 时掉到 15–30，与 T-018 记录的负载影响一致 |

### 交付 / 媒体

- 已通过 `cc-connect send` 发送 3 张 before/after（棋盘、手牌、高亮）+ 1 个 MP4 到当前飞书会话。
- 新截图 06–11、`thumb25/`、`artfix/` 与 `measure_artfix.py` 已在项目内。
- `git_publisher` 按 task `commit_paths` 提交 `godot-card-tactics/` + `docs/task-plans/game-demos.md`（本任务未手动 commit/push）。

### 相对父任务新增

T-018 只做评审与证据；T-019 首次把 P0/P1 落到可运行视觉代码，新增 6 张交互/AI/原生截图、6 组 before/after 对照、8 张 25% 缩略、量化脚本与完整参数；规则/AI/卡池/数值与 CC0 原文件零改动。

### 仍需下一棒

- `game-art-director`：独立复评（重点 25% 缩略、AI/胜利态、命中帧、P0 次级 `<1.5:1` 指标）。
- `game-qa-lead`：65 冒烟 + 截图 + 录像 + 中等负载 FPS 回归。
- `game-engineer`：若外放必须满足 `<1.5:1` 全部 ≤10%，需原创单位美术或更激进去黑边方案，不建议继续整体提亮以免洗掉原画明度结构。
- 未完成：内置 OFL 字体、悬停详情面板（P0-2 可选）、P2 面板金线/切角、5 人盲测。
