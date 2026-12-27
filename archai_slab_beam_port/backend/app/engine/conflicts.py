"""Conflict rules from Chapter 5D that the current inputs can check."""


def find_conflicts(d, built_up_sqm: float) -> list[str]:
    out = []

    def rule(hit, code, text):
        if hit:
            out.append(f"{code}: {text}")

    rule(d.bathrooms > d.bedrooms * 2 + 2, "CONF_NUM_002",
         "That is many bathrooms for the bedrooms. Is it intentional?")
    rule(not d.growth and d.bedrooms > (d.people + 1) // 2 + 1, "CONF_LOG_002",
         "You do not expect the family to grow, but there are spare bedrooms.")
    rule(d.open_kitchen and d.daily_cooking, "CONF_LOG_007",
         "With daily cooking, an open kitchen lets smell and steam into the living area.")
    per_sqft = d.budget * 100000 / (built_up_sqm * 10.764) if built_up_sqm else 0
    rule(0 < per_sqft < 1800, "CONF_BUD_001",
         f"Your budget is about Rs {per_sqft:.0f} per sq ft. Basic construction starts near Rs 1,800.")
    # FSI 1.8 is the demo's fixed assumption
    rule(built_up_sqm > d.width_m * d.length_m * 1.8 * 0.85, "CONF_CAP_001",
         "The rooms need more built-up area than the plot's FSI comfortably allows.")
    rule(d.vastu == 2 and d.road == 2, "CONF_VAS_001",
         "Strict Vastu with a south-facing road needs a special entrance treatment.")
    return out
