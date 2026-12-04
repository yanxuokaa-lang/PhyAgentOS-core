# Changelog

## 维护规则 / Maintenance Rules

修改前记录计划；完成后补充双语说明、行号、Diff、验证与 Git 信息。 / Log the plan, then record bilingual changes, lines, diffs, validation and Git information.

## Archive

- [2026-12_part2](changelog/2026-12_part2.md)
- [2026-12](changelog/2026-12.md)
- [2026-11_part5](changelog/2026-11_part5.md)
- [2026-11_part4](changelog/2026-11_part4.md)
- [2026-11_part3](changelog/2026-11_part3.md)
- [2026-11_part2](changelog/2026-11_part2.md)
- [2026-11](changelog/2026-11.md)
- [2026-10_part16](changelog/2026-10_part16.md)
- [2026-10_part15](changelog/2026-10_part15.md)
- [2026-10_part14](changelog/2026-10_part14.md)
- [2026-10_part13](changelog/2026-10_part13.md)
- [2026-10_part12](changelog/2026-10_part12.md)
- [2026-10_part11](changelog/2026-10_part11.md)
- [2026-10_part9](changelog/2026-10_part9.md)
- [2026-10_part10](changelog/2026-10_part10.md)
- [2026-10_part8](changelog/2026-10_part8.md)
- [2026-10_part7](changelog/2026-10_part7.md)
- [2026-10_part6](changelog/2026-10_part6.md)
- [2026-10_part5](changelog/2026-10_part5.md)
- [2026-10_part4](changelog/2026-10_part4.md)
- [2026-10_part3](changelog/2026-10_part3.md)
- [2026-10_part2](changelog/2026-10_part2.md)
- [2026-10_index_archive](changelog/2026-10_index_archive.md)
- [2026-10](changelog/2026-10.md)
- [2026-09_part9](changelog/2026-09_part9.md)
- [2026-09_part8](changelog/2026-09_part8.md)
- [2026-09_part7](changelog/2026-09_part7.md)
- [2026-09_part6](changelog/2026-09_part6.md)
- [2026-09_part5](changelog/2026-09_part5.md)
- [2026-09_part4](changelog/2026-09_part4.md)
- [2026-09_part3](changelog/2026-09_part3.md)
- [2026-09_part21](changelog/2026-09_part21.md)
- [2026-09_part20](changelog/2026-09_part20.md)
- [2026-09_part2](changelog/2026-09_part2.md)
- [2026-09_part19](changelog/2026-09_part19.md)
- [2026-09_part18](changelog/2026-09_part18.md)
- [2026-09_part17](changelog/2026-09_part17.md)
- [2026-09_part16](changelog/2026-09_part16.md)
- [2026-09_part15](changelog/2026-09_part15.md)
- [2026-09_part14](changelog/2026-09_part14.md)
- [2026-09_part13](changelog/2026-09_part13.md)
- [2026-09_part12](changelog/2026-09_part12.md)
- [2026-09_part11](changelog/2026-09_part11.md)
- [2026-09_part10](changelog/2026-09_part10.md)
- [2026-09](changelog/2026-09.md)

## 最近五版本 / Latest five versions

## v18.4.0 (2026-12-04 10:05) - codex

### 计划与阶段结果 / Plan and partial results

- [env] [feat] [完成] 按用户确认组装独立桌装双 NERO：两臂基座沿世界 Y 相距 600 mm、直立安装，保留官方两条 7R 机械臂和4P夹爪链；原 Franka 成功场景不覆盖。 / Assemble the confirmed independent tabletop dual NERO with upright bases600mm apart, retaining official14R+4P chains and the separate Franka source scene. (local)
- [sense] [feat] [完成] 中央 D435i 光心距桌面800mm、垂直世界-Z俯视，支架采用中间立柱和光心后方横梁；左右腕部各挂载一台 D405。D435i RGB69×42°与深度87×58°分开渲染并输出各自K，D405 RGB/深度均87×58°。 / Model the downward D435i800mm above the tabletop, supported by the central column/boom, plus one D405 per wrist; render D435i color/depth with distinct optics and calibration. (local)
- [env] [feat] [完成] 实现保留原场景的USD sublayer组装、官方URDF编译/FK初姿、暂停RGB/深度/校准输出、独立旁观总览和外置官方资产版本记录；场景机制留在Isaac Lab Adapter，未新增双臂控制接口。 / Implement composedUSD assembly, officialURDF/FK initialization, paused captures, spectator overview and actual external model provenance inside the existing Adapter. (local)
- [sense] [fix] [完成] 根据真实失败修复Isaac5.1加载/采集API、隐藏灯光导致全黑RGB、过小USD光学量级导致实际视场与K不符和CLI路径，并调整清理顺序（退出问题尚未通过）；新增rig内中性预览灯光和普通恒定图像检测，没有新增hash、schema或发布门禁。 / Fix observed SDK, lighting, optical-scale and CLI problems, and revise teardown while keeping exit acceptance unresolved; add rig-only fill light and an ordinary constant-image check without new hashes, schemas or release gates. (local)
- [eval] [exp] [部分完成] 新场景离线19项通过，主会话新场景/CLI/profile回归共37项通过；1459真实输出1799个原prim保持、零物理步、正确视场和非黑RGB。1459原生清理退出139；1510完成渲染/app.close/JSON后解释器退出卡住超过3分钟，主线程futex等待、43线程，最新进程退出仍未通过。 / Pass19 scene tests and37 combined regressions; run1459 verifies1799 preserved prims, zero steps, valid optics and illuminated RGB, while1459 exits139 and1510 hangs after app.close/JSON with43threads, leaving process acceptance unresolved. (local)

### 架构与失败场景 / Ownership and observed failures

- [model] [docs] URDF/USD、prim路径、相机和资产引用由Lab Adapter拥有；通用任务语义、Coordinator/Runtime/Gateway生命周期、取消、恢复和结算保持原所有者。没有将原Franka控制器当成双臂执行器。 / URDF/USD and device mechanisms stay in the Adapter; generic semantics and lifecycle owners are unchanged, and Franka control is not presented as bimanual execution. (local)
- [sense] [fix] 真实失败：原USD全部光源隐藏，渲染输出全黑但深度有效；类型、Git、版本号和形状检查无法判断RGB内容。新增普通像素空间变化检测，在保存/标记成功前报告恒定图像，并记录均值/标准差；未增加防御体系。 / Observed failure: hidden source lights produced black RGB with valid depth. Types, versions and shape checks cannot detect this content error, so an ordinary pixel-variation check rejects it and records image statistics. (local)
- [env] [fix] 真实失败：frame保存成功后原生退出139。先销毁Camera采集/渲染资源，再让内部helper释放Kit/USD局部引用，在外部app.close前gc.collect；不通过强制exit掩盖错误，1510验证该方案仍在解释器退出阶段卡住，不能声称修复。 / Observed failure: native teardown exits139 after capture. Public-camera and helper-reference cleanup completes, but1510 still hangs at interpreter exit; no forced-exit masking or fixed-exit claim is made. (local)

### 文件变更详情 / Exact changed files

下列源码/配置/测试/文档均为本版本新增文件，之前未提交；Diff同时说明续作时的关键前后配置。 / These are new uncommitted files for this version; the diff also records key changes from the interrupted draft.

| 操作 / Action | 文件 / File | 精确范围 / Lines | 修改摘要 / Summary |
|---|---|---|---|
| 新增 / Add | examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/dual_nero_scene.py | L1-L697 | URDF/FK、组装、相机、暂停渲染及清理 / compiler, scene, cameras and lifecycle |
| 新增 / Add | examples/forge-adapters/isaacsim_lab/configs/labutopia-dual-nero.json | L1-L225 | 桌装双臂、D435i/D405、立柱横梁、灯光和总览 / deployment configuration |
| 新增 / Add | examples/forge-adapters/isaacsim_lab/scripts/build_dual_nero_scene.py | L1-L14 | CLI入口和正确仓库导入路径 / CLI entry and import root |
| 新增 / Add | examples/forge-adapters/isaacsim_lab/tests/test_dual_nero_scene.py | L1-L246 | 官方链/姿态/限位/光学/空图/CLI测试 / scene regressions |
| 新增 / Add | docs/forge/LABUTOPIA_DUAL_NERO_20261204.md | L1-L98 | 参数、命令、覆盖限制和实测记录 / operation and evidence guide |
| 修改 / Modify | changelog/2026-12.md | L1404-L1436 | 保留既有计划，追加续作、实际失败与完成指向 / append plans and closeout pointer |
| 新增 / Add | changelog/2026-12_part2.md | L1-L115 | 本版完整双语记录与关键Diff / full bilingual closeout |
| 修改 / Modify | CHANGELOG.md | L7-L10、L57-L167 | Archive与完整v18.4.0条目；后续四版本从月档原样同步 / archive and latest-five index |

### 关键 Diff / Key before-and-after differences

~~~~diff
# configs/labutopia-dual-nero.json: interrupted draft -> confirmed deployment
- "model": "ideal_configurable_rgbd"
- "position_m": [-0.58, 0.0, 1.5123860691]
- "look_at_m": [-0.08, 0.0, 0.7623860691], "up": [0, 0, 1]
+ "model": "D435i_nominal_geometry_ideal_rgbd"
+ "position_m": [-0.08, 0.0, 1.5123860691]
+ "look_at_m": [-0.08, 0.0, 0.7123860691], "up": [1, 0, 0]
+ "rgb": {"resolution": [848, 480], "hfov_deg": 69, "vfov_deg": 42}
+ "column": {"center_xy_m": [-0.58, 0], "boom": {...}}
+ "preview_lighting": {"dome_intensity": 1000, "color": [1, 1, 1]}
# camera authoring: separate D435i RGB/depth, retain shared D405 optics
+ depth_path = mount_path + "/DepthCamera" if "rgb" in camera_config else path
+ rgb_intrinsics_matrix = streams["rgb"].get_intrinsics_matrix()
+ depth_intrinsics_matrix = streams["depth"].get_intrinsics_matrix()
# preserve nominal FOV ratio using a practical USD optical scale
- sensor.set_focal_length(0.024)
- sensor.set_horizontal_aperture(0.048 * tan(hfov / 2), maintain_square_pixels=False)
+ sensor.set_focal_length(2.4)  # raw USD focalLength=24
+ sensor.set_horizontal_aperture(4.8 * tan(hfov / 2), maintain_square_pixels=False)
# SDK compatibility and failure visibility
- while context.is_stage_loading():
+ while is_stage_loading():
- rep.settings.set_capture_on_play(False)
+ rep.orchestrator.set_capture_on_play(False)
+ SimulationApp({... , "fast_shutdown": False})
+ if np.ptp(pixels, axis=0).max() == 0:
+     raise RuntimeError("RGB render is spatially constant")
# lifecycle: helper frame releases native handles before outer app.close
+ return _render_preview(app, config, output_dir, metadata, gui=gui, keep_open=keep_open)
+ finally: gc.collect(); app.close()
+ # helper finally: sensor.pause(); sensor.destroy()
# CLI: repository root, rather than nonexistent repository/src
- sys.path.insert(0, str(HERE.parents[4] / "src"))
+ sys.path.insert(0, str(HERE.parents[4]))
~~~~

### 验证命令与结果 / Validation commands and results

~~~~bash
PYTHONPATH=.:examples/forge-adapters/isaacsim_lab/src:examples/forge-skills/pick-place-workflow/src:examples/forge-adapters/robotwin20/src .venv/bin/python -m pytest -q examples/forge-adapters/isaacsim_lab/tests/test_dual_nero_scene.py examples/forge-adapters/isaacsim_lab/tests/test_cli.py examples/forge-adapters/isaacsim_lab/tests/test_profile.py
# Parent:37 passed. Executor final scene-only rerun:19 passed in0.73s.
.venv/bin/python examples/forge-adapters/isaacsim_lab/scripts/build_dual_nero_scene.py --compile-only --output-dir /tmp/dual-nero-compile-NEW
env OMNI_KIT_ACCEPT_EULA=YES PYTHONPATH=. /home/yanxu/miniconda3/envs/labutopia/bin/python examples/forge-adapters/isaacsim_lab/scripts/build_dual_nero_scene.py --output-dir out/dual-nero-preview-20261204-1510
~~~~

