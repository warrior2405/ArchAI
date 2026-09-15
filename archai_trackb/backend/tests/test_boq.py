"""Step 9 tests — structural BOQ generation (Ch8.8 formulas)."""
from app.engine.pipeline import run_track_a_pipeline
from app.engine.boq import generate_structural_boq
from scripts.seed_golden_project import GOLDEN_PROJECT_UPP
from scripts.seed_boq_rates import RATES


def _golden_boq():
    result = run_track_a_pipeline(
        upp=GOLDEN_PROJECT_UPP, city="Ahmedabad",
        front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5,
        fsi_base=1.8, seismic_zone="III",
    )
    assert result.status == "success"
    return generate_structural_boq(
        grid=result.grid, gf_layout=result.gf_layout, ff_layout=result.ff_layout,
        footing=result.footing, slab=result.slab, beam=result.beam, floor_count=2,
        rates=RATES,
    )


def test_golden_project_boq_has_all_16_items():
    boq = _golden_boq()
    assert len(boq.items) == 16
    assert boq.missing_rates == []


def test_golden_project_total_is_realistic_fraction_of_budget():
    """Structural cost typically runs 35-45% of total construction
    cost for Indian residential builds -- the golden project's total
    budget is Rs 45 lakh, so the structural BOQ should land well within
    that band, not some wildly implausible fraction."""
    boq = _golden_boq()
    budget = GOLDEN_PROJECT_UPP["project"]["budget_inr"]
    fraction = boq.total_estimate_inr / budget
    assert 0.25 <= fraction <= 0.55, f"structural cost is {fraction:.0%} of budget -- implausible"


def test_every_item_has_positive_quantity():
    boq = _golden_boq()
    for item in boq.items:
        assert item.quantity > 0, f"{item.item_code} has non-positive quantity"


def test_missing_rate_still_produces_item_priced_zero():
    result = run_track_a_pipeline(
        upp=GOLDEN_PROJECT_UPP, city="Ahmedabad", front_setback_m=3.0,
        rear_setback_m=1.5, side_setback_m=1.5, fsi_base=1.8, seismic_zone="III",
    )
    incomplete_rates = {k: v for k, v in RATES.items() if k != "steel_tmt_mt"}
    boq = generate_structural_boq(
        grid=result.grid, gf_layout=result.gf_layout, ff_layout=result.ff_layout,
        footing=result.footing, slab=result.slab, beam=result.beam, floor_count=2,
        rates=incomplete_rates,
    )
    assert "steel_tmt_mt" in boq.missing_rates
    steel_item = next(i for i in boq.items if i.item_code == "steel_tmt_mt")
    assert steel_item.quantity > 0  # still computed
    assert steel_item.rate_inr == 0  # but priced at 0, not dropped
    assert steel_item.amount_inr == 0


def test_total_equals_sum_of_line_items():
    """Small tolerance for floating-point rounding: the total is
    computed from unrounded amounts, while each line item is
    individually rounded to 2dp for display — summing the rounded
    values can differ from the precise total by a cent."""
    boq = _golden_boq()
    assert abs(boq.total_estimate_inr - sum(i.amount_inr for i in boq.items)) < 0.1


def test_steel_reinforcement_uses_all_three_component_volumes():
    """Steel quantity should scale with slab+beam+column volumes --
    verify it's not accidentally ignoring one of the three."""
    boq = _golden_boq()
    steel_item = next(i for i in boq.items if i.item_code == "steel_tmt_mt")
    slab_item = next(i for i in boq.items if i.item_code == "rcc_slab_m20_cum")
    beam_item = next(i for i in boq.items if i.item_code == "rcc_beam_m20_cum")
    column_item = next(i for i in boq.items if i.item_code == "rcc_column_m20_cum")
    expected_kg = slab_item.quantity * 90 + beam_item.quantity * 135 + column_item.quantity * 175
    assert abs(steel_item.quantity - expected_kg / 1000) < 0.01
