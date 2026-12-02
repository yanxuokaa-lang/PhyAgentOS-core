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

## v18.3.3 (2026-12-01 18:44) - codex

### 双瓶倾倒与玻璃棒搅拌输入准备 / Pour-and-stir input preparation

- [policy] [docs] [完成/准备] patch级：复用现有Agent semantic_subtasks与pour/stir能力，新增版本化`examples/forge-adapters/isaacsim_lab/configs/labutopia-r05-r03-stir-task.txt`，顺序pour_r05→pour_r03→stir_glass_rod，每项完整acquire/process/place，最终玻璃棒归架。R05/R03为reagent_bottle、GLASS_ROD为stir_tool、BEAKER为mixing_vessel；倾倒tilt1rad/hold2s，搅拌radius.009m/depth.04m/turns2/duration4s/directionccw。只用fresh qualified refs与既有恢复，不重放已完成动作或采用legacy cycle语义。 / Reuse existing semantic subtasks and pour/stir capabilities in a versioned task instruction: sequential complete bottle and rod cycles, explicit process parameters, final rod return, fresh qualified references and existing continuation semantics. (local)
- [eval] [exp] [完成/准备] 从165856仅复制11启动/场景配置及3收尾脚本到两个独立时间目录：stir-cycle仅搅拌三阶段，r05-r03-stir为freshscene完整九阶段；路径、指令及录像文件名为本次差异，两个目录均保留每个composite subtask的Action reconciliation预算3600s，phase2700/replans4/provider12次15s与全部physics/motion/camera保持。metadata记录当前HEAD325c750645fa41eca1d1206e4931c190ea0b1c1a、输入来源、随机性/seed/checkpoint适用性及待启动，不复制DB/artifacts/PID/旧测试结论。 / Prepare isolated three- and nine-phase inputs from the prior run, with only new paths, instructions and video filenames; retain the3600s per-composite-subtask Action reconciliation budget, phase and recovery budgets and all physical/camera settings. Record real provenance and unstarted state without copied task state or results. (local)
- [docs] [docs] [完成/准备] 六项架构归属：通用层保留任务依赖/能力语义；Adapter拥有tip/frame/kinematics；替换Provider无需改调用者；freshness仍为新capture至preparation/feedback原有lineage；Runtime独占生命周期/取消/结算/恢复且未知后果不重试；最小泄漏验证复用现有stir与semantic tests，不新增公共契约/控制器/hash/gate。先列精确pytest命令供主审确认，再执行已批准集中验证；JSON/语法/路径差异可先检查。仅准备不启动Isaac、不改外部LabUtopia或生产控制、不提交推送，保留无关RoboTwin改动。 / Preserve the six ownership boundaries and use existing no-motion stir/semantic regressions as the smallest integration evidence. Submit exact pytest commands before execution; prepare inputs only, preserving external assets and unrelated edits, with no native run or publication. (local)

- [docs] [docs] [完成/更正] 经读取agent_host参数help与主审核实，execution-timeout-s不是whole-host总时限；第三子任务无需延长每项预算。撤回准备阶段3600/5400的错误命名，两目录均保留165856的3600s，不新增whole-task超时机制。主审已批准一次既有stir/semantic/guidance定向pytest组合，执行后保存完整命令与日志。 / CLI inspection confirmed a per-subtask reconciliation budget rather than a whole-host deadline. Keep3600s in both inputs; the lead approved one focused existing-test run and its saved command/log. (local)

### 单棒原生运行授权计划 / Authorized native rod-only run plan

- [eval] [exp] [完成/启动] 2026-12-01T18:51:24.563194+08:00主审亲读版本指令、单棒command/profile/metadata与配置diff，并核验26 passed/363 deselected后批准仅启动`v18.3.3-stir-cycle-184942`一次。启动前将新指令“无字幕、标签、说明卡”明确为“无字幕或额外文字叠加、说明卡”，保留场景物体标签；同步command及diff。通过既有launch.py独立Popen写launcher.log/真实PID/上海时间，收集host/worker receipt；单棒原生结果待测，完整九阶段目录不启动。 / The lead reviewed inputs and the26-test focused result and authorized exactly one rod-only native run. Clarify that video forbids added text rather than object labels, preserve all scene content, then launch the existing harness and record actual process/time receipts. The full nine-phase run remains pending rod evidence. (local)

### 搅拌反馈分析与报告准备 / Stir feedback analysis and report preparation

- [eval] [exp] [完成脚本/待闭合分析] 在单棒目录新增只读analyze_stir_feedback.py，--source支持完整任务复用。仅在phase-evidence及闭合stir process反馈可用后，流读紧凑timestamp/stage/joints/工艺tip/contact/grasp字段，调用生产evaluate_stir_feedback重算，与原artifact.measurements逐项比对；报告实测半径/深度范围、分阶段接触/抓取计数、实际连续同向圈数/时长与requested/evaluation_profile。保留失败/缺测，不从计划制造实测、不读正在写的大反馈，不导入Isaac或发动作。 / Prepare a read-only streaming postprocessor for closed stir receipts, recomputing production evaluation from compact measured fields and comparing artifact metrics. Support another source directory, preserve missing/failure states, and perform no simulation or motion. (local)
- [docs] [docs] [完成/报告准备] 新增docs/forge/LABUTOPIA_POUR_STIR_20261201.md，记录既有26项通过、任务参数/归属、两个独立输入与单棒已启动事实，所有原生结果明确pending；补当前版本精确范围/Diff/Latest5，不修改历史报告、生产或运行输入。 / Add the current experiment report with focused-test evidence, ownership, inputs and actual rod-only launch; native outcomes remain pending. Synchronize this version and index while freezing source and running inputs. (local)

### 单棒建任务前拒绝与完整任务启动更正 / Pre-task rod rejection and full-task launch correction

- [eval] [exp] [完成/无动作] 单棒184942于18:52:54在任务创建前被既有_validate_mixture_sequence规则拒绝：stir需两个不同试剂pour后对同一目标容器执行；acceptance.tasks=[]，进程退出、无phasevideo。此前26项过滤测试未覆盖跨请求混合顺序规则，不能把该拒绝称为搅拌能力或物理动作失败。保留原始acceptance/日志，不对空tasks调用terminal extractor。 / The rod-only request was rejected before task creation by the existing two-pour-then-stir mixture policy. No task or motion video exists; the focused26 tests did not cover this cross-request rule. Preserve evidence without presenting it as a native stir failure or extracting a nonexistent task. (local)
- [eval] [exp] [完成/完整任务启动] 主审核对完整输入满足two distinct pours→same BEAKER→stir，决定不扩大修改单棒策略；唯一补跑test_semantic_task_creation.py全文件，pass后启动既有完整v18.3.3-r05-r03-stir-184942目录一次，记录真实launcher/host/worker/时间。保留全部生产、物理、工艺参数与预算；只读分析脚本复制至完整目录并默认分析本目录闭合证据。 / The lead approved the existing complete mixture request, one full semantic-builder test file, then exactly one full-task launch if it passes. Keep production, physics, parameters and budgets unchanged and copy the postprocessor to the actual full-run directory. (local)

