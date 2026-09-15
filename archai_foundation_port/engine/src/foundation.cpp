#include "foundation.hpp"

#include <algorithm>
#include <cmath>

namespace archai {

FootingSpec size_isolated_footing(
    double span_x_m, double span_y_m, double sbc_kpa,
    int floor_count, bool provision_extra_floor
) {
    double tributary_area = span_x_m * span_y_m;

    double slab_load_kn_m2 = SLAB_THICKNESS_ASSUMED_M * SLAB_UNIT_WEIGHT_KN_M3;
    double dead_load_kn_m2 = slab_load_kn_m2 + WALL_LOAD_KN_M2 + FINISHES_LOAD_KN_M2;
    double live_load_kn_m2 = LIVE_LOAD_RESIDENTIAL_KN_M2;

    double load_per_floor = (dead_load_kn_m2 + live_load_kn_m2) * tributary_area;
    int effective_floors = floor_count + (provision_extra_floor ? 1 : 0);

    double p_total_kn = load_per_floor * static_cast<double>(effective_floors);
    p_total_kn *= COLUMN_SELF_WEIGHT_FACTOR;

    double a_required_sqm = (p_total_kn / sbc_kpa) * ECCENTRICITY_FACTOR;

    // round up to nearest 50mm
    double footing_side_m = std::ceil(std::sqrt(a_required_sqm) * 20) / 20;

    // depth: max(500mm, P/(B x q x B)), rounded up to nearest 100mm
    double footing_depth_m = std::max(
        FOOTING_MIN_DEPTH_M,
        p_total_kn / (footing_side_m * sbc_kpa * footing_side_m)
    );
    footing_depth_m = std::ceil(footing_depth_m * 10) / 10;

    return FootingSpec{footing_side_m, footing_depth_m, p_total_kn, sbc_kpa};
}

}  // namespace archai