- [eval] [exp] 本地RTX5060Ti、labutopia Python3.11/IsaacSim5.1；官方实际版本由build_metadata记录，模型网格外置。独立CLI在/tmp清除PYTHONPATH后成功编译。 / Validate locally onRTX5060Ti withPython3.11/IsaacSim5.1, recording actual model revision and external assets; standalone CLI compilation also succeeds outside the repository. (local)
- [eval] [exp] 1459中操作垫Y宽0.44m、深度0.8m、fx616.9238预测339.31px，实际约340px；与此前约700px的错误投影区别明确。原1799prim保持，模拟时间0→0，三逻辑相机和总览RGB有像素变化且深度有正有限值。 / Run1459 measures about340px for a mat predicted339.31px, replacing the earlier approximately700px mismatch; all1799 source prims are preserved with valid images and zero elapsed simulation time. (local)
- [eval] [exp] 1459有效产物不等于命令完全通过：保存后解释器退出139；1510在app.close和main JSON后仍退出卡住超过3分钟（43线程、主线程futex等待）；父会话以SIGTERM终止1510，真实退出143。 / Valid1459 artifacts do not constitute full process acceptance because teardown exits139;1510 completes app.close/JSON but hangs for more than3minutes with43threads and the main thread waiting on futex, and is terminated with SIGTERM, actual exit143. (local)
- [sense] [docs] 800mm下D435i RGB桌面足迹约1.10m(Y)×0.61m(X)，原外瓶区会裁切；深度约1.52m×0.89m。腕部初姿部分夹爪遮挡右侧/上下边缘，中央左侧主要见背景，没有工件感知验收。 / RGB crops outer bottle zones at800mm despite the wider depth footprint; initial wrist views have partial gripper occlusion and no workpiece perception acceptance. (local)
- [env] [docs] 仅几何/暂停传感器预览，无物理步、双臂任务、硬件动作、实测标定、液体或IMU/双目噪声仿真。支架为安装包络，不是可打印定型件。 / Evidence covers geometry and paused sensing only, without dynamics, tasks, hardware, measured calibration, liquid or IMU/stereo noise; brackets remain illustrative envelopes. (local)

### Git 提交 / Git receipt

- [chore] [docs] 当前分支feature/planning-loop；仅本任务源码/配置/测试/文档/日志纳入提交，大模型与out运行产物、无关RoboTwin改动不纳入。主会话审核后提交推送，真实commit/push回执待补，执行者未stage/commit/push。 / The parent owns scoped commit/push onfeature/planning-loop; external assets, run artifacts and unrelated changes remain excluded, and actual Git receipts are pending. (local)

### 验收修正计划 / Acceptance correction plan

- [docs] [docs] [完成] 补充1510真实终止143及无场景最小复现124，修正完整测试命令，并将验收限定为静态场景产物。 / Record actual exit143, minimal reproduction timeout124, the exact test environment and partial acceptance. (local)

- [eval] [exp] 完全bare最小复现（未预导入NumPy/SciPy、无场景、无URDF、无Camera）也在打印bare-close-returned后卡住，timeout150s退出124；带NumPy/SciPy的同类复现亦124。说明当前环境独立存在原生退出问题，但不能证明场景路径没有其他退出问题；未修改SDK或掩盖退出码。日志/tmp/nero-shutdown-bare.log和/tmp/nero-shutdown-smoke.log。 / A bare SimulationApp without NumPy/SciPy preimports, scene, URDF or Camera also hangs after close returns and times out at150s with124, as does the NumPy/SciPy variant. This establishes an independent environment teardown problem without excluding additional scene-path issues; SDK and exit codes remain unchanged. (local)
- [env] [docs] 1510产物再次确认1799原prim保持、25link、3逻辑采集、模拟时间0→0、零物理步；静态场景和采集产物有效，原生进程退出验收未通过。 / Run1510 again preserves1799 prims,25links and3logical captures at time0→0 with zero physics steps. Static artifacts are valid; full process exit acceptance remains unresolved. (local)

~~~~python
# Minimal environment reproduction (run under timeout150s with EULA accepted).
from isaacsim import SimulationApp
app = SimulationApp({"headless": True, "fast_shutdown": False})
app.update()
app.close()
print("bare-close-returned", flush=True)  # printed; interpreter hangs afterward
~~~~

### Git 回执补记计划 / Git receipt plan

- [chore] [docs] [完成] 将已成功提交推送的真实回执补记到本版，并同步索引。 / Append the actual successful commit/push receipt and synchronize the index. (local)

- Commit: 8c47b3286a7c23b311e6fa62154b577cf5d7ba27; Branch: feature/planning-loop; 时间 / Time: 2026-12-04 15:23 +0800.
- [chore] [docs] 已成功push origin feature/planning-loop，远端回执abdb930e..8c47b328；本补记另作日志提交，不改变场景代码和验收状态。 / Successfully pushed abdb930e..8c47b328 to the current origin branch; this receipt-only follow-up changes no scene code or acceptance outcome. (commit8c47b328)

## v18.3.8 (2026-12-04 09:26) - codex

### 计划与完成 / Plan and completion

- [docs] [chore] [完成] 保存 204219 Franka 九阶段成功流程的 Git 基点、原始启动差异、任务输入与精简终态证据，保留可恢复的代码入口；对应已验证的 Lab 运动/观测绑定与录像工具已有修改列入保存范围，本轮未改变动作行为或启动仿真/硬件。 / Preserve the successful Franka source revision, launch diff, inputs and compact evidence, together with its existing motion/binding/video changes; no new behavior or motion is introduced. (local)
- [model] [docs] [完成] 完成参数化抓取/放置/倾倒/搅拌与 NERO 双臂迁移分析，区分现有请求和拟议 API、Provider 替换边界、中央相机标定、顺序双臂与真正协同、多角色/停止/恢复及分阶段验证；未实现新控制接口。 / Document existing versus proposed APIs, provider substitution, camera calibration, sequential versus coupled dual-arm manipulation, roles, stop/recovery and staged validation without implementing a new controller API. (local)
- [chore] [docs] [完成] 完成基点+差异恢复核对、逐文件归档、语法/数据检查、双语行号/Diff与最近五版同步。Git 提交/推送仍待主会话完成，仅纳入本任务及对应成功流程文件，保留无关 RoboTwin 与其他实验修改。 / Complete reconstruction/copy/data/syntax checks and documentation indexing; the parent still owns commit/push of this saved workflow on the current branch, preserving unrelated work. (local)

### 保存结果与证据边界 / Preservation result and evidence scope

- [data] [feat] 新增归档 `examples/forge-adapters/isaacsim_lab/records/franka-pour-stir-20261202/`，共 33 文件、342,385 B：21 inputs 为 65,541 B、10 evidence 为 264,328 B、README 9,765 B、recipe 2,751 B。recipe 仅逐值提取原 metadata 的 task_description/semantic_subtasks，保留参数、依赖和 allowed_arms=[franka]，未新增 API、hash、锁、contract、gate 或第二套 workflow。 / Archive 33 files with exact original inputs/evidence and a value-preserving recipe; no new API, defensive mechanism or workflow is added. (local)
- [env] [docs] 原 run 为 `out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219`；基点 `a4185eb07c82f043b62aa7ed2f72b68f590ae691` 加原 source-changes.diff 可恢复启动源码。原补丁逐字节保留四文件，含两处同期 RoboTwin 感知源码作为历史来源；这两处现有 RoboTwin source 不纳入本次提交。 / Git plus the original four-file patch preserves launch provenance, including concurrent RoboTwin changes that remain outside this commit's source scope. (local)
- [eval] [exp] 历史任务 `task_db3462dd73444a09` 于 2026-12-02 22:09:03 +0800 成功，R05/R03 倾倒归位与玻璃棒搅拌归架共 9/9 阶段成功，最终 empty。该结果来自 simulator_truth、无液体 Isaac 仿真；本轮保存/恢复检查不是新动态验证，也不代表真实相机、NERO 或液体工艺已通过。 / Preserve the original nine-phase success and its simulator-truth, no-liquid scope; static archival checks add no new dynamic qualification. (local)
- [data] [docs] 原录像 54,762,656 B、13,688 帧、60 fps、1920×720，manifest 记录全片解码 exit 0/PTS 误差 0；只引用原路径，不复制视频、DB、逐帧数据或 host.log。外部 Isaac/Lula/LabUtopia 资产、环境与凭据不打包；历史绝对路径/scene refs 保持原样，新 run 必须使用当前环境、观测和准备。 / Retain video provenance and external dependency references without copying heavy runtime artifacts or treating historical scene inputs as a fresh run. (local)

### 文件变更详情 / Exact changed files

下列源码/测试差异是保存先前成功版本，并非本轮新增行为；新分析与归档是本轮新增。 / Source/test differences save the prior successful implementation; the analysis and archive are newly recorded here.

| 操作 / Change | 文件 / File | 实际范围 / Lines | 保存内容 / Saved content |
|---|---|---|---|
| 修改 / Saved | `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py` | L281–L282、L304–L308、L1165–L1169、L1574、L2008–L2017、L2062–L2093、L2193、L2236、L2574–L2623、L2942–L2958、L3028–L3066、删除旧 L2999、L3105–L3111、L3132、L3145–L3157、L3174、L3442–L3445、L3534–L3543、L3783–L3791、L3837–L3852 | 已验证连续入/退杯、支撑恢复与原位归位、持杆修正只重计剩余几何目标；原限速/碰撞/步数条件保留。 / Preserve qualified transit, recovery and geometric-knot retiming. |
| 修改 / Saved | `examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py` | L2654–L2757、L3424–L3428、L3440–L3478、L3488–L3500、L5877–L5880 | 保存对应落稳/恢复、连续运动与提取重计时回归。 / Preserve matching motion/recovery tests. |
| 修改 / Saved | `examples/forge-skills/pick-place-workflow/src/pick_place_workflow/grasp_task_affordance.py` | L28–L46 | pour/stir 从直接前驱取得四个观测身份字段。 / Preserve predecessor-bound observation identity. |
| 修改 / Saved | `examples/forge-skills/pick-place-workflow/tests/test_grasp_task_affordance.py` | L250–L340 | 实际选择/Coordinator 拒绝错误字面引用并在原节点纠正。 / Preserve source-binding integration tests. |
| 新增 / Saved | `examples/forge-adapters/isaacsim_lab/scripts/compile_live_video.py` | L1–L171 | 保存已用导出器，保留失败/中断/重试片段并验证 PTS/完整解码。 / Save the canonical attempt-preserving exporter. |
| 新增 / Saved | `examples/forge-adapters/isaacsim_lab/tests/test_compile_live_video.py` | L1–L31 | 保存导出顺序、缺失引用与未返回回执片段测试。 / Save exporter regression coverage. |
| 修改 / Saved | `docs/forge/LABUTOPIA_POUR_STIR_20261202.md` | L3、L5、L799–L910 | 保存原运行失败/修复/复跑及最终九阶段成功验收。 / Save historical acceptance and recovery evidence. |
| 新增 / New | `docs/forge/FRANKA_TO_NERO_PARAMETERIZED_SKILLS_20261204.md` | L1–L196 | 参数化与 NERO 替换、相机/双臂边界、失败及分阶段验证分析。 / Record the parameterization and migration analysis. |
| 修改 / Updated | `changelog/2026-12.md` | L1285–L1399 | 本条完整双语记录；保留此前历史。 / Complete this bilingual entry. |
| 修改 / Updated | `CHANGELOG.md` | L56–L170 | 完整镜像本条并滚动最近五版。 / Mirror this entry and roll the latest five. |

归档前缀 / Archive prefix: `examples/forge-adapters/isaacsim_lab/records/franka-pour-stir-20261202/`。以下为全部 33 个新增文件；inputs/evidence 逐字节复制，名称和行号是中英文共用标识。 / All 33 added files follow; input/evidence contents are byte-identical originals.

| 相对文件 / Relative file | 范围 / Lines | 大小 / Bytes |
|---|---|---:|
| `README.md` | L1–L126 | 9,765 |
| `evidence/launch-receipt.json` | L1–L15 | 492 |
| `evidence/lineage-action-summary.json` | L1–L859 | 39,781 |
| `evidence/live-video-manifest.json` | L1–L584 | 17,259 |
| `evidence/metadata.json` | L1–L254 | 13,149 |
| `evidence/phase-evidence.json` | L1–L1809 | 105,224 |
| `evidence/phase-motion-measurements.json` | L1–L947 | 30,199 |
| `evidence/postprocessing-receipts.json` | L1–L63 | 3,842 |
| `evidence/source-changes.diff` | L1–L603 | 38,914 |
| `evidence/stir-analysis.json` | L1–L237 | 7,257 |
| `evidence/terminal-summary.json` | L1–L237 | 8,211 |
| `inputs/analyze_stir_feedback.py` | L1–L165 | 9,335 |
| `inputs/command.json` | L1–L14 | 5,415 |
| `inputs/compare_stir_travel.py` | L1–L60 | 3,002 |
| `inputs/compile_live_video.py` | L1–L11 | 486 |
| `inputs/extract_terminal_evidence.py` | L1–L108 | 8,003 |
| `inputs/host_with_replay_timeout.py` | L1–L16 | 561 |
| `inputs/labutopia-oracle-perception.json` | L1–L19 | 500 |
| `inputs/labutopia-ridgebase-elevated.usda` | L1–L96 | 2,691 |
| `inputs/labutopia-ridgebase-stir-motion.json` | L1–L115 | 2,692 |
| `inputs/labutopia-ridgebase-stir-physics.json` | L1–L74 | 1,847 |
| `inputs/labutopia-ridgebase-stir-robot.usda` | L1–L24 | 639 |
| `inputs/labutopia-ridgebase-stir-scene.usda` | L1–L23 | 625 |
| `inputs/labutopia-ridgebase-stir-station.yaml` | L1–L95 | 4,512 |
| `inputs/labutopia-simulator-truth.json` | L1–L16 | 3,046 |
| `inputs/launch.py` | L1–L48 | 2,191 |
| `inputs/measure_phase_motion.py` | L1–L127 | 5,976 |
| `inputs/measure_video_cadence.py` | L1–L64 | 3,240 |
| `inputs/postprocess.py` | L1–L43 | 2,025 |
| `inputs/profile.json` | L1–L34 | 1,997 |
| `inputs/supervisor.py` | L1–L62 | 2,074 |
| `inputs/task-instruction.txt` | L1–L123 | 4,684 |
| `recipe.json` | L1–L108 | 2,751 |

