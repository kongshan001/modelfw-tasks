# 原创角色眨眼动画能力测试（Blender 形态键）

- id: T-20261125-011
- status: done
- finished: 2026-11-25T22:20:23
- log: `~/.cc-connect/tasks/done/T-20261125-011/worker.log`

## Result

T-20261125-011 完成：在原创 qinghe 上实做了一次眨眼（几何眼睑 + 形态键），**27/27 自动检查通过**，媒体已发飞书。

**结论**
- qinghe / taoyao 都是贴脸 decal 眼，**无眼睑骨、眼睑几何或表情形态键**；已新建 `Qinghe_BlinkLids`（522 verts / 392 quads，刚性绑 `head`），删除原静态睫毛 56 faces，并由可动睫毛带在 Open 状态逐点复刻。
- 上/下睑中央覆盖 **81.98% / 18.02%**；闭眼线 `meet(u)=1.0995+0.0355u²` 两端收到眼角；无穿模、无白缝、不碰眉/刘海。
- 形态键：`Blink_Half`、`Blink_Closed` + 左右 `_Half`/`_Closed`，共 7 keys / **6 个 GLB morph targets**（同一网格，一个 weights 通道）。眼睛/瞳孔/高光不缩放，只在闭眼时被遮挡。
- **关键修正**：直接 Open→Closed 的中间态离面只有 **5.57 mm**（高光 8.2 mm，会穿出）。改为“投影 Half + Open→Half→Closed 两段驱动”后，混合最小离面 **9.43 mm**，高光稳定。
- 节奏：**24 fps / 7.0 s / 168 帧 / seed 20261127**；4 次眨眼（帧 14、61、71、131，61+71 为双眨），hold 2/1/1/1 帧，右眼 +1 帧错开 ×2；`p_double=0.08`，200 窗口实测 **7.03 对/100 次眨眼**。
- 导出：`qinghe_blink.glb` 7.33 MB；animation `Blink_Loop` 7.0 s / 168 采样 / 22 joints / 3 贴图。**Godot 4.6** 导入 6 blend shapes + 6 条轨道并成功运行时 `set_blend_shape_value`；**Blender 回导** 6 targets、帧 1→17 位移 73.9 mm。
- 渲染：1024² 睁/半/闭（正/3-4）；512² 7 s MP4/GIF；**180 px 全身**目标尺寸下眼部 ROI **40.2%** 像素变化 >30/255；Open 与原特写均值差 **1.42/255**。

**交付**
- `agent-probes/blink-test/`：`qinghe_blink.blend`（压缩后 4.45 MB）、`qinghe_blink.glb`、MP4/GIF、联系表/关键帧/节奏图/目标尺寸图、`blink_validation.json` 等。
- `tools/blender_blink/`：7 个可复跑脚本（构建/渲染/媒体/GLB 解析/回导/验收/节奏生成）。
- `docs/BLINK.md`：结构、眼睑设计、形态键、节奏、常见坑、导出、验证、复用清单；blink-test README、qinghe README、探针报告、任务计划、experience 已更新。

**已发送媒体**：3 张图（前后×睁/半/闭联系表、关键帧条、180 px 目标尺寸）+ 1 个 7 s MP4。

**边界 / handoff**
- 不是生产级眼窝/结膜；闭眼线继承原睫毛厚度、偏粗；无眉/颊联动、眼神 look-at、口型；Outline 反壳不含新眼睑。
- Godot 只做 headless 导入验证，未做 GPU 回放；建议 `game-engineer` 补 60 fps/相机距离/深度测试，`game-qa-lead` 按 180 px 与 60 px 两档复核。
- taoyao 同构未重复搭建（改眼中心/尺寸即可）。
- commit_paths 已更新为上述资产/工具/文档路径；`git_publisher` daemon 正在运行，任务落 `done/` 后自动提交推送。
