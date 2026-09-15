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

## Phase 2 — status: done, verified end-to-end against a live PostgreSQL instance

Routes actually built (trimmed from Ch19A's route table, per build plan
Section 8.1 — no `payments.py`, `addons.py`, `admin.py`; none of those
tracks are being touched yet):

| Route | What it does |
|---|---|
| `POST /projects` | Create a project — works for a guest (no header) or a logged-in user |
| `GET /projects/{id}` | Fetch a project, including its UPP |
| `GET /projects` | List the current account's projects (`X-User-Id` required) |
| `POST /projects/{id}/attach-user` | Convert a guest project into an account-owned one |
| `POST /projects/{id}/messages` | The core conversation endpoint — stores the message, returns a placeholder reply (Phase 3/4 own the real reply logic) |
| `POST /auth/request-otp` / `POST /auth/verify-otp` | Mock OTP — see `app/deps.py` for exactly what "mock" means and why it's a deliberate scope decision, not an oversight |
| `GET /health` | Liveness check |

**Auth is intentionally minimal** — `verify-otp` accepts any code and
hands back the user's raw UUID as a bearer-style `X-User-Id` header,
with no signature or expiry. This matches the "mocked in F2, real when
it matters" pattern already applied to payments and notifications. It
is explicitly flagged in `app/deps.py` as needing real auth (signed
JWTs, OTP expiry) before this project is ever shown to real users
outside a college context.

**Guest-to-account flow, actually tested:** a guest can start a
project, chat, then create an account and attach the same project —
verified end-to-end, including the security boundary (a second account
attempting to attach an already-owned project correctly gets a 403).

All of this was run against a live Postgres instance, not just
imported: 21 passing pytest tests across `tests/test_api_phase2.py`
(12 tests — creation, guest flow, account attach, session reuse,
every 401/403/404 error path) and `tests/test_structural_constants.py`
(9 tests, from Phase 1).

### Running Phase 2 yourself

```bash
cd backend
python -m alembic upgrade head
python -m scripts.seed_ahmedabad
python -m pytest tests/ -v              # 26 tests, all passing (see integration section below)
python -m uvicorn app.main:app --reload # http://localhost:8000/health
```


## Phases 0-2 tied together — integration check

Every test above exercises one phase in isolation. This closes that
gap: `tests/test_integration_golden_project.py` runs Raju's 3BHK
through the real stack in one continuous sequence — Phase 0's
generated columns, Phase 1's CountryStandards lookup and foundation-
type selection, and Phase 2's actual HTTP routes (not direct DB
access) for conversation and account attachment.

`scripts/seed_golden_project.py` is the reusable fixture behind this —
the same script backs the regression tests, and is meant to be the
demo-day script and Appendix C source, per the build plan (Section 6).
It's deliberately *not* idempotent (unlike the Ahmedabad seed) — each
run creates a fresh project row, since there's no reason to prevent
multiple golden-project runs coexisting (e.g. one per rehearsal).

```bash
python -m scripts.seed_golden_project   # creates one golden project row
python -m pytest tests/ -v              # 26 tests total, all passing
```

One real bug this caught, worth noting since it's the kind of thing
that only surfaces once phases are combined: the account-attach flow
commits through its own request-scoped DB session, so a test session
holding an older reference to the same project doesn't see that
update — cleanup code has to account for that (explicitly re-querying
rather than trusting an in-memory object), or a delete fails against
a foreign-key relationship that DB session doesn't know still exists.
Fixed in the test; worth remembering as a general pattern once Phase 3
starts holding state in memory across a longer conversation.

## What's next — Phase 3

The conversation state machine (S0-S8), built against the plain
`Ch5_Question_Bank` — deciding which question to ask next, tracking
phase progress on `conversation_sessions.current_phase`, and replacing
the Phase 2 placeholder reply in `messages.py` with real question-bank
logic. Ollama extraction (Phase 4) plugs in right after.

## Phase 3 — status: done, verified against a live PostgreSQL instance, one real bug caught and fixed

