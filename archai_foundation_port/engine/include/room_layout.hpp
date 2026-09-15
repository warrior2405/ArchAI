// ArchAI Structural Engine — Room Layout (rectangle-splitting)
//
// C++ port of app/engine/room_layout.py. Same build-plan discipline
// as column_grid: this is a faithful, deliberate port of an already-
// proven Python algorithm, not a redesign.
//
// PORTING NOTE: Python's assign_rooms_to_floor() removes a chosen
// FreeRect from the free list via `free_rects.remove(chosen_rect)`,
// which works there because `chosen_rect` is the exact same object
// reference pulled out of a filtered copy of the list. C++ has no
// equivalent "remove this object" operation without either defining
// value equality on FreeRect (risky — two bays could coincidentally
// share dimensions in principle, even if it doesn't happen for any
// tested plot) or tracking by identity. This port tracks the chosen
// rectangle's INDEX in the free list instead, which is unambiguous
// and produces identical behavior to the Python version for every
// case that version actually handles correctly — not a behavior
// change, a more robust mechanism for the same intent.

#pragma once

#include <optional>
#include <string>
#include <unordered_map>
#include <vector>

#include "column_grid.hpp"

namespace archai {

struct FreeRect {
    double x_min, y_min, x_max, y_max;

    double area_sqm() const { return (x_max - x_min) * (y_max - y_min); }
    double width() const { return x_max - x_min; }
    double height() const { return y_max - y_min; }
};

struct RoomAssignment {
    std::string room_type;
    double area_sqm;
    std::string zone;
    double x_min, y_min, x_max, y_max;
    bool below_minimum = false;
};

struct RoomLayout {
    std::vector<RoomAssignment> assignments;
    std::vector<std::string> unassigned_room_types;
};

// Ch8.5.2 — minimum and preferred areas, sqm. Exposed so tests (and
// callers needing a default) can reference the exact same values the
// algorithm uses.
extern const std::unordered_map<std::string, double> MIN_AREA_SQM;
extern const std::unordered_map<std::string, double> PREFERRED_AREA_SQM;

std::vector<FreeRect> free_rects_from_grid(const ColumnGrid& grid);

RoomLayout assign_rooms_to_floor(const ColumnGrid& grid, const std::vector<std::string>& room_types);

}  // namespace archai
