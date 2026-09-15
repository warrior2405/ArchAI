"""
Phase 6 — the Track A pipeline orchestrator. Ties every engine module
into Ch8.2's step sequence, scoped to the 4 core drawings (build plan
Section 6): SITE, FP_GF, FP_FF, FOUND. Steps 9 (RCC detailing), 11
(BOQ), and 12 (packaging) beyond the manifest itself are out of scope
for this build — noted, not silently skipped.

Floor room assignment (which rooms go on GF vs FF) is genuine new
logic, not transcribed from Ch8 (which doesn't specify this beyond
"stilt parking replaces GF living space," Ch8.5.1 priority #10). Two
cases are handled:
- Stilt parking: GF is parking + staircase only; every habitable room
  goes on FF. This is the golden project's case and the one most
  thoroughly tested.
- No stilt parking: a simple split (kitchen/living/one bedroom+bath/
  utility/store on GF, remaining bedrooms/bathroom/pooja/study on FF)
  — implemented but not as thoroughly tested as the stilt case,
  flagged honestly rather than presented as equally solid.

Built-up area (for the FSI check) is approximated as room areas summed
across both floors, plus a flat 15% circulation allowance (corridors,
wall thickness) — Ch8 doesn't specify this factor; it's a documented
approximation, not a transcribed rule.
"""
from dataclasses import dataclass, field
from typing import Optional

from app.engine.column_grid import generate_column_grid, ColumnGrid
from app.engine.room_layout import assign_rooms_to_floor, RoomLayout
from app.engine.foundation import size_isolated_footing, FootingSpec
from app.engine.staircase import design_staircase, StaircaseSpec
from app.engine.slab_beam import size_slab, size_beam, SlabSpec, BeamSpec
from app.engine.validation import run_all_checks, has_halt, RuleResult
from app.engine.svg_generator import generate_site_plan, generate_floor_plan, generate_foundation_plan
from app.engine.boq import generate_structural_boq, BoqResult
from app.structural_constants import select_foundation_type

CIRCULATION_ALLOWANCE_FRACTION = 0.15
CEILING_HEIGHT_M = 3.0
SLAB_THICKNESS_ASSUMED_M = 0.15


def _build_room_list(upp: dict) -> tuple[list[str], list[str]]:
    """Returns (gf_rooms, ff_rooms). See module docstring for the
    two cases handled."""
    rooms_upp = upp.get("rooms", {})
    parking = upp.get("parking", {})

    bedroom_count = rooms_upp.get("bedroom_count", 1)
    bathroom_count = rooms_upp.get("bathroom_count", 1)
    other_bedrooms = max(0, bedroom_count - 1)

    optional = []
    if rooms_upp.get("has_pooja_room"):
        optional.append("pooja")
    if rooms_upp.get("has_study"):
        optional.append("study")
    if rooms_upp.get("has_utility"):
        optional.append("utility")
    if rooms_upp.get("has_store"):
        optional.append("store")
    dining = rooms_upp.get("dining", {})
    include_dining = not dining.get("combined_with_living", False)

    if parking.get("type") == "stilt":
        gf_rooms = ["staircase"]
        ff_rooms = (["staircase", "master_bedroom", "kitchen"]
                    + (["dining"] if include_dining else [])
                    + ["bathroom"] * bathroom_count
                    + ["living"] + ["bedroom"] * other_bedrooms
                    + optional)
        return gf_rooms, ff_rooms

    # Non-stilt: simple GF/FF split (see module docstring — less
    # thoroughly tested than the stilt case)
    gf_rooms = (["staircase", "kitchen", "living"]
                + (["dining"] if include_dining else [])
                + ["bathroom"] + (optional[:1] if optional else []))
    ff_rooms = (["staircase", "master_bedroom"] + ["bedroom"] * other_bedrooms
                + ["bathroom"] * max(0, bathroom_count - 1) + optional[1:])
    return gf_rooms, ff_rooms


@dataclass
class PipelineResult:
    status: str  # 'success' | 'halted'
    svg_files: dict[str, str] = field(default_factory=dict)
    rule_results: list[RuleResult] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    built_up_area_sqm: float = 0.0
    grid: Optional[ColumnGrid] = None
    gf_layout: Optional[RoomLayout] = None
    ff_layout: Optional[RoomLayout] = None
    footing: Optional[FootingSpec] = None
    staircase: Optional[StaircaseSpec] = None
    slab: Optional[SlabSpec] = None
    beam: Optional[BeamSpec] = None
    boq: Optional[BoqResult] = None


