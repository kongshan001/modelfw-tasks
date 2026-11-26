# 纸娃娃美术评审 + 美术 agent 提示词库

- id: T-20261120-007
- status: done
- finished: 2026-11-20T18:37:19
- log: `~/.cc-connect/tasks/done/T-20261120-007/worker.log`

## Result

## 1. 当前分数与结论

**4.2 / 10，不达“可外放给玩家体验”的美术门槛。** 公开试玩门槛按 7.0 计，差 2.8；P0 全做完约 6.0–6.2，P0+P1 约 7.4–7.6。参考片 `BV1dbxc6aEyU` 目测 8.3 级（同一 rubric，非官方分）。

| 维度 | 权重 | 当前 | 目标 |
|---|---:|---:|---:|
| 轮廓/剪影 | 15% | 3.5 | 7.5 |
| 色彩与明度 | 12% | 4.0 | 7.5 |
| 材质语言 | 10% | 2.5 | 7.0 |
| 光照与氛围 | 10% | 2.5 | 7.0 |
| 构图与镜头 | 10% | 5.0 | 7.5 |
| 角色与动画 | 15% | 3.5 | 7.5 |
| UI 可读性 | 10% | 6.5 | 8.0 |
| 风格统一性 | 8% | 6.0 | 8.0 |
| 模块化换装可读性 | 10% | 5.0 | 8.0 |
| **加权总分** | **100%** | **4.2** | **7.5** |

一句话：**系统架构是加分项，画面仍是“工程样机的彩色贴纸”。UI 比角色更专业，反而放大了角色的不足。**

## 2. P0 / P1 / P2 关键项

**P0（外放明显掉档，5 项）**
- **P0-1 重墨平涂**：墨色族占角色包围盒 **21.1%**、外/内轮廓同为 **6.7px**、量化 **53 色 vs 参考 357**；皮肤/纸面 **2.05:1**、青绿/纸面 **2.83:1**。改：外轮廓 2.4–3.0px、内结构 1.2px、细节 0.8px；五档色阶（文中给全 hex）；眼/头宽 17.7%→20–22%。
- **P0-2 缩略图无 AA**：95px 高、`msaa_2d=DISABLED`、0.56× 绘制、细节全保留 → 硬边 + 糊。改：2× SubViewport 超采样 + Linear + mini 模式删 <1.5px 细节。
- **P0-3 剪影同质**：16 人共用一具身体/站姿；**4/16 无帽**、6/16 同深发色；剪影 IoU 精选 0.40 / 随机 0.52（p90 0.72）。改：每人 ≥1 个超身体 18px 的破形件；武器可见 ≥24px；60/30/10 色板；随机先选 scheme。
- **P0-4 8 向/4 动作不可信**：**正面 vs 背面剪影 IoU 0.818**，相邻方向 **5/8 >0.80**；背向两臂消失、手套悬空；斩击 `#fff5d6` 对纸面 **1.07:1** 隐形；动作弹层只有单帧。改：yaw 0/0.55/1.0、肩窄 0.36、头前探 5.2；背向补双臂/后发/披风褶；斩击换 `#ffd27a/#e86a5c` 三层；动作 8 keys + 3 关键帧展示。
- **P0-5 舞台无光**：阴影是 alpha 0.16 平椭圆；太阳盘与头同亮；无主光/轮廓/接触影。改：左上 35° 暖主光、右侧 2px 轮廓、两层接触影、10% 暗角、纸面降 6–8 L*。

**P1（品质线）**：P1-1 纸艺落地（纸纤维/切边/层影/黄铜两脚钉）；P1-2 UI 对比度（白/珊瑚 3.16、白/青绿 3.32、MUTED 3.54，全部低于 4.5:1；9px 中文；`z 40` 外露）；P1-3 17 层“层视”与分组；P1-4 随机色彩纪律；P1-5 干净舞台 hero/海报/6s GIF（05/06 还是随机阵容，不能当对外物料）。

**P2**：字体（Smiley Sans 得意黑 OFL-1.1）、纸张页面、动作变体、音画、可访问性、营销素材、AA 性能护栏。

## 3. 网上调研到的可复用模式