What exists:
- `app/question_bank.py` — all 107 questions from `Ch5_Question_Bank`,
  **parsed programmatically from the source table**, not hand-typed —
  a 107-row transcription is exactly the kind of thing that silently
  drifts from its source if typed by hand. Includes the 8 clean skip
  rules and the 8 conditional (Block I) triggers as real, evaluable
  Python predicates against the UPP. State boundaries (S0-S8) are
  transcribed from Ch5B's own state table.
- `app/conversation_engine.py` — the actual state machine: given a
  state, a UPP, and which questions have already been asked, decides
  the next question — or advances through as many empty states as
  needed (e.g. Vastu fully skipped) until it finds one, or reaches S8.
- `app/routers/messages.py` (rewritten) — the conversation endpoint
  now asks the real next question instead of an echo, and
  `conversation_sessions.current_phase` genuinely advances in the
  database as the conversation progresses.

**What's still a placeholder, deliberately:** the user's answer is
stored but not parsed into the UPP yet — that's Phase 4 (Ollama). Which
means right now the engine will correctly keep re-asking the same
question turn after turn, since nothing is writing answers back. That's
expected, not a bug — this phase proves the *sequencing* is right, Phase
4 closes the loop.

**Three real bugs, caught by tests before they shipped:**
1. Several questions map to more than one UPP field (e.g. Q2 ->
   `plot.city, plot.area_locality`) — an early version only checked
   the first field, so a half-answered multi-field question would
   have been wrongly treated as complete. Fixed: a question now counts
   as answered only when every one of its mapped fields is populated.
2. A test's own cleanup order (not app code) tried deleting a project
   via a bulk query, which bypasses SQLAlchemy's ORM-level cascade —
   left an orphaned `conversation_sessions` row and broke a later
   delete. Fixed by fetching the object and deleting it properly.
