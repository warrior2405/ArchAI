"""
Phase 1 seed script — Ahmedabad CountryStandards.

Every value here is transcribed from Ch8's `country_standards` sample
object, not estimated:

  'city': 'Ahmedabad', 'state': 'Gujarat', 'country': 'India',
  'jurisdiction': 'AUDA', 'seismic_zone': 'III', 'wind_speed_ms': 39,
  'fsi_base': 1.8, 'front_setback_m': 3.0, 'side_setback_m': 1.5,
  'rear_setback_m': 1.5, 'max_height_m': 15.0,
  'drawing_standard': 'IS_962', 'currency': 'INR'

Idempotent — safe to re-run. Uses upsert-by-city so re-running after an
edit to the values below updates the existing row instead of erroring
on the unique constraint.

Usage:
    python -m scripts.seed_ahmedabad
"""
from sqlalchemy.dialects.postgresql import insert as pg_insert

from app.database import SessionLocal
from app.models import CountryStandards

AHMEDABAD = {
    "city": "Ahmedabad",
    "state": "Gujarat",
    "country": "India",
    "jurisdiction": "AUDA",
    "seismic_zone": "III",
    "wind_speed_ms": 39.0,
    "fsi_base": 1.8,
    "front_setback_m": 3.0,
    "side_setback_m": 1.5,
    "rear_setback_m": 1.5,
    "max_height_m": 15.0,
    "drawing_standard": "IS_962",
    "currency": "INR",
}


def seed():
    db = SessionLocal()
    try:
        stmt = pg_insert(CountryStandards).values(**AHMEDABAD)
        stmt = stmt.on_conflict_do_update(
            index_elements=["city"],
            set_={k: v for k, v in AHMEDABAD.items() if k != "city"},
        )
        db.execute(stmt)
        db.commit()
        print(f"Seeded/updated CountryStandards for {AHMEDABAD['city']}.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
