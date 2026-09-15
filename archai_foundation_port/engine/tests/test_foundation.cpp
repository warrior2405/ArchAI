// Mirrors tests/test_foundation_sizing.py exactly, case for case.

#include <cmath>

#include <gtest/gtest.h>
#include "foundation.hpp"

using namespace archai;

TEST(Foundation, GoldenProjectFootingMatchesManualCalculation) {
    // Golden project's interior column: 4.5m x 4.5m span, SBC 150 kPa,
    // G+1 with provision for an extra floor.
    FootingSpec spec = size_isolated_footing(4.5, 4.5, 150, 2, true);

    double tributary = 4.5 * 4.5;
    double dead = 0.150 * 25 + 2.5 + 1.5;
    double live = 2.0;
    double load_per_floor = (dead + live) * tributary;
    double p_total = load_per_floor * 3 * 1.10;  // 2 floors + 1 provision
    double a_req = (p_total / 150) * 1.1;
    double side = std::ceil(std::sqrt(a_req) * 20) / 20;
    double depth = std::max(0.5, p_total / (side * 150 * side));
    depth = std::ceil(depth * 10) / 10;

    EXPECT_DOUBLE_EQ(spec.size_m, side);
    EXPECT_DOUBLE_EQ(spec.size_m, 2.2);
    EXPECT_DOUBLE_EQ(spec.depth_m, depth);
    EXPECT_DOUBLE_EQ(spec.depth_m, 0.9);
    EXPECT_NEAR(spec.load_kn, p_total, 0.01);
}

TEST(Foundation, NoExtraFloorProvisionGivesSmallerFooting) {
    FootingSpec with_provision = size_isolated_footing(4.5, 4.5, 150, 2, true);
    FootingSpec without_provision = size_isolated_footing(4.5, 4.5, 150, 2, false);
    EXPECT_LE(without_provision.size_m, with_provision.size_m);
    EXPECT_LT(without_provision.load_kn, with_provision.load_kn);
}

TEST(Foundation, LowerSBCRequiresLargerFooting) {
    FootingSpec good_soil = size_isolated_footing(4.5, 4.5, 200, 2, false);
    FootingSpec poor_soil = size_isolated_footing(4.5, 4.5, 80, 2, false);
    EXPECT_GT(poor_soil.size_m, good_soil.size_m);
}

TEST(Foundation, DepthNeverBelow500mmMinimum) {
    // IS 1904 D_min = 500mm, even for a lightly-loaded small span.
    FootingSpec spec = size_isolated_footing(3.0, 3.0, 300, 1, false);
    EXPECT_GE(spec.depth_m, 0.5);
}

TEST(Foundation, FootingSizeRoundsUpToNearest50mm) {
    FootingSpec spec = size_isolated_footing(4.5, 4.5, 150, 2, true);
    // side * 20 should be a whole number (50mm = 1/20 m increments)
    double scaled = spec.size_m * 20;
    EXPECT_DOUBLE_EQ(scaled, std::round(scaled));
}
