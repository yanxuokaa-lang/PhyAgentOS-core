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

## v18.3.2 (2026-12-01 16:36) - codex

### 最终验收状态 / Final acceptance state

- [eval] [exp] [完成/终态] 165856同任务R05→R03六阶段6/6成功，2026-12-01 18:05:49.059743+08结算succeeded、最终empty；双瓶各150帧恒定保持，完整无字双窗9721帧视频通过核验。以下准备和中期记录保留当时语境，最终数值及限制见本版本末尾；主会话已提交并推送cb4c921b，真实回执见末节，运行时来源仍为101b0798+diff。 / The fresh task completed all six phases, ended empty and recorded constant holds for both bottles; the complete9721-frame dual-view video passed validation. Historical preparation/interim text retains its time context. The lead published cb4c921b; runtime provenance remains101b0798 plus the reviewed diff. (commit `cb4c921b`)

### 只读连续性诊断计划 / Read-only continuity diagnosis plan

- [eval] [exp] [完成] 只读分析成功运行 `v18.3.1-r05-r03-dense-priority-2302` 的 R05 过程反馈与 readiness，将剩余 16 个近停顿区间与几何 group/window、轨迹行程对齐，区分必要工艺保持与待解释停顿；证据保存在 `out/labutopia-quality-20261201/v18.3.2-r05-continuity-review-163644`。(local)
- [eval] [exp] [Completed] Read the successful `v18.3.1-r05-r03-dense-priority-2302` R05 process feedback and readiness, align the remaining 16 near-stop intervals with geometric groups/windows and path travel, and distinguish required process holds from unexplained pauses; preserve evidence in `out/labutopia-quality-20261201/v18.3.2-r05-continuity-review-163644`. (local)
- [policy] [fix] [完成] 保留工艺 hold、接触、碰撞、关节速度/加速度与既有安全检查；基于实际根因由主审批准局部 Adapter 改动后，再进行单瓶实际验证。通用 Agent/Coordinator 接口与 Runtime 生命周期、取消、结算、恢复归属保持。(local)
- [policy] [fix] [Completed] Preserve process holds, contact, collision, joint velocity/acceleration limits, and existing safety checks. Any local Adapter change and subsequent single-bottle live validation require the lead review of the measured cause; retain generic Agent/Coordinator interfaces and Runtime lifecycle, cancellation, settlement, and recovery ownership. (local)
- [data] [docs] [完成] 本次准备仅新增计划与独立目录 metadata，记录当前 HEAD、配置/输入来源及上海时间；不新增 hash/gate，不修改生产、测试、既有报告或 CHANGELOG，不启动 Isaac、不提交推送。历史运行源码与当前仓库提交分别记录。(local)
- [data] [docs] [Completed] This preparation adds only the plan and independent-directory metadata with the current HEAD, configuration/input sources, and Shanghai time. Add no hashes or gates; leave production, tests, prior reports, and CHANGELOG unchanged, and do not start Isaac or commit/push. Record historical runtime provenance separately from the current repository revision. (local)

### 紧凑轨迹与窗口对齐执行计划 / Compact trajectory and window alignment plan

- [eval] [exp] [完成] 在既有163644目录新增只读诊断脚本，复用2302的sample_stream流读R05倾倒反馈，仅保存紧凑字段；按captured_at和window=0分组对齐574窗口、3444实际命令及去重反馈，保留跨组末三命令历史。 / Add a read-only script under the existing 163644 directory, stream the R05 pour feedback with the existing sample_stream, retain compact fields only, and align 574 windows / 3444 issued commands with deduplicated feedback while preserving cross-group three-command history. (local)
- [eval] [exp] [完成] 使用已安装独立Lula与既有base/TCP变换计算FK残差及各组末端tool误差，量化16近停顿、计划/实测行程、保持与纠偏幅度；输出diagnosis.json及简表，不安装依赖、不加载SimulationApp、不推断生产改法。 / Use installed standalone Lula and the recorded base/TCP transforms to quantify FK residuals, group endpoint tool errors, 16 near-stops, planned/measured travel, hold behavior, and correction amplitudes; save diagnosis.json and a compact table without dependency installation, SimulationApp, or production-change conclusions. (local)

### 只读诊断结果与局部修复计划 / Read-only results and scoped repair plan

- [eval] [exp] [完成] 163644/diagnose_r05_continuity.py流式提取3445原样本为3444唯一时刻，排除末尾同刻重复；compact-feedback.json不含selected_contacts。574窗口/3444命令/6组与反馈逐条匹配，窗口start q与前一反馈差为0；独立Lula最大FK位置残差23.169430µm、旋转2.18168143e-8rad，保留外部旧base记录差异而未拟合。 / Streamed 3445 raw samples into3444 unique timestamps, excluding the final duplicate and all per-contact blobs.574 windows/3444 commands/6 groups align exactly; standalone Lula FK retains the measured23.169430µm external-base discrepancy without fitting. (local)
- [eval] [exp] [完成] process sample2465–2621持续到位157帧/2.616667s，tip误差0.0934008–1.675713mm、axis0.00188860–0.00565561rad，contact157/157；仍27个重资格窗口与0.07372836rad关节行程、12个0.05s近停顿。转动组实测/名义行程4.907474/2.594060rad，回正3.561495/2.594980rad，伴随实测夹持关系变化；本轮不据此删姿态检查。 / The process remains endpoint-qualified for157 frames/2.616667s with bilateral contact throughout, yet spans27 requalification windows,0.07372836rad joint travel and twelve0.05s near-stops. Rotation/uprighting travel and measured grip-relation changes are preserved without relaxing full-pose checks. (local)
- [policy] [fix] [完成] 仅修改Adapter phase_motion.py与test_phase_motion.py：工艺hold>0、已到group末、fresh端点误差在既有2mm/.02rad且已发命令速度足够低时，使用恒定末命令保持至多refresh帧；保持原v/a、limits/workspace/sweep与每步碰撞/接触/cancel/预算检查，超差即清零连续保持时间并退出该窗口重走fresh纠偏。receipt区分stationary_hold/pose_tracking并记录入窗真实误差，不伪称IK。 / Change only the Adapter and its existing tests: once a required process hold has reached its endpoint within existing tolerances and issued-command speed is low enough, emit up to refresh constant commands through existing motion checks. Reset continuous hold time and immediately resume fresh correction on drift; distinguish stationary_hold from pose_tracking with actual entry errors. (local)
- [eval] [fix] [完成] 复用_execute_motion既有正常完成/恢复语义，只计算一次returned_to_safe_pose与observation_ready供artifact和returned result共用；不增加回home动作、不改Runtime。先以现有真实execute fixtures覆盖小扰动保持、超差/连续计时、未减速、cancel/contact/collision及四类结算一致性，focused red/green后一次Isaac包回归；生产只改上述两文件，暂不原生启动、不提交推送。 / Share the existing normal-completion/recovery flags between the artifact and returned result without adding home motion or changing Runtime. Use existing execute fixtures for disturbance, tolerance, continuity, braking, cancellation/contact/collision and settlement consistency; run focused red/green then one full Adapter package regression, with no native run or commit/push yet. (local)

- [data] [fix] [完成] hold窗口遇超差可能少于refresh帧，旧按每窗min(refresh,n)推算实际下发数会错位；在现有measured_pour_stage_requalification回执只增加入窗simulation_time_s真实模拟时刻，fixture核对采集时刻及提前退出短窗。当前全包已运行，完成后对此纯取证字段做集中回归，不重复全包。 / A hold window can stop before refresh on drift, so the former fixed-prefix alignment can overcount issued commands. Add only the true entry simulation_time_s to the existing receipt, and verify capture time and shortened windows in the fixture. The package run already in progress will finish; focused regression will cover this evidence-only addition. (local)
- [eval] [exp] [完成] 主审将下一验证确定为同任务R05→R03双瓶：新独立目录只复制2302的11启动输入、3收尾脚本与compare_motion.py；仅替换输出路径，保持原指令、物理/运动/预算与双窗无字配置，记录HEAD101b0798、本次2文件普通diff、测试与资源，不复制旧DB/artifacts。完成准备后交主审，暂不启动/提交推送。 / The lead selected a fresh same-task R05→R03 validation. Copy only the2302 run's11 launch inputs,3 closeout scripts and compare_motion.py; rewrite run paths only and preserve instruction, physics, motion, budget and dual views without overlays. Record HEAD101b0798, the ordinary two-file diff, tests and resources; copy no old databases/artifacts and hand off without launching or publishing. (local)

- [eval] [exp] [完成] 2026-12-01 16:58:56 +0800 准备唯一完整双瓶目录`out/labutopia-quality-20261201/v18.3.2-r05-r03-stationary-hold-165856`，输入仅取2302既定15文件，附当前2文件diff与验证回执；主审启动前不创建task、不加载Isaac。 / Prepare the unique dual-bottle directory from the specified15 source files, retaining the current two-file diff and validation receipts; create no task or Isaac process before lead launch. (local)

### 实现与准备回执 / Implementation and preparation receipts

- [policy] [fix] [完成] `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py` L2580–L2611、L2631–L2633、L2655–L2656：满足既有端点公差且已减速的工艺保持使用恒定末命令；共同v/a、joint limits、workspace、sweep与真实execute每步接触/碰撞/取消检查继续生效，超差当帧退出hold并清零计时。现有窗口回执记录mode、入窗tool误差与真实simulation_time_s。 / Qualified and decelerated process holds reuse the last command through existing checks, immediately reset on drift, and expose truthful mode/error/simulation-time evidence. (local)
- [eval] [fix] [完成] 同文件 L3588–L3589、L3599–L3600、L3611、L3615：artifact与返回值共用原有正常完成/安全恢复标志；未添加回home动作或改变Runtime归属。 / Share existing normal-completion/recovery flags between artifacts and returned results without a home action or lifecycle change. (local)
- [eval] [exp] [完成] `examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py` L2477–L2478、L3800、L3824–L3825、L5087–L5246：真实execute fixture新增7项保持/漂移/连续计时/减速/取消/接触/碰撞用例，并增强正常pour/place、成功recover与失败unrecovered的双处flags一致性；短窗断言证明2dt即退出而非等待完整refresh。 / Add7 execute-path cases and strengthen settlement consistency assertions; short-window evidence proves exit after2dt rather than a full refresh. (local)

```diff
- goal = corrected_ik(...); tracking = qualify(...); samples = continued_joint_path(...)
+ if required_hold and endpoint_aligned and issued_speed_is_low:
+     samples = repeat(last_issued_command, refresh)
+ else:
+     goal = corrected_ik(...); tracking = qualify(...); samples = continued_joint_path(...)
+ check_existing_derivative_limits_and_full_sweep(samples)
+ receipt.update(tracking_mode=mode, simulation_time_s=world.current_time, entry_tool_errors=measured)
+ if stationary_hold and measured_endpoint_outside_tolerance: held_time = 0; break
- artifact_flags = safely_recovered  # differed from normal-completion result
+ artifact_flags = result_flags = existing_normal_completion_or_recovery_semantics
```

- [eval] [exp] [完成] 旧实现focused red为8 failed/1 passed；保持fixture由0.35s延至0.6s以覆盖多窗后集中17 passed/305 deselected。完整Isaac Adapter包一次运行748 passed/3 skipped（125.37s）；随后只增加simulation_time_s取证字段及断言，集中再验证17 passed/305 deselected（9.85s），未冒称此增量做过第二次全包。`163644/{focused-red,focused-green,package-tests,receipt-focused-tests}.log`保留实际输出，`test-commands.txt`可复现。 / Preserve the real red/green and one package run; the evidence-only timestamp addition received the focused rerun, not an invented second package result. (local)
- [chore] [chore] [完成] 两文件Ruff仍有HEAD原有4项（2×I001、2×E731），逐项与HEAD相同，无新增诊断；git diff --check通过。不扩改旧格式问题。 / Ruff retains the same4 pre-existing HEAD findings, with no new diagnostics; whitespace diff validation passes. (local)
- [eval] [exp] [完成] 唯一新目录`out/labutopia-quality-20261201/v18.3.2-r05-r03-stationary-hold-165856`已备好：11启动输入+3收尾脚本+compare_motion.py共15文件，12字节相同，仅command/profile/station的10处路径替换；归一后15文件相同、PythonAST/JSON可读，指令/双窗overlayfalse/60N/0.02–0.2m/s/retain4mm/replan4不变。记录当前HEAD`101b0798911778025789d0c8d6a6e63ef9fa9ae2`与仅2文件reviewed-source.diff；未复制旧任务DB、artifacts或acceptance。 / The fresh15-file run is path-normalized identical to2302, with current HEAD plus the two-file diff and no inherited task state. (local)
- [eval] [exp] [完成] 16:58:56+08资源只读回执：GPU空12849MiB，RAM available10GiB，swap已用13/15GiB，/home空48G、/tmp所在分区空11G；无Isaac/host/worker进程。启动命令`.venv/bin/python out/labutopia-quality-20261201/v18.3.2-r05-r03-stationary-hold-165856/launch.py`交主审，当前尚未启动。 / Record actual resource availability and absence of prior simulator processes; the prepared launcher remains unstarted for lead handoff. (local)
- [docs] [docs] [完成] 本次仅修改上述生产/测试两文件与本月当前版本记录，诊断/准备工件留独立out目录；既有报告、CHANGELOG与其他版本原文不改，未提交/推送。原2302运动数据属于历史成功实跑；新hold行为目前仅有离线execute证据，双瓶原生效果待新任务验证。 / Preserve historical documents and distinguish prior native evidence from the new offline execute tests; no commit/push or new native success is claimed. (local)

- [eval] [exp] [完成] 2026-12-01T17:03:56.934813+08:00 主审完成源码与15输入独立核对，现启动165856完整R05→R03本地原生仿真；持续检查到终态，按2302相同口径测量六阶段并生成无字全局＋腕部完整录像。 / The lead reviewed source and all15 inputs, and now launches the fresh full native R05→R03 simulation, monitoring settlement and measuring all six phases against2302 with the full overlay-free global/wrist video. (local)

### 持续保持报告编写计划 / Continuous-hold report plan

- [docs] [docs] [完成] 2026-12-01 17:05:09 +0800 新建`docs/forge/LABUTOPIA_CONTINUOUS_HOLD_20261201.md`，记录2302只读根因、六组指标、owner边界、hold补丁及原有flags语义纠正、原生/fixture证据分层、测试命令/结果与精确源码范围；165856于17:03:56+08由主审启动（launcher3236522），结果仍pending。仅编辑本报告与当前v18.3.2日志，不动已冻结生产/测试、配置、其他报告或CHANGELOG。 / Create the continuous-hold report with the recorded2302 cause, six-group metrics, ownership, hold and flag changes, separated native/fixture evidence, commands/results and exact source ranges. The lead launched165856 at17:03:56+08 with launcher3236522; results remain pending. Edit only this new report and the current version log, preserving frozen source/tests and all other files. (local)

- [docs] [docs] [完成] 新报告`docs/forge/LABUTOPIA_CONTINUOUS_HOLD_20261201.md` L1–L129已建立：L3–L5明确165856已启动而新结果pending，L7–L54记录输入/2302六组与持续hold根因，L56–L97说明Adapter归属、恒定hold与原有flags口径，L99–L119记录分层证据和精确测试命令，L121–L129记录启动/资源与后续真实结算。原2302artifact false与returned result不一致已明确，不推导新增回home。 / Create the scoped report with historical evidence, six-group metrics, hold/flag ownership, exact regressions and the launched-but-pending native run; explicitly separate the old artifact inconsistency from any new home motion. (local)
- [docs] [docs] [完成] 本轮文档Diff：新增129行报告；当前v18.3.2追加工作计划与已完成回执。读取核对UTF-8/成对围栏/数据表与diagnosis、原2302measured-motion一致，生产/测试diff仍逐字等于165856/reviewed-source.diff，git diff --check通过；未修改其他文件、未提交推送。 / Add the129-line report and this version's plan/receipt, validate encoding, fences and source metrics, and verify the frozen production/test diff remains exact; no other edits or publication. (local)

### 新运行保持取证脚本计划 / New-run hold-analysis script plan

