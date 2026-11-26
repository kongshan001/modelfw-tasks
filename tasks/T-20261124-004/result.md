# 复刻 GPT-6 + Hyper3D 3D 小游戏（AI 资产管线）

- id: T-20261124-004
- status: done
- finished: 2026-11-24T22:34:05
- log: `~/.cc-connect/tasks/done/T-20261124-004/worker.log`

## Result

**T-20261124-004 已完成。** 参考视频实际是**第三人称单圈卡丁车竞速**；已交付原创可玩版《风车原野 · 青岚杯》，并通过 headless、真实 GPU、整圈自动驾驶和 1080p 截图验收。

## 交付物

- 工程：`godot-ai-3d-game/`
- 核心代码：`scripts/race_world.gd`、`track.gd`、`race_kart.gd`、`kart_visual.gd`、`hud.gd`、`shaders/ground.gdshader`
- 工具：
  - `tools/smoke_ai_3d_game.gd`
  - `tools/screenshot_race.gd`
  - `tools/perf_ai_3d_game.gd`
  - `tools/playtest_autopilot.gd`
  - `tools/capture_race_video.gd`
- 文档：`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md`、`assets/ai/README.md`
- 截图：`docs/shots/01_start_grid.png` … `06_finish_win.png`（6 张，均为 **1920×1080**）
- 视频：`docs/media/qinglan_cup_10s.mp4`（1920×1080 / 30fps / **10.000s** / 5.1MB）
- 任务计划：`docs/task-plans/game-demos.md` 中 T-20261124-004 已标 `done`

## 关键参数

| 项 | 值 |
| --- | --- |
| 引擎/渲染 | Godot 4.6，GL Compatibility |
| 逻辑/截图 | 1280×720 设计，HUD 自动缩放；截图 1920×1080 |
| 赛道 | 闭合 Catmull-Rom，192 采样，**328.5m**；1 圈制；起跑格在线后 6m |
| 完赛目标 | **334.5m** |
| 车辆 | 玩家 + 2 AI；玩家 24 m/s，boost 31 m/s；AI 22.4 / 23.2 m/s |
| 交互 | 3 个发光加速带（1.45s boost，3.4s 冷却） |
| 相机 | 追尾 7.2m / 高 2.65m；平滑朝向 + 固定距离支架 |
| 驾驶员 | CC0/CC-BY Fox，缩放 0.0078，动画 `Run` |
| 状态机 | `COUNTDOWN → RACING ⇄ PAUSED → FINISHED` |

## 自测输出

- headless 启动：`godot --headless --path godot-ai-3d-game --quit-after 600` → exit 0，**无 SCRIPT ERROR / WARNING**
- Smoke：
  - `AI_3D_GAME_SMOKE_OK checks=53`
  - 覆盖 Fox/AnimationPlayer 加载、真实输入移动/转向、护栏约束、AI 移动、加速带计数/冷却、暂停计时冻结、胜利、重开、AI 先冲线导致第 3 名失败
- 整圈自动驾驶：`AUTOPILOT_PLAYTEST_OK`
  - `13.46s`，第 1 名，3 次加速带，玩家 334.6m / AI 275.3 / 282.0m
- 1080p 真实 GPU 性能（vsync 关）：
  - 平均 **65.49 FPS**，中位 64.00，P95 101.54，最低瞬时 **46.87**
- 720p：平均 **74.91 FPS**，最低瞬时 **42.31**
- 截图：`RACE_SHOTS_OK count=6 fps=60`，无脚本错误
- 真实 GPU 启动：`godot --path godot-ai-3d-game --resolution 1280x720 --quit-after 600` → exit 0，**无 SCRIPT ERROR**
- 视频：380 帧 / 19.00s 源，冲线第 334 帧；成片 10.000s；无脚本错误

## 媒体发送

已通过 `cc-connect send` 发送成功，附件为：
- `01_start_grid.png`
- `03_boost_pad.png`
- `06_finish_win.png`
- `qinglan_cup_10s.mp4`

## AI 资产管线与风险

- 视频工作流确认：GPT-6/Codex 负责代码/方案，Hyper3D Rodin MCP 负责图生 3D 车与场景。
- 本机无 Hyper3D 访问；**允许的 Tripo key 来源（shell env / teamai secret）为空**，因此未提交 Tripo 任务，**credits 消耗 0，余额保持 225**。
- 机器上存在 Tripo CLI 的本地配置，但按“key 只从 env/team secret 读取”的约束，未读取、未使用。该事实已写入 TECH。
- 按任务允许的降级路径：CC0/CC-BY Fox 驾驶员 + 全程序化卡丁车/赛道/场景/UI；与 Hyper3D 纹理资产相比细节密度较低，已在文档中明确。
- 无音效/手柄/触屏；玩家与 AI 无硬碰撞；依赖系统 CJK 字体。
- 视频为真实 GPU 整圈帧源加速到 10s（约 1.9×）；录制时将 HUD FPS 隐藏，因为逐帧 PNG 回读会让 Engine FPS 掉到个位数，真实性能由 perf 工具记录。
- 未自行 git commit；按 `commit_paths` 交给 `git_publisher`。
