"""
Cross-validation between the C++ port (engine/) and the proven Python
column grid module — invokes the compiled binary exactly as FastAPI's
real bridge would (Ch19C: subprocess, --input/--output-dir flags,
read output_manifest.json), not by linking against the C++ code
directly. This is deliberately a black-box test of the actual
contract, not a white-box test of the C++ internals (those are
covered by engine/tests/test_column_grid.cpp).

Skipped entirely if the binary hasn't been built — the C++ engine is
an optional port on top of the working Python pipeline (build plan
Section 3.2), not a hard dependency for the rest of this project's
test suite to pass.
"""
import json
import subprocess
import tempfile
from pathlib import Path

import pytest

from app.engine.column_grid import generate_column_grid

ENGINE_BINARY = Path(__file__).parent.parent.parent / "engine" / "build" / "archai_engine"

pytestmark = pytest.mark.skipif(
    not ENGINE_BINARY.exists(),
    reason="C++ engine not built — run cmake/make in engine/build first (optional port, see build plan Section 3.2)",
)


def _run_engine(plot_width_m, plot_length_m, floor_count, seismic_zone,
                 front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5,
                 sbc_kpa=None, provision_extra_floor=None):
    """Invokes the real compiled binary via subprocess, exactly as
    Ch19C's FastAPI bridge does — not a Python binding, an actual
    external process with real file I/O."""
    with tempfile.TemporaryDirectory() as tmpdir:
        input_dir = Path(tmpdir) / "input"
        output_dir = Path(tmpdir) / "output"
        input_dir.mkdir()
        output_dir.mkdir()

        plot = {"width_m": plot_width_m, "length_m": plot_length_m}
        if sbc_kpa is not None:
            plot["sbc_kpa"] = sbc_kpa
        building = {"floor_count": floor_count}
        if provision_extra_floor is not None:
            building["provision_extra_floor"] = provision_extra_floor

        input_payload = {
            "project_id": "test",
            "upp": {"plot": plot, "building": building},
            "country_standards": {
                "front_setback_m": front_setback_m, "rear_setback_m": rear_setback_m,
                "side_setback_m": side_setback_m, "seismic_zone": seismic_zone,
            },
        }
        input_file = input_dir / "upp_input.json"
        input_file.write_text(json.dumps(input_payload))

        result = subprocess.run(
            [str(ENGINE_BINARY), "--input", str(input_file),
             "--output-dir", str(output_dir), "--log-level", "info"],
            capture_output=True, text=True, timeout=10,
        )

        manifest_file = output_dir / "output_manifest.json"
        manifest = json.loads(manifest_file.read_text()) if manifest_file.exists() else None
        return result.returncode, manifest


def test_golden_project_cpp_matches_python_exactly():
    returncode, manifest = _run_engine(18.0, 12.0, 2, "III")
    assert returncode == 0
    assert manifest["generation_status"] == "success"

    py_grid = generate_column_grid(18.0, 12.0, 3.0, 1.5, 1.5, 2, "III")
    cg = manifest["column_grid"]

    assert cg["span_x"] == py_grid.span_x
    assert cg["span_y"] == py_grid.span_y
    assert cg["n_bays_x"] == py_grid.n_bays_x
    assert cg["n_bays_y"] == py_grid.n_bays_y
    assert len(cg["columns"]) == len(py_grid.columns)

    cpp_cols = sorted((c["x"], c["y"], c["width_mm"], c["depth_mm"]) for c in cg["columns"])
    py_cols = sorted((c.x, c.y, c.width_mm, c.depth_mm) for c in py_grid.columns)
    assert cpp_cols == py_cols


