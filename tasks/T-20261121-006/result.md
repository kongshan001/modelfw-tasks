# 复刻《群体寻路与避障》Steering Behavior 可交互 Demo

- id: T-20261121-006
- status: done
- finished: 2026-11-21T10:59:15
- log: `~/.cc-connect/tasks/done/T-20261121-006/worker.log`

## Result

T-20261121-006 已完成。项目 `godot-steering/` 可运行，自测通过，截图 + 10s 视频已通过 `cc-connect send` 发送到当前飞书会话。

## 交付物

**新增 `godot-steering/`（14MB）**
- 代码：`scripts/steering_sim.gd`（行为/流场/避障/碰撞/MultiMesh 渲染）、`flow_field.gd`（8 邻域 BFS）、`steering_ui.gd`（程序化中文控制台）、`main.gd`（快捷键/电影巡演）
- 工具：`tools/smoke_steering.gd`、`bench_steering.gd`、`screenshot_steering.gd`
- 文档：`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md`、`docs/agency/T-20261121-006.md`
- 媒体：6 张 1920×1080 截图；10.000s / 1280×720 / 30fps MP4 + GIF

**修改**：`docs/task-plans/game-demos.md`（T-006 → done + 产出摘要）。未改其他项目。

## 视频取证结论

视频 1:15–3:25 的真实演示是 **2D 俯视、深蓝底、青色流场箭头、青绿 C 形障碍、粉色圆单位、右侧青色目标、三须避障**；其余行为只在清单里。Demo 复刻该形态，并补齐 Seek/Flee/Arrive/Pursue/Evade/Wander/Separation/Alignment/Cohesion/Leader/Flow/Avoidance 共 12 个可开关行为。

## 关键参数

- 1280×720 GL Compatibility，`max_physics_steps_per_frame=1`（电影巡演 2 步），固定 1/60 步长，种子 20261121
- 单位半径 8.5–10（猎物 11），最大速度 150（猎物 ×1.12），最大转向力 480
- 邻域 56px / 每 8 步刷新；流场 22px 格 / 8 邻域 BFS；目标区 160px；三须 ±31.5°
- 4 预设：视频绕障 / 追逐 / 走廊拥堵 / 羊群；数量 20–300，默认 120

## 最终自测（真实输出）

```text
godot --path godot-steering --headless --quit-after 600   → 退出码 0，无 SCRIPT ERROR

· 视频绕障 100 体 / 2400 步: 穿墙帧 0, 穿墙次数 0, 最小间隙 23.62, NaN 0, 到达 98%, 接触修正 0
· 走廊拥堵 200 体 / 1800 步: 穿墙帧 0, 穿墙次数 0, 最小间隙 9.46, NaN 0, 到达 99%, 接触修正 2
· 追逐 30 体 / 1200 步: 穿墙帧 0, 穿墙次数 0, 猎物移动 719 px
· 羊群 150 体 / 900 步: 穿墙帧 0, 穿墙次数 0, 平均速度 62.0
· 确定性: A=3911648486 B=3911648486 C=2802785969
· CPU 压力 200 体 × 300 步: 15.19 ms/步
STEERING_SMOKE_OK
```

真实 GPU（1280×720，vsync off，Intel HD 6000）：**50/100/200 体 = 73.5 / 45.9 / 33.4 FPS**（均 ≥30）。

## 过程中发现并修复的真实缺陷

1. 追逐场景 6 帧穿墙 → 矩形碰撞宽相位写成 `grow(4)`，修正为 `grow(radius+4)`，现 0 穿透。
2. 目标处 150 体全部塌缩成一点 → 邻域缓存每步被清空、仅每 8 步重填，Separation 只 1/8 帧生效；修复后形成正常人群环（40s 内 149/150 进入 160px 目标区）。
3. 逐单位绘制导致 200 体仅 4fps → 改为 MultiMesh 批量渲染（约 53 draw calls），并加物理追赶上限，最终 33.4fps。

## 已知风险

- 200 体属压力档：单步约 15ms，靠每帧最多 1 个物理步避免死亡螺旋，极端密度下模拟时间可能略慢于实时；300 体不承诺 30fps。
- 流场为静态 BFS，不支持移动障碍；双击可改目标并重算。
- 群体到达用 160px 目标区统计（分离力会让大群围成环）。
- Leader 为链式跟随（i→i−1），未放入预设，可手动开启。

`cc-connect send` 已返回 **Message sent successfully**，附件为 01 主视觉、06 三须避障近景、02 中文控制台 + `steering_tour_10s.mp4`。
