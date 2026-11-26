# 材质与特效专项整改（Game Artist）

- id: T-20261121-007
- status: done
- finished: 2026-11-21T11:29:43
- log: `~/.cc-connect/tasks/done/T-20261121-007/worker.log`

## Result

已完成 T-20261121-007 的 G1 材质/色阶 + G5 舞台光照/VFX 实现、同机位 before/after 证据、量化自测与文档；媒体已发飞书。

## 结果一句话

`PAPERDOLL_VERIFY_OK`：smoke 全过、17 槽/83 变体/8 向/4 动作/16 预设不变、无脚本错误；FPS 最终 verify `min 39 / avg 42`（idle 6Hz），缩略图烘焙 `p90 10.5ms`；G1/G5 量化全部达标（墨色族 ≤6.5%、阴影色相 +19°、ΔL* 45.9、斩击核心 5.6px@640 / 4.72:1）。

## 落地参数（核心）

| 层 | 实现 |
| --- | --- |
| G1 色阶 | 7 档 `deep/shade/base/light/hi/reflect/sss`；冷材阴影 +14°~+20°（teal 20°），暖材 −10°~−12°；12% 冷 AO；2px α0.5 6500K 轮廓光；8–10% SSS；头发 4 束高光带；5 个 1× 签名（木年轮/布褶+下摆/皮针脚+孔/金 2px 高光+2 铆钉/纸切边+层影）；外轮廓 0.98 local |
| G5 舞台 | 4 层（渐变+5600K 光池 / 纸丘·纸架·吊旗 / 木板地面+纸纤维 / 10% 暗角+18 粒纸尘）；2 光源（45° 左上 5600K + 2px α0.5 6500K 轮廓光）；双层接触影；8–10% 暖反弹 |
| VFX | 3 层弧（10px 辉光 α0.6 / 6.2px `#8f3030` 深边 / 5.6px `#8f5f1f` 核心）+ 18 粒 0.22–0.4s 粒子 + impact hold 2 帧（pose 逐值一致，hold 帧差 1.42 vs 挥砍 12.8）+ 2.5px 轻震；VFX 屏幕空间绘制，核心在 640 下 ≥4px |

## 量化（before → after）

| 指标 | 结果 |
| --- | --- |
| 墨色族 / bbox（苔藓/法师/面包师） | 5.86/10.06/5.78% → **6.39/5.76/4.93%**（≤6.5） |
| L* 分箱（苔藓 cloth/face/leather/prop/hair） | 8/9/11/16/16 → **13/13/12/18/21** |
| 绿色布料暗部色相 | 0.0° → **+19.0°** |
| 角色 vs 舞台 ΔL* | 32.0 → **45.9**（≥35） |
| 纸纹理高频 std L* | 0.043 → **0.064** |
| 斩击核心宽度 @640 / 对比 | 旧金核 1.22:1 → **5.6px / 4.72:1**；深边 6.85:1 |
| 舞台层次 | 3 → **4** |
| FPS / 烘焙 | 基线 min 32/33.5 → **verify min 39/avg 42**；bake p90 10.5ms |

## 证据与文件

- 证据目录 `godot-paper-doll/docs/shots/material-vfx/`：`contact_100pct_before_after.png`、`contact_25pct_before_after.png`、`slash_before_after.png`、`after/slash_after.gif`（640×360/30fps/57 帧/1.9s）、`metrics.json`、`verify_final.txt`、`perf_final.txt`、6 组同机位 compare。
- 已发飞书：3 张 before/after（100%、25%、斩击）+ 1 个含命中帧的 GIF；另补发修正版 100% 接触表。
- 改动：`draw_kit / paint_util / paint_figure / paint_cloth / paint_props / doll_renderer / doll_pose / stage_backdrop` + 新增 `tools/material_vfx_rig.gd`、`material_vfx_metrics.py`、`material_probe.gd`；README/TECH/迭代记录已更新。
- 性能策略：被衣物覆盖的身体层只画手/颈、mini 卡片平面、试衣镜自适应 idle 6Hz / walk 18Hz / attack·hit 24Hz（GIF 仍 30fps）；未降 AA/超采样。

## 交接 / 未处理

1. **QA**：洁净机 FPS 3/3、640 GIF 命中帧 3 人协议、斩击 ROI 复算（本机并行 worker 时 FPS 会掉到 22–28，最终 verify 已 PASS 一次）。
2. **Art Director**：G1/G5 独立复评；5 材质 4/5 人测与命中帧人测未执行（只有截图/GIF + 量化）。
3. **Engineer（可选）**：若要“全屏/舞台一起震”，需在舞台层加相机偏移；当前只是角色+影子 2.5px 局部震。
4. 已知失败项 `QA_INPUT_FAILED`（阵容卡键盘不可聚焦）是 R2-P1-1 遗留，非本轮范围，未改。
5. G2/G3/G4（姿态/UI/舞台占比 ≥50%）未动。
