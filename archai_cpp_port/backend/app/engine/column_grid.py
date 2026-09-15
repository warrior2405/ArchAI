"""
Phase 6, Step 4 — column grid generation. Transcribed from Ch8.4's
pseudocode as closely as Python allows, using the exact constants from
Phase 1's structural_constants.py (MAX_BEAM_SPAN_M, MIN_COLUMN_SPACING_M,
TARGET_COLUMN_SPACING_M) rather than re-declaring them here.

Per the build plan (Section 3.2), this is deliberately Python, not
C++ — the plan is to prove the algorithm's logic here first (against
the golden project and edge cases), then port a VERIFIED algorithm to
C++, rather than debugging logic and language translation at the same
time.
"""
import math
from dataclasses import dataclass, field

from app.structural_constants import (
    MAX_BEAM_SPAN_M, MIN_COLUMN_SPACING_M, TARGET_COLUMN_SPACING_M,
    COLUMN_SIZE_G1_MEDIUM_SOIL, COLUMN_SIZE_G2_PLUS_ZONE_III,
)


@dataclass(frozen=True)
class Column:
    x: float  # metres, from plot origin (bottom-left, after setbacks)
    y: float
    width_mm: int
    depth_mm: int
    is_staircase_column: bool = False


@dataclass
class ColumnGrid:
    columns: list[Column] = field(default_factory=list)
    span_x: float = 0.0
    span_y: float = 0.0
    n_bays_x: int = 0
    n_bays_y: int = 0
    buildable_w: float = 0.0
    buildable_l: float = 0.0
    origin_x: float = 0.0  # where the buildable zone starts, in plot coords
    origin_y: float = 0.0

    def add_column(self, x: float, y: float, width_mm: int, depth_mm: int,
                    is_staircase_column: bool = False):
        self.columns.append(Column(x, y, width_mm, depth_mm, is_staircase_column))


def _get_column_size(floor_count: int, seismic_zone: str) -> tuple[int, int]:
    """Ch8.4.1's table: G+1 medium soil -> 230x300mm.
    G+2+ in Zone III+ -> 300x450mm (ductile frame requirement)."""
    if floor_count >= 3 and seismic_zone in ("III", "IV", "V"):
        return COLUMN_SIZE_G2_PLUS_ZONE_III.width_mm, COLUMN_SIZE_G2_PLUS_ZONE_III.depth_mm
    return COLUMN_SIZE_G1_MEDIUM_SOIL.width_mm, COLUMN_SIZE_G1_MEDIUM_SOIL.depth_mm


def generate_column_grid(
    plot_width_m: float, plot_length_m: float,
    front_setback_m: float, rear_setback_m: float, side_setback_m: float,
    floor_count: int, seismic_zone: str,
) -> ColumnGrid:
    """Transcribed from Ch8.4.2's pseudocode:

    function generate_column_grid(upp, country_standards) -> ColumnGrid:
      buildable_w = plot.width_m - side_setback_m * 2
      buildable_l = plot.length_m - front_setback_m - rear_setback_m
      target_span = 4.5
      n_bays_x = round(buildable_w / target_span)
      n_bays_y = round(buildable_l / target_span)
      span_x = buildable_w / n_bays_x
      span_y = buildable_l / n_bays_y
      # validate against IS 456 limits (3.0m-6.0m), place columns
    """
    buildable_w = plot_width_m - side_setback_m * 2
    buildable_l = plot_length_m - front_setback_m - rear_setback_m

    if buildable_w <= 0 or buildable_l <= 0:
        raise ValueError(
            f"Setbacks leave no buildable area: buildable_w={buildable_w}, "
            f"buildable_l={buildable_l}. Plot too small for required setbacks."
        )

    n_bays_x = max(1, round(buildable_w / TARGET_COLUMN_SPACING_M))
    n_bays_y = max(1, round(buildable_l / TARGET_COLUMN_SPACING_M))
    span_x = buildable_w / n_bays_x
    span_y = buildable_l / n_bays_y

    # Step 3: validate spans against IS 456 limits — halve an
    # oversized span (add a column), merge an undersized one (remove
    # a column), matching Ch8.4.2's own two-line description of this
    # step exactly.
    if span_x > MAX_BEAM_SPAN_M:
        n_bays_x += 1
        span_x = buildable_w / n_bays_x
    if span_y > MAX_BEAM_SPAN_M:
        n_bays_y += 1
        span_y = buildable_l / n_bays_y
    if span_x < MIN_COLUMN_SPACING_M and n_bays_x > 1:
        n_bays_x -= 1
        span_x = buildable_w / n_bays_x
    if span_y < MIN_COLUMN_SPACING_M and n_bays_y > 1:
        n_bays_y -= 1
        span_y = buildable_l / n_bays_y

    width_mm, depth_mm = _get_column_size(floor_count, seismic_zone)

    grid = ColumnGrid(
        span_x=span_x, span_y=span_y, n_bays_x=n_bays_x, n_bays_y=n_bays_y,
        buildable_w=buildable_w, buildable_l=buildable_l,
        origin_x=side_setback_m, origin_y=rear_setback_m,
    )
    for i in range(n_bays_x + 1):
        for j in range(n_bays_y + 1):
            x = side_setback_m + i * span_x
            y = rear_setback_m + j * span_y
            grid.add_column(x, y, width_mm, depth_mm)

    return grid