### 关键 Diff / Key before-and-after differences

下列源码 Diff 随成功版本保存，本轮没有在其上继续改动作。 / These source differences belong to the preserved successful version; no further motion edit was made.

```diff
# phase_motion.py: avoid retiming already-interpolated control frames
- remaining = list(chain((point,), points))
+ remaining = [point, *tracking["steps"][point["next_geometric_step"]:]]
# grasp_task_affordance.py: existing predecessor source requirements
- "keys": ["process_feature_candidate_set_ref", "selected_process_feature_refs"],
+ "keys": ["process_feature_candidate_set_ref", "selected_process_feature_refs",
+          "observation_ref", "scene_revision", "frame_id", "calibration_ref"],
+ "observation_ref": ["response", "data", "observation_ref"],
+ "scene_revision": ["response", "data", "scene_revision"],
+ "frame_id": ["response", "data", "frame_id"],
+ "calibration_ref": ["response", "data", "calibration_ref"]
```

```diff
# new record files; original historical files stay unchanged
+ recipe.json: original task_description + semantic_subtasks, including allowed_arms and parameters
+ inputs/: 21 original text inputs; evidence/: 10 original compact evidence files
+ README.md: source revision + raw patch recovery, environment and static verification
# canonical exporter preserves footage lacking a returned execution receipt
+ clips.insert(index, {"ref": ref, "path": str(path), "receipt_status": None,
+                      "order_source": "local_clip_close_time", "mtime_ns": closed})
```

### 验证与验收 / Validation and acceptance

- [eval] [exp] 主审已核对基点+原补丁临时重建的四文件与保存时工作树逐字节相同且 AST 通过，本轮不重复运行。归档 21 inputs+10 evidence bytes 全等，recipe 两字段等值，16 JSON/1 YAML 可读，10 Python AST/compile 通过且未导入或执行；README 两段命令通过 bash -n。 / Parent review confirmed source reconstruction; copy equality, recipe equality, data parsing and syntax-only checks all pass. (local)
- [eval] [exp] 主审离线回归：phase_motion+compile_live_video 为 **383 passed in 123.95s**；grasp_task_affordance+planning_source_assembly 为 **38 passed in 0.73s**。执行者仅保存与静态检查，未重放已完成测试，未启动仿真/硬件或新动作。 / Parent offline regressions pass 383 and 38 tests; archival execution adds only static checks and starts no motion. (local)
- [chore] [docs] 32 个新正文/输入文件空白检查通过；原 source-changes.diff 的 unified-diff 空行上下文有单个空格，作为历史证据保持 bytes 不变，不修剪或新增 attributes。普通 diffcheck 明确排除此原始补丁，补丁按原文件等值验证。 / Whitespace checks cover authored/archive text while the byte-identical raw patch retains its required blank context-line spaces. (local)
- [model] [docs] 分析明确现有语义与拟议薄封装、Franka 单臂机制和 NERO Provider 替换边界；中央相机需共同坐标、尺度、外参/TCP/时间标定，顺序两臂与多角色真协同分开验收。Coordinator/Runtime/Gateway 保留生命周期/持物/取消/结算所有权；契约、历史仿真与未来硬件证据分开记录。 / The analysis preserves domain and lifecycle owners and distinguishes interface evidence, historical simulation and future hardware qualification. (local)

```bash
PYTHONPATH=examples/forge-adapters/isaacsim_lab/src:examples/forge-skills/pick-place-workflow/src .venv/bin/python -m pytest -q examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py examples/forge-adapters/isaacsim_lab/tests/test_compile_live_video.py
PYTHONPATH=examples/forge-skills/pick-place-workflow/src .venv/bin/python -m pytest -q examples/forge-skills/pick-place-workflow/tests/test_grasp_task_affordance.py tests/test_planning_source_assembly.py
# Complete archival equality/data/syntax command: records/franka-pour-stir-20261202/README.md L94-L126.
git diff --check -- . ':!examples/forge-adapters/isaacsim_lab/records/franka-pour-stir-20261202/evidence/source-changes.diff'
```

### Git 提交 / Git receipt

- [chore] [docs] 当前分支 `feature/planning-loop`；本条归档、分析及上述成功流程源码/测试/验收文档待主会话审核后提交并推送。执行者未提交/推送，真实 commit 和 push 回执将在主会话完成后追加。 / Commit/push remain with the parent after review; no receipt or hash is invented here. (local)

- Commit: `abdb930e813dae41af885d7ee09db5412e56e410`; Branch: `feature/planning-loop`; 时间 / Time: 2026-12-04 10:02:56 +0800.
- [chore] [docs] [完成] 主会话确认已成功推送至 `origin/feature/planning-loop`，回执范围 `a4185eb0..abdb930e`；此前待提交说明现由本真实回执完成闭环。 / The parent confirmed the successful push of `a4185eb0..abdb930e` to `origin/feature/planning-loop`, completing the earlier pending Git closeout. (commit abdb930e)

## v18.3.7 (2026-12-02 15:40) - codex

- [env] [fix] [完成] 量测并改善玻璃棒移动连续性、相机采样与视频导出，验证失败后的重规划；原生执行双瓶、搅拌及归架。 / Measure and improve rod transit and recording cadence, verify recovery and replanning, and run the three-subtask acceptance in one scene. (local)
- [eval] [exp] [完成] 将已验收的独立搅拌与本轮完整录像归入既有双瓶审阅目录。 / Collect the verified rod run and the new full-task recording in the existing bottle review collection. (local)
- [docs] [docs] [完成] 在验收报告第 30 节、当月日志和最近五版索引补齐源代码行号、历史实测、测试和当前原生运行凭据。 / Document the source changes, prior measurements, test results and current native launch in section 30, the monthly record and the five-version index. (local)

### 实现与文件差异 / Implementation and changed lines

- [env] [fix] **修改** `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py` L2193、L2236、L2574–L2623、L3534–L3543。搅拌路径的入杯、圆周和退杯保留笛卡尔目标，按各段起始的实测夹持变换重新资格化；入杯和退杯通过中间路点并在段末稳定，沿实测起点至每个命令样点检查工作空间、碰撞与负载。 / Preserve Cartesian stir targets, requalify against the measured attachment, traverse interior vertical knots and keep the endpoint hold. Check swept commands before motion. (local)
- [env] [fix] **修改** 同文件 L1165–L1169、L1574、L2008–L2017、L2942–L2958、L3028–L3066、L3105–L3111、L3132、L3145–L3157、L3174、L3783–L3791、L3837、L3842–L3852。抓取失落且原位置偏离时固定机械臂和夹爪，验证连续稳定的直立支撑、空载指尖、当前接触和物体速度。恢复回执提供新观测条件及原归位依据，由现有 AgentLoop/Coordinator 管理重规划。 / A displaced acquire checks a stable supported landing while holding position. The recovery receipt can request fresh perception after the arm has retreated. Preserve the first rigid-body placement target across observation frames for that task and clear it after placement. (local)
- [eval] [fix] **修改** `examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py` L2654–L2757、L3424–L3428、L3440–L3478、L3488–L3500。覆盖同一任务新观测、坐标系变化下归原位、落稳、倾倒、支撑载荷不足、过期载荷、后撤阻塞，以及两个方向的连续过点、终点保持和速度/加速度限制。 / Tests cover fresh regrasp evidence, placement after a frame change, five landing outcomes and both stir vertical segments. (local)
- [eval] [feat] **新增** `examples/forge-adapters/isaacsim_lab/scripts/compile_live_video.py` L1–L171、`examples/forge-adapters/isaacsim_lab/tests/test_compile_live_video.py` L1–L31。按执行回执收集所有动作片段，再按原始落盘时间插入本次目录里已录制但缺回执的片段。缺失和不可读片段记入清单，正常片继续合成。原始视频保留，H.264 成片覆盖每个可用帧，校验逐帧 PTS 并完整解码。 / The export retains failed, interrupted and retried motion with recorded order and per-clip provenance. The regression test checks ordered inclusion and missing references. (local)
- [eval] [exp] **运行文件** 位于 `out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-154622/`。`extract_terminal_evidence.py` L62–L78 保留含反馈的独立尝试，`measure_phase_motion.py` L37–L123 保留动作 ID 并处理 0–2 个时间点，`analyze_stir_feedback.py` L108–L116 标记工艺动作 ID，`postprocess.py` L21–L39 保留各命令返回码并继续视频导出，`measure_video_cadence.py` L11–L60 对双机位分别测量像素变化和时间戳。 / Per-attempt analysis preserves the action identity and marks unmeasurable derivatives as null. The run-specific postprocessor still exports footage if upstream evidence extraction or analysis fails. (local)
- [docs] [docs] **修改** `docs/forge/LABUTOPIA_POUR_STIR_20261202.md` L3–L5、L801–L852。第 30–31 节记录重计时复现、全流程输入、历史实测、导出兼容性、回归测试、当前运行编号和原生结算。 / Sections 30 and 31 record the timing replay, three-task inputs, earlier measurements, video compatibility, regression evidence and this run's settlement. (local)

### 关键代码 Diff / Selected code differences

```diff
- **({"joint_regularization": .05} if operation == "stir" and stage == "process" else {}))
+ **({"joint_regularization": .05} if operation == "stir" else {}))
- elif stage == "process":
+ elif stage in {"insert", "process", "exit"}:
+ if stage in {"insert", "exit"}:
+     settle = holds[-1]
+     samples = continuous_joint_path(knots, self.dt, 0., *limits, ease_endpoints=True)
```

```diff
- original_return = previous.get("original_return_pose", model_pose.tolist())
+ original_return = previous.get("placement_return_pose", previous.get("original_return_pose", model_pose.tolist()))
+ route["placement_return_pose"] = (site["body_pose"] @ relation).tolist()
+ route["return_site_feedback_ref"] = site["feedback_ref"]
- final_return_error, final_rotation_error = verify_empty("recovery_complete")
+ final_return_error, final_rotation_error = verify_empty("recovery_complete", require_support_load=displaced_landing)
```

```diff
- raise ValueError("phase video/receipt mismatch; report before excluding any motion")
+ clips.insert(index, {"ref": ref, "path": str(path), "receipt_status": None,
+                      "order_source": "local_clip_close_time", "mtime_ns": closed})
+ manifest["coverage"] = "partial" if missing or len(selected) < len(clips) else "all_discovered_clips"
```

### 实测与验证 / Measurements and validation

- [eval] [exp] 历史 143659 的 39.300 s 搅拌工艺有 46 个近停区间，包括入杯 20 个和退杯 23 个独占区间。2,359 帧原片以每路 160×120 灰度量测，两路相邻相同画面均为 0。三个阶段的原始显示时间最大误差低于 0.34 微秒。 / Earlier measured joint feedback places most near-stops in vertical travel. The raw stir video retains regular frame timestamps and shows no adjacent identical panels at the stated analysis resolution. (local)
- [eval] [exp] 对 143659 的兼容版实测 6,146 帧、102.433 s、1920×720、H.264 Level 4.2、60 fps、整数时间戳偏差 0，完整解码通过。文件 20,916,622 字节，旧版 37,344,891 字节。历史 112835 的第 7 段 1,275 帧为真实失败的玻璃棒抓取；7 段均被发现。 / The compatible historical export retains all frames and reduces size by 44.0%. The compiler also identified all seven clips in the earlier failed full task, including the final failed acquisition. See `previous-export-validation.json` and `previous-video-cadence.json` in 154622. (local)
- [eval] [exp] 全套 Isaac Adapter 测试通过 830 项，跳过 3 项，141.63 s，结果见 154622 的 `full-adapter-tests.log`。单独的导出回归和 Ruff 检查通过。 / The full suite passed 830 tests with three skips. The focused exporter regression and lint checks passed. (local)
- [eval] [exp] 上海时间 16:15:12 启动 154622，任务 `task_316adeda218d4a74`，源代码基点 `a4185eb0`，本次 worker 的运行源匹配启动时记录。R05、R03、玻璃棒共用一个原生场景。物理与任务结算见下。 / Native run 154622 started in one scene from the recorded source. Its settlement follows. (local)

