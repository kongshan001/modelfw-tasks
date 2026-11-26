# 复刻《地图随机生成》波函数坍缩（WFC）可交互 Demo

- id: T-20261121-005
- status: done
- finished: 2026-11-21T11:16:42
- log: `~/.cc-connect/tasks/done/T-20261121-005/worker.log`

## Result

已完成并交付 **`godot-wfc/`**，未改动其他项目。

## 取证结论（按视频实际内容）
720p 视频抽帧确认：主体是 **2D 4×4 网格 + 5 张抽象绿/橙边邻接瓦片**，演示了候选叠加态、方向约束传播、带权熵和快照回溯；片头片尾的 3D 城镇只是效果 montage。本工程据此实现 2D 庭院版，没有使用视频画面、字幕或素材。

## 实现与关键参数
- Godot 4.6 / GL Compatibility / 1280×720。
- 地图尺寸：12×8、16×10、18×10；默认 **16×10**。
- 默认种子 **2718**，默认速度 **20 步/秒**（可调 1–40）。
- 原创 14 种瓦片：草地/花圃/林地/池塘/石屋/温室/废墟 + 横/竖/四拐/十字石径。
- 边接口仅 0=草地、1=石径；边界禁止石径出图。
- 权重 Shannon 熵 + 确定性 jitter 破平局；栈式邻接传播。
- 快照回溯：每次尝试最多 48 次回溯，最多 48 次确定性重开；同种子输出（含重试序列）完全可复现。
- 算法视图显示精确候选拼贴、熵热力、最低熵目标、传播波前、冲突红框和回溯横幅；成品地图使用同一棋盘。
- 性能优化：启动烘焙 1024×1024 瓦片图集；按候选掩码缓存 128×128 拼贴纹理；地图粒子降为全图 12 个萤火，动画重绘限 12 FPS。

## 自测结果（实际输出）
- `WFC_SMOKE_OK maps=24 edges=6384`
  - 24 张地图覆盖 3 种尺寸，6384 条邻接/边界关系 100% 通过；
  - 同种子签名、步数、回溯数、重开数完全一致；
  - seed 2718：147 步、7 回溯、4 矛盾、0 重开；关闭回溯时 9 次确定性重开，仍合法；
  - UI 单步/视图切换契约通过。
- `--quit-after 600`：无 `SCRIPT ERROR` / `ERROR`。
- GPU 截图：`WFC_SHOTS_OK`，6 张 1920×1080 PNG。
- GPU 视频：`WFC_VIDEO_FRAMES_OK`，300 帧 @30fps，ffprobe 时长 **10.000s**。
- 最终 `WFC_VERIFY_OK` / `WFC_PROBE_OK`（Intel HD 6000，vsync off）：
  - 默认算法视图：`avg 42.6 / min 38.0 FPS`
  - 成品地图：`avg 73.8 / min 46.0 FPS`
  - 18×10 额外压力测试：算法 `avg 38.3`，地图 `avg 77.3`。

## 主要交付文件
- 可运行项目：`godot-wfc/`（含 `project.godot`、场景、9 个脚本）
- 文档：`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md`
- 验收工具：`tools/smoke_wfc.gd`、`tools/screenshot_wfc.gd`、`tools/probe_wfc.gd`、`tools/render_wfc_video.gd`、`tools/verify.sh`、`tools/build_media.sh`
- 证据：`godot-wfc/docs/shots/01..06_*_1920.png`、`godot-wfc/docs/wfc_garden.mp4`、`wfc_garden.gif`

## 已知风险
- 这是边约束 WFC，不做重叠模型/全局连通性后处理；石径成环，但建筑不一定全部连到路上。
- 回溯预算/重开上限是工程折中，极端 seed 仍可能显示生成失败。
- 18×10 大图比默认更重；最终截图中的大图在并发 GPU 负载下最低采样可低于 30 FPS，默认 16×10 达标。
- 2D 程序化瓦片，不含视频片尾的 3D 城镇；中文依赖系统 CJK 字体。

## 媒体发送
已通过 `cc-connect send` 发送 3 张代表性截图（叠加态、回溯、成品地图）和 10 秒 MP4 到当前飞书会话。
