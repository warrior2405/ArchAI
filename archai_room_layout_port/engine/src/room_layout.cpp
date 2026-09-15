#include "room_layout.hpp"

#include <algorithm>
#include <cmath>

namespace archai {

const std::unordered_map<std::string, double> MIN_AREA_SQM = {
    {"master_bedroom", 11.0}, {"bedroom", 9.5}, {"living", 11.0}, {"kitchen", 5.0},
    {"bathroom", 2.4}, {"staircase", 3.0}, {"pooja", 2.5}, {"study", 5.0},
    {"utility", 3.0}, {"store", 2.0}, {"dining", 6.0},
};

const std::unordered_map<std::string, double> PREFERRED_AREA_SQM = {
    {"master_bedroom", 16.0}, {"bedroom", 12.5}, {"living", 21.5}, {"kitchen", 8.5},
    {"bathroom", 4.25}, {"staircase", 4.0}, {"pooja", 5.0}, {"study", 9.5},
    {"utility", 5.25}, {"store", 3.75}, {"dining", 8.0},
};

static const std::unordered_map<std::string, std::vector<std::string>> ZONE_PREFERENCE = {
    {"staircase", {"CENTER", "N", "S", "E", "W"}},
    {"master_bedroom", {"SW", "S", "W", "CENTER"}},
    {"kitchen", {"SE", "S", "E", "CENTER"}},
    {"pooja", {"NE", "N", "E", "CENTER"}},
    {"living", {"N", "NE", "E", "CENTER"}},
    {"dining", {"SE", "S", "E", "CENTER"}},
    {"bedroom", {"S", "SW", "W", "CENTER"}},
    {"study", {"NW", "W", "N", "CENTER"}},
    {"utility", {"S", "SW", "SE", "CENTER"}},
    {"store", {"S", "SW", "SE", "CENTER"}},
    {"bathroom", {"CENTER", "S", "W", "E", "N"}},
};

static const std::vector<std::string> DEFAULT_ZONE_PREFERENCE = {"CENTER"};

// Ch8.5.1: "must be on external wall"
static bool is_perimeter_required(const std::string& room_type) {
    return room_type == "master_bedroom" || room_type == "kitchen";
}

static constexpr double SPLIT_THRESHOLD_FACTOR = 1.4;

std::vector<FreeRect> free_rects_from_grid(const ColumnGrid& grid) {
    std::vector<FreeRect> rects;
    for (int i = 0; i < grid.n_bays_x; ++i) {
        for (int j = 0; j < grid.n_bays_y; ++j) {
            double x_min = grid.origin_x + i * grid.span_x;
            double x_max = grid.origin_x + (i + 1) * grid.span_x;
            double y_min = grid.origin_y + j * grid.span_y;
            double y_max = grid.origin_y + (j + 1) * grid.span_y;
            rects.push_back(FreeRect{x_min, y_min, x_max, y_max});
        }
    }
    return rects;
}

static std::string zone_of(const FreeRect& rect, const ColumnGrid& grid) {
    double x_frac = ((rect.x_min + rect.x_max) / 2 - grid.origin_x) / grid.buildable_w;
    double y_frac = ((rect.y_min + rect.y_max) / 2 - grid.origin_y) / grid.buildable_l;
    std::string ns = (y_frac < 0.4) ? "S" : (y_frac > 0.6) ? "N" : "";
    std::string ew = (x_frac < 0.4) ? "W" : (x_frac > 0.6) ? "E" : "";
    std::string zone = ns + ew;
    return zone.empty() ? "CENTER" : zone;
}

static bool is_perimeter(const FreeRect& rect, const ColumnGrid& grid) {
    constexpr double eps = 1e-6;
    return std::abs(rect.x_min - grid.origin_x) < eps
        || std::abs(rect.x_max - (grid.origin_x + grid.buildable_w)) < eps
        || std::abs(rect.y_min - grid.origin_y) < eps
        || std::abs(rect.y_max - (grid.origin_y + grid.buildable_l)) < eps;
}

static double centroid_distance(const FreeRect& rect, const ColumnGrid& grid) {
    double cx = grid.origin_x + grid.buildable_w / 2;
    double cy = grid.origin_y + grid.buildable_l / 2;
    double bx = (rect.x_min + rect.x_max) / 2, by = (rect.y_min + rect.y_max) / 2;
    return std::sqrt((bx - cx) * (bx - cx) + (by - cy) * (by - cy));
}

// Returns {piece_for_room, leftover_or_nullopt}. See header note on
// why the caller (assign_rooms_to_floor) tracks indices rather than
// relying on value/identity semantics here.
static std::pair<FreeRect, std::optional<FreeRect>> split_rect(const FreeRect& rect, double needed_area) {
    if (rect.width() >= rect.height()) {
        double cut_width = std::min(rect.width(), std::max(needed_area / rect.height(), 0.1));
        double leftover_width = rect.width() - cut_width;
        if (leftover_width < 1.5) return {rect, std::nullopt};
        FreeRect piece{rect.x_min, rect.y_min, rect.x_min + cut_width, rect.y_max};
        FreeRect leftover{rect.x_min + cut_width, rect.y_min, rect.x_max, rect.y_max};
        return {piece, leftover};
    } else {
        double cut_height = std::min(rect.height(), std::max(needed_area / rect.width(), 0.1));
        double leftover_height = rect.height() - cut_height;
        if (leftover_height < 1.5) return {rect, std::nullopt};
        FreeRect piece{rect.x_min, rect.y_min, rect.x_max, rect.y_min + cut_height};
        FreeRect leftover{rect.x_min, rect.y_min + cut_height, rect.x_max, rect.y_max};
        return {piece, leftover};
    }
}

static double round_to(double value, int decimals) {
    double factor = std::pow(10, decimals);
    return std::round(value * factor) / factor;
}

RoomLayout assign_rooms_to_floor(const ColumnGrid& grid, const std::vector<std::string>& room_types) {
    std::vector<FreeRect> free_rects = free_rects_from_grid(grid);
    RoomLayout layout;

    for (const auto& room_type : room_types) {
        double min_area = MIN_AREA_SQM.count(room_type) ? MIN_AREA_SQM.at(room_type) : 5.0;
        double pref_area = PREFERRED_AREA_SQM.count(room_type)
            ? PREFERRED_AREA_SQM.at(room_type) : min_area * 1.3;
        const std::vector<std::string>& preferences =
            ZONE_PREFERENCE.count(room_type) ? ZONE_PREFERENCE.at(room_type) : DEFAULT_ZONE_PREFERENCE;

        // Candidate indices into free_rects, filtered to perimeter if required.
        std::vector<size_t> candidates;
        for (size_t i = 0; i < free_rects.size(); ++i) candidates.push_back(i);
        if (is_perimeter_required(room_type)) {
            std::vector<size_t> perim;
            for (size_t idx : candidates) {
                if (is_perimeter(free_rects[idx], grid)) perim.push_back(idx);
            }
            if (!perim.empty()) candidates = perim;
        }

        std::optional<size_t> chosen_idx;
        for (const auto& zone : preferences) {
            std::vector<size_t> zone_matches;
            for (size_t idx : candidates) {
                if (zone_of(free_rects[idx], grid) == zone && free_rects[idx].area_sqm() >= min_area) {
                    zone_matches.push_back(idx);
                }
            }
            if (zone_matches.empty()) continue;

            // best-fit: smallest area, then closest to centroid
            std::sort(zone_matches.begin(), zone_matches.end(), [&](size_t a, size_t b) {
                double area_a = free_rects[a].area_sqm(), area_b = free_rects[b].area_sqm();
                if (area_a != area_b) return area_a < area_b;
                return centroid_distance(free_rects[a], grid) < centroid_distance(free_rects[b], grid);
            });
            chosen_idx = zone_matches.front();
            break;
        }

        if (!chosen_idx.has_value()) {
            std::vector<size_t> big_enough;
            for (size_t idx : candidates) {
                if (free_rects[idx].area_sqm() >= min_area) big_enough.push_back(idx);
            }
            if (!big_enough.empty()) {
                std::sort(big_enough.begin(), big_enough.end(), [&](size_t a, size_t b) {
                    double area_a = free_rects[a].area_sqm(), area_b = free_rects[b].area_sqm();
                    if (area_a != area_b) return area_a < area_b;
                    return centroid_distance(free_rects[a], grid) < centroid_distance(free_rects[b], grid);
                });
                chosen_idx = big_enough.front();
            }
        }

        if (!chosen_idx.has_value()) {
            layout.unassigned_room_types.push_back(room_type);
            continue;
        }

        FreeRect chosen = free_rects[*chosen_idx];
        free_rects.erase(free_rects.begin() + *chosen_idx);

        FreeRect used_rect = chosen;
        if (chosen.area_sqm() > pref_area * SPLIT_THRESHOLD_FACTOR) {
            auto [piece, leftover] = split_rect(chosen, pref_area);
            if (leftover.has_value()) free_rects.push_back(*leftover);
            used_rect = piece;
        }

        RoomAssignment assignment;
        assignment.room_type = room_type;
        assignment.area_sqm = round_to(used_rect.area_sqm(), 2);
        assignment.zone = zone_of(used_rect, grid);
        assignment.x_min = round_to(used_rect.x_min, 3);
        assignment.y_min = round_to(used_rect.y_min, 3);
        assignment.x_max = round_to(used_rect.x_max, 3);
        assignment.y_max = round_to(used_rect.y_max, 3);
        assignment.below_minimum = used_rect.area_sqm() < min_area;
        layout.assignments.push_back(assignment);
    }

    return layout;
}

}  // namespace archai
