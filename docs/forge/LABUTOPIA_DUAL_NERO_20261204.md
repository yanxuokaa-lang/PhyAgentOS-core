# LabUtopia 桌装双 NERO 场景 / Tabletop dual NERO scene

本场景采用用户确认的桌面安装方式：双基座沿世界 Y 轴相距 600 mm，中央 D435i 光心距桌面 800 mm、垂直向下，两腕各一台 D405。保留原实验台非机器人物品及世界位姿，原 Franka 场景文件独立保留。 / The confirmed layout uses tabletop bases 600 mm apart, one downward D435i 800 mm above the tabletop and one D405 per wrist. Original nonrobot objects retain their paths and poses; the source Franka scene stays separate.

## 配置与归属 / Configuration and ownership

部署配置为 examples/forge-adapters/isaacsim_lab/configs/labutopia-dual-nero.json，实现在 src/isaacsim_lab/dual_nero_scene.py，CLI 在 scripts/build_dual_nero_scene.py。场景组装和相机采集属于 Isaac Lab Adapter，不改变通用任务语义、Coordinator、Runtime 或原 Franka 动作执行器。 / Scene assembly and camera capture belong to the existing Isaac Lab Adapter. Generic task semantics and lifecycle owners remain in their current modules.

| 参数 / Parameter | 当前值 / Value |
|---|---|
| 世界坐标 / World | Z 向上、米 / Z up, meters |
| 桌面 Z / Tabletop Z | 0.7123860691 m |
| 底板原点 / Plate origin | (-0.55, 0, 0.7323860691) m |
| 双基座 / Arm bases | 局部 Y=±0.30 m，roll/pitch=0，yaw=π / local Y=±0.30 m, upright, yaw π |
| 关节 / Joints | 官方 14R+4P / official 14 revolute and 4 gripper prismatic joints |
| 初姿 / Posture | 两臂 joint2=0.6、joint4=1.2 rad，其余臂关节为 0；夹爪 +0.025/-0.025 m / both arms use the configured donor-limit-valid posture |
| D435i 光心 / Optical center | (-0.08, 0, 1.5123860691) m，视线世界 -Z / world -Z view |
| 图像方向 / Image orientation | 横轴平行世界 Y，上方为世界 +X / horizontal parallel world Y, image up world +X |
| 立柱 / Column | XY=(-0.58, 0) m，在两基座间，横梁高于光心 / between bases, boom above optics |
| D405 安装 / Wrist mounting | gripper_base 局部 (0.06, 0, 0.04) m，看向 (0, 0, 0.18) m / local pose toward gripper workspace |

保留官方关节、限位、连杆、惯性与夹爪网格，只替换整机底座及两侧安装固定关节。官方模型外置，不将大资产提交仓库。 / Official joints, limits, links, inertia and gripper meshes are retained; only the chassis and fixed arm mounts change. Large model assets remain external.

~~~bash
# From the repository root; clone only if the checkout is absent.
git clone --branch master https://github.com/agilexrobotics/open_nero.git out/dual-nero-assets/open_nero
git -C out/dual-nero-assets/open_nero rev-parse HEAD
~~~

配置参考版本为 9164ce5b4ced1f0926a18849fc6cf70b392a4e54；每次构建记录实际 checkout Git 版本和源路径。 / The configuration records this reference revision; each build records the actual checkout revision and source paths.

## 相机建模与覆盖 / Camera model and coverage