- [data] [exp] [完成] 在165856新增独立analyze_stationary_hold.py，以本轮phase-evidence关联process反馈和readiness，再按真实simulation_time_s匹配实际窗口；复用sample_stream只留紧凑字段，排除末尾同刻重复，统计mode/实际帧数/恒定hold连续段行程、近停顿、入窗误差与contact/grasp。缺失、不匹配明确列出，不以固定refresh帧数或旧ID填补；本步仅准备/语法检查，等反馈闭合及主审通知再运行。 / Prepare an independent script using this run's phase-evidence lineage and true window simulation times, stream compact samples, and report actual mode counts, hold segments, motion and contact evidence. Missing or mismatched inputs remain explicit; no fixed refresh counts or old artifact IDs are substituted, and execution waits for closed feedback and lead notification. (local)
- [eval] [docs] [完成] 输出hold-analysis.json/md，将新的stationary_hold窗口统计与旧163644中157帧端点合格区间分开呈现，明确二者窗口口径不同；不引入Lula/Isaac依赖或新生产机制，不读取正在写入的大反馈。 / Present new stationary-hold windows separately from the old157-frame endpoint-qualified interval, stating their different segment definitions; add no native dependency or production mechanism and do not read open feedback files. (local)

- [data] [exp] [完成] 2026-12-01 17:17:47+08准备脚本`out/labutopia-quality-20261201/v18.3.2-r05-r03-stationary-hold-165856/analyze_stationary_hold.py` L1–L307：L81–L132从phase/assignment只读绑定main readiness与实际tracking refs；L134–L160单遍compact读取；L162–L208按simulation_time_s实数区间对齐下发前缀；L209–L241统计mode与保持段实测/命令行程、contact/grasp及近停顿；L244–L303生成缺失显式的JSON/Markdown。关键新增为`indices = where(entry_time < feedback_time <= next_entry_time)`，不再用`min(refresh, generated_frames)`当实际帧数。AST与`--help`通过；未运行数据分析，未读取本轮正在写的反馈。 / Prepare307lines of receipt-bound streaming and actual-time alignment, reporting mode/segment motion and evidence availability. AST and dependency import/help pass; no analysis or open-feedback read was performed. (local)
- [docs] [docs] [完成] 报告追加L131–L144说明脚本来源绑定、时间口径和待通知运行命令；旧157帧端点合格区间与新stationary窗口明确不同。当前只新增报告/本版本日志/独立out脚本，生产和测试保持冻结，不提交推送；原生终态仍待主审。 / Add reportL131–L144 describing input lineage, timing definitions and deferred invocation; preserve the distinction between the old endpoint-qualified population and new stationary windows. Source/tests remain frozen; no commit/push and no native terminal conclusion. (local)

### R05闭合倾倒阶段中期分析 / Interim analysis of the closed R05 pour

- [data] [exp] [完成] 2026-12-01 17:52:57+08主审确认165856的R05 process反馈`9a526284f22d4b46af04a9b6b1dfbe40.json`闭合且成功。仅从持久task DB读取该真实成功receipt，依现有extract字段构造内存phase对象并调用已准备的analyze_phase，保存`R05-hold-analysis-interim.json`及紧凑反馈；不伪造phase-evidence/acceptance，不读取R03反馈。按真实窗口时间核验保持帧数、命令/实测行程、contact/grasp及入窗误差；若映射有误先报告，不改生产或分析脚本。结果明确partial R05 only，完整双瓶任务不作成功结论。 / The lead confirms the R05 process feedback is closed and succeeded. Read its actual persisted receipt, construct the existing extraction-shaped phase in memory, and call the prepared analyzer to save a partial R05-only result and compact samples. Do not synthesize terminal evidence or read R03 feedback; report any mapping discrepancy before changing code, and make no full-task success claim. (local)

- [data] [exp] [完成] 独立输出`165856/R05-hold-analysis-interim.json` L1–L65890（1,901,966字节，L2限定partial R05 only，L65690–L65802保持段，L65858–L65887模式汇总），另保存`hold-compact-phase-00.json` 4,163,692字节，无selected_contacts大块。3427原样本排除末尾同刻1条→3426；571窗按simulation_time_s全覆盖、无重复/遗漏、issues为空：546 pose_tracking窗3276帧，25 stationary_hold窗150帧。分析脚本及生产未改；调用既有analyze_phase，不运行终态extract。 / Save a separate1.90MB partial result and4.16MB compact samples without selected-contact blobs. All3426 unique samples align to571 actual-time windows, with no coverage discrepancy; reuse the existing analyzer without modifying code or invoking terminal extraction. (local)
- [eval] [exp] [完成] R05恒定保持为sample[2472,2622)，25窗150帧、从入口2.500000130s；命令行程0rad（含入窗仍0），实测内部行程0.000177752rad、含入窗0.000205304rad；contact/grasp/target_container_aligned均150/150。入窗tip误差0.352363–0.494159mm、axis0.005333819–0.010282921rad；实测最大关节速度0.000436306rad/s（内部），形成1个连续149差分近停顿区间。旧157帧端点合格区间并非同一选段，不作百分比结论。 / The actual stationary segment spans150frames over2.500000130s with zero commanded travel,0.000177752rad measured interior travel, and valid contact/grasp/alignment in all150samples. Entry errors stay within the reported ranges; distinguish this explicit stationary segment from the historical157-frame endpoint-qualified population. (local)
- [docs] [docs] [完成] 本次Diff仅在当前v18.3.2追加中期分析计划/回执及独立out结果，不改成功报告、CHANGELOG、生产/测试、配置或历史记录；任务快照仍executing，R03反馈未读，完整六阶段终态仍由主审跟进。未提交推送。 / Limit this increment to the current version's interim-analysis records and local outputs; the task snapshot remains executing, R03 feedback is unread, and full six-phase settlement remains pending with the lead. No commit/push. (local)

### 六阶段终态文档收尾计划 / Six-phase terminal documentation plan

- [docs] [docs] [完成] 2026-12-01 18:08:07+08主审确认task_f724c6a504f94b45于18:05:49.059743+08成功，六阶段完成且最终empty。仅更新本报告、当前v18.3.2月档和CHANGELOG最新五条：依terminal-summary/phase-evidence/hold-analysis/measured-motion/motion-comparison/recovery-timeline记录原始终态、完整六指标正负比较、双瓶恒定保持、恢复及flags一致性；同口径检查launch至terminal墙钟，不声称整体加速。等待既有live-video-manifest验证passed后补录像，不重复编译。最新五条采用各canonical完整原文，保留旧2302报告、其他版本及生产冻结；UTF-8/围栏/归档一致性/diff检查后交主审发布，不预填commit、不提交推送。 / Close only this report, the current version log and Latest5 using the completed task's recorded evidence, full favorable/adverse metric comparisons, both holds, recovery and flags. Compare wall time using launch-to-terminal consistently and await the existing video's passed validation. Preserve canonical historical entries and frozen production; validate documentation and hand publication to the lead without inventing or making a commit. (local)


### 六阶段终态与完整比较 / Terminal result and complete comparison

- [eval] [exp] [完成] `terminal-summary.json`与只读DB/acceptance一致：task_f724c6a504f94b45于2026-12-01 18:05:49.059743+08 succeeded，6/6阶段成功且finalempty；R05 `tool_c49d1b98660841a6`、R03 `tool_5f3bdfa8fdaa49aa`各1次execute，均completed/outcome_known true/requires_replan false，场景:3/:6。launcher3236522/host3236523/worker3236985均退出。 / Actual settlement agrees across stores; both single Actions completed without repeating R05, and all run processes exited. (local)
- [eval] [exp] [完成] 6个revision含初始计划、1次计预算scene-refresh恢复（1/4）与4个不计预算的证据收集/准备revision；R03旧scene process_features失败后依次observe/understand/grasp/capabilities并执行。无故障注入，task保留Query failure/replan两条历史evidence_errors，不将终态成功写成从未失败。 / The existing stale-scene continuation consumed one replan, then collected fresh evidence through four uncounted revisions before executing R03. Historical recovery messages remain; no fault injection or erased failure history. (local)
- [eval] [exp] [完成] 六指标对照均来自`motion-comparison.json`，仅比较两次各单一完整成功阶段，保留所有不利变化；近停顿沿原<.005rad/s连续至少3interval定义，含必要hold；v/a峰值只是反馈描述，不单独证明丝滑或全面限幅。 / All six metrics compare the actual complete phases with adverse changes retained; near-stops include necessary holds, and measured peaks alone do not establish motion quality. (local)

| Phase | Duration s, old → new | Joint travel rad, old → new | TCP travel m, old → new |
|---|---:|---:|---:|
| R05 acquire | 21.183334438 → 21.183334438 | 7.644922106 → 7.644922106 | 0.741297144 → 0.741297144 |
| R05 process | 57.383336326 → 57.083336310 | 15.864576507 → 15.659906704 | 1.100481881 → 1.099368228 |
| R05 place | 14.050000733 → 16.583334198 | 4.370679539 → 4.323812475 | 0.560102164 → 0.560795633 |
| R03 acquire | 24.583334615 → 22.250001160 | 5.402477860 → 5.528268341 | 0.883281551 → 0.883384472 |
| R03 process | 32.083335007 → 32.183335012 | 11.259165170 → 11.296773857 | 0.962813082 → 0.961173148 |
| R03 place | 11.983333958 → 12.633333992 | 4.071113171 → 4.045834237 | 0.381536430 → 0.381113037 |

| Phase | Near-stop intervals, old → new | Max measured velocity rad/s, old → new | Max measured acceleration rad/s², old → new |
|---|---:|---:|---:|
| R05 acquire | 4 → 4 | 0.394592265 → 0.394592265 | 0.607895788 → 0.607895788 |
| R05 process | 16 → 4 | 0.290708527 → 0.305457099 | 0.789642252 → 0.788783945 |
| R05 place | 4 → 4 | 0.213167656 → 0.195729722 | 0.555753650 → 0.666904380 |
| R03 acquire | 4 → 4 | 0.339260084 → 0.330963118 | 0.547599735 → 0.614547665 |
| R03 process | 4 → 4 | 0.396101454 → 0.393798331 | 0.786638178 → 0.791144289 |
| R03 place | 4 → 4 | 0.324954970 → 0.308303817 | 0.499534555 → 0.579357087 |

- [eval] [exp] [完成] 全阶段运动161.266675078→161.916675112s（+0.650000034），关节48.612934353→48.499517720rad，近停顿36→24。R05倾倒16→4停顿、时间57.383336326→57.083336310s、行程15.864576507→15.659906704rad；R05place慢2.533333465s/加速度+20%，R03抓取/倾倒行程及多阶段加速度增加，R03place慢0.650000034s。只支持保持段反复微调减少，不声称全面加速。 / Summed motion time rises0.65s while travel and stop count decline. R05 hold-related pauses fall, but placement slowdown and adverse R03 travel/acceleration remain explicit; no universal speedup is claimed. (local)
- [eval] [exp] [完成] 同口径launch-receipt.launched_at→terminal_at：旧2302=3253.158544s（54m13.158544），新165856=3712.124930s（61m52.124930），增加458.966386s。旧值已重新核对而非沿用不明定义；包含规划/计算/等待，不以运动时间代替墙钟。 / Recomputed launch-to-terminal wall time increases from3253.158544s to3712.124930s under the same definition; planning and waiting are included. (local)
- [eval] [exp] [完成] `hold-analysis.json/md`已实际完成，R05/R03均aligned且issues为空：R05 pose546窗3276帧、R03 pose297窗1782帧；两瓶stationary均25窗150帧/2.500000130s，内部/含入口命令行程均0。实测内部行程R05=.000177752227rad/R03=.000042915344rad，contact/grasp/aligned各150/150；入窗tip范围.352363–.494159mm/.079443–.107000mm，axis.005333819–.010282921rad/.000958477–.000979189rad。原qualifiedhold2.716666808/2.750000143s均保持，最大tilt.995681545/1.003101724rad。新150帧模式与旧157帧端点合格样本不是同段，不作伪百分比。 / Both recorded stationary spans issue constant commands and retain all contact/grasp/alignment samples; authoritative process holds remain unchanged. The historical geometric interval has a different boundary and is not relabeled for a percentage comparison. (local)
- [eval] [exp] [完成] place位置误差R05 .154047838→.199838779mm、R03 .012588595→.069636983mm均变大；旋转R05 .000517693→.000662322rad、R03 .000306284→.000036596rad。实际松夹末指均约.04m且empty。原生artifact flags每瓶acquireFF/processTF/placeFT；public process/place摘要不透传这两字段，artifact/result共享语义由源码和execute fixture验证，本轮不能声称public逐项对照或新增回home。 / Preserve larger positional return errors and actual open-finger empty settlement. Native artifacts have FF/TF/FT semantics; public process/place summaries omit these flags, so shared result consistency is source/fixture evidence, not an invented public receipt comparison or home motion. (local)
- [eval] [exp] [完成] 既有合片`R05_R03_场景与轨迹修复_全局与腕部.mp4`六段按回执次序1272/3426/996/1336/1932/759帧，总9721；H264/yuv420p2560×96060fps、162.016667s、无chapters/说明卡/叠字/新增帧、腕视角方向未变。manifest packet9721/PTS误差3.333333467e-7s/full decode0/validation passed；未重复编译。 / The full real-action video passes frame, PTS and complete decode checks with no added visual material or repeated compilation. (local)
- [eval] [exp] [完成/主审目视] 主审亲看R05-acquire-final、R05-hold-frame、R03-hold-frame、live-first-frame、live-last-frame共5抽帧，双窗真实无文字，末帧两瓶归位/开爪、标签随瓶可见；另核对decode与帧数passed。只记录抽帧验收，不声称逐帧观看或全场绝无穿模。liquid_amount=unmeasured、transfer_verified=false，无硬件/转移量结论。 / The lead reviewed five sampled images and validation receipts, confirming the visible views, labels and final open gripper. Sampling does not imply frame-by-frame review or universal collision freedom; liquid transfer and hardware remain unverified. (local)

### 文档最终范围与关键Diff / Final documentation ranges and key diff

- [docs] [docs] [完成] `docs/forge/LABUTOPIA_CONTINUOUS_HOLD_20261201.md` L1–L231：L3–L5终态，L103证据分层，L121–L144实跑来源/已执行分析，L147–L155任务与恢复，L157–L187全六指标/同口径墙钟，L189–L198双瓶hold，L200–L217归位/flags/范围，L219–L231录像与主审。保留L19–L54历史2302原始诊断与L76–L95源码范围/关键diff；不修改旧2302报告。 / Update the current report with terminal evidence, full favorable/adverse comparisons, holds, flags and sampled video review while retaining its historical diagnosis and the separate old report. (local)

```diff
- 当前165856已启动，原生结果pending；保持分析仅准备，完整视频待验。
+ task_f724c6a504f94b45 succeeded，6/6且finalempty；各25窗150帧constant command。
+ R05 process近停顿16→4；总运动+0.65s、墙钟+458.966386s及不利归位/行程保留。
+ native artifact FF/TF/FT；public process/place未透传flags，不虚构逐项对比。
+ 9721帧双视角无字录像passed；主审5抽帧验收，非逐帧或全场无穿模声明。
```

- [docs] [docs] [完成] 当前v18.3.2全部已执行计划改完成；旧准备/中期文字保留时间语境。Latest5完整复制December v18.3.2及November canonical v18.3.1/v18.3.0/v18.2.2/v18.2.1，不改任何其他版本；包括v18.3.1跨月最终验收与实际Git回执原文。最终核对UTF-8、成对围栏、Latest5与归档逐块相等、archive链接、容量及git diff --check。生产/测试与本轮reviewed-source.diff仍冻结；此次无重复测试/编译/仿真。 / Complete the current executed plans and synchronize all five canonical full entries, including unchanged cross-month history. Validate encoding, fences, archive equality/links, size and whitespace while preserving frozen source and avoiding repeated runs. (local)
- [chore] [chore] [完成/发布] 主会话已在当前feature/planning-loop提交并推送本轮实现、测试、报告及日志，commit `cb4c921b61b934ef0e857deeeb360186b22e7ec1`，实际时间/推送回执见下；本次追加回执的后续文档commit不预填。 / The lead committed and pushed this implementation and evidence on the current branch; the actual receipt follows, without inventing a subsequent documentation commit. (commit `cb4c921b`)

