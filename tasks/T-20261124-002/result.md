# 复刻《时之笛重制版》雾气效果（Godot 大气/体积雾）

- id: T-20261124-002
- status: done
- finished: 2026-11-24T18:54:18
- log: `~/.cc-connect/tasks/done/T-20261124-002/worker.log`

## Result

## 交付结论

已完成 `godot-fog-atmosphere/`：原创 Godot 4.6 / GL Compatibility 雾林大气 demo，真实 GPU 可跑，headless 与 smoke 全绿，1920×1080 截图 8 张 + 10s MP4/GIF 已生成，验收素材已发飞书。

参考视频实际抽帧确认：360×640 竖屏、30fps、12.7s；**贴地翻涌白雾 + 金绿浮尘/流萤 + 柔光 + 高角度缓慢环绕**，白天柔光，**没有可见 god rays**。本 demo 复刻视觉语言；遗迹/水面/灯笼/夜月光束为原创扩展，未复制任何 Zelda 素材或视频帧。

## 主要文件

- 工程：`godot-fog-atmosphere/`（`project.godot`、`scenes/main.tscn`）
- 脚本：`scripts/{main,world_builder,fog_system,atmosphere,camera_rig,hud,post_fx}.gd`
- Shader：`shaders/{sky,water,grass,beam,post_fx}.gdshader`
- 工具：`tools/{smoke_fog,screenshot_fog,probe_fps,capture_fog}.gd`
- 文档：`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md`、`docs/verification.txt`、`docs/agency/T-20261124-002.md`、`docs/fps.txt`
- 截图：`docs/shots/01..08_*_1920x1080.png`（浓/淡雾、暖金、潭边、月夜光束、夜灯笼、高/低质量）
- 媒体：`docs/fog_atmosphere_demo.mp4`（10.0s / 1280×720 / 30fps）、`docs/fog_atmosphere_demo.gif`（900 宽 / 12fps）
- 未改动其他项目；仅新增本工程目录。

## 关键参数

- **雾**：Environment 指数深度雾 `fog_density` 0.0004/0.0020/0.0044/0.0085；高度雾 `fog_height` 0.4/1.2/2.4/3.6m；`fog_height_density` 昼 0.026 / 夜 0.050；雾色 4 预置（晨白/冷蓝/暖金/苔绿）。
- **雾片/粒子**：高质量 20 片 billboard（7.5–19m，贴地 0.35–1.65m）+ 2 层 62×62m 水平 patch 雾；粒子 190 浮尘 + 34 流萤 + 24 落叶；4 组交叉面片伪光束。
- **god rays**：8 taps 屏幕径向采样；强度 月/日 0.28→0.75，精灵/灯笼 0.14→0.38；低质量关闭。
- **质量**：高 20/248/4/草 1200/阴影 2048；低 9/104/2/草 540/关阴影+rays，保留 Glow。
- **相机**：环绕焦点 (0,1.4,0)，默认 yaw 26° / pitch 36° / dist 15.5m；自动环绕 1.6°/s。
- **昼夜**：1.25s 平滑过渡；月光方向俯仰约 21°；夜晚 Glow 0.55→1.1。

## 自测输出

- `--headless --quit-after 600`：退出 0，**0 ERROR**。
- `tools/smoke_fog.gd`：**59 checks / 0 failures**，末行 `FOG_SMOKE_OK`（含质量档反复切换无节点增长、WeakRef 粒子释放检查）。
- 真实 GPU 截图：8×1920×1080，`FOG_SHOTS_OK`。
- FPS（Intel HD 6000 / vsync off）：
  - 高质 720p 昼：avg **44.2** / median 44 / min 40
  - 高质 720p 夜：avg **37.4** / median 38
  - 低质 720p：avg 45.1
  - 高质 1080p 窗口：avg **34.5** / median 35
  - 低质 1080p 窗口：avg 36.2
  - draw calls：高 72 / 夜 67 / 低 47；`FOG_FPS_OK`
  - 注：本机屏幕把 1080p 窗口高度夹到 1920×762；内部 3D 始终按 1280×720 渲染。
- 视频：`FOG_VIDEO_FRAMES_OK frames=300`；MP4 10.0s / 30fps；GIF 12fps。

## 媒体与发布

- `cc-connect send` 已成功发送 3 张截图（浓雾白昼 / 潭边 / 月夜光束）+ 10s MP4 到当前飞书会话。
- `git_publisher publish T-20261124-002` 当前返回 `task not found`（任务仍在 running 状态）；按流程应由 dispatcher 在任务转 done 后按 `commit_paths`（`godot-fog-atmosphere/`、`docs/task-plans/game-demos.md`）提交推送。未手动改动其他项目或提交无关文件。

## 已知风险 / 如实说明

- **不是真体积雾**：GL Compatibility 不支持 Volumetric Fog，且 custom shader 的 `FOG` 输出不可用；实现为引擎**深度+高度雾 + 2D 雾片/粒子 + 伪光束 + 屏幕空间 god rays**，TECH 已明确声明。
- god rays 无深度遮挡；极近/侧看雾片可见片状；无运动模糊/景深；水面/灯笼/精灵是风格化解析光效。
- 1080p 高质量余量有限（~35fps）；共享主机负载尖峰会使 720p 高质昼在 33–48fps 波动。
- 截图/录帧工具刻意隐藏 FPS 数字（避免把 SubViewport 采集帧率误当运行帧率）；交互运行时 FPS 正常显示。
