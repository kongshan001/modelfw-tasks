# 纸娃娃技术/性能/AA（Game Engineer）

- id: T-20261120-010
- status: done
- finished: 2026-11-20T23:23:16
- log: `~/.cc-connect/tasks/done/T-20261120-010/worker.log`

## Result

## T-20261120-010 · 纸偶工坊 技术/性能/AA — 完成

### 1. 技术项

| 项 | 实现 |
| --- | --- |
| P0-2 缩略图 AA | `DollThumbnail` 全量改为 **2× SubViewport 超采样**：视口 / 绘制尺度均 ×2，外层 `TextureRect` 显式 **Linear**、无 mipmap；覆盖 16 阵容卡、8 向罗盘、4×3 动作卡 |
| mini 细节预算 | 外轮廓 1.29px；结构线/细节线归零；木纹/缝线/铆钉/睫毛/轮廓光不画；眼/嘴/眉保留最小可读尺寸；圆/弧段数减半、省略折角圆头 |
| 一次性烘焙 | 外观签名 + 时钟缓存，签名不变不重画；渲染 2 帧后 `UPDATE_DISABLED`，smoke 校验 16/16 baked |
| 烘焙成本 | 逐只测量：卡中位 **7.99ms** / p90 **10.40ms** / max **12.04ms**；对照页 p90 **10.53ms**（预算 16ms；p90 判定，max 受后台调度影响照实输出） |
| 技术穿帮 | 卡片接触影纵向 0.72×、底部留白 2→4px，修掉阴影被 85px 预览下缘裁平；无头/脚裁切 |
| 性能 | 色板按 primary 缓存、mini 几何预算收紧、启动不烘焙默认纸偶；超采样只增加一次性填充成本 |
| 未回归 | 同机位 `01_studio.png` 试衣镜 + 衣柜区域与 T-009 **逐像素 diff = 0**；只有阵容卡区域变化 |

### 2. 指标（Intel HD Graphics 6000 / 1280×720 / GL Compatibility）

- `tools/verify.sh`：**PASS**，`PAPERDOLL_FPS samples=[30,31,30,31,30,33,31] steady_min=30.0 steady_avg=31.0`
- 低负载复跑：min **33.0** / avg **33.3**
- FPS 对照：T-009 baseline（git worktree HEAD）稳态 min 32.0 / avg 32.0–32.8；T-010 无系统性回退。临时把 `SUPERSAMPLE` 调 1 对照，稳态 min 31–32，说明超采样填充不是瓶颈。
- 美术指标重算与 T-009 一致：墨色族 7.02%、色数 85、ΔL* 32.0、8 向正/背 IoU 0.695、16 人剪影 0.412、随机色彩 10/10。

### 3. 验证输出

```text
headless --quit-after 600     PASS（无 SCRIPT ERROR / Parse Error）
PAPERDOLL_SMOKE_OK slots=17 variants=83 dirs=8 actions=4 presets=16 cards=16 baked_cards=16 ... missing_textures=0
PAPERDOLL_SHOTS_OK            7 张真机 PNG
PAPERDOLL_SHOWCASE_OK         hero / compass / poster_16 / 180 帧
PAPERDOLL_SHOWCASE_GIF_OK     640×360 / 30fps / 6s
PAPERDOLL_METRICS_OK
PAPERDOLL_BAKE_OK             card_median=7.99 / p90=10.40 / max=12.04ms；overlay p90=10.53ms
PAPERDOLL_VERIFY_OK
```

> 采样口径：perf 改为 7×1s 并丢弃首秒暖机样本；`verify.sh` 改为**先测 FPS 再截图**（截图进程退出后的 GPU/WindowServer 清理曾把紧随其后的采样压到 28–29）。原始 7 个样本照实打印；后台 XProtect/WebKit 尖峰时整段仍可能 <30，已在文档中注明。

### 4. 改动文件

- 代码：`scripts/ui/doll_thumbnail.gd`、`scripts/ui/lineup_card.gd`、`scripts/doll/doll_renderer.gd`、`scripts/doll/draw_kit.gd`、`scripts/main.gd`
- 工具：`tools/smoke_paperdoll.gd`、`tools/perf_paperdoll.gd`、`tools/verify.sh`
- 文档：`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`docs/agency/T-20261120-010-paperdoll-aa.md`
- 证据：`docs/shots/aa/01_card_aa_compare_4x.png`（before/after 4× 裁切）、`docs/shots/aa/*`、重拍 `docs/shots/01–07`、`docs/shots/showcase/*`、`docs/metrics/*`

### 5. 限制 / 移交

1. FPS 余量小（稳态 30–33）；后续再加实时层建议试衣镜 24Hz→20Hz 或预烘焙部件。
2. 随机阵容 16 卡仍同帧重烘焙（一次性尖峰）；未做逐帧排队，保持即时换装反馈。
3. 烘焙判定用 p90 ≤16ms；后台负载下 max 偶发 17–27ms（OS 调度尖峰），原始值保留。
4. 2× + Linear 在 4× 裁切下是 1px 软边（AA 结果），不是 1× 阶梯。
5. 16 人剪影 IoU 0.412 未达 0.30（T-009 既有结构性问题，归 T-012 决策）；本任务未改美术设定。
6. 未做 QA 最终放行（T-011）与独立美术复评（T-012）；`docs/art-review/` 未改动（不在 commit_paths）。

**媒体**：已通过 `cc-connect send` 发送 3 张代表性附件（AA 4× 对比、01_studio、04_directions）。
