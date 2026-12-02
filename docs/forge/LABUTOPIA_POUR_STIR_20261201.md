# LabUtopia 双瓶倾倒、玻璃棒搅拌与归架 / Pour, stir and return

当前状态（2026-12-01 20:28）：旧184942在R05完整三阶段后以empty边界受控停止。后续193514因新架位挡住原π接近而绕行，主会话单次SIGINT后于20:24:30确认进程关闭；仅R05 acquire成功，仍holding，未归位松夹，九阶段未完成，DB原状态未改。居中布局三对象只读Query已关闭：R05原π/18cm恢复，R03可用，玻璃棒两候选因最终抓取姿态碰架被拒绝。居中完整任务尚未启动，生产冻结，等待主审处理该具体碰撞。

Current status: the first full run stopped after a released R05 cycle. The later run closed after acquisition with the bottle still held and its persisted unfinished state unchanged. A centered-layout Query restores the original R05 approach and qualifies R03 alternatives, but rejects both rod candidates for terminal-grasp rack collisions. No centered complete task has started; nine-phase success has not been established.

## 任务输入 / Task input

版本化指令：`examples/forge-adapters/isaacsim_lab/configs/labutopia-r05-r03-stir-task.txt` L1–L123。

| Order / Subtask | Operation | Source category / label | Destination | Explicit parameters |
|---|---|---|---|---|
| 1 / pour_r05 | pour | reagent_bottle / R05 | mixing_vessel / BEAKER | tilt_rad1.0; hold_s2.0 |
| 2 / pour_r03 | pour | reagent_bottle / R03 | same BEAKER | tilt_rad1.0; hold_s2.0; depends_on pour_r05 |
| 3 / stir_glass_rod | stir | stir_tool / GLASS_ROD | same BEAKER | radius_m0.009; depth_m0.04; turns2.0; duration_s4.0; directionccw; depends_on pour_r03 |

每项完整acquire/process/place，物体回到原支撑位置、松夹后撤；玻璃棒最后归架。每项按新观测重新准备，已完成动作保留。沿用单臂franka、现有能力发现/qualified references与任务节点选择。无液体实验只验证机械工艺，不测转移量或混合质量。

Each subtask includes acquisition, process and placement. The rod must return to its original support; completed actions remain preserved and later subtasks obtain fresh evidence. Existing cancellation, collision and uncertain-outcome handling remains authoritative.

## 原始来源与独立目录 / Original provenance and independent directories

- Original-run code: `325c750645fa41eca1d1206e4931c190ea0b1c1a`, branch `feature/planning-loop`. New preparation uses that HEAD plus the reviewed Adapter changes saved in `source-changes.diff`; no commit/push has occurred.
- Source: `out/labutopia-quality-20261201/v18.3.2-r05-r03-stationary-hold-165856`.
- Rod-only: `out/labutopia-quality-20261201/v18.3.3-stir-cycle-184942`.
- Full task: `out/labutopia-quality-20261201/v18.3.3-r05-r03-stir-184942`.

每目录从源复制11个启动/场景配置和3个收尾脚本。14项中10项字节一致；profile与station仅新路径变化；command仅新路径及明确任务指令，compile_live_video仅录像文件名变化。`configuration-changes.diff`保留具体差异，`preparation-review.json`保留归一比较。未复制DB、旧artifacts、PID或测试结论。

Both directories retain60/60N、0.02/0.2m/s、retain4mm and all source motion, physics and camera settings. The existing `--execution-timeout-s 3600` is a per-composite-subtask Action reconciliation budget; adding a third subtask does not require a new whole-host timer. Phase2700s, replans4, provider12retries/15s remain unchanged.

录像使用真实全局+固定腕部双窗，2560×960/60fps，无字幕或额外文字叠加、说明卡、片头/片尾；场景物体标签保留。收尾脚本按真实receipts动态枚举，失败/恢复动作不删除。完整录像目标名：`R05_R03_倾倒搅拌归架_全局与腕部.mp4`，尚未生成。

Metadata records the real code/config source, fresh-scene intent and pending execution. No new random seed or learned-policy checkpoint is introduced; LLM planning and simulation may vary across runs.

## 所有权与验证边界 / Ownership and evidence boundaries