### 发布回执同步计划 / Publication receipt synchronization plan

- [docs] [docs] [完成] 2026-12-01 18:18:02+08依据主审已发生的提交/推送回执，仅同步当前v18.3.2、持续保持报告及Latest5对应完整块；记录真实commit `cb4c921b61b934ef0e857deeeb360186b22e7ec1`、git show提交时间18:16:55+08及主审推送确认18:17:27+08。明确165856运行时仍为101b0798加已审diff，发布提交不改写实验来源；保留历史准备时点、不修改生产或其他版本，不预填本次文档回执后续commit，不提交推送。 / Synchronize only the current version, its report and full Latest5 block with the actual publication receipt. Record the real commit and distinct commit/push-confirmation times, preserve101b0798 plus the reviewed runtime diff, and invent no subsequent documentation commit or publication. (local)


### Git提交与推送回执 / Git commit and push receipt

- [chore] [chore] [完成/提交] Commit: `cb4c921b61b934ef0e857deeeb360186b22e7ec1`；message: `v18.3.2: [policy] 稳定倾倒保持并完成双瓶连续运动验证`；git show实际提交时间2026-12-01T18:16:55+08:00。 / Record the actual implementation/evidence commit and its Git timestamp. (commit `cb4c921b`)
- [chore] [chore] [完成/推送] Branch: `feature/planning-loop`；`git push origin feature/planning-loop` exit0，remote `101b0798..cb4c921b`；主审确认时间2026-12-01 18:17:27+08:00。运行时仍为101b0798+165856/reviewed-source.diff，本发布身份不改写实验来源或运行工件。 / The lead confirmed successful push on the current branch; retain the runtime base and saved patch as execution provenance, separate from publication identity. (commit `cb4c921b`)

### 发布回执文档变更 / Publication receipt documentation changes

- [docs] [docs] [完成] 持续保持报告L12、L229–L240：当前未提交措辞改为运行时101b+diff与后续发布cb4c的区分，追加真实commit/message/branch/提交时间/推送确认；本月L69、L196更新当前摘要/Git状态，L198–L219追加计划、真实回执与Diff；CHANGELOG L56–L210同步本版本完整块，保留其他历史及准备时点。 / Update the report and current-version status to distinguish runtime provenance from actual publication, preserving historical preparation text and other canonical versions. Replace only this full version block in Latest5. (local; implementation commit `cb4c921b`)

```diff
- Runtime101b0798 + reviewed patch; this version's publication is pending.
+ Runtime101b0798 + reviewed patch remains the execution source.
+ Published cb4c921b61b934ef0e857deeeb360186b22e7ec1 at2026-12-01T18:16:55+08:00.
+ Push exit0,101b0798..cb4c921b; lead confirmed2026-12-01 18:17:27+08:00.
```

- [docs] [docs] [完成] 仅同步已发生发布回执，UTF-8/围栏/Latest5与canonical全文/Archive链接/git diff --check核对；生产与原运行工件不变，本次文档回执未另行commit/push，未预填未来hash。 / Validate the three receipt documents while preserving production and run artifacts; no follow-up commit/push or future hash is asserted. (local)

## v18.3.1 (2026-11-30 21:24) - codex

### 变更摘要与当前状态 / Summary and current state

- [docs] [docs] [完成/2026-12-01最终验收] v18.3.1已由2302六阶段真实无液体Isaac结果完成验收；旧运行中/待验叙述保留当时语境，最终结算、完整指标、视频与安全观察字段限制见本版本末尾。跨月日志是同版本验收收尾，不另增代码版本；Git由主会话完成。 / Run2302 closes this version with six successful simulated phases. Historical pending records remain; the final subsection records full evidence and limits, with parent-owned Git settlement. (local)

- [eval] [exp] [完成/旧例复审] 223017的task_9b72704190044cd7于2026-11-29 23:28:10.489020+08:00结算failed；R05三阶段与R03抓取成功，R03完成2.750000s合格倾倒保持后在内部exit续接失败，最终仍持瓶、未确认安全姿态，R03归位未执行。只读DB与acceptance一致，原工件保留。 / The recorded task failed during R03 exit after a qualified pour hold. Four complete phases succeeded; R03 placement did not execute and the bottle remained held. Read-only database and acceptance agree. (local)
- [policy] [fix] [完成/实现与离线验证] 密集IK knot同时固定位置/速度/加速度时，延长局部时间并不保证可行。保留原piecewise候选，在同一候选时长下增加共享起止位置和导数的单段quintic备选，沿用原帧数搜索、离散速度/加速度和末端保持检查；实际曲线仍逐采样检查关节/工作空间/扫掠碰撞。 / Retain the dense candidate and test a same-boundary-state quintic when its discrete derivatives fail. Preserve timing search, limits, terminal hold and actual-curve qualification. (local)
- [eval] [exp] [完成/离线] 最终Isaac包740 passed,3 skipped in121.43s；新增集中6 passed,308 deselected in0.62s。原生Lula重建输入在旧续接器中拒绝，新续接36帧、最大离散v=.3962654293rad/s、a=.5880054608rad/s²、终点误差0，均在原.4/.8限制内；这是无运动时间求解证据。 / The final package and focused regressions pass. The reconstructed native input now admits a36-frame continuation within unchanged limits; this replay proves timing, not executed collision-free motion. (local)
- [eval] [exp] [运行中/2026-11-30T21:47:24.006576+08:00] 主会话已启动唯一新实例`out/labutopia-quality-20261130/v18.3.1-r05-r03-smooth-continuation-214123`，launcher2504128，源码冻结。11启动配置规范化后与223017一致，8个文件字节相同、10处路径替换；不复制旧task/DB/artifacts，原物理/任务/无字全局与腕部双窗保持。完整六阶段结算和新录像待主会话收尾。 / Parent launched the single fresh task with frozen source and equivalent inputs. A full six-phase result and the new chronological video remain pending. (local)
- [docs] [docs] [待终态/发布] 当前只补本v18.3.1与质量报告；历史条目及v18.3.0视觉工作保持。主会话待真实结果后同步CHANGELOG最近5条、只提交本次Isaac/报告/日志并推送当前feature/planning-loop。 / Parent will close the live evidence, synchronize Latest5, commit the motion work and push the current branch while preserving unrelated perception changes. (local)

### 全部Isaac修复的现行行号 / Current line ranges for all Isaac repairs

以下为当前冻结源码相对HEAD `e381ecace19ed724bd41625cc45e684e2b7431a4`的累计七文件修复；包括v18.2.2尚未提交的场景与连续性修复，供本次整体审阅，不改历史条目的当时行号。 / These are the seven-file cumulative repairs against the recorded HEAD, including the uncommitted scene and continuity work. Historical entries retain their original line references.

#### [修改] `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/scene_physics.py`

- [sense] [fix] L36-L48：可选tube cooking值验证；L60-L99：8个标签复制至实际动态刚体、保持世界变换/UV/material并在session隐藏旧标签；L102-L129：解析可见固定支架并仅写session triangle collision。 / Validate optional cooking values, attach visual labels to actual rigid bodies with appearance preserved, and author explicit fixed-support collision in the session layer. (local)
- [sense] [fix] L165-L178、L214-L225：预解析并应用五支架/六管cooking，记录真实对象路径及配置；L242-L243：runtime RigidPrim读取禁止重写xform和contact/sleep初始化。质量、摩擦、源scale和外部USD保持。 / Resolve and report support/cooking targets before authoring; non-mutating runtime views preserve source transforms and sleep behavior. (local)

```diff
- # BottleLabel is a sibling of the moving rigid body; rack support meshes have no collider.
+ local = cache.GetLocalToWorldTransform(label) * cache.GetLocalToWorldTransform(body).GetInverse()
+ Sdf.CopySpec(composed, label.GetPath(), stage.GetSessionLayer(), path)
+ xform.ClearXformOpOrder(); xform.AddTransformOp(opSuffix="rigidAttachment").Set(local)
+ UsdGeom.Imageable(label).MakeInvisible()
+ UsdPhysics.CollisionAPI.Apply(prim).CreateCollisionEnabledAttr(True)
+ UsdPhysics.MeshCollisionAPI.Apply(prim).CreateApproximationAttr("none")
- RigidPrim(prim_paths_expr=path)
+ RigidPrim(prim_paths_expr=path, reset_xform_properties=False, prepare_contact_sensors=False)
```

#### [修改] `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py`

- [policy] [fix] L23、L159-L170、L258-L293：BPoly导入、实物tip/瓶身旋转插值及已发命令C2续接；新quintic备选位于L276-L288，保留原候选优先与离散历史/尾端检查。 / Add physical-tip interpolation and issued-command continuation; the new fallback preserves the original candidate priority and derivative checks. (local)
- [policy] [fix] L811、L816、L1843-L1846、L1914-L1920：高位直立平移→同tip倾斜→倾斜下降/保持/抬升→高位回正，派生瓶口用于整条相关几何而非只替换process。 / Separate high translation and tip-pivot rotation and use a consistent derived opening feature along the relevant route. (local)
- [sense] [fix] L1093：SingleRigidPrim读取保留刚体xform。 / Keep body readback from reauthoring transforms. (local)
- [policy] [fix] L1945-L1946、L1957-L2018：pour/place复用阶段连续时间化；按stage/attached/contact/rotation和hold分组，保留open/close/release停点，实际插值全程检查并保留已释放物体位置。 / Extend stage-continuous timing to pour/place while preserving contact/release boundaries and validating interpolated geometry. (local)
- [policy] [fix] L2032、L2061-L2065、L2078-L2089、L2150-L2151：带tool_frame的pour使用tip插值和完整姿态局部精修；仅成功/有限/界内/近邻primary作seed，最终delta与扫掠仍从实测q检查。 / Preserve full-pose refinement and use only a valid nearby primary seed, retaining measured-state continuity and swept checks. (local)
- [policy] [fix] L2545-L2637、L3147-L3150、L3194-L3199、L3231、L3281-L3287：最多.5s名义前瞻、每.1s实测抓持更新，接续已发命令v/a，几何到位且连续hold后收敛；place纠偏重新时间化，发命令前再次检查实测→命令扫掠。 / Fresh short-window tracking carries derivatives, measures arrival/hold, retimes placement correction and rechecks the issued swept segment. (local)
- [policy] [fix] L3028-L3037：新pour入口仅回看原2dt新鲜度内的真实raw双侧载荷，保存timestamp/load；首actualstep恢复普通窗口，旧/未来/单侧/他物/零载荷不许可动作。 / Bootstrap actual fresh bilateral entry evidence without stepping or weakening ongoing contact qualification. (local)

```diff
- # Pour/place independently stop at every dense IK waypoint.
+ elif operation in {"pour", "place"}: self._time_phase_route(route)
+ # Split on actual hold, contact, release and rotation boundaries; validate actual retimed samples.
- for sample in interpolate_pose(previous_pose, pose):
+ samples = interpolate_tool_pose(previous_pose, pose, tcp_from_object, tip) if path_tool_frame else interpolate_pose(previous_pose, pose)
- force_local = operation == "stir" and stage == "process"
+ pour_refinement = operation == "pour" and path_tool_frame is not None
+ force_local = (operation == "stir" and stage == "process") or pour_refinement
+ local_seed = primary_goal if valid_nearby_primary_for_pour else joints
- # Freeze the attachment for a complete long stage.
+ relation = np.linalg.inv(self.tcp(start)) @ self.observed_pose(source)
+ # Requalify after at most .1s, preserve issued-command v/a, and count only measured aligned hold.
+ contact_window.start = float(self.world.current_time) - 2 * self.dt
+ contact_window.capture(require_raw_frame=True)
```

```diff
- samples = BPoly.from_derivatives(knots * duration, derivatives)(times)
- # Reject/grow duration when the dense knot candidate violates discrete v/a.
+ for clock, boundary in ((knots * duration, derivatives),
+                         ([0., duration], [derivatives[0], derivatives[-1]])):
+     samples = BPoly.from_derivatives(clock, boundary)(times)
+     commands = np.vstack([history[-3:], samples,
+                           *([samples[-1], samples[-1]] if stop_at_end else [])])
+     speeds = np.diff(commands, axis=0) / dt
+     accelerations = np.diff(speeds, axis=0) / dt
+     if (np.max(np.abs(speeds)) <= velocity_limit + 1e-10
+             and np.max(np.abs(accelerations)) <= acceleration_limit + 1e-10):
+         return samples, times / duration
# Actual code retains original numerical limits and the same frame search.
# Caller still checks every new interior sample and measured-to-command sweep.
```

关键Diff为聚焦摘录，条件名称的解释性缩写不替代实际源码；完整精确Diff在新run的`reviewed-source.diff`，本次相对223017增量在`smooth-continuation-update.diff`。 / These focused excerpts explain the change; the saved full and incremental source diffs are the exact implementation record.

#### [修改] 配置 / Configuration

- [env] [tune] `examples/forge-adapters/isaacsim_lab/configs/labutopia-ridgebase-physics.json` L9-L26：test_tube cooking六值128/128/1%/.0001m/2000000/shrinkWrap=true，以及五个明确可见rack支架；`configs/labutopia-ridgebase-elevated-motion.json` L16：direct排在staged回退前，其余阈值不改。 / Add measured optional tube cooking and explicit supports; prefer qualified direct acquisition with staged fallback and unchanged remaining thresholds. (local)

```diff
- "acquire_route_strategies": ["staged"]
+ "acquire_route_strategies": ["direct", "staged"]
+ "convex_decompositions": [{"asset_type": "test_tube", "hull_vertex_limit": 128,
+   "max_convex_hulls": 128, "error_percentage": 1.0, "min_thickness": 0.0001,
+   "voxel_resolution": 2000000, "shrink_wrap": true}]
+ "static_collision_meshes": [rack_1939, rack_1943, rack_1942, rack_1940, rack_1941]
```

#### [修改] 测试 / Tests

- [eval] [fix] `examples/forge-adapters/isaacsim_lab/tests/test_scene_physics.py` L106-L274：真实USD标签世界点/旋转/非均匀scale/reset-stack/UV/material/重复初始化、session固定支架、cooking输入与mass/material/xform保留、runtime非重写读取。 / Cover real USD visual inheritance, explicit support collision, cooking inputs and non-mutating views. (local)
- [eval] [fix] `examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py` L273-L284、L292、L323-L325、L345-L351、L388-L430、L442：七段倒液几何、fixture转发新私有参数、仅exit注入原失败；L2263-L2350：完整姿态早停/seed与真实扫掠回归；L4398-L4449、L4496-L4504：派生tip一致性与exit拒绝。 / Update geometry and fixture ownership and cover warm-start refinement, seed selection, swept rejection and consistent derived features. (local)
- [eval] [fix] 同测试文件L4521-L4871：hold/contact/release分组、插值内点碰撞、入口fresh与六类无效raw零命令拒绝、持续滑移/servo滞后/有限到位/连续hold、workspace/collision/cancel/contact失败及body读取；L4874-L5025：六个新增参数化用例覆盖R03重建续接、合成半速终点停稳、原piecewise优先、无解拒绝、新quintic内点越界/碰撞均在零命令前拒绝。 / Execution regressions cover drift, servo lag, measured hold and preserved stops; six new cases verify the fallback and actual-interior rejection before motion. (local)
- [eval] [fix] `examples/forge-adapters/isaacsim_lab/tests/test_ridgebase_elevated.py` L79-L80：明确允许direct优先后仍逐值对比其他motion阈值。 / Assert the intended route preference while retaining comparison of all other motion settings. (local)

```diff
- assert new_motion == old_motion
+ assert new_motion.pop("acquire_route_strategies") == ["direct", "staged"]
+ assert old_motion.pop("acquire_route_strategies") == ["staged"]
+ assert new_motion == old_motion
+ samples, _ = continued_joint_path(reconstructed_points, history, 1/60, .4, .8, 12000, .5, stop_at_end=False)
+ assert len(samples) == 36
+ # Check v/a including issued history and terminal holds; check actual fallback interiors.
+ assert not commands and model.world.steps == 0  # Invalid actual interior rejected.
```

