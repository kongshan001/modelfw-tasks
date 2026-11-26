# Flow Field 技术原理报告 + 文档沉淀（T-009 follow-up）

- id: T-20261121-012
- status: done
- finished: 2026-11-21T15:40:21
- log: `~/.cc-connect/tasks/done/T-20261121-012/worker.log`

## Result

## 完成：T-20261121-012 · Flow Field 技术原理报告 + 文档沉淀

结论先行：**WFC 生成世界，Flow Field 给出全局方向，Steering 负责局部不撞。** 本线程新增了原理报告、单文件交互讲义、引擎无关数据包与三 Demo 总索引；**未改游戏代码/资产/默认视觉**。

### 交付物

| 文件 | 内容 |
| --- | --- |
| `godot-flowfield/docs/TECHNICAL_PRINCIPLES.md` | 结论先行；三算法对比与选型；Flow Field 深挖（BFS/流场/采样/重建/积分/渲染/复杂度/参数/代码位置）；T-011 的“机制 → 成本 → 验收”因果链；性能预算与审计方法；跨引擎四层拆分、映射表、移植契约与验收清单；来源表（URL + 访问日期） |
| `godot-flowfield/docs/TECHNICAL_PRINCIPLES-交互版.html` | 单文件无外部依赖，复用仓库讲义设计系统；可编辑代价/积分/流场三视图 canvas（可画障碍/设目标，实时 BFS 重算）、T-011 消融数据切换图表、预算计算器、移植检查清单 |
| `godot-flowfield/docs/portable/flowfield_params.json` | 引擎无关参数：坐标、邻域顺序、BFS/流场规则、模拟/渲染参数、审计场景、移植规则 |
| `godot-flowfield/docs/portable/flowfield_sample_medium.json` | 36×24 C 形样例完整 cost/integration/flow；**835 可达、最大积分 31、单调坏格 0、斜穿墙角坏格 0**，与 Godot smoke 一致 |
| `godot-flowfield/docs/portable/manifest.json` | 坐标/单位/深度/时间/确定性契约、文件 sha256、验收清单 |
| `godot-flowfield/docs/TECH.md` §6.2 | 审计级成本排序、500→1000 解释、P95/hitch 口径、绝对 FPS 不可跨会话比较、可移植数据链接 |
| `godot-flowfield/README.md` | 原理报告/交互版入口 + T-011 审计口径提示 |
| `godot-flowfield/docs/迭代记录.md` | 追加 T-012 文档沉淀记录 |
| `docs/algorithm-demos-index.md` | WFC / Steering / Flow Field 的 README、TECH、迭代记录、perf 数据、视频、本报告与可移植包索引 |
| `docs/shots/flowfield-principles-flow.png`、`flowfield-principles-ablation.png` | 2 张暗色主题 HTML 截图（2880×2300 / 2880×1920） |

### 相对 T-009 / T-011 的新增结论

- **500→1000 变平不是算法免费**：500 档半采样/10Hz 不生效（2,500 条拖尾、15Hz）；1000 档半采样生效（仍 2,500 条）且刷新降到 10Hz。500 的 `-AA` 计数 53,086/64,434 与 1000 `ALL` 的 53,087/66,436 几乎相同；关闭策略的初版 500→1000 为 **26.0→11.0 FPS**。
- **平均 FPS 与流畅度分离**：1280 ALL 合并 1500 帧仍有 **56%** 的帧 >33.3 ms、**26%** >50 ms；验收应看 P95 + hitch，worst 用于定位 OS 级停顿。
- **成本排序（默认配置）**：箭头层 ≫ 智能体层（含每帧 2N 次 MultiMesh 更新）> 拖尾层 ≈ 背景/UI；隐藏箭头 **+27.5 FPS**，优化后的拖尾已接近免费。
- **跨引擎契约**：A 数据协议 / B 算法 / C 渲染表现 / D 工具链四层拆分；坐标、单位、锚点、深度、图集、时间、确定性、manifest 八项契约与验收清单。

### 验证

- 交互版 Playwright 加载：**0 console error / 0 pageerror**；三视图统计 **835 / 835 / 31**；障碍编辑、页签、目标设置、图表切换、预算计算、主题切换均通过。
- HTML 内嵌 T-011 数据与原始 CSV 逐项比对：**0 处不一致**（16 个配置 × FPS/P95 中位与范围 + objects/primitives）。
- `manifest.json` 所有 sha256 重算一致；样例数组长度均为 864。
- 2 张截图已通过 `cc-connect send --image` 发送成功；文本摘要由 runner 统一发送。

### Git 说明

原 task JSON 的 `commit_paths` 缺少 `godot-flowfield/docs/portable/`、`godot-flowfield/docs/迭代记录.md`、`godot-flowfield/README.md`，已补齐，避免交付未入库。待调度器把任务移入 `done/` 后，`git_publisher` 会按更新后的 `commit_paths` 自动提交并 push 到 `origin/feat/ai-slice`。

### 未改动

- 游戏代码、场景、资产、默认视觉、默认性能行为均未改动；`docs/perf/` 原始数据未改；仅新增/更新文档、数据包、索引与截图。
