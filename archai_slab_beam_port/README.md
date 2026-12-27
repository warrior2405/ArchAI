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

### What works:
- Guided questions in English, Gujarati and Hindi, with a budget warning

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

## Phase 6 — status: done, all 4 core drawings generating end-to-end, seven real bugs caught

The biggest phase yet, by a wide margin. Per the build plan (Section
3.2), everything here is Python, not C++ — the plan was to prove each
algorithm's logic against the golden project first, then port proven
logic to C++ later, rather than debug the algorithm and the language
translation at the same time. That decision paid for itself directly:
several of the bugs below would have been much slower to find and fix
in C++.

What exists, under `app/engine/`:
- `column_grid.py` — Ch8.4's column grid algorithm, transcribed from
  its pseudocode almost line-for-line.
- `room_layout.py` — a genuine algorithm design (Ch8.5 gives tables,
  not pseudocode): a real rectangle-splitting/shelf-packing approach,
  not atomic one-room-per-bay. See below for why that mattered.
- `foundation.py` — Ch8.6.2's footing sizing formula, verified against
  a hand-computed check, not just against itself.
- `staircase.py` — Ch8.7.1's staircase design, including the NBC
  riser/tread/headroom rules and the odd-step-count Vastu preference.
- `slab_beam.py` — Ch8.8's slab and beam sizing tables, converted to
  formulas.
- `validation.py` — actually RUNS Phase 1's `VALIDATION_RULES`
  metadata against real computed numbers, producing HALT/WARN/PASS
  verdicts. Deterministic Python, not an LLM call — same standing
  principle as everywhere else in this build.
- `svg_generator.py` — real SVG for the 4 core drawings (SITE, FP_GF,
  FP_FF, FOUND), scaled correctly, not just schematic.
- `pipeline.py` — orchestrates all of the above into one call.

