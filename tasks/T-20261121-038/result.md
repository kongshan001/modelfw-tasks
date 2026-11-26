# 拆解「挑战极限，一局搞定，你能顶住几波进攻」并给复刻 brief

- id: T-20261121-038
- status: done
- finished: 2026-11-22T13:49:46
- log: `~/.cc-connect/tasks/done/T-20261121-038/worker.log`

## Result

已完成 T-20261121-038，只做调研/brief，未改游戏代码。

**识别**：短链实为《奔奔王国》来源账号（疑似官方）2026-09-28 发布的 **182 秒竖屏宣传片**。游戏是《Kingshot》国内版（点点互动/Century Games），定位“塔防 + 模拟经营 + SLG”。视频是多场景广告创意（沙漠峡谷/绿色城堡/世界地图，底部有“广告创意仅供参考”声明），**不是完整连续实机**；页面正式标题与任务标题不同，报告已说明。

**玩法**：领主自由走位 + 自动攻击，波间在固定建造位建塔/修墙，战斗期引怪进塔、集火精英。公开来源显示：开局约 **3 波、几分钟**后转城建/SLG；另有 **20 波**联盟守城活动（连续两波失败即止）。广告把这段压缩成“你能顶住几波”。

**交付**：
- `docs/wave-defense-teardown.md`（582 行：来源证据链、事实/推断/未知、机制表、波次/难度、体验与表现、Godot brief、验收、IP 边界、来源 URL/访问日期）
- `docs/shots/wave-defense-loop.svg/.png`、`docs/shots/wave-defense-slice-layout.svg/.png`（原创示意图，非游戏素材）
- `docs/task-plans/research-docs.md` 记录已更新

**Brief**：Godot 4.6 GL Compatibility；单场地 8 波；5 种敌人（含 Boss）；2 种塔；塔型二选一 + 2 次三选一；失败/重开/分数；1280×720/1920×1080；Intel 30fps+；含 MVP/不做项/验收/playtest/kill criteria。

未确认：皇冠计数语义、视频准确波数/失败条件、广告是实机录制还是预渲染。2 张示意图已发飞书；`git_publisher` 将按 `commit_paths` 收尾提交。
