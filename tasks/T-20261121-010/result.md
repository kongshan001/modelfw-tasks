# 调研 · 回合制游戏法术表现性能分析与审计方法

- id: T-20261121-010
- status: done
- finished: 2026-11-21T14:22:20
- log: `~/.cc-connect/tasks/done/T-20261121-010/worker.log`

## Result

T-20261121-010 完成（仅调研/文档；`godot-battle/` 未改任何代码或资产）。

**交付**

| 文件 | 内容 |
|---|---|
| `docs/spell-vfx-performance-audit.md` | 结论先行 + 四层拆分 + 回合制专属方法 + 工具链“能/不能回答什么” + 7 步流程 + 预算表/门禁表/报告模板 + Godot/Unity/Unreal/Three.js 映射 + 37 条来源 + `godot-battle` 可直接执行的审计清单 |
| `docs/spell-vfx-performance-audit-交互版.html` | 复用仓库讲义设计系统：21 项检查表、D0–M2 档位切换、帧预算/粒子估算计算器、fail-closed 判定、Markdown 报告生成；纯前端无外部依赖 |
| `docs/shots/spell-vfx-audit.png`、`spell-vfx-audit-checklist.png` | 已通过 `cc-connect send` 发送 2 张截图 |

**核心结论**

1. **审计单元**：Cast（单次施法）→ Turn（回合窗口）→ Battle（整场）→ Soak（20–30 分钟热稳定）；异常先归到 cast，再看 turn，最后看整场。
2. **三套证据不可替代**：逐帧帧时间（用户是否卡）、引擎计数器（卡在哪个阶段）、GPU/资源抓帧（为什么卡）。p95/p99 按整段场景算；单 cast 只报 worst / 超预算帧数。
3. **回合制红利与坑**：可预知序列 → 指令阶段预热/预加载/预编译；但 `playback_speed` 只缩放 `wait()`，tween/粒子不缩放，**2×/skip 必须单独审计**。
4. **本项目关键事实**：GL Compatibility 无管线预编译；macOS+Compatibility 下 Godot Visual Profiler 不可用、RenderDoc 不支持 macOS；`VFXFactory._burst()` 粒子翻倍、`screen_flash()` 每次创建 1920×1080 全屏层、SFX 池仅 8 个、每 cast 无池化。
5. **首轮政策门槛**：60fps p95≤16.7ms / p99≤20.0 / worst≤33.3；30fps p95≤33.3 / p99≤40.0 / worst≤66.7；每 10 次施法 0 个 >2× hitch；缺数据 = FAIL。
6. **三个优先场景**：`fire_spell` 单体大招 → `thunder_storm` 4 目标 AoE → `sweep` 2× + skip 连发。

**局限**：本轮未做真机采样，所有阈值均为首轮政策值；星穹铁道/阴阳师未检索到可核验的官方 VFX 性能审计分享，已明确标注并未引用社区数字。下一轮建议由 `game-engineer` 新增 1 个只读 `tools/audit_spell_vfx.gd` sampler，按 S0–S6 采基线后校准门槛。
