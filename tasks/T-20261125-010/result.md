# 复刻《八方旅人》式 2D 像素光影 + 移轴景深

- id: T-20261125-010
- status: done
- finished: 2026-11-25T19:51:09
- log: `~/.cc-connect/tasks/done/T-20261125-010/worker.log`

## Result

已交付 `godot-hd2d/`，headless 与真实 GPU 验证通过；已通过 `cc-connect` 发送 3 张代表截图 + 10s MP4 到当前飞书会话。

## 交付文件
| 内容 | 路径 |
| --- | --- |
| Godot 4.6 项目 | `godot-hd2d/` |
| 说明 / 技术 / 迭代 / 许可 | `README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md` |
| 1920×1080 截图 | `docs/shots/01_before.png` … `09_ui_night.png`，共 9 张 + `10_before_after_compare.png` 对比拼图 |
| 10s 媒体 | `docs/hd2d_demo.mp4`（1280×720/30fps）、`docs/hd2d_demo.gif`（800×450/15fps） |
| 自测工具 | `tools/smoke_hd2d.gd`、`screenshot_hd2d.gd`、`probe_hd2d.gd`、`probe_hd2d_1080.gd`、`capture_hd2d.gd`、`build_media.sh` |

## 关键参数
- **像素/机位**：世界 640×360；Camera2D 固定在 `(320,180)`，zoom = 视口高/360（720p ×2，1080p ×3）；NEAREST + 2D 顶点/变换对齐。
- **移轴默认值**：焦点 0.60、焦带半高 0.14、羽化 0.20、强度 1.10、散景半径 17px。
- **17 taps**：中心 ×4 + 内环 8×2（0.5r）+ 外环 8×1（r），权重和 28；焦内 Point 采样早退。
- **光照**：方向光旋转 = 光角；光方向 `d=(-sinθ, cosθ)`；夜间月光 ×0.34；灯笼 PointLight2D 2 盏、窗光 2 盏、萤火 26 只。
- **长影**：在 GL Compatibility 下用原始剪影 texture 沿光照方向压扁投影：
  `x_axis=(flip,0)`、`y_axis=-d*L/h`、`origin=B+d*L-(flip*w/2,0)`；
  支持真实阴影的渲染器自动切换回 `Light2D` 阴影。
- **UI 分层**：氛围 layer 2 → 移轴后处理 layer 10（BackBufferCopy + ColorRect）→ HUD layer 20。

## 自测结果（真实输出）
- `godot --headless --path godot-hd2d --quit-after 600`：exit 0，0 个 `SCRIPT ERROR` / `ERROR`。
- 真实 GPU 600 帧（Intel HD 6000 / OpenGL 4.1 / GL Compatibility）：exit 0，0 个错误。
- `HD2D_SMOKE_OK checks=75`。
- 1280×720 VSync off：移轴开 **195.1 FPS 平均 / 74.6 最低 / 153 draw calls**；关 **225.4 / 104.8 / 151**。
- 1920×1080 离屏：开 **85.8–91.2 FPS 平均**，瞬时最低 14.4–25.7；关 94.7–116.2。离屏最低值受调度/读回影响，1280 交互档稳定远高于 30。
- 媒体：MP4 10.000s、1280×720/30fps；GIF 10s、800×450/15fps。
- 截图：9 张 1920×1080 + 对比拼图，覆盖 before/after、不同焦点、光角、黄昏、夜间、日间 HUD、夜间 HUD。

## 已知风险 / 限制
- **主要差异**：本机 GL Compatibility 的 2D Light2D 阴影不输出（隔离实验确认；同场景 Vulkan 正常）。保留真实阴影代码路径，GL 下用剪影长影回退；该长影不遮挡点光、不做二次接收，是视觉近似。
- 仅 1 个完整场景（晨光农田）+ 白天/黄昏/夜灯状态，未做第二个森林湖变体。
- 1920 离屏的最低头帧会受系统调度尖峰影响；本机屏幕 1440×900，无法用真实 1920 窗口做交互测量。
- HUD 字体为 Noto Sans SC 的 UI 字符子集；新增文案需重新生成子集。
- 未手动提交 git；当前 `git status` 仅显示 `?? godot-hd2d/`，未改动其他项目。`git_publisher` 将按任务 `commit_paths` 提交（含 `docs/task-plans/game-demos.md`），计划状态由调度器更新。
