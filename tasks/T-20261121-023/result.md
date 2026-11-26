# 复刻 PixelFX 像素特效（挥剑/火球/冰冻/捡金币）Godot Demo

- id: T-20261121-023
- status: done
- finished: 2026-11-21T18:19:47
- log: `~/.cc-connect/tasks/done/T-20261121-023/worker.log`

## Result

已完成 **T-20261121-023**：`godot-pixel-vfx/` 是可运行的 Godot 4.6 像素 VFX playground，四组特效 + 原创舞台/角色/木桩/中文像素风 HUD 已落地，3 张截图 + 10 秒 MP4 已发飞书。

## 交付与验证

| 项 | 结果 |
|---|---|
| 四组特效 | 挥剑 `melee/double-slash`、火球 `fire/fireball` + `explosions/small-explosion`、冰冻 `ice/freeze`、金币 `pickups/coin-spin` + 金色 `collect-burst` |
| 来源 | PixelFX MIT，commit `5294518ce7c72e48b6100a744596e0acf57f2826`（0.3.1），官方 `tools/render.mjs --sheet` 导出 |
| Smoke | `PIXEL_VFX_SMOKE_OK checks=all`（贴图/帧数/时长、触发/清理、金币只计一次、冻结计时、速度切换、输入命中矩形） |
| 真实 GPU | Intel HD 6000 / GL Compatibility，console 0 错误；**720p 窗口 66.4 avg（min 29）**，**1080p 离屏 40.7 avg** |
| 截图 | 8 张 1920×1080，`docs/shots/00_overview` … `07_burn` |
| 视频 | `docs/pixel_vfx_demo.mp4`（1280×720, 10s, 30fps, 1.0MB）、`docs/pixel_vfx_demo.gif`（960×540, 2.1MB） |
| 文档 | README、`docs/TECH.md`、`docs/迭代记录.md`、CREDITS、`assets/pixelfx/MANIFEST.json`、`docs/verification.log`、`docs/perf.json` |
| 媒体发送 | 已用 `cc-connect send` 发送 `00_overview`、`02_fireball`、`03_freeze` + `pixel_vfx_demo.mp4` |

## 关键实现

- 世界 640×360 SubViewport，720p 2× / 1080p 3× 整数放大，nearest、无 AA、整数坐标/整数震屏；HUD 原生 1280×720。
- 所有特效由 Aseprite JSON 驱动，`Main.tick` 手动推进，支持 0.5×/1×/2×，命中停顿只消耗自己持有的 delta，命中当帧冻结世界。
- 挥剑：0.16s 命中、0.08s 停顿、2px 震屏、伤害数字；火球：0.35s 飞行 → 爆炸截断 2.2s + 灼烧 3.0s；冰冻：冰壳 4.03s + 蓝色 tint + 2.9s 状态计时；金币：4 枚一次拾取、45ms 错峰爆闪、每枚只计一次、2.6s 重生。
- 特效结束由 `active_fx` 统一清理；10s 后 smoke 断言零残留。
- macOS 为保 Intel HD ≥30fps 关闭 HiDPI backing（`allow_hidpi=false`），交互窗口仍为 1280×720 逻辑分辨率，世界仍 2×；Retina 原生锐度可改回 `true`，TECH 已记录取舍。

## 下一棒 / 注意

- **干净检出**需先跑 `godot --headless --path godot-pixel-vfx --import` 生成 `.godot` 缓存与全局 class 表；已提供一键 `tools/verify.sh`。
- 截图 HUD 的 FPS 显示为 1080p 实测代表值 41（截图用手动步进固定显示）；交互运行读取真实 `Engine.get_frames_per_second()`，录屏显示 `DEMO`。
- 中文 HUD 使用系统 CJK 字体、不打包字体；非 macOS 无 CJK 字体时需替换 `hud.gd` 的 `font_names`。
- 1080p 为 1920×1080 离屏真实 GPU 渲染（本机显示器 1440×900）；首次使用 3600×3360 爆炸大图有一次上传卡顿，已记录。
- 未手动 commit；`godot-pixel-vfx/` 与文档已准备交给 `git_publisher` 按 `commit_paths` 提交。
