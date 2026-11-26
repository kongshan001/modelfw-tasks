# 拆解 Windows 双击安装 APK 的开源项目

- id: T-20261119-004
- status: done
- finished: 2026-11-19T20:49:01
- log: `~/.cc-connect/tasks/done/T-20261119-004/worker.log`

## Result

## 结论

项目锁定为 **`RoutineMiku/apkstart`（ApkStart）**，识别置信度 **100%**：视频简介直接给出仓库链接，画面中的 GitHub About、MIT、v0.5.0、6.1k stars、540 forks、贡献者 RoutineMiku 与仓库逐项吻合。

视频录制时是 **v0.5.0 / 6.1k stars**；本文快照（2026-11-19）已到 **v0.6.2 / 8,127 stars / 779 forks / 94 open issues**，源码 commit `0dc0485`。

**它不是 WSA，也不是“APK 转 EXE”**。本质是：**Electron 壳 + 隐藏的 Google Android Emulator（QEMU）+ Android 14 API 34 Google Play x86_64 镜像 + adb**，再把模拟器窗口改标题/图标/尺寸，伪装成 Windows 原生应用窗口。视频里的“无需模拟器”只是“无需打开模拟器界面”。

---

## 1. 核心机制拆解

| 环节 | 实际实现 |
|---|---|
| 双击 APK | 写 `HKCU\Software\Classes\.apk` 文件关联 → `ApkStart.exe "%1"`（免管理员，卸载可还原原关联） |
| 解析 APK | 手写 ZIP / AXML / resources.arsc / PNG / ICO，离线提取包名、应用名、图标、启动 Activity、ABI、横竖屏 |
| 运行时 | 自持 Google Emulator + Android 14 Play x86_64 镜像 + platform-tools adb；WHPX / AEHD 加速，失败回退 TCG；adb 专用端口 5044 |
| 安装 | `adb install -r -t -g --bypass-low-target-sdk-block`；失败逐级降级。`-g` 表示**自动授予全部运行时权限** |
| 启动 | 桌面 `.lnk` → `--launch <包名>` → `am start` → 存活观察 18 秒 → 闪退重试/清数据/补权限 |
| 窗口 | Win32 窗口代理改标题、换图标、摆位置；0.6.x 默认模拟器原生窗口，可切回 SetParent 嵌入壳窗口 |
| 数据 | `%APPDATA%\apkstart`（运行时/AVD/APK 备份/图标/快照）；`%USERPROFILE%\ApkStartShared` ↔ `/sdcard/ApkStartShared` 双向同步 |
| 真实成本 | 安装包 1.39GB；视频 0:30 实测磁盘总占用 **17.66GB**；冷启动 23–48 秒、命中快照约 10 秒、转屏重启约 40–50 秒 |

**视频主张核对**：
- “无需模拟器” = 无模拟器界面，**有模拟器**；
- “双击即装” = 首次仍需部署约 1.37GB 运行时；
- “独立窗口” = 被改写的模拟器窗口，不是原生 Windows 进程；
- “极轻量” = 壳层 97MB，完整运行时 1.37GB，实测占用 17.66GB。

---

## 2. 安全与限制（必须看）

| 风险 | 说明 |
|---|---|
| **自动全权限** | 安装时 `-g` 全授；启动时还把 `MANAGE_EXTERNAL_STORAGE`、悬浮窗、安装未知应用、修改设置等 appops 设为 allow。Android 的权限门禁基本被拿掉。 |
| **共享目录** | `ApkStartShared` 对所有能访问 `/sdcard` 的应用可见（安装时又默认全权限）；不要放密码库、私钥、证件。 |
| **网络不是隔离** | QEMU 用户态 NAT 不创建虚拟网卡，但 guest 可经宿主访问外网、宿主 loopback 和 LAN；不是安全沙箱。 |
| **供应链** | NSIS 未见代码签名；更新/运行时下载未传独立 sha256；候选源含 `ghfast.top`、`gh-proxy.com` 公共反代；自动更新会下载并执行安装包/覆盖文件。 |
| **许可证** | MIT 只覆盖 ApkStart 代码；Google Emulator、Play 镜像、QEMU 另有许可。README 许可证段说“不分发运行时”，但完整包约 1.39GB 且文档写“内置完整运行时”，存在矛盾，企业再分发前需法务核对。 |
| **项目阶段** | 2026-10-29 建仓，3 周、94 open issues、日更；Store 上架状态未核实；AEHD 计划 2026-12-31 sunset。 |
| **视频渠道** | 视频简介的**夸克网盘包不是官方渠道**；项目 README 还称作者未找营销号推广。复现只用 GitHub/Gitee Releases。 |

