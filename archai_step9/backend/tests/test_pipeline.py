"""Phase 6 tests — the full Track A pipeline, end to end, against the
golden project fixture. This is the integration test binding every
engine module (column grid, room layout, foundation, staircase,
slab/beam, validation, SVG generation) together — the same pattern
used at the end of Phases 0-2 and again here, since combining modules
is exactly where earlier phases found their most serious bugs."""
import xml.etree.ElementTree as ET

from app.engine.pipeline import run_track_a_pipeline
from scripts.seed_golden_project import GOLDEN_PROJECT_UPP


def _run_golden():
    return run_track_a_pipeline(
        upp=GOLDEN_PROJECT_UPP, city="Ahmedabad",
        front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5,
        fsi_base=1.8, seismic_zone="III", project_name="Raju's 3BHK",
    )


def test_golden_project_pipeline_succeeds():
    result = _run_golden()
    assert result.status == "success"
    assert result.warnings == []


def test_golden_project_produces_all_4_core_drawings():
    result = _run_golden()
    assert set(result.svg_files.keys()) == {"SITE", "FP_GF", "FP_FF", "FOUND"}
    for code, svg in result.svg_files.items():
        root = ET.fromstring(svg)  # every drawing must be well-formed
        assert root.tag.endswith("svg")


def test_golden_project_all_rooms_placed_on_correct_floors():
    """Stilt parking -> GF is parking + staircase only, everything
    else on FF."""
    result = _run_golden()
    assert result.gf_layout.unassigned_room_types == []
    assert result.ff_layout.unassigned_room_types == []
    gf_types = {a.room_type for a in result.gf_layout.assignments}
    assert gf_types == {"staircase"}
    ff_types = {a.room_type for a in result.ff_layout.assignments}
    assert "master_bedroom" in ff_types
    assert "kitchen" in ff_types
    assert sum(1 for a in result.ff_layout.assignments if a.room_type == "bedroom") == 2  # 3 total - 1 master
    assert sum(1 for a in result.ff_layout.assignments if a.room_type == "bathroom") == 2


def test_golden_project_passes_every_is_code_check():
    result = _run_golden()
    assert all(r.severity in ("PASS", "NOT_APPLICABLE") for r in result.rule_results)


def test_golden_project_built_up_area_within_fsi():
    result = _run_golden()
    max_bua = 1.8 * GOLDEN_PROJECT_UPP["plot"]["area_sqm"]
    assert result.built_up_area_sqm <= max_bua


def test_pipeline_halts_cleanly_when_plot_too_small_for_setbacks():
    tiny_upp = {**GOLDEN_PROJECT_UPP, "plot": {**GOLDEN_PROJECT_UPP["plot"],
                                                "width_m": 2.0, "length_m": 3.0}}
    result = run_track_a_pipeline(
        upp=tiny_upp, city="Ahmedabad", front_setback_m=3.0, rear_setback_m=1.5,
        side_setback_m=1.5, fsi_base=1.8, seismic_zone="III",
    )
    assert result.status == "halted"
    assert result.svg_files == {}


def test_pipeline_halts_when_fsi_exceeded():
    """A tiny plot with a large budget/floor demand should exceed FSI
    and HALT rather than silently produce an over-limit design."""
    small_plot_upp = {**GOLDEN_PROJECT_UPP,
                       "plot": {**GOLDEN_PROJECT_UPP["plot"], "width_m": 30.0, "length_m": 40.0,
                                "area_sqm": 30.0 * 40.0}}
    # deliberately understate plot area so FSI check compares built-up
    # area against an artificially tiny allowed maximum
    result = run_track_a_pipeline(
        upp=small_plot_upp, city="Ahmedabad", front_setback_m=3.0, rear_setback_m=1.5,
        side_setback_m=1.5, fsi_base=0.05, seismic_zone="III",
    )
    assert result.status == "halted"
    assert any(r.rule_code == "GDCR_FSI" and r.severity == "HALT" for r in result.rule_results)
