# 美术 Agent Blender 二次元角色能力探针

- id: T-20261121-029
- status: done
- finished: 2026-11-21T20:17:48
- log: `~/.cc-connect/tasks/done/T-20261121-029/worker.log`

## Result

完成。T-20261121-029 探针样片 **青禾 / Qinghe** 已真实构建、渲染、导出并校验；3 张代表图 + 修正版角色卡已通过 `cc-connect send` 发到飞书。

## 结论先行

**Blender-only 链路可以跑通**：原创 → 程序化建模 → toon 材质 → 分层眼 → 22 骨骨架 → GLB → EEVEE 渲染 → 复导入验证，约 1 小时。**离生产级二次元角色仍有明显差距**；Tripo 图生 3D 因无 key 未测。

## 交付物

- `docs/agent-capabilities/blender-anime-probe.md`：能力/限制/渲染矩阵/质量自评/差距清单/Tripo 补测清单/交接
- `agent-probes/blender-anime-girl/`：`qinghe.blend`、`qinghe.glb`、构建/渲染/校验/引擎探针脚本、6 张程序化贴图、四视图 + 脸部特写 + 角色卡 + 25% 缩略图 + 纯黑剪影
- `docs/task-plans/game-demos.md`：T-029 状态与产出已更新

## 实测关键点

| 项 | 结果 |
|---|---|
| 比例/规格 | 4.8 头身轻 chibi；1.30 m（含呆毛 1.388 m）；103,558 tris + 101,870 描边壳 |
| 绑定/GLB | 22 骨 A-pose；GLB 7,015,008 B；3.4.1/4.2.9 复导入均通过，22 joints、UVMap、3 张嵌入贴图、0 动画 |
| 渲染 | Blender 3.4.1 EEVEE Legacy；1440×1800/1440×1440、32 spp；6 板共 87.2 s（首帧 53.5 s 含编译，其余 8–9 s） |
| 自检 | 纯黑剪影覆盖 14.17%；25% 缩略图；GLB JSON 2 meshes / 1 skin / 3 images |
| 4.2.9 Workbench / EEVEE Next | **SIGSEGV（-11，draw manager），默认立方体也崩** → 本机 4.2 GPU 路径不可用 |
| 4.2.9 Cycles CPU | 能渲染（26.4 s / 320×400 / 8spp），但 Shader-to-RGB toon 节点不兼容，角色变深色 |
| Freestyle | 能出线但 320×400 单球 visibility 51 s，已弃用；改用倒壳描边 |
| Tripo | `TRIPO_API_KEY` 缺失（env / `teamai env list` 均无）；经 127.0.0.1:7897 代理可达，API 返回 401；未伪造输出 |

## 质量边界（自评 2/10 生产就绪）

正面/3-4 脸和配色可看（脸约 7.5/10）；**侧视眼白 decal 浮贴**、头发平涂无发丝、手部刚性、voxel remesh 无动画环线、描边几何翻倍。作为能力探针/概念样片成立，不可直接作为游戏资产。

## 交接

- **game-engineer**：4.2 GPU 崩溃定位/固定 3.4.1；减面/retopo/UV/权重；引擎导入与描边开关
- **game-art-director**：独立复评风格/比例/脸/发
- **game-qa-lead**：按报告中的数字建立验收 golden
- **T-20261121-031 / Tripo**：补 key 后按报告 §7 跑图生 3D，使用正交参考图并记录 task id/credits；清理后再评审

未手动 commit；`git_publisher` 将按 task JSON 的 `commit_paths`（`docs/agent-capabilities/`、`agent-probes/`、`docs/task-plans/game-demos.md`）提交。未修改 `.claude/agents/game-artist.md`，未改其他项目。
