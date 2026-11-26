# 复刻 Godot Particles 魔法发射特效教程

- id: T-20261121-037
- status: done
- finished: 2026-11-22T00:49:09
- log: `~/.cc-connect/tasks/done/T-20261121-037/worker.log`

## Result

**已完成 T-20261121-037。** 项目在 `godot-magic-vfx/`，Godot 4.6 / GL Compatibility / 3D，可交互运行。参考视频经抽帧确认是 **Godot 4.2.2 3D 特效教程**，原出处为 Le Lu《VFX for Games #11 — Magic Projectile VFX (Fireball)》（B 站中配 BV1v7sn6UEnu / UP 双雷交火），复刻其“3D 火焰头 + 滚动火焰拖尾 + 火星 + 动态光”构成；素材全部原创。

**交付与验证**
- `godot-magic-vfx/`：1/2/3 三系魔法、蓄力/发射/拖尾/命中/余辉完整链路、木桩受击/击倒/重建、慢放/统计/自动演示、T/R/F/A 操作。
- 自测：`tools/smoke_magic_vfx.gd` → `MAGIC_VFX_SMOKE_OK checks=all`；`tools/verify.sh` → SMOKE PASS + DELIVERABLES PASS。
- **10 张真实 GPU 1920×1080 截图**：`docs/shots/01…10.png`（overview/蓄力/炎爆飞行/三种命中/慢放/三系连发）。
- **10.93 s MP4**（1280×720@30fps）+ GIF：`docs/magic_vfx_demo.mp4` / `.gif`。
- 文档：`README.md`、`docs/TECH.md`（节点/材质/粒子参数/教程差异/GL 限制/清理/性能）、`docs/迭代记录.md`、`CREDITS.md`（教程出处 + 原创声明）。

**性能保留项（已在 TECH §7.2 记录并 handoff）**
- 同机最小基准 720p 58.2 / 1080p 57.1 FPS；demo 空闲 44.6 / 24.6 FPS。
- **但发射/命中时出现 0.3–2 s 的 GL 驱动级停顿，战斗中未达到 30 FPS**（NORMAL 720p 10.4、1080p 18.8；STRESS 20.3、15.8）。已做 quad 拖尾、头部/粒子资源缓存、光源池化、MSAA 关闭、粒子 -45%、去命中 Smoke 等；剩余方向：per-spell impact rig 池化或命中粒子改 CPUParticles3D，1080p 内部降分辨率，并在 cleaner 机器复测。
- 粒子峰值 284 / 2400；smoke 验证无泄漏。

已通过 `cc-connect send` 发送 3 张代表截图 + MP4 到飞书。提交路径已声明为 `godot-magic-vfx/` + `docs/task-plans/game-demos.md`（publisher 在任务收尾后按 commit_paths 发布）。