### 实际准备、验证与完整运行交接 / Preparation, validation and full-run handoff

- [eval] [exp] [完成/准备] 新目录`out/labutopia-quality-20261201/v18.3.3-stir-cycle-184942`与`v18.3.3-r05-r03-stir-184942`各14输入文件：10字节一致，profile/station仅路径，command仅路径/任务，compile仅文件名；归一后12/14完全一致。JSON/AST与现有SemanticSubtaskRequest验证通过，准备时无旧DB/artifacts；源HEAD`325c750645fa41eca1d1206e4931c190ea0b1c1a`，branch`feature/planning-loop`。全部60/60N、.02/.2m/s、retain4mm与双窗无额外文字保持；资源检查GPU空13545MiB、RAMavailable11Gi、磁盘/home47G、/tmp11G，swap已用14Gi/15Gi，启动前无Isaac/host。 / Prepared isolated input copies and validated syntax, request types and normalized differences while preserving source settings. Saved provenance and observed resources; no old task state was copied. (local)
- [eval] [exp] [完成/离线] 单棒目录`focused-tests-command.txt`/`focused-tests.log`记录已批准agent_host+phase_motion+subtask_executor+cycle_protocol的`-k 'stir or semantic or guidance'`一次组合：26 passed、363 deselected、3.00s。完整目录`semantic-tests-command.txt`/`semantic-tests.log`补test_semantic_task_creation.py全文件：22 passed、4.18s。均用165856既有PYTHONPATH与.venv/bin/python；未重复其他包或改测试/生产。 / The approved focused combination passed26 tests; the later full semantic-builder file passed22. Commands and logs are retained separately; these are no-motion evidence, not native stirring success. (local)
- [eval] [exp] [完成/启动，结果pending] 完整目录18:56:41.871163+08启动，launcher3384075/host3384077/worker3384601，host时间18:56:41.888834；launch-receipt.json已保存实际值供收尾extract；task_id=task_ab15b8c671f4455a，已确认executing。单棒已退出且无动作；本次唯一活动完整run为R05→R03→GLASS_ROD，不再额外启动。 / The complete mixture task launched with recorded process/time receipts; its native outcome remains pending, distinct from the earlier rod-only pre-task rejection. (local)
- [docs] [docs] [完成/交接] 新报告`docs/forge/LABUTOPIA_POUR_STIR_20261201.md` L1–L89记录语义/参数L7–L20、来源/差异L21–L35、架构L36–L46、测试L47–L61、单棒拒绝L62–L69、完整启动/分析pendingL70–L89。原生结果待主审后续反馈，未填成功、未来commit或推送。 / The new report separates configuration, contract evidence, the policy rejection and pending native execution; no future result or publication is invented. (local)

### 文件范围与关键Diff / File ranges and key diff

- [policy] [docs] [新增] `examples/forge-adapters/isaacsim_lab/configs/labutopia-r05-r03-stir-task.txt` L1–L123：完整可复用semantic JSON与执行要求，显式顺序、标签/类别与全部参数、归架及已有恢复边界；视频禁止额外文字叠加，保留场景标签。 / Add a reusable full semantic instruction with explicit order, targets, parameters and return/recovery requirements; physical labels remain visible. (local)
- [eval] [exp] [新增/local] 两目录`command.json` L1–L14，`launch.py` L1–L48及`host_with_replay_timeout.py` L1–L16沿用；`compile_live_video.py` L70仅更新含搅拌文件名，L1–L111其余动态receipt/full-decode/帧数策略保持。单棒/完整metadata当前分别L1–L80/L1–L148，包含准备来源与harness追加实际启动值；普通configuration-changes.diff记录具体差异。 / Reuse launch, phase timeout and dynamic closeout mechanisms; change only input paths/task and video filename and record provenance. (local)
- [eval] [exp] [新增/local] 两目录`analyze_stir_feedback.py` L1–L165：L16–L21紧凑字段，L32–L42闭合header/tail，L45–L69范围与有效计数，L72–L116实际assignment参数/生产评估/逐字段对比，L119–L165默认自身或--source及JSON/Markdown输出。AST通过，未执行，等待闭合phase-evidence；不导入Isaac/不读活动blob/不改变评估规则。 / Prepare a read-only compact streaming analyzer using actual assignment parameters and the unchanged production evaluator. Syntax passes; native feedback analysis remains pending. (local)

```diff
- semantic_subtasks: pour_r05 -> pour_r03
+ semantic_subtasks: pour_r05 -> pour_r03 -> stir_glass_rod
+ stir: radius_m=.009, depth_m=.04, turns=2, duration_s=4, direction=ccw
  execution-timeout-s=3600 (per composite subtask); physics/motion/camera unchanged
- output: R05_R03_场景与轨迹修复_全局与腕部.mp4
+ output: R05_R03_倾倒搅拌归架_全局与腕部.mp4
+ closed stir feedback -> original evaluate_stir_feedback -> measured comparison
```

- [docs] [docs] [完成] 当前v18.3.3准备及启动已执行状态与完整Latest5同步；历史版本原文保留，检查UTF-8/围栏/索引全文与归档一致/git diff --check。本轮未提交推送，生产与运行输入冻结；完整任务pending，后处理只准备未执行。 / Synchronize only this current entry and the full Latest5 index, preserving history and validating text/diff integrity. No commit/push; production and run inputs are frozen and native results remain pending. (local)

### 玻璃棒候选离线可达性诊断计划 / Offline rod-candidate reach diagnosis plan

- [eval] [exp] [完成/离线诊断] 2026-12-01T19:13:28.914440+08:00主审发现当前GLASS_ROD初始抓取world约[.20827134,-.07892287,.79355366]与旧部署base的独立位置IK最小残差约.119871m，需核实真实候选坐标链。仅在完整run新增diagnose_rod_reach.py，读取同capture grasp-predictions/calibration/observed-geometry全部杆候选，沿production provider_from_tcp转换TCP；使用既有独立Lula与旧preview记录基座，先以本run闭合R05 acquire少量样本验证FK残差不拟合，再固定随机seed0/10初值做position-only bounded IK及既有full-pose localIK。保存候选目标/最近解/残差/状态与基座误差限制，不做collision资格化或轴对称猜测，不导入SimulationApp/不发控制/不更改运行、场景、资产或生产，完成停写。 / Diagnose every current rod grasp through the exact provider transform using standalone Lula and a recorded deployment base, first checking FK against closed R05 samples. Bound the search to10 starts with seed0, save numerical outcomes and provenance, and make no collision-feasibility or live-motion claim. (local)

