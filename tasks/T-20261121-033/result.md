# 调研 · 玩法创新方法与案例库（Game Designer 能力建设）

- id: T-20261121-033
- status: done
- finished: 2026-11-21T21:03:23
- log: `~/.cc-connect/tasks/done/T-20261121-033/worker.log`

## Result

已完成 T-20261121-033。

**交付**
- `docs/design/gameplay-innovation-research.md`：结论先行 + 7 类方法工具箱 + 10 个案例拆解 + 五项评分定义 + kill criteria + 原型分级 + playtest 清单 + 反模式 + 24 个 idea seeds + 3 个一页 brief + 49 条来源（URL/访问日期）。
- `docs/design/gameplay-innovation-交互版.html`：单文件、无外部依赖；含约束卡随机器、五项评分器（带 fast-track 规则）、可筛选案例卡。
- `docs/shots/`：`gameplay-innovation-hero.png`、`gameplay-innovation-lab.png`、`gameplay-innovation-cases.png`。

**核心结论**
- 玩法创新是可重复流程：20+ 发散 → 五项评分 → L0/L1 原型 → 5 人 playtest → kill/iterate；不是换皮或堆功能。
- 案例覆盖组合、规则对象化、知识进度、叙事循环、元叙事、减法、信息透明、流程道德、社交配额等类型；每例都写了“为什么成立”和“失败/不可迁移”。
- Top 3：卡牌战棋 **A1 地形即手牌**、搜打撤 **B2 背包即护甲**、3D 动作 **C1 灯是武器**；均复用现有系统，标注了 IP/风险与 kill 条件。

**验证**
- 内嵌 JS 已通过 `node --check`；HTML 无外部 script/link/img 资源；Chrome headless 渲染并截图成功。
- 已发 2 张截图到飞书（hero + lab；lab 为加入 fast-track 后的修正版）。

**Git**
- `commit_paths` 已收窄为上述 5 个产出文件 + `docs/task-plans/research-docs.md`，避免带入无关截图；`git_publisher` daemon 正在运行，任务归档后会按 commit_paths 自动 commit/push（worker 内未直接提交）。
- 案例事实来自公开来源（Steam/采访/报道，访问日期 2026-11-21）；评分为相对当前团队的粗评分，不是作品质量排名。
