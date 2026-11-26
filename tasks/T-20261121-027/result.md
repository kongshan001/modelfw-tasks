# 调研 · 独立开发者 10 个开源游戏工具链

- id: T-20261121-027
- status: done
- finished: 2026-11-21T18:55:01
- log: `~/.cc-connect/tasks/done/T-20261121-027/worker.log`

## Result

已完成 **T-20261121-027**：10 个开源工具逐项核实、采用矩阵、最小工作流、风险合规与交互版页面均已落地，2 张代表性截图已发飞书。

## 交付物

| 文件 | 内容 |
| --- | --- |
| `docs/open-source-solo-gamedev-toolkit.md`（547 行） | 结论先行、10 工具总表、逐工具能力/边界、视频 claim 核实、采用矩阵、最小工作流、本机可行性、风险合规、33 条来源 |
| `docs/open-source-solo-gamedev-toolkit-交互版.html`（60K，单文件无外部依赖） | 复用仓库讲义设计系统；10 张工具卡按 **引擎/美术/3D/语音/NPC/剧情** 筛选，按 **当前可用/值得评估/不进主线** 二次筛选；MIT/Apache/GPL/LGPL 许可徽章；5 条泳道管线图；深/浅主题 |
| `docs/shots/open-source-solo-gamedev-toolkit*.png` | 4 张：整页、工具卡（语音筛选态）、管线图、首屏 |
| `docs/task-plans/research-docs.md` | T-027 状态更新为 done，记录产出与结论 |

## 关键结论

- **本仓库主线：Godot + Blender。** Godot 当前 stable 4.7.2（MIT）；Blender 5.3.0（GPL-2.0-or-later）。仓库现有 demo 多为 4.6，升级前需回归。
- **值得按需评估（6 个）**：Whisper（字幕/台词，本地 CPU 可跑）、OpenVoice（中文配音，需本人授权）、TripoSR（云端单图底模）、ComfyUI（云端概念图，GPL-3.0 + 模型权重另算）、SB3（离线 RL 实验）、Ren'Py（纯剧情原型）。
- **不进主线（2 个）**：Unity ML-Agents（锁 Unity 6000.0+ 与 Python 3.10.1–3.10.12）；RVC（声音授权/伦理风险最高）。
- **本机 Intel Mac 无 CUDA/MPS**：ComfyUI、TripoSR、RVC 训练、ML-Agents 必须云端 GPU 或 Unity；Godot/Blender/Ren'Py/Whisper CPU/SB3 小实验可本地。
- **视频 claim 核实**：TripoSR「A100 <0.5s」与 OpenVoice「V2 MIT 免费商用」均有官方 README 依据；RVC 10 分钟、ComfyUI 4GB、RVC 170ms 标注为推荐值/厂商口径，并写明前提。

## 验证

- Playwright 实测：10 张卡片；语音筛选显示 3 张；组合筛选空态正常；重置恢复 10 张；桌面 3 列、移动 1 列，无横向溢出；console 0 错误。
- `cc-connect send` 已发送 2 张代表性截图（工具卡 + 管线图）。
- 未安装任何软件、未改动游戏项目；未手动 commit，按 `commit_paths` 交给 `git_publisher`（任务转 done 后发布）。
