// Mirrors tests/test_room_layout.py exactly, case for case — same
// discipline as test_column_grid.cpp: identical output is the whole
// point of a port.

#include <gtest/gtest.h>
#include "column_grid.hpp"
#include "room_layout.hpp"

using namespace archai;

namespace {
ColumnGrid golden_grid() {
    return generate_column_grid(12.0, 18.0, 3.0, 1.5, 1.5, 2, "III");
}

const std::vector<std::string> GOLDEN_ROOMS = {
    "staircase", "master_bedroom", "kitchen", "pooja", "bathroom", "bathroom",
    "living", "bedroom", "bedroom", "utility", "store",
};
}  // namespace

TEST(RoomLayout, GoldenProjectAll11RoomsPlaced) {
    ColumnGrid grid = golden_grid();
    RoomLayout layout = assign_rooms_to_floor(grid, GOLDEN_ROOMS);
    EXPECT_TRUE(layout.unassigned_room_types.empty());
    EXPECT_EQ(layout.assignments.size(), 11u);
}

TEST(RoomLayout, NoRoomBelowMinimumAreaForGoldenProject) {
    ColumnGrid grid = golden_grid();
    RoomLayout layout = assign_rooms_to_floor(grid, GOLDEN_ROOMS);
    for (const auto& a : layout.assignments) {
        EXPECT_FALSE(a.below_minimum) << a.room_type << " at " << a.area_sqm << "sqm is below minimum";
    }
}

TEST(RoomLayout, MasterBedroomPlacedInSWZone) {
    ColumnGrid grid = golden_grid();
    RoomLayout layout = assign_rooms_to_floor(grid, GOLDEN_ROOMS);
    auto it = std::find_if(layout.assignments.begin(), layout.assignments.end(),
        [](const RoomAssignment& a) { return a.room_type == "master_bedroom"; });
    ASSERT_NE(it, layout.assignments.end());
    EXPECT_EQ(it->zone, "SW");
}

TEST(RoomLayout, KitchenPlacedInSEZone) {
    ColumnGrid grid = golden_grid();
    RoomLayout layout = assign_rooms_to_floor(grid, GOLDEN_ROOMS);
    auto it = std::find_if(layout.assignments.begin(), layout.assignments.end(),
        [](const RoomAssignment& a) { return a.room_type == "kitchen"; });
    ASSERT_NE(it, layout.assignments.end());
    EXPECT_EQ(it->zone, "SE");
}

TEST(RoomLayout, MasterBedroomAndKitchenAreOnThePerimeter) {
    ColumnGrid grid = golden_grid();
    RoomLayout layout = assign_rooms_to_floor(grid, GOLDEN_ROOMS);
    for (const std::string& room_type : {"master_bedroom", "kitchen"}) {
        auto it = std::find_if(layout.assignments.begin(), layout.assignments.end(),
            [&](const RoomAssignment& a) { return a.room_type == room_type; });
        ASSERT_NE(it, layout.assignments.end());
        constexpr double eps = 1e-6;
        bool on_perimeter =
            std::abs(it->x_min - grid.origin_x) < eps
            || std::abs(it->x_max - (grid.origin_x + grid.buildable_w)) < eps
            || std::abs(it->y_min - grid.origin_y) < eps
            || std::abs(it->y_max - (grid.origin_y + grid.buildable_l)) < eps;
        EXPECT_TRUE(on_perimeter) << room_type << " not on perimeter";
    }
}

TEST(RoomLayout, NoTwoRoomsOverlap) {
    ColumnGrid grid = golden_grid();
    RoomLayout layout = assign_rooms_to_floor(grid, GOLDEN_ROOMS);
    const auto& assignments = layout.assignments;
    for (size_t i = 0; i < assignments.size(); ++i) {
        for (size_t j = i + 1; j < assignments.size(); ++j) {
            const auto& a = assignments[i];
            const auto& b = assignments[j];
            bool overlap_x = a.x_min < b.x_max && b.x_min < a.x_max;
            bool overlap_y = a.y_min < b.y_max && b.y_min < a.y_max;
            EXPECT_FALSE(overlap_x && overlap_y) << a.room_type << " overlaps " << b.room_type;
        }
    }
}

TEST(RoomLayout, MoreRoomsThanBaysStillWorksViaSplitting) {
    // Comfortably enough total area, but fewer structural bays than rooms.
    ColumnGrid grid = generate_column_grid(12.0, 9.0, 3.0, 1.5, 1.5, 1, "II");
    std::vector<std::string> small_room_set = {"staircase", "master_bedroom", "kitchen", "bathroom", "bathroom"};

    double total_min_area = 0;
    for (const auto& r : small_room_set) total_min_area += MIN_AREA_SQM.at(r);
    ASSERT_GT(grid.buildable_w * grid.buildable_l, total_min_area * 1.3);
    ASSERT_LT(static_cast<size_t>(grid.n_bays_x * grid.n_bays_y), small_room_set.size());

    RoomLayout layout = assign_rooms_to_floor(grid, small_room_set);
    EXPECT_TRUE(layout.unassigned_room_types.empty());
    EXPECT_EQ(layout.assignments.size(), small_room_set.size());
}

TEST(RoomLayout, GenuinelyImpossibleCaseReportsUnassignedNotCrash) {
    ColumnGrid grid = generate_column_grid(6.0, 6.0, 1.0, 1.0, 1.0, 1, "II");
    std::vector<std::string> huge_room_list(10, "master_bedroom");
    RoomLayout layout = assign_rooms_to_floor(grid, huge_room_list);
    EXPECT_EQ(layout.assignments.size() + layout.unassigned_room_types.size(), huge_room_list.size());
}
