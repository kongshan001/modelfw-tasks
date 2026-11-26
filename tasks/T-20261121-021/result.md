# Godot 程序化地图生成优秀案例复刻（T-020 follow-up）

- id: T-20261121-021
- status: done
- finished: 2026-11-22T16:04:38
- log: `~/.cc-connect/tasks/done/T-20261121-021/worker.log`

## Result

**交付完成**：`godot-proc-map/` 已实现并跑通两条程序化地图管线（BSP 地牢 + 噪声群岛 Hero），统一中文查看器、确定性种子、分阶段/单步/速度、五类调试叠加、统计/FPS、7 张 1920×1080 截图 + 10s MP4/GIF 均已生成，代表性附件已通过 `cc-connect send` 发到当前飞书会话。

## 交付物

- 新项目：`godot-proc-map/`（Godot 4.6 / GL Compatibility，无第三方运行时依赖）
- 文档：`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md`
- 媒体：`docs/shots/01..07_*.png`、`docs/proc_map_demo.mp4`（10.000s / 1280×720 / 30fps）、`docs/proc_map_demo.gif`
- 回写：`docs/godot-procgen-survey.md` §7.5、`docs/algorithm-demos-index.md` 第 4 个 demo、`docs/task-plans/game-demos.md` T-021 状态/产出；task JSON 的 `commit_paths` 已补上这两份根文档，交由 `git_publisher` 提交。

## 关键参数

| 项 | 值 |
| --- | --- |
| 默认种子 | 地牢 `2137`；群岛 `9001` |
| 地图 | 地牢 64×48 / 80×60；群岛 96×64 / 112×72，32px/格 |
| BSP | 最小叶 10×8、深度 6、最多 16 叶、房间 ≥5×4、默认环路 12% |
| 群岛 | Simplex 海拔 freq 0.0125/3 oct；湿度 0.022；温度 Perlin 0.028；雪线 0.69±0.025；POI 6；河源抬升阈值 0.26 |
| Hero 视觉 | 连续水色 + 9–10px 群系 alpha 过渡 + hillshade + 双面海岸泡沫 + 屏幕空间 POI 标签 |
| 机位 | 群岛按陆地包围盒 +5 格、地牢按地板包围盒 +6 格 fit；支持拖动/滚轮/双击复位 |
| 动画 | 无外部模型/动画；全部瓦片、树、POI、火把、光晕运行时绘制 |

## 自测输出（真实结果）

```text
UI_CONTRACT_OK
DUNGEON seeds=40 rooms_avg=15.5 median_ms=17.45 p95_ms=24.67 stress_median_ms=42.78
BIOME seeds=100 largest_min=95.9% rivers_min=1 poi_range=6..6 median_ms=63.22 p95_ms=74.21
PROC_MAP_SMOKE_OK
```

- `godot --headless --path godot-proc-map --quit-after 600`：0 ERROR / 0 SCRIPT ERROR。
- 真实 GPU（1280×720，vsync off）两轮：最终轮群岛 93.7 / 全调试 76.7 / 地牢 123.3 / 生成中 130.0 FPS；另一轮 97.3 / 94.0 / 131.3 / 122.5 FPS。最低采样 67 FPS，均远高于 30。
- 生成耗时按算法本体统计；应用耗时（TileMapLayer 写格 + 调试纹理 + 装饰重绘）单列在 TECH/迭代记录，未混入生成预算。
- 截图/视频中 FPS 标签显示 `FPS · 录制`，避免 PNG 抓帧停顿污染性能数字；真实 FPS 以 probe 为准。

## 已知风险

- 使用运行时烘焙 `TileSetAtlasSource` + 自定义 16 向 terrain 解析器，**没有**用 `set_cells_terrain_connect`；语义等价，但若 QA 强制检查 Godot Terrain API 会不满足。
- 生成在主线程分阶段执行；当前 median 63ms，但阶段切换应用仍有约 100–200ms（高负载）一次性写格成本，已如实记录，未用 WorkerThreadPool。
- 视觉为 32px 程序化瓦片，近景可见方格；不是手绘资产。
- 共享机器负载波动会导致 p95/FPS 变化；文档已注明两轮采样。
- 其他 worker 在仓库里的未提交改动（如 `docs/task-routing.md`、`docs/task-plans/research-docs.md` 等）**未触碰**。

相对父任务：T-020 因 API 中断失败，本轮以 T-040 完成的调研 brief A/B 为输入，新增了完整可运行工程、原创瓦片/UI、连通/确定性/A*/Poisson 验收、真实 GPU 数据、10s 演示和根文档回写。
