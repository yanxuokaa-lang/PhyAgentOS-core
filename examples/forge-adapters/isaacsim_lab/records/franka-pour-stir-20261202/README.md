# Franka 倾倒与玻璃棒搅拌成功流程记录

本目录保存 2026-12-02 的 Franka 单臂成功流程：R05 向 BEAKER 倾倒并原位放回，R03 重复该流程，最后 GLASS_ROD 入杯搅拌并归架。输入、运行证据和原始代码差异保留原内容，代码由 Git 基点加原补丁恢复。

This record preserves the successful Franka single-arm pour/return and glass-rod stir/return task from December 2, 2026. Git history plus the original launch patch preserves the code; copied inputs and compact evidence retain their original contents.

## 来源与历史结果 / Source and recorded result

- 原运行目录 / Original run: out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219
- Git 基点 / Source revision: a4185eb07c82f043b62aa7ed2f72b68f590ae691
- 启动时间 / Launch: 2026-12-02 21:01:43 +08:00；终态 / terminal: 2026-12-02 22:09:03 +08:00。
- 原生任务 / Native task: task_db3462dd73444a09；terminal-summary.json 记录 succeeded、9/9 个 acquire/process/place 阶段成功、最终 possession 为 empty。
- 场景使用 simulator_truth 感知和无液体 Isaac 仿真；这份记录证明该历史场景中的机械流程，液体转移量、真实视觉与硬件结果需要各自的实验。 / Evidence covers the historical simulator-truth, no-liquid mechanical sequence.
- metadata.json 是启动时快照，status 保留原值 prepared；最终结果以 terminal-summary.json 和逐阶段证据为准。 / Launch metadata retains its original prepared status; terminal evidence records completion.

## 保存内容 / Contents

| 路径 / Path | 内容 / Contents |
|---|---|
| recipe.json | 仅逐值提取 metadata.json 的 task_description 和 semantic_subtasks，含原 parameters、allowed_arms 和先后依赖。 / Exact task description and semantic subtask values. |
| inputs/ | input_files 与 input_paths 键的并集，共 21 个普通 UTF-8 文本输入，逐字节复制。 / Byte-identical union of the 21 recorded input files. |
| evidence/ | 下列 10 个原运行证据文件，逐字节复制。 / Ten compact original evidence files. |

~~~text
evidence/metadata.json
evidence/source-changes.diff
evidence/launch-receipt.json
evidence/terminal-summary.json
evidence/phase-evidence.json
evidence/phase-motion-measurements.json
evidence/stir-analysis.json
evidence/lineage-action-summary.json
evidence/live-video-manifest.json
evidence/postprocessing-receipts.json
~~~

inputs/ 包含 launch、host、supervisor 和后处理 Python，command/profile、原任务指令，以及当时的 station、motion、physics、perception、simulator-truth 和 USDA 层文件。compare_stir_travel.py 只列在 input_paths 中，因此也按并集保存。每个文件的原绝对路径由 evidence/metadata.json 的 input_paths 保留。

The inputs retain the original launcher, host wrapper, supervisor, postprocessing helpers, task/configuration files and authored scene layers. Their source paths remain in the unchanged metadata.

## 恢复当时代码 / Restore the recorded source tree

从当前仓库根目录运行下列命令，在 /tmp 建立独立 worktree 并应用原始补丁。这些命令只恢复文件和显示差异，不运行 launch.py、Provider、仿真或机器人动作。

Run from the repository root. This creates an isolated source worktree and applies the original patch without starting a task.

~~~bash
record="$PWD/examples/forge-adapters/isaacsim_lab/records/franka-pour-stir-20261202"
restore_dir=$(mktemp -d /tmp/franka-pour-stir-20261202.XXXXXX)
git worktree add --detach "$restore_dir" a4185eb07c82f043b62aa7ed2f72b68f590ae691
git -C "$restore_dir" apply "$record/evidence/source-changes.diff"
git -C "$restore_dir" diff --stat
~~~

原始 source-changes.diff 含四个文件：Lab 的 phase_motion.py、workflow 的 grasp_task_affordance.py，以及当时并存的 RoboTwin perception_profile.py 和 single_view_perception.py。后两者保留在原补丁中用于说明启动时工作树来源；本次保存没有修改或单独发布这两个 RoboTwin 源码文件。

The patch is the original four-file launch diff. Its two concurrent RoboTwin perception changes remain part of source provenance; this record introduces no RoboTwin source edit.

代码入口均使用现有实现，从仓库根目录定位如下。 / Existing entry points, relative to the repository root:

