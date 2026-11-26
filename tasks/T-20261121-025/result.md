# 复刻 Opus 5.5 长安城动作游戏 · 可玩 Vertical Slice（T-024 follow-up）

- id: T-20261121-025
- status: done
- finished: 2026-11-21T23:52:40
- log: `~/.cc-connect/tasks/done/T-20261121-025/worker.log`

## Result

完成 **T-20261121-025**：`godot-changan-action/` 3D 动作 vertical slice 已可跑、可玩、可验收。相对父任务 T-024 新增的是**完整实现 + 实机证据 + 工程文档**，未改设计规格、未动其他游戏代码。

## 1. 交付清单

**工程：`godot-changan-action/`**

| 文件/目录 | 内容 |
| --- | --- |
| `scripts/main.gd` | 场景/相机/时间、任务剧情、战斗编排、VFX 对象池、结算/重开、工具 API |
| `scripts/player.gd` | 沈灯 FSM：移动/冲刺/刺拳/踢/3连/翻滚/灯破/受击/击倒/起身/胜利 |
| `scripts/enemy.gd` | 泼皮/油贩/打手/霍三更：AI、攻击令牌、预警、poise、Boss 两阶段 |
| `scripts/world.gd` | 90m 程序化长安夜街、牌楼/面摊/摊位/鼓楼、54 盏灯笼、3 盏街灯、碰撞与光照预算 |
| `scripts/npc.gd` | 阿禾/闻九 + 原创身份道具 + 名字标签 |
| `scripts/hud.gd` | 中文 HUD：血/气/连击/目标/街灯/Boss/锁定/交互/对话/选择/结算/失败 |
| `shaders/character_tint.gdshader` | 原创角色色键（保留 CC0 贴图明暗，旋转色相） |
| `assets/models/kaykit/` | CC0 KayKit 4 个角色 GLB（Rogue/Rogue_Hooded/Mage/Knight） |
| `tools/smoke_changan_action.gd` | 83 项 headless 冒烟 |
| `tools/screenshot_changan.gd` | 9 张 1920×1080 真实 GPU 截图 |
| `tools/capture_gif.gd` | 10s 实机源帧 |
| `tools/probe_fps.gd` / `probe_hitch.gd` / `probe_toggles.gd` / `probe_variants.gd` | 性能与逐帧卡顿诊断 |
| `tools/verify.sh` | 一键验收 |
| `README.md` / `docs/TECH.md` / `docs/迭代记录.md` / `CREDITS.md` / `docs/assets_manifest.csv` | 运行、技术、迭代、许可 |
| `docs/shots/01…09.png` | 夜街/对话/战斗/3连/翻滚/街灯/Boss P2/结算 |
| `docs/gameplay.gif` / `.mp4` | 10s 实机 GIF/MP4 |
| `docs/logs/` | boot/smoke/screenshots/fps/verify 原始日志 |

**额外 worker 汇报（不在任务 commit_paths 内）：** `godot-garden/docs/agency/2026-11-21-changan-action-vertical-slice.md`。工程内另有 `docs/agency/2026-11-21-implementation.md`（随项目提交）。

## 2. 关键参数

