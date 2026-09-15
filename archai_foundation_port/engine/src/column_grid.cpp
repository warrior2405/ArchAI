#include "column_grid.hpp"

#include <cmath>

namespace archai {

long python_round(double value) {
    double floor_val = std::floor(value);
    double diff = value - floor_val;

    if (diff < 0.5) return static_cast<long>(floor_val);
    if (diff > 0.5) return static_cast<long>(floor_val) + 1;

    // Exactly .5 -- round to even (banker's rounding), matching
    // Python 3's round(). See header comment for why this matters.
    long floor_long = static_cast<long>(floor_val);
    return (floor_long % 2 == 0) ? floor_long : floor_long + 1;
}

ColumnSize get_column_size(int floor_count, const std::string& seismic_zone) {
    bool is_high_zone = (seismic_zone == "III" || seismic_zone == "IV" || seismic_zone == "V");
    if (floor_count >= 3 && is_high_zone) {
        return COLUMN_SIZE_G2_PLUS_ZONE_III;
    }
    return COLUMN_SIZE_G1_MEDIUM_SOIL;
}

ColumnGrid generate_column_grid(
    double plot_width_m, double plot_length_m,
    double front_setback_m, double rear_setback_m, double side_setback_m,
    int floor_count, const std::string& seismic_zone
) {
    double buildable_w = plot_width_m - side_setback_m * 2;
    double buildable_l = plot_length_m - front_setback_m - rear_setback_m;

    if (buildable_w <= 0 || buildable_l <= 0) {
        throw std::invalid_argument(
            "Setbacks leave no buildable area: buildable_w=" + std::to_string(buildable_w) +
            ", buildable_l=" + std::to_string(buildable_l) + ". Plot too small for required setbacks."
        );
    }

    long n_bays_x = std::max(1L, python_round(buildable_w / TARGET_COLUMN_SPACING_M));
    long n_bays_y = std::max(1L, python_round(buildable_l / TARGET_COLUMN_SPACING_M));
    double span_x = buildable_w / static_cast<double>(n_bays_x);
    double span_y = buildable_l / static_cast<double>(n_bays_y);

    // Step 3: validate spans against IS 456 limits (3.0m-6.0m) —
    // identical adjustment logic to column_grid.py.
    if (span_x > MAX_BEAM_SPAN_M) {
        n_bays_x += 1;
        span_x = buildable_w / static_cast<double>(n_bays_x);
    }
    if (span_y > MAX_BEAM_SPAN_M) {
        n_bays_y += 1;
        span_y = buildable_l / static_cast<double>(n_bays_y);
    }
    if (span_x < MIN_COLUMN_SPACING_M && n_bays_x > 1) {
        n_bays_x -= 1;
        span_x = buildable_w / static_cast<double>(n_bays_x);
    }
    if (span_y < MIN_COLUMN_SPACING_M && n_bays_y > 1) {
        n_bays_y -= 1;
        span_y = buildable_l / static_cast<double>(n_bays_y);
    }

    ColumnSize size = get_column_size(floor_count, seismic_zone);

    ColumnGrid grid;
    grid.span_x = span_x;
    grid.span_y = span_y;
    grid.n_bays_x = static_cast<int>(n_bays_x);
    grid.n_bays_y = static_cast<int>(n_bays_y);
    grid.buildable_w = buildable_w;
    grid.buildable_l = buildable_l;
    grid.origin_x = side_setback_m;
    grid.origin_y = rear_setback_m;

    for (long i = 0; i <= n_bays_x; ++i) {
        for (long j = 0; j <= n_bays_y; ++j) {
            double x = side_setback_m + static_cast<double>(i) * span_x;
            double y = rear_setback_m + static_cast<double>(j) * span_y;
            grid.columns.push_back(Column{x, y, size.width_mm, size.depth_mm, false});
        }
    }

    return grid;
}

}  // namespace archai
