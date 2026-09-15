"""
Phase 5 — the 9 Ollama pre-lock sanity check rules, transcribed
exactly from Ch6A.7. Per Ch6A.10's own F2 note, these run as plain
Python functions against the UPP dict, not as Ollama calls — the same
"deterministic code decides validity, the LLM only narrates" principle
already applied to conflict detection (Phase 3) and structural
IS-code enforcement (Phase 1). No new architectural decision here,
just the pattern holding.

Rules that fire do NOT block the confirmation form — per Ch6A.7, the
user must acknowledge each flagged item (or edit the value) before the
CONFIRM PROJECT button is enabled. See confirmation_form.py for how
acknowledgement is tracked.

city and seismic_zone/fsi are looked up from CountryStandards (Phase
1) rather than the UPP directly, matching the same special-case noted
in field_lock_rules.py — these are system-derived, not user-entered.
"""
from dataclasses import dataclass
from typing import Optional

from app.question_bank import get_dotted


@dataclass(frozen=True)
class SanityFlag:
    rule_code: str
    message: str
    severity: str = "REVIEW"  # every rule here is acknowledge-not-block, per Ch6A.7


def _get(upp: dict, path: str):
    return get_dotted(upp, path)


def check_plot_area_too_small(upp: dict) -> Optional[SanityFlag]:
    area = _get(upp, "plot.area_sqm")
    if area is not None and area < 20:
        return SanityFlag("SAN_PLOT_001",
            f"Your plot area is {area} sqm — that's smaller than a single parking space. "
            f"Did you mean {area * 100} sqm, or enter dimensions in a different unit?")
    return None


def check_plot_area_too_large(upp: dict) -> Optional[SanityFlag]:
    area = _get(upp, "plot.area_sqm")
    if area is not None and area > 50000:
        return SanityFlag("SAN_PLOT_002",
            f"Your plot area is {area} sqm — larger than 5 football fields. "
            f"Please confirm this is correct before proceeding.")
    return None


def check_floor_count_vs_fsi(upp: dict, fsi_allowed: float, city: str) -> Optional[SanityFlag]:
    """Requires fsi_allowed from CountryStandards — not derivable from
    the UPP alone, hence the extra parameter (see confirmation_form.py
    for how this gets called)."""
    floors = _get(upp, "building.floor_count")
    area = _get(upp, "plot.area_sqm")
    if floors is None or area is None or fsi_allowed is None:
        return None
    # Ch6A's trigger: floors x area x coverage > fsi_allowed x area x 1.3
    # Coverage is assumed 1.0 per floor here (a simplification — actual
    # coverage-per-floor is a Track A concern, not available pre-lock).
    if floors * area > fsi_allowed * area * 1.3:
        return SanityFlag("SAN_PLOT_003",
            f"Your {floors}-floor plan would exceed the FSI limit for {city} by more than 30%. "
            f"The layout algorithm will apply FSI limits automatically — but please confirm "
            f"your intended floor count.")
    return None


def check_budget_vs_built_up_area(upp: dict) -> Optional[SanityFlag]:
    """Ch6A's own trigger references built_up_sqm, which (per the
    field_lock_rules.py gap note) doesn't exist as a UPP field in this
    build — it's a Track A output. Approximated here using plot area
    x floor count, which is the best pre-Track-A estimate available;
    flagged as an approximation, not Ch6A's literal field."""
    budget = _get(upp, "project.budget_inr")
    area = _get(upp, "plot.area_sqm")
    floors = _get(upp, "building.floor_count")
    if budget is None or area is None or floors is None or area == 0:
        return None
    approx_built_up_sqm = area * floors
    per_sqm = budget / approx_built_up_sqm
    per_sqft = per_sqm * 0.0929  # INR per sqft, for the user-facing message
    if per_sqft < 800:
        return SanityFlag("SAN_BUILD_001",
            f"Your budget of Rs. {budget:,.0f} works out to roughly Rs. {per_sqft:.0f}/sqft "
            f"(estimated). Ahmedabad construction costs start at Rs. 1,800/sqft. "
            f"Please confirm your budget or adjust your floor count.")
    return None


