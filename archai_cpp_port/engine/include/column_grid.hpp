// ArchAI Structural Engine — Column Grid Generation
//
// C++ port of app/engine/column_grid.py, per the build plan's Section
// 3.2 decision: prototype in Python first (proven against the golden
// project and edge cases), then port a VERIFIED algorithm to C++
// rather than debugging logic and language translation at once.
//
// This header/implementation is a DELIBERATE line-for-line port —
// constants, structure, and the exact rounding behavior are all
// carried over intentionally, not reinvented, so this can be
// cross-validated against the Python version's own test suite.

#pragma once

#include <string>
#include <vector>
#include <stdexcept>

namespace archai {

// Ch8.4 constants — identical values to structural_constants.py
constexpr double MAX_BEAM_SPAN_M = 6.0;
constexpr double MIN_COLUMN_SPACING_M = 3.0;
constexpr double TARGET_COLUMN_SPACING_M = 4.5;

struct ColumnSize {
    int width_mm;
    int depth_mm;
};
constexpr ColumnSize COLUMN_SIZE_G1_MEDIUM_SOIL{230, 300};
constexpr ColumnSize COLUMN_SIZE_G2_PLUS_ZONE_III{300, 450};

struct Column {
    double x;
    double y;
    int width_mm;
    int depth_mm;
    bool is_staircase_column = false;
};

struct ColumnGrid {
    std::vector<Column> columns;
    double span_x = 0.0;
    double span_y = 0.0;
    int n_bays_x = 0;
    int n_bays_y = 0;
    double buildable_w = 0.0;
    double buildable_l = 0.0;
    double origin_x = 0.0;
    double origin_y = 0.0;
};

// Python 3's round() is round-half-to-even (banker's rounding);
// std::round() in C++ is round-half-away-from-zero. This function
// reproduces Python's exact behavior so this port agrees with
// column_grid.py's own output on every input, including tie cases
// (e.g. round(2.5) == 2 in Python, but std::round(2.5) == 3.0 in C++
// — silently porting with plain std::round would make the two
// versions disagree on inputs that happen to land exactly on a .5
// boundary, which a plot-dimension input absolutely can).
long python_round(double value);

// Throws std::invalid_argument if setbacks leave no buildable area —
// matches column_grid.py's ValueError for the same condition.
ColumnGrid generate_column_grid(
    double plot_width_m, double plot_length_m,
    double front_setback_m, double rear_setback_m, double side_setback_m,
    int floor_count, const std::string& seismic_zone
);

ColumnSize get_column_size(int floor_count, const std::string& seismic_zone);

}  // namespace archai
