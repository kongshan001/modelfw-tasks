# Water Pro + Three.js 体积云复刻

- id: T-20261119-005
- status: done
- finished: 2026-11-19T20:55:40
- log: `~/.cc-connect/tasks/done/T-20261119-005/worker.log`

## Result

## 1. 识别结果

| 项目 | 结论 | 置信度 |
| --- | --- | --- |
| 视频 | B 站 **BV1BRHw6fEfW**《waterpro+threejs体积云复刻，开源！！！》，UP 主 **可爱的管哥哥**，29.43 s，简介直接给出仓库链接 | 高 |
| 开源仓库 | **Gitee `tube-brother/vue3-threejs`**（owner handle `tube-brother`；与 UP 主同一身份未独立核实）。Vue 3 + Vite + Three.js 学习/演示项目，海洋场景为默认页 | 高 |
| 仓库 License | **无 LICENSE 文件，Gitee API `license: null`**。视频虽称“开源”，但没有授权条款 → **不能复用其代码/素材** | 高 |
| 仓库热度/依赖 | **12 stars / 11 forks**（2026-11-19）；Three 0.177、`@takram/three-clouds` 0.7.6、`three-atmosphere` 0.19.1、`postprocessing` 6.39.5、Vue 3.5 | 高 |
| 水面参考 | **THREE.JS WATER PRO / Sky Pro**（threejswaterpro.com），商业产品；Gitee 文档称“未引入原收费产品的代码”。我们只做视觉参考，未使用其代码/素材 | 高（商业性）/ 许可文本未核实 |
| 体积云 | **Takram three-geospatial**（`@takram/three-clouds` 0.7.6 等），**MIT**，GitHub 1,777 stars；仅作技术参考，未打包 | 高 |
| 运行时 | Three.js **r180 (MIT)**，复制仓库已有 `craft-island/app/vendor/` | 高 |

**关键结论**：Gitee 仓库没有 license，且其 `ATTRIBUTION.md` 中船/岛/泡沫 GLB 来自商业 Demo、再分发许可“未核实”；因此本项目为**净室原创**，没有复制它的代码、模型或贴图。

## 2. 实现与性能

**水面**
- 8 个 Gerstner 波（61 / 37 / 24 / 16 / 10.5 / 7.2 / 4.9 / 3.3 m，steepness 0.42），解析切线/副切线求精确法线；短波按距离淡出。
- 200 × 256 径向 LOD 网格、半径 18 km；256² 程序化细节法线。
- Fresnel + 天空 cubemap 反射（128²、18 步、每 24 帧刷新）；太阳宽/窄高光 + 细节 sparkle + 反射路径项；按离岛距离做深/浅水与沙底染色（70→28 m 泻湖），浪峰泡沫 + 岸线泡沫。
- CPU 复用同一波函数驱动船体浮沉/俯仰。

**体积云**
- 96³ 程序化 RGBA 3D 噪声（域扭曲 fBm + billow）+ 256² 天气图 + 256² 水面细节图，全部启动时生成。
- 云层 1450–2950 m；半分辨率天空目标 **768×432（medium，0.60×）**，**30 步** raymarch（low 20 / high 38），每步 2 次 3D + 1 次 2D 采样；5 步太阳光步进；Beer–Lambert、powder、HG 相函数、距离雾。
- 同一 shader 渲染 128² 天空 cubemap 供水反射。
- 三套预设：Day / Sunset / Dusk（键 1/2/3），1.5 s 过渡；1280×720、ACES。

**相机与关键参数**
- FOV 55°，默认 orbit radius **96 m**、polar **1.41 rad**、target (0,4,0)、限位 34–165 m；鼠标拖拽/滚轮，空闲 12 s 缓慢自转。
- 没有 glTF 动画；动画为程序化 `waveTime` / `cloudTime`、船体 bob、自动 orbit。
- 质量自动降级：连续 2.5 s <27 FPS 时降一档（low/medium/high）。

**性能（Intel HD 6000，1280×720）**：medium 下 day **50.7** / sunset **45.3** / dusk **52.0** FPS，满足 30 FPS 目标。

> **ANGLE 说明**：按要求的 `--use-angle=metal` 在本机（Intel HD 6000）实际落到 **SwiftShader 软件渲染**；验证脚本先记录该 probe，再用 `--use-angle=gl` 重试，最终 GPU 为真实的 `ANGLE (Intel Inc., Intel(R) HD Graphics 6000, OpenGL 4.1)`。headless 同样会落到 SwiftShader，因此验证使用 headed Chrome。这是本机硬件限制，报告里有原始 probe 记录。

## 3. 新增文件

```
threejs-water-clouds/
  index.html  style.css
  src/main.js  sky.js  ocean.js  props.js  noise.js  controls.js
  tools/capture.cjs
  verify.sh
  vendor/three.module.js  three.core.js  LICENSE-three.txt
  README.md  TECH.md  ITERATIONS.md  CREDITS.md
docs/shots/
  waterpro-clouds-day.png
  waterpro-clouds-sunset.png
  waterpro-clouds-dusk.png
  waterpro-clouds-contact.png
docs/
  waterpro-clouds-demo.mp4
  waterpro-clouds-demo.gif
  waterpro-clouds-verification.json
```

未修改其他项目；未更新 `docs/task-plans/`。

## 4. 验证命令与结果

```sh
cd threejs-water-clouds
./verify.sh
```

实际结果：

- **PASS**；console errors **0**，page errors **0**，外部网络请求 **0**
- 截图 3 张，均 **1280×720**；contact sheet 已生成
- MP4 **1280×720 / 7.50 s / 2.5 MB**；GIF **960×540 / 7.50 s / 11 MB**
- FPS：day **50.7**、sunset **45.3**、dusk **52.0**，quality=medium，skyRT=768×432
- GPU：Metal probe → SwiftShader；最终 → Intel HD 6000（ANGLE GL，真实 GPU）
- 报告：`docs/waterpro-clouds-verification.json`
- 清理后最终 smoke test：**47.1 FPS，console error 0，boot 825 ms**

截图/GIF 为真实 Chrome GPU 渲染，非视频截帧。完整 `verify.sh` 因 headed 截图较慢，约需数分钟。

## 5. 风险 / 限制 / 下一步

- **许可**：原仓库无 license，视频“开源”不等于可复用；已按净室实现，未使用其代码/素材。Water Pro / Sky Pro 为商业产品，未使用。
- **效果差距**：参考项目是 3 层 JONSWAP + FFT、平面物体反射、屏幕深度折射、Takram 多层云 + 时域重建 + 真实大气 LUT；本项目是 8 波 Gerstner、天空 cubemap 反射（无岛/船倒影）、单层体积云、低多边形岛/船。部分取舍见 `TECH.md`。
- **硬件依赖**：headed 才拿到硬件 WebGL；Metal ANGLE 在本机不可用（SwiftShader），已记录并回退 GL。换到支持 Metal 的 GPU 可重新用 Metal 探针。
- **视频采集**：Playwright `recordVideo` 在 headed 窗口被遮挡时冻结在加载页，因此改为“暂停时钟 + 逐帧步进 + 截图”生成 90 帧 / 12 fps 视频，已验证非黑帧、时长 7.5 s。
- **下一步**：云层换 128³ 噪声并加轻量时域累积；水面加平面反射与深度折射；在更多显卡上跑 high 档并做画质/性能对比；补充更接近参考的岩石岛/帆船建模。
