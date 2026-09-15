# ArchAI

College-capstone build. See `ArchAI_Build_Plan_v2.md` for the full plan —
this README only covers getting Phase 0 running.

## Repo layout

```
archai/
  backend/     FastAPI + SQLAlchemy + Alembic (Phase 0 lives here)
  engine/      C++ structural engine (Phase 6 — empty for now)
  frontend/    React (Phase 2+ — empty for now)
```

One repo, per the default adopted in the build plan (Section 11) — right
call for a solo/small-team capstone: simpler to submit, simpler to run.

## Phase 0 — status: done, verified against a live PostgreSQL instance

What exists:
- `projects` — the UPP lives here as JSONB, plus two PostgreSQL
  **generated columns** (`plot_area_sqm`, `budget_inr`) computed
  straight from the JSONB, so common filters don't need a JSON path
  expression every time.
- `conversation_sessions` — one row per conversation "sitting."
- `conversation_messages` — every message, both directions;
  `extracted_data` / `extraction_confidence` stay null until Phase 4.
- `users` — minimal, for the mock-OTP auth Phase 2 will add.
- A GIN index (`jsonb_path_ops`) on `projects.upp` for containment
  queries later.

This was not just written — it was migrated against a real local
Postgres 16 instance, verified with the golden project fixture (Raju's
3BHK) inserted and queried, and the generated columns confirmed to
compute correctly (`plot_area_sqm = 216`, `budget_inr = 4500000`). The
migration's `upgrade()`/`downgrade()` round-trip was also verified.

### Local setup

```bash
# 1. Postgres running locally, a database created
createdb archai_dev

# 2. Backend deps
cd backend
pip install -r requirements.txt

# 3. Configure
cp .env.example .env
# edit .env if your local Postgres user/password/port differ

# 4. Run the migration
python -m alembic upgrade head
```

That's the whole of Phase 0. `python -m alembic downgrade base` reverses
it cleanly if you need to start over.

### Why no `docker-compose.yml` yet

Deliberately skipped for now — one more moving part to debug during a
demo isn't worth it at this scope. Worth adding once Phase 6 (the C++
engine, needing its own build toolchain) makes "it works on my machine"
a real risk instead of a hypothetical one.

## Phase 1 — status: done, verified against a live PostgreSQL instance

What exists:
- `country_standards` — one Ahmedabad row, seeded from `scripts/seed_ahmedabad.py`.
  Values are transcribed directly from Ch8's own `country_standards`
  sample object (FSI 1.8, setbacks, seismic Zone III, AUDA jurisdiction,
  etc.) — not estimated, not scraped.
- `app/structural_constants.py` — the universal IS-code engineering
  constants Track A will need in Phase 6 (max span, column spacing,
  slab/beam sizing rules, cover requirements, the foundation-type
  decision table, the 10 HALT/WARN validation rules). Deliberately
  plain Python, not DB rows — see the module's own docstring for why.
- `tests/test_structural_constants.py` — 9 passing tests, including the
  golden project case (Raju: SBC 150 kPa, G+1, Zone III -> isolated
  column footing, IS1904) and every branch of Ch8's foundation decision
  table (black cotton soil, low SBC, Zone IV/V, G+3 in Zone III, mid-
  range SBC, below-road-level).

Verified, not just written: the seed script was run twice against a
live Postgres instance to confirm it's idempotent (upsert-by-city, no
duplicate rows), the migration's upgrade/downgrade round-trip was
re-tested, and the full pytest suite passes.

### Running Phase 1 yourself

```bash
cd backend
python -m alembic upgrade head        # brings in country_standards
python -m scripts.seed_ahmedabad      # seeds the one Ahmedabad row
python -m pytest tests/ -v            # 9 tests, all passing
```

## What's next — Phase 2

FastAPI skeleton: auth (mock OTP), guest session handling (a project
row with `user_id = null` — no separate guest-session table needed,
see the note in `models.py`), and the `/projects/{id}/messages` core
endpoint. Flagged in the build plan as a working session rather than a
solo write-up — happy to start whenever you are.
