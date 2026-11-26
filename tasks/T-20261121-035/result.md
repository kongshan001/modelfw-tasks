# 玩法创新方案红队评审（T-034 follow-up）

- id: T-20261121-035
- status: done
- finished: 2026-11-21T22:38:14
- log: `~/.cc-connect/tasks/done/T-20261121-035/worker.log`

## Result

T-20261121-035 完成。结论先行：**需修复，不放行 L1**。方法骨架可用，但 top 3 的“可感知差异 / 可复现分数 / 可证伪验证”没有被证据支撑。

| ID | 红队 verdict | 核心理由 |
| --- | --- | --- |
| **A1 地形即手牌** | **KEEP（条件式）** | 核心动词“铺地形”真实，9×5 棋盘/远程视线可复用；但 Faeria delta、AI 对草丛/高地的使用、对照 playtest 未答 |
| **B2 背包即护甲** | **ITERATE（先 L0）** | 俯视 2D 的“背包格→身体受击体积”是全新系统；“复用 hitscan”不准确；背包打开时世界暂停 |
| **C1 灯是武器** | **KILL（作为 top 3 创新；保留为 P1 深化）** | 现有代码已有 Q 灯破、3 盏街灯、Boss 二阶段熄灯；“新动词”不新 |

**最硬的证据（均可复现）**

- **C1 与代码冲突**：`player.gd:583 try_lamp_break()`；`main.gd:838 extinguish_duration()` 由街灯数计算 Boss 黑暗；`world.gd:942 set_street_lamp()`。现有 build 已实现“灯=攻击 + 灯数改 Boss 战”，brief 仍把“举/掷/灭灯”写成 N4 新动词。
- **F 分与工期矛盾**：A1 写 3–5 天却给 F4；B2/C1 写 5–7 天却给 F3（锚点 F3=1–3 个月）。若按锚点重算，A1 可能 20 分，B2/C1 可能 20–21 分，“无 ≥20 / 全 fast track”不稳。
- **B2 技术前提错**：敌方来弹是 projectile（`enemy_bullet.gd:41`），不是 hitscan；`backpack_panel.gd:54` 打开背包即暂停世界，受击高亮无法实时发生；玩家碰撞是半径 11 的圆（`player.gd:51-53`），6×4 格没有身体映射。
- **A1 AI 缺口**：L1 只写“绕火墙”一条规则；草丛/高地没有 AI 规则，“地形对双方生效”无法验证。
- **评分规则未执行**：§1.3 要求“每个分数指向证据 / 未 playtest 标待实测”，30 行表只有风险列，0 个“待实测”标记；30 行按家族合并约 23 个，C5/C8/C9/C10、B6/B10、B1/B9、A7/A8 是变体。
- **fast track 未交付**：要求 10 秒演示，实际只有 SVG 评分图；B2/C1 的 clarity=3（“要试一局”）与“10 秒看懂”冲突。
- **Playtest 单臂**：无 vanilla 对照；H1“至少一次”太弱；kill 要等 2 次迭代，L1 只有 3–7 天。

**交付**

- `docs/design/gameplay-innovation-red-team.md`（652 行：结论 → P0/P1/P2 问题清单 → 方法论攻击 → top 3 对抗评审 → seeds 抽查 → 下一轮问题 → 未覆盖范围 → 对 T-034 验收报告的逐条质疑 → 可复现证据附录）。
- `docs/design/gameplay-innovation-red-team.png`（1600×1000 判定卡，含 verdict/证据行号/未覆盖声明）。
- `docs/task-plans/game-demos.md` 的 T-035 已标 done + 产出。
- Git：`1ae4103`（feat/ai-slice），只提交 `docs/design/` 与 `docs/task-plans/game-demos.md`。
- 已用 `cc-connect send` 发送判定卡（修正行号版）。

**相对父任务新增**：不是复述 T-034，而是给出可执行的否决/条件：C1 降级、B2 先 L0、A1 条件式 KEEP；新增“F 分口径重算、第二评分者、10 秒灰盒、within-subject A/B、家族去重、性能/无障碍协议”等下一轮必答项。

**未覆盖**：未跑 L0/L1、未做真人 playtest、未做 Intel HD 6000 实测、未做系统 prior-art/法律/商标检索、未做视觉与无障碍测试；外部作品只做机制级对照（Faeria 的 app ID/开发者/发售日已用 Steam store API 核对）。
