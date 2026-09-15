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

## What's next — Phase 1

Ahmedabad CountryStandards seed data: the ~30-50 hand-entered constants
(FSI, setbacks, SBC table, IS 456/1904/13920 values, seismic zone) that
Track A needs, pulled from Ch8. No new schema — this is a seed script
against tables we haven't modeled yet (that modeling happens as part of
Phase 1, not Phase 0, since Phase 0 was scoped to the conversation-side
tables only).