| 责任 / Responsibility | 代码 / Code |
|---|---|
| Lab acquire/process/place 路径、运动与物理反馈 | examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/phase_motion.py |
| Lab 请求、场景与执行适配 | examples/forge-adapters/isaacsim_lab/src/isaacsim_lab/engine.py |
| 既有倾倒/搅拌工艺参数 | examples/forge-skills/pick-place-workflow/src/pick_place_workflow/operation_parameters.py |
| 观察绑定的既有子任务编排 | examples/forge-skills/pick-place-workflow/src/pick_place_workflow/subtask_executor.py |
| 原补丁中的上游观测绑定 | examples/forge-skills/pick-place-workflow/src/pick_place_workflow/grasp_task_affordance.py |

已有 Tool contracts 位于 examples/forge-skills/pick-place-workflow/contracts/：object.acquire、object.place、object.pour、tool.stir、object.pour_cycle、tool.stir_cycle、manipulation.prepare_cycle，以及 manipulation.grasp_task_affordances、manipulation.prepare_grasp_task_affordance、manipulation.process_features、manipulation.prepare_process_features 查询。recipe.json 沿用这些已有语义与参数；本目录没有新增 Tool API 或另一套 workflow。

## 环境和输入使用范围 / Environment and input use

历史 inputs 保留原绝对路径、scene_revision、实体/传感器引用及 authored simulator-truth 坐标。它们是原运行输入记录，不能直接当成当前场景的新 run 执行。新运行需要独立目录、有效的本机路径/场景配置、当前观察与准备，以及既有 Runtime 的能力、运动验证和取消/停止路径。

Historical paths and scene references identify the recorded scene. A new run requires its own environment, current observation and preparation through the existing Runtime lifecycle.

Isaac Sim/Lula 安装、LabUtopia 外部资产、Franka URDF/robot descriptor、Conda/venv、第三方包及 Provider 环境和凭据由本机外部配置提供，未打包进本记录。USDA 层和 station 配置保留对这些资产的引用。profile.json 保留 simulator_truth 模式，坐标、相机/TCP 变换及工作空间/碰撞/限速等条件由原输入和源码共同定义。

External assets, runtimes and credentials remain external dependencies. The archived authored layers and profiles preserve their original references and frame assumptions.

完整全局与腕部实录位于下列原路径，大小为 54,762,656 字节（约 52.2 MiB），这里只保留 manifest 引用，没有复制视频、artifact 逐帧数据、任务数据库或 host.log。manifest 记录 13,688 帧、60 fps、1920×720，完整解码 exit 0、PTS 最大误差 0。

~~~text
out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219/R05_R03_玻璃棒搅拌_全局与腕部.mp4
~~~

## 静态核对 / Static verification

保存时逐文件核对 inputs/evidence 与原运行字节相等，核对 recipe 两字段与 metadata 等值，读取全部 JSON/YAML，并对 Python 仅做 AST/compile 语法检查，不导入或执行这些脚本。主审已在临时目录用 Git 基点加原始补丁重建四个文件，确认与保存时工作树逐字节相同且语法通过。保存和恢复检查属于静态归档验证，动态成功证据仍来自上述 2026-12-02 原运行。

Copies, recipe equality, JSON/YAML readability and Python syntax were checked statically. Source reconstruction was checked against the original launch diff. These checks preserve the historical evidence; they are not a new dynamic validation.

原始补丁的空行上下文保留 unified-diff 所需的单个空格，按字节相等核对；下列空白检查排除该原始补丁文件。 / The original patch retains blank context-line spaces and is verified by byte equality; the whitespace check excludes that patch artifact.

在原运行目录仍存在时，可从仓库根目录复核归档： / With the source run still present, verify from the repository root:

~~~bash
.venv/bin/python - <<'PY'
import ast
import json
from pathlib import Path
import yaml
record = Path("examples/forge-adapters/isaacsim_lab/records/franka-pour-stir-20261202")
run = Path("out/labutopia-quality-20261202/v18.3.7-r05-r03-stir-15cm-204219")
metadata = json.loads((record / "evidence/metadata.json").read_text())
for name in set(metadata["input_files"]) | set(metadata["input_paths"]):
    source = Path(metadata["input_paths"].get(name, str(run / name)))
    assert (record / "inputs" / name).read_bytes() == source.read_bytes(), name
for saved in (record / "evidence").iterdir():
    assert saved.read_bytes() == (run / saved.name).read_bytes(), saved.name
assert json.loads((record / "recipe.json").read_text()) == {
    key: metadata[key] for key in ("task_description", "semantic_subtasks")
}
for path in record.rglob("*"):
    if path.suffix == ".json":
        json.loads(path.read_text())
    elif path.suffix in (".yaml", ".yml"):
        yaml.safe_load(path.read_text())
    elif path.suffix == ".py":
        source = path.read_text()
        ast.parse(source, filename=str(path))
        compile(source, str(path), "exec")
print("Copies, recipe, JSON/YAML and Python syntax verified; no scripts executed.")
PY
git diff --check -- examples/forge-adapters/isaacsim_lab/records/franka-pour-stir-20261202 ':!examples/forge-adapters/isaacsim_lab/records/franka-pour-stir-20261202/evidence/source-changes.diff'
~~~
