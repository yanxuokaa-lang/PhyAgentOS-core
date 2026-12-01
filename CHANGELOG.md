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

## v18.2.0 (2026-11-26 17:44) - codex

### 计划与完成 / Plan and completion

- [policy] [feat] [完成] 接续 2026-11-26 中断工作；relation.target 新增可选 binding_ref 和 scene.bind 直接前置参数来源，编译器保留四个 Query 依赖，Adapter 目标投影保留原 benchmark goal/subtask 及全部三个视觉实体。 / Resume the interrupted work with explicit binding evidence, four direct Queries and Adapter-owned goal projection that preserves benchmark semantics and complete scene coverage. (local)
- [env] [feat] [完成] 新增观测关系目标 Provider，使用当前标定/点云/深度估计 block/table 支撑并核验视觉/执行对应；observed/oracle 按显式来源装配，准备解析器核对持久 Query、binding、映射、pose 与来源证据。 / Add observed block/table targets and validate current identity, geometry and persisted preparation evidence through explicit observed/oracle composition. (local)
- [env] [fix] [完成] 最高 2 mm 顶面点带消除完整方块点云的侧面干扰，复用原点数/倾斜/污染/完整足迹限制；提取已有空闲支撑目标搜索，带来源的关系目标可用于 benchmark 语义准备。 / Select the highest observed 2 mm band using unchanged support constraints and reuse existing free-support search and provenance-bound relation targets. (local)
- [env] [feat] [完成] 将无运动路线准备与执行能力分离，仅修改 engine 的 readiness/contact Query 能力判断；保留 Stack motion_execution_supported=False、实际 _prepare/oracle grasp 拒绝及原控制器校验。 / Separate planning-only support from execution through the Query boundary while preserving Stack motion rejection and controller validation. (local)
- [eval] [exp] [完成] 补齐真实编译/选择/Coordinator 持久记录→Provider→artifact resolver→Preparation 贯通，覆盖不同视觉/执行身份、完整碰撞覆盖、证据漂移和几何失败；修复新测试 fixture 的先写后读与缓存变更。 / Exercise production preparation with differing identities and complete collision coverage, failure cases and corrected fixture creation/cache mutation. (local)
- [policy] [fix] [完成] 主审发现本轮 relation.target 发布 YAML 漏同步；补齐来源和参数，保留既有 implementation_id/unknown_semantics 并同步 Runtime，新增完整相等和合法 binding 输入/严格输出回归。 / Resolve the review finding by synchronizing the published relation contract, retaining metadata and testing complete equality and normalized bound-query output. (local)
- [eval] [exp] [完成] 保存 seed0 的真实历史 RGB-D 离线诊断：原采集 2026-11-26T09:48:52.061150Z，最高点带拟合成功，保守包络仍超过方块足迹。未启动新仿真、感知模型或 Action。 / Preserve an offline diagnostic of the original capture; top fitting succeeds but conservative envelopes still exceed support, with no new simulator, perception run or Action. (local)
- [model] [docs] 所有权：通用层负责关系语义/依赖，Adapter 负责几何/身份/来源，Coordinator 独有任务修订/结算/恢复，Runtime/Gateway 独有执行/取消。新鲜度边界为当前 scene/observation/calibration/binding；最小贯通用例以不同视觉/执行实体准备成功，client.start=0；未新增 hash、gate 或并行状态库。 / Preserve domain and lifecycle owners and the existing evidence freshness boundary, verified through differing-identity preparation with zero starts and no new defensive mechanism. (local)

### 文件变更详情 / Exact file changes

