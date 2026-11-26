# 复刻 Opus 5.5 长安城动作游戏 · 设计规格（Game Designer）

- id: T-20261121-024
- status: done
- finished: 2026-11-21T19:18:25
- log: `~/.cc-connect/tasks/done/T-20261121-024/worker.log`

## Result

已完成 T-20261121-024 设计交付。**未修改任何游戏代码/资产，未做 QA/美术评审**（角色边界）。

## 1. 结论

- **原创致敬版《灯下客：长安一夜》**：10–15 分钟、1 条长安风夜街、4 个原创角色（沈灯/阿禾/闻九/霍三更）、3 场战斗、1 个短 Boss、3 个剧情 beat。
- **差异化钩子**：街上的 **3 盏街灯** 会直接改变 Boss 二阶段“熄灯”的黑暗程度与可读性——探索不是收集，是改战局。
- **质量目标**：策划主观 rubric **7.6/10**（公开试玩门槛 7.0）；P0 只做 3 件：拳脚落地、夜街成立、故事收口。**P0-1 打击感不过就停内容。**
- **原创边界**：原作者 5 个角色（豆姐/梁子/老马/提伯/阿迪王）只出现在拆解/对比表，**不进游戏内容**；不使用 PINOC/JST-2 splat、上传视频舞蹈、原作者任何图/模型/动画/音频。
- **事实口径**：作者“一天做出完整游戏”按自述标注，**未见独立 build/试玩**；PINOC JST-2 原生角色为 Gaussian splat 而非标准网格（第三方评测），不适合 Godot 网格管线，因此采用 **Tripo → Blender → GLB**。

## 2. 交付文件

| 文件 | 内容 |
| --- | --- |
| `docs/design/changan-action-remake-spec.md` | 主规格：原作拆解、体验支柱/循环、16 个差异化方案评分与 Top3、P0、战斗/剧情/关卡/UX 规格、技术/资产、验收、风险、与原作差异、来源 |
| `docs/design/changan-action-remake-loop.svg` | 一页核心循环 + 三盏灯 + P0/验收 + 原创边界 |
| `docs/design/changan-action-remake-priority.md` | P0/P1/P2 排期与砍内容规则 |
| `docs/design/changan-action-remake-acceptance.md` | 截图机位/时间点、FPS/战斗探针、盲测协议、证据命名 |
| `docs/shots/changan-level-map.svg` | 夜街 90m 俯视布局：3 区、3 战、3 灯、NPC/Boss、相机/边界 |
| `docs/shots/changan-hud-combat.svg` | 1280×720 HUD 全集示意：血/气/目标/Boss/连击/锁定/交互/伤害数字 + 对话/结算状态 |

> 三张图均为原创设计示意图，**不是实机截图**；SVG 可直接浏览器打开/打印。

## 3. 关键规格摘要

- **战斗**：刺拳（6f 起手）/踢击（14f）/3 连 J-J-K（末击击倒）/翻滚（0.45s，i-frames 0.08–0.30s）/击倒/起身/胜利；hitstop 2–8f、震屏 trauma 0.08–0.28、命中闪、伤害数字、锁定/自动朝向。
- **敌人**：泼皮（2 连挥）、油贩（掷油瓶+火）、打手（砸地/冲撞）+ Boss 霍三更（铁尺三连/扫堂/撒油；二阶段熄灯+火油冲锋）；攻击令牌保证 1vN 不同时糊脸。
- **关卡**：Z=0 牌楼 → Z=18 战斗 1 → 面摊/灯 1 → 灯 2 → Z=45 战斗 2 → 灯 3/闻九 → 鼓楼广场 Boss；实光 ≤5、30 盏 emissive 灯笼、无实时阴影、雾、5 层背景。
- **剧情**：黑灯油 → 烧街夺契 → 留手/了结；字幕、目标条、2–4 句对话、结算统计；“完整”指 10–15 分钟有头中尾，不是 10 小时 RPG。
- **技术**：Godot 4.6 GL Compatibility；1280×720 默认/1920×1080 支持；Intel HD 6000 avg ≥30、min ≥20；无实时阴影/glow/SSAO/SSR；Tripo 参考图/许可/job ID 全记录，key 只走 `TRIPO_API_KEY`。

## 4. 需要 runner 执行（本 worker 无 shell 工具）

我无法直接执行 `cc-connect send` 或 `git_publisher`，请 runner 处理：

```bash
# 建议发 1–2 张：一页循环 + HUD（SVG 若不被接受，先转 PNG）
rsvg-convert -w 1600 docs/design/changan-action-remake-loop.svg -o /tmp/changan-loop.png
cc-connect send --image /tmp/changan-loop.png

rsvg-convert -w 1600 docs/shots/changan-hud-combat.svg -o /tmp/changan-hud.png
cc-connect send --image /tmp/changan-hud.png

# Git（若调度器未自动发布）
python3 tools/git_publisher.py status
python3 tools/git_publisher.py publish-all
```

建议 `commit_paths`：

```text
docs/design/changan-action-remake-spec.md
docs/design/changan-action-remake-loop.svg
docs/design/changan-action-remake-priority.md
docs/design/changan-action-remake-acceptance.md
docs/shots/changan-level-map.svg
docs/shots/changan-hud-combat.svg
docs/task-plans/game-demos.md   # 由调度器更新状态时
```

## 5. 风险 / 待实测（不猜）

- 打击感、Boss 难度、夜战可读性、Intel FPS、角色 Tripo 产出质量均标为 **待实测**；验收用 T0–T9 + FPS/战斗探针，不用“看起来更好”。
- 最大风险：打击感不成立、范围膨胀、角色管线/许可延期、夜战太黑、性能不足。对应 kill criteria 已写入主规格 §14。

## Sources

- [今日头条视频（任务来源）](https://m.toutiao.com/is/okzTCC-hX6g/)
- [X @akokoi1 原帖](https://x.com/akokoi1/status/2112365119187591189)
- [aigamehot 报道](https://aigamehot.com/items/mn3z27gwfachvj2p49o041bjk)
- [Viggle JST-2 官方研究页](https://viggle.ai/research/jst2-character)
- [Viggle JST-2 第三方评测摘要](https://toolradar.com/tools/viggle-jst-2)
- [Sifu](https://store.steampowered.com/app/2138710/Sifu/) · [Yakuza 0](https://store.steampowered.com/app/638970/Yakuza_0/) · [Sleeping Dogs DE](https://store.steampowered.com/app/307690/Sleeping_Dogs_Definitive_Edition/) · [黑神话：悟空](https://store.steampowered.com/app/2358720/Black_Myth_Wukong/)
- [Tripo](https://www.tripo3d.ai/) · [Poly Haven CC0](https://polyhaven.com/license) · [Noto Sans SC OFL](https://fonts.google.com/noto/specimen/Noto+Sans+SC)
