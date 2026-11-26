# 外部参考对标 · 美术质量差距量化（Art Director）

- id: T-20261121-004
- status: done
- finished: 2026-11-21T09:59:03
- log: `~/.cc-connect/tasks/done/T-20261121-004/worker.log`

## Result

T-20261121-004 完成。产物与结论如下。

## 结论

**我方 6.1 / 参考均值 8.7，总差距 2.6 = 差一档；材质（3.5）、VFX（3.7）差两档+。**

- **最致命 5 项**：G1 材质/色阶停在 3 阶平涂（27 vs 46 个 L\* 分箱；暗部色相仅 +8°，参考 +18°）→ G2 静态 A-pose / walk 步幅 3.0%H / 刀尖 91px 抢戏 → G3 UI 66 控件同权、17 槽平铺 → G4 主舞台仅 23% 屏（参考 73%）、三栏无 hero → G5 舞台 3 层 + 斩击金核 1.22:1。
- **不是“角色看不清”**：25% 下剪影仍可辨（约 11–13/16）；差的是信息量、表演与舞台感。
- **Verdict：REJECT（对标；非 build 放行评审）**，不改变 R2 的 build REJECT。

## 交付物

| 类型 | 路径 |
| --- | --- |
| 报告 | `docs/art-review/external-benchmark.md`（含评分表、参考 URL/版权表、G1–G5、P0–P2 brief、风险与局限） |
| 对比图 ① 角色同高 | `/tmp/art-benchmark/bench_01_character_100pct.png` + `_25pct.png` |
| 对比图 ② 整体画面/UI | `/tmp/art-benchmark/bench_02_screen_100pct.png` + `_25pct.png` |
| 对比图 ③ 材质近景 | `/tmp/art-benchmark/bench_03_material_100pct.png` + `_25pct.png` |
| 参考源 | 梦幻西游手游 / 闪耀暖暖 / 以闪亮之名 / 长安幻想（官方商店页 + 官网；仅在 `/tmp/art-benchmark/refs/`） |

- 已通过 `cc-connect send` 发送 3 张 100% 对比拼图 + 简短结论到飞书会话。
- `docs/task-plans/game-demos.md` 已把 T-20261121-004 标为 done。
- 未修改任何游戏代码/资产；外部图片**未入库**。git_publisher 守护进程在运行，任务转入 done 后会自动提交报告 + plan。

**一句话**：我们已从“4.2 的贴纸工具”升到“6.1 的可玩 demo”，但外部同类公开品质是 8.7；差的一档里，材质与特效是必须先补的两档+，否则外观永远停在“内部原型”。