- [env] [feat] [新增] `examples/forge-adapters/robotwin20/src/robotwin20_adapter/observed_relation_target.py` L1-L175：当前 binding/标定/完整映射、原目标投影、点云世界变换、最高顶面/table 支撑与来源工件。 / Implement current-binding identity projection, calibrated support geometry and source artifacts. (local)
- [env] [refactor] [修改] `examples/forge-adapters/robotwin20/src/robotwin20_adapter/grounding.py` L605-L631、L633-L683、L713-L745、L775-L780：提取复用空闲支撑搜索，允许带来源/证据的关系目标准备，并保留普通目标策略。 / Reuse support search and provenance-bound relation targets while preserving ordinary target policy. (local)
- [env] [feat] [修改] `examples/forge-adapters/robotwin20/src/robotwin20_adapter/persistent_deployment.py` L32、L393-L394：按 route_geometry_source 选择 observed/oracle Provider。 / Select the explicit geometry provider. (local)
- [env] [feat] [修改] `examples/forge-adapters/robotwin20/src/robotwin20_adapter/stack_relation_inputs.py` L53-L95：观测输入核对绑定/完整映射/目标 pose/标定/点云/深度/支撑工件，oracle 保留执行身份要求。 / Validate observed evidence while preserving oracle identity requirements. (local)
- [env] [feat] [修改] `examples/forge-adapters/robotwin20/runtime/robotwin_blocks_ranking_adapter.py` L18、L228；`examples/forge-adapters/robotwin20/runtime/robotwin_persistent_engine.py` L499：声明路线准备能力，两个准备 Query 消费该能力，实际执行能力不变。 / Declare planning capability without changing motion support. (local)
- [policy] [feat] [修改] `examples/forge-skills/pick-place-workflow/src/pick_place_workflow/agent_planning.py` L442、L469-L500、L505、L518：可选领域 projection、证据与场景实体校验，bind 同时成为 grasp/target 依赖。 / Compile projected identities, full scene coverage and explicit binding dependencies. (local)
- [policy] [fix] [修改] `examples/forge-skills/pick-place-workflow/src/pick_place_workflow/relation_target.py` L17、L32-L37、L49、L97；`examples/forge-skills/pick-place-workflow/contracts/relation.target.tool.yaml` L10-L14、L17、L23：同步参数来源、可选 binding 与既有发布元数据/说明。 / Synchronize runtime and published relation specifications. (local)
- [eval] [exp] [新增] `examples/forge-adapters/robotwin20/tests/test_observed_relation_target.py` L1-L179：真实绑定、保留 benchmark 目标、非单位相机位姿、block/table、密集侧面和 11 类失败。 / Test real binding, source retention, calibrated geometry and support failure cases. (local)
- [eval] [exp] [修改] `examples/forge-adapters/robotwin20/tests/test_stack_relation_context.py` L37-L42、L57-L396、L423-L467：真实选择/持久记录/Query 到 observed Preparation 贯通与 6 类工件漂移拒绝。 / Exercise durable production preparation and six artifact-drift cases. (local)
- [eval] [refactor] [修改] `examples/forge-adapters/robotwin20/tests/test_stack_relation_preparation.py` L19-L26、L38-L43、L64-L65：组合 fixture 接受真实 Grounding，保留原 oracle 用例。 / Let preparation fixtures use real observed Grounding. (local)
- [eval] [exp] [修改] `examples/forge-adapters/robotwin20/tests/test_robotwin_task_adapters.py` L199-L245；`examples/forge-adapters/robotwin20/tests/test_persistent_deployment.py` L11、L44-L45、L53、L128：验证无运动 Query/执行拒绝和显式来源装配。 / Verify planning-only entry, motion rejection and deployment source selection. (local)
- [eval] [exp] [修改] `examples/forge-skills/pick-place-workflow/tests/test_agent_planning.py` L3-L4、L25、L372-L418；`examples/forge-skills/pick-place-workflow/tests/test_relation_target.py` L1-L17、L64-L78：projection 合法/非法值，发布完整一致性和 binding 规范输出。 / Test projected domain values and published bound-query behavior. (local)
- [eval] [exp] [新增] `out/robotwin-stack-20261127/114119/observed-cloud-diagnostic.json` L1-L264：源采集时间/scene/calibration、源提交/分析 HEAD、seed、原全云失败、最高点带拟合、足迹与保守世界包络；offline_saved_capture / current_scene_claim=false / motion_started=false。 / Persist traceable offline geometry measurements and execution scope. (local)
- [docs] [docs] [修改] `docs/forge/ROBOTWIN_STACK_CONTINUATION_20261126.md` L1-L110：当前实现、所有权、依赖、配置、真实负结果和下步路线；`changelog/2026-11_part5.md` L689-L817、`CHANGELOG.md` L55-L183：完整双语条目和最近五版本同步。 / Update continuation and synchronized detailed latest-five records. (local)

### 关键 Diff / Key before-and-after diff

```diff
# Domain plan / Adapter target composition
- bind only the moving entity; relation.target independent of scene.bind
+ preserve relation_projection.scene_entity_refs for all three observed objects
+ scene.bind -> grasp.propose and relation.target; four direct Queries -> relation.establish
- PersistentRelationTargetProvider(client) for all route sources
+ ObservedRelationTargetProvider(grounding, task_name=task_name) if observed else existing oracle provider
```

