"""Compare displayed motion and timestamps in the two camera panels."""
import argparse
import json
from itertools import groupby
from pathlib import Path
import subprocess

import numpy as np


def measure(path):
    packets = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_packets",
        "-show_entries", "packet=pts_time", "-of", "json", str(path)]))["packets"]
    times = sorted(float(p["pts_time"]) for p in packets)
    fps = 1 / ((times[-1] - times[0]) / (len(times) - 1)) if len(times) > 1 else None
    width, height = 320, 120
    diffs = []
    previous = None
    with subprocess.Popen(["ffmpeg", "-v", "error", "-xerror", "-threads", "2", "-i", str(path),
                           "-map", "0:v:0", "-vf", f"scale={width}:{height}:flags=area,format=gray",
                           "-filter_threads", "1", "-fps_mode", "passthrough", "-f", "rawvideo", "-"],
                          stdout=subprocess.PIPE) as decoder:
        while data := decoder.stdout.read(width * height):
            current = np.frombuffer(data, np.uint8).reshape(height, 2, width // 2).astype(np.int16)
            if previous is not None:
                delta = np.abs(current - previous)
                diffs.append(delta.mean(axis=(0, 2)))
            previous = current
        if decoder.wait():
            raise RuntimeError(f"decode failed for {path}")
    delta = np.array(diffs)
    panels = {}
    for i, name in enumerate(["global", "wrist"]):
        d = delta[:, i] if delta.size else np.empty(0)
        panels[name] = {}
        for label, threshold in (("identical", 0.), ("low_change", .05)):
            mask = d <= threshold
            groups = [len(list(group)) for value, group in groupby(mask) if value]
            panels[name][label] = {"count": int(mask.sum()), "longest_consecutive": max(groups, default=0)}
        panels[name]["p50_mean_abs_luma_change"] = float(np.median(d)) if len(d) else None
    if len(diffs) + 1 != len(times):
        raise ValueError(f"decoded frames and timestamps differ for {path}")
    return {"path": str(path), "frames": len(times), "fps": fps,
            "max_pts_error_at_60fps_s": max(abs(t - i / 60) for i, t in enumerate(times)), "panels": panels}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    manifest = json.loads((args.run / "live-video-manifest.json").read_text())
    results = {"method": "Decode each frame to 320x120 area-averaged gray; compare adjacent 160x120 panels. Identical means exactly equal at measurement resolution; low change means mean absolute luma change <= 0.05/255. Holds and small genuine motion may contribute.", "inputs": []}
    for clip in manifest["clips"]:
        if "start_frame" not in clip and any("start_frame" in c for c in manifest["clips"]):
            continue
        results["inputs"].append({"tool_id": clip.get("tool_id"), **measure(clip["path"])})
    results["export"] = measure(manifest["output"])
    args.output.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
