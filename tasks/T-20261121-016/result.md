# Duelyst 复刻开发文档 + 跨引擎资产包（T-013 follow-up）

- id: T-20261121-016
- status: done
- finished: 2026-11-21T16:07:02
- log: `~/.cc-connect/tasks/done/T-20261121-016/worker.log`

## Result

## 结论

T-20261121-016 已完成：在**未改动任何玩法/UI/资产源文件**的前提下，为 `godot-card-tactics/` 补齐了可执行的开发规格、跨引擎移植文档、引擎无关资产包与纯 Python 切片/校验工具。`data/cards.json`、`scripts/`、`scenes/`、`assets/` 均无变更；Godot 冒烟仍为 `checks=65` + `CARD_TACTICS_SMOKE_OK`。

## 交付物

| 文件 | 内容 |
| --- | --- |
| `docs/DEVELOPMENT.md` | 项目结构、9×5 坐标/屏幕映射、单位与卡牌 schema、回合状态机、动作 API、全部规则、AI 评分、确定性/fingerprint、seed 777/20260227 测试向量、性能、限制、从零重写 11 步清单 |
| `docs/CROSS_ENGINE.md` | **A 数据 / B 算法 / C 渲染 / D 工具链** 四层拆分；Godot/Unity/Unreal/Three.js 映射表（坐标、格尺寸、图集、动画、相机、UI、RNG、深度、滤镜）；9 条移植契约 + 验收清单 |
| `docs/PORTABLE_ASSETS.md` | 35 PNG / 24 帧 JSON 全量清单、尺寸、帧数/动画、图集 schema、首帧名称/矩形、锚点/缩放、CC0 来源与各引擎导出方法 |
| `export/asset_manifest.json` | 35 资产、109 动画、1291 帧；路径、尺寸、SHA-256、全部帧名/矩形、用途、逐资产许可/来源、参考运行时 |
| `export/cards.json` | 16 卡 + 2 将军 + 双方套牌 + 规则常量；原 `data/cards.json` 保留不变 |
| `export/slice_atlas.py` | 无 Godot 依赖的 `frames` / `strip` / `contact` / `verify` 工具（Python + Pillow） |
| `export/build_exports.py` | 从源数据确定性重建 manifest 与 cards |
| `export/README.md` + `export/sample_contact_sheet.png` | 用法、实测输出、525×633 联系表（f1_general + fx_impact，2 个真实图集/4 个动画/16 帧） |

## 自检结果（实测）

| 检查 | 结果 |
| --- | --- |
| `python3 export/slice_atlas.py verify --manifest export/asset_manifest.json` | `MANIFEST_OK assets=35 atlas_assets=24 animations=109 frames=1291` |
| 独立复核 1291 个帧矩形/名称/边界 | 0 错误 |
| `frames` f1_general idle+attack | `frames=34 animations=2` |
| `strip` f2_onyxjaguar run | `atlas=614x104 frames=6`，sidecar JSON 一致 |
| `strip` 非统一帧 FX（fx_impact） | 18 帧/3 动画正常打包 |
| `export/build_exports.py` 重跑 | 字节级一致，counts 相同 |
| 文档相对链接 | 55 条，0 失效 |
| Godot headless 启动 | exit 0，无 ERROR/SCRIPT ERROR |
| Godot 冒烟 | `checks=65` / `CARD_TACTICS_SMOKE_OK` |
| 玩法文件 diff | `scripts/`、`scenes/`、`data/`、`assets/` 无变更 |

## 相对父任务新增

父任务交付可玩实现 + 简短 TECH/README；本轮新增**可执行移植规格**：完整规则/AI 公式、四引擎映射、确定性测试向量、逐资产 manifest、无 Godot 切片/校验工具、联系表证据。文档中已明确区分“项目实测 / 公开资料 / 移植推断”，并记录了 `hit→hurt`、`fx_impact` 默认动画、三张 tile 字节相同、帧尺寸不统一等移植边界。

联系表已通过 `cc-connect send` 发送；产出等待 `git_publisher` 按 `commit_paths`（`godot-card-tactics/`、`docs/task-plans/game-demos.md`）提交。
