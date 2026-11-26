# 纸娃娃 QA 独立验收（QA Lead）

- id: T-20261120-011
- status: done
- finished: 2026-11-20T23:43:14
- log: `~/.cc-connect/tasks/done/T-20261120-011/worker.log`

## Result

## T-20261120-011 纸娃娃 QA 独立验收 — 完成

**结论：不可放行。** 报告：`docs/qa-review/paperdoll-qa.md`（422 行）；证据：`docs/qa-review/evidence/`（3.2 MB，含原始日志/截图/GIF/指标 JSON）。未修改任何游戏逻辑或美术文件；新增 3 个只读 QA 探针并已注明。

### 门禁结果

| 项 | 实测 | 判定 |
| --- | --- | --- |
| `verify.sh` 全链路 | headless/smoke/7 张截图/GIF 均过；**FPS 唯一失败** | **FAIL** |
| headless 600 帧 | 退出 0，无 SCRIPT ERROR / Parse Error / 警告 | PASS |
| smoke | `17 槽 / 83 变体 / 8 向 / 4 动作 / 16 预设 / 16 卡 baked / 存读往返 / missing_textures=0` | PASS |
| 墨色族 / 色数 / ΔL* | 7.02% / 85 / 31.99 | PASS |
| 16 人剪影 IoU | **归一均值 0.412**（p90 0.590），门槛 ≤0.30/≤0.48 | **FAIL** |
| 12/16 可辨 | QA 单人 13/16；正式 3 人协议未执行 | **BLOCKED** |
| 正/背 IoU | **0.6948**（门槛 ≤0.70，余量 0.0052） | PASS（临界） |
| 斩击 3:1 | 深边 6.85、外圈 5.03；金色核心 1.22 | PASS（金核风险） |
| walk 防滑 | **dir 6 支撑脚漂移 45.26px > 2px**；dir 0 5.42px | **FAIL** |
| UI 小字 / 字号 | 5.01–7.0；最小 11px；无 z 40 | PASS |
| 键盘可达 | 66 个 Button 可聚焦，**16 张阵容卡不可聚焦**；有焦点时 → 被焦点导航吃掉 | **FAIL** |
| FPS ≥30 | 4 次实测 min **24 / 13 / 27 / 26**，avg 28.3–30.0 | **FAIL** |
| 6s GIF | 640×360 / 30fps / **6.000s / 180 帧** | PASS |
| 回归 | 01/02/03/04/07 与 HEAD 逐像素 diff=0；05/06 因脚本随机属预期 | PASS |

### 阻塞项
1. **FPS**：本机后台 Lark/WebKit/XProtect 占 20–68% CPU；同机 T-009 基线也 `min 20/28 <30`，**未发现 T-010 回退**，但当前 build 不能签“Intel ≥30”，需洁净机复测；若仍低按报告 BUG-01 优化。
2. **16 人剪影 IoU 0.412**：结构性问题，需二次体型/专属剪影资产，交 T-012 裁决。
3. **walk 滑步 45.26px**：需脚锁定/根位移或踏步式 gait。
4. **阵容卡键盘不可达**：LineupCard 需 FOCUS_ALL + Enter/Space；解决 ←→ 与焦点导航冲突。
5. **公开外放另 BLOCKED**：T-013 设计 P0-1/2/3（首玩路径、角色卡/命名/3 存档/种子、阵容收藏/锁定）均未实现，T0–T8 无法执行。

### 媒体与提交
已通过 `cc-connect send` 发送 3 个代表性附件：16 人剪影编号图、walk 滑步接触表、6s GIF。`docs/task-plans/game-demos.md` 已回填 T-011 = done；`task.json` 的 commit_paths 已加入 `docs/qa-review/`、plan 和 3 个 QA 探针，交由 git_publisher 自动提交。
