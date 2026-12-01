# LabUtopia continuous process hold — v18.3.2

当前状态 / Current status：task_f724c6a504f94b45 于 **2026-12-01 18:05:49.059743+08:00** 结算 succeeded，R05→R03 六阶段 **6/6 成功、最终 empty**。双瓶实际保持均150帧恒定命令；完整无字双视角录像通过9721帧、PTS与全解码核验。R05倾倒近停顿16→4，但总运动和墙钟时间均增加，全部正负比较见末节。

The new same-task R05→R03 simulation completed all six phases and ended empty. Both bottles used constant commands during their observed stationary holds. The complete video passed frame, timestamp and full-decode validation. R05 pour near-stops fell from16 to4; total motion and wall time increased. Historical native evidence, execution fixtures and this completed native run remain distinct evidence layers.

## Sources and reproducibility

- Historical successful run: `out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302`.
- Read-only diagnosis: `out/labutopia-quality-20261201/v18.3.2-r05-continuity-review-163644`.
- Fresh run: `out/labutopia-quality-20261201/v18.3.2-r05-r03-stationary-hold-165856`.
- Runtime source: `101b0798911778025789d0c8d6a6e63ef9fa9ae2`, branch `feature/planning-loop`, plus the two-file `165856/reviewed-source.diff`, frozen before launch. The reviewed implementation and evidence were subsequently published as `cb4c921b61b934ef0e857deeeb360186b22e7ec1`; that publication does not rewrite the recorded runtime source.
- Historical2302 runtime provenance remains `e381ecace19ed724bd41625cc45e684e2b7431a4` plus its saved `reviewed-source.diff`; implementation publication `cbf09c1157ada0f52606dc0d3a44b1f0e8463ce0` and later document receipt `101b0798` do not rewrite that execution provenance.
- Historical2302 R05 pour feedback: `artifacts/labutopia/phase-feedback/bd5bdf7ef68e4600a5b5d235332ceca4.json`; main readiness: `artifacts/labutopia/readiness/9ec354ad00a742d4adf41d1ca050e119.json`.
- Input/command/config references, Python/Lula paths, random-seed/checkpoint applicability and external-base drift are retained in `163644/metadata.json`; fresh-run configuration and source references are in `165856/metadata.json`.

The diagnostic script streams the original feedback with2302's `measure_phase_motion.sample_stream` and retains compact scalar/pose/joint fields. It never copies `selected_contacts`, loads SimulationApp, steps physics, or issues commands. The8.36MB `compact-feedback.json` is reused for subsequent analysis.

## Recorded2302 R05 evidence

3445 raw feedback records contain **3444 distinct increasing timestamps** and one final duplicate. Ordering574 `measured_pour_stage_requalification` receipts by `captured_at` yields six groups, separated by `window=0`; each old-run window issued its first six commands, giving3444 commands. All stages agree, and each window's start joints exactly equal the preceding feedback joints. Group sample boundaries are `[0,1644,2310,2622,2790,3240,3444]` with an exclusive final boundary.

Recorded intervals are0.01666666753590107s. Unique-sample duration is57.383336326s;3444 command frames at nominal60Hz represent57.4s. These differ by the initial command interval and simulator clock precision, not missing motion. Maximum measured-versus-issued joint difference is0.001131852rad. `window-alignment.json` preserves every emitted command, sample span, full candidate-curve length and three-command history across group boundaries.

Standalone Lula uses the installed Franka descriptor/URDF and the earlier identical-robot `arm_base`/`hand_from_tcp` record in `v18.0.3-dual-view-replay-131023/preview.log`, without calibration fitting. Across all feedback joints, maximum FK-versus-saved-TCP residual is **23.169430µm** and **2.18168143e-8rad**. Group endpoint tool errors inherit this external-base discrepancy. An endpoint is computed as `FK(group_final_planned_q) @ nominal_tcp_from_object`; saved observed-body poses supply the measured tool tip and axis.