3. **The important one:** `decide_next_step` originally excluded S0
   from its state-advancement loop. Since S0 is every session's actual
   starting state (the DB column's own default), this meant a brand
   new session could never advance past greeting at all — it would
   have silently done nothing on a real user's very first message.
   Caught by `test_fresh_project_gets_asked_q1_through_real_api`,
   which posts through the real HTTP endpoint rather than calling the
   engine directly — the kind of test that catches what unit tests
   testing the engine in isolation didn't.

37 tests total, all passing, all run against a live Postgres instance
via the real FastAPI app — not mocked.

### Running Phase 3 yourself

```bash
cd backend
python -m alembic upgrade head
python -m scripts.seed_ahmedabad
python -m pytest tests/ -v              # 37 tests, all passing
python -m uvicorn app.main:app --reload
# POST /projects, then POST /projects/{id}/messages with any content
# -> the reply is "What is your name?" (Q1), for real.
```

## What's next — Phase 4

Ollama extraction: turning a user's free-text reply into the actual
UPP field update the question it answered was asking for. This is
what makes the state machine built in Phase 3 stop re-asking the same
question. Per the build plan (Section 3.3), latency here is
acceptable — correctness is not: every extraction prompt gets checked
against a fixed regression set (build plan Section 7) before it's
considered done.

## Phase 4 — status: done (pipeline + fallback path); real-Ollama verification is yours to run locally

**Sandbox constraint, stated plainly:** this build environment has no
network access to Ollama's install/registry domains, so nothing here
was tested against a real running model. What WAS built and fully
tested: the entire pipeline around Ollama — prompts, JSON parsing,
confidence gating, unit conversion, UPP application — verified against
mocked responses shaped exactly like real Ollama output, plus a fully
functional regex/keyword fallback path that needs no model at all. Per
the build plan (Section 11), running this against a real local Ollama
instance and confirming the regression set holds against real model
output happens on your machine — `app/ollama_client.py` is written to
Ollama's actual documented API and just needs `client=OllamaClient()`
instead of `client=None` in `messages.py` once that's ready to try.

What exists:
- `app/extraction_prompts.py` — the master system prompt and per-type
  prompt builders (plot dimensions, budget, occupants, MCQ, yes/no,
  style), transcribed exactly from Ch5C.
- `app/unit_conversion.py` — every conversion factor from Ch5C's
  table, verified against its own worked examples (and one real
  rounding slip in the source doc's own example was caught and
  corrected against the stated factor, not silently copied).
- `app/extraction_fallback.py` — a genuinely functional regex/keyword
  extractor for the F2-scoped types, no LLM required. Deliberately
  conservative: a miss returns LOW confidence rather than guessing.
- `app/extraction.py` — the pipeline: dispatch, JSON parsing (handles
  markdown-fenced responses), confidence-gated UPP application,
  failover from a dead Ollama client to the fallback path.
- `app/routers/messages.py` (rewritten again) — the loop actually
  closes now: an answer gets extracted and written to the UPP, so the
  state machine moves on instead of re-asking forever.

**A known, honestly-flagged content gap:** `Ch5_Question_Bank` doesn't
carry per-question option lists for MCQ questions — Ch5C's own table
only documents 8 of the bank's 56. MCQ extraction only works for those
8; any other MCQ question returns `supported=False` rather than
guessing at options that were never captured anywhere. That's missing
source data, not something to reconstruct by assumption.

**Four real bugs, three of them serious, all caught before shipping:**
1. Multi-field UPP mappings weren't handled — fixed with proper
   per-field application logic.
2. Q44 is typed MCQ in the question bank but Ch5C built it a dedicated
   numeric extractor — a real inconsistency between two source
   chapters (same class as the earlier conflict-rule-count mismatch),
   resolved by routing named questions before generic type dispatch.
3. Occupant extraction was applying a whole multi-key dict to a
   single-field UPP path instead of the one scalar (`total`) that
   field actually wants — fixed.
4. **The serious one:** the original design tracked which questions had
   been "asked" and wouldn't re-offer them — meant to stop a
   conditional question from re-triggering mid-answer. In practice, it
   meant that when extraction genuinely failed (the Q2 gap above), the
   question got silently marked "handled" and the UPP field was lost
   for the rest of the session, with no error and no follow-up. Caught
   by running an actual multi-turn conversation through the live API
   — not by any of the 70+ unit/integration tests that existed at the
   time, none of which happened to chain a failed extraction into a
   second turn. Fixed by removing the tracking entirely: gating is now
   purely "is the UPP field populated," which is simultaneously
   simpler and correct in both directions (re-ask on failure, stop
   once filled). A follow-up fix then added a modest, honestly-scoped
   comma-split heuristic so Q2 specifically isn't stuck forever on the
   fallback path alone.

76 tests total, all passing. The regression set (build plan Section 7)
lives in `tests/test_extraction.py`, built from Ch5C's own canonical
examples — run it again against real Ollama output on your machine to
confirm the model's actual answers match, not just the harness.

### Running Phase 4 yourself

```bash
cd backend
python -m pytest tests/ -v   # 76 tests, all passing (fallback path only)

# To try it against a real conversation (fallback extraction, no
# Ollama needed):
python -m uvicorn app.main:app --reload
# POST /projects, then POST /projects/{id}/messages a few times with
# things like "My name is Raju", "Ahmedabad, Satellite", "45 lakh" —
# watch the UPP in the response actually fill in.

# To wire in real Ollama once it's running locally: in
# app/routers/messages.py, change `client=None` to
# `client=OllamaClient()` (import it from app.ollama_client), then
# re-run tests/test_extraction.py's regression cases against real
# output.
```

## What's next — Phase 5

The Confirmation Form. Per the build plan (Section 8.2), this is the
one phase whose approach was left deliberately open — the LOCKED/
EDITABLE field display and the sanity-check flags should be fully
real, but the three-strike change-request flow can likely be a
convincing static walkthrough rather than a fully wired system, since
no single demo session will exercise it twice. Worth settling the
exact line together before building it, same as Phase 2 was.

## Phase 5 — status: done, three-strike flow built for real (not a mockup), five real bugs caught

**Scope decision, made explicitly rather than left open:** field
classification (LOCKED/EDITABLE) and the 9 sanity checks are fully
real, as planned. The three-strike change flow went further than the
original "convincing static walkthrough" framing — it's real
strike-tracking logic (increment, log, block at 3), with only Strike
2's payment mocked (same "any confirmation click approves it" pattern
already used for OTP auth and the original payments track). Faking the
tracking logic would have cost about the same as building it for real,
and building it for real is more useful and more testable.

