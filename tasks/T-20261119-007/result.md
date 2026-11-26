# Reelward 美术升级（T-002 follow-up）

- id: T-20261119-007
- status: done
- finished: 2026-11-19T22:04:45
- log: `~/.cc-connect/tasks/done/T-20261119-007/worker.log`

## Result

已完成 Reelward 的整体视觉升级并端到端自测。核心玩法/数值/94 项断言未改。

## 1. 改了什么

**符号**
- 6 个转轮符号从 16×16 升到 **32×32**：自动 1px 墨色描边、受光/阴影面、高光、符文点缀、稀有度色；格位内 96×96（3×）显示。
- 心形重绘为 16×14（描边+高光），新增 16×16 金币；中奖格有金色脉冲/线迹/行进光点。

**背景**
- 启动时烘焙：整屏天空 640×360、战场天空 320×245（月亮/星云/极光）、云 ×2、远山、神殿（窗光/门光/挂旗/藤蔓）、近景废墟、地砖、雾。
- 云/山/神殿/废墟以不同速度漂移，配月光束、流星、雾带、浮尘、余烬、地砖符文闪光。
- `_atmo()` 按波次/商店/Boss/胜负切换天空、云、雾、地面和 UI 强调色。

**机台**
- 金属框+黄铜倒角+包角铆钉+跑马灯+玻璃反光+卷轴深槽，烘成 580×596 纹理；卷轴九宫格底板烘成 416×408。
- 滚动残影/模糊条/错峰停轮回弹；中奖线双层发光；拉杆弹簧摆动；SPIN 按钮 hover/按下/光泽扫描。

**UI**
- SystemFont 方案：SF Mono/Menlo/Consolas + Avenir Next + PingFang SC/Noto Sans CJK 回退，不打包字体。
- HUD 重排（心/金币/波次菱形/seed/倍速 chip），底栏键帽，商店卡稀有度色/图标底座/hover 抬升/扫光/售罄印章，胜负面板点线统计表 + 键帽提示。

**VFX**
- 命中火花拖尾、描边伤害数字、弓箭/法球投射物拖尾、近战弧光、受击闪白+击退、死亡溶解剪影+余烬、屏震、闪白/红闪、金币喷射、胜利彩带、波次/Boss 横幅、商店/胜负过渡。
- Boss“齿轮暴君”：旋转齿轮轮廓、独眼核心、齿轮冠、双臂、光环/余烬。

## 2. 新增/修改文件

- 改：`src/reel_art.gd`（重写 32×32 符号 + 预烘焙美术）、`src/reel_game.gd`（表现层/VFX/性能）、`tools/screenshot_slot.gd`（7 张）、`tools/capture_slot_gif.gd`（10s 巡览）、`tools/verify.sh`、`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`assets/CREDITS.md`、`docs/reelward.gif/.mp4`、`docs/shots/*.png`。
- 新增：`tools/perf_slot.gd`（FPS 探针）、`tools/art_sheet.gd`（美术调试图）、`docs/shots/07_lose.png`、`docs/shots/art_sheet.png`、`docs/shots/before/*.png`、`docs/before/reelward_v1.gif/.mp4`。
- 未改：`src/reel_slot.gd`、`tools/smoke_slot.gd`、`tools/playtest_slot.gd`、`project.godot`、`scenes/main.tscn`；未动其他项目/`docs/task-plans/`。

## 3. 验证命令与结果

```bash
bash tools/verify.sh
# BOOT_OK
# SLOT_SMOKE_OK checks=94
# VERIFY_OK

godot --path godot-slot-defense --resolution 1280x720 -s tools/perf_slot.gd
# 终版 5 次采样：36.0 / 36.7 / 37.8 / 19.7 / 38.4 fps
# 中位数 36.7，4/5 次 SLOT_FPS_OK

godot --path godot-slot-defense --resolution 1280x720 -s tools/screenshot_slot.gd
# SLOT_SHOTS_OK（7 张 1280×720）

godot --path godot-slot-defense --resolution 1280x720 -s tools/capture_slot_gif.gd
# SLOT_GIF_OK frames=200（10s @20fps）
```

- 真实 GPU：Intel HD Graphics 6000 / OpenGL Compatibility；截图/录像/FPS 探针 console error=0；`--quit-after 600` 无 ERROR。
- 平衡探针：`PLAYTEST_DONE wins=8/8`（68.2–75.5s，与第 1 轮一致）。
- GIF 2.6MB / 10s，MP4 1.1MB / 10s。

**性能说明（未粉饰）**：空闲时稳定 37–40fps；本机为共享环境（load≈8，飞书 Helper 占 ~57% CPU），5 次里有 1 次被外部占用挤到 19.7fps。若要求“任意负载都 ≥30”，下一步需要角色精灵缓存和自适应画质。

## 4. before / after

- before（第 1 轮，1280×720）：`docs/shots/before/01_idle.png` … `06_win.png`
- after（第 2 轮）：`docs/shots/01_idle.png` … `07_lose.png`
- before 视频：`docs/before/reelward_v1.gif` / `.mp4`
- after 视频：`docs/reelward.gif` / `docs/reelward.mp4`
- 符号/背景调试表：`docs/shots/art_sheet.png`

## 5. 风险 / 下一步

- 高负载共享机上有 1/5 次 FPS 跌破 30（19.7）；空闲稳定 37–40。建议下一步做角色精灵缓存（同时降 draw call）+ 动态画质档位。
- 单位/敌人仍是图元分层拼装，不是骨骼/逐帧贴图；idle/attack/hit/death 四态已可见，但动作精度有限。
- 系统字体跨平台字宽略有差异，Windows/Linux 需复测排版（未打包字体）。
- GIF 2.6MB，如需更小可降色/降帧。