### 架构归属与验收边界 / Ownership and acceptance boundaries

- [policy] [refactor] Agent/Tool/domain仍拥有倒液/归位语义及opaque引用；USD、PhysX、标签、cooking、IK与时间插值属于Isaac Adapter。Provider替换不要求上层识别USD路径、SDK对象或quintic机制；没有扩张公共Tool contract。 / Stable task semantics remain above the Adapter; provider-specific geometry and timing stay private and replaceable behind existing ports. (local)
- [policy] [fix] Runtime/Coordinator独占生命周期、取消、预算、结算与恢复。新增插值没有shadow scheduler/store，也未新增hash、冻结contract或gate；既有碰撞/接触/速度/取消控制保留。 / Lifecycle ownership and existing safety checks remain intact without a parallel state machine or speculative defensive mechanism. (local)
- [eval] [exp] 最小泄漏/失败回归是替代RigidPrim view不改xform，以及quintic实际内点越界/碰撞在零命令前拒绝；证据链为原capture/readiness/feedback→只读重建→源码修复→740项包回归→新实例fresh准备与执行回执。Contract/fixture、Provider原生与live执行分别判定，不用离线通过替代任务成功。 / Replacement-view and real-interior tests expose the relevant boundary failures. Fixture, native-provider and live-task evidence remain distinct along one recorded chain. (local)
- [eval] [exp] 原223017比较只用四个两侧都完整成功的阶段；R05 pour停顿63→16但关节行程12.900→15.865rad（+22.980%），R03失败pour26.383s不参与完整阶段提速比较。五片原始全局/腕部视频已按receipt顺序拼成2560×960/60fps/8620帧/143.666667s，PTS/帧数/完整解码通过，无卡片/文字/额外帧。 / The comparison preserves adverse travel changes and excludes the partial failed phase from full-phase timing claims; all five actual clips are retained. (local)
- [eval] [exp] 旧原生场景测量支持8标签、5rack碰撞与6tube cooking；试管precision观测不覆盖World.reset前期且单管1950角度未改善。新任务不模拟液体、不执行硬件；完整六阶段结算、归位、安全姿态、双窗画面与同定义实测仍待结果。 / Native scene findings retain their observation limits, and the fresh simulation still requires complete motion and settlement evidence. (local)

### 验证命令与复现 / Validation and reproduction

- [eval] [exp] 新run的`package-tests.log`记录740 passed,3 skipped in121.43s，`focused-tests.log`记录6 passed，`old-regression.log`和`continuation-replay.json`记录旧拒绝→新36帧，`preparation-review.json`记录11配置等价，`launch-receipt.json`记录主会话唯一启动。完整源码与增量均为普通diff；无固定task seed、无训练/checkpoint变化。 / Saved logs, replay, normalized inputs and launch receipt identify the validated code and independent task; no training state or fixed runner seed is involved. (local)

```bash
PYTHONPATH=.:examples/forge-adapters/robotwin20/src:examples/forge-adapters/scene-understanding-http/src:examples/forge-adapters/isaacsim_lab/src:examples/forge-skills/pick-place-workflow/src .venv/bin/python -m pytest -q examples/forge-adapters/isaacsim_lab/tests --tb=short
PYTHONPATH=examples/forge-adapters/isaacsim_lab/src .venv/bin/python -m pytest -q examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py -k 'continued_joint_path or smooth_continuation_fallback'
git diff --check -- examples/forge-adapters/isaacsim_lab docs/forge/LABUTOPIA_SCENE_MOTION_QUALITY_20261129.md changelog/2026-11_part5.md
# Fresh simulation was already launched by the parent at21:47:24+08:00; do not launch a duplicate.
```

### 文档与Git / Documentation and publication

- [docs] [docs] `docs/forge/LABUTOPIA_SCENE_MOTION_QUALITY_20261129.md` L1-L261为新增质量报告；L3-L5、L155-L203记录旧终态/比较/视频/诊断，本轮更新L3、L189并新增L205-L261的740项结果、现行七文件范围与唯一新启动，运行终态后继续追加。 / The new report separates the settled old run, current implementation validation and pending fresh execution; this update changes its status and adds the validated repair and fresh launch. (local)
- [chore] [docs] 新提交hash待主会话完成真实终态、最终review与Git提交后补；当前source HEAD为`e381ecace19ed724bd41625cc45e684e2b7431a4`，branch=`feature/planning-loop`。本条不声称已提交/推送，不改历史v18.2.2与无关v18.3.0。 / The parent will record the actual commit and push after final acceptance; historical and concurrent work remains intact. (local)

### 214123终态追加：R05碰撞，版本保持开放 / Fresh failure and open acceptance

- [eval] [exp] [完成/终态核对] 21:47唯一启动记录保留；task_106dbea6c2594226于2026-11-30 22:07:04.750221+08:00结算failed，`terminal-summary.json`确认只读DB与acceptance一致。R05 acquire成功，process反馈为`payload_collision`，payload overlap TargetBeaker/Model/mesh；实测连续合格hold仅.0666666701s、process_completed=false。 / The fresh task failed during R05 pour after successful acquisition. Persisted evidence agrees, and the collision prevented completion of the measured hold. (local)
- [eval] [exp] [未通过/六阶段验收] 最终holding、returned_to_safe_pose=false、observation_ready=false；R05归位及R03均未执行。该碰撞失败不同于原223017 R03 exit的execution_bound_reached，未到达R03不能证明该时间边界已在live通过；740项包回归与36帧无运动时间复放仅保留原范围结论。 / The bottle remained held without a confirmed safe return. This failure does not reach or validate the earlier R03 timing boundary; full-task acceptance remains open. (local)
- [docs] [docs] [追加/诊断继续] 质量报告L3-L5更新当前状态，L263-L269追加实际新终态、原始失败反馈和已存在终态摘要；保留全部启动历史。主会话诊断新的碰撞路线，另一证据流程继续生成本轮精确指标/完整视频，核验落盘后再链接。此追加没有代码/config修改，没有宣称整体完成或新提交。 / Append the verified outcome while preserving launch history. Further diagnosis, terminal metrics and video review continue; no source change or overall completion is claimed. (local)

- [policy] [fix] [计划/待无运动重放与主审下发] 仅调整`examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py`的`continued_joint_path`及对应测试：当前每个frames依次测试piecewise/quintic，会让较小frames的quintic抢先于稍长frames本可行的原piecewise，改变原成功路线。计划先完整执行原piecewise帧数搜索，只有全搜索无解才按同一帧数序列搜索quintic；新增真实窗口回归，验证原piecewise需要加长时仍返回原输出。主会话等待无运动窗口重放后再下发实现；此时仅记计划，不改代码，安全阈值、几何、配置和生命周期保持。 / Limit the planned change to `continued_joint_path` and its tests. Interleaved candidates currently let a shorter-duration quintic preempt a feasible longer-duration original curve. Search the complete original piecewise frame sequence first, then use the same sequence for quintic only if that search fails. Add a recorded-window regression preserving the original output when it needs more frames. Implementation awaits the parent's no-motion replay review; safety limits, geometry, configuration and lifecycle remain unchanged. (local)

### 候选选择无运动复放与214123视频 / Candidate replay and failed-run video

- [eval] [exp] [完成/无运动取证] `214123/candidate-selection-analysis.json`对355个保存readiness窗口复放，214123冻结候选函数355/355与保存全部采样完全相同、最大误差0；45窗口选择endpoint quintic并抢先替换稍长时长可行的原dense。原dense在全部355个当前输入上均能在原预算内找到解，含其余310窗口。 / All355 reconstructed timing windows reproduce the saved samples exactly. In45 cases the endpoint quintic preempts a feasible later dense candidate; dense-only timing qualifies all355 recorded inputs within the existing budget. (local)
- [eval] [exp] [完成/边界明确] 首例为transport旋转geometry_group1/window21、名义progress125→155：当前quintic30帧，原dense36帧；首6命令最大关节差.003251823012958rad，101个归一进度比较点最大差.003816626192019rad，终点差0。history来自保存窗口前最多6条命令及控制流重建，未持久化独立已发日志；每个输入独立复放，无Isaac/FK/IK/碰撞重放，不生成替代未来物理状态，也不证明本次碰撞直接因果。 / The first preemption changes early and intermediate joint commands despite equal endpoints. Reconstructed histories and independent no-motion timing replay establish candidate replacement, not Cartesian clearance or collision causation. (local)
- [policy] [fix] [计划/主审已下发，待实现验证] 主会话已依据上述取证下发原piecewise完整搜索优先、仅全搜索无解后运行quintic同序列搜索及真实窗口回归；源码和测试结果待后续交接。安全阈值、几何、配置、接触与Runtime生命周期保持，尚无新实例成功结论。 / Parent has assigned the two-stage search and recorded-window regression; implementation validation and a new full-task result remain pending without changing safety or lifecycle settings. (local)
- [eval] [exp] [完成/214123终态产物] 本目录`measured-motion.json`记录R05 acquire完整21.183334s/7.644922rad；失败process仅35.483335s/9.060488rad、TCP.761269m、near-stop3，为partial描述，不比较完整倒液提速。两段真实视频按receipt合并为`R05_R03_场景与轨迹修复_全局与腕部.mp4`，2560×960/60fps/3402帧/56.7s，manifest帧数/PTS/完整解码通过，decode exit0，无字卡或额外帧；任务failed且仍持瓶，R03未执行。 / The failed pour metrics are partial. Both actual R05 clips are retained and validated; the task remained failed and no R03 motion occurred. (local)

### 原路线完整搜索优先：实现与741项回归 / Full-search priority and741-test validation

- [policy] [fix] [完成/实现，待新实跑] `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py` L266-L290：保存initial_frames，以endpoint_only=False完整搜索原piecewise；仅全部帧数无解后，endpoint_only=True从相同initial_frames按相同增长/预算搜索quintic。主会话已核对实现符合既定设计。起止状态、离散history/末端保持、v/a阈值和调用方关节/工作空间/扫掠碰撞检查保持。 / Exhaust the original piecewise search before restarting the identical frame sequence for the endpoint fallback. Parent reviewed the implementation; boundary states, limits and actual-curve admission remain unchanged. (local)
- [eval] [fix] [完成] `examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py` L4915-L4920、L4962-L4975：确认原完整搜索失败才进入endpoint且两搜索时长序列相同；L5006-L5009：仅将合成内点失败fixture的局部续接预算设480，使dense需792帧而endpoint381帧可行，保留实际内点workspace/collision零命令拒绝。该480不改生产或已准备整路线预算。 / Verify complete-search ordering and equal frame sequences; bound only the synthetic continuation so the fallback interior rejection remains exercised without changing production budgets. (local)
- [eval] [fix] [完成/真实窗口red→green] 同测试L5039-L5082加入214123真实R05旋转window21输入与逐值回归；交错实现因返回30而非36帧产生1failed，修复后只尝试原dense30/36帧，36帧输出及clock与独立原dense计算array_equal。输入history仍属控制流重建，未扩大为碰撞因果或真实物理回放结论。 / A recorded-window regression fails on the interleaved search and passes with exact original36-frame samples and clock; reconstruction limits remain explicit. (local)
- [eval] [exp] [完成/最终离线] `out/v18.3.1-priority-review-222224/package-tests.log`记录741 passed,3 skipped in120.56s，`focused-tests.log`记录7 passed,308 deselected in0.94s，`priority-red-regression.log`保存旧实现1failed。这些结果更新实现验收，不代替新实例完整六阶段结算。该目录后续窗口replay收据尚待落盘核对；下一fresh任务由主会话和证据流程准备，启动路径/PID待主会话确认。 / Final package and focused tests pass, with the old failure retained. Additional replay receipts and the next parent-owned fresh launch remain pending. (local)

```diff
- frames = max(6, math.ceil(duration / dt))
- while frames <= max_frames:
-     for clock, boundary in ((knots * duration, derivatives),
-                             ([0., duration], [derivatives[0], derivatives[-1]])):
+ initial_frames = max(6, math.ceil(duration / dt))
+ for endpoint_only in (False, True):
+     frames = initial_frames
+     while frames <= max_frames:
+         clock, boundary = (([0., duration], [derivatives[0], derivatives[-1]])
+                            if endpoint_only else (knots * duration, derivatives))
         # Existing history, endpoint hold and discrete v/a validation remain.
+        # Advance frames inside this complete candidate-family search.
```

以上为相对214123冻结版本的局部Diff；旧报告整表行号仍指该运行的冻结源码，本次函数之后未改逻辑仅后移2行。真实实现与测试读取核对后记录，无文档代理源码/config修改；v18.3.1继续开放，CHANGELOG同步与Git仍由主会话负责。 / The local diff is relative to the failed run's frozen source. Downstream production logic only shifts by two lines; the documentation agent makes no source edits or publication claim.

### 两级搜索最终时间复放收据 / Final no-motion timing receipt

- [eval] [exp] [完成/无运动复放] 主会话执行并校验`out/v18.3.1-priority-review-222224/final-timing-replay.json`：R03 exit在优先级修复前后均36帧、vmax=.39626542933674624rad/s、amax=.5880054607620977rad/s²、endpoint_error=0；保留前次fallback的可行时间结果。 / The parent-run timing replay preserves the36-frame R03 continuation and its bounded derivatives with zero endpoint error. (local)
- [eval] [exp] [完成/原路线恢复] R05真实旋转window21由交错候选30帧改为原dense36帧，current vmax=.30575905219757615rad/s、amax=.6629173637205277rad/s²、endpoint_error=0；36帧逐值原dense回归已在741项包结果内通过。该收据只重放保存的重建输入，没有碰撞或物理验证，不能据此认定214123碰撞因果或新实例成功。 / The R05 window returns the original36-frame curve within the existing limits; this receipt is timing-only and adds no collision or physical execution evidence. (local)
- [eval] [exp] [准备中/未启动] 下一独立实例预计目录`out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2250`，仍由证据流程准备，尚无唯一启动回执或PID，不宣称已运行；实际路径与启动信息待主会话确认，v18.3.1保持开放。 / The next independent task is being prepared at the anticipated directory and has not launched; its actual launch receipt and full outcome remain pending. (local)

### 2250唯一启动：真实结果待结算 / Single fresh launch, outcome pending

- [eval] [exp] [完成/启动 2026-11-30T22:55:50.069727+08:00] 主会话唯一启动`out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2250`，launcher2575918，`launch-receipt.json`已落盘。准备期未启动描述保留为当时状态；此后由主会话监测，不重复创建或启动实例。 / Parent launched the single fresh task with its recorded PID and receipt; earlier preparation statements remain historical, and the parent owns live monitoring. (local)
- [eval] [exp] [完成/启动输入核对] 主会话独立核对11启动输入规范化全等、当前七文件diff等于冻结快照；`preparation-review.json`保存冻结文件/完整及priority增量diff引用，启动前无旧DB/artifacts，`resources-preparation.json`记录22:55:50.042106无旧仿真实例。741项包回归、7项集中及最终无运动时间复放沿用已记录结果，不替代真实六阶段。 / Equivalent inputs, frozen source and clean prelaunch state identify this independent run; offline tests and timing replay remain separate from live execution. (local)
- [eval] [exp] [运行中/未验收] 当前只确认唯一启动，尚无六阶段终态或新视频验收结论。物理/几何/接触/速度/生命周期设置保持已审版本；v18.3.1继续开放，主会话负责实际反馈、终态证据、最终review与Git发布。 / Only launch is established. The full-task result and final evidence remain pending under the reviewed settings and parent-owned acceptance. (local)

- [eval] [exp] [完成/2302准备与唯一启动 2026-11-30T23:07:07.611915+08:00] 主会话核对2250未进入动作：acceptance controller=blocked，task_a341668a5f7e4b82为awaiting_replan、terminal_at=null，原因node_turn_incomplete:pour_r05.prepare_grasp_task_affordance:node_selection_no_progress；完成3个query，无phase feedback/video，host已退出，不能称任务failed终态。保留2250全部记录，已另建全新dense-priority-2302，仅在启动指令追加ready只查询、取得选项后必须select完成当前节点（准备节点不可只ready后返回）的澄清。不改源码、安全阈值、物理或generic Runtime；主会话完成review并唯一启动，launcher2590398，真实任务结果待结算。 / Run2250 issued no motion: its controller blocked on node-selection no-progress after three queries, while the task remains awaiting_replan with no terminal timestamp or phase evidence. Preserve it and use a separate2302 run with only an explicit ready/select instruction. Parent reviewed and launched that fresh task once; source, safety limits, physics and generic Runtime remain unchanged, and live acceptance is pending. (local)