| Question | Existing owner / evidence |
|---|---|
| 通用行为 / Generic behavior | Agent semantic subtasks describe dependencies, categories and process parameters. |
| Provider机制 / Provider mechanism | Isaac Adapter resolves measured tip/frame, IK, paths, contacts and camera recording. |
| 可替换性 / Substitutability | No new Tool/domain contract; another Provider consumes the same semantic requests. |
| Freshness | Existing capture→interpretation→measurement→candidate→preparation→feedback lineage, refreshed after world changes. |
| Lifecycle | Existing Runtime/Coordinator owns cancellation, settlement, recovery and budgets; unknown physical outcomes do not authorize direct retries. |
| 最小泄漏验证 / Smallest integration evidence | Existing stir/semantic tests plus the real selected-end Adapter chain; native short-approach qualification is separate from pending full execution. |

## 已执行离线验证 / Completed offline validation

以下命令使用源165856 metadata里的PYTHONPATH；完整可复制命令分别保存在单棒`focused-tests-command.txt`与完整任务`semantic-tests-command.txt`。

```bash
PYTHONPATH=/home/yanxu/PhyAgentOS-forge:/home/yanxu/PhyAgentOS-forge/examples/forge-adapters/robotwin20/src:/home/yanxu/PhyAgentOS-forge/examples/forge-adapters/scene-understanding-http/src:/home/yanxu/PhyAgentOS-forge/examples/forge-adapters/isaacsim_lab/src:/home/yanxu/PhyAgentOS-forge/examples/forge-skills/pick-place-workflow/src .venv/bin/python -m pytest examples/forge-adapters/isaacsim_lab/tests/test_agent_host.py examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py examples/forge-skills/pick-place-workflow/tests/test_subtask_executor.py examples/forge-skills/pick-place-workflow/tests/test_cycle_protocol.py -q -k 'stir or semantic or guidance'
# 26 passed, 363 deselected in3.00s
PYTHONPATH=<same above> .venv/bin/python -m pytest examples/forge-skills/pick-place-workflow/tests/test_semantic_task_creation.py -q
# 22 passed in4.18s
```

此外JSON解析、Python AST与既有SemanticSubtaskRequest类型验证通过。后者只验证单个请求，不能替代跨请求混合顺序验证。26项过滤测试未覆盖该规则，因此单棒拒绝后按主审批准补跑完整builder文件。未改变或降低已有连续同向圈数、时长及接触/碰撞要求。

These initial no-motion checks cover task contracts and fixtures. Subsequent Adapter regression and native Query evidence are recorded below; neither establishes a completed stirring action.

## 单棒建任务前拒绝 / Rod-only pre-task rejection

18:51:39.784039+08启动单棒；launcher3374794、host3374827、worker3375196。18:52:54创建入口返回：

> mixture plan requires at least two reagent pour subtasks before stirring

`acceptance.json`中tasks=[]、controller_outcomes=[]；3个进程已退出且无phase-video。原始响应/进程状态保存在`pre-task-rejection.json`。主审决定保留该规则，不扩大修改独立搅拌策略；完整输入已包含两个不同试剂、同一BEAKER及最后stir。没有对空任务调用terminal extractor，也没有将此记录当作搅拌物理失败。

## 旧完整任务启动及受控停止 / Original full-task launch and controlled stop

22项builder测试通过后，主审授权启动既有完整输入，18:56:41.871163+08由launcher3384075运行`launch.py`；host3384077/worker3384601，task_ab15b8c671f4455a随后完成R05 acquire/pour/place。实际回执在本目录`launch-receipt.json`，运行日志为`host.log`、`launcher.log`；这不是完整九阶段成功。

只读后处理`analyze_stir_feedback.py` L1–L165已在两个目录准备，默认分析自身目录，也支持`--source`。脚本只在`phase-evidence.json`与闭合process反馈可用后读取，使用原sample_stream流读一次并省略selected_contacts大块；生产evaluate_stir_feedback接收原始顺序全部紧凑samples，时长/范围摘要另用递增timestamp样本。所有requested参数来自实际assignment，evaluation_profile来自本run profile；不从计划圈数制造实测。

输出将包括各阶段radius/depth范围、contact/grasp计数、真实连续同向圈数/时长与artifact.measurements逐字段比较。最长圈数与最长时长未必同一段，完成判据始终采用原评估器共同满足条件。脚本已通过AST检查但尚未运行；缺测/失配会明确记录。待新任务实际闭合搅拌回执后再执行；旧任务没有搅拌反馈，不能重算或声称搅拌成功。

## 本轮关键差异 / Key change

```diff
- semantic_subtasks: pour_r05 -> pour_r03
+ semantic_subtasks: pour_r05 -> pour_r03 -> stir_glass_rod
+ stir: radius0.009m, depth0.04m, turns2, duration4s, ccw; return to original rack
  execution-timeout-s3600 per composite subtask; existing motion/physics/camera unchanged
- video output: R05_R03_场景与轨迹修复_全局与腕部.mp4
+ video output: R05_R03_倾倒搅拌归架_全局与腕部.mp4
```