- **Images decide, numbers measure**：先看目标尺寸，再测。源自 SpriteKiln（MIT）的评审顺序：剪影→头脸→brief 保真→材质→动画→风格→QA，最多 8 条修正。
- **纯黑剪影一票否决**、25% 缩略图、形状语言、相机距离测试（Creatune，© 方法引用）。
- **角色 rubric**：头不是球、发有发束不是帽盖、must-keep 特征逐视图、cast differentiation、动画预备/冲击/跟随。
- **美术 bible 9 节 + gate verdict**（Donchitos，MIT）：APPROVE / CONCERNS / NOT ASSESSED。
- **fail-closed QA 门禁**（Silver Monkey / Nasty Rodent，© 方法引用）：文件卫生→资产完整性→引擎就绪→视觉 pass→发布证据，单一决策人。
- **WCAG 2.2**：小字 4.5:1、大字 3:1、非文字 UI 3:1。
- **AI 批评 prompt 的结构**（Neura.market / nbprompt，© 结构提炼）：整体→构图→色彩→技法→优点→改进→评分；证据+效果；3–6 个最严重问题；不编造画面外内容。
- **角色 sheet identity lock / drift checklist**（Prompt2Love，© 结构提炼）：8–12 个可检查特征逐视图锁死。

## 4. 新增 / 修改文件

- `docs/art-review/paperdoll-art-review.md` — 严格评审、分数表、P0–P2、整改参数、验收指标、风险、仍不足。
- `docs/art-direction/art-agent-prompt-pack.md` — 12 个来源 + 许可、10 条模式、**6 个可复用中文模板**（评审 / brief / 角色模块化 / QA 门禁 / 参考片拆解 / 外部资产接入）。
- `.claude/agents/game-art-director.md` — 改为通用美术总监；保留严格评审、P0–P2、证据、参数、WebSearch/WebFetch。
- `docs/art-review/01_annotated_studio.png`、`02_direction_silhouettes.png`、`03_lighting_mock.png`、`04_ui_contrast.png`、`05_annotated_lineup.png`。

**未修改** `godot-paper-doll/` 代码；未触碰其他项目/plan。`commit_paths` 已核对为 `docs/art-review/`、`docs/art-direction/`、`.claude/agents/game-art-director.md`、`docs/task-plans/game-demos.md`（plan 由 dispatcher 更新）。工作区里 `godot-battle/` 的改动来自其他并行任务，本任务未触碰。

## 5. 验证 / 媒体

- 看过 6 张实机截图、`paperdoll.mp4` 逐帧、参考片 10/20–32/37–41/45/60s 抽帧；测量了墨色族占比、描边宽度、量化色数、8 向/阵容剪影 IoU、WCAG 对比度。
- 已用 `cc-connect send` 成功发送 3 张代表图到飞书：`01_annotated_studio.png`、`02_direction_silhouettes.png`、`03_lighting_mock.png`。
- 未手动提交；等待 `git_publisher` 按 commit_paths 提交/推送。

**仍不足**：即使 P0/P1 全做完，叙事/身份、真正的纸材质管线、authored 动画、2.5D 8 向的侧背限制、游戏循环/onboarding、无障碍/本地化仍未解决。**现在不是可外放状态；最高 ROI 是先 P0-2（1–2 天）再 P0-1（3–5 天），然后 P0-3/P0-5；P0-4 决定“8 向”卖点是否成立。提示词库不是替身，真正的提升要靠 P0-1/P0-3 的重绘。**

Sources:
- [SpriteKiln art-direction checklist](https://github.com/LucasJRamos/spritekiln/blob/main/docs/agent/art-direction.md) — MIT
- [Donchitos/Claude-Code-Game-Studios](https://github.com/donchitos/claude-code-game-studios) — MIT
- [Creatune · Character silhouette and readability](https://www.creatuneagency.com/en/blog/character-silhouette-and-readability/) — ©（仅方法引用）
- [Silver Monkey · Game art preflight checklist](https://silvermonkey.studio/game-art-preflight-checklist-review-loop-throttling/) — ©（仅方法引用）
- [Nasty Rodent · QC for Outsourced Game Art](https://nastyrodent.com/quality-control-for-outsourced-game-art-building-gates-that-actually-catch-problems/) — ©（仅方法引用）
- [W3C WCAG 2.2 SC 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) — W3C 标准
- [Neura.market AI art critique prompt](https://www.neura.market/directories/chatgpt/prompts/ai-art-critique-prompt-template-expert-feedback-on-composition-color-technique-style) — ©（仅结构提炼）
- [Smiley Sans 得意黑](https://github.com/atelier-anchor/smiley-sans) — SIL OFL 1.1
