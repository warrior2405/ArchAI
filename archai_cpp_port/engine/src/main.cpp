// ArchAI structural engine — CLI entry point.
//
// Implements the exact bridge contract from Ch19C: invoked as
//   archai_engine --input <path> --output-dir <path> --log-level info
// reads upp_input.json, writes output_manifest.json to the output
// directory. No network interface, per Ch19C's own description —
// filesystem JSON in, filesystem JSON out.
//
// SCOPE, stated plainly: this first port covers Step 4 (column grid
// generation) only — not the full Track A pipeline. Room layout,
// foundation sizing, staircase, slab/beam, validation, and SVG
// generation all still run in Python (app/engine/pipeline.py), proven
// and tested there. Porting one module end-to-end first, with the
// real CLI/JSON contract working, is deliberately how this starts —
// not all six modules at once with the contract untested.

#include <fstream>
#include <iostream>
#include <sstream>
#include <string>

#include <nlohmann/json.hpp>

#include "column_grid.hpp"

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
        manifest["engine_version"] = "cpp-port-v1-column-grid-only";
        manifest["column_grid"] = {
            {"span_x", grid.span_x}, {"span_y", grid.span_y},
            {"n_bays_x", grid.n_bays_x}, {"n_bays_y", grid.n_bays_y},
            {"buildable_w", grid.buildable_w}, {"buildable_l", grid.buildable_l},
            {"origin_x", grid.origin_x}, {"origin_y", grid.origin_y},
            {"columns", columns_json},
        };
        manifest["note"] = "This C++ port currently covers column grid generation only "
                            "(Step 4). Room layout, foundation, staircase, slab/beam, "
                            "validation, and SVG generation still run in the proven "
                            "Python pipeline (app/engine/pipeline.py).";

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
