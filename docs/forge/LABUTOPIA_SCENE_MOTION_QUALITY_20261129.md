# LabUtopia 场景与轨迹质量修复 / Scene and trajectory quality

**当前结论 / Current result: v18.3.1已完成无液体Isaac仿真验收，2302于2026-12-01 00:01:20.770459+08:00结算succeeded，R05→R03六阶段6/6成功、两瓶放回且最终empty；741 passed、3 skipped。专用安全观察字段未宣告ready。[跳转最终结果与完整视频](#final-2302)。 / Scoped simulation acceptance is complete, with six successful phases and final empty possession; dedicated safe-observation readiness remains unestablished.**

版本 / Version: v18.2.2实现，v18.3.1复审与修复。以下准备、启动、运行中与待验叙述均为当时历史记录；223017/214123失败和2250未动作阻塞不因后续成功而改写。2302最终验收见末节。 / Earlier preparation, pending and failed-run records retain their historical meaning; the final section closes run2302.

## 来源与范围 / Provenance and scope

- 运行时源码 / Runtime source: `e381ecace19ed724bd41625cc45e684e2b7431a4` + 本轮已审补丁[reviewed-source.diff](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/reviewed-source.diff)；实现与报告发布 / Published implementation and report: `cbf09c1157ada0f52606dc0d3a44b1f0e8463ce0`，branch `feature/planning-loop`。
- Configuration source: `out/labutopia-elevated-20261126/v18.0.4-r05-r03-evidence-recovery-143036` (successful six-stage R05→R03 run).
- New evidence: `out/labutopia-quality-20261129/v18.2.2-scene-audit-194500`.
- First task: `out/labutopia-quality-20261129/v18.2.2-r05-r03-scene-motion-202423`; task_5e332efca05640c8 started20:42:52 and failed20:59:19 on2026-11-29+08:00. Original artifacts and source diff are preserved.
- Second task: `out/labutopia-quality-20261129/v18.2.2-r05-r03-fresh-tracking-212732`; task_4c5fea3fd9404373, launched21:28:36, ended this host run as `waiting_for_user`. Acquire succeeded; pour issued no motion command.
- Third task (now failed): `out/labutopia-quality-20261129/v18.2.2-r05-r03-entry-contact-214406`; parent launched at2026-11-29T21:45:42.696763+08:00, launcher1827256, with the reviewed raw-contact entry repair; task_06d9f3aeb26642c8 later failed during pour payload qualification. Eleven input configurations match212732 after path normalization; no prior task/DB/artifacts copied.
- 仿真无液体、无硬件；外部LabUtopia资产与历史运行工件不修改。新实例和调度不同，不能将旧任务成功直接归给新实现。 / Simulation only, without liquid or hardware; source assets and historical artifacts are preserved. Previous task success does not validate the new implementation.
- Seed/checkpoint不适用：没有训练或checkpoint变化，现runner未暴露固定task seed。 / No training/checkpoint change or fixed task seed is involved.

## 架构归属 / Ownership

- Agent/Tool/domain语义及opaque引用保持；scene geometry、USD/PhysX与轨迹时间化属于Isaac Adapter。 / Domain contracts remain stable; USD, physics and timing are Adapter mechanisms.
- 替换Provider不要求调用方识别USD路径或SDK对象；本次新增配置与证据仅Adapter私有。 / Replacing the Provider does not expose SDK objects or scene paths to callers.
- 新capture→interpretation→candidate→preparation→feedback仍构成执行证据链；静态或被动probe不等同于真实任务成功。 / Fresh capture remains the execution evidence boundary.
- Runtime/Coordinator继续独占取消、结算、预算和恢复。无新scheduler/hash/gate。 / Lifecycle and recovery ownership are unchanged.
- 最小边界回归包括标签世界变换、读取不重写、retimed插值碰撞、fresh纠偏、cancel与失抓。 / Tests exercise transform, readback, interpolation and execution failure boundaries.

## 场景证据与修复 / Scene evidence and changes

`scene-audit.json` 实际加载143036 scene：8试剂瓶、1烧杯、1玻璃棒、6试管、1试管架、8归位标记。瓶/杯/棒/管均有可见有效collider；归位标记是视觉装饰，不能称物理缺陷。隐藏旧资产的disabled collider与17条过滤关系不作为可见物体缺陷。 / All movable laboratory objects have colliders; visible support coverage requires separate examination.

8个BottleLabel原在wrapper下，与动态`Model/mesh`为兄弟。`scene_physics`从composed USD完整复制标签到刚体子节点，在session层隐藏旧标签；用`old_world * rigid_world_inverse`保留世界点、UV、材质，清除resetXformStack，无新增刚体/碰撞。真实USD测试覆盖旋转、非均匀父缩放和重复初始化。 / The label now inherits the rigid body's motion while preserving its original appearance and source layers.

试管架中板1943与立柱1939/1942/1940/1941缺CollisionAPI。原native ray五处各0/64 own hits；仅补这些可见静态支架的triangle collision后各64/64。底板1944/顶板1938原已有碰撞。 / Five support meshes lack collision coverage; the explicit session configuration repairs those meshes only.

独立1mm半径/1g小球以20mm/s撞击原网格：无collider对照5/5穿过约10mm且无接触；修复5/5停在表面外约1mm。最大负contact separation为0.000210mm。`rack-impact-1mm.json`保存实测，非仅凭中心跨面判断。 / Controlled isolated impacts verify actual blocking and contact penetration.

离线wrapper默认metersPerUnit=.01；真实World初始化后为1m/Z，physics dt=1/960、control dt=1/60。不能把离线metadata当运行缩放根因。 / Native stage units are correct.

### 试管探针限制与后续 / Tube probe correction

首轮静置探针使用RigidPrim默认构造，随后主审发现它会重写xform并将sleepThreshold设0。旧`native-probe`、`native-fixed-probe`、`tube-default/precision-probe`结果保留，但不能作为生产参数验收依据；旧10s探针因此停止。 / Earlier tube measurements are affected by the observer and do not authorize production parameters.

非重写A/B改为`reset_xform_properties=False, prepare_contact_sensors=False`，保存view创建前后root/session差异；两组diff均为空。两组各10s，最后2s以60Hz记录位姿和线/角速度，报告真实contact-point计数，缺数据不能称零穿透。 / Controlled readback preserves stage layers and distinguishes missing contact data from a measured zero.

试验参数：default hullVertex64/maxHulls32/error10%/shrinkWrapfalse/voxel500000/minThickness.001；precision128/128/1%/true/2000000/.0001。主审已依据非重写对照批准production可选convex_decompositions及新run采用该precision配置；质量/摩擦/scale不变。原继承轴正交、非均匀比例1.123，无剪切，未烘焙或改为kinematic。 / The measured precision configuration is adopted, retaining source scale, mass and dynamics.

生产`IsaacPhaseMotion.body`也显式禁止SingleRigidPrim重写xform，保留原contact/sleep语义。constructor/cache回归通过；独立native实际body读取最大世界点误差0、ops及simulationtime不变。 / Body readback must not alter geometry.


### 非重写10s实际对照 / Non-mutating ten-second comparison

两组view构造前后root/session均完全一致，六根末2s位姿范围与线角速度均为0。 / Both groups settle with unchanged view-construction layers.

| Tube | Default source→final xyz mm | Default angle ° | Precision source→final xyz mm | Precision angle ° |
|---|---|---:|---|---:|
| _______1937 | 2.448,1.422,0.035 | 11.276 | -0.010,0.002,-0.467 | 0.056 |
| _______1953 | 2.665,1.243,-0.084 | 7.538 | -0.001,-0.000,-0.467 | 0.001 |
| _______1951 | 2.144,-2.759,-0.042 | 34.889 | -1.002,-0.356,0.104 | 7.501 |
| _______1952 | -4.526,0.562,0.963 | 15.833 | -0.254,-0.815,-0.325 | 3.243 |
| _______1949 | 7.685,-0.857,0.613 | 16.224 | -0.002,-0.001,-0.467 | 0.002 |
| _______1950 | 3.126,0.895,0.023 | 4.133 | 0.958,0.105,-0.069 | 7.255 |

默认组观测窗口记录最大4.627mm负contact separation；precision六根实际contact points数为762/762/8/2280/762/1，窗口中未记录负separation，不能覆盖reset前期或宣称全部穿模消失。1950单根角度未改善；总体最大xy从7.733降至1.063mm，最大倾角34.889降至7.501°。 / Evidence supports reduced cooking expansion and initialization displacement, with explicit residuals and observation limits.

## 轨迹修复 / Trajectory changes

原pour/place逐1cm/0.04rad IK点单独rest-to-rest，产生频繁停顿。本次用既有连续时间化函数生成实际控制采样；每个retimed sample及扫掠段仍验证limits、workspace、robot/payload碰撞，release/retreat保留已释放物体位置，hold和接触切换不吞。 / Continuous sampling preserves all existing admission and execution checks.

倒液几何：侧上方直立→容器正上方直立→高位绕同tip倾斜→倾斜下降/保持→倾斜抬升→高位回正→撤离。低位直立会让瓶身进入烧杯，因此不采用；平移与倾斜分开。derived opening rim在相关段使用同一执行点，身份仍明确记录。 / High tip-pivoting separates translation and rotation without inserting an upright bottle into the receiver.

首轮仅在process/exit段入口fresh重规划、段末纠偏，真实实跑证明无法覆盖段内滑移。当前修复统一transport/process/exit的短前瞻fresh追踪：最多0.5s名义路径、最多0.1s实际采样后更新实测attachment；qualify与C2时间化保持已发命令v/a，非终点保留路径末端切线，真正几何/hold边界才停稳。名义progress单调且不随墙钟推进；hold仅在2mm/.02rad实测到位后计时，漂出即清零。完整limits/workspace/扫掠碰撞与contact/cancel仍保留。place lower重规划沿既有时间化。 / The actual failed run motivates fresh short-window tracking through transport, process and exit, preserving issued-command derivatives, bounded stopping, measured hold and all safety checks.

已有direct策略改为优先，staged保留回退；是否在真实场景更短仍由新资格化和实跑决定。 / Direct routes are preferred when qualified, with staged fallback retained.

## 对照指标 / Comparison metrics

143036成功feedback的既有实测：

| Bottle/phase | Seconds | Joint travel rad | TCP path m | Near-stop intervals | Max measured rad/s | Max measured rad/s² |
|---|---:|---:|---:|---:|---:|---:|
| R05 acquire | 35.183 | 13.173 | .919 | 7 | .399902 | .551891 |
| R05 pour | 59.333 | 12.900 | 1.032 | 63 | .282980 | .803375 |
| R05 place | 24.233 | 4.218 | .560 | 27 | .112503 | .793934 |
| R03 acquire | 61.583 | 16.958 | 1.071 | 8 | .387146 | .689120 |
| R03 pour | 65.367 | 15.066 | 1.128 | 107 | .281510 | .800371 |
| R03 place | 32.067 | 5.746 | .708 | 41 | .186038 | .799942 |

near-stop=max(abs(diff(q)/diff(t)))<.005rad/s持续至少3帧；含必要hold，不能把全部区间称为多余停顿。新run将同定义比较travel、速度/加速度、TCP长度与停顿。 / The measure includes required holds and is used consistently, not as a count of all unnecessary stops.

旧六feedback已用本run的measure_phase_motion.py流式复算，各项与既有测量一致；速度为实际dq/dt，加速度为相邻速度差/时间中点差，不人为补零端点。 / Recorded velocity and acceleration use actual time differences without fabricated endpoint samples.

## 验证与新运行 / Validation and prepared run

- 首轮714 passed/3 skipped与read_runtime定向18 passed/3 skipped保留；当前窗口修复后完整Isaac包719 passed,3 skipped in42.13s，集中执行/失败边界8 passed。跳过均离线Python无PhysxSchema；测试、Provider测量和真实任务结果分别记录。 / Current package validation passes719 tests; contract/fixture, native provider and real execution evidence remain distinct.
- scene_physics及两相关测试Ruff通过，phase_motion既有I001与测试已有I001/两E731保持HEAD同样结果；git diff --check通过。 / No new lint violations; existing findings are not changed incidentally.
- 新运行从143036只复制11启动/配置资源；保持60/60N、.02/.2m/s、retain4mm、replan4、12 provider retry/15s delay、execute2700/3600以及原完整指令。移除旧实验calibration故障注入，保留真实global+wrist两窗、overlay=false，无observer或卡片。 / Original successful-run physical and task settings are retained with no fault injection.
- 首轮202423四项输入/源代码保留，R05 acquire成功、pour碰撞拒绝且holding/safe pose未确认，任务failed；主会话已提取terminal-summary与原task/events/receipts。第二轮212732验证窗口追踪，但入口raw接触时间边界误报导致waiting_for_user；第三轮214406修复该边界，所有物理与任务参数保持。 / The independent reruns preserve physics and task settings while testing the recorded execution fixes.
- 精确代码输入为HEAD加本run的reviewed-source.diff（只含Isaac源码/config/tests，包含最后read_runtime修正）；启动资源/命令/配置差异/PID回执均在本run。 / The plain source diff and run inputs identify the actual loaded implementation.

```bash
PYTHONPATH=.:examples/forge-adapters/robotwin20/src:examples/forge-adapters/scene-understanding-http/src:examples/forge-adapters/isaacsim_lab/src:examples/forge-skills/pick-place-workflow/src .venv/bin/python -m pytest -q examples/forge-adapters/isaacsim_lab/tests --tb=short
# Parent owns this single launch; do not launch a duplicate:
.venv/bin/python out/labutopia-quality-20261129/v18.2.2-r05-r03-fullpose-refinement-223017/launch.py
```

首轮202423原生scene-physics/7477d92f59644866b48893b7f6ba4530.json确认8标签、5支架及6tube cooking、外部源未改。R05 readiness cc06fd1954954d949d7dc53add95508d首direct通过，86几何steps→970连续控制采样，随后acquire实际成功。 / Native scene loading and direct acquisition success do not establish success of the later pour.

## 首轮失败与连续追踪复测 / Failed first run and fresh tracking retry

R05 acquire feedback `4ef46214fd434873909bc8ef8e10d308`：21.183s、joint travel7.64492rad、TCP路径.741297m、near-stop4、max measured v.394592rad/s、a.607896rad/s²；比旧143036的35.183s/13.173rad/.919m/7更短。此对照只证明本次抓取，不能外推后续倾倒。 / The actual acquisition is shorter, with phase-specific evidence only.

pour feedback `b788a936b80d403a9480d459b383b672`拒绝TargetBeaker payload collision，qualified hold0/process_completedfalse；任务20:59:19.609404+08终态failed、holding且安全姿态未确认。初始readiness `920c06b180e14959b8d300a982b48f20`2749采样；process入口fresh readiness `d248b5b085224e23a78418fb4b7058eb`657采样。不能在旧task上直接重试或宣称归位。 / The collision checker rejects the unsafe predicted pose, and no safe return is established.

误差分解：入口相对原attachment的旋转15.2119°中，实际tool-axis变化15.1750°、tip8.7581mm；不是仅轴对称yaw。process段内又变axis3.3326°、tip1.6636mm，而机械臂command tracking最大仅.000515rad、末端.000083rad。target/tool_frame一致，问题是冻结整个长段的attachment关系，段末纠偏赶不上真实滑移。 / Accurate joint tracking coexists with tool drift; fresh attachment must be tracked within a segment.

当前`phase_motion.py` L258–285实现C2命令接续，L2534–2625实现有界fresh窗口、实测终点/hold，L3260–3266保留每个实际命令的measured→command扫掠。`test_phase_motion.py` L4505–4676覆盖实际execute持续漂移、0.85servo响应、小跟随滞后、有限段完成、连续hold、最终常值命令接续与workspace/collision/cancel/contact失败。源文件精确差异在212732的`tracking-update.diff`；全部运行源码为`reviewed-source.diff`。 / Both the incremental repair and exact complete run source are preserved as ordinary diffs.

| Fixture | Actual commands / seconds | Nominal samples | Ratio | Max command v / a | Servo lag max rad | Near-stop actual / nominal |
|---|---:|---:|---:|---:|---:|---:|
| Continuous drift, exact servo | 740 /7.40 | 466 | 1.588 | .238369/.798471 | ~0 | 7/7 |
| Continuous drift, .85 response | 740 /7.40 | 466 | 1.588 | .239121/.796102 | .000421881 | 7/7 |

漂移fixture持续到最后一帧；6几何段progress单调，真实命令v/a含末尾追加两帧常值检查均在.4/.8限值内。旧窗口每次远端rest导致2.38–2.42倍减速，改非终点切线接续后降为1.588倍，未增加near-stop；这仍是fixture证据，真实新run正在验证。 / Finite completion and bounded continuation are established in the execution fixture, not claimed as native task success.

212732的`preparation-review.json`验证11配置归一相同，3收尾脚本语法通过，无旧DB/artifacts；`resources-preparation.json`记录21:28:09 GPU空闲13700MiB、RAM available12564068kB、磁盘56348459008B、无旧host/Isaac。主会话21:28:36启动后，本执行代理停止修改生产代码；新任务终态和全部真实动作无字双窗视频待后续汇总，不提交/推送。 / Parent owns monitoring and publication of the new task; all executed motion, including failures or recovery, remains eligible for the final chronological video.

## 原生入口接触时序与第三轮 / Native contact-entry timing and third run

212732 R05 acquire成功；pour feedback `0aa58e1…`只有一个stopped样本，contact_substep_samples=[0,0]且window start=end21.202084，world_change_started=false。原因是新窗口起点等于当前simtime，raw sensor帧早一个physics substep：valid()已capture且manifold满足2dt新鲜度，但帧被interval下界排除，导致sum(load)=0。不是实际失抓证据。Runtime保持uncertain，进行两次fresh scene/understand只读核对后请求确认，任务为waiting_for_user；没有复活该task或修改结算行为。 / The raw evidence was excluded by the new interval boundary; the resulting unknown possession was reconciled without further motion.

`phase_motion.py` L3017–3026仅在retimed pour初始入口将window.start设now-2dt并capture(require_raw_frame=True)，原始timestamp、selected contact/impulse记录为measured_pour_entry_contact；没有插空步或施加动作。第一实际命令前原begin()恢复正常interval，持续接触/碰撞检查保持；旧、未来、缺失、单侧、他物、零载荷均不许可动作。 / A one-time raw evidence bootstrap fixes the actual boundary without weakening ongoing load requirements.

`test_phase_motion.py` L4508–4569用真实空窗口进入execute：raw time=now-dt/16、双侧选定body正load时通过，取证时worldtime与steps不变；第一step重置验证通过。6种无效raw输入全部零命令拒绝；missing沿既有采样失败/最终读数unknown语义，未改通用恢复。集中15 passed in5.99s，包726 passed/3 skipped in42.13s；git diff --check通过。 / The actual execution boundary is covered, including valid substep-aged evidence and all requested rejection cases.

214406仅复制212732的11配置/启动脚本和3收尾脚本，配置归一全部相同；reviewed-source.diff保存精确完整源码，entry-contact-update.diff保存对212732增量。21:44:50资源GPU空闲13560MiB、RAM available14603788kB、磁盘56165617664B、无旧host/Isaac。主会话已于2026-11-29T21:45:42.696763+08:00启动，launcher1827256，launch-receipt已保存；本执行代理停止所有写入，待真实任务结果。 / Parent launched the fresh run with recorded source, input and resource evidence; final task execution remains pending.


## 第三轮精度失配与第四轮准备 / Third-run precision mismatch and fourth preparation

214406原生入口raw时序已通过：window21.168751–21.202084、raw21.201042，双侧impulse .0162028/.0228790Ns。后续出现133个rotation端点窗口的qualified goal等于实测q，最终仍进入process；不是永久死锁。pour feedback `6a87af0eb8574667b624c5ff93fb3218`最终因TargetBeaker payload collision拒绝，max tilt .9890056rad、qualified hold0、安全姿态未确认。主会话已保存终态与指标：48.883s、travel7.946rad、TCP .71837m、near-stop6、max v .33856/a .79007。 / Entry evidence is valid, but coarse IK acceptance loses corrections and the later process qualification fails; no successful pour or full-task claim is made.

Standalone Lula复放不加载Isaac：rotation窗口67/133的旧qualify把纠偏重新求成warm_start，tool axis .0212117/.0207749rad，超过.02。完整pose local原能改善，却被随后SDK早停吞掉。默认2-point与3-point/1e-4对照均在120迭代限内残差收敛不完全，未证明float32差分根因；失败horizon的原完整pose求解本身可近零，因此不改全局雅可比/迭代/阈值。 / Saved native kinematics establish lost refinement, not a proven global numerical-differentiation defect.

修复仅`phase_motion.qualify` L2074–2088：pour且path_tool_frame存在时强制现有完整pose局部精修；成功、有限、界内、近邻primary可作精修seed，否则仍用实测q。最终delta与全部sweep仍从实测q检查，stir/Tool/Runtime/tool fallback不变。新回归模拟SDK容差内返回warm_start，实际修正完整姿态并验证扫掠碰撞仍拒绝；旧实现4项全部失败。另4项测试覆盖nearby/大跳/越界/失败seed；两处旧exit-failure fixture仅在exit注入失败，其他阶段真实求解。 / Full-pose refinement is preserved consistently across preparation and fresh windows without freeing axial rotation or weakening checks.

最终Lula复放：窗口67/133的tool axis .011857/.013311rad且实际Δq .007716/.006933rad；失败horizon用有效primary seed精修后tool误差 .02147mm/.00022376rad，完整body .01149mm/.00036333rad、Δq .12982rad。旧rejected对重建nominal完整旋转 .074462rad，body低1.868mm、box中心低1.952mm，最差对应corner低4.482mm。重建nominal与错误原文expected TCP仍差1.8735mm，且FK对记录TCP有23.169µm偏差；不称精确历史回放。 / Reconstructed geometry explains why small TCP error can coexist with material payload displacement; reconstruction limits remain explicit.

原生无动作探针`v18.2.2-pour-collision-probe-222511`复用原observed points/boxes/margin。重建nominal与精修body均无payload hit；old rejected命中TargetBeaker，上移4mm仍命中。失败box5 half完全一致，center残差23.168µm；fresh BEAKER比历史start xyz=[+.01204,-.05695,+.96768]mm、旋转.000105rad。查询前后q/time/destination均不变，初始化后没有step/set/action。该probe只验证payload overlap，不包含整条robot/finger路线或执行许可，且使用nearby-seed优化前的近零精修pose；最终seed优化仍须真实任务验证。 / Native provider evidence supports the full-pose repair while retaining fresh-scene and scope limits.

第四目录`out/labutopia-quality-20261129/v18.2.2-r05-r03-fullpose-refinement-223017`保留214406的11配置（规范化路径完全一致、10路径替换、8文件字节一致）及3收尾脚本，无DB/artifacts；保存reviewed-source.diff及fullpose-refinement-update.diff。当前未启动，由主审review后执行；不提交/推送。 / The fourth independent run awaits parent launch with exact source and unchanged physical/task/video settings.

本次最终完整包单次结果734 passed,3 skipped in122.51s，原4early-stop回归在旧实现全失败；最终source diff和资源已刷新，734项结果不替代真实全任务结算。 / Final one-run package validation passes734 tests; native task completion remains unproven.

主会话已于2026-11-29T22:34:44.278221+08:00启动223017唯一fresh任务，launcher1890417，launch-receipt已落盘；物理/配置与最终734项测试后的源码保持，当前真实全流程仍进行中。本执行代理停止生产及文档写入，待主会话结果，不提交/推送。 / Parent launched the single fresh task with recorded source and configuration; the final live outcome remains pending.

## 2026-11-30复审：实际终态与剩余缺陷 / Settled outcome and remaining defect

### 终态与来源 / Outcome and provenance

只读核对223017的`acceptance.json`与任务数据库，两者一致；`task_9b72704190044cd7`于2026-11-29 23:28:10.489020+08:00结算failed，最终仍持R03。R05 acquire/process/place与R03 acquire四个阶段成功。R03的外层失败回执为process，内部运动反馈定位到exit：倾倒已达到1.004129rad并连续合格保持2.750000s，随后回正续接抛出`execution_bound_reached: measured continuation cannot fit the existing timing budget`。`returned_to_safe_pose=false`，R03 place未执行。 / The persisted task and read-only database agree. Four complete phases succeeded; R03 reached its pour hold and then failed while returning upright in exit, leaving the bottle held and placement unexecuted.

原运行和工件保持只读，派生核对、指标与视频写入新目录[2026-11-30复审产物](../../out/labutopia-quality-20261130/v18.3.1-prior-run-review-2124/)。[终态摘要](../../out/labutopia-quality-20261130/v18.3.1-prior-run-review-2124/terminal-summary.json)、[失败反馈提取](../../out/labutopia-quality-20261130/v18.3.1-prior-run-review-2124/R03-failure-analysis.json)和[复现元数据](../../out/labutopia-quality-20261130/v18.3.1-prior-run-review-2124/review-metadata.json)保留source commit、原精确diff、profile、比较来源及命令。数据来自独立Isaac无液体仿真实例，没有硬件执行或液体转移测量；runner未暴露固定task seed，调度和模型响应可变化。 / Derived evidence has its own directory and preserves the recorded implementation and inputs; scope is simulation motion with uncontrolled task scheduling.

### 同定义完整阶段比较 / Comparable complete phases

旧例为143036成功六阶段反馈，新例为223017。只比较两侧均成功的完整阶段；采用相同递增时间戳去重、实际dq/dt和速度时间中点加速度定义。near-stop仍为最大关节速率低于.005rad/s持续至少3个区间，包含必要保持。完整数值见[逐阶段比较](../../out/labutopia-quality-20261130/v18.3.1-prior-run-review-2124/motion-comparison.json)。 / Metrics use identical feedback and timestamp rules; near-stops include required holds.

| 完整阶段 / Complete phase | Seconds old → new | Joint travel rad old → new | Near-stop old → new |
|---|---:|---:|---:|
| R05 acquire | 35.183 → 21.183 | 13.173 → 7.645 | 7 → 4 |
| R05 pour | 59.333 → 57.383 | 12.900 → 15.865 | 63 → 16 |
| R05 place | 24.233 → 14.050 | 4.218 → 4.371 | 27 → 4 |
| R03 acquire | 61.583 → 24.583 | 16.958 → 5.402 | 8 → 4 |

R05 pour停顿减少，关节行程增加22.980%，TCP路径由1.031890m增至1.100482m（+6.647%）；其运动改善集中在减少启停，路径长度仍有代价。R05 place关节行程也增加3.623%。R03 pour的26.383s只覆盖失败前动作，R03 place没有新数据，因此该两段不作完整阶段提速比较。 / Completed-phase timing and stops improve, while R05 pour and placement travel increase. The partial failed R03 pour duration has a different completion boundary.

五段全部实际录像按receipt顺序合并为[全局／腕部完整视频](../../out/labutopia-quality-20261130/v18.3.1-prior-run-review-2124/R05_R03_场景与轨迹修复_全局与腕部.mp4)：2560×960、60fps、8620帧、143.666667s。五个源片全部纳入，帧数与PTS验证通过，完整解码exit code0；无说明卡、覆盖文字或附加帧。[视频manifest](../../out/labutopia-quality-20261130/v18.3.1-prior-run-review-2124/live-video-manifest.json)保存原片、命令和验证，末图显示R03仍被夹持。 / The compiled video contains all five recorded phases, including the failure, with validated frame count, timing and full decode.

### 四类问题复核与Major时间求解缺陷 / Review findings

- **标签随动 / Labels:** 8个标签已在session层挂到各自实际刚体，真实USD世界点、UV、材质和重复初始化回归支持修复；本轮运动视频可核对随动。 / Eight labels inherit their rigid body's motion with transform and appearance evidence preserved.
- **可见支架穿透 / Support penetration:** 试管架缺失的中板和四立柱已补独立碰撞，原生射线每处0/64→64/64，独立低速小球对照5/5通过→5/5阻挡。 / Native ray and paired impact evidence establish the five repaired support surfaces.
- **试管碰撞形状 / Tube geometry:** 无扰动A/B的最大初始水平偏移7.733→1.063mm、最大倾角34.889→7.501°，两组末2s均静止；1950单根倾角4.133→7.255°。precision观测窗口有真实接触且未记录负separation，其覆盖限于该窗口。 / Cooking settings reduce the measured aggregate displacement while preserving the per-tube residual and observation boundary.
- **连续性与轨迹 / Continuity and path:** 逐点停车、段内抓持漂移和IK容差吞掉纠偏均已有具体修复与历史证据；新终态暴露exit的Major时间求解缺陷，完整六阶段验收继续开放。 / The settled run exposes a remaining exit timing failure after the earlier continuity and pose repairs.

`continued_joint_path`在每个密集IK knot上插值局部位置、速度、加速度，同时固定起点已发命令的倒差导数。主会话以原生Lula重建R03下一window24（名义progress144→174）：30帧候选的最大加速度1.066033rad/s²超过原.8限制，增长到36帧反而为3.003760rad/s²。这个约束组合没有“时长越长越可行”的单调性；错误发生时最后约1s仍有.807053rad关节运动，最大实测速率.390429rad/s，并非终点静止死锁或总12000步耗尽。 / Intermediate derivative constraints can make longer local timing candidates less feasible; the recorded arm was still moving when the continuation search failed.

相同起止位置和起止导数的单段quintic在31–43帧存在合格候选，给出可验证的修复方向。重建中的最后3条已发命令来自readiness前6条和执行控制流，下一目标未在历史异常前落盘；FK与原feedback TCP残差约23.169µm。[窗口输入](../../out/labutopia-quality-20261130/v18.3.1-prior-run-review-2124/R03-final-timing-inputs.json)与[命令历史重建](../../out/labutopia-quality-20261130/v18.3.1-prior-run-review-2124/R03-command-history-reconstruction.json)保留这些来源边界。该求解复现本身没有执行碰撞许可。 / The native reconstruction supports the timing diagnosis with explicit command-history and FK precision limits.

已实现方案保留原piecewise候选；每个时长下原候选不满足离散v/a时，再验证共享起止状态的单段quintic备选。所有候选使用原限速、限加速度和步数预算，实际生成的整条曲线仍由调用方逐采样检查关节范围、工作空间和扫掠碰撞后才执行。插值属于Isaac Adapter，Runtime/Coordinator继续拥有生命周期、取消和结算，无新增hash或gate。新增6项回归与740项包回归通过，独立六阶段实跑尚待终态。 / The implemented fallback retains actual-curve admission and lifecycle owners. Focused and package regressions pass; the fresh full task remains pending.

### 已执行的只读复现命令 / Completed offline reproduction

从repository root运行；所有输出位于新复审目录，原场景与工件只读。 / Run from the repository root; derived outputs stay separate from the recorded run.

```bash
REVIEW=out/labutopia-quality-20261130/v18.3.1-prior-run-review-2124
SOURCE=out/labutopia-quality-20261129/v18.2.2-r05-r03-fullpose-refinement-223017
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python "$REVIEW/extract_terminal_evidence.py"
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python "$REVIEW/measure_phase_motion.py" --source "$SOURCE" --output "$REVIEW/measured-motion.json"
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python "$REVIEW/compare_motion.py"
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python "$REVIEW/analyze_failure.py"
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python "$REVIEW/compile_live_video.py"
```

## v18.3.1续接修复与新实例 / Continuation repair and fresh instance

### 已验证实现与启动 / Validated implementation and launch

新目录为[214123独立任务](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-smooth-continuation-214123/)。主会话于2026-11-30T21:47:24.006576+08:00启动，launcher2504128，[launch receipt](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-smooth-continuation-214123/launch-receipt.json)已保存，生产源码保持冻结。11启动资源仅替换10处路径，规范化后与223017全部相同，其中8文件字节相同；不复用旧task/DB/artifacts。原驱动力、质量/摩擦/scale、速度、预算、完整指令和无字全局/腕部双窗保持。 / The parent launched a separate task with equivalent inputs and frozen source, preserving the physical and execution settings.

[完整包日志](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-smooth-continuation-214123/package-tests.log)为740 passed,3 skipped in121.43s；[集中回归](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-smooth-continuation-214123/focused-tests.log)为6 passed,308 deselected in0.62s。六例覆盖记录的非终点续接、合成半速终点停稳、原piecewise可行时优先、两候选均违反历史时拒绝，以及新quintic实际内点workspace/collision在零命令前拒绝。 / Six new cases cover continuation, stopping, candidate priority and actual-interior failure checks; offline validation does not settle the fresh task.

[原生重建时间复放](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-smooth-continuation-214123/continuation-replay.json)记录旧实现拒绝，新实现36帧可行，最大离散速度.3962654293rad/s、加速度.5880054608rad/s²、终点误差0，保留原.4/.8限制。重建history来自控制流，FK残差23.169µm；这是无运动时间求解，不替代调用方扫掠检查或真实运动。 / The reconstructed native input admits timing within unchanged bounds; the recorded reconstruction limits and remaining execution checks still apply.

### 冻结源码的精确范围 / Exact frozen source ranges

以下相对repository HEAD `e381ecace19ed724bd41625cc45e684e2b7431a4`，包括此前未提交的全部Isaac修复。完整精确源码在[reviewed-source.diff](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-smooth-continuation-214123/reviewed-source.diff)，本次续接增量在[smooth-continuation-update.diff](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-smooth-continuation-214123/smooth-continuation-update.diff)。 / These current ranges cover all cumulative Isaac repairs; historical range references above describe their earlier source revisions.

| File under `examples/forge-adapters/isaacsim_lab/` | Current lines | 修改 / Change |
|---|---|---|
| `src/isaacsim_lab/scene_physics.py` | L36–48, L60–129, L165–178, L214–225, L242–243 | cooking输入、标签刚体随动、五处session固定支架、非重写runtime读取 / cooking, labels, supports and non-mutating readback |
| `src/isaacsim_lab/phase_motion.py` | L23, L159–170, L258–293 | tip插值、C2续接与quintic备选 / feature interpolation and continuation candidates |
| 同上 / same | L811, L816, L1093, L1843–1846, L1914–1920 | 高位分段几何、body读取、派生瓶口一致 / separated geometry, body readback and consistent opening feature |
| 同上 / same | L1945–1946, L1957–2018, L2032, L2061–2065, L2078–2089, L2150–2151 | pour/place时间化、完整姿态与有效nearby seed / phase timing and full-pose refinement |
| 同上 / same | L2545–2637, L3028–3037, L3147–3150, L3194–3199, L3231, L3281–3287 | 短窗口实测追踪、raw入口、place纠偏与执行扫掠 / measured tracking and execution checks |
| `configs/labutopia-ridgebase-physics.json` | L9–26 | 六值tube cooking与五支架 / optional measured cooking and support paths |
| `configs/labutopia-ridgebase-elevated-motion.json` | L16 | direct优先、staged回退 / preferred direct route with fallback |
| `tests/test_scene_physics.py` | L106–274 | 真实USD外观/变换、支架、cooking与非重写view / scene and view regressions |
| `tests/test_phase_motion.py` | L273–284, L292, L323–325, L345–351, L388–430, L442, L2263–2350, L4398–4449, L4496–4504 | 几何、故障fixture、完整姿态、seed及派生tip / planning and refinement regressions |
| 同上 / same | L4521–4871 | 阶段连续性、入口raw、滑移/servo滞后、hold、取消/失抓及body读取 / execution and readback failures |
| 同上 / same | L4874–5025 | 本次六个续接/实际内点失败回归 / six new continuation cases |
| `tests/test_ridgebase_elevated.py` | L79–80 | 明确route策略后保留其他阈值比较 / intentional preference with other settings compared |

### 关键续接差异 / Key continuation diff

原实现只测试强制穿过全部密集knot的曲线；新实现依次测试原曲线和同起止状态的单段quintic。实际源码在L276–288保留相同历史导数和速度/加速度验证： / The original dense curve keeps priority; a same-boundary-state quintic is tested under the same discrete checks.

```diff
- samples = BPoly.from_derivatives(knots * duration, derivatives)(times)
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
```

### 验收责任与待完成项 / Ownership and pending acceptance

通用Agent/Tool语义、opaque对象引用与Provider替换接口保持；场景修复、IK与插值留在Isaac Adapter。Runtime/Coordinator仍独占生命周期、预算、取消、恢复和结算。最小边界回归为替代view不改xform与新曲线内点失败零命令拒绝，既有碰撞、接触、限速和取消检查继续执行。 / No domain contract or lifecycle owner changes; focused tests exercise the relevant provider boundary failures.

740项是contract/fixture回归，标签/支架/试管与无运动Lula属于Provider证据；新实例的完整六阶段、持续保持、归位、安全姿态、实际轨迹指标和双视角画面尚待live结算。本仿真无液体、无硬件；没有用部分动作、准备通过或录像生成宣称任务成功。 / Full-task acceptance remains open until fresh execution settles and its motion evidence is reviewed.

```bash
PYTHONPATH=examples/forge-adapters/isaacsim_lab/src .venv/bin/python -m pytest -q examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py -k 'continued_joint_path or smooth_continuation_fallback'
# The full package command is recorded above; the fresh simulation is already running.
```

### 214123失败终态：R05碰撞 / Settled failure: R05 payload collision

`task_106dbea6c2594226`于2026-11-30 22:07:04.750221+08:00结算failed；[终态摘要](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-smooth-continuation-214123/terminal-summary.json)记录只读数据库与acceptance一致。R05 acquire成功，process因`payload_collision`失败，具体为payload overlap `/World/OperationArea/TargetBeaker/Model/mesh`。实测连续合格保持仅.0666666701s，`process_completed=false`。 / The persisted task and database agree: R05 acquisition succeeded, but pour failed on a payload overlap with the receiver before completing its measured hold.

最终`possession_state=holding`、`returned_to_safe_pose=false`、`observation_ready=false`；R05 place及R03各阶段均未执行。原始[失败反馈](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-smooth-continuation-214123/artifacts/labutopia/phase-feedback/1491975fa626441986bd1d640fe46c87.json)保留真实测量与拒绝详情；本轮已汇总的指标和完整两段视频见下节。 / The bottle remained held without a confirmed safe return. Neither R05 placement nor any R03 phase ran; the next subsection links the terminal metrics and both recorded clips.

本次触发的是R05烧杯附近的碰撞拒绝，与223017的R03 `execution_bound_reached`不同；由于没有到达R03，本次不能作为原R03时间求解缺陷的live通过证据。上方21:47启动及待结果叙述属于当时状态，740项离线回归与36帧时间复放证据继续保留。主会话正在诊断新的碰撞路径，v18.3.1保持开放，未宣称完整任务通过或整体修复完成。 / This is a distinct collision failure and does not exercise the earlier R03 timing boundary. Existing offline evidence remains valid within its scope; the collision diagnosis and full-task acceptance are still open.

### 候选提前替换的无运动证据 / No-motion evidence of candidate preemption

[candidate-selection-analysis.json](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-smooth-continuation-214123/candidate-selection-analysis.json)逐个复放355个保存的readiness窗口，214123冻结函数355/355与保存全部采样完全一致，最大差0。45窗口选择endpoint quintic时，原dense在稍长时长仍有可行解；在全部355个保存输入上，dense-only均能在原帧数预算内找到解，其余310窗口也成立。 / The saved samples are reproduced exactly. Forty-five endpoint candidates preempt feasible later dense curves, while dense-only timing qualifies every recorded input within the original budget.

首例为transport的旋转geometry_group1/window21、名义progress125→155：quintic选30帧，原dense需36帧；首6条命令最大关节差.003251823012958rad，101个归一进度点的最大曲线差.003816626192019rad，终点差0。这里的曲线差是关节空间采样比较，不是Cartesian间隙。 / The first preemption changes both early commands and intermediate joint geometry despite identical endpoints; the comparison does not measure receiver clearance.

history按保存窗口前min(round(.1/dt),n)条命令与控制流重建，并跨几何/阶段保留末三条；readiness没有独立候选标记，只在该冻结函数完全复现采样时推断分支。每个保存输入独立重放，没有Isaac、FK、IK或碰撞重放，也未生成替代控制下的未来观测场景。因此证据支持候选提前替换缺陷，尚不证明它直接造成214123的碰撞。 / This is independent timing replay from reconstructed command history. It identifies candidate selection without asserting a counterfactual physical trajectory or collision causation.

主会话已下发两级搜索修复：先跑完原piecewise完整帧数搜索，仅原搜索无解后才按相同序列搜索quintic，并增加真实窗口“原路线需加长时保持原输出”的回归。实现、最终包回归和后续新实例尚待结果；安全阈值、几何、配置、接触及Runtime生命周期不改。 / Parent has assigned full original-search priority and a recorded-window preservation test. The implementation and fresh-task outcome remain pending.

### 214123完整实际录像与部分阶段指标 / Recorded video and partial-phase metrics

[实测指标](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-smooth-continuation-214123/measured-motion.json)沿用相同时间戳去重、dq/dt与near-stop定义。R05 acquire完整21.183334s、关节行程7.644922rad、TCP.741297m、near-stop4；失败process仅35.483335s、9.060488rad、TCP.761269m、near-stop3、最大实测v=.358379rad/s/a=.781917rad/s²。process是失败前部分动作的描述，不用于完整倒液提速或六阶段成功比较。 / Acquisition completed, while the pour measurements cover only motion before failure and have a different completion boundary.

[214123实际两段完整视频（含失败）](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-smooth-continuation-214123/R05_R03_场景与轨迹修复_全局与腕部.mp4)按receipt顺序纳入全部2片，2560×960、60fps、3402帧、56.7s。[manifest](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-smooth-continuation-214123/live-video-manifest.json)记录帧数/PTS验证通过、完整解码exit0，无字卡、覆盖文字或额外帧；视频内容仅本次实际R05抓取与失败倾倒，R03未执行，任务仍failed并持瓶。 / Both live clips are included in execution order and decode successfully. The complete recording preserves the failed outcome rather than implying execution of the unstarted R03 phases.

### 两级完整搜索已实现与验证 / Full-search priority implemented and tested

主会话已核对新实现：先搜索原piecewise全部候选时长；仅原搜索全部无解才从相同初始帧数、按相同增长与预算搜索endpoint quintic。起止位置和导数、已发history与末端保持的离散v/a检查及调用方实际曲线关节/工作空间/扫掠碰撞检查保持。此修改解决候选抢先替换，不改变几何、物理配置、接触、取消或Runtime结算。 / The original curve family now has complete-search priority, retaining boundary conditions, limits and lifecycle behavior.

现行`phase_motion.py` L266–290完成此局部调整，整个`continued_joint_path`为L258–293；其后生产逻辑未改，仅行号后移2。`tests/test_phase_motion.py` L4915–4920、L4962–4975核对两级完整搜索；L5006–5009仅给合成fallback内点fixture的局部续接设480帧预算（dense需792、endpoint381），继续验证实际曲线内点失败零命令拒绝，生产预算不变。L5039–5082新增真实R05旋转window21输入与逐值比较。 / Current local source and test ranges distinguish the priority repair from unchanged downstream production logic and synthetic test setup.

```diff
- while frames <= max_frames:
-     for clock, boundary in ((knots * duration, derivatives),
-                             ([0., duration], [derivatives[0], derivatives[-1]])):
+ initial_frames = max(6, math.ceil(duration / dt))
+ for endpoint_only in (False, True):
+     frames = initial_frames
+     while frames <= max_frames:
+         clock, boundary = (([0., duration], [derivatives[0], derivatives[-1]])
+                            if endpoint_only else (knots * duration, derivatives))
         # Preserve existing sampled history/hold checks and frame growth.
```

[真实窗口red回归](../../out/v18.3.1-priority-review-222224/priority-red-regression.log)在旧交错实现1failed，返回30而非预期36帧。修复后只运行原dense30、36帧候选，返回36帧；采样和clock均与独立原dense计算逐值`array_equal`。[集中结果](../../out/v18.3.1-priority-review-222224/focused-tests.log)为7 passed,308 deselected in0.94s，[完整包结果](../../out/v18.3.1-priority-review-222224/package-tests.log)为741 passed,3 skipped in120.56s。 / The recorded-window test fails before the priority repair and passes with exact original samples; final focused and package regressions pass.

[输入与审查目录](../../out/v18.3.1-priority-review-222224/)保留真实窗口、合成fixture输入、修改前源码与各次测试日志；最终时间replay收据现已核对，结果见下。下一fresh任务仍在准备，唯一启动路径/PID待主会话确认。无运动验证不证明214123碰撞因果或新实例六阶段成功，v18.3.1保持开放。 / The final timing receipt is now available below. The next launch and full-task acceptance remain pending; offline replay does not prove collision causation.

### 最终时间复放：保留R03续接与R05原路线 / Final timing replay

主会话运行并经JSON解析校验的[final-timing-replay.json](../../out/v18.3.1-priority-review-222224/final-timing-replay.json)记录相同保存输入在优先级修复前后的结果。 / The parent-run receipt compares timing before and after complete-search priority using the same reconstructed inputs.

| 重建输入 / Reconstructed input | Frames before → current | Current vmax rad/s | Current amax rad/s² | Endpoint error rad |
|---|---:|---:|---:|---:|
| R03 exit | 36 → 36 | .39626542933674624 | .5880054607620977 | 0 |
| R05 rotation window21 | 30 → 36 | .30575905219757615 | .6629173637205277 | 0 |

R03此前fallback的36帧结果与v/a保持；R05恢复原dense36帧，其采样和clock逐值一致已由真实窗口回归验证。两者沿用.4rad/s与.8rad/s²限制。该收据仅无运动重放保存的重建输入，没有Isaac碰撞或物理验证，不构成真实执行许可或完整任务通过。 / The repair retains the R03 timing result and restores the original R05 curve under unchanged limits. This receipt supplies no collision or physical validation.

准备期预计目录已由下方唯一启动回执确认；此前未启动叙述属于当时状态。 / The launch receipt below confirms the prepared directory; earlier not-started statements describe preparation time.

### 2250唯一启动与待验收范围 / Fresh launch and pending acceptance

主会话已于2026-11-30T22:55:50.069727+08:00唯一启动[2250新实例](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2250/)，launcher2575918。[启动回执](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2250/launch-receipt.json)记录精确命令与独立无液体Isaac范围，未复用旧task/DB/artifacts；后续由主会话监测。 / Parent launched the single independent simulation with the recorded command and PID and owns its live monitoring.

[准备审查](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2250/preparation-review.json)保存11输入规范化全等、七个冻结Isaac文件及完整/priority增量diff引用；主会话已独立核对当前七文件diff等于冻结快照。[启动前资源记录](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2250/resources-preparation.json)于22:55:50.042106确认无旧仿真实例。准备审查中的prepared_not_started为启动前快照，不代表当前状态。 / Equivalent inputs, frozen source and a clean prelaunch process state identify the run; preparation status is a historical snapshot.

741项包回归、7项集中与最终时间复放支持本次实现；尚未得到新实例完整六阶段结算、持续保持/归位、安全姿态、实际指标和双视角录像验收。启动本身不构成成功，v18.3.1保持开放，物理、几何、接触、速度与生命周期继续按已审版本执行。 / The fresh task's outcome and motion evidence remain pending. Launch does not establish completion or close full-task acceptance.

### 2250未动作阻塞与2302指令澄清 / No-motion block and clarified fresh run

2250的[acceptance](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2250/acceptance.json)中controller为blocked；主会话核对`task_a341668a5f7e4b82`为awaiting_replan、`terminal_at=null`，原因`node_turn_incomplete:pour_r05.prepare_grasp_task_affordance:node_selection_no_progress`。完成3个query，无phase feedback/video，host已退出；这是执行前未推进节点的控制器结果，不能称任务failed终态或动作失败。2250全部记录保留，不在该任务上伪造完成。 / Run2250's controller stopped on node-selection no-progress before motion. The task remains awaiting replan without a terminal timestamp, and no phase execution evidence exists.

主会话review后于2026-11-30T23:07:07.611915+08:00唯一启动[2302独立实例](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/)，launcher2590398，[launch receipt](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/launch-receipt.json)已保存。源码与物理保持冻结，没有generic Runtime修改。 / Parent launched a separate instance with frozen source and physics; no runtime implementation changes accompany this retry.

[准备记录](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/preparation-review.json)确认10输入规范化全等，command仅运行路径和指定追加指令有差异，完整/priority diff等于冻结快照且不复用旧DB/artifacts。[资源记录](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/resources-preparation.json)于23:07:07.588064确认无旧仿真实例。 / Preparation and prelaunch receipts identify the equivalent inputs, prompt-only clarification and independent clean run.

实际追加指令为：“forge_plan_ready 只用于查询可用选项，不会执行节点。对每个当前节点，拿到选项后必须调用 forge_plan_select（带当前task_id/node_id/tool_id和选定选项的参数）完成该节点，尤其prepare_grasp_task_affordance不可只ready后返回。不要在节点仍pending时结束。”其范围是明确已有工具的调用顺序，没有放宽动作或安全条件。 / The appended instruction explains that ready only lists options and each current node must be completed with select and its current identifiers/arguments; pending preparation nodes must not be abandoned. Existing execution and safety conditions remain unchanged.

当前只确认2302唯一启动，主会话负责监测真实执行。741项包回归、7项集中及无运动复放继续保留原范围；六阶段终态、实际连续性/碰撞表现、保持/归位和双视角视频仍待本次结果，v18.3.1保持开放。 / The new task's motion and settlement remain pending; previous offline validation does not establish its success.

<a id="final-2302"></a>

## 2026-12-01最终验收：2302六阶段成功 / Final six-phase acceptance

### 终态、恢复与时间范围 / Settlement, recovery and timing

[terminal-summary.json](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/terminal-summary.json)确认`task_7966b3694bdd4bf0`于**2026-12-01 00:01:20.770459+08:00**结算`succeeded`、`task_complete=true`，只读数据库与acceptance一致。[phase-evidence.json](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/phase-evidence.json)记录R05与R03各acquire→pour→place全部`succeeded`，两个语义子任务各仅一个动作记录；`fault_trigger_count=0`，最终`possession_state=empty`。这是既有v18.3.1的跨月验收收尾，不新增代码版本。 / All six phase receipts and the terminal state agree, with one action per subtask and final empty possession; acceptance closes the existing version.

[recovery-timeline.json](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/recovery-timeline.json)保留R05完成后、R03动作前一次query-failure recovery与scene refresh replan；共有6个revision，排除initial后1个计入原预算4。这是查询/场景刷新恢复，没有动作重试；不能省略后声称全程无恢复。原223017/214123失败与2250的awaiting_replan记录保持独立。 / One query/scene-refresh recovery occurred between the subtasks without repeating a motion action. Earlier runs retain their separate outcomes.

启动为2026-11-30 23:07:07.611915+08:00，至终态墙钟为**54分13.158544秒**。下述161.266675秒是六阶段feedback首末有效时戳差总和，排除了候选生成、IK、碰撞规划、Agent与恢复等墙钟等待；本次不作端到端耗时加速断言。 / Wall time was54min13.158544s. Recorded physical-simulation motion intervals do not establish an end-to-end speedup.

### 六阶段同口径比较 / Like-for-like comparison of all six phases

[motion-comparison.json](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/motion-comparison.json)与[measured-motion.json](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/measured-motion.json)比较旧143036和本次2302的全部成功六阶段，未挑选尝试或删掉不利指标。每个递增timestamp只取首样本；近停定义为最大关节区间速度<.005rad/s且持续≥3个区间，包含必要hold，不能全称多余停顿。 / Both runs supply one complete successful receipt per phase. Equal-time bookkeeping is excluded; near-stop counts include required holds.

| 完整阶段 / Complete phase | 仿真运动秒 / Motion s | 关节行程 rad / Joint travel | TCP路径 m / TCP path | 近停区间 / Near stops |
|---|---:|---:|---:|---:|
| R05 acquire | 35.183 → 21.183 | 13.173 → 7.645 | 0.918789 → 0.741297 | 7 → 4 |
| R05 pour | 59.333 → 57.383 | 12.900 → 15.865 | 1.031890 → 1.100482 | 63 → 16 |
| R05 place | 24.233 → 14.050 | 4.218 → 4.371 | 0.560093 → 0.560102 | 27 → 4 |
| R03 acquire | 61.583 → 24.583 | 16.958 → 5.402 | 1.070933 → 0.883282 | 8 → 4 |
| R03 pour | 65.367 → 32.083 | 15.066 → 11.259 | 1.127540 → 0.962813 | 107 → 4 |
| R03 place | 32.067 → 11.983 | 5.746 → 4.071 | 0.708229 → 0.381536 | 41 → 4 |

合计运动区间277.766681→161.266675s（−41.942%）、关节行程68.060374→48.612934rad（−28.574%）、TCP路径5.417473→4.629512m（−14.545%），近停区间253→36（−85.771%）。所有阶段近停减少，但R05倾倒关节行程**+22.980%**、TCP路径**+6.647%**，R05归位关节行程**+3.623%**、TCP路径+0.001696%；R05倾倒仍有16个近停区间，不能称每段都更短或已消除全部停顿。 / Aggregate motion and near-stop counts improve while the stated R05 regressions and residual stops remain.

| 完整阶段 / Complete phase | 实测峰值速度 rad/s / Peak velocity | 实测峰值加速度 rad/s² / Peak acceleration |
|---|---:|---:|
| R05 acquire | 0.399902 → 0.394592 | 0.551891 → 0.607896 |
| R05 pour | 0.282980 → 0.290709 | 0.803375 → 0.789642 |
| R05 place | 0.112503 → 0.213168 | 0.793934 → 0.555754 |
| R03 acquire | 0.387146 → 0.339260 | 0.689120 → 0.547600 |
| R03 pour | 0.281510 → 0.396101 | 0.800371 → 0.786638 |
| R03 place | 0.186038 → 0.324955 | 0.799942 → 0.499535 |

本次实测峰值速度均<.4rad/s、相邻差分峰值加速度均<.8rad/s²；峰值变化仅作描述，不能单独作为平滑度证明。R05抓取峰值加速度0.551891→0.607896rad/s²（+10.148%），同样保留。原限速、碰撞/扫掠、接触、取消及生命周期条件未放宽。 / Recorded peaks remain below configured bounds. Increased R05 acquire acceleration is disclosed; isolated peaks do not establish smoothness.

### 实测保持、归位与安全字段 / Measured holds, placement and safety fields

| 对象 / Object | 合格且最长连续保持 s / Qualified continuous hold | 有效保持样本 / Valid samples | 归位位置误差 mm / Return error | 归位旋转误差 rad / Return rotation error | Place possession |
|---|---:|---:|---:|---:|---|
| R05 | 2.716666808 | 164 | 0.154048 | 0.000517693 | empty |
| R03 | 2.750000143 | 166 | 0.012589 | 0.000306284 | empty |

两次pour均`process_completed=true`、`result_meaning=motion_goal_reached`；place的capability summary均`succeeded`、`outcome_known=true`、`evidence_availability=complete`、`capability_phase=none`、`possession_state=empty`、`requires_replan=false`。**六阶段feedback_tail的`returned_to_safe_pose=false`、`observation_ready=false`，因此未证明专用安全观察姿态就绪。** 空爪与对象归位成功不能代替这两个字段。 / Both pours and placements completed as recorded. All six feedback tails leave dedicated safe-pose/readiness fields false, so placement and empty possession do not establish safe-observation readiness.

### 完整双视角动作视频 / Complete dual-view motion video

[观看R05→R03全局与腕部录像](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/R05_R03_场景与轨迹修复_全局与腕部.mp4)。[live-video-manifest.json](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/live-video-manifest.json)按真实回执顺序合并6个phase：1272+3444+844+1476+1926+720=**9682帧**，2560×960、60fps、**161.366667s**。原有全局/腕部方向保持，无说明卡、字幕覆盖或补帧；录像只包括六段真实动作，**不包含54分钟后台规划等待**。 / The video preserves both views and all recorded phases in order without added visual material; it covers motion rather than the entire wall-clock session.

Manifest记录packet_count=9682、PTS最大误差3.333333467×10⁻⁷s、全片decode exit0、validation=passed；[decode日志](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/live-video-full-decode.log)为空且无错误。主会话已查看最终双视角空爪画面；视频完整性和所见状态分别得到检查，不能用它替代物理回执。 / Frame/PTS checks and full decoding pass, and the parent inspected the final empty-gripper view. Video checks complement execution receipts.

### 最终审查与保留限制 / Final review and retained limits

最终包回归为[741 passed、3 skipped in120.56s](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/package-tests.log)，集中[7 passed、308 deselected in0.94s](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/focused-tests.log)。主会话亲读日志并复核源码与新增回归，未发现未解决Blocker/Major；七文件diff与本轮[reviewed-source.diff](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/reviewed-source.diff)逐字节相同，最终增量见[priority-update.diff](../../out/labutopia-quality-20261130/v18.3.1-r05-r03-dense-priority-2302/priority-update.diff)。完整搜索位于`phase_motion.py`L258–293（优先级L266–290），真实窗口回归位于`test_phase_motion.py`L5039–5082；早期冻结表后续位置仅顺延2行，原运行来源不改写。 / The parent reviewed final source and regressions without unresolved Blocker/Major findings. The run used the reviewed seven-file change; earlier references retain their revision context.

场景证据支持8个标签随刚体、5处指定支架碰撞覆盖及实测试管参数修复；2302补齐此前缺少的两瓶六阶段真实执行证据。契约、Adapter/原生探针、真实仿真证据分开保留，公共Tool与Runtime/Coordinator生命周期未改。本次无液体、无硬件，`liquid_amount=unmeasured`、`transfer_verified=false`；不声称真实液体转移、液量准确性、所有几何任意碰撞无穿透或硬件可用，单管1950及上列不利运动结果继续保留。v18.3.1在这些范围内完成；实际发布回执见下。 / Scene-specific repairs and complete simulated execution are accepted within the stated scope, without liquid-transfer, universal collision or hardware claims. Adverse tube and motion results remain visible.

### Git发布回执 / Git publication receipt

- 实现与报告提交 / Implementation and report commit: `cbf09c1157ada0f52606dc0d3a44b1f0e8463ce0`，`v18.3.1: [env] 修复LabUtopia场景碰撞和连续运动并完成双瓶验证`。
- 主会话确认 / Parent-confirmed push: `git push origin feature/planning-loop` exit0，远端范围 / remote range `e381ecac..cbf09c11`，时间 / confirmed at **2026-12-01 08:02:01+08:00**。本节记录已发生的首轮发布；后续仅补文档回执，不改变2302运行来源或代码版本。 / This records the completed first publication; documentation receipt follow-up does not change the run source or code version.