本轮未提交/推送；旧运行来源为325c7506，新资格检查来源为该HEAD加本节记录的两个Adapter修复。历史out、外部LabUtopia资产、旧报告及无关RoboTwin改动保留。 / No publication has occurred. Distinguish the original run from the reviewed local Adapter changes used by the new qualification check.

## 可达性与候选方向实证 / Reach and approach evidence

原位置两个GLASS_ROD候选经production provider_from_tcp转换，10个固定seed0初值的位置IK最小残差119.871491/95.251716mm，完整姿态均0/10；有限多起点不是全局不可达证明。旧preview基座以本次R05闭合反馈5样本验证，FK最大偏差23.167170µm/2.1816814e-8rad，未拟合基座。部署USD限位与URDF差异保留，未增加杆轴对称资格。

| Rack+rod world Δ(x,y),m | Regenerated production grasp full IK successes /10 | Additional evidence |
|---|---:|---|
| -.40,0 | 0 / 0 | Original provider orientation recomputed from translated cloud |
| -.45,0 | 0 / 0 | Same bounded solver and deployed limits |
| -.45,+.10 | 0 / 0 | Opposite-side hypothesis below isolates approach direction |
| -.55,+.10 | 4 / 3 | Both12/18cm pregrasp solves0/10; grasp reach alone is insufficient |
| -.60,+.10 | 2 / 3 | No route or collision qualification claim |

`pre=target-approach*d`的真实坐标链显示旧杆approach朝base，导致预抓手腕反在远侧。仅对(-.45,+.10)将shaft径向接触点与姿态一起绕杆轴π，两个grasp各7/10、12cm预抓各7/10、18cm各8/10；这是修复前的离线假设证据。源几何AABB检查不等于原生collision资格。

The target, pregrasp and source-bound evidence motivated a rod-only approach-sign correction. No extra axial-symmetry policy, public contract or collision tolerance was introduced.

## 两处Adapter修复 / Two Adapter fixes

| File, exact current lines | Behavior |
|---|---|
| `src/isaacsim_lab/oracle_grasp_geometry.py` L46,L236–L239 | Rod approach points away from the base, placing pregrasp on the near side. Existing radial offset and bottle behavior remain. |
| `src/isaacsim_lab/visual_perception.py` L752–L775 | Working-end selection compares actual `tip_world`, matching execution geometry, retaining shaft/end-margin/ambiguity checks. |
| Same L1174,L1316–L1364 | Internal selected-end mode accepts one endpoint+rim; public Query still requires distinct endpoint_a/endpoint_b+rim, with shared capture/entity/ref/kind/role checks. |
| `tests/test_oracle_grasp.py` L217–L267 | Vertical near-side pregrasp and horizontal/tilted orthogonal right-handed frames, shaft/radius/end margins. |
| `tests/test_visual_perception.py` L1783–L1902 | Actual far-tip selection and real affordance→resolve→qualification integration, with only native engine substituted; public single-end/capture/ref/role rejection remains. |

Paths in this table are relative to `examples/forge-adapters/isaacsim_lab/`.

```diff
- rod approach = perpendicular(toward_base, shaft_axis)
+ rod approach = perpendicular(-toward_base, shaft_axis)
- working ends use feature.origin_world
+ working ends use feature.tip_world
- validate_selection(request)
+ validate_selection(request, *, working_end_selected=False)
+ resolve(stir): internal selected-end mode; public default still requires both endpoints
```

同一完整PYTHONPATH下两次按批准范围回归：第一处方向修复115 passed/1.15s；第二处接线修复119 passed/1.21s。首轮曾因简写PYTHONPATH缺robotwin20导致collection error，保留日志并沿原metadata补全路径后执行；无测试被误计为通过。原中点歧义及fallback覆盖保留。

```bash
PYTHONPATH=<recorded complete path> .venv/bin/python -m pytest examples/forge-adapters/isaacsim_lab/tests/test_visual_perception.py examples/forge-adapters/isaacsim_lab/tests/test_oracle_grasp.py -q
#119 passed in1.21s; exact command and environment: NEW/rod-working-end-tests-command.json
```

## 场景与可复现输入 / Scene and reproducible inputs

NEW=`out/labutopia-quality-20261201/v18.3.3-r05-r03-stir-nearside-193514`。原始HEAD、输入来源、普通source diff和随机性说明见metadata；准备时未复制任务DB/旧artifacts；该完整任务现已启动，见末段实际回执。

