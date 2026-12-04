# Changelog

## 维护规则 / Maintenance Rules

修改前记录计划；完成后补充双语说明、行号、Diff、验证与 Git 信息。 / Log the plan, then record bilingual changes, lines, diffs, validation and Git information.

## Archive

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

## v18.3.4 (2026-12-02 08:30) - codex

### 小幅移近与完整搅拌续验计划 / Bounded placement and stir continuation plan

- [eval] [exp] [计划] 从未平移原场景开始，对玻璃棒和支架共同沿世界-X移动10/15/20厘米进行离线完整姿态IK，复用既有10个初值、真实Provider候选、关节限位和标定，不左右移动。按最小可行距离做原生三对象抓取资格与画面检查；必须保持器材在烧杯后方，原资产不改。 / Evaluate 10/15/20cm robotward translations of the original rack and rod, reuse existing starts and calibrated Provider geometry, then qualify and inspect the smallest feasible placement in the native simulator. Preserve the original assets and keep the apparatus behind the beaker. (local)
- [policy] [docs] [计划/归属] 通用Agent/Runtime仍负责子任务依赖、取消、结算与恢复；场景位移、抓取候选和碰撞属于Isaac Adapter。替换Adapter不改变调用方。离线证据仅是历史捕获上的数值诊断；原生Query和实际执行各使用新观测与准备。最小泄漏检查为现有Provider→TCP和public双端/internal单端测试。保留碰撞、持有状态和未知结果处理，不新增hash、gate或平行生命周期。 / Keep task semantics and lifecycle in the existing Agent/Runtime, with placement and geometry in the Adapter. Separate historical numerical evidence, fresh native qualification and execution receipts, and retain the existing failure handling without adding hashes, gates or competing owners. (local)
- [env] [fix] [计划] 仅在通过小位移资格后更新stir场景覆盖及其配置；不能把45cm结果用于新布局验收。通过后继续R05→R03→GLASS_ROD九阶段无液体仿真，逐阶段保留双视角录像、真实搅拌指标及归架/空手回执。失败则记录实际阶段和恢复边界。 / Update only the stir overlay and related configuration after bounded-placement qualification, then continue the nine-phase simulation with fresh evidence, dual-view footage and explicit failure or completion receipts. (local)
- [docs] [docs] [计划] 新out目录保存命令、版本、源差异、配置、seed与结果；完成后补精确行号、关键Diff、验证结果并同步CHANGELOG最新五版。提交只纳入本任务文件，保留工作树中无关robotwin20改动。 / Save rerunnable commands and results in a new output directory, then record exact changes and synchronize the latest five entries; leave unrelated robotwin20 work intact. (local)
- [eval] [exp] [计划/抽棒检查] 原USD棒底0.718586m、架顶0.905432m，现有lift_distance_m=0.06m仅把棒底升至0.778586m；检查15/20cm布局在6cm及约19/20cm竖直抬升后的完整姿态IK，并区分架整体上界与实际导孔几何。此为已知几何约束的离线诊断，不先改参数或豁免碰撞。 / Check vertical extraction reach at the existing 6cm lift and approximately 19/20cm lifts: the source rod bottom and rack top expose a concrete clearance question. Distinguish whole-rack bounds from actual guide geometry; do not change parameters or bypass collision checks before the result. (local)
- [policy] [fix] [计划/离架行程] 实际最高导板1938顶Z=.8264695787m，6cm抬升后杆底仍低47.884mm；12cm抬升后高12.1165mm，扣现有3mm碰撞余量余9.1165mm，15cm布局两个原生可用候选的12cm抬升数值解均通过。仅在Isaac Adapter增加私有source_lift_distances_m配置，将杆的最小抬升/下放接近/退回设为.12m；瓶仍.06m，不改通用Tool或阈值。prepare及实际place重规划共用该解析，保留全部碰撞/IK/恢复逻辑并补回归测试。 / Measured guide geometry proves the current lift leaves the rod threaded through the upper plate. Add an Adapter-private per-source minimum lift setting for the rod only, consistently covering acquisition, placement and placement replanning; retain bottle behavior and all existing qualification. (local)
- [eval] [exp] [完成/15cm资格] 原生Query进程退出0，08:43:41+08关闭；R05/R03/GLASS_ROD均qualification_available，杆候选2/6预抓18cm通过，0动作反馈/录像。全局观测897d7d6ac37349aea6ef7b3e07e67166.png人工核对架与杆位于杯后；此证据不冒称完整抽棒或搅拌通过。Isaac现有全套回归757 passed/3 skipped in124.35s，后续代码修改须重跑对应测试。 / The fresh 15cm Query and visual inspection pass, with no actions executed. Existing Adapter regression passes before the extraction change; complete motion remains unverified. (local)
- [policy] [fix] [计划/资格投影] 原生杆资格选中18cm预抓但无轴对称角，prepare目前将非空角度作为距离选择的共同条件，丢弃已验证距离并回退12cm。把候选/scene身份匹配与角度筛选分开：身份一致时独立采用已验证接近距离，仅非空角度筛选姿态；过期/无证据仍用既有默认和完整资格检查。补无轴对称杆18cm及旧scene回退回归，不改公共接口或搜索安全约束。 / The native rod probe selects an 18cm approach with no axial angle, but preparation currently discards its validated distance. Honor the distance independently for matching candidate/scene evidence, filter orientation only for a non-null angle, and test rod and stale-scene cases while retaining full route qualification. (local)
- [eval] [exp] [完成/实现主审历史] 离架修复后四文件483 passed/120.64s；18cm传递缺陷先由新测试复现2 failed/5 passed，修复后新旧定向31 passed/.99s。当时最终回归仍在进行；其后最终四文件489 passed/118.73s、全套787 passed/3 skipped/127.47s均exit0，详见本节最终源记录。主审确认source/config不再修改，新085543目录仅复制输入与分析脚本，未复制历史DB/动作/acceptance；复核15cm/无横移、杆12cm/瓶6cm及依赖/双视角参数后启动一次新任务。 / Preserve the implementation-review chronology: final regression was pending at that point and subsequently passed with 489 four-file tests and 787 Adapter tests, 3 skipped, both exit 0. The lead reviewed frozen source and fresh inputs before launching the new task. (local)

### 已完成实现与本轮纳入范围 / Completed implementation and files included in this revision

- [sense] [fix] [完成] Git HEAD仍为`325c750645fa41eca1d1206e4931c190ea0b1c1a`（`feature/planning-loop`）。12月1日v18.3.3计划中的杆近侧方向、10个周向候选、实际远端选择及internal selected-end接线此前未提交，本轮v18.3.4随实际Git差异一并纳入；没有改写v18.3.3历史记录。 / HEAD remains `325c7506` on the existing branch. The December 1 rod-direction, ten-candidate, actual-tip and internal selected-end fixes were not committed previously and are included with this revision's actual diff; the historical v18.3.3 entry is preserved. (local)
- [policy] [fix] [完成] Isaac Adapter私有`source_motion_config`按完整prim子树匹配源路径、选最长匹配并保留原全局配置；匹配杆时把最小lift设为`max(default, override)`，未匹配瓶子仍6cm。direct/staged acquire、prepare place及实际place漂移重规划共用解析，输入的非映射或无效正数由既有PhaseMotionError路径拒绝，全部IK/碰撞/恢复逻辑保留。 / Resolve Adapter-private source lift settings by the most specific prim subtree without mutating the global config. Apply the same minimum to direct/staged acquisition, placement preparation and drift replanning; unmatched bottles retain 6cm and existing qualification remains authoritative. (local)
- [policy] [fix] [完成] 候选/scene身份一致时，原生Query的18cm接近距离独立于`axial_symmetry_angle_rad`是否为空传递到prepare；非空角度仍筛选姿态，空角度保持无额外对称变体。旧scene或缺少记录回到既有默认12cm并完整资格检查。 / Carry the native-qualified 18cm distance independently of a null axial angle for matching candidate/scene evidence. Preserve orientation selection and the existing stale/missing-evidence default and route checks. (local)
- [env] [feat] [完成/输入] 将双瓶倾倒→玻璃棒搅拌→归架的任务指令及stir profile、motion、physics、scene、robot、station作为新增文件纳入。相对12月1日中止的45cm工作布局，今天改为原始布局上仅向世界-X移动15cm、无Y横移；杆与架保持支撑，仍在杯后。杆lift新增12cm，瓶6cm；radius9mm/depth40mm/CCW2圈/4s及既有摩擦、夹持、运动、相机参数保留。 / Add the previously untracked task and stir deployment files. Today's layout uses 15cm robotward translation from the original scene with no sideways shift, plus a rod-only 12cm lift; preserve the existing process, grasp, motion and camera settings. (local)
- [docs] [docs] [完成/09:50:13快照] 保留12月1日报告，并新增12月2日双语证据报告。新任务`task_ce8c38f67a484c58`于09:02:15.593053+08启动；2026-12-02 09:50:13+08只读持久化状态为executing、revisions=6，R05及三份闭合阶段反馈succeeded，R03 acquire succeeded、pour transport执行中，杆尚未执行。九阶段、搅拌与归架/empty结论仍pending。 / Preserve the historical report and record the 09:50:13 persisted snapshot: the task is executing with six revisions, R05 and its three closed phases succeeded, R03 acquisition succeeded and pour transport is executing, and the rod has not executed. Complete outcomes remain pending. (local)

### 文件变更详情 / Exact file ranges

下表路径均相对`examples/forge-adapters/isaacsim_lab/`；源/测试行号来自当前`git diff`的新文件侧实际`+`行，包含新增空行，删除/替换的关键旧内容见下方Diff。七个stir配置/任务文件当前均为untracked，Git将作为**新增完整文件**纳入；今天的小位移/抽棒delta另行说明，不能只把delta行冒充新增文件范围。 / Source/test ranges below are the actual added/replacement lines on the current side of Git diff, including inserted blank lines. All seven stir task/config files are untracked and enter Git as complete added files; today's layout/lift deltas are documented separately.