def test_room_layout_cpp_matches_python_exactly():
    """Cross-validates the full rectangle-splitting room layout
    algorithm, not just column grid — built as a standalone C++
    binary (not wired through the CLI bridge yet, see engine/README.md)
    and compared against the Python module's output for the exact
    golden-project room list. Every room's area, zone, and bounding
    box must match exactly, not just approximately."""
    import subprocess as sp
    binary = ENGINE_BINARY.parent / "print_room_layout"
    if not binary.exists():
        pytest.skip("print_room_layout helper binary not built — see engine/README.md")

    result = sp.run([str(binary)], capture_output=True, text=True, timeout=10)
    assert result.returncode == 0
    cpp_lines = sorted(l for l in result.stdout.strip().split("\n") if l)

    from app.engine.room_layout import assign_rooms_to_floor
    py_grid = generate_column_grid(12.0, 18.0, 3.0, 1.5, 1.5, 2, "III")
    rooms = ["staircase", "master_bedroom", "kitchen", "pooja", "bathroom", "bathroom",
             "living", "bedroom", "bedroom", "utility", "store"]
    py_layout = assign_rooms_to_floor(py_grid, rooms)
    py_lines = sorted(
        f"('{a.room_type}', {a.area_sqm:.3f}, '{a.zone}', {a.x_min:.3f}, {a.y_min:.3f}, "
        f"{a.x_max:.3f}, {a.y_max:.3f}, {'True' if a.below_minimum else 'False'})"
        for a in py_layout.assignments
    )
    assert cpp_lines == py_lines


def test_banker_rounding_tie_case_matches_python():
    """The exact edge case python_round() exists for: buildable_w =
    11.25 -> 11.25/4.5 = 2.5, a tie. Python's round() gives 2
    (round-half-to-even); a naive C++ std::round() port would give 3.
    Verifies the actual compiled binary, not just the isolated
    python_round() unit tests in the C++ suite."""
    returncode, manifest = _run_engine(14.25, 12.0, 2, "III")
    assert returncode == 0
    py_grid = generate_column_grid(14.25, 12.0, 3.0, 1.5, 1.5, 2, "III")
    assert manifest["column_grid"]["n_bays_x"] == py_grid.n_bays_x == 2


def test_multiple_plot_sizes_agree_with_python():
    for w, l, floors, zone in [(8, 10, 1, "II"), (30, 40, 2, "III"), (9, 9, 3, "IV")]:
        returncode, manifest = _run_engine(w, l, floors, zone)
        assert returncode == 0
        py_grid = generate_column_grid(w, l, 3.0, 1.5, 1.5, floors, zone)
        cg = manifest["column_grid"]
        assert cg["n_bays_x"] == py_grid.n_bays_x, f"n_bays_x mismatch for {w}x{l}"
        assert cg["n_bays_y"] == py_grid.n_bays_y, f"n_bays_y mismatch for {w}x{l}"
        assert cg["span_x"] == py_grid.span_x, f"span_x mismatch for {w}x{l}"


def test_plot_too_small_fails_with_matching_error_code():
    returncode, manifest = _run_engine(2.0, 3.0, 2, "III")
    assert returncode == 1
    assert manifest["generation_status"] == "failed"
    assert manifest["error_code"] == "GDCR_SETBACK"


def test_malformed_input_fails_gracefully_not_a_crash():
    with tempfile.TemporaryDirectory() as tmpdir:
        input_dir = Path(tmpdir) / "input"
        output_dir = Path(tmpdir) / "output"
        input_dir.mkdir()
        output_dir.mkdir()
        (input_dir / "upp_input.json").write_text("not valid json")

        result = subprocess.run(
            [str(ENGINE_BINARY), "--input", str(input_dir / "upp_input.json"),
             "--output-dir", str(output_dir)],
            capture_output=True, text=True, timeout=10,
        )
        assert result.returncode == 1
        manifest = json.loads((output_dir / "output_manifest.json").read_text())
        assert manifest["generation_status"] == "failed"
        assert manifest["error_code"] == "INPUT_PARSE_ERROR"


# ---------------------------------------------------------------------------
# Room layout — Step 5 of the C++ port
# ---------------------------------------------------------------------------

def _run_engine_with_rooms(plot_width_m, plot_length_m, floor_count, seismic_zone,
                            gf_rooms=None, ff_rooms=None,
                            front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5):
    with tempfile.TemporaryDirectory() as tmpdir:
        input_dir = Path(tmpdir) / "input"
        output_dir = Path(tmpdir) / "output"
        input_dir.mkdir()
        output_dir.mkdir()

        upp = {"plot": {"width_m": plot_width_m, "length_m": plot_length_m},
               "building": {"floor_count": floor_count}}
        if gf_rooms is not None:
            upp["gf_rooms"] = gf_rooms
        if ff_rooms is not None:
            upp["ff_rooms"] = ff_rooms

        input_payload = {
            "project_id": "test",
            "upp": upp,
            "country_standards": {
                "front_setback_m": front_setback_m, "rear_setback_m": rear_setback_m,
                "side_setback_m": side_setback_m, "seismic_zone": seismic_zone,
            },
        }
        input_file = input_dir / "upp_input.json"
        input_file.write_text(json.dumps(input_payload))

        result = subprocess.run(
            [str(ENGINE_BINARY), "--input", str(input_file), "--output-dir", str(output_dir)],
            capture_output=True, text=True, timeout=10,
        )
        manifest_file = output_dir / "output_manifest.json"
        manifest = json.loads(manifest_file.read_text()) if manifest_file.exists() else None
        return result.returncode, manifest