The following whole-phase values come from2302's `measured-motion.json`, not the new run. Joint travel is the sum of absolute seven-joint increments; TCP travel uses recorded positions. Near-stops mean maximum joint interval speed below0.005rad/s for at least three consecutive intervals and include required holds. Acceleration uses actual interval-midpoint differences without fabricated zero endpoints.

| R05 phase | Recorded duration s | Joint travel rad | TCP travel m | Near-stops | Max joint velocity rad/s | Max joint acceleration rad/s² |
|---|---:|---:|---:|---:|---:|---:|
| acquire | 21.183334438 | 7.644922106 | 0.741297144 | 4 | 0.394592265 | 0.607895788 |
| process | 57.383336326 | 15.864576507 | 1.100481881 | 16 | 0.290708527 | 0.789642252 |
| place | 14.050000733 | 4.370679539 | 0.560102164 | 4 | 0.213167656 | 0.555753650 |

The six-group table describes only R05's pour/process phase. Nominal time is `execution_steps × dt` and **excludes the separately encoded process hold2.6s**; actual time is issued-frame count×dt. Travel is within-group travel, excluding the boundary increment; entry-inclusive values are also saved in `diagnosis.json`. Near-stop IDs crossing group boundaries appear in both rows and must not be counted twice.

| Group | Stage / rotation | Samples, inclusive | Windows | Nominal / actual frames | Nominal / actual s | Nominal / actual joint travel rad | Encoded hold s | Near-stop IDs |
|---:|---|---|---:|---:|---:|---:|---:|---|
| 0 | transport / False | 0–1643 | 274 | 1667 / 1644 | 27.783333 / 27.400000 | 4.579741 / 4.442900 | 0.0 | [0, 1, 2] |
| 1 | transport / True | 1644–2309 | 111 | 317 / 666 | 5.283333 / 11.100000 | 2.594060 / 4.907474 | 0.0 | [2] |
| 2 | process / False | 2310–2621 | 52 | 97 / 312 | 1.616667 / 5.200000 | 0.730804 / 0.712289 | 2.6 | [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14] |
| 3 | exit / False | 2622–2789 | 28 | 103 / 168 | 1.716667 / 2.800000 | 0.731122 / 0.796068 | 0.0 | [] |
| 4 | exit / True | 2790–3239 | 75 | 314 / 450 | 5.233333 / 7.500000 | 2.594980 / 3.561495 | 0.0 | [15] |
| 5 | exit / False | 3240–3443 | 34 | 158 / 204 | 2.633333 / 3.400000 | 1.513160 / 1.443393 | 0.0 | [15] |

## Measured cause and scoped decision

R05 process samples **2465–2621** remain endpoint-qualified for157 frames /2.616667s: tool-tip error **0.0934008–1.675713mm**, axis error **0.00188860–0.00565561rad**, and bilateral contact validity157/157. Despite remaining inside the existing2mm/.02rad tolerances, this interval spans27 requalification windows,0.073728362rad joint travel and twelve0.05s near-stops. Maximum measured/commanded joint speeds in this interval are0.064051151/0.062463915rad/s. Corrected-goal versus measured-start maximum-joint displacement ranges0.000367427–0.009848868rad across the overlapping windows.

These are distinct measurements: the reconstructed geometric endpoint-eligible interval is2.616667s; original feedback's qualified/aligned continuous hold is **2.716666808s**, valid sample count164. The latter uses its original measured process evaluation and remains authoritative. The diagnostic reconstruction is not a new admission or substitute for those checks.

The twelve short near-stops have sample intervals2530–2533,2548–2551,2560–2563,2566–2569,2572–2575,2578–2581,2584–2587,2590–2593,2596–2599,2602–2605,2608–2611 and2613–2616. The other four intervals are0–18,62–113,1579–1648 and3236–3241. The change targets repeated re-solving during an already qualified process hold; it does not claim all sixteen pauses are unnecessary.

