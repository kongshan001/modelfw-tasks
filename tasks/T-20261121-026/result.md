# 复刻《雾港撤离》式俯视角搜打撤 Demo

- id: T-20261121-026
- status: done
- finished: 2026-11-21T20:13:15
- log: `~/.cc-connect/tasks/done/T-20261121-026/worker.log`

## Result

已完成 **T-20261121-026**，新增可运行项目 `godot-fog-harbor/`（《雾港余烬 / Fogfall Extraction》）。核心循环、存档、敌人 AI、双结算与媒体验收全部跑通；媒体已通过 `cc-connect send` 发送（3 张截图 + 10s MP4）。

## 实现计划（6 步，已全部执行并验证）

| 步骤 | 内容 | 验证结果 |
| --- | --- | --- |
| 1 | 物品表、6×4 背包、存档、撤离规则 | headless 逻辑断言通过（堆叠/占格/存档/计时） |
| 2 | 雾港地图、玩家、搜箱、撤离点、HUD | 场景启动；真实 E/射击；1920×1080 截图 |
| 3 | 3 种敌人 + FSM + 雾中视野 + 弹丸 | smoke 的 ALERT→CHASE、近战伤害、硬直、死亡、击杀全通过 |
| 4 | 基地/仓库/3 升级、背包、成功/失败结算 | smoke 的升级/转移/**真实 HP 死亡**/读档全通过 |
| 5 | 真实 GPU 截图、10 秒视频、FPS | 9 张 1920×1080、300 帧 10s、FPS 验收通过 |
| 6 | 文档、清理、复测、媒体发送 | 600 帧无 ERROR；106 项 smoke；console 0 ERROR |

## 自测输出（真实）

```text
# headless 600 帧
无 SCRIPT ERROR / ERROR

# smoke（连续 4 次）
checks=106 failures=0
FOG_HARBOR_SMOKE_OK

# 真实 GPU（1920×1080）
9 × SHOT ... 1920x1080
FOG_HARBOR_SHOTS_OK
console ERROR = 0

# 10 秒视频
FOG_HARBOR_VIDEO_FRAMES_OK frames=300
ffprobe: 1920x1080, 30fps, duration 10.000000

# FPS（最终版验收轮，Intel HD 6000，1280×720，vsync off，load 16.5）
FOG_HARBOR_FPS avg=34.05 median=37.00 min=6.00 best2s=46.00 draws=123
FOG_HARBOR_FPS_OK
```

低负载整轮曾测得 **avg 55.65 / min 51.00**（207 draws 版本）；共享主机 GPU 被其他任务争用时，同一最终版会掉到 9–16 avg，全部采样已保留在 `docs/fps.txt`。最终版 draw calls 从 333 降到 **123–133**（地图预渲染 + 单次全屏夜间/雾 shader + UI 网格批处理 + 离屏裁剪）。

## 关键参数

- 单局 360s；撤离点 `120s` 或搜箱 2 次激活，站入 **3s**；超时/阵亡按失败结算。
- 背包 6×4 = 24 格；8 类物品，稀有度 0–3，占格 1×1/2×1/2×2，堆叠 1–8。
- 玩家 HP 100、速度 218、冲刺 570/0.16s、弹匣 12/备弹 96、伤害 18–27。
- 敌人：潜伏者 55HP / 枪手 70HP / 精英 170HP；侦测 250/340/420 ×0.85 雾系数。
- 升级：仓库 24→42（120/220/360）、医疗包 1→4（80/160/260）、伤害 18→27（140/240/380）。
- 存档：`user://fogfall_save.json`，version 1；阵亡只清当局背包，仓库/信用点/升级保留。

## 交付文件

- 项目：`godot-fog-harbor/`（20 个 GDScript，无第三方运行时依赖）
- 媒体：`docs/shots/*.png`（9 张）、`docs/fog_harbor_demo.mp4`（1.6MB，10s）、`docs/fog_harbor_demo.gif`（5.4MB）
- 文档：`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md`、`docs/verification.txt`、`docs/fps.txt`
- 实现说明：`godot-fog-harbor/docs/agency/T-20261121-026.md`
- 未修改其他项目；未提交 Git，留待 `git_publisher` 按 `commit_paths` 处理。

## 已知风险 / 限制

- **共享主机 FPS 波动大**：最终验收 34.05 avg，但外部 GPU 争用时会掉到 9–16 avg；min 采样为 6。复测请记录 `uptime/load`，优先看低负载整轮或 best 2s。
- 伪光照为屏幕空间遮罩：无墙体遮挡/真实阴影；AI 无 NavMesh；单地图、无音频、无触控。
- 中文依赖系统 CJK 字体（未打包）；存档非原子写；弹药无补给、敌人无掉落。
- 预渲染地图为 2400×1500 RGBA（约 14MB），极低显存设备需缩小或使用回退绘制。
- 版权边界：未使用原作者游戏名/角色/素材/UI/Logo/画面；所有美术/文案为原创或运行时程序化生成。
