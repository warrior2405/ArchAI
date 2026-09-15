"""
The Smart Advisory Layer — Ch.14 in the original source document set,
which was never actually included in what was uploaded (see the build
plan's Section 2.3/2.5 discussion). This is the reconstruction
sketched there, now actually implemented as code — until this module
existed, Track B's S6 section had nothing real to draw from.

Same standing principle as conflict detection (Phase 3), sanity checks
(Phase 5), and IS-code validation (Phase 6): a deterministic Python
condition decides whether an advisory applies. Ollama's only job
(track_b_report.py) is turning the advisories that already fired into
warm prose — it never decides which ones apply.

Sized to exactly what Track B's S6 needs for the golden project, per
the build plan's own scoping note — not a general-purpose rule engine.
"""
from dataclasses import dataclass
from typing import Optional, Callable

from app.question_bank import get_dotted


@dataclass(frozen=True)
class Advisory:
    rule_code: str
    domain: str
    priority: int  # 3-5, per Ch10's S6 scope ("priority 3-5 advisories")
    title: str
    body_template: str  # may contain {cost_now} / {cost_later} placeholders
    cost_now_inr: Optional[int] = None
    cost_later_min_inr: Optional[int] = None
    cost_later_max_inr: Optional[int] = None

    def render_body(self) -> str:
        return self.body_template.format(
            cost_now=self.cost_now_inr,
            cost_later_min=self.cost_later_min_inr,
            cost_later_max=self.cost_later_max_inr,
        )


@dataclass(frozen=True)
class AdvisoryRule:
    advisory: Advisory
    condition: Callable[[dict], bool]


def _bedroom_count(upp: dict) -> int:
    return get_dotted(upp, "rooms.bedroom_count") or 0


RULES: list[AdvisoryRule] = [
    AdvisoryRule(
        Advisory(
            "ADV_ELEC_001", "electrical", 4, "AC conduit provisioning",
            "Every bedroom should have an AC conduit sleeve laid through the external "
            "wall before plastering. Doing it now costs about Rs. {cost_now} per room. "
            "Adding it later means cutting and patching a plastered wall, which runs "
            "Rs. {cost_later_min}-{cost_later_max} per room and leaves visible repair marks.",
            cost_now_inr=700, cost_later_min_inr=3500, cost_later_max_inr=5000,
        ),
        condition=lambda upp: _bedroom_count(upp) > 0,  # always relevant if there are bedrooms
    ),
    AdvisoryRule(
        Advisory(
            "ADV_ELEC_002", "electrical", 4, "EV charging provision",
            "Pre-laying a 32-amp conduit from the electrical board to the parking area "
            "costs about Rs. {cost_now} now. An EV charging point retrofitted after the "
            "floor is poured costs Rs. {cost_later_min}-{cost_later_max} and involves "
            "cutting finished concrete.",
            cost_now_inr=800, cost_later_min_inr=6000, cost_later_max_inr=12000,
        ),
        condition=lambda upp: not get_dotted(upp, "parking.has_ev_charging"),
    ),
    AdvisoryRule(
        Advisory(
            "ADV_WATERPROOF_001", "waterproofing", 3, "Roof waterproofing",
            "Your roof slab should be waterproofed with a standard membrane or "
            "brick-bat coba treatment before the terrace is finished — this is "
            "standard practice (IS 1200 Part 5) and isn't optional in Ahmedabad's "
            "monsoon climate.",
        ),
        condition=lambda upp: True,  # always applies — every project has a roof
    ),
    AdvisoryRule(
        Advisory(
            "ADV_LEGAL_001", "legal", 5, "Rainwater harvesting — mandatory",
            "Your plot is over 200 sqm, which makes rainwater harvesting legally "
            "mandatory under Gujarat regulations — not optional, regardless of "
            "preference. This needs to be included in your approval drawings.",
        ),
        condition=lambda upp: (get_dotted(upp, "plot.area_sqm") or 0) > 200,
    ),
    AdvisoryRule(
        Advisory(
            "ADV_LOW_MAIN_001", "materials", 3, "Exterior finish in Ahmedabad's climate",
            "Textured exterior paint finishes are prone to algae staining in "
            "Ahmedabad's hot, dusty climate without regular maintenance — a smoother "
            "finish or a higher-grade exterior paint will hold up with less upkeep.",
        ),
        condition=lambda upp: get_dotted(upp, "exterior.finish_preference") == "textured_paint",
    ),
    AdvisoryRule(
        Advisory(
            "ADV_SOLAR_001", "electrical", 4, "Solar provision",
            "A 25mm empty conduit from the roof to the meter room takes about 20 "
            "minutes to lay and costs roughly Rs. {cost_now}. Ahmedabad gets over 300 "
            "sunny days a year, and solar panels typically pay back in 5-7 years — "
            "when you're ready, the conduit is already in place.",
            cost_now_inr=400,
        ),
        condition=lambda upp: (get_dotted(upp, "mep.solar_provision") or "none") == "none",
    ),
]


def get_applicable_advisories(upp: dict) -> list[Advisory]:
    """Returns every advisory whose condition fires, ordered by
    priority (highest first) — matches Ch10 S6's own stated grouping
    order (Electrical > Waterproofing > Future-proofing > Legal), which
    this priority ordering reproduces without hand-coding a second
    ordering scheme."""
    applicable = [r.advisory for r in RULES if r.condition(upp)]
    return sorted(applicable, key=lambda a: -a.priority)
