# 走路动画独立复评（Art Director）

- id: T-20261121-003
- status: done
- finished: 2026-11-21T07:54:38
- log: `~/.cc-connect/tasks/done/T-20261121-003/worker.log`

## Result

**T-20261121-003 完成。结论：REJECT（walk 美术，公开门），R2-P0-2 技术子项 PASS；整体 build 仍 REJECT（BUG-01/02/04/10，非本任务）。**

**独立复测（不沿用 QA/实现者主观结论）**
- 支撑脚：5 个 stance 窗底行靴 x 区间恒定 **0.00px**（A 307–324 / B 316–334），独立复现 QA 的 0.00px。
- 脚掌滚动 **−15°→0°→+22°**；膝内角 **151.3°**（无过伸）；无断踝；镜像数值 0.0000 / IoU 1.0000（专用镜像图损坏，已列为 P2）。
- **步幅仅 9–10px = 3.0%H**（摆动抬脚 22px，抬/步=2.2）；25% 下腿位移 2.4px，**步态不可读**（硬门 fail）。
- 刀：刀身 **90°→57.5°（Δ32.5°）**，刀尖行程 **91px=28.6%H**；25% 时刀尖 23px vs 腿 2.4px → 主导运动是“挥刀”。
- 前视摆动脚平面内倾斜 **18.9°**；端点鞋底 **1px@100%** 悬浮；2s GIF f60→f1 循环缝 diff 11.4 vs 相邻中位 4.3（2.6×）。
- walk 子项加权 **6.2/10**（公开门槛 7.0）：支撑/滚动 9+8，动作可读 3.5，手臂/道具 4.5，镜像证据 7。

**交付**
- `docs/art-review/paperdoll-walk-review.md`（证据、分数、P1-W1/W2 + P2-W1..W4、按负责人 brief、可复现命令与通过线）
- `docs/art-review/paperdoll-walk/walk_keys_review.png`、`walk_context_review.png`、`walk_measurements.json`
- `docs/task-plans/game-demos.md` 已更新 T-003 为 done
- 未改任何游戏代码/资产

**媒体已发飞书**：`walk_keys_review.png`、`walk_context_review.png`、`walk_side_2s_qa.mp4`（3 个）。

**下一轮最短路径**：策划拍板 walk 身份 → 展示用根位移+地面滚动（步长 48–64px@100%）/ 镜内用玩具兵踏步（渲染落点差 16–20px、抬脚 18–24px、膝屈 40–50°）→ 持剑臂收至 ±8°、刀尖 ≤25px → 前视 pitch×0.4、端点 ≤1px、整数周期循环 → 3 人 25% 盲测 + 100% 动作身份 → QA 8/8 与回归 → 美术复评。