- **角色缩放**：沈灯 0.80；泼皮/油贩 0.78；打手 0.90；霍三更 1.02；阿禾 0.76；闻九 0.80。
- **相机**：第三人称 4.2m / 目标高 1.62m / FOV 60；Boss 3.8m / FOV 55；过肩 +0.34；SpringArm 碰撞。
- **渲染**：1280×720 默认，GL Compatibility，`scaling_3d/scale=0.65`；无实时阴影/glow/SSAO/SSR；常态约 3 盏实光（月光 + 玩家补光 + 最近街灯）。
- **战斗**：HP 100；气 0–100；刺拳 6（2f hitstop）、踢 14（4f）、3连终结 20（6f、击倒）、灯破 30（8f）；翻滚 0.45s / i-frames 0.08–0.30s；起身前 0.5s 无敌。
- **敌人**：泼皮 40/8、油贩 30/6+火、打手 90/15、Boss 180/12–18；攻击令牌同屏最多 1 人攻击；起手预警 0.35–0.8s。
- **Boss 熄灯**：黑暗时长 `20 − 5 × 已点亮街灯数`（0/1/2/3 灯 = 20/15/10/5 秒）。
- **动画名**（KayKit 共享 41 骨/76 clip）：`Unarmed_Melee_Attack_Punch_A/B`、`Unarmed_Melee_Attack_Kick`、`Dodge_Forward`、`Hit_A/B`、`Lie_Down/Lie_Idle/Lie_StandUp`、`Cheer`、`Death_A`、`Throw`、`2H_Melee_Attack_Slice/Spin`、`Running_A`、`Walking_A`、`Idle`。
- **场景**：90m 街 + 24m 广场；3 灯位于 (3.4,30) / (−3.4,42) / (3.4,52)；36 盏吊灯 + 6 盏广场灯串 + 牌楼/面摊/摊位/街灯共 **54 盏 emissive 灯笼**。
- **性能优化**：MultiMesh 合批摊位/酒坛/火盆/广场灯串/街灯杆件；VFX 共享 mesh/material + 火花 4 对象池 + 伤害数字 6 Label3D 池；ProceduralSky 改平涂夜空+星点；灯笼 halo 缩小；街灯只点亮最近一盏。

## 3. 自测输出（真实运行）

```text
godot --headless --path . --quit-after 600
  → 0 SCRIPT ERROR / Parse Error

godot --headless --path . -s tools/smoke_changan_action.gd
  → CHANGAN_ACTION_SMOKE checks=83 failures=0
  → CHANGAN_ACTION_SMOKE_OK

godot --path . --resolution 1920x1080 -s tools/screenshot_changan.gd
  → SHOT 01_title … 09_results
  → CHANGAN_SCREENSHOTS_OK 9 shots

godot --path . --resolution 1280x720 -s tools/probe_fps.gd
  → CHANGAN_FPS avg=37.4 min=25.0 samples=24 lights=3 draws=198 tris=56592
  → CHANGAN_FPS_OK

bash tools/verify.sh
  → CHANGAN_VERIFY_OK
```

覆盖：Idle/Move/Attack/Roll/Knockdown/GetUp/Victory、伤害/受击/击倒/起身、翻滚 i-frame 内/外、3 连终结、油火持续伤害、敌人 AI 令牌、战斗 1/2/Boss 触发、3 灯/Boss 两阶段/熄灯时长、胜负/结算/重开/失败重试、剧情 beat。证据在 `docs/logs/` 与 `docs/shots/`。

> 性能说明：宿主（Lark/Blender/其他 agent）负载高时曾测得 avg 33.2/min 3.0、33.6/7.0 等抖动；逐帧探针显示 0.6–1.1s 卡顿也会在 `action=none` 时发生。最终一次干净回归 **37.4/25.0 全绿**；不把单次结果当永久保证，发布前建议空闲机器复跑。

## 4. 已知风险 / 待补

- **Tripo 未执行**：本机无 `TRIPO_API_KEY`，角色使用 CC0 KayKit + 程序化改造 Fallback；正式管线（原创四视图→Tripo→Blender→GLB）已记入 CREDITS 待补。
- 无音频（P0 规格允许）；无右摇杆视角/按键重映射/震屏开关（P1）。
- Boss 半面具/铁尺为静态模型挂点，动作中可能轻微穿模；Q 版共享骨架为占位级角色。
- 最低帧对宿主负载敏感；最终 verify 已通过，但建议干净机器复测。
- 未使用 Mixamo、原作者/原游戏素材、第三方 IP 参考图；CC0 许可见 `CREDITS.md` 与 `docs/assets_manifest.csv`。

## 5. 媒体与提交

- 已通过 `cc-connect send` 发送：`02_street_night.png`、`05_combo_finisher.png`、`08_boss_phase2.png` + `docs/gameplay.mp4`（另含 `docs/gameplay.gif`）。
- 建议 commit_paths：`godot-changan-action/`、`docs/task-plans/game-demos.md`（由 dispatcher/git_publisher 发布；未手动 commit/push）。
- 额外 `godot-garden/docs/agency/2026-11-21-changan-action-vertical-slice.md` 不在任务 commit_paths 内，如需保留请 runner 一并加入。
