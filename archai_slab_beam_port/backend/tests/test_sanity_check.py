"""Phase 5 tests — the 9 sanity check rules from Ch6A.7."""
from app.sanity_check import run_all_sanity_checks
from scripts.seed_golden_project import GOLDEN_PROJECT_UPP


def test_golden_project_has_no_sanity_flags():
    flags = run_all_sanity_checks(GOLDEN_PROJECT_UPP, fsi_allowed=1.8,
                                   city="Ahmedabad", seismic_zone="III")
    assert flags == []


def test_plot_too_small():
    upp = {"plot": {"area_sqm": 10}}
    flags = run_all_sanity_checks(upp)
    assert any(f.rule_code == "SAN_PLOT_001" for f in flags)


def test_plot_too_large():
    upp = {"plot": {"area_sqm": 60000}}
    flags = run_all_sanity_checks(upp)
    assert any(f.rule_code == "SAN_PLOT_002" for f in flags)


def test_budget_too_low_for_area():
    upp = {"plot": {"area_sqm": 300}, "building": {"floor_count": 2},
           "project": {"budget_inr": 500000}}
    flags = run_all_sanity_checks(upp)
    assert any(f.rule_code == "SAN_BUILD_001" for f in flags)


def test_bhk_too_dense():
    upp = {"rooms": {"bedroom_count": 10}, "building": {"floor_count": 1}}
    flags = run_all_sanity_checks(upp)
    assert any(f.rule_code == "SAN_BUILD_002" for f in flags)


def test_too_many_bathrooms():
    upp = {"rooms": {"bathroom_count": 10, "bedroom_count": 2}}
    flags = run_all_sanity_checks(upp)
    assert any(f.rule_code == "SAN_ROOM_001" for f in flags)


def test_zero_bathrooms():
    upp = {"rooms": {"bathroom_count": 0}}
    flags = run_all_sanity_checks(upp)
    assert any(f.rule_code == "SAN_ROOM_002" for f in flags)


def test_soft_soil_high_seismic_high_rise():
    upp = {"plot": {"soil_type": "soft"}, "building": {"floor_count": 3}}
    flags = run_all_sanity_checks(upp, seismic_zone="IV")
    assert any(f.rule_code == "SAN_SOIL_001" for f in flags)


def test_soft_soil_low_rise_does_not_fire():
    """Same soft soil / high seismic zone, but only 1 floor -- should
    NOT trigger the high-rise-specific rule."""
    upp = {"plot": {"soil_type": "soft"}, "building": {"floor_count": 1}}
    flags = run_all_sanity_checks(upp, seismic_zone="IV")
    assert not any(f.rule_code == "SAN_SOIL_001" for f in flags)


def test_missing_data_does_not_crash_any_rule():
    """Every rule must degrade gracefully (return None) rather than
    raising when its inputs are missing -- a partially-answered UPP is
    a completely normal state to run sanity checks against mid-flow."""
    flags = run_all_sanity_checks({})
    assert flags == []