- [eval] [exp] [完成/环境修正] 首次离线诊断在导入pure helper时因PYTHONPATH缺repo根目录而报ModuleNotFoundError:PhyAgentOS，尚未FK/IK、无仿真动作；保留日志并补本run既有metadata Python路径。经主审确认，若两原候选均不可达，再限定比较rack+rod整体world位移(-.40,0)、(-.45,0)、(-.45,+.10)m，保持z/旋转、robot和其他器材；用实际composed scene bounds比较桌面及beaker/bottles交叠，仅离线表，不生成或修改场景，不把bbox/IK当collision资格化。 / Preserve the initial import-path failure and reuse recorded package paths. If original targets remain out of reach, compare only three approved rigid translations of rack plus rod using composed scene bounds and bounded IK; create no new scene or motion and make no collision admission claim. (local)

- [eval] [exp] [完成/原位诊断] `diagnose_rod_reach.py` L1–L158与`rod-reach-command.sh`仅独立Lula。候选733706c5...的两原TCP world分别[.2082713395,-.0789228730,.7935536599]/[.2082713394,-.0789228704,.8935536647]；同capture calibration0e31367f...、geometryf707e9d1...，production provider_from_tcp精确转换。固定0的10初值position-only最佳残差119.871491/95.251716mm，原full-pose localIK均0/10。当前闭合R05 acquire969e6feb...流读1274样本仅选5条校验，FK最大残差23.167170µm/2.1816814e-8rad，旧base未拟合。所有原始target/closest q/TCP/residual/solverstatus见rod-reach-diagnosis.json/md；有限多起点不是全局不可达证明。 / Exact candidate transforms and bounded standalone solves retain large original-position residuals, while five current feedback samples quantify the small historical-base discrepancy. Preserve every numerical result without claiming global infeasibility or collision qualification. (local)
- [eval] [exp] [完成/限位与轴对称] 只读composed robot USD读取实际author七关节limits，保存rod-reach-authored-joint-limits.json；与Lula URDF存在差异（joint4/6等），本诊断优化使用部署USD边界，保留URDF对照。当前Provider仅为qualified reagent_bottle输入acquire grasp_symmetry，杆候选未有此metadata，故未凭杆外形扩姿态。 / Bounds come from the composed deployed robot USD rather than different URDF limits; current rod inputs carry no acquisition symmetry authorization, so original orientations are retained. (local)
- [eval] [exp] [完成/有限布局比较] `diagnose_rod_layout.py`仅计算主审指定rack+rod整体平移(-.40,0)、(-.45,0)、(-.45,+.10)m，未生成/修改场景。6个translated位置IK最佳≤1.93e-12m，但原production full-pose localIK均0/10；按原加权残差的最好position/rotation分别29.993mm/.63129rad、30.247mm/.58325；22.135mm/.42977、21.303mm/.35937；20.037mm/.37947、18.717mm/.30293。只说明位置进入可达域，尚无合格姿态或路径。 / The six translated target positions solve numerically, but none of their10 original-pose local solves meets existing full-pose tolerance. These results do not authorize a layout or motion. (local)
- [eval] [exp] [完成/几何范围] rod-layout-composed-bounds.json读取可见当前source scene table/rack/rod/beaker与8瓶bounds，忽略隐藏旧资产；3布局均在tableXY内且AABB不交beaker/bottles，rack至beaker间距14.802455/64.802455/64.802455mm。整个TubeRack包含其子试管；source bounds未混称当前物理位姿，静置位移与机器人扫掠不在此检查内，离线wrapper默认metersPerUnit.01不改为实际缩放根因。结果见rod-layout-diagnosis.json/md；脚本语法/两离线命令exit0，运行Isaac/生产/场景未改，交主审布局裁决后停写。 / Source visible AABBs remain on the table and separate from listed vessels; they do not include dynamic settling or robot sweeps. Preserve the distinction between source geometry and runtime physics, with no scene or production edits. (local)

### 重摆后Oracle姿态重算计划 / Regenerated oracle poses after layout translation

- [eval] [exp] [完成] 2026-12-01T19:23:05.771502+08:00主审指出旧布局诊断仅平移TCP而固定姿态，不等于真实重摆后oracle按新world_points和approach_base_xy重算姿态。读取原同capture杆点云与端点，实际调用现有rod_grasp_candidates；重算(-.40,0)、(-.45,0)、(-.45,+.10)，仅补(-.55,+.10)、(-.60,+.10)m，先以现有可见bounds检查桌面/烧杯/瓶相交，再对重生成候选做原fullpose localIK。保留旧报告，新报告显式区分provider重算与固定pose；不复测原位10seed/FK，不扩轴对称或其他布局，不改生产、scene、运行或发动作。 / Regenerate the actual provider poses from translated observed points for exactly five approved layouts, checking source bounds before full-pose IK. Preserve and distinguish the prior fixed-orientation study; do not repeat original solves/FK checks or change simulation, production or scene. (local)

- [eval] [exp] [完成] 2026-12-01T19:27:56.499756+08:00主审限定追加：仅首个有fullpose解的(-.55,+.10)m布局，检查实际target/approach与12/18cm预抓fullIK，以及原rack非目标tube相对手爪几何；另仅(-.45,+.10)m将同shaft接触点及方向一起绕杆轴π作provider方向修复假设，保留现有语义资格参数并只算full/preIK。明确假设候选不是当前生产结果，几何/IK不是collision readiness；不改场景或当前任务。 / Extend only the first numerically solvable layout with two bounded pregrasp offsets and nearby-tube geometry. Separately test one explicitly hypothetical opposite-side rod candidate at the approved layout, without changing production, scene or running task. (local)

### 杆候选接近方向修复与器材布局 / Rod approach correction and apparatus layout

