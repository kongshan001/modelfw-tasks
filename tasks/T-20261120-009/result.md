# 纸娃娃美术实现（Game Artist）

- id: T-20261120-009
- status: done
- finished: 2026-11-20T22:34:13
- log: `~/.cc-connect/tasks/done/T-20261120-009/worker.log`

## Result

## T-20261120-009 · 纸偶工坊美术实现完成

### 1. P0/P1 完成情况

| 项 | 状态 | 实现摘要 |
| --- | --- | --- |
| P0-1 渲染语言 | 完成 | L0 外轮廓 1.15 local（2.4px@2.1×）/ L1 0.55× / L2 0.40 local；内层 outline 0/0.28–0.58×；五档 ramp + 木/布/皮/金/纸材质；去掉每件粗黑边；脸 20–22% 眼径、眉/鼻/嘴/下巴 shade |
| P0-3 剪影 | 完成（指标部分见下） | 16 预设逐个重排：叶冠/尖帽/皇冠/角耳/天线/翅膀/龟壳/灯笼/长杖/长披风/气场；剑 52 local 外倾 0.30 rad；60/30/10 色彩；8 套 outfit scheme；body build 0.90/1.0/1.08/1.16 |
| P0-4 8 向/4 动作 | 完成 | yaw 0/0.55/1.0；肩 −36%、髋 −72%、头前探 5.2 local、远/近臂错位、侧身 x 压缩 1.0/0.835/0.62；背面兜帽+肩披+双臂+后发+刀鞘+V 披风；walk 8 keys + 脚掌滚动；attack 蓄力停顿 + 3 authored keys + 三层斩击；hit 后脚退 6 local |
| P0-5 舞台光 | 完成 | `#f4ddc0→#e4c7a5` 渐变、左上暖光池、太阳左上 15%、10% 暗角、纸纤维；接触影 223×34 + 168×32；暖/冷轮廓光；ΔL* 32.0 |
| P1-1 纸艺 | 完成 | 1.5px 层影、4% 纸纤维、切边色、黄铜两脚钉 |
| P1-2 UI | 完成 | 中文最小 11px；激活态 `#b23c33/#2f7a6b/#6c5490`（白字 5.76/5.01/6.24）；FOCUS_ALL + 2px 焦点环；删 `z 40`；组合数 `9.0×10²⁶`；8 向罗盘、4×3 动作关键帧 |
| P1-3 层视 | 完成 | 「层视」展开 17 层、选中槽高亮、其余 42%；`07_layer.png` |
| P1-4 随机纪律 | 完成 | 先选 scheme 再分槽；10/10 次 ≤3 色相簇 |
| P1-5 物料 | 完成 | hero / 8 向罗盘 / 16 人海报 / 6s 640×360@30fps GIF；固定 16 预设 |

### 2. 关键视觉参数

- 线宽：外轮廓 2.4px @2.1×、结构线 1.3px、细节 0.8px；mini 外轮廓 1.29px @0.56×。
- 色阶：评审 5 档 hex 全部进 `DrawKit.RAMPS`；另派生 6 组相邻色；木/布/皮/金/纸独立材质。
- 舞台：`#f4ddc0→#e4c7a5`；暖光池 `#fff3d6`；暗角 10%；太阳 15%；接触影下移 2px。
- 8 向：yaw 0/0.55/1.0；x 压缩 1.0/0.835/0.62；背面披风 ±40 local、兜帽/肩披、后发 3 缕。
- 动作：walk 0.82s/8 keys/±0.55 rad；attack 1.05s（0.28–0.40 停顿）；斩击 `#8f3030` 4.6px + `#b23c33` 2.6px + `#ffd27a` 2.0px，半径 46–58 local。
- 层序：17 槽 z 不变；背向披风 +54、背饰 +47、武器 −60；层视偏移 `(4.6, 5.2)×(i−8)`。

### 3. Before/After 与指标文件

