# 纸娃娃走路脚姿/滑步修复（Game Artist）

- id: T-20261121-001
- status: done
- finished: 2026-11-21T07:15:00
- log: `~/.cc-connect/tasks/done/T-20261121-001/worker.log`

## Result

## 结论

walk 已修复：支撑脚从「随步幅后扫」改为 **2 骨 IK + 锁定脚目标**（原地踏步 gait，评审 brief 允许的二选一），脚掌改为独立 −15°→全掌→+22° 滚动。QA 探针 **45.26px → 0.00px**，8 向全部 **0.00px**；侧向 walk 2s、6s GIF 已重录。

## 根因

1. 旧版只在 hip/knee 上叠 sin 角度，没有脚目标/锁脚/根位移 → 支撑相脚必然横扫。
2. `foot_angle = −shin×0.35 + foot_roll`：脚掌跟着小腿转，摆动时脚踝前翻/扭曲。
3. `shin = thigh + max(0,gait)×0.78`：腿前摆时小腿继续前推 → 膝反关节/过伸。

## 实现（`scripts/doll/doll_pose.gd`，只改 walk）

| 参数 | 值 |
| --- | --- |
| 周期 / keys | 0.82s / 8 keys（保留） |
| 支撑相 | p 0–0.58，脚目标 x 严格固定（不含 hip sway） |
| 摆动相 | 抬 12 local + 前探 7 local（正面/背面 5.5 / 2） |
| 髋 / 臂 | bob 2.6±0.9 local；hip sway ±0.9；臂 ±0.52 rad 反相 |
| 脚掌 | −15° 脚跟 → 0° 全掌（p 0.10–0.36）→ +22° 脚尖（p 0.58） |
| 踝点滚动补偿 | `WALK_SOLE_DROP 5.4` / `WALK_FOOT_PIVOT 8.5`，鞋底最低点保持同高 |
| 披风/发 | `secondary` 3.4 local，滞后 2 帧 @30fps（披风 sway ≈ ±4.8 local） |
| 膝向 | 正面/背面左右膝对称向外；3/4 与侧面两膝朝前，不反关节 |

## 验收实测

| 项 | 结果 |
| --- | --- |
| `qa_motion_probe.gd` | dir0 = 0.00px、dir6 = 0.00px（原 5.42 / 45.26）→ `QA_MOTION_OK` |
| `artist_walk_probe.gd`（新增，8 向） | 8 向全部 0.00px；膝内角最大 151.3°（无过伸）；脚掌 [−15.0°, +22.0°]；左右误差 0.0000 local → `ARTIST_WALK_OK` |
| smoke | `PAPERDOLL_SMOKE_OK slots=17 variants=83 dirs=8 actions=4 presets=16 cards=16 ...` |
| headless 600 | 退出 0，无 SCRIPT ERROR / Parse Error |
| idle/attack/hit | 8 向 × 21 采样点姿态**逐值一致**；01/07 试衣镜区域与 HEAD **逐像素 diff=0** |
| 6s GIF | 640×360 / 30fps / 180 帧 / 6.000s（walk 段帧 42–83，其余帧逐像素未变） |
| 侧向 walk 2s | 640×360 / 30fps / 60 帧 / 2.000s |

## 证据

- `docs/shots/walk/walk_side_2s_after.gif`（侧向 walk 2s）
- `docs/shots/walk/walk_side_2s_before.gif`（同机位 45.26px 基线）
- `docs/shots/walk/walk_feet_before_after.png`（4× 脚部对比：旧版踝随小腿翻/后扫 vs 新版平掌锁脚）
- `docs/shots/walk/walk_before_after.png`（4 相位全身）
- `docs/shots/walk/walk_contact_strip.png`（8 keys 脚部 4× 接触表）
- `docs/shots/showcase/paperdoll_6s.gif`、`docs/shots/02_wardrobe.png`/`03_actions.png`/`04_directions.png` 已重拍
- 新增自检工具：`tools/walk_rig.gd`、`tools/artist_walk_probe.gd`
- 文档：`README.md`、`docs/TECH.md`、`docs/迭代记录.md` 已写入根因/参数/证据

已通过 `cc-connect send` 发送 3 个代表附件：侧向 2s GIF、4× 脚部 before/after、8 keys 接触表。

## 交接 T-002（QA）

- QA 的 `qa_motion_probe.gd` 仍保持原 0/6 向口径未改；8 向证据由 `artist_walk_probe.gd` 提供（0.00px）。建议 QA 复验时把循环扩到 8 向。
- 本次选择「原地踏步 gait」（brief 明确允许），未做 root 位移/背景滚动；若 Art Director 要求展示物料做根位移+地面滚动，需要同步调整锁脚测量口径（root-relative 或舞台滚动），不在本轮范围。
- 未处理剪影 IoU、FPS、键盘、斩击/材质等其他 REJECT 项；未做 QA/独立复评。
