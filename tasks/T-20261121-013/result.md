# 复刻 Duelyst 式卡牌战棋（CC0 资产）可玩 Vertical Slice

- id: T-20261121-013
- status: done
- finished: 2026-11-21T15:34:04
- log: `~/.cc-connect/tasks/done/T-20261121-013/worker.log`

## Result

## 结论

T-20261121-013 已完成：`godot-card-tactics/` 是一个可直接游玩的 9×5 卡牌战棋 vertical slice。干净 clone（无 `.godot/`）也能直接运行，不依赖编辑器预导入。65 项 headless 冒烟检查全部通过，真实 GPU 无 console 错误，最新版截图/MP4 已发送到飞书。

## 交付物

| 类型 | 文件 |
| --- | --- |
| 工程 | `godot-card-tactics/project.godot`、`scenes/main.tscn` |
| 规则 | `scripts/battle_core.gd`（纯逻辑）、`scripts/battle_ai.gd`（确定性 AI） |
| 表现/UI | `scripts/main.gd`、`board_view.gd`、`card_view.gd`、`unit_view.gd`、`atlas_anim.gd`、`mana_bar.gd`、`asset_loader.gd` |
| 数据 | `data/cards.json`（16 卡：12 随从 + 4 法术；双方 20 张套牌） |
| 工具 | `tools/smoke_card_tactics.gd`、`screenshot_card_tactics.gd`、`demo_card_tactics.gd`、`record_card_tactics.sh`、`perf_card_tactics.gd` |
| 文档 | `README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md` |
| CC0 资产 | `assets/duelyst_cc0/`（60 个源文件 / 约 1.1MB；LICENSE + SOURCE） |
| 媒体 | `docs/shots/01_board..05_win.png`（5×1920×1080）、`docs/card_tactics.mp4`（10.43s / 1280×720 / 30fps）、`docs/card_tactics.gif`（800×450） |

任务规划 `docs/task-plans/game-demos.md` 中 T-20261121-013 已更新为 done + 产出摘要。未修改其他项目，未自行 commit（交给 git_publisher 按 commit_paths 提交）。

## 关键参数

- 棋盘：9×5，玩家将军 `(4,4)`、AI `(4,0)`；格 88px，棋盘原点 `(236,104)`；将军 20 HP / 2 ATK。
- 逻辑 1280×720，GL Compatibility；截图用 1920×1080 SubViewport + 根节点 1.5×。
- 手牌 104×144；6 张时中心 640、间距 118、扇形 ±5.5°；悬停 scale 1.34。
- 单位精灵 scale 1.22（将军 1.34）；FX 缩放按动画配 0.62–2.3。
- 动画：`idle/run/attack/hit/death`；回退 `hit→hurt`、`idle→breathing`、`attack→cast`；帧率 idle 8 / run 13 / attack 17 / hit 15 / death 14 / FX 24。
- 规则：法力 1→9、每回合抽 1、手牌上限 6、每回合换牌 1 次、召唤相邻、移动 1 格、攻击 1 次；远程同行/列 2 格且中间阻挡；嘲讽、疾行、登场治疗。
- 资产来源：`t73liu/open-duelyst-assets` commit `9fd0a16b611be8c9b991806ec5a6f602aa981823`，CC0 1.0；未使用 Duelyst 名称/Logo 作为品牌。

## 自测结果

| 项目 | 结果 |
| --- | --- |
| `godot --path godot-card-tactics --headless --quit-after 600` | exit 0，无 ERROR/SCRIPT ERROR |
| `godot --path godot-card-tactics --headless -s tools/smoke_card_tactics.gd` | `checks=65`，末行 `CARD_TACTICS_SMOKE_OK` |
| 真实 GPU `--resolution 1280x720 --quit-after 600` | exit 0，console 仅引擎/适配器信息，0 错误 |
| 截图工具 | 5 张 1920×1080，`CARD_TACTICS_SHOTS_OK` |
| 录像 | 10.43s，1280×720@30fps，MP4 1.1MB / GIF 1.5MB |
| 性能（Intel HD 6000，并发负载） | 待机 avg 62.2 / min 42；AI 行动 avg 55.7 / min 40 FPS；早前空闲复测 118 / 92 |
| 干净 clone（无 `.godot/`） | headless、smoke、GPU、截图全部通过 |

## 已知风险/限制

- AI 为确定性单层贪心，能完整打完但无长线规划；不使用换牌。
- 远程按需求简化为直线 2 格 + 中间阻挡，不是原版完整视线/AOE。
- 中文 UI 依赖系统 CJK 字体，未内置字体文件。
- 贴图为源码运行时按 PNG 字节加载；导出 PCK 需包含原始 PNG 或改回导入资源。
- 演示截图/视频是摆拍局面，玩家手牌特意放了一张风间法术以展示两阵营卡框；实际玩家套牌仍是晨光 + 中立。
- FPS 受窗口遮挡和其他并发 worker 影响明显；已记录多轮真实采样，最低仍高于 30。

媒体已通过 `cc-connect send` 发送：最终版为棋盘 + 凤火截图 + 10.43s MP4。
