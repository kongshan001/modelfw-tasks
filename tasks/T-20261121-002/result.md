# 走路脚姿 QA 复验（QA Lead）

- id: T-20261121-002
- status: done
- finished: 2026-11-21T07:32:34
- log: `~/.cc-connect/tasks/done/T-20261121-002/worker.log`

## Result

## T-20261121-002 · 走路脚姿 QA 复验完成

**结论：本轮 walk 修复 PASS（可进入 T-003 美术复评）；整体 build 仍不可放行（BLOCKED，阻塞项均为上一轮遗留，非 walk 回归）。**

### 关键实测（实际输出）

| 项 | 结果 |
| --- | --- |
| 8 向支撑脚漂移（2px 门） | **8/8 向 0.00px**（dir0/dir6 均 0.00px） |
| 支撑相 x 锁定 / 鞋底高度 | 0.00px / 模型 0.000 local |
| 6s GIF 用户可见滑步 | 旧 **43.30px** → 新 **0.00px**（支撑窗口像素锁定） |
| 脚掌滚动 | **−15.0° → 0° → +22.0°**，8 keys 可读 |
| 膝内角 | 最大 **151.3°**（<179°，无过伸） |
| 左右镜像 | 探针误差 **0.0000 local**；dir2/dir6 mask **IoU 1.0000** |
| 功能回归 | smoke 17 槽/83 变体/8 向/4 动作/16 预设/存读全过；headless 600 无错误 |
| 截图回归 | 01/02/03/04/07 **逐字节一致**；05/06 无 seed 随机属预期 |
| FPS | 3 次 min = 33 / 31 / **21**（2/3 过；既有环境敏感项） |
| 键盘 | 16 卡 focus=0，仍为既有 BUG-04（未由本轮引入） |

### 产出
- QA 报告：`docs/qa-review/paperdoll-walk-qa.md`
- 证据：`docs/qa-review/evidence/walk/`（接触表、侧/正 2s GIF/MP4、镜像图、6s old/new、全部日志、像素跟踪）
- 扩展 8 向只读探针：`docs/qa-review/evidence/tools/qa_motion_probe_8dir.gd`（项目内 canonical 探针已还原为 0/6）
- 任务计划：`docs/task-plans/game-demos.md` T-002 → done
- **未修改游戏逻辑/美术；`godot-paper-doll/` 工作区干净**

### 已发媒体（3 个）
`walk_contact_strip_side_qa.png`、`walk_side_2s_qa.mp4`、`walk_6s_new_walkseg_qa.png`

### 遗留 / P2
- 整体阻塞（上一轮）：BUG-01 FPS、BUG-02 剪影 IoU 0.412、BUG-04 键盘、BUG-10 公开外放 P0。
- P2 观察：正/背面 2.5D 摆动脚最大 18.9° 平面内倾斜（左右对称、非承重脚）；脚跟/脚尖端点鞋底高约 3px@4×（≈1.6–2px@2.1×）；`record_walk.sh` 缺失、`verify.sh` 未纳入 walk 探针；`qa_input_probe` 失败仍返回 0。
