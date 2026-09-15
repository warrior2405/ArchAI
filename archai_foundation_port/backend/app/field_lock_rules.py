"""
Phase 5 — field lock rules, transcribed from Ch6A.3's classification
table, mapped onto the REAL UPP field paths already in use by
question_bank.py (cross-checked against the actual dotted paths, not
the descriptive names Ch6A's prose uses — e.g. Ch6A says "City /
location", the real field is `plot.city`).

DESIGN DEVIATION FROM Ch6A.6, stated explicitly: Ch6A's own schema
wraps every locked value as `{value, locked, lock_meta}` directly in
the UPP. That would break every function built in Phases 3-4
(question_answered, get_dotted, set_dotted all assume plain scalar/
dict values, not wrapped ones) — adopting it here would mean rewriting
already-tested, working code for a schema detail, not for a behavior
change. Instead, lock metadata lives in a separate top-level UPP key,
`upp['_lock_meta']`, keyed by field path — the actual data fields stay
exactly as Phases 3-4 left them. This preserves the CONTENT of Ch6A.6
(per-field lock state, change_count, max_changes, impact_tier,
change_fee_inr, change_log) while changing WHERE it's stored, for a
concrete, documented reason.

DESIGN CHOICE: LOCKED fields are an explicit allow-list (below);
anything else that has a value is EDITABLE by default with no fee.
Ch6A's Section 4/5 tables enumerate dozens of specific editable
preferences by hand — the underlying logic is simpler than that
enumeration suggests (only structurally-load-bearing fields get
locked), so treating LOCKED as the exception and EDITABLE as the
default is both correct and avoids hand-listing every preference field
that would need updating every time a new question gets added.

KNOWN GAP: Ch6A lists "Total built-up area (sqm)" as a LOCKED field,
but it isn't a UPP input anywhere in this build — it's a Track A
OUTPUT (computed from floor count x plot coverage), not something
asked of the user. Not included here; it belongs on the confirmation
form once Track A exists to compute it, not before.

SPECIAL CASE: "Seismic zone" is on Ch6A's LOCKED table, but it isn't a
UPP field at all in this build — it's derived from CountryStandards by
city (Phase 1), not asked directly. confirmation_form.py looks it up
separately rather than through this rule table.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class FieldLockRule:
    field_path: str
    display_label: str
    impact_tier: str  # 'HIGH' | 'MED' | 'LOW'
    change_fee_inr: int
    reason: str


# HIGH tier — Rs. 1,999 (except where the table lists a different
# figure for that specific field, transcribed exactly as given).
FIELD_LOCK_RULES: list[FieldLockRule] = [
    FieldLockRule("plot.length_m", "Plot length (metres)", "HIGH", 1999,
                  "Drives column grid, FSI calc, all structural drawings"),
    FieldLockRule("plot.width_m", "Plot width (metres)", "HIGH", 1999,
                  "Same as length — inseparable from plot length"),
    FieldLockRule("plot.shape", "Plot shape", "HIGH", 1999,
                  "Irregular shapes change the entire layout algorithm"),
    # plot.city deliberately NOT listed here — city is a Project-level
    # DB column (Phase 0), not a UPP field in practice. Handled as a
    # special case in confirmation_form.py, same as seismic_zone.
    FieldLockRule("plot.soil_type", "Soil type", "HIGH", 1999,
                  "Foundation type and depth — structural core"),
    FieldLockRule("building.use_type", "Building type", "HIGH", 1999,
                  "Drives live loads, fire code, accessibility, all IS codes"),
    FieldLockRule("building.floor_count", "Number of floors", "HIGH", 1999,
                  "Foundation, column sizing, staircase — entire structural stack"),
    FieldLockRule("building.provision_extra_floor", "Provision for extra floor", "HIGH", 1999,
                  "Foundation is designed for this load — cannot add later"),
    FieldLockRule("rooms.bedroom_count", "Bedroom count", "HIGH", 1999,
                  "Structural walls, door openings — cannot add without redesign"),

    # MED tier
    FieldLockRule("plot.road_facing_direction", "Plot orientation", "MED", 999,
                  "Drives Vastu, solar gain, window placement"),
    FieldLockRule("project.budget_inr", "Budget", "MED", 999,
                  "Drives structural spec tier, material grade, BOQ estimate basis"),
    FieldLockRule("parking.type", "Parking provision", "MED", 999,
                  "Basement / stilt — structural implications"),
    FieldLockRule("rooms.dining.combined_with_living", "Dining room", "MED", 999,
                  "Open-plan beam spans differ from closed dining"),

    # Distinct-fee fields (not cleanly HIGH/MED/LOW-999/1999 — the fee
    # given in Ch6A's own table for these two is different from the
    # standard tier amounts).
    FieldLockRule("rooms.bathroom_count", "Bathroom count", "MED", 1499,
                  "Plumbing risers cast in slab — moving these is major structural work"),
    FieldLockRule("rooms.kitchen.layout_type", "Kitchen layout", "MED", 1499,
                  "Plumbing riser + ventilation shaft positions — slab penetrations"),

    # LOW tier — Rs. 499
    FieldLockRule("rooms.has_utility", "Utility room", "LOW", 499,
                  "Minor structural impact but affects room layout algorithm output"),
    FieldLockRule("rooms.has_store", "Store room", "LOW", 499,
                  "Minor structural impact but affects room layout algorithm output"),
    FieldLockRule("rooms.has_pooja_room", "Pooja room", "LOW", 499,
                  "Small room — wall allocation is structural once placed"),
    FieldLockRule("rooms.has_study", "Study / home office", "LOW", 499,
                  "Same as pooja room — wall allocation is structural once placed"),
]

FIELD_LOCK_RULES_BY_PATH: dict[str, FieldLockRule] = {r.field_path: r for r in FIELD_LOCK_RULES}

MAX_CHANGES = 2  # Strike 1 free, Strike 2 paid, Strike 3 blocked — per field, not per project