New endpoints: `POST /projects/{id}/generate` (only runs against a
CONFIRMED project — Phase 5's lock mechanism is what makes that safe)
and `GET /projects/{id}/drawings/{code}` (serves the raw SVG).

**Honestly-scoped, not silently under-built:**
- Zone classification (NE/SW/SE...) assumes a fixed plot orientation —
  doesn't yet rotate based on `plot.road_facing_direction`.
- Adjacency (Ch8.5.3) is zone-preference-greedy, not a real
  constraint-satisfaction solver.
- Foundation and beam sizing compute one representative interior span,
  not every individual column/beam — the drawings show that
  representative size, with a note, not fabricated per-column
  precision.
- IS13920_COLUMN's steel-ratio check isn't implemented — reinforcement
  detailing (Ch8's Step 9) is out of scope for this build.
- IS 962 line-weight classes are simplified to two weights, not four;
  no DXF export.

**Seven real bugs caught, three of them significant:**
1. Room layout's first version assigned one room per structural bay
   atomically — on the golden project's 6-bay grid against 11 rooms,
   5 rooms were left permanently unplaced. Rebuilt as a real
   rectangle-splitting algorithm; verified afterward that no two
   placed rooms overlap, a correctness property the first version
   couldn't even have been checked against meaningfully.
2. One of Ch8.8.1's four worked slab-thickness examples doesn't match
   its own stated rounding rule (141mm → the table says 150mm; a
   consistent nearest-5mm rule the other three examples all match
   exactly gives 145mm). Kept the consistent rule, documented the
   discrepancy — same class of issue as the sqft/sqm slip caught in
   Phase 4.
3. **The serious one:** IS13920_BEAM's ductile L/d check had the
   comparison backwards. IS 13920 Cl.6.1.1(d) requires beam depth not
   exceed span/4 (i.e. L/d ≥ 4, a MINIMUM — guarding against deep-beam
   behavior); the check was written as `L/d > 4 → violation`, which is
   the opposite condition. Every normally-proportioned beam has
   L/d around 12 — the bug would have HALTed generation on every
   single seismic-zone project, always, including the golden project
   itself, which is exactly how it was caught. Fixed, and the
   Phase 1 constant it came from was renamed
   (`DUCTILE_BEAM_MAX_LD_RATIO` → `DUCTILE_BEAM_MIN_LD_RATIO`) so the
   name itself states the correct direction instead of implying the
   wrong one.
4. A test for "fewer bays than rooms" used a plot too small in total
   *area* to ever fit those rooms regardless of splitting — the test's
   premise was wrong, not the code; fixed the test to isolate what it
   was actually meant to verify.
5-7. Three smaller integration-level fixes surfaced only once the full
   pipeline ran together (stray unused import after the Phase 1
   rename, a dead line in a test, minor test-fixture adjustments) —
   listed for completeness, not because any were significant on their
   own.

176 tests total, all passing, including a full confirm → generate →
fetch-drawing flow run through the real HTTP API.

### Running Phase 6 yourself

```bash
cd backend
python -m alembic upgrade head
python -m scripts.seed_ahmedabad
python -m pytest tests/ -v   # 176 tests, all passing

python -m uvicorn app.main:app --reload
# create a project, fill its UPP (or seed the golden project directly),
# POST /projects/{id}/confirm, then POST /projects/{id}/generate,
# then GET /projects/{id}/drawings/SITE (or FP_GF, FP_FF, FOUND) —
# returns real, correctly-scaled SVG.
```

## What's next

Track A's core 4 drawings are the actual proof-of-concept centerpiece
of this whole build — everything before this phase existed to feed
correct data into this one. From here, the build plan's remaining
scope (Track B report generation, the remaining 14 drawings, C++
porting per Section 3.2, Ollama live-testing per Section 11) is
genuinely optional polish on top of a working core, not a blocker to
having something real to demo.

## Step 9 — Structural BOQ + drawing viewer frontend: done, verified in a real browser

Two things came together in this step, both real and both tested end
to end.

### Structural BOQ (`app/engine/boq.py`)

Item codes, IS 1200 references, and quantity FORMULAS are transcribed
exactly from Ch8.8's table (rows 400-415). Unit RATES are not — Ch8
expects those from `CountryStandards.standards_boq_rates`, a 200+ row
table meant to be seeded from Gujarat's Schedule of Rates plus market
scraping. Consistent with the locked "no scraping" decision (build
plan Section 3.4), `scripts/seed_boq_rates.py` instead seeds ~15 hand-
picked, clearly-labeled **illustrative** Ahmedabad rates — good enough
to prove the calculation pipeline works, explicitly not verified
current market figures. That distinction is stated in the seed
script's own docstring and echoed in the frontend's BOQ footer, not
just buried in a comment.

Sanity-checked against the golden project: total structural estimate
comes to ~₹17.6 lakh against a ₹45 lakh total budget — about 39%,
right in the realistic 25-55% band Indian residential structural cost
typically falls in relative to total construction cost. That's not a
coincidence the formulas happened to produce; it's the kind of
plausibility check worth running on any estimate before trusting it.

New DB table `boq_rates` (city, item_code, rate) — migration
hand-corrected to strip a spurious change autogenerate proposed for
`projects.budget_inr` (a false positive from Postgres reporting the
generated column's type as NUMERIC vs the model's Float — applying it
as written would have silently stripped the column's `GENERATED
ALWAYS AS` expression via a plain `alter_column`, quietly re-breaking
the exact bug fixed in Phase 5). Caught by reading the generated
migration before running it, not by a failing test.

### Frontend (`frontend/index.html`)

A single static HTML file, no build step, no framework — deliberately,
for a college-capstone-scale project this is faster to get working and
easier to explain than scaffolding a React app for what's currently
three screens' worth of functionality. Real fetch() calls against the
actual API, nothing mocked or hard-coded, including a genuine chat
interface that drives Phase 3/4's real conversation engine (not just a
shortcut to pre-filled data).

Design: drawn from the actual subject matter (blueprints, drafting
paper, site markup) rather than a generic dashboard look — a blueprint-
grid backdrop behind the drawing viewer, drawing-sheet-style tabs, and
UI chrome that echoes the SVGs' own title-block styling. Full reasoning
in the design-plan note kept alongside this build's process.

**Verified in an actual headless Chromium browser (Playwright), not
just read as HTML** — both the demo-data shortcut and, separately, the
real conversation flow (typed messages triggering real extraction and
real question progression) were driven through the live page against
the live API, with screenshots taken at each step and console errors
checked. Confirmed working: project creation, chat-driven Q&A,
demo-data seeding, confirmation, generation, all 4 drawings rendering
correctly inline, and the full 16-row BOQ table with a correctly
computed total.

A dev-only convenience endpoint, `POST /projects/{id}/dev-seed-golden`,
was added specifically to make the frontend demoable without sitting
through ~100 real conversation turns every time — clearly marked in
its own docstring as not part of the real product flow, and something
to remove outright (not access-control) if this project ever moves
past the college-capstone stage.

### Running Step 9 yourself

```bash
cd backend
python -m alembic upgrade head
python -m scripts.seed_ahmedabad
python -m scripts.seed_boq_rates
python -m pytest tests/ -v          # 184 tests, all passing
python -m uvicorn app.main:app --reload --port 8000

# in another terminal, serve the frontend:
cd ../frontend
python -m http.server 8080
# open http://localhost:8080/index.html
```

## What's next

The build plan's remaining scope — Track B report generation, the
other 14 drawings, C++ porting, live Ollama verification on your
machine — is genuine polish on top of a now-demoable core: a person
can sit down at that page, have a real conversation, and watch real
structural drawings and a real cost estimate come out the other end.

## Track B report generation — done, four real bugs caught, verified in a real browser

The AI Design Summary Report, the piece meant to make the drawings
make sense to someone who isn't an engineer. Two things had to be
built for real before this could work at all.

### The Smart Advisory Layer actually got built

The original source chapter for this (Ch.14) was lost before this
project started — Section 5 of the build plan sketched a 6-rule
reconstruction from context, but nothing was ever actually
implemented. It sat as a design note until Track B's S6 needed it for
real. `app/advisory_rules.py` is that reconstruction, now real code:
6 rules (AC conduit, EV charging, roof waterproofing, mandatory
rainwater harvesting above 200sqm, exterior finish durability, solar
provision), each a deterministic Python condition against the UPP —
same "the LLM narrates, code decides" principle as every other rule
system in this build. 5 of 6 fire for the golden project.

### The report itself (`app/track_b_report.py`)

S1-S4 prompts are transcribed from Ch10.3 for real Ollama use later;
with no live Ollama in this sandbox, the fallback templates that
actually ran here are built directly from Ch10's own sample-output
text for those sections, not invented copy. S5-S8 are static templates
per Ch10.7's own F2 scope table — not a fallback, the documented real
scope regardless of Ollama availability.

**Four real bugs, two of them meaningful:**
1. **The golden project fixture has never had a `family` section, at
   all, since Phase 0.** S1 said "your family of 1" instead of 4 —
   nothing before Track B had ever actually read `family.total_occupants`
   from this specific fixture; every earlier phase's family-related
   tests built their own synthetic UPP dicts instead. Fixed by
   completing the fixture properly (matching Q3/Q4's real field paths),
   not by patching around the gap.
2. S1's location line defaulted a missing `locality` field to the city
   name, producing "your family of 4 in Ahmedabad, Ahmedabad."
3. S3 described a stilt-parking ground floor as "Downstairs you have
   staircase" — technically accurate (the only "room" there is the
   staircase) but missing the actual point of that floor. Rewrote to
   describe the parking explicitly when that's what's really going on.
4. A missing decorator during a router edit briefly broke the
   `/drawings/{code}` route — caught by re-reading the file before
   testing, not by a failing test (worth being honest that not every
   catch in this build came from the test suite).

**Verified in an actual browser, not just by reading the HTML:**
added a Report panel to the frontend and drove the full flow again
through Playwright — new project, load demo data, confirm, generate,
scroll to the report, and read it. All 8 sections rendered correctly,
with the corrected family count and no console errors.

203 tests total, all passing.

### Running this yourself

```bash
cd backend
python -m alembic upgrade head
python -m scripts.seed_ahmedabad
python -m scripts.seed_boq_rates
python -m pytest tests/ -v              # 203 tests, all passing
python -m uvicorn app.main:app --reload --port 8000
# frontend: cd ../frontend && python -m http.server 8080
# open http://localhost:8080/index.html, generate, scroll down
```

## PDF export — done, one real layout bug caught by actually looking at the output

Ch10's own F2 scope calls for "PDF via WeasyPrint. Cover page with
thumbnails." — this closes that out.

`app/report_pdf.py` builds one HTML document (cover page + all 8
report sections + BOQ table) and renders it with WeasyPrint. The cover
page's drawing thumbnails are the actual generated SVGs from Phase 6,
embedded and scaled via CSS — not placeholder images; WeasyPrint
renders inline SVG natively.

**One real bug, caught by rendering the PDF to images and looking at
it, not by checking byte output:** the first version produced a
7-page PDF where page 2 was almost entirely blank — the cover page's
disclaimer text overflowed past the bottom of page 1 because the
spacing around the title, project info, and 4 thumbnails didn't
actually fit one A4 page. `assert pdf_bytes[:4] == b"%PDF"` would
never have caught this; only rendering it with `pdftoppm` and reading
the images did. Fixed by tightening the cover's CSS until everything
— including the disclaimer — fits on page 1, verified by page count
dropping from 7 to the expected 6.

New endpoint: `GET /projects/{id}/report/pdf`, returned as a real
`attachment` download. New frontend button: **Download PDF Report**,
verified by an actual Playwright click-and-download in a real browser
— not assumed from the code — confirming a genuine PDF lands on disk
starting with the right magic bytes.

**System dependency worth flagging:** WeasyPrint needs Pango/Cairo
system libraries (`libpango-1.0-0`, `libcairo2`, etc.) beyond what
`pip install` provides. They were already present in this build
sandbox; on a fresh machine you may need
`apt-get install libpango-1.0-0 libpangocairo-1.0-0 libcairo2` first.

208 tests total, all passing.

### Running this yourself

```bash
cd backend
pip install -r requirements.txt   # now includes weasyprint
python -m alembic upgrade head
python -m scripts.seed_ahmedabad
python -m scripts.seed_boq_rates
python -m pytest tests/ -v        # 208 tests, all passing
python -m uvicorn app.main:app --reload --port 8000
# frontend: cd ../frontend && python -m http.server 8080
# generate a project, scroll to the report, click "Download PDF Report"
```

## C++ port — column grid, room layout, foundation, and slab/beam sizing done and cross-validated

Per the build plan (Section 3.2): the Python pipeline was proven first,
now the C++ port covers four of six modules — see `engine/README.md`
for full detail. Scope is stated plainly there and here: four modules
done, two remain in Python.

**What's real:** `engine/src/column_grid.cpp`, `engine/src/room_layout.cpp`,
`engine/src/foundation.cpp`, and `engine/src/slab_beam.cpp` are full
ports of the corresponding Python modules, all wired into the exact
JSON-file bridge contract from Ch19C (`archai_engine --input ...
--output-dir ...`, reading `upp_input.json`, writing
`output_manifest.json`). Room layout's input contract is intentionally
simpler than the full Python pipeline's — the input JSON supplies each
floor's room list directly rather than deriving it from parking type
and room-count fields. Foundation sizing takes `sbc_kpa` and
`provision_extra_floor` from the input JSON, defaulting exactly the
way Python's pipeline does when omitted. Slab/beam sizing depends on
four constants and one function from Phase 1's `structural_constants.py`
(not yet ported as its own module) — declared directly in
`slab_beam.hpp` with exact transcribed values, same pattern as
foundation's `FOOTING_MIN_DEPTH_M`. Built with CMake, tested with
GoogleTest (32 tests, mirroring all four Python test suites
case-for-case), and cross-validated from the Python side by invoking
the actual compiled binary via `subprocess` — not linked against
directly — exactly as FastAPI's real bridge would.

**Four real cross-language findings, not all of them bugs — two are
worth including precisely because they weren't:**

1. Python's `round()` is banker's rounding (round-half-to-even);
   C++'s `std::round()` rounds half-away-from-zero. The column grid
   algorithm's bay-count calculation lands exactly on a `.5` tie for
   entirely ordinary plot dimensions — a naive port would have
   silently produced a different column grid than the proven Python
   version for such plots, with no error raised anywhere. A
   Python-compatible `python_round()` was written instead, verified
   on the exact tie case (`11.25 / 4.5 = 2.5`) against both the
   isolated C++ unit tests and the real compiled binary.
2. Python's room-layout algorithm removes a chosen rectangle from its
   candidate list by object identity (`list.remove()`, which happens
   to work because the object reference is unambiguous in practice).
   C++ has no equivalent without defining risky value-equality on the
   rectangle type. The port tracks the candidate's index instead —
   confirmed to produce identical output to Python across the golden
   project's full 11-room floor, including which rectangles get split
   and where the leftover pieces land.
3. Foundation sizing uses only `math.ceil()`/`std::ceil()` for
   rounding, which behaves identically in both languages — no
   banker's-rounding-style trap. Cross-validated anyway rather than
   assumed safe because it looked simple; the golden project's footing
   came out identical to the last decimal (`size_m=2.15`,
   `depth_m=0.9`, `load_kn=603.28125`).
4. Slab/beam sizing is the same "no semantic gap" story as foundation
   — `ceil()`-based rounding throughout — but with a real scope
   decision to make: this module reaches into Phase 1's constants
   module for the ductile-detailing overlay, which isn't ported yet.
   Declared the four needed values and one function directly in
   `slab_beam.hpp` rather than blocking this port on porting a whole
   separate module first. Cross-validated end to end on the golden
   project's interior span — slab thickness, beam depth/width,
   ductile flag, and the beam's `ld_ratio` all matched Python to full
   float precision (`11.904761904761905`, not a rounded approximation).

223 Python tests total (including the 15 cross-language bridge tests
above), plus 32 native C++ tests run separately via `./archai_tests` —
255 tests across both languages.

### Building and testing the C++ port

```bash
cd engine
mkdir -p build && cd build
cmake .. -DCMAKE_BUILD_TYPE=Release && cmake --build . -j4
./archai_tests                              # 32 C++ tests

cd ../../backend
python -m pytest tests/test_cpp_engine_bridge.py -v   # 15 cross-language tests
```

### What's next for the port

Staircase design (Ch8.7.1) is the natural next module — small,
self-contained, and independent of the other four already ported, a
reasonable pace-setter before IS-code validation, which depends on
outputs from column grid, foundation, and slab/beam together. SVG
generation and BOQ stay in Python until ported, same pattern
throughout.
