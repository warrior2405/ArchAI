"""
Step 11 — structural BOQ generation, per Ch8.8 (rows 400-415) — item
codes, IS 1200 references, and quantity FORMULAS are transcribed
exactly from that table. Unit RATES are not: Ch8 says they come from
`CountryStandards.standards_boq_rates`, seeded from Gujarat's Schedule
of Rates and market scraping (Research Study Map) — a data source this
build deliberately replaced with hand-curated email-sourced seeding
(build plan Section 3.4/2.6), and at a scale (200+ rows) well beyond
what a handful of emails will return. The ~15 rates seeded here
(scripts/seed_boq_rates.py) are illustrative Ahmedabad-market
ballpark figures for demo purposes — clearly marked as needing
verification against a real current SOR before being treated as an
actual cost estimate for anyone.

QUANTITY APPROXIMATIONS, stated explicitly (this build computes ONE
representative interior span/footing/beam, not every individual
element — see foundation.py and slab_beam.py's own docstrings for
why):
- Total beam length = the full column-grid line network's length
  (every span in both directions), not the length of actual placed
  beams accounting for openings/discontinuities.
- Internal wall length is a per-room perimeter-based estimate, not a
  count of actual placed partition walls (room_layout.py doesn't model
  walls, only room footprints).
- Opening deduction (windows/doors) uses a flat 15% reduction on wall
  area, not counted individually.
"""
import math
from dataclasses import dataclass, field

from app.engine.column_grid import ColumnGrid
from app.engine.room_layout import RoomLayout
from app.engine.foundation import FootingSpec
from app.engine.slab_beam import SlabSpec, BeamSpec

BULKAGE_FACTOR = 1.3
PCC_BED_THICKNESS_M = 0.075
WALL_HEIGHT_M = 3.0
EXTERNAL_WALL_THICKNESS_M = 0.23
INTERNAL_WALL_THICKNESS_M = 0.115
OPENING_DEDUCTION_FRACTION = 0.15
DPC_WIDTH_M = 0.23
PARAPET_HEIGHT_M = 0.9

# Ch8.8: reinforcement steel, kg per cum — using the midpoint of each
# given range (slab 80-100, beam 120-150, column 150-200)
STEEL_KG_PER_CUM = {"slab": 90, "beam": 135, "column": 175}


@dataclass(frozen=True)
class BoqItem:
    item_code: str
    description: str
    is_1200_ref: str
    quantity: float
    unit: str
    rate_inr: float
    amount_inr: float


@dataclass
class BoqResult:
    items: list[BoqItem] = field(default_factory=list)
    total_estimate_inr: float = 0.0
    missing_rates: list[str] = field(default_factory=list)


def _internal_wall_length_estimate(layout: RoomLayout) -> float:
    """Documented approximation — see module docstring. Each room
    contributes roughly one shared partition wall, estimated as half
    its perimeter (assuming a roughly-square room, 2 of its 4 sides
    are shared/internal)."""
    total = 0.0
    for room in layout.assignments:
        w, h = room.x_max - room.x_min, room.y_max - room.y_min
        total += (w + h)  # half-perimeter as the internal-wall-length proxy
    return total


