"""Phase 6 tests — column grid generation (Ch8.4)."""
import pytest

from app.engine.column_grid import generate_column_grid


def test_golden_project_produces_clean_grid():
    """Raju's 3BHK: 12m x 18m plot, Ahmedabad setbacks, G+1, Zone III."""
    grid = generate_column_grid(
        plot_width_m=12.0, plot_length_m=18.0,
        front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5,
        floor_count=2, seismic_zone="III",
    )
    assert grid.buildable_w == 9.0
    assert grid.buildable_l == 13.5
    assert grid.n_bays_x == 2
    assert grid.n_bays_y == 3
    assert grid.span_x == 4.5
    assert grid.span_y == 4.5
    assert len(grid.columns) == 12  # (2+1) x (3+1)


def test_golden_project_column_size_g1_medium_soil():
    grid = generate_column_grid(
        plot_width_m=12.0, plot_length_m=18.0,
        front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5,
        floor_count=2, seismic_zone="III",
    )
    assert grid.columns[0].width_mm == 230
    assert grid.columns[0].depth_mm == 300


def test_gplus2_zone_iii_uses_ductile_column_size():
    grid = generate_column_grid(
        plot_width_m=12.0, plot_length_m=18.0,
        front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5,
        floor_count=3, seismic_zone="III",
    )
    assert grid.columns[0].width_mm == 300
    assert grid.columns[0].depth_mm == 450


def test_every_span_within_is456_limits():
    """IS 456: no span should ever end up under 3.0m or over 6.0m,
    across a range of plot sizes -- the whole point of the
    oversized/undersized adjustment step."""
    for w, l in [(8, 10), (12, 18), (30, 40), (9, 9), (15, 60)]:
        grid = generate_column_grid(
            plot_width_m=w, plot_length_m=l,
            front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5,
            floor_count=2, seismic_zone="III",
        )
        assert 3.0 - 1e-9 <= grid.span_x <= 6.0 + 1e-9, f"span_x={grid.span_x} for {w}x{l}"
        assert 3.0 - 1e-9 <= grid.span_y <= 6.0 + 1e-9, f"span_y={grid.span_y} for {w}x{l}"


def test_plot_too_small_for_setbacks_raises():
    with pytest.raises(ValueError, match="no buildable area"):
        generate_column_grid(
            plot_width_m=2.0, plot_length_m=3.0,
            front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5,
            floor_count=2, seismic_zone="III",
        )


def test_columns_positioned_from_setback_origin_not_plot_edge():
    """Ch8.4.1: 'first column row placed at setback line, not plot
    boundary' -- the first column's position must equal the setback,
    not zero."""
    grid = generate_column_grid(
        plot_width_m=12.0, plot_length_m=18.0,
        front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5,
        floor_count=2, seismic_zone="III",
    )
    xs = sorted({c.x for c in grid.columns})
    ys = sorted({c.y for c in grid.columns})
    assert xs[0] == 1.5   # side_setback_m
    assert ys[0] == 1.5   # rear_setback_m