```sh
.venv/bin/python -m pytest -q examples/forge-adapters/isaacsim_lab/tests
.venv/bin/ruff check examples/forge-adapters/isaacsim_lab/scripts/compile_live_video.py examples/forge-adapters/isaacsim_lab/tests/test_compile_live_video.py
```


### 154622 原生终态 / Native result

- [eval] [exp] 任务 `task_316adeda218d4a74` 于上海时间 17:18:50 以 `failed` 结算。R05/R03 各三阶段成功，合格倾角保持分别为 2.716667 s、2.750000 s，两瓶归位误差分别为 0.200 mm、0.070 mm。玻璃棒抬升重计时遇到 `execution_bound_reached`，终态 `holding`，工艺和归架无执行回执。 / Both bottle pours and returns succeeded. The retimed rod lift hit its execution-step budget and ended holding. One budgeted revision refreshed scene evidence. No bottle slip or regrasp was observed. (local)
- [eval] [exp] 双视角完整实录 7/7 段、10,728 帧、178.800 s。第七段 1,007 帧为真实失败的抓取，开始时间 162.017 s。五步后处理返回 0，成片 47,079,688 字节，逐帧 PTS 偏差 0，完整解码通过。 / All seven clips are present, with the failed rod acquire starting at 2:42.017. Both the source export and review copy were verified. See `out/labutopia-elevated-20261125/review-videos/20261202_154622_双瓶成功_玻璃棒抬升失败_完整实录.mp4`. (local)
- [eval] [exp] 已从 154622 的输入创建独立重试目录 `v18.3.7-r05-r03-stir-15cm-172133`。仅复制运行输入并替换工作目录和场景版本，物理和动作配置、三步任务指令逐字节相同。 / A fresh directory was prepared with the same task and physics inputs, its own scene revision, and empty runtime state. (local)

- [env] [fix] [完成] 使用 154622 末次持棒反馈重放抬升再规划，修复原限速、加速度与步数限制内的路径计算；保留本次失败视频并另起完整验收。 / Replay the measured held-rod lift, correct path computation within the configured motion limits, retain the failed footage and run a new complete task. (local)

### 玻璃棒抬升的重复重计时 / Rod extraction retiming

- [env] [fix] **修改** `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py` L281–L282、L304–L308、L2062–L2079、L2092–L2093、L3442–L3445。插值时可返回每帧之后的首个几何目标，抓取抬升段将其映射回原路线索引。持棒发生允许范围内的滑移、需要重新资格化时，输入为眼前修正点和后续几何目标，保留终点稳定时长。 / During rod lift, each control frame carries the next geometric goal index. A grip correction starts at the immediate command and continues through outstanding geometric waypoints with the endpoint hold. (local)
- [eval] [fix] **修改** `examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py` L5877–L5880。验证重新绑定后目标数减少、最后一个控制帧引用几何路线末端，同时检查棒尖目标、动作阶段和保持时间。 / The regression test checks remaining geometric goals, the last-frame index and preservation of tip poses, stages and holds on rebinding. (local)

```diff
- return spline(progress)
+ samples = spline(progress)
+ if return_next_knot:
+     return samples, np.searchsorted(knots[1:], progress, side="right")
+ return samples
- remaining = list(chain((point,), points))
+ remaining = [point, *tracking["steps"][point["next_geometric_step"]:]]
- assert len(remaining) == len(calls[1]['waypoints'])
+ assert len(calls[1]['waypoints']) == len(remaining) < len(old_steps) - consumed
+ assert old_steps[-1]['next_geometric_step'] == len(initial['route']['steps'])
```

- [eval] [exp] 使用 154622 的末次抓取反馈与准备路线做 Lula 数值复现。在原抬升 596 帧中已完成 40 帧。旧实现将余下 556 帧当作 556 个 IK 目标，重计时后需 16,221 帧，超过 12,000 帧上限。修复后得到 19 个几何目标、628 个控制帧、10.467 s、段末保持 0.600 s。此次计算没有推进物理仿真，也没有产生碰撞或抬升完成回执。 / Arithmetic replay yielded 19 targets and 628 timed frames. Its inputs were saved feedback and readiness data, and it generated timing and kinematic results only. See `154622/extraction-retiming-replay.json` under the run root. (local)
- [eval] [exp] 172133 于上海时间 17:39:14 启动新的原生任务 `task_ea5afd2021f147a9`。修复后的完整 Adapter 套件 830 项通过、3 项跳过，137.05 s。 / Native run 172133 started the full task using the revised source. The complete adapter test suite passed 830 tests with three skips in 137.05 s. (local)
- [eval] [docs] 核对 11 月 25 日历史运行 173255 的原始启动、运动与物理配置和两份独立反馈。同一任务先完成 R05，随后 R03 两次抬升都失去双侧接触并安全回撤，Controller 记录 2 次重规划、预算耗尽。首抓瓶体垂直位移约 0.153 mm。 / Historical run 173255 records two R03 grip losses and safe retreats in the same ordinary native task, plus a fresh attempt after the first failure. Both attempts failed to acquire R03. (local)

- [eval] [docs] [完成] 归档 172133 的六段双瓶录像，记录玻璃棒查询引用不一致的真实终态，并准备同参数独立完整复跑。 / Archive all six native clips from 172133, record the rod query identity failure, and prepare an independent rerun with the same parameters. (local)

- [eval] [exp] [完成] 在 v18.3.7-glass-rod-stir-15cm-204247 使用 143659 单棒输入及当前实现执行原生抓取、连续搅拌、归架回归，量测短停及保留全部录像。 / Run the original single-rod task with current code and measure native transit continuity, completion and full footage. (local)

### 172133 结算与录像归档 / Settlement and video archive

- [eval] [exp] 172133 于上海时间 18:35:20 以 failed 结算。R05/R03 六阶段成功，倾角保持 2.716667/2.750000 s，归位误差 0.200/0.070 mm。玻璃棒查询显式 observation_ref 抄写不一致被拒，未启动棒运动，终态空夹。 / Both bottle cycles succeeded. An incorrectly transcribed observation reference stopped the rod grasp query before motion. Final possession was empty. (local)
- [eval] [exp] 六段录像共 9,721 帧、162.017 s，60 fps、1920×720、H.264 Level 4.2，PTS 偏差 0、整片解码通过，五项后处理均成功。已收归既有 review-videos 的 20261202_172133_双瓶成功_玻璃棒查询失败未执行_完整实录.mp4。 / The archived full recording retains all six native clips and passed cadence and full-decode validation. (local)
- [docs] [docs] **新增** `docs/forge/LABUTOPIA_POUR_STIR_20261202.md` L853–L861，第 31.2 节新增上述真实终态、完整视频链接与复跑输入。 / Section 31.2 adds native settlement, the full recording and the next run's inputs. (local)
- [eval] [exp] **运行文件** 新建 out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219，复用全部输入与分析工具，仅更新工作目录和 scene_revision，清除 host_pid、creation_attempt、started_at；任务指令及物理、运动、机器人输入逐字节对照一致。 / The prepared rerun has fresh runtime state and the same task and physics configuration. Source provenance will be recorded at launch. (local)

```diff
+ ### 31.2 172133 原生终态及下一轮输入 / Native settlement and next run inputs
+ R05/R03 六阶段成功，玻璃棒查询身份校验失败，未执行棒运动。
+ All six bottle phases succeeded. The rod query failed identity validation before motion.
+ 完整录像 9,721 帧、162.017 s；独立复跑输入目录 204219。
```

- [policy] [fix] [完成] 172133 的 Agent 手抄 observation_ref 出错导致无运动查询终止任务。扩展抓取工艺 ToolSpec 已有直接前驱参数绑定，从 prepare_process_features 成功回执复制四项观测身份；既有 Coordinator 拒绝显式覆盖并允许纠正选择。验证省略参数、错误参数和同节点重选。 / Bind grasp-affordance observation identity to the successful preparation receipt using existing predecessor-source rules, and test omitted fields, rejected literal overrides and corrected selection without failing the node. (local)


### 观测引用绑定修复 / Observation identity binding fix

- [policy] [fix] 修改 `examples/forge-skills/pick-place-workflow/src/pick_place_workflow/grasp_task_affordance.py` L29–L46。倾倒及搅拌查询的四项观测身份取自成功的工艺准备直接前驱，沿用既有参数来源规则。Coordinator 保有选择和结算所有权，Provider 保有观测及候选一致性校验。 / Extend existing source rules for both operations to copy observation identity from the prepared process features. Existing Coordinator selection and Provider validation retain their ownership. (local)

```diff
- "keys": ["process_feature_candidate_set_ref", "selected_process_feature_refs"],
+ "keys": ["process_feature_candidate_set_ref", "selected_process_feature_refs",
+          "observation_ref", "scene_revision", "frame_id", "calibration_ref"],
+ "observation_ref": ["response", "data", "observation_ref"],
+ "scene_revision": ["response", "data", "scene_revision"],
+ "frame_id": ["response", "data", "frame_id"],
+ "calibration_ref": ["response", "data", "calibration_ref"]
```

- [eval] [fix] 新增 `examples/forge-skills/pick-place-workflow/tests/test_grasp_task_affordance.py` L252–L340，经过实际 ForgePlanSelectTool 与持久化 Coordinator 验证显式错误引用被拒绝、无失败执行回执、原节点立即重选，以及省略身份时按回执完整补齐；pour/stir 均覆盖。 / The real selection entry point rejects the literal typo before a Query record, then accepts corrected selection on the same node and injects omitted identity from the receipt. Both operations are covered. (local)
- [eval] [exp] 定向回归 38 passed。workflow 全套修后 728 passed / 14 failed；同进程以 Git HEAD 原模块重跑为 726 passed / 14 failed / 2 deselected，14 项失败名称完全相同，涉及现有发布 schema 和 manifest 等一致性检查。两项新增用例仅在修后通过。 / Focused tests passed 38 cases. The workflow suite passed 728 with 14 failures. Loading the original module from HEAD produced the same 14 failing tests, 726 passes and two new cases deselected. (local)

```sh
PYTHONPATH=examples/forge-skills/pick-place-workflow/src .venv/bin/python -m pytest -q examples/forge-skills/pick-place-workflow/tests/test_grasp_task_affordance.py tests/test_planning_source_assembly.py
```

- [docs] [docs] [完成] 将观测绑定修复的接口范围、38 项定向回归和完整 workflow 对照结果补入验收报告，并同步最近五版。 / Add observation binding scope and focused/full-suite comparisons to the acceptance report and synchronize the five-version index. (local)

- [docs] [docs] 新增 `docs/forge/LABUTOPIA_POUR_STIR_20261202.md` L862–L872，第 31.3 节加入直接前驱绑定和测试对照。 / Add section 31.3 with predecessor binding and regression comparisons. (local)

- [eval] [exp] 单棒 204247 于上海时间 21:00:32 成功，三阶段成功且空夹，归架误差 0.574 mm，连续工艺 2.196111 圈/5.516667 s。 / The native rod task succeeded with three completed phases, empty final possession and a 0.574 mm rack-return error. (local)
- [eval] [exp] 同脚本实测入杯时长 10.917→4.017 s、内部短停 20→0；退杯 11.450→2.983 s、内部短停 22→0。片段完整成片 5,245 帧/87.417 s，通过60 fps PTS和整片解码。 / Matched measurements show continuous vertical transit and a validated full recording. (local)
- [docs] [docs] 新增报告第31.4节 `docs/forge/LABUTOPIA_POUR_STIR_20261202.md` L873–L888，记录单棒原生成功与全任务204219于21:01:43启动。 / Add native standalone results and the new full-task launch. (local)

- [eval] [docs] [完成] 根据 204219 九阶段原生终态、重规划事件、三次持杆纠偏及完整视频验证完成最终验收记录，归档整场实录。 / Complete acceptance from all nine native phases, the replan event, three held-rod corrections and full-video validation. (local)

### 204219 完整验收 / Complete acceptance