| 操作 / Type | 文件 / File | 实际范围 / Current ranges | 说明 / Change |
|---|---|---|---|
| 修改 / Modified | `src/isaacsim_lab/oracle_grasp_geometry.py` | L39, L47, L222–L227, L242–L243, L245–L256 | 近侧预抓；5周向角×2杆身fraction，接触位置与姿态同步 / Near-side approach and ten consistent surface poses |
| 修改 / Modified | `src/isaacsim_lab/visual_perception.py` | L756, L1174, L1316, L1344–L1349, L1360–L1362 | 真实tip远端与内部已选单端；公开双端及证据身份不变 / Actual tip and internal selected end, preserving public two-end identity checks |
| 修改 / Modified | `src/isaacsim_lab/phase_motion.py` | L15, L66–L80, L1523, L1537, L1584–L1591, L1730, L1735, L3237 | 源级lift、三个准备/重规划接点、无角度18cm传递 / Source lift and qualified approach-distance propagation |
| 修改 / Modified | `tests/test_oracle_grasp.py` | L199, L204, L207–L209, L219–L295 | 10候选/原首对、水平/倾斜杆、实际Provider→TCP几何 / Ten poses and real transform geometry |
| 修改 / Modified | `tests/test_visual_perception.py` | L1788, L1790, L1799, L1801–L1902 | 真实远tip到native probe；public单端拒绝及capture/ref/role失败 / End-to-probe chain and lineage failures |
| 修改 / Modified | `tests/test_phase_motion.py` | L30, L183–L303, L1108–L1152 | 源匹配/默认/非法值、direct/staged acquire、place/漂移拒绝及fresh/stale/missing距离 / Source lift integration and fresh/stale evidence |
| 新增 / Added | `configs/labutopia-r05-r03-stir-task.txt` | **L1–L123** | 三个语义子任务、逐项fresh准备、九阶段和双视角要求 / Semantic task and actual receipt requirements |
| 新增 / Added | `configs/labutopia-ridgebase-stir-motion.json` | **L1–L115** | 完整运动输入；今日L81–L83加入杆12cm最小lift / Complete motion input with today's rod override |
| 新增 / Added | `configs/labutopia-ridgebase-stir-physics.json` | **L1–L74** | 沿用实测60N驱动、原摩擦/凸包与静态架碰撞设置 / Existing drive, friction and collision settings |
| 新增 / Added | `configs/labutopia-ridgebase-stir-robot.usda` | **L1–L24** | 既有elevated robot相对层及腕部相机 / Existing relative elevated layer and wrist camera |
| 新增 / Added | `configs/labutopia-ridgebase-stir-scene.usda` | **L1–L23** | 原scene相对sublayer；今日L13/L19–L20仅15cm共同平移/槽心 / Original relative scene sublayer and bounded translation |
| 新增 / Added | `configs/labutopia-ridgebase-stir-station.yaml` | **L1–L95** | 完整station；今日L62架中心[.08,0] / Complete station with bounded rack placement |
| 新增 / Added | `configs/labutopia-ridgebase-stir.json` | **L1–L34** | 完整stir profile；今日L14 revision为15cm-v18-3-4 / Complete profile and scene revision |

仓库根目录文档新增范围：`docs/forge/LABUTOPIA_POUR_STIR_20261201.md` **L1–L200**（此前未提交的历史报告）、`docs/forge/LABUTOPIA_POUR_STIR_20261202.md` **L1–L317**（本次新增续验报告，含中途快照、10:03失败终态与离线结果）。 / Repository-root document additions include the uncommitted December 1 record and the current continuation report, including the timestamped interim state, with the full ranges above.

### 关键代码Diff / Key before-and-after changes

#### 杆Provider：近侧与十个真实表面姿态 / Rod Provider: near-side ten-pose generation

`oracle_grasp_geometry.py`：原两fraction单径向方向→5个有限周向方向，每角仍使用(.30,.70)；0角前两索引保持在首位。每个新候选继续进入原资格检查。 / Replace one radial approach with five bounded angles and two shaft fractions each, keeping the zero-angle pair first and retaining normal qualification.

```diff
+_ROD_APPROACH_ANGLES = (0., -np.pi / 8, np.pi / 8, -np.pi / 4, np.pi / 4)
 approach = _approach_perpendicular_to_axis(
-    _horizontal_toward_base(points.mean(0), base_xy), axis)
+    -_horizontal_toward_base(points.mean(0), base_xy), axis)
-rotation = _provider_rotation(approach, axis)
-return [{"position_world_m": first + segment * fraction + approach * radius,
-         "rotation_world": rotation} for fraction in _ROD_SHAFT_FRACTIONS]
+candidates = []
+for angle in _ROD_APPROACH_ANGLES:
+    radial_approach = (approach if angle == 0. else
+                       Rotation.from_rotvec(axis * angle).apply(approach))
+    rotation = _provider_rotation(radial_approach, axis)
+    for fraction in _ROD_SHAFT_FRACTIONS:
+        candidates.append({
+            "position_world_m": first + segment * fraction + radial_approach * radius,
+            "rotation_world": rotation,
+        })
+return candidates
```

#### 工作端与内部解析 / Working-end and internal resolution

`visual_perception.py`：远端比较与执行的真实tip统一；仅内部已选工作端流程接受一端+杯口，公开Query仍要求endpoint_a、endpoint_b+杯口；capture/entity/ref/kind/role检查保留。 / Use the execution tip consistently and allow one selected endpoint only on the internal path, retaining public and lineage requirements.

```diff
-ends = [(ref, np.asarray(feature.get("origin_world"), dtype=float)) for ref, feature in endpoints]
+ends = [(ref, np.asarray(feature.get("tip_world"), dtype=float)) for ref, feature in endpoints]
-validation = self.validate_selection(feature_request)
+validation = self.validate_selection(feature_request, working_end_selected=process_type == "stir")
-def validate_selection(self, request):
+def validate_selection(self, request, *, working_end_selected=False):
+    # In the existing stir branch:
+    endpoint_count = 1 if working_end_selected else 2
+    expected_roles = {"endpoint_a", "endpoint_b"}
+    valid_roles = len(roles) == 1 and roles <= expected_roles if working_end_selected else roles == expected_roles
```

#### 源级最小抬升与prepare/execute共用 / Shared source-specific minimum lift

`phase_motion.py`新增私有解析，原`self.config`不会被改写；不匹配源返回原对象，匹配源保留更大的默认lift。 / Add a private resolver that preserves the original config and cannot reduce the existing minimum lift.

```diff
+from collections.abc import Mapping
+
+def source_motion_config(config, source):
+    distances = config.get("source_lift_distances_m", {})
+    if not isinstance(distances, Mapping):
+        raise PhaseMotionError("invalid_motion_configuration", "source_lift_distances_m must be a mapping")
+    matches = [root for root in distances if prim_path_is_within(source, root)]
+    if not matches:
+        return config
+    root = max(matches, key=lambda value: len(str(value).rstrip("/")))
+    distance = distances[root]
+    if (isinstance(distance, bool) or not isinstance(distance, (int, float))
+            or not math.isfinite(distance) or distance <= 0.):
+        raise PhaseMotionError("invalid_motion_configuration", "source lift distance must be finite and positive")
+    return {**config, "lift_distance_m": max(config["lift_distance_m"], distance)}
+
+# prepare resolves the actual tool/entity source once:
+motion_config = source_motion_config(self.config, source)
-waypoints = place_waypoints(np.asarray(original_return), tcp_from_object, self.config)
+waypoints = place_waypoints(np.asarray(original_return), tcp_from_object, motion_config)
-# direct/staged acquire route builders receive self.config
+# both direct/staged acquire route builders receive motion_config
-waypoints = place_waypoints(supported_pose, relation, self.config)
+waypoints = place_waypoints(supported_pose, relation, source_motion_config(self.config, source))
```

#### 无轴对称角时保留已验证距离 / Preserve qualified distance without an axial angle

`phase_motion.py`原条件同时要求同scene和非空angle，使有效18cm杆资格被丢弃。修复后同scene时独立选择距离，角度只控制姿态过滤。 / A non-null angle previously controlled both orientation and distance selection; distance now survives independently for matching scene evidence.

```diff
 if (selection is not None
-        and selection.get("scene_revision") == arguments.get("scene_revision")
-        and selection.get("axial_symmetry_angle_rad") is not None):
-    variants = tuple(variant for variant in variants
-                     if variant[0] is not None
-                     and abs(variant[0] - selection["axial_symmetry_angle_rad"]) <= 1e-9
-                     ) or (variants[0],)
+        and selection.get("scene_revision") == arguments.get("scene_revision")):
+    if selection.get("axial_symmetry_angle_rad") is not None:
+        variants = tuple(variant for variant in variants
+                         if variant[0] is not None
+                         and abs(variant[0] - selection["axial_symmetry_angle_rad"]) <= 1e-9
+                         ) or (variants[0],)
+    else:
+        variants = (variants[0],)
     staging_corridors = tuple(corridor for corridor in staging_corridors
                               if abs(corridor[0] - selection["approach_distance_m"]) <= 1e-9
                               ) or (staging_corridors[0],)
```

#### 新增配置的今日差异 / Today's delta inside complete new deployment files

Git修改前：七个stir文件均未受版本控制；Git修改后：完整L1–LN见上表。以下仅摘录实际新增文件内的今日关键值。 / Before Git inclusion these files were absent from the tracked tree; the complete added ranges are listed above. These are selected current values, not the full-file diff.

```diff
+# configs/labutopia-ridgebase-stir-motion.json L80-L83
+"lift_distance_m": 0.06,
+"source_lift_distances_m": {
+  "/World/OperationArea/GlassRod": 0.12
+},
+# configs/labutopia-ridgebase-stir-scene.usda L13, L19-L20
+double3 xformOp:translate = (0.07295000000000001, 4.373317788497353, -0.04597087026563729)
+double3 xformOp:translate = (0.07454531858469671, 4.4459205426257995, 0.17418194232682904)
+custom double2 lab:storage_slot_center_xy = (0.06125000000000003, -0.07928)
+# configs/labutopia-ridgebase-stir-station.yaml L62
+position_xy: [0.08, 0.0]
+# configs/labutopia-ridgebase-stir.json L14
+"scene_revision": "labutopia-tabletop-stir-15cm-v18-3-4",
```

最高导板顶Z=.8264695787381482m、杆底=.7185860775106985m；6cm提升仍低47.883501mm，12cm提升高12.116499mm，扣原3mm碰撞余量余9.116499mm。原架整体AABB顶含相邻试管，不能替代导孔几何；端点IK、短接近Query与完整抽棒动作仍分别记证据。 / Guide geometry supports the rod-only lift setting; endpoint IK, short approach and complete extraction retain distinct evidence scopes.

#### 回归测试关键断言 / Key regression assertions

```diff
-assert len(candidates) == 2
+assert len(candidates) == 10
+# New source-config tests preserve the original default and object:
+assert resolved["lift_distance_m"] == pytest.approx(.12)
+assert original["lift_distance_m"] == pytest.approx(.06)
+# New direct/staged preselection cases: fresh .18, stale/missing .12:
+assert route["acquire_approach_distance_m"] == pytest.approx(distance)
+assert "acquire_axial_symmetry_angle_rad" not in route
+# Actual far-end execution geometry reaches the native probe:
+assert tip == pytest.approx([.3, 0., 0.])
+assert np.linalg.norm(tip - target["grasp_frame"]["position_m"]) == pytest.approx(.21)
+# Capture/ref/role mismatch still blocks the native call:
+assert result["failure_code"] == "grasp_approach_target_unavailable"
+assert calls == []
```

### 最终离线测试与真实执行边界 / Final offline regression and live boundary