兼容性：工具/阅读/短视频类通常可跑；ARM-only 应用靠 `ndk_translation`；大型 3D 游戏、银行/支付/2FA/DRM、反模拟器应用不建议。视频只演示了一个天气应用，GMS/Play 登录、ARM 应用、长时运行均未演示。

---

## 3. 新增文件

| 文件 | 说明 |
|---|---|
| `docs/apk-on-windows-teardown.md` | 完整拆解（含视频时间点、源码行号、安全/合规、复现步骤、失败速查、自测记录） |
| `docs/apk-on-windows-teardown-交互版.html` | 自包含交互版：暖纸色/暗色主题、sticky nav、搜索/筛选、卡片/表格/代码块、原创存储账本图/风险矩阵/架构与链路图 |
| `docs/shots/apk-on-windows.png` | 桌面端验证截图（1440×1000，暗色） |
| `docs/shots/apk-on-windows-mobile.png` | 移动端验证截图（390×844，暗色） |

未修改其他项目，未更新 `docs/task-plans/`，未在本机安装任何 Windows/Android 工具。

---

## 4. 验证命令与结果

| 检查 | 命令/工具 | 结果 |
|---|---|---|
| 视频元数据 | `yt-dlp --print ...` | 66.385s / UP「资源汇社区」/ 2026-11-19；简介含 GitHub 链接 |
| 抽帧核对 | `ffmpeg -vf fps=2` + 联系表 | 133 帧；核对了 0:02、0:08、0:15、0:30、0:39、0:44、1:04 等画面 |
| 仓库事实 | GitHub API + `gh release view` | 8,127 stars / 779 forks / 94 issues / v0.6.2；资产大小与正文一致 |
| HTML 服务 | `python3 -m http.server 8790` | HTTP **200** |
| Playwright 验证 | Chromium 桌面 1440×1000 + 移动 390×844，暗/亮主题 | **console error = 0，pageerror = 0**；页面无横向溢出；导航/搜索/筛选/主题持久化/复制按钮/锚点均通过 |
| 自包含检查 | DOM 资源扫描 | 外部资源 **0**；仅 8 个外部超链接，无 CDN |
| 外链抽查 | `curl -L -I` / `gh api` | GitHub 仓库/Releases/源码 permalink、Gitee、B 站、Microsoft WSA、AEHD GitHub 均 **200**；Google Android/Play Games 两个域名在本机网络策略下返回 000，已用官方搜索结果交叉核对，未宣称“已验证 200” |
| 截图 | Playwright `page.screenshot` | 已生成桌面/移动两张 |

关键动作实测：搜索“哈希”→ 4/10 段；风险筛选 → s0+s6+s9；主题切换暗→亮并刷新后保持；复制按钮写入剪贴板的文本与代码块一致；桌面/移动锚点均未被 sticky 栏遮挡。

---

## 5. 下一步建议

1. 若要在真机复现：用**非生产 Windows 10/11 x64 + VT + 16GB 内存 + 30GB 空闲**的机器，只从官方 Releases 下载，自己记录 SHA-256，按文档 9 步执行。
2. 高风险 APK 放进**独立 Windows 账户/独立虚拟机**，关闭自动更新，限制出网；不要用于银行/2FA。
3. 企业部署前核对 Google Emulator/Play 镜像/QEMU 的再分发条款，并评估 AEHD 2026-12-31 sunset 后的 WHPX 路径。
4. 发布前再刷一次仓库版本/stars（项目日更，本文快照为 v0.6.2 / 8,127 stars）；Store 上架与 GMS 完整体验仍标“待核实”。