GOLDEN_GF_ROOMS = ["staircase"]
GOLDEN_FF_ROOMS = ["staircase", "master_bedroom", "kitchen", "pooja", "bathroom", "bathroom",
                   "living", "bedroom", "bedroom", "utility", "store"]


def _normalize_layout(assignments):
    return sorted(
        (a["room_type"] if isinstance(a, dict) else a.room_type,
         a["area_sqm"] if isinstance(a, dict) else a.area_sqm,
         a["zone"] if isinstance(a, dict) else a.zone,
         a["x_min"] if isinstance(a, dict) else a.x_min,
         a["y_min"] if isinstance(a, dict) else a.y_min,
         a["x_max"] if isinstance(a, dict) else a.x_max,
         a["y_max"] if isinstance(a, dict) else a.y_max)
        for a in assignments
    )


def test_room_layout_golden_project_cpp_matches_python_exactly():
    from app.engine.room_layout import assign_rooms_to_floor

    returncode, manifest = _run_engine_with_rooms(
        18.0, 12.0, 2, "III", gf_rooms=GOLDEN_GF_ROOMS, ff_rooms=GOLDEN_FF_ROOMS,
    )
    assert returncode == 0
    assert manifest["generation_status"] == "success"

    py_grid = generate_column_grid(18.0, 12.0, 3.0, 1.5, 1.5, 2, "III")
    py_gf = assign_rooms_to_floor(py_grid, GOLDEN_GF_ROOMS)
    py_ff = assign_rooms_to_floor(py_grid, GOLDEN_FF_ROOMS)

    assert manifest["gf_room_layout"]["unassigned_room_types"] == py_gf.unassigned_room_types
    assert manifest["ff_room_layout"]["unassigned_room_types"] == py_ff.unassigned_room_types

    assert _normalize_layout(manifest["gf_room_layout"]["assignments"]) == _normalize_layout(py_gf.assignments)
    assert _normalize_layout(manifest["ff_room_layout"]["assignments"]) == _normalize_layout(py_ff.assignments)


def test_room_layout_fields_are_optional_in_manifest():
    """No gf_rooms/ff_rooms in the input -> column grid still succeeds,
    and neither room-layout key appears in the manifest (not present
    as null/empty -- genuinely absent, since the CLI contract treats
    room layout as an optional add-on to column grid, not a required
    companion)."""
    returncode, manifest = _run_engine_with_rooms(18.0, 12.0, 2, "III")
    assert returncode == 0
    assert manifest["generation_status"] == "success"
    assert "gf_room_layout" not in manifest
    assert "ff_room_layout" not in manifest


def test_room_layout_no_overlap_verified_from_real_binary_output():
    """Re-verifies the no-overlap geometric property directly against
    the compiled binary's actual output, not just against the C++
    unit tests -- catches anything a JSON serialization step could
    have silently corrupted between the algorithm and the manifest."""
    returncode, manifest = _run_engine_with_rooms(
        18.0, 12.0, 2, "III", ff_rooms=GOLDEN_FF_ROOMS,
    )
    assert returncode == 0
    assignments = manifest["ff_room_layout"]["assignments"]
    for i in range(len(assignments)):
        for j in range(i + 1, len(assignments)):
            a, b = assignments[i], assignments[j]
            overlap_x = a["x_min"] < b["x_max"] and b["x_min"] < a["x_max"]
            overlap_y = a["y_min"] < b["y_max"] and b["y_min"] < a["y_max"]
            assert not (overlap_x and overlap_y), f"{a['room_type']} overlaps {b['room_type']}"


# ---------------------------------------------------------------------------
# Foundation footing sizing cross-validation
# ---------------------------------------------------------------------------

