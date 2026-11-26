# 长安城动作游戏美术评审（T-025 follow-up）

- id: T-20261121-043
- status: done
- finished: 2026-11-22T15:29:42
- log: `~/.cc-connect/tasks/done/T-20261121-043/worker.log`

## Result

# T-20261121-043 · 长安城动作游戏独立美术评审（T-025 follow-up）

**状态：done｜4.1 / 10 · 原型上沿 / 可玩 demo 下沿 · 内部 CONCERNS｜外放/商店素材 REJECT。**
未修改 `godot-changan-action/` 的代码、资产或文档；相对父任务 T-025 新增的是**独立视觉评审 + 3 张标注证据图 + 可复现测量脚本 + P0–P2 整改 brief**。

## 1. 交付物

| 路径 | 内容 |
| --- | --- |
| `docs/art-review/changan-action-review.md` | 结论先行；证据/方法；9 维评分表；外放硬门槛；Top 5 gaps；P0–P2 带参数 brief；按负责人分工；验收指标；风险；仍不足；Verdict |
| `docs/art-review/changan-action/01_readability_silhouettes.png` | 25% 缩略 + 玩家/泼皮纯黑剪影（填洞/最大连通域）+ 角色-背景 L*/WCAG 对比 + 1:1 局部 |
| `docs/art-review/changan-action/02_scene_hud_issues.png` | 02/06/08/03/01/09 六画面标注：HUD 压灯笼、近身相机、空广场、巫师帽/无框窗、标题 CTA、结算残留 HUD |
| `docs/art-review/changan-action/03_gameplay_contact_sheet.png` | 10s GIF 9 帧：双人重叠、命中闪过曝、击倒读作蹲下、5.2s 近裁面、Boss 摆拍、结算 |
| `docs/art-review/changan-action/measure_changan.py` | 复现 L* 直方图、角色/背景 WCAG 对比、UI 文本对比 |
| `docs/task-plans/game-demos.md` | T-043 状态 done、产出路径、后续整改 |
| `docs/experience/2026-11-22-changan-action-art-review.md` | 方法/踩坑沉淀（WCAG 必须用 Y 而非 L* 等） |

## 2. 核心结论与证据

| 项 | 结果 |
| --- | --- |
| 总分 / 档位 | **4.1 / 10**，原型上沿/可玩 demo 下沿；外放门槛 7.0 未达 |
| 纯黑剪影 | 玩家背面 167×327px **bell 形**（无手/腿/武器）；泼皮 180×293px chibi；同源 KayKit 共享骨架 + 色相 shader；Mage=阿禾/油贩、Rogue_Hooded=泼皮/闻九 |
| 角色/局部背景 | 玩家 **1.37:1**、04 玩家 **1.53:1**、泼皮 **1.34:1**、Boss **1.09:1**（均 <3:1）；ΔL* 4.6–12.3 |
| 夜景观感 | 02 夜街 83.1%、04 战斗 74.4%、08 Boss 96.6%、09 结算 96.1% 像素 **L*<10**；L*40–100 仅 0.5–7.8%，几乎全是 emissive |
| 命中反馈 | 05 敌人整只 **L*76.3 / p90 91.1**（地 8.7）；与地 9.29:1 但内部结构被抹平 |
| 相机/构图 | 06 近身相机压到 ~2m、玩家与钢蓝打手重叠；红预警圈 ~2.7× 身宽 + 白/蓝环三圈叠加；5.2s 敌人头顶近裁面；08 广场无鼓楼/火盆，只有 3 盏悬空灯笼 |
| UI | 正文 13.05–14.68:1 通过；CTA **1.53:1**、法律脚注 **2.46:1**、底部操作提示 **2.44:1**；“街灯 1/3”/操作提示重复；结算保留战斗 HUD |
| 原创/许可 | CC0 KayKit + manifest + CREDITS 完整；未发现参考游戏素材；系统 CJK 字体不随包（发布需 OFL 字体或法务确认） |
| 性能 | 沿用 T-025 自报 37.4/25.0 fps（Intel HD 6000，宿主噪声需干净机复测）；draws 198 / tris 56.6k / 3 实光成立 |

## 3. Top 5 gaps / P0–P2

1. **P0-1 角色剪影/阵营/武器**：拆友敌同模；玩家灯杆/短披肩、泼皮 0.65m 武器与宽肩、油贩油桶/斗笠、阿禾头巾/发髻/围裙、打手铁灰+1.6m 锤、Boss 2.1m/0.7m 角/1.4m 方铁尺/骨面具；命中闪改 additive rim ≤35% 面积、≤0.10s。
2. **P0-2 夜景明度/材质/场地**：L*<10 ≤65%、L*15–40 ≥12%；环境/月光/补光/雾参数；5 条材质 ramp + 特征线；窗框/2×3 格心；牌楼 3 间起翘檐；面摊/招幡；鼓楼+2 火盆；3 街灯+6 摊光池，不新增实光。
3. **P0-3 相机/反馈**：4.6m（Boss 5.2m）、过肩 0.45m、玩家屏高 24–28%、遮挡淡出 α0.25；预警圈 1.6× 敌宽/单圈；伤害数字 28px/≤3；结算/对话隐藏战斗 HUD。
4. **P1-4 HUD/对比/安全区**：顶部 scrim、面板 α≥0.82；目标单行+进度；删重复 toast；CTA `#FFD27A` 24px ≥4.5:1；底部提示 ≥4.5；OFL 字体。
5. **P1-5 唐风身份/展示**：檐口/斗拱/格心窗/幡/匾/灯笼骨；去巫师帽、VR 护目镜、鸟居直梁；重录 12–15s GIF（含点灯/翻滚/受击起身/Boss），1920 静帧用 0.9–1.0 scale 或 2× 超采样+FXAA。

P2 打磨：暗角/颗粒/灯闪/浮尘；拖尾/尘环/火花；印章/图标/章节卡；hero/25% 海报/trailer。

## 4. 验证

```bash
python3 docs/art-review/changan-action/measure_changan.py   # 复现 1.37/1.34/1.09/1.53/2.46/2.44 等数字
git status --porcelain godot-changan-action/                 # 无改动
```

- 3 张证据图已用 `cc-connect send -s <feishu session>` 发送成功（含简短结论）。
- `commit_paths` 已更新为：`docs/art-review/`、`docs/task-plans/game-demos.md`、`docs/experience/2026-11-22-changan-action-art-review.md`；待任务移入 `done/` 后由 `git_publisher` 发布（worker 不手动 commit）。
- 未重跑工程 smoke/fps；T-025 的 83/83、37.4/25.0 与 CC0 记录按自报采信，画面以 9 张 1920 截图、GIF/MP4 与 10fps/4fps 抽帧为准。

## 5. 风险与仍不足

- **P0 未做前不可外放**；内部可玩/工程验收可通过，但商店页/公开 demo 会被第一眼判为“同模换色 + 黑底发光”。
- 共享 KayKit 骨架、无音频、无实时阴影/SSAO、0.65 内部渲染是结构性限制；光靠道具/材质只能缓解，正式品质需原创网格（Tripo→Blender→GLB）与整套唐风形状语言。
- 证据数字基于 T-025 构建；整改后必须重拍并重跑测量，不能用旧图当整改后证据。
- 色盲、掌机/TV 安全区、4K/超宽、最终导出字体、真实长局手感均 **NOT ASSESSED**。