Rotation travel is a separate result. Group1 actual4.907474rad versus nominal2.594060rad accompanies a measured relative tool-axis change0.370851671rad and TCP-local tip displacement `[+5.768936,+0.363501,-9.556439]mm`; contact remains666/666. Uprighting group4 actual3.561495rad versus nominal2.594980rad accompanies relative-axis change0.025648018rad and tip displacement `[+0.050314,-0.204414,+0.991899]mm`; contact remains450/450. These observations do not establish a safe shorter full-pose route. Rotation behavior and full-pose checks are unchanged.

## Ownership and implementation

- Generic Agent/Coordinator interfaces, Tool semantics and Runtime lifecycle/cancellation/settlement/recovery ownership remain unchanged.
- The Isaac Adapter owns observed-body transforms, tool-endpoint tracking, command sampling, contact/collision mechanics and its private readiness evidence. Replacing the Adapter does not require changing the caller's domain model.
- Freshness is the actual observed body/current joint state at each window and the existing per-step contact/collision feedback. The retained original observation/preparation lineage is not relabeled as a new capture.
- The smallest boundary tests execute the real Adapter loop using the existing fixture, checking actual commands, drift, holds and failure receipts. No new controller, schema, hash, storage or safety threshold is introduced.

`_pour_execution_points` enters `stationary_hold` only when a nonzero required hold has reached the group end, fresh measured tip/axis are inside the existing tolerances, and the last issued velocity is no greater than the existing acceleration limit×dt. It repeats the last issued joint command for at most one refresh window; an explicit history-based derivative check covers the first stop sample. All samples retain joint limits, workspace and full swept-collision checks. `_execute_motion` retains live contact/collision, cancellation and step-budget checks.

After every yielded command, the generator measures the tool again. Qualified time accumulates only while aligned. Drift clears the continuous-hold counter and exits that stationary window immediately, returning to fresh correction rather than sending its remaining commands. History remains continuous across modes/groups. Untargeted movement and no-hold behavior keep their original planning path.

Existing readiness receipts distinguish `tracking_mode='stationary_hold'` from `'pose_tracking'`, store entry tool errors, and record `simulation_time_s` before advancing the world. A stationary receipt contains actual constant commands and does not imply an IK solve. Early exit means the old diagnostic's fixed six-command inference is unsuitable for new-run hold windows: adjacent receipt simulation times and actual feedback must establish issued spans.

### Artifact/result flag correction

The historical2302 feedback artifact stores `returned_to_safe_pose=false` and `observation_ready=false` because it used only `safely_recovered`. The same execute call's returned result already included normal completed pour/stir in `returned_to_safe_pose` and normal completed place in `observation_ready`. Thus the two representations differed; the artifact alone did not show that the normal result lacked its existing flag.

The patch computes each flag once using those existing returned-result semantics and shares it with the artifact. Normal pour/stir: returned-to-safe true, observation-ready false; normal place: returned-to-safe false, observation-ready true; successful known empty recovery: both true; unrecovered failure: both false. **No new home action is added.** These existing names must not be interpreted as proof of reaching a robot home joint pose, nor do flags replace physical feedback.

| File | Exact current lines | Change |
|---|---|---|
| `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py` | L2580–L2611 | Measured entry alignment, constant hold branch and shared derivative checks |
| Same file | L2631–L2633; L2655–L2656 | Actual simulation time/mode/error receipt; immediate hold exit on drift |
| Same file | L3588–L3589; L3599–L3600; L3611; L3615 | Shared existing completion/recovery flags |
| `examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py` | L2477–L2478; L3800; L3824–L3825 | Recovery/place artifact-result consistency |
| Same test file | L5087–L5246 | Existing-fixture hold, drift/timer, braking, cancellation, contact/collision and time-receipt regressions |

```diff
- goal = corrected_ik(...); tracking = qualify(...); samples = continued_joint_path(...)
+ if required_hold and endpoint_aligned and issued_speed_is_low:
+     samples = repeat(last_issued_command, refresh)
+ else:
+     goal = corrected_ik(...); tracking = qualify(...); samples = continued_joint_path(...)
+ check_existing_derivative_limits_and_full_sweep(samples)
+ receipt['tracking_mode'] = 'stationary_hold' if stationary_hold else 'pose_tracking'
+ receipt['simulation_time_s'] = float(world.current_time)
+ if stationary_hold and not measured_alignment: held_time = 0; break
- artifact_flags = safely_recovered
+ artifact_flags = result_flags = existing_normal_completion_or_recovery_semantics
```

