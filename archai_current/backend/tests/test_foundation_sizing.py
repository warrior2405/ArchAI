"""Phase 6 tests — foundation footing sizing (Ch8.6.2)."""
import math

from app.engine.foundation import size_isolated_footing


def test_golden_project_footing_matches_manual_calculation():
    """Golden project's interior column: 4.5m x 4.5m span (from the
    column grid), SBC 150 kPa, G+1 with provision for an extra floor."""
    spec = size_isolated_footing(span_x_m=4.5, span_y_m=4.5, sbc_kpa=150,
                                  floor_count=2, provision_extra_floor=True)

    tributary = 4.5 * 4.5
    dead = 0.150 * 25 + 2.5 + 1.5
    live = 2.0
    load_per_floor = (dead + live) * tributary
    p_total = load_per_floor * 3 * 1.10  # 2 floors + 1 provision
    a_req = (p_total / 150) * 1.1
    side = math.ceil(math.sqrt(a_req) * 20) / 20
    depth = max(0.5, p_total / (side * 150 * side))
    depth = math.ceil(depth * 10) / 10

    assert spec.size_m == side == 2.2
    assert spec.depth_m == depth == 0.9
    assert abs(spec.load_kn - p_total) < 0.01


def test_no_extra_floor_provision_gives_smaller_footing():
    with_provision = size_isolated_footing(4.5, 4.5, 150, 2, provision_extra_floor=True)
    without_provision = size_isolated_footing(4.5, 4.5, 150, 2, provision_extra_floor=False)
    assert without_provision.size_m <= with_provision.size_m
    assert without_provision.load_kn < with_provision.load_kn


def test_lower_sbc_requires_larger_footing():
    good_soil = size_isolated_footing(4.5, 4.5, 200, 2, False)
    poor_soil = size_isolated_footing(4.5, 4.5, 80, 2, False)
    assert poor_soil.size_m > good_soil.size_m


def test_depth_never_below_500mm_minimum():
    """IS 1904 D_min = 500mm, even for a lightly-loaded small span."""
    spec = size_isolated_footing(span_x_m=3.0, span_y_m=3.0, sbc_kpa=300,
                                  floor_count=1, provision_extra_floor=False)
    assert spec.depth_m >= 0.5


def test_footing_size_rounds_up_to_nearest_50mm():
    spec = size_isolated_footing(4.5, 4.5, 150, 2, True)
    # side * 20 should be a whole number (50mm = 1/20 m increments)
    assert (spec.size_m * 20) == int(spec.size_m * 20)
