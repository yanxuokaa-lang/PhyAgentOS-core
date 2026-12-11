# NERO 官方规划器接入与验证 / Official NERO planner integration

2026-12-11，当前分支 `feature/planning-loop`。

参数化入口由 `pick_place_workflow.skills` 提供，返回现有 `SemanticSubtaskRequest`。QuerySemanticPlanBuilder 负责根据本轮观测绑定对象，Runtime 与 Coordinator 保持准备、执行、取消、恢复和结算所有权。Isaac Adapter 负责官方机器人模型、MoveIt 规划和原生仿真反馈。 / The skill facade returns existing semantic requests. Current observations are bound by QuerySemanticPlanBuilder, lifecycle remains owned by Runtime and Coordinator, and the Isaac Adapter owns official model composition, MoveIt planning and simulator feedback.

## 本机环境 / Local environment

| 进程 / Process | 环境 / Environment | 用途 / Purpose |
|---|---|---|
| PAOS 主机 / Host | `.venv`, Python 3.13 | 任务语义与 Runtime / semantics and Runtime |
| ROS Jazzy / MoveIt | `.venv-nero`, Python 3.12 | 官方 FK/IK/碰撞规划 / official FK, IK and collision planning |
| Isaac Sim 5.1 | `labutopia`, Python 3.11 | 原生物理、关节与场景反馈 / physics, joints and scene feedback |

ROS 系统库通过 apt 安装。`.venv-nero` 使用系统 Python 创建并启用 `--system-site-packages`，可读取 ROS 的二进制 Python 扩展。 / ROS system libraries are installed through apt. The dedicated environment uses the system interpreter and system-site-packages to load ROS binary Python extensions.

```bash
cd /home/yanxu/PhyAgentOS-forge
source /opt/ros/jazzy/setup.bash
source .venv-nero/bin/activate
source out/dual-nero-assets/nero-ros-ws/install/local_setup.bash
python --version
python -c "from moveit.planning import MoveItPy; import pyAgxArm; print('imports_ok')"
```

官方配置来自 AgileX 的 `agx_arm_sim/Moveit2/nero_gripper_moveit_config`，机器人源来自 `open_nero`，SDK 来自 `pyAgxArm`。实际 checkout 版本随每次验证产物保存。 / Configuration is sourced from AgileX agx_arm_sim, the tabletop model from open_nero, and the SDK from pyAgxArm. Each validation records the actual checkout versions.

## 坐标与模型 / Frames and model

MoveIt 位姿使用编译 URDF 的 `base_link` 坐标，世界变换来自部署配置 `base_origin_m`。两侧 arm_base 安装位姿和关节轴沿用编译模型。完整状态包含 14 个臂关节与 4 个夹爪关节，规划时另一臂保留在共同碰撞模型中。 / MoveIt uses the compiled URDF base_link frame, transformed into the scene through base_origin_m. The full state contains both arms and both grippers, retaining the inactive arm in the shared collision model.

SDK `fk()` 使用的末端轴系与 URDF `link7` 对应。夹爪法兰还包含官方固定关节 `gripper_flange_joint`，其 origin 为 xyz `[0.032, 0, -0.0235]`、rpy `[-1.5708, 0, -1.5708]`。接入时通过模型中的固定变换转换轴系。 / SDK FK corresponds to the URDF link7 frame. The gripper flange adds the official fixed-joint transform shown above and must be transformed through that model relationship.

`out/dual-nero-sdk-20261211/sdk-flange-frame-comparison.json` 保存三个关节姿态的比较。法兰到 SDK 轴系的变换变化小于 `2e-8 m` 与 `4.6e-8 rad`。这是离线模型一致性证据。硬件标定仍需实际设备测量。 / The comparison records three joint states with changes below the stated bounds in the flange-to-SDK transform. This is offline model evidence. Hardware calibration requires device measurements.

## 执行顺序与证据 / Execution order and evidence

1. 用参数化函数生成现有请求，验证对象标签、类别、工艺参数和左右臂选择进入当前 Query/准备链。 / Generate existing requests and verify label, category, process and arm selection through current Query and preparation paths.
2. 组合官方 SRDF、KDL、关节限位和 OMPL 配置，验证双侧 FK/IK、完整状态及碰撞规划，并验证进程正常退出。 / Compose official configuration and validate both-arm FK/IK, full state, collision planning and normal process exit.
3. 在真实 Isaac Articulation 初始化模型，读取关节和连杆变换，对照同一关节状态的 URDF，并记录实际物理步与保持行为。 / Initialize the native Articulation, compare measured joints/link transforms against same-state URDF FK, and record real physics stepping and holding.
4. 通过既有 Provider 接口完成一臂抓取、工艺与归位，保留新观测、新准备和每阶段反馈。 / Complete a single-arm acquire/process/place cycle through existing Provider interfaces with fresh evidence.
5. 依据依赖顺序验证左右臂分工，再推进持杯与搅拌的协作语义和整组执行。 / Validate sequential arm roles, then advance shared hold-and-stir semantics and group execution.

官方 joint_limits.yaml 当前禁用加速度限位。默认验证记录几何路径，带时间轨迹需要显式提供有来源的仿真加速度配置。 / Upstream joint_limits.yaml disables acceleration limits. Default validation records geometric paths. Timed trajectories require an explicitly sourced simulation acceleration configuration.

SDK 的真机控制通过实际 CAN 设备反馈验证。当前离线规划证据、仿真物理步和硬件回执分别记录。 / Physical SDK control is verified against available CAN devices. Computation, simulated physics and hardware receipts retain their own evidence.
