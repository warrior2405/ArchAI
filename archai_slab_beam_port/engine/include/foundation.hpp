// ArchAI Structural Engine — Foundation Footing Sizing
//
// C++ port of app/engine/foundation.py, transcribed exactly from
// Ch8.6.2's size_isolated_footing pseudocode. Same build-plan
// discipline as column_grid and room_layout: a faithful, deliberate
// port of an already-proven Python algorithm.
//
// PORTING NOTE: this module is a genuinely easier port than the
// previous two — every rounding operation here is math::ceil(), which
// behaves identically in Python and C++ (unlike round(), which is
// where column_grid's python_round() workaround came from). No
// object-identity concerns either (unlike room_layout's index-based
// rectangle removal). Ported here as a straightforward translation,
// verified by cross-validation rather than assumed safe because it
// looks simple — the same standard applied to every module so far.
//
// FOOTING_MIN_DEPTH_M is declared here directly rather than pulled
// from a ported structural_constants.py, since that module (Phase 1's
// IS-code constants) hasn't been ported yet — only column_grid.py and
// room_layout.py have. Value matches Python's
// app/structural_constants.py::FOOTING_MIN_DEPTH_M exactly (0.5m, IS
// 1904's D_min).

#pragma once

namespace archai {

// IS 875 Part 1 — dead load constants, transcribed exactly from Ch8.6.2
constexpr double SLAB_UNIT_WEIGHT_KN_M3 = 25.0;
constexpr double SLAB_THICKNESS_ASSUMED_M = 0.150;
constexpr double WALL_LOAD_KN_M2 = 2.5;
constexpr double FINISHES_LOAD_KN_M2 = 1.5;

// IS 875 Part 2 — live load, residential
constexpr double LIVE_LOAD_RESIDENTIAL_KN_M2 = 2.0;

constexpr double COLUMN_SELF_WEIGHT_FACTOR = 1.10;
constexpr double ECCENTRICITY_FACTOR = 1.1;

// IS 1904 — matches Python's structural_constants.FOOTING_MIN_DEPTH_M
constexpr double FOOTING_MIN_DEPTH_M = 0.5;

struct FootingSpec {
    double size_m;   // square footing side length
    double depth_m;
    double load_kn;
    double sbc_kpa;
};

FootingSpec size_isolated_footing(
    double span_x_m, double span_y_m, double sbc_kpa,
    int floor_count, bool provision_extra_floor
);

}  // namespace archai
