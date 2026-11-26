# Flow Field 审计级性能复测与优化消融（Game Engineer）

- id: T-20261121-011
- status: done
- finished: 2026-11-21T15:09:02
- log: `~/.cc-connect/tasks/done/T-20261121-011/worker.log`

## Result

## 交付完成

**结论**：审计级消融复测已落地。1280×720 / 1000 智能体 / 5 轮：默认配置 **26.4 FPS**（初版 11.0，同轮归一 **2.17×**），P95 **57.9 ms**（初版 145.4）；1920×1080 离屏：16.8 vs 8.6 FPS。独立增益：关拖尾 AA **1.65×**、半采样 **1.25×**、10Hz **1.13×**（1080：1.46 / 1.35 / 1.22）。对比图已发送飞书。

### 改动文件

| 类型 | 文件 |
| --- | --- |
| 模拟开关/计数 | `godot-flowfield/scripts/flow_sim.gd`（`large_group_10hz` 默认 true；精确 step 计数） |
| 视图开关 | `godot-flowfield/scripts/flow_view.gd`（`trail_antialias` 默认 false；`trail_half_sampling` 默认 true） |
| 新 bench | `tools/bench_ablation.gd`、`tools/run_ablation.sh` |
| 汇总/画图 | `tools/summarize_ablation.py`、`tools/plot_ablation.gd` |
| 结果 | `docs/perf/REPORT.md`、`ablation_1280x720.csv`、`ablation_1920x1080.csv`、`runs_raw.json`、`ablation_chart.png`、`bench_*.log`、`env_log.txt` |
| 文档 | `docs/TECH.md` §5.2/§6.1、`docs/迭代记录.md` T-011 段、`docs/task-plans/game-demos.md` |

### 关键参数

- 1280×720 真实窗口；1920×1080 离屏 SubViewport（屏幕 1440×900，macOS 会把 1920 窗口夹到 1440×762；present 成本不计）。
- 地图 medium / seed 421；1000 主档 + 500 对照；每配置每轮 60 预热 + 300 采样；**5 轮**；配置顺序每轮循环左移；vsync off。
- 8 配置完整 2×2×2：B / -AA / 10Hz / 1/2 / -AA+10Hz / -AA+1/2 / 10Hz+1/2 / ALL；500 档 4 组；图层归因 4 变体 × 3 轮。
- 每轮记录 load1/load5、CPU_Speed_Limit、draw calls/objects/primitives/显存；Performance 计数交叉校验。

### 核心结果与归因

- 拖尾 AA 开→关：objects 138,088→58,087、primitives 151,438→71,436（约 −80k 各）。
- 半采样：AA 开时再减 40k/40k；AA 关时只减 5k/5k；先关 AA 再开半采样 +71%。
- 10Hz：逻辑步长中位 18.28→16.17 ms（720）、22.84→16.92 ms（1080），预算 55%→48% / 68%→51%；主要买 CPU 余量。
- 图层归因：隐藏箭头 **+27.5 FPS**（primitives 66,436→21,400），隐藏 agents+trails +6.8 FPS，隐藏拖尾 −0.7（噪声内）→ **箭头是剩余最大渲染项**，属视觉变更，本轮未改。
- 500 对照验证 >700 阈值：B 26.0 / -AA 40.7 / 1/2 27.1 / -AA+1/2 42.6 FPS。

### 自测输出

- `FLOWFIELD_SMOKE_OK`（28 PASS；500 智能体逻辑均值 4.64 ms；可复现偏差 0.000000 px）。
- `--headless --quit-after 600`：**0 ERROR / SCRIPT ERROR**。
- 旧 `bench_flowfield.gd`：`BENCH_DONE`；200/500/1000 = 43.1/43.3/32.2 FPS（负载下）；0 ERROR。
- 默认 1920×1080 截图与 T-009 `01_flow_500.png` 构图/图层/UI 一致（仅建场时间标签 9.61 vs 9.30 ms）。
- 两次 bench 日志 0 ERROR。

### 已知风险 / 局限

- **绝对 FPS 低于 T-009 的 47.0**：复测期间飞书/浏览器/其他 worker 同时运行，load1 5.23–24.68（中位 9.34），swap 已用约 4.3–4.5 GB；同轮归一与引擎计数是主证据，绝对数不可跨环境比较。
- 1080 为离屏渲染（present/blit 不计）；窗口未获焦点（macOS 可能节流，仅影响绝对值）。
- GL Compatibility 无 GPU 计时器；RenderDoc 未安装且不支持 macOS；Xcode GPU Capture 仅 Metal，GL 路径不可捕；已用图层隔离 + RenderingServer 计数替代。
- worst frame 含 0.5–1.5 s 的 OS/换页级停顿；报告同时给每轮 P95 中位与合并 1500 帧分布。
- 原始数据约 750 KB，已控制在 1 MB 内。

`git_publisher` 的 `commit_paths` 覆盖 `godot-flowfield/` 与 `docs/task-plans/game-demos.md`；任务标记完成后自动提交入库。
