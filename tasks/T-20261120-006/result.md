# 木头人纸娃娃角色系统（T-004 重试）

- id: T-20261120-006
- status: done
- finished: 2026-11-20T15:02:45
- log: `~/.cc-connect/tasks/done/T-20261120-006/worker.log`

## Result

已完成并通过端到端自测；代表性截图与演示视频已用 `cc-connect send` 发到当前飞书会话。

## 1. 接手时半成品状态

`godot-paper-doll/` 约 2.9 MB，已有 17 槽数据结构、83 套变体、8 方向、4 动作、程序化绘制、试衣镜/衣柜/4×4 阵容/存读、16 预设和截图工具。主要问题：

- `tools/smoke_paperdoll.gd:247` 解析错误（`var before_outfit :=` 无法推断类型）；
- smoke 的披风 z 序断言把“围巾”误当身后披风，必失败；
- 缺 README、TECH、迭代记录、CREDITS、`tools/verify.sh`、GIF/MP4；
- Intel HD 6000 真机仅约 **1.8 FPS**；
- `docs/shots/` 有旧命名残留。

## 2. 完成/修复内容

| 文件 | 内容 |
|---|---|
| `tools/smoke_paperdoll.gd` | 修复解析；z 序前固定短披风；增加 16 张卡片烘焙校验、`missing_textures=0` |
| `scripts/doll/draw_kit.gd` | 新增三角形批处理：填充/描边/胶囊/圆环/折线一次 `canvas_item_add_triangle_array` 提交；仅折角补圆头 |
| `scripts/doll/doll_renderer.gd` | `_draw` 走批次；试衣镜 24 Hz 定格重绘；`redraw_hz` 可调 |
| `scripts/ui/doll_thumbnail.gd` | 新增：SubViewport 烘焙纸偶，两帧后 `UPDATE_DISABLED` |
| `scripts/ui/lineup_card.gd` | 阵容卡改烘焙缩略图；按 17 槽外观签名跳过重复烘焙 |
| `scripts/main.gd` | 8 向/4 动作对照页改烘焙缩略图，时钟/清理适配 |
| `scripts/doll/doll_data.gd` | 新增 `outfit_signature()` |
| `tools/screenshot_paperdoll.gd` | 05 阵容图改为干净朝右造型 |
| `tools/perf_paperdoll.gd` | 新增 5 秒真机帧率采样，输出 `PAPERDOLL_FPS_OK/LOW` |
| `tools/demo_paperdoll.gd` | 新增 Movie Maker 演示驱动 |
| `tools/record_paperdoll.sh` | 新增 AVI→MP4/GIF 录制脚本 |
| `tools/verify.sh` | 新增一键验收 |
| `README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`assets/CREDITS.md` | 补齐交付文档 |

关键参数：

- 17 槽位、83 变体、每槽 8 色板；组合空间 ≈ 9.0×10²⁶。
- 8 方向 `down / down_left / left / up_left / up / up_right / right / down_right`；左侧镜像。
- 动作 `idle / walk / attack / hit`；周期 0.82 / 1.05 / 1.10 s（idle 呼吸）。
- z 序：气场 0 → 披风 10 → 背饰 15 → 身体 20 → 下装 30 → 鞋 35 → 上衣 40 → 腰带 45 → 头 50 → 耳 52 → 面具 54 → 眼 55 → 发型 60 → 帽 65 → 武器 71 → 手套 73 → 挂饰 80；背面披风 +54、背饰 +47、武器 −60；围巾 +36。
- 主预览缩放 2.10；阵容卡 0.56；8 向对照 1.08；动作对照 1.45；底部留白 2/26 px。
- 存档默认 `user://paperdoll_outfit.json`。

## 3. 验证（实测，未伪造）

```text
headless --quit-after 600   无 SCRIPT ERROR / Parse Error
PAPERDOLL_SMOKE_OK slots=17 variants=83 dirs=8 actions=4 presets=16 cards=16 baked_cards=16 combos=≈ 9.0×10^26 种外观 procedural_art=true missing_textures=0
PAPERDOLL_SHOTS_OK          6 张真机 1280×720 PNG，WARNING/ERROR 0
PAPERDOLL_FPS_OK            samples=[51,36,36,56,36] avg=43.0 min=36.0
PAPERDOLL_VERIFY_OK         全部检查通过
```

- 真机 GPU：`Intel(R) HD Graphics 6000`，GL Compatibility，1280×720。
- 帧率优化：1.8 FPS → 35–56 FPS；手段为卡片/对照页烘焙、单次三角形提交、24Hz 定格动画、外观签名缓存。
- 视频：`docs/paperdoll.mp4` 1280×720 / 30 FPS / 8.53 s / 1.1 MB；`docs/paperdoll.gif` 800 px / 18 FPS / 8.56 s / 1.8 MB。
- 截图：`docs/shots/01_studio.png`、`02_wardrobe.png`、`03_actions.png`、`04_directions.png`、`05_lineup.png`、`06_saved.png`。

## 4. 已知风险/限制

1. GLES3 不支持 2D MSAA（引擎警告），三角形批次描边为硬边，放大可见锯齿；换取近 20 倍性能。
2. 试衣镜为 24 Hz 定格动画；渲染循环 35–56 FPS，非 60 FPS 角色动画。
3. FPS 受系统负载影响，历史 verify 最低采到 32 FPS，仍满足 ≥30。
4. 点击“随机阵容”会同时重烘焙 16 张卡，有短暂卡顿；单卡/整只随机不会。
5. 代码构建中文 UI，无多语言、手柄导航、移动端布局；默认单存档位；无音频。
6. Movie Maker MP4 带静音 AAC 轨，正常播放不受影响。

下一步可选：整套阵容单 CanvasItem 绘制、导出角色卡 PNG、触控布局、高频动作精灵表（追求 60 FPS 动画）。

未手动 git commit；按任务约定由 `git_publisher` 按 `commit_paths` 自动提交/推送。仅修改了 `godot-paper-doll/`，未动其他项目或 plan。