- [sense] [fix] [完成] 2026-12-01T19:31:19.125849+08:00主审依据实际坐标链与有限IK裁决：仅Adapter oracle_grasp_geometry.py的rod候选改为从base侧接近，approach取toward_base反向后投影到杆轴垂面，径向offset随新approach保持原公式；bottle、公共Task/Runtime/contract、安全阈值不变。补vertical/horizontal/tilted杆几何与pregrasp意义测试，一次执行test_oracle_grasp.py和test_visual_perception.py。 / Correct only the Adapter rod approach sign, preserving shaft offset, bottle behavior, public contracts and safety thresholds; test actual pregrasp geometry and frame invariants. (local)
- [env] [exp] [完成] 新versioned stir scene仅整体移动TubeRack及GlassRod world[-.45,+.10,0]，从composed原xform正确覆盖，保留子试管/支撑/标签/collision并同步storage slot元数据；新独立完整run复用184942全部输入参数，修改场景/revision/path，先检查真实composed几何及physics target路径，暂不启动。 / Prepare a versioned rack-and-rod translation and isolated full-task inputs, preserving apparatus and physical parameters; validate composed geometry and existing physics targets before native review. (local)
- [eval] [exp] [完成] 经主审授权本地stop watcher仅在旧184942第三阶段place闭合succeeded、R05 release/empty且无第四段video时，校验host3384077 cmdline含旧run后发送一次SIGINT，保存原始证据/时间/退出；错过边界不动进程。不改DB/acceptance、不删除旧run；当前worker已加载源码，运行输入冻结。 / A controlled watcher may interrupt only the verified released R05 boundary before a fourth motion video, with exact host identity and retained evidence; otherwise leave processes untouched. (local)

- [eval] [exp] [完成] 2026-12-01T19:35:14.424752+08:00按主审规格另备native_rod_qualification.py与独立probe workspace；复用compose_host的engine/build_visual_providers/build_labutopia_runtime，allow_live=False，经PerceptionBindingAdapter fresh capture链与正常process_features/prepare_process_features/grasp_task_affordances Queries验证新布局接近路径，保存实际request/response，关闭资源。仅准备脚本交审，不启动Isaac，不建单棒Agent任务、不用LLM或手工候选。 / Prepare an isolated native Query-only qualification script using the existing runtime composition and fresh binding chain; save real requests/responses and close resources. No launch or action is authorized in this preparation step. (local)

- [env] [exp] [完成] 2026-12-01T19:38:32.952640+08:00主审发现默认profile并非已验证实跑输入：run沿用finger摩擦2/1.5、60/60N与.02/.2速度、retain4mm及不同候选集合，robot另有固定腕相机。因此新增独立stir profile/station/motion/physics/robot配置，取已验证run参数；robot以现有elevated为sublayer仅补armcamera。newrun路径归一后对应tracked模板且composed机器人等价，不改共享默认。 / Preserve the actual validated force, friction, retention, candidate and wrist-camera inputs in separate versioned stir configurations, with normalized run equivalence; do not silently fall back to shared defaults. (local)

- [eval] [exp] [完成/已启动闭合] 2026-12-01T19:40:30.864408+08:00主审审阅纯Query脚本及composed scene通过，修正profile读取为from_json保留worker所需profile_path；授权仅193514独立probe执行一次fresh Query资格检查。完整九阶段仍未启动；probe期间输入固定，记录启动PID/时间和真实结果。 / Parent approved the isolated Query-only native probe after preserving profile_path with from_json and reviewing composed geometry; the complete task remains unstarted. (local)

### 原生Query暴露的工作端接线修复 / Working-end wiring exposed by native Query

- [sense] [fix] [完成] 2026-12-01T19:45:03.872599+08:00193514原生probe完整fresh链成功且geometry_qualified2，但affordance选定单工作端后visual.resolve仍要求两个端点，产生grasp_approach_target_unavailable，尚未进入IK。按主审裁决给validate_selection仅Python内部kw-only working_end_selected=False；public默认仍严格两distinct rod ends+rim，resolve(stir)使用单已选端+rim模式，capture/entity/ref/kind/role检查复用，_object_origin仍从同capture两端求中心。 / The native Query exposed a mismatch between selected single working-end context and public two-end feature validation. Add only an internal selection mode while preserving public two-end requirements and all lineage checks. (local)
- [sense] [fix] [完成] _working_endpoint按feature.tip_world比较离grasp距离，与resolve实际执行tip一致；保留shaft/ambiguity/endmargin。真实affordance→visual.resolve/qualify→仅替代native engine的集成证明远端tip进入probe，public单端/错capture/未知ref/中点仍拒；运行visual_perception+oracle_grasp两文件一次，暂无新原生启动授权，不改Runtime/公共schema/mixture规则。 / Select the physically farther tip rather than the feature origin and test the real Adapter chain with only the native engine substituted; preserve ambiguity, safety and public validation. (local)

- [eval] [exp] [完成/已启动闭合] 2026-12-01T19:51:30.347817+08:00主审确认工作端修复两文件119 passed/1.21s及diff通过，批准以同193514脚本/profile在新隔离目录`v18.3.3-native-rod-working-end-195130`执行一次Query-only原生资格检查。先保存当前两个生产文件普通diff与HEAD/输入/测试来源；allow_live=False，无Task/Action，首次probe原始失败不覆盖，完整九阶段仍未启动。 / Parent approved one isolated fresh Query-only qualification after119 passing tests and source review. Preserve the current two-file source diff and provenance, keep the first failure intact and do not launch the full task. (local)

- [docs] [docs] [完成] 2026-12-01T19:52:36.246975+08:00主审核对119项后要求同步当前报告：旧184942已在R05归位empty边界受控停止，九阶段未完成；当前HEAD+两处Adapter修复、新布局与可复现配置、首probe失败及新probe运行分开记录。仅更新本版本月档/报告/完整Latest5及newrun来源diff，不改历史或运行源码配置，不提交推送。 / Update the current report and entry to distinguish the controlled old-run stop, two reviewed Adapter fixes, reproducible layout inputs, first Query failure and active isolated recheck. Preserve history and frozen running source/configuration; no publication. (local)

- [eval] [exp] [完成/已启动运行中] 2026-12-01T19:54:49.171384+08:00主审核验195130闭合qualification_available：scene revision前后一致、0视频/0反馈；低位杆候选因rack碰撞拒绝，高位18cm短接近通过IK/连续性/workspace/collision。该证据仅短接近资格，不是完整acquire/stir成功。批准以既有launch.py启动193514新fresh九阶段任务一次，保存当前两生产修复/测试/配置普通diff、真实HEAD、probe结果与启动PID/上海时间；输入/生产冻结，仍保留原运动阈值/预算/真实双窗无字，不另起任务。 / The lead approved exactly one fresh complete nine-phase run after the isolated Query qualified the high rod candidate while rejecting the rack-colliding lower candidate. Preserve source/input provenance and actual launch receipts; short-approach evidence is not full acquisition or stirring success. (local)

### 杆修复、可复现配置与原生资格结果 / Rod fixes, reproducible configurations and native results

