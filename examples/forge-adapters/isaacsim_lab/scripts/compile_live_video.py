"""Export one LabUtopia run's recorded phase attempts, including failed attempts."""
import argparse
import json
import sqlite3
import subprocess
import tempfile
from fractions import Fraction
from pathlib import Path

PREFIX = "artifact://labutopia/phase-video/"


def task_records(run):
    report = run / "acceptance.json"
    if report.exists():
        return json.loads(report.read_text()).get("tasks", [])
    database = run / ".paos/agent_tasks/tasks.sqlite3"
    if database.exists():
        with sqlite3.connect(database.as_uri() + "?mode=ro", uri=True) as db:
            return [json.loads(row[0]) for row in db.execute("SELECT record_json FROM agent_tasks")]
    return []


def video_refs(value):
    if isinstance(value, str) and value.startswith(PREFIX):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from video_refs(item)
    elif isinstance(value, list):
        for item in value:
            yield from video_refs(item)


def collect_clips(run, tasks):
    directory = run / "artifacts/labutopia/phase-video"
    files = {PREFIX + f.name: f for f in directory.glob("*.mp4")}
    actions = sorted(((action, task) for task in tasks for revision in task["revisions"]
                      for action in revision["execution_records"]
                      if action["tool_id"] == "manipulation.execute_subtask"),
                     key=lambda item: item[0]["created_at"])
    seen = set()
    clips = []
    missing = []
    for action, task in actions:
        response = (action.get("response") or {}).get("data") or {}
        result = (response.get("result") or {}).get("subtask_result") or {}
        for index, receipt in enumerate(result.get("receipts", [])):
            for ref in video_refs(receipt):
                if ref in seen:
                    continue
                seen.add(ref)
                if ref not in files:
                    missing.append(ref)
                    continue
                clips.append({"ref": ref, "path": str(files[ref]), "task_id": task["task_id"],
                              "node_id": action["node_id"], "action": action["record_id"],
                              "action_created_at": action["created_at"], "receipt_index": index,
                              "tool_id": receipt.get("tool_id"), "receipt_status": receipt.get("status"),
                              "order_source": "execution_receipt"})
    # The worker closes the local phase file before returning its receipt. If that
    # return is interrupted, preserve the recording between its serial neighbours.
    for ref in sorted(files.keys() - seen, key=lambda r: (files[r].stat().st_mtime_ns, r)):
        path = files[ref]
        closed = path.stat().st_mtime_ns
        index = next((i for i, item in enumerate(clips)
                      if Path(item["path"]).stat().st_mtime_ns > closed), len(clips))
        clips.insert(index, {"ref": ref, "path": str(path), "receipt_status": None,
                             "order_source": "local_clip_close_time", "mtime_ns": closed})
    return clips, missing


def probe(path):
    data = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_streams", "-show_packets",
        "-show_entries", "stream=codec_name,width,height,pix_fmt,level,r_frame_rate,time_base,nb_frames:"
        "packet=pts", "-of", "json", str(path)]))
    stream = data["streams"][0]
    times = sorted(int(packet["pts"]) for packet in data["packets"])
    fps = Fraction(stream["r_frame_rate"])
    tick = Fraction(stream["time_base"])
    if not times or len(times) != int(stream["nb_frames"]):
        raise ValueError(f"Incomplete video frame index in {path}")
    # Integer packet ticks avoid treating decimal display rounding as frame jitter.
    period_ticks = 1 / (fps * tick)
    deviation = max(abs(t - i * period_ticks) for i, t in enumerate(times))
    if deviation > 1:
        raise ValueError(f"Nonuniform frame timestamps in {path}")
    return {**stream, "frames": len(times), "pts_max_error_s": float(deviation * tick)}


def export(run, output):
    tasks = task_records(run)
    clips, missing = collect_clips(run, tasks)
    manifest = {"tasks": [{"task_id": task["task_id"], "status": task["status"]} for task in tasks],
                "clips": clips, "missing_recordings": missing, "unreadable_recordings": [],
                "no_cards_overlays_or_added_frames": True, "wrist_orientation_unchanged": True}
    if len(tasks) == 1:
        manifest.update(task_id=tasks[0]["task_id"], task_status=tasks[0]["status"])
    manifest_path = output.parent / "live-video-manifest.json"

    def save():
        manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")

    selected = []
    for clip in clips:
        try:
            stream = probe(clip["path"])
        except (subprocess.CalledProcessError, ValueError, KeyError, IndexError) as error:
            manifest["unreadable_recordings"].append({"ref": clip["ref"], "error": str(error)})
            continue
        clip.update(probe=stream, frames=stream["frames"])
        selected.append(clip)
    manifest["coverage"] = "partial" if missing or len(selected) < len(clips) else "all_discovered_clips"
    save()
    if not selected:
        raise ValueError("No decodable local phase recordings")
    first = selected[0]["probe"]
    for clip in selected[1:]:
        if any(clip["probe"][key] != first[key] for key in ("width", "height", "r_frame_rate", "time_base", "codec_name")):
            raise ValueError("Capture settings changed within the run")
    fps = Fraction(first["r_frame_rate"])
    total = 0
    concat = ["ffconcat version 1.0"]
    for clip in selected:
        clip.update(start_frame=total, start_s=float(total / fps))
        total += clip["frames"]
        clip["end_s"] = float(total / fps)
        escaped = clip["path"].replace("'", "'\\''")
        concat.extend([f"file '{escaped}'", f"duration {float(clip['frames'] / fps):.12f}"])
    listing = output.parent / "live-motion.ffconcat"
    listing.write_text("\n".join(concat) + "\n")
    manifest.update(expected_frames=total, output=str(output), validation="encoding")
    save()
    with tempfile.TemporaryDirectory(dir=output.parent) as folder:
        temporary = Path(folder) / "export.mp4"
        width = min(1920, first["width"])
        command = ["ffmpeg", "-v", "error", "-xerror", "-f", "concat", "-safe", "0", "-i", str(listing),
                   "-map", "0:v:0", "-an", "-map_metadata", "-1", "-map_chapters", "-1",
                   "-vf", f"scale={width}:-2:flags=lanczos,setsar=1", "-filter_threads", "2",
                   "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-profile:v", "high",
                   "-level:v", "4.2", "-maxrate", "16M", "-bufsize", "32M", "-pix_fmt", "yuv420p",
                   "-fps_mode", "passthrough", "-threads", "4", "-movflags", "+faststart", str(temporary)]
        subprocess.run(command, check=True)
        final = probe(temporary)
        if final["frames"] != total or Fraction(final["r_frame_rate"]) != fps:
            raise ValueError("Encoded frame count or playback cadence differs from the sources")
        with (output.parent / "live-video-full-decode.log").open("w") as log:
            subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", str(temporary),
                            "-map", "0:v:0", "-f", "null", "-"], stdout=log, stderr=log, check=True)
        temporary.replace(output)
    manifest.update(validation="passed", output_probe=final, full_decode_exit_code=0,
                    pts_max_error_s=final["pts_max_error_s"], packet_count=final["frames"],
                    command=[*command[:-1], str(output)])
    save()
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    run = args.run.resolve()
    output = args.output.resolve() if args.output else run / "live-motion.mp4"
    result = export(run, output)
    print(json.dumps({k: result[k] for k in ("output", "coverage", "expected_frames", "validation")}))


if __name__ == "__main__":
    main()