The ordinary complete two-file diff is `165856/reviewed-source.diff`; the snippet above is explanatory, not a separate implementation.

## Verification and evidence layers

1. **Recorded native evidence:**2302 successfully executed the prior behavior. Its feedback/readiness establish the repeated within-tolerance corrections and observed grip changes. No new physical outcome follows solely from this analysis.
2. **Provider execution fixtures:**the real execute loop with deterministic simulator fixtures verifies stationary commands under small continuing disturbance, immediate exit for tip/axis violations, continuous hold reset, bounded stopping, and cancellation/contact-loss/fresh-collision failure. Flags are checked for normal pour/place, recovery and unrecovered failure. This proves the software path, not native rendering or physical stability.
3. **New native execution:**165856 completed all six stages. Actual feedback and simulation-time window alignment establish both constant holds and the measured comparisons below. Native artifacts show the corrected flag semantics; public process/place summaries do not expose both flags, so artifact/returned-result equality is supported by source and execute fixtures rather than an invented public receipt comparison. No hardware or liquid-transfer measurement is made.

- Old implementation focused red: **8 failed,1 passed**. The original0.35s fixture was extended to0.6s to exercise multiple stationary windows; no production hold parameter changed.
- Initial focused green: **17 passed,305 deselected in9.55s**.
- One complete Isaac Adapter package run: **748 passed,3 skipped in125.37s**.
- The later evidence-only `simulation_time_s` addition and short-window assertions: **17 passed,305 deselected in9.85s**. No second package run is claimed.
- Ruff: four unchanged HEAD findings (twoI001 and twoE731); no new findings. `git diff --check` passed. Pre-existing formatting was not broadened into this patch.

Logs are in163644: `focused-red.log`, `focused-green.log`, `package-tests.log`, `receipt-focused-tests.log`, `lint-comparison.json`; exact test commands are in `test-commands.txt`. The following commands run offline tests, not Isaac:

```bash
cd /home/yanxu/PhyAgentOS-forge
export PYTHONPATH=.:examples/forge-adapters/isaacsim_lab/src:examples/forge-skills/pick-place-workflow/src:examples/forge-adapters/robotwin20/src
.venv/bin/python -m pytest examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py -q -k 'stationary_hold or held_place_releases_after_entering_with_preload or known_lost_grasp_opens_and_reverses or pour_windows_finish or retimed_pour or pour_window_checks'
.venv/bin/python -m pytest examples/forge-adapters/isaacsim_lab/tests -q
bash out/labutopia-quality-20261201/v18.3.2-r05-continuity-review-163644/command.sh
```

## Fresh run provenance and completed closeout

165856 copies exactly eleven launch/configuration inputs, three closeout scripts and `compare_motion.py` from2302. Twelve files are byte-identical; only `command.json`, `profile.json` and station YAML contain ten run-path substitutions. All fifteen files match after path normalization. The full instruction,60/60N drives,0.02/0.2m/s finger speeds,4mm retain, motion/physics thresholds, replan4, provider retry12/15s and execute2700/3600s budgets are unchanged. Video uses the real global and fixed hand-mounted wrist views with overlayfalse; no cards or annotation observer are introduced. No old database, artifacts or acceptance record was copied.

`launch-receipt.json` records launcher **3236522**, command `.venv/bin/python -u out/labutopia-quality-20261201/v18.3.2-r05-r03-stationary-hold-165856/launch.py`, and start **2026-12-01T17:03:56.934813+08:00**. Launcher metadata records host **3236523** starting17:03:56.956136+08:00. The receipt is the launch fact; the retained preparation-time `launch_status` string is not used as a terminal result. The terminal evidence below closes the run; the lead owns acceptance and publication.