def test_foundation_golden_project_cpp_matches_python_exactly():
    """The exact golden-project interior span/SBC/floor-count case,
    verified through the real CLI bridge against Python's
    size_isolated_footing() — not just internally consistent C++
    tests, agreement with the proven Python module."""
    returncode, manifest = _run_engine(
        18.0, 12.0, 2, "III", sbc_kpa=150, provision_extra_floor=True,
    )
    assert returncode == 0
    assert manifest["generation_status"] == "success"

    from app.engine.foundation import size_isolated_footing
    py_grid = generate_column_grid(18.0, 12.0, 3.0, 1.5, 1.5, 2, "III")
    py_footing = size_isolated_footing(py_grid.span_x, py_grid.span_y, 150, 2, True)

    footing = manifest["footing"]
    assert footing["size_m"] == py_footing.size_m
    assert footing["depth_m"] == py_footing.depth_m
    assert footing["load_kn"] == py_footing.load_kn


def test_foundation_defaults_match_python_pipeline_defaults():
    """sbc_kpa and provision_extra_floor are optional in the input
    JSON — when omitted, the C++ side must default exactly the way
    Python's pipeline.py does (sbc_kpa=150, provision_extra_floor=False),
    not silently diverge."""
    returncode, manifest = _run_engine(18.0, 12.0, 2, "III")  # no sbc_kpa/provision given
    assert returncode == 0

    from app.engine.foundation import size_isolated_footing
    py_grid = generate_column_grid(18.0, 12.0, 3.0, 1.5, 1.5, 2, "III")
    py_footing = size_isolated_footing(py_grid.span_x, py_grid.span_y, 150, 2, False)

    footing = manifest["footing"]
    assert footing["size_m"] == py_footing.size_m
    assert footing["depth_m"] == py_footing.depth_m


def test_foundation_low_sbc_produces_larger_footing_via_real_binary():
    _, poor_soil = _run_engine(18.0, 12.0, 2, "III", sbc_kpa=80)
    _, good_soil = _run_engine(18.0, 12.0, 2, "III", sbc_kpa=200)
    assert poor_soil["footing"]["size_m"] > good_soil["footing"]["size_m"]


# ---------------------------------------------------------------------------
# Slab and beam sizing cross-validation
# ---------------------------------------------------------------------------

def test_slab_beam_golden_project_cpp_matches_python_exactly():
    """The exact golden-project interior span, verified through the
    real CLI bridge against Python's size_slab()/size_beam() — full
    float precision on ld_ratio included, not just rounded figures."""
    returncode, manifest = _run_engine(
        18.0, 12.0, 2, "III", sbc_kpa=150, provision_extra_floor=True,
    )
    assert returncode == 0
    assert manifest["generation_status"] == "success"

    from app.engine.slab_beam import size_slab, size_beam
    py_grid = generate_column_grid(18.0, 12.0, 3.0, 1.5, 1.5, 2, "III")
    py_slab = size_slab(span_m=py_grid.span_x, other_span_m=py_grid.span_y, continuity="continuous")
    py_beam = size_beam(span_m=py_grid.span_x, slab_thickness_mm=py_slab.thickness_mm,
                         beam_type="main", seismic_zone="III")

    slab = manifest["slab"]
    beam = manifest["beam"]
    assert slab["thickness_mm"] == py_slab.thickness_mm
    assert slab["slab_type"] == py_slab.slab_type
    assert slab["ld_ratio"] == py_slab.ld_ratio
    assert beam["depth_mm"] == py_beam.depth_mm
    assert beam["width_mm"] == py_beam.width_mm
    assert beam["ductile_applied"] == py_beam.ductile_applied
    assert beam["ld_ratio"] == py_beam.ld_ratio


def test_slab_beam_non_seismic_zone_no_ductile_overlay_via_real_binary():
    returncode, manifest = _run_engine(18.0, 12.0, 2, "II", sbc_kpa=150)
    assert returncode == 0
    assert manifest["beam"]["ductile_applied"] is False


def test_slab_beam_seismic_zone_forces_ductile_minimums_via_real_binary():
    returncode, manifest = _run_engine(18.0, 12.0, 2, "IV", sbc_kpa=150)
    assert returncode == 0
    beam = manifest["beam"]
    assert beam["ductile_applied"] is True
    assert beam["depth_mm"] >= 300
    assert beam["width_mm"] >= 200
