# Franka 流程保存与 NERO 双臂参数化技能迁移分析

日期：2026-12-04。范围：保存已成功的 Franka 抓取、放置、倾倒、玻璃棒搅拌与归位流程，分析复用及迁移；本轮不新增控制接口，不启动仿真或硬件。

## 1. 结论与决策建议

可以实现，而且现有代码已经具备大部分语义与参数化基础。建议沿用现有 `SemanticSubtaskRequest`、Query、准备、执行和回执链，在其上增加易用的函数入口；底层通过 NERO Provider 替换 Franka 专用运动与反馈实现。

`move_to` 适合作为运动层的一个能力。抓取、倾倒、搅拌应保留各自的对象关系、工艺目标、持物状态和结果判断。把九阶段录制坐标直接串成多次绝对 `move_to`，不能解决换瓶子、换玻璃棒、换位置和换机器人后的几何及反馈问题。

推荐分两步落地：先验证“同一语义请求，换对象参数/观测仍能完成”，再接 NERO 单臂，最后扩展双臂协同。双臂硬件上轮流使用一只手，与两手共同完成一个接触工艺，是两个不同的验收目标。

## 2. 已保存的成功流程

归档目录：`examples/forge-adapters/isaacsim_lab/records/franka-pour-stir-20261202/`。

- `README.md`：来源、恢复命令、依赖、代码入口、验证方式。
- `recipe.json`：从原 metadata 逐值提取的三子任务及其依赖和参数。
- `inputs/`：21 个历史输入，含启动/后处理脚本、任务请求、机器人/场景层、运动/物理/感知配置。
- `evidence/`：10 个精简证据，含原始源码补丁、启动和终态回执、逐阶段/运动/录像核对结果。
- 源码恢复依据：Git 基点 `a4185eb07c82f043b62aa7ed2f72b68f590ae691` 加原 `source-changes.diff`，保留四个文件的完整启动差异。

2026-12-02 22:09:03（上海时间）原任务 `task_db3462dd73444a09` 成功：R05 抓取/倾倒/归位、R03 抓取/倾倒/归位、玻璃棒抓取/搅拌/归架共九个物理阶段成功，最终空夹。原始录像为 13,688 帧，完整解码和时间戳检查通过。

**证据范围**：该运行使用 `simulator_truth` 感知和无液体 Isaac 仿真。它验证该场景的机械动作与任务链，尚未验证真实全局相机感知、NERO 硬件、液体转移量或混合质量。录像只在归档中保留路径和 manifest，未将大视频、逐帧数据或数据库加入 Git。

原录像路径：

```text
out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219/R05_R03_玻璃棒搅拌_全局与腕部.mp4
```

归档启动脚本保留原环境路径、场景引用和配置读取方式。它们用于追溯历史运行；新运行应通过当前 Runtime 获取新观测和新准备，不直接重放历史启动脚本。

## 3. 现有代码已经有哪些可复用部分

以下行号基于本轮保存时源码。

| 能力 | 当前实现与位置 | 复用判断 |
|---|---|---|
| 任务语义请求 | `examples/forge-skills/pick-place-workflow/src/pick_place_workflow/semantic_task_creation.py` L35–80：`SemanticSubtaskRequest` | 已有对象类别/选择器、传感器、新鲜度、依赖、工艺参数、手臂意图和返回目标字段 |
| 工艺参数 | 同目录 `operation_parameters.py` L13–47 | 倾倒有角度/保持时间；搅拌有半径/深度/圈数/时间/方向，已有参数校验 |
| 子任务链 | 同目录 `subtask_executor.py` L200–216 | `relocate` 为准备→抓取→放置；`pour/stir` 增加持物准备→工艺→归位准备 |
| 放置相对几何 | `examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py` L820–826 | 用目标物体位姿和实测 TCP-物体关系求 TCP 目标 |
| 倾倒/搅拌轨迹几何 | 同文件 L829–906 | 根据工具特征、杯口/工艺坐标和参数生成轨迹；数学关系可复用，当前仍封装于 Lab Provider |
| 手臂与协作声明 | `PhyAgentOS/forge/manipulation.py` L70–73、L274–364、L390–431 | 已有单臂/择臂/双臂声明及 assignment/group 数据结构；group 明确只是绑定，不能据此认定协同执行已实现 |

