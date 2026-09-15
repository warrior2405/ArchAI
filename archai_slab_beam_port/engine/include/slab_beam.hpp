// ArchAI Structural Engine — Slab and Beam Sizing
//
// C++ port of app/engine/slab_beam.py, transcribed from Ch8.8.1 (slab)
// and Ch8.8.2 (beam) table-derived formulas. Same build-plan
// discipline as every prior module: a faithful, deliberate port,
// cross-validated rather than assumed correct.
//
// PORTING NOTE: like foundation.cpp, every rounding operation here is
// ceil()-based (_round_up_5mm), which behaves identically in Python
// and C++ — no banker's-rounding trap. The one thing worth flagging:
// this module depends on four values from Phase 1's
// structural_constants.py (SLAB_MIN_THICKNESS_MM,
// ROOF_SLAB_EXTRA_THICKNESS_FRACTION, DUCTILE_BEAM_MIN_DEPTH_MM,
// DUCTILE_BEAM_MIN_WIDTH_MM) and one function
// (ductile_detailing_required()). That module hasn't been ported yet,
// so — same pattern as foundation.hpp's FOOTING_MIN_DEPTH_M — the
// needed constants are declared directly here, with their exact
// Python values, rather than waiting on a full structural_constants
// port that isn't otherwise needed yet.

#pragma once

#include <optional>
#include <string>

namespace archai {

// Ch8.8.1 — L/d ratios by slab type/continuity
constexpr int SLAB_LD_ONE_WAY_SS = 20;
constexpr int SLAB_LD_ONE_WAY_CONTINUOUS = 26;
constexpr int SLAB_LD_TWO_WAY_SS = 20;
constexpr int SLAB_LD_TWO_WAY_CONTINUOUS = 32;

// Ch8.8.2 — beam depth divisors
constexpr int MAIN_BEAM_DEPTH_DIVISOR = 12;
constexpr int SECONDARY_BEAM_DEPTH_DIVISOR = 15;
constexpr int CANTILEVER_BEAM_DEPTH_DIVISOR = 7;
constexpr int BEAM_MIN_WIDTH_MM = 200;
constexpr int CANTILEVER_MIN_WIDTH_MM = 150;
constexpr int LINTEL_MM_PER_300MM_SPAN = 60;

// From Phase 1's structural_constants.py — not yet ported as its own
// module; values transcribed exactly (see header note above).
constexpr int SLAB_MIN_THICKNESS_MM = 120;
constexpr double ROOF_SLAB_EXTRA_THICKNESS_FRACTION = 0.10;
constexpr int DUCTILE_BEAM_MIN_DEPTH_MM = 300;
constexpr int DUCTILE_BEAM_MIN_WIDTH_MM = 200;

// Matches structural_constants.py::ductile_detailing_required() —
// IS 13920 applies for Zone III, IV, V.
bool ductile_detailing_required(const std::string& seismic_zone);

struct SlabSpec {
    int thickness_mm;
    std::string slab_type;   // "one_way" | "two_way"
    std::string continuity;  // "simply_supported" | "continuous"
    int ld_ratio;
    bool is_roof;
};

// span_m is the shorter span (governs two-way slab design per IS
// 456). See slab_beam.py's own docstring for the documented,
// deliberate deviation from one of Ch8.8.1's four worked examples
// (two-way continuous slab) — the consistent ceil-to-5mm rule is
// used here too, not a special case to match that one inconsistency.
SlabSpec size_slab(double span_m, double other_span_m,
                    const std::string& continuity = "continuous", bool is_roof = false);

struct BeamSpec {
    int depth_mm;
    int width_mm;
    std::string beam_type;  // "main" | "secondary" | "cantilever" | "lintel"
    bool ductile_applied;
    double ld_ratio;
};

// beam_type: "main", "secondary", or "cantilever". Lintel sizing is
// size_lintel() below, since it's driven by opening width, not span.
BeamSpec size_beam(double span_m, int slab_thickness_mm, const std::string& beam_type,
                    const std::optional<std::string>& seismic_zone = std::nullopt);

BeamSpec size_lintel(double opening_width_m, int wall_thickness_mm);

}  // namespace archai
