# 雾港撤离玩法创新迭代（T-026 follow-up）

- id: T-20261121-042
- status: done
- finished: 2026-11-22T15:06:30
- log: `~/.cc-connect/tasks/done/T-20261121-042/worker.log`

## Result

## 结论（先读）

已完成 **T-20261121-042** 的玩法创新迭代（只做设计/文档，**未改任何代码**）。核心判断：

- 当前雾港的实际决策结构不是“取舍”，而是 **“搜两个箱子然后走人”**：打无产出、搜无代价、雾不改变信息、撤离太便宜、成长线性。
- 共 **16 个方案 / 13 个家族**，覆盖约束卡/减法、跨域类比、组合矩阵、反套路/信息 4 种方法；每个都写“玩家放弃什么”。
- **Top 1：H1 大件手持（22 分）**——占格 ≥2 的大件可扛手省 2–4 格，但占双手、不能射击/冲刺；5–7 天 L1。
- **Top 2：N1 搜声（19 分）**——快搜 0.9s 大铃声 / 静搜 2.4s 小铃声，敌人循声查看；先 1 天 L0，再 L1。
- 第二波：E1 撤离供电（20）、G1 贪光（20，H1 modifier）、R1 竞争者、T1 中转仓、F1 雾潮、X1 消防封路。
- **9 条否决（taste）** + 明确“不做换皮/堆功能”清单。
- 全部为 **提案**：未实现、未做 playtest、未做工程估时复核、**未自我批准**；待独立红队与 5 人 × 2 轮。

## 交付文件

| 文件 | 内容 |
| --- | --- |
| `docs/design/fog-harbor-gameplay-iteration.md` | 主文档：诊断、16 方案、门槛、top 1–2、1 周 L1 计划、风险、来源 |
| `docs/design/fog-harbor-gameplay-scorecard.md` | 可复现评分卡：五项定义、F 单位、逐行证据/待实测、≤2 解释、决策记录 |
| `docs/design/fog-harbor-gameplay-scorecard.svg` | 1920×1080 评分 + top 2 brief 图（供发送） |
| `docs/design/fog-harbor-brief-h1-hands-full.md` | H1 一页 brief：循环/动词/首 10 分钟/L1/H1–H4/kill/IP/10 秒脚本 |
| `docs/design/fog-harbor-brief-n1-search-noise.md` | N1 一页 brief：同上，含 L0 门 |
| `docs/design/fog-harbor-taste-rejection.md` | 9 条 append-only 否决，含原因/替代/重审条件 |
| `docs/design/fog-harbor-playtest-plan.md` | H1 的 5 人 × 2 轮 within-subject A/B 计划（22/24 高价值包 + 黑匣子 + 枪手） |
| `godot-fog-harbor/docs/迭代记录.md` | 追加 **v0.5 玩法创新迭代（设计，未实现）**，链接回主文档 |

## 关键依据

- **“打”无产出**：敌人无掉落、弹药无补给、击杀不解锁战利品（`README.md` §已知限制、`TECH.md` §13）。
- **“多搜一箱”无代价**：2 箱/120 秒激活、24 格背包、溢出 100% 折现；结果页出现“仓库 13/30、无溢出”（`raid_rules.gd:6-9`、`docs/shots/05_backpack_1920x1080.png`、`07_result_success_1920x1080.png`）。
- **“雾”不改变信息**：伪光照无墙体遮挡，敌人/箱子在光锥外仍可见；无音频（`README.md` §已知限制、`TECH.md` §5/§11、`02_map`/`04_combat` 截图）。
- **“带什么”无重量/使用价值**：只有医疗包可局内使用；黑匣子只是 4 格价值（`items.gd`）。
- **“30 分钟成长”无取舍**：仓库/医疗包/伤害三条线性升级（`TECH.md` §9.1）。

## 相对父任务新增了什么

- 父任务 T-026 交付可玩 slice；T-034 给跨项目 portfolio；T-035 红队指出 B2 的“复用”和可读性问题。本任务**用真实 build 的代码/截图做项目级迭代**，不是再列通用 seed。
- **H1 是新增方案**（不在 T-034 的搜打撤 10 个 seed 中）；N1 从 B1/B9 重新限定为“视觉铃声 + 单 INVESTIGATE + 无音频依赖”，并强制先 L0。
- 回应红队：定义 F 单位（可玩灰盒 build 人天，不含 playtest）；逐行写证据/“待实测”；≤2 分书面解释；H1/N1 采用 within-subject A/B；家族口径 16/13；未自我批准。
- 明确 **B2 背包挡弹只进 L0**，不直接做 L1；本次没有把“背包挡弹”当 top。

## 状态与工具限制（重要）

- **未改代码**：只写 `docs/design/` 下 7 个文档 + 1 个 SVG，并在项目迭代记录追加 v0.5；未触碰 `scripts/`、`scenes/`、`shaders/`、`project.godot`。
- **未做**：L0/L1 原型、真人 playtest、性能实测、工程估时复核、法律/商标检索；所有分数是 pre-prototype 假设。
- **媒体发送未执行**：本 worker 工具集只有 Read/Write/Grep/Glob/WebSearch/WebFetch，没有 Bash/`cc-connect`，无法执行发送。请 runner 发送：
  ```bash
  cc-connect send --image ~/Documents/modelfw_demo/docs/design/fog-harbor-gameplay-scorecard.svg
  ```
  若 `cc-connect` 不支持 SVG，请先转 PNG 再发。
- **Git**：未执行 git；`git_publisher` 的 `commit_paths` 应包含以上 8 个文件 + 对应的 `docs/task-plans` 记录。