2026-12-04 读取官方 [RealSense 比较页](https://www.realsenseai.com/compare-depth-cameras/)：D435i 深度视场 87°×58°、彩色 69°×42°，机壳 90×25×25 mm；D405 彩色和深度均为 87°×58°，机壳 42×42×23 mm。当前均输出 848×480，实际 K 从传感器回读。 / The official comparison page retrieved on December 4, 2026 specifies separate D435i depth/RGB FOVs and matching D405 color/depth FOVs. Captures are currently 848×480 with intrinsics read back from the renderer.

D435i 使用分别建模的共址 RGB 和深度理想针孔相机。depth_m.npy 保留深度相机像素网格，未配准到 RGB；用 depth_intrinsics_matrix 反投影深度，用 rgb_intrinsics_matrix 投影 RGB；兼容字段 intrinsics_matrix 指向深度 K。该预览不模拟真实 RGB/双目偏移、畸变、噪声、IMU 或测距有效性。 / The D435i uses separate co-located ideal RGB and depth render cameras. Depth stays on its own pixel grid; use its K for back-projection and RGB K for color projection. Hardware offsets, distortion, noise, IMU and depth validity are outside this geometry preview.

相机光学统一采用 USD focalLength=24，并按各自视场设置配套 aperture；校准文件同时保存原始 USD 光学属性。先前过小的 USD focalLength=0.24 虽比值正确，实测图像却比名义 K 预测的视野窄约一倍，故最终验收还需将画面内已知几何投影与 K 对照。 / Cameras use USD focalLength=24 with matching apertures and record the raw USD optics. The earlier tiny focalLength=0.24 produced an observed view roughly twice as narrow as nominal K predicted despite correct ratios. Final rendering therefore checks known scene geometry against image projection.

在距桌面 0.80 m 处，深度足迹约为 Y 1.52 m × X 0.89 m；RGB 约为 Y 1.10 m × X 0.61 m。原试剂区约跨 Y=±0.592 m，故该高度 RGB 会裁掉最外瓶区；瓶顶越高，覆盖越窄。不能以深度足迹声称 RGB 完整覆盖。中央操作区位于较窄 RGB 范围内，具体遮挡通过真实渲染检查。 / At 0.80 m, nominal depth covers about Y 1.52 m × X 0.89 m, and RGB about Y 1.10 m × X 0.61 m. The original reagent zone spans Y=±0.592 m, so outer bottles exceed the RGB footprint, especially at their tops. Actual occlusion is checked in rendered captures.

立柱留在两基座间，横梁和机壳在光心后方，不横穿垂直向下光轴。腕部支架是可配置安装包络，尚未实测标定，也不是定型可打印 STL。 / The column stays between the bases, while the boom and housings sit behind the downward optics. Wrist brackets are configurable installation envelopes pending measurement.

原源场景的灯光均为隐藏状态；首轮实际渲染因此得到有效深度但全黑 RGB。预览在新增 DualNeroRig 下加入可配置中性 DomeLight，强度由 preview_lighting.dome_intensity 控制，原灯光和非机器人物品保持不变。RGB 若空间恒定（包括全黑）会报错；各相机与旁观图保存均值、标准差和像素范围供检查。 / The source scene hides its lights, which produced valid depth but black RGB in the observed preview. A configurable neutral DomeLight under the new rig supplies preview illumination without modifying source lights or objects. Spatially constant RGB is rejected, and image statistics accompany the captures.

暂停初姿的腕部图像中央及左侧光路可见，夹爪占右侧及部分上下边缘；当前视锥主要朝背景和桌缘，尚未捕获工作物。该图用于安装/遮挡检查，不能证明动作位姿下的腕部物体感知；后续应在实际作业姿态检查覆盖和实际安装标定。 / The paused initial wrist view is open centrally and to the left, with gripper geometry on the right and parts of the upper/lower edges. Its current cone mostly sees background and the table edge, without a workpiece. It demonstrates installation and occlusion only; task-pose coverage and physical mount calibration remain separate checks.

## 验证与运行 / Validation and execution

以下命令从仓库根目录执行，每次使用新的输出目录。 / Run from the repository root with a fresh output directory.

~~~bash
PYTHONPATH=.:examples/forge-adapters/isaacsim_lab/src \
  .venv/bin/python -m pytest -q \
  examples/forge-adapters/isaacsim_lab/tests/test_dual_nero_scene.py

# Compile official URDF/FK without Isaac Sim or a GPU.
.venv/bin/python examples/forge-adapters/isaacsim_lab/scripts/build_dual_nero_scene.py \
  --compile-only --output-dir /tmp/dual-nero-compile-NEW

# Real headless capture in the installed Isaac Sim 5.1 environment.
env OMNI_KIT_ACCEPT_EULA=YES PYTHONPATH=. \
  /home/yanxu/miniconda3/envs/labutopia/bin/python \
  examples/forge-adapters/isaacsim_lab/scripts/build_dual_nero_scene.py \
  --output-dir out/dual-nero-preview-NEW

# Optional GUI preview; same capture procedure, no task motion.
env OMNI_KIT_ACCEPT_EULA=YES PYTHONPATH=. \
  /home/yanxu/miniconda3/envs/labutopia/bin/python \
  examples/forge-adapters/isaacsim_lab/scripts/build_dual_nero_scene.py \
  --gui --keep-open --output-dir out/dual-nero-gui-NEW
~~~

OMNI_KIT_ACCEPT_EULA=YES 为本机已接受的 Isaac Sim 许可提供非交互运行环境。可用 --asset-root 指定外置模型，--config 指定部署配置。 / The EULA variable supplies the locally accepted license choice for noninteractive startup. Asset and configuration paths are CLI-overridable.

离线测试覆盖双关节链保持、FK、关节限位、桌装间距、俯视姿态、RGB/深度光学区分、USD 挂载和物品保持比较。只有外置官方模型专测在模型缺失时跳过，其余使用自包含 fixture。 / Offline tests cover retained chains, FK, limits, mounting, optics, USD parenting and preservation comparison. Only the external official-asset test skips when its checkout is absent; other tests use self-contained fixtures.

构建成功后检查这些文件： / Inspect these outputs:

- build_metadata.json：实际官方版本、关节数、间距、暂停状态、时间起止和 physics_steps=0。 / Actual revision, joints, spacing and paused zero-step state.
- dual_nero_scene.usda、dual_nero_robot.usda、dual_nero_tabletop.urdf：独立生成场景与机器人。 / Generated scene and robot assets.
- global_rgbd/、left_wrist_rgbd/、right_wrist_rgbd/：分别包含 rgb.png、depth_m.npy、calibration.json。 / Three logical captures with depth and calibration.
- overview.png：独立旁观相机的布局预览，不属于三台物理相机。 / A separately labeled spectator view of the physical layout.
- preservation_report.json：原非机器人 prim 的类型、属性、关系与世界变换差异。 / Preservation comparison for original nonrobot prims.

路径或网格缺失时核对外置 open_nero 与 LabUtopia 源引用；isaacsim 导入失败时使用上述 labutopia 环境；若帧缺失，查看异常与 Kit 日志，不能将编译成功当作渲染成功。原场景保持失败会留下具体 prim 差异。 / Resolve missing assets against the external checkout and source scene references. Use the labutopia environment for Isaac. Missing frames and preservation mismatches remain explicit failures with output evidence.

入口在暂停时间线上按 FK 写入初姿，不执行物理步、双臂任务或硬件动作。关闭 GUI 即停止预览，无后台控制器或硬件连接。几何和相机预览通过后，后续运动仍需单独验证碰撞、TCP、外参和控制。 / The builder authors FK initial poses on a paused timeline and starts no physics, task or hardware motion. Closing the GUI stops the preview. Motion qualification remains a separate collision, TCP, extrinsic and control task.

## 2026-12-04 实测记录 / Observed validation

- 离线新场景测试 19 passed；主会话合并运行新场景、CLI、profile 回归共 37 passed。 / Scene tests pass 19 cases; the parent reports 37 passing cases across scene, CLI and profile regressions.
- out/dual-nero-preview-20261204-1459 已生成完整总览、三相机 RGB/深度和校准；1799 个原非机器人 prim 保持，时间 0.0→0.0 s，physics_steps=0，timeline_playing=false。 / Run1459 produced the full overview and three camera captures, preserving1799 original nonrobot prims with no elapsed simulation time or physics steps.
- 该轮 operation mat 的 Y 宽度 0.44 m，在 0.80 m 深度及 fx=616.9238 下预测 339.31 px，实际图像约 340 px，与修正后的光学参数一致。 / The 0.44 m operation mat predicts339.31px at depth0.80m and fx616.9238; the image measures about340px after the optics correction.
- 完整总览可见桌装双臂、600 mm 间距底板、中间立柱及俯视 D435i 横梁；RGB 外瓶裁切和腕部遮挡见上述覆盖说明。 / The overview shows both tabletop arms, mounting plate, column and downward D435i boom; RGB cropping and wrist occlusion remain as described above.
- 1459 在保存成功结果并输出 JSON 后，解释器原生清理退出 139，因此不能将它标为完整命令通过。后续将 Kit/USD 对象限制在内部 helper，并在 Kit 关闭前销毁相机和回收引用；out/dual-nero-preview-20261204-1510 已再次完成渲染、app.close和main JSON输出，但解释器退出等待超过3分钟，43线程且主线程futex等待。因此最新命令退出仍未通过，不能声称清理问题已修复。 / Run1459 saved valid output but exited139 during native cleanup. After helper-local reference cleanup, run1510 completed rendering, app.close and JSON output, then hung for more than3minutes at interpreter exit with43threads and the main thread waiting on futex. Process-exit acceptance still fails; teardown is not claimed fixed.

1510复核仍保留1799个原prim、25个link、三逻辑采集、时间0→0与零物理步。卡住后由SIGTERM终止，真实退出143。无NumPy/SciPy预导入、无场景、URDF或Camera的bare SimulationApp也在close返回后卡住，150秒timeout退出124，日志/tmp/nero-shutdown-bare.log；带NumPy/SciPy的最小复现亦124。当前只能验收静态场景和采集产物，不能验收完整进程退出；没有修改SDK或强制退出掩盖错误。 / Run1510 preserves1799 prims,25links and3captures at zero simulated time, but is terminated withSIGTERM, exit143. A bare SimulationApp without scientific preimports or scene also hangs after close and times out after150seconds with124; the NumPy/SciPy variant reproduces it too. Static artifacts are accepted, while full exit remains unresolved without SDK changes or forced-exit masking.