- [sense] [fix] [完成] `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/oracle_grasp_geometry.py` L46,L236–L239：rod approach取toward_base反向后垂直化，原径向offset跟随新approach；瓶子路径不改。`visual_perception.py` L752–L775按tip_world选远工作端，L1174/L1316–L1364只在内部resolve启用单端+rim，public仍两distinct端+rim；不扩公共schema或Runtime。 / Correct the rod pregrasp side and actual far-tip selection, with an internal chosen-end validation mode that preserves the public two-end contract and lineage checks. (local)
- [eval] [fix] [完成] `tests/test_oracle_grasp.py` L217–L267验证vertical pregrasp在base侧、水平/斜杆正交右手/轴/径向/工作端余量；`tests/test_visual_perception.py` L1783–L1902验证实际远端tip与axis、真实affordance→resolve→qualify跨层集成，仅替代native engine，public单端/错capture/未知ref/错误role拒绝，原中点歧义保留。第一轮115 passed/1.15s、第二轮119 passed/1.21s；完整命令/log见193514的rod-approach-tests与rod-working-end-tests文件。首轮简写PYTHONPATH缺robotwin20的collection错误已保存，沿已记录完整PYTHONPATH修正后通过；未误计失败为通过。 / Meaningful geometry and real Adapter-chain regressions pass, with a preserved and resolved initial import-path collection error. (local)
- [eval] [exp] [完成] 旧184942三阶段R05实际成功后，watcher仅在release/empty、第三place闭合与无第四视频边界核验host3384077后，于19:32:08.902847+08发送一次SIGINT，19:32:12.904406+08确认退出；controlled-stop-receipt保留原始依据，R03/杆未运动，九阶段未完成，不改DB或acceptance。 / Preserve the original task as an interrupted partial run after the verified released R05 boundary; do not relabel it as complete or rewrite persisted state. (local)
- [env] [exp] [完成] 新versioned配置位于Isaac Adapter configs：labutopia-ridgebase-stir-scene.usda L1–L23整体rack+rod平移[-.45,+.10,0]及storage_slot；stir.json L1–L34、stir-station.yaml L1–L95、stir-motion.json L1–L112、stir-physics.json L1–L74、stir-robot.usda L1–L24组成独立可复现输入。motion/physics字节保持184942实跑值，六模板与newrun路径归一一致；robot488 composed prim属性/世界变换等价，14可见Mesh平移顶点最大残差5.41234e-16m，10physics路径存在，table/beaker/bottles不动。外部资产和共享默认不改，源AABB不当作native collision证明。 / Version the complete validated apparatus configuration, preserving actual forces, friction, retention and camera geometry rather than silently using different defaults. Source geometry checks remain distinct from native collision evidence. (local)
- [eval] [exp] [完成/首probe] `v18.3.3-native-rod-qualification-193514`于19:40:30.864408+08/PID3525299启动，19:41:32.399151+08关闭：fresh链与geometry2通过，resolve因单端/两端接口不一致拒绝2候选，尚未进入IK。原始qualification_unavailable、physics10b5faa082514f8a871b5e7a1655d751与0video/0feedback保留。 / The first native Query reproduced the chosen-end wiring failure before IK; its independent evidence is retained unchanged. (local)
- [eval] [exp] [完成/第二probe] `v18.3.3-native-rod-working-end-195130`于19:51:30.356828+08/PID3539670启动，19:52:29.306972+08关闭，qualification_available。revision450cff5f4a984fd3a4afecee7280ca5e:0前后一致，0video/0feedback；低位.793554m候选两距离均finger→rack1939碰撞拒绝，高位.893554m候选12cm分支不可行、18cm短接近available。真实资格工件a3a35a0eabd948a68ee2e0fce8b5632d/6b357fe7f6cb4b498cb780e0de3b6cc9，physics8af3031e8fa745e89b1ee58f14d074b1。仅Query短接近资格，不是完整acquire或stir成功；allow_live=False，无Agent任务/Action。 / The isolated recheck qualifies only the higher candidate's18cm approach, retaining real collision rejection for the lower candidate and unchanged scene identity; no physical task outcome is inferred. (local)
- [eval] [exp] [完成/已启动待终态] 主审据第二probe批准新`v18.3.3-r05-r03-stir-nearside-193514`一次完整任务，19:54:49.189940+08由launcher3544579启动，host3544580、worker3545456；HEAD325c750645fa41eca1d1206e4931c190ea0b1c1a+source-changes.diff记录两生产修复/测试/版本输入，launch-receipt保存实际时间/PID，metadata保留119项及probe来源。实际九阶段结果pending，输入与生产冻结，主会话监控；不另起任务或提交推送。 / Launch the reviewed fresh nine-phase task once, with actual source provenance and process receipts. Outcome remains pending; freeze code/inputs and hand monitoring to the lead. (local)

```diff
- rod approach = perpendicular(toward_base, shaft_axis)
+ rod approach = perpendicular(-toward_base, shaft_axis)
- _working_endpoint: feature.origin_world
+ _working_endpoint: feature.tip_world
- validate_selection(request)
+ validate_selection(request, *, working_end_selected=False)
+ resolve(stir): working_end_selected=True  # public Query still two endpoints
+ stir-scene: TubeRack and GlassRod world translation(-.45,+.10,0)
+ separate stir profile/station/motion/physics/robot with validated prior parameters
```

- [docs] [docs] [完成] 当前报告更新旧任务受控停止、离线诊断与两处修复、配置可复现性、首probe失败/第二probe短接近通过、新九阶段正在运行；本版本完整Latest5同步，历史版本原文保留。尚无本轮commit/push，运行输入来源不冒称已发布。 / Update the current report and full index entry with distinct evidence layers and the pending full-run outcome, preserving history and actual unpublished source provenance. (local)

- [docs] [docs] [完成/交接] `docs/forge/LABUTOPIA_POUR_STIR_20261201.md` L1–L171补齐真实状态、L91–L157诊断/源码范围/命令与配置等价、L159–L171两次probe和新启动；月档本版本L221–L334，Latest5全文同步。launch-receipt补worker3545456与task`task_893b8d44d7a44066`（当前executing）。UTF-8、Markdown围栏、五版本canonical全文与历史保留、git diff --check通过；生产/输入冻结，停写交主审跟进终态，不提交推送。 / Complete the current report and full canonical log entry, record the actual worker/task, validate text and diff consistency, and hand off the still-pending experiment without publication. (local)

- [eval] [exp] [完成/只读诊断] 2026-12-01T20:07:28.146527+08:00主审发现193514已闭合R05 acquire路线b1bc9a14bd9348f7beb56e9140d0e654的direct_pregrasp8533帧/总名义150.85s，旧184942路线a966b1242ffc4312aa532d0587b7006a仅721帧/18.5667s。仅在新run out写只读计时诊断脚本，对两闭合route分stage计算joint travel/相邻步长及continuous_joint_path的uniform knot与全局clock限速主导项；唯一离线假设为保留全部knots/C2/零端速度的joint chord-length参数化，实算速度/加速度/关节限位/偏离原几何段，不认定collision合格。生产/活动输入冻结，不启动native、不放宽阈值或重测大套件。 / Diagnose the closed old/new acquisition routes and one bounded chord-length timing hypothesis, preserving every knot and endpoint conditions. Quantify dynamic limits and geometric deviation offline without collision-admission claims, motion or production changes. (local)