- [eval] [exp] [完成/最终源] 证据目录`out/labutopia-quality-20261202/v18.3.4-extraction-fix-085000/`：`requested-after-preselection-fix.log`为**489 passed in118.73s、exit0**；`adapter-full-suite.log`为**787 passed,3 skipped in127.47s、exit0**。`commands.json`保存实际命令，`verification-results.json`记录各轮结果/精确范围，`source-and-tests.diff`保存修复差异。 / Final-source four-file and complete Adapter regressions pass, with commands, outputs and implementation diff retained in the named directory. (local)
- [eval] [exp] [完成/失败保留] 原四文件483 passed/120.64s发生在最后接近距离修复前；抽棒前全套757 passed/3 skipped/124.35s也是历史源。新测试先复现fresh杆direct/staged都错误取12cm（2 failed/5 passed），修复后定向31 passed/321 deselected/.99s，最后再得489及787/3。首次新增fixture姿态超假臂限位及None角度字段断言错误的日志均保留，不将这些失败记成通过。 / Retain source chronology and failed drafts separately: the fresh-distance defect is reproduced before repair, and final results supersede the earlier regression scopes. (local)

从仓库根目录复验的实际命令如下；本次日志编辑不执行新测试。 / Recorded rerun commands from the repository root; this documentation edit runs no tests.

```bash
cd /home/yanxu/PhyAgentOS-forge
export PYTHONPATH=/home/yanxu/PhyAgentOS-forge:/home/yanxu/PhyAgentOS-forge/examples/forge-adapters/robotwin20/src:/home/yanxu/PhyAgentOS-forge/examples/forge-adapters/scene-understanding-http/src:/home/yanxu/PhyAgentOS-forge/examples/forge-adapters/isaacsim_lab/src:/home/yanxu/PhyAgentOS-forge/examples/forge-skills/pick-place-workflow/src
.venv/bin/python -m pytest examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py examples/forge-adapters/isaacsim_lab/tests/test_oracle_grasp.py examples/forge-adapters/isaacsim_lab/tests/test_visual_perception.py examples/forge-adapters/isaacsim_lab/tests/test_profile.py -q
# recorded: 489 passed in 118.73s; exit 0
.venv/bin/python -m pytest examples/forge-adapters/isaacsim_lab/tests -q
# recorded: 787 passed, 3 skipped in 127.47s; exit 0
```

- [eval] [exp] [运行中/09:50:13非最终结论] 新完整目录`out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543`由主审于09:02:15.593053+08:00启动，launcher4146978/host4146979/worker4147094；`launch-receipt.json`保留回执。2026-12-02 09:50:13+08:00持久化快照：`task_ce8c38f67a484c58`executing、revisions=6；R05复合及acquire/pour/place闭合反馈成功，R03 acquire成功、pour transport执行中，GLASS_ROD尚未执行。源/输入运行期间不改，结算和恢复归既有Runtime；玻璃棒三阶段、完整九阶段、最终empty与全部双视角视频/解码仍pending。 / At 09:50:13 the persisted task is executing with six revisions: R05 and its three closed phases succeeded, R03 acquisition succeeded with pour transport executing, and the rod is unexecuted. Existing Runtime owns settlement and recovery. Rod execution, terminal task/empty state and complete dual-view video validation remain pending. (local)
- [chore] [chore] [待提交/实际失败] 实现、测试与native失败终态已记录并同步Latest5；完整任务failed、杆holding、未搅拌/归架。当前无本轮commit hash，最终执行结论及当前分支提交/推送由主审后续负责；不纳入无关robotwin20改动。 / Implementation, tests and actual failed native outcome are recorded and Latest5 synchronized. The task failed with the rod held and no stirring/return; no revision commit exists yet. The lead owns subsequent publication, excluding unrelated robotwin20 work. (local)

### 09:50:13中途状态文件更新 / Interim documentation update

- [docs] [docs] [完成] 仅更新`docs/forge/LABUTOPIA_POUR_STIR_20261202.md`与本v18.3.4区段：按现有Git差异整理精确源/测试行号及完整新增配置范围，补最终787 passed/3 skipped/127.47s/exit0的已有证据，记录2026-12-02 09:50:13+08:00持久化任务快照与用户已见的15cm无Y偏移/仍在杯后场景图；完整结果继续pending。 / Updated only the continuation report and this version section with exact source/config ranges, existing final regression evidence, the timestamped persisted-task snapshot and the already displayed bounded-placement image. Complete outcomes remain pending. (local)
- [docs] [docs] [完成/运行保护] 运行中的source/config/run inputs均未改，未启动仿真、未发动作、未重跑测试、未改CHANGELOG、未commit/push；已私下向主审说明metadata准备期pending字段的来源，最终收尾等实际终态回执。 / Running source/config/inputs remain untouched. No simulation, motion, tests, Latest5 update or publication was performed; preparation-time metadata projections were reported privately to the lead for terminal reconciliation. (local)
- [docs] [docs] [完成/精确范围] 报告本次文档更新位于L5、L7、L39、L75、L77、L95、L97、L131、L135–L149、L175、L186–L188、L229、L231–L251；修改前为启动阶段描述及不完整范围，修改后为明确时间快照、完整源/配置范围、最终测试链接/命令与待闭合项目。月志仅改本v18.3.4段，原有历史版本保持原文。 / Report edits replace launch-stage wording and incomplete ranges with timestamped persisted state, complete implementation ranges, final test links/commands and pending outcomes. Earlier monthly versions remain unchanged. (local)

### 最近五版同步计划 / Latest-five synchronization plan

- [docs] [docs] [完成] 仅修改CHANGELOG最近五版与本v18.3.4段：完整同步December的v18.3.4/v18.3.3/v18.3.2及November part5的v18.3.1（2026-11-30 21:24）/v18.3.0，保留维护规则、全部Archive链接及各历史版本原文；December同号跨月收尾不替代November主版本。 / Synchronized only Latest5 and this version section from the canonical December and November archives, preserving maintenance rules, archive links and historical text. The December cross-month closeout does not replace the full November v18.3.1 entry. (local)
- [eval] [exp] [完成] 追加2026-12-02 09:57:32+08:00新快照并保留09:50历史：R03 pour反馈succeeded、进入place preparation，R05 completed/empty，fulltask executing，videos=6/feedback=5；完整九阶段与杆动作仍pending。补实际范围和五版一致性/UTF-8/围栏/空白验证。 / Appended the 09:57:32 snapshot while retaining the earlier state, recorded exact ranges and verified archive consistency and Markdown encoding/structure; complete motion remains pending. (local)
- [chore] [chore] [完成/范围] source/config/run inputs/metadata和报告未改，未启动仿真、未发动作、未跑测试、未commit/push，未预填Git结果；最终执行结论由主审后续回执补齐。 / Source, configuration, run inputs, metadata and the report remain unchanged. No simulation, motion, tests or publication was performed; actual terminal receipts remain with the lead. (local)

### 09:57:32快照与索引同步结果 / Snapshot and Latest5 synchronization

- [eval] [exp] [运行中/09:57:32快照] 主审提供2026-12-02 09:57:32+08:00实际状态：R05 completed且empty；R03 pour闭合反馈succeeded，当前stage为place preparation；fulltask仍executing，已有6段video、5份feedback。保留09:50:13快照为历史；杆抓取/搅拌/归架、完整九阶段终态、最终empty及全部视频合成/解码仍pending。 / At 09:57:32, the lead reports R05 completed with an empty hand, R03 pour feedback succeeded and placement preparation active, the full task still executing, six videos and five feedback records. Retain the 09:50 snapshot; rod execution and complete terminal/video outcomes remain pending. (local)
- [docs] [docs] [完成/精确范围] 本次`CHANGELOG.md`替换最近五版L56–L877，L1–L55维护规则/全部Archive原样保留；`changelog/2026-12.md`仅本v18.3.4段L614、L621–L633更新，标题仍L412。报告保持L1–L251原文，本次未改。 / Latest5 is replaced at L56–L877 while L1–L55 stays unchanged; only this monthly version section is updated at L614 and L621–L633. The report remains unchanged. (local)
- [docs] [docs] [完成/Diff] 修改前索引为.3/.2/.1/.0/v18.2.2且.3不完整；修改后为.4/.3/.2/.1/.0完整canonical记录。.4使用当前月志末段，.3/.2来自December，.1/.0来自November part5；未改历史版本文字，仅规范块间空行。 / Replace the old ordering and incomplete .3 copy with five complete canonical version blocks, using the current monthly .4, December .3/.2 and November .1/.0; historical text is unchanged apart from block separator whitespace. (local)
- [docs] [docs] [完成/同步验证] 五个版本块逐字比对一致（仅忽略分隔块的末尾换行），维护/Archive前缀与月志历史前缀及November原文均保持，UTF-8读取、Markdown围栏配对、行尾空白与限定文件`git diff --check`通过；未把中途执行当作实验完成，未填写本轮Git hash。 / All five blocks match their archives apart from separator newlines. Preserved prefixes and November text, UTF-8, paired fences, whitespace and scoped diff checks pass. Interim execution remains pending and no revision hash is invented. (local)

### 10:03失败运行证据收尾计划 / Failed-run evidence closeout plan

- [eval] [exp] [完成] 完整085543运行于2026-12-02 10:03:06.403704+08失败、launcher于10:03:10.346288退出1；读取已有terminal-summary/phase-evidence与原始反馈，离线运行既有motion measurement、stir feedback与全七段视频合成工具，保存实际命令/exit、帧数/PTS/完整解码、manifest及首末图。两瓶六阶段成功与杆抓取失败分开记录，无stir不冒称通过。 / Read existing terminal evidence and run the established offline measurement, stir analysis and seven-segment video tools, preserving commands, exit codes, frame/PTS/decode evidence, manifest and preview endpoints. Distinguish six successful bottle phases from failed rod acquisition and absent stirring. (local)
- [docs] [docs] [完成] 更新续验报告置顶为fulltask failed、杆仍holding、未stir/未归架，并记录payload_collision实体与returned_to_safe_pose/observation_ready=false；保留15cm布局及历史快照。仅修正metadata过期结果projection，保留真实输入/source provenance；补精确范围、关键文档Diff并同步CHANGELOG当前.4，历史版本原文保持。 / Record the failed task and held rod, collision evidence and incomplete process; preserve the 15cm scene and historical snapshots. Correct stale metadata projections without changing inputs or source provenance, then synchronize only the current Latest5 version block. (local)
- [chore] [chore] [完成/范围] 不启动仿真、不发动作、不重放/重试holding状态、不跑新测试、不碰source/config、不commit/push；碰撞原因诊断及任何后续修复由主审负责，不预填修复结论或实验完成。 / Perform no simulation, motion, replay, tests, source/config edits or publication. The lead owns collision diagnosis and subsequent decisions; no repair or experiment success is assumed. (local)

### 抽棒零动作几何重播计划 / No-motion extraction geometry replay plan