Preparation resources at16:58:56+08:00: GPU free12849MiB; RAM available10GiB; swap13/15GiB used; /home48G free, /tmp partition11G free; no prior Isaac/host/worker process. These are preparation-time observations, not a guarantee about subsequent execution.

Final closeout uses this run's actual phase receipts and feedback, simulation-time window alignment, and `compare_motion.py` against2302 under identical near-stop/travel definitions. All six phases have exactly one successful attempt; no failed attempt is omitted. `terminal-summary.json`, `phase-evidence.json`, `hold-analysis.json`, `measured-motion.json`, `motion-comparison.json`, `recovery-timeline.json` and the passed `live-video-manifest.json` supply the results below.

## Simulation-time hold analysis

`165856/analyze_stationary_hold.py` passed syntax/import checks and was run after feedback closure. The partial R05 result is retained as a historical interim artifact; the final `hold-analysis.json/md` covers both bottles and reports `analysis_status=aligned` with no issues. It discovers every process attempt from extracted `phase-evidence.json`. Each assignment is read from SQLite in read-only mode to obtain its actual `readiness_evidence_ref`; tracking windows come from that phase's referenced artifacts. No historical feedback or readiness ID substitutes for missing new evidence.

The script streams each feedback once through the existing `sample_stream`, keeps compact motion/contact/alignment fields, and excludes equal-time bookkeeping samples. Actual window membership is `entry simulation_time_s < sample time <= next entry simulation_time_s`. It derives the issued prefix length from these observed spans, including a stationary window interrupted before all refresh frames. It reports uncovered samples, identity/stage/count mismatches and absent evidence explicitly. It stores no `selected_contacts` blobs, imports no Isaac/Lula and performs no motion.

`hold-analysis.json` and `.md` contain pose-tracking versus stationary-hold windows and actual frames, continuous stationary segments' measured and commanded travel, near-stops, entry error ranges, and contact/grasp counts. Interior and entry-inclusive travel are separate. Old2302's157-frame endpoint-qualified interval is a different population from new explicit stationary windows; it is retained as a labeled reference, not used to infer a like-for-like percentage. Runtime-reported entry errors and feedback alignment fields are used; no new FK result is claimed.

Reproduction command for these closed artifacts:

```bash
cd /home/yanxu/PhyAgentOS-forge
.venv/bin/python out/labutopia-quality-20261201/v18.3.2-r05-r03-stationary-hold-165856/analyze_stationary_hold.py
```


## Native terminal and autonomous continuation / 原生终态与自主续接

165856的task_f724c6a504f94b45于2026-12-01 18:05:49.059743+08:00结算succeeded，数据库与acceptance一致，六阶段全部成功，最终possession_state=empty。两个execute_subtask各只有一次：R05 `tool_c49d1b98660841a6`、R03 `tool_5f3bdfa8fdaa49aa`；两者completed/outcome_known=true/requires_replan=false，终场景分别为:3和:6。launcher3236522、host3236523、worker3236985在终态检查时均退出。

The persisted task and acceptance agree on success, six completed phases and final empty possession. Each bottle has exactly one composite Action; no completed R05 motion was repeated. All three run processes had exited at the terminal check.

R05完成后，R03旧scene的process_features查询触发既有scene-refresh恢复。6个revision包括初始计划、1个计入预算的恢复（使用1/4）及4个不计预算的证据收集/准备revision；后续依次scene.observe、scene.understand、grasp.propose、manipulation.capabilities，再准备并执行R03。无故障注入。task保留两条历史evidence_errors（Query failure和replan requested），不能把最终成功解释成从未遇到失败。

The existing continuation refreshed stale scene evidence, then collected understanding, grasp and capability evidence before preparing R03. One recovery consumed the four-replan budget; four collection/preparation revisions did not. Historical query-failure and replan messages remain in the task. No artificial fault was injected in this run.

## Complete six-phase comparison / 六阶段完整比较

以下全部是2302→165856同一指标定义的实测值，六阶段都满足单次完整成功比较条件；不删掉变差结果。速度/加速度峰值用于描述反馈差异，不能单独当作丝滑度或所有安全限制的证明。

