# 像素木筏钓鱼/收集/扩建复刻

- id: T-20261120-003
- status: done
- finished: 2026-11-20T13:13:26
- log: `~/.cc-connect/tasks/done/T-20261120-003/worker.log`

## Result

**完成：原创 Godot 4.6 可玩 vertical slice《浮木湾 · Driftwood Cove》**  
项目路径：`~/Documents/modelfw_demo/godot-raft-fishing/`（仅修改该目录，未动其他项目/task-plans）。已通过全量验证，并已用 `cc-connect send` 发送 2 张截图 + 9s MP4 到飞书。

## 1. 复刻/落地的循环与反馈

- **自瞄 + 追踪**：按住空格/左键自动锁定 20m 内最近漂浮物，HUD 显示四角锁定框、虚线、距离和蓄力弧；松手后钩子以 17–28m/s 追踪移动目标，命中后物资飞向玩家、水花涟漪、飘字、toast、合成音效、轻微震屏。
- **资源**：木桶 50% / 木箱 30% / 银鱼 20%，每 2.7s 刷新，上限 8；桶/箱木材 2–4，实测均值 **2.89 / 2.99**，木箱额外 1–2 木板（均值 1.49）。
- **建造**：扩建木筏（2 木板）、木箱（3 木板，自动存入/取出）、净水器（2 木板+2 木材，18s/杯，**35% 批次免木**）、烤鱼架（3 木板+2 木材，12s/条）；B 菜单 → 按钮 → ghost 预览 → 左键放置，右键/ESC 取消。
- **生存/胜负**：水分/食物/体力；水 -0.28/s、食物 -0.18/s；喝水 +38、烤鱼 +46、生鱼 +18；扩到 **12 格** 或活到 **第 4 天** 胜利，渴死/饿死失败，结算后可重开。
- **画面/UI**：640×360 世界最近邻放大、程序化像素水面（泡沫圈/涟漪/昼夜）、4 朝向角色、程序化设施与图标、像素硬边 HUD、建造菜单、toast、飘字、夜灯。

## 2. 关键参数

- 相机：正交 12.6（8.5–20 缩放），俯角 36°，Q/E 环绕，滚轮缩放。
- 钩子：蓄力 1.1s，冷却 0.5s，20m 锁定，7m 飞行寻的，命中半径 0.75m，单帧步长 clamp 50ms。
- 建造/生存：初始 4 格 → 12 格；一天 80s；自动收取半径 3m；木箱溢出阈值 22 木材/12 木板。
- 音效：9 个运行时合成的 `AudioStreamWAV`。

## 3. 文件与验证

新增文件清单（主要）：

- 核心：`scripts/raft_world.gd`、`raft_station.gd`、`player_fisher.gd`、`loot_float.gd`、`hud.gd`、`art.gd`、`main.gd`
- 场景/Shader：`scenes/main.tscn`、`shaders/water.gdshader`、`project.godot`
- 工具：`tools/smoke_raft.gd`、`input_raft.gd`、`screenshot_raft.gd`、`capture_raft_gif.gd`、`perf_raft.gd`、`verify.sh`
- 产物：`docs/shots/01…09.png`（9 张 1280×720）、`docs/driftwood_cove.gif`、`docs/driftwood_cove.mp4`
- 文档：`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`assets/CREDITS.md`

实测结果：

| 验证 | 结果 |
| --- | --- |
| `./tools/verify.sh` | `RAFT_VERIFY_OK` |
| smoke | `RAFT_SMOKE_OK checks=697` |
| 真实输入（窗口） | `RAFT_INPUT_OK checks=9`（空格/左键/B/按钮/甲板放置） |
| 截图 | 9 张，全部 1280×720 |
| 动画 | 9.0s GIF ~8.1MB / MP4 ~1.8MB |
| 性能（Intel HD 6000） | 360 帧：平均 **123.0 FPS**，最低瞬时 **43.0 FPS**（vsync 关、8 个漂浮物加压） |
| 控制台 | 无 `SCRIPT ERROR`；headless 退出偶见 Godot `ObjectDB instances leaked at exit` **警告**（非脚本错误） |

## 4. 差距/下一步

- 钩子循环是直接收集，没有钓鱼 QTE/拉杆节奏、鱼种稀有度、鱼竿升级；角色只有 4 朝向 2 帧，无抛竿/收线动作。
- 木筏不做真实浮力/波浪；水面是像素分块着色 + 涟漪，不是网格浪。
- 无独立背包页/配方树、无存档、无手柄/触屏、无音乐；音效为程序化占位。
- 中文依赖系统字体；性能需在不同机器复测。
- 下一步优先：动作帧、多鱼种、独立背包/合成、木筏浮沉与雨雾夜氛围。

飞书附件已发送：`02_auto_lock.png`、`07_stations.png`、`driftwood_cove.mp4`。