def generate_structural_boq(
    grid: ColumnGrid, gf_layout: RoomLayout, ff_layout: RoomLayout,
    footing: FootingSpec, slab: SlabSpec, beam: BeamSpec, floor_count: int,
    rates: dict[str, float],
) -> BoqResult:
    """`rates` maps item_code -> rate_inr (from the boq_rates table,
    looked up by city). Any item whose rate is missing from the dict
    is still computed (quantity shown) but priced at 0 and listed in
    `missing_rates` — never silently dropped from the BOQ."""
    num_footings = len(grid.columns)
    num_columns = len(grid.columns)

    footing_vol = footing.size_m ** 2 * footing.depth_m
    excavation_vol = footing_vol * BULKAGE_FACTOR * num_footings
    pcc_vol = footing.size_m ** 2 * PCC_BED_THICKNESS_M * num_footings
    footing_rcc_vol = footing_vol * num_footings

    column_cs_area = (grid.columns[0].width_mm / 1000) * (grid.columns[0].depth_mm / 1000)
    column_vol = column_cs_area * WALL_HEIGHT_M * num_columns * floor_count

    total_grid_line_length = (
        (grid.n_bays_x + 1) * grid.buildable_l + (grid.n_bays_y + 1) * grid.buildable_w
    )
    beam_cs_area = (beam.width_mm / 1000) * (beam.depth_mm / 1000)
    beam_vol = beam_cs_area * total_grid_line_length * floor_count

    floor_footprint = grid.buildable_w * grid.buildable_l
    stair_void = next((a.area_sqm for a in ff_layout.assignments if a.room_type == "staircase"), 0.0)
    slab_net_area_per_floor = floor_footprint - stair_void
    slab_vol = slab_net_area_per_floor * (slab.thickness_mm / 1000) * floor_count

    steel_kg = (slab_vol * STEEL_KG_PER_CUM["slab"] + beam_vol * STEEL_KG_PER_CUM["beam"]
                + column_vol * STEEL_KG_PER_CUM["column"])
    steel_mt = steel_kg / 1000

    external_perimeter = 2 * (grid.buildable_w + grid.buildable_l)
    external_wall_area_gross = external_perimeter * WALL_HEIGHT_M * floor_count
    external_wall_vol = external_wall_area_gross * (1 - OPENING_DEDUCTION_FRACTION) * EXTERNAL_WALL_THICKNESS_M

    internal_wall_length = (_internal_wall_length_estimate(gf_layout)
                             + _internal_wall_length_estimate(ff_layout))
    internal_wall_vol = internal_wall_length * WALL_HEIGHT_M * INTERNAL_WALL_THICKNESS_M

    plaster_ext_area = external_wall_area_gross * 2 * (1 - OPENING_DEDUCTION_FRACTION)
    plaster_int_area = (internal_wall_length * WALL_HEIGHT_M * 2 * (1 - OPENING_DEDUCTION_FRACTION)
                         + floor_footprint * floor_count)  # + ceilings

    roof_area = floor_footprint
    parapet_area = external_perimeter * PARAPET_HEIGHT_M
    waterproofing_area = roof_area + parapet_area

    formwork_slab_area = slab_net_area_per_floor * floor_count
    formwork_beam_col_area = (
        (total_grid_line_length * (beam.depth_mm / 1000) * 2 * floor_count)
        + (num_columns * (grid.columns[0].width_mm / 1000 + grid.columns[0].depth_mm / 1000)
           * 2 * WALL_HEIGHT_M * floor_count)
    )

    antitermite_area = floor_footprint + external_perimeter * 0.3
    dpc_length = external_perimeter

    raw_items = [
        ("earthwork_exc_cum", "Earthwork excavation — foundation", "IS 1200 Part 1", excavation_vol, "Cum"),
        ("pcc_m10_cum", "PCC — foundation bed", "IS 1200 Part 2", pcc_vol, "Cum"),
        ("rcc_footing_m20_cum", "RCC — column footings", "IS 1200 Part 2", footing_rcc_vol, "Cum"),
        ("rcc_column_m20_cum", "RCC — columns", "IS 1200 Part 2", column_vol, "Cum"),
        ("rcc_beam_m20_cum", "RCC — beams", "IS 1200 Part 2", beam_vol, "Cum"),
        ("rcc_slab_m20_cum", "RCC — slabs", "IS 1200 Part 2", slab_vol, "Cum"),
        ("steel_tmt_mt", "Reinforcement steel (TMT)", "IS 1200 Part 2", steel_mt, "MT"),
        ("aac_block_cum", "AAC blockwork — external walls", "IS 1200 Part 4", external_wall_vol, "Cum"),
        ("brick_half_cum", "Brickwork — internal walls", "IS 1200 Part 4", internal_wall_vol, "Cum"),
        ("plaster_ext_sqm", "Plaster — external (both faces)", "IS 1200 Part 12", plaster_ext_area, "Sqm"),
        ("plaster_int_sqm", "Plaster — internal", "IS 1200 Part 12", plaster_int_area, "Sqm"),
        ("waterproofing_sqm", "Waterproofing — terrace/roof", "IS 1200 Part 5", waterproofing_area, "Sqm"),
        ("formwork_slab_sqm", "Formwork — slabs", "IS 1200 Part 6", formwork_slab_area, "Sqm"),
        ("formwork_beam_sqm", "Formwork — beams & columns", "IS 1200 Part 6", formwork_beam_col_area, "Sqm"),
        ("antitermite_sqm", "Anti-termite treatment", "IS 6313", antitermite_area, "Sqm"),
        ("dpc_rmt", "Damp proof course (DPC)", "IS 3414", dpc_length, "RMt"),
    ]

    items = []
    missing_rates = []
    total = 0.0
    for code, desc, ref, qty, unit in raw_items:
        rate = rates.get(code)
        if rate is None:
            missing_rates.append(code)
            rate = 0.0
        amount = qty * rate
        total += amount
        items.append(BoqItem(item_code=code, description=desc, is_1200_ref=ref,
                              quantity=round(qty, 2), unit=unit, rate_inr=rate,
                              amount_inr=round(amount, 2)))

    return BoqResult(items=items, total_estimate_inr=round(total, 2), missing_rates=missing_rates)