- 对比：`docs/art-review/before/` → `docs/art-review/after/`
  - `01_before_after.png`、`01_face_4x.png`、`01_card_4x.png`、`01_studio_25pct.png`
  - `03_actions.png`（4×3 关键帧）、`04_directions.png`（8 向罗盘）、`07_layer.png`
  - `silhouettes_16.png` / `_25pct.png`、`directions_compass_silhouette.png`
  - `showcase_hero.png`、`showcase_hero_layers.png`、`showcase_compass.png`、`showcase_poster_16.png`、`showcase_6s.gif`
  - `metrics_summary.json`
- 指标实现记录：`docs/art-review/paperdoll-art-pass.md`
- 原始指标/渲染：`godot-paper-doll/docs/metrics/summary.json`、`docs/shots/showcase/`

| 指标 | 目标 | 实测 | 判定 |
| --- | ---: | ---: | --- |
| 墨色族 / 角色 bbox | ≤9% | **7.02%** | PASS |
| 量化色数 | ≥80 | **85** | PASS |
| 角色/舞台 ΔL* | ≥25 | **32.0** | PASS |
| 斩击深边 / 外圈 vs 舞台 | ≥3:1 | **6.85 / 5.03** | PASS |
| UI 小字对比度 | ≥4.5:1 | **5.01–6.24** | PASS |
| 8 向 正/背 IoU（未对齐） | ≤0.70 | **0.695** | PASS |
| 8 向 相邻 IoU 均值 / 最大 | ≤0.75 | **0.646 / 0.743** | PASS |
| 16 人剪影 IoU 均值（等比归一化） | ≤0.30 | **0.413**（p90 0.591，max 0.723） | **FAIL** |
| 随机 10 次色彩纪律 | 10/10 | **10/10** | PASS |
| Intel FPS min | ≥30 | **31（avg 39.0）；verify 32.0/34.4** | PASS（贴近下限） |

> **唯一未达标**：16 人剪影 IoU 0.413。已从 T-006 的 0.52 降到 0.41，p90/max 也低于原评审值；但所有角色共享同一躯干/头/腿骨架，要到 0.30 需要每角色独立骨架比例或专属剪影资产（二次角色设计）。已在报告中作为 T-012 的决策项写清。

### 4. 自检

```text
PAPERDOLL_SMOKE_OK slots=17 variants=83 dirs=8 actions=4 presets=16 cards=16 baked_cards=16 combos=≈ 9.0×10²⁶ 种外观 procedural_art=true missing_textures=0
PAPERDOLL_SHOTS_OK · 7 张 PNG
PAPERDOLL_SHOWCASE_OK · hero / compass / poster_16 / 180 frames
PAPERDOLL_METRICS_OK
PAPERDOLL_FPS_OK min=31.0 avg=39.0 gpu=Intel(R) HD Graphics 6000
PAPERDOLL_VERIFY_OK（verify 串联 FPS min 32.0 avg 34.4）
GIF 640×360 / 30fps / 6.000s / 180 帧
```

- 6s GIF 已合成：`docs/shots/showcase/paperdoll_6s.gif`，并复制到 `docs/art-review/after/showcase_6s.gif`。
- 已向当前飞书会话发送 3 个代表性附件：`01_before_after.png`、`showcase_poster_16.png`、`showcase_6s.gif`。

### 5. Handoff / 仍不足

| 下棒 | 事项 |
| --- | --- |
| **game-engineer（T-010）** | 2× SubViewport AA / 缩略图烘焙 / Linear 过滤；Intel 复测 ≥30（当前 min 31–32，余量小）；若掉帧优先预烘焙气场/兜帽 |
| **game-qa-lead（T-011）** | 独立验收：12/16 人眼剪影、6s GIF、8 向、UI 对比度、FPS；用 `after/` + `summary.json` 复算 |
| **game-art-director（T-012）** | 独立复评：16 人剪影 0.41 是否接受/要求二次体型设计；斩击金色核心 1.22:1 的口径（深边/外圈已 ≥3:1） |

仍不足：① 16 人剪影 IoU 0.41（结构性问题，见报告 §4.1）；② 缩略图仍为 1× 硬边（AA 留给 T-010）；③ 斩击金色核心单独 1.22:1；④ 背向无披风角色正/背仍较接近；⑤ 随机阵容只换 outfit 不换名字（既有行为）。
