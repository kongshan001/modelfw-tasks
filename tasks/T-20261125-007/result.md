# 复刻 2D 像素樱花树动态日照（三角函数/无 3D 灯光）

- id: T-20261125-007
- status: done
- finished: 2026-11-25T13:41:39
- log: `~/.cc-connect/tasks/done/T-20261125-007/worker.log`

## Result

## T-20261125-007 完成

已在 `godot-sakura-sunlight/` 交付可运行 demo，并按任务要求发送了 3 张截图 + 10s MP4 到飞书。

### 交付文件

- 工程：`project.godot`、`scenes/main.tscn`
- 脚本：`main.gd`、`sun_model.gd`、`sakura_art.gd`、`sakura_world.gd`、`shadow_caster.gd`、`petal_field.gd`、`hud.gd`、`sun_dial.gd`、`debug_overlay.gd`
- Shader：`foliage_light.gdshader`、`ground_light.gdshader`、`cast_shadow.gdshader`、`vignette.gdshader`
- 工具：`smoke_sakura_sunlight.gd`、`probe_sakura_sunlight.gd`、`probe_sakura_sunlight_1080.gd`、`screenshot_sakura_sunlight.gd`、`capture_sakura_sunlight.gd`、`build_media.sh`、`verify.sh`
- 文档：`README.md`、`docs/TECH.md`、`docs/迭代记录.md`、`CREDITS.md`、`docs/agency/T-20261125-007.md`
- 截图：`docs/shots/01_0800.png` … `10_panel_evening.png`，共 **10 张 1920×1080**
- 媒体：`docs/sakura_sunlight.mp4`（10s / 1280×720 / 300 帧）、`docs/sakura_sunlight.gif`（10s / 800px / 150 帧）

### 关键参数

- 世界 640×360，1280 2× / 1920 3× 最近邻；固定机位。
- `6000 刻/天`，`2000 刻=08:00`，`4250 刻=17:00`；1× 90s 走完 08:00–17:00。
- `arc=(hour-12)/6`；`elevation=70°×cos(|arc|×π/2)`；08:00 35.00°，09:45 **58.20°**（与参考一致），12:00 70°，17:00 18.12°。
- 屏幕平面方位角 `90°+arc×60°`；`sun=(cos az,-sin az)`，`shadow=-sun`。
- 影长 `H/tan(clamp(elev,1°,89.5°))`；树 cap **1.8H**、石头 **1.6H**。
- 两段影：`trunk=min(T/tan,total)`，`crown=total-trunk`，树冠剪影底边严格接在树干影末端；3 棵树均有树干/树冠两段，3 块石头单段+接触影。
- 全局 uniform：`u_sun_dir / u_sun_elevation / u_sun_color / u_ambient_color / u_shadow_color / u_sun_intensity / u_shadow_strength / u_time`；全场景共享材质，无逐物光照参数。
- 66 片花瓣，一个 MultiMesh / 一次 draw call；主树 H≈131px，08:00 影长≈187px、正午≈48px、17:00 封顶≈236px。

### 自测结果（2026-11-25，Intel HD 6000）

```text
SAKURA_SUNLIGHT_SMOKE_OK checks=136
headless 600 帧：0 个 SCRIPT ERROR / ERROR
真实 GPU 600 帧：0 个 SCRIPT ERROR / ERROR
SAKURA_SUNLIGHT_SHOTS_OK（10 张 1920×1080）
SAKURA_SUNLIGHT_PROBE_OK（1280 隔离：avg 159.2 / min 154.0，79 draws）
SAKURA_SUNLIGHT_PROBE_1080_OK（1920 离屏隔离：avg 129.8 / min 128.6，79 draws）
SAKURA_SUNLIGHT_VERIFY_OK
```

完整 verify 与另一个 Godot worker 并发时仍为：1280 avg 91.7 / min 71.0；1920 离屏 avg 51.3 / min 36.2，均 ≥30。文档中如实保留了两组数据与并发负载说明。  
Godot 4.6 GLES3 的 `global_shader_parameter_get` 是 editor-only，运行时/工具未调用；全局写入用镜像值、工程注册、shader 声明和无本地覆盖校验，真实 GPU 用 08/12/16.6/阴影开关的帧像素差异验证（0.333 / 0.458 / 0.035）。

### 已知风险 / 边界

- 方位角是屏幕平面角，不是地理方位；参考的屏幕投影约定与本项目固定机位映射不同，但取反/影长闭环一致。
- 阴影是精灵剪影+节点变换的 2D 近似，不是逐像素遮挡。
- 1920 UI 为可读性 1.5×，像素世界仍严格 3×；暂停只冻结时间/日照，花瓣继续飘。
- 参考帧只放在 `/tmp/sakura_frames`、`/tmp/sakura_crop`，未进入仓库；未复制 Unity/C# 源码或视频素材。
- 未直接 commit；按规则交由 git_publisher 按 `commit_paths` 提交。

### 飞书附件

已成功执行 `cc-connect send`，发送：
- `01_0800.png`
- `09_panel_noon.png`
- `05_debug.png`
- `sakura_sunlight.mp4`
