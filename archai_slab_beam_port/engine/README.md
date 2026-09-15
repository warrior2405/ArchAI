# ArchAI Structural Engine — C++ Port

Per the build plan (Section 3.2): prototype every algorithm in Python
first, prove it against the golden project, *then* port the verified
logic to C++ — not design and translate at the same time. Phases 0–6
did the Python side; this is that port, starting from scratch, one
module at a time.

## Status: column grid (Step 4), room layout (Step 5), foundation footing sizing (Step 6), and slab/beam sizing (Step 8) ported

**Ported and verified:** column grid generation, room layout, foundation
footing sizing, and slab/beam sizing (`app/engine/column_grid.py`,
`room_layout.py`, `foundation.py`, `slab_beam.py` → `src/*.cpp`), all
wired into the JSON-file bridge contract from Ch19C (`archai_engine
--input <path> --output-dir <path> --log-level info`, reading
`upp_input.json`, writing `output_manifest.json` with
`generation_status`/`error_code` on failure). Slab/beam sizing depends
on four constants and one function from Phase 1's
`structural_constants.py` (not yet ported as its own module) —
declared directly in `slab_beam.hpp` with exact transcribed values,
same pattern as foundation.hpp's `FOOTING_MIN_DEPTH_M`.

**Not yet ported** — still running in the proven Python pipeline
(`app/engine/pipeline.py`): staircase design, IS-code validation, SVG
generation, BOQ. One module at a time, same discipline as always:
prove the algorithm and the bridge together before moving to the next.

## Four real cross-language findings so far

**1. Banker's rounding (column grid).** Python's `round()` is
round-half-to-even; C++'s `std::round()` rounds half-away-from-zero.
The column grid's bay-count calculation lands exactly on a `.5`
boundary for entirely ordinary plot dimensions. A Python-compatible
`python_round()` was written and verified on the exact tie case
(`11.25 / 4.5 = 2.5`).

**2. Object-identity removal (room layout).** Python removes a chosen
free rectangle via `list.remove()`, relying on object-reference
equality with no direct C++ equivalent. The port tracks the chosen
rectangle's index instead — confirmed identical to Python on the
golden project's full 11-room floor.

**3. Foundation sizing — no gap found, confirmed rather than assumed.**
Every rounding operation is `ceil()`-based, identical in both
languages. Cross-validated anyway; matched Python to the last decimal.

**4. Slab/beam sizing — same story as foundation.** `_round_up_5mm()`
is `ceil()`-based throughout, no banker's-rounding trap. The one
subtlety was scope, not semantics: this module reaches into Phase 1's
constants for the ductile-detailing overlay, which meant deciding
*where* those four values and one function should live before any
porting could start (declared directly in `slab_beam.hpp`, not
inherited from a not-yet-ported `structural_constants` module).
Cross-validated against the golden project's interior span end to end
— slab thickness, beam depth/width, ductile flag, and the beam's
`ld_ratio` (`11.904761904761905`) all matched Python to full float
precision, not just the rounded millimetre figures.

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
./archai_tests                    # 32 tests, C++-side (column grid + room layout + foundation + slab/beam + python_round)
```

```bash
cd backend
python -m pytest tests/test_cpp_engine_bridge.py -v   # 15 tests, cross-language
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

Staircase design (Ch8.7.1) is the natural next module — small,
self-contained, and independent of the other four already ported, a
reasonable pace-setter before IS-code validation, which depends on
outputs from column grid, foundation, and slab/beam together. SVG
generation and BOQ stay in Python until ported, same pattern
throughout.