- [eval] [exp] [计划] 以已关闭失败run的close阶段历史数值姿态进行零动作原生几何重播，逐一比较world-Z、实测棒轴与抓取anchor附近扶正后抬升三条路径；沿用15cm场景、PhysX几何、IK、碰撞margin及接触规则，保存每条资格结果、失败位置、几何诊断与耗时；不发动作、不step、不移动USD物件。新诊断stage不经过物理settling，与原run实测及动态抓持漂移分开记录。 (local)
- [eval] [exp] [planned] Replay the closed failed run's historical close-state values without motion, comparing world-Z extraction, measured-shaft extraction and anchor-centered alignment followed by lifting. Preserve the 15cm layout, PhysX geometry, IK, collision margin and contact rules; retain qualification results, failure locations, diagnostics and timings. Issue no actions or physics steps and move no USD objects. Distinguish the unstepped diagnostic stage from measured execution and dynamic grip drift. (local)

### 10:03失败终态与离线收尾 / Failed terminal result and offline closeout

- [eval] [exp] [完成/终态] 2026-12-02 10:03:06.403704+08:00任务failed，launcher于10:03:10.346288退出1，三PID均已关闭。R05/R03各acquire/pour/place六阶段succeeded并empty；GLASS_ROD acquire在支架group_07/_______1943发生payload_collision、最终holding，returned_to_safe_pose=false、observation_ready=false，未stir/未rod place。11份revision仅1份除initial外计入预算，三项Action各1次；terminal-summary与phase-evidence保留原始真实结果，不称实验完成。 / The task failed with exit 1 and all processes closed. Six bottle phases succeeded and ended empty; rod acquisition collided with rack element1943 and remained held without safe-pose return or observation readiness. No stirring or rod placement occurred; eleven revisions include one additional counted revision and one Action per subtask. (local)
- [eval] [exp] [完成/七段实测] 既有measure_phase_motion.py离线exit0，七阶段完整保存phase-motion-measurements.json；双瓶六阶段161.916675s、48.499518rad、24个近停顿，失败杆acquire另计17.083334s、3.884205rad、3个近停顿。近停顿含必要保持，失败段不冒充完整搅拌周期。 / Offline measurement exits0 and retains all seven phases: six bottle phases total161.916675s/48.499518rad/24near-stops, with failed rod acquisition separately17.083334s/3.884205rad/3near-stops. Required holds are included. (local)
- [eval] [exp] [完成/完整失败录像] compile_live_video.py exit0，七段源片全部匹配回执并合成10747帧、179.116667s、2560×960/60fps；PTS packet_count10747、最大误差3.333333467026023e-7s，完整解码exit0。manifest明确status/task_status=failed、holding、无stir/rod place，validation passed仅视频；保留原计划文件名并加明确failed显示标题，live-first/last-frame.png供主审查看。 / All seven clips including failure are compiled and fully decoded, with complete frame/PTS evidence. The manifest distinguishes failed task status from passed video validation and labels absent stirring/return; the original filename and both endpoint images remain. (local)
- [eval] [exp] [完成/无搅拌与命令] postprocess-command-receipts.json保留真实argv/cwd/起迄/log/exit：measure0、video0、首次stir1（基础解释器缺loguru）；stir-analysis-rerun-receipt.json记录项目.venv重跑exit0，两次均保留并合并引用。stir-analysis原status=pending且phases=[]表示stir未执行/无closed反馈，不是任务运行中或成功。 / Preserve both stir-analysis attempts: the base interpreter failed with missing loguru, then the project venv exited0 with no closed stir phase. Raw analyzer pending means absent stirring, while task status is terminal failed. (local)
- [docs] [docs] [完成/投影] metadata仅把过期Not launched/tests pending改为failed/holding及既有489/787测试证据，补terminal与postprocess结果；原始输入、source provenance、反馈、acceptance、DB和launch receipt不改。报告置顶failed，保留15cm布局和09:50历史，补七段实测/完整失败视频/两次分析回执；未预填碰撞修复结论。 / Correct only stale outcome/test projections, preserving all actual inputs and source/runtime evidence. The report leads with failed/held/no-stir and records measurements, failed video and both analysis attempts without claiming a repair. (local)
- [docs] [docs] [完成/范围Diff] 报告由L1–L251扩至L1–L317：L5/L7置顶失败，L39/L75/L77与L209/L211/L225/L229/L231同步终态，L249/L251改为历史，L253–L317新增失败、测量、视频及投影；此前启动中/pending不是当前结论。月志本.4更新L454/L614/L637–L639并追加L645–L654，保留主审L641–L644零动作诊断计划原文；CHANGELOG当前.4随本月段同步，Latest5总范围L56–L898，其余四版原文不变。 / Replace stale current-state wording with terminal failure and append actual evidence. Preserve the lead-added no-motion diagnosis plan and synchronize only the current index block; historical version text remains intact. (local)
- [chore] [chore] [完成/验证边界] UTF-8/围栏/相对证据链接、JSON结果投影、五版canonical一致性及限定文档diffcheck已核对；本次无新测试、仿真、动作、holding重试、source/config修改或commit/push。零动作诊断由主审另行管理，不将计划视为已执行或修复成功。 / Verify encoding, Markdown/evidence links, outcome JSON and canonical index copies. This closeout runs no tests, simulation, motion, held-state retry or publication and does not modify source/config. Separate diagnostic plans do not imply execution or repair success. (local)

### 10:54抽棒实测扶正修复计划 / Measured extraction alignment repair plan

- [eval] [exp] [完成/仅静态证据] 读取`out/labutopia-quality-20261202/v18.3.4-rod-extraction-replay-103355/replay-results.json`：world-Z路径在第13次碰撞查询被拒绝，实测棒轴路径在第11次被拒绝，均为支架`group_07/_______1943`的payload_collision；抓取高度shaft-centerline anchor附近扶正后再沿world-Z抬12cm的路径共620次查询，qualify及原stage_continuous retime均通过，终点杆底高于最高导板约11.893mm。该replay未发Action、world_steps=0、场景未settle，且未重播约2.848mm动态抓持漂移；不能作为fresh准备、动态抓取成功或完整实验完成的证据。 / The historical native replay rejects world-Z and measured-shaft extraction at collision queries13 and11 against rack element1943. Shaft-centerline alignment around the grasp-height anchor followed by a12cm world-Z lift passes qualification and the existing stage-continuous retiming over620 queries, ending about11.893mm above the upper guide. No Action or physics step occurs, the scene is unsettled and measured dynamic grip drift is not replayed; this is static mechanism evidence only. (local)
- [policy] [fix] [计划/范围] 仅修改Isaac Adapter的`examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py`及其`examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py`：对axial source，在grasp_check通过、进入lift时，以last-close实测TCP/杆关系和抓取高度shaft-centerline anchor生成扶正加source-specific lift路径；完整qualify及原retime通过后才采用该路径，任一资格拒绝均不得执行lift。保留碰撞、接触、关节限位、margin与已批准的15cm无Y偏移场景配置；非axial源行为保持。 / Change only the Isaac Adapter motion implementation and its regression tests. At lift entry after a successful grasp check, derive the axial payload alignment and source-specific lift from the measured last-close TCP/payload relation and grasp-height centerline anchor. Adopt the route only after full qualification and existing retiming; rejection prevents lift execution. Retain all collision/contact/joint-limit/margin checks, the approved15cm layout without Y displacement, and non-axial behavior. (local)
- [policy] [fix] [计划/实测与判定] 保存lift-entry实测关系、anchor、候选路径及资格/计时readiness证据；成功收尾用实际采用的requalified路径终点核对到位，不能继续比较旧预备lift终点。该修复针对已发生的夹持后倾斜与旧lift几何不一致，不新增hash、schema、冻结contract或重复门禁。 / Record the lift-entry measurement, anchor, candidate route and qualification/timing readiness. Judge successful completion against the endpoint of the route actually requalified and executed rather than the superseded preparation endpoint. Address the observed post-grasp tilt and stale lift geometry using existing mechanisms without new hashes, schemas, frozen contracts or duplicate gates. (local)
- [policy] [refactor] [计划/架构边界] 通用任务语义、domain port与Tool合同不变；实测几何、anchor扶正、路径资格和计时归Isaac Adapter。Runtime仍独占生命周期、settlement、cancel和recovery；freshness边界为同一acquire Action内lift-entry的last-close实测，观测—候选—准备—执行反馈证据链连续。替换Adapter不要求调用方改动；最小抽象泄漏检查核对无generic模块依赖或公共输入变化。 / Preserve generic task semantics, domain ports and Tool contracts. Measured geometry, anchor alignment, qualification and retiming belong to the Isaac Adapter; Runtime remains the sole lifecycle, settlement, cancellation and recovery owner. Freshness is the same acquire Action's last-close measurement at lift entry, retaining the observation-to-feedback evidence chain. Verify no generic dependency or public-input change is required to replace the Adapter. (local)
- [eval] [exp] [计划/分层验证] 回归覆盖anchor保持、source-specific lift、真实acquire执行路径接入、资格拒绝无lift、非axial不变及新终点收尾判定，先运行离线定向与Adapter测试；经主审复核后用fresh感知→prepare→acquire→prepare_held(place)→place单棒原生验证，再运行R05→R03→玻璃棒搅拌归架完整流程，分别记录contract/provider/native证据。若单棒资格或动作失败，保留明确失败阶段、holding/empty及回执，不伪造先前倾倒或跳过检查；完整实测前不宣称修复或实验完成。 / Test anchor preservation, per-source lift, integration through the actual acquire execution path, no lift after qualification rejection, unchanged non-axial behavior and completion against the new endpoint. Run focused offline and Adapter regressions first, then a reviewed fresh-perception standalone acquire/held-place native validation, followed by the complete two-pour/stir/return workflow. Distinguish contract, provider and native evidence; preserve failed-phase and possession receipts without fabricated pours or bypassed checks. (local)

### 10:59单棒原生验证脚本计划 / Standalone rod validation harness plan

