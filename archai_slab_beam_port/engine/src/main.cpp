// ArchAI structural engine — CLI entry point.
//
// Implements the exact bridge contract from Ch19C: invoked as
//   archai_engine --input <path> --output-dir <path> --log-level info
// reads upp_input.json, writes output_manifest.json to the output
// directory. No network interface, per Ch19C's own description —
// filesystem JSON in, filesystem JSON out.
//
// SCOPE, stated plainly: this port covers Step 4 (column grid), Step
// 5 (room layout), Step 6 (foundation sizing), and Step 8 (slab/beam
// sizing) — not the full Track A pipeline. Staircase design, IS-code
// validation, and SVG generation all still run in Python
// (app/engine/pipeline.py), proven and tested there.
//
// Room layout's JSON contract is deliberately simpler than the Python
// pipeline's: this binary expects the input JSON to specify each
// floor's room list directly (`upp.gf_rooms` / `upp.ff_rooms`, arrays
// of room-type strings), rather than deriving that list from parking
// type, bedroom count, and the optional-room flags the way Python's
// `pipeline.py::_build_room_list()` does. That derivation logic
// hasn't been ported — it's UPP-interpretation logic, not structural
// algorithm, and porting it isn't necessary to prove the room-layout
// algorithm itself works identically in both languages. Both floors
// are optional in the input; either or both may be omitted.

#include <fstream>
#include <iostream>
#include <sstream>
#include <string>

#include <nlohmann/json.hpp>

#include "column_grid.hpp"
#include "room_layout.hpp"
#include "foundation.hpp"
#include "slab_beam.hpp"

using json = nlohmann::json;

namespace {

struct CliArgs {
    std::string input_path;
    std::string output_dir;
    std::string log_level = "info";
};

CliArgs parse_args(int argc, char** argv) {
    CliArgs args;
    for (int i = 1; i < argc; ++i) {
        std::string arg = argv[i];
        if (arg == "--input" && i + 1 < argc) {
            args.input_path = argv[++i];
        } else if (arg == "--output-dir" && i + 1 < argc) {
            args.output_dir = argv[++i];
        } else if (arg == "--log-level" && i + 1 < argc) {
            args.log_level = argv[++i];
        }
    }
    return args;
}

void write_failure_manifest(const std::string& output_dir, const std::string& error_code,
                             const std::string& message) {
    json manifest;
    manifest["generation_status"] = "failed";
    manifest["error_code"] = error_code;
    manifest["message"] = message;
    std::ofstream out(output_dir + "/output_manifest.json");
    out << manifest.dump(2);
}

json room_layout_to_json(const archai::RoomLayout& layout) {
    json assignments = json::array();
    for (const auto& a : layout.assignments) {
        assignments.push_back({
            {"room_type", a.room_type}, {"area_sqm", a.area_sqm}, {"zone", a.zone},
            {"x_min", a.x_min}, {"y_min", a.y_min}, {"x_max", a.x_max}, {"y_max", a.y_max},
            {"below_minimum", a.below_minimum},
        });
    }
    return {
        {"assignments", assignments},
        {"unassigned_room_types", layout.unassigned_room_types},
    };
}

}  // namespace

