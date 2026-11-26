# 复刻《Memoria Wake》式等轴类魂银河城（雨伞弹反）Vertical Slice

- id: T-20261125-005
- status: done
- finished: 2026-11-25T13:12:48
- log: `~/.cc-connect/tasks/done/T-20261125-005/worker.log`

## Result

## 交付状态

已完成 `godot-dream-parry/` 原创等轴类魂 Vertical Slice，核心机制、类魂循环、遗物隐藏通路、中文 HUD、验收工具、1920 截图和 10 秒演示均已落盘。

### 实现计划与结果

| 步骤 | 验证 |
| --- | --- |
| 1. 参考拆解：`yt-dlp` + `ffmpeg` 抽帧，只留 `/tmp` | 未复制视频/素材进仓库 |
| 2. 玩家手感：雨伞轻/重击、0.18s 弹反、0.26s 闪避 i-frames、精力、共享忆能 | smoke 140 项全通过 |
| 3. 敌人/Boss：普通梦魇 + 钟摆守梦人、预警、硬直/破韧/死亡、二阶段、攻击令牌 | 逻辑与真 GPU 战斗验证 |
| 4. 类魂循环：2 盏残梦灯、死亡 2.4s 复活、2 枚记忆残片、窥梦棱镜开断桥 | 真实 WASD 走桥、碰撞层与状态验证 |
| 5. HUD/UI：血/精力/忆能、弹反提示、Boss 血条、目标、暂停、梦碎/胜利 | 截图与状态机验证 |
| 6. 验收物料：7 张 1920×1080 截图、10s MP4/GIF、性能采样 | 真 GPU 日志无错误 |

### 关键参数

- 弹反窗 **0.18s**；成功 → 敌人硬直 **1.65s**、+20 忆能、反击 ×2.2。
- 闪避 i-frames **0.26s**；回梦 **35 忆能 → 35 HP**；遗物开门 **25 忆能**。
- 普通梦魇 HP 60；钟摆守梦人 HP 160，半血进入二阶段；丧钟 AoE 不可弹反。
- 相机正交 **14.3**（Boss 16.2），offset `(10.8, 13.8, 10.8)`。
- 角色 KayKit CC0：Knight 0.96 / Rogue_Hooded 0.98 / Mage 1.28，均保留程序化缺图回退。

### 自测输出

```text
godot --headless --path godot-dream-parry --quit-after 600
→ exit 0，无 SCRIPT ERROR / ERROR / WARNING

godot --headless --path godot-dream-parry -s tools/smoke_dream_parry.gd
→ DREAM_PARRY_SMOKE_OK checks=140

screenshot tool
→ DREAM_PARRY_SHOTS_OK count=7 size=(1920, 1080)

真实窗口性能（vsync off，Intel HD 6000）
1280×720：待机 51.0 FPS / Boss 实战 45.0 FPS
请求 1920×1080，被 1440×900 屏幕夹取到 1440×762：待机 68.6 FPS / Boss 实战 55.9 FPS
```

### 交付文件

- 项目：`godot-dream-parry/`
- 文档：`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md`
- 验收报告：`docs/agency/T-20261125-005.md`
- 截图：`docs/shots/01_awakening_court.png` … `07_victory.png`（均 1920×1080）
- 视频：`docs/dream_parry.mp4`（10.000s, 1280×720）、`docs/dream_parry.gif`

### 飞书发送

已用 `cc-connect send` 发送：

- `02_parry_window.png`
- `04_relic_bridge.png`
- `06_boss_duel.png`
- `dream_parry.mp4`

返回：`Message sent successfully.`

### 已知风险

1. **原生 1920×1080 实时 FPS 未能实测**：本机显示器 1440×900；1920 截图使用离屏 SubViewport，属于离线捕获，不代表实时 FPS。1440 窗口实测 >30 FPS。
2. 中文 HUD 依赖系统 CJK 字体；跨平台发行建议嵌入 Noto Sans SC。
3. 无音频、手柄、标题菜单、磁盘存档；重开进程即从醒梦庭开始。
4. Boss 以“巨钟帽”剪影为主，身体辨识度弱于普通梦魇，已在报告中记录为美术取舍。
5. 未手动提交 Git；`git_publisher` daemon 已运行，按任务 `commit_paths` 处理（仅项目目录 + 计划文件），未改动其他项目。
