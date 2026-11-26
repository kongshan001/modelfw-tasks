# 调研 · Godot 3D 海岛生成方案（T-020 follow-up）

- id: T-20261121-022
- status: done
- finished: 2026-11-21T17:06:16
- log: `~/.cc-connect/tasks/done/T-20261121-022/worker.log`

## Result

已完成 T-20261121-022，产出 2 份文档 + 2 张截图，并已发送飞书。

## 交付物

| 文件 | 内容 |
| --- | --- |
| `docs/godot-3d-island-survey.md`（726 行） | 结论先行、两条推荐路线、高度场/海岸/网格/碰撞/水面/植被/群系、插件核实表、MVP 9 步 + 参数 + 验收 + 坑、来源表（URL + 2026-11-21） |
| `docs/godot-3d-island-survey-交互版.html`（单文件、无外部运行时依赖） | 高度场 / 岛屿遮罩 / 海岸线 Canvas 演示：噪声类型、seed、频率、octaves、gain、域扭曲、岛屿半径、海岸带宽/硬度、山脊、台地、海平面、剖面位置；4 种视图 |
| `docs/shots/godot-3d-island-heightfield.png` | 着色地形 + 参数面板 + 剖面（已发飞书） |
| `docs/shots/godot-3d-island-mask-coast.png` | 岛屿遮罩 + 海岸线视图（已发飞书） |

## 关键结论

- **默认路线 A：高度场 + 岛屿遮罩 + 分块 LOD**：1024 m 岛 / 257² 高度场 / 8×8 chunks（131,072 tris）/ `HeightMapShape3D` / 预生成 R8 岸线深度图水面 / 2–4 个 MultiMesh。GL Compatibility + Intel HD 可落地。
- **备选路线 B：低多边形 Stylized**：grid 粗网格去索引 + 平面着色，或 icosphere 浮空岛；三角数可压到 5–50k。
- **体素/Marching Cubes 只作后续扩展**：Voxel Tools 的 GPU 特性需 Forward+ compute；v1.6 对应 Godot 4.6，v1.7 对应 4.7。
- **插件核实**：Terrain3D 1.x（MIT、Compatibility 支持，2.0 计划移除）、HTerrain（MIT、维护模式）、Voxel Tools（MIT）、Gaea / Terrainy（MIT）；Terrain3D 工程需锁 1.x。
- **关键坑**：共享高度场/法线表防接缝；裙边防 LOD 裂缝；`HeightMapShape3D` 1 m 格点；Compatibility 下深度/屏幕纹理只在 fragment，NDC 要分支；GDScript 侵蚀必须离线。

## 实测（Godot 4.6 headless，本机 Intel HD 6000 机器）

- 257² 高度场（warp + FBM + ridged + mask）：**0.34–0.72 s**
- 257² 中心差分法线：**0.24 s**
- 8×8 chunks / 131k tris 网格：**0.30 s**
- 257² `HeightMapShape3D`：**0.015 s**
- 热力侵蚀 3 次：**2.72 s** → 明确放离线
- 完整 3D 场景 **GPU FPS 未实测**；文档给出 30 FPS / P95 ≤33.3 ms 的验收口径和预算。

## 验证与发布

- HTML 经 Playwright 在 **1920×1080 / 1280×720 / 390×844** 三档打开：无 console error、无横向溢出；同 seed 可复现。
- `cc-connect send` 已成功发送 2 张截图到当前飞书会话。
- git_publisher daemon 已确保运行；按任务约定，runner 将任务转入 done 后会自动按 `commit_paths` 提交并 push。
- 只做调研/文档/交互演示，未改任何游戏代码。

**相对父任务 T-20261121-020 新增**：3D 海岛的高度场/海岸塑形/分块网格/LOD/碰撞/水面/植被专项；本机生成耗时实测；Terrain3D/HTerrain/Voxel 的 Compatibility 与许可核实；可交互高度场演示。复用了父报告的 FastNoiseLite、Poisson、MultiMesh、Compatibility 结论，未重复 2D 算法对比。
