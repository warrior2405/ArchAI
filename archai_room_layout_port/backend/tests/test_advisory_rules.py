"""Tests for the Smart Advisory Layer (Ch.14 reconstruction, now
actually implemented — see app/advisory_rules.py's module docstring)."""
from app.advisory_rules import get_applicable_advisories, RULES
from scripts.seed_golden_project import GOLDEN_PROJECT_UPP


def test_golden_project_gets_expected_advisories():
    advisories = get_applicable_advisories(GOLDEN_PROJECT_UPP)
    codes = {a.rule_code for a in advisories}
    assert "ADV_LEGAL_001" in codes  # plot > 200 sqm
    assert "ADV_ELEC_001" in codes   # has bedrooms
    assert "ADV_ELEC_002" in codes   # no EV charging set
    assert "ADV_SOLAR_001" in codes  # no solar provision set
    assert "ADV_WATERPROOF_001" in codes  # always applies


def test_textured_paint_advisory_only_fires_when_relevant():
    upp_textured = {**GOLDEN_PROJECT_UPP, "exterior": {"finish_preference": "textured_paint"}}
    upp_smooth = {**GOLDEN_PROJECT_UPP, "exterior": {"finish_preference": "smooth_paint"}}
    assert "ADV_LOW_MAIN_001" in {a.rule_code for a in get_applicable_advisories(upp_textured)}
    assert "ADV_LOW_MAIN_001" not in {a.rule_code for a in get_applicable_advisories(upp_smooth)}


def test_rwh_not_mandatory_below_200sqm():
    small_plot = {**GOLDEN_PROJECT_UPP, "plot": {**GOLDEN_PROJECT_UPP["plot"], "area_sqm": 150}}
    codes = {a.rule_code for a in get_applicable_advisories(small_plot)}
    assert "ADV_LEGAL_001" not in codes


def test_ev_advisory_does_not_fire_if_already_provisioned():
    upp = {**GOLDEN_PROJECT_UPP, "parking": {**GOLDEN_PROJECT_UPP["parking"], "has_ev_charging": True}}
    codes = {a.rule_code for a in get_applicable_advisories(upp)}
    assert "ADV_ELEC_002" not in codes


def test_advisories_ordered_by_priority_descending():
    advisories = get_applicable_advisories(GOLDEN_PROJECT_UPP)
    priorities = [a.priority for a in advisories]
    assert priorities == sorted(priorities, reverse=True)


def test_every_rule_renders_without_error():
    """Every advisory (not just golden-project-applicable ones) must
    render its template without a missing-placeholder crash, even
    ones with no cost figures (cost_now=None etc.)."""
    for rule in RULES:
        text = rule.advisory.render_body()
        assert len(text) > 0
