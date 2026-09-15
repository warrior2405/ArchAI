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
                 front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5):
    """Invokes the real compiled binary via subprocess, exactly as
    Ch19C's FastAPI bridge does — not a Python binding, an actual
    external process with real file I/O."""
    with tempfile.TemporaryDirectory() as tmpdir:
        input_dir = Path(tmpdir) / "input"
        output_dir = Path(tmpdir) / "output"
        input_dir.mkdir()
        output_dir.mkdir()

        input_payload = {
            "project_id": "test",
            "upp": {"plot": {"width_m": plot_width_m, "length_m": plot_length_m},
                    "building": {"floor_count": floor_count}},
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