- [eval] [exp] [完成/只读诊断] 2026-12-01T20:10:58.948505+08:00主审核定唯一追加布局诊断：原184942同capture cloud/endpoints整体平移[-.45,0,0]，使用已修复production rod_grasp_candidates与相同provider_from_tcp/USDlimits/既有10seed，计算两grasp及12/18cm pregrasp fullIK，并列源桌内范围和各瓶/杯AABB间隙。当前rack y+.10使R05原π候选碰架，诊断目的为裁决布局而非用重定时掩盖；不改scene/生产/当前运行、不启动SimulationApp，保存独立结果不覆盖旧报告。 / Evaluate only the approved zero-y-shift layout through the corrected production rod generator, the existing bounded seeds and source geometry. This informs the layout decision while preserving the active run and all prior evidence; numerical IK is not native collision qualification. (local)

- [eval] [exp] [完成/计时量化] 新out脚本`193514/diagnose_acquire_timing.py` L1–L148仅读两个闭合readiness，分组复用_time_phase_route边界；uniform结果与生产函数及原execution_steps逐样本差均0。新direct_pregrasp74knots/11.398510rad/最大步.360253rad，区间索引59（0-based）的joint1主导：dq/ds峰30.336814、d²q/ds²峰3731.864874，quintic全局velocity预算142.203815s大于acceleration128.913668s，故8533帧142.216667s；旧61knots/5.865657rad/.042695，721帧12.016667s。grasp旧171→新271帧、lift76→101；open/close与hold保持原值，全部route名义18.566667→150.85s。 / Exact reproduction identifies the large joint1 transition in the new pregrasp as the uniform-parameter global-clock bottleneck; stage and boundary accounting matches both recorded routes. (local)
- [eval] [exp] [完成/唯一假设] 同一全部knots、natural cubic C2及quintic零端v/a，仅把uniform参数换joint-L2累计弦长，新pregrasp1630帧27.166667s，全route假设35.40s。command maxv/a=.319262/.620726（原限制.4/.8），解析样本maxa=.623540，精确cubic极值最小jointlimit余量.011449rad；knot误差4.44e-16rad、C2残差1.25e-12、端v/a=0。每原段129采样的最大偏离L2=.067524rad/L∞=.040576rad，高于uniform自身.046512/.034578rad，属于变化后的几何曲线，未做workspace/swept-collision，不是可执行资格。 / Chord parameterization reduces the offline timing bound but changes interpolation geometry; report dynamic/limit checks and sampled deviation without claiming collision admission. (local)
- [eval] [exp] [完成/单布局] `193514/diagnose_rod_zero_y_layout.py` L1–L74读取原同capture云/端点，以当前已修复production rod生成[-.45,0,0]的两候选并沿原provider_from_tcp/USDlimits/10seed fullIK。低位grasp7/10、pre12cm6/10、pre18cm8/10；高位4/10、8/10、7/10。target约[-.235941273,-.08033408,.793553660/.893553665]，approach[.936239911,-.351361393,~0]。两移动源AABB均桌内且不交瓶/杯；rack→BEAKER64.802455mm、rack→R05184.815047mm，所有逐物体间隙在JSON/Markdown保留。无新基座拟合或native，不能将数值IK/源AABB视为运行碰撞合格。 / The one approved zero-y-shift layout has bounded full-pose grasp/pregrasp solutions and source clearance; native path qualification remains separate. (local)
- [docs] [docs] [完成/诊断交接] 原始数值分别保存`193514/acquire-timing-diagnosis.json/md`与`rod-zero-y-layout-diagnosis.json/md`，命令及stdout各独立保存；两个脚本语法/执行exit0，未跑额外测试套件。主审另已从当前probe确认π姿态被新rack阻挡，选2.356轴角与路线改变是场景因素，本计时诊断不代替布局裁决、不改活动任务输入或生产。当前版本Latest5同步；本次只新增只读诊断与日志，停写交主审，不提交推送。 / Preserve the standalone numerical reports and commands, keep active source/configuration frozen, and hand the bounded evidence to the lead without motion or publication. (local)

```diff
# Offline hypothesis only; production remains unchanged.
- knots = linspace(0, 1, len(points))
+ knots = cumulative_L2_joint_chord / total_L2_joint_chord
  natural CubicSpline; same quintic clock and .4rad/s/.8rad/s² bounds
  every original knot retained; no collision/workspace qualification claim
```

### 居中架位修正与三对象Query准备 / Centered apparatus and three-object Query preparation

- [env] [exp] [完成/准备] 2026-12-01T20:16:25.623888+08:00主审裁决采用rack+rod整体[-.45,0,0]m，去掉阻挡R05原π抓取的额外world y+.10；计时弦长假设不进生产。只从193514复制输入/收尾脚本到新centered目录，更新scene/station/profile revision与slot世界坐标，保留rod/rack相对结构、物理/运动/camera/任务预算；同步版本化stir模板而不改活动193514副本。读取actual composed顶点/相对变换/bounds/physics paths并保存普通diff。 / Prepare an isolated centered apparatus layout that removes the demonstrated rack obstruction, preserving all other validated inputs and leaving chord retiming as an offline hypothesis. Update versioned templates without touching the active run copies. (local)
- [eval] [exp] [完成/准备] 新目录仅准备同一engine依次R05、R03、GLASS_ROD的Query-only脚本；各自正常fresh binding→process_features→prepare→affordance，pour取本次Query第一有效source rim+dest rim，stir两端+rim，全部真实opaque refs。记录每组请求/输出、瓶轴角与碰撞拒绝，allow_live=False，无Action/手工候选。脚本交主审后再决定native启动，当前不运行。 / Prepare the existing native Query composition for all three objects, preserving fresh identities and actual feature references, and report native branch/collision diagnostics without actions or fabricated candidates. (local)
- [eval] [exp] [完成/主会话执行，实际回执见下] 主会话将核对精确host3544580后仅发送一次SIGINT，经既有run_instruction finally→bundle.client.close→线程池wait完成当前phase收尾并关闭仿真；保留所有动作/视频/原始状态，记录受控中断，不把未完成任务置completed、不改DB。若未退出仅观察、不强杀。本步骤用于仿真重布场景前停止已证实绕行回归的开发验证；执行子代理不发送信号。 / The lead will signal only the identified host once and let existing finally/client-close/thread-pool cleanup settle the current phase. Preserve all evidence and unfinished state; observe rather than force-kill if shutdown is delayed. The implementation agent sends no signal. (local)

