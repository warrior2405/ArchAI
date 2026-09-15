"""
Phase 6 tests — slab and beam sizing (Ch8.8). See size_slab()'s own
docstring for the documented, deliberate deviation from one of
Ch8.8.1's four worked examples (two-way continuous slab) — three of
four match a consistent ceil-to-5mm rounding rule exactly; the fourth
doesn't, and is treated as a source-table rounding slip rather than a
rule to special-case around, same as the sqft/sqm slip caught in
Phase 4.
"""
from app.engine.slab_beam import size_slab, size_beam, size_lintel


def test_one_way_simply_supported_matches_table_exactly():
    s = size_slab(span_m=4.5, other_span_m=10.0, continuity="simply_supported")
    assert s.slab_type == "one_way"
    assert s.thickness_mm == 225


def test_one_way_continuous_matches_table_exactly():
    s = size_slab(span_m=4.5, other_span_m=10.0, continuity="continuous")
    assert s.slab_type == "one_way"
    assert s.thickness_mm == 175


def test_two_way_continuous_uses_consistent_rounding_not_tables_inconsistent_value():
    s = size_slab(span_m=4.5, other_span_m=4.5, continuity="continuous")
    assert s.slab_type == "two_way"
    assert s.thickness_mm == 145  # not the table's inconsistent 150mm — see module docstring


def test_slab_type_determined_by_span_ratio():
    """long:short > 2 -> one_way, otherwise two_way, per Ch8.8.1."""
    one_way = size_slab(span_m=3.0, other_span_m=7.0, continuity="continuous")
    two_way = size_slab(span_m=4.0, other_span_m=5.0, continuity="continuous")
    assert one_way.slab_type == "one_way"
    assert two_way.slab_type == "two_way"


def test_minimum_thickness_never_violated():
    s = size_slab(span_m=1.0, other_span_m=1.0, continuity="continuous")
    assert s.thickness_mm >= 120  # IS 456 Cl. 24.1 absolute minimum


def test_roof_slab_thicker_than_equivalent_floor_slab():
    floor = size_slab(span_m=4.5, other_span_m=4.5, continuity="continuous", is_roof=False)
    roof = size_slab(span_m=4.5, other_span_m=4.5, continuity="continuous", is_roof=True)
    assert roof.thickness_mm > floor.thickness_mm


def test_main_beam_golden_project_span():
    b = size_beam(span_m=4.5, slab_thickness_mm=150, beam_type="main")
    assert b.depth_mm == 375  # L/12
    assert b.width_mm >= 200


def test_ductile_overlay_applies_in_seismic_zone_iii_plus():
    non_seismic = size_beam(span_m=2.0, slab_thickness_mm=120, beam_type="main")
    seismic = size_beam(span_m=2.0, slab_thickness_mm=120, beam_type="main", seismic_zone="III")
    assert seismic.ductile_applied is True
    assert non_seismic.ductile_applied is False
    assert seismic.depth_mm >= 300  # IS 13920 Cl. 6.1 minimum
    assert seismic.width_mm >= 200


def test_ductile_overlay_not_applied_below_zone_iii():
    b = size_beam(span_m=2.0, slab_thickness_mm=120, beam_type="main", seismic_zone="II")
    assert b.ductile_applied is False


def test_cantilever_beam_shallower_divisor_than_main():
    """L/7 for cantilever vs L/12 for main — same span, cantilever
    should come out deeper (smaller divisor -> larger depth)."""
    main = size_beam(span_m=3.0, slab_thickness_mm=150, beam_type="main")
    cantilever = size_beam(span_m=3.0, slab_thickness_mm=150, beam_type="cantilever")
    assert cantilever.depth_mm > main.depth_mm


def test_lintel_sizing():
    lin = size_lintel(opening_width_m=1.2, wall_thickness_mm=230)
    assert lin.beam_type == "lintel"
    assert lin.width_mm == 230
    assert lin.depth_mm > 0
