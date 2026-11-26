# 调研 · Blender 二次元女性角色管线（供美术 Agent 能力建设）

- id: T-20261121-030
- status: done
- finished: 2026-11-21T20:54:34
- log: `~/.cc-connect/tasks/done/T-20261121-030/worker.log`

## Result

已完成 **T-20261121-030**。交付两份文档 + 两张原创图表，并已通过 `cc-connect send` 发送最终版图片到飞书。

## 交付物

| 文件 | 内容 |
|---|---|
| `docs/agent-capabilities/blender-anime-pipeline.md` | 结论先行、4 条路线对比、角色管线、工具/许可表、L0–L4 分级、agent toolkit、本机可行性、56 条来源 |
| `docs/agent-capabilities/blender-anime-skill-draft.md` | 可直接改成 SKILL 的草案：输入/输出契约、预设、阶段门禁、Tripo CLI/REST、无 key 降级、凭据安全 |
| `docs/shots/blender-anime-routes.png` | 路线对比图（原创） |
| `docs/shots/blender-anime-quality-tiers.png` | L0–L4 质量分级图（原创） |

## 核心结论

- **默认路线 C：原创正交三视图 → Tripo P2/H3.1 → Blender 3.4.1 重建脸/眼/发 + toon + 绑定 → GLB/VRM。**
- **单 agent 现实目标 L2**（1–3 天，可展示/可动画/可进引擎）；**L3 需人类美术指导 + 2–6 周/角色**；**L4 是团队·月级**，不是一次生成。
- **Tripo 官方 v3 能力**：P2 原生四边面（48–25,000 quads）、H3.1 高精度（Standard 1.5M / Ultra 2M tris）、Auto Rig 25 credits 且支持 VRM 骨骼命名、image-to-3D 20–30 credits（1 credit=$0.01）、CLI 支持 `--json`/`--dry-run`/MCP。
- **许可风险**：Tripo 免费档 Tripo 保留广泛权利、付费档才较完整拥有且输出不唯一；Meshy 免费档 CC BY 4.0（需署名）；VRoid 基础资产非 CC0 且禁止做“角色生成器”应用；MB-Lab 默认输出 AGPL-3。
- **本机硬约束**：Intel HD 6000 / 1536 MB；4.2.9 Workbench/EEVEE Next 均 SIGSEGV（T-029 实测）；最终出图固定 3.4.1 EEVEE Legacy。Tripo 必须走 `127.0.0.1:7897` 代理。

## 诚实标注

- 本机无 `TRIPO_API_KEY`，**Tripo 实际生成质量未实测**；相关能力/价格为 2026-11-21 官方文档快照，P 系列价格提交前需 `--dry-run`/控制台确认。
- 未安装任何软件；Auto-Rig Pro / Hair Tool 未实测，只核对购买页价格/许可。
- 4.2.9 崩溃根因未定位，仅记录现象与栈。
- 未复制《原神》或任何 IP 素材。

`commit_paths` 已限定为上述 5 个具体文件，避免 `docs/shots/` 目录误收其他任务图片；任务归档后由 `git_publisher` 提交/push。