- [env] [exp] [完成/居中输入] 唯一新目录`out/labutopia-quality-20261201/v18.3.3-r05-r03-stir-centered-201721`从193514仅复制18项实际输入/收尾脚本；无DB/artifacts/acceptance/旧PID。tracked `labutopia-ridgebase-stir-scene.usda` L13,L19–L20将rack/rod旧y减.10，world slot改[-.23875,-.07928]；`stir-station.yaml` L62 rack[-.22,0]、`stir.json` L16新revision centered-v18-3-3，193514加载副本保持原样。六模板路径归一等价，motion/physics/camera/指令/预算未改，普通configuration-changes.diff与source-changes.diff保留。 / Prepare the isolated centered inputs and update only versioned layout/revision values, preserving active copies and every validated non-layout parameter. (local)
- [eval] [exp] [完成/组合USD] 新`validate_stir_scene.py` L1–L85只读actual composed源：14mesh相对原始布局完整平移[-.45,0,0]，最大世界顶点残差8.8817842e-16m，rod/rack相对变换保持，桌/瓶/杯顶点不动，两moving bounds桌内且无瓶/杯AABB交叠，10显式physics路径存在，slot读回[-.23875,-.07928]。首次直接worker Python缺pxr及动态库路径，沿已安装omni.usd.libs/conda lib补PYTHONPATH/LD_LIBRARY_PATH后exit0，未安装依赖或启动SimulationApp。命令/日志/scene-composition-review保存；源AABB不代表native碰撞资格。 / Read-only composed USD checks pass with the existing installed USD runtime paths, without simulator launch, dependency installation or collision-admission claims. (local)
- [eval] [exp] [完成/探针准备] 新`native_three_object_qualification.py` L1–L158同engine依次R05/R03/GLASS_ROD各fresh bind，L111–L119按真实Query refs选pour首source rim+dest rim或stir两端+rim，L120–L129正常prepare/affordance，L20–L29/L130–L135保留逐候选原生轴角/距离/拒绝理由，finally关闭既有资源。`native-query-script.diff`相对已审193514脚本，`native-query-command.sh`指向隔离workspace `v18.3.3-native-centered-threeobjects-201721`；该workspace和完整任务尚未启动，脚本交主审。JSON/AST/模板等价/UTF8/围栏/diffcheck通过，不追加测试或运行，不提交推送。 / Prepare and review the three-object native Query script and exact isolated command; no new native process or complete task is launched. (local)

```diff
# Versioned centered layout only; active193514 copies unchanged.
- rack/rod world translation = [-.45, +.10, 0]
+ rack/rod world translation = [-.45, 0, 0]
- storage_slot_center_xy = [-.23875, .02072]
+ storage_slot_center_xy = [-.23875, -.07928]
- scene_revision = labutopia-tabletop-stir-nearside-v18-3-3
+ scene_revision = labutopia-tabletop-stir-centered-v18-3-3
- isolated Query for GLASS_ROD only
+ same-engine fresh Query groups: R05 -> R03 -> GLASS_ROD; allow_live=False
```

- [eval] [exp] [完成/关闭回执与Query已授权] 2026-12-01T20:26:20.009958+08:00主审于20:24:30确认193514 launcher3544579/host3544580/worker3545456均退出，host尾为CancelledError→KeyboardInterrupt。补真实关闭回执：acquire succeeded但R05仍held、returned_to_safe_pose=false，未归位松夹，九阶段未完成；原持久task executing状态不改，launcher无可取数字exitcode则明确缺失。主审已审centered201721三对象脚本并授权按native-query-command.sh仅启动一次隔离Query探针，记录PID/时刻/结果及R05π/R03/rod高点候选，不启动完整任务。 / Record the actual interrupted holding-state closure without rewriting persisted task state, then launch only the reviewed isolated three-object native Query once. Preserve missing numeric exit-code evidence explicitly and keep the complete task unstarted. (local)

- [docs] [docs] [完成/本次回执收尾] 2026-12-01T20:30:53.192585+08:00 三对象Query已闭合：只保存精简资格/失败与进程结束回执，更新当前报告状态及Latest5；保留193514 holding中断和未改DB事实，居中完整任务不启动，生产不改，收尾后暂停。 / Close only the reviewed probe receipts and current documentation, retain the interrupted holding state and unchanged database, and pause without launching the complete task or changing production. (local)

- [eval] [exp] [完成/真实关闭] 193514主会话单次SIGINT请求20:20:50.855868+08，20:24:30确认launcher3544579/host3544580/worker3545456全部退出，host尾CancelledError→KeyboardInterrupt。唯一闭合R05 acquire反馈`d21e918dc10c4aadade06242dacd5e2c` succeeded，returned_to_safe_pose/observation_ready均false；仅视频`83cf29307653499e93df956f99d38ec3`，仍holding、未pour/place/release。无acceptance，DB task_893b8d44d7a44066仍executing，未改DB。`controlled-stop-receipt.json`与host-tail保留，launcher数字exitcode无法取得明确记null。 / Record actual process closure after the single controlled interrupt, with only acquisition completed and the object still held. Preserve the unchanged unfinished task and unavailable numeric exit code rather than inventing settlement. (local)
- [eval] [exp] [完成/三对象Query] 唯一`v18.3.3-native-centered-threeobjects-201721` launcher3643162于20:26:20.013366+08启动，20:27:49.449435关闭资源，PID已消失。R05 8组合available，candidate0恢复π/18cm，工件`f0731e1ff2e34e1a8b9c047424945d67`；R03 3组合available（14/11为π、15为-2.356，均18cm）。GLASS_ROD两候选均unavailable：低位z.793554 final_grasp手部撞rack group_07/1943，高位z.893554撞group_05/1949，12/18cm均拒绝，工件`b5137558c6ae4b6f87d867cc2a2783cb`和`c99be349bee54f599eb6d3c03193ced2`。 / The centered layout restores the original R05 approach and admits R03 alternatives, but both rod candidates are rejected at the terminal grasp pose by native rack collisions. (local)
- [eval] [exp] [完成/证据边界] 原始请求/响应在native-qualification.json，精简结果qualification-summary.json，启动关闭launch-receipt.json及native.log保留。物理工件`scene-physics/296b131d00664e3f8aa41270afdf08b3.json`；各组scene revision保持同一`:0`，新capture/calibration分别记录；allow_live=false、0 phase feedback、0 phase video。此为短接近资格，不是完整acquire/stir成功；居中完整任务未启动，失败交主审裁决后暂停，不猜新布局、不改生产或重跑。 / Preserve raw and compact Query evidence, unchanged revision and zero action artifacts. Qualification remains distinct from complete execution; pause with the rod collision unresolved. (local)

