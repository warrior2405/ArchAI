# ArchAI Structural Engine — C++ Port

Per the build plan (Section 3.2): prototype every algorithm in Python
first, prove it against the golden project, *then* port the verified
logic to C++ — not design and translate at the same time. Phases 0–6
did the Python side; this is that port, starting from scratch, one
module at a time.

## Status: column grid generation only (Step 4)

**Ported and verified:** column grid generation (`app/engine/column_grid.py`
→ `src/column_grid.cpp`), including the JSON-file bridge contract from
Ch19C (`archai_engine --input <path> --output-dir <path> --log-level
info`, reading `upp_input.json`, writing `output_manifest.json` with
`generation_status`/`error_code` on failure).

**Not yet ported** — still running in the proven Python pipeline
(`app/engine/pipeline.py`): room layout, foundation sizing, staircase
design, slab/beam sizing, IS-code validation, SVG generation, BOQ.
Porting one module completely — algorithm, tests, and the real CLI/JSON
contract all working — before starting the next was deliberate: it
proves the *bridge* works, not just the *math*, and each subsequent
module only needs to add its own logic, not rediscover the contract.

## A real cross-language bug this caught

Python's `round()` uses round-half-to-even (banker's rounding):
`round(2.5) == 2`. C++'s `std::round()` rounds half-away-from-zero:
`std::round(2.5) == 3.0`. The column grid algorithm computes bay count
as `round(buildable_width / target_spacing)` — a value that lands
exactly on a `.5` boundary for entirely ordinary plot dimensions (e.g.
14.25m wide with 1.5m side setbacks gives `11.25 / 4.5 = 2.5` exactly).

A naive `std::round()` port would have silently disagreed with the
proven Python version on any such plot — same input, different bay
count, different column grid, no error, no warning. `python_round()`
in `column_grid.hpp`/`.cpp` reproduces Python's exact tie-breaking
rule, and `tests/test_column_grid.cpp` plus
`backend/tests/test_cpp_engine_bridge.py` both test the exact `2.5`
tie case explicitly — not just spot-checked, verified that the
compiled binary and the Python module produce byte-for-byte identical
output on it.

## Building

```bash
cd engine
mkdir -p build && cd build
cmake .. -DCMAKE_BUILD_TYPE=Release
cmake --build . -j4
```

Requires: CMake ≥3.16, a C++17 compiler, `nlohmann-json3-dev`. Tests
additionally need `libgtest-dev` — the build configures and succeeds
without it, just skips the `archai_tests` target (see `CMakeLists.txt`).

```bash
# On Ubuntu/Debian:
apt-get install cmake nlohmann-json3-dev libgtest-dev g++
```

## Running the tests

```bash
cd engine/build
./archai_tests                    # 8 tests, C++-side (algorithm + python_round)
```

```bash
cd backend
python -m pytest tests/test_cpp_engine_bridge.py -v   # 5 tests, cross-language
```

The Python-side tests invoke the *compiled binary* via `subprocess`,
exactly as FastAPI's real bridge would (Ch19C) — not a Python binding
against the C++ code. They're automatically skipped if the binary
hasn't been built (`engine/build/archai_engine` doesn't exist), so the
rest of the backend test suite never depends on this being built.

## Trying it directly

```bash
mkdir -p /tmp/job/input /tmp/job/output
cat > /tmp/job/input/upp_input.json <<'JSON'
{
  "upp": {
    "plot": {"width_m": 18.0, "length_m": 12.0},
    "building": {"floor_count": 2}
  },
  "country_standards": {
    "front_setback_m": 3.0, "rear_setback_m": 1.5, "side_setback_m": 1.5,
    "seismic_zone": "III"
  }
}
JSON

./build/archai_engine --input /tmp/job/input/upp_input.json --output-dir /tmp/job/output
cat /tmp/job/output/output_manifest.json
```

## What's next for this port

Room layout is the natural next module — it's the most algorithmically
interesting piece already proven in Python (the rectangle-splitting
approach from Phase 6), and porting it would prove the bridge handles
a second, differently-shaped data structure (not just a flat column
list) before attempting the full pipeline.
