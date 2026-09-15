"""
Seeds illustrative Ahmedabad BOQ unit rates.

THESE ARE NOT VERIFIED CURRENT MARKET RATES. They're defensible
2025-era Ahmedabad-market ballpark figures for demonstrating the BOQ
calculation pipeline end-to-end — matching the same "small, honest,
illustrative seed" philosophy as the rest of this build's data (Ahmedabad
CountryStandards constants, the golden project fixture). Before this
BOQ is ever shown as a real cost estimate to anyone, these rates need
replacing with actual figures from Gujarat's current Schedule of Rates
(SOR) or a real quote — exactly the kind of verification step the
build plan already flags for Ollama and structural correctness
(Section 11): measured for real, not assumed from a spec, before it's
trusted.

Usage:
    python -m scripts.seed_boq_rates
"""
from sqlalchemy.dialects.postgresql import insert as pg_insert

from app.database import SessionLocal
from app.models import BoqRate

CITY = "Ahmedabad"

RATES = {
    "earthwork_exc_cum": 260,
    "pcc_m10_cum": 4600,
    "rcc_footing_m20_cum": 7200,
    "rcc_column_m20_cum": 7400,
    "rcc_beam_m20_cum": 7400,
    "rcc_slab_m20_cum": 7200,
    "steel_tmt_mt": 68000,
    "aac_block_cum": 4200,
    "brick_half_cum": 5200,
    "plaster_ext_sqm": 185,
    "plaster_int_sqm": 145,
    "waterproofing_sqm": 360,
    "formwork_slab_sqm": 285,
    "formwork_beam_sqm": 325,
    "antitermite_sqm": 35,
    "dpc_rmt": 180,
}

DESCRIPTIONS = {
    "earthwork_exc_cum": "Earthwork excavation — foundation",
    "pcc_m10_cum": "PCC — foundation bed",
    "rcc_footing_m20_cum": "RCC — column footings",
    "rcc_column_m20_cum": "RCC — columns",
    "rcc_beam_m20_cum": "RCC — beams",
    "rcc_slab_m20_cum": "RCC — slabs",
    "steel_tmt_mt": "Reinforcement steel (TMT)",
    "aac_block_cum": "AAC blockwork — external walls",
    "brick_half_cum": "Brickwork — internal walls",
    "plaster_ext_sqm": "Plaster — external (both faces)",
    "plaster_int_sqm": "Plaster — internal",
    "waterproofing_sqm": "Waterproofing — terrace/roof",
    "formwork_slab_sqm": "Formwork — slabs",
    "formwork_beam_sqm": "Formwork — beams & columns",
    "antitermite_sqm": "Anti-termite treatment",
    "dpc_rmt": "Damp proof course (DPC)",
}

UNITS = {
    "earthwork_exc_cum": "Cum", "pcc_m10_cum": "Cum", "rcc_footing_m20_cum": "Cum",
    "rcc_column_m20_cum": "Cum", "rcc_beam_m20_cum": "Cum", "rcc_slab_m20_cum": "Cum",
    "steel_tmt_mt": "MT", "aac_block_cum": "Cum", "brick_half_cum": "Cum",
    "plaster_ext_sqm": "Sqm", "plaster_int_sqm": "Sqm", "waterproofing_sqm": "Sqm",
    "formwork_slab_sqm": "Sqm", "formwork_beam_sqm": "Sqm", "antitermite_sqm": "Sqm",
    "dpc_rmt": "RMt",
}


def seed():
    db = SessionLocal()
    try:
        for item_code, rate in RATES.items():
            stmt = pg_insert(BoqRate).values(
                city=CITY, item_code=item_code, description=DESCRIPTIONS[item_code],
                unit=UNITS[item_code], rate_inr=rate,
            )
            stmt = stmt.on_conflict_do_update(
                index_elements=["city", "item_code"],
                set_={"rate_inr": rate, "description": DESCRIPTIONS[item_code], "unit": UNITS[item_code]},
            )
            db.execute(stmt)
        db.commit()
        print(f"Seeded/updated {len(RATES)} BOQ rates for {CITY}.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
