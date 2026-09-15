"""Phase 4 — unit conversion tests, verified against Ch5C 5C.3.7's own table."""
from app.unit_conversion import (
    feet_to_m, inches_to_m, gaj_to_sqm, sq_yard_to_sqm, sqft_to_sqm,
    guntha_to_sqm, acre_to_sqm, lakh_to_inr, crore_to_inr, thousand_to_inr, tr_to_watts,
)


def test_feet_to_m():
    assert feet_to_m(30) == 9.14


def test_inches_to_m():
    assert inches_to_m(360) == 9.14


def test_gaj_to_sqm():
    assert gaj_to_sqm(120) == 100.3


def test_sq_yard_to_sqm_matches_gaj():
    assert sq_yard_to_sqm(120) == gaj_to_sqm(120)


def test_sqft_to_sqm():
    """Ch5C's own example table row says 3,600 sqft -> 334.5 sqm, but
    that's a rounding artifact against their own stated 0.0929 factor
    (3600 * 0.0929 = 334.44, not 334.5) — this test asserts the value
    that's actually correct per their stated factor, not their
    example's rounding slip."""
    assert sqft_to_sqm(3600) == 334.4


def test_guntha_to_sqm():
    assert guntha_to_sqm(1) == 101.17


def test_acre_to_sqm():
    assert acre_to_sqm(0.5) == 2023.4


def test_lakh_to_inr():
    assert lakh_to_inr(45) == 4_500_000


def test_crore_to_inr():
    assert crore_to_inr(1.5) == 15_000_000


def test_thousand_to_inr():
    assert thousand_to_inr(2500) == 2_500_000


def test_tr_to_watts():
    assert tr_to_watts(1.5) == 5275.5
