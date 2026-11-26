# 复刻 Godot 法线贴图精灵光照教程

- id: T-20261125-013
- status: done
- finished: 2026-11-25T22:19:08
- log: `~/.cc-connect/tasks/done/T-20261125-013/worker.log`

## Result

完成。`godot-sprite-normal-light/` 已可运行、可交互、双路径对比，并通过全部自测；媒体已通过 `cc-connect send` 发送 3 张截图 + 10s MP4。

## 实现计划（已完成）

1. **参考拆解** → `yt-dlp`/`ffmpeg` 抽帧确认教程走 Sprite2D + CanvasTexture(NormalMap) + PointLight2D；参考仅存 `/tmp`。验证：原生路径在 GL Compatibility 可出法线光照。
2. **原创资产** → Pillow 固定种子生成 5 张受光图 + 高度图 + Sobel 法线图（法线 alpha 存逐像素粗糙度）。验证：资产预览、非平面法线、导入设置。
3. **场景与光照** → 320×180 夜景工坊、Camera2D zoom 4、动态点光、自定义 CanvasItem shader、HUD 参数/调试/表盘。验证：1280/1920 截图。
4. **原生路径与正确性** → CanvasTexture + PointLight2D/DirectionalLight2D + 补光；法线强度/翻转/缩放/平面模式；导入色彩空间固定。验证：`02/03` 同光位对比、`08` 翻转缩放、smoke。
5. **自测/产物** → smoke 181 checks、1280/1920 FPS probe、600 帧 GPU/headless 0 错误、9 张 1920 截图、10s MP4/GIF、文档。

## 改动文件

| 类别 | 文件 |
| --- | --- |
| 工程 | `project.godot`、`scenes/main.tscn` |
| 代码 | `scripts/main.gd`、`lit_room.gd`、`hud.gd`、`debug_overlay.gd`、`light_dial.gd`；`shaders/sprite_normal_light.gdshader` |
| 资产 | `assets/sprites/*.png`（albedo/height/normal/shadow/glow/light，含 `.import`）；生成器 `tools/gen_assets.py` |
| 工具 | `tools/smoke_sprite_normal_light.gd`、`probe_sprite_normal_light.gd`、`probe_sprite_normal_light_1080.gd`、`screenshot_sprite_normal_light.gd`、`capture_sprite_normal_light.gd`、`build_media.sh`、`verify.sh` |
| 文档 | `README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`docs/verification.txt`、`CREDITS.md` |
| 媒体 | `docs/shots/01..09*.png`（9 张 1920×1080）、`docs/sprite_normal_light.mp4`（10s/1920×1080）、`.gif`（10s/960×540） |

## 关键参数

- 世界 320×180，Camera2D `zoom=4`；1280 逻辑下 1 art px=4 screen px，1920 下 6 screen px；nearest + snap 2D。
- 法线导入：`compress/normal_map=2`、`process/normal_map_invert_y=false`（绿 +Y 上）、lossless、无 mipmap；shader 用 `hint_normal`。
- Shader 默认：方位角 330°、光高 64、强度 2.0、半径 240、环境光基色 `(0.22,0.26,0.37)*0.9`、法线强度 1、高光 0.6、粗糙度 0.5、rim 0.16。
- 原生：PointLight `texture_scale=6`、energy=UI×2.2；Directional 使用 `rotation=方位角`；冷色 fill 强度 `ambient×0.7`；CanvasModulate 浅色底（避免乘色压死点光）。
- 视频：300 帧 @30fps；caption 时间线覆盖法线 ON/OFF、光巡游、调试、高光、原生、翻转/2×。

## 自测输出（真实）

- Smoke（headless）：`SMOKE_SUMMARY checks=181 failures=0`，末行 **`SPRITE_NORMAL_LIGHT_SMOKE_OK`**。
- 1280×720 probe（Intel HD 6000，关 VSync）：HUD **274.9 FPS** avg / 249.2 min，世界 395.5，原生 289.6，debug+HUD 194.0；draw calls 87/9。
- 1920×1080 probe（borderless 根窗口）：HUD **150.2 FPS** avg / 144.5 min，世界 154.3，原生 121.7。
- 600 帧 headless + 真实 GPU 启动：**0 ERROR / 0 WARNING / 0 SCRIPT ERROR**。
- 截图工具：`SCREENSHOT_ROOT_SIZE=(1920, 1080)`，9/9 张保存成功。
- 视频：`SPRITE_NORMAL_LIGHT_CAPTURE_OK frames=300`；MP4 10.000s/1920×1080/30fps/300 帧；GIF 10s/150 帧/960×540。

## 已知风险 / 限制

- 原生路径比自定义 shader 平（无逐像素粗糙度/rim/法线强度，CanvasModulate 乘色），HUD 会禁用对应滑杆并提示；这是对照演示而非“完全同观感”。
- 单光源、无实时投影；接触阴影为烘焙，苔灵 2× 时阴影不缩放。
- 法线图 1 art px/texel + nearest，4×/6× 下光照有像素块感（像素风选择）。
- 视频源为 1280 抽帧后最近邻放大到 1920；截图是真 1920 根窗口。
- 中文 UI 依赖系统字体；`--import` 偶见引擎条件打印（空工程也可复现），运行/截图/probe 均无该错误。
- 未改动其他项目；未自行 `git commit`，等待 `git_publisher` 按 `commit_paths` 提交。

媒体发送命令已成功（3 张截图：`01_ui_shader.png`、`02_normal_on.png`、`03_normal_off.png`；1 个 MP4：`docs/sprite_normal_light.mp4`）。
