"""Phase 6 tests — room layout algorithm (Ch8.5)."""
from app.engine.column_grid import generate_column_grid
from app.engine.room_layout import assign_rooms_to_floor, MIN_AREA_SQM


def _golden_grid():
    return generate_column_grid(
        plot_width_m=12.0, plot_length_m=18.0,
        front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5,
        floor_count=2, seismic_zone="III",
    )


GOLDEN_ROOMS = ["staircase", "master_bedroom", "kitchen", "pooja", "bathroom", "bathroom",
                "living", "bedroom", "bedroom", "utility", "store"]


def test_golden_project_all_11_rooms_placed():
    """The original bay-atomic design left 5 of 11 rooms unassigned on
    this exact grid — this is the regression test for that fix."""
    grid = _golden_grid()
    layout = assign_rooms_to_floor(grid, GOLDEN_ROOMS)
    assert layout.unassigned_room_types == []
    assert len(layout.assignments) == 11


def test_no_room_below_its_minimum_area_for_golden_project():
    grid = _golden_grid()
    layout = assign_rooms_to_floor(grid, GOLDEN_ROOMS)
    for a in layout.assignments:
        assert not a.below_minimum, f"{a.room_type} at {a.area_sqm}sqm is below its minimum"


def test_master_bedroom_placed_in_sw_zone():
    grid = _golden_grid()
    layout = assign_rooms_to_floor(grid, GOLDEN_ROOMS)
    mb = next(a for a in layout.assignments if a.room_type == "master_bedroom")
    assert mb.zone == "SW"


def test_kitchen_placed_in_se_zone():
    grid = _golden_grid()
    layout = assign_rooms_to_floor(grid, GOLDEN_ROOMS)
    kitchen = next(a for a in layout.assignments if a.room_type == "kitchen")
    assert kitchen.zone == "SE"


def test_master_bedroom_and_kitchen_are_on_the_perimeter():
    """Ch8.5.1: both 'must be on external wall.'"""
    grid = _golden_grid()
    layout = assign_rooms_to_floor(grid, GOLDEN_ROOMS)
    for room_type in ("master_bedroom", "kitchen"):
        room = next(a for a in layout.assignments if a.room_type == room_type)
        on_perimeter = (
            abs(room.x_min - grid.origin_x) < 1e-6
            or abs(room.x_max - (grid.origin_x + grid.buildable_w)) < 1e-6
            or abs(room.y_min - grid.origin_y) < 1e-6
            or abs(room.y_max - (grid.origin_y + grid.buildable_l)) < 1e-6
        )
        assert on_perimeter, f"{room_type} at ({room.x_min},{room.y_min})-({room.x_max},{room.y_max}) not on perimeter"


def test_no_two_rooms_overlap():
    grid = _golden_grid()
    layout = assign_rooms_to_floor(grid, GOLDEN_ROOMS)
    assignments = layout.assignments
    for i in range(len(assignments)):
        for j in range(i + 1, len(assignments)):
            a, b = assignments[i], assignments[j]
            overlap_x = a.x_min < b.x_max and b.x_min < a.x_max
            overlap_y = a.y_min < b.y_max and b.y_min < a.y_max
            assert not (overlap_x and overlap_y), f"{a.room_type} overlaps {b.room_type}"


def test_more_rooms_than_bays_still_works_via_splitting():
    """Fewer structural bays than rooms must still place everything by
    splitting a bay's free rectangle across multiple rooms, as long as
    the total buildable AREA is actually sufficient — this is
    distinct from the genuinely-impossible-case test below, where the
    total area itself is too small no matter how it's split."""
    grid = generate_column_grid(
        plot_width_m=12.0, plot_length_m=9.0,
        front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5,
        floor_count=1, seismic_zone="II",
    )
    small_room_set = ["staircase", "master_bedroom", "kitchen", "bathroom", "bathroom"]
    total_min_area = sum(MIN_AREA_SQM[r] for r in small_room_set)
    assert grid.buildable_w * grid.buildable_l > total_min_area * 1.3  # comfortably enough area
    assert grid.n_bays_x * grid.n_bays_y < len(small_room_set)  # but fewer bays than rooms

    layout = assign_rooms_to_floor(grid, small_room_set)
    assert layout.unassigned_room_types == []
    assert len(layout.assignments) == len(small_room_set)


def test_genuinely_impossible_case_reports_unassigned_not_crash():
    """A tiny grid with far too many demanding rooms should degrade to
    reporting unassigned rooms, not raise or silently produce garbage."""
    grid = generate_column_grid(
        plot_width_m=6.0, plot_length_m=6.0,
        front_setback_m=1.0, rear_setback_m=1.0, side_setback_m=1.0,
        floor_count=1, seismic_zone="II",
    )
    huge_room_list = ["master_bedroom"] * 10
    layout = assign_rooms_to_floor(grid, huge_room_list)
    assert len(layout.assignments) + len(layout.unassigned_room_types) == 10
