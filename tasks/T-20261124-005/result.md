# 雾效 Demo 追加角色与动态驱散（T-002 follow-up）

- id: T-20261124-005
- status: done
- finished: 2026-11-24T23:30:04
- log: `~/.cc-connect/tasks/done/T-20261124-005/worker.log`

## Result

已完成 T-20261124-005：`godot-fog-atmosphere/` 已加入可操控 CC0 低模角色与动态雾驱散，自测全绿，截图/视频已发飞书。

## 1. 改动文件清单

**新增**
- `assets/models/kaykit/Rogue.glb` + `Rogue.glb.import`（CC0 KayKit，内嵌贴图）
- `scripts/player_controller.gd`（第三人称角色/动画/贴地/碰撞/回退）
- `scripts/fog_interaction.gd`（清除量、近身雾墙、雾粒子、雾浪/足迹、F1 调试）
- `shaders/fog_layer.gdshader`（水平雾层 + 世界坐标局部清雾遮罩）
- `tools/smoke_fog_interaction.gd`（79 项）
- `tools/screenshot_fog_interaction.gd`、`tools/probe_fps_interaction.gd`、`tools/capture_fog_interaction.gd`
- `docs/shots/09..16_*_1920x1080.png`（8 张）
- `docs/fog_interaction_demo.mp4` / `.gif`、`docs/fps_interaction.txt`
- `docs/agency/T-20261124-005.md`

**修改**
- `scripts/main.gd`、`camera_rig.gd`、`fog_system.gd`、`world_builder.gd`、`hud.gd`
- `tools/smoke_fog.gd`（相机重置断言按第三人称默认更新，59→60 项，其余不回归）
- `project.godot`、`.gitignore`、`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md`、`docs/verification.txt`
- `docs/task-plans/game-demos.md`（T-005 产出/结论）
- 未改其他项目。

## 2. 关键参数

| 项 | 值 |
| --- | --- |
| 角色 | KayKit Rogue（CC0），scale **0.74**（≈1.73m）；武器/披风 7 网格隐藏 |
| 动画 | **Idle / Walking_A / Running_A**（blend 0.20，speed_scale 0.6–1.45） |
| 移动 / 奔跑 | 2.0 / 4.6 m/s；WASD/方向键/左摇杆；Shift/A 奔跑 |
| 视角 | 第三人称 **yaw 26° / pitch 20° / 7.2m**；V 切自由相机 **26°/36°/15.5m** |
| 相机 | 鼠标左键/右摇杆环绕；滚轮 3.5–12m；2D 圆避障 + 地形抬升 |
| 出生/边界 | (1.5, 18.5) 贴地；边界 33m；池岸水外 0.55m；树干/石柱/灯笼圆推离 |
| 清雾 | 半径 **4.5m**（1.5–10）、强度 **0.85**（0–1）、恢复 **1.6s**（0.6–4） |
| 清雾节奏 | 上升 0.28s；停止延迟 0.35s；近身基础柔化 35% |
| 近身雾团/粒子 | 8 / 44（低 4 / 22）；雾浪 16 / 足迹 7（低 8 / 4） |
| 公式 | `factor = 1 - max(0.35*core_near, strength*amount*core)`；`core` 在 0.55r–1.55r 平滑淡出 |

## 3. 自测输出（真实）

- `--headless --quit-after 600`：退出 0，**0 ERROR**。
- `smoke_fog.gd`：**checks=60 failures=0**，`FOG_SMOKE_OK`。
- `smoke_fog_interaction.gd`：**checks=79 failures=0**，`FOG_INTERACTION_SMOKE_OK`。
  - 角色加载/动画/移动/奔跑；玩家处雾量 **15%** vs 20m 外 **100%**；雾片近距 alpha 0.15/远距 1.00；雾层 shader uniform；近身雾团 0.150→0.070、粒子 0.200→0.050；停下 2.6s 后清除量 <5%、雾团/粒子恢复；质量档/昼夜/边界/池岸/障碍/F1/HUD/泄漏全过。
- `screenshot_fog_interaction.gd`：**FOG_INTERACTION_SHOTS_OK**，8×1920×1080。
- `capture_fog_interaction.gd`：**FOG_INTERACTION_VIDEO_FRAMES_OK frames=300**；MP4 10.0s / 1280×720 / 30fps；GIF 840 宽 / 10fps。
- `probe_fps_interaction.gd`：**FOG_FPS_INTERACTION_OK**
  - 高质行走 720p 昼 median **36**、夜 **37**；低质 39；1080p 窗口 **33**；静止 1080p 32。
  - draw calls **99** / nodes **116**（1080p 昼）。
- 新克隆（无 `.godot`/无自动提取贴图）→ `--headless --import` → smoke：**79/0**。
- `FOG_FORCE_PROCEDURAL=1` 180 帧：0 ERROR，1 条预期回退 warning。
- 真实 GPU 960×540 窗口 60 帧、截图/录帧/FPS 工具：**0 SCRIPT ERROR**。

## 4. 已知风险 / 限制

- **不是局部体积雾**：GL Compatibility 无法逐像素修改 WorldEnvironment 全局深度/高度雾；清雾只作用于可见雾体（雾片、贴地雾层、近身雾团、粒子、雾浪），远处全局雾保持。TECH 已明确。
- 相机避障是 2D 圆近似，树冠/灌木可能局部遮挡。
- 角色无 IK/坡面脚部贴合；夜间隔雾补光是非物理可读性补光；近身雾墙极近距离仍可见 billboard 片状。
- 1080p 高质 33fps 余量有限。
- 新克隆首次运行需 `--headless --import` 或由编辑器导入（README 已写明）。

## 5. 发布状态

- `cc-connect send`：已成功发送 3 张截图（行走清雾 / F1 调试 / 夜雾）+ 10s MP4。
- `python3 tools/git_publisher.py publish T-20261124-005` 返回 **`task not found`**（任务仍在 running）。按流程由 dispatcher 在任务转 done 后按 `commit_paths`（`godot-fog-atmosphere/`、`docs/task-plans/game-demos.md`）提交推送；未手动改动无关文件或强制提交。
