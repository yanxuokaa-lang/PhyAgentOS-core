"""Compare two native GLASS_ROD stir feedback records using the run's measurement code."""
import argparse
import json
from pathlib import Path

from measure_phase_motion import sample_stream, summarize


def measure(feedback):
    with feedback.open() as stream:
        header = stream.read(512)
    if '"operation": "stir"' not in header or 'GLASS_ROD' not in header:
        raise ValueError(f'Expected a GLASS_ROD stir phase-feedback record in {feedback}')
    motion = summarize(feedback)
    first = motion['first_timestamp_s']
    spans, last = {}, None
    for sample in sample_stream(feedback):
        now = sample['timestamp_s']
        if last is not None and now <= last:
            continue
        stage = sample['stage']
        if stage not in spans:
            spans[stage] = [now - first, now - first]
        spans[stage][1] = now - first
        last = now
    stages = {}
    for stage in ('transport', 'insert', 'process', 'exit'):
        if stage not in spans:
            continue
        begin, end = spans[stage]
        # Exclude stationary periods touching either physical stage boundary.
        # A prolonged interior pause still counts. There is no duration upper limit.
        interior = [w for w in motion['near_stop_windows'] if w['stages'] == [stage]
                    and w['start_s'] > begin and w['end_s'] < end]
        stages[stage] = {**motion['stage_samples'][stage], 'duration_first_to_last_s': end-begin,
                         'interior_near_stop_count': len(interior), 'interior_near_stop_s': sum(
                             w['end_s']-w['start_s'] for w in interior), 'windows': interior}
    return dict(source_feedback=str(feedback.resolve()), stages=stages, **{
        key:motion[key] for key in ('near_stop_intervals', 'duration_s', 'max_measured_joint_velocity_rad_s',
                                    'max_measured_joint_acceleration_rad_s2')})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('old_feedback', type=Path)
    parser.add_argument('new_feedback', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    result = dict(method='Strictly increasing measured joints/time. A near-stop has max abs(dq/dt) < '
                         '0.005 rad/s for >= 3 consecutive intervals. Interior windows lie wholly inside '
                         'the stage, excluding physical stage boundaries and terminal settling.',
                  duration='Stage duration is last accepted timestamp minus first accepted timestamp.',
                  prior=measure(args.old_feedback), current=measure(args.new_feedback))
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False)+'\n')
    print(json.dumps({name:{stage:(data['duration_first_to_last_s'], data['interior_near_stop_count'])
                            for stage,data in result[name]['stages'].items()} for name in ('prior','current')}))


if __name__ == '__main__':
    main()
