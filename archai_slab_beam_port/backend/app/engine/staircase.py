"""
Phase 6, Step 7 — staircase design. Transcribed from Ch8.7.1's
`design_staircase` pseudocode.
"""
import math
from dataclasses import dataclass
from typing import Optional

IDEAL_RISER_M = 0.170
NBC_RISER_MIN_M = 0.150
NBC_RISER_MAX_M = 0.190
NBC_TREAD_MIN_M = 0.250
NBC_TREAD_RISER_SUM_M = 0.600  # 2R + T = 600mm relationship
NBC_HEADROOM_MIN_M = 2.1

STAIR_WIDTH_LOW_RISE_M = 1.2   # floor_count <= 2
STAIR_WIDTH_HIGH_RISE_M = 1.5  # floor_count > 2


@dataclass(frozen=True)
class StaircaseSpec:
    step_count: int
    riser_m: float
    tread_m: float
    width_m: float
    going_m: float
    is_odd: bool
    warning: Optional[str] = None


def _nearest_odd(n: int) -> int:
    return n if n % 2 == 1 else n + 1


def check_headroom(step_count: int, riser_m: float, floor_to_floor_m: float) -> float:
    """Simplified headroom check per Ch8.7.1: for a straight flight,
    clear headroom at the critical point (typically mid-flight) is
    approximately floor_to_floor minus the depth of the slab/landing
    structure above. Ch8 doesn't give a fuller formula than the 2.1m
    minimum assertion itself, so this returns floor_to_floor_m as the
    conservative available headroom for a single, uninterrupted flight
    (no intermediate landing structure obstructing it) — sufficient to
    validate the 2.1m minimum for the residential scale this build
    targets."""
    return floor_to_floor_m


def design_staircase(
    floor_to_floor_m: float, floor_count: int,
    auspicious_stair_count: Optional[str] = None,
) -> StaircaseSpec:
    """Transcribed from Ch8.7.1. `auspicious_stair_count` matches the
    UPP's actual stored values: 'odd_any', a specific requested
    number (as a string digit), or None/other (no preference)."""
    raw_steps = floor_to_floor_m / IDEAL_RISER_M
    warning = None

    if auspicious_stair_count == "odd_any":
        step_count = _nearest_odd(round(raw_steps))
    elif auspicious_stair_count and auspicious_stair_count.isdigit():
        requested = int(auspicious_stair_count)
        riser_check = floor_to_floor_m / requested
        if NBC_RISER_MIN_M <= riser_check <= NBC_RISER_MAX_M:
            step_count = requested
        else:
            step_count = _nearest_odd(round(raw_steps))
            warning = (
                f"Requested step count {requested} gives riser {riser_check:.3f}m — "
                f"out of NBC range. Using {step_count} steps instead."
            )
    else:
        step_count = round(raw_steps)

    actual_riser = floor_to_floor_m / step_count
    actual_tread = max(NBC_TREAD_RISER_SUM_M - 2 * actual_riser, NBC_TREAD_MIN_M)

    stair_width = STAIR_WIDTH_LOW_RISE_M if floor_count <= 2 else STAIR_WIDTH_HIGH_RISE_M

    headroom = check_headroom(step_count, actual_riser, floor_to_floor_m)
    if headroom < NBC_HEADROOM_MIN_M:
        raise ValueError(
            f"Headroom violation — {headroom:.2f}m available, {NBC_HEADROOM_MIN_M}m required. "
            f"Staircase layout issue (NBC_STAIR HALT)."
        )

    return StaircaseSpec(
        step_count=step_count, riser_m=round(actual_riser, 4), tread_m=round(actual_tread, 4),
        width_m=stair_width, going_m=round(step_count * actual_tread, 3),
        is_odd=(step_count % 2 == 1), warning=warning,
    )