int main(int argc, char** argv) {
    CliArgs args = parse_args(argc, argv);

    if (args.input_path.empty() || args.output_dir.empty()) {
        std::cerr << "Usage: archai_engine --input <upp_input.json> --output-dir <dir> "
                     "[--log-level info]" << std::endl;
        return 1;
    }

    std::ifstream input_file(args.input_path);
    if (!input_file.is_open()) {
        write_failure_manifest(args.output_dir, "INPUT_NOT_FOUND",
                                "Could not open input file: " + args.input_path);
        return 1;
    }

    json input;
    try {
        input_file >> input;
    } catch (const json::parse_error& e) {
        write_failure_manifest(args.output_dir, "INPUT_PARSE_ERROR", e.what());
        return 1;
    }

    try {
        json upp = input.at("upp");
        json country_standards = input.at("country_standards");

        double plot_width_m = upp.at("plot").at("width_m").get<double>();
        double plot_length_m = upp.at("plot").at("length_m").get<double>();
        int floor_count = upp.at("building").value("floor_count", 2);

        double front_setback_m = country_standards.at("front_setback_m").get<double>();
        double rear_setback_m = country_standards.at("rear_setback_m").get<double>();
        double side_setback_m = country_standards.at("side_setback_m").get<double>();
        std::string seismic_zone = country_standards.at("seismic_zone").get<std::string>();

        archai::ColumnGrid grid = archai::generate_column_grid(
            plot_width_m, plot_length_m, front_setback_m, rear_setback_m,
            side_setback_m, floor_count, seismic_zone
        );

        json columns_json = json::array();
        for (const auto& col : grid.columns) {
            columns_json.push_back({
                {"x", col.x}, {"y", col.y},
                {"width_mm", col.width_mm}, {"depth_mm", col.depth_mm},
                {"is_staircase_column", col.is_staircase_column},
            });
        }

        json manifest;
        manifest["generation_status"] = "success";
        manifest["project_id"] = input.value("project_id", "");
        manifest["engine_version"] = "cpp-port-v4-column-grid-room-layout-foundation-slab-beam";
        manifest["column_grid"] = {
            {"span_x", grid.span_x}, {"span_y", grid.span_y},
            {"n_bays_x", grid.n_bays_x}, {"n_bays_y", grid.n_bays_y},
            {"buildable_w", grid.buildable_w}, {"buildable_l", grid.buildable_l},
            {"origin_x", grid.origin_x}, {"origin_y", grid.origin_y},
            {"columns", columns_json},
        };

        // Room layout — optional per floor, see file header note.
        if (upp.contains("gf_rooms")) {
            std::vector<std::string> gf_rooms = upp.at("gf_rooms").get<std::vector<std::string>>();
            archai::RoomLayout gf_layout = archai::assign_rooms_to_floor(grid, gf_rooms);
            manifest["gf_room_layout"] = room_layout_to_json(gf_layout);
        }
        if (upp.contains("ff_rooms")) {
            std::vector<std::string> ff_rooms = upp.at("ff_rooms").get<std::vector<std::string>>();
            archai::RoomLayout ff_layout = archai::assign_rooms_to_floor(grid, ff_rooms);
            manifest["ff_room_layout"] = room_layout_to_json(ff_layout);
        }

        // Foundation sizing — representative interior span, matching
        // Python pipeline.py's own defaults exactly when a field is
        // absent (sbc_kpa=150, provision_extra_floor=false).
        double sbc_kpa = upp.at("plot").value("sbc_kpa", 150.0);
        bool provision_extra_floor = upp.at("building").value("provision_extra_floor", false);
        archai::FootingSpec footing = archai::size_isolated_footing(
            grid.span_x, grid.span_y, sbc_kpa, floor_count, provision_extra_floor
        );
        manifest["footing"] = {
            {"size_m", footing.size_m}, {"depth_m", footing.depth_m},
            {"load_kn", footing.load_kn}, {"sbc_kpa", footing.sbc_kpa},
        };

        // Slab & beam sizing — representative interior span, matching
        // Python pipeline.py's exact call: continuity="continuous",
        // main beam using the just-computed slab thickness.
        archai::SlabSpec slab = archai::size_slab(grid.span_x, grid.span_y, "continuous");
        archai::BeamSpec beam = archai::size_beam(
            grid.span_x, slab.thickness_mm, "main", std::optional<std::string>(seismic_zone)
        );
        manifest["slab"] = {
            {"thickness_mm", slab.thickness_mm}, {"slab_type", slab.slab_type},
            {"continuity", slab.continuity}, {"ld_ratio", slab.ld_ratio}, {"is_roof", slab.is_roof},
        };
        manifest["beam"] = {
            {"depth_mm", beam.depth_mm}, {"width_mm", beam.width_mm},
            {"beam_type", beam.beam_type}, {"ductile_applied", beam.ductile_applied},
            {"ld_ratio", beam.ld_ratio},
        };

        manifest["note"] = "This C++ port covers column grid generation (Step 4), room "
                            "layout (Step 5), foundation footing sizing (Step 6, "
                            "representative interior span only), and slab/beam sizing "
                            "(Step 8, also representative interior span only) -- not "
                            "per-element, matching the Python pipeline's own scope. Room "
                            "lists per floor must be supplied directly in the input JSON "
                            "(upp.gf_rooms / upp.ff_rooms) -- deriving them from parking "
                            "type and room-count fields, as Python's "
                            "pipeline.py::_build_room_list() does, has not been ported. "
                            "Staircase design, IS-code validation, and SVG generation still "
                            "run in the proven Python pipeline.";

        std::ofstream out(args.output_dir + "/output_manifest.json");
        out << manifest.dump(2);

    } catch (const json::exception& e) {
        write_failure_manifest(args.output_dir, "MALFORMED_UPP_INPUT", e.what());
        return 1;
    } catch (const std::invalid_argument& e) {
        write_failure_manifest(args.output_dir, "GDCR_SETBACK", e.what());
        return 1;
    }

    return 0;
}
