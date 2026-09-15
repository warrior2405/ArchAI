# ArchAI Structural Engine — C++ Port

Per the build plan (Section 3.2): prototype every algorithm in Python
first, prove it against the golden project, *then* port the verified
logic to C++ — not design and translate at the same time. Phases 0–6
did the Python side; this is that port, starting from scratch, one
module at a time.

## Status: column grid (Step 4) and room layout (Step 5) ported

**Ported and verified:** column grid generation (`app/engine/column_grid.py`
→ `src/column_grid.cpp`) and room layout (`app/engine/room_layout.py`
→ `src/room_layout.cpp`, the rectangle-splitting algorithm from Phase
6), both wired into the JSON-file bridge contract from Ch19C
(`archai_engine --input <path> --output-dir <path> --log-level info`,
reading `upp_input.json`, writing `output_manifest.json` with
`generation_status`/`error_code` on failure). Room layout's contract
is deliberately simpler than the full Python pipeline's: the input
JSON supplies each floor's room list directly
(`upp.gf_rooms`/`upp.ff_rooms`, arrays of room-type strings) rather
than deriving it from parking type and room-count fields the way
`pipeline.py::_build_room_list()` does — that derivation is
UPP-interpretation logic, not structural algorithm, and porting it
isn't necessary to prove the room-layout algorithm itself is
identical in both languages. Both floors are optional in the input.

**Not yet ported** — still running in the proven Python pipeline
(`app/engine/pipeline.py`): foundation sizing, staircase design,
slab/beam sizing, IS-code validation, SVG generation, BOQ. One module
at a time, same discipline as always: prove the algorithm and the
bridge together before moving to the next.

## Two real cross-language bugs this caught

**1. Banker's rounding (column grid).** Python's `round()` uses
round-half-to-even: `round(2.5) == 2`. C++'s `std::round()` rounds
half-away-from-zero: `std::round(2.5) == 3.0`. The column grid
algorithm's bay-count calculation lands exactly on a `.5` boundary for
entirely ordinary plot dimensions (e.g. 14.25m wide with 1.5m side
setbacks gives `11.25 / 4.5 = 2.5` exactly). A naive `std::round()`
port would have silently disagreed with the proven Python version on
any such plot. `python_round()` in `column_grid.hpp`/`.cpp` reproduces
Python's exact tie-breaking rule; both `tests/test_column_grid.cpp`
and `backend/tests/test_cpp_engine_bridge.py` test the exact `2.5` tie
case explicitly.

**2. Object-identity removal (room layout).** Python's
`assign_rooms_to_floor()` removes a chosen free rectangle from the
candidate list via `free_rects.remove(chosen_rect)`, which works
because `chosen_rect` is the exact same object reference pulled from a
filtered copy of the list — Python list removal is by value equality,
and dataclass equality compares every field, but there's never
ambiguity in practice because `chosen_rect` IS one particular object.
C++ has no equivalent "remove this object" operation without either
defining value equality on the rectangle type (risky — two bays could
in principle share dimensions) or tracking identity explicitly. The
port tracks the chosen rectangle's *index* in the candidate vector
instead — unambiguous, and confirmed to produce identical output to
the Python version on the golden project's full 11-room floor,
including which rectangles get split and where the leftover pieces go.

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
./archai_tests                    # 16 tests, C++-side (column grid + room layout + python_round)
```

```bash
cd backend
python -m pytest tests/test_cpp_engine_bridge.py -v   # 9 tests, cross-language
```

The Python-side tests invoke the *compiled binary* via `subprocess`,
exactly as FastAPI's real bridge would (Ch19C) — not a Python binding
against the C++ code. They're automatically skipped if the binary
hasn't been built (`engine/build/archai_engine` doesn't exist), so the
rest of the backend test suite never depends on this being built.
Room layout is cross-validated two ways: through the real CLI bridge
(`gf_rooms`/`ff_rooms` in the input JSON) and, separately, via a small
standalone utility (`tools/print_room_layout.cpp`, built as
`print_room_layout`) that exercises the algorithm directly — testing
at both layers means a JSON-serialization bug and an algorithm bug
would show up as different test failures, not get conflated into one.

## Trying it directly

```bash
mkdir -p /tmp/job/input /tmp/job/output
cat > /tmp/job/input/upp_input.json <<'JSON'
{
  "upp": {
    "plot": {"width_m": 18.0, "length_m": 12.0},
    "building": {"floor_count": 2},
    "gf_rooms": ["staircase"],
    "ff_rooms": ["staircase", "master_bedroom", "kitchen", "pooja",
                 "bathroom", "bathroom", "living", "bedroom", "bedroom",
                 "utility", "store"]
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

Foundation sizing is the natural next module — it's a small, self-
contained formula (Ch8.6.2) with no data-structure complexity beyond
what column grid already introduced, making it a good pace-setter
before tackling slab/beam sizing (which depends on both column grid
and foundation output) or the larger SVG generation step.