All old→new values use the saved comparison definitions and include adverse changes. Peak measured velocity/acceleration are descriptive; they alone do not establish smoothness or universal limit compliance.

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

总运动时长161.266675078→161.916675112s（+0.650000034s），关节行程48.612934353→48.499517720rad，近停顿36→24。R05倾倒时长下降0.300000016s、行程下降0.204669803rad，近停顿减少12次；其最大速度上升。R05归位慢2.533333465s（+18.03%）、最大加速度增20%；R03抓取虽快2.333333455s，但关节行程和加速度增加；R03倾倒关节行程及加速度上升，归位慢0.650000034s、加速度增加。故本次支持“减少已到位保持中的反复微调和短停”，不支持“所有动作更快/更短/更平滑”。

Summed motion duration increases by0.65s while joint travel and near-stop count decrease. R05 placement slows and its acceleration peak rises; R03 also has unfavorable travel, duration or acceleration changes as shown. The supported improvement is removal of repeated correction during an already qualified hold, not a uniform improvement in every phase.

墙钟按各自launch-receipt.launched_at到terminal_at重新计算：2302从2026-11-30 23:07:07.611915+08至12-01 00:01:20.770459+08，3253.158544s（54m13.158544s）；165856从12-01 17:03:56.934813+08至18:05:49.059743+08，3712.124930s（61m52.124930s），增加458.966386s。旧54分钟数已确认同口径；这含规划、计算和等待，不能由运动保持补丁推断墙钟加速。

The same launch-to-terminal definition gives54m13.158544s for2302 and61m52.124930s for165856, an increase of7m38.966386s. These durations include planning and waiting. No wall-time speedup is claimed.

## Both recorded stationary holds / 双瓶实际恒定保持

| Bottle | Pose tracking windows / frames | Stationary windows / frames | Stationary span from entry s | Command travel rad | Measured interior travel rad | Entry tip error mm | Entry axis error rad |
|---|---:|---:|---:|---:|---:|---:|---:|
| R05 | 546 / 3276 | 25 / 150 | 2.500000130 | 0 | 0.000177752 | 0.352363–0.494159 | 0.005333819–0.010282921 |
| R03 | 297 / 1782 | 25 / 150 | 2.500000130 | 0 | 0.000042915 | 0.079443–0.107000 | 0.000958477–0.000979189 |

两段contact_load_valid、grasp_valid、target_container_aligned均150/150，无缺失；每段命令内部及含入口行程均为0。各自形成一个连续149差分近停顿区间，代表所需保持，不应称为多余停顿。原工艺评估qualified/aligned continuous hold分别2.716666808s/2.750000143s，与2302两瓶相同；最大倾角分别0.995681545/1.003101724rad。150帧stationary模式并非全部合格保持时间，旧157帧重建端点合格段也不是同一统计范围。

Both stationary spans preserve contact, grasp and alignment in every one of150 samples, with zero constant-command travel including entry. Each becomes one continuous required hold interval. Original process evaluation retains2.716666808s/2.750000143s qualified holds, equal to2302. Mode-selected stationary spans, process qualification and the old reconstructed157-frame interval have different boundaries and are not interchangeable.

## Return, flags and evidence boundary / 归位、flags与证据边界

| Bottle | Position return error mm, old → new | Rotation return error rad, old → new | New final fingers m | Final possession |
|---|---:|---:|---|---|
| R05 | 0.154047838 → 0.199838779 | 0.000517693 → 0.000662322 | [0.039999571,0.039999638] | empty |
| R03 | 0.012588595 → 0.069636983 | 0.000306284 → 0.000036596 | [0.039999604,0.039999794] | empty |

两瓶位置归位误差均比2302增大，R05旋转误差也增大；实际place仍成功、手指打开且最终empty。此处只列place最终归位指标，不把pour阶段距原位置的大距离误写为归位失败。

Both positional return errors increase, and R05 rotation error also increases. Actual placement still succeeds with open fingers and empty possession. The table uses terminal placement metrics, not the bottle's distance from its original location while pouring.

