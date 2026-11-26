# 沉淀「打击感」设计经验：浏漓顿挫与 Godot 实现参数

- id: T-20261125-006
- status: done
- finished: 2026-11-25T12:52:55
- log: `~/.cc-connect/tasks/done/T-20261125-006/worker.log`

## Result

T-20261125-006 完成。已用 `yt-dlp` 抽帧核对原视频（2026-10-31，2:58）：作者实际讲的是“对面反应 / 刀停一下 / 一声响”，加上《怪猎》0.2s 对照、《鬼泣》反例与杜甫“浏漓顿挫”类比；视频自述“演示为手绘，不代表任何游戏实际参数”。

**交付**
- `docs/game-feel-hit-impact-playbook.md`：结论先行 8 原则、9 层拆解、浏漓顿挫节奏模板、参数表、只狼/怪猎/影之刃零/鬼武者案例、Godot 映射、0–10 审计、来源与访问日期
- `docs/game-feel-hit-impact-playbook-交互版.html`：单文件无外部依赖；9 层开关、hitstop/震动/闪白/击退/音量滑杆、可播放实验台、9 维审计打分器 + 报告导出
- `docs/templates/hit-feel-audit.md`：逐招参数表、A/B 记录、P0–P2、签字页
- `docs/shots/hit-feel-playbook-{hero,lab,audit}.png` + `hit-feel-playbook-verification.json`

**关键核实**
- 怪猎 0.2s = 世界 13 帧 @60fps ≈ 0.217s（@Axelayer/Blue Stigma；3DM/GamesRadar 2024-11-05 可直接查；GU 8–9f@30、崛起 15f、荒野 0f），非官方数值。
- 只狼 0.2s 是**弹反窗口**（社区/game-file 分析，12f@60），不是 hitstop；文中已明确区分。
- 影之刃零 2026-10-29 发售，争议集中在轻武器/前期与身体受击反馈；鬼武者大锤音效=行李箱等道具录制（GAME Watch 2026-08-07，已直接访问）。
- 项目对照为静态代码审阅：changan 4.7（无音频）、dream-parry 3.9（无 hitstop/音频）、bullet-hell 3.6（弹幕不适合逐发 hitstop），未冒充实测。

**验证**：Playwright 无 console/page error、无外部请求、390px 无横向溢出；已 `cc-connect send` 发送 lab + audit 两张截图。未改游戏代码，视频/素材仅存 `/tmp`；git_publisher 待任务转 done 后按 commit_paths 发布。
