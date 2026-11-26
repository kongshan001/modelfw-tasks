# 拆解 Unity 仿绝区零 Demo

- id: T-20261120-001
- status: done
- finished: 2026-11-20T12:57:38
- log: `~/.cc-connect/tasks/done/T-20261120-001/worker.log`

## Result

## 1. 创作者 / Demo / 技术栈识别

| 项 | 结论 | 置信度 |
| --- | --- | --- |
| 创作者 | B 站 UP 主 **MoHuia**（UID 129518127），2027 届求职 Demo | 高（A） |
| 视频 | 《Unity \| 2027届-仿绝区零Demo》，BV1FVsp6FELe，4:54，2026-11-15；约 470 播放 / 16 赞 / 3 评论 | 高（A） |
| 关联仓库 | **github.com/MoHuia/Demo**，提交 `ec531d3`「交付版仅保留训练场」（2026-11-14），视频发布前一天 | **高，但非 GUID 级证明**：同名账号、同 Lycaon / Farbauti / TrainingGround、README 描述一致；视频简介未直接放仓库链接 |
| 引擎/管线 | **Unity 2022.3.62f3 + URP 14.0.12**；Cinemachine 2.10.7；Input System 1.7.0 | 高（B，`ProjectVersion.txt` / `manifest.json`） |
| 素材来源 | 角色 Lycaon、Boss Farbauti、训练场、UI、音频均来自网络《绝区零》；视频结尾卡与 README 均声明 | 高（A/B） |
| 许可 | **无 LICENSE**；公开可看 ≠ 可复用 | 高（B） |
| 体量 | 51 个 C# 文件 **4,428 行**；43 个 `.anim` **1.20GB**；124 个音频 **35.7MB**；Git 445MB / 工作树 **1.36GB** | 高（B，仓库实测） |

站内另有两个近似 Demo（BV1FT42127kh、BV1dk416sE87），经画面对比**不是同一工程**，未并入事实。

## 2. 关键拆解

### 战斗：手感是一张“时间表”

| 系统 | 实测关键值 |
| --- | --- |
| 移动 | 相机相对输入；持续移动 **3s** 进跑；RunEnd 反向窗口 **0.15s**；回身阈值 **145°**；Root Motion → `CharacterController.Move`；攻击时根运动夹紧到目标 |
| 输入缓存 | 攻击与闪避**各 0.2s**；顿帧期间继续记账；缓存记录按下瞬间的闪避方向 |
| 连段 | 5 段普攻；Attack01–04 ChainTime **0.40s**，Attack05 **0.80s**；双条件消费：**命中全部结算完 + 动画到 ChainTime** |
| 命中 | Attack01 第 **12 帧** `OverlapSphere`（r0.65）；`HashSet<Enemy>` 去重；单段 10 伤害（Boss 300→290） |
| 顿帧 | 玩家 **3F** / 敌人 **5F**，逐对象 `unscaledTime` 计时；Boss 攻击中受击走 **Additive HitShake** 层，不打断出招 |
| Boss FSM | 18m 追击 / 3.6m 攻击距离 / 4.8m/s / 480°/s / 0.32s 恢复；Attack01 **64F 预检测 → 76F 命中**（15 伤害，100→85），21F 顿帧；共 6 套攻击 |
| 完美闪避 | 闪避起手保存 `controller.bounds`；Boss 预检测/命中窗与**起点胶囊**重叠且仍无敌才成立；敌人 0.6s 局部减速曲线 `1→0.668→0.446→0.515→1`；反击 22F 无敌、10/12/14F 三连 |
| 相机/HUD | Idle **4.0m** / Moving **5.4m** / Combat **8.2m**；命中后保持 **15s**；攻击推近 0.35m/0.04s；完美闪避 FOV +5、暗角 0.32；Boss 血条世界挂点、出画隐藏 |
| **未实现** | 角色切换/tag、弹反/格挡、硬锁定、大招/能量、关卡节奏、菜单、联网——视频与仓库都没有，文中均标为“扩展” |

### 动画

- 玩家：**单一 Base Layer**，C# 状态机驱动，Animator 只负责播放/混合；过渡默认 0.1s，闪避 0.05s。
- Boss：Base Layer + **Additive HitShake Layer**；攻击位移从 `attackMotionRoot` 提取并夹紧，`attackBodyRoot` 反向补偿。
- Cinemachine 用于相机；**未发现 Timeline/Playable 资产**；角色切换表现不存在。
- 43 个动画 1.2GB，单个最大 99.7MB——高密度关键帧，生产上必须压缩/重定向。

### 渲染 / 美术

- 实际是 **URP Lit + 2 张 Non-Directional 烘焙 Lightmap + 768px 平面反射（强度 0.12）**；后处理 Bloom 0.55/0.9/0.72、ColorAdjustments +0.65 EV / 对比 +5、Vignette 0.08、MSAA 4。
- **没有自定义卡通着色器/描边**；观感主要来自 ZZZ 成品模型贴图 + 平光 + Bloom/调色。头发/尾巴是网格+贴图，未见布料/毛发物理；角色命中 VFX 未在公开脚本中单独出现（待核实）。
- 必须原创替代：角色/敌人模型、动画、场景、UI 贴图、Impact 字体、BGM、音效；可学的是调色、构图、节奏与 UI 信息层级。