- [eval] [exp] [计划] 在唯一新目录`out/labutopia-quality-20261202/v18.3.4-rod-align-acquire-place-105929/`准备一次性harness、可选prepare-only模式、command.sh、metadata与外层launcher。复制当前7项stir配置/任务输入及既有感知依赖到本run，绝对化原资产引用；保持已批准15cm无Y偏移、棒架仍在杯后，以及原机器人、镜头、物理/碰撞阈值不变，不改production/config。 / Prepare a one-run harness, optional preparation-only mode, command, metadata and outer launcher under a new unique output directory. Copy the current seven stir configuration/task inputs and existing perception dependencies, resolving asset references without changing the approved15cm layout, robot, cameras or physics/collision thresholds. Production source and configuration remain untouched. (local)
- [policy] [fix] [计划/现有所有权] 仅复用现有Coordinator通用接口注册本次真实task/revision/node并取得可信intent；用本次fresh感知和真实process-feature准备，经Runtime prepare→acquire→fresh held preparation(place)→place，不经过mixture builder，不捏造两次倾倒或过去已完成任务，不使用旧run持有引用，不建立新lifecycle、scheduler、settlement或recovery owner。若现有接口不能注册所需上下文，明确回报阻塞。 / Register a real fresh task/revision/node and trusted intent through existing generic Coordinator interfaces. Reuse fresh perception, process-feature preparation and the Runtime prepare/acquire/fresh-held-place chain. Do not use the mixture builder, fabricate completed pours, reuse held references from an earlier run or introduce another lifecycle/settlement owner; report any ownership limitation explicitly. (local)
- [eval] [exp] [计划/回执与停止] 仅在真实known holding且fresh观测通过后准备place；任何failed、unknown或资格不可用即停止后续动作并保留原回执及holding/empty状态。沿原Runtime记录全部阶段feedback及全局+腕部双视角源录像；成功需原rack slot归位、release/retreat及empty。launcher在实际执行时保存真实argv/cwd/env、PID、起迄、exit回执；prepare-only结果与运动成功分开。当前只静态编译/审查脚本，不启动native或Action、不commit/push，待主审复核离线修复后启动。 / Prepare placement only after known holding and fresh observation. Stop subsequent actions on failure, unknown outcome or unavailable qualification and retain raw receipts and possession facts. Preserve all phase feedback and both camera views; success requires original-slot return, release, retreat and an empty hand. The launcher records actual process provenance and terminal status when run. This preparation performs static checks only and launches no native simulation or Action. (local)
- [eval] [exp] [计划调整/正常完整单棒] 主审明确撤销只acquire-place验证，改为独立Provider整合验证：单一`SubtaskSpec(operation=stir)`完整acquire→stir→place，经既有`compose_subtask_plan`、Coordinator.create_task、AgentComposedDispatch.prepare_selection/persist_planning_selection与Coordinator.start_action调用公开`manipulation.execute_subtask`；task/revision/node、intent及Action record均由正常现有路径建立，不手工append/finish，不扩展relocate。仍不使用lab mixture builder、不伪造倾倒、不称完整混合实验；后续正式完整流程另验。目录名保留上述一次性目录以便追踪，metadata明确实际三阶段范围。 / The lead replaces the acquire/place-only proposal with a complete standalone stir Provider integration validation. Compose one stir subtask and use the normal generic Coordinator/dispatch/public subtask Action path for acquisition, stirring and return. Existing components create all task, planning, intent and execution identities; no manual execution-record mutation or relocate extension is used. This is neither a mixture-builder task nor proof of the complete two-pour experiment. Keep the planned directory name for traceability and state the actual three-phase scope in metadata. (local)

### 11:17恢复正式完整流程计划 / Resume the existing complete workflow

- [eval] [exp] [计划调整/未执行单棒] 主审决定停止尚未建档、尚未启动的standalone harness；上述105929目录、脚本与metadata均未创建，也未发Action。改用既有正式agent_host launcher复制到新的唯一run目录，直接验证R05倾倒归位→R03倾倒归位→玻璃棒抓取、搅拌、归架完整九阶段。任务与结算仍由既有Agent/Coordinator/Runtime管理，不新增generic接口、lifecycle或调度器。 / The lead stops the standalone harness before any directory, script, metadata or Action has been created. Prepare a fresh copy of the existing production agent_host launcher for the complete nine-phase two-pour/stir/return workflow. Existing Agent, Coordinator and Runtime continue to own tasks and settlement; no new generic API, lifecycle or scheduler is introduced. (local)
- [env] [tune] [计划/输入保持] 新run复制当前七项stir任务/配置及原感知依赖，只解析既有引用；沿用15cm world−X、无Y位移、棒架仍在烧杯后方的已批准布局，机器人、双视角相机、物理/碰撞阈值及接触检查不变。bounded执行代理准备launcher副本并作静态检查，主审复核后启动；运行期间不再修改source/config/run输入。 / Copy the seven current stir task/configuration inputs and existing perception dependencies, resolving their references only. Preserve the approved15cm world−X displacement without Y shift, rod/rack behind the beaker, and existing robot, dual cameras, physics, collision thresholds and contact checks. The bounded executor prepares and statically checks the copied launcher for lead review and launch; source/configuration/run inputs remain unchanged during execution. (local)
- [eval] [exp] [完成/离线回归] 主审回报新helper source的全Adapter命令为`PYTHONPATH=.:examples/forge-adapters/isaacsim_lab/src:examples/forge-skills/pick-place-workflow/src:examples/forge-adapters/robotwin20/src .venv/bin/python -m pytest examples/forge-adapters/isaacsim_lab/tests -q`，exit0，795 passed、3 skipped，125.28s。该结果替代仅针对早先source的787/3作为当前修复的回归证据，早先历史结果保留；离线测试不等同native动作成功。 / The lead reports the full Adapter suite against the repaired helper source: the recorded command exits0 with795 passed and3 skipped in125.28s. This is the current repair's regression evidence; preserve earlier787/3 results as historical source-specific evidence. Offline tests do not establish native motion success. (local)
- [eval] [exp] [完成/几何parity] 主审回报production helper的六个waypoint与先前native静态重播通过的第三条路径最大元素差为1.11e−16、stage一致、lift=[0,0,0.12]；唯一hold末点为production0.6s、诊断0s，几何一致。该结果支持进入新鲜完整实测，仍不证明动态夹持、搅拌、归架或最终empty已成功。 / The lead reports six production-helper waypoints matching the successful third static replay route to a maximum element difference of1.11e−16, with matching stages and a[0,0,0.12]lift. Only the final hold differs:0.6s in production versus0s in diagnosis. Geometric parity supports fresh full execution; dynamic grip, stirring, return and final empty possession remain unverified. (local)
- [eval] [exp] [计划/实测收尾] 保存新run的真实argv/cwd/env、PID、开始/终止时间、exit、task终态、各阶段原始feedback与全局+腕部全部源录像；按既有工具测量和完整解码。若任何阶段failed或unknown，保留明确失败阶段与holding/empty，不追加未授权绕过或伪造成功。归架需实际原slot、release、retreat及empty证据；完整结果出来前不称实验完成。 / Preserve actual command/process/time/exit provenance, terminal task state, raw phase feedback and all global/wrist videos, then use established measurement and full-decode tools. On failure or unknown outcome, retain the exact phase and possession state without bypasses or fabricated success. Return acceptance requires actual original-slot, release, retreat and empty-hand evidence; complete results remain pending until measured. (local)

### 抽棒修复报告补全计划 / Extraction-repair reporting plan

- [docs] [docs] [完成] 仅补`docs/forge/LABUTOPIA_POUR_STIR_20261202.md`，保留旧085543 run失败置顶及原始历史结果；记录三路零动作native比较、production helper浮点parity与末点hold差异、8/360/795项实际测试、当前新增source/test精确行号及关键前后Diff。按父审已完成的source/tests review记录无Blocker/Major，并区分contract、Provider、静态native和动态执行证据；首轮bitwise比较失败与后续atol=1e−12通过均保留。当前不启动模拟、不改source/config、不commit，Latest5等正式run闭合后统一同步。 / Extend only the continuation report, retaining the failed085543 run at the top and all historical outcomes. Record the three no-motion native routes, helper floating-point parity and hold difference, actual8/360/795-test evidence, exact new source/test ranges and key before/after code. Record the lead's completed source/test review with no Blocker/Major findings and separate contract, Provider, static-native and dynamic evidence. Preserve both the failed bitwise comparison and the subsequent atol=1e−12 comparison. Defer Latest5 synchronization until the complete run closes; launch no simulation or publication and change no source/configuration. (local)

### 抽棒修复报告补全结果 / Extraction-repair report update

- [docs] [docs] [完成/范围Diff] 报告从L1–L317扩至L1–L437：L40–L41追加静态重播/parity证据目录，L139/L142刷新当前source/test精确差异范围，L175把787/3明确归为扶正修复前历史；L321–L437新增三路原生比较、helper实现/关键真实Diff、parity与8/360/795测试及分层review。修改前报告停于旧失败run收尾，修改后新增已完成修复证据、保留旧failed/holding置顶，修复后动态执行待真实回执。 / Extend the report from317 to437lines. Add static/parity directories, update current source/test ranges and identify787/3 as the pre-alignment regression. New Sections16–18 contain native route comparison, actual implementation diff, parity, test results and layered review. Retain the failed/held run at the top; repaired dynamic execution awaits actual receipts. (local)
- [docs] [docs] [完成/证据精度] 三路中第一路准确标注为沿用原准备world-Z lift终点（nominal grasp frame的lift终点加fresh实测relation）；记录13/11次碰撞拒绝与620次扶正路线资格/原计时通过。首轮bitwise exit1、float64最大差1.11e−16、atol1e−12通过、production末点0.6s/诊断0s均保留；2.847980mm动态漂移未重播、历史下一命令静态not_reproduced集中说明。 / Label the first route as reusing the original prepared world-Z lift target with the fresh measured relation. Preserve both rejected paths, the qualified620-check alignment route, failed bitwise and passed numerical comparisons, and the real hold difference. State the unreplayed dynamic drift and unreproduced historical next-command point together. (local)
- [docs] [docs] [完成/测试与验收] 8 passed/1.30s及360 passed/122.80s来自执行代理工具终态回执，795 passed/3 skipped/125.28s来自主审session9047工具终态、无重定向log；未为取log重跑。主审已阅source/tests并给出无Blocker/Major；报告按contract/Provider/静态native/动态执行分别记录范围。 / Attribute8/360-test results to the executor's terminal tool receipts and795/3 to the lead's session9047 terminal receipt without redirected output. Run no tests merely to create logs. Attribute the no-Blocker/Major review to the lead and distinguish each evidence layer's scope. (local)
- [docs] [docs] [完成/验证与边界] 报告UTF-8无replacement字符、Markdown围栏配对、全部相对证据链接存在、限定两文档diffcheck通过，旧failed置顶保留；未改source/config/旧run、未启动仿真或Action、未commit/push，CHANGELOG最近五版按主审要求留待正式run闭合后统一同步。 / Verify UTF-8, paired fences, all relative evidence links and scoped diff checks while retaining the failed-run heading. Change no source/configuration/old run and launch no simulation, motion or publication; defer Latest5 synchronization until the formal run closes. (local)

### 11:32正式完整run启动记录计划 / Complete-run launch recording plan

- [eval] [exp] [完成] 读回已运行的112835 run之metadata与/proc，只补真实launch-receipt及running投影，记录主审工具session43685、实际argv/cwd/运行相关env与PID/开始时间；追加本月志与续验报告的新run已启动、终态pending记录，保留085543失败原文，Latest5待真实终态后统一同步。 / Read the running112835 run metadata and /proc, then record actual launch provenance and the running projection. Append the observed launch and pending outcome to this monthly log and continuation report; preserve the085543 failure and defer Latest5 synchronization until the real terminal receipt. (local)

### 11:32正式完整run启动记录 / Complete-run launch record

