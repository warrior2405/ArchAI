"""
Phase 6 tests — IS-code validation (Ch8.9). Includes a regression test
for a real bug: IS13920_BEAM originally checked `ld > 4` as the
violation (a MAXIMUM L/d), when IS 13920 Cl.6.1.1(d) actually requires
depth <= span/4, i.e. L/d >= 4 (a MINIMUM). The bug direction would
have HALTed every normally-proportioned beam in a seismic zone —
caught when the golden project failed validation despite objectively
correct sizing.
"""
from app.engine.validation import (
    check_slab_minimum, check_beam_ld_ratio, check_ductile_zone_applied,
    check_ductile_beam, check_ductile_column, check_footing_adequate,
    check_setback_compliance, check_fsi_compliance, run_all_checks, has_halt,
)
from app.engine.column_grid import generate_column_grid
from app.engine.slab_beam import size_slab, size_beam
from app.engine.foundation import size_isolated_footing


def _golden_pipeline_results():
    grid = generate_column_grid(plot_width_m=12.0, plot_length_m=18.0,
        front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5,
        floor_count=2, seismic_zone="III")
    slab = size_slab(span_m=4.5, other_span_m=4.5, continuity="continuous")
    beam = size_beam(span_m=4.5, slab_thickness_mm=slab.thickness_mm,
                      beam_type="main", seismic_zone="III")
    footing = size_isolated_footing(span_x_m=4.5, span_y_m=4.5, sbc_kpa=150,
                                     floor_count=2, provision_extra_floor=True)
    return run_all_checks(
        slab_thickness_mm=slab.thickness_mm, beam_depth_mm=beam.depth_mm,
        beam_width_mm=beam.width_mm, beam_span_m=4.5, beam_ductile_applied=beam.ductile_applied,
        seismic_zone="III", column_width_mm=grid.columns[0].width_mm,
        column_depth_mm=grid.columns[0].depth_mm, footing_size_m=footing.size_m,
        footing_depth_m=footing.depth_m, buildable_w_m=grid.buildable_w,
        buildable_l_m=grid.buildable_l, built_up_area_sqm=94.0, plot_area_sqm=216.0, fsi_allowed=1.8,
    )


def test_golden_project_passes_every_check_with_no_halt():
    results = _golden_pipeline_results()
    assert not has_halt(results)
    assert all(r.severity in ("PASS", "NOT_APPLICABLE") for r in results)


def test_slab_below_minimum_halts():
    r = check_slab_minimum(100)
    assert r.severity == "HALT"


def test_slab_at_minimum_passes():
    r = check_slab_minimum(120)
    assert r.severity == "PASS"


def test_ductile_beam_normally_proportioned_beam_passes():
    """Regression test for the L/d direction bug: a real, correctly-
    sized beam (4.5m span, 375mm deep -> L/d=12) must PASS, not HALT."""
    r = check_ductile_beam("III", depth_mm=375, width_mm=230, span_m=4.5)
    assert r.severity == "PASS"


def test_ductile_beam_genuinely_too_deep_for_span_halts():
    """A beam far deeper than span/4 (deep-beam territory) must HALT."""
    r = check_ductile_beam("III", depth_mm=1500, width_mm=230, span_m=4.5)
    assert r.severity == "HALT"
    assert "L/d" in r.message


def test_ductile_beam_not_applicable_below_zone_iii():
    r = check_ductile_beam("II", depth_mm=200, width_mm=150, span_m=4.5)
    assert r.severity == "NOT_APPLICABLE"


def test_ductile_beam_undersized_depth_halts_even_with_good_ld():
    r = check_ductile_beam("III", depth_mm=250, width_mm=230, span_m=1.0)
    assert r.severity == "HALT"
    assert "depth" in r.message


def test_ductile_column_undersized_halts():
    r = check_ductile_column("III", width_mm=150, depth_mm=300)
    assert r.severity == "HALT"


def test_ductile_column_adequate_passes():
    r = check_ductile_column("III", width_mm=300, depth_mm=450)
    assert r.severity == "PASS"


def test_fsi_exceeded_halts():
    r = check_fsi_compliance(built_up_area_sqm=500, plot_area_sqm=216, fsi_allowed=1.8)
    assert r.severity == "HALT"


def test_fsi_within_limit_passes():
    r = check_fsi_compliance(built_up_area_sqm=94.0, plot_area_sqm=216, fsi_allowed=1.8)
    assert r.severity == "PASS"


def test_setback_leaving_no_area_halts():
    r = check_setback_compliance(buildable_w_m=-1.0, buildable_l_m=5.0)
    assert r.severity == "HALT"


def test_footing_non_positive_halts():
    r = check_footing_adequate(footing_size_m=0, footing_depth_m=0.5)
    assert r.severity == "HALT"
