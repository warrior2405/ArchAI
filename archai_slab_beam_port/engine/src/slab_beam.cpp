#include "slab_beam.hpp"

#include <algorithm>
#include <cmath>
#include <stdexcept>

namespace archai {

bool ductile_detailing_required(const std::string& seismic_zone) {
    return seismic_zone == "III" || seismic_zone == "IV" || seismic_zone == "V";
}

static int round_up_5mm(double value_mm) {
    return static_cast<int>(std::ceil(value_mm / 5) * 5);
}

SlabSpec size_slab(double span_m, double other_span_m,
                    const std::string& continuity, bool is_roof) {
    double longer = std::max(span_m, other_span_m);
    double shorter = std::min(span_m, other_span_m);
    std::string slab_type = (longer / shorter) > 2 ? "one_way" : "two_way";

    int ld;
    if (slab_type == "one_way") {
        ld = (continuity == "continuous") ? SLAB_LD_ONE_WAY_CONTINUOUS : SLAB_LD_ONE_WAY_SS;
    } else {
        ld = (continuity == "continuous") ? SLAB_LD_TWO_WAY_CONTINUOUS : SLAB_LD_TWO_WAY_SS;
    }

    int thickness_mm = round_up_5mm((shorter * 1000) / ld);
    if (is_roof) {
        thickness_mm = round_up_5mm(thickness_mm * (1 + ROOF_SLAB_EXTRA_THICKNESS_FRACTION));
    }
    thickness_mm = std::max(thickness_mm, SLAB_MIN_THICKNESS_MM);

    return SlabSpec{thickness_mm, slab_type, continuity, ld, is_roof};
}

BeamSpec size_beam(double span_m, int slab_thickness_mm, const std::string& beam_type,
                    const std::optional<std::string>& seismic_zone) {
    double span_mm = span_m * 1000;
    int depth_mm, width_mm;

    if (beam_type == "main") {
        depth_mm = round_up_5mm(span_mm / MAIN_BEAM_DEPTH_DIVISOR);
        width_mm = std::max(BEAM_MIN_WIDTH_MM, round_up_5mm(slab_thickness_mm / 3.0));
    } else if (beam_type == "secondary") {
        depth_mm = round_up_5mm(span_mm / SECONDARY_BEAM_DEPTH_DIVISOR);
        width_mm = std::max(BEAM_MIN_WIDTH_MM, round_up_5mm(slab_thickness_mm / 3.0));
    } else if (beam_type == "cantilever") {
        depth_mm = round_up_5mm(span_mm / CANTILEVER_BEAM_DEPTH_DIVISOR);
        width_mm = CANTILEVER_MIN_WIDTH_MM;
    } else {
        throw std::invalid_argument("Unknown beam_type: " + beam_type);
    }

    bool ductile_applied = false;
    if (seismic_zone.has_value() && ductile_detailing_required(*seismic_zone)
        && (beam_type == "main" || beam_type == "secondary")) {
        depth_mm = std::max(depth_mm, DUCTILE_BEAM_MIN_DEPTH_MM);
        width_mm = std::max(width_mm, DUCTILE_BEAM_MIN_WIDTH_MM);
        ductile_applied = true;
    }

    return BeamSpec{depth_mm, width_mm, beam_type, ductile_applied, span_mm / depth_mm};
}

BeamSpec size_lintel(double opening_width_m, int wall_thickness_mm) {
    double span_mm = opening_width_m * 1000;
    int depth_mm = round_up_5mm(std::ceil(span_mm / 300) * LINTEL_MM_PER_300MM_SPAN);
    return BeamSpec{depth_mm, wall_thickness_mm, "lintel", false, span_mm / depth_mm};
}

}  // namespace archai