- [eval] [exp] [完成/2302输入与启动收据] `out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/preparation-review.json`记录10输入规范化全等，command仅运行路径与指定ready/select指令追加不同，完整/priority源码diff与冻结快照相同且无旧DB/artifacts。`launch-receipt.json`确认23:07:07.611915+08唯一启动/PID2590398；`resources-preparation.json`在23:07:07.588064记录无旧仿真实例。741项包回归、7项集中及最终无运动复放沿用，不能代替本次真实六阶段结算；主会话监测，v18.3.1保持开放。 / Preparation records equivalent inputs, the sole prompt clarification, frozen source and clean state; launch and resource receipts identify the single run. Prior validation remains scoped to tests and timing replay while live acceptance stays open. (local)


### 2026-12-01最终验收收尾 / Final acceptance closeout

- [eval] [exp] [完成/终态] `out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/terminal-summary.json`确认task_7966b3694bdd4bf0于**2026-12-01 00:01:20.770459+08:00**结算succeeded、task_complete=true，DB与acceptance一致。R05→R03各acquire/pour/place共6/6 succeeded、每子任务一个动作、最终empty、fault_trigger_count=0。本条完成既有v18.3.1验收，12月不新增代码版本。 / Run2302 settles the existing version with all six phases succeeded, one action per subtask and final empty possession. (local)
- [eval] [exp] [完成/恢复范围] recovery-timeline保留R05后、R03动作前一次query失败/scene refresh replan；6个revision中排除initial后1次计原预算4，无动作重试。223017/214123失败与2250未动作awaiting_replan独立保留；旧待验语句是历史状态。 / One query/scene-refresh recovery occurred without repeating motion; earlier outcomes remain intact. (local)
- [eval] [exp] [完成/时间口径] 23:07:07.611915启动至次日00:01:20.770459终态为54分13.158544秒墙钟；下表仅六阶段feedback有效首末时戳差，排除候选/IK/碰撞规划、Agent及恢复等待，不作端到端加速断言。 / The wall-clock session lasted54min13.158544s; table durations cover simulation motion only, without an end-to-end speedup claim. (local)

`motion-comparison.json`与`measured-motion.json`同口径比较旧143036和新2302全部成功阶段，每递增时戳取首样本。近停定义为最大关节区间速度<.005rad/s连续≥3区间，包括必要hold。 / All complete phases are compared without selecting favorable attempts; near-stop counts include required holds.

| 完整阶段 / Complete phase | 仿真运动秒 / Motion s | 关节行程 rad / Joint travel | TCP路径 m / TCP path | 近停区间 / Near stops |
|---|---:|---:|---:|---:|
| R05 acquire | 35.183 → 21.183 | 13.173 → 7.645 | 0.918789 → 0.741297 | 7 → 4 |
| R05 pour | 59.333 → 57.383 | 12.900 → 15.865 | 1.031890 → 1.100482 | 63 → 16 |
| R05 place | 24.233 → 14.050 | 4.218 → 4.371 | 0.560093 → 0.560102 | 27 → 4 |
| R03 acquire | 61.583 → 24.583 | 16.958 → 5.402 | 1.070933 → 0.883282 | 8 → 4 |
| R03 pour | 65.367 → 32.083 | 15.066 → 11.259 | 1.127540 → 0.962813 | 107 → 4 |
| R03 place | 32.067 → 11.983 | 5.746 → 4.071 | 0.708229 → 0.381536 | 41 → 4 |

- [eval] [exp] [完成/总体与不利指标] 运动合计277.766681→161.266675s（−41.942%），关节68.060374→48.612934rad（−28.574%），TCP5.417473→4.629512m（−14.545%），近停253→36（−85.771%）。保留R05倾倒关节+22.980%、TCP+6.647%与16个近停；R05归位关节+3.623%、TCP+0.001696%，不得称所有指标均改善。 / Aggregate motion improves while the R05 regressions and residual stops remain. (local)

| 完整阶段 / Complete phase | 实测峰值速度 rad/s / Peak velocity | 实测峰值加速度 rad/s² / Peak acceleration |
|---|---:|---:|
| R05 acquire | 0.399902 → 0.394592 | 0.551891 → 0.607896 |
| R05 pour | 0.282980 → 0.290709 | 0.803375 → 0.789642 |
| R05 place | 0.112503 → 0.213168 | 0.793934 → 0.555754 |
| R03 acquire | 0.387146 → 0.339260 | 0.689120 → 0.547600 |
| R03 pour | 0.281510 → 0.396101 | 0.800371 → 0.786638 |
| R03 place | 0.186038 → 0.324955 | 0.799942 → 0.499535 |

- [eval] [exp] [完成/速度口径] 本轮实测v峰值<.4rad/s、a峰值<.8rad/s²；R05抓取a峰值仍+10.148%。峰值只描述记录，不单独证明平滑度；速度、碰撞、接触、取消与生命周期条件未放宽。 / Recorded peaks remain below existing bounds; increased R05 acquire acceleration is retained rather than treated as a standalone smoothness verdict. (local)
- [eval] [exp] [完成/保持归位] phase-evidence中R05/R03合格且最长连续hold分别2.716666808/2.750000143s（164/166有效样本），均process_completed=true、motion_goal_reached。Place位置误差0.154048/0.012589mm、旋转误差.000517693/.000306284rad；capability summary均succeeded、outcome_known、evidence complete、phase none、empty、requires_replan=false。 / Both qualified holds and placements completed with measured return errors and empty possession. (local)
- [eval] [exp] [完成/安全字段限制] 六phase的feedback_tail.returned_to_safe_pose=false、observation_ready=false，不能把任务succeeded或空爪归位扩大为专用安全观察姿态已就绪。 / All six feedback tails leave dedicated safety/readiness fields false; completion does not establish those states. (local)
- [eval] [exp] [完成/视频] 本轮`R05_R03_场景与轨迹修复_全局与腕部.mp4`按回执顺序合并6段真实phase，1272+3444+844+1476+1926+720=9682帧，2560×960/60fps/161.366667s；只录动作、不含54分钟规划等待，无说明卡/覆盖/补帧且腕部方向保持。manifest packet9682、PTS误差≤3.333333467e-7s、decode exit0/validation passed；主会话已查看最终双视角空爪。 / The complete six-phase video passes frame, timestamp and full-decode checks, excludes background waits and adds no visual material. (local)
- [eval] [exp] [完成/最终审查] 741 passed,3 skipped in120.56s；集中7 passed,308 deselected in0.94s。主会话亲读日志并复核源码/新增回归，未发现未解决Blocker/Major；七文件diff等于2302/reviewed-source.diff，完整搜索phase_motion.py L258-L293（优先级L266-L290）、真实窗口test_phase_motion.py L5039-L5082，后续原表行号只顺延2。仅改Isaac Adapter，公共Tool/Runtime/Coordinator生命周期不变，不新增门禁。 / Final regression and parent review support the frozen seven-file implementation without unresolved Blocker/Major findings or public lifecycle changes. (local)
- [docs] [docs] [完成/文档与范围] 报告补终态、全部比较、保持/归位、安全字段和完整视频链接；12月先写计划，再同步本版本与Latest5，v18.3.0视觉计划原文保持。无液体/无硬件，liquid_amount=unmeasured、transfer_verified=false，不推定真实转液、全几何普遍无穿透或硬件可用；保留单管1950与R05不利指标。 / The report and logs close scoped simulation acceptance, retaining adverse results and no-liquid/no-hardware limits while preserving the perception plan. (local)

```diff
- 当前只确认2302启动；真实六阶段与完整视频待验，v18.3.1保持开放。
+ 2302于2026-12-01 00:01:20.770459+08:00结算succeeded，6/6成功且最终empty。
+ 连续hold R05=2.716666808s / R03=2.750000143s；9682帧完整动作视频通过核验。
+ 安全观察专用字段仍false；R05不利行程及无液体/无硬件范围继续保留。
```

完成标记只更新当前验收结论，不改写旧准备/失败/待验段。详细文档行号与跨月收尾见`changelog/2026-12.md`；实际Git commit/push回执见下。 / Acceptance closes with historical records intact; the December log records document ranges and the publication receipt follows.

### Git提交与推送回执 / Git commit and push receipt

- [chore] [chore] [完成/提交] Commit: `cbf09c1157ada0f52606dc0d3a44b1f0e8463ce0`；message: `v18.3.1: [env] 修复LabUtopia场景碰撞和连续运动并完成双瓶验证`。 / The parent committed the reviewed implementation and report under this version. (commit `cbf09c11`)
- [chore] [chore] [完成/推送] Branch: `feature/planning-loop`；`git push origin feature/planning-loop` exit0，远端范围`e381ecac..cbf09c11`；主会话确认时间2026-12-01 08:02:01+08:00。运行时仍为e381基底+2302/reviewed-source.diff；本回执不混淆验证来源与发布提交。 / The parent confirmed the successful push on the current branch; validation remains tied to the recorded runtime base and reviewed patch. (commit `cbf09c11`)

## v18.3.0 (2026-11-29 19:40) - codex

### 计划 / Plan

- [sense] [feat] [计划] 在视觉metric所属Adapter中增加可选深度连通前景分离能力，预计修改single_view_perception.py、新增depth_foreground.py，并扩展perception_profile.py；具体算法先经主审确定并用原head/front真实采集验证，当前仅记录计划。 / Plan optional depth-connected foreground separation in the owning visual metric Adapter; implementation awaits the reviewed algorithm and measured head/front validation. (local)
- [data] [feat] [计划] 保留raw mask/cloud与分离残差sidecar证据，effective instance_mask供现有碰撞路径消费；完整depth complement继续保留排除点的环境碰撞信息，不能把分离等同于删除障碍。 / Retain raw masks/clouds and residual evidence, feed effective instance masks to the existing collision path, and preserve excluded points through the full-depth complement. (local)
- [sense] [feat] [计划] 配置经perception_profile及stack专用perception profile显式启用并在host正确选择；不含可选设置的旧profiles保持原行为。预计对应tests、接续文档及完整双语日志同步更新。 / Enable the capability explicitly through the stack perception profile and host composition while preserving behavior for profiles without the optional setting. (local)
- [model] [docs] [计划] Core/Coordinator继续拥有任务语义、可信意图和结算；Adapter拥有视觉分离/几何/来源，Runtime拥有运动/取消。公共Tool schema、支撑足迹阈值和运动门禁不变；不新增hash/gate或并行状态所有者。 / Preserve domain, geometry and lifecycle ownership without changing public schemas, support-footprint limits or motion admission. (local)
- [eval] [exp] [计划] 失败边界包括稀疏/无效深度、连通前景歧义和有效mask不足，具体处理随算法裁决；先做真实保存采集的无运动测量及原行为回归，记录源commit/profile/seed/capture/frame/calibration/参数/结果，独立timestamp目录不覆盖原artifact。 / Validate failure behavior and legacy compatibility with no-motion replay of real captures and reproducible provenance in new output directories. (local)
- [chore] [docs] [计划] 本执行代理不提交/推送；当前只追加本节，等待主审下发具体算法后编码，不修改其他任务产物。 / Only this plan is appended now; implementation and publication remain subject to the parent task's explicit scope. (local)

- [sense] [feat] [计划补充] 主审批准4邻域深度连通算法，depth_jump_m=.01、minimum_dominant_fraction=.9；仅移除全部位于原mask单像素边缘、有直连主分量断边且所有断边更远的背景分量，其他侧面/近侧/无邻接分量保留。并列或无主分量保持原mask并记录ambiguous_retained；不依赖world Z/类别/actor，不增加公共derived kind。 / Approved depth-component policy removes only evidenced farther boundary components and retains other surfaces or ambiguous masks. (local)
- [data] [fix] [计划补充] 已有派生refs仅按entity生成且store可覆盖；同capture重跑新分离会改写旧准备引用的点云，Git不管理运行工件。仅启用分离时使用一次infer普通uuid派生后缀，raw/effective/residual各自独立，回滚只删本轮；disabled路径不变。 / Use ordinary unique run IDs only for opt-in derived artifacts to prevent overwriting evidence still referenced by older preparation; preserve legacy IDs when disabled. (local)

## v18.2.2 (2026-11-29 19:43) - codex

### 计划 / Plan

- [eval] [exp] [完成] 从已成功的143036运行profile实际加载USD，审计全部lab:asset_type的可见性、刚体owner、有效碰撞、近似及过滤引用；新独立out/labutopia-quality-20261129目录保存源配置/HEAD/环境与结果，不改历史out或外部LabUtopia资产，不全场打开碰撞。 / Load the successful 143036 scene and audit visibility, rigid owners, active collision geometry, approximations and filter targets in a new output directory; preserve original assets and avoid blanket collision enabling. (local)
- [sense] [fix] [完成] 修复BottleLabel与动态Model/mesh为兄弟导致脱离的已知缺陷：scene_physics.py在session层将标签绑定到实际刚体，保持初始世界姿态、UV、材质和单一可见实例，不新增刚体或碰撞。真实USD无运动测试覆盖平移、旋转与重复初始化。 / Attach detached bottle labels to their actual rigid body in the session layer, preserving world pose, UVs, material and one visible instance; verify translation, rotation and idempotence without motion. (local)
- [policy] [fix] [完成] 标签与审计完成后在Adapter完善pour/place阶段连续时间化，完整验证retimed轨迹，保留接触/hold/release边界；研究直立运输后绕合格tip倾倒与回正、可行direct优先且staged回退。纠偏必须从实测状态有界衔接，存在歧义先交主审；不放宽碰撞/接触/运动阈值。 / After the scene work, retime pour/place with complete trajectory validation and contact boundaries; evaluate upright transport, tip-pivot pouring and feasible direct routes, with bounded measured-state correction and unchanged safety checks. (local)
- [model] [docs] [完成] 通用Agent/Coordinator接口、Tool语义和生命周期不变；USD/PhysX/时间参数化由Isaac Adapter拥有，可替换Provider无需改调用者。fresh capture是新执行证据边界，Runtime/Coordinator继续拥有取消、结算与恢复；标签transform与时间断点回归是最小泄漏测试。 / Keep domain contracts and lifecycle ownership unchanged; USD, physics and timing remain Adapter mechanisms, with fresh captures and transform/timing regressions defining the evidence boundary. (local)
- [eval] [exp] [计划] 量化joint travel、速度/加速度、额外停顿及TCP长度，与143036原轨迹比较；先无运动测试及实际USD审计，再交主审决定物理probe/实跑。记录code/config/input、seed/checkpoint不适用及环境漂移，不宣称静态证据为运动成功。 / Compare measured path/timing metrics against the recorded run, record reproducibility inputs and environment drift, and distinguish static checks from physical execution. (local)
- [chore] [docs] [计划] 源HEAD=e381ecace19ed724bd41625cc45e684e2b7431a4；保留并行v18.3.0条目。完成后补精确行号/关键diff/验证并同步Latest5；不提交、不推送、不启动长任务。 / Preserve the concurrent v18.3.0 entry, document exact changes and validation, and leave publication and long-running execution to the parent. (local)

- [policy] [fix] [计划细化/主审通过] pour/process与exit在阶段入口用fresh实测attachment重新qualify+retime；阶段末沿有界纠偏测量，不将IK修正塞进continuous单帧。place lower重规划同样时间化。自然倾倒保留transport/process/exit反馈语义，直立到目标后绕tip倾倒/回正；derived rim在相关段统一使用真实执行点。 / Approved refinement: qualify and retime measured stage-entry corrections, preserve bounded endpoint correction and feedback stages, and use a consistent qualified lip during upright arrival, tipping and return. (local)
- [eval] [exp] [计划细化/主审通过] 原143036配置native静置2s、零机器人action；保存前后双视角和全部dynamic readback/cooked geometry，区分离线wrapper默认0.01m与真实World单位，不预断穿模根因。 / Observe two seconds of passive native physics with original parameters and measured stage units, dual views and cooked geometry before diagnosing penetration. (local)