- [eval] [exp] 同一任务 task_db3462dd73444a09 于上海时间22:09:03成功，九阶段全部成功、最终空夹。R05/R03归位误差0.200/0.070 mm，玻璃棒归架0.418 mm；搅拌2.236136圈/5.866667 s。 / All nine phases succeeded in one scene with empty final possession. (local)
- [eval] [exp] 入杯10.917→3.800 s、内部短停20→0，退杯11.450→3.000 s、内部短停22→0。同任务实际发生三次持杆纠偏，按时间生成628/630/463帧后成功抬升，首次偏差2.091984 mm。Agent层一次场景刷新重规划。 / Matched motion measurements show continuous vertical transit, three successful native lift corrections and one task-level scene refresh. (local)
- [eval] [exp] 完整录像9段13,688帧228.133 s，60 fps/1920×720/H.2644.2，PTS误差0、整片解码0、五步后处理0，已归入review-videos。 / All native footage is archived and passed cadence and full-decode checks. (local)
- [docs] [docs] 新增报告第32节 `docs/forge/LABUTOPIA_POUR_STIR_20261202.md` L889–L910，明确任务层刷新与动作层纠偏、无瓶子落桌及原生成功结果。 / Section 32 records complete native acceptance and distinguishes task replanning from measured controller corrections. (local)

```diff
+ ## 32. 完整三任务成功 / Complete three-subtask acceptance
+ 九阶段成功、最终空夹，入杯与退杯内部短停均降为0。
+ All nine phases succeeded with empty final possession and no interior vertical-transit near-stops.
+ 原生持杆纠偏628/630/463帧完成，整片13,688帧全部保留。
```

- [docs] [docs] 报告 L5 更新最新全流程成功摘要，L867、L888 指向最终验收，第32节 L891–L910 保留真实回执；最新五版与当月 v18.3.7 完整条目一致。 / Refresh the report summary and final-result references, and mirror the complete monthly entry in the five-version index. (local)

## v18.3.6 (2026-12-02 13:32) - codex

- [env] [fix] [完成] 用单棒夹紧反馈复现并比较架槽对中抽离路线，通过原碰撞检查后验证独立任务。 / Replay slot-centered extraction from the measured close pose and validate a qualified change in a fresh standalone simulation. (local)

- [docs] [docs] [完成] 更新实验报告最新状态，第26节登记RUN6夹持抬升失败、录像和后处理结果。 / Update the latest report and record the RUN6 lift failure, footage and post-processing results in section 26. (local)
- [docs] [docs] [完成] `docs/forge/LABUTOPIA_POUR_STIR_20261202.md` L3、L5、L748–L766 更新版本、最新投影和终态证据；保留第25节带时间的运行中快照。 / Update the version, latest state and terminal evidence, preserving the timed section 25 snapshot. (local)

```diff
- RUN6 13:19:23 running, exit=null
+ RUN6 task failed at 13:25:51, acquire/lift payload_collision, holding; launcher exit=1
+ postprocessing exits 1/1/0/0; recovered extraction, measurement and analysis exits 0/0/0
+ 44.333 s recorded motion, 1 clip, 2661 frames, 44.350 s camera footage
```

- [env] [fix] [完成] 原生抓取已成功，修复持棒准备中两端点与杯口的解析，以当前观测和原抓取工作端核对同一物理棒尖，补回归并再次验证。 / Resolve the working endpoint in the refreshed held-tool observation and test the handoff after successful extraction. (local)

- [docs] [docs] [完成] 第27节记录133436抓取成功与持棒准备终止、装载源码及验证；同步最近五版并准备独立复跑输入。 / Document the 133436 acquisition and held preparation failure, source and tests, synchronize the latest five entries and prepare fresh run inputs. (local)

- [env] [fix] `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py` L236–L265 在抓取高度计算棒轴与原支撑位置中心线的横向偏差，沿5个姿态路点逐步对中，再竖直抬升。 / Compute the lateral displacement to the original support axis at measured grasp height, recenter progressively and lift. (local)
- [eval] [exp] `examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py` L5416–L5450 覆盖竖棒对中与近水平棒绕抓取点扶正；`out/labutopia-quality-20261202/v18.3.6-slot-extraction-replay-133332/replay_extraction.py` L266–L417 比较实测抓取点和原架槽中心线，原架槽路线通过447次检查、17个IK路点。focused.log L1–L2 为21 passed、352 deselected，full.log L1–L13 为808 passed、3 skipped。 / The regression covers upright and horizontal shafts. Static replay qualifies the slot-centered route, and both test suites pass. (local)
- [docs] [docs] `docs/forge/LABUTOPIA_POUR_STIR_20261202.md` L5、L768–L776 更新结论及第27节。133436的抓取执行成功，持有状态holding。第二次准备无法确定唯一源和目标，原生launcher exit1，后处理四项exit0。 / Report the successful extraction and held preparation failure, with one decoded 3109-frame camera clip. (local)
- [eval] [chore] `out/labutopia-quality-20261202/prepare_rod_run.py` L1–L44 从19份运行输入更新本地路径和场景身份，清除上次运行与验证字段；生成独立目录v18.3.6-glass-rod-stir-15cm-140155。 / Clone the input manifest into a fresh run with local references and a distinct scene revision. (local)

```diff
  corrected[:3, 3] = anchor_world - corrected[:3, :3] @ anchor_local
+ corrected[:2, 3] += fraction * lateral_shift
- acquire/lift: payload_collision, holding
+ acquire: succeeded, holding
+ held prepare: unavailable, selected process features do not identify one source and one destination
```

- [env] [fix] [完成] 根据140155实测搅拌时的局部反转，稳定圆周关节解和时间参数，再按原连续圈数验证并执行归架。 / Stabilize the circular IK path and timing against measured local reversals, and verify continuous turns and return using existing acceptance criteria. (local)

- [docs] [docs] [完成] 记录140155的持棒准备、搅拌测量、终态和测试，建立下一次独立运行的输入。 / Record held preparation, stir measurements, terminal status and tests, and prepare fresh inputs. (local)

- [sense] [fix] `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/visual_perception.py` L1373–L1376、L1390–L1412 在持棒准备中通过当前棒体姿态投影原工作端，要求唯一匹配4 mm内的新观测端点，并与杯口构建工艺特征。 / Project the acquired working tip into the current scene and select a unique refreshed endpoint alongside the rim. (local)
- [eval] [exp] `examples/forge-adapters/isaacsim_lab/tests/test_visual_perception.py` L1883–L1926 覆盖观测后端点顺序与匹配失败情形；140155/adapter-held-refresh-tests.log L1–L13 记录全套816 passed、3 skipped，150.66 s。 / Cover endpoint ordering and failure cases, and retain the complete Adapter suite result. (local)
- [docs] [docs] `docs/forge/LABUTOPIA_POUR_STIR_20261202.md` L5、L778–L786 记录140155抓取和持棒准备成功、process因连续圈数未达标失败，终态holding，录像2段共10139帧。 / Record the successful acquire and held preparation, failed measured process postcondition and combined actual footage. (local)
- [eval] [chore] 以140155为来源，生成143659独立单棒运行目录19项输入和metadata.json，准备时尚未启动。 / Prepare 19 input files and fresh metadata for a new run using the 140155 profile. (local)

```diff
- held prepare: selected process features do not identify one source and one destination
+ held prepare: available (unique observed endpoint matches acquired working tip)
+ process: measured_postcondition_failed, longest_directional_turns=0.16525852, required=2.0
+ process-stage contact and grasp: 5044/5044; terminal possession=holding
```

- [env] [fix] [完成] 本轮三个阶段与任务均 succeeded，host 用 completed 判断导致 exit 1。修正 CLI 退出状态，回放实际验收结果。 / Align the CLI exit code with the persisted successful task and check the recorded report. (local)

- [docs] [docs] [完成] 保留并纠正143659的派生终态摘要，记录本次三阶段、工艺、归架和原始退出码，同步最新五版。 / Preserve and correct the derived completion flag and document the three phases, measurements, return and launcher exit code. (local)

- [env] [fix] `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py` L793–L812、L2164–L2167、L2210–L2211、L2557–L2564、L2574–L2584 稳定圆周关节求解、保留原笛卡尔路点并分开计算入圈修正和圆周速度；`examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py` L3369–L3400 覆盖测量目标与进圈导数限值，全套817 passed、3 skipped。 / Stabilize circle IK with seed regularization, preserve the Cartesian path and time the entry separately. The tests cover targets and entry derivative limits. (local)
- [env] [fix] 同次源码中 `phase_motion.py` L3098–L3113、L3187、L3350–L3378 对实际夹持变换重算抽离剩余段；`test_phase_motion.py` L5648–L5807 覆盖滑移、重算失败、取消、双侧接触丢失。 / Qualify the remaining extraction path after measured attachment drift and exercise its failure and cancellation paths. (local)
- [env] [fix] `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/agent_host.py` L262 按持久任务状态 `succeeded` 判定成功退出；`examples/forge-adapters/isaacsim_lab/tests/test_agent_host.py` L77、L91–L107 覆盖全部成功、失败、混合及空任务。历史原生启动器退出1。 / Map persisted task success to CLI exit zero and cover failed, mixed and empty reports. (local)
- [docs] [docs] `docs/forge/LABUTOPIA_POUR_STIR_20261202.md` L5、L788–L798 记录143659三阶段成功、2.184115圈、5.566667 s和归架后empty。运行目录 `extract_terminal_evidence.py` L86 对齐任务数据库，保留修正前摘要并重新提取。 / Record measured completion, original launcher status and the corrected completion predicate in the local extractor. (local)

```diff
- tcp = self.tcp(np.asarray(point["joints"]))
+ tcp = np.asarray(point["target_tcp"]) if "target_tcp" in point else self.tcp(np.asarray(point["joints"]))
+ samples = np.concatenate((entry, circle))
- task["status"] == "completed"
+ task["status"] == "succeeded"
```

- [eval] [exp] 最终 Isaac Adapter 套件 821 passed、3 skipped（130.64 s）；使用 143659 成功报告与 140155 失败报告回放 CLI 分别返回 0/1。 / Final Adapter suite passed 821 tests with three skips. Recorded success and failure return 0 and 1 through the corrected CLI. (local)

- [chore] [docs] 2026-12-02 15:07，功能提交 c2174ae0 已推送至 origin/feature/planning-loop。 / Implementation commit c2174ae0 was pushed to origin/feature/planning-loop. (c2174ae0)

## v18.3.5 (2026-12-02 12:39) - codex

### 变更计划 / Change plan

- [env] [fix] [完成] 仅在Isaac Adapter轴向物体acquire抽离执行中，按每条命令前fresh TCP-to-object量测检查棒尖/轴偏差；超出原2mm/0.02rad容差时，保留原world特征路径、剩余顺序与hold，重新qualify及retime全部剩余抽离命令。成功后才替换iterator、参考关系与末点；接触、取消、碰撞、限位、workspace、步数和失败持有状态沿原owner处理。 / During axial acquisition extraction only, compare fresh measured attachment tip/axis drift before each command against the existing tolerances. Requalify and retime the complete remaining world-feature path without changing order or holds, and replace commands only after success while preserving all existing safety and lifecycle handling. (local)
- [eval] [fix] [完成] 在test_phase_motion.py的真execute fixture注入约2.98mm夹内漂移和持续双指接触，注入会触发旧路径碰架的漂移条件，验证fresh关系、世界目标、末点及hold保持；覆盖无漂移/非轴向不重算及接触、资格、retime、取消失败不绕过。先通过定向测试，再依父审决定执行完整Adapter套件；首轮终态丢失后必要重跑取得真实终态；不启动native、不改变布局/物理/瓶子路径，不commit/push，由主审验收。 / Inject approximately2.98mm held-object slip into the actual execute fixture, then verify fresh qualification and preserved world targets, endpoints and holds plus unchanged and failure paths. Run focused tests and the lead-directed full Adapter suite, then replace its lost first terminal receipt with one necessary rerun; leave native execution and publication to the lead. (local)
- [docs] [docs] [完成] 实际影响文件为phase_motion.py、test_phase_motion.py及本月日志；generic任务语义和Runtime/Coordinator的生命周期、取消、恢复及结算归属不变，不新增public contract/hash/gate。动态验收继续区分离线测试与真实仿真回执。 / Changed files are phase_motion.py, test_phase_motion.py and this monthly log. Generic task semantics and Runtime/Coordinator ownership remain unchanged, with no new public contract, hash or gate; distinguish offline evidence from native acceptance. (local)

### 2026-12-02 12:46:35 单棒fresh目录准备计划 / Fresh standalone-stir directory preparation plan