What exists:
- `app/field_lock_rules.py` — the 19-field LOCKED allow-list from
  Ch6A.3, mapped onto the REAL UPP paths already in use (not Ch6A's
  descriptive names) — everything else answered is EDITABLE by
  default, rather than hand-enumerating every preference field.
- `app/sanity_check.py` — all 9 rules from Ch6A.7, as plain Python
  functions (not Ollama calls) — same "deterministic code decides
  validity" principle already applied in Phases 1 and 3.
- `app/confirmation_form.py` — the view assembler, sanity-flag
  acknowledgement tracking, CONFIRM PROJECT, and the three-strike
  change-request logic.
- `app/routers/confirmation.py` — 4 endpoints: `GET .../confirmation`,
  `POST .../confirmation/acknowledge`, `POST .../confirm`,
  `POST .../fields/{path}/request-change`.

**One deliberate design deviation from the source spec, stated
explicitly:** Ch6A.6 wraps every locked field's value as
`{value, locked, lock_meta}` directly in the UPP. Adopting that
literally would have broken every function built in Phases 3-4
(`question_answered`, `get_dotted`, `set_dotted` all assume plain
values). Lock metadata lives in a separate `upp['_lock_meta']` key
instead — same content Ch6A specifies, different location, for a
concrete reason.

**Five real bugs caught, two of them significant:**
1. A multi-field question (Q19: `plot.length_m, plot.width_m`) only
   ever showed its first field on the form — `plot.width_m` was
   silently invisible despite being a HIGH-tier locked field. Fixed:
   every field of a question that has its own lock rule now gets its
   own row.
2. **`budget_inr`'s generated column has been reading the wrong UPP
   path since Phase 0.** It expected `upp.budget.amount_inr`; the real
   question bank (Q44, parsed programmatically from the source
   document) writes budget to `upp.project.budget_inr`. The two paths
   diverged silently because the golden project fixture was hand-
   authored before `question_bank.py` existed and happened to match
   the column's guess, not the real question bank's path — so every
   test that ever checked `budget_inr` was unknowingly checking a
   coincidence. **Any real conversation would have left this column
   permanently NULL.** Fixed with a proper migration (drop + re-add
   the generated column — Postgres has no in-place alter for a
   generated expression) and the golden project fixture corrected to
   match the real path. Verified against a UPP shaped exactly like a
   real conversation would produce it, not just the fixture.
3. `plot.city` doesn't really live in the UPP at all in this build —
   `city` is a Project-level DB column, set before any conversation
   happens. Documented as a real, deliberate duplication between the
   schema and the question bank's field mapping, not silently patched
   around: the confirmation form shows it as its own row, sourced from
   the Project column, the same way `seismic_zone` already is.
4. The golden project fixture itself was incomplete — it never
   answered the dining-room question, so `confirm_project` couldn't
   lock a field that Ch6A's own table says should be locked. Fixed by
   completing the fixture, not by special-casing the code around a
   gap in test data.
5. `confirm_project` re-looked-up the field's lock rule from
   `FIELD_LOCK_RULES_BY_PATH` instead of using the already-classified
   view data — crashed immediately on the city special case, which has
   no entry in that table by design. Fixed to use the view's own
   already-computed data.

105 tests total, all passing — including a full three-strike flow run
through the real HTTP API (not just the underlying functions), which
is what caught bug 5 and a sixth, smaller gap: `ProjectOut` never
exposed `confirmed_at`, even though the column has existed since
Phase 0 — nothing had ever set it until this phase, so the gap was
invisible until now.

### Running Phase 5 yourself

```bash
cd backend
python -m alembic upgrade head    # includes the budget_inr fix migration
python -m scripts.seed_ahmedabad
python -m pytest tests/ -v        # 105 tests, all passing
```

## What's next — Phase 6

Track A: the C++ structural engine (column grid, room layout,
foundation sizing, SVG drawing generation), consuming exactly the
CountryStandards seed data and IS-code constants Phase 1 already built
and tested. Per the build plan (Section 3.2), the plan is to prototype
each algorithm's logic in Python first, verify it against the golden
project, then port the proven logic to C++ — not write C++ from the
first line.
