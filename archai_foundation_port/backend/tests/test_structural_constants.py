"""
Regression tests for app/structural_constants.py.

These exist so Phase 6 (the C++ port) has something to check its own
output against — every case here is taken from Ch8's foundation
decision table, including the golden project case.

Run with: pytest tests/test_structural_constants.py
"""
from app.structural_constants import (
    select_foundation_type,
    ductile_detailing_required,
    MAX_BEAM_SPAN_M,
    MIN_COLUMN_SPACING_M,
    SLAB_MIN_THICKNESS_MM,
)


def test_golden_project_ahmedabad_gplus1():
    """Raju's 3BHK — medium soil, SBC 150 kPa, G+1, Zone III."""
    result = select_foundation_type(sbc_kpa=150, floor_count=2, seismic_zone="III")
    assert result["type"] == "isolated_column_footing"
    assert "IS1904" in result["codes"]


def test_black_cotton_soil_forces_raft():
    result = select_foundation_type(sbc_kpa=150, floor_count=2, seismic_zone="III",
                                     is_black_cotton_soil=True)
    assert result["type"] == "raft"


def test_low_sbc_forces_raft():
    result = select_foundation_type(sbc_kpa=60, floor_count=2, seismic_zone="III")
    assert result["type"] == "raft"


def test_zone_iv_or_v_forces_piles_or_deep_raft():
    for zone in ("IV", "V"):
        result = select_foundation_type(sbc_kpa=150, floor_count=2, seismic_zone=zone)
        assert result["type"] == "under_reamed_piles_or_deep_raft"


def test_gplus3_in_zone_iii_forces_ductile_frame():
    result = select_foundation_type(sbc_kpa=150, floor_count=4, seismic_zone="III")
    assert result["type"] == "strip_footing_or_raft_ductile_frame"
    assert "IS13920" in result["codes"]


def test_mid_range_sbc_forces_wider_footing():
    result = select_foundation_type(sbc_kpa=100, floor_count=2, seismic_zone="II")
    assert result["type"] == "wider_isolated_or_combined_footing"


def test_below_road_level_forces_raised_raft():
    result = select_foundation_type(sbc_kpa=150, floor_count=2, seismic_zone="III",
                                     below_road_level=True)
    assert result["type"] == "raised_raft_or_pad_beam"
    assert "IS3414" in result["codes"]


def test_ductile_detailing_required_zone_iii_plus_only():
    assert ductile_detailing_required("III") is True
    assert ductile_detailing_required("IV") is True
    assert ductile_detailing_required("V") is True
    assert ductile_detailing_required("II") is False
    assert ductile_detailing_required("I") is False


def test_constants_match_ch8_values():
    """Pins the transcribed values so an accidental edit gets caught."""
    assert MAX_BEAM_SPAN_M == 6.0
    assert MIN_COLUMN_SPACING_M == 3.0
    assert SLAB_MIN_THICKNESS_MM == 120