def run_track_a_pipeline(
    upp: dict, city: str, front_setback_m: float, rear_setback_m: float,
    side_setback_m: float, fsi_base: float, seismic_zone: str, project_name: str = "ArchAI Project",
    boq_rates: Optional[dict] = None,
) -> PipelineResult:
    plot = upp.get("plot", {})
    building = upp.get("building", {})
    preferences = upp.get("preferences", {})

    plot_width_m = plot["width_m"]
    plot_length_m = plot["length_m"]
    plot_area_sqm = plot.get("area_sqm", plot_width_m * plot_length_m)
    floor_count = building.get("floor_count", 2)
    provision_extra_floor = building.get("provision_extra_floor", False)
    sbc_kpa = plot.get("sbc_kpa", 150)

    warnings: list[str] = []

    # Step 4 — column grid
    try:
        grid = generate_column_grid(
            plot_width_m=plot_width_m, plot_length_m=plot_length_m,
            front_setback_m=front_setback_m, rear_setback_m=rear_setback_m,
            side_setback_m=side_setback_m, floor_count=floor_count, seismic_zone=seismic_zone,
        )
    except ValueError as e:
        return PipelineResult(status="halted", rule_results=[
            RuleResult("GDCR_SETBACK", "HALT", str(e))
        ])

    # Step 5 — room layout, per floor
    gf_rooms, ff_rooms = _build_room_list(upp)
    gf_layout = assign_rooms_to_floor(grid, gf_rooms)
    ff_layout = assign_rooms_to_floor(grid, ff_rooms)
    if gf_layout.unassigned_room_types:
        warnings.append(f"Ground floor: could not place {gf_layout.unassigned_room_types}")
    if ff_layout.unassigned_room_types:
        warnings.append(f"First floor: could not place {ff_layout.unassigned_room_types}")

    # Step 6 — foundation (type per Phase 1, size per this phase, for
    # the representative interior span)
    foundation_type = select_foundation_type(sbc_kpa=sbc_kpa, floor_count=floor_count, seismic_zone=seismic_zone)
    footing = size_isolated_footing(
        span_x_m=grid.span_x, span_y_m=grid.span_y, sbc_kpa=sbc_kpa,
        floor_count=floor_count, provision_extra_floor=provision_extra_floor,
    )

    # Step 7 — staircase
    floor_to_floor_m = CEILING_HEIGHT_M + SLAB_THICKNESS_ASSUMED_M
    staircase = design_staircase(
        floor_to_floor_m=floor_to_floor_m, floor_count=floor_count,
        auspicious_stair_count=preferences.get("auspicious_stair_count"),
    )
    if staircase.warning:
        warnings.append(staircase.warning)

    # Step 8 — slab & beam, for the representative interior span
    slab = size_slab(span_m=grid.span_x, other_span_m=grid.span_y, continuity="continuous")
    beam = size_beam(span_m=grid.span_x, slab_thickness_mm=slab.thickness_mm,
                      beam_type="main", seismic_zone=seismic_zone)

    # Built-up area approximation (see module docstring)
    room_area_total = (sum(a.area_sqm for a in gf_layout.assignments)
                        + sum(a.area_sqm for a in ff_layout.assignments))
    built_up_area_sqm = room_area_total * (1 + CIRCULATION_ALLOWANCE_FRACTION)

    # Step 9 — validation
    results = run_all_checks(
        slab_thickness_mm=slab.thickness_mm, beam_depth_mm=beam.depth_mm, beam_width_mm=beam.width_mm,
        beam_span_m=grid.span_x, beam_ductile_applied=beam.ductile_applied, seismic_zone=seismic_zone,
        column_width_mm=grid.columns[0].width_mm, column_depth_mm=grid.columns[0].depth_mm,
        footing_size_m=footing.size_m, footing_depth_m=footing.depth_m,
        buildable_w_m=grid.buildable_w, buildable_l_m=grid.buildable_l,
        built_up_area_sqm=built_up_area_sqm, plot_area_sqm=plot_area_sqm, fsi_allowed=fsi_base,
    )

    if has_halt(results):
        return PipelineResult(
            status="halted", rule_results=results, warnings=warnings,
            built_up_area_sqm=built_up_area_sqm, grid=grid,
            gf_layout=gf_layout, ff_layout=ff_layout, footing=footing,
            staircase=staircase, slab=slab, beam=beam,
        )

    # Step 10 — SVG generation, 4 core drawings only
    svg_files = {
        "SITE": generate_site_plan(
            plot_width_m=plot_width_m, plot_length_m=plot_length_m,
            front_setback_m=front_setback_m, rear_setback_m=rear_setback_m,
            side_setback_m=side_setback_m, project_name=project_name,
        ),
        "FP_GF": generate_floor_plan(grid, gf_layout, "Ground Floor Plan", "FP_GF", project_name),
        "FP_FF": generate_floor_plan(grid, ff_layout, "First Floor Plan", "FP_FF", project_name),
        "FOUND": generate_foundation_plan(grid, {(0, 0): footing}, project_name),
    }

    # Step 11 — structural BOQ (only if rates were provided — see
    # run_track_a_pipeline's docstring-equivalent note: existing
    # callers that don't need a BOQ simply omit boq_rates and get
    # result.boq = None, same pattern as any other optional-add-on
    # step in this pipeline)
    boq = None
    if boq_rates is not None:
        boq = generate_structural_boq(
            grid=grid, gf_layout=gf_layout, ff_layout=ff_layout,
            footing=footing, slab=slab, beam=beam, floor_count=floor_count,
            rates=boq_rates,
        )

    return PipelineResult(
        status="success", svg_files=svg_files, rule_results=results, warnings=warnings,
        built_up_area_sqm=built_up_area_sqm, grid=grid, gf_layout=gf_layout, ff_layout=ff_layout,
        footing=footing, staircase=staircase, slab=slab, beam=beam, boq=boq,
    )