```diff
# Measured support and preparation
- support = estimate_support(points, support_ref, policy)
+ top = points[points[:, 2] >= points[:, 2].max() - policy.inlier_distance_m]
+ support = estimate_support(top, support_ref, policy)
- require relation entity identity to equal execution identity for all sources
+ observed evidence must match the persisted binding, complete execution mapping, pose and calibration
+ oracle evidence retains execution-identity equality
- scene_facts always resolves benchmark target under benchmark_task_definition
+ an explicitly registered relation target with source evidence uses its selected geometry
```

```diff
# Planning-only Runtime capability and publication
- if not self.task_adapter.motion_execution_supported:  # readiness/contact Queries
+ if getattr(self.task_adapter, "route_preparation_supported", False) is not True:
+ Stack/RGB.route_preparation_supported = True
# Stack.motion_execution_supported remains False; _prepare/oracle grasp checks remain.
+ relation.target optional binding_ref and scene.bind argument_source_requirements in YAML and runtime
+ retain implementation_id/unknown_semantics in both; assert parsed YAML == runtime ToolSpec
- calibration = _artifact_path(tmp_path, not_yet_created_ref)
+ create fixture calibration path first; use strict artifact reads only after creation
```

### 真实离线测量与接续 / Offline measurements and continuation

- [eval] [exp] 保存采集时间 **2026-11-26T09:48:52.061150Z**，scene `stack_blocks_three-0-1`，seed0；e1/e2/e3 原云 860/1095/1108 点，全云水平共识均失败；最高 2 mm 点带 458/580/600 点均通过既有支撑拟合。 / All three highest bands fit the unchanged policy after full-cloud side-face contamination is removed. (local)
- [eval] [exp] 顶面 XY 依次为 0.06153×0.06174、0.06164×0.06242、0.05146×0.05022 m；原 camera envelope 的保守世界 Y 尺寸为 0.12980/0.12290/0.10829 m，完整足迹堆叠继续拒绝。保留原包络、阈值和原始采集新鲜度。 / Measured footprints remain smaller than conservative world envelopes, so stacking is unavailable under the unchanged full-footprint rule. (local)
- [env] [docs] 既有 `/home/yanxu/robotwin20-runtime/stack-blocks-three/qualification-20261126-175135/old-qualification-compatibility.json` 记录 valid approved_pass，已确认旧控制器包兼容当前 sources/runtime；本轮未重跑控制器。后续先改善观测对象几何/稳定支撑，再实测 stack route/contact/stop，最后同一 AgentTask 连续三块。 / Existing controller qualification is compatible; observed geometry and stack-specific execution evidence are the remaining stages. (local)

### 验证与已复现旧失败 / Validation and reproduced existing failures

- [eval] [exp] 主审最终原 18 套件加 observed_relation_target / robotwin_task_adapters 共 **20 套件 564 passed in 20.99s**；覆盖 YAML/runtime equality 和新增合法 binding 回归。执行代理最终定向 relation_target/context **37 passed in 6.60s**，此前五套件 **96 passed in 6.84s**。 / Parent final review passed 564 scoped tests; implementation-agent focused validation passed 37 after contract synchronization and 96 in the preceding five-suite run. (local)
- [eval] [exp] 主审在最后新增两个契约测试前扩大到 Adapter/Skill 两目录：**1802 passed, 15 failed, 1 skipped**。另一清单执行代理在隔离 HEAD `6be7fb35` 精确重跑同 15 项，**15 failed in 2.77s**；主审核对 `/tmp/robotwin-head-check-skfeu8qb` 的 import-proof/结果确认不是工作树导入。 / Every broad-run failure reproduces against the isolated original HEAD, with imports verified by the parent; the broad run is not green. (local)
- [eval] [docs] 旧失败范围：persistent_task_video(1)、binding_freeze(1)、capabilities(1)、composite_manipulation(4)、full_workflow(1)、grasp_propose(2)、manipulation_prepare(1)、object_acquire(1)、persistent_runtime(1)、release_bundle(1)、task_verification_context(1)。保留这些旧 fixture、发布 schema/版本/锁和历史输出，不扩大本轮修改。 / These existing fixture, discovery, publication and release failures remain outside this observed-relation change. (local)
- [chore] [fix] 主审对本任务全部 **15 个** 新增/修改 Python 文件执行完整 Ruff，全部通过；执行代理亦通过本轮文件 Ruff、git diff --check。Blocker/Major 已处理：发布 relation YAML 缺字段已修并加回归。 / All changed Python files pass full lint, and the review's relation-publication Major is resolved with a regression test. (local)
- [eval] [docs] 契约/Provider 证据覆盖生产准备，外部规划/碰撞/接触/worker 由 fixture 替换；真实证据为历史采集的离线几何测量。client.start=0，未启动新仿真/感知/动作，尚无本轮 stack route/contact/stop 或三块连续执行成功证据。 / Preparation contracts and offline measurements have explicit evidence scope; stack execution qualification remains open. (local)

