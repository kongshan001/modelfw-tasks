# 鬼灭 P2 模型本地接入长安城动作 Demo（不入库）

- id: T-20261123-002
- status: done
- finished: 2026-11-24T00:00:11
- log: `~/.cc-connect/tasks/done/T-20261123-002/worker.log`

## Result

## 结果

已完成并验证：P2 已接入 `godot-changan-action` 的本地私有副本，作为可运行玩家，保留 KayKit fallback；无脚本错误，真实 GPU 截图与 10s 录屏均已产出，并已通过 `cc-connect send` 发送 3 张截图 + 1 个 MP4 到飞书会话。**未提交任何 Git 内容，原项目未修改。**

本地副本：`/tmp/changan-tanjiro/`（原项目 `godot-changan-action/` 的 tracked 文件无变化）

## 改动文件（仅位于 /tmp 副本）

| 文件 | 改动 |
| --- | --- |
| `scripts/player.gd` | P2 皮肤加载、自动测高、朝向校正、根运动冻结、动画映射、KayKit fallback、F1 切换、演示步速钩子 |
| `tools/smoke_p2.gd` | 新增 P2 专项冒烟 |
| `tools/screenshot_p2.gd` | 新增 1920×1080 截图工具 |
| `tools/capture_p2_gif.gd` | 新增 1280×720 / 20fps / 200 帧录屏工具 |
| `tools/orient_test.gd` | 新增 ±X/±Z 朝向校验工具 |
| `tools/inspect_p2.gd` | 新增 GLB 结构检查 |
| `tools/smoke_changan_action.gd` | 本地适配：动画数检查 `>=60` → `>=5`（P2 仅 5 段；KayKit 仍有 76 段） |
| `assets/models/private/` | P2 GLB（4.7MB，65 骨，5 动画）+ 私有说明，仅 /tmp |
| `docs/P2_LOCAL_DEMO.md` | 实现、参数、测试输出、风险记录 |

## 关键参数

- 加载：`GLTFDocument.append_from_file()` 运行时直读 `res://assets/models/private/tanjiro_p2.glb`，不写项目导入缓存；缺失自动回退 KayKit。
- 身高/缩放：目标 `1.72 m`（与胶囊 `height=1.72, radius=0.32` 一致）；按 AABB 自动缩放，实测缩放后 `1.720`，脚底 `y=0`。
- 朝向：`P2_FACING_YAW = -PI/2`（重定向动画基础朝向为局部 +X，转 -90° 对齐游戏 +Z）。
- 根运动：冻结 Hips 轨道 XZ 位移、保留 Y；位移仍由 CharacterBody 负责。
- 动画名：`idle` / `walk` / `run` / `slash` / `dance_01`。
- 映射：Idle/Unarmed_Idle→idle；Walking_A→walk；Running_A→run；四种攻击 clip→slash（1.5× 播放）；Cheer→dance_01；roll→run；hit/knockdown/getup/death→idle（规格允许的过渡）。
- 相机/碰撞未改：目标 `y=1.62`、`cam_distance=4.2`；P2 不使用原沈灯的程序化腰灯/披肩道具。

## 自测输出（真实）

```
# headless 600 帧
CHANGAN_P2_CLIPS idle=idle walk=walk run=run slash=slash dance=dance_01
CHANGAN_ACTION_READY bones=65 clips=5 lanterns=36 lamps=3
（无 SCRIPT ERROR / WARNING）

# P2 专项
P2 bones=65
P2 scaled AABB [P: (-0.383578, 0.0, -0.390298), S: (0.767154, 1.72, 0.780596)]
CHANGAN_P2_SMOKE_OK

# 原项目玩法冒烟（P2 皮肤下）
CHANGAN_ACTION_SMOKE checks=83 failures=0
CHANGAN_ACTION_SMOKE_OK

# 真实 GPU（Intel HD 6000）
CHANGAN_P2_SCREENSHOTS_OK 7 shots   # 全部 1920×1080
CHANGAN_P2_GIF_OK frames=200 fps=20 # MP4 10.000s / 1280×720
```

产物路径：
- 截图：`/tmp/changan-tanjiro/docs/shots/p2/01_walk_street.png`、`02_slash.png`、`03_dance_plaza.png`、`03b_dance_plaza.png`、`04_closeup_idle.png`、`05_back_street.png`、`06_kaykit_fallback.png`
- 视频：`/tmp/changan_p2_gif/p2_demo.mp4`（10s）、`p2_demo.gif`
- 记录：`/tmp/changan-tanjiro/docs/P2_LOCAL_DEMO.md`

## 已知风险 / 限制

1. `slash` 源片 6.6s，FSM 攻击窗口仅 0.42–0.80s，视觉只截前段；未做刀光与伤害帧的精确事件对齐。
2. roll/hit/knockdown/getup/death 为 run/idle 过渡（按规格），不是专用动作。
3. `-PI/2` 朝向偏移基于这套 Tripo 重定向动画；换模型/重定向需重跑 `tools/orient_test.gd`。
4. 运行时解析 GLB 的启动/切换皮肤有短暂停顿（本机 Intel HD 6000 实测可用）。
5. 本机高内存压力下 `godot --headless --import` 长时间无进展，故改为运行时直读；非项目代码问题。macOS 的 `IMKClient Stall` 为输入法告警，与工程无关。
6. 未运行 FPS 门限（宿主高负载，非本任务验收项）；未提交 Git，原项目未修改；模型/截图/视频仅存于 `/tmp`，不商用、不分发。
