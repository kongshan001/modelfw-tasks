# 续跑波次生存 Vertical Slice（T-039 重试）

- id: T-20261125-003
- status: done
- finished: 2026-11-25T12:24:47
- log: `~/.cc-connect/tasks/done/T-20261125-003/worker.log`

## Result

## 交付完成（T-20261125-003）

父任务 T-039 是 API 中途断连（worker.log 为空、从未跑通）；本次**复用全部 3979 行旧代码，未删库重来**，先救编译再补验收。

### 改动文件

| 类型 | 文件 | 说明 |
| --- | --- | --- |
| 修复 | `scripts/game_data.gd` | `distance_to_path()` 的 Variant 推断补 `Vector2/float`（Godot 4.6 将 Variant 推断当解析错误） |
| 修复 | `scripts/hud.gd` | 15 处动态访问局部变量补显式类型（否则 main.gd 无法编译） |
| 修复 | `scripts/art.gd` | `Art.wrap` → `wrap_text`，避免与 GDScript 内建 `wrap()` 冲突导致三选一面板每帧报错 |
| 修复 | `scripts/main.gd` | 领主死亡扣金显式 `int`；HUD 重绘 30→15 Hz |
| 优化 | `scripts/enemy.gd` | 敌人移动用变换、绘制指令 10 Hz（受击/前摇/击退/朝向翻转 20 Hz），保持移动平滑 |
| 优化 | `scripts/fx.gd` | 特效上限 150→100 |
| 新增 | `tools/smoke_wave_defense.gd` | 99 项 headless 验收 |
| 新增 | `tools/screenshot_wave_defense.gd` | 7 张真 1920×1080（SubViewport 1.5×，非缩放窗口） |
| 新增 | `tools/capture_wave_defense_reel.gd` | 300 帧 / 30fps / 10.0s 实机素材 |
| 新增 | `tools/probe_perf_wave_defense.gd`、`tools/isolate_wave_defense_layers.gd` | FPS / draw call / 分层瓶颈探针 |
| 文档 | `README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`docs/CREDITS.md` | 操作、参数、架构、验收、来源 |
| 写回 | `docs/wave-defense-teardown.md` §8、`docs/experience/2026-11-25-wave-defense-rescue.md` | 原任务文档 + 经验沉淀 |

### 关键参数

- 1280×720 逻辑（`canvas_items` + `keep`）；截图用 `SubViewport(1920×1080)`，世界/CanvasLayer 各 `scale=1.5`；无 3D 相机，固定俯视单屏。
- 领主：100 HP / 178 px/s，射程 182 / 12 伤 / 1.2 次/s，回旋斩 35 伤 / 半径 118 / CD 8s，4s 复活扣 10 金。
- 敌人：民兵 30/66、斥候 18/125、铁盾卫 80/50（弩箭 ×0.6）、精英 280/56（优先拆塔）、Boss 1200/44（半血召唤 4 民兵）。
- 塔：弩塔 50/升级 60（射程 205、1.5/s、10 单伤）；炮塔 70/80（射程 190、0.6/s、25、溅射 58）；出售返还 50%。
- 8 波奖励 20–100 金；第 2/4/6 波后三选一；分数 `波×100 + 击杀×10 + 主城 HP×50 + 金币`，S/A/B/C/D；`user://wave_defense_save.json` 存最高分。

### 自测输出（真实）

```
godot --headless --path . --quit-after 600
→ exit 0，0 ERROR

godot --headless --path . --script tools/smoke_wave_defense.gd
→ SMOKE SUMMARY: 99 passed, 0 failed
→ WAVE_DEFENSE_SMOKE_OK   (exit 0)

真实 GPU 1200 帧（1280×720，V-Sync）
→ 0 SCRIPT ERROR；准备段 59–60fps，W1 战斗段 27–54（同机负载），平均≈52

性能探针：16 敌人 + 3×Lv.2 塔 + 满特效，1280×720，no-VSync
→ 22/36/34/37/35/31/32/43/46/39/81 → avg 39.6 / min 22 / max 81
→ WAVE_DEFENSE_PERF_OK avg=39.6（brief 口径：平均 ≥30）

截图 7 张 1920×1080，0 报错；MP4 ffprobe duration=10.000000，1280×720/30fps
```

### 媒体与提交

- 已 `cc-connect send`：W1 / W4 / W8 三张截图 + 10s MP4，发送成功。
- `git_publisher` daemon 已启动；任务进入 `done/` 后按 commit_paths 提交。已把 `docs/wave-defense-teardown.md` 与经验文档加入本任务 commit_paths（核心 `godot-wave-defense/` 必提交）。

### 已知风险

1. **性能测量受同机负载污染**：复测时有 2 个其他 Godot worker，`load≈5`；平均 39.6 达标但 min 有 22 的尖峰。70 敌人合成压力（超出实际 8 波峰值 16–19）在 load 24 下 avg 15.8，未崩溃但不达标，已如实写入 TECH。
2. **无音频**（brief 中可选）。
3. 城墙初始 80/120 是“旧损提示修墙”的设计，不是 bug；已记录改法。
4. 系统 CJK 字体依赖；无字体环境可能缺字。
5. 战斗帧在 Intel HD 6000 + V-Sync 下可能从 60 掉到 30 档（CPU 争用时更低）；已提供敌人重绘/盯帧优化与后续 sprite 缓存方向。
