# ArchAI — College Capstone Build Plan (v2, Final)

*Consolidated re-document, per decision 2.4. This supersedes the original 29 source documents wherever they conflict with what's decided below. It does not replace those documents' detail — it replaces their authority. Where a source chapter is still the right level of algorithmic detail (e.g. Ch8's column-grid rules), it stays the reference; this document is the layer that says what's in scope, in what order, and why.*

**Status: locked.** Every open contradiction and design question from the initial review has a decision against it (Sections 2–8). Three small items remain genuinely open (Section 11) — none of them block starting Phase 0.

---

## 1. Locked scope

**This is a B.Tech final-year capstone project. Nothing else, yet.**

Registered platform, legal entity, GTM, investor material, affiliate revenue, multi-city expansion — none of it is worked on until the project is (a) approved by the college and (b) accepted by the startup cell. Until both are true, every decision in this plan optimizes for one outcome: a working, honest, well-demonstrated system for **one city (Ahmedabad)**, evaluated by a college panel.

This single sentence governs every trade-off below. When in doubt, the answer is "what gets the demo working correctly," not "what a commercial version would eventually need."

---

## 2. Resolved contradictions — final decisions

| # | Issue | Decision |
|---|---|---|
| 2.1 | SQLite vs. PostgreSQL for the demo | **PostgreSQL**, from the first migration. No SQLite anywhere in this build. The JSONB/GIN design the UPP depends on doesn't exist in SQLite, and Ch19's actual setup commands already assume Postgres — the SQLite mentions elsewhere were stale draft leftovers. |
| 2.2 | Live Hindi/Gujarati extraction in the demo | Toggle the language UI live (low-risk). Demonstrate Hindi *extraction* using a phrase that has been tested and verified beforehand — not improvised live. English extraction gets the reliability investment; Hindi gets one rehearsed, dependable beat. |
| 2.3 | Chapter 14 (Smart Advisory Layer) missing | **Confirmed lost — being designed fresh.** Reconstruction in Section 5 below. |
| 2.4 | F2 conflict-rule count mismatch (Ch5D says 4, Ch41 says 3) | Resolved — Ch5D's list is the source of truth: `CONF_NUM_001, CONF_NUM_002, CONF_BUD_001, CONF_CAP_001`. Four rules, hardcoded Python, no Ollama involved in conflict detection for this build. |

---

## 3. Resolved "unclear ideas" — final decisions

| # | Issue | Decision |
|---|---|---|
| 3.1 | Overclaiming IS-code "compliance" language | **Not a concern at college-capstone level.** The engine can describe itself as applying IS 456/1904/13920-*informed* rules without hedging every mention. The caveat becomes mandatory the moment this stops being a college project and starts being shown to anyone outside an academic context as a usable product — i.e., the day the startup-cell/registered-platform track (Section 1) actually opens up. Flag this now so it isn't forgotten later: **before any industrial-facing use, every "IS-code enforcement" claim in code comments, UI copy, and any pitch material gets the honest caveat attached.** For now, write clearly and accurately for a technical evaluator; don't over-hedge.
| 3.2 | C++ vs. Python for the structural engine | **C++**, final. Reason accepted: strong structural typing suits a system with this many interlocking numeric constraints better than Python's flexibility would. Build approach: prototype each algorithm's *logic* in pseudocode or a quick Python throwaway first, verify it against the golden project (Section 6), then port the verified logic to C++. This isn't hedging on the language decision — it's separating "is the algorithm right" from "is the C++ right" so you're never debugging both at once. |
| 3.3 | Ollama latency risk | **Latency is acceptable; correctness is not negotiable.** If a call is slow but the extracted field is right, that's fine — optimize later. If a call is fast but wrong, that's not fine at any speed. Every extraction prompt gets validated against the regression set (Section 7) before it's considered "working," regardless of how fast it responds. |
| 3.4 | Research Study Map's scraping plan | **No scraping, anywhere, ever, in this project.** Replaced entirely by direct outreach: ArchAI (you) emails suppliers (Asian Paints, Kajaria, Jaquar, Hindware, etc.) requesting their published catalog PDFs or price sheets. Whatever comes back is parsed with the same PDF-table tooling the Research Study Map already specifies (`tabula-py`, `PyMuPDF`) — that tooling survives, only its *source* changes, from scraped HTML to received PDFs. For the demo, this is a small, hand-curated seed set (a few dozen items, not thousands) — matches the "Ahmedabad-only, small-and-real" philosophy already governing everything else. |
| 3.5 | Overlapping question-bank documents (6-layer scripted versions) | **Confirmed set aside.** Build against `Ch5_Question_Bank` (plain question table) only. The 8 `QB_Block` documents and the emotional-tone/multilingual scripting they contain are not touched until the core conversation loop works end-to-end in plain English. |

---

## 4. Legal approach (resolved)

**College phase:** plain disclaimer boilerplate, adapted directly from Ch42's existing language:

> *"ArchAI generates drawings and specifications based on the information provided by the user. ArchAI is not a licensed architectural firm and its output is not a substitute for drawings prepared, reviewed, and stamped by a licensed architect or structural engineer. This is an academic project and is not intended for construction use."*

That last sentence is new — it's the one addition this project needs beyond Ch42's original wording, precisely because Ch42 was written assuming commercial launch. Put it on the confirmation form, the report cover page, and the drawing title blocks.

**If/when the startup-cell track opens up:** a **single retained structural-engineering consultant**, engaged per-review, not hired as staff or a team. This activates the "Expert Review add-on" pattern that's already designed in Ch42 — you're not inventing a new relationship, just turning on one that was already specified for exactly this purpose. No civil engineering team gets hired at any point in the plan this document covers.

---

## 5. Chapter 14 reconstruction — Smart Advisory Layer (draft)

The original chapter is lost. This is a fresh design, built from the pattern visible everywhere the advisory layer is *referenced* elsewhere (Ch5D's EV/solar examples, Ch10's Section S6 sample paragraph, Ch16's admin-panel screen). It is sized to exactly what this build needs — not a general-purpose rule engine.

### 5.1 Rule schema

```
AdvisoryRule {
  rule_code:        string      // e.g. 'ADV_ELEC_001'
  domain:           enum        // electrical | waterproofing | legal | materials | structural
  priority:         int (1-5)   // 5 = always show, 1 = only in full report appendix
  trigger:          Python expression evaluated against UPP dict
  message_en:       string      // template with {upp.field} placeholders
  cost_now_inr:     int | null  // cost if acted on now
  cost_later_inr:   int | null  // cost if deferred / retrofitted
}
```

This mirrors the `conflict_rules` schema from Ch5D deliberately — same shape, same evaluation pattern (Python dict expression, no Ollama), so it's one consistent mechanism across the whole system rather than two different rule engines to maintain.

### 5.2 The 6 rules this build actually needs

Sized to exactly what Track B's Section S6 ("Things Your Architect Would Tell You") needs to say for the golden project, plus one legal-mandate rule that's referenced elsewhere in the docs as load-bearing:

| Rule code | Domain | Trigger | Example message shape |
|---|---|---|---|
| `ADV_ELEC_001` | Electrical | No AC conduit specified for any bedroom | AC conduit now: ~Rs. 600–800/room. Retrofit later: Rs. 3,500–5,000/room + visible repair. |
| `ADV_ELEC_002` | Electrical | `has_ev_charging = false` | EV conduit now: Rs. 800. Retrofit: Rs. 6,000–12,000 + cutting finished concrete. |
| `ADV_WATERPROOF_001` | Waterproofing | Terrace/roof present (always true for this scope) | Roof waterproofing spec note — standard IS 1200 practice, one paragraph. |
| `ADV_LEGAL_001` | Legal | `plot.area_sqm > 200` (Gujarat) | Rainwater harvesting is legally mandatory above 200 sqm in Gujarat — not optional, flagged regardless of user preference. |
| `ADV_LOW_MAIN_001` | Materials | `exterior.finish_preference = textured_paint` AND climate = hot-dry | Algae/staining risk advisory for textured exterior paint in Ahmedabad's climate. |
| `ADV_SOLAR_001` | Electrical | `mep.solar_provision = none` | Solar conduit now: Rs. 400. Full retrofit later: full re-wiring. Ahmedabad's sun-hours make this a real payback case, not just an upsell line. |

Six rules, all deterministic Python conditions, all directly usable by Track B's report generator and the confirmation form's advisory display. No admin UI to manage them — they live in a Python dict or a small seed table you edit directly, same as everything else in this build.

---

## 6. Golden project fixture

Every phase gets tested against one fixed, hand-authored input from day one: **Raju's 3BHK**, already used as the running example throughout the source documents.

```
Name: Raju
City: Ahmedabad, Satellite
Plot: 12m × 18m, North-facing
Family: 4 (2 adults, 1 child, 1 elderly)
Building: G+1, 3BHK, 2 bathrooms
Budget: Rs. 45 lakh
Vastu: general guidance (not strict)
```

This one fixture does three jobs: it's your regression test as each phase is built, it's your rehearsed demo-day script, and it's the exact Appendix C material the report structure already calls for. Lock these exact values now — don't let them drift between phases.

**Demo-day fallback (elevated from optional to mandatory):** a fully pre-generated run of the golden project, cached and ready to display instantly, with the switch-over from live demo to cached fallback rehearsed in advance. Given the number of live, potentially-slow components in the chain (Ollama, the C++ engine, PDF generation), this is not a nice-to-have.

---

## 7. Extraction regression set

Before any extraction prompt is considered "done," it's checked against a fixed file of ~20 sample messages with their expected UPP output written alongside — covering plot dimensions phrased multiple ways, budget in lakhs/crores, one or two Hindi-mixed examples, and a couple of deliberately ambiguous inputs (to verify the LOW-confidence follow-up path actually fires). This is cheap to build and is the only way "correctness is not negotiable" (3.3) is actually enforced rather than just stated.

---

## 8. Build order — phase 0 through 6

Confirmed mapping, applying the "minimal working core → expand" pattern to every phase, not just Track A:

| Phase | Content | Status |
|---|---|---|
| **0** | DB schema — `projects` (UPP JSONB), `conversation_sessions`, `conversation_messages` on PostgreSQL | Ready to build |
| **1** | Ahmedabad seed data — the ~30–50 hand-entered constants Track A needs (FSI, setbacks, SBC table, IS 456/1904/13920 values, seismic zone), pulled directly from Ch8's own tables. No scraping, no 10-week research phase. | Ready to build |
| **2** | FastAPI skeleton — auth (mock OTP is fine for this scope), guest session handling, `/projects/{id}/messages` core endpoint | **Working session — see 8.1 below** |
| **3** | Conversation state machine, S0–S8, against the plain `Ch5_Question_Bank` only (no scripted tone/multilingual copy yet) | Must-do, core of the whole system |
| **4** | Ollama extraction pipeline — confirmed as the NLP engine for the whole project. Build the 4 most common types first (NUM, MCQ, YES/NO, FREE), validate each against the Section 7 regression set before moving to the next type. | Ready to build, Ollama confirmed |
| **5** | Confirmation Form — static LOCKED/EDITABLE display from UPP, the 9 hardcoded sanity-check rules, CONFIRM button. **Open design question, see 8.2 below.** | Will be in the system; approach to be worked out |
| **6** | Track A engine (C++, per Section 3.2's prototype-then-port approach) → structural BOQ → drawing viewer → Track B report (S1–S4 Ollama-generated, S5–S8 static templates, using the 6 advisory rules from Section 5) | No changes to the original plan — proceed as scoped |

### 8.1 Phase 2 — where I owe you a working session

This is the one phase you flagged as wanting direct help on. When we get there, I'll help design:
- The actual route list (a trimmed version of Ch19A's route table — this build doesn't need `payments.py`, `addons.py`, or `admin.py` at all, so those get dropped from day one rather than stubbed)
- The `MessageRequest`/`UPP` Pydantic schema, scoped down to only the sub-objects phases 3–6 actually populate (skip `interior`, `mep`, `exterior` entirely until Track C/D are ever revisited)
- The guest-session-to-account migration logic, simplified since mock OTP means there's no real account-creation edge case to defend against yet

I'll treat this as a working session, not a written spec — we'll build it together when you're ready to start that phase, since route/schema design benefits from going back and forth rather than me guessing your preferences in a document.

### 8.2 Phase 5 — the open design question

You've said the Confirmation Form will be in the system, but the approach is still unclear — and that's a fair thing to leave open, because the honest tension is: the full lock/three-strike/change-fee system (Ch6A) is designed for a product where changes actually cost something and get requested repeatedly over a project's lifetime. In a single-run college demo, no one will ever trigger a Strike 2. So the real question isn't "build it or don't" — it's **how much of it needs to be functionally real versus convincingly displayed.**

My suggested default, to discuss when we reach this phase rather than decide now: the LOCKED/EDITABLE display and the sanity-check flags should be fully real (they're cheap and they demonstrate real logic to an evaluator). The three-strike change-request *flow* itself can be a convincing static walkthrough — showing what *would* happen — rather than a fully wired system, since building working payment-gated field-unlocking for a feature no demo session will actually exercise twice is effort spent where it won't be seen. We'll settle the exact line when this phase comes up.

---

## 9. Sections 4–6 of the original review — confirmed unchanged

No changes requested to:
- **Tracks set aside** (Track C, Track D, admin panel, payments, notifications, affiliate integration, GTM/legal, multi-city, QB scripting) — all still set aside, no reconsideration.
- **What's protected as-is** (UPP as single source of truth; Ollama extracts/narrates but never enforces hard rules; the lock/change-fee *design*, even if Section 8.2 above adjusts how much of it is live for the demo; the confirmation form's transparency principle).
- **The dependency-ordered minimum build** — stands as originally laid out, now folded into Section 8's phase numbering above.

---

## 10. What's next

Phases 0 and 1 have no open questions and no dependencies on anything else — they're the right place to start writing actual code. When you're ready, we move to Phase 2 as a working session (8.1), and Phase 5's approach (8.2) gets settled once we're close enough to it that the demo's actual shape is clearer.

---

## 11. Open items — genuinely unresolved, but non-blocking

These didn't come from the source documents or from a design conflict — they're practical questions that surfaced once the plan was otherwise complete. None of them change what Phase 0 or Phase 1 look like, so they don't need answers before that work starts. They do need answers before Phase 2, since they'd shape how that session goes.

| Item | Why it matters | When it needs an answer |
|---|---|---|
| **Solo build, or a team?** | Doesn't change the plan's content, but changes pacing and whether Phase 0/1 need to be handoff-ready for someone else vs. just runnable by you. | Before Phase 2 |
| **Repo/folder structure** | Not decided anywhere — source docs or discussion. Likely answer: one repo with `/engine` (C++), `/backend` (FastAPI), `/frontend` (React) as subfolders, for a solo/small-team capstone. Worth confirming, not assuming. | Before Phase 0's first commit |
| **Real latency numbers on your actual dev machine** | Section 3.3 and the demo-fallback plan (Section 6) both currently rely on the source documents' latency estimates, not a measurement. A 30-minute test run of Ollama + the eventual C++ engine on your real hardware turns "latency is acceptable" from an assumption into a known quantity. | Before Phase 4 is considered done |

**Phase 4 split of work, noted explicitly since it changes how "done" is defined for that phase:** the build sandbox this project is being developed in has no network access to Ollama's install/registry domains, so the extraction pipeline (prompts, parsing, confidence handling, the regression-set harness, the fallback path) is built and tested here against mocked model responses shaped exactly like real Ollama output — that verifies the harness is correct, not that the model's actual answers are. **Running it against a real local Ollama instance, and confirming the regression set actually passes against real model output, happens on your machine.** This is the same "measure it for real, don't trust the spec" principle as the latency item above — just split across two environments instead of deferred to one.

---

*This document, together with the original ArchAI Pre-Coding Review, is the full record of what was decided and why. Phase 0 is cleared to start.*