目前 Lab Provider 在 `phase_motion.py` L76–103 明确仅接受 `single_arm` 和 `allowed_arms=["franka"]`。`IsaacPhaseMotion` L1054–1132 使用 Franka Lula 配置、Panda 连杆/夹爪与 Isaac 接触反馈。更改 arm 名称不能让它控制 NERO。

因此，当前适合先整理和复用已存在的接口，而非另写一套抓取/工艺生命周期。本轮仅保存与分析，不移动已有运动代码、不改已有 Tool contract。

## 4. 建议的函数表达与边界

### 4.1 对调用者暴露任务语义

下面是**拟议的便捷封装示意，尚未实现为可调用 API**。实际入口应把这些参数转换成现有语义请求，交给现有任务链。

```python
relocate(object="R05", destination="bottle_rack_slot_05", arm="left")

pour(source="R05", receiver="BEAKER", arm="left",
     tilt_rad=1.0, hold_s=2.0, return_to="origin")

stir(tool="GLASS_ROD", receiver="BEAKER", arm="right",
     radius_m=0.009, depth_m=0.04, turns=2.0,
     duration_s=4.0, direction="ccw", return_to="origin")
```

`relocate/pour/stir` 对应现有语义操作。`arm`、`return_to` 是拟议便捷字段，需映射到已存在的 `semantic_intent.allowed_arms` 与经准备验证的返回目标。不能将 `return_to=origin` 理解为历史世界坐标永远有效：占用、支撑、手中物体关系变化后仍需重新准备。

若业务需要独立 `pick`、`place`，可组合已有 `object.acquire`、`object.place`。拆开调用时，持物关系和动作回执仍由现有 Runtime/Gateway 管理，不能由 Python 局部变量冒充真实持物事实。

原配方请求的倾倒参数为 1.0 rad、2.0 s；搅拌为 9 mm 半径、40 mm 深度、2 圈、4 s、逆时针。它们是任务输入。当前 Provider 含入杯预留圈数、限速与实际执行时间，原运行测得工艺约 2.236136 圈/5.866667 s；封装时应分别报告请求值和测量值。

### 4.2 三层责任

```text
任务/配方：对象、目的地、操作、工艺参数、先后依赖、手臂偏好
    ↓
现有语义能力链：新观测→特征/抓取候选→准备→执行→反馈/归位/结算
    ↓
机器人 Provider：坐标变换、IK、碰撞/轨迹、夹爪、控制器、传感反馈
```

- 通用层拥有对象引用、工艺语义、结果与错误阶段，不接受 SDK handle、USD prim 路径或硬件控制对象。
- Provider 拥有机器人模型、TCP、夹爪和设备驱动；几何计算先沿用现有实现，待第二个 Provider 的真实共性明确后再提取共享函数。
- Coordinator 继续拥有任务、revision 与任务结算；Runtime/Gateway 继续拥有动作、持物、取消和执行结算。便捷封装不创建新调度器或影子状态机。
- 观测、候选、准备和执行回执必须来自一致的场景/标定关系；已有 freshness 与引用校验继续使用，不额外增加 hash、冻结副本或新门禁。

### 4.3 哪些参数由谁提供

| 来源 | 需要提供的内容 | 换对象/机器人时如何变化 |
|---|---|---|
| 任务调用者 | 对象/接收容器/返回点的语义选择、操作、手臂偏好、工艺数值 | 更换标签、目标或数值即可表达任务，不手填每个路点 |
| 感知与几何估计 | 当前 6D 位姿、抓取候选、瓶口/杯口/棒尖/轴线、尺寸、置信与观测来源 | 每个对象实例测量或结合已知模型估计 |
| 抓取后的反馈 | 实际持物变换、滑移/接触状态、工艺期间位置变化 | 由运行时更新，不能一直沿用抓取前估计 |
| 部署配置 | 机器人模型、双臂基座、TCP、夹爪开度/力范围、碰撞几何、速度/加速度及控制协议 | Franka→NERO 时更换，由 Provider 消费 |

“跨物体”首先指支持的可供性与尺寸范围：可被夹持的瓶子、有可测开口的杯子、有可测工作端的棒状工具。仅换标签无法让同一轨迹处理任意形状、重量、材质。超出夹爪范围、不可达、开口不明或测量不足，应在准备阶段给出明确结果。