| New versioned config under `configs/` | Lines / purpose |
|---|---|
| `labutopia-ridgebase-stir-scene.usda` | L1–L23: sublayer original scene; whole TubeRack and GlassRod worldΔ[-.45,+.10,0]; storage slot updated |
| `labutopia-ridgebase-stir.json` | L1–L34: separate profile, relative paths, new revision, global+wrist/overlayfalse |
| `labutopia-ridgebase-stir-station.yaml` | L1–L95: rack[-.22,.10], separate robot path and unchanged optical settings |
| `labutopia-ridgebase-stir-motion.json` | L1–L112: exact validated run settings, including retain4mm and existing candidate set |
| `labutopia-ridgebase-stir-physics.json` | L1–L74: exact validated run settings,60/60N,.02/.2m/s and finger friction2/1.5 |
| `labutopia-ridgebase-stir-robot.usda` | L1–L24: existing elevated robot sublayer plus identical fixed wrist camera |

14个rack/rod可见Mesh的world顶点在平移后最大残差5.41234e-16m；相对结构、标签/UV/material继承，原table/beaker/bottles不动。新位置在桌面XY内且不交烧杯/试剂AABB，10个显式physics路径存在。新robot与原实跑robot的488个composed prim所有属性和world变换一致。六个模板与newrun路径归一一致，motion/physics与原run字节一致。证据见`scene-composition-review.json`、`template-equivalence.json`、`robot-composition-equivalence.json`；这些源几何检查不代替native cooked collision。

直接复现配置入口如下；`instruction`是agent_host的位置参数，`--execute`只在实际运行授权后使用：

```bash
PYTHONPATH=<recorded complete path> .venv/bin/python -m isaacsim_lab.agent_host --profile examples/forge-adapters/isaacsim_lab/configs/labutopia-ridgebase-stir.json --workspace /absolute/fresh/workspace --execution-timeout-s 3600 --execute "$(cat examples/forge-adapters/isaacsim_lab/configs/labutopia-r05-r03-stir-task.txt)"
```

上面命令仅说明可复现入口，未执行。真实长任务使用NEW/launch-command.txt与原phase timeout/provider retry/replan配置，经原生资格复核后已由主审批准实际启动。

## 受控停止与原生Query边界 / Controlled stop and native Query boundary

旧184942的watcher只在三阶段闭合成功、执行回执completed/outcome_known/empty、place反馈observation_ready且仅3段video时核验host3384077命令行，19:32:08.902847+08发送一次SIGINT，19:32:12.904406+08确认host退出。R05 place反馈`a458f6968b5e433f9958b0a02938f479.json`与`controlled-stop-receipt.json`保留原始证据。没有修改任务DB/acceptance，没有把取消写成完整成功；R03与杆未运动。

首个隔离probe=`v18.3.3-native-rod-qualification-193514`，19:40:30.864408+08启动PID3525299，19:41:32.399151+08关闭资源。fresh observe/understand/grasp/capabilities及process features/preparation成功；两个geometry-qualified杆候选被visual.resolve的两端要求拒绝，`grasp_approach_target_unavailable`2次，尚未进入IK。原physics工件`10b5faa082514f8a871b5e7a1655d751.json`；无phase-feedback/video。这是第二处修复的原生失败复现，不是运动失败。

新probe=`v18.3.3-native-rod-working-end-195130`，19:51:30.356828+08启动PID3539670，19:52:29.306972+08关闭，qualification_available。同脚本/profile、独立workspace、`allow_live=False`，初次失败未覆盖；revision450cff5f4a984fd3a4afecee7280ca5e:0前后一致，0video/0feedback。低位.793554m候选12/18cm均碰rack1939拒绝；高位.893554m候选12cm分支不可行、18cm短接近通过。资格工件a3a35a0eabd948a68ee2e0fce8b5632d/6b357fe7f6cb4b498cb780e0de3b6cc9，physics8af3031e8fa745e89b1ee58f14d074b1。仅正常Query，无Agent任务/Action/LLM；不能声称完整抓取或搅拌已通过。

The public two-end selection contract, private chosen-end execution context and actual far working tip now have fixture coverage. Native qualification and complete physical execution remain separate evidence layers. Production source and task inputs are frozen during the authorized full run; the new task must produce its own fresh preparation and actual feedback.

## 新完整任务实际启动 / Fresh full-task launch