- [eval] [exp] [完成] 仅准备out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-124635的新单棒fresh目录，从112835复用17个必要runner/command/task/profile/场景配置及四后处理；task改为已提交configs/labutopia-glass-rod-stir-task.txt，command只换新run路径与该任务文本，profile仅换本地路径及scene_revision=labutopia-tabletop-stir-15cm-v18-3-5-rod-124635，station仅换本地robot路径。15cm布局、资产、物理、motion、相机与阈值保持；compile仅把输出名改为GLASS_ROD_抓取搅拌归架_全局与腕部.mp4，clips完整性继续由所有实际receipt决定，保留任意failed phase；extract保留completed修正版。不复制旧artifacts/DB/acceptance/launchreceipt/结果，不写source metadata/diff snapshot，正式source review及launch留父审；只读回输入Diff，不开native/worker/GPU，不做tests、不commit/push。 / Prepare only the new standalone-stir directory with the17 necessary inputs. Substitute the committed single-rod task, new local paths and scene identity, preserving layout, assets, physics, motion, cameras and safety values. Rename only the compiled-video output while retaining receipt-driven completeness and failed-phase recordings. Copy no prior evidence or state, leave source metadata/snapshot and launch to the lead after review, and perform no simulation, tests or publication. (local)

### 2026-12-02 12:48:58 单棒fresh目录准备结果 / Fresh standalone-stir directory preparation result

- [eval] [exp] [完成/目录与启动边界] 已准备out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-124635，仅17个必要输入文件；没有metadata.json、source-changes.diff、launch-receipt.json、acceptance、旧artifacts/DB/结果。本批未启动native/worker/GPU，未做tests、未改旧112835输入/证据、未改production source、不commit/push；source metadata/diff snapshot及正式launch由父审在新source review通过后写入/执行。 / Prepare exactly17 fresh inputs without copied state or evidence. Leave source provenance and formal launch to the lead after source review; perform no native execution, tests, production changes or publication. (local)
- [eval] [docs] [完成/launcher命令] 待父审补齐source metadata/snapshot并批准实际启动后，命令为/home/yanxu/PhyAgentOS-forge/.venv/bin/python /home/yanxu/PhyAgentOS-forge/out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-124635/launch.py；保留venv路径，不使用其resolve后的base python。command.json L1–L14保留原非identity argv与3600s，仅L7/L9换新profile/workspace，L13换单棒task全文。 / Retain the venv interpreter in the planned launcher command. The command file preserves nonidentity arguments and substitutes only the new local paths and committed task text; launch remains pending the lead’s source record and approval. (local)
- [eval] [exp] [完成/task差异] 新task-instruction.txt L1–L55逐byte等于已提交configs/labutopia-glass-rod-stir-task.txt：只保留stir_glass_rod，移除pour_r05/pour_r03，depends_on由[pour_r03]改[]；该rod其他JSON字段与旧三任务请求完全一致，radius_m=0.009、depth_m=0.04、turns=2.0、duration_s=4.0、direction=ccw。原Runtime新观测、prepare、安全、原架位、最终empty和双相机无overlay要求保持，不把旧瓶子结果移入新任务。 / Use the committed standalone task verbatim. Remove the two pour subtasks and the rod’s pour dependency while retaining all other rod JSON fields, parameters, fresh-evidence requirements and physical lifecycle semantics. (local)
- [eval] [docs] [完成/profile与场景Diff] 新profile.json L1–L34仅L3–L7/L26/L28路径改指新目录、L14 scene_revision由labutopia-tabletop-stir-15cm-v18-3-4改为labutopia-tabletop-stir-15cm-v18-3-5-rod-124635；station.yaml L1–L95仅L11改本地robot路径。15cm世界-X布局、0侧移、场景/robot/底座USD、物理/motion、相机和全部阈值逐byte保持或仅路径归一后相同；未改任何资产。 / Change only local paths and the fresh scene identity. Preserve the15cm layout and all asset, physical, motion, camera and safety content. (local)
- [eval] [docs] [完成/视频脚本Diff] 新compile_live_video.py L1–L111仅L70由output=HERE/“R05_R03_倾倒搅拌归架_全局与腕部.mp4”改为“GLASS_ROD_抓取搅拌归架_全局与腕部.mp4”；L35–L64原receipt遍历、去重和全文件完整性检查保持，L79继续累计真实帧数，无固定9或3 clips假设，不排除failed phase。extract_terminal_evidence.py L1–L108逐byte复制completed修正版，L86 task_complete仍比较completed；其他后处理未改。 / Rename only the compiled-video output. Preserve receipt-driven clip completeness, actual frame totals and failed-phase recordings with no assumed success-phase count; retain the corrected completed task-state extractor. (local)
- [eval] [docs] [完成/复制文件与精确范围] 另有逐byte相同launch.py L1–L48、host_with_replay_timeout.py L1–L16、analyze_stir_feedback.py L1–L165、measure_phase_motion.py L1–L121、labutopia-oracle-perception.json L1–L19、labutopia-ridgebase-elevated.usda L1–L96、labutopia-ridgebase-stir-motion.json L1–L115、labutopia-ridgebase-stir-physics.json L1–L74、labutopia-ridgebase-stir-robot.usda L1–L24、labutopia-ridgebase-stir-scene.usda L1–L23、labutopia-simulator-truth.json L1–L16。新目录五个允许差异文件为command/task/profile/station/compile，其余12个与112835原输入逐byte一致。 / Record every copied input’s exact line range; only the five stated identity/task/name files differ, while the other12 remain byte-identical to the original inputs. (local)
- [docs] [docs] [完成/验证与日志] 实际复制工具exit0，17文件集合与内容读回一致、旧状态/结果缺席、task逐byte相同，限定identity/name Diff和保留非identity argv核对通过；UTF-8、围栏、行尾空白和限定git diff --check通过。本批自己的月志范围L842–L855，只完成/扩展自己的计划块，不重写其他executor条目；Latest5继续由父审随v18.3.5统一同步。本批无新commit hash，尚未提交。 / Read back the exact copied inputs and permitted differences, then validate documentation without running tests or simulation. Extend only this preparation subsection and leave the combined Latest5 update and publication to the lead. (local)

### 2026-12-02 12:52:06 单棒source记录准备计划 / Standalone source-record preparation plan

- [eval] [exp] [完成] 仅为out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-124635补metadata.json与source-changes.diff，沿旧metadata有用字段改为真实单棒scope、唯一stir/depends_on[]、新路径/scene revision与原15cm布局，status=prepared，不填PID/start/end/exit/launch receipt。source记录真实HEAD f5eec1dc加phase_motion.py/test_phase_motion.py两档working diff，不称已提交v18.3.5，不加hash/冻结gate；若启动前scoped source再变，父审须刷新并明确记录，不能默用旧snapshot。 / Prepare only metadata and a two-file working diff for the fresh standalone run. Record prepared status, true single-stir scope, new local/scene identity, unchanged15cm layout and actual HEAD plus working diff, without launch facts or invented publication. Refresh and disclose the source record if scoped code changes before launch. (local)
- [eval] [docs] [完成] 父审已读46行实现Diff、无Blocker/Major；定向测试由父审真实session69091/exit0取得14passed、353deselected，整Adapter session15443仍running，本次offline_validation记录pending且不虚构终态。不改runner/source/旧run provenance/报告/Latest5，不启动native、不跑额外测试、不commit/push；补全本批月志供父审随后记录实际launch回执。 / Attribute the lead’s completed focused validation and source review, keep the full Adapter run pending, preserve existing inputs and old-run provenance, and leave launch receipts/publication to the lead. (local)

### 2026-12-02 12:54:43 单棒source记录准备结果 / Standalone source-record preparation result

- [eval] [exp] [完成/metadata与Diff] 新run out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-124635新增metadata.json L1–L194（11632bytes）与source-changes.diff L1–L247（14107bytes），记录时间2026-12-02T12:53:44.493789+08:00；修改前两文件不存在，修改后status=prepared、唯一stir_glass_rod/operation=stir/depends_on=[]、新路径与scene_revision=labutopia-tabletop-stir-15cm-v18-3-5-rod-124635，原15cm布局、物理/motion/相机、安全与既有timeout/retry参数保持。不填本run PID、start/end、exit或launch receipt。 / Add prepared metadata and the scoped source diff with exact file ranges, true standalone task and fresh run/scene identity, preserving the existing environment and runtime settings without inventing launch facts. (local)
- [eval] [docs] [完成/source证据] 实际git读取branch=feature/planning-loop、HEAD=f5eec1dc984e4280dd6d5ffdb5813c3d2f5b665c；git diff --no-ext-diff --仅指定examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py与examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py。snapshot仅两档、46行实现与161行测试新增，truthful provenance为该HEAD加尚未提交working diff，不称已提交v18.3.5。metadata明确若正式launch前任一scoped source改变，需刷新并明确记录，不能默用旧snapshot；无新增hash/冻结gate。 / Record the actual HEAD and two-file uncommitted working diff, including46 implementation and161 test additions. Explicitly refresh/disclose source changes before launch rather than silently reusing an outdated snapshot; add no hash or frozen gate. (local)
- [eval] [exp] [完成/验证状态] metadata保留父审46行实现review无Blocker/Major的来源说明，定向14passed/353deselected来自父审真实session69091 terminal exit0；offline_validation.status=pending，full_adapter记录session15443 running/result=pending，不伪造整套终态。本代理未重播既有工具session、未跑新tests/native。 / Attribute the lead’s source review and completed focused validation while keeping the full Adapter test pending. Do not replay completed sessions or invent a final suite result. (local)
- [docs] [docs] [完成/读回与范围] metadata JSON/UTF-8、唯一stir与输入路径、17个原输入均未改、snapshot两个diff header及字节读回、无launch事实、月志围栏/行尾空白与限定git diff --check通过。本批自己月志范围L856–L867，只完成/扩展自己的计划块；不改runner/source/旧run provenance/报告/Latest5，不commit/push。既有实现commit为f5eec1dc，本批记录仍working tree，正式launch回执交父审实际启动后补。 / Verify metadata, the exact scoped snapshot and unchanged inputs, then leave these records in the working tree. Preserve the old run and all unrelated files; the lead will record actual launch receipts later. (local)

### 2026-12-02 12:58:16 抽离修复验证回执缺口与重跑计划 / Extraction-validation receipt gap and rerun plan

- [eval] [exp] [完成] 首轮全Adapter测试由extraction_executor实际启动，session15443；父审与本执行器恢复均返回Unknown process id，无法获得真实exit/result，当前进程清单无pytest。首轮结果明确为unknown，不从cache或进程缺席推断通过。既有定向session69091实际exit0、14passed/353deselected in5.31s由本执行器原始真回执引用，不归给父审。 / The extraction executor launched the first full Adapter suite, but both recovery attempts return Unknown process id. Its exit/result remain unknown and neither cache nor absent processes establish success. The focused session69091 really ended exit0 with14passed/353deselected in5.31s, attributed to this executor. (local)
- [eval] [exp] [完成] 依父审明确决定，仅为补上遗失的首轮终态，以相同命令必要重跑一次完整Isaac Adapter套件；普通subprocess wrapper将argv、Asia/Shanghai起迄及实际returncode写入新单棒run的adapter-tests-receipt.json，stdout/stderr合并留adapter-tests.log。未知exit保留null，finally保存真实状态；不改46行source或161行tests、任何配置，不开native/GPU，不新增hash/schema/gate、不commit/push。 / Rerun the same full suite once solely to replace the lost terminal receipt, as explicitly directed by the lead. Persist argv, timestamps and the actual subprocess return code with combined output; retain null for an unknown exit. Change no source, tests or configuration and perform no simulation or publication. (local)

### 2026-12-02 13:02:42 执行中实测抽离修复结果 / Measured extraction correction results