```bash
export PYTHONPATH=examples/forge-adapters/robotwin20/scripts:examples/forge-adapters/robotwin20/runtime:examples/forge-adapters/robotwin20/src:examples/forge-skills/pick-place-workflow/src
test_files=(
  tests/test_planning_dispatch.py
  tests/test_planning_loop.py
  tests/test_planning_task_integration.py
  tests/test_planning_projection.py
  tests/test_planning_source_assembly.py
  tests/test_planning_dispatch_bootstrap.py
  tests/test_planning_end_to_end.py
  examples/forge-skills/pick-place-workflow/tests/test_agent_planning.py
  examples/forge-skills/pick-place-workflow/tests/test_relation_execution.py
  examples/forge-skills/pick-place-workflow/tests/test_relation_target.py
  examples/forge-adapters/robotwin20/tests/test_stack_relation_context.py
  examples/forge-adapters/robotwin20/tests/test_stack_relation_preparation.py
  examples/forge-adapters/robotwin20/tests/test_stack_relation_execution.py
  examples/forge-adapters/robotwin20/tests/test_persistent_host.py
  examples/forge-adapters/robotwin20/tests/test_persistent_preparation.py
  examples/forge-adapters/robotwin20/tests/test_persistent_deployment.py
  examples/forge-adapters/robotwin20/tests/test_grounding.py
  examples/forge-adapters/robotwin20/tests/test_route_inputs.py
  examples/forge-adapters/robotwin20/tests/test_observed_relation_target.py
  examples/forge-adapters/robotwin20/tests/test_robotwin_task_adapters.py
)
.venv/bin/python -m pytest -q "${test_files[@]}" --tb=short
python_files=(
  examples/forge-adapters/robotwin20/runtime/robotwin_blocks_ranking_adapter.py
  examples/forge-adapters/robotwin20/runtime/robotwin_persistent_engine.py
  examples/forge-adapters/robotwin20/src/robotwin20_adapter/observed_relation_target.py
  examples/forge-adapters/robotwin20/src/robotwin20_adapter/grounding.py
  examples/forge-adapters/robotwin20/src/robotwin20_adapter/persistent_deployment.py
  examples/forge-adapters/robotwin20/src/robotwin20_adapter/stack_relation_inputs.py
  examples/forge-adapters/robotwin20/tests/test_observed_relation_target.py
  examples/forge-adapters/robotwin20/tests/test_stack_relation_context.py
  examples/forge-adapters/robotwin20/tests/test_stack_relation_preparation.py
  examples/forge-adapters/robotwin20/tests/test_robotwin_task_adapters.py
  examples/forge-adapters/robotwin20/tests/test_persistent_deployment.py
  examples/forge-skills/pick-place-workflow/src/pick_place_workflow/agent_planning.py
  examples/forge-skills/pick-place-workflow/src/pick_place_workflow/relation_target.py
  examples/forge-skills/pick-place-workflow/tests/test_agent_planning.py
  examples/forge-skills/pick-place-workflow/tests/test_relation_target.py
)
.venv/bin/ruff check "${python_files[@]}"
git diff --check
```

### Git 提交 / Git receipt

- Commit: `23730d4c319604ec66fed588a2d82b48d5302d65`; Branch: `feature/planning-loop`; 时间 / Time: 2026-11-27 12:34:46 +0800.
- [chore] [docs] 主审于 2026-11-27 12:35:50 +0800 确认 `git push origin feature/planning-loop` 成功（exit 0），推送范围 `6be7fb35..23730d4c`，远端分支 `feature/planning-loop`。 / At 2026-11-27 12:35:50 +0800, the parent confirmed successful push (exit 0) of `6be7fb35..23730d4c` to `origin/feature/planning-loop`. (commit 23730d4c)