主审完成原生短接近资格复核后授权NEW现有launch.py执行一次。实际启动2026-12-01T19:54:49.189940+08:00，launcher3544579、host3544580、worker3545456；来源HEAD325c7506加已保存source-changes.diff，真实回执在NEW/launch-receipt.json，日志launcher.log/host.log。保持完整R05→R03→GLASS_ROD指令、原物理/运动/预算与真实双窗无字配置。任务`task_893b8d44d7a44066`当前`executing`，九阶段结果仍pending，后续实际任务由主会话监控；不另起run或改加载源码。 / The reviewed complete experiment has launched once with frozen recorded inputs. Its final outcome remains pending and must be established from its own execution receipts.

## 居中布局Query与中断回执 / Centered Query and interrupted-run receipt

193514关闭回执保存于`out/labutopia-quality-20261201/v18.3.3-r05-r03-stir-nearside-193514/controlled-stop-receipt.json`。R05 acquire反馈`d21e918dc10c4aadade06242dacd5e2c` succeeded，但safe/observation flags均false，仍holding。无acceptance，持久task仍executing，未修改DB。进程退出不等于任务完成；launcher数字退出码未取得，回执明确为null。

The lead sent one SIGINT at20:20:50.855868+08; all three processes were confirmed absent at20:24:30. The saved host tail ends in CancelledError/KeyboardInterrupt. Acquisition evidence and the closed video remain intact; no release or later phase is claimed.

居中配置仅将rack+rod原world[-.45,+.10,0]改为[-.45,0,0]，保留相对支撑结构和所有motion/physics参数。actual composed14mesh世界顶点平移残差8.88e-16m，其他桌/瓶/杯未移动；该几何核验不替代原生碰撞检查。新完整输入目录为`v18.3.3-r05-r03-stir-centered-201721`，未启动。

The isolated probe `v18.3.3-native-centered-threeobjects-201721` launched at20:26:20.013366+08 (PID3643162), closed its resources at20:27:49.449435, and exited. Its same-engine fresh Query sequence produced:

| Object | Native short-approach result | Specific evidence |
|---|---|---|
| R05 | 8 available combinations; candidate0 restored π/18cm | feasibility `f0731e1ff2e34e1a8b9c047424945d67` |
| R03 | 3 available combinations; candidates14/11 π,15 -2.356rad, all18cm | real identities and all attempts in qualification-summary.json |
| GLASS_ROD low | rejected at final_grasp for12/18cm | panda_hand ↔ rack group_07/1943; `b5137558c6ae4b6f87d867cc2a2783cb` |
| GLASS_ROD high | rejected at final_grasp for12/18cm | panda_hand ↔ rack group_05/1949; `c99be349bee54f599eb6d3c03193ced2` |

三组scene revision保持同一`:0`，每组fresh capture/calibration保留；allow_live=false，0 phase feedback和0 phase video。物理工件为`296b131d00664e3f8aa41270afdf08b3`。原始native-qualification.json、精简qualification-summary.json、launch-receipt.json和native.log保留。这是有限短接近资格，玻璃棒失败尚未解决；不据数值IK或前次不同布局的成功声明当前完整抓取/搅拌可行。

All actual requests, responses, failure details and closure evidence remain local. The complete centered task stays unstarted pending the lead's decision; no production change, additional layout guess or rerun follows this probe.

## 有限杆周向候选 / Bounded rod contact approaches

主审根据居中探针的具体障碍批准保留布局，只扩展杆接近方向。低点撞1943横层，高点撞邻管1949；新Provider保持shaft fractions(.3,.7)，周向角0、-π/8、+π/8、-π/4、+π/4按angle外层枚举10项。前两个原0角位置/姿态与标识保留。每角同时旋转approach、夹爪pose及半径接触点，不改变轴向工作端或端距。新候选仍通过原语义、IK、workspace与碰撞检查，未引入公共symmetry字段、配置或资格豁免。

The implementation is limited to `oracle_grasp_geometry.py` L39/L217–L256. `test_oracle_grasp.py` L194–L209/L219–L293 checks the complete Provider-to-TCP chain, near-side pregrasp, radius/contact consistency, right-handed frames and endpoint margins for vertical, horizontal and tilted rods. Existing public two-end/internal selected-end integration remains unchanged. The approved two-file command passes121 tests in1.21s; an initial test-only reference-suffix mismatch is preserved in the first attempt log.

新的隔离三对象Query为`v18.3.3-native-rod-circumferential-203633`，20:36:33.364329+08启动，launcher3658776；当前结果pending。centered完整输入只刷新普通source diff/metadata/test证据，保持原物理、轨迹、布局和相机参数。native资格不能代替完整抽棒、搅拌与归架执行；完整任务仍未启动。