- [policy] [fix] [方案裁决] 主审发现低位直立瓶身会进入烧杯，改为侧上方直立→容器正上方直立→同高位绕tip倾斜→倾斜下降保持→倾斜抬升→同高位回正→撤离；禁止同时对角移动+旋转及低位直立插入，完整碰撞检查保留。 / Review found that upright low-lip placement inserts the bottle into the receiver. Separate high upright translation, high tip-pivot tilt, tilted descent/hold, tilted ascent, high upright return and retreat, retaining full collision checks. (local)
- [sense] [fix] [计划/主审通过] 真实rack包含未覆盖的中板1943与四根立柱1939/1942/1940/1941；完成native ray复现后仅这些可见固定支架在session补static triangle collision，并做修复后ray/静置对照。不修改tube缩放或凸包参数，等待证据。 / After native ray reproduction, add session-only static triangle collision to the five uncovered rack supports and compare rays/passive physics; leave tube scale/cooking parameters unchanged pending evidence. (local)

- [eval] [exp] [计划/主审通过] 在独立场景用原支架网格、1m单位/1⁄960s步长、零重力、1g小球以20mm/s撞击五个支架；同路径对照无collider与static triangle，记录真实contact separation负值/阻挡及全部配置，无机器人动作。同时补修复后原场景2s静置，不把缺失支架等同于所有试管不稳的原因。 / Compare collider-free and repaired supports using identical low-speed sphere impacts in an isolated scene, report measured contact penetration, and separately compare passive scene drift. (local)

- [eval] [exp] [计划/主审通过] 支架补齐后试管仍顶飞，独立native A/B只改变试管convex cooking：hullVertex128/maxHulls128/error1%/shrinkWraptrue/voxel2e6/minThickness.0001，与现默认64/32/10%/false/500000/.001比较。记录cooked外扩、contact负separation、平移/旋转/z漂移及相对原source绝对误差；不先修改production或继承scale。 / Test isolated tube cooking precision changes against defaults, measuring actual shape/contact and source-relative pose errors before accepting production parameters. (local)

- [eval] [exp] [计划/主审通过] precision试管2s位移明显减少但末速度仍高，延长相同参数被动静置至10s，每60Hz保存最后2s的位姿/线角速度与接触数据数，未取得contact point时不将默认0解读为零穿透；保持物理参数与原始资产不变。 / Extend the precision probe to ten seconds and measure the final two-second pose/velocity envelope; distinguish missing contact-point samples from measured zero penetration. (local)

- [eval] [exp] [计划/准备] 新完整示例仅从143036复制11启动资源到 out/labutopia-quality-20261129/v18.2.2-r05-r03-scene-motion-202423，移除实验calibration故障注入；保持60/60N、.02/.2m/s、retain4mm、replan4、原指令及真实双窗无字。配置只增加5支架碰撞和direct→staged，试管参数待静置结果裁决；当前dirty源码留主审，未启动。 / Prepare a fresh same-task example with original physical parameters and dual views, remove the previous experimental fault, and await scene/trajectory review before launch. (local)

- [sense] [fix] [计划/实证缺陷] 主审发现RigidPrim默认读取会reset xform并sleepThreshold=0，旧tube探针结论受observer effect影响，保留但作废其参数验收。改无重写/无contact-prepare只读view，核对view构造前后layers不变；生产phase_motion.body的SingleRigidPrim也显式reset_xform_properties=False，保留原contact/sleep语义，用constructor及真实USD验证。 / Correct an observed measurement side effect: non-mutating probe views and an explicit no-reset production body wrapper preserve transforms; repeat tube A/B and retain old results as affected diagnostics. (local)

- [sense] [fix] [计划/主审通过] 非重写10s A/B确认precision降低cooked外扩及source→final最大xy7.733→1.063mm/角度34.889→7.501°，两组末2s均静止；单根1950角度未改善，窗口内未记录负separation不涵盖reset前期。新增Adapter可选convex_decompositions设置六项已测参数，仅按test_tube应用、不改mass/friction/scale，同步新run；保存本Isaac源码普通diff，包回归和body原生验证后交启动审查。 / Adopt the measured optional tube cooking settings, with explicit limits on the evidence and unchanged mass/friction/scale; validate the package and preserve a plain source diff before launch. (local)

- [eval] [fix] [计划] 包级回归713通过/3跳过，仅旧elevated profile全等断言因批准的direct优先配置失败；更新该测试明确策略差异，仍逐值比较其他全部阈值。 / Update the old profile-equality test for the intentional direct-first strategy while continuing to compare every remaining threshold. (local)

- [sense] [fix] [计划/主审通过] 同一实证副作用也存在read_runtime_physics默认RigidPrim；显式reset_xform_properties=False和prepare_contact_sensors=False，现apply已拥有contact API，质量/惯量读取不再重写transform/sleep。新增constructor断言、复用既有替代view回归，不再增加探针。 / Preserve stage transforms and sleep behavior in the existing runtime mass readback by using a non-mutating view constructor; verify the constructor and existing replacement-view path. (local)

- [eval] [exp] [计划/启动授权 2026-11-29T20:42:52.199700+08:00] 主审通过最终production diff、714passed/3skipped及最后readback定向18passed/3skipped，批准启动202423唯一新AgentLoop完整R05→R03。保存最终Isaac源码diff，物理/动作参数按审阅版本，双窗无字；本轮未结算前保持运行中，不重复任务或提交。 / Parent approved the final source and validation; launch the single fresh full task with the reviewed parameters and unannotated dual views, preserving its actual outcome. (local)

### 实现、原生测量与启动回执 / Implementation, native evidence and launch

- [eval] [exp] [完成] 全场实际USD审计确认瓶/杯/棒/管均有有效collider；缺失的是rack中板及四立柱共5处。native ray每处0/64→64/64；独立1mm/1g小球20mm/s对照5/5穿过→5/5阻挡，最大负contact separation0.000210mm。真实World单位1m/Z，physics dt1/960与control dt1/60；离线wrapper默认.01不是运行缩放根因。 / All movable objects have colliders; five rack supports lacked coverage. Native rays and paired sphere impacts confirm their repair, with measured units and contact separation. (local)
- [sense] [fix] [完成] 8个标签完整composed spec复制到实际刚体下，session隐藏旧标签；初始世界点、UV/material保持，旋转/非均匀父scale/resetXformStack与重复初始化回归通过，无新刚体或碰撞、源资产不改。 / Eight visual labels inherit the real rigid transform with appearance preserved and no duplicate visible label or source-asset edits. (local)
- [eval] [exp] [完成] 排除RigidPrim默认构造副作用后，A/B两组view前后root/session均不变；六根最后2s位置范围/线角速度均0。precision使source→final最大xy7.733→1.063mm、旋转34.889→7.501°，1950单根4.133→7.255°未改善。precision实际contact points有记录，10s窗口未记录负separation；不覆盖World.reset前期、不宣称全部穿模已消除。 / Non-mutating probes show reduced overall initialization displacement, with explicit per-tube residuals and observation-window limits. (local)
- [sense] [fix] [完成] production body读取实测世界顶点误差0、ops/time不变；read_runtime_physics也用不重写/不prepare contact的view。tube六项已测cooking值通过可选Adapter配置接入，保持原mass/friction/scale。 / Body and runtime readback preserve transforms, and optional cooking settings reproduce the measured configuration without changing mass, friction or scale. (local)
- [policy] [fix] [完成] pour/place使用阶段连续时间化并逐retimed样本检查limits/workspace/swept collision；hold/release/接触边界保留。pour高位直立运输、原位tip旋转、倾斜下降/抬升后高位回正；process/exit从fresh measured joints/attachment重新qualify+retime，有界末端纠偏。 / Continuous phase timing and measured correction retain complete collision qualification and real hold/release boundaries. (local)
- [eval] [exp] [完成/启动 2026-11-29 20:42:52 +08:00] 新run202423由主审批准启动，launcher1758104/host1758105/worker1758391，无observer；task_5e332efca05640c8，revision_f2666d5b56724c28。20:45:18 R05工艺准备已推进，20:45:34进入抓取候选准备。源HEAD e381ecace19ed724bd41625cc45e684e2b7431a4加已审未提交补丁，reviewed-source.diff包含最终read_runtime修正。当前全任务运行中，尚无终态成功结论。 / The approved fresh full task is running with the exact reviewed source diff; its preparation progress does not establish final success. (local)
- [eval] [exp] [计划/收尾] 在本run新增只读extract/metrics/concat脚本，终态保存原task/events/receipts、每段joint travel/最大速度加速度/TCP长度/near-stop，对照143036；按真实执行receipt顺序拼接全部实际动作（含恢复/失败动作），2560×960、60fps、H264/yuv420p、无字无卡，核对帧数/PTS/全解码与首末画面。运行中不改已加载生产代码，不另起任务。 / Prepare read-only evidence and video assembly for all actual motion, preserving chronological receipts and original unannotated dual views. (local)

- [eval] [exp] [运行中] 新run原生`scene-physics/7477d92f59644866b48893b7f6ba4530.json`确认8标签/5static meshes/6tube precision参数，source_assets_modified=false。R05 readiness cc06fd1954954d949d7dc53add95508d首个direct候选通过，86几何steps→970连续executionsteps@60Hz，已进入实际执行；未结算。 / Native loading confirms all reviewed scene settings, and the first direct grasp route has begun execution without establishing task success. (local)
- [eval] [docs] [完成/收尾准备] 本run已保存extract_terminal_evidence.py、compile_live_video.py和measure_phase_motion.py，语法检查通过；旧143036六feedback各流式读取一次，source143036-motion-metrics.json的duration/travel/TCP/near-stop逐值匹配原测量，补实际最大速度/加速度。终态脚本尚未对新任务运行；不反复读取大feedback。 / Closeout scripts are prepared and the old-run motion metrics are independently reproduced with bounded streaming reads. (local)

### 文件变更详情 / Exact file changes

- [sense] [fix] `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/scene_physics.py` L36-L48、L60-L129、L165-L178、L214-L225、L242-L243：可选cooking验证/应用、标签刚体继承、5静态支架、非重写runtime读数。 / Optional cooking, visual attachment, explicit static support collision and non-mutating runtime views. (local)
- [policy] [fix] `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py` L159-L170、L777-L782、L1059、L1809-L1812、L1880-L1912、L1923-L1975、L1998-L2110、L2504-L2548、L3048-L3051、L3095-L3100、L3132：tip插值、高位分段几何、body读取、共用时间化与实测纠偏执行接线。 / Tip interpolation, separated high geometry, body readback, shared timing and measured execution correction. (local)
- [env] [tune] `examples/forge-adapters/isaacsim_lab/configs/labutopia-ridgebase-physics.json` L9-L26：6项tube cooking与5条可见static mesh；`configs/labutopia-ridgebase-elevated-motion.json` L16：direct加入staged之前。生产其他参数不改，新run保留143036的4mm与60/60N。 / Explicit support/cooking settings and direct-first preference preserve other defaults; the run retains the proven experimental physical parameters. (local)
- [eval] [fix] `examples/forge-adapters/isaacsim_lab/tests/test_scene_physics.py` L106-L274；`tests/test_phase_motion.py` L273-L284、L292-L435、L4303-L4352、L4419-L4586；`tests/test_ridgebase_elevated.py` L79-L80：真实USD外观/变换、配置事务、替代view、阶段时间化/完整退出与fresh纠偏/取消/失抓回归。 / USD, configuration, replacement-view, timing and real execution-fixture failure regressions. (local)
- [docs] [docs] `docs/forge/LABUTOPIA_SCENE_MOTION_QUALITY_20261129.md` L1-L101：新增来源、测量限制、两组tube表、架构、轨迹与运行中记录；精确最终范围在终态收尾更新。 / New evidence report with provenance, residuals, architecture and running status; final bounds follow terminal closeout. (local)

### 关键 Diff / Key diff

```diff
- BottleLabel remains a sibling of the moving Model/mesh
+ Sdf.CopySpec(composed, label.GetPath(), session, body_path.AppendChild("BottleLabel"))
+ local = label_world * body_world.GetInverse(); xform.ClearXformOpOrder()
+ attached.AddTransformOp(...).Set(local); source.MakeInvisible()
- SingleRigidPrim(path)
+ SingleRigidPrim(path, reset_xform_properties=False)
- RigidPrim(prim_paths_expr=path)
+ RigidPrim(prim_paths_expr=path, reset_xform_properties=False, prepare_contact_sensors=False)
- missing rack support collision; tube default cooking64/32/10%/.001/500000/false
+ five explicit static triangle supports; tube128/128/1%/.0001/2000000/true
- pour/place: each IK waypoint independently rest-to-rest
+ _time_phase_route(route); full retimed-sample limits/workspace/swept collision checks
+ hold/contact/release boundaries; released_pose retained during retreat checks
- tilted diagonal ingress / exit
+ upright high translation → same-tip high tilt → tilted descent/hold/ascent → high upright return
+ measured process/exit: fresh q + attachment → qualify → retime → bounded endpoint correction
- acquire_route_strategies: ["staged"]
+ acquire_route_strategies: ["direct", "staged"]
```

### 验证 / Validation

- [eval] [exp] Isaac包完整回归714 passed,3 skipped in38.33s；最后read_runtime小修后定向18 passed,3 skipped。3跳过均离线无PhysxSchema；原生body/rack/tube证据另存。scene_physics、对应测试及ridgebase测试Ruff通过；phase_motion已有I001和test_phase_motion既有I001/两E731与HEAD一致，无新增违规。git diff --check通过。 / Package and final focused tests pass; native evidence is separate, and existing lint findings are preserved without expansion. (local)
- [eval] [docs] 证据根`out/labutopia-quality-20261129/v18.2.2-scene-audit-194500`：scene-audit.json、rack-native-rays.json、rack-fixed-native-rays.json、rack-impact-1mm.json、tube-clean-default/precision-probe.json、tube-clean-comparison.json、body-readback-native.json、isaac-package-tests-final.log、physics-readback-final-tests.log、validation-summary.json。 / These files retain the actual scene, native measurement and test evidence. (local)

```bash
PYTHONPATH=.:examples/forge-adapters/robotwin20/src:examples/forge-adapters/scene-understanding-http/src:examples/forge-adapters/isaacsim_lab/src:examples/forge-skills/pick-place-workflow/src .venv/bin/python -m pytest -q examples/forge-adapters/isaacsim_lab/tests --tb=short
PYTHONPATH=examples/forge-adapters/isaacsim_lab/src .venv/bin/python -m pytest -q examples/forge-adapters/isaacsim_lab/tests/test_scene_physics.py --tb=short
# Already launched once; do not invoke again while it is running.
.venv/bin/python out/labutopia-quality-20261129/v18.2.2-r05-r03-scene-motion-202423/launch.py
```

### Git / Publication

- [chore] [docs] 本轮尚未提交/推送；主审负责终态审阅与提交。启动代码为e381ecac加run内reviewed-source.diff，并行RoboTwin与v18.3.0保留。 / This run uses the recorded reviewed patch; parent owns final acceptance/publication and concurrent work is preserved. (local)

