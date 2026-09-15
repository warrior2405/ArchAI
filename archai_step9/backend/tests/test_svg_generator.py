"""Phase 6 tests — SVG drawing generation (Ch8.10), scoped to the 4
core drawings. Verifies well-formed XML and correct structural
content, not just non-empty output."""
import xml.etree.ElementTree as ET

from app.engine.column_grid import generate_column_grid
from app.engine.room_layout import assign_rooms_to_floor
from app.engine.foundation import size_isolated_footing
from app.engine.svg_generator import generate_site_plan, generate_floor_plan, generate_foundation_plan


def _golden_grid():
    return generate_column_grid(
        plot_width_m=12.0, plot_length_m=18.0,
        front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5,
        floor_count=2, seismic_zone="III",
    )


GOLDEN_ROOMS = ["staircase", "master_bedroom", "kitchen", "pooja", "bathroom", "bathroom",
                "living", "bedroom", "bedroom", "utility", "store"]


def test_site_plan_is_well_formed_xml():
    svg = generate_site_plan(plot_width_m=12.0, plot_length_m=18.0,
                              front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5)
    root = ET.fromstring(svg)
    assert root.tag.endswith("svg")


def test_site_plan_contains_expected_dimensions():
    svg = generate_site_plan(plot_width_m=12.0, plot_length_m=18.0,
                              front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5)
    assert "12.0m" in svg
    assert "18.0m" in svg
    assert "SITE" in svg
    assert "1:200" in svg


def test_site_plan_escapes_project_name():
    """XSS/XML-injection safety: a project name with special
    characters must not break the SVG's XML structure."""
    svg = generate_site_plan(plot_width_m=12.0, plot_length_m=18.0,
                              front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5,
                              project_name="Raju's <3BHK> & \"Home\"")
    root = ET.fromstring(svg)  # raises if the injection broke the XML
    assert root.tag.endswith("svg")


def test_floor_plan_is_well_formed_and_contains_all_rooms():
    grid = _golden_grid()
    layout = assign_rooms_to_floor(grid, GOLDEN_ROOMS)
    svg = generate_floor_plan(grid, layout, "First Floor Plan", "FP_FF")
    root = ET.fromstring(svg)
    assert root.tag.endswith("svg")
    for room in layout.assignments:
        assert f"{room.area_sqm:.1f} sqm" in svg


def test_floor_plan_contains_columns():
    grid = _golden_grid()
    layout = assign_rooms_to_floor(grid, GOLDEN_ROOMS)
    svg = generate_floor_plan(grid, layout, "Ground Floor Plan", "FP_GF")
    # every column renders as a small black rect — rough presence check
    assert svg.count('fill="black"') >= len(grid.columns)


def test_foundation_plan_is_well_formed_and_shows_footing_size():
    grid = _golden_grid()
    footing = size_isolated_footing(span_x_m=4.5, span_y_m=4.5, sbc_kpa=150,
                                     floor_count=2, provision_extra_floor=True)
    svg = generate_foundation_plan(grid, {(0, 0): footing})
    root = ET.fromstring(svg)
    assert root.tag.endswith("svg")
    assert f"{footing.size_m}m" in svg
    assert f"{footing.depth_m}m" in svg


def test_foundation_plan_with_no_footings_still_renders():
    """Degrade gracefully rather than crash if called before
    foundation sizing exists yet."""
    grid = _golden_grid()
    svg = generate_foundation_plan(grid, {})
    root = ET.fromstring(svg)
    assert root.tag.endswith("svg")


def test_every_drawing_has_title_block_and_north_arrow():
    grid = _golden_grid()
    layout = assign_rooms_to_floor(grid, GOLDEN_ROOMS)
    footing = size_isolated_footing(4.5, 4.5, 150, 2, True)

    site = generate_site_plan(12.0, 18.0, 3.0, 1.5, 1.5)
    floor = generate_floor_plan(grid, layout, "Ground Floor Plan", "FP_GF")
    found = generate_foundation_plan(grid, {(0, 0): footing})

    for svg in (site, floor, found):
        assert ">N<" in svg  # north arrow label
        assert "Scale:" in svg
