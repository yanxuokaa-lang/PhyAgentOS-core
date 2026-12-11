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

## v18.5.0 (2026-12-11 10:34) - codex

### 计划与阶段结果 / Plan and partial results

- [env] [feat] [计划] 为桌装 NERO 单臂建立基于官方双臂 URDF 的 side-specific Lula 运动学描述与 FK/IK 资格测试，明确读取关节名、初姿及官方限位；本阶段仅计算、不下发关节命令，保留 Franka 现有路径。 / Build side-specific Lula kinematic descriptions for one arm from the official dual-NERO URDF, with joint identity, initial posture and official-limit checks; this stage computes only and sends no joint commands, preserving the Franka path. (local)
- [eval] [exp] [计划] 在 Isaac Sim 5.1 环境验证左右臂 FK→IK 往返和关节限位，并记录当前双 NERO 场景只具备静态预览、Lula IK 不负责碰撞的边界；无 NERO 自身碰撞资格前不得由本阶段启用动作。 / Validate both-arm FK-to-IK round trips and official joint bounds in Isaac Sim 5.1, recording the current preview-only scene and Lula's lack of collision qualification; this stage cannot enable motion without NERO collision qualification. (local)

### 预期文件 / Expected files

- `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/nero_kinematics.py`：单臂描述构建、FK/IK 请求及限位回执。 / Side-specific description, FK/IK requests and limit receipts.
- `examples/forge-adapters/isaacsim_lab/tests/test_nero_kinematics.py`：两侧关节映射、固定另一臂和无效解拒绝的离线回归。 / Offline regressions for both arm mappings, fixed inactive arm and invalid-solution rejection.
- `docs/forge/LABUTOPIA_NERO_SINGLE_ARM_20261211.md`：证据、命令及未覆盖的碰撞/动态执行边界。 / Evidence, commands and remaining collision/dynamic-execution boundary.

- [chore] [fix] [计划] 清理原生反馈验证脚本中 Ruff 指出的未使用局部映射，保持运行数据和行为不变。 / Remove the unused local mapping reported by Ruff in the native feedback validator without changing runtime behavior or evidence. (local)

### 已确认的具体失败场景 / Concrete failure scenario

NVIDIA Isaac Sim 5.1 的本地 `LulaKinematicsSolver.supports_collision_avoidance()` 明确返回 `False`。现有 `IsaacPhaseMotion` 的碰撞几何、TCP 和关节引用均为 Panda/Franka 专用，不能作为 NERO 路径安全证据。因此本阶段只做无运动运动学资格，普通 FK/IK 测试不足以授权真实路径；需另行实现并验证 NERO 连杆/夹爪碰撞检查后，才可接入现有执行生命周期。 / The local Isaac Sim 5.1 implementation explicitly reports that `LulaKinematicsSolver.supports_collision_avoidance()` is `False`. Existing `IsaacPhaseMotion` collision geometry, TCP and joint references are Panda/Franka-specific and cannot qualify a NERO route. This stage therefore stops at no-motion kinematic qualification; ordinary FK/IK tests cannot authorize a physical path. NERO link/gripper collision checks must be implemented and validated before wiring motion into the existing execution lifecycle.

### 方案修订：优先接官方 NERO 仿真与 SDK / Plan revision: reuse the official NERO simulation stack and SDK first

- [env] [feat] [计划] 在 Isaac Adapter 增加 `nero_moveit.py`，将现有桌装双臂 URDF 与官方 NERO SRDF/kinematics/joint_limits/OMPL 配置组合，按 left/right 映射关节与规划组，保留完整另一臂和跨臂碰撞。测试配置映射与真实 MoveIt FK/IK/路径资格；源码不实现新 IK。新增验证入口 `scripts/validate_nero_moveit.py` 与 `tests/test_nero_moveit.py`，验证产物明确区分计算、物理步与真机动作。 / Compose the existing tabletop dual-arm URDF with official NERO SRDF/kinematics/joint-limits/OMPL configuration inside `nero_moveit.py`, mapping left/right joints and groups while retaining the inactive arm and inter-arm collision checking. Add a validation entry point and configuration tests, with real MoveIt FK/IK/path qualification evidence kept separate from physics or hardware execution. Add no IK implementation. (local)

- [policy] [feat] [计划] 完成已确认方案 B 的 `relocate/pour/stir` 薄封装，返回现有 `SemanticSubtaskRequest`，复用 QuerySemanticPlanBuilder；传感器、新鲜度、对象类别/标签、手臂和工艺数值全部显式传入，返回目标沿用现有 `return_destination_ref`，不新增调度或持物状态。预期文件为 `pick_place_workflow/skills.py`、包导出与 `tests/test_skills.py`。 / Complete phase B with thin `relocate/pour/stir` functions returning the existing `SemanticSubtaskRequest` for the current plan builders. Explicit sensor, freshness, object category/label, arm and process inputs reuse the existing return destination field and lifecycle owners. Expected files are `pick_place_workflow/skills.py`, package exports and `tests/test_skills.py`. (local)

