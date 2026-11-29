# modelfw-tasks · 任务派发台账（已废弃）

> **DEPRECATED（2026-11-29）**：任务记录、代码、资产和工作流已统一归档到
> [game_task](https://github.com/kongshan001/game_task)。本仓库只读保留，不再更新。

飞书 / cc-connect 入口的 AI 游戏 demo 任务台账：规划、派发记录、结果与 Git 覆盖情况。

代码与美术产物不在这里，在主仓库 **[modelfw_demo](https://github.com/kongshan001/modelfw_demo)**。本仓库是只读镜像，用来回答「接过哪些任务、派给了谁、做到什么程度、有没有入库」。

## 结构

```
tasks/<任务ID>/      task.json · status.json · git.json · result.md
plans/               任务规划与路由规则快照
INDEX.md             全部任务索引（自动生成）
COVERAGE.md          Git 发布覆盖报告（自动生成）
tools/sync.py        从调度器目录同步并脱敏
```

## 同步

```bash
python3 tools/sync.py
git add -A && git commit -m "sync: 任务台账快照" && git push
```

默认来源：

- 任务记录：`~/.cc-connect/tasks/{done,failed,running}`
- 规划文件：`~/Documents/modelfw_demo/docs/{task-plans,task-routing.md}`

## 脱敏

`tools/sync.py` 会：

- 删除 `cc_session` / `cc_project`（飞书会话与用户 ID）；
- 把 `/Users/<user>` 替换为 `~`；
- 正则兜底屏蔽 GitHub/API/AWS token 与私钥样式字符串；
- 去掉 `status.json` 中的 PID。

## 覆盖结论

- 84 条任务记录：73 done、9 failed、2 running（快照）；68 个有任务 ID commit（66 个 publisher published + 2 个 publisher no_changes 但已有 commit），5 个早期 skipped，9 个 failed 未发布，2 个 running 未发布。
- 5 个 skipped 中 3 个的可玩产物已入库；1 个为纯调研；1 个明确不入库（第三方 IP）。
- 详细列表见 [COVERAGE.md](COVERAGE.md)。

## 边界

- 本仓库只放任务元数据与结果，不复制游戏工程、模型与媒体资产。
- 派发中的任务（running）是时间点快照，状态以主仓库和调度器为准。
