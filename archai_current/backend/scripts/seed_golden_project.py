"""
Seeds Raju's 3BHK — the golden project fixture referenced throughout
the build plan (Section 6) — as a real project row.

This exists as a standalone script (not just inline test data) because
the build plan calls for reusing this exact fixture three ways:
regression testing every phase against it, the demo-day script, and
Appendix C of the college report. One script, one source of truth for
its values, used by all three.

Values transcribed directly from Ch8's own UPP sample object — the
same source Phase 1's country_standards seed and structural_constants
module were transcribed from. Field PATHS (the dotted UPP keys) are
kept in sync with question_bank.py's real, programmatically-parsed
paths — not Ch8's, since Ch8 predates question_bank.py and used its
own descriptive shorthand. The budget field is the example this
mattered for: see the fix note on Project.budget_inr in models.py for
the bug this exact mismatch caused when it went unnoticed since Phase 0.

Usage:
    python -m scripts.seed_golden_project
"""
from app.database import SessionLocal
from app.models import Project

GOLDEN_PROJECT_UPP = {
    "user": {"name": "Raju", "preferred_language": "english"},
    "family": {
        "total_occupants": 4,
        "age_groups": ["adult", "adult", "child", "elderly"],
        "has_elderly": True,
        "has_differently_abled": False,
        "future_growth_expected": False,
    },
    "plot": {
        "length_m": 12.0,
        "width_m": 18.0,
        "area_sqm": 216.0,
        "shape": "rectangular",
        "road_facing_direction": "north",
        "soil_type": "medium",
        "sbc_kpa": 150,
        "seismic_zone": "III",
        "slope_type": "flat",
        "road_width_m": 7.5,
        "flood_risk": False,
        "plinth_height_mm": 450,
    },
    "building": {
        "floor_count": 2,
        "use_type": "residential",
        "provision_extra_floor": True,
        "ceiling_height_preference": "standard_3m",
        "has_usable_terrace": True,
    },
    "rooms": {
        "bedroom_count": 3,
        "bathroom_count": 2,
        "master_bedroom": {"has_attached_bath": True},
        "kitchen": {"layout_type": "closed", "preferred_orientation": "south_east"},
        "dining": {"combined_with_living": True},
        "has_pooja_room": True,
        "has_study": False,
        "has_utility": True,
        "has_store": True,
    },
    "parking": {"type": "stilt", "car_count": 1},
    "preferences": {
        "vastu_compliance_level": "general",
        "vastu_vs_layout_priority": "case_by_case",
        "auspicious_stair_count": "odd_any",
    },
    "project": {"budget_inr": 4500000, "budget_flexibility": "moderate"},
}


def seed(status: str = "draft") -> Project:
    """Returns the created (or existing) golden project row. Not
    upserted by a natural key like the Ahmedabad seed, since there's
    no reason to prevent multiple golden-project runs existing side by
    side (e.g. one per demo rehearsal) — callers that want a fresh one
    each time should call this, callers that want to reuse a specific
    row should hold onto its id."""
    db = SessionLocal()
    try:
        project = Project(city="Ahmedabad", status=status, upp=GOLDEN_PROJECT_UPP)
        db.add(project)
        db.commit()
        db.refresh(project)
        print(f"Golden project seeded: {project.id}")
        print(f"  plot_area_sqm (generated column) = {project.plot_area_sqm}")
        print(f"  budget_inr (generated column)    = {project.budget_inr}")
        return project
    finally:
        db.close()


if __name__ == "__main__":
    seed()
