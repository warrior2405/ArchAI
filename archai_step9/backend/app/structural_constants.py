"""
Phase 1 — IS-code structural constants for Track A.

These are transcribed directly from Ch8 (Track A Structural Engine spec),
not estimated or scraped. Every value below has a citation to the exact
IS code clause it comes from, matching Ch8's own reference table.

Deliberately plain Python, not database rows — see the note on
CountryStandards in models.py for why. These numbers are fixed national
engineering code values; CountryStandards (city FSI/setback/seismic
zone) is the only thing that's genuinely per-city data.

Consumed by Track A (Phase 6, C++ engine) via the JSON bridge described
in Ch19C — this module is the Python-side source of truth that gets
exported into whatever config format the C++ engine reads, so there's
exactly one place these numbers are ever typed in.
"""
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# Column grid generation (IS 456)
# ---------------------------------------------------------------------------

MAX_BEAM_SPAN_M = 6.0
"""IS 456 — economical span for RCC beams. Longer spans need deeper
beams, which eat headroom. A span exceeding this triggers an
intermediate column, not a design override."""

MIN_COLUMN_SPACING_M = 3.0
"""IS 456 — minimum practical spacing for room planning. Columns closer
than this create unusable narrow bays."""

PREFERRED_COLUMN_SPACING_RANGE_M = (4.0, 5.0)
TARGET_COLUMN_SPACING_M = 4.5
"""Best-practice sweet spot for Indian residential construction — the
column grid algorithm should try this span first and only deviate
(within MIN/MAX above) to fit the buildable zone."""


@dataclass(frozen=True)
class ColumnSize:
    width_mm: int
    depth_mm: int
    clause: str
    note: str


COLUMN_SIZE_G1_MEDIUM_SOIL = ColumnSize(230, 300, "IS 456 Cl. 25.1",
    "Minimum column dimension 150mm per code; 230mm chosen to match standard brick module.")

COLUMN_SIZE_G2_PLUS_ZONE_III = ColumnSize(300, 450, "IS 13920",
    "Ductile frame requirement for seismic zones — larger columns for seismic ductility.")


# ---------------------------------------------------------------------------
# Slab sizing (IS 456)
# ---------------------------------------------------------------------------

SLAB_LD_RATIO_ONE_WAY = 20      # simply supported, L/B > 2
SLAB_LD_RATIO_TWO_WAY = 20      # simply supported, L/B <= 2 (shorter span governs)
SLAB_MIN_THICKNESS_MM = 120     # IS 456 Cl. 24.1 — absolute minimum, HALT below this
ROOF_SLAB_EXTRA_THICKNESS_FRACTION = 0.10  # +10% for usable-terrace waterproofing dead load


# ---------------------------------------------------------------------------
# Beam sizing (IS 456 Cl. 23.2, IS 13920 Cl. 6.1 for seismic)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class BeamRule:
    depth_rule: str
    min_width_mm: int
    clause: str


BEAM_MAIN = BeamRule("L/12 to L/15", 200, "IS 456 Cl. 23.2")
BEAM_CANTILEVER = BeamRule("L/7 (span x 2 vs main beam depth)", 150, "IS 456 Cl. 23.2 — conservative for cantilever")
BEAM_LINTEL_RULE_MM_PER_300MM_SPAN = 60  # rule of thumb, not a formal IS clause

# Seismic Zone III+ ductile detailing — IS 13920 Cl. 6.1
DUCTILE_BEAM_MIN_DEPTH_MM = 300
DUCTILE_BEAM_MIN_WIDTH_MM = 200
# IS 13920 Cl. 6.1.1(d): "the depth D of the member shall preferably
# be not more than 1/4 of the clear span" — i.e. depth <= span/4,
# equivalently L/d >= 4. This is a MINIMUM L/d ratio (guards against
# overly-deep, short-span "deep beam" behavior that needs different
# design methods), not a maximum — the original name here
# (DUCTILE_BEAM_MAX_LD_RATIO) had the right value but implied the
# wrong direction, which caused Phase 6's validation check to HALT on
# every normally-proportioned beam (a 4.5m-span, 375mm-deep beam has
# L/d=12, which comfortably SATISFIES L/d>=4 — but a ">4 is a
# violation" check would incorrectly HALT it). Caught when the golden
# project failed IS13920_BEAM validation despite correct sizing.
DUCTILE_BEAM_MIN_LD_RATIO = 4

# IS 13920 Cl. 7.1 — ductile column requirements, Zone III+
DUCTILE_COLUMN_MIN_DIMENSION_MM = 200
DUCTILE_COLUMN_MIN_STEEL_RATIO = 0.008  # Ag >= 0.8%

# Cover — IS 456 Cl. 26.4, moderate exposure
CLEAR_COVER_SLAB_MM = 20
CLEAR_COVER_BEAM_MM = 25


# ---------------------------------------------------------------------------
# Foundation type selection (IS 1904) — decision table, not a formula
# ---------------------------------------------------------------------------

