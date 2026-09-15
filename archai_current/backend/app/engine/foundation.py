"""
Phase 6, Step 6 — foundation footing sizing. Transcribed exactly from
Ch8.6.2's `size_isolated_footing` pseudocode.

This extends Phase 1's structural_constants.select_foundation_type
(which decides the foundation TYPE) with the actual SIZE of each
footing — different questions, same module family. Phase 1's
FOOTING_MIN_DEPTH_M constant is reused here rather than redeclared.
"""
import math
from dataclasses import dataclass

from app.structural_constants import FOOTING_MIN_DEPTH_M

# IS 875 Part 1 — dead load constants, transcribed exactly from Ch8.6.2
SLAB_UNIT_WEIGHT_KN_M3 = 25.0
SLAB_THICKNESS_ASSUMED_M = 0.150  # 150mm assumed for this pre-slab-design load estimate
WALL_LOAD_KN_M2 = 2.5
FINISHES_LOAD_KN_M2 = 1.5

# IS 875 Part 2 — live load, residential
LIVE_LOAD_RESIDENTIAL_KN_M2 = 2.0

COLUMN_SELF_WEIGHT_FACTOR = 1.10  # +10% for column self-weight
ECCENTRICITY_FACTOR = 1.1  # applied to required footing area


@dataclass(frozen=True)
class FootingSpec:
    size_m: float       # square footing side length
    depth_m: float
    load_kn: float
    sbc_kpa: float


def size_isolated_footing(
    span_x_m: float, span_y_m: float, sbc_kpa: float,
    floor_count: int, provision_extra_floor: bool,
) -> FootingSpec:
    """Transcribed from Ch8.6.2:

    tributary_area = span_x * span_y
    dead_load = slab_load + wall_load + finishes
    live_load = 2.0 kN/sqm (residential)
    load_per_floor = (dead_load + live_load) * tributary_area
    effective_floors = floor_count + (1 if provision_extra_floor else 0)
    P_total = load_per_floor * effective_floors * 1.10  (self-weight)
    A_required = (P_total / sbc_kpa) * 1.1  (eccentricity)
    footing_side = ceil(sqrt(A_required) * 20) / 20  (round up to 50mm)
    footing_depth = max(0.5, P_total / (side * sbc_kpa * side)), round up to 100mm
    """
    tributary_area = span_x_m * span_y_m

    slab_load_kn_m2 = SLAB_THICKNESS_ASSUMED_M * SLAB_UNIT_WEIGHT_KN_M3
    dead_load_kn_m2 = slab_load_kn_m2 + WALL_LOAD_KN_M2 + FINISHES_LOAD_KN_M2
    live_load_kn_m2 = LIVE_LOAD_RESIDENTIAL_KN_M2

    load_per_floor = (dead_load_kn_m2 + live_load_kn_m2) * tributary_area
    effective_floors = floor_count + (1 if provision_extra_floor else 0)

    p_total_kn = load_per_floor * effective_floors
    p_total_kn *= COLUMN_SELF_WEIGHT_FACTOR

    a_required_sqm = (p_total_kn / sbc_kpa) * ECCENTRICITY_FACTOR

    # round up to nearest 50mm
    footing_side_m = math.ceil(math.sqrt(a_required_sqm) * 20) / 20

    # depth: max(500mm, P/(B x q x B)), rounded up to nearest 100mm
    footing_depth_m = max(FOOTING_MIN_DEPTH_M,
                           p_total_kn / (footing_side_m * sbc_kpa * footing_side_m))
    footing_depth_m = math.ceil(footing_depth_m * 10) / 10

    return FootingSpec(size_m=footing_side_m, depth_m=footing_depth_m,
                        load_kn=p_total_kn, sbc_kpa=sbc_kpa)