- [eval] [exp] [完成/真实启动] 唯一新run为`out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835`；主审工具session43685实际运行`.venv/bin/python -u out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/launch.py`。/proc确认launcher108115→host108116→worker108549，worker argv及PPID由/proc实读，host metadata开始时间`2026-12-02T11:29:41.135869+08:00`，host.log首行11:29:44.657；launch-receipt保存真实argv/cwd/运行相关env及tick-resolution开始时间，status=running，终态pending。 / The lead's single actual launch in tool session43685 is confirmed against /proc and launcher metadata. Preserve actual command, working directory, relevant environment, process lineage and start times; running is an interim state. (local)
- [env] [tune] [完成/副本] 17项输入只替换本run路径；profile/command/直接USD引用存在、六个既有Python编译通过，15cm无Y偏移及全部参数保持。source-changes.diff L1–L931保存当前HEAD325c7506加三source/三tests差异；metadata由输入keys重建，未复制旧结果/状态。旧run实际四项postprocess helpers均已包含并记录依赖。 / Copy17 inputs with run-path substitution only, validate references and compile all six scripts. Preserve the approved layout and all parameters, record the current scoped source diff and rebuild metadata from inputs. Include all four postprocessors and their dependencies. (local)
- [docs] [docs] [完成/范围Diff] 仅在续验报告L5–L8插入最新pending与前次结果标识，并追加报告`docs/forge/LABUTOPIA_POUR_STIR_20261202.md:L443–L471`的新第19节及父审已展示检查的11:30全局RGB（97e6472c8b524b9983f268954e9ff95c.png）；修改前止于修复parity与后续运行计划，修改后保存已启动回执与pending终态。新建`launch-receipt.json:L1–L121`与`metadata.json:L1–L243`；metadata只把`status: prepared→running`并追加receipt/PID/观察时间，原scope及输入参数保留；`launch-receipt.json`为新文件。保留085543 failed置顶；Latest5待主审真实终态后同步。 / Append Section19 with observed launch provenance and pending outcomes. Update only the current run's status projection and provenance links, retaining its preparation scope and inputs. Preserve the earlier failed result and defer Latest5 until terminal evidence. (local)
- [chore] [chore] [完成/边界] 本记录代理只读正在运行的进程，未再次launch、未发Action、未改source/config或任何执行输入，未预填ended/exit、未commit/push；父审继续独占物理动作监控及终态验收。 / The recording executor reads live processes without another launch, Action, source/config/input change, invented termination or publication. The lead retains motion monitoring and terminal acceptance. (local)

- [docs] [docs] [完成/读回验证] 本次新增月志L689–L701与报告L5–L8/L443–L471、run metadata L1–L243及launch-receipt L1–L121已读回：UTF-8、围栏、行尾空白、报告全部相对证据链接及限定文档git diff --check通过；真实worker PPID=host108116，旧failed原文完整，ended/exit仍未填写。 / Read back this launch record and verify encoding, fences, whitespace, relative evidence links and scoped diff checks. Confirm the worker's actual host parent, preserve the complete previous failure and leave termination/exit fields pending. (local)

### 2026-12-02 11:58:34 玻璃棒独立修复与续验计划 / Standalone glass-rod repair and continuation plan (Asia/Shanghai, UTC+8)

- [policy] [fix] [计划/诊断] 父审已定位：QuerySemanticPlanBuilder._validate_mixture_sequence把独立stir/搅拌任务误判为必须包含两次倾倒的混合序列，导致玻璃棒调试被迫重跑R05/R03。 / The lead diagnosed that QuerySemanticPlanBuilder._validate_mixture_sequence applies the two-pour mixture requirement to standalone stirring, forcing rod debugging to repeat R05/R03. (local)
- [policy] [fix] [计划/最小语义修复] 仅当len(specs)==1、唯一operation==stir且task_description不含mix、mixture或混合时，允许独立建立单一搅拌任务；其余既有混合序列完整性检查全部保持，包括显式mix/mixture/混合描述配single stir仍拒绝。 / Permit standalone creation only when len(specs)==1, its sole operation is stir, and task_description contains none of mix, mixture or 混合. Preserve every other mixture-sequence integrity check, including rejection of explicit mixture descriptions with a single stir. (local)
- [policy] [fix] [计划/影响文件] 后续预期修改semantic_task_creation.py与test_semantic_task_creation.py，新增labutopia-glass-rod-stir-task.txt作为单棒semantic任务入口；当前只追加本月志，待实现后补真实文件路径、精确代码行号和前后Diff。 / Planned implementation changes semantic_task_creation.py and test_semantic_task_creation.py and adds labutopia-glass-rod-stir-task.txt as the standalone semantic-task entry. This step appends only the monthly log; actual paths, code ranges and before/after diffs will be recorded after implementation. (local)
- [policy] [refactor] [计划/调用与证据] 单棒仍经既有AgentLoop/Coordinator/Runtime完成fresh observe→understand→feature→grasp→prepare→acquire→stir→place，使用本次真实qualified引用、准备和执行回执；不捏造引用或已完成倾倒，不使用legacy stir_cycle，不另建调度器或生命周期。 / Use the existing AgentLoop/Coordinator/Runtime path for fresh observation, understanding, features, grasping, preparation, acquisition, stirring and placement, with actual qualified references and receipts. Fabricated references, claimed prior bottle completion, legacy stir_cycle and parallel lifecycle/scheduling paths remain excluded. (local)
- [policy] [refactor] [计划/架构归属] 任务组合语义属于generic workflow builder；几何、实测扶正与抽棒属于Isaac Adapter。持有、取消、结算、恢复继续由原Runtime/Coordinator所有；替换Provider无需改变调用方任务合同。freshness沿既有新观测、候选、准备与执行反馈链，由对应动作的真实证据维持。 / The generic workflow builder owns task-composition semantics; the Isaac Adapter owns geometry, measured alignment and extraction. Existing Runtime/Coordinator retain possession, cancellation, settlement and recovery. Provider substitution leaves caller contracts unchanged, and existing observation-to-execution evidence maintains freshness. (local)
- [eval] [exp] [计划/最小反例验证] 使用同步和异步的真实builder生成单一stir任务，覆盖上述允许条件；显式mix加single stir仍须拒绝，并保持其余混合序列回归。最小反例直接暴露generic组合语义误绑两次倾倒，无需原生重放两瓶来证明建图。 / Exercise standalone stir generation through the real synchronous and asynchronous builders, retain rejection of explicit mix plus a single stir and preserve existing mixture regressions. These counterexamples expose the composition error directly without native bottle replay for graph creation. (local)
- [env] [tune] [计划/运行隔离] 112835 run目前仍由父审监控执行，本步不重启、不修改其输入或既有run；后续单棒续验沿用已批准world−X 15cm、无Y偏移、棒架仍杯后布局，全部物理、碰撞、接触和运动安全阈值保持。 / The lead continues monitoring run112835. This step neither restarts it nor changes its inputs or prior runs. Standalone continuation retains the approved15cm world−X displacement without Y shift, the rack behind the beaker, and all physics, collision, contact and motion-safety thresholds. (local)
- [eval] [exp] [计划/验证与发布记录] 既有抽棒修复source的795 passed、3 skipped为已执行离线证据，本步不为日志重跑测试；新语义改动完成后再记录相应真实验证。后续获准提交时补真实git commit hash，不预填；当前不commit/push、不启动仿真或Action，动态单棒成功待实际回执。 / The extraction repair already has recorded offline evidence of795 passed and3 skipped; this log-only step reruns no tests. Record actual validation after the semantic change, and an actual git commit hash when a later commit is authorized. This step performs no commit, push, simulation or Action; dynamic standalone success awaits real receipts. (local)

### 2026-12-02 12:04:59 玻璃棒独立语义任务修复结果 / Standalone glass-rod semantic-task implementation

- [policy] [fix] [完成/边界] generic QuerySemanticPlanBuilder._validate_mixture_sequence最前端增加唯一窄例外：单一stir且task_description.casefold()不含mix/mixture/混合时返回；docstring说明独立搅拌不是multi-reagent mixture。原mixture_requested之后的判定与所有错误检查逐字保持，Provider几何和Runtime所有权不变，未新增hash、schema或gate。 / Add only the prescribed standalone-stir exception at the generic builder's sequence validator. Document its distinction from a multi-reagent mixture and retain every subsequent check verbatim, with unchanged Provider geometry and Runtime ownership. (local)
- [policy] [fix] [完成/精确范围] 修改examples/forge-skills/pick-place-workflow/src/pick_place_workflow/semantic_task_creation.py L133–L144；新增examples/forge-skills/pick-place-workflow/tests/test_semantic_task_creation.py L203–L276；新增examples/forge-adapters/isaacsim_lab/configs/labutopia-glass-rod-stir-task.txt L1–L55。 / The source change is L133–L144, added true-builder tests are L203–L276, and the new standalone task configuration is L1–L55 in the listed files. (local)
- [eval] [exp] [完成/真builder测试] 新增12项参数化用例直接调用同步/异步build，经既有可替换_mixture_query端口绑定测试观测和候选：英文stir、简中搅拌、繁中攪拌均生成原五准备/动作节点加verify，唯一Action为stir；Query绑定source/destination、candidate/observation、参数和semantic_intent保持。英文MiX/MiXtUrE与中文混合配single stir均拒绝，既有五项invalid-mixture用例全部保留。 / Twelve cases call real sync/async builders through the existing replaceable Query fixture. Three-language standalone requests retain six nodes, one stir Action, query bindings, parameters and intent. Explicit mixtures still reject a single stir; all existing invalid-mixture cases remain. (local)
- [env] [feat] [完成/单棒入口] 新task只含stir_glass_rod、depends_on=[]，description为“单独抓取GLASS_ROD，在BEAKER搅拌后返回原架位”。JSON读回与旧入口stir请求逐项比较，除去除pour_r03依赖外，sensor/labels/参数/semantic_intent完全一致；fresh证据、原Runtime取消/恢复、原架位、release/retreat/empty及双视角video_overlay=false要求保留。仅新增入口，15cm场景和全部安全阈值保持。 / The new entry contains only stir_glass_rod without dependencies. JSON matches the original stir request except removal of its pour_r03 dependency. Fresh evidence, existing Runtime handling, original-slot return, release/retreat, empty possession and both cameras without overlays remain; scene and safety settings are unchanged. (local)
- [eval] [exp] [完成/原码复现] source修改前首轮6 failed/6 passed/22 deselected，3.94s，exit1（工具session80821）：4项为英文/简中同步异步被两次pour规则拒绝，另2项是本次测试误写destination opaque前缀。仅修正断言为既有destination://投影后，原source确认4 failed/8 passed/22 deselected，3.52s，exit1（session13337）；繁中原来已通过，六项explicit-mixture拒绝均通过。两次结果保留，不把测试断言错误归因production。 / The first original-source run contained four actual failures and two incorrect test prefix assertions. After correcting only those assertions, the original source reproduces four failures with eight passes. Traditional Chinese already passes, as do explicit-mixture rejections. Preserve both attempts and their distinct causes. (local)
- [eval] [exp] [完成/相关回归] 下列三文件pytest只执行一次，工具session33081终态exit0，98 passed in5.40s；test_subtask_executor涵盖stir direction投影与缺失pour参数在动作前拒绝。既有Isaac抽棒source的795 passed/3 skipped保留原证据范围，本次未重跑Adapter/native。 / The single three-file regression run exits0 with98 passed in5.40s, including stir-direction and missing-pour-parameter contracts. Preserve the previous795/3 Isaac evidence as source-specific history; run no Adapter or native suite here. (local)

