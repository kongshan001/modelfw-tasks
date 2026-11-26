# 复刻《迷雾北境 / Bad North》式极简实时战术防守 Demo

- id: T-20261124-001
- status: done
- finished: 2026-11-24T13:52:08
- log: `~/.cc-connect/tasks/done/T-20261124-001/worker.log`

## Result

已完成 T-20261124-001，代码、资产、文档与媒体均已落盘；飞书附件发送返回 `Message sent successfully`。

## 交付

- 项目：`godot-island-defense/`（Godot 4.6 / GL Compatibility / 1280×720 逻辑）
- 玩法：2 张原创岛（青崖岛 3 波、暮火湾 4 波）、盾卫/弓手/矛手克制三角、高差增伤、登陆艇波次、房屋 HP、永久死亡、暂停/倍速、中文 HUD、下一岛与重开
- 原创：全部模型/地形/UI/粒子为运行时程序化生成；无外部 3D/2D 素材、无第三方运行时库；未使用 Bad North 名称/角色/UI/商标
- 文档：`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md`、`docs/verification.txt`、`docs/fps.txt`、`docs/agency/T-20261124-001-report.md`
- 媒体：`docs/shots/01…09_1920x1080.png`（9 张）、`docs/mistbound_watch_demo.mp4`（4.6MB / 10.03s / 1920×1080 / 30fps）、`docs/mistbound_watch_demo.gif`（8.1MB）

## 关键参数

- 每队 4 人；盾卫 74HP/2.6m、弓手 34HP/15.5m、矛手 48HP/3.35m
- 克制：盾克弓 / 弓克矛 / 矛克盾，优势 ×1.8、劣势 ×0.62；高地 +20%、仰攻 −15%；盾卫/重盾挡箭 50%
- 房屋 150HP×3；全毁或全队阵亡失败；整队阵亡本岛不复活
- 布防 20s、波间 8s、每艇 ≤5 人、登陆艇 3.1s 靠岸
- 相机正交，WASD/中键平移、滚轮缩放、Q/E 旋转；输入按 `final_transform` 归一化到 1280 逻辑空间
- 波次：岛 1 `5 / 7 / 11` 敌；岛 2 `6 / 8 / 12 / 17` 敌（含潮汐首领）

## 自测结果（真实输出）

| 项目 | 结果 |
| --- | --- |
| `godot --headless --quit-after 600` | exit 0，stderr 0 字节 |
| `godot --resolution 1280x720 --quit-after 600` | 真实 GPU，exit 0，stderr 0 字节 |
| `tools/smoke_island_defense.gd` | **81 checks / 0 failures**，末行 `ISLAND_DEFENSE_SMOKE_OK` |
| `tools/probe_input_island_defense.gd`（1280×720） | **15 checks / 0 failures**，末行 `ISLAND_DEFENSE_INPUT_OK` |
| `tools/probe_fps_island_defense.gd` | Intel HD 6000：**1280×720 43.9 fps / 1920×1080 31.4 fps**（600 帧平均） |
| 截图 / 录像 | 9 张 1920×1080；301 帧/10s；工具 stderr 0 字节 |

原始日志在 `docs/verification.txt`，FPS 在 `docs/fps.txt`。

## 媒体发送

已发送 3 张 1920×1080 截图（布防 / 克制接战 / 房屋受击）+ 1 个 MP4 到任务飞书会话。

## 已知风险

- 本机系统窗口把请求的 1920×1080 限制为 1440×762；1080p 截图/视频是 SubViewport 真实渲染。1280×720 真实窗口输入全通过；1440 非 16:9 窗口的合成鼠标测试对最顶部暂停按钮有 1 项落点偏移（真实 1280 点击、Space 暂停、暂停面板继续均通过），已记录在 TECH/迭代记录。
- 系统 CJK 字体依赖平台；发布建议内置 OFL 字体。
- 无音频/存档/手柄；远程无视线遮挡；属于刻意的 vertical slice 取舍。

未修改其他项目。`git_publisher` 可按 task 的 `commit_paths`（`godot-island-defense/` + `docs/task-plans/game-demos.md`）提交。
