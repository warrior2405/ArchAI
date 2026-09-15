# ArchAI Structural Engine — C++ Port

Per the build plan (Section 3.2): prototype every algorithm in Python
first, prove it against the golden project, *then* port the verified
logic to C++ — not design and translate at the same time. Phases 0–6
did the Python side; this is that port, starting from scratch, one
module at a time.

## Status: column grid (Step 4), room layout (Step 5), and foundation footing sizing (Step 6) ported

**Ported and verified:** column grid generation (`app/engine/column_grid.py`
→ `src/column_grid.cpp`), room layout (`app/engine/room_layout.py`
→ `src/room_layout.cpp`), and foundation footing sizing
(`app/engine/foundation.py` → `src/foundation.cpp`), all wired into
the JSON-file bridge contract from Ch19C (`archai_engine --input
<path> --output-dir <path> --log-level info`, reading
`upp_input.json`, writing `output_manifest.json` with
`generation_status`/`error_code` on failure). Foundation sizing takes
`sbc_kpa` and `provision_extra_floor` from the input JSON's `upp.plot`
and `upp.building` objects respectively, defaulting exactly the way
Python's `pipeline.py` does (`sbc_kpa=150`, `provision_extra_floor=false`)
when omitted — confirmed identical by a dedicated cross-validation
test, not just assumed from reading both implementations.

**Not yet ported** — still running in the proven Python pipeline
(`app/engine/pipeline.py`): staircase design, slab/beam sizing,
IS-code validation, SVG generation, BOQ. One module at a time, same
discipline as always: prove the algorithm and the bridge together
before moving to the next.

## Three real cross-language findings so far

**1. Banker's rounding (column grid).** Python's `round()` uses
round-half-to-even: `round(2.5) == 2`. C++'s `std::round()` rounds
half-away-from-zero: `std::round(2.5) == 3.0`. The column grid
algorithm's bay-count calculation lands exactly on a `.5` boundary for
entirely ordinary plot dimensions. A naive `std::round()` port would
have silently disagreed with the proven Python version. `python_round()`
in `column_grid.hpp`/`.cpp` reproduces Python's exact tie-breaking
rule; both the C++ test suite and the Python-side bridge test verify
the exact `2.5` tie case explicitly.

**2. Object-identity removal (room layout).** Python's
`assign_rooms_to_floor()` removes a chosen free rectangle via
`free_rects.remove(chosen_rect)`, relying on object-reference equality
that's unambiguous in practice but has no direct C++ equivalent
without risky value-equality on the rectangle type. The port tracks
the chosen rectangle's *index* instead — confirmed to produce
identical output to Python on the golden project's full 11-room floor,
including which rectangles split and where the leftover pieces land.

**3. Foundation sizing — no language-semantics gap found, and that
itself was worth confirming rather than assuming.** Every rounding
operation in this module is `math.ceil()`/`std::ceil()`, which behaves
identically in both languages (no banker's-rounding-style surprise).
The port is a direct, low-risk translation — verified by
cross-validation anyway, on the exact golden-project interior span
(`size_m=2.15`, `depth_m=0.9`, `load_kn=603.28125`, matching Python to
the last decimal), the same standard applied to every module
regardless of how "obviously safe" the translation looked going in.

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
./archai_tests                    # 21 tests, C++-side (column grid + room layout + foundation + python_round)
```

```bash
cd backend
python -m pytest tests/test_cpp_engine_bridge.py -v   # 12 tests, cross-language
```

The Python-side tests invoke the *compiled binary* via `subprocess`,
exactly as FastAPI's real bridge would (Ch19C) — not a Python binding
against the C++ code. They're automatically skipped if the binary
hasn't been built (`engine/build/archai_engine` doesn't exist), so the
rest of the backend test suite never depends on this being built.
Room layout is additionally cross-validated through a small standalone
utility (`tools/print_room_layout.cpp`) that exercises the algorithm
directly, alongside the CLI-bridge test — testing at both layers means
a JSON-serialization bug and an algorithm bug would show up as
different test failures, not get conflated into one.

## Trying it directly

```bash
mkdir -p /tmp/job/input /tmp/job/output
cat > /tmp/job/input/upp_input.json <<'JSON'
{
  "upp": {
    "plot": {"width_m": 18.0, "length_m": 12.0, "sbc_kpa": 150},
    "building": {"floor_count": 2, "provision_extra_floor": true},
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

Slab and beam sizing (Ch8.8) is the natural next module — it depends
on the column grid's spans (already ported) and, for the roof slab
case, nothing from foundation, so it's a clean next step before
tackling IS-code validation, which depends on outputs from column
grid, foundation, and slab/beam all together.
