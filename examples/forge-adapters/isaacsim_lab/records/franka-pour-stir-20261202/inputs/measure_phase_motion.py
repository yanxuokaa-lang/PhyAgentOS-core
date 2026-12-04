"""Read saved feedback once in bounded chunks; compare actual measured motion.

This postprocessor never talks to Isaac or edits original evidence. Near-stop
intervals include required holds and cannot be interpreted as all unnecessary.
"""
import argparse
import json
from pathlib import Path

import numpy as np


def sample_stream(path):
    """Iterate the existing top-level samples array without loading contact blobs."""
    decoder = json.JSONDecoder()
    with path.open() as stream:
        buffer = stream.read(1048576)
        marker = '"samples": ['
        start = buffer.index(marker) + len(marker)
        buffer = buffer[start:]
        while True:
            buffer = buffer.lstrip(' \r\n\t,')
            if buffer.startswith(']'):
                return
            try:
                sample, end = decoder.raw_decode(buffer)
            except json.JSONDecodeError:
                chunk = stream.read(1048576)
                if not chunk:
                    raise
                buffer += chunk
                continue
            yield sample
            buffer = buffer[end:]


def summarize(path):
    times, joints, tcp, stages = [], [], [], []
    stage_data = {}
    total = 0
    last = None
    for sample in sample_stream(path):
        total += 1
        timestamp = float(sample['timestamp_s'])
        if last is not None and timestamp <= last:
            continue
        last = timestamp
        times.append(timestamp)
        joints.append(sample['joints'])
        tcp.append(np.asarray(sample['tcp_pose'])[:3, 3])
        stage = sample['stage']
        stages.append(stage)
        bucket = stage_data.setdefault(stage, {'samples': 0, 'grasp_valid': 0,
            'contact_load_valid': 0, 'attachment_peak_m': 0., 'object_first_z_m': None,
            'object_last_z_m': None})
        bucket['samples'] += 1
        for key in ('grasp_valid', 'contact_load_valid'):
            bucket[key] += bool(sample.get(key))
        error = sample.get('attachment_position_error_m')
        if error is not None:
            bucket['attachment_peak_m'] = max(bucket['attachment_peak_m'], float(error))
        body = sample.get('object_pose')
        if body is not None:
            z = float(body[2][3])
            if bucket['object_first_z_m'] is None:
                bucket['object_first_z_m'] = z
            bucket['object_last_z_m'] = z
    t, q, positions = np.asarray(times), np.asarray(joints), np.asarray(tcp)
    if len(times) == 0:
        return {'source_feedback': str(path), 'raw_samples': total, 'unique_time_samples': 0,
            'duplicate_or_nonincreasing_samples_excluded': total, 'duration_s': None,
            'joint_travel_rad': None, 'tcp_path_m': None, 'near_stop_intervals': None,
            'max_measured_joint_velocity_rad_s': None, 'max_measured_joint_acceleration_rad_s2': None,
            'stage_samples': {}, 'unavailable_reason': 'No timestamped feedback samples'}
    dt = np.diff(t)
    velocity = np.diff(q, axis=0) / dt[:, None]
    midpoint = (t[1:] + t[:-1]) / 2
    acceleration = np.diff(velocity, axis=0) / np.diff(midpoint)[:, None]
    slow = np.max(np.abs(velocity), axis=1) < .005
    windows, begin = [], None
    for i, value in enumerate([*slow, False]):
        if value and begin is None:
            begin = i
        if not value and begin is not None:
            if i - begin >= 3:
                windows.append({'start_s': float(t[begin] - t[0]),
                    'end_s': float(t[i] - t[0]), 'intervals': i - begin,
                    'stages': list(dict.fromkeys(stages[begin:i+1]))})
            begin = None
    return {'source_feedback': str(path), 'raw_samples': total,
        'unique_time_samples': len(t), 'duplicate_or_nonincreasing_samples_excluded': total-len(t),
        'first_timestamp_s': float(t[0]), 'last_timestamp_s': float(t[-1]),
        'duration_s': float(t[-1]-t[0]),
        'joint_travel_rad': float(np.abs(np.diff(q, axis=0)).sum()),
        'joint_travel_per_joint_rad': np.abs(np.diff(q, axis=0)).sum(axis=0).tolist(),
        'tcp_path_m': float(np.linalg.norm(np.diff(positions, axis=0), axis=1).sum()),
        'max_measured_joint_velocity_rad_s': float(np.abs(velocity).max()) if velocity.size else None,
        'max_measured_joint_acceleration_rad_s2': float(np.abs(acceleration).max()) if acceleration.size else None,
        'near_stop_intervals': len(windows), 'near_stop_windows': windows,
        'stage_samples': stage_data}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    phases = json.loads((args.source/'phase-evidence.json').read_text())
    measured = []
    for phase in phases:
        path = args.source/'artifacts'/phase['feedback_ref'].removeprefix('artifact://')
        result = summarize(path)
        result.update({k: phase.get(k) for k in ('action_record_id', 'entity_ref', 'phase', 'receipt_status', 'feedback_ref')})
        measured.append(result)
        print(json.dumps({k: result[k] for k in ('entity_ref','phase','duration_s','joint_travel_rad',
            'tcp_path_m','near_stop_intervals','max_measured_joint_velocity_rad_s',
            'max_measured_joint_acceleration_rad_s2')}), flush=True)
    args.output.write_text(json.dumps({'source_run': str(args.source),
        'scope': 'Recorded actual joint and TCP feedback; no new execution.',
        'time_policy': 'First sample of each increasing timestamp; equal-time bookkeeping excluded.',
        'near_stop_definition': 'max(abs(diff(q)/diff(t))) < .005rad/s for at least3 consecutive intervals; includes required holds.',
        'acceleration_definition': 'Difference of measured interval velocities divided by interval-midpoint time; no fabricated zero endpoints.',
        'phases': measured}, ensure_ascii=False, indent=2)+'\n')


if __name__ == '__main__':
    main()