- [policy] [fix] [计划/2026-11-29失效后主审批准] 202423实跑R05 acquire成功但pour因TargetBeaker payload_collision失败、holding且safe pose未确认；原任务已结算failed，不复活。实测transport后tool axis漂移15.175°/tip8.758mm，process入口虽fresh重qualify，执行657采样中再漂移axis3.333°/tip1.664mm；joint tracking最大仅.000515rad，段末纠偏错过持续滑移。保留本run源码diff与原证据。 / The real failure exposes intra-segment attachment drift despite accurate arm tracking; retain the failed task and its exact source snapshot. (local)
- [policy] [fix] [完成] phase_motion.py统一transport/process/exit短前瞻fresh tool追踪：最多30名义采样前瞻、最多执行6实际采样后刷新，C2接续起点使用真正已发命令历史v/a，fresh measured q的跟随误差在窗口内吸收；每个发出样本保留limits/workspace及measured→command完整扫掠碰撞，原阈值不变。名义progress仅按执行参数推进，不按墙钟，速度受限时目标不飞走，不在每窗重置rest。 / Use bounded receding tool-space tracking with command-history derivatives and complete measured-to-command checks, preserving progress and all limits. (local)
- [eval] [fix] [完成] 终点按原2mm/.02rad测量到位后才计连续hold，保持中持续fresh补偿；现有max_execution_steps、contact/cancel/unknown结算保留。新增真实execute持续attachment漂移且contact true、小跟随滞后、有限步完成/hold不提前、v/a边界与碰撞退出回归。集中回归后交主审，新实跑另建目录，不覆盖202423。 / Verify continuous drift and tracking lag through the actual execution loop, finite completion, accurate hold timing and unchanged failure boundaries before a separate new run. (local)
- [policy] [fix] [计划/主审批准] 首个持续漂移执行fixture虽完成，但每窗口远端rest使1110/1128实际采样对466名义采样减速2.38/2.42倍。改为非几何终点保留已qualify路径末端切线v/a，初始时长采用名义进度跨度×dt；实际段终点仍有界停稳，发出命令历史与全部扫掠检查不变。 / The first drift fixture exposed 2.38–2.42× slowdown caused by a rest endpoint in every short window. Preserve qualified terminal tangents except at true geometry endpoints and start timing from nominal progress duration, retaining bounded stopping and all checks. (local)
- [eval] [exp] [计划/2026-11-29 21:27] 从202423仅复制11启动配置及3收尾脚本至`out/labutopia-quality-20261129/v18.2.2-r05-r03-fresh-tracking-212732`，只替换绝对运行路径；保留原60/60N、.02/.2速度、4mm、双窗无字、replan4，唯一新增行为是本轮fresh短窗口连续追踪。保存当前Isaac普通源码diff与原失败版增量diff，不复制DB/state/工件；本条仅准备，不启动。 / Prepare a separate task directory with identical physics, request, camera and budget settings, preserving the failed run and recording the exact reviewed source; no task is launched by preparation. (local)
- [eval] [exp] [计划/2026-11-29T21:28:09.029371+08:00] 主审已通过窗口实现；719 passed/3 skipped，集中8 passed。准备用`out/labutopia-quality-20261129/v18.2.2-r05-r03-fresh-tracking-212732/launch.py`启动唯一fresh R05→R03完整AgentLoop，实际源为e381ecac加run内reviewed-source.diff；11配置路径归一完全相同，无旧DB/工件；启动由主会话执行。本执行代理停改生产，仅整理既有证据。 / Parent accepted the implementation and will launch this single fresh full task from the recorded source and unchanged configuration; the executor stops production edits. (local)

### 窗口修复验收与独立复测 / Tracking repair and independent rerun

- [eval] [exp] [完成] 202423 task_5e332efca05640c8于2026-11-29T20:59:19.609404+08:00结算failed：R05 acquire成功21.183s/7.64492rad/.741297m/4near-stop，pour payload_collision against TargetBeaker、hold0、holding且safe pose未确认，R03未执行。原terminal-summary/task/events/receipts及source diff保留；并未复活旧task。 / Preserve the failed first task and its successful acquisition without treating it as full-task success or reopening it. (local)
- [policy] [fix] [完成] `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py` L258-L285、L2534-L2625、L3260-L3266：从真实已发命令历史导出v/a，C2短窗完整limits/workspace/sweep资格化；非终点保留切线，实测终点+可常值接续速度后进入下一几何段，hold仅实际对齐时计；名义progress max保持单调，cancel/contact/step预算沿既有owner。 / Fresh short-window continuation preserves issued derivatives, monotonic nominal progress, measured holds and all safety/lifecycle checks. (local)
- [eval] [fix] [完成] `examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py` L4505-L4676：持续漂移与.85servo response均740commands/7.40s对466nominal，1.588倍；maxv .239121/maxa .798471低于.4/.8，最大lag.000421881rad，near-stop7/7。6几何段有限完成、progress单调、连续hold与末尾两帧常值v/a验证通过；retimed内部workspace/collision及cancel/失抓拒绝不回归。 / Actual execution fixtures verify finite completion, bounded derivative continuation, holds and unchanged rejection semantics under continuous attachment drift and servo lag. (local)
- [eval] [exp] [完成] 最终Isaac包719 passed,3 skipped in42.13s；集中窗口执行8 passed。Ruff仅原有4项I001/E731，无新增；git diff --check通过。结果保存212732内pour-window-focused-tests.log、pour-window-package-tests.log。 / The final package and focused regressions pass, with only pre-existing lint findings. (local)
- [eval] [exp] [完成/启动 2026-11-29T21:28:36.997909+08:00] 主会话已启动`out/labutopia-quality-20261129/v18.2.2-r05-r03-fresh-tracking-212732`，launcher1807261；11必要配置归一后与202423完全相同，3收尾脚本沿用，无旧DB/artifacts，60/60N/.02/.2/retain4mm/replan4及双窗无字不变。source HEAD e381ecac加reviewed-source.diff，tracking-update.diff精确记录对失败版增量；本执行代理停改生产，不另起任务，新终态待主会话跟进。 / Parent launched one independent full task with the reviewed source and unchanged settings; no success is claimed before settlement. (local)

```diff
- fresh relation once at stage entry; follow the entire retimed stage before correction
+ fresh relation after at most0.1s of issued commands; qualify a bounded0.5s nominal horizon
+ C2 continuation starts from the last three issued commands, not a reset measured pose
+ preserve the qualified terminal tangent except at a real geometry endpoint
+ measured feature alignment and bounded stopping determine completion; progress never regresses
+ count hold only while measured tip/axis remain within the existing tolerances
+ check every actual measured-to-command swept segment with the current attachment
```

- [docs] [docs] 当前报告更新首轮真实失败、误差分解、窗口实现/fixture定量与新轮启动；精确报告行号见本次交接。运行期间只维护证据，不提交或推送；并行v18.3.0完整保留。 / The report separates failed native execution, fixture evidence and the active rerun while preserving concurrent work and parent-owned publication. (local)
- [eval] [exp] [运行中/2026-11-29 21:30:08] 新task_4c5fea3fd9404373已进入pour_r05.grasp_task_affordances，主会话负责持续监测；当前报告L1-L121区分native物理/撞击、offline execute fixtures及尚待结算完整任务。 / The fresh task has entered grasp preparation; native physics, execution fixtures and pending full-task settlement remain separate evidence classes. (local)

- [policy] [fix] [计划/2026-11-29T21:41:08.824511+08:00/主审批准] 212732 R05 acquire成功，但新pour首命令前因新GripContactWindow.start=now排除了略早raw sensor帧，valid虽然capture且manifold fresh，interval load仍为空，误报physical_grasp_lost；无实际失抓证据。仅retimed pour初始入口将新窗口start设now-2dt，capture(require_raw_frame=True)保存真实timestamp/load，沿用双侧选定body正load与freshness；未来帧因>now不入frames拒绝。首actualstep前begin恢复原interval，不插空步、不改预载/运动阈值/持续contact检查。 / The fresh pour entry incorrectly excluded a substep-old raw contact frame. Bootstrap that one entry from actual raw evidence within the existing two-control-period freshness bound, then resume ordinary interval sampling without stepping or weakening load checks. (local)
- [eval] [fix] [计划] 实际execute覆盖空窗口入口的substep-old双侧raw load成功，stale/missing/future/unilateral/wrong-body/zero-load全在第一命令前拒绝；保存入口原timestamp/load并验证worldtime不变，再跑一次Isaac包回归。保留212732终态和源码，新建第三独立fresh目录交主会话启动，不复活旧任务。 / Verify the genuine empty-window boundary and all no-command rejection cases, retain the failed run, and prepare a separate rerun after package validation. (local)
- [eval] [exp] [计划/2026-11-29 21:44] 从212732仅复制11启动配置及3收尾脚本至`out/labutopia-quality-20261129/v18.2.2-r05-r03-entry-contact-214406`，只替换绝对运行路径；保留原60/60N、.02/.2速度、4mm、双窗无字、replan4，唯一新增行为是retimed pour入口真实raw接触回看初始化。保存当前Isaac普通源码diff与原失败版增量diff，不复制DB/state/工件；本条仅准备，不启动。 / Prepare a separate task directory with identical physics, request, camera and budget settings, preserving the failed run and recording the exact reviewed source; no task is launched by preparation. (local)
- [eval] [exp] [计划/启动授权 2026-11-29T21:44:50.877605+08:00] 主审已通过11行入口bootstrap与7个边界用例；完整包726 passed/3 skipped、集中15 passed。授权主会话启动`out/labutopia-quality-20261129/v18.2.2-r05-r03-entry-contact-214406/launch.py`唯一fresh完整任务，11参数配置归一与212732一致，原任务waiting_for_user不复活；记录HEAD e381ecac与reviewed-source.diff、entry-contact-update.diff。 / Parent accepted the entry repair and will launch this one independent full task from unchanged configuration and recorded source; preserve the previous waiting-for-user task. (local)

### 原生入口边界修复 / Native entry-boundary repair

- [eval] [exp] [完成/诊断] 212732 task_4c5fea3fd9404373实际结束状态waiting_for_user：acquire成功，pour首命令前physical_grasp_lost/uncertain，raw传感器帧被新window.start排除，不能称真实失抓。Runtime两次只读fresh reconcile后请求确认；本任务不复活，不改通用恢复/结算。 / The second run exposes a raw-contact entry boundary error and ends waiting for user after read-only reconciliation, without issuing a pour command. (local)
- [policy] [fix] [完成] `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py` L3017-L3026：仅retimed pour入口start=now-2dt并严格raw capture，保存真实timestamp/load；第一actualstep前begin恢复原控制窗口。双侧选定body正load、旧/未来/缺失拒绝、持续contact/collision/cancel不变，不插空步/不改预载。 / Bootstrap the first pour interval from actual fresh raw load and retain original subsequent sampling and safety semantics. (local)
- [eval] [fix] [完成] `examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py` L4493-L4495、L4508-L4569：fixture明确raw字段；空新窗口接受substep-old双侧load且取证不推进time，首step重置原interval；stale/future/missing/unilateral/wrong-body/zero-load六类零命令拒绝。missing保持原unknown最终读数语义和original_failure_code，不扩大Runtime修改。 / Genuine empty-window and invalid-evidence execution tests cover the native timing boundary without changing settlement. (local)
- [eval] [exp] [完成] 集中15 passed in5.99s；完整Isaac包726 passed,3 skipped in42.13s，diff --check通过。新目录214406的11启动配置归一与212732一致、3收尾脚本语法通过、无旧DB/artifacts；完整及增量普通源码diff和测试日志均保存。原60/60N/.02/.2/4mm/replan4/global+wrist无字保持。 / Tests and source/configuration evidence are recorded for the separate third run with unchanged physical and task settings. (local)

```diff
+ if operation == "pour" and "execution_steps" in route:
+     contact_window.start = float(self.world.current_time) - 2 * self.dt
+     contact_window.capture(require_raw_frame=True)
+     tracking_refs.append(self._artifact("readiness", {
+         "kind": "measured_pour_entry_contact", **contact_window.evidence(), ...}))
# Existing first actual command still calls begin() before world.step().
# No synthetic contact samples, empty physics steps, or weakened contact checks.
```

- [eval] [exp] [完成/启动 2026-11-29T21:45:42.696763+08:00] 主会话启动214406，launcher1827256，launch-receipt已保存；当前真实全任务运行中，不能将726项fixture/provider回归当终态成功。报告L1-L132与Latest5同步，本执行代理停止写入，终态由主会话跟进后安排汇总；未提交/推送。 / Parent launched the third independent task; validation and pending live outcome remain distinct, and the executor pauses writes for the parent-owned final closeout. (local)

- [eval] [exp] [计划/2026-11-29T22:10:12.914035+08:00] 214406首入口raw已实证通过，随后transport端点长徘徊但自行进入process，最终fresh qualify因TargetBeaker payload_collision拒绝。仅用已落盘readiness/feedback与安装lula纯FK离线分解TCP/tool/attachment误差，不启动Isaac、不修改生产或阈值；保存诊断供主审定修复。 / Diagnose the recorded native endpoint dwell and subsequent process collision with standalone Lula FK and existing artifacts only; preserve source and safety parameters pending review. (local)

- [eval] [exp] [计划/2026-11-29T22:17:10+08:00] 继续仅离线比较默认2-point与显式3-point/1e-4数值雅可比，在214406代表性窗口及失败姿态用相同Lula FK、关节界限与seed核对完整姿态残差/分支；分离旧重建目标与错误原文expected TCP的1.8735mm差异，不将近似重建冒称精确失败回放。 / Compare finite-difference precision using saved native seeds and standalone Lula FK; quantify full-pose residuals and branch displacement while keeping the reconstructed target distinct from the exact logged failure target. (local)

- [policy] [fix] [计划/2026-11-29T22:19:47+08:00] 主审批准最小修复：`phase_motion.qualify` 对pour且带path_tool_frame的原始准备/实时窗口统一使用现有局部完整姿态精修，避免Lula在容差内直接返回warm_start吞掉纠偏；新增warm-start早停、真实sweep及碰撞拒绝回归，保持完整姿态、阈值、tool fallback和Runtime不变。数值差分A/B未证明统一改步长必要，故不改全局优化参数。完成真实Lula离线复放、集中与包回归后交主审，准备fresh目录但不自行启动。 / Apply existing full-pose local refinement consistently to pour qualification with a tool path, covering early warm-start acceptance and swept collision rejection without changing tolerances, fallback semantics or lifecycle ownership. Finite-difference A/B does not justify a global numerical change. Replay saved Lula states and run focused/package regressions before review; no live restart is authorized here. (local)

- [eval] [exp] [计划/2026-11-29T22:25:11+08:00] 准备独立原生无动作payload box查询 `out/labutopia-quality-20261129/v18.2.2-pour-collision-probe-222511`：复用214406唯一pour assignment的observed points及原margin，仅对重建名义body、旧rejected body、精修body在同配置新鲜场景调用现有overlap_box，记录全部hit与固定0/0.5/1/2/4mm上移诊断；初始化后不step/set/action，实际joints/time不变。历史expected TCP未保存完整旋转，重建目标近似与fresh BEAKER位姿差必须显式记录，不称精确历史回放或执行许可。脚本交主审启动。 / Prepare a bounded native no-motion overlap query using the original observed payload boxes, three recorded/reconstructed poses and unchanged collision margin; document fresh-scene drift and incomplete historical target rotation. The parent owns launch. (local)

- [eval] [fix] [计划/2026-11-29T22:27:48+08:00] 包回归暴露旧exit故障fixture将local IK所有阶段替换为失败，新增pour精修使正常transport也被错误故障注入；仅将该fixture故障限定到exit，其余保留真实求解。首次包回归约6分钟推进到圆环60候选测试，定位后中止避免盲等，生产数值参数不变。 / Scope the existing injected local-IK failure to its intended exit stage; the broader stub now incorrectly blocks valid transport refinement. Stop the slow package run after identifying the Cartesian candidate-search bottleneck; no numerical tolerances change. (local)

- [policy] [fix] [计划/2026-11-29T22:28:26+08:00] 主审批准pour专属精修保留有效nearby主解作局部seed：仅primary成功、有限、关节界内且相对当前q未超最大delta时采用primary_goal，否则仍当前q；最终delta/sweep继续相对当前q，stir及其他operation不变。已求得的有效解反复从旧seed重算造成60候选fixture显著变慢，早停warm_start仍会进入真实精修；新增nearby/越限/大跳/失败seed回归。 / Refine an already valid nearby primary pour solution rather than discarding it; invalid or discontinuous primary results retain the measured seed. Keep final continuity, collision checks and other operations unchanged, with targeted seed-selection regressions. (local)

- [eval] [exp] [计划/2026-11-29T22:30:17+08:00] 准备第四独立目录 `out/labutopia-quality-20261129/v18.2.2-r05-r03-fullpose-refinement-223017`，仅复制214406的11项启动配置与3项收尾脚本并替换路径；生产变化仅本次pour完整姿态精修/有效nearby seed，物理/接触/轨迹范围/双窗无字/完整指令与预算保持。保存当前7项Isaac源配置测试普通diff与相对214406增量、包结果和元数据；旧DB/任务工件不复制。完成后由主审启动，本代理不另启实例。 / Prepare a fourth fresh run with identical source configuration and closeout scripts, recording the reviewed full source diff and incremental refinement. Keep prior task state separate and hand launch to the parent. (local)

