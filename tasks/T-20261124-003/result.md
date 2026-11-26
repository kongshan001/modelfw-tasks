# 复刻 Godot 弹幕教程（10 种弹幕 + Boss 时间轴）

- id: T-20261124-003
- status: done
- finished: 2026-11-24T19:08:23
- log: `~/.cc-connect/tasks/done/T-20261124-003/worker.log`

## Result

已完成并验证。产出在 `godot-bullet-hell/`，未改动其他项目；3 张 1080p 截图 + 10 秒 MP4 已通过 `cc-connect send` 发送成功（`Message sent successfully`）。

## 实现结果

- Godot 4.6 / GL Compatibility，1280×720 逻辑画布，窗口可拉伸到 1920×1080。
- 玩家“萤舟”：WASD/方向键、Shift 聚焦、自动射击、2.6px 判定 / 18px 判定环、20px 擦弹、5 残机、被弹清弹、暂停/胜利/Game Over/重开。
- 10 种数据驱动弹幕：单发瞄准、三向扇、五向扇、环形、双翼螺旋、连射加速层、正弦花瓣、追踪、定时分裂、旋转弹幕墙。
- 三阶段 Boss 时间轴（120 BPM，10s/12s/16s，HP 1200/1450/1900），阶段切换清弹 + 横幅 + 屏震；默认自动演示，方向键或 TAB 接管，1–0 单独观察，Q 返回，P 暂停，R 重开。
- 弹幕池容量 4096，平行定长数组 + 写指针压实；MultiMesh additive glow 单 draw call；固定 seed `0xB17B17`。
- 跨脚本引用使用 `preload` 常量与静态类型，fresh copy（无 `.godot` 类缓存）可直接 headless 运行。

## 自测（真实输出）

| 项目 | 结果 |
|---|---|
| `godot --headless --quit-after 600` | exit 0，0 个 ERROR/SCRIPT ERROR |
| `tools/smoke_bullet_hell.gd` | **69 checks / 0 failures**，`BULLET_HELL_SMOKE_OK` |
| fresh copy（排除 `.godot`）| boot + 69 项 smoke 全过 |
| 窗口化渲染 180 帧 | exit 0，0 errors |
| 截图 | 18 张原生 **1920×1080**，含 10 pattern、时间轴、阶段切换、擦弹、命中、1200 弹、暂停、胜利 |
| 视频 | 600 帧 @60fps，**10.0s**，MP4 1920×1080 / 3.8MB；GIF 800×450 / 6.3MB |

最终性能（Intel HD Graphics 6000，vsync off，4s 采样）：

| 场景 | 分辨率 | 弹数 | 平均 FPS | 最坏帧 |
|---|---|---:|---:|---:|
| 常规 | 1280×720 | 200 | 74.13 | 25.91ms |
| 压力 | 1280×720 | 1200 | 51.34 | 24.89ms |
| 常规 | 1920×1080 | 200 | 67.98 | 20.92ms |
| 压力 | 1920×1080 | 1200 | 46.88 | 29.12ms |

日志：`godot-bullet-hell/docs/logs/`。

## 交付文件

- `godot-bullet-hell/README.md`：运行/操作/pattern 表/时间轴/验收命令
- `godot-bullet-hell/docs/TECH.md`：数据结构、pattern 公式、池化、时间轴、性能
- `godot-bullet-hell/docs/迭代记录.md`
- `godot-bullet-hell/CREDITS.md`
- `godot-bullet-hell/docs/media/`：18 张 1080p 截图、`scarlet_orbit_10s_1080p.mp4`、`scarlet_orbit_10s_800.gif`、pattern contact sheet
- `godot-bullet-hell/scripts/`、`shaders/`、`tools/{smoke,capture,perf}_bullet_hell.gd`
- 提交路径：`godot-bullet-hell/`（`.godot/` 被 gitignore）

## 已知风险

- 中文 UI 使用 `SystemFont`，不随仓库分发；无 CJK 字体的机器可能显示方框。
- 性能存在运行间波动；最终一轮 1200 弹 1080p 平均 46.88 FPS，但历史采样出现过 73ms 单帧。
- Movie Maker 只能录制项目窗口 1280×720，MP4 为 lanczos 上采样；截图才是原生 1080p。视频 HUD 标为 `REC 60FPS`，不冒充实时性能采样。
- 截图 HUD 的 FPS 受采集环境影响（最终一组 90 / 1200 弹 49），性能结论以独立 perf 日志为准。
- 无音频、手柄、键位重映射；不属于本次规格。

参考视频只临时存放在 `/tmp/bullet_ref`，未复制任何画面、代码、角色、UI 或音乐进仓库；角色、配色、弹幕和 UI 均为原创。
