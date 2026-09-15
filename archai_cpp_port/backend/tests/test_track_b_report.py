"""Track B tests — full report generation, against the golden project.
Includes regression tests for two real bugs: the golden fixture had no
`family` section at all (S1 said "family of 1" instead of 4 — the same
class of field-path gap that's bitten this build before), and the
Ahmedabad/Ahmedabad locality duplication in S1's fallback template."""
from app.engine.pipeline import run_track_a_pipeline
from app.track_b_report import generate_report
from scripts.seed_golden_project import GOLDEN_PROJECT_UPP
from scripts.seed_boq_rates import RATES


def _golden_report():
    result = run_track_a_pipeline(
        upp=GOLDEN_PROJECT_UPP, city="Ahmedabad", front_setback_m=3.0,
        rear_setback_m=1.5, side_setback_m=1.5, fsi_base=1.8, seismic_zone="III",
        boq_rates=RATES,
    )
    assert result.status == "success"
    return generate_report(
        upp=GOLDEN_PROJECT_UPP, city="Ahmedabad", jurisdiction="AUDA", seismic_zone="III",
        front_setback_m=3.0, side_setback_m=1.5, rear_setback_m=1.5,
        pipeline_result=result, drawing_codes=["SITE", "FP_GF", "FP_FF", "FOUND"], client=None,
    )


def test_report_has_all_8_sections_in_order():
    report = _golden_report()
    codes = [s.code for s in report.sections]
    assert codes == ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8"]


def test_every_section_has_nonempty_body():
    report = _golden_report()
    for s in report.sections:
        assert len(s.body.strip()) > 0, f"{s.code} is empty"


def test_s1_shows_correct_family_count_not_default_of_1():
    """Regression test: the golden fixture never had a `family`
    section, so S1 silently fell back to a default of 1 occupant
    instead of the real 4. Fixed by completing the fixture, not by
    patching around a gap in test data."""
    report = _golden_report()
    assert "family of 4" in report.sections[0].body
    assert "family of 1" not in report.sections[0].body


def test_s1_does_not_duplicate_city_as_locality():
    """Regression test: S1's fallback defaulted locality to city when
    no distinct locality was known, producing 'in Ahmedabad, Ahmedabad'."""
    report = _golden_report()
    assert "Ahmedabad, Ahmedabad" not in report.sections[0].body
    assert "in Ahmedabad" in report.sections[0].body


def test_s3_mentions_parking_for_stilt_ground_floor():
    """Regression test: the ground floor's only 'room' is the
    staircase for a stilt-parking project — the original template
    said 'Downstairs you have staircase' with no mention of parking,
    the actual point of that floor."""
    report = _golden_report()
    assert "parking" in report.sections[2].body.lower()


def test_s5_budget_uses_real_boq_total():
    report = _golden_report()
    assert "1,756,173" in report.sections[4].body or "1,756,172" in report.sections[4].body


def test_s6_includes_real_advisories_not_placeholder():
    report = _golden_report()
    assert "rainwater harvesting" in report.sections[5].body.lower()
    assert "AC conduit" in report.sections[5].body or "conduit" in report.sections[5].body.lower()


def test_s7_addresses_user_by_name():
    report = _golden_report()
    assert "Raju" in report.sections[6].body


def test_s8_lists_all_generated_drawings():
    report = _golden_report()
    for code in ("SITE", "FP_GF", "FP_FF", "FOUND"):
        assert code in report.sections[7].body


def test_report_to_dict_serializes_cleanly():
    report = _golden_report()
    d = report.to_dict()
    assert len(d["sections"]) == 8
    assert d["total_word_count"] > 0


def test_report_without_boq_still_generates_s5_gracefully():
    """If generation happens without BOQ rates (boq=None on the
    pipeline result), S5 must degrade gracefully, not crash."""
    result = run_track_a_pipeline(
        upp=GOLDEN_PROJECT_UPP, city="Ahmedabad", front_setback_m=3.0,
        rear_setback_m=1.5, side_setback_m=1.5, fsi_base=1.8, seismic_zone="III",
    )  # no boq_rates passed
    report = generate_report(
        upp=GOLDEN_PROJECT_UPP, city="Ahmedabad", jurisdiction="AUDA", seismic_zone="III",
        front_setback_m=3.0, side_setback_m=1.5, rear_setback_m=1.5,
        pipeline_result=result, drawing_codes=["SITE"], client=None,
    )
    assert len(report.sections[4].body) > 0
