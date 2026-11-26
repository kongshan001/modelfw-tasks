# 调研 · 鬼灭「无限城」AI 3D 动作游戏 + MotionStage 工具

- id: T-20261121-032
- status: done
- finished: 2026-11-21T19:51:47
- log: `~/.cc-connect/tasks/done/T-20261121-032/worker.log`

## Result

T-20261121-032 完成。

**交付**
- `docs/motion-stage-and-ai-3d-game-teardown.md`：结论先行；视频时间线/三坑表；乔哈里四格图；MotionStage 技术栈/能力/许可/导出表；`godot-changan-action` 接入方案与最小验证步骤；IP 边界；AI 工作流 checklist；来源与限制。
- `docs/shots/motionstage-action-library.png`、`docs/shots/motionstage-wukong-glb.png`：本机运行 MotionStage 4.6.0 的实拍截图。
- 已通过 `cc-connect send` 发送两张截图到当前飞书会话。

**核心结论**
1. **三个坑的本质是任务类型错配**：模型（AI 手搓 → Tripo 图生 3D）、动作（AI 手摆 → Mixamo + 逐帧反馈）、打击感/审美（只能一版一版试，人拍板）。视频的 2×2 四格图（许愿/找工具/问它/一版一版试）是最可复用的方法。
2. **MotionStage 是“动作审阅 + 候选管理 + 轻量修正”工具**，不是建模/动捕/重定向/引擎；MIT 许可，必须保留 LICENSE 与第三方 notices。
3. **本机实测**：GLB 导入、动作分类、`motion-check`、practice、`register→preview→adopt→export-action` 全链路可用；用本仓库原创 `wukong_ultimate.glb` 检出 Run 2 处脚滑（0.4768/0.4269）与 8 条四元数符号提示；导出 GLB 3.26 MB、6 个 clips、buffer 内嵌。
4. **接入建议**：`godot-changan-action` 的 11 个动作先过 MotionStage 动作 QA 门禁 + 逐帧美术评审，再进 Godot；Blender 保持权威源，GLB 作为交换格式。MotionStage 不能替代 IK/布料/状态机/hitstop/相机震动/VFX，也不能判断“好不好玩”。
5. **IP**：未复制鬼灭任何画面/游戏素材/角色；只研究流程与 MIT 工具。

**限制**：FBX 链未端到端验证（本机 MotionStage `doctor` 对 Blender 3.4.1/4.2.9 均报不可用，手动 `--version` 正常）；视频无官方字幕，时间点为烧录字幕抽帧（±2–4 s）；未游玩 B 站 Toy 游戏。未改游戏代码/资产。

`commit_paths` 已声明为本文档、`docs/shots/` 两张截图与 `docs/task-plans/research-docs.md`，由 git_publisher 在任务归档后提交。
