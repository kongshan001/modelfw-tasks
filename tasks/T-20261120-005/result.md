# 修正像素水面倒影/水线（T-002 follow-up）

- id: T-20261120-005
- status: done
- finished: 2026-11-20T14:28:20
- log: `~/.cc-connect/tasks/done/T-20261120-005/worker.log`

## Result

## 根因（已量化，非猜测）

1. **木筏没入水**：`scripts/raft.gd` 旧逻辑 `target_y = 五点平均 + FLOAT_OFFSET(+0.10)`。shot01 定格时平均水位 **0.448** → 根节点 y=**0.548**，浮木（半径 0.14）底部 y=**0.408**，而当地水面中心 **0.401** —— 浮木底部比水面还高 7mm，船实际是“贴”在水上。
2. **倒影平面错位（主因）**：`scripts/main.gd` 的镜像相机固定按 `y=0` 镜像；船所在水面在 **y≈0.45–0.63**。固定镜像面让整个倒影下移 **2h≈0.9–1.3** 世界单位，船体与水线之间露出一段水 → 看起来像起飞。低机位 `02` 更明显。
3. **接缝无遮挡**：水面 shader 的筏边泡沫 `ring *= u_foam * 0.45` 再被两层噪声压掉，几乎不可见。

## 修复内容

| 文件 | 改动 |
|---|---|
| `scripts/raft.gd` | `FLOAT_OFFSET +0.10` → `DRAFT 0.06`（根节点低于平均水位）；浮木半径 0.14→0.17、中心 +0.06（水线过中线，约 50% 吃水）；甲板 0.08→0.20、水手基准 0.16→0.28，保留干舷避免浪尖漫甲板；新增 `get_waterline_y()` |
| `scripts/main.gd` | 镜像平面改为 `raft.get_waterline_y()`（随浮力平滑），clamp 到主相机下方 0.35；`mirrored_pos = (x, 2*plane_y-y, z)`，无双重偏移；新增 `get_mirror_plane_y()` |
| `shaders/water.gdshader` | 倒影 3 次纵向采样平均（±0.0035 uv）做轻微模糊；船体 SDF 改为 1.13×1.55，贴水线亮沫线（0.04 带宽、哈希打碎）+ 0.30 范围 32% 接触暗边（乘在倒影上） |
| `tools/smoke_pixel_ocean.gd` | 新增断言：木筏低于平均水位、浮木底部没入当地水面、镜像平面=水线、反射相机严格镜像 |
| `docs/TECH.md` / `docs/迭代记录.md` / `README.md` | 记录根因、新参数、残余误差与验收数据 |

## 交付与验证（真实 GPU 1280×720 / Intel HD 6000）

- **before/after**：`docs/shots/00_before_after_reflection.png`（上=修复前，下=修复后，同机位同波形）
- **重拍**：`01_sunset_wide.png`、`02_sunset_reflection.png` 及其余 7 张；`pixel_ocean.gif`、`pixel_ocean.mp4` 同步重建

```
PIXEL_OCEAN_SMOKE_OK
boot clean (2 log lines)            # 600 frames, no SCRIPT ERROR/ERROR
PIXEL_OCEAN_SHOTS_OK  (9 shots)
default_640x360_refl_on: avg=111.4 min=95.0
refl_off:                avg=130.8 min=123.0
refl_on_512x288:         avg=103.9 min=99.0
PRIMITIVES=104604 DRAW_CALLS=88
PIXEL_OCEAN_PROBE_OK
PIXEL_OCEAN_VERIFY_OK
```

已通过 `cc-connect` 发送 3 个代表性附件：before/after 对比图、`02_sunset_reflection.png`、重建后的 MP4。

## 仍存在的限制

- 镜像面取木筏水线；水面局部高度偏离它 Δh 时仍有约 **2Δh** 残余偏移（木筏附近通常 <0.15，肉眼不可见；远处天空反射角度误差可忽略）。
- 镜像面随木筏平滑起伏，理论上远处天空反射会轻微漂移，当前幅度不可见；极端低机位 + 最大波高时 clamp 在相机下方 0.35，可能重新引入少量偏移。
- 倒影仍无斜裁剪面（首版已知问题）。
- `u_raft_radius` uniform 在 shader 中未被使用（既有问题，未改）；GIF 现为 960×540/128 色，体积 14MB（既有 build_media 参数所致）。