原码复现命令 / Original-source reproduction command:

```bash
env PYTHONPATH=.:examples/forge-skills/pick-place-workflow/src .venv/bin/python -m pytest examples/forge-skills/pick-place-workflow/tests/test_semantic_task_creation.py -k standalone_stir -q --tb=short
# First: 6 failed, 6 passed, 22 deselected in 3.94s; exit 1
# Corrected assertion, production still original: 4 failed, 8 passed, 22 deselected in 3.52s; exit 1
```

修复后一次相关验证 / One post-fix related regression run:

```bash
env PYTHONPATH=.:examples/forge-skills/pick-place-workflow/src .venv/bin/python -m pytest examples/forge-skills/pick-place-workflow/tests/test_semantic_task_creation.py examples/forge-skills/pick-place-workflow/tests/test_agent_planning.py examples/forge-skills/pick-place-workflow/tests/test_subtask_executor.py -q
# 98 passed in 5.40s; exit 0
```

#### 关键Diff / Key diff

文件 / File: examples/forge-skills/pick-place-workflow/src/pick_place_workflow/semantic_task_creation.py L133–L144

```diff
+        Standalone stirring is not a multi-reagent mixture.
-        When a stir obligation is present, require two distinct observed pour
+        When a mixture is requested, require two distinct observed pour
+        if (
+            len(specs) == 1
+            and specs[0].operation == "stir"
+            and not any(token in task_description.casefold() for token in ("mix", "mixture", "混合"))
+        ):
+            return
         mixture_requested = any(token in task_description.casefold() for token in ("mix", "mixture", "stir", "混合", "搅拌"))
```

测试前 / Before tests: standalone缺少真builder接受/explicit-mixture单stir拒绝的同步异步覆盖。测试后 / After tests: L203–L276增加12项请求级用例，检查六节点图、唯一stir、Query绑定及保留参数；不直接调用private validator或以手造SubtaskSpec替代build。

新入口关键内容 / New entry excerpt (labutopia-glass-rod-stir-task.txt L4/L10–L30):

```json
{
  "task_description": "单独抓取GLASS_ROD，在BEAKER搅拌后返回原架位",
  "semantic_subtasks": [{
    "subtask_id": "stir_glass_rod", "operation": "stir", "depends_on": [],
    "parameters": {"radius_m": 0.009, "depth_m": 0.04, "turns": 2.0, "duration_s": 4.0, "direction": "ccw"}
  }]
}
```

- [docs] [docs] [完成/读回与范围] 新task JSON与原stir语义比对、validator剩余代码保持、UTF-8/围栏/空白及四文件diffcheck通过。本次只改上述source、tests、新task及追加本月志。父审继续监控112835；未启动仿真/Action，未修改既有run或source diff snapshot，未改CHANGELOG/报告，未commit/push，提交hash待真实提交后记录。 / Task JSON comparison, preserved validator tail, encoding, fences, whitespace and scoped diff checks pass. Changes are confined to the four authorized files. The lead monitors112835; this executor performs no simulation, Action, prior-run/snapshot, index/report or publication change. Record a hash after an actual later commit. (local)

### 2026-12-02 12:06:47 独立搅拌修复文档与索引同步计划 / Standalone-stir repair documentation and index plan

- [docs] [docs] [完成] 仅更新续验报告、本v18.3.4月志与CHANGELOG最近五版：记录独立stir误判、窄例外、source/tests/newtask精确行号、真实复现与98项no-motion验证，区分先前795/3 Adapter证据及待完成动态rod。以只读DB/闭合feedback记录112835唯一任务实际快照，保留历史及pending终态；最近五版使用December .4/.3/.2与November part5主.1（2026-11-30 21:24）/.0，原规则/Archive前缀保持。 / Update only the report, current monthly section and Latest5 with the standalone-stir fix, exact source ranges, actual reproduction and offline tests. Read the running task and closed feedback without actions, retain historical and pending results, and synchronize the five complete canonical versions while preserving rules and archive links. (local)

### 2026-12-02 12:09:32 独立搅拌修复文档与索引结果 / Standalone-stir documentation and index result

- [docs] [docs] [完成/报告与Diff] 报告docs/forge/LABUTOPIA_POUR_STIR_20261202.md L5刷新为“实作与离线验证完成，动态rod待回执”，L452去除重复worker PID；新增L473–L546第20–21节，记录generic窄例外、source L133–L144/tests L203–L276/newtask L1–L55、关键Diff、原码两次真实输出与98项命令/终态。修改前止于启动快照，修改后加入修复离线验收与当前只读快照，旧085543 failed和历史原文保持。 / Update current-state wording, remove a duplicate PID label and append the repair/test/runtime evidence with exact implementation ranges; preserve the earlier failed run and all historical outcomes. (local)
- [eval] [exp] [完成/证据边界] 父审source/test/task Diff review无Blocker/Major；先前795 passed/3 skipped属于Isaac Adapter抽棒source，本次98 passed/5.40s/exit0属于generic no-motion语义改动。原码session80821为6failed/6passed（4缺陷+2错误测试前缀断言），纠正断言且source未改的session13337为4failed/8passed；本次只引用既有终态，不重跑测试。 / Attribute review and both test scopes precisely, retain the initial test-assertion error and corrected original-source reproduction, and reuse terminal tool receipts without rerunning tests. (local)
- [eval] [exp] [完成/12:07:40快照] 2026-12-02T12:07:40.734384+08:00以mode=ro读取112835 DB：唯一task_d20fa877beb641f6 executing、terminal_at=null、6revision；R05 record/response succeeded且subtask_result completed/empty，三phase回执与闭合tail全succeeded；R03 record/response pending，rod尚无Action。照片仅布局证据，动态rod和完整任务结果pending。 / The timestamped read-only snapshot confirms completed/empty R05 with three successful closed phases, pending R03 and no rod Action; the task remains executing and terminal rod evidence remains pending. (local)
- [docs] [docs] [完成/Latest5范围] CHANGELOG.md L1–L55规则/Archive前缀逐byte保持，L56–L1025完整同步December v18.3.4/v18.3.3/v18.3.2和November part5 v18.3.1（2026-11-30 21:24）/v18.3.0；未采用December同号.1跨月收尾替换November主记录。本月追加范围L770–L781，计划标记已完成；五版与canonical逐块一致，仅统一块间末尾换行。 / Preserve the exact rules/archive prefix and synchronize the complete five canonical versions from their correct months, retaining the November main .1 record and byte-equivalent block contents apart from separator newlines. (local)
- [docs] [docs] [完成/验证与待提交] UTF-8、全部相对引用、Markdown围栏、行尾空白、三文件限定git diff --check及Latest5逐块读回通过。本次待父审提交范围仅报告、月志与CHANGELOG三档；配套已review实现为semantic_task_creation.py、test_semantic_task_creation.py与labutopia-glass-rod-stir-task.txt。未改source/config/out、未发Action/native、未commit/push；实际git hash待父审提交后记录。 / Verify encoding, all relative links, fences, whitespace, scoped diff checks and canonical block equality. This documentation step stages or publishes nothing and changes no source, configuration or run data; the lead owns the later implementation commit and its actual hash. (local)

### 2026-12-02 12:13:59 实作Git回执补录计划 / Implementation Git receipt plan

- [chore] [docs] [完成] 仅向本v18.3.4月志与续验报告追加父审已完成的真实implementation commit/push、分支及时间回执，并同步Latest5当前canonical条目；保留原run/source provenance和历史记录，明确原生112835仍executing、动态实验未完成。本批保留working-tree文档，由父审取得终态后统一receipt commit，本代理不commit/push、动作或扩测。 / Append the lead’s actual implementation commit/push receipt and synchronize the current canonical entry. Preserve run/source provenance and history, distinguish the still-running native experiment from implementation completion, and leave these documentation changes for the lead’s later receipt commit. This executor performs no publication, motion or additional tests. (local)

### 2026-12-02 12:18:00 实作Git回执补录结果 / Implementation Git receipt result

- [chore] [docs] [完成/Git] 实现commit为f5eec1dc984e4280dd6d5ffdb5813c3d2f5b665c，message为“v18.3.4: [policy] 修复玻璃棒实测抽离并支持独立搅拌任务”，本地git show已核对commit时间2026-12-02T12:12:09+08:00和当前branch feature/planning-loop。父审实际push工具session81000终态exit0；2026-12-02 12:12:51（Asia/Shanghai）的实际git ls-remote核对origin/feature/planning-loop与HEAD均为该完整hash。本次引用父审真实回执，未重放push或远端核对。 / Record the actual implementation commit, locally checked metadata and current branch. The lead’s push session81000 ended with exit0, and the lead’s timestamped remote comparison matched the full commit. Reuse those receipts without replaying publication or the remote check. (f5eec1d)
- [docs] [docs] [完成/报告与Diff] docs/forge/LABUTOPIA_POUR_STIR_20261202.md新增L547–L565第22节；修改前第21节止于12:07:40只读运行快照，修改后追加已完成implementation commit/push的完整hash、message、commit时间、branch、push session/exit及远端一致时间，不改历史原文。本月仅将L785本次计划标记由[计划]改为[完成]，追加L786–L793回执结果。 / Append Section22 with actual implementation publication receipts and preserve prior report content. Complete only this new monthly plan and append its result with precise ranges. (local)
- [docs] [docs] [完成/Latest5范围] CHANGELOG.md L1–L55规则与Archive前缀逐byte保持；L56–L1037完整同步December v18.3.4/v18.3.3/v18.3.2及November part5 v18.3.1（2026-11-30 21:24）/v18.3.0，与canonical逐块一致，仅统一块间末尾换行。 / Preserve the exact rules/archive prefix and synchronize all five complete canonical version blocks from their correct monthly sources. (local)
- [eval] [exp] [完成/证据边界] 已推送的是实现和离线验证记录；父审本次交接时112835原生仍executing，动态rod和完整实验成功pending。原run的325c750645fa41eca1d1206e4931c190ea0b1c1a加保存working diff的source provenance保持，本轮只改报告、月志与Latest5，不改source/config/out/run元数据、不发Action或启动native、不扩测、不commit/push；文件留待父审取得终态后统一receipt commit。 / Distinguish published implementation and offline evidence from the still-running native experiment. Preserve original run/source provenance and leave these three documentation changes in the working tree for the lead’s later terminal-receipt commit. (local)
- [docs] [docs] [完成/验证] 三文件UTF-8解码、无U+FFFD、Markdown围栏配对、行尾空白、相对引用、Latest5逐块canonical读回与限定git diff --check通过；未重复既有测试或push回执。 / Verify encoding, replacement-character absence, paired fences, whitespace, relative links, canonical block equality and the scoped diff check, without repeating tests or publication receipts. (local)

