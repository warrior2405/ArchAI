"""Phase 6 tests — staircase design (Ch8.7.1)."""
import pytest

from app.engine.staircase import design_staircase


def test_golden_project_staircase():
    """3.0m ceiling + 0.15m slab = 3.15m floor-to-floor, G+1, Vastu odd_any."""
    spec = design_staircase(floor_to_floor_m=3.15, floor_count=2, auspicious_stair_count="odd_any")
    assert spec.step_count == 19
    assert spec.is_odd is True
    assert 0.150 <= spec.riser_m <= 0.190
    assert spec.tread_m >= 0.250
    assert spec.width_m == 1.2
    assert spec.warning is None


def test_requested_count_out_of_nbc_range_falls_back_with_warning():
    spec = design_staircase(floor_to_floor_m=3.15, floor_count=2, auspicious_stair_count="9")
    assert spec.warning is not None
    assert "out of NBC range" in spec.warning
    assert spec.step_count == 19  # same fallback as odd_any


def test_requested_count_within_nbc_range_is_honored():
    spec = design_staircase(floor_to_floor_m=3.15, floor_count=2, auspicious_stair_count="18")
    assert spec.step_count == 18
    assert spec.warning is None


def test_no_preference_rounds_to_nearest():
    spec = design_staircase(floor_to_floor_m=3.15, floor_count=2, auspicious_stair_count=None)
    assert spec.step_count == round(3.15 / 0.170)


def test_gplus2_uses_wider_staircase():
    spec = design_staircase(floor_to_floor_m=3.15, floor_count=3, auspicious_stair_count="odd_any")
    assert spec.width_m == 1.5


def test_every_result_respects_nbc_riser_and_tread_minimums():
    for ftf in (2.7, 3.0, 3.15, 3.3, 3.6):
        spec = design_staircase(floor_to_floor_m=ftf, floor_count=2, auspicious_stair_count="odd_any")
        assert 0.150 <= spec.riser_m <= 0.190, f"riser out of range for ftf={ftf}"
        assert spec.tread_m >= 0.250, f"tread out of range for ftf={ftf}"