以下修订取代本条目前的自写 Lula 运动学文件计划。该计划尚未产生代码或测试文件。 / This revision supersedes the proposed custom Lula files above. No code or tests were created from that proposal.

- [env] [feat] [计划] 仿真路径复用 AgileX `agx_arm_sim` 中的 NERO MoveIt2 配置、URDF/USD 和 Isaac Sim ROS2 关节话题桥，由 MoveIt 处理仿真 IK 与路径规划，不新增自写 NERO IK。 / Reuse AgileX `agx_arm_sim` NERO MoveIt2 configuration, URDF/USD and documented Isaac Sim ROS2 joint-topic bridge for simulation IK and path planning; add no custom NERO IK. (local)
- [env] [feat] [计划] 真机 Provider 复用官方 `pyAgxArm` NERO CAN driver 的关节/法兰反馈、`move_j`/`move_p`/`move_l` 与末端接口；`fk()` 可离线计算，`get_ik_joint_angles()` 是固件 1.12+ 笛卡尔运动后的反馈，不当作仿真离线 IK。 / Reuse official `pyAgxArm` NERO CAN driver for physical joint/flange feedback, `move_j`/`move_p`/`move_l` and end-effector control; use `fk()` offline, and treat `get_ik_joint_angles()` as post-Cartesian-motion feedback on firmware 1.12+, not as offline simulation IK. (local)
- [eval] [exp] [计划] 先验证官方 ROS2/MoveIt NERO 单臂仿真接入现有 Isaac 场景和 Runtime Provider 边界；本机有 ROS 2 Jazzy，但 MoveIt/AgileX 包及 `pyAgxArm` 尚未安装。官方 xacro 使用 `/isaac_joint_commands` 与 `/isaac_joint_states`；联调按实际配置文件，不沿用 README 正文里的单数示例。无硬件连接、无真机命令。 / First validate official ROS2/MoveIt single-arm NERO simulation against the existing Isaac scene and Runtime Provider boundary. This host has ROS 2 Jazzy, but lacks MoveIt/AgileX packages and `pyAgxArm`. The official xacro uses `/isaac_joint_commands` and `/isaac_joint_states`; integration follows the actual configuration, not the README's singular-topic example. No hardware connection or physical command. (local)

### 恢复执行计划 / Resumed execution plan

- [env] [fix] [计划] 用户于 2026-12-11 安装系统 MoveIt 2.12.4、更新 ROS Jazzy 依赖并创建 `.venv-nero` Python 3.12。以系统包重新验证完整退出，记录实际节点初始化错误，修复可恢复依赖问题后验证左右臂 FK/IK/碰撞规划。 / The user installed system MoveIt 2.12.4, updated Jazzy dependencies and created the Python 3.12 `.venv-nero`. Revalidate clean process exit using system packages, retain the actual node-initialization failure and resolve recoverable dependency issues before both-arm FK/IK/collision planning. (local)
- [policy] [feat] [计划] 审核技能薄封装通过当前 QuerySemanticPlanBuilder 的左右臂顺序分工及参数替换，完成本版真实证据、双语文档、最新五条日志同步及当前分支提交推送。仿真执行继续通过现有 Provider/Runtime 边界接入。 / Review mixed-arm semantic planning and parameter substitution through the existing QuerySemanticPlanBuilder, then complete evidence, bilingual documentation, latest-five log synchronization and current-branch commit/push. Continue simulated execution behind the existing Provider/Runtime boundary. (local)
- [env] [refactor] [计划] 从 `dual_nero_scene.py` 提取现有原生导入和场景组装函数供预览与后续 Provider 共用，保持原场景组合和相机安装算法。增加 `scripts/validate_nero_sim.py`，在真实 Isaac Articulation 读取完整关节和法兰变换、对照同状态官方 URDF，并记录真实物理步与初姿保持；此项只验证部署与反馈，不计抓取/工艺成功。 / Extract the existing native importer and scene assembly for reuse by preview and future Provider code, retaining the current composition and camera-mount algorithm. Add `scripts/validate_nero_sim.py` to read full native Articulation joints/flange transforms and compare them with the same-state official URDF, recording actual physics steps and posture holding. This verifies deployment and feedback without crediting grasp/process success. (local)
- [env] [fix] [计划] 真实全机器人碰撞诊断仅报新底板 `base_link` 与两侧 `arm_base` 的固定安装接触。SRDF 组合需将这两条已存在固定安装关节的直接相邻关系标为 Adjacent，保留原官方 128 对与所有左右臂之间的碰撞检查。普通单臂组规划未包含底板的这两对静态接触，补充完整模型检查证明具体安装关系后再验收。 / Full-robot collision diagnostics report only the plate-to-arm-base fixed mounting contacts. Project these two existing direct fixed-joint adjacency pairs into the composed SRDF, preserving all 128 upstream pairs and all inter-arm collision checks. Single-arm group planning omitted these static plate pairs, so acceptance also checks the complete model and records the actual mount relationships. (local)

