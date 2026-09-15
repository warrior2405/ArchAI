// Cross-validation utility, not part of the production engine binary.
//
// Prints the golden project's room layout in a format directly
// diffable against Python's output, for backend/tests/
// test_cpp_engine_bridge.py::test_room_layout_cpp_matches_python_exactly.
//
// Exists as its own small binary (rather than a CLI flag on
// archai_engine) because room layout isn't wired into the production
// JSON bridge yet — see engine/README.md's "what's next" note. This
// lets the algorithm be cross-validated for real now, without
// pretending the CLI contract already covers it.

#include <algorithm>
#include <iomanip>
#include <iostream>

#include "column_grid.hpp"
#include "room_layout.hpp"

using namespace archai;

int main() {
    ColumnGrid grid = generate_column_grid(12.0, 18.0, 3.0, 1.5, 1.5, 2, "III");
    std::vector<std::string> rooms = {
        "staircase", "master_bedroom", "kitchen", "pooja", "bathroom", "bathroom",
        "living", "bedroom", "bedroom", "utility", "store",
    };
    RoomLayout layout = assign_rooms_to_floor(grid, rooms);

    std::cout << std::fixed << std::setprecision(3);
    for (const auto& a : layout.assignments) {
        std::cout << "('" << a.room_type << "', " << a.area_sqm << ", '" << a.zone << "', "
                  << a.x_min << ", " << a.y_min << ", " << a.x_max << ", " << a.y_max << ", "
                  << (a.below_minimum ? "True" : "False") << ")\n";
    }
    return 0;
}