### UI / 音频

- HUD 极简：玩家血条（100 上限）+ Boss 世界挂点血条 + 目标线；伤害数字可见，但公开脚本无独立 damage-number 系统（D）。
- 音频 124 个：BGM `VrIntro/VrLoop` 用 DSP 时间无缝排程；攻击音按 **60fps 帧号 cue** 触发，带随机变体与每击 impact。全部 ZZZ 来源，不可复用。

## 3. 最小复刻方案与里程碑

**范围**：1 原创角色 + 1 Boss + 1 训练场 + 3 段连击（可扩 5）+ 闪避 + 完美闪避 + 反击 + 1 大招；目标是 60–90 秒可玩 loop、1080p 60fps。

| 周 | 交付 |
| --- | --- |
| W0 | Unity 2022.3 LTS + URP + Input System + Cinemachine；graybox |
| W1 | 移动/根运动/145° 回身/3s 进跑 |
| W2 | 3 段连击 + 0.2s 缓存 + 命中查询 + 伤害 |
| W3 | 3F/5F 顿帧 + additive 受击 + 震屏 + 帧 cue 音效 |
| W4 | Boss FSM + 2 套攻击 + 64F 预检测/76F 命中 |
| W5 | 闪避/起手胶囊完美闪避/反击/0.6s 局部减速 |
| W6 | 大招 + 相机构图 + 世界血条 |
| W7 | 原创美术第一遍 + 后处理 + UI |
| W8 | 性能/构建/演示视频/README + LICENSE |

**引擎建议**：首选 **Unity 2022.3 LTS + URP**（与本 Demo 同栈、招聘匹配）；个人原创风格可考虑 **Godot 4**（轻量，但无 Cinemachine 等价物）；UE5 对本切片过重。

**主要风险**：美术/动画是瓶颈；版权（仓库无 LICENSE，ZZZ 素材不可用）；缓存×顿帧易吞键；完美闪避判定公平性；相机眩晕；范围膨胀；性能未实测。

## 4. 新增文件 + 验证结果

| 文件 | 说明 |
| --- | --- |
| `docs/zzz-unity-demo-teardown.md` | 53.7KB 完整拆解：识别、系统、动画、渲染、UI/音频、制作范围、版权、复刻方案、证据索引 |
| `docs/zzz-unity-demo-teardown-交互版.html` | 99KB 自包含交互页：sticky nav、搜索/筛选、主题、原创 SVG 图表、相机 4.0/5.4/8.2m 交互演示 |
| `docs/shots/zzz-unity-demo.png` | 暗色全页验证截图（另有 `-light`、`-mobile`、`-hero`） |
| `docs/zzz-unity-demo-verification.json` | Playwright 验证结果，`pass: true` |

**验证（独立 Chromium，本地 HTTP server）**：

- **console error = 0**，page error = 0，failed request = 0，**external request = 0**（无 CDN/外部资源）。
- 13 个 section、13 个 nav 链接；搜索「64帧」命中 3 段；筛选「战斗」显示 8 段；主题暗/亮切换正常；相机构图按钮切换 8.2m / `scale(0.72)`。
- 桌面 1440px 与移动 390px **均无横向溢出**；移动端 nav 可横滑，图表在图内横滑。
- 导航锚点 h2 均未被 sticky toolbar 遮挡；B 站/GitHub 外链均返回 200。
- 抽帧/联系表仅在 `/tmp` 本地分析，未复制视频画面/音频/ZZZ 素材进交付物。

## 5. 风险 / 限制 / 下一步

- **限制**：未安装 Unity、未构建运行；结论基于 1080p 抽帧 + 公开仓库源码/YAML 静态核对。仓库同一性为高置信但非 GUID 级证明；视频与仓库存在少量版本差异（相机 0.12s vs 0.1s、攻击推近 0.35m/0.04s、IdleAFK 15s），已在文中标 D。
- **版权**：仓库无 LICENSE，README 明确素材权利归原权利人；本拆解只学机制，不提供任何 ZZ 素材/代码搬运建议。
- **下一步建议**：先按 W0–W2 做一个 graybox 单角色 slice，验证 0.2s 缓存 + 帧数据连段；再补 Boss 64/76 帧窗口与完美闪避；最后再考虑 tag、大招、关卡。若需要，我可以直接按该 8 周计划落一个 Godot/Unity 的最小工程骨架（原创占位资产）。

**Sources**：[原视频 BV1FVsp6FELe](https://www.bilibili.com/video/BV1FVsp6FELe) · [MoHuia/Demo](https://github.com/MoHuia/Demo) · 对照 Demo：[BV1FT42127kh](https://www.bilibili.com/video/BV1FT42127kh) / [BV1dk416sE87](https://www.bilibili.com/video/BV1dk416sE87)