### 杆周向接近候选 / Rod circumferential approaches

- [sense] [fix] [完成] 2026-12-01T20:33:14.344362+08:00 居中原生Query证明玻璃棒原0角低/高候选final_grasp碰rack1943/1949，而不同周向接近在旧+y.1布局可通过。按主审裁决只在Adapter oracle_grasp_geometry.py扩展杆周向角(0,-π/8,+π/8,-π/4,+π/4)，angle外层/fraction(.3,.7)内层保留原0/1候选；每角同步旋转approach、pose和radius接触偏移，轴向工作端与端距不变，10候选继续走既有语义/IK/碰撞资格。通用Tool/Runtime/生命周期、瓶子、布局、阈值、端余量及时间参数不改；无新公开配置或资格豁免。 / Expand only Adapter rod contact approaches after the observed rack collision, rotating the physical contact point and pose together while preserving the original first pair and all existing qualification and lifecycle ownership. (local)
- [eval] [exp] [完成] test_oracle_grasp.py验证实际provider→TCP映射、.3/.7轴向projection、半径/正交右手/近侧pregrasp/端余量及全部有限角，保留visual跨层和public两端/internal单端测试。完整PYTHONPATH下执行 `.venv/bin/python -m pytest examples/forge-adapters/isaacsim_lab/tests/test_visual_perception.py examples/forge-adapters/isaacsim_lab/tests/test_oracle_grasp.py -q` 一次，保存命令/结果；更新centered未运行输入的source diff与证据，准备新隔离三对象Query workspace但不启动，交主审。 / Test the real Provider-to-TCP geometry and unchanged cross-layer semantics, run the two approved files once, and refresh unstarted run provenance plus an isolated probe preparation for review. (local)

- [eval] [fix] [完成/定向测试修正] 首次两文件执行118 passed/3 failed，新测试误把RecordedGraspProvider捕获后`-index`格式套到原始Oracle provider的`/index`引用；失败发生在引用断言，尚未检查后续几何。按实际Provider身份格式修正断言并重跑同两文件，保留首次日志；不改生产引用语义。 / Correct the new fixture assertion to the raw Provider reference format, retain the first test log and rerun the same scope without changing production identities. (local)

- [eval] [exp] [计划/新周向Query授权] 2026-12-01T20:36:32.866023+08:00 主审已审周向diff及121 passed，批准新隔离workspace仅启动一次同三对象Query，保留201721原失败；保存真实HEAD/普通source diff/命令/PID/time，报告杆index/角/距离，完整任务仍未获启动裁决。角度来源按候选实际生成顺序解释，不新加公开axial receipt。 / Launch one reviewed isolated three-object Query after the 121-test result, preserve the previous failed probe and report actual rod selection without changing public receipts or starting the full task. (local)

- [sense] [fix] [完成/精确范围] `oracle_grasp_geometry.py` L39增加有限周向角，L217–L256保持原轴向fraction和0角前两项，仅扩展真实杆表面接近：approach绕shaft转角、provider rotation由同方向建立、position使用同方向radius偏移。低候选原碰1943是横支架层，高候选原碰1949是相邻试管，未把相邻试管误称静态支架层。`test_oracle_grasp.py` L194–L209/L219–L293覆盖10候选、退化水平fallback、各向杆的实际provider→TCP与端距；visual集成未改。 / Enumerate physical rod contact approaches consistently and validate their complete coordinate mapping, preserving the original pair and working-end clearance. Distinguish the lower rack layer from the adjacent tube in the native failure evidence. (local)
- [eval] [exp] [完成/回归] 同完整PYTHONPATH与既定两文件命令最终121 passed in1.21s；首轮118 passed/3 failed为新fixture引用后缀断言错误，修正到原Provider `/index`后通过，attempt1日志保留。`centered-201721/rod-circumferential-tests-command.json`、测试log和source-changes.diff保留；此前diff另存source-changes-before-circumferential.diff。普通Git diff仅包含本任务源/测试/版本配置，运行输入物理/运动/布局不变。 / The approved two-file regression passes after correcting a test-only reference-format assertion; retain both runs and the prior/current ordinary source diffs without changing runtime parameters. (local)
- [eval] [exp] [运行中/仅Query] 主审审阅通过后，唯一新`v18.3.3-native-rod-circumferential-203633`于20:36:33.364329+08启动，launcher3658776，复用已审三对象脚本与centered profile。原失败201721保留，allow_live=false，完整任务未启动；source/输入冻结，待实际资格回执。 / Launch only the reviewed isolated three-object Query with the new rod candidates, retaining the earlier failure and keeping the full task unstarted. (local)

```diff
# Rod Provider only; every candidate still passes the existing qualifier.
- one radial approach, fractions (.3, .7)
+ for angle in (0, -pi/8, pi/8, -pi/4, pi/4):
+     radial_approach = rotate_about_shaft(original_approach, angle)
+     rotation = provider_rotation(radial_approach, shaft_axis)
+     for fraction in (.3, .7):
+         position = first + segment*fraction + radial_approach*radius
# angle 0 retains candidates 0/1; no public symmetry or admission bypass.
```

### 用户约束下的小位移离线诊断 / User-bounded small-translation diagnosis

- [eval] [exp] [计划] 2026-12-01T20:42:45.332407+08:00 用户明确撤回45cm布局并只授权必要时小幅向近移动，不能移到烧杯前。按主审规格仅新out只读扫描原184942未平移truth的rack+rod dx=-.10/-.15/-.20m、dy=0；使用当前已审10个真实rod provider候选、原base/实际USDlimits/provider_from_tcp与seed0的相同10初值，逐candidate报告grasp/pre12/pre18 fullIK成功数及位置/姿态残差，源AABB桌内/瓶杯间隙及相对烧杯x轴顺序。明确较小world x为机器人侧，数值顺序不冒称相机前后；不生成fake refs、不改scene或versioned config、不启动engine/native、不发motion。 / Evaluate only10/15/20cm robotward translations from the original unshifted capture using the reviewed real candidate generator and the existing bounded IK seeds. Report coordinate ordering and source bounds separately from native collision qualification; no scene edit or simulator launch. (local)
- [docs] [docs] [计划/状态补齐] 已结束203633 Query的三组available只是45cm居中布局的短接近证据，用户限制后该布局路线已停止，不启动完整任务；保留原结果与全部out。本次只补该关闭事实及新离线结果，生产冻结。 / Preserve the closed prior Query as evidence of the now-stopped45cm layout, keep every artifact, and perform only the newly bounded offline diagnosis. (local)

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