- [env] [fix] [完成/源码范围] examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py新增46行：L3073–L3087为Adapter-private剩余抽离路径重资格/计时helper，L3162保存参考夹持关系，L3325–L3353在轴向acquire的lift每命令前读取fresh关系并按原2mm/0.02rad容差触发纠偏。仅资格与计时成功后替换命令iterator、末目标和参考关系；原世界棒尖/轴特征、剩余顺序与hold保持。 / Add46 lines in the Isaac Adapter only: a private remaining-path qualifier/retimer, the reference attachment and command-time correction at the existing feature tolerances. Replace commands and endpoint only after successful qualification and timing while preserving the world-feature path, order and holds. (local)
- [eval] [fix] [完成/测试范围] examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py新增161行：L28导入tool_feature_errors，L5610–L5673为真execute夹内漂移fixture，L5675–L5767覆盖2.98mm滑移后fresh关系及世界目标/末点/hold不变、0与1.5mm不重算、qualification/retime拒绝、取消与双指接触丢失。保留原非轴向不重算测试L5601–L5607及所有既有安全测试。 / Add161 test lines using the real execute fixture to cover measured slip correction, unchanged feature goals/endpoints/holds, below-tolerance behavior and qualification, timing, cancellation and contact failures. Preserve existing non-axial and safety tests. (local)
- [eval] [exp] [完成/真实验证] 本执行器既有定向session69091实际exit0：14passed、353deselected in5.31s。首轮完整Adapter session15443终态无法恢复，结果持续标unknown。为补该具体证据缺口而必要重跑的session8987实际exit0：802passed、3skipped in128.94s；实际起迄2026-12-02T12:59:05.967145+08:00至13:01:15.932125+08:00。新单棒run的adapter-tests.log与adapter-tests-receipt.json均已读回，后者真实exit_code=0/status=exited、pytest PID212805、argv和起迄完整。 / Attribute the focused result to this executor, retain the unrecoverable first full-suite outcome as unknown and record the necessary replacement run's actual exit0 and802/3 result with persisted output and subprocess receipt. (local)
- [docs] [docs] [完成/归属与边界] 修改仅属Isaac Adapter实测几何与执行机制，generic任务语义、Provider seam及Runtime/Coordinator生命周期/取消/恢复/结算归属保持；无public contract、hash或gate扩展，15cm布局、物理、相机、瓶子路径与容差未变。source/tests仍为原46+161行diff，未启动native/worker/GPU，未改报告/Latest5/metadata、未commit/push；主审负责动态验收和正式发布。离线802/3不证明棒子实际抽离、搅拌或归架成功。 / Keep the change in Adapter geometry and execution, preserving generic semantics, ownership, environment and safety settings. Source/test diffs stay fixed; the lead owns native acceptance and publication, which offline tests cannot establish. (local)

#### 关键代码Diff / Key code diff

修改前 / Before：lift开始时仅重资格一次，后续命令继续使用当时夹持关系；实测碰撞检查已使用fresh物体关系。 / Qualify only once at lift start while later execution still follows that initial attachment; collision checks already use measured attachment.

修改后 / After：保留已资格世界特征路径，根据fresh夹内关系重新资格及计时剩余命令。 / Requalify and retime the remaining world-feature path against the fresh attachment.

```diff
+    def _requalify_acquire_extraction(self, points, source, nominal_relation, relation, supported, tool):
+        start = self.joints()
+        current_tcp = self.tcp(start)
+        waypoints = [
+            (measured_feature_target(self.tcp(np.asarray(point["joints"])), nominal_relation, relation, tool),
+             point["hold_s"], point["stage"])
+            for point in points
+        ]
+        tracking = self.qualify(waypoints, source, relation, "acquire", supported,
+                                initial_joints=start, initial_pose=current_tcp, path_tool_frame=tool)
+        self._time_phase_route(tracking)
+        return tracking
+
+                if acquire_extraction_requalified and stage == "lift":
+                    relation = np.linalg.inv(current_tcp) @ observed
+                    tip_error, axis_error = tool_feature_errors(
+                        nominal_tcp @ relation, nominal_tcp @ acquire_extraction_relation, tool)
+                    if tip_error > self.config["position_tolerance_m"] or axis_error > .02:
+                        if not contacts():
+                            raise PhaseMotionError(
+                                "physical_grasp_lost", "fresh bilateral contact required for extraction correction")
+                        remaining = list(chain((point,), points))
+                        tracking = self._requalify_acquire_extraction(
+                            remaining, source, acquire_extraction_relation, relation, supported_pose, tool)
+                        points = iter(tracking["execution_steps"])
+                        point = next(points)
+                        last_goal = np.asarray(tracking["steps"][-1]["joints"])
+                        acquire_extraction_relation = relation.copy()
```

复验命令 / Validation command：

```bash
env PYTHONPATH=.:examples/forge-adapters/isaacsim_lab/src:examples/forge-skills/pick-place-workflow/src:examples/forge-adapters/robotwin20/src .venv/bin/python -m pytest examples/forge-adapters/isaacsim_lab/tests -q
# session8987: exit0;802 passed,3 skipped in128.94s
```

- [docs] [docs] [完成/月志范围] 本次仅将本版本最初三条计划及本执行器12:58:16重跑计划改为完成，并追加本结果；历史版本、其他执行器条目原文保持。月志本版本标题仍为L835，精确结果范围由执行器读回后回报主审；新提交hash尚未产生，现有HEAD为f5eec1dc。 / Complete only this version's original three plans and this executor's rerun plan, then append the present result while preserving historical and other-executor text. The lead will publish; no new commit hash exists. (local)


### 2026-12-02 13:04:41 单棒运行测试来源修正与唯一原生启动计划 / Single-rod validation attribution and unique native-launch plan

- [docs] [fix] [完成] 仅修正新单棒run的metadata.json.offline_validation：定向session69091归属extraction_executor，实际exit0、14passed/353deselected in5.31s；首轮全套session15443保留unknown；必要重跑session8987按已保存receipt与log记实际exit0、802passed/3skipped in128.94s及准确起迄。其他metadata与prepared原生状态保持。 / Correct only offline-validation attribution and outcomes in the prepared single-rod metadata: attribute the focused result to extraction_executor, retain the first full-suite outcome as unknown and record the persisted successful replacement run with its exact timing. Preserve all other metadata and the native prepared state. (local)
- [env] [exp] [完成/主审唯一启动] metadata修正读回后，主审通过实际工具session28549于2026-12-02T13:06:49.928162+08:00唯一启动本run的launch.py，launcher PID221271。13:08:35.518593+08:00只读回执为running、ended_at/exit_code均null，/proc确认launcher221271及其host子进程221272存在。后续终态仅由真实回执补记；本执行器不启动native或后处理。 / After metadata read-back, the lead alone launched this run in actual session28549 at the exact stated time. A timed read-only receipt and process snapshot confirm running status with no terminal result and the launcher/host identities. This executor performs no native launch or post-processing. (local)

#### 测试来源修正实录 / Validation attribution correction record

- [docs] [fix] [完成/精确范围] 修改out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-124635/metadata.json L169–L219：focused归属与实测耗时位于L172–L180，首轮unknown位于L186–L193，重跑真实receipt/log来源、argv、起迄、exit0与pytest PID212805位于L194–L217；其余根字段、source diff、输入文件与原生prepared状态逐项读回相等。 / Update only metadata.json L169–L219: focused attribution/timing, the unknown first attempt and the successful rerun's persisted receipt, command, exact timing, exit and PID. Read-back comparison confirms all other root fields and the native prepared state are unchanged. (local)
- [eval] [exp] [完成/验证] 实际重跑起迄为2026-12-02T12:59:05.967145+08:00至2026-12-02T13:01:15.932125+08:00；已读回adapter-tests-receipt.json的status=exited/exit_code=0及adapter-tests.log末行802 passed, 3 skipped in128.94s (0:02:08)。仅离线验证通过；此时尚无本执行器原生启动或动态验收证据，未重放已完成session。 / Read back the persisted subprocess receipt and actual pytest summary, confirming the exact timestamps, exit0 and802/3 outcome. This establishes offline validation only; this executor has no native-launch or dynamic-acceptance evidence and did not replay the completed session. (local)

关键Diff / Key diff:

```diff
@@ metadata.json: offline_validation
-    "status": "pending",
+    "status": "passed",
@@ metadata.json: focused
-      "terminal_receipt": "Actual lead tool session69091 ended with exit0; supplied by the lead, not replayed by this executor."
+      "duration_s": 5.31,
+      "exit_code": 0,
+      "executor": "extraction_executor",
+      "terminal_receipt": "Actual session69091 ended with exit0; extraction_executor supplied its original terminal receipt. This session was not launched by the lead or replayed by this executor."
@@ metadata.json: full_adapter
-      "status": "running",
-      "result": "pending",
-      "tool_session_id": 15443,
+      "status": "passed",
+      "result": "802 passed, 3 skipped in 128.94s (0:02:08)",
+      "tool_session_id": 8987,
+      "first_attempt": {"tool_session_id": 15443, "status": "unknown", "result": "unknown", "exit_code": null},
+      "rerun": {"tool_session_id": 8987, "status": "exited", "passed": 802, "skipped": 3, "duration_s": 128.94, "exit_code": 0}
```

- [chore] [chore] [完成/发布归属] 本执行器仅修改上述metadata与本月志新增段；当前版本标题沿用v18.3.5 (2026-12-02 12:39) - codex，未产生新commit hash。主审负责唯一native启动、后续实测记录与统一Git提交/推送。 / This executor changes only the stated metadata and new monthly-log section under v18.3.5, with no new commit hash. The lead owns the unique native launch, measured follow-up and coordinated Git publication. (local)


### 2026-12-02 13:08:13 单棒原生启动快照与文档同步计划 / Native single-rod snapshot and documentation sync plan

- [docs] [docs] [完成] 根据主审实际session28549与现有launch-receipt.json，只读记录唯一新单棒原生启动：13:06:49.928162+08:00、launcher PID221271；以实际/proc快照补host/worker身份，未有真实终态时保留running/exit null。将修复原因、来源范围、802/3离线结果和此启动快照追加到docs/forge/LABUTOPIA_POUR_STIR_20261202.md，并局部更新Latest摘要；不把离线通过或进程存在当作抽离/搅拌/归架成功。 / Use the lead's actual session28549 and persisted receipt to document the unique native launch, supplemented by a read-only process snapshot. Append the correction, source scope, offline802/3 result and observed launch state to the report, updating its latest summary without claiming dynamic success. (local)
- [docs] [docs] [完成] 保留CHANGELOG.md前55行逐字不变，最近五条按canonical归档完整投影v18.3.5/.4/.3/.2及2026-11_part5主v18.3.1；本月志先写计划，完成后补准确行号、关键Diff和验证。只修改报告/月志/Latest5，不改任何run输入、source或既有launch receipt，不启动native或后处理，不commit/push。 / Preserve the first55 CHANGELOG lines exactly and project complete canonical entries for18.3.5/.4/.3/.2 plus the principal18.3.1 entry in the November part5 archive. Record exact lines, key diffs and validation afterward. Change documentation only, preserving run inputs, source and the existing launch receipt, with no execution or publication. (local)


### 2026-12-02 13:11:40 单棒启动文档同步实录 / Single-rod launch documentation sync result

- [docs] [docs] [完成/报告] docs/forge/LABUTOPIA_POUR_STIR_20261202.md L3、L5、L640–L697：当前版本改v18.3.5，Latest记本次唯一启动与带时间的running快照；新增第24节保留2.979789mm实际漂移、Adapter46行与测试161行修复范围、focused归属、首轮unknown和重跑802/3、原source provenance与15cm单棒任务、实际argv/session28549/launcher221271/host221272；动态成功继续pending。第23节旧run失败及最终视频记录原文保留。 / Update the current version and latest summary, and append section24 with the measured failure, correction scope, accurate test attribution/results, provenance, standalone task and observed native-launch evidence. Preserve section23 and keep dynamic acceptance pending actual receipts. (local)
- [docs] [docs] [完成/索引] CHANGELOG.md L56–1218完整同步canonical最新五版本v18.3.5/.4/.3/.2/.1，其中.1来自changelog/2026-11_part5.md L1101–L1338；前55行维护规则及Archive逐字保持。月志本版本标题仍为L835，本执行器新增及更新的来源修正/启动/文档段为changelog/2026-12.md L928–988。 / Synchronize the complete latest five canonical versions, taking the principal18.3.1 record from November part5 and preserving the first55 lines exactly. The version header stays at monthly line835; this executor's new correction/launch/documentation section occupies the stated exact range. (local)

关键Diff / Key diff:

```diff
+## 24. v18.3.5单棒抽离修复与唯一原生启动 / Single-rod extraction correction and unique native launch
+session28549; started_at=2026-12-02T13:06:49.928162+08:00; launcher_pid=221271
+snapshot_at=2026-12-02T13:08:35.518593+08:00; status=running; ended_at=null; exit_code=null; host_pid=221272
+offline: focused69091=extraction_executor/14passed/353deselected; first15443=unknown; rerun8987=exit0/802passed/3skipped
@@ CHANGELOG.md: latest complete canonical records
-v18.3.4 / v18.3.3 / v18.3.2 / v18.3.1 / v18.3.0
+v18.3.5 / v18.3.4 / v18.3.3 / v18.3.2 / v18.3.1
```

- [eval] [docs] [完成/验证] UTF-8读回、Markdown fence配对、CHANGELOG前55行逐字比较和五版本正文对canonical逐项比较均通过；git diff --check -- CHANGELOG.md changelog/2026-12.md docs/forge/LABUTOPIA_POUR_STIR_20261202.md通过。本批未执行native、后处理、pytest或Git提交/推送，未修改任何run输入、source或既有launch receipt。 / UTF-8 read-back, Markdown fence pairing, exact preservation of the first55 lines, canonical comparison of all five entries and the scoped git whitespace check pass. This batch executes no native run, post-processing, pytest or publication and changes no run inputs, source or launch receipt. (local)
- [chore] [chore] [完成/Git归属] 当前无本批新commit hash，主审统一提交并推送当前feature/planning-loop；本批不把已有f5eec1dc标为v18.3.5实现提交。 / No new commit hash exists for this batch; the lead owns coordinated commit and push on the current branch, and the prior commit is not relabeled as the18.3.5 implementation. (local)