本轮六个原生闭合feedback artifact的(returned_to_safe_pose,observation_ready)依次为每瓶acquire=(false,false)、process=(true,false)、place=(false,true)，符合原有execute语义。公开capability_outcome_summary只有acquire可见两字段；正常process/place不透传它们（get为None）。因此artifact/returned result一致性来自共享源码赋值和真实execute fixture回归，本轮原生证据仅证明artifact值；不新增公共摘要字段，不将其解释为回home动作。

Native artifacts show the existing FF/TF/FT phase semantics. Public process/place summaries omit the two fields, so this run does not provide a field-by-field public receipt comparison. Shared assignments in source plus execute fixtures establish artifact/result consistency. No home motion or public contract change was added.

两瓶liquid_amount=unmeasured、transfer_verified=false；这是无液体Isaac运动与工艺保持验证，不证明转移量或硬件能力。既有碰撞、接触和取消机制保持；一次成功及抽帧不能证明任意场景都无穿模。

Liquid quantity remains unmeasured and transfer unverified. The evidence supports this simulated motion and hold result, not real liquid transfer, hardware readiness or collision-free behavior in every scene.

## Complete video and review / 完整录像与主审范围

本轮真实六段原始动作依回执顺序拼接为`165856/R05_R03_场景与轨迹修复_全局与腕部.mp4`，无说明卡/字幕/叠字/新增帧，腕部方向保持。帧数依次1272、3426、996、1336、1932、759，总9721；H264/yuv420p、2560×960、60fps、162.016667s，chapters为空。manifest记录packet9721、最大PTS误差3.333333467e-7s、完整decode exit0、validation=passed。未重复编译。

The video includes all six actual action recordings in receipt order, with no added visual material. It passes frame, timestamp and complete decode checks. Video duration includes the first frame interval of each phase; it is distinct from summed unique-feedback spans161.916675112s and the full planning/execution wall clock.

主审亲看5张抽帧：R05-acquire-final、R05-hold-frame、R03-hold-frame、live-first-frame、live-last-frame。均为真实全局＋腕部双窗，无文字覆盖；末帧夹爪已打开、两瓶归位，标签随瓶可见。主审也核对完整解码和帧数回执passed。这是抽帧视觉验收，不声称逐帧观看或全场无任何穿模。

The lead reviewed those five sampled images and confirmed the real global/wrist views, visible attached labels and the final open gripper with both bottles returned. The lead also checked decode/frame receipts. This is sampled visual review, not a claim to have watched every frame or ruled out every scene intersection.

文档收尾仅修改本报告、12月当前v18.3.2与Latest5；旧2302报告和其他版本原文保留。主会话已发布实现与验证记录为cb4c921b，实际回执如下；本次回执文档的后续提交尚未发生，不预填。

Closeout changes only this report, the current December version and Latest5. Historical reports and canonical versions remain intact. The lead published the implementation and evidence as cb4c921b; the actual receipt follows. No subsequent commit for this receipt update is asserted.


## Published Git receipt / 实际Git发布回执

- Commit: `cb4c921b61b934ef0e857deeeb360186b22e7ec1`; message: `v18.3.2: [policy] 稳定倾倒保持并完成双瓶连续运动验证`.
- Branch: `feature/planning-loop`; git show commit time: **2026-12-01T18:16:55+08:00**.
- `git push origin feature/planning-loop`: **exit0**, remote range `101b0798..cb4c921b`; lead confirmation: **2026-12-01 18:17:27+08:00**.
- 165856的运行输入仍为101b0798及已保存的两文件reviewed-source.diff，未改metadata或原工件；发布commit是后续归档身份。 / The run retains101b0798 plus its saved two-file diff; metadata and original artifacts are unchanged, while cb4c921b identifies the later publication.
- 本次仅记录上述已发生回执，文档回执后续commit由主会话处理；未另行提交或推送。 / This update records only the completed publication; any follow-up documentation commit remains with the lead and has not been invented or performed here.
