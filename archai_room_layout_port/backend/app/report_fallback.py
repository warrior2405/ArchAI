"""
Track B section generators — template-based. Used for S1-S4 when no
Ollama client is available (same fallback role as extraction_fallback.py
in Phase 4), and unconditionally for S5-S8 per Ch10.7's F2 scope table,
which specifies static templates for those sections regardless of
Ollama availability.

S1-S4 templates are built directly from Ch10's own SAMPLE OUTPUT text
for those sections (10.3.2-10.3.5) — not invented copy, the project's
own documented example prose with the placeholders swapped for real
values. This is the same principle as everywhere else honest-fallback
in this build: a working, real result now, upgradeable to genuine
Ollama-generated variation later without changing the surrounding
pipeline.
"""


def s1_fallback(name: str, total_occupants: int, city: str, locality: str,
                 length_m: float, width_m: float, road_facing_direction: str,
                 floor_count_label: str, bhk_label: str, drawing_count: int) -> str:
    location_text = f"{locality}, {city}" if locality and locality != city else city
    return (
        f"Congratulations, {name} — your home design is ready.\n\n"
        f"We spent the last few minutes going through everything you shared with us — your "
        f"family of {total_occupants} in {location_text}, your {length_m:g}x{width_m:g} metre "
        f"{road_facing_direction}-facing plot, and your vision for a comfortable {bhk_label} "
        f"{floor_count_label} home. ArchAI has generated {drawing_count} drawings tailored "
        f"specifically to your project.\n\n"
        f"This report is your companion to those drawings. It explains what was designed and why, "
        f"translates the technical decisions into plain language, and gives you the things your "
        f"architect would tell you before construction starts. Read it once before sharing your "
        f"drawings with your contractor — it will make every conversation with them more productive.\n\n"
        f"Let us walk through your home."
    )


def s2_fallback(length_m: float, width_m: float, area_sqm: float, road_facing_direction: str,
                 city: str, jurisdiction: str, seismic_zone: str, front_setback_m: float,
                 side_setback_m: float, rear_setback_m: float, buildable_sqm: float) -> str:
    orientation_note = {
        "north": "one of the most favourable orientations for both Vastu and practical comfort. "
                 "North-facing homes receive gentle, diffused light throughout the day without "
                 "the harsh afternoon sun that west-facing homes get",
        "east": "a favoured orientation that brings gentle morning light into the home",
        "south": "a workable orientation — shading on south-facing windows helps manage "
                 "afternoon heat",
        "west": "an orientation that gets strong afternoon sun — shading and good ventilation "
                "on the west side will help keep the home comfortable",
    }.get(road_facing_direction, "a workable orientation for this plot")

    return (
        f"Your plot is {length_m:g} metres wide and {width_m:g} metres deep, giving you "
        f"{area_sqm:g} square metres of land — a comfortable size for the home you have in mind.\n\n"
        f"Your plot faces {road_facing_direction} — {orientation_note}.\n\n"
        f"Every plot in {city} must leave certain gaps from the boundary — called setbacks — "
        f"to ensure ventilation and emergency access. Under {jurisdiction} rules, we reserved "
        f"{front_setback_m:g} metres at the front, {side_setback_m:g} metres on each side, and "
        f"{rear_setback_m:g} metres at the rear. After these setbacks, you have {buildable_sqm:g} "
        f"square metres of buildable area.\n\n"
        f"{city} falls in Seismic Zone {seismic_zone} — moderate earthquake risk. This means your "
        f"structural design follows IS 13920 ductile detailing rules, where columns and beams are "
        f"designed to flex rather than crack under seismic load. ArchAI has applied this "
        f"automatically."
    )


def s3_fallback(floor_count_label: str, bhk_label: str, gf_rooms_list: str, ff_rooms_list: str,
                 step_count: int, riser_mm: float, tread_mm: float, ceiling_height_m: float,
                 gf_is_parking_only: bool = False) -> str:
    gf_text = (
        f"Downstairs is open stilt parking with your staircase — a common, practical choice "
        f"that keeps your ground floor open and airy while your family's living space sits "
        f"safely above"
        if gf_is_parking_only else
        f"Downstairs you have {gf_rooms_list}"
    )
    return (
        f"Your {floor_count_label} {bhk_label} home is organised so daily life flows naturally "
        f"between floors. {gf_text}. Upstairs, where the household spends most of its private "
        f"time, you have {ff_rooms_list}.\n\n"
        f"The staircase connecting the two floors has {step_count} steps, each with a "
        f"{riser_mm:.0f}mm riser (the height of each step) and a {tread_mm:.0f}mm tread (the "
        f"depth you actually step on) — sized to feel comfortable to climb every day, not just "
        f"structurally sound.\n\n"
        f"Ceilings throughout the home are {ceiling_height_m:g} metres high, giving every room "
        f"a sense of openness without making it expensive to heat, cool, or light.\n\n"
        f"Every room placement was chosen with your family's daily movement in mind — private "
        f"spaces upstairs, shared spaces downstairs, and a staircase that connects them without "
        f"cutting through the middle of any room."
    )