## 5. 中间全局相机怎样支撑双臂

中央全局相机可以作为共同观测入口。是否足够，需要用实际 NERO 装配和对象验证，当前未知相机是 RGB-D 还是 RGB、是否随躯干运动、夹爪类型，以及是否有腕部/力反馈。

约定 `T_A_B` 将 B 坐标表示变换到 A；W 是共同工作坐标系，C 是相机，B_L/B_R 是左右臂基座，O 是物体：

```text
T_B_L_O = inverse(T_W_B_L) · T_W_C · T_C_O
T_B_R_O = inverse(T_W_B_R) · T_W_C · T_C_O
T_W_TCP_target = T_W_O_target · inverse(T_TCP_O_measured)
```

必须确定相机内参/畸变、深度尺度或其他尺度来源、相机与共同基座的外参、左右臂基座关系、各自 TCP/夹爪标定以及图像和关节状态时间关系。相机或基座会动时，相关外参应随状态更新。固定外部相机采用对应的 eye-to-hand/机器人-世界标定配置，不直接套用腕部 eye-in-hand 公式。

RGB-D 可提供深度，但透明玻璃棒、杯沿和反光区域仍需实测有效性；RGB 相机需要已知几何、标记、多视角或其他方式提供度量尺度与姿态。不能仅凭单张 RGB 图中的中心像素决定三维抓取和入杯深度。

中央相机容易被手臂、瓶身和杯壁遮挡。先验证它能否稳定获得抓取、棒尖/杯口和持物变化；利用已有夹爪、关节或力反馈补充执行判断。如果测量表明确有持续遮挡，再增加腕部视角或调整取景，不预先假定必须购买第二相机。

建议第一阶段使用固定在桌面上的杯子与支架，中央相机只需估计静态工艺框架；杯子由另一只手持住的阶段，需要跟踪接收容器的实时位姿，难度和恢复方式随之增加。

## 6. 从单臂到双臂的具体实现路线

### A. 保留现有成功版本（本轮）

保存原源码补丁、输入、配方、回执和录像索引，提交成功流程相关源码与现有测试。验收是文件可恢复、输入可读和相关离线测试通过；动态证据仍引用 2026-12-02 原运行。

### B. 为现有请求增加薄封装

先以现有 Franka Provider 验证 `relocate/pour/stir` 便捷函数只生成现有语义请求。将当前 R05→R03→玻璃棒流程表达为对象选择和依赖；不把文件路径、观察坐标或 SDK 类型放进公共参数。

验收：原配方不变可通过；更换瓶子位姿/直径、玻璃棒长度和杯子位置后，准备依据新几何重新计算；缺特征、过期观测、不可达和碰撞仍能正确拒绝。此阶段再决定是否从 `phase_motion.py` 提取纯几何模块，避免提前重构整个 Provider。

### C. 接入 NERO Provider，先一只手

核对实际型号、关节方向/单位/限位、URDF/碰撞模型、TCP、夹爪接口和反馈，接到现有 capability discovery、prepare/execute/cancel 路径。先进行模型与无动作 FK/IK/碰撞验证，再在授权环境中试执行。

验收：同一语义配方可切换测试 Provider；更换机器人后调用者结构不变。无解、超限、错误标定、对象不支持等结果在运动前显式返回。另一只手停在已知位置，并始终包含在碰撞场景中。

### D. 两臂轮流完成任务与择臂

先让左臂倾倒归位、右臂搅拌归架，两臂按依赖依次执行。之后增加根据可达性/碰撞/占用选择左或右臂的策略。默认不并行争用共同工作空间。

验收：左右臂分别成功，资源占用明确；另一臂、夹持物、支架和桌面均进入碰撞检查。任务失败后仍能定位持物在哪只手，取消不会变成无条件松夹。

### E. 两手协同同一个工艺

例如左手持杯、右手搅拌。现有 `SubtaskSpec` 以一个 source binding/持物链为核心，`CoordinationGroup` 仅为数据绑定，需要补足多对象角色、两条持物关系、相对工艺坐标和真正的组执行/停止机制。先明确这些语义再扩展必要接口。

双臂 Provider 负责共享场景、双臂及载荷碰撞、时间耦合轨迹和两控制器反馈。已有 Coordinator/Runtime 保持单一生命周期所有者。两个线程分别调用 `move_to`，或只设 `coordination_mode=bimanual`，均不足以完成这些责任。