- [eval] [fix] [计划] 完整包733通过/3跳过，唯一失败为圆环fallback的第二处相同全阶段local-failure fixture；同样仅exit注入失败，保留process真实通过及84候选完整exit拒绝检查，不改生产。 / The package reached733 passed/3 skipped; the sole remaining failure is the same overbroad local-IK fault stub in the circular fallback test. Restrict that stub to exit while preserving real process and all84 candidate rejection checks. (local)


### 完整姿态精修与原生几何查询 / Full-pose refinement and native geometry query

- [policy] [fix] [完成] `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py` L2074–2088：pour/path_tool_frame沿用完整pose local refinement，有效nearby primary作seed，其他用当前q；最终连续性和全扫掠不变。 / Refine full pose consistently while preserving measured-state continuity and collision qualification. (local)
- [eval] [fix] [完成] `tests/test_phase_motion.py` L382–430、L2263–2350、L4476–4512（均相对Isaac Adapter目录）：8项新增覆盖coarse warm-start、完整姿态/hold/sweep及有效/失效seed；原实现新增4early-stop测试全部失败，两处旧故障fixture限exit，不再阻断有效transport。 / Eight regressions preserve real refinement and failure checks; existing injected faults remain scoped to their intended exit boundary. (local)
- [eval] [exp] [完成] Lula无Isaac复放与固定3姿态native overlap已落盘：new axis .011857/.013311rad，旧 .021212/.020775；最终failed-horizon body误差 .01149mm/.000363rad。probe nominal/refined无hit、旧rejected hitBEAKER，q/time不变；freshBEAKER高.96768mm及目标重建1.8735mm差异已明确，不冒称历史精确回放或整路线许可。 / Kinematic and native payload evidence support the repair with explicit reconstruction and fresh-scene limits. (local)

```diff
- force_local = operation == "stir" and stage == "process"
- local_inverse_kinematics(self.tcp, sample, joints, ...)
+ pour_refinement = operation == "pour" and path_tool_frame is not None
+ force_local = (operation == "stir" and stage == "process") or pour_refinement
+ local_seed = primary_goal if valid_nearby_primary_for_pour else joints
+ local_inverse_kinematics(self.tcp, sample, local_seed, ...)
# local_delta stays relative to joints; limits/workspace/swept collision unchanged.
```

- [eval] [exp] [完成/待主审启动 2026-11-29T22:34:01.490301+08:00] 最终单次完整Isaac包734 passed,3 skipped in122.51s；新early-stop回归旧实现4失败；git diff --check通过，Ruff仅既有3项测试/1项生产问题。223017已刷新最终7文件source diff与仅2文件增量，11配置归一一致、10路径替换、8文件字节一致、3脚本语法通过，无旧DB/artifact；资源与精确命令已落盘。当前生产停写，由主审启动，不提交/推送。 / Final full-package validation passes734 tests with3 existing dependency skips; source/configuration provenance is ready for the single parent-owned launch. (local)

- [eval] [exp] [完成/启动 2026-11-29T22:34:44.278221+08:00] 主会话启动223017唯一fresh完整任务，launcher1890417，launch-receipt已保存；当前734项包回归与native payload查询支持修复方向，完整任务仍运行中。native probe使用seed优化前近零精修姿态，最终nearby-primary seed的Lula复放body误差.01149mm/.000363rad；fresh BEAKER高.96768mm、重建目标TCP差1.8735mm、FK残差23.169µm，均不能称历史精确复放。报告L135–151与Latest5同步，执行代理停写待主会话真实结果；不提交/推送。 / The parent launched the single fresh task. Keep the native probe, final-seed kinematic replay and pending live result distinct, including reconstruction/fresh-scene limitations; documentation is synchronized and the executor pauses writes. (local)

- [docs] [docs] [计划/2026-11-29T22:49:18+08:00] 按主审交接仅更新当前报告与v18.2.2：将待启动/待结果旧叙述明确为当时历史状态，补223017本轮acquire回执与当前pour transport运行状态；审核7个Isaac文件现行行号及关键diff，保持native/fixture/live证据边界，完整同步Latest5且不改其他版本。生产/config/运行进程均不改，不提交推送。 / Update only the current report and v18.2.2 record: label historical preparation states, add current-run acquisition evidence, audit the seven Isaac file ranges and synchronize the full Latest5 entry without changing other versions, running code or processes. (local)

## v18.2.1 (2026-11-27 14:55) - codex

### 计划与完成 / Plan and completion

- [eval] [exp] [完成] 保存 Runtime 代理对原始采集的可复跑生产 Grounding 诊断CLI与 production-diagnostic.json 到新 out/robotwin-stack-20261127 目录，保留原始 artifact 来源和离线/无运动范围。 / Preserve a reproducible production-Grounding diagnostic and measurements from the original capture in a new output directory with explicit provenance and offline/no-motion scope. (local)
- [docs] [fix] [完成] 纠正接续文档将 camera AABB 世界变换误称生产包络的归因；生产已使用完整世界点云，依据新测量区分掩码污染与包络机制。原历史日志及原始测量不修改。 / Correct the camera-AABB attribution using measured production geometry and distinguish mask contamination from envelope construction; retain historical logs and original measurements. (local)
- [docs] [docs] [完成] 补本版本精确行号、关键 Diff、复跑命令与结果，完整同步最近五版本；不修改运动、生产几何或阈值，不提交/推送，由主审处理。 / Record exact lines, diffs and reproduction results, synchronize the latest five versions, and leave production geometry/motion unchanged; parent owns commit/push. (local)
- [eval] [fix] [完成] 按主审要求合并临时诊断为单一 --source/--output CLI，消除硬编码源目录、exec耦合与支撑拟合失败后median回退；原脚本/测量保留external，CLI新增完整采集身份与HEAD并对原artifact实跑验证。 / Consolidate the diagnostic into a standalone CLI with explicit paths, fail on support-fit errors, retain external sources and verify against the original capture. (local)

- [eval] [exp] [范围补充] 保存本轮新同步head/front采集小型metadata和front真实视觉链结果摘要，原大图/完整产物保留external；按主审去除冗余旧脚本/JSON副本。 / Preserve fresh synchronized capture metadata and front perception summary, retaining full artifacts externally and removing redundant diagnostic copies. (local)

- [sense] [fix] [完成] 主审通过候选front图确认三块完整入镜，批准正式stack-blocks-three.yaml仅position [0,-.45,.85]→[0,-.7,1.1]、forward [0,1,-.1]→[0,1,-.5]两行；保存候选采集metadata并用既有profile loader验证，不宣称几何污染或stack成功。 / Apply the reviewed two-line front-camera pose correction and validate the existing profile loader; coverage is not a geometry or stacking success claim. (local)

### 文件变更详情 / Exact file changes

- [docs] [fix] [修改] `docs/forge/ROBOTWIN_STACK_CONTINUATION_20261126.md` L1-L3、L48-L89、L93：纠正camera-corner误归因，记录真实生产包络/掩码边缘证据、诊断限制与独立复跑命令；旧验证标明v18.2.0。 / Correct attribution and document measured production geometry, limitations and reproduction, labeling prior validation. (local)
- [eval] [exp] [新增] `out/robotwin-stack-20261127/145656/diagnose.py` L1-L183：单一CLI真实调用Grounding投影与support拟合；显式source/output、原像素顺序核验、原采集只读。 / Standalone production-method replay with explicit paths and verified pixel association. (local)
- [eval] [exp] [新增] `out/robotwin-stack-20261127/145656/production-diagnostic.json` L1-L1057：CLI输出，包含采集身份、分析HEAD、来源与离线范围。 / CLI measurements with capture lineage and offline scope. (local)
- [docs] [docs] [追加/同步] `changelog/2026-11_part5.md` L819-L899、`CHANGELOG.md` L55-L135：本版完整双语日志和最近五版本同步，历史归档不改。 / Append this version and synchronize the latest five complete records without altering historical archives. (local)

- [eval] [exp] [新增] `out/robotwin-stack-20261127/145656/fresh-run.json` L1-L10：复制新采集来源metadata/结果，完整产物保留external。 / Preserve fresh-capture metadata/results with full artifacts retained externally. (local)
- [eval] [exp] [新增] `out/robotwin-stack-20261127/145656/fresh-capture-result.json` L1-L1：复制新采集来源metadata/结果，完整产物保留external。 / Preserve fresh-capture metadata/results with full artifacts retained externally. (local)
- [eval] [exp] [新增] `out/robotwin-stack-20261127/145656/fresh-capture.json` L1-L52：复制新采集来源metadata/结果，完整产物保留external。 / Preserve fresh-capture metadata/results with full artifacts retained externally. (local)
- [eval] [exp] [新增] `out/robotwin-stack-20261127/145656/fresh-visual-result.json` L1-L6：复制新采集来源metadata/结果，完整产物保留external。 / Preserve fresh-capture metadata/results with full artifacts retained externally. (local)

- [sense] [fix] [修改] `examples/forge-adapters/robotwin20/profiles/robotwin20/stack-blocks-three.yaml` L8-L9：相机位置/朝向改为[0,-.7,1.1]/[0,1,-.5]，修复三块视域覆盖。 / Correct front-camera field-of-view coverage. (local)
- [eval] [exp] [新增] `out/robotwin-stack-20261127/145656/candidate-run.json` L1-L10：候选相机实验配置与新采集身份。 / Candidate-camera experiment configuration and capture lineage. (local)
- [eval] [exp] [新增] `out/robotwin-stack-20261127/145656/candidate-experiment.json` L1-L34：候选相机实验配置与新采集身份。 / Candidate-camera experiment configuration and capture lineage. (local)
- [eval] [exp] [新增] `out/robotwin-stack-20261127/145656/candidate-capture.json` L1-L52：候选相机实验配置与新采集身份。 / Candidate-camera experiment configuration and capture lineage. (local)

- [eval] [exp] [新增] `out/robotwin-stack-20261127/145656/candidate-front-measurement.json` L1-L1173：候选front真实生产包络、mask边界与桌面污染负结果。 / Candidate front bounds, mask coverage and remaining contamination. (local)

- [eval] [exp] [新增] `out/robotwin-stack-20261127/145656/candidate-summary.json` L1-L279：Runtime最终命令/exit0/同步身份/视觉上下文与污染负结果统一摘要。 / Final Runtime summary of commands, synchronized lineage, perception scope and remaining contamination. (local)

### 关键 Diff / Key diff

```diff
- camera-corner world Y 0.12980/0.12290/0.10829 m described as production envelope
+ real Grounding world-cloud Y 0.10824136/0.10056025/0.08158460 m
+ max-Y mask-edge points lie 52.91/9.57/0 µm above observed table
- temporary hard-coded source, exec-linked scripts and median fallback
+ standalone diagnose.py --source --output, actual production projection and support fit
+ propagate fitting errors; diagnostic_not_production labels band-removal measurements
- front position [0,-.45,.85], forward [0,1,-.1]
+ front position [0,-.7,1.1], forward [0,1,-.5]
```

### 实测与验证 / Measurement and validation

- [eval] [exp] 新采集2026-11-27T06:57:15.379471Z（北京时间14:57:15），同backend head/front同步、seed0、exit0；front Qwen→LA/SAM2 exit0/available但红缺失、绿蓝切边，无三块覆盖/融合证据。旧诊断原采集为2026-11-26，不可混用。 / Fresh synchronized views and successful front inference have incomplete coverage and are distinct from the older capture. (local)
- [eval] [exp] 主审独立CLI复跑成功，输出 `/tmp/robotwin-production-diagnostic-review-20261127.json`。 / Parent independent replay passed. (local)
- [eval] [docs] External source: `/home/yanxu/robotwin20-runtime/stack-blocks-three/dual-observation-20261127-145639/`；原诊断：`/home/yanxu/robotwin20-runtime/stack-blocks-three/envelope-diagnosis-20261127/`。 / Full original artifacts remain in these source directories. (local)

- [eval] [exp] 采集为 2026-11-26T09:48:52.061150Z，scene=stack_blocks_three-0-1；分析HEAD=6479a0535eec9799ac0a8096fc9b06c228131607。Runtime原目录为 `/home/yanxu/robotwin20-runtime/stack-blocks-three/envelope-diagnosis-20261127`；原capture/mask/cloud/标定未修改。 / Measurements replay the original timestamped capture and preserve its source artifacts. (local)
- [eval] [exp] 对原capture运行CLI，exit0；生产尺寸、camera-corner、像素、支撑拟合及诊断删带尺寸与原测量JSON逐值一致。原三个临时脚本亦在独立临时目录依次复跑，exit0，三个JSON与源副本相等。CLI完整Ruff和git diff --check通过。 / The CLI and isolated original-script replay pass; compared values match exactly, and lint/whitespace checks pass. (local)
- [eval] [docs] 桌面70795点/65379 inlier，height=0.7405738729m；掩码边缘深度跳变约67/63/62mm。诊断删桌面2mm带38/44/29点后Y变为0.06281347/0.06287808/0.05037463m，同时会删真实底边，不是生产修复或堆叠通过证据。 / Edge-depth evidence identifies contamination; band exclusion is diagnostic and cannot certify a corrected object or successful stack. (local)
- [env] [docs] 本版生产Python不变，仅修正正式front相机profile两行；离线诊断之外有独立新同步采集和front视觉链，无运动，不改生产几何/足迹阈值。当前路线/接触/停止资格及三块执行仍待后续；本版不复跑旧564项功能回归。 / This version adds diagnostics and separate fresh observation metadata; live qualification remains open and prior functional tests were not rerun. (local)

```bash
export PYTHONPATH=examples/forge-adapters/robotwin20/src:examples/forge-skills/pick-place-workflow/src
stack_replay_dir=$(mktemp -d)
.venv/bin/python out/robotwin-stack-20261127/145656/diagnose.py \
  --source /home/yanxu/robotwin20-runtime/stack-blocks-three/continuation-20261126-174549 \
  --output "$stack_replay_dir/production-diagnostic.json"
.venv/bin/ruff check out/robotwin-stack-20261127/145656/diagnose.py
git diff --check
```

- [eval] [exp] 候选采集2026-11-27T07:03:41.024775Z，同backend同步；front真实Qwen→LA/SAM2 exit0/available，red/green/blue cube与white surface四实体，ambiguities=[]，三块mask/cloud/geometry齐全。主审看图确认三块不切边；既有load_runtime_profile返回修正配置和head/front两路。不能称几何污染已修或stack成功。 / Candidate front perception covers all three cubes and profile loading passes; contamination and stack execution remain unproven. (local)

- [eval] [exp] 候选mask bbox红[25,93,53,124]绿[60,109,96,144]蓝[235,112,266,145]均不触边；生产Y却为0.174711/0.156621/0.142315m，桌面2mm带31/51/30点，污染未修。后续视觉metric前景深度分层，保留原点/残差。 / FOV is corrected but slanted-view table contamination enlarges production bounds; depth foreground separation remains necessary. (local)
- [eval] [exp] 主审独立backend/task-adapter两套件42 passed in0.29s。 / Parent regression passed all42 checks. (local)

```bash
PYTHONPATH=examples/forge-adapters/robotwin20/src:examples/forge-adapters/robotwin20/runtime:examples/forge-skills/pick-place-workflow/src .venv/bin/python -m pytest -q examples/forge-adapters/robotwin20/tests/test_robotwin_backend_contract.py examples/forge-adapters/robotwin20/tests/test_robotwin_task_adapters.py --tb=short
```

### Git 提交 / Git receipt

- Commit: `1da81fbb`; Branch: `feature/planning-loop`; 时间 / Time: 2026-11-27 15:10:56 +0800.
- [chore] [docs] 主审确认 `git push origin feature/planning-loop` 成功，exit 0，范围 `6479a053..1da81fbb`。 / Parent confirmed successful push to `origin/feature/planning-loop`, exit 0, range `6479a053..1da81fbb`. (commit 1da81fbb)
