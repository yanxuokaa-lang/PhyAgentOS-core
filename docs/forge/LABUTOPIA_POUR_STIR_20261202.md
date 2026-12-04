# LabUtopia 小幅移近、双瓶倾倒与玻璃棒搅拌续验 / Bounded placement, pour and stir continuation

日期 / Date: 2026-12-02, Asia/Shanghai (UTC+8). 当前续验版本 / Current continuation version: `v18.3.7`.

**最新 / Latest**　204219 已完成同一场景的 R05 倾倒、R03 倾倒和玻璃棒搅拌归架，九阶段全部成功，最终空夹。入杯和退杯内部短停均为 0，完整录像 13,688 帧已归档。 / Run 204219 completed all nine native phases and returned all objects with empty final possession. [完整验收 / Complete acceptance](#full-204219)

**前次085543 run终态 / Previous085543 run terminal result**

**完整任务失败：2026-12-02 10:03:06.403704+08:00，`task_ce8c38f67a484c58`终态failed。R05、R03各自acquire/pour/place六阶段成功并empty；玻璃棒acquire因`payload_collision`失败，最终仍holding，未搅拌、未归架。launcher退出1，三个运行PID已关闭。本次不是完整实验完成。**

**Full task FAILED at 2026-12-02 10:03:06.403704+08:00. R05 and R03 completed six bottle phases and each ended empty. GLASS_ROD acquisition failed with `payload_collision`; final possession is holding. Stirring and rod return were not executed. The launcher exited 1 and all three run PIDs are closed. This is an incomplete experiment.**

本报告延续[12月1日报告](LABUTOPIA_POUR_STIR_20261201.md)，保留其中的旧布局、失败、受控中断与未完成任务状态。当前代码来源为分支`feature/planning-loop`的HEAD `325c750645fa41eca1d1206e4931c190ea0b1c1a`加本任务未提交差异；本报告记录开发验证状态。

This report continues the December 1 record while preserving its historical layouts and interrupted runs. The source is HEAD `325c7506` on `feature/planning-loop` plus uncommitted task changes. This is a development-validation record.

## 1. 用户约束与任务目标 / User constraints and task goal

用户允许在原摆放不可达时把玻璃棒连同支架小幅向机械臂移动，要求移动量尽量小，器材仍位于烧杯后方。此前45厘米布局路线停止沿用。本轮从原始未平移布局开始，只比较世界-X方向10、15、20厘米位移，Y/Z不变，保留棒与架之间的支撑关系。

The user allows a small robotward translation of the rod and rack when reach requires it, with the apparatus remaining behind the beaker. This continuation starts from the original unshifted layout and compares only 10, 15 and 20 cm in world −X, with no sideways translation and the rod-to-rack support relationship preserved.

| 顺序 / Order | 子任务 / Subtask | 完整阶段 / Phases | 参数 / Parameters |
|---|---|---|---|
| 1 | `pour_r05` | acquire → pour → place | R05 → BEAKER; `tilt_rad=1.0`, `hold_s=2.0` |
| 2 | `pour_r03` | acquire → pour → place | R03 → same BEAKER; same parameters; depends on `pour_r05` |
| 3 | `stir_glass_rod` | acquire → stir → place | GLASS_ROD → same BEAKER; radius 0.009 m, depth 0.04 m, CCW 2 turns, duration 4 s; depends on `pour_r03` |

每项要求返回该物体原始支撑位置、松夹并后撤；玻璃棒最后归架，整项结束时机械臂empty。评价范围为无液体Isaac仿真的机械动作、几何工艺与归位；液体转移量和混合质量不在本次测量中。

Each subtask returns its object to its original support, releases it and retreats. The final state requires the rod on its rack and an empty hand. Measurement covers mechanical motion, geometric processing and return in no-liquid Isaac simulation.

## 2. 证据目录与所有权 / Evidence directories and ownership

以下路径相对仓库根目录`/home/yanxu/PhyAgentOS-forge`。 / Paths below are relative to the repository root.

| 证据 / Evidence | 目录 / Directory | 状态与范围 / Status and scope |
|---|---|---|
| 小位移离线IK / Bounded numerical IK | `out/labutopia-quality-20261202/v18.3.4-rod-bounded-reach-083133` | 已完成；历史捕获上的数值目标 / Complete; historical-capture numerical targets |
| 15 cm原生三对象Query / Native three-object Query | `out/labutopia-quality-20261202/v18.3.4-native-15cm-083826` | 已完成；`allow_live=false`，0动作 / Complete; zero actions |
| 导孔与抬升数值检查 / Guide and lift analysis | `out/labutopia-quality-20261202/v18.3.4-rod-lift-reach-084346` | 已完成；组合几何和端点IK / Complete; composed geometry and endpoint IK |
| 源级抽棒修复测试 / Extraction-source tests | `out/labutopia-quality-20261202/v18.3.4-extraction-fix-085000` | 最后修复四文件489项通过；此前结果按时间保留 / Final four-file scope passes 489 tests; historical results retained |
| 新完整任务 / New complete task | `out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543` | 10:03:06终态failed；双瓶完成，杆acquire碰撞/holding，未stir/归架 / Failed; bottles completed; rod collision and held; no stirring/return |
| 三路零动作抽棒重播 / Three-route no-motion extraction replay | `out/labutopia-quality-20261202/v18.3.4-rod-extraction-replay-103355` | 已完成；历史姿态、0 step、0 Action；扶正后抬升静态资格通过 / Complete; historical poses and zero steps/actions; alignment-plus-lift qualifies statically |
| production helper几何比较 / Production-helper geometry comparison | `out/labutopia-quality-20261202/v18.3.4-extraction-helper-parity-110634` | 已完成；六点数值parity、保留首轮bitwise失败 / Complete; six-point numerical parity with the first bitwise failure retained |

Agent语义保持子任务依赖、类别、标签和工艺参数；场景位移、Provider候选、坐标转换、IK、碰撞、轨迹和相机机制由Isaac Adapter负责。现有AgentLoop/Runtime/Coordinator继续拥有prepare、取消、持有状态、结算及恢复。替换Adapter不要求改变调用方的任务语义或公开Tool契约。

The Agent retains task dependencies and process semantics. The Isaac Adapter owns placement and provider mechanisms. The existing AgentLoop, Runtime and Coordinator retain preparation, cancellation, possession, settlement and recovery. No second lifecycle owner or new public Tool contract is introduced.

证据按历史数值诊断、新场景Query、实际Action分别记录；后续动作必须沿既有新观测→理解→测量→候选→准备→执行反馈链取得当前证据。 / Historical numerical evidence, fresh Query evidence and future Action feedback remain distinct stages of the existing evidence lineage.

## 3. 10/15/20厘米离线结果 / Numerical results for 10/15/20 cm

实际结果：[bounded-reach.json](../../out/labutopia-quality-20261202/v18.3.4-rod-bounded-reach-083133/bounded-reach.json)。运行时间为2026-12-02 08:33:07–08:33:45；沿用seed 0生成的10个初值、部署关节限位、既有base/TCP/Provider变换和完整姿态求解。原容差为位置2 mm、姿态0.02 rad。

The bounded solve reused ten seed-0 starts, deployed joint limits and the existing base/TCP/provider transforms. Position and orientation tolerances remained 2 mm and 0.02 rad. Historical references identify templates; translated targets are numerical inputs.

| 世界位移 / World translation (m) | 同时存在抓取与预抓解的候选 / Candidates with grasp and pregrasp solutions | 对应索引 / Indices | 支架与烧杯X净距 / Rack–beaker X gap | 杆与烧杯X净距 / Rod–beaker X gap |
|---|---:|---|---:|---:|
| `[-0.10, 0, 0]` | 0/10 | none | 134.802 mm | 155.788 mm |
| `[-0.15, 0, 0]` | 8/10 | 0, 1, 2, 3, 4, 5, 7, 9 | 84.802 mm | 105.788 mm |
| `[-0.20, 0, 0]` | 10/10 | 0–9 | 34.802 mm | 55.788 mm |

10厘米下所有抓取完整姿态求解均未通过，全部抓取试次最小位置残差为4.184483 mm，高于原2 mm阈值。三种布局的源AABB均在桌内，且与烧杯及瓶子无3D AABB交叠。15厘米是本轮三个离散测试值中最小的数值可行位移，因此选作新场景原生检查。

All grasp solves at 10 cm failed, with a minimum position residual of 4.184483 mm across the grasp trials. Source bounds remained on the table and separate from bottle/beaker bounds in all three layouts. Among the tested values, 15 cm is the smallest numerical solution and was selected for native qualification.

世界-X为机械臂方向；数值X轴顺序与相机“前/后”分别核对。离线多初值求解的范围是这些候选和初值，AABB分离也只提供几何筛查依据。 / World −X is robotward. Camera front/back is checked separately from X ordering; bounded multi-start IK and AABB separation have their stated numerical scope.

## 4. 15厘米组合场景与画面 / Composed 15 cm scene and image

本次native/full run副本的subLayers绝对引用原scene：`/home/yanxu/PhyAgentOS-forge/examples/forge-adapters/isaacsim_lab/configs/labutopia-ridgebase-scene.usda`；版本化overlay使用相对引用`@labutopia-ridgebase-scene.usda@`。支架和杆共同平移`[-0.15, 0, 0]` m；station架中心为`[0.08, 0.0]`，杆原架槽中心改为`[0.06125000000000003, -0.07928]`。

The native/full-run copies reference the original scene through an absolute sublayer path; the versioned overlay uses the relative reference `@labutopia-ridgebase-scene.usda@`. Both translate the rack and rod together by 15 cm in world −X, preserving their support relation, object Z positions and camera configuration.

[scene-composition-review.json](../../out/labutopia-quality-20261202/v18.3.4-native-15cm-083826/scene-composition-review.json)与[preparation-review.json](../../out/labutopia-quality-20261202/v18.3.4-native-15cm-083826/preparation-review.json)记录：14个移动mesh符合共同平移，最大世界顶点残差`5.551115123125783e-17` m；10个显式physics目标路径存在。原始外部资产在准备期间的size/mtime比较不变，桌、瓶与烧杯的布局保留。

The composed-scene review records the common translation of 14 meshes, a maximum vertex residual of `5.55e-17` m and all ten explicit physics target paths present. Original external asset size/mtime values were unchanged during preparation.

主会话已通过`view_image`向用户展示本次原生[修改后场景：全局观测画面](../../out/labutopia-quality-20261202/v18.3.4-native-15cm-083826/artifacts/labutopia/rgb/897d7d6ac37349aea6ef7b3e07e67166.png)，确认支架与玻璃棒共同向近移动15 cm、无Y偏移，仍在烧杯后方。本次七段实际双视角录像（含失败段）已合成并完整解码，任务为failed，见第14节。

The lead displayed this native global observation to the user and confirmed the rack and rod moved 15 cm robotward with no Y offset, remaining behind the beaker. All seven actual dual-view clips, including the failed phase, are compiled and fully decoded. The task remains failed; see Section 14.

## 5. 新场景三对象原生资格 / Fresh native three-object qualification

原始回执：[native-qualification.json](../../out/labutopia-quality-20261202/v18.3.4-native-15cm-083826/native-qualification.json)。Query开始于08:42:05.490775，资源于08:43:41.557558关闭，主会话观察到数字退出码0。`allow_live=false`，`phase_video_count=0`、`phase_feedback_count=0`。

The native Query completed with numeric exit code 0, `allow_live=false`, zero phase videos and zero phase feedback. The following results cover pregrasp IK, short-approach continuity, workspace and native collision checks.

| 对象 / Object | 组状态 / Group status | 返回记录中available数 / Available among returned records | 所选短接近 / Selected short approach |
|---|---|---:|---|
| R05 | `qualification_available` | 8/8 | 0.18 m; includes original candidate 0 at π |
| R03 | `qualification_available` | 3/3 | 0.18 m |
| GLASS_ROD | `qualification_available` | 2/10 | candidate suffixes 2 and 6, both 0.18 m; axial angle absent (`null`) |

玻璃棒可用工件分别为`grasp-approach-feasibility/195173a8f05d42ca82ba404859658d8f.json`和`d557775db6c04bbdb27bc27b747001e4.json`，均在上述native目录的`artifacts/labutopia/`下。其余杆候选保留实际失败与碰撞理由，没有绕过资格检查。

The two rod availability artifacts retain the actual selected 18 cm distance and a null axial-symmetry angle. Rejected candidates retain their failure evidence. These are fresh candidate references from this native capture.

本节记录08:43:41关闭的短接近Query。玻璃棒完整acquire的搬运、夹持、抽棒，以及后续入杯、连续搅拌、退杯、归架和最终empty，留待本轮实际Action回执验证。已开始的双瓶阶段见带时间的中途状态。

This section records the Query closed at 08:43:41. Complete rod acquisition, extraction, stirring, return and final empty-hand state await Action feedback. The timestamped interim section records the bottle-stage progress.

## 6. 6厘米不足与12厘米抽棒依据 / Extraction clearance: 6 cm and 12 cm

实际组合几何：[guide-bounds.json](../../out/labutopia-quality-20261202/v18.3.4-rod-lift-reach-084346/guide-bounds.json)。水平平移不改变Z。架整体AABB上界包含相邻试管，应与玻璃棒必须退出的导板几何分别解释。

Horizontal placement changes leave Z unchanged. The whole-rack AABB includes adjacent tubes; the rod's guide-plate clearance is measured separately.

| 几何量 / Geometry quantity | 世界Z / World Z |
|---|---:|
| 玻璃棒底 / Rod bottom | 0.7185860775106985 m |
| 最高实际导板1938顶 / Highest guide plate top | 0.8264695787381482 m |
| 架整体AABB顶 / Whole-rack AABB top | 0.905432054523113 m |
| 现有碰撞余量 / Existing collision margin | 0.003 m |

原6厘米抬升后杆底为0.7785860775 m，仍低于最高导板47.883501 mm。按最高导板加既有3 mm余量，所需最小竖直提升为0.1108835012 m；12厘米使杆底达到0.8385860775 m，高出导板12.116499 mm，扣除原余量后剩9.116499 mm。

A 6 cm lift leaves the rod bottom 47.883501 mm below the highest guide. The guide height plus the existing 3 mm margin requires 0.1108835012 m. A 12 cm lift provides 12.116499 mm above that plate and 9.116499 mm beyond the existing margin.

[lift-reach-12cm.json](../../out/labutopia-quality-20261202/v18.3.4-rod-lift-reach-084346/lift-reach-12cm.json)中的15厘米布局，对历史数值模板2、6的12厘米抬升端点分别得到4/10与5/10组完整姿态解。这些是端点IK结果；历史模板6的原抓取端点在同一离线扫描中为0/10，新场景原生候选6的接近资格见上一节。两份证据保留各自捕获与求解边界，索引相同不视为同一个新鲜候选引用。

At the 15 cm layout, the numerical 12 cm lift endpoints for historical template indices 2 and 6 have 4/10 and 5/10 valid solves. Historical template 6 had no grasp solution in that bounded scan, while fresh native candidate 6 passed its own approach query. The evidence retains those different capture and solving boundaries. Endpoint reach and plate clearance still require full-route collision and execution confirmation.

## 7. Adapter修复与配置差异 / Adapter changes and configuration delta

| 文件 / File under `examples/forge-adapters/isaacsim_lab/` | 已有修复或本轮工作 / Change and current status |
|---|---|
| `src/isaacsim_lab/oracle_grasp_geometry.py` | 杆近侧预抓方向及有限周向表面接近候选；实际接触偏移与姿态共同旋转 / Rod near-side pregrasp and finite circumferential surface approaches with consistent contact pose |
| `src/isaacsim_lab/visual_perception.py` | 以实际`tip_world`选远工作端；公开stir仍要求双端，内部已选端解析沿同一证据链 / Actual-tip end selection; public two-end semantics and internal selected-end resolution |
| `src/isaacsim_lab/phase_motion.py` | 本轮加入Adapter私有源级最小抬升解析，供acquire/place及place漂移重规划共用；最后修复独立保留已资格化接近距离 / Source-specific minimum lift plus independent preservation of qualified approach distance |
| `tests/test_phase_motion.py`, `test_oracle_grasp.py`, `test_visual_perception.py`, `test_profile.py` | 最后四文件489项通过；历史与当前结果见下一节 / Final four-file scope passes 489 tests; chronology below |

原生杆资格的轴对称角为空，但接近距离有效为0.18 m；修复前prepare把这两个信息关联，会回退到默认0.12 m。最后修复已使接近距离独立保留，并完成四文件回归。 / Before the final fix, prepare discarded the valid 0.18 m distance when axial-angle evidence was absent. The fix preserves the distance independently and passes the four-file regression.

精确修改范围如下，路径相对Adapter根目录。源/测试采用当前`git diff`新文件侧的实际新增/替换行（含新增空行）；七个stir配置/任务文件仍为untracked，因此列完整新增范围，并另记今日15 cm/12 cm delta。 / Source/test ranges are actual added/replacement lines on the current side of Git diff, including inserted blank lines. The seven untracked task/config files are complete additions; today's placement/lift deltas are identified separately.

| 文件 / File | 精确范围 / Exact ranges |
|---|---|
| `src/isaacsim_lab/oracle_grasp_geometry.py` | L39, L47, L222–L227, L242–L243, L245–L256 |
| `src/isaacsim_lab/visual_perception.py` | L756, L1174, L1316, L1344–L1349, L1360–L1362 |
| `src/isaacsim_lab/phase_motion.py` | L15, L66–L80, L236–L263, L1551, L1565, L1612–L1619, L1758, L1763, L3145, L3266, L3284–L3307, L3614 |
| `tests/test_oracle_grasp.py` | L199, L204, L207–L209, L219–L295 |
| `tests/test_visual_perception.py` | L1788, L1790, L1799, L1801–L1902 |
| `tests/test_phase_motion.py` | L27, L31, L184–L304, L1109–L1153, L5415–L5606 |
| `configs/labutopia-r05-r03-stir-task.txt` | Added L1–L123 |
| `configs/labutopia-ridgebase-stir-motion.json` | Added L1–L115; today's rod lift delta L81–L83 |
| `configs/labutopia-ridgebase-stir-physics.json` | Added L1–L74 |
| `configs/labutopia-ridgebase-stir-robot.usda` | Added L1–L24 |
| `configs/labutopia-ridgebase-stir-scene.usda` | Added L1–L23; today's translation/slot delta L13, L19–L20 |
| `configs/labutopia-ridgebase-stir-station.yaml` | Added L1–L95; today's rack position delta L62 |
| `configs/labutopia-ridgebase-stir.json` | Added L1–L34; today's scene revision delta L14 |

`test_profile.py`参与四文件回归，本轮无Git内容差异。12月1日的杆方向、十候选和工作端修复此前未提交，与今天的源级lift/接近距离修复共同纳入本轮未提交差异。 / `test_profile.py` is tested but has no content diff. The previously uncommitted December 1 rod/working-end fixes are included alongside today's lift and approach-distance changes.

新完整任务motion输入相对native15配置只有以下新增项，原`lift_distance_m=0.06`保留：

The complete-task motion input adds only this rod-specific entry to the native15 configuration; the 6 cm default remains:

```diff
   "lift_distance_m": 0.06,
+  "source_lift_distances_m": {
+    "/World/OperationArea/GlassRod": 0.12
+  }
```

不变项包括位置/姿态容差、碰撞余量、速度和加速度限制、夹持参数、保持策略、相机与工艺要求。配置中的源路径仅属于Adapter内部；通用Tool和Runtime契约保持原样。

Existing tolerances, collision margin, speed/acceleration limits, grasp settings, hold policy, cameras and process requirements remain unchanged. The source path is Adapter-private.

## 8. 测试证据的时间边界 / Test evidence and source chronology

| 记录 / Record | 实际结果 / Recorded result | 对应源状态 / Source scope |
|---|---|---|
| 抽棒改动前Adapter全套 / Adapter suite before extraction change | `757 passed, 3 skipped in 124.35s` | 抽棒源级抬升实现之前 / Before source-specific extraction changes |
| 四文件回归 / Four-file regression | `483 passed in 120.64s` | 源级抽棒修复之后、最后18 cm接近保留修复之前 / After extraction change, before final approach-distance fix |
| 最后修复四文件 / Final-fix four-file scope | `489 passed in 118.73s` | 包含源级抬升与无轴角时保留18 cm接近 / Includes extraction and 18 cm distance preservation without an axial angle |
| 扶正修复前完整Adapter回归 / Complete Adapter regression before measured alignment | `787 passed, 3 skipped in 127.47s` | exit 0；`v18.3.4-extraction-fix-085000/adapter-full-suite.log`；当前helper回归见第18节 / Current-helper results appear in Section18 |

483项的原始输出为[requested-tests.log](../../out/labutopia-quality-20261202/v18.3.4-extraction-fix-085000/requested-tests.log)；最终489项输出为[requested-after-preselection-fix.log](../../out/labutopia-quality-20261202/v18.3.4-extraction-fix-085000/requested-after-preselection-fix.log)，最终全套787 passed、3 skipped、127.47s、exit 0见[adapter-full-suite.log](../../out/labutopia-quality-20261202/v18.3.4-extraction-fix-085000/adapter-full-suite.log)及[verification-results.json](../../out/labutopia-quality-20261202/v18.3.4-extraction-fix-085000/verification-results.json)。命令记录为[commands.json](../../out/labutopia-quality-20261202/v18.3.4-extraction-fix-085000/commands.json)。以下命令为已有记录，可从仓库根目录复现；本次文档编辑没有重新执行测试。

The commands below reproduce recorded test scopes. The documentation edit does not rerun tests.

```bash
# Historical full Adapter suite, before extraction changes
env PYTHONPATH=.:examples/forge-adapters/isaacsim_lab/src:examples/forge-skills/pick-place-workflow/src:examples/forge-adapters/robotwin20/src .venv/bin/python -m pytest examples/forge-adapters/isaacsim_lab/tests -q

# Recorded four-file scope: historical 483, then final-fix 489
export PYTHONPATH=/home/yanxu/PhyAgentOS-forge:/home/yanxu/PhyAgentOS-forge/examples/forge-adapters/robotwin20/src:/home/yanxu/PhyAgentOS-forge/examples/forge-adapters/scene-understanding-http/src:/home/yanxu/PhyAgentOS-forge/examples/forge-adapters/isaacsim_lab/src:/home/yanxu/PhyAgentOS-forge/examples/forge-skills/pick-place-workflow/src
.venv/bin/python -m pytest examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py examples/forge-adapters/isaacsim_lab/tests/test_oracle_grasp.py examples/forge-adapters/isaacsim_lab/tests/test_visual_perception.py examples/forge-adapters/isaacsim_lab/tests/test_profile.py -q
# Final source: 489 passed in 118.73s; exit 0
.venv/bin/python -m pytest examples/forge-adapters/isaacsim_lab/tests -q
# Final source: 787 passed, 3 skipped in 127.47s; exit 0
```

## 9. 新完整任务输入准备 / Prepared complete-task inputs

新目录为`out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543`。准备阶段的17项执行输入以及metadata、启动命令、普通源差异和比较结果共21个文件；创建时没有复制旧DB、artifacts、acceptance、log或任务状态。正式启动后产生本次运行自己的状态与输出。

At preparation, the fresh directory contained 17 execution inputs plus metadata, launch command, ordinary source diff and comparison result: 21 files. No historical task state was copied. Runtime outputs belong to this new launch.

[preparation-comparison.json](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/preparation-comparison.json)全部比较通过：原指令逐字一致，六支helper不变；command只替换run路径，profile只替换七项路径；station只替换run路径；motion只增加杆级抬升；其余native输入按预期路径替换后等价。18项主要profile、文件与复制USD显式引用均存在。

The preparation comparison passes: instruction text and six helpers match, command/profile/station changes are limited to run paths, and the motion change is limited to the rod lift entry. All 18 checked primary references exist.

[metadata.json](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/metadata.json)记录HEAD、分支、时间、原始输入、语义子任务、预算及证据来源。未新增seed、数据集或checkpoint；现有LLM规划与仿真仍有运行差异。普通`git diff`不包含untracked配置，实际run配置副本保存了本次输入。主审已于09:02:15.592115+08:00刷新`source-changes.diff`，其状态为`reviewed_launch_source_snapshot`；运行期间源代码和运动输入保持不变。

Metadata records source and experiment provenance. Existing LLM and simulator variation remains. Ordinary Git diff omits untracked configuration files, whose actual contents are preserved in the run inputs. The lead refreshed the reviewed launch source snapshot immediately before starting; source and motion inputs remain unchanged during the run.

保留既有预算：每个复合子任务Action reconciliation 3600 s、execute_phase传输2700 s、provider最多12次重试/间隔15 s、每episode最多4次replan。录像计划为全局＋腕部真实双窗，`video_overlay=false`，保留本次实际失败、恢复及重试动作。

The existing per-subtask and phase transport budgets remain intact. Planned video uses the actual global and wrist cameras without added overlays, retaining any recorded failures and recovery.

## 10. 实际命令与启动历史 / Recorded commands and launch history

以下为已保存且实际使用的命令入口；前3项对应已完成诊断/Query，第4项于09:02:15启动并于10:03:06进入failed终态。 / These are saved command entry points. The first three produced the diagnostic/Query evidence; the fourth launched at 09:02:15 and reached terminal failure at 10:03:06.

```bash
cd /home/yanxu/PhyAgentOS-forge

# Completed numerical 10/15/20 cm diagnosis
bash out/labutopia-quality-20261202/v18.3.4-rod-bounded-reach-083133/command.sh

# Completed native three-object Query, allow_live=false
bash out/labutopia-quality-20261202/v18.3.4-native-15cm-083826/command.sh

# Completed 12 cm lift endpoint and guide analysis
bash out/labutopia-quality-20261202/v18.3.4-rod-lift-reach-084346/command-12cm.sh

# Historical launch; failed at 10:03:06.403704+08:00, launcher exit 1; do not replay holding state
/home/yanxu/PhyAgentOS-forge/.venv/bin/python /home/yanxu/PhyAgentOS-forge/out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/launch.py
```

实际启动回执为[launch-receipt.json](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/launch-receipt.json)：2026-12-02 09:02:15.593053+08:00启动，launcher PID 4146978、host PID 4146979、worker PID 4147094。09:50中途快照保留如下；10:03失败终态与离线处理结果见第12–15节。

The recorded launch is at 09:02:15.593053+08:00 with launcher, host and worker PIDs 4146978, 4146979 and 4147094. The following snapshot preserves the interim history; Sections 12–15 record terminal failure and offline processing.

## 11. 09:50:13实际中途状态 / Actual interim state at 09:50:13

主会话于**2026-12-02 09:50:13+08:00**只读核对本次运行的[持久化任务数据库](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/.paos/agent_tasks/tasks.sqlite3)：`task_ce8c38f67a484c58`状态为`executing`，persisted revisions=6。以下是该时刻快照，完整九阶段尚待终态回执。

At **2026-12-02 09:50:13+08:00**, the lead inspected the persisted task database read-only. Task `task_ce8c38f67a484c58` was `executing` with six persisted revisions. The table records that observation time; terminal nine-phase evidence remains pending.

| 对象 / Object | 09:50:13实际状态 / Recorded state | 尚待阶段 / Remaining stages |
|---|---|---|
| R05 | `execute_subtask` succeeded；acquire/pour/place三份闭合反馈均succeeded / Composite execution and all three closed phase feedback records succeeded | 本子任务已成功 / Subtask succeeded |
| R03 | acquire succeeded；pour transport正在执行 / Acquisition succeeded; pour transport executing | pour后续、place / Remaining pour and placement |
| GLASS_ROD | 尚未执行 / Not executed | acquire/stir/place全部 / All three phases |

用户已看到的[修改后原生场景图](../../out/labutopia-quality-20261202/v18.3.4-native-15cm-083826/artifacts/labutopia/rgb/897d7d6ac37349aea6ef7b3e07e67166.png)显示：支架与杆向近15 cm、无Y偏移，仍在烧杯后方。此图来自先前native Query；本次Action影片继续按实际阶段记录。

The displayed native scene image shows the bounded 15 cm robotward placement with no Y shift and the apparatus behind the beaker. It belongs to the earlier native Query; this task's Action videos are recorded separately by actual phase.

09:50时待完成项（历史；当前失败终态见第12节）：玻璃棒完整抓取/抽离、棒尖连续同向圈数/时长/半径/深度、退杯归架、整项empty状态，以及本次全部动作双视角影片的合成与完整解码。待主审取得最终回执后补齐，本报告此刻不作完整实验完成判定。

At 09:50, pending evidence covered complete rod extraction, measured tip turns/duration/radius/depth, withdrawal and rack return, final empty hand, and compilation/full decoding of all dual-view Action recordings. Those process goals were not satisfied; the failed terminal result follows.

## 12. 实际失败终态 / Actual failed terminal result

完整任务于**2026-12-02 10:03:06.403704+08:00**进入`failed`，launcher于10:03:10.346288+08:00退出**1**。[terminal-summary.json](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/terminal-summary.json)与[phase-evidence.json](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/phase-evidence.json)记录七个执行阶段；数据库与acceptance一致，launcher/host/worker 4146978/4146979/4147094检查时均已关闭。

The terminal task failed with launcher exit 1. Seven phases executed; the persisted database and acceptance agree, and the recorded three processes are closed.

| 子任务 / Subtask | 实际结果 / Actual result | 结束持有 / Possession |
|---|---|---|
| R05 | acquire / pour / place全部succeeded；process_completed=true | empty |
| R03 | acquire / pour / place全部succeeded；process_completed=true | empty |
| GLASS_ROD | acquire failed：payload_collision；stir与place未执行 / No stirring or rod placement | holding |

原始[杆失败反馈](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/artifacts/labutopia/phase-feedback/6708aa7a3fff4d3191423810bf3bf5dc.json)指向`/World/TubeRack/Model/test_tube_rack/group_07/_______1943`；`returned_to_safe_pose=false`、`observation_ready=false`。详细tail已保存在phase-evidence：payload center=[0.06071495004518476,-0.07617060670586633,0.7647119373932325]，half=[0.006000000142488579,0.006000000142481529,0.003000009225964548]，TCP=[0.06417302194051851,-0.07860597373935037,0.939659636186011]。本次收尾不重放或重试holding状态。

Raw feedback reports collision with rack element `_______1943`; no safe-pose return and no observation-ready state were reached. Final possession is holding. No replay or motion retry is performed.

共11份persisted revisions，除initial外仅**1份**计入replan预算；R05/R03/GLASS_ROD三个Action各执行**1次**，不能将11个revision解释为11次动作或重规划。历史R03旧场景证据刷新仍保留，未重做已完成R05，但不代表杆碰撞已恢复。15cm向近、无Y偏移且仍在杯后的布局保留；主审正诊断碰撞，尚无修复通过结论。

Eleven persisted revisions include only one budget-counted revision beyond the initial revision, with one Action per subtask. Historical stale-scene recovery does not prove recovery from the held-rod collision. The 15cm placement remains; no successful repair is assumed.

## 13. 七阶段实测运动 / Seven-phase measured motion

既有`measure_phase_motion.py`离线处理全部反馈，exit **0**；完整数据见[phase-motion-measurements.json](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/phase-motion-measurements.json)。process对应pour；时长取递增时间戳。近停顿定义为最大关节速度低于0.005rad/s至少3个连续区间，包含必要保持，不全是多余停顿。

The existing offline tool measured all seven feedback files with exit 0. Duration uses increasing timestamps; near-stops include required holds.

| 对象 / Object | 阶段 / Phase | 反馈 / Feedback | 实测时长s / Duration | 关节累计rad / Travel | 近停顿 / Near-stops |
|---|---|---|---:|---:|---:|
| R05 | acquire | succeeded | 21.183334 | 7.644922 | 4 |
| R05 | process | succeeded | 57.083336 | 15.659907 | 4 |
| R05 | place | succeeded | 16.583334 | 4.323812 | 4 |
| R03 | acquire | succeeded | 22.250001 | 5.528268 | 4 |
| R03 | process | succeeded | 32.183335 | 11.296774 | 4 |
| R03 | place | succeeded | 12.633334 | 4.045834 | 4 |
| GLASS_ROD | acquire | failed | 17.083334 | 3.884205 | 3 |

双瓶六阶段合计：161.916675s、48.499518rad、24个近停顿区间。失败杆acquire单列，不能并作完整搅拌周期。 / Bottle totals exclude the separately reported failed rod acquisition.

## 14. 包含失败段的完整录像 / Complete recordings including failure

[失败全程影片：双瓶完成、抽棒碰撞，未搅拌/未归架](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/R05_R03_倾倒搅拌归架_全局与腕部.mp4)保留全部七段实际动作，包括失败的杆acquire。原计划文件名保留，**不表示搅拌或归架成功**。[manifest](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/live-video-manifest.json)明确status/task_status=failed、final_possession_state=holding；validation=passed仅指视频验证。

The seven-clip video includes failed acquisition and contains no stirring or rod return. Its original planned filename remains; the manifest separately labels failed task status and successful video validation.

| 视频验证 / Validation | 实测结果 / Result |
|---|---|
| 全部片段 / Coverage | 7 clips；10747 frames；源片段与回执全部匹配 |
| 时长/格式 / Duration/format | 179.116667s；2560×960；60fps；H.264 / yuv420p |
| PTS | 10747 packets；max error=3.333333467026023e-7s |
| 完整解码 / Full decode | exit 0；[decode log](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/live-video-full-decode.log) |
| 首末图 / Endpoints | [first](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/live-first-frame.png) / [last](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/live-last-frame.png)，供主审查看 |

## 15. 离线命令与结果投影 / Offline commands and outcome projection

[postprocess-command-receipts.json](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/postprocess-command-receipts.json)记录真实argv、cwd、起迄、logs及exit：motion measurement **0**、video compilation **0**、首次stir分析 **1**（误把.venv符号链接解析为基础解释器，缺`loguru`）。随后项目`.venv/bin/python`的[rerun receipt](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/stir-analysis-rerun-receipt.json)为exit **0**；两次真实命令和首次失败日志均保留，合并索引引用。

The first stir attempt failed in the base interpreter with missing `loguru`. The project-venv rerun exited 0; both attempts, their exact commands and logs remain referenced.

[stir-analysis.json](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-15cm-085543/stir-analysis.json)原工具status=`pending`、phases=[]、issue=`No closed stir process phase was available`。这里指**stir未执行、没有可分析反馈**，不是任务仍在运行或搅拌通过。圈数、时长、半径和深度没有完成测量，不以请求值替代。

The raw analyzer status means no closed stir phase exists. Terminal task status is failed; no completed stirring measurement or rod return is claimed.

metadata只更新结果projection：旧`Not launched`与tests pending改为实际failed/holding及既有489/787测试证据。真实输入、source-changes.diff、reviewed_launch_source_snapshot及launch provenance保持；原始反馈、acceptance、task DB、launch receipt和stir原始结果未改。全部为离线收尾，无新仿真、动作、测试或commit/push。

Only outcome projections are reconciled; input/source provenance and raw runtime evidence remain intact. This closeout performs no simulation, motion, tests or publication.

## 16. 夹持后实测抽棒：三路零动作比较 / Measured post-grasp extraction: three no-motion routes

10:03失败后，主审用该次close末尾的实测TCP与杆姿态，在同一15cm布局的新建原生诊断stage上比较三条抽离路径。[replay-results.json](../../out/labutopia-quality-20261202/v18.3.4-rod-extraction-replay-103355/replay-results.json)及各路线collision-checks文件保留真实资格、计时与几何查询。原stage未settle，`world_steps=0`、`action_invoked=false`、`usd_transforms_unchanged=true`。

After the failed run, the lead used the measured final-close TCP and rod poses to compare three extraction routes in a fresh native diagnostic stage with the same15cm layout. The stage was unstepped and unsettled; USD object transforms remained unchanged.

| 路径 / Route | 完整资格 / Qualification | 原stage-continuous计时 / Existing retiming | 查询数 / Checks | 耗时 / Time | 原始结果 / Raw result |
|---|---|---|---:|---:|---|
| `original_world_z`：沿用原准备world-Z lift终点 / Reuse the original prepared world-Z lift target | rejected | not_started | 13 | 0.143626s | `payload_collision`，支架`group_07/_______1943` |
| `measured_rod_axis`：沿实测棒轴抽离 / Extract along the measured shaft | rejected | not_started | 11 | 0.106834s | 同一支架实体`payload_collision` / Same rack element |
| `anchor_upright_then_world_z`：抓取高度中心线anchor扶正，再world-Z抬12cm / Align around the grasp-height centerline anchor, then lift12cm | qualified | qualified | 620 | 6.163998s | 六个waypoint；末点杆底高于最高导板11.892791mm / Six waypoints; final rod bottom11.892791mm above the upper guide |

扶正路径保持抓取高度处的杆中心线世界anchor，分五个姿态插值恢复原支撑旋转，然后沿world-Z抬升12cm。通过的是既有IK、payload/robot碰撞资格及原计时路径。表中的几何间隙为描述量；原PhysX碰撞查询仍决定接纳或拒绝。

The accepted static route preserves the grasp-height shaft-centerline anchor through five orientation corrections, restores the original supported rotation and then lifts12cm in world Z. Existing IK, robot/payload collision checks and retiming determine qualification. Clearance measurements describe the route.

这份诊断覆盖历史实测姿态下的静态机制。原失败段约2.847980mm的动态抓持漂移未重播；历史下一命令点的静态检查也标为`not_reproduced`。因此本节支持扶正路径进入fresh动态验证，具体动态失败原因和修复效果仍以新Action反馈判断。

This diagnostic establishes static mechanism evidence from historical poses. It does not replay the measured2.847980mm dynamic grip drift, and the historical next-command check is explicitly `not_reproduced`. Fresh Action feedback must establish dynamic behavior.

## 17. Adapter实测扶正修复与关键Diff / Adapter repair and key code changes

本次追加修复集中于`phase_motion.py`及`test_phase_motion.py`。进入axial source的acquire lift时，既有双指接触和`grasp_check`先通过；随后读取同一Action内last-close的杆/TCP关系，生成上述扶正与源级抬升路径，完成`qualify`和`_time_phase_route`，再替换待执行lift。readiness保存实测姿态、anchor机制所需输入、当前关系与实际采用路线；成功收尾比较该路线的真实终点。

For axial acquisition, existing bilateral-contact and grasp checks run before measured extraction. The Adapter derives the alignment route from the same Action's last-close pose relation, qualifies and retimes it, then executes the replacement lift. Readiness retains measured inputs and the adopted route; completion uses its actual endpoint.

| 新增修复 / Added repair | 精确范围 / Exact range in current file | 行为 / Behavior |
|---|---|---|
| 实测扶正helper / Measured alignment helper | `src/isaacsim_lab/phase_motion.py` L236–L263 | 归一化tool轴、计算抓取高度anchor、五步扶正与源级lift；输入不变 / Normalize tool axis, derive anchor, five corrections and per-source lift without mutating inputs |
| 执行接入 / Execution integration | 同文件L3145、L3284–L3307 / Same file | grasp检查后fresh qualify+retime，记录readiness后执行 / Fresh qualification/retiming and readiness after grasp checks |
| 收尾终点 / Completion endpoint | 同文件L3614 / Same file | 使用重资格路线`last_goal` / Use the requalified route's last goal |
| 离线回归 / Offline regression | `tests/test_phase_motion.py` L27、L5415–L5606 | 两种lift配置、真实execute接入、qualify/retime拒绝、grasp拒绝、取消和非axial行为 / Configurations, real execute path, qualification/retiming rejection, grasp rejection, cancellation and non-axial behavior |

关键Diff：原lift仅在抓持检查后继续准备期路线；现在对axial acquisition使用同一Action的实测关系重新资格。以下为该执行接入的实际新增代码。

The key change replaces the axial acquisition's preparation-time lift with a qualified route derived from the measured held relation. The excerpt contains the execution integration added to source.

```diff
 supported_pose = self.observed_pose(source)
 grasp_relation = np.linalg.inv(self.tcp()) @ supported_pose
 lift_grip_confirmed = last_stage == "close"
+if operation == "acquire" and axial_symmetry is not None:
+    start = self.joints()
+    current_tcp = self.tcp(start)
+    tool = route["target"]["tool_frame"]
+    waypoints = measured_acquire_extraction_waypoints(
+        supported_pose, current_tcp, original, tool, source_motion_config(self.config, source))
+    tracking = self.qualify(waypoints, source, grasp_relation, operation, supported_pose,
+                            initial_joints=start, initial_pose=current_tcp, path_tool_frame=tool)
+    tracking.update(operation=operation, source_path=source,
+                    tcp_from_object=grasp_relation.tolist(),
+                    original_return_pose=supported_pose.tolist())
+    self._time_phase_route(tracking)
+    tracking_refs.append(self._artifact("readiness", {
+        "kind": "measured_acquire_extraction", "scene_revision": route["scene_revision"],
+        "source_path": source, "target": route["target"],
+        "captured_at": datetime.now(timezone.utc).isoformat(),
+        "simulation_time_s": float(self.world.current_time),
+        "observed_model_pose": supported_pose.tolist(), "tcp_pose": current_tcp.tolist(),
+        "tcp_from_object": grasp_relation.tolist(),
+        "original_return_pose": original.tolist(), "route": tracking}))
+    points = iter(tracking["execution_steps"])
+    point = next(points)
+    last_goal = np.asarray(tracking["steps"][-1]["joints"])
+    acquire_extraction_requalified = True
```

```diff
-if (track_stir or operation in {"pour", "place"}) and status == "succeeded"
+if (track_stir or operation in {"pour", "place"} or acquire_extraction_requalified) and status == "succeeded"
```

helper的核心新增几何为：`anchor_local = axis * dot(tcp_in_object, axis)`；每次扶正都设`corrected.position = anchor_world - corrected.rotation @ anchor_local`，使该世界anchor保持不动。最后沿world-Z增加源级`lift_distance_m`，末点保持时间沿用`settle_s`。

The helper projects the TCP height onto the shaft axis and preserves that world anchor through each rotation. The final translation uses the per-source lift distance and existing settle time.

## 18. Helper parity、回归与分层验收 / Helper parity, regressions and layered acceptance

[parity-receipt.json](../../out/labutopia-quality-20261202/v18.3.4-extraction-helper-parity-110634/parity-receipt.json)记录六个production helper waypoint与第16节第三条静态路线的比较：最大矩阵元素差`1.1102230246251565e−16`，六点stage均为`lift`且一致，最终位移`[0,0,0.12]`m。几何比较采用`rtol=0, atol=1e−12`；末点production hold为0.6s，诊断为0s，其余hold均为0s。

All six production waypoints match the accepted static route within1.11e−16, with matching lift stages and a12cm final world-Z translation. Numerical comparison uses rtol0 and atol1e−12. Production retains the configured0.6s final settle; the diagnostic used0s.

首轮使用`np.array_equal`要求逐bit一致，exit1；真实[首轮回执](../../out/labutopia-quality-20261202/v18.3.4-extraction-helper-parity-110634/first-bitwise-attempt.json)和脚本快照保留。后续改为上述float64数值比较并通过。该容差只用于离线parity比较，原运动安全阈值保持。parity过程`native_reopened=false`、`action_invoked=false`、`world_steps=0`。

The first bitwise comparison exited1 and remains preserved with its script snapshot. The subsequent numerical comparison passes. This changes only the offline float64 equality check; native execution and existing motion limits are unchanged.

| 修复后测试 / Post-repair test scope | 实际结果 / Actual result | 回执来源 / Receipt source |
|---|---|---|
| 实测抽棒定向回归 / Focused measured-extraction tests | 8 passed in1.30s，exit0 | bounded执行代理的工具终态回执，主审已收到 / Executor terminal tool receipt received by the lead |
| `test_phase_motion.py` | 360 passed in122.80s，exit0 | bounded执行代理的工具终态回执，主审已收到 / Executor terminal tool receipt received by the lead |
| 完整Isaac Adapter套件 / Full Isaac Adapter suite | 795 passed,3 skipped in125.28s，exit0 | 主审exec session9047的工具终态回执；未重定向log / Lead's terminal tool receipt in exec session9047; output was not redirected |

复验命令如下。以上为本次source已执行的结果，本次文档补充未重跑测试。 / Reproduction commands follow. Results above were run against the repaired source; this documentation update does not rerun them.

```bash
cd /home/yanxu/PhyAgentOS-forge
export PYTHONPATH=.:examples/forge-adapters/isaacsim_lab/src:examples/forge-skills/pick-place-workflow/src:examples/forge-adapters/robotwin20/src
.venv/bin/python -m pytest examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py -q
# recorded: 360 passed in 122.80s; exit 0
.venv/bin/python -m pytest examples/forge-adapters/isaacsim_lab/tests -q
# recorded by lead: 795 passed, 3 skipped in 125.28s; exit 0
```

主审已阅读新增source/tests并完成架构复核：**无Blocker/Major发现**。通用层继续负责任务语义、依赖和公开Tool合同；Isaac Adapter负责本次实测几何、姿态修正、IK、碰撞和计时；Runtime/Coordinator继续独占持有状态、取消、恢复、执行记录与结算。freshness边界是同一acquire Action进入lift时的last-close实测关系。非axial对象的旧路径由回归保持；本次无公开接口扩展。

The lead reviewed the source/tests and reports no Blocker or Major architecture findings. Generic layers retain task semantics and public contracts; the Adapter owns measured geometry and planning mechanisms. Existing Runtime/Coordinator retain possession, cancellation, recovery, execution records and settlement. Freshness is bounded to the same acquisition Action's last-close measurement at lift entry.

| 证据层 / Evidence layer | 已有结论 / Established result | 验收范围 / Acceptance scope |
|---|---|---|
| Contract与架构 / Contract and architecture | 主审source/tests review无Blocker/Major；公开合同与所有权未扩展 / No Blocker/Major; unchanged public contracts and ownership | 本地Adapter修改及现有调用兼容性 / Adapter-local change and caller compatibility |
| Provider离线 / Provider offline | 8项定向、360项motion、795项Adapter通过 / Focused, motion and Adapter regressions pass | helper几何、execute接入、拒绝/取消及非axial回归 / Geometry, execution integration, rejection/cancellation and non-axial regression |
| 静态native / Static native | 三路比较中扶正后lift通过；六点helper数值parity / Alignment-plus-lift qualifies and six helper waypoints match numerically | 历史姿态、未settle、0 step/0 Action / Historical poses in an unsettled unstepped stage |
| 动态执行 / Dynamic execution | 旧085543 run failed/holding；修复后完整run待启动回执 / Earlier run failed and held; repaired full run awaits its launch receipt | 实际抓持、抽离、搅拌、原slot归架及最终empty / Actual grip, extraction, stirring, original-slot return and final empty hand |

后续使用既有正式agent_host流程运行完整R05→R03→玻璃棒九阶段，沿用15cm world−X、无Y偏移及杯后布局。先前standalone harness计划已撤销，未建立脚本或运行目录；本次报告更新与新run启动分开记录。完整任务和发布结论在取得新run真实终态后补充。

The next validation uses the existing agent_host workflow for all nine phases with the approved15cm layout. The standalone harness proposal was stopped before file creation. Fresh launch and terminal evidence will be recorded separately.

## 19. 修复后正式完整run已启动，终态pending / Repaired complete run launched; terminal result pending

2026-12-02 11:29，主审通过工具session43685启动新的完整九阶段run：

The lead launched the fresh complete nine-phase run at11:29 on December2 through tool session43685:

- 目录 / Directory: [v18.3.4-r05-r03-stir-aligned-15cm-112835](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/)
- 实际launcher argv / Actual launcher argv: `.venv/bin/python -u out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/launch.py`
- cwd: `/home/yanxu/PhyAgentOS-forge`
- launcher PID: `108115`；host PID: `108116`；worker PID: `108549`；host创建时间 / host created at: `2026-12-02T11:29:41.135869+08:00`。
- [launch-receipt.json](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/launch-receipt.json)保存从真实/proc读回的argv、cwd、运行相关env、父子PID与开始时间；host.log首行时间为`11:29:44.657`。 / The receipt records actual /proc command, working directory, relevant environment, parent/child PIDs and start times; the first host-log entry is at11:29:44.657.

主审提供的11:31:40启动快照为`task_d20fa877beb641f6`执行中、1份revision，`pour_r05.process_features`与`prepare_process_features`记录succeeded；源video/feedback均为0。随后从/proc确认真实worker108549的父PID为host108116，argv为`/home/yanxu/miniconda3/envs/labutopia/bin/python -m isaacsim_lab.worker`，已补入launch回执。

The lead's11:31:40 launch snapshot records task_d20fa877beb641f6 executing with one revision, successful process-feature records and no source videos or feedback yet. The actual worker108549 is confirmed as a child of host108116 and its command is retained in the launch receipt.

本轮由085543 run复制17项固定输入，除本run路径替换外内容逐字相同，保留15cm world−X、无Y偏移、棒架杯后布局与全部物理/运动/相机/工艺参数。[preparation-checks.json](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/preparation-checks.json)记录profile/command/USD引用读回和六个既有Python脚本编译通过；实际postprocess helpers为四项，本地依赖measure_phase_motion.py已复制。metadata从运行输入keys重建，旧任务状态、PID、结果、memory/sessions/artifacts/DB均未复制。

The17 fixed inputs match the earlier run after run-local path substitution, retaining the approved15cm layout and every physics, motion, camera and process parameter. Static preparation checks cover paths and compilation of all six existing scripts. The four existing postprocessors and their local dependency are included. Fresh metadata retains inputs and excludes earlier execution state.

本轮source为分支`feature/planning-loop`的HEAD `325c750645fa41eca1d1206e4931c190ea0b1c1a`加[source-changes.diff](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/source-changes.diff)中的三source/三tests工作树差异。11:32读回时launcher与host均存活，metadata投影更新为`running`。当前只记录已启动事实，九阶段成功、原slot归架、release/retreat、最终empty及完整视频结果均为**pending**；真实终态由主审监控并提供后补录。报告置顶的085543 `failed/holding`保持为该旧run的终态。

This run uses HEAD325c7506 plus the scoped three-source/three-test working diff. Both launcher and host are live at the11:32 readback and the metadata projection is running. Complete motion, original-slot return, release/retreat, final empty possession and full-video outcomes remain pending until the lead supplies the terminal evidence. The failed/held result at the top remains the terminal result of the085543 run.

### 本run新观测布局确认 / Layout confirmed from this run's fresh observation

![112835 run新全局观测：棒架仍在杯后 / Fresh global view with rack behind the beaker](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/artifacts/labutopia/rgb/97e6472c8b524b9983f268954e9ff95c.png)

主审已通过view_image实际展示并检查本run于11:30取得的这张全局RGB，确认棒架仍在杯后，15cm布局保持。 / The lead displayed and inspected this run's11:30 global RGB with view_image, confirming the rack remains behind the beaker and the approved15cm layout is retained.

## 20. 独立stir语义误判修复与离线验收 / Standalone-stir semantics fix and offline acceptance

**实作与离线验证完成，动态rod待回执。 / Implementation and offline validation complete; dynamic rod evidence pending.**

父审定位到generic workflow的QuerySemanticPlanBuilder._validate_mixture_sequence：其原判定把描述包含stir或搅拌的单棒请求当作multi-reagent mixture，要求至少两个pour子任务，导致玻璃棒独立调试必须重跑R05/R03。修复在该方法最前端只允许一个明确边界：len(specs)==1、唯一operation为stir且task_description.casefold()不含mix、mixture、混合；其余原序列判定与错误检查逐字保留。繁中攪拌原来已绕过旧关键词判定，本次将三种描述纳入同一真builder回归。

The generic workflow validator previously classified English stir and simplified-Chinese stirring descriptions as multi-reagent mixtures, imposing two pours on standalone rod requests. The repair adds only the specified one-stir/no-explicit-mixture exception. All later checks remain verbatim; traditional Chinese already passed and is now covered alongside the other descriptions.

| 文件 / File | 精确范围 / Exact range | 修改 / Change |
|---|---|---|
| [semantic_task_creation.py](../../examples/forge-skills/pick-place-workflow/src/pick_place_workflow/semantic_task_creation.py) | L133–L144 | docstring与六行窄例外 / Docstring and narrow exception |
| [test_semantic_task_creation.py](../../examples/forge-skills/pick-place-workflow/tests/test_semantic_task_creation.py) | L203–L276 | 12项同步/异步真builder用例 / Twelve true-builder cases |
| [labutopia-glass-rod-stir-task.txt](../../examples/forge-adapters/isaacsim_lab/configs/labutopia-glass-rod-stir-task.txt) | L1–L55 | 新单棒semantic任务入口 / New standalone semantic-task entry |

关键source Diff如下；原mixture_requested及其后全部代码未改。 / Key diff follows; the existing mixture predicate and all subsequent checks remain unchanged.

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
```

新增测试实际调用同步/异步build并沿现有_mixture_query可替换端口完成observe、understand、grasp.propose、capabilities。英/简/繁单stir生成原五个准备/动作节点加verify；唯一Action的operation=stir，Query绑定source/destination、candidate/observation、参数及semantic_intent保持。显式MiX、MiXtUrE、混合搭配single stir在两种builder中均拒绝；原五项invalid-mixture检查保留。测试没有用手造SubtaskSpec或直接调用private validator代替真正build。

The new tests exercise real sync/async builders through the existing replaceable Query port. They inspect the six-node graph, sole stir Action, measured bindings, parameters and intent, retain explicit-mixture rejection and preserve all existing invalid-mixture cases.

| 证据 / Evidence | 实际终态 / Actual terminal output | 准确解释 / Interpretation |
|---|---|---|
| 原码首轮，工具session80821 / First original-source run | exit1; 6 failed, 6 passed, 22 deselected in3.94s | 4项是英/简同步异步的两次pour误判；2项是新测试把destination前缀误写entity:// / Four real failures and two incorrect test assertions |
| 只纠正断言、production仍为原码，session13337 / Corrected assertion, unchanged production | exit1; 4 failed, 8 passed, 22 deselected in3.52s | destination://既有投影保持；英/简四项稳定复现，繁中与explicit-mixture拒绝通过 / Four reproducible failures; traditional Chinese and rejection cases pass |
| 修复后三个相关文件，session33081 / Post-fix related suite | exit0; 98 passed in5.40s | 只执行一次；包括agent planning和subtask operation参数合同 / One run including planning and operation-parameter contracts |

原码复现命令 / Original-source reproduction command:

```bash
env PYTHONPATH=.:examples/forge-skills/pick-place-workflow/src .venv/bin/python -m pytest examples/forge-skills/pick-place-workflow/tests/test_semantic_task_creation.py -k standalone_stir -q --tb=short
```

修复后实际命令 / Actual post-fix command:

```bash
env PYTHONPATH=.:examples/forge-skills/pick-place-workflow/src .venv/bin/python -m pytest examples/forge-skills/pick-place-workflow/tests/test_semantic_task_creation.py examples/forge-skills/pick-place-workflow/tests/test_agent_planning.py examples/forge-skills/pick-place-workflow/tests/test_subtask_executor.py -q
# 98 passed in 5.40s; exit 0
```

新任务description为“单独抓取GLASS_ROD，在BEAKER搅拌后返回原架位”，只有stir_glass_rod且depends_on=[]。与原三任务入口的stir JSON比较，除移除pour_r03依赖外，sensor/labels/工艺参数/semantic_intent完全一致；沿既有AgentLoop/Coordinator/Runtime执行fresh证据链、acquire/stir/place、原架位归还、松夹后撤及最终empty，双视角录像video_overlay=false。任务组合语义仍归generic builder；几何/实测抽棒归Isaac Adapter，持有/取消/结算/恢复归原owner。15cm布局及所有安全阈值保持。

The new entry contains only the original stir request with its bottle dependency removed. It retains fresh evidence, existing ownership and execution paths, original-slot return, release/retreat, empty possession and dual-view recording without overlays. Geometry, layout and safety settings are unchanged.

父审已完整阅读本次source/test/task Diff，报告无Blocker/Major。795 passed/3 skipped是先前Isaac Adapter抽棒source的离线证据；98 passed是本次generic语义修改的no-motion证据。两组测试分别覆盖其source范围，动态rod抓持、抽离、搅拌和归架由实际执行回执验收。112835在这次generic修改前已创建完整三子任务，本次新单棒入口尚未原生执行。

The lead reviewed the complete source/test/task diff and reports no Blocker or Major findings. The earlier795/3 result covers the Isaac Adapter extraction source;98 passes cover this generic no-motion change. Dynamic rod acceptance requires execution receipts. Run112835 created its full task before the generic change; the new standalone entry has not been executed natively.

## 21. 12:07:40只读运行快照 / Read-only runtime snapshot at12:07:40

观察时间为2026-12-02T12:07:40.734384+08:00。通过SQLite mode=ro读取本run的[任务DB](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/.paos/agent_tasks/tasks.sqlite3)：仅一项task_d20fa877beb641f6，status=executing，terminal_at=null，6份revision。按实际record_id去重后只有pour_r05与pour_r03两个Action记录。

At the stated Asia/Shanghai timestamp, a read-only SQLite query finds one task in this run: task_d20fa877beb641f6, executing without a terminal timestamp, with six revisions and two distinct Action records.

| 子任务 / Subtask | DB与真实回执 / Database and receipts | 本快照结论 / Snapshot conclusion |
|---|---|---|
| pour_r05 | record tool_5ec92d3843d3496b succeeded；response succeeded；subtask_result.status=completed、possession_state=empty；12:01:23.298526+08:00更新 / Completed response with empty possession | acquire/process/place三phase的receipt及闭合feedback均succeeded / All three phase receipts and closed feedback succeed |
| pour_r03 | 父审先前确认accepted；本次record tool_2d80ac67bfe34ffa与response均pending，更新时间12:07:40.238897+08:00，尚无subtask_result终态或phase回执 / Previously admitted; current record and response pending | 当前执行中，成功及归位pending / Execution ongoing; success and return pending |
| stir_glass_rod | 尚无该node的Action记录；当前三份闭合feedback全部属于R05 / No rod Action; all three closed feedback files belong to R05 | rod动态尚未实测，acquire/stir/place及最终empty待实际回执 / Dynamic rod phases and final empty state pending |

R05的三份真实闭合feedback分别为[acquire](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/artifacts/labutopia/phase-feedback/6ef030b6b66f48f69d7743e41504cbac.json)、[pour](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/artifacts/labutopia/phase-feedback/5274e750d4e64ca29419ec5262f59f78.json)、[place](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/artifacts/labutopia/phase-feedback/737ace9da01140fd985968a16a5b731c.json)。均以闭合尾部status=succeeded核对；pour的process_completed=true。照片只用于布局确认，视频文件存在本身不构成动作成功证据。本次仅记录该时间点的DB/receipt/closed-feedback事实，任务终态由父审后续实际回执补录。

All three linked R05 feedback files have closed succeeded tails and the pour reports process_completed=true. Images establish layout and file existence alone does not establish motion success. This snapshot records the stated database and closed-receipt facts; the lead will provide actual terminal evidence later.

## 22. 实作提交与推送回执 / Implementation commit and push receipt

父审已完成实现版本的实际提交与推送。下表的commit元数据已由本地git show核对；push终态与远端核对是父审实际工具回执，本次直接引用。

The lead committed and pushed the implementation. Local git show confirmed the commit metadata; the push terminal result and remote comparison below come from the lead’s actual tool receipts.

| 项目 / Item | 真实回执 / Actual receipt |
|---|---|
| Commit | f5eec1dc984e4280dd6d5ffdb5813c3d2f5b665c |
| Message | v18.3.4: [policy] 修复玻璃棒实测抽离并支持独立搅拌任务 |
| Commit time | 2026-12-02T12:12:09+08:00（Asia/Shanghai） |
| Branch / Remote | feature/planning-loop → origin/feature/planning-loop |
| Push | 父审实际工具session 81000，terminal exit 0 / Lead’s actual tool session 81000, terminal exit 0 |
| Remote comparison | 父审于2026-12-02 12:12:51（Asia/Shanghai）实际执行git ls-remote，远端分支与HEAD均为上述完整commit / The lead’s actual remote comparison returned this same full commit for the remote branch and HEAD |

此回执确认实现版本及离线验证记录已推送。父审本次交接时，原生112835仍为executing；动态玻璃棒抓持、抽离、搅拌、归架和完整实验成功继续等待实际终态回执。该run在325c750645fa41eca1d1206e4931c190ea0b1c1a加保存的working diff上启动，原run/source provenance保持该事实。

This receipt confirms publication of the implementation and offline-validation records. At this handoff the lead reports native run112835 still executing, with dynamic rod and complete-experiment acceptance pending terminal receipts. The run was launched from325c750645fa41eca1d1206e4931c190ea0b1c1a plus its saved working diff; its original run/source provenance remains unchanged.

## 23. 112835真实失败终态与后处理 / Run112835 actual failure and post-processing

### 23.1 任务、进程与原始证据 / Task, processes and source evidence

本次run为v18.3.4-r05-r03-stir-aligned-15cm-112835，唯一任务task_d20fa877beb641f6。原[acceptance](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/acceptance.json)与只读DB记录逐字段一致；[提取终态](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/terminal-summary.json)记录task_status=failed、task_complete=false，terminal_at=2026-12-02T04:31:48.661936Z，即Asia/Shanghai的2026-12-02 12:31:48.661936+08:00。11份revision、三个Action各执行一次、故障注入0次；controller记录replans=0，按revision标志计算的initial以外预算计数为1，两种原始口径分别保留。

The sole task failed at the exact persisted task timestamp above. Read-only extraction matches the acceptance task record. The run has11 revisions, one Action per subtask and no injected fault. Controller replans and the separately counted revision-budget flags retain their original meanings.

[launch receipt](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/launch-receipt.json)保存父审真实launcher session43685的exit1：2026-12-02 12:32:37+08:00为父审查得终态的observed_at，未记录精确process ended_at。2026-12-02T12:35:00.409386+08:00实际/proc核对launcher108115、host108116、worker108549均不存在。原started_at、启动argv、source Git commit325c750645fa41eca1d1206e4931c190ea0b1c1a及保存的working diff保持。

The launch receipt attributes the actual exit1 to the lead’s completed tool session. Its observed_at is a check time, not an invented exact process-end timestamp. A later /proc inspection finds all three original PIDs absent; launch identity and source provenance remain unchanged.

### 23.2 七阶段结果与实际运动 / Seven phase outcomes and measured motion

[phase evidence](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/phase-evidence.json)保留七份真实闭合feedback及录像引用；[动作摘要](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/lineage-action-summary.json)中R05/R03均completed/empty，rod为failed/acquire/holding。全部七项的receipt与闭合tail状态一致。

| # | 对象 / Entity | Phase | Receipt / tail | Phase后持有 / Possession | 实测时长 / s | TCP路径 / m |
|---|---|---|---|---|---:|---:|
| 1 | R05 | acquire | succeeded / succeeded | holding | 21.183334438 | 0.741297144 |
| 2 | R05 | process | succeeded / succeeded | holding | 57.083336310 | 1.099368228 |
| 3 | R05 | place | succeeded / succeeded | empty | 16.583334198 | 0.560795633 |
| 4 | R03 | acquire | succeeded / succeeded | holding | 22.250001160 | 0.883384472 |
| 5 | R03 | process | succeeded / succeeded | holding | 32.183335012 | 0.961173148 |
| 6 | R03 | place | succeeded / succeeded | empty | 12.633333992 | 0.381113037 |
| 7 | GLASS_ROD | acquire | failed / failed | holding | 21.233334441 | 0.508251713 |

两瓶pour的process_completed均true，qualified_tilt_hold分别2.716666808s与2.750000143s。R05/R03 place的return_error分别0.000199838779m与0.000069636983m，并各自empty。无液体量或混合质量测量。

Both pour feedbacks meet their mechanical process criterion, and both place receipts end empty. These are no-liquid mechanical observations, with no liquid-volume or mixing-quality measurement.

[rod闭合feedback](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/artifacts/labutopia/phase-feedback/089260d9d5a14bf090f3f50259728502.json)明确failure_code=payload_collision，碰撞对象为/World/TubeRack/Model/test_tube_rack/group_07/_______1943；returned_to_safe_pose=false、observation_ready=false、possession_state=holding。没有rod process或place的执行回执。

The rod acquisition fails against the named rack element and retains the rod. No stir process or rod-place receipt exists; the run does not complete stirring or rod return.

[measure结果](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/phase-motion-measurements.json)按递增timestamp去除重复bookkeeping：rod acquire共1277原始样本、1275递增样本、21.233334441s；其中lift阶段308个递增样本全部grasp_valid/contact_load_valid=true，attachment_peak_m=0.002979789022。lift阶段object Z由0.8434266448020933m到0.887848377227783m，阶段首末ΔZ=0.0444217324256897m（44.421732426mm）。这与feedback的return_error_m=0.04457760204009917是不同指标和边界；return_error不作为纯Z抬升量。rod acquire整体TCP路径0.508251713m，最大实测关节速度0.270037637rad/s、加速度0.385808904rad/s²。

Motion measurements use the first sample of each increasing timestamp. The lift-stage Z difference is44.421732426mm between its stated first/last object poses, distinct from the44.577602040mm return-error metric. All308 retained lift samples report grasp/contact validity, with a2.979789mm peak attachment error. These recorded values describe the failed attempt, not successful extraction.

### 23.3 实际后处理命令与回执 / Actual post-processing commands and receipts

四脚本按以下顺序真实执行；完整argv、Asia/Shanghai起迄、elapsed、exit和各自stdout/stderr文件均保存在[postprocessing receipts](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/postprocessing-receipts.json)。外层实际工具session60537最终exit0；仅设置PYTHONDONTWRITEBYTECODE=1，不启动仿真。

```bash
.venv/bin/python out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/extract_terminal_evidence.py
.venv/bin/python out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/measure_phase_motion.py --source out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835 --output out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/phase-motion-measurements.json
.venv/bin/python out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/analyze_stir_feedback.py
.venv/bin/python out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/compile_live_video.py
```

| 顺序 / Order | Script | 2026-12-02开始 / Start +08:00 | 结束 / End +08:00 | Exit |
|---|---|---|---|---:|
| 1 | extract_terminal_evidence.py | 12:35:37.893234 | 12:35:37.958294 | 0 |
| 2 | measure_phase_motion.py | 12:35:37.958585 | 12:35:42.471524 | 0 |
| 3 | analyze_stir_feedback.py | 12:35:42.471832 | 12:35:42.985752 | 0 |
| 4 | compile_live_video.py | 12:35:42.986042 | 12:38:04.468657 | 0 |

[stir analysis](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/stir-analysis.json)实际输出status=pending、stir_phases=0、issues=["No closed stir process phase was available"]。这是无stir过程回馈的分析结果；任务本身已终态failed，不是仍执行中。未改变原feedback/DB/acceptance、run输入、source snapshot或运行安全设置，未重跑pytest。

The stir analyzer exits0 while reporting zero closed stir-process phases. Its pending analysis status means there is no stir feedback to evaluate; it does not change the task’s failed terminal status. Original evidence and runtime inputs are preserved.

### 23.4 最终双视角录像与证据边界 / Final dual-view video and evidence boundary

- [112835失败run双视角动作合辑](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/R05_R03_倾倒搅拌归架_全局与腕部.mp4)
- [首帧 / First frame](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/live-first-frame.png)；[末帧 / Last frame](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/live-last-frame.png)
- [视频manifest](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/live-video-manifest.json)；[完整解码log](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/live-video-full-decode.log)

合辑保留本任务全部7段真实phase录像，10996帧、183.266666667s、2560×960、60fps、H.264/yuv420p，无新增字幕、说明卡、片头片尾或额外帧，腕部方向保持。manifest记录packet_count=expected_frames=10996、PTS最大误差3.333333467026023e-7s、完整解码exit0、validation=passed。父审已目视末帧：全局＋腕部双视角，杆仍被夹持且位于架孔中，与failed/holding一致；本执行器也读取了首末图，未据静帧推断完整运动成功。

The compilation preserves all seven recorded clips in receipt order. Frame count, packet timing and full decoding pass. The lead’s last-frame review shows the rod still held at the rack, consistent with the terminal receipts. Video encoding success is separate from experiment success.

先前795 passed/3 skipped是Isaac Adapter旧修复范围的离线证据，本次98 passed是generic单棒语义修复的no-motion证据；两者均不证明本run动态rod成功。实现commit f5eec1dc已推送，但该run仍以原启动source/working diff为准。本节收尾真实失败，不宣称搅拌、归架或完整实验完成；后续抽离修正由父审另立版本审查，本批不启动新native或commit/push。

The795/3 and98 results remain scoped offline evidence. The pushed implementation commit does not rewrite this run’s original source provenance. This section closes the actual failed experiment; the lead owns any separately reviewed follow-up implementation and launch.

## 24. v18.3.5单棒抽离修复与唯一原生启动 / Single-rod extraction correction and unique native launch

### 24.1 已观察故障与本次修复范围 / Observed failure and correction scope

上一轮112835的rod lift记录2.979789mm夹内关系峰值漂移，随后与rack碰撞；308个递增lift样本仍报告grasp_valid/contact_load_valid=true。此次修复针对该实际几何问题：已资格的世界棒尖/轴路径保持，lift每条命令前读取fresh夹内关系，超过现有2mm位置或0.02rad轴误差时，重新资格并计时剩余抽离命令。新命令、末目标与参考关系仅在资格及计时都成功后替换，保留原顺序、hold和失败处理。

The previous failed lift records a2.979789mm attachment drift while retained samples still report valid grasp and contact. The correction preserves the qualified world tip/axis path and uses the fresh attachment before each lift command. At the existing tolerances it requalifies and retimes only the remaining commands, replacing them only after both operations succeed.

实现仅在Isaac Adapter：phase_motion.py新增46行，私有helper L3073–L3087、参考关系L3162、执行中纠偏L3325–L3353；test_phase_motion.py新增161行，导入L28、真实execute漂移fixture L5610–L5673、行为与失败测试L5675–L5767。原非轴向路径、2mm/0.02rad容差、碰撞、接触与取消处理保留。generic任务语义、Provider seam及Runtime/Coordinator的生命周期、取消、恢复与结算归属不变；主审已报告source review无Blocker/Major。

The source change belongs to Adapter geometry and execution. Generic semantics, provider boundaries and lifecycle ownership remain unchanged. Tests exercise the real execution fixture, measured slip, unchanged feature endpoints/holds, below-tolerance behavior, rejected qualification/timing, cancellation and lost contact. The lead reports no Blocker or Major source-review findings.

### 24.2 离线验证与来源修正 / Offline validation and corrected attribution

| 验证 / Validation | 实际来源 / Actual source | 结果 / Result |
|---|---|---|
| 定向执行测试 / Focused execution | extraction_executor实际session69091原终态 / Executor's original terminal receipt | exit0；14 passed、353 deselected in5.31s |
| 首轮全Adapter / First full Adapter suite | extraction_executor实际session15443；两次恢复均Unknown process id / Both recovery attempts lost the terminal receipt | exit/result均unknown；不投影为running或passed / Outcome remains unknown |
| 必要重跑 / Necessary replacement run | 实际session8987；保存的subprocess receipt与pytest log / Actual terminal receipt and persisted output | exit0；802 passed、3 skipped in128.94s |

重跑真实起迄为2026-12-02T12:59:05.967145+08:00至13:01:15.932125+08:00、pytest PID212805。完整argv、PYTHONPATH、起迄和exit保存于[adapter-tests-receipt.json](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-124635/adapter-tests-receipt.json)，[adapter-tests.log](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-124635/adapter-tests.log)末行为实际802/3结果。未重放已完成工具session，也未从进程缺席或cache推断测试成功。

The persisted receipt and pytest summary establish the replacement run's successful offline result and exact timing. The unrecoverable first attempt stays unknown, and the focused test is attributed to its actual executor.

```bash
env PYTHONPATH=.:examples/forge-adapters/isaacsim_lab/src:examples/forge-skills/pick-place-workflow/src:examples/forge-adapters/robotwin20/src .venv/bin/python -m pytest examples/forge-adapters/isaacsim_lab/tests -q
```

### 24.3 单棒任务、场景与source来源 / Standalone task, scene and source provenance

新run为[v18.3.5-glass-rod-stir-15cm-124635](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-124635/metadata.json)，仅请求stir_glass_rod且depends_on=[]：抓取GLASS_ROD，在BEAKER按radius_m=0.009、depth_m=0.04、turns=2.0、duration_s=4.0、direction=ccw搅拌，再归原架位、松夹后撤并以empty结束。不创建瓶子倾倒子任务。17份准备输入沿用已审阅配置；rack与rod仅沿世界−X共移15cm，不左右移动，物理、相机、碰撞、接触及运动设置保持。

The new task requests only rod acquisition, the specified stir and original-slot return with release/retreat and final empty possession. It preserves the reviewed15cm layout and runtime settings. No bottle-pour subtask is requested.

[source-changes.diff](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-124635/source-changes.diff)记录真实HEAD f5eec1dc984e4280dd6d5ffdb5813c3d2f5b665c加上述两文件working-tree diff，共247行、14,107bytes。v18.3.5实现此时尚未提交；该HEAD不能表述为已提交的v18.3.5实现。原112835仍保留其325c750645fa41eca1d1206e4931c190ea0b1c1a加原working diff，不用本次source重写历史run。

Source provenance is the actual repository HEAD plus the saved scoped working diff, not a committed18.3.5 implementation. The prior run retains its own original launch provenance.

### 24.4 唯一原生启动实录 / Unique native-launch record

主审实际工具session28549于2026-12-02T13:06:49.928162+08:00启动下列argv，普通subprocess wrapper将真实launcher进程状态持续保存在[launch-receipt.json](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-124635/launch-receipt.json)。本执行器只读该回执，没有重写或另行启动。

```bash
/home/yanxu/PhyAgentOS-forge/.venv/bin/python -u /home/yanxu/PhyAgentOS-forge/out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-124635/launch.py
```

| 2026-12-02T13:08:35.518593+08:00快照 / Snapshot | 实际值 / Observed value |
|---|---|
| launch receipt | status=running；ended_at=null；exit_code=null |
| launcher | PID221271存在；argv指向本run的launch.py / Present, with this run's launch argv |
| host | launcher直接子进程PID221272存在；本run的host_with_replay_timeout.py / Present direct child with this run's host argv |
| worker | 本次launcher父子树快照尚未列出worker / No worker appears in this process-tree snapshot |
| 原生终态与后处理 / Native terminal and post-processing | 本run尚无acceptance.json、terminal-summary.json、postprocessing-receipts.json或最终合辑 / These output files are absent at this snapshot |

metadata根status=prepared为启动前准备记录；本节运行状态来自实际launch receipt及带时间的/proc快照。当前只确认原生启动，acquire/process/place、实际搅拌指标、归架松夹后撤与最终empty均待真实回执；无液体量或混合质量结论。主审继续管理该唯一进程及其终态，后处理尚未执行。

The metadata root retains its preparation snapshot. This section's live state comes from the actual launch receipt and timed process inspection. Dynamic phase completion, stir measurements, return/release/retreat and final empty possession remain pending actual receipts. The lead owns the existing process and terminal follow-up; post-processing has not run.

## 25. RUN5未知中断与RUN6 detached续开 / Unknown RUN5 interruption and detached RUN6 continuation

### 25.1 124635中断事实与未知边界 / Interruption facts and unknown outcome

主审于2026-12-02约13:11实际write_stdin session28549取得工具terminal exit143，没有wrapper final输出；13:11:44与13:13:13两次实际检查确认launcher221271、host221272及native均不存在，nvidia也无native。原[launch-receipt.json](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-124635/launch-receipt.json)仍为running、ended_at/exit_code=null，保持原文；该wrapper未落盘child终态，工具exit143没有写成launcher或任务的exit。

The lead obtained the actual tool session's exit143 and twice observed the native processes gone. The interrupted wrapper did not save a child terminal result, so the original receipt remains intact with null terminal fields. The tool-session exit is separate from an unknown launcher or task outcome.

另存的[launch-interruption-observation.json](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-124635/launch-interruption-observation.json)保存这些来源明确的事实，以及无acceptance、phase-feedback和terminal-summary的证据快照。主审报告最后phase-video mtime为13:11:19.588546+08:00，距launch约270秒；这只是时间现象，未确定中断原因。没有任务终态或持有回执，故interruption_cause、native_task_outcome与possession_state均unknown；不把该次中断解释为source动作失败、完成或holding。

The separate observation record preserves the known interruption and missing terminal evidence. The last reported video timestamp is approximately270 seconds after launch, but the cause remains unknown. No task or possession conclusion is inferred.

### 25.2 131518新目录与保留证据 / Fresh directory and retained validation evidence

新run为[v18.3.5-glass-rod-stir-15cm-131518](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/metadata.json)。准备时仅从RUN5复制同17份输入、metadata和source-changes.diff，另增[supervisor.py](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/supervisor.py)，恰20文件。command/profile/station只替换本地路径与scene revision为labutopia-tabletop-stir-15cm-v18-3-5-rod-131518，其他14输入byte相同；metadata移除旧host/attempt/start，重建新身份。未复制旧DB、状态、录像、acceptance或launch事实。

The fresh directory starts with the same inputs and scoped source snapshot, plus a local supervisor. Only local references and scene identity change. Previous runtime state and execution outputs are not copied.

单棒任务、原参数、世界−X15cm布局及物理/相机/碰撞/接触/运动设置保持。focused session69091的14 passed/353 deselected与全套重跑session8987的802 passed/3 skipped结果沿用，persisted receipt/log继续指向RUN5；没有重跑这两组测试。source仍为实际HEAD f5eec1dc加保存的working diff，本次目录重开不产生新的实现提交或动态成功证据。

The reviewed task, scene and settings remain unchanged. Existing focused and full-suite results retain their original sessions and RUN5 receipt paths, without test reruns. A fresh directory is not a new implementation commit or dynamic-success result.

### 25.3 主审唯一detached启动与真实快照 / Unique detached launch and actual snapshot

主审实际exec chunk24ab34返回exit0，仅证明detached启动命令返回；其记录的观察时间为2026-12-02T13:17:35.827081+08:00、supervisor PID232296，调用使用start_new_session=True及stdin/stdout/stderr=DEVNULL。本执行器没有执行该原生启动。supervisor通过普通subprocess.Popen运行本地launch.py，合并child stdout/stderr到[supervisor.log](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/supervisor.log)，将真实child状态写入[launch-receipt.json](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/launch-receipt.json)。现有launch/host仍保有AgentLoop/Runtime/Coordinator生命周期归属。

The lead alone detached the supervisor and returned immediately. Its spawn command's exit0 does not establish native completion. The ordinary supervisor records the local launcher's output and actual return code while the existing runtime retains execution ownership.

```bash
/home/yanxu/PhyAgentOS-forge/.venv/bin/python -u /home/yanxu/PhyAgentOS-forge/out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/supervisor.py
# supervisor actual child argv:
/home/yanxu/PhyAgentOS-forge/.venv/bin/python -u /home/yanxu/PhyAgentOS-forge/out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/launch.py
```

2026-12-02T13:19:23.598949+08:00只读回执与/proc快照如下；本执行器未覆盖该receipt。

| 项目 / Item | 真实值 / Actual value |
|---|---|
| supervisor | PID232296；supervisor_started_at=13:17:35.855568+08:00 |
| launcher | PID232329；started_at=13:17:35.856180+08:00 |
| host | PID232345；metadata started_at=13:17:35.875381+08:00、creation_attempt=1 |
| /proc父子关系 / Process tree | 232296→232329→232345均存在，session_id均232296 / All present in the detached session |
| launch receipt | status=running；ended_at=null；exit_code=null |
| 当前产物 / Current outputs | 尚无acceptance、terminal-summary、postprocessing-receipts或最终合辑 / Absent at this snapshot |

supervisor另经临时目录假launcher做无native冒烟：child实际exit7，receipt记录exited/7、实际PID及起迄，stdout/stderr均已捕获。真实RUN6仍待acquire/process/place、工艺测量、归架松夹后撤和最终empty的实际回执；本批没有执行后处理。主审继续管理唯一detached运行，稍后按其真实终态更新。

An isolated dummy launcher verifies supervisor recording of an actual nonzero exit and both output streams without simulation. Real RUN6 phase completion, measurements, return/release/retreat and final empty possession await actual receipts. Post-processing has not run in this batch.

## 26. RUN6 单棒抓取与离架失败 / RUN6 standalone rod extraction failure

2026-12-02 13:25:51（上海时间），任务 `task_9b38c7439e5e4eda` 结算为 `failed`。唯一动作回执为 `acquire`，碰撞检查在 `lift` 指出玻璃棒与试管架构件 `/World/TubeRack/Model/test_tube_rack/group_07/_______1943` 重叠，记录 `payload_collision`。终态 `holding`，`returned_to_safe_pose=false`、`observation_ready=false`。搅拌和归架阶段均未执行。原生启动器于 13:25:54.174446 退出，返回码 1。[任务结算](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/terminal-summary.json) · [阶段反馈](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/phase-evidence.json) · [启动回执](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/launch-receipt.json)

The task settled as failed during the lift portion of acquisition. The gripper retained the rod, and execution ended before stirring or rack placement. The native launcher returned 1.

| 实测项目 / Recorded quantity | 结果 / Value |
|---|---|
| 抓取阶段反馈时长 / Acquire feedback duration | 44.333 s |
| 关节累计行程 / Cumulative joint travel | 16.461 rad |
| 末端路径长度 / TCP path length | 1.198 m |
| 近停顿区间 / Near-stop intervals | 6 |
| 全局与腕部实际录像 / Global and wrist footage | 1 段，2,661 帧，44.350 s |

[运动实测 / Motion measurements](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/phase-motion-measurements.json) · [双视角录像 / Camera footage](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/GLASS_ROD_抓取搅拌归架_全局与腕部.mp4) · [解码验证 / Decode validation](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/live-video-manifest.json)

首次后处理按提取、测量、搅拌分析、视频合成执行，返回码依次为 1、1、0、0。旧提取器读取了启动回执中缺失的 `host_pid`，导致阶段测量缺少输入。适配实际回执字段后，重新提取、测量、分析均返回 0。搅拌分析记录该运行没有可测量的搅拌阶段。[首次后处理回执](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/postprocessing-receipts.json) · [恢复回执](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/postprocessing-recovery-receipts.json) · [搅拌分析](../../out/labutopia-quality-20261202/v18.3.5-glass-rod-stir-15cm-131518/stir-analysis.json)

Initial extraction and motion measurement failed because the extractor expected a host PID absent from the supervisor receipt. Recovery used the recorded PID fields. The corrected extraction, motion measurement and stir analysis each returned 0. The analysis found no executed stirring phase.

<a id="run-133436"></a>

## 27. 架槽对中后成功离架，持棒准备失败 / Successful extraction followed by held-tool preparation failure

原生零动作重播以 131518 的夹紧姿态对比了两条路线。在实测抓取点扶正的方案被拒绝，以原架槽中心线逐步扶正并抬升的方案通过 447 次检查，获得 17 个 IK 路点并通过计时。该回放的世界步数为零。抽离相关测试通过 21 项，完整 Adapter 测试通过 808 项、跳过 3 项。[重播结果](../../out/labutopia-quality-20261202/v18.3.6-slot-extraction-replay-133332/replay-results.json) · [测试结果](../../out/labutopia-quality-20261202/v18.3.6-slot-extraction-replay-133332/full.log)

A fresh native task then executed the slot-centered path. Acquisition succeeded with the rod held. The second preparation returned `unavailable` with the error `selected process features do not identify one source and one destination`. Task `task_8665dc2ce09d4ad3` settled as failed at 13:48:19 Shanghai time. The gripper retained the rod. No stir or return phase ran. [阶段回执 / Phase receipts](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-133436/subtask-receipts-raw.json) · [终态 / Terminal result](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-133436/terminal-summary.json)

抓取阶段实测 51.800 s，关节累计行程 17.285 rad，TCP 路径长 1.323 m，近停顿区间 8 个。双视角成片覆盖完整抓取，共 3,109 帧、51.817 s。四个后处理命令均返回 0。[运动测量 / Motion measurements](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-133436/phase-motion-measurements.json) · [录像 / Footage](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-133436/GLASS_ROD_抓取搅拌归架_全局与腕部.mp4) · [录像验证 / Validation](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-133436/live-video-manifest.json) · [后处理回执 / Post-processing](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-133436/postprocessing-receipts.json)

<a id="run-140155"></a>

## 28. 持棒准备通过，连续搅拌圈数不足 / Held preparation succeeded and continuous turns fell short

在当前观测中匹配已抓取的物理棒尖后，持棒准备回执为 `available`。原生任务执行抓取、搬运、入杯、圆周和退杯动作。工艺评估返回 `measured_postcondition_failed`，任务 `task_73487616d0144060` 于上海时间 14:29:08 以 `failed` 结算，终态持棒，归架尚未执行。启动器返回 1。[准备与执行回执](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-140155/subtask-receipts-raw.json) · [反馈](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-140155/phase-evidence.json) · [任务终态](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-140155/terminal-summary.json)

The process-stage measurements contain 5,044 increasing-timestamp samples. All 5,044 show valid contact and grasp. The tip radius spans 8.730–9.254 mm and insertion depth spans 39.975–40.028 mm. The evaluator measured a longest continuous directional interval of 0.16526 turns against the two-turn counterclockwise requirement. The longest in-container duration was 6.1167 s. These maxima may occur over different intervals. [工艺测量 / Stir measurements](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-140155/stir-analysis.json)

抓取与工艺阶段分别用时 51.800 s 和 117.150 s，关节累计行程分别为 17.285 rad 和 8.726 rad。全程双视角合辑含两个实际执行片段，共 10,139 帧、168.983 s，完整解码通过。全套 Adapter 测试通过 816 项、跳过 3 项。[运动测量](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-140155/phase-motion-measurements.json) · [录像](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-140155/GLASS_ROD_抓取搅拌归架_全局与腕部.mp4) · [录像验证](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-140155/live-video-manifest.json) · [测试日志](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-140155/adapter-held-refresh-tests.log)

<a id="run-143659"></a>

## 29. 单棒连续搅拌与归架成功 / Standalone stir and rack return succeeded

同一次原生无液体仿真中，任务 `task_c41d085c70ff415d` 的抓取、搅拌和放置回执均为 `succeeded`，持有状态依次为 `holding → holding → empty`。Runtime 和 Controller 在 14:58:21 结算成功，零次重规划。放置阶段记录了松夹与后撤，玻璃棒位置归位误差 0.393601 mm，归位旋转误差 0.004232 rad，完整姿态旋转误差 0.004253 rad；放置回执同时给出 `observation_ready=true` 和 `returned_to_safe_pose=false`。[任务终态](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-143659/terminal-summary.json) · [Controller 结算](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-143659/controller-outcomes-raw.json) · [分阶段反馈](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-143659/phase-evidence.json) · [松夹与后撤记录](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-143659/phase-motion-measurements.json)

The tool tip completed 2.184115 consecutive counterclockwise turns with 5.566667 s of valid in-container motion. The evaluator accepted the two-turn, four-second requirement. All 409 process-stage samples retained contact and grasp. Tip radius was 8.878–9.170 mm and depth was 40.000–40.028 mm. This run measured geometric motion in a scene without liquid. Mixing quality remains unmeasured. [工艺复算 / Process measurements](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-143659/stir-analysis.json)

双视角录像按执行顺序包含抓取、搅拌和归架三段，共 6,146 帧、102.433 s，完整解码通过。三个阶段实测运动时长分别为 51.800 s、39.300 s 和 11.283 s。[完整录像](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-143659/GLASS_ROD_抓取搅拌归架_全局与腕部.mp4) · [视频验证](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-143659/live-video-manifest.json)

原启动器将已成功的任务状态与字符串 `completed` 比较，于 14:58:24 返回 1。第一次后处理于 14:57:55 请求读取尚未生成的 acceptance.json，提取返回 1。终态写入后于 14:59:02 重新执行，四项后处理均返回 0。派生摘要使用同一错误成功字符串，已按任务数据库中实际的 `succeeded` 修正并重新提取。原始回执和修正前摘要均可核对。[启动回执](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-143659/launch-receipt.json) · [首次后处理](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-143659/postprocessing-receipts.json) · [终态后处理](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-143659/postprocessing-receipts-20261202-145902-987876.json) · [修正前摘要](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-143659/terminal-summary-before-status-correction.json)


<a id="run-154622"></a>

## 30. R05、R03 与玻璃棒全流程 / Full-task acceptance

**154622** 于上海时间 2026-12-02 16:15:12 启动。任务 `task_316adeda218d4a74` 在同一无液体 Isaac 场景中依次执行 R05 倾倒并归位、R03 倾倒并归位、玻璃棒入杯搅拌并归架。倾倒目标为 1 rad、保持 2 s。搅拌目标为逆时针 2 圈、4 s、半径 9 mm、深度 40 mm。运行使用已批准的 15 cm 架位与全局、腕部双机位。 / The task runs three ordered operations in one scene. Each bottle returns to its original support. The rod must return to its rack, release and retreat. [运行配置 / Inputs](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-154622/metadata.json) · [启动回执 / Launch](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-154622/launch-receipt.json)

### 30.1 轨迹和抓取恢复 / Motion and grasp recovery

143659 历史成功单棒运行的搅拌工艺包含 46 个关节近停区间，其中入杯独占 20 个、退杯独占 23 个。近停定义为最大关节速度连续至少 3 个控制间隔低于 0.005 rad/s，包含工艺要求的静止保持。v18.3.7 将入杯和退杯的中间路点连成连续路径，按各段开始时实测的夹持关系复核棒尖路径，保留末端稳定时间。每次连续运动的扫掠样点检查工作范围和碰撞。 / The previous stir had repeated low joint speed during insertion and withdrawal. The adapter now traverses their interior knots continuously, requalifies the tip path against the measured grip, and holds at the endpoint. [原关节实测 / Earlier joint measurements](../../out/labutopia-quality-20261202/v18.3.6-glass-rod-stir-15cm-143659/phase-motion-measurements.json) · [实现 / Implementation](../../examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py)

自然发生的抓取阶段 `physical_grasp_lost` 会触发已配置的恢复判断。偏离原支撑位时，机械臂保持当时姿态，采集完整稳定窗口的支撑载荷、指间接触、直立姿态和速度证据。确认空爪并完成可观察位置的后撤后，原失败回执请求 Agent 刷新观测、重新准备。在同一任务内，放置目标仍指向首次抓取前的原支撑位。瓶身侧翻、载荷不足、过期接触、后撤受阻等情况在测试中得到未知或失败结果。 / A secured upright landing can return a failed acquire receipt that requests fresh perception. The next acquisition uses the new observation. Final placement is tied to the first support pose. The native run uses ordinary contact physics. Coverage for a displaced bottle comes from isolated regression tests until a native receipt records one. [恢复测试 / Recovery cases](../../examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py) · [Adapter 套件 / Suite](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-154622/full-adapter-tests.log)

### 30.2 视频覆盖和节拍 / Recording coverage and cadence

导出工具按动作回执顺序保留成功、失败和重试录像。有录像且执行回执中断时，以本次目录原始视频落盘时间插入并标记状态未知。录像清单给出每段的来源、帧区间、缺失和不可读条目。导出逐帧检查显示时间戳并完整解码。对历史 112835 实际记录的检查找回全部 7 段，其中玻璃棒抓取失败的 1,275 帧位于片末。 / The exporter preserves serial attempts and identifies footage lacking a receipt. The historical failed acquire remains the seventh clip in run 112835. [导出工具 / Export utility](../../examples/forge-adapters/isaacsim_lab/scripts/compile_live_video.py) · [历史七段 / Seven earlier clips](../../out/labutopia-quality-20261202/v18.3.4-r05-r03-stir-aligned-15cm-112835/live-video-manifest.json)

历史 143659 单棒片的 6,146 帧在兼容版中全部保留，时长 102.433 s。旧成片为 2560×960 H.264 Level 5.0、37,344,891 字节。兼容版为 1920×720 H.264 Level 4.2、20,916,622 字节，60 fps、完整解码、逐帧显示时间与理想时刻的误差为零。面积平均灰度测量以 160×120 像素分别比较两路相机，搅拌原片的 2,359 帧中，两路均无连续相同画面。 / Both exports contain every recorded frame. The compatible export reduces the byte count by 44.0%. The source stir clip has no adjacent identical images at the measured resolution on either panel. [逐机位测量 / Panel comparison](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-154622/previous-video-cadence.json) · [兼容版校验 / Export validation](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-154622/previous-export-validation.json) · [兼容版 / Review video](../../out/labutopia-elevated-20261125/review-videos/20261202_143659_玻璃棒抓取搅拌归架_成功_流畅播放版.mp4)

### 30.3 当次原生结算 / Native settlement

任务于上海时间 17:18:50 结算为 `failed`。两瓶的抓取、倾倒和放置共六项执行回执为成功，玻璃棒抓取回执为失败。最后执行的动作是抬升。Adapter 在重计时后返回 `execution_bound_reached`，最终持有状态 `holding`，`observation_ready=false`。搅拌和归架没有执行。 / The native task ended holding the glass rod when the retimed lift exceeded its execution-step budget. The six bottle phases succeeded. [任务结算 / Settlement](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-154622/terminal-summary.json) · [原生阶段反馈 / Phase evidence](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-154622/phase-evidence.json)

| 动作 / Operation | 实测 / Measured result |
|---|---|
| R05 倾倒并归位 / Pour and replace | 合格倾角保持 2.716667 s，峰值 0.995682 rad，归位误差 0.200 mm / Qualified tilt hold, maximum tilt and return error |
| R03 倾倒并归位 / Pour and replace | 合格倾角保持 2.750000 s，峰值 1.003102 rad，归位误差 0.070 mm / Qualified tilt hold, maximum tilt and return error |
| 玻璃棒抓取 / Rod acquisition | 运动反馈 16.767 s，抬升阶段 40 个有效时间点，终态持棒 / 16.767 s of motion feedback, 40 increasing-timestamp lift samples, terminal holding |

任务日志记录一次计入预算的证据刷新，Controller 的 `replans=0`。此次记录没有瓶子脱手，也没有落瓶重抓。失败的玻璃棒动作保留在合辑中，从 2:42.017 开始，共 1,007 帧。全片 10,728 帧、178.800 s，7/7 段、60 fps，逐帧 PTS 偏差为零，五步后处理均返回 0。 / One budgeted revision refreshed scene evidence. No physical regrasp occurred. The uncut dual-view export includes the failed rod attempt and passed full decoding. [修订时间线 / Revision history](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-154622/recovery-timeline.json) · [运动实测 / Motion](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-154622/phase-motion-measurements.json) · [录像清单 / Manifest](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-154622/live-video-manifest.json) · [后处理回执 / Postprocessing](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-154622/postprocessing-receipts.json) · [完整实录 / Review video](../../out/labutopia-elevated-20261125/review-videos/20261202_154622_双瓶成功_玻璃棒抬升失败_完整实录.mp4)

<a id="run-172133"></a>

## 31. 持棒抬升重计时与同条件复跑 / Grip-correction retiming and native rerun

154622 在 596 个原抬升控制帧中执行了 40 帧，随后实测棒尖或轴线偏差触发夹持关系修正。先前路径把剩下 556 个已插值控制帧作为新的 IK 目标，再次限速重计时。修复后，抓取抬升的每帧保留下一个几何目标的索引，修正只输入眼前命令和剩余几何路点。新路径继续接受速度、加速度、关节限位、工作空间、碰撞和执行步数检查。 / After 40 lift frames the measured attachment required correction. The adapter now uses the immediate command plus outstanding geometric goals when retiming the lift after a grip adjustment. [反馈与数值复现 / Feedback and arithmetic replay](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-154622/extraction-retiming-replay.json) · [回归测试 / Regression](../../examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py)

| 154622 已归档输入上的 Lula 数值复现 / Lula arithmetic replay | 修复前 / Previous | 修复后 / Revised |
|---|---:|---:|
| IK 目标 / Goals | 556 | 19 |
| 控制帧 / Frames | 16,221 | 628 |
| 重计时时长 / Timed duration | 270.350 s | 10.467 s |
| 段末稳定时间 / Endpoint hold | 0.600 s | 0.600 s |
| 峰值关节速度 / Peak joint speed | 0.09338 rad/s | 0.09124 rad/s |
| 峰值关节加速度 / Peak joint acceleration | 0.54295 rad/s² | 0.44267 rad/s² |

该计算使用保存的物理反馈与路线，不推进模拟器。原生运行 172133 于上海时间 17:39:14 启动，任务编号 `task_ea5afd2021f147a9`，再次从 R05 开始。修复后的全套 Adapter 测试通过 830 项、跳过 3 项，耗时 137.05 s。本次真实碰撞、抓取和工艺结果由本次阶段回执确定。 / The timing comparison uses saved simulation data and does not step physics or measure collisions. The new native run starts the entire three-subtask sequence. [原生运行 / Launch](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-172133/launch-receipt.json) · [测试结果 / Suite](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-172133/full-adapter-tests.log)

### 31.1 既有自然失抓和重新抓取尝试 / Previously recorded grip loss and regrasp attempt

2026-11-25 的 173255 在同一任务 `task_8f67e002d7364db8` 中完成 R05。R03 两次抬升均记录 `physical_grasp_lost`，两次回撤都到达可再次观测的位置。第一次失抓时末次抬升的双指冲量为 0.004484 和 0 N·s，瓶体垂直位移约 0.153 mm。原 Agent 更新观测后发起第二次抓取。终态为失败，Controller 记载重规划 2 次且预算耗尽。 / The first failed lift retained table support. The agent obtained fresh observations and selected a new R03 acquisition. The second lift also lost bilateral contact. [原始任务与结算 / Task](../../out/labutopia-elevated-20261125/v17.10.6-r05-r03-post-reboot-173255/acceptance.json) · [首次失抓 / First receipt](../../out/labutopia-elevated-20261125/v17.10.6-r05-r03-post-reboot-173255/artifacts/labutopia/phase-feedback/5da98a9cf4d24fa0819b387895053087.json) · [第二次失抓 / Second receipt](../../out/labutopia-elevated-20261125/v17.10.6-r05-r03-post-reboot-173255/artifacts/labutopia/phase-feedback/d61b588684fe4cf0932130118527b5d4.json) · [历史完整录像 / Historical video](../../out/labutopia-elevated-20261125/review-videos/173255_R05完成_R03两次失抓均恢复_任务失败_同一AgentLoop.mp4)

173255 使用提交 `2dcf0aaa` 和空的 `implementation.diff`。核对其启动器、命令、运动、物理配置与前次重启前运行，归一化目录路径后均一致，保留 4 mm 压入量和 60 N 驱动设置。运行包装脚本仅延长原生执行请求的通信超时。 / The historical run used the normal native host with a transport-timeout override and the same motion and physics settings as the pre-reboot run. The grip losses are recorded by the simulator's bilateral-contact measurements. [原始运行输入 / Run inputs](../../out/labutopia-elevated-20261125/v17.10.6-r05-r03-post-reboot-173255/metadata.json) · [任务命令 / Command](../../out/labutopia-elevated-20261125/v17.10.6-r05-r03-post-reboot-173255/command.json) · [Host 包装 / Host wrapper](../../out/labutopia-elevated-20261125/v17.10.6-r05-r03-post-reboot-173255/host_with_replay_timeout.py)


### 31.2 172133 原生终态及下一轮输入 / Native settlement and next run inputs

172133 的任务 `task_ea5afd2021f147a9` 于 2026-12-02 18:35:20 上海时间结算为失败。R05 与 R03 的六个动作阶段均成功，合格倾角保持分别为 2.716667 s 与 2.750000 s，归位位置误差分别为 0.200 mm 与 0.070 mm，夹爪最终空载。玻璃棒抓取查询 `tool_73c00d9fe8a144fd` 的显式 `observation_ref` 与当前场景身份不同，返回 `observation identity differs from scene/frame`。该查询没有启动玻璃棒运动。 / Both bottle cycles completed. The agent supplied an observation reference with a transcription error to the rod grasp query, which failed the identity check before motion. [原生终态 / Settlement](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-172133/terminal-summary.json) · [原始调用 / Raw task record](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-172133/task-record-raw.json)

完整录像保留六段、9,721 帧、162.017 s，1920×720、H.264 Level 4.2、60 fps。逐帧 PTS 偏差为 0，整片解码通过，五步后处理返回值均为 0。该轮没有瓶子脱手，记录了一次用于刷新 R03 场景证据的预算内重规划。 / All six recorded clips were exported and validated. The scene-refresh revision and final query rejection are retained in the task events. [完整实录 / Full recording](../../out/labutopia-elevated-20261125/review-videos/20261202_172133_双瓶成功_玻璃棒查询失败未执行_完整实录.mp4) · [导出清单 / Manifest](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-172133/live-video-manifest.json)

下一轮完整输入目录为 `v18.3.7-r05-r03-stir-15cm-204219`。任务指令、运动、物理和机器人配置与 172133 逐字节一致，目录路径和场景版本已更新。准备时运行状态为空，由主会话在修复验证后启动并记录源码版本。 / The next full-run directory contains the same task and physics inputs, its own scene revision and no copied runtime state. [复跑输入 / Prepared run](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219/metadata.json)


### 31.3 观测身份直接绑定与回归 / Observation identity binding and regression

抓取工艺查询的既有参数来源规则现从成功的 `prepare_process_features` 直接前驱回执提取 `observation_ref`、`scene_revision`、`frame_id` 和 `calibration_ref`。此规则同时覆盖倾倒和搅拌，Coordinator 继续负责参数来源检查和节点结算，Provider 继续检查观测与候选身份。显式错误引用会在调用选择时被拒，Agent 可在原节点纠正选择；省略这些字段时系统从回执补齐。 / Existing predecessor-source rules now supply four observation identity fields for pour and stir grasp queries. The Coordinator rejects a conflicting literal before recording an executed Query, and permits a corrected selection on the same node. [实现 / Implementation](../../examples/forge-skills/pick-place-workflow/src/pick_place_workflow/grasp_task_affordance.py) · [回归 / Regression](../../examples/forge-skills/pick-place-workflow/tests/test_grasp_task_affordance.py)

定向回归通过 38 项。完整 workflow 测试在修后通过 728 项、失败 14 项；同进程加载 Git HEAD 原模块的对照通过 726 项、失败同样的 14 项、取消选择 2 个新增用例。两次失败名称完全相同，涉及现有发布 schema 和 manifest 等一致性检查。完整三任务的最终原生结果见第 32 节。 / Focused regression passed 38 cases. The complete workflow suite has 14 existing failures reproduced with the original module, while both new integration cases pass with the revised source. [完整变更与验证命令 / Change and validation command](../../changelog/2026-12.md)

```sh
PYTHONPATH=examples/forge-skills/pick-place-workflow/src .venv/bin/python -m pytest -q examples/forge-skills/pick-place-workflow/tests/test_grasp_task_affordance.py tests/test_planning_source_assembly.py
```


### 31.4 单棒连续运动原生回归 / Native continuous rod regression

单棒运行 204247 的任务 `task_b5d4359ce0464667` 于上海时间 21:00:32 成功结算，抓取、搅拌、归架三个阶段成功，终态空夹，归架误差 0.574 mm。工艺连续有效区间达到 2.196111 圈、5.516667 s。本次未触发持杆滑移后的提取重计时。 / The standalone rod task completed all three native phases and returned the rod to its rack. This run validates continuous insertion and withdrawal under physical simulation. [终态 / Settlement](../../out/labutopia-quality-20261202/v18.3.7-glass-rod-stir-15cm-204247/terminal-summary.json) · [工艺测量 / Process measurements](../../out/labutopia-quality-20261202/v18.3.7-glass-rod-stir-15cm-204247/stir-analysis.json)

| 同口径实测 / Matched measurement | 历史 143659 / Earlier | 本轮 204247 / Current |
|---|---:|---:|
| 入杯时长 / Insertion duration | 10.917 s | 4.017 s |
| 入杯内部短停 / Interior insertion stops | 20 | 0 |
| 退杯时长 / Withdrawal duration | 11.450 s | 2.983 s |
| 退杯内部短停 / Interior withdrawal stops | 22 | 0 |

短停定义为实测最大绝对关节速度低于 0.005 rad/s，连续至少三个时间间隔，排除跨阶段边界与终点稳定。时长用该阶段首末有效时间戳之差。 / The same measurement script counts interior near-stops and stage durations for both runs. [对照数据及计算口径 / Comparison and method](../../out/labutopia-quality-20261202/v18.3.7-glass-rod-stir-15cm-204247/stir-travel-comparison.json)

完整双视角录像已收归既有目录，5,245 帧、87.417 s、60 fps、1920×720、H.264 Level 4.2。PTS 偏差为 0、整片解码通过，五步后处理均返回 0。新的完整三任务 204219 已于上海时间 21:01:43 启动，最终原生结果见第 32 节。 / The complete standalone recording passed cadence and decode checks. The full R05–R03–rod acceptance is running separately. [单棒完整实录 / Rod recording](../../out/labutopia-elevated-20261125/review-videos/20261202_204247_玻璃棒连续入杯退杯_成功_全局与腕部.mp4) · [全任务启动 / Full-task launch](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219/launch-receipt.json)


<a id="full-204219"></a>

## 32. 完整三任务成功 / Complete three-subtask acceptance

204219 的同一任务 `task_db3462dd73444a09` 于 2026-12-02 上海时间 22:09:03 成功结算。R05 倾倒归位、R03 倾倒归位、玻璃棒搅拌归架共九个动作阶段全部成功，最终空夹。两瓶归位位置误差分别为 0.200 mm 和 0.070 mm，玻璃棒归架误差为 0.418 mm。搅拌连续有效区间达到 2.236136 圈、5.866667 s，工艺完成。 / All nine phases completed in one native task and one scene, ending with empty possession. The measured stirring interval meets the requested two turns and four seconds. [原生终态 / Settlement](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219/terminal-summary.json) · [工艺测量 / Stir measurements](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219/stir-analysis.json)

| 同口径实测 / Matched measurement | 历史 143659 / Earlier | 全任务 204219 / Full task |
|---|---:|---:|
| 入杯时长 / Insertion duration | 10.917 s | 3.800 s |
| 入杯内部短停 / Interior insertion stops | 20 | 0 |
| 退杯时长 / Withdrawal duration | 11.450 s | 3.000 s |
| 退杯内部短停 / Interior withdrawal stops | 22 | 0 |

计算使用第 31.4 节相同的实测关节速度、阶段内窗口和时间戳口径。 / The comparison uses the same measured-joint and interior-window definitions as section 31.4. [完整对照及计算口径 / Comparison](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219/stir-travel-comparison.json)

本轮玻璃棒抬升中自然出现三次需要重新资格化的夹持偏移，控制器依次以 628、630、463 帧重新规划剩余几何路线并完成抬升。第一次杆尖偏差 2.091984 mm，与 154622 的原失败输入一致，修复后的轨迹通过原步数限制并实际完成执行。此处为动作内控制器根据实测夹持关系重新规划。 / Three measured grip corrections occurred during the native lift. Each retained fresh attachment evidence and outstanding geometric goals, and the lift completed. [第一次纠偏 / First correction](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219/artifacts/labutopia/readiness/49767170472f4388b9b6b677328e167e.json) · [第二次纠偏 / Second correction](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219/artifacts/labutopia/readiness/9ebb14614955412d8a791fcc8840a247.json) · [第三次纠偏 / Third correction](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219/artifacts/labutopia/readiness/95eee548aae84bee840c569ab4f68a36.json)

Agent 层在 21:33:27 对 R03 旧场景查询作出一次 replan 决策，刷新当前观测后继续。瓶子没有发生落桌重抓，本轮注入故障计数为 0。历史自然失抓重试证据见第 31.1 节。 / The task-level Agent replanned once to refresh scene evidence before R03. This run also provides the separate native held-rod correction evidence above. [重规划事件 / Recovery timeline](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219/recovery-timeline.json)

最终双视角录像保留九段、13,688 帧、228.133 s，1920×720、60 fps、H.264 Level 4.2，PTS 偏差 0，完整解码返回 0，五步后处理均成功。成片已放入之前所有验收录像的同一目录，独立搅拌成功录像和前两轮失败录像均保留。 / The full recording retains every native phase and passed cadence and decode validation. [全流程成功录像 / Full successful recording](../../out/labutopia-elevated-20261125/review-videos/20261202_204219_R05_R03倾倒_玻璃棒搅拌归架_全流程成功.mp4) · [导出清单 / Manifest](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219/live-video-manifest.json) · [后处理回执 / Postprocessing](../../out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219/postprocessing-receipts.json)
