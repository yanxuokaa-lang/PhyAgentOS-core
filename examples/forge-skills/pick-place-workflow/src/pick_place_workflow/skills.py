"""Construct semantic skill requests for the existing Query plan builders.

Labels and categories select observed entities when the request is bound.
Observation freshness, preparation, execution and settlement remain owned by
the existing planning and Runtime components.
"""

from __future__ import annotations

from .semantic_task_creation import SemanticSubtaskRequest


def relocate(
    *,
    source: str,
    destination: str,
    source_category: str,
    destination_category: str,
    sensor_refs: tuple[str, ...],
    max_age_ms: int,
    subtask_id: str,
    arm: str,
    depends_on: tuple[str, ...] = (),
    process_frame: str | None = None,
) -> SemanticSubtaskRequest:
    """Request acquisition and placement between explicitly selected labels."""
    return SemanticSubtaskRequest(
        subtask_id=subtask_id,
        operation="relocate",
        source_category=source_category,
        destination_category=destination_category,
        source_selector={"label": source},
        destination_selector={"label": destination},
        sensor_refs=sensor_refs,
        max_age_ms=max_age_ms,
        process_frame=process_frame,
        depends_on=depends_on,
        semantic_intent={
            "goal": f"relocate {source} to {destination}",
            "success_criteria": ["acquire/place completed", "final empty hand"],
            "allowed_arms": [arm],
            "coordination_mode": "single_arm",
        },
    )


def pour(
    *,
    source: str,
    receiver: str,
    source_category: str,
    destination_category: str,
    sensor_refs: tuple[str, ...],
    max_age_ms: int,
    subtask_id: str,
    arm: str,
    tilt_rad: float,
    hold_s: float,
    return_destination_ref: str | None = None,
    depends_on: tuple[str, ...] = (),
    process_frame: str | None = None,
) -> SemanticSubtaskRequest:
    """Request a pour cycle using the existing process-parameter validation.

    An explicit return reference is passed through unchanged. When omitted,
    the existing cycle resolves placement from its acquisition context.
    """
    return SemanticSubtaskRequest(
        subtask_id=subtask_id,
        operation="pour",
        source_category=source_category,
        destination_category=destination_category,
        source_selector={"label": source},
        destination_selector={"label": receiver},
        sensor_refs=sensor_refs,
        max_age_ms=max_age_ms,
        process_frame=process_frame,
        depends_on=depends_on,
        parameters={"tilt_rad": tilt_rad, "hold_s": hold_s},
        return_destination_ref=return_destination_ref,
        semantic_intent={
            "goal": f"pour {source} into {receiver} and return {source}",
            "success_criteria": ["acquire/process/place completed", "final empty hand"],
            "allowed_arms": [arm],
            "coordination_mode": "single_arm",
        },
    )


def stir(
    *,
    tool: str,
    receiver: str,
    source_category: str,
    destination_category: str,
    sensor_refs: tuple[str, ...],
    max_age_ms: int,
    subtask_id: str,
    arm: str,
    radius_m: float,
    depth_m: float,
    turns: float,
    duration_s: float,
    direction: str,
    return_destination_ref: str | None = None,
    depends_on: tuple[str, ...] = (),
    process_frame: str | None = None,
) -> SemanticSubtaskRequest:
    """Request a stir cycle, selecting the tool by source category and label.

    Direction uses the existing ``cw``/``ccw`` vocabulary. An optional return
    reference follows the same placement semantics as :func:`pour`.
    """
    return SemanticSubtaskRequest(
        subtask_id=subtask_id,
        operation="stir",
        source_category=source_category,
        destination_category=destination_category,
        source_selector={"label": tool},
        destination_selector={"label": receiver},
        sensor_refs=sensor_refs,
        max_age_ms=max_age_ms,
        process_frame=process_frame,
        depends_on=depends_on,
        parameters={
            "radius_m": radius_m,
            "depth_m": depth_m,
            "turns": turns,
            "duration_s": duration_s,
            "direction": direction,
        },
        return_destination_ref=return_destination_ref,
        semantic_intent={
            "goal": f"stir {receiver} with {tool} and return {tool}",
            "success_criteria": ["acquire/process/place completed", "final empty hand"],
            "allowed_arms": [arm],
            "coordination_mode": "single_arm",
        },
    )
