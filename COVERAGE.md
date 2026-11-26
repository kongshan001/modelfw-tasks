# Git 覆盖报告

> 由 `tools/sync.py` 自动生成。统计对象是派发台账，不代表代码产物的完整度。

## 汇总

| 项目 | 数量 |
| --- | --- |
| 任务总数 | 84 |
| done | 73 |
| failed | 9 |
| running | 2 |
| 有任务 ID commit | 68 |
| 其中 publisher=published | 66 |
| 其中 publisher=no_changes（已有 commit） | 2 |
| 未发布（failed） | 9 |
| 未提交（旧任务 skipped） | 5 |
| 派发中（running） | 2 |

## 未按任务 ID 发布的记录

| 任务 | 状态 | 标题 | Git 状态 | 说明 |
| --- | --- | --- | --- | --- |
| `T-20261126-002` | running | 复刻 2D 太阳/月亮动态影子（零额外灯光） | missing | 派发中，完成后由 git_publisher 发布 |
| `T-20261126-001` | running | 复刻 2D 海/河/湖共用 1 个水面 Shader（零额外网格） | missing | 派发中，完成后由 git_publisher 发布 |
| `T-20261123-002` | done | 鬼灭 P2 模型本地接入长安城动作 Demo（不入库） | skipped | 明确不入库（第三方模型/IP） |
| `T-20261123-001` | failed | 3D 角色动画方案对比（Mixamo vs 商业/开源/AI 动捕） | missing | 失败任务，无产物发布；仅保留记录 |
| `T-20261121-045` | failed | Tripo 高质量图生 3D 工作流调研 + 鬼灭主角私有测试 | missing | 失败任务，无产物发布；仅保留记录 |
| `T-20261121-039` | failed | 波次生存 Vertical Slice（T-038 follow-up） | missing | 失败任务，无产物发布；仅保留记录 |
| `T-20261121-031` | failed | 美术 Agent Blender 二次元能力建设（T-029 follow-up） | missing | 失败任务，无产物发布；仅保留记录 |
| `T-20261121-028` | failed | 调研 · AI 半成品游戏 4 步抢救法 | missing | 失败任务，无产物发布；仅保留记录 |
| `T-20261121-020` | failed | 调研 · Godot 程序化地图生成技术方案与优秀案例 | missing | 失败任务，无产物发布；仅保留记录 |
| `T-20261121-008` | failed | 复刻 Flow Field 流场寻路群体寻路 Demo | missing | 失败任务，无产物发布；仅保留记录 |
| `T-20261120-008` | failed | 纸娃娃美术整改（P0+P1） | missing | 失败任务，无产物发布；仅保留记录 |
| `T-20261120-004` | failed | 木头人 17 槽位纸娃娃角色系统复刻 | missing | 失败任务，无产物发布；仅保留记录 |
| `T-20261119-008` | done | 齐天大圣·极意（游戏级可玩版） | skipped | 产物 `godot-wukong-ultimate/` 已入库（无任务 ID commit） |
| `T-20261119-007` | done | Reelward 美术升级（T-002 follow-up） | skipped | 产物更新在 `godot-slot-defense/` 已入库（无任务 ID commit） |
| `T-20261119-005` | done | Water Pro + Three.js 体积云复刻 | skipped | 产物 `threejs-water-clouds/` 已入库（无任务 ID commit） |
| `T-20261119-004` | done | 拆解 Windows 双击安装 APK 的开源项目 | skipped | 调研类；结论在 result.md，无独立代码目录 |

## 说明

- `published`：git_publisher 已按 `commit_paths` 提交并推送。
- `skipped`：2026-11-19/23 的早期任务没有 `commit_paths`；其中 3 个的可玩产物已由后续提交入库。
- 9 个 failed 任务没有 git.json，只在调度器目录保留 `result.md`；本台账已全部收录。