def select_foundation_type(sbc_kpa: float, floor_count: int, seismic_zone: str,
                            is_black_cotton_soil: bool = False,
                            below_road_level: bool = False) -> dict:
    """
    Mirrors Ch8's foundation-type decision table exactly. Returns the
    foundation type plus which IS codes apply, so Track A's output
    manifest can populate `is_code_flags` directly from this.

    This is intentionally a plain decision table, not a scoring/ML
    model — matches the standing principle that anything determining
    structural validity stays deterministic code, never an LLM call.
    """
    zone_is_high = seismic_zone in ("IV", "V")

    if below_road_level:
        return {"type": "raised_raft_or_pad_beam", "codes": ["IS1904", "IS3414"],
                "reason": "Plot below adjacent road — flood risk. Raised raft with damp proof course."}

    if is_black_cotton_soil or sbc_kpa < 75:
        return {"type": "raft", "codes": ["IS1904", "IS2720"],
                "reason": "Low SBC or black cotton soil — raft equalises differential settlement."}

    if zone_is_high:
        return {"type": "under_reamed_piles_or_deep_raft", "codes": ["IS2911", "IS1904"],
                "reason": f"Seismic Zone {seismic_zone} — extra caution on foundation design required."}

    if floor_count >= 3 and seismic_zone in ("III", "IV", "V"):
        return {"type": "strip_footing_or_raft_ductile_frame", "codes": ["IS1904", "IS13920"],
                "reason": f"G+{floor_count-1} in Zone {seismic_zone} — higher loads plus seismic demand ductile frame."}

    if 75 <= sbc_kpa < 150 and floor_count <= 3:
        return {"type": "wider_isolated_or_combined_footing", "codes": ["IS1904"],
                "reason": f"SBC {sbc_kpa} kPa — wider footing to spread load over softer soil."}

    # Default / most common case in Ahmedabad
    return {"type": "isolated_column_footing", "codes": ["IS1904", "IS456"],
            "reason": f"SBC {sbc_kpa} kPa, G+{max(floor_count-1, 0)} — standard residential case."}


FOOTING_MIN_DEPTH_M = 0.5
"""IS 1904 — D_min = 500mm, or D = P/(B x q) whichever is greater.
The load-dependent half of this formula runs in Track A itself, since
it needs the per-column tributary load; this constant is only the
absolute floor."""


# ---------------------------------------------------------------------------
# Seismic (IS 1893) and ductile detailing gate (IS 13920)
# ---------------------------------------------------------------------------

def ductile_detailing_required(seismic_zone: str) -> bool:
    """IS 13920 — mandatory for Zone III, IV, V. Zone II does not require it."""
    return seismic_zone in ("III", "IV", "V")


# ---------------------------------------------------------------------------
# Validation gates — HALT vs WARN, exactly as specified in Ch8
# ---------------------------------------------------------------------------

VALIDATION_RULES = [
    {"code": "IS456_SLAB_MIN", "clause": "IS 456 Cl. 24.1", "check": "Slab thickness >= 120mm",
     "severity": "HALT"},
    {"code": "IS456_BEAM_DEPTH", "clause": "IS 456 Cl. 23.2", "check": "Beam L/d ratio within limits",
     "severity": "HALT"},
    {"code": "IS456_COVER", "clause": "IS 456 Cl. 26.4", "check": "Clear cover 20mm slabs / 25mm beams",
     "severity": "WARN"},
    {"code": "IS13920_ZONE", "clause": "IS 13920", "check": "Applied for Seismic Zone III+",
     "severity": "HALT"},
    {"code": "IS13920_BEAM", "clause": "IS 13920 Cl. 6.1", "check": "Beam width>=200mm, depth>=300mm, L/d<=4 in seismic zones",
     "severity": "HALT"},
    {"code": "IS13920_COLUMN", "clause": "IS 13920 Cl. 7.1", "check": "Column min dimension 200mm, steel ratio >= 0.8%",
     "severity": "HALT"},
    {"code": "IS1893_BASE", "clause": "IS 1893", "check": "Seismic coefficient applied for Zone III+",
     "severity": "HALT"},
    {"code": "IS1904_FOUND", "clause": "IS 1904", "check": "Foundation depth/size adequate for SBC",
     "severity": "HALT"},
    {"code": "GDCR_SETBACK", "clause": "GDCR / local bylaws", "check": "Footprint within permitted setbacks",
     "severity": "HALT"},
    {"code": "GDCR_FSI", "clause": "GDCR / local bylaws", "check": "Total BUA <= FSI x plot area",
     "severity": "HALT"},
]
"""
Every rule Track A's engine must check before a drawing set is marked
'success'. HALT means generation stops and the manifest's `errors` list
gets populated (see the `FSI_EXCEEDED` example in Ch8); WARN means
generation continues but the manifest's `warnings` list gets a note —
this is the exact mechanism that produces things like the
'SOIL_TEST_ADVISORY' warning in Ch8's sample output.
"""