验收包括一臂失败/通信中断时的整组停止、保持夹持、状态核对和授权恢复；不自动张开夹爪或使用旧相对位姿盲目重试。先空载/无液体验证，再按实际用途测量倾倒量与混合结果。

## 7. 最小有效验证集合与失败分支

| 场景 | 预期行为与证据 |
|---|---|
| 同一任务，换对象位置/尺寸 | 新观测→新特征→新准备；目标/轨迹随几何变化，记录实际末端和对象误差 |
| 同一语义请求，换 Provider | 调用者不含 Franka/USD/SDK 细节；对等成功/不支持结果由适配器投影 |
| 全局图像失效、遮挡或外参错误 | 观测/标定未满足准备要求时不开始新动作；执行中按已有停止/恢复边界处理 |
| IK 无解、开口/棒尖未知、夹爪尺寸不符 | 明确指出准备失败阶段，不转换成默认坐标或伪成功 |
| 抓取滑移、持物关系改变 | 更新实测持物关系并重新准备；不可确认时保留 unknown/失败事实 |
| 双臂交叉/载荷接近 | 在共同场景中检查时序及碰撞；单臂路径分别安全不作为整组安全证据 |
| 取消、通信超时、一臂故障 | 终止相关运动，保留持物，记录最后可信状态；恢复从已确认边界开始 |
| 倾倒/混合工艺结果 | 机械轨迹回执与体积/混合质量测量分别验收，不能互相代替 |

先复用现有普通测试、错误码、准备与取消路径；仅在确有上述失败且现有机制无法表达时补实现，不新增推测性的门禁或复核系统。

当前可运行的离线回归（不启动 Isaac 或机器人）：

```bash
PYTHONPATH=examples/forge-adapters/isaacsim_lab/src:examples/forge-skills/pick-place-workflow/src .venv/bin/python -m pytest -q examples/forge-adapters/isaacsim_lab/tests/test_phase_motion.py examples/forge-adapters/isaacsim_lab/tests/test_compile_live_video.py
PYTHONPATH=examples/forge-skills/pick-place-workflow/src .venv/bin/python -m pytest -q examples/forge-skills/pick-place-workflow/tests/test_grasp_task_affordance.py tests/test_planning_source_assembly.py
```

归档逐文件核对、JSON/YAML/Python 语法检查及原补丁恢复命令见归档 README。未来 NERO 和真实视觉的测试需在对应 Provider 与硬件确定后补充；上述现有回归不作为它们已集成的证据。

## 8. 下一轮实施前需确定的硬件信息

1. 实际 NERO 双臂整机型号、固件/驱动、URDF 和连接方式；当前仓库的 Franka 控制器不能直接复用。
2. 中央相机型号，RGB 或 RGB-D、固定或随躯干运动、数据时间戳与可用标定。
3. 左右末端类型、开度/力控制与状态反馈，以及可用的腕部视角/力传感器。
4. 第一轮目标：两臂轮流操作，还是左持杯右搅拌；建议先轮流完成现有配方。

这些信息影响 Provider 和感知选型，不影响本轮保存流程或参数化可行性结论。

## 9. 外部技术参考与使用范围

- AgileX 官方 NERO 7-DoF 产品资料：用于确认 NERO 产品系列，实际驱动/模型仍以所用硬件发布资料为准。
  `https://global.agilex.ai/products/nero-7-dof-humanoid-robot-arm`
- OpenCV `calib3d` 的相机、手眼和机器人-世界标定说明：用于区分相机位置和变换约定。
  `https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html`
- MoveIt Planning Scene 与多规划组说明：参考机器人状态、环境、附着物和多臂规划组织，不代表本项目必须引入 MoveIt。
  `https://moveit.picknik.ai/main/doc/examples/planning_scene/planning_scene_tutorial.html`
  `https://moveit.picknik.ai/main/doc/examples/dual_arms/dual_arms_tutorial.html`

English summary: preserve the proven single-arm source and evidence; expose a thin semantic facade over existing requests; retain measured object/tool-relative geometry; replace robot-specific mechanisms through a NERO Provider; validate one arm before sequential dual-arm use and true coupled manipulation. The existing simulator-truth, no-liquid success does not establish real-camera, NERO hardware or liquid-process performance.
