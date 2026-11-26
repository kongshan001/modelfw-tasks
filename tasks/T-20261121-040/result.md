# 续跑 Godot 程序化地图调研（T-020 重试）

- id: T-20261121-040
- status: done
- finished: 2026-11-22T15:07:31
- log: `~/.cc-connect/tasks/done/T-20261121-040/worker.log`

## Result

**完成。** 我在 T-020 失败前已写入磁盘的正文和 HTML 基础上补完交付与复核，并把产物提交到 Git：提交 `3bcf49e` 已推送到 `origin/feat/ai-slice`（另有前置提交 `6795aa6`、`27a8c14`）。

## 交付物

| 文件 | 状态 | 说明 |
| --- | --- | --- |
| `docs/godot-procgen-survey.md`（62 KB） | ✅ 完成 | 12 种方案对比、Godot 4.6 能力速查、GL Compatibility 限制、案例核实、与仓库现状（含 `godot-flowfield/`）对照、A/B/C 复刻 brief、来源表 URL/访问日期 |
| `docs/godot-procgen-survey-交互版.html`（114 KB） | ✅ 完成 | 单文件、无外部依赖，复用既有讲义设计系统；3 个可交互演示：CA 洞穴、BSP 房间+走廊、噪声生物群系+Poisson+河流 |
| `docs/shots/godot-procgen-survey-{ca,bsp,biomes,hero}.png` | ✅ 完成 | Chrome 150 headless 实测截图 |
| `docs/task-plans/research-docs.md` | ✅ 更新 | T-040 标为 done，并写明产出与结论；T-020 标为“failed → 产物由 T-040 补完” |
| 飞书媒体 | ✅ 已发送 | `cc-connect send -p important-demo` 发送 CA、生物群系 2 张截图，命令返回 “Message sent successfully” |

## 相对父任务（T-020）新增

1. **交付件补齐**：父任务已完成正文和 HTML，但缺少截图、飞书发送和 Git 提交；本轮补齐了 4 张截图、媒体发送与 Git 发布。
2. **交互演示实测**：Chrome 150 headless 打开页面，3 个演示自动生成，**0 console error / pageerror**；CA 的连通块为 1、BSP 的 21/21 房间可达、噪声地图生成 5 条河流和 7 个 POI。
3. **案例复核修正 7 项**：
   - Cassette Beasts 原技术博客链接已 404，改用 Wayback 存档核实 16×8×32×32、GridMap、手工过渡、chunk 流式加载；
   - Dome Keeper 删除未证实的“迷宫图/天然洞穴”和 3.5.1/GodotSteam 细节，保留 RPS 确认的 Godot 3→4 与地图生成改进；
   - Lumencraft 补充 Steam 商店页的 “procedurally generated maps/levels” 证据；
   - Brotato 补充 teemo.dev 对 Godot 3.5、20 波固定竞技场的拆解；
   - Road to Vostok 改为“9 张地图/3 区域已确认，手工程度为推断”；
   - ΔV 从“是程序化”改为“未证实”，不再计入程序化案例；
   - loothammer 从“无许可证”改为“README 声明 MIT（无 LICENSE 文件）”。
4. **补充 `godot-flowfield/` 对照**：父任务遗漏了这项；已明确其定位是寻路/流场移动层，不能当作地图生成，T-021 只需 AStarGrid2D/BFS 做连通验证，避免重复建设。
5. **新增 §7.4 复核记录**：包含交互演示实测数据、案例修正表、链接复核清单、微基准统计方式说明。

## T-021 Brief（可直接开工）

- **A（先做）**：BSP 地牢 + TileSet Terrain 自动过渡；64×48 格、32 px、固定 seed、BFS 100 seeds 100% 可达、生成 ≤50 ms、1280×720 ≥30 FPS。
- **B（第二）**：FastNoiseLite 三通道 + 岛屿遮罩 + Voronoi + 河流 + Poisson；96×64 格、≤100 ms、切视图不重算。
- **C（可选）**：CA 洞穴 + BSP 锚点 + 已有 `godot-wfc` 局部细节；不建议重写 WFC。

## 边界与未完成项

- §2.4 微基准中位数沿用 T-020 的 20 次采样数据；本轮只复核了本机 Godot `4.6.stable.official.89cea1439` 版本一致，**没有重跑全部基准**，已在 §7.4 明示；T-021 验收时应按同一脚本复测 median + P95。
- Steam 公告页正文本次未取到，Dome Keeper 的程序化结论以 RPS 原文为准；所有推断/未证实处均已在正文标注。
- 只改文档与截图，未改任何游戏代码；未复制商业游戏素材。
