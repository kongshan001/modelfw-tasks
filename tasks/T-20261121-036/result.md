# 调研 · 小游戏换皮/重皮肤管线

- id: T-20261121-036
- status: done
- finished: 2026-11-21T21:30:35
- log: `~/.cc-connect/tasks/done/T-20261121-036/worker.log`

## Result

已完成 **T-20261121-036**。只新增文档与截图，未改任何游戏项目代码。

## 交付

| 文件 | 内容 |
| --- | --- |
| `docs/reskin-pipeline-teardown.md` | 856 行完整拆解：结论、逐帧取证、魔触核实、开源替代表、Reskin Kit 输入/输出契约、参数、5 套提示词模板、QC/验收、inventory UI dry-run、IP 边界、来源 |
| `docs/reskin-pipeline-teardown-交互版.html` | 单文件无外部依赖；复用仓库讲义设计系统；含 5 步流程、强度滑块实验室、主题/场景切换、32 件 manifest 校验器、7 步检查表、提示词复制 |
| `docs/shots/reskin-pipeline-hero.png` | 交互页结论区截图（2880×2000） |
| `docs/shots/reskin-pipeline-lab.png` | 换皮实验室截图（2136×1286） |

截图已通过 `cc-connect send` 发到当前飞书会话。`commit_paths` 已收敛到上述 4 个文件 + `docs/task-plans/research-docs.md`，等 runner 收尾后由 git_publisher 提交/推送。

## 核心结论

1. **可复用的是顺序，不是咒语**：布局锁定 → 只换题材（先别洗）→ 低强度风格洗 → 4K 修字 → 设定表切零件/同名替换 → 进游戏。
2. **参数已验证**：战斗 0.30、文字密集 0.25；0.65 会整图重画、“变成别人的游戏”。生产上建议把 0.35 写成硬上限。
3. **提示词原文拿不到**：置顶评论称“贴在下面几条评论”，但 2026-11-21 三个 B 站 reply 接口均显示 `all_count=1`、无楼中楼。报告里的模板是按步骤重建的，已明确标注“非作者原文”。
4. **魔触是商业在线工具**：官网功能齐全，但官网首页未公开价目；第三方称 12 积分/张、100/天；商用条款在用户协议中未完整取证，商用前需读全文/问客服。在线生成需账号登录。
5. **开源可覆盖约 70–85%**：ComfyUI + SDXL/FLUX + ControlNet/IP-Adapter + inpaint + Real-ESRGAN + rembg + Krita/GIMP + manifest 脚本；最弱的是中文文字正确性和游戏 UI 专用风格模型，必须人工校对。
6. **本仓库 dry-run 选 `godot-inventory-ui/`**：27 个现用资产 + 5 个烘焙组件 = **32 件**；84 个文本节点 / 73 条唯一文案；建议先做 token reskin（1.5–2 人日），再做 texture reskin（4–6 人日）。本机 Intel HD 6000 不适合本地跑 SDXL/FLUX，生成走云端。
7. **换皮 ≠ 玩法创新**：它是内容/成本策略；不改变动词、约束、信息结构。先有 D1/D7/付费数据，再换皮。

## 验证

- HTML Playwright 自测：**0 JS 错误**；主题切换、场景切换、0.65 反例、manifest 错名校验、检查表均通过。
- 未复制《末日小队》或任何第三方游戏素材/界面；视频帧只本地取证，未入库；`docs/shots` 为本报告自绘交互页截图。
- 中文文字策略已写入报告：优先 live text；必须烘焙时 4K + 逐条提示 + OCR + 人工逐字 + 字体许可。

来源：[B 站视频](https://www.bilibili.com/video/BV16gs36aECJ) · [魔触官网](https://mochu.art) · [魔触用户协议](https://my.feishu.cn/wiki/LX7QwflEuiSKeEkq2adchIXsnfe) · [uisdc 测评](https://www.uisdc.com/ai-game-tools) · [aiproducthub](https://aiproducthub.cn/zt/71295.html) · [ComfyUI](https://github.com/comfyanonymous/ComfyUI)（完整来源表见报告 §7，访问日期均为 2026-11-21）