### 2026-12-02 12:26:15 终态提取任务状态修正计划 / Terminal-extraction task-status correction plan

- [eval] [fix] [完成] 仅修正out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/extract_terminal_evidence.py L86的summary.task_complete：AgentTask正式成功状态比较由succeeded改为completed；phase的succeeded语义保持。用精确Diff、读回与不执行代码的syntax检查验证，随后补全本批月志并同步Latest5正确canonical五版及原前55行。112835由父审继续监控；不启动仿真、不运行终态提取脚本、不改acceptance/DB/feedback、run输入或source snapshot、不重跑pytest、不改报告、不commit/push。 / Correct only the summary.task_complete comparison to the official AgentTask success status completed, preserving phase succeeded semantics. Verify the exact diff, readback and syntax without executing the script, then complete this monthly entry and synchronize the correct five canonical Latest5 blocks and original first55 lines. The lead monitors the existing run; this step changes no run evidence or inputs and performs no simulation, extraction, test rerun or publication. (local)

### 2026-12-02 12:27:13 终态提取任务状态修正结果 / Terminal-extraction task-status correction result

- [eval] [fix] [完成] 唯一代码修改为out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/extract_terminal_evidence.py L86，将summary.task_complete的task状态比较succeeded改为completed，对齐AgentTask正式成功状态；phase状态判断、acceptance、DB、feedback及原run输入/source snapshot保持。 / Change only the summary.task_complete task-status comparison on L86 to completed, the official AgentTask success state. Preserve phase semantics, acceptance, database, feedback, original run inputs and source snapshot. (local)

#### [修改 / Modified] out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/extract_terminal_evidence.py L86

**修改前 / Before:**
```python
               "task_status": task["status"], "task_complete": task["status"] == "succeeded", "terminal_at": task["terminal_at"],
```

**修改后 / After:**
```python
               "task_status": task["status"], "task_complete": task["status"] == "completed", "terminal_at": task["terminal_at"],
```

- [eval] [fix] [完成/验证] 实际工具exit0：修改前后均108行，逐行差异仅L86；精确替换后读回一致，ast.parse与compile(source,path,'exec')仅解析/编译通过，未执行脚本或生成结果、未重跑pytest。112835仍交父审监控，本次不启动仿真或发送Action。 / The actual tool exited0: the script retains108 lines with only L86 changed. Exact readback, AST parsing and compile-only syntax validation passed without executing the script, producing results or rerunning pytest. The lead continues monitoring112835; this step starts no simulation or Action. (local)
- [docs] [docs] [完成/范围与索引] 本批月志追加L794–L817，其中L797本批计划由[计划]改为[完成]。CHANGELOG.md完整Latest5范围L56–L1061，正确采用December .4/.3/.2与November part5主.1（2026-11-30 21:24）/.0，原L1–L55逐byte保持且canonical逐块一致；历史月志原文保持，续验报告未改。 / Append this monthly correction record, complete its own plan and synchronize the correct five canonical Latest5 blocks while preserving the original rules/archive prefix and earlier history. The continuation report is unchanged in this step. (local)
- [docs] [docs] [完成/文档验证与Git] UTF-8、无U+FFFD、Markdown围栏配对、行尾空白、相对链接及限定Diff检查通过；本批仅改提取脚本、月志、Latest5三文件。按父审要求不commit/push，留working tree；既有f5eec1dc实现提交不包含本批后处理修正，实际提交hash待父审后续记录。 / Encoding, replacement-character absence, paired fences, whitespace, relative links and scoped diff checks passed. Only the extractor, monthly log and Latest5 change in this step. Leave them in the working tree without committing or pushing; the earlier f5eec1dc implementation commit excludes this post-processing correction. (local)

### 2026-12-02 12:33:29 112835失败终态后处理计划 / Run112835 failed-terminal post-processing plan

- [eval] [exp] [完成] 父审已取得112835真实failed终态和launcher session43685在2026-12-02 12:32:37（Asia/Shanghai）查得的exit1；先保存launch receipt的真实terminal观察时间与进程现况，未知精确结束时刻标observed_at。依序实际执行本run的extract_terminal_evidence.py、measure_phase_motion.py --source RUN --output RUN/phase-motion-measurements.json、analyze_stir_feedback.py、compile_live_video.py，逐项保留argv、起迄、exit。 / The lead obtained the actual failed terminal state and launcher session43685 exit1, observed at2026-12-02 12:32:37 Asia/Shanghai. Record the terminal observation and current process states without inventing an exact end timestamp, then run the four specified post-processors in order and retain their actual commands, start/end times and exits. (local)
- [eval] [docs] [完成] 原feedback/DB/acceptance及source snapshot不改，不启动native；后处理bug回报Ambiguous由父审裁决。完成后给父审最终影片/截图路径，更新续验报告、本月v18.3.4与Latest5：R05/R03均completed/empty、rod acquire payload_collision、总7phase、holding且未stir/place，795/98仅离线证据。4.45776cm return_error不解释为纯Z抬升，实际位移以measure结果为准；本批不commit/push，新v18.3.5等待父审通知。 / Preserve original feedback, database, acceptance and source snapshot and launch no native run. Escalate post-processing bugs for the lead’s decision. Report final video/still paths and the actual seven-phase failure with both pours completed/empty, rod acquisition collision and final holding without stir/place. Keep offline tests separate from dynamic evidence and use measured displacement rather than treating return error as vertical lift. Leave publication and any new version to the lead. (local)

### 2026-12-02 12:43:03 112835失败终态后处理结果 / Run112835 failed-terminal post-processing result

- [eval] [exp] [完成/真实终态] task_d20fa877beb641f6在2026-12-02T04:31:48.661936Z（12:31:48.661936+08:00）终态failed；原acceptance与只读DB一致。R05/R03均completed/empty，rod acquire为payload_collision、holding，未stir/place，总7phase、三个Action各一次、11revision、故障注入0。795/3与98分别仅为旧Adapter与generic改动的离线证据。 / Close the actual failed task with matching persisted evidence, both pours completed/empty and rod acquisition collision with final holding and no stir/place. Preserve all seven phases and distinguish offline tests from native acceptance. (local)
- [eval] [docs] [完成/launch Diff] 本run launch-receipt.json L3由status=running改为exited，L87–L93由terminal_result=pending改为父审真实session43685/exit1与observed_at=2026-12-02T12:32:37+08:00；L127–L146新增实际进程检查和记录时间，12:35:00.409386+08:00的/proc中launcher108115、host108116、worker108549均不存在。精确process ended_at未知，未伪造；原启动时间、argv与325c7506加保存diff的provenance保持。 / Record the actual exit observation and absent original PIDs while preserving launch/source identity and distinguishing observation time from an unknown precise process-end time. (local)
- [eval] [exp] [完成/顺序执行回执] 新增本run postprocessing-receipts.json L1–L67与postprocess-01至04日志：extract 12:35:37.893234–12:35:37.958294、measure 12:35:37.958585–12:35:42.471524、analyze 12:35:42.471832–12:35:42.985752、compile 12:35:42.986042–12:38:04.468657（均2026-12-02 Asia/Shanghai），四项实际exit0，外层工具session60537亦exit0；完整argv、起迄和exit均保留。 / All four specified post-processors ran in order and reached actual exit0, with full commands, start/end times, logs and the outer tool terminal receipt retained. (local)
- [data] [exp] [完成/派生文件范围] 本run新增task-record-raw.json L1–L38248、controller-outcomes-raw.json L1–L16、task-events-raw.json L1–L30165、subtask-receipts-raw.json L1–L2762、lineage-action-summary.json L1–L854、recovery-timeline.json L1–L1616、terminal-summary.json L1–L213、phase-evidence.json L1–L1577、phase-motion-measurements.json L1–L710、stir-analysis.json/md各L1–L9。stir analysis为pending、0 stir_phases、No closed stir process phase was available，表示无stir回馈，任务仍是终态failed。 / Record exact generated artifact ranges. The analyzer’s pending status describes absent stir-process feedback and does not alter the failed task outcome. (local)
- [eval] [exp] [完成/实测边界] measure保留rod raw1277/递增1275样本；lift308个递增样本全部grasp/contact true，attachment peak=0.002979789022m，lift object Z首末0.8434266448020933→0.887848377227783m、ΔZ=44.421732426mm。return_error=44.577602040mm是不同指标，不作为纯Z抬升；rod整体TCP路径0.508251713m。 / Preserve increasing-time sample policy and measured lift-stage Z endpoints, separate from the return-error metric; no successful extraction is inferred. (local)
- [eval] [docs] [完成/影片] 新增本run live-motion.ffconcat L1–L15、live-video-manifest.json L1–L793、空的live-video-full-decode.log及合辑R05_R03_倾倒搅拌归架_全局与腕部.mp4、live-first-frame.png/live-last-frame.png。7 clips、10996frames、183.266666667s、2560×960/60fps/H264/yuv420p；packet=expected=10996，PTS误差3.333333467026023e-7s，完整decode exit0、validation passed，无新增文字/卡片/额外帧。父审目视末图仍holding在架孔，与失败回执一致。 / Preserve all seven original dual-view clips; frame/packet counts, timing and full decoding pass. The lead’s last-frame review confirms holding at the rack, not task completion. (local)
- [docs] [docs] [完成/报告、范围与Diff] docs/forge/LABUTOPIA_POUR_STIR_20261202.md L5由动态pending改为真实failed，新增L566–L639第23节完整终态、7phase表、实测、实际命令与影片链接，历史085543失败及此前快照保持。本批v18.3.4月志L818–L834，仅完成本批两条计划并在新v18.3.5 heading前插入结果；新版本原文保持。依父审并发协调，本批Latest5暂不重写，由父审新v18.3.5统一同步最新五版及原前55行。 / Replace the report’s pending headline with actual failure and append the terminal evidence. Insert only this .4 result before the lead’s new .5 heading; preserve that new section and leave the combined Latest5 update to the lead. (local)
- [docs] [docs] [完成/验证与Git] JSON派生结果可读、报告/月志UTF-8、围栏/链接/行尾空白与限定diff检查通过；保留原feedback/DB/acceptance及run输入/source snapshot，不开native、worker或GPU，不运行pytest，不改source、不commit/push。实际实现commit仍为既有f5eec1dc，本批后处理/文档尚未提交。 / Verify generated JSON and documentation while preserving all source evidence and inputs. This post-processing step starts no native process or tests, changes no source and leaves publication to the lead. (local)
