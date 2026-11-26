# 复刻 feralui 风格治愈场景（AI 游戏场景 / 微动画）

- id: T-20261125-009
- status: done
- finished: 2026-11-25T19:14:37
- log: `~/.cc-connect/tasks/done/T-20261125-009/worker.log`

## Result

**T-20261125-009 交付完成** · 苔光浮庭 / Mosslight Isle

**交付物**
- `godot-feralui-scene/` 可运行 Godot 4.6 GL Compatibility 项目
- 8 张 1920×1080 截图（4×MSAA）：`docs/shots/01…08`
- 10.0s MP4（1920×1080/30fps）+ GIF：`docs/media/`
- `README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md`、`docs/verification.txt`、`docs/fps.txt`、`docs/agency/T-20261125-009.md`
- 已通过 `cc-connect send` 发送 3 张代表性截图 + 10s MP4

**实现要点**
- 原创程序化浮岛庭院：月树、砂径、teal 水塘/锦鲤、茶亭/茶具/蒸汽、苔灯、风铃、苔猫、花海/萤火/落花/雨，全部本仓库生成，无外部美术/音频素材。
- 4 个轻交互（苔灯×2、风铃、苔猫），鼠标悬停 + 点击或 `E`；程序化灯光/风铃/呼噜音效。
- 昼夜 × 晴雨平滑切换、暂停/重置、画质档、自动环绕相机、FPS/预算 HUD；所有 shader 动画使用自控 `u_time`，暂停时一致冻结。
- 修复了 MultiMesh 未绑定网格、昼夜色温反转、程序化顶面背面剔除等关键问题。

**真实自测**
- `smoke_feralui_scene.gd`：**checks=85 failures=0**，末行 `FERALUI_SCENE_SMOKE_OK`
- Headless 600 帧 / 真实 GPU 窗口 180 帧：**0 ERROR / 0 WARNING**（Intel HD 6000 / OpenGL 4.1）
- FPS（HUD 可见，vsync off）：720p 夜 **42** / 昼 37 / 低 46；1080p 窗口 **30**（median，min 27，共享主机有毛刺）。FPS 探针已同时 gate 720p 与 1080p，输出 `FERALUI_FPS_OK`。实际 1080p 窗口受本机桌面限制为 1920×762；1920×1080 图像为独立的原生离屏渲染，截图 FPS 不作为性能证据。
- 已知限制：1080p 余量仅约 2fps；低模/程序化美术细节密度低于参考；视频无声；截图隐藏实时 FPS。详见 TECH/迭代记录。

**Git**：按任务 `commit_paths`（`godot-feralui-scene/` + 任务计划）由 git_publisher 提交；未改动其他项目或参考视频素材。