def check_bhk_vs_floor_count(upp: dict) -> Optional[SanityFlag]:
    bhk = _get(upp, "rooms.bedroom_count")
    floors = _get(upp, "building.floor_count")
    if bhk is None or floors is None or floors == 0:
        return None
    if bhk > floors * 4:
        per_floor = round(bhk / floors, 1)
        return SanityFlag("SAN_BUILD_002",
            f"You've specified {bhk} BHK across {floors} floors. That's {per_floor} bedrooms "
            f"per floor which is unusually dense. Please confirm.")
    return None


def check_bathroom_vs_bedroom_ratio(upp: dict) -> Optional[SanityFlag]:
    bathrooms = _get(upp, "rooms.bathroom_count")
    bedrooms = _get(upp, "rooms.bedroom_count")
    if bathrooms is None or bedrooms is None:
        return None
    if bathrooms > bedrooms * 2 + 1:
        return SanityFlag("SAN_ROOM_001",
            f"You have {bathrooms} bathrooms for {bedrooms} bedrooms. That's a high ratio — "
            f"please confirm, or we can adjust bathroom count now.")
    return None


def check_no_bathroom(upp: dict) -> Optional[SanityFlag]:
    bathrooms = _get(upp, "rooms.bathroom_count")
    if bathrooms == 0:
        return SanityFlag("SAN_ROOM_002",
            "No bathrooms are specified. This is likely an error — please add at least one.")
    return None


def check_too_many_kitchens(upp: dict) -> Optional[SanityFlag]:
    """Ch6A's trigger references a kitchen COUNT field; this build only
    has rooms.kitchen.layout_type (no count), since Q36 never asked
    for a number. Approximated as always-1-kitchen (can't fire) until
    a kitchen count field actually exists in the question bank — noted
    as a gap rather than fabricating a comparison against data that
    was never collected."""
    return None


def check_seismic_soft_soil_high_rise(upp: dict, seismic_zone: str) -> Optional[SanityFlag]:
    """seismic_zone comes from CountryStandards, not the UPP — see
    module docstring."""
    soil_type = _get(upp, "plot.soil_type")
    floors = _get(upp, "building.floor_count")
    if soil_type is None or floors is None or seismic_zone is None:
        return None
    if seismic_zone in ("IV", "V") and soil_type == "soft" and floors >= 3:
        return SanityFlag("SAN_SOIL_001",
            f"CRITICAL: Soft soil in Seismic Zone {seismic_zone} with {floors} floors is a "
            f"high-risk combination. ArchAI will apply IS 13920 ductile detailing and may "
            f"recommend pile foundations. Please confirm you have conducted a soil test — "
            f"SBC assumption will be conservative.")
    return None


def run_all_sanity_checks(upp: dict, fsi_allowed: Optional[float] = None,
                           city: Optional[str] = None,
                           seismic_zone: Optional[str] = None) -> list[SanityFlag]:
    """Runs every rule, returns only the ones that fired. fsi_allowed,
    city, and seismic_zone come from CountryStandards — pass None for
    any of them if unavailable (e.g. in a unit test) and the rules
    that need them simply won't fire, same as any other missing-data
    case in this module."""
    flags = []
    for flag in (
        check_plot_area_too_small(upp),
        check_plot_area_too_large(upp),
        check_floor_count_vs_fsi(upp, fsi_allowed, city) if fsi_allowed and city else None,
        check_budget_vs_built_up_area(upp),
        check_bhk_vs_floor_count(upp),
        check_bathroom_vs_bedroom_ratio(upp),
        check_no_bathroom(upp),
        check_too_many_kitchens(upp),
        check_seismic_soft_soil_high_rise(upp, seismic_zone) if seismic_zone else None,
    ):
        if flag is not None:
            flags.append(flag)
    return flags