- [env] [fix] [计划] 原生反馈验证两次在 World 构造的渲染更新中超时，栈指向 SimulationContext.render 的 app.update，尚无物理样本。反馈记录器不采集图像，先关闭默认 viewport 更新，保留相同场景和物理接口后重测。 / Two native feedback attempts timed out in the World constructor render update, with no physical samples. Disable default viewport updates for the feedback recorder and rerun the same scene and physics interfaces. (local)
- [env] [feat] [计划] 在 Isaac Adapter 提取可复用的 NERO 原生关节与法兰反馈机制，按官方 URDF 校验完整18关节、双侧有符号夹爪位移和测量位姿。记录器复用该机制，为后续现有 Provider 执行路径提供实测状态，不新增任务生命周期。 / Extract reusable native NERO joint and flange feedback in the Isaac Adapter, validate all18 joints and signed gripper travel against the official URDF, and reuse it in the recorder before Provider execution integration. No new task lifecycle. (local)

### 实际实现与验证 / Implementation and validation

- [env] [feat] [完成] 将官方 NERO dual-arm URDF 与 MoveIt 2.12.4 SRDF、KDL、关节限位和 OMPL 配置组合为 left/right 规划组，保留完整另一臂、左右臂间碰撞以及底板的两条真实固定安装邻接关系；完整模型保留官方128对排除并额外记录2对固定安装相邻关系。MoveIt 验证器实际退出码为0。 / Compose the official dual-arm URDF with MoveIt 2.12.4 SRDF, KDL, joint limits and OMPL for left/right groups, preserving the inactive arm, inter-arm collisions and two verified fixed mounts; retain all128 upstream exclusions and record two mount adjacencies. The MoveIt validator exited with code0. (local)
- [policy] [feat] [完成] 导出参数化 relocate/pour/stir 薄封装，返回现有 SemanticSubtaskRequest 并由现有 Query builder 绑定观测；不增加调度器或生命周期状态。 / Export parameterized relocate/pour/stir facades returning the existing SemanticSubtaskRequest; the existing Query builder binds observations without a new scheduler or lifecycle state. (local)
- [env] [feat] [完成] 提取 NeroArticulationFeedback，从真实 Isaac SingleArticulation 与六个 RigidPrim 视图读取18个关节、速度和六个连杆世界位姿，并使用同一测量关节状态对照编译 URDF FK。 / Extract NeroArticulationFeedback to read18 joints, velocities and six world link poses from native Isaac views, comparing against compiled-URDF FK at the same measured joint state. (local)
- [eval] [exp] [完成] MoveIt/场景/技能相关测试219项通过；规范回归1040项通过、3项跳过；Ruff 与 compileall 通过。完整技能套件当前780项通过、14项失败，HEAD 基线728项通过、同样14项失败，本次增加的52项均通过。 / Pass219 NERO/scene/skill tests and1040 canonical regressions with3 skipped; Ruff and compileall pass. The full skill suite has780 passes and14 failures, identical to HEAD with14 failures while this change adds52 passing tests. (local)
- [eval] [exp] 原生验证目录 out/dual-nero-native-20261211-1718 保留121条测量样本：请求120步，完成120步，PhysX共122步；同状态 FK 峰值误差为 4.32e-7 m 与 8.90e-7 rad。app.close() 返回，但解释器超过4分钟未退出，随后 SIGTERM 终止，外层退出码143；host_exit_status.txt 与报告同时保留该事实。 / Preserve121 native samples in out/dual-nero-native-20261211-1718:120 requested and completed steps,122 PhysX steps, and same-state FK peak errors of 4.32e-7 m and 8.90e-7 rad. app.close() returned, but the interpreter remained alive for more than4minutes and was then terminated with SIGTERM, outer exit143; the report and host_exit_status.txt preserve this outcome. (local)
- [eval] [exp] 官方 SDK/URDF 的 MDH 对照最大差异约 3.86e-8 m / 1.42e-7 rad；官方 MoveIt 双臂规划及完整模型碰撞验证已运行。本轮没有执行 acquire/pour/stir/place，也没有连接或下发真机 CAN 命令，仿真保持和离线规划不能代表抓取、工艺或硬件标定通过。 / Official SDK/URDF MDH comparison differs by about 3.86e-8 m / 1.42e-7 rad; official dual-arm planning and full-model collision validation ran. This version did not execute acquire/pour/stir/place or connect/send CAN commands; posture holding and offline planning do not qualify manipulation or hardware calibration. (local)