def s4_fallback(foundation_type_label: str, footing_size_m: float, footing_depth_m: float,
                 column_dimensions_mm: str, beam_typical_size: str, slab_thickness_mm: int,
                 seismic_detailing: bool) -> str:
    seismic_note = (
        " Because your home is in a seismic zone that requires it, IS 13920 ductile detailing "
        "has been applied to your beams and columns — meaning they're designed to flex under "
        "earthquake load rather than crack."
        if seismic_detailing else ""
    )
    return (
        f"Your home's foundation is designed as {foundation_type_label}, chosen based on your "
        f"soil condition and the number of floors you're building. A footing is simply the "
        f"widened base under each column that spreads the building's weight into the ground — "
        f"yours are {footing_size_m:g}m x {footing_size_m:g}m, {footing_depth_m:g}m deep.\n\n"
        f"Your columns are {column_dimensions_mm}mm, and your typical beam is {beam_typical_size} "
        f"— sized to carry the loads above them with a safety margin built in, per IS 456. Your "
        f"floor slabs are {slab_thickness_mm}mm thick, giving you a solid, low-deflection floor "
        f"that won't feel bouncy underfoot.{seismic_note}\n\n"
        f"Every structural element in your home has been sized to current Indian Standard codes, "
        f"with margin built in — this is a safe, sound structure to build on."
    )


def s5_fallback(total_estimate_inr: float, budget_inr: float, city: str,
                 project_rate_per_sqft: float, top_3_items: list[tuple[str, float]]) -> str:
    comparison = (
        f"within your budget with about Rs. {budget_inr - total_estimate_inr:,.0f} of headroom "
        f"remaining for finishes and interiors"
        if total_estimate_inr <= budget_inr else
        f"about Rs. {total_estimate_inr - budget_inr:,.0f} over your stated budget for the "
        f"structural work alone"
    )
    items_text = "; ".join(f"{desc} (Rs. {amt:,.0f})" for desc, amt in top_3_items)
    return (
        f"Your structural estimate comes to Rs. {total_estimate_inr:,.0f}, which works out to "
        f"roughly Rs. {project_rate_per_sqft:,.0f} per square foot — this is {comparison}.\n\n"
        f"The three biggest cost items in your structural estimate are: {items_text}.\n\n"
        f"This estimate covers structural work only — foundation, columns, beams, slabs, "
        f"masonry, and plaster. It does NOT include finishes, MEP (electrical/plumbing), or "
        f"interior design — those are separate costs on top of this estimate.\n\n"
        f"As with any construction estimate, add 10-15% contingency for unforeseen costs before "
        f"finalising your budget."
    )


def s6_fallback(advisories: list) -> str:
    if not advisories:
        return "No specific advisories apply to your project beyond standard construction practice."
    intro = (
        "Before your walls are plastered, there are a few small things that cost almost nothing "
        "now but would be expensive to add later.\n\n"
    )
    paragraphs = [a.render_body() for a in advisories]
    return intro + "\n\n".join(paragraphs)


def s7_fallback(name: str, soil_test_done: bool, approval_required: bool) -> str:
    soil_line = (
        f"Before anything else, {name}, get a soil test done on your plot — it confirms the "
        f"soil bearing capacity your foundation design assumed, and it's cheap insurance against "
        f"a costly surprise later. " if not soil_test_done else ""
    )
    approval_line = (
        "Your drawings will need a licensed architect or structural engineer's stamp before "
        "submission to the municipality — ArchAI's Expert Review add-on can arrange this. "
        if approval_required else ""
    )
    return (
        f"{soil_line}Share your drawings with your contractor before construction starts, and "
        f"walk through them together — ask specifically about the foundation depth, column "
        f"positions, and any site conditions that might differ from what's assumed here.\n\n"
        f"{approval_line}Confirm every locked field on your confirmation form matches what you "
        f"actually want built — once construction starts, changes get expensive fast.\n\n"
        f"Keep a copy of every drawing on site during construction, and check the contractor's "
        f"work against them at each major stage: foundation, plinth, each floor's slab, and "
        f"final finishing."
    )


DRAWING_DESCRIPTIONS = {
    "SITE": "shows your plot boundary, setbacks, and building footprint",
    "FP_GF": "shows your ground floor room layout",
    "FP_FF": "shows your first floor room layout",
    "FOUND": "shows your foundation and footing positions",
}


def s8_fallback(name: str, drawing_codes: list[str]) -> str:
    descriptions = "; ".join(f"{code} {DRAWING_DESCRIPTIONS.get(code, '')}" for code in drawing_codes)
    return (
        f"Your drawing package for {name}'s home includes {len(drawing_codes)} drawings: "
        f"{descriptions}.\n\n"
        f"Drawings are at 1:100 or 1:200 scale — meaning 1cm on paper represents 1 or 2 metres "
        f"on site. Your contractor will use these to lay out the actual construction.\n\n"
        f"If anything in your drawings looks wrong, use the ArchAI dashboard to request a "
        f"revision before sharing them with your contractor."
    )
