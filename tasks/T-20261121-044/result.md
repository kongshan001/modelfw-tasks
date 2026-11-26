# 商品截图比价 Web 应用（Product Scout）

- id: T-20261121-044
- status: done
- finished: 2026-11-22T23:13:32
- log: `~/.cc-connect/tasks/done/T-20261121-044/worker.log`

## Result

**已完成 Product Scout 可运行 Web 应用**，代码位于 `product-scout/`；默认 Demo 模式开箱可用，10 秒演示视频与截图已发送到飞书。

**核心交付**
- 上传：拖拽 / 选择 / 粘贴截图，本地预览，不持久化原图。
- 识别：Demo 样例明确标注；可选 OpenAI 兼容视觉 API；字段可编辑并显示置信度/来源。
- 检索：可插拔 provider（`mock` 默认，Live 支持 Serper / Tavily / Brave / SerpAPI），按品牌+型号+品类构造检索词并记录时间。
- 结果：价格升/降序、同币种“最低候选”、明确非“全网最低价保证”、来源链接、评分与评论数。
- 口碑：仅使用检索到的评分和评论片段，逐条附来源；没有数据写“未获取”，不编造。
- UI：中文、响应式、上传/加载/空态/错误/无 key 提示、Demo 标识、隐私与法律边界。

**质量验证**
- `npm run typecheck`：通过
- `npm test`：43/43 通过（价格排序、provider 解析、字段校验、口碑、搜索服务）
- `npm run e2e`：2/2 通过（生产构建 + mock，覆盖上传→结果→口碑，console 0 error）
- `npm run build`：通过
- 1920×1080 截图 3 张 + 390×844 移动端截图 + 10s MP4/GIF
- Live provider 因本环境无 key 未联调，解析器已有 fixture 单测；配置步骤和限制写在 README。

**交付文件**
- `product-scout/README.md`、`ARCHITECTURE.md`、`.env.example`
- `product-scout/docs/provider-research.md`
- 媒体：`product-scout/docs/media/01-upload.png`、`02-results.png`、`03-reputation.png`、`04-mobile.png`、`product-scout-demo.mp4`、`product-scout-demo.gif`
- 任务计划已更新为 done：`docs/task-plans/infra.md`

`git_publisher` 会在任务收尾时按声明的 `commit_paths`（`product-scout/`、`docs/task-plans/infra.md`）提交并推送。

参考：Serper https://serper.dev/ · Tavily https://docs.tavily.com/ · Brave https://brave.com/search/api/ · SerpAPI https://serpapi.com/pricing