### 文件变更详情 / Exact changed files

| 操作 / Action | 文件 / File | 行号 / Lines | 实际变更 / Actual change |
|---|---|---:|---|
| 修改 / Modify | examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/dual_nero_scene.py | L368, L472-L540, L572-L575 | 提取可复用原生场景组装并供预览调用 / Extract native scene assembly and reuse it in preview |
| 修改 / Modify | examples/forge-adapters/isaacsim_lab/tests/test_dual_nero_scene.py | L248-L407 | 场景组装、保留、反馈验证器回归 / Assembly, preservation and feedback regressions |
| 新增 / Add | examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/nero_moveit.py | L1-L413 | 官方双臂 MoveIt 配置与 FK/IK/碰撞/规划 / Official dual-arm MoveIt composition and queries |
| 新增 / Add | examples/forge-adapters/isaacsim_lab/tests/test_nero_moveit.py | L1-L777 | 双臂配置、完整碰撞、MoveIt 调用与失败路径 / Configuration, collision, bindings and failures |
| 新增 / Add | examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/nero_articulation.py | L1-L145 | 原生关节和连杆实测反馈 / Native joint and link feedback |
| 新增 / Add | examples/forge-adapters/isaacsim_lab/tests/test_nero_articulation.py | L1-L369 | 关节映射、限位、位姿和异常回归 / Mapping, limits, poses and failure regressions |
| 新增 / Add | scripts/validate_nero_moveit.py | L1-L360 | 官方 MoveIt 与 SDK/完整模型验证入口 / Official MoveIt and full-model validator |
| 新增 / Add | scripts/validate_nero_sim.py | L1-L284 | Isaac 原生物理步和 FK 反馈记录器 / Native Isaac stepping and feedback recorder |
| 新增 / Add | examples/forge-skills/pick-place-workflow/src/pick_place_workflow/skills.py | L1-L139 | relocate/pour/stir 参数化语义请求 / Parameterized semantic requests |
| 新增 / Add | examples/forge-skills/pick-place-workflow/tests/test_skills.py | L1-L431 | 请求序列化、参数和左右臂分工 / Serialization, parameters and arm assignment |
| 修改 / Modify | examples/forge-skills/pick-place-workflow/src/pick_place_workflow/__init__.py | L121, L195-L197 | 导出三个技能入口 / Export three skill entry points |
| 新增 / Add | docs/forge/LABUTOPIA_NERO_SINGLE_ARM_20261211.md | L1-L46 | 环境、坐标、配置和验证边界 / Environment, frames, setup and evidence boundaries |
| 修改 / Modify | scripts/validate_nero_sim.py | L176 | 删除 Ruff 确认未使用的局部映射 / Remove Ruff-confirmed unused local mapping |

### 关键代码 Diff / Key code diff

    # Before: preview owned importing and stage composition inside _render_preview.
    # After: one Adapter function owns composition and can be reused by simulation providers.
    assembly = assemble_scene(app, config, output_dir)
    stage, links, cameras = (
        assembly[key] for key in ("stage", "link_prim_paths", "camera_specs")
    )

    # MoveIt receives a complete state and seven named targets for the selected arm.
    result = planner.plan_joint_target(side, full_joint_positions, target_joint_positions)

    # Native feedback is compared to compiled URDF FK at the measured q.
    measured = feedback.snapshot()
    evidence = _sample_evidence(urdf, config, joint_names, q_measured, qd_measured,
                                measured["world_poses_numpy"])

    # Task-facing skills keep the existing semantic request and lifecycle.
    return SemanticSubtaskRequest(operation="pour", parameters={"tilt_rad": tilt_rad,
                                  "hold_s": hold_s}, ...)

### 当前阶段边界 / Current phase boundary

下一阶段接入 MoveIt 轨迹到 Isaac 关节控制，并沿现有 Runtime/Provider 路径验证单臂 acquire→process→return；先用可测轨迹和场景反馈证明闭环，再推进左右臂顺序任务。真实硬件和标定仍需设备实测。 / The next stage connects MoveIt trajectories to Isaac joint control and validates single-arm acquire→process→return through the existing Runtime/Provider path, then advances sequential two-arm tasks. Hardware and calibration still require measurements from the actual devices.

### Git 提交 / Git receipt

- Commit: `56e8ca64708ddce2fec9811e9e1d94cfb5dd8468`; Branch: `feature/planning-loop`; 时间 / Time: 2026-12-11 17:57 +0800.
- Push: 成功推送至 `origin/feature/planning-loop`，远端回执 `e618d8c7..56e8ca64`。 / Pushed successfully to `origin/feature/planning-loop`, remote receipt `e618d8c7..56e8ca64`.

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