### 2026-12-02 13:15:18 原生会话中断与detached重开准备计划 / Interrupted native session and detached-run preparation plan

- [env] [exp] [完成] 主审实际write_stdin session28549取得terminal exit143；主审13:11:44及13:13:13确认launcher221271、host221272与native均消失，nvidia无native。原launch-receipt仍running/null且无任务终态；最后phase-video mtime13:11:19.588546距launch约270秒，原因及任务/持有结果unknown。在RUN5另存launch-interruption-observation.json区分工具终态、进程观察和未知动作结果，不覆盖原launch receipt。 / Preserve the lead's actual exit143 and two observed process-disappearance checks in a separate interruption record. Keep the original launch receipt and distinguish the known tool interruption from unknown cause, task and possession outcomes. (local)
- [env] [chore] [完成] 新建out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518，从RUN5仅复制同17份输入、metadata与source-changes.diff；仅更新本地路径、scene revision与新身份，移除旧host/attempt/start等启动事实，保留15cm单棒配置及802/3和14项验证，测试receipt/log继续指向RUN5、不重跑测试。 / Create a fresh run using only the same17 inputs, metadata and scoped source diff. Change local identity/path references and remove prior launch facts while retaining the reviewed scene/task and original persisted test evidence without rerunning tests. (local)
- [env] [fix] [完成] 增加仅该run使用的普通supervisor.py：Popen本地launch.py、stdout/stderr写supervisor.log、保存真实argv/PID/起迄/returncode；由主审以start_new_session=True及DEVNULL启动supervisor一次并立即返回。本执行器不启动native或后处理、不改repo source/全局配置、不加gate/hash/public抽象、不commit/push；先交付已准备metadata与路径。 / Add an ordinary run-local supervisor that records actual child execution and output. The lead alone starts it detached once and returns immediately. This executor performs no native/post-processing launch, source/global-setting edits, new gate/hash/public abstraction or publication. (local)


### 2026-12-02 13:18:52 中断保全与RUN6准备实录 / Interruption preservation and RUN6 preparation result

- [env] [exp] [完成] RUN5新增launch-interruption-observation.json L1–L57：保存主审session28549的真实terminal exit143与13:11:44/13:13:13进程/nvidia观察，原launch-receipt逐byte保持；工具exit不写成launcher/任务终态。原因、任务结果和possession均unknown，未推断source动作失败、完成或holding。 / Save the lead's actual tool interruption and process observations separately, preserving the original receipt exactly and keeping cause, task and possession outcomes unknown. (local)
- [env] [chore] [完成] RUN6为out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518，准备时恰20文件：同17份输入＋metadata.json准备快照L1–L236＋source-changes.diff L1–L247＋supervisor.py L1–L62。metadata清除旧host_pid/creation_attempt/started_at，更新新身份、scene revision和本地路径；14项focused与802/3全套结果保留，receipt/log仍指向RUN5。task、source diff、15cm布局与原物理/相机/运动/安全设置保持；未复制DB、状态、视频、acceptance或旧launch事实。 / Prepare exactly the17 inputs, fresh metadata, unchanged scoped source diff and local supervisor; remove prior launch fields while preserving the reviewed task, configuration and original persisted test evidence. Copy no prior runtime state or execution outputs. (local)
- [env] [chore] [完成/输入范围] RUN6复制输入行范围：launch.py L1–L48；host_with_replay_timeout.py L1–L16；command.json L1–L14；task-instruction.txt L1–L55；profile.json L1–L34；compile_live_video.py L1–L111；extract_terminal_evidence.py L1–L108；analyze_stir_feedback.py L1–L165；measure_phase_motion.py L1–L121；labutopia-oracle-perception.json L1–L19；labutopia-ridgebase-elevated.usda L1–L96；labutopia-ridgebase-stir-motion.json L1–L115；labutopia-ridgebase-stir-physics.json L1–L74；labutopia-ridgebase-stir-robot.usda L1–L24；labutopia-ridgebase-stir-scene.usda L1–L23；labutopia-ridgebase-stir-station.yaml L1–L95；labutopia-simulator-truth.json L1–L16。其中仅command L7/L9、profile L3–L7/L14/L26/L28与station L11为本地路径/身份替换，其余14输入byte相同。 / The listed ranges cover all copied inputs; only command/profile/station local references change and the other14 input files remain byte-identical. (local)
- [env] [fix] [完成/监督器] supervisor.py L1–L62以普通Popen执行本地launch.py，将stdout/stderr合并到supervisor.log并保存真实argv、supervisor/launcher PID、Asia/Shanghai起迄和原始child returncode；异常单列supervisor_error，不投影成任务失败。未引入signal改写、hash/gate/public抽象或新生命周期。 / The run-local supervisor records ordinary subprocess execution and output, distinguishing a supervisor error from a task outcome without adding public contracts or competing lifecycle policy. (local)

关键Diff / Key diff:

```diff
+RUN5/launch-interruption-observation.json: tool_session28549 exit143; cause/task/possession=unknown
+RUN6/metadata.json: run_id=...131518; status=prepared; scene_revision=...rod-131518
+- prior host_pid, creation_attempt, started_at
++ offline evidence paths remain RUN5/adapter-tests-receipt.json and RUN5/adapter-tests.log
+child = subprocess.Popen(ARGV, cwd=REPOSITORY, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
+code = child.wait()
+receipt.update(ended_at=timestamp(), exit_code=code, status="exited")
```

- [eval] [exp] [完成/验证] 已读回JSON与17项任务/场景关系，核对原receipt和source diff byte不变及准备时无launch receipt/log；supervisor语法编译通过。临时目录仅以假launch.py作一次无native detached冒烟：假child exit7，supervisor实际exit7、receipt status=exited/exit_code=7且PID/起迄完整，stdout与stderr均入log；临时目录已清理。没有重跑Adapter/focused测试、启动native或后处理；随后真实启动由主审单独执行。本批无新commit hash，不commit/push。 / Read-back and byte comparisons pass, and a temporary no-native detached smoke run records the dummy child's real exit7 and both output streams correctly. No Adapter/focused suite or native/post-processing run is executed here; the lead separately owns the real launch and publication. (local)


### 2026-12-02 13:18:52 RUN5中断与RUN6真实启动文档计划 / RUN5 interruption and actual RUN6 launch documentation plan

- [docs] [docs] [完成] 仅向报告与月志追加RUN5未知原因中断、RUN6主审唯一detached启动快照，并局部更新Latest摘要；引用主审exec chunk24ab34 exit0仅为detached启动器返回、supervisor PID232296与observed_at=2026-12-02T13:17:35.827081+08:00，实际launcher argv/PID/起迄/status以本次launch receipt和带时间/proc为准。原因、任务结果、possession或未落盘终态均明确unknown，不从spawn成功推断动作完成。 / Append the actual interruption and detached-launch snapshots, updating the latest projection while distinguishing the spawn command's exit0 from native task completion and retaining unknown outcomes. (local)
- [docs] [docs] [完成] 同步CHANGELOG完整最新五版本，保留前55行与canonical正文；只改报告/月志/Latest5，不改任何run输入/source/launch receipt，不native/postprocess、不重跑测试、不commit/push。 / Synchronize the complete latest five canonical entries while preserving the index prefix; change documentation only and perform no execution or publication. (local)


### 2026-12-02 13:21:35 RUN5中断与RUN6启动文档实录 / RUN5 interruption and RUN6 launch documentation result

- [docs] [docs] [完成/范围] docs/forge/LABUTOPIA_POUR_STIR_20261202.md L5、L699–L746局部更新Latest并追加第25节；保留第24节历史带时间快照。RUN5工具session28549 exit143与原receipt running/null并列，原因/任务/possession unknown；RUN6记录主审detached spawn与实际supervisor receipt/proc，而非把exec chunk24ab34 exit0当作动作成功。 / Update the latest projection and append section25 while preserving the historical snapshot. Distinguish the first run's tool interruption and unknown native outcome from the fresh detached spawn and actual running receipt. (local)
- [env] [exp] [完成/真实快照] 2026-12-02T13:19:23.598949+08:00：supervisor232296→launcher232329→host232345均在同一session232296；supervisor_started_at=13:17:35.855568、launcher started_at=13:17:35.856180、host metadata started_at=13:17:35.875381（均+08:00）。launch receipt running、ended_at/exit_code=null；无acceptance/terminal-summary/后处理回执/最终合辑。此记录不更新或覆写任何run receipt/metadata。 / The timed read-only snapshot confirms the detached process tree and exact persisted start times, with no terminal result or final outputs. No run receipt or metadata is rewritten. (local)
- [docs] [docs] [完成/索引与月志] CHANGELOG.md L56–1272完整同步canonical .5/.4/.3/.2/Nov part5主.1，前55行逐字保持。本月v18.3.5标题仍L835；本次中断/新目录准备/新启动文档记录为changelog/2026-12.md L990–1042，含事前计划、实际行号与Diff。 / Synchronize the complete canonical latest five while preserving the index prefix. Record the interruption, preparation and new launch under the existing version header with plans, exact lines and diffs. (local)

关键Diff / Key diff:

```diff
-Latest: RUN5 session28549 running at13:08:35
+Latest: RUN5 tool exit143; interruption cause/task/possession unknown
+Latest: RUN6 detached supervisor232296 -> launcher232329 -> host232345
+RUN6 snapshot13:19:23.598949+08:00: running; ended_at=null; exit_code=null
+RUN6 launch receipt started_at=2026-12-02T13:17:35.856180+08:00
```

- [eval] [docs] [完成/验证] 报告、月志和Latest5均UTF-8读回且fence成对；Latest5五段对canonical逐项相等、前55行逐字相等；git diff --check -- CHANGELOG.md changelog/2026-12.md docs/forge/LABUTOPIA_POUR_STIR_20261202.md通过。本次只写三份文档，不native/postprocess、不重跑Adapter测试、不改run输入/source/receipt、不commit/push；当前无本批新commit hash。 / UTF-8, fence, canonical-body and exact-prefix read-back checks plus the scoped git whitespace check pass. This batch writes only the three documents, with no execution, test rerun, run/source/receipt edit or publication and no new commit hash. (local)


### 2026-12-02 13:23:25 RUN6终态后单次后处理计划 / One-time RUN6 post-processing plan after terminal notice

- [eval] [exp] [计划/等待终态] 主审13:22:31确认RUN6仍running、已约4m55s且phase-video持续写；此处仅记计划，必须等主审明确通知terminal后才按下列顺序各执行一次，不提前执行或新增原生运行。终态文件统一于实际结果齐备后整理，不写每分钟快照。 / The lead reports RUN6 still running at13:22:31 with phase video growing. Record this plan only and wait for the lead's explicit terminal notice before running each command once in order. Consolidate terminal documentation after actual results are available rather than producing minute-by-minute snapshots. (local)
- [eval] [exp] [计划/顺序] 对out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518依序执行extract_terminal_evidence.py、measure_phase_motion.py --source RUN6 --output RUN6/phase-motion-measurements.json、analyze_stir_feedback.py、compile_live_video.py；均用项目.venv/bin/python，不重跑测试。 / Run the four existing helpers sequentially with the project venv interpreter: terminal extraction, phase-motion measurement, stir analysis and final video compilation. Do not rerun tests. (local)
- [eval] [exp] [计划/真实回执与录像] 每项用普通subprocess执行，逐项将真实argv、Asia/Shanghai started_at/ended_at和returncode持久保存到RUN6/postprocessing-receipts.json，stdout/stderr分别留各脚本log；最终合辑按实际phase回执保留全部failed动作及既有双视角，无固定3/9片段假设。编码或脚本exit0不替代任务/工艺成功回执。 / Persist each subprocess's actual command, timestamps and return code with per-script output logs. Compile all actual phase footage, including failed actions, in receipt order while preserving the two views; encoding or script success remains separate from task/process success. (local)

待执行命令 / Commands awaiting explicit terminal notice:

```bash
.venv/bin/python out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/extract_terminal_evidence.py
.venv/bin/python out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/measure_phase_motion.py --source out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518 --output out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/phase-motion-measurements.json
.venv/bin/python out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/analyze_stir_feedback.py
.venv/bin/python out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/compile_live_video.py
```

- [chore] [chore] [计划/范围] 此时只追加本月志计划；不改source、run输入或现有launch receipt，不启动其他native，不测试、不commit/push。 / At this stage append only the monthly plan; change no source, run input or launch receipt and perform no additional native execution, testing or publication. (local)
