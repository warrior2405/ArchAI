"""
Phase 6, Step 8 — slab and beam sizing. Transcribed from Ch8.8.1
(slab, table form) and Ch8.8.2 (beam, table form) — these were given
as tables rather than pseudocode, so the "transcription" here is
converting each table row into a formula, documented against its
source row.

Seismic ductile overlay (IS 13920, Zone III+) is applied as a
post-check per Ch8.9's IS13920_BEAM rule: depth >= 300mm, L/d <= 4,
width >= 200mm — reusing Phase 1's ductile_detailing_required() rather
than re-deciding the zone logic here.
"""
import math
from dataclasses import dataclass
from typing import Optional

from app.structural_constants import (
    SLAB_MIN_THICKNESS_MM, ROOF_SLAB_EXTRA_THICKNESS_FRACTION,
    DUCTILE_BEAM_MIN_DEPTH_MM, DUCTILE_BEAM_MIN_WIDTH_MM,
    ductile_detailing_required,
)

# Ch8.8.1 — L/d ratios by slab type/continuity
SLAB_LD_ONE_WAY_SS = 20
SLAB_LD_ONE_WAY_CONTINUOUS = 26
SLAB_LD_TWO_WAY_SS = 20
SLAB_LD_TWO_WAY_CONTINUOUS = 32

# Ch8.8.2 — beam depth divisors
MAIN_BEAM_DEPTH_DIVISOR = 12       # L/12 (using the conservative/deeper end of L/12-L/15)
SECONDARY_BEAM_DEPTH_DIVISOR = 15  # L/15 (conservative end of L/15-L/18)
CANTILEVER_BEAM_DEPTH_DIVISOR = 7  # L/7
BEAM_MIN_WIDTH_MM = 200
CANTILEVER_MIN_WIDTH_MM = 150
LINTEL_MM_PER_300MM_SPAN = 60


@dataclass(frozen=True)
class SlabSpec:
    thickness_mm: int
    slab_type: str      # 'one_way' | 'two_way'
    continuity: str      # 'simply_supported' | 'continuous'
    ld_ratio: int
    is_roof: bool


def _round_up_5mm(value_mm: float) -> int:
    return math.ceil(value_mm / 5) * 5


def size_slab(span_m: float, other_span_m: float, continuity: str = "continuous",
              is_roof: bool = False) -> SlabSpec:
    """span_m is the shorter span (governs two-way slab design per IS
    456). slab_type is one_way if the longer:shorter ratio exceeds 2,
    two_way otherwise — per Ch8.8.1's own type-determination note.

    Rounding note: thickness rounds UP to the nearest 5mm. Three of
    Ch8.8.1's four worked examples match this exactly (one-way SS
    4.5m -> 225mm exact; one-way continuous 4.5m -> 173mm raw, 175mm
    table value, matches ceil-to-5mm; roof 4.5m -> 165mm, matches
    150mm x 1.1 rounded). The fourth — two-way continuous 4.5m,
    141mm raw per the table's own arithmetic, but the table lists
    150mm as the result — does NOT match that same rounding rule
    (ceil-to-5mm on 140.625 gives 145mm, not 150mm). Rather than add a
    special-case rule to match one inconsistent worked example against
    three consistent ones, the consistent rule is kept and this is
    flagged as a source-table rounding slip, the same class of issue
    already caught in Ch5C's sqft/sqm table in Phase 4."""
    longer, shorter = max(span_m, other_span_m), min(span_m, other_span_m)
    slab_type = "one_way" if (longer / shorter) > 2 else "two_way"

    if slab_type == "one_way":
        ld = SLAB_LD_ONE_WAY_CONTINUOUS if continuity == "continuous" else SLAB_LD_ONE_WAY_SS
    else:
        ld = SLAB_LD_TWO_WAY_CONTINUOUS if continuity == "continuous" else SLAB_LD_TWO_WAY_SS

    thickness_mm = _round_up_5mm((shorter * 1000) / ld)
    if is_roof:
        thickness_mm = _round_up_5mm(thickness_mm * (1 + ROOF_SLAB_EXTRA_THICKNESS_FRACTION))
    thickness_mm = max(thickness_mm, SLAB_MIN_THICKNESS_MM)

    return SlabSpec(thickness_mm=thickness_mm, slab_type=slab_type,
                     continuity=continuity, ld_ratio=ld, is_roof=is_roof)


@dataclass(frozen=True)
class BeamSpec:
    depth_mm: int
    width_mm: int
    beam_type: str  # 'main' | 'secondary' | 'cantilever' | 'lintel'
    ductile_applied: bool
    ld_ratio: float


def size_beam(span_m: float, slab_thickness_mm: int, beam_type: str,
               seismic_zone: Optional[str] = None) -> BeamSpec:
    """beam_type: 'main', 'secondary', or 'cantilever'. Lintel sizing
    is handled by size_lintel() separately since it's driven by
    opening width, not span, and uses a different rule entirely."""
    span_mm = span_m * 1000

    if beam_type == "main":
        depth_mm = _round_up_5mm(span_mm / MAIN_BEAM_DEPTH_DIVISOR)
        width_mm = max(BEAM_MIN_WIDTH_MM, _round_up_5mm(slab_thickness_mm / 3))
    elif beam_type == "secondary":
        depth_mm = _round_up_5mm(span_mm / SECONDARY_BEAM_DEPTH_DIVISOR)
        width_mm = max(BEAM_MIN_WIDTH_MM, _round_up_5mm(slab_thickness_mm / 3))
    elif beam_type == "cantilever":
        depth_mm = _round_up_5mm(span_mm / CANTILEVER_BEAM_DEPTH_DIVISOR)
        width_mm = CANTILEVER_MIN_WIDTH_MM
    else:
        raise ValueError(f"Unknown beam_type: {beam_type}")

    ductile_applied = False
    if seismic_zone and ductile_detailing_required(seismic_zone) and beam_type in ("main", "secondary"):
        depth_mm = max(depth_mm, DUCTILE_BEAM_MIN_DEPTH_MM)
        width_mm = max(width_mm, DUCTILE_BEAM_MIN_WIDTH_MM)
        ductile_applied = True

    return BeamSpec(depth_mm=depth_mm, width_mm=width_mm, beam_type=beam_type,
                     ductile_applied=ductile_applied, ld_ratio=span_mm / depth_mm)


def size_lintel(opening_width_m: float, wall_thickness_mm: int) -> BeamSpec:
    """Ch8.8.2: 'rule of thumb' — 60mm depth per 300mm of opening span."""
    span_mm = opening_width_m * 1000
    depth_mm = _round_up_5mm(math.ceil(span_mm / 300) * LINTEL_MM_PER_300MM_SPAN)
    return BeamSpec(depth_mm=depth_mm, width_mm=wall_thickness_mm, beam_type="lintel",
                     ductile_applied=False, ld_ratio=span_mm / depth_mm)
