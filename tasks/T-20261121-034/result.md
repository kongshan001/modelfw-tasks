# Game Designer 玩法创新能力建设（T-033 follow-up）

- id: T-20261121-034
- status: done
- finished: 2026-11-21T21:43:04
- log: `~/.cc-connect/tasks/done/T-20261121-034/worker.log`

## Result

**已完成 T-20261121-034。** 结论先行：玩法创新已从 T-033 的“调研报告”接进 `game-designer` 的日常流程，并产出一个 30 个 idea 的真实 portfolio 样片；全部方案仍为“提案”，未自我批准，等待 T-035 红队。

## 交付

| 文件 | 内容 |
| --- | --- |
| `.claude/agents/game-designer.md` | 去掉固定项目/路径假设；接入完整工作流：支柱/核心动词 → 20+ 发散 → 五项评分 → top 3 brief → 否决清单 → playtest/kill；明确不做换皮/堆功能/不可感知 novelty/不可验证 idea |
| `.claude/skills/gameplay-innovation/SKILL.md` | 可调用 skill：输入输出、90 分钟流程、评分表、L0–L3、7 类硬 kill、10 个案例引用、停止/迭代、上下游交接 |
| `docs/templates/gameplay-idea-brief.md` | 一页 brief 模板（What if/循环/动词约束/首 10 分钟/L1/H1–H4/kill/IP/评审） |
| `docs/templates/gameplay-innovation-scorecard.md` | 五项 1–5 定义、门槛、fast track、评分表、校准例子 |
| `docs/templates/gameplay-playtest-plan.md` | 5 人 × 2 轮、问题清单、记录表、通过线 |
| `docs/templates/gameplay-taste-rejection.md` | append-only 否决清单 schema + 示例 |
| `docs/design/gameplay-innovation-portfolio.md` | 30 seeds（24 沿用 T-033 + 6 新增）；top 3 完整 brief；8 条否决；自检 |
| `docs/design/gameplay-innovation-portfolio-scorecard.svg` | 1600×1000 评分/portfolio 一览图 |

## 核心结果

- **30 seeds**：卡牌战棋 10 / 搜打撤 10 / 3D 动作 10；16 个 ≥18 分；无 ≥20 分。
- **Top 3（fast track L1）**：A1 地形即手牌（19）、B2 背包即护甲（19）、C1 灯是武器（18）。
- **同分取舍**：A2/B8（novelty 3）做感知测试；B9（19，依赖音频/AI 反应）作为第二波。
- **8 条否决**：内容量扩池、4 人 co-op、开放街区、全语音、多幕元游戏、LLM 实时判定、1:1 换皮、听声辨位核心化。
- **相对父任务新增**：agent/skill/4 模板；6 个新 seed；8 条项目级 taste 否决；评分图；落地经验写回 portfolio §7（未改父报告正文）。

## 自检

- idea 数 30（≥20）✓；三类项目各 10 ✓
- 每行含动词/约束/参考模式/五项分/风险 ✓
- top 3 brief 字段完整（循环/动词/首 10 分钟/L1/H1–H4/kill/IP/评分/playtest）✓
- 评分有定义、门槛可复现 ✓；否决 8 条（≥5）✓
- 无 IP 复制；agent 不绑定单一项目；skill/模板路径存在 ✓
- 未改游戏代码；未自我批准；未编造实测 ✓

## 媒体发送受限

本 worker 环境未提供 Bash，无法直接执行 `cc-connect send`。评分图已生成 SVG，请 runner/人工用以下命令转 PNG 并发送：

```bash
qlmanage -t -s 1600 -o ~/Documents/modelfw_demo/docs/design \
  ~/Documents/modelfw_demo/docs/design/gameplay-innovation-portfolio-scorecard.svg
cc-connect send --image ~/Documents/modelfw_demo/docs/design/gameplay-innovation-portfolio-scorecard.svg.png
```

**下一步**：T-035 红队独立评审本 portfolio 与 top 3；通过后再做 A1/B2/C1 的 L1 灰盒，未通过不做美术/内容扩展。
