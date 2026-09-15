"""
Phase 3 — the question bank, transcribed from Ch5_Question_Bank.

Per the build plan (Section 3.5), this is built against the PLAIN
question table only — not the 8 QB_Block documents with their 6-layer
emotional-tone/multilingual scripting. That scripting stays set aside
until this core mechanism is proven end to end.

All 107 entries were parsed programmatically from the source document
(not hand-typed) to eliminate transcription error across a dataset
this size — see the generation note at the bottom of this file for
how, if this ever needs regenerating from an updated source.

State boundaries (S0-S8) are transcribed from Ch5B's state table, not
guessed — they define which question range belongs to which
conversation state, and what has to be true about the UPP for a state
to be considered complete and ready to advance.
"""
from dataclasses import dataclass
from enum import Enum
from typing import Callable, Optional


class QType(str, Enum):
    FREE = "FREE"
    MCQ = "MCQ"
    NUM = "NUM"
    YES_NO = "YES_NO"
    SCALE = "SCALE"
    MULTI = "MULTI"


@dataclass(frozen=True)
class Question:
    code: str          # 'Q1'
    block: str          # 'A'-'I'
    text: str
    type: QType
    phase: str          # 'V1' | 'V2' | 'COND' | 'V1V2'
    upp_field: str       # dotted path, e.g. 'family.total_occupants'
    rationale: str


QUESTION_BANK: list[Question] = [
    Question(code="Q1", block="A", text="What is your name?", type=QType.FREE, phase="V1", upp_field="user.name", rationale="Personalises all AI conversation from Q2 onwards. Used in confirmation form, email, and project PDF cover page."),
    Question(code="Q2", block="A", text="What city and area is your plot located in?", type=QType.FREE, phase="V1", upp_field="plot.city, plot.area_locality", rationale="Sets seismic zone, FSI rules, BOQ rates, climate type, municipality code (AMC/AUDA etc.), IS wind zone. Single most impactful location field."),
    Question(code="Q3", block="A", text="How many people will live in this home?", type=QType.NUM, phase="V1", upp_field="family.total_occupants", rationale="Drives bedroom count suggestion, bathroom ratio, kitchen size, parking count, water storage sizing, electrical load estimate."),
    Question(code="Q4", block="A", text="What are the ages of the people who will live here? (rough ranges are fine — children, adults, elderly)", type=QType.FREE, phase="V1", upp_field="family.age_groups[]", rationale="Children → play area, study room, safe staircase design. Elderly → ground floor bedroom, grab bars, ramp instead of step. Young couple → future flexibility provisions."),
    Question(code="Q5", block="A", text="Is this home for your own use, or will part of it be rented out or used commercially?", type=QType.MCQ, phase="V1", upp_field="building.use_type", rationale="Mixed-use changes live loads (IS 875), fire egress, separate metering requirement. Commercial GF changes column spans and ceiling heights."),
    Question(code="Q6", block="A", text="Do you have any elderly or differently-abled family members who will live here?", type=QType.YES_NO, phase="V1", upp_field="family.has_elderly, family.has_differently_abled", rationale="Triggers: ramp spec, grab bar placement, wider door widths (900mm min per NBC), ground floor bedroom allocation, lift provision advisory."),
    Question(code="Q7", block="A", text="Are you planning to have children, or do you expect your family size to grow in the next 5–10 years?", type=QType.YES_NO, phase="V1", upp_field="family.future_growth_expected", rationale="Drives: provision for extra room, future floor advisory, extra bathroom advisory, study room inclusion."),
    Question(code="Q8", block="A", text="Do any family members work from home regularly?", type=QType.YES_NO, phase="V1", upp_field="family.has_wfh", rationale="Triggers: dedicated study/office room suggestion, extra data point provision, acoustic separation advisory for home office."),
    Question(code="Q9", block="A", text="Do you have or plan to have pets?", type=QType.YES_NO, phase="V1", upp_field="family.has_pets", rationale="Utility room with wash point, easy-clean flooring suggestion, secure balcony or courtyard advisory."),
    Question(code="Q10", block="A", text="What is the primary reason you are building this home right now? (first home, upgrade, children growing up, retirement, investment)", type=QType.MCQ, phase="V1", upp_field="project.primary_reason", rationale="Sets emotional context for AI design recommendations. First home = budget conscious. Upgrade = quality focus. Retirement = accessibility focus. Shapes Track B narrative tone."),
    Question(code="Q11", block="A", text="Is this your permanent residence, or a holiday / second home?", type=QType.MCQ, phase="V1", upp_field="project.residence_type", rationale="Holiday home → low-maintenance materials, security system priority, caretaker room. Permanent → full livability focus."),
    Question(code="Q12", block="A", text="Do you have a specific timeline for when you want construction to start or the home to be ready?", type=QType.FREE, phase="V1", upp_field="project.target_completion", rationale="Sets urgency level. Informs Track B advisory about approval timeline. Does not change design — only surfaces relevant timeline advisories."),
    Question(code="Q13", block="A", text="Have you lived in a flat/apartment before, or always in an independent house?", type=QType.MCQ, phase="V1", upp_field="user.previous_home_type", rationale="Flat background → may not realise full customisation possible. House background → knows what they want. Sets AI explanation depth for V2 questions."),
    Question(code="Q14", block="A", text="Is anyone in the family an architect, engineer, or construction professional?", type=QType.YES_NO, phase="V1", upp_field="user.is_construction_professional", rationale="If yes: AI skips basic explanations, uses technical terminology, allows direct specification input (e.g. 'I want M25 concrete'). If no: AI explains every technical choice in plain language."),
    Question(code="Q15", block="A", text="What language are you most comfortable communicating in? (English, Hindi, Gujarati)", type=QType.MCQ, phase="V1", upp_field="user.preferred_language", rationale="Switches AI conversation language from this point forward. UPP stores language preference. Gujarati/Hindi responses use the Indian vocabulary glossary (Ch. 35.6). All output documents remain in English."),
    Question(code="Q16", block="A", text="Have you already purchased the plot, or are you still in the planning stage?", type=QType.MCQ, phase="V1", upp_field="project.plot_ownership_status", rationale="Already purchased → proceed with actual dimensions. Planning stage → ArchAI works with expected dimensions and flags that soil test + survey required before finalising."),
    Question(code="Q17", block="A", text="Is this plot in a gated society / township, or an independent plot on a public road?", type=QType.MCQ, phase="V1", upp_field="plot.plot_context", rationale="Gated society → HOA rules may override some design choices. Independent plot → full design freedom. Affects setback rules, compound wall design, access road width."),
    Question(code="Q18", block="A", text="Do you have an existing relationship with a contractor or construction team, or will you need ArchAI to help with vendor matching too?", type=QType.MCQ, phase="V1", upp_field="project.contractor_status", rationale="Own contractor → ArchAI outputs drawings + BOQ for their use. No contractor → ArchAI flags vendor matching add-on at right moment. Shapes Track D MEP review advisory."),
    Question(code="Q19", block="B", text="What are the dimensions of your plot? (length × width in feet or metres — whichever you know)", type=QType.NUM, phase="V1", upp_field="plot.length_m, plot.width_m", rationale="Core locked field. Drives the entire column grid, FSI calculation, setback computation, and all 18 structural drawings. Most critical single input."),
    Question(code="Q20", block="B", text="Is the plot a regular rectangle, or does it have an irregular shape, cut corners, or an odd angle?", type=QType.MCQ, phase="V1", upp_field="plot.shape", rationale="Irregular plots require polygon input (future feature). For V1/V2: if irregular, AI collects approximate shape description and flags for manual survey. Locked field."),
    Question(code="Q21", block="B", text="Which direction does the main entrance / road face? (which side of your plot faces the road)", type=QType.MCQ, phase="V1", upp_field="plot.road_facing_direction", rationale="North/East facing = Vastu preferred. Sets main entrance placement, natural light strategy, window placement algorithm, and orientation warmth adjustments in Track C."),
    Question(code="Q22", block="B", text="Do you know the soil type or have you done a soil test? (black cotton soil, soft, medium, hard rock)", type=QType.MCQ, phase="V1", upp_field="plot.soil_type, plot.sbc_kpa", rationale="Foundation type and depth selection. Black cotton = special raft or deep footing. Soft = wider footings. Rock = minimal depth. If unknown: AI assumes medium and flags soil test advisory."),
    Question(code="Q23", block="B", text="Is there an existing structure on the plot that needs to be demolished?", type=QType.YES_NO, phase="V1", upp_field="plot.has_existing_structure", rationale="Demolition cost advisory. Debris disposal note. Approval requirement for demolition before new construction in most municipalities."),
    Question(code="Q24", block="B", text="Are there any trees on the plot that you want to preserve?", type=QType.YES_NO, phase="V1", upp_field="plot.has_trees_to_preserve", rationale="Tree Preservation Order check advisory. Tree within 3m of foundation affects foundation design. Layout algorithm avoids placing structural elements on tree zone."),
    Question(code="Q25", block="B", text="Is the plot level, or does it slope? If it slopes, which direction and roughly how much?", type=QType.MCQ, phase="V1", upp_field="plot.slope_type, plot.slope_direction", rationale="Sloped plot → split-level design option, retaining wall requirement, drainage direction, extra excavation cost. Drives site development advisory."),
    Question(code="Q26", block="B", text="What is the road width in front of your plot? (approximate — 10ft, 20ft, 30ft, 40ft+)", type=QType.MCQ, phase="V1", upp_field="plot.road_width_m", rationale="Affects FSI allowance in many municipalities (wider road = higher FSI allowed in Gujarat GDCR). Also affects vehicle turning radius for parking design."),
    Question(code="Q27", block="B", text="Are there any neighbouring buildings immediately adjacent to your plot on any side?", type=QType.MCQ, phase="V1", upp_field="plot.adjacent_structures", rationale="Affects natural light on adjacent side windows. Shared wall possibility. Fire separation requirement. Privacy screening advisory for Track C exterior."),
    Question(code="Q28", block="B", text="Do you know what the FSI / FAR allowed on your plot is? (if not, ArchAI will calculate from city rules)", type=QType.MCQ, phase="V1", upp_field="plot.fsi_known", rationale="If user knows: store directly. If not: ArchAI calculates from city + road width + plot area using GDCR/local rules database. Critical for confirming built-up area before locking."),
    Question(code="Q29", block="B", text="Is there a borewell or water table consideration on this plot? (high water table, existing borewell)", type=QType.YES_NO, phase="V1", upp_field="plot.has_borewell, plot.water_table_note", rationale="High water table → waterproofing advisory, no basement recommendation, foundation drainage spec. Existing borewell → position to avoid in foundation layout."),
    Question(code="Q30", block="B", text="Is the plot in a flood-prone zone or low-lying area?", type=QType.YES_NO, phase="V1", upp_field="plot.flood_risk", rationale="Flood risk → plinth height advisory (minimum 450mm above road level per NBC), drainage design priority, Track D MEP stormwater priority."),
    Question(code="Q31", block="C", text="How many floors do you want to build? (ground floor only, G+1, G+2, G+3)", type=QType.MCQ, phase="V1", upp_field="building.floor_count", rationale="Locked field. Foundation design, column sizing, staircase design, lift advisory. G+3 in Zone III/IV triggers full IS 13920 ductile detailing review."),
    Question(code="Q32", block="C", text="Do you want to keep the option to add another floor in the future, even if you don't build it now?", type=QType.YES_NO, phase="V1", upp_field="building.provision_extra_floor", rationale="Locked field. Foundation overdesigned for the extra floor now. Rs. 18,000 extra now vs Rs. 3.5L+ later. One of the highest-ROI advisories in ArchAI."),
    Question(code="Q33", block="C", text="How many bedrooms do you need?", type=QType.NUM, phase="V1", upp_field="rooms.bedroom_count", rationale="Locked field. Core BHK count. Drives room layout algorithm, bathroom ratio suggestion, storage provision, electrical circuit count."),
    Question(code="Q34", block="C", text="Do you need a dedicated master bedroom with an attached bathroom?", type=QType.YES_NO, phase="V1", upp_field="rooms.master_bedroom.has_attached_bath", rationale="Plumbing riser positioning. Master bedroom placement priority (usually away from road noise). Locked — attached bath is a slab penetration decision."),
    Question(code="Q35", block="C", text="How many bathrooms in total? (including attached and common bathrooms)", type=QType.NUM, phase="V1", upp_field="rooms.bathroom_count", rationale="Locked field. Each bathroom = plumbing riser in slab. One of the most structurally consequential room counts."),
    Question(code="Q36", block="C", text="Do you want a separate kitchen or an open kitchen connected to the dining/living area?", type=QType.MCQ, phase="V1", upp_field="rooms.kitchen.layout_type", rationale="Closed kitchen → ventilation shaft required. Open kitchen → structural beam may need to span wider opening. Drives kitchen area boundary in layout algorithm."),
    Question(code="Q37", block="C", text="Do you need a separate dining room, or combined with the living room?", type=QType.MCQ, phase="V1", upp_field="rooms.dining.combined_with_living", rationale="Combined → one large room, open plan beam spans. Separate → additional room count. Locked as a room count decision."),
    Question(code="Q38", block="C", text="Do you want a pooja room / prayer space?", type=QType.YES_NO, phase="V1", upp_field="rooms.has_pooja_room", rationale="Small dedicated room. Vastu position = North-East corner (mandatory if Vastu required). Locked room count."),
    Question(code="Q39", block="C", text="Do you need a utility room or a dedicated washing/drying area?", type=QType.YES_NO, phase="V1", upp_field="rooms.has_utility", rationale="Utility room = plumbing point for washing machine. Often combined with kitchen service entrance. Locked room count."),
    Question(code="Q40", block="C", text="Do you need a dedicated study room or home office space?", type=QType.YES_NO, phase="V1", upp_field="rooms.has_study", rationale="Locked room count. If WFH confirmed in Q8: study strongly suggested. Acoustic advisory triggered for office-adjacent rooms."),
    Question(code="Q41", block="C", text="Do you want a storeroom?", type=QType.YES_NO, phase="V1", upp_field="rooms.has_store", rationale="Locked room count. Often combined under staircase. If yes: minimum 4 sqm allocated in layout algorithm."),
    Question(code="Q42", block="C", text="Do you need servant/caretaker quarters?", type=QType.YES_NO, phase="V1", upp_field="rooms.has_servant_quarters", rationale="Typically near service entrance. Independent access preferred. Locked room count. Second home (Q11) triggers this more often."),
    Question(code="Q43", block="C", text="Do you want a garage or covered parking? How many vehicles?", type=QType.MCQ, phase="V1", upp_field="parking.type, parking.car_count, parking.two_wheeler_count", rationale="Stilt parking changes column height and ground floor plan. Basement changes foundation significantly. Locked — structural decision."),
    Question(code="Q44", block="C", text="What is your overall construction budget? (approximate range is fine)", type=QType.MCQ, phase="V1", upp_field="project.budget_inr", rationale="Locked field. Drives material grade selection, structural spec tier, BOQ estimate validation. Sanity checked against built-up area × minimum Rs/sqft."),
    Question(code="Q45", block="C", text="Is your budget flexible, or is it a strict upper limit?", type=QType.MCQ, phase="V1", upp_field="project.budget_flexibility", rationale="Flexible budget → AI can suggest upgrades. Strict → AI optimises aggressively, avoids premium suggestions. Shapes all Track B advisory language."),
    Question(code="Q46", block="C", text="Do you want a terrace/rooftop area that you can use (sit-out, garden, drying area)?", type=QType.YES_NO, phase="V1", upp_field="building.has_usable_terrace", rationale="Usable terrace → waterproofing is critical path item, parapet height, railing spec. Terrace garden → structural load advisory. Locked as it affects roof slab design."),
    Question(code="Q47", block="D", text="How would you describe the overall feel you want for your home? (open and airy, cosy and warm, grand and traditional, minimal and modern, anything else)", type=QType.FREE, phase="V1", upp_field="interior.style_description_raw", rationale="First mood input. Seeded into Track C Tier 3 Ollama pipeline as raw text. Also used to set Track B narrative tone. Critical for interior style archetype selection."),
    Question(code="Q48", block="D", text="Do you have any reference images or homes you love the look of? (Pinterest, Instagram, a friend's home, a film set — describe or share)", type=QType.FREE, phase="V1", upp_field="interior.reference_description", rationale="Unstructured input. Ollama extracts style signals: material cues, colour mood, furniture density, ceiling height preference. Tier 3 pipeline input."),
    Question(code="Q49", block="D", text="How important is natural light to you — do you want the home to feel bright and open, or are you okay with some darker, cosier areas?", type=QType.SCALE, phase="V1", upp_field="interior.natural_light_priority", rationale="Drives window size algorithm, skylight suggestion, room orientation priority, and LRV (Light Reflectance Value) targets in Track C paint selection."),
    Question(code="Q50", block="D", text="Do you entertain guests often at home? (regularly, occasionally, rarely)", type=QType.MCQ, phase="V1", upp_field="lifestyle.entertaining_frequency", rationale="Regular entertaining → larger living room, open plan preference, bar unit suggestion, guest bathroom priority. Rarely → can optimise space for private family use."),
    Question(code="Q51", block="D", text="Do you cook elaborate meals daily, or is the kitchen more for quick meals?", type=QType.MCQ, phase="V1", upp_field="lifestyle.cooking_style", rationale="Elaborate daily cooking → larger kitchen, 3+ burner hob, dedicated exhaust duct, more counter space. Quick meals → smaller efficient kitchen acceptable."),
    Question(code="Q52", block="D", text="Do any family members have a hobby that needs dedicated space? (music, art, gym, home theatre)", type=QType.FREE, phase="V1", upp_field="lifestyle.hobby_spaces[]", rationale="Music room → acoustic treatment advisory. Gym → reinforced floor load advisory (squat racks = 500kg point load). Home theatre → dark room, acoustic wall treatment, projector mount point."),
    Question(code="Q53", block="D", text="How important is outdoor space to you — balconies, a garden, a sit-out area?", type=QType.SCALE, phase="V1", upp_field="lifestyle.outdoor_space_priority", rationale="High priority → balcony allocated to every floor, minimum 1.5m depth, garden area carved from plot. Low priority → maximise built-up area instead."),
    Question(code="Q54", block="D", text="Do you want a dedicated dining area for formal meals, separate from everyday eating?", type=QType.YES_NO, phase="V2", upp_field="rooms.has_formal_dining", rationale="Formal dining → separate room or defined zone. Everyday eating → breakfast counter or combined dining. Feeds into dining table design algorithm (Ch. 33)."),
    Question(code="Q55", block="D", text="How do you feel about open-plan living — kitchen, dining, and living all flowing together — versus separate defined rooms?", type=QType.MCQ, phase="V1", upp_field="layout.open_plan_preference", rationale="Strong preference for open plan → structural beams must span wider openings (higher cost). Separate rooms preferred → standard column-to-column spans. Locked — structural decision embedded in layout."),
    Question(code="Q56", block="D", text="Is storage a big concern for your family? Do you tend to accumulate a lot of things?", type=QType.MCQ, phase="V1", upp_field="layout.storage_priority", rationale="High storage → wardrobe in every bedroom, under-stair storage, utility room, additional loft provision. Low → standard allocation. Drives Track C furniture placement scoring."),
    Question(code="Q57", block="D", text="How much privacy do you want between bedrooms? (should children's bedrooms be near parents', or on a separate floor/wing)", type=QType.MCQ, phase="V2", upp_field="layout.bedroom_privacy_preference", rationale="Drives bedroom cluster logic in layout algorithm. Near = shared bathroom acceptable. Separate = each floor gets independent bathroom cluster."),
    Question(code="Q58", block="D", text="Do you want the master bedroom to have a private balcony or sit-out?", type=QType.YES_NO, phase="V2", upp_field="rooms.master_bedroom.has_private_balcony", rationale="Private balcony → master bedroom placed on external wall with balcony cutout. Affects room layout algorithm placement priority."),
    Question(code="Q59", block="D", text="Do you want a dedicated TV wall / entertainment wall in the living room?", type=QType.YES_NO, phase="V2", upp_field="rooms.living_room.has_tv_wall", rationale="Track C: TV wall = feature wall. Affects furniture arrangement — sofa axis aligned opposite TV wall. Drives electric point placement (Track D MEP_EL)."),
    Question(code="Q60", block="D", text="How do you prefer your kitchen to face — towards the garden, towards the road, or does it not matter?", type=QType.MCQ, phase="V2", upp_field="rooms.kitchen.preferred_orientation", rationale="Vastu: kitchen ideally South-East. Practical: faces garden for natural light and ventilation. Drives room placement priority in layout algorithm."),
    Question(code="Q61", block="D", text="Do you want a separate entrance for the kitchen / service area (for groceries, waste, domestic help)?", type=QType.YES_NO, phase="V2", upp_field="layout.has_service_entrance", rationale="Service entrance → separate door in site plan, service corridor or utility link. Common in larger homes and when servant quarters are planned."),
    Question(code="Q62", block="D", text="What height do you prefer for your ceilings? (standard ~10ft, tall ~12ft, double height in some spaces)", type=QType.MCQ, phase="V2", upp_field="building.ceiling_height_preference", rationale="Double height → slab at different level, more structural steel. 12ft standard → slab height adjustment. Drives beam sizing and overall building height (affects setback rules in some municipalities)."),
    Question(code="Q63", block="E", text="Is Vastu Shastra important to your family? (strict compliance, general guidance, or not important)", type=QType.MCQ, phase="V1", upp_field="preferences.vastu_compliance_level", rationale="Strict → main entrance, kitchen, pooja room, master bedroom, staircase, water bodies all governed by Vastu rules. Moderate → best effort. None → disregard Vastu rules entirely. One of the biggest drivers of room placement."),
    Question(code="Q64", block="E", text="If Vastu compliance conflicts with your layout preference, which takes priority?", type=QType.MCQ, phase="V2", upp_field="preferences.vastu_vs_layout_priority", rationale="Vastu wins → AI places rooms per Vastu even if less efficient. Layout wins → Vastu advisory shown but not enforced. User decides upfront — avoids conflict surprises later."),
    Question(code="Q65", block="E", text="Is there a specific main entrance direction that your family considers auspicious or inauspicious?", type=QType.MCQ, phase="V2", upp_field="preferences.auspicious_entrance_direction", rationale="Some families avoid South-facing entrance regardless of Vastu standard rules. Captures individual belief beyond general Vastu framework."),
    Question(code="Q66", block="E", text="Do you have any belief about which room should not be above which? (e.g. bedroom not above pooja room, kitchen not above bedroom)", type=QType.FREE, phase="V2", upp_field="preferences.vertical_stacking_beliefs", rationale="Multi-floor specific. Rare but deeply held when it exists. If specified: layout algorithm adds a vertical stacking constraint for the affected rooms."),
    Question(code="Q67", block="E", text="Is there a specific number of steps for the staircase that you consider auspicious?", type=QType.FREE, phase="V2", upp_field="preferences.auspicious_stair_count", rationale="Vastu tradition: odd number of steps preferred. Some families specify 17, 21 etc. Structural staircase algorithm can accommodate within reason — advisory if structurally impractical."),
    Question(code="Q68", block="E", text="Do you want a tulsi (holy basil) planting area or a small courtyard?", type=QType.YES_NO, phase="V2", upp_field="preferences.has_tulsi_spot", rationale="North-East placement per Vastu. Small cutout in site plan or dedicated planter in balcony. Informs site plan and exterior design."),
    Question(code="Q69", block="E", text="Are there any other beliefs or family traditions that should influence the design? (please describe)", type=QType.FREE, phase="V2", upp_field="preferences.custom_beliefs_notes", rationale="Free-text field. Stored as a note. Reviewed by AI in Track B for anything that can be structurally or spatially accommodated. Remainder flagged for user acknowledgement."),
    Question(code="Q70", block="F", text="What quality level of finishes are you aiming for? (basic functional, good mid-range, premium, luxury)", type=QType.MCQ, phase="V2", upp_field="interior.finish_quality_tier", rationale="Maps directly to Track C material library tier: Basic = Rs.30–60/sqft tile, Standard = Rs.80–150, Premium = Rs.200–400, Luxury = Rs.500+. Sets the base tier for all material recommendations."),
    Question(code="Q71", block="F", text="For flooring, do you prefer tiles, marble, wood, or something else? Any strong preferences or things you definitely don't want?", type=QType.FREE, phase="V2", upp_field="interior.flooring_preference", rationale="Track C material selection input. Strong preference → lock to that category. 'No marble' → exclude marble from recommendations. Used by material scoring algorithm (Ch. 25)."),
    Question(code="Q72", block="F", text="For kitchen countertop, what material appeals to you? (granite, quartz, marble, Corian, stainless steel)", type=QType.MCQ, phase="V2", upp_field="rooms.kitchen.countertop_material", rationale="Kitchen design algorithm (Ch. 31) uses this to spec counter height, edge profile, joint design. Also drives BOQ pricing."),
    Question(code="Q73", block="F", text="What exterior finish do you prefer for your home? (textured paint, smooth paint, stone cladding, exposed brick, combination)", type=QType.MCQ, phase="V2", upp_field="exterior.finish_preference", rationale="Track C exterior elevation treatment. Climate advisory triggered: textured paint in hot-dry climate → algae risk advisory (ADV_LOW_MAIN_001). Drives Track B visual description of exterior."),
    Question(code="Q74", block="F", text="For windows, do you prefer aluminium frames, UPVC, wooden, or steel? Any size/style preferences?", type=QType.MCQ, phase="V2", upp_field="interior.window_frame_preference", rationale="Track C window schedule. Climate note: aluminium in hot-dry = heat gain. UPVC = better insulation. Wooden = aesthetic but maintenance-heavy in humid zones."),
    Question(code="Q75", block="F", text="Do you want grills on windows and balconies? (security grills, decorative grills, or none)", type=QType.MCQ, phase="V2", upp_field="interior.grill_preference", rationale="Security grills → Track D MEP_SEC note. Balcony grills → Track A elevation drawing spec. Decorative only → Track C elevation design element."),
    Question(code="Q76", block="F", text="For the main door, do you have a preference? (solid wood, engineered wood, steel, modern flush)", type=QType.MCQ, phase="V2", upp_field="interior.main_door_preference", rationale="Main door is a visual centrepiece — especially important in North/East facing homes. Drives Track C elevation feature and Track B description."),
    Question(code="Q77", block="F", text="Do you want false ceilings? If so, in which rooms?", type=QType.MULTI, phase="V2", upp_field="interior.false_ceiling_rooms[]", rationale="Track C: false ceiling = ceiling design element per room. Also affects Track D: AC ducts and electrical conduit run in false ceiling void. Co-ordination with MEP is critical (Ch. 36.6)."),
    Question(code="Q78", block="F", text="Do you prefer warm colours (creams, beiges, terracotta) or cool colours (whites, greys, blues) for the interior?", type=QType.MCQ, phase="V2", upp_field="interior.colour_temperature_preference", rationale="Seeds Track C Colour Selection Engine (Ch. 28). Warm vs cool is the first filter in the colour algorithm — eliminates half the palette immediately."),
    Question(code="Q79", block="F", text="Do you have a preference for the kitchen cabinet finish? (glossy lacquer, matte, wooden veneer, laminate, PU painted)", type=QType.MCQ, phase="V2", upp_field="rooms.kitchen.cabinet_finish", rationale="Modular kitchen algorithm (Ch. 31) uses this for cabinet elevation design. Also drives BOQ pricing (PU painted = 2× laminate cost approximately)."),
    Question(code="Q80", block="F", text="Are there any materials you are allergic to, or that your family specifically avoids? (e.g. certain paints, adhesives, carpeting)", type=QType.FREE, phase="V2", upp_field="interior.material_exclusions[]", rationale="Health and lifestyle filter. Excludes specified materials from all Track C recommendations. Flagged in material spec sheet as 'excluded per user requirement'."),
    Question(code="Q81", block="F", text="Do you want eco-friendly or sustainable materials? (fly ash bricks, AAC blocks, low-VOC paint, recycled material)", type=QType.MCQ, phase="V2", upp_field="preferences.sustainability_level", rationale="Sustainability preference drives structural material selection (AAC vs red brick → cost, thermal, weight difference) and Track C material library filter."),
    Question(code="Q82", block="G", text="How many air conditioners are you planning? In which rooms?", type=QType.MULTI, phase="V2", upp_field="mep.ac_rooms[]", rationale="Track D MEP: AC conduit pre-laying, outdoor unit positions, copper pipe routing, electrical 16A circuit per unit. One of the most impactful MEP planning decisions."),
    Question(code="Q83", block="G", text="Do you want a centralised water heating system (solar + electric backup, or gas geyser) or individual geysers per bathroom?", type=QType.MCQ, phase="V2", upp_field="mep.water_heating_type", rationale="Centralised → hot water riser pipe, solar panel roof space allocation, insulated pipe spec. Individual → separate 15A geyser point per bathroom. Affects MEP_WS drawing significantly."),
    Question(code="Q84", block="G", text="Do you want a rainwater harvesting system? (mandatory if plot >200sqm in Gujarat)", type=QType.YES_NO, phase="V2", upp_field="mep.has_rwh", rationale="Track D MEP_RWH drawing. Legal requirement check (ADV_LEGAL_001). If plot >200sqm in Gujarat, AI flags this as mandatory regardless of user preference."),
    Question(code="Q85", block="G", text="Do you want CCTV cameras? If yes, how many and where? (main gate, parking, entry, perimeter)", type=QType.MCQ, phase="V2", upp_field="mep.cctv_count, mep.cctv_positions[]", rationale="Track D MEP_SEC. Conduit pre-laying in columns and walls before plaster. DVR room location. Power point for each camera position."),
    Question(code="Q86", block="G", text="Do you want a video door phone / smart doorbell?", type=QType.YES_NO, phase="V2", upp_field="mep.has_video_door_phone", rationale="2-wire or IP-based. Conduit from gate camera to indoor unit (typically kitchen or master bedroom). Track D MEP_SEC."),
    Question(code="Q87", block="G", text="Do you want provisions for solar panels on the rooftop?", type=QType.MCQ, phase="V2", upp_field="mep.solar_provision", rationale="Conduit only now → Rs. 400. Panels later → conduit + structural load check (150kg per panel approximately). Full system now → MEP_EL solar circuit + net metering advisory."),
    Question(code="Q88", block="G", text="Do you want an EV charging point in the parking area?", type=QType.YES_NO, phase="V2", upp_field="mep.has_ev_charging", rationale="32A dedicated circuit from DB. Conduit cast in slab before floor is laid. Rs. 800 now vs Rs. 6,000–12,000 later. ADV_ELEC_002 advisory. High conversion add-on."),
    Question(code="Q89", block="G", text="Do you want a home automation / smart home system? (light control, curtain motor, mood scenes, app control)", type=QType.MCQ, phase="V2", upp_field="mep.smart_home_level", rationale="Basic (conduits only) → 20mm conduit in each room for future smart switch wiring. Standard → smart switches, single-app control. Full → KNX/Zigbee backbone, HVAC integration, voice control."),
    Question(code="Q90", block="G", text="Do you want a generator / inverter backup? For how many circuits?", type=QType.MCQ, phase="V2", upp_field="mep.backup_power_type", rationale="Generator → changeover switch in DB, acoustic enclosure in site plan, fuel tank space. Inverter → battery room, UPS circuit design. Affects DB schedule in MEP_DB significantly."),
    Question(code="Q91", block="G", text="What is your water source? (municipal supply, borewell, or both)", type=QType.MCQ, phase="V2", upp_field="mep.water_source", rationale="Both → dual supply manifold, separate overhead tank for each source. Municipal only → standard OHT. Borewell only → submersible pump spec, rising main design. Drives MEP_WS drawing."),
    Question(code="Q92", block="G", text="How many overhead water storage tanks do you need, and what total capacity?", type=QType.NUM, phase="V2", upp_field="mep.water_tank_capacity_litres", rationale="Minimum = 135 litres/person/day (IS 1172). For 4 people + 1 day storage = 540L minimum. Roof structural load = 1kg per litre. Drives roof slab load calculation note in Track A."),
    Question(code="Q93", block="G", text="Do you want a fire detection system? (smoke detectors, heat detectors, fire extinguishers at key points)", type=QType.MCQ, phase="V2", upp_field="mep.fire_safety_level", rationale="Residential: smoke detector per floor minimum. Commercial: full IS 2189 fire detection system. Track D MEP_FIRE drawing. Insurance advisory if no system."),
    Question(code="Q94", block="H", text="How important is security to you? (basic locks, security grills + good locks, full CCTV + alarm, guard provision)", type=QType.MCQ, phase="V2", upp_field="preferences.security_level", rationale="Sets overall security tier. Drives compound wall height, gate type, CCTV count suggestion, alarm system advisory. High security → guard room in site plan."),
    Question(code="Q95", block="H", text="Do you want a boundary compound wall? What height and finish?", type=QType.MCQ, phase="V2", upp_field="exterior.compound_wall_type", rationale="Height check against local bylaws (Gujarat: max 1.5m front, 2.1m side/rear without permission). Finish: plaster + paint, stone cladding, pre-cast. Affects site plan and BOQ."),
    Question(code="Q96", block="H", text="Do you want an electric gate or manual gate? Sliding or swing?", type=QType.MCQ, phase="V2", upp_field="exterior.gate_type", rationale="Electric gate → motor point, access control conduit. Sliding vs swing → space requirement on plot. Affects site plan driveway layout."),
    Question(code="Q97", block="H", text="Do you want privacy screens or frosted glass on any specific windows? (road-facing bathroom, bedroom near neighbour)", type=QType.FREE, phase="V2", upp_field="interior.privacy_glass_notes", rationale="Track C window schedule note. Road-facing bathroom → frosted glass mandatory. Near-neighbour bedroom → obscure glass or high sill advisory."),
    Question(code="Q98", block="H", text="Do you want the home to be visible from the road, or would you prefer privacy screening (trees, compound wall, screen wall)?", type=QType.MCQ, phase="V2", upp_field="exterior.visibility_preference", rationale="Visible → open compound, low boundary, welcoming approach. Private → higher compound wall, screening trees in landscape plan, offset entrance."),
    Question(code="Q99", block="H", text="Do you want a safe / vault room or a concealed storage area?", type=QType.YES_NO, phase="V2", upp_field="interior.has_safe_room", rationale="Safe room → concealed door, reinforced wall, additional structural support if heavy vault. Drives Track C room placement as a hidden/low-visibility location."),
    Question(code="Q100", block="I", text="You mentioned elderly family members — do you want a bedroom on the ground floor specifically for them?", type=QType.YES_NO, phase="COND", upp_field="rooms.ground_floor_bedroom_required", rationale="Triggered by Q6 (elderly = yes). Locks ground floor bedroom allocation. Drives staircase placement away from this bedroom. Grab bar advisory issued."),
    Question(code="Q101", block="I", text="You mentioned a home theatre / AV room — how serious is this? (casual movie nights, dedicated audiophile setup, or in-ceiling surround sound)", type=QType.MCQ, phase="COND", upp_field="lifestyle.av_room_spec", rationale="Triggered by Q52 (hobby: home theatre). Casual → just a large TV wall, dark paint. Serious → in-ceiling speaker conduit, projector mount point, acoustic treatment spec, blackout provision."),
    Question(code="Q102", block="I", text="You mentioned a gym space — are you thinking of heavy free weights and squat racks, or lighter cardio equipment?", type=QType.MCQ, phase="COND", upp_field="lifestyle.gym_equipment_type", rationale="Triggered by Q52 (hobby: gym). Heavy weights → floor load advisory (squat rack + plates = 500–800kg concentrated load). Structural engineer review advisory. Cardio only → standard floor load."),
    Question(code="Q103", block="I", text="You want solar panels — do you want them designed into the rooftop now with wiring, or just a structural provision for later?", type=QType.MCQ, phase="COND", upp_field="mep.solar_design_scope", rationale="Triggered by Q87 (solar = yes). Full system now → MEP_EL solar circuit, inverter room, net metering advisory. Provision only → structural load note + conduit only."),
    Question(code="Q104", block="I", text="You are building a G+2 or higher — do you want a lift shaft provision, even if you don't install the lift now?", type=QType.YES_NO, phase="COND", upp_field="building.has_lift_provision", rationale="Triggered when floor_count >= 3. Lift shaft is structural — a 1.5m × 1.5m void in every slab. Structural and architectural impact. Locked field if yes. Rs. 40,000–60,000 now vs R. 3L+ to cut slab later."),
    Question(code="Q105", block="I", text="You want a basement — is it for parking, storage, a home theatre, or a combination?", type=QType.MCQ, phase="COND", upp_field="building.basement_use", rationale="Triggered if parking = basement (Q43). Basement use drives ceiling height (parking = 2.4m min, theatre = 3m+), waterproofing spec, ventilation requirement, fire safety if occupied space."),
    Question(code="Q106", block="I", text="You mentioned the plot is in a flood-prone area — are you open to raising the plinth height above the standard 450mm? (600mm, 750mm, or higher)", type=QType.MCQ, phase="COND", upp_field="plot.plinth_height_mm", rationale="Triggered by Q30 (flood risk = yes). Higher plinth → step at entrance (accessibility issue for elderly per Q6). AI flags this conflict and asks user to prioritise flood protection vs accessibility."),
    Question(code="Q107", block="I", text="You want a shared wall with a neighbour — have you discussed and agreed on a party wall arrangement? Is there a mutual agreement in writing?", type=QType.YES_NO, phase="COND", upp_field="plot.party_wall_agreement", rationale="Triggered by Q27 (adjacent structure = shares wall). Party wall without agreement = legal risk. AI issues advisory: get written agreement and notify municipality. Does not block design — advisory only."),
]
QUESTION_BY_CODE: dict[str, Question] = {q.code: q for q in QUESTION_BANK}


# ---------------------------------------------------------------------------
# Conversation states — transcribed from Ch5B's state table exactly.
# ---------------------------------------------------------------------------

class ConvState(str, Enum):
    S0 = "S0"  # GREETING
    S1 = "S1"  # IDENTITY            Q1-Q2
    S2 = "S2"  # FAMILY_AND_CONTEXT  Q3-Q18
    S3 = "S3"  # PLOT_DATA           Q19-Q30
    S4 = "S4"  # BUILDING_SCOPE      Q31-Q46
    S5 = "S5"  # LIFESTYLE_AND_FEEL  Q47-Q62
    S6 = "S6"  # VASTU_AND_BELIEFS   Q63-Q69 (skippable)
    S7 = "S7"  # MATERIALS_AND_MEP   Q70-Q99 + conditional Q100-Q107
    S8 = "S8"  # CONFIRMATION_FORM   no new questions
    LOCKED = "LOCKED"


# (state, first_question_num, last_question_num) — Q0 range for S0/S8
# since neither asks numbered questions.
STATE_QUESTION_RANGES: dict[ConvState, tuple[int, int]] = {
    ConvState.S1: (1, 2),
    ConvState.S2: (3, 18),
    ConvState.S3: (19, 30),
    ConvState.S4: (31, 46),
    ConvState.S5: (47, 62),
    ConvState.S6: (63, 69),
    ConvState.S7: (70, 99),  # + conditional Q100-107, handled separately
}

STATE_ORDER = [
    ConvState.S0, ConvState.S1, ConvState.S2, ConvState.S3, ConvState.S4,
    ConvState.S5, ConvState.S6, ConvState.S7, ConvState.S8,
]


def next_state(current: ConvState) -> ConvState:
    idx = STATE_ORDER.index(current)
    if idx == len(STATE_ORDER) - 1:
        return current
    return STATE_ORDER[idx + 1]


def questions_for_state(state: ConvState) -> list[Question]:
    if state not in STATE_QUESTION_RANGES:
        return []
    lo, hi = STATE_QUESTION_RANGES[state]
    return [QUESTION_BY_CODE[f"Q{n}"] for n in range(lo, hi + 1)]


# ---------------------------------------------------------------------------
# Skip rules — the 8 unambiguous ones from Ch5_Question_Bank's skip table.
#
# Three source rows were deliberately left out of this dict: Q8 ("study
# room emphasis" — a tone adjustment, not a real skip), Q11 ("some
# lifestyle Qs abridged" — vague, no specific question numbers), and
# Q94 ("Q95-99 abridged" — same issue). Encoding a fuzzy rule as if it
# were precise would be worse than leaving it out; these three are
# left as a known gap, not silently guessed at.
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class SkipRule:
    trigger_code: str
    condition: Callable[[dict], bool]  # evaluated against the UPP dict
    skip_codes: list[str]
    reason: str


def _get(upp: dict, dotted: str):
    node = upp
    for part in dotted.split("."):
        if not isinstance(node, dict) or part not in node:
            return None
        node = node[part]
    return node


SKIP_RULES: list[SkipRule] = [
    SkipRule("Q5", lambda u: _get(u, "building.use_type") == "own_residential_only",
             ["Q42"], "Commercial use is the primary trigger for servant quarters question"),
    SkipRule("Q6", lambda u: _get(u, "family.has_elderly") is False and _get(u, "family.has_differently_abled") is False,
             ["Q100"], "Conditional Q100 only relevant if Q6 = yes"),
    SkipRule("Q7", lambda u: _get(u, "family.future_growth_expected") is False,
             ["Q104"], "Future floors only relevant if growth expected or floor count already G+2+"),
    SkipRule("Q16", lambda u: _get(u, "project.plot_ownership_status") == "planning_no_plot_yet",
             [f"Q{n}" for n in range(19, 31)],
             "Cannot enter plot data if plot not purchased — deferred or entered as estimates"),
    SkipRule("Q43", lambda u: _get(u, "parking.type") == "none",
             ["Q105"], "Basement Q only triggered if parking = basement"),
    SkipRule("Q52", lambda u: not _get(u, "lifestyle.hobby_spaces"),
             ["Q101", "Q102"], "Conditional Qs only if hobby declared in Q52"),
    SkipRule("Q63", lambda u: _get(u, "preferences.vastu_compliance_level") == "not_important",
             [f"Q{n}" for n in range(64, 70)], "Entire Vastu block skipped if user says not important"),
    SkipRule("Q87", lambda u: _get(u, "mep.solar_provision") == "none",
             ["Q103"], "Solar scope Q only if Q87 = yes"),
]


# ---------------------------------------------------------------------------
# Conditional (Block I) questions — opt-IN, not opt-out. These are
# never in the default queue; they're added only when their trigger
# fires, per Ch5B's "conditional unlock" mechanism.
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class ConditionalTrigger:
    question_code: str
    condition: Callable[[dict], bool]
    reason: str


CONDITIONAL_TRIGGERS: list[ConditionalTrigger] = [
    ConditionalTrigger("Q100", lambda u: _get(u, "family.has_elderly") is True,
                        "Elderly family member confirmed in Q6"),
    ConditionalTrigger("Q101", lambda u: "home theatre" in (_get(u, "lifestyle.hobby_spaces") or []),
                        "Home theatre hobby declared in Q52"),
    ConditionalTrigger("Q102", lambda u: "gym" in (_get(u, "lifestyle.hobby_spaces") or []),
                        "Gym hobby declared in Q52"),
    ConditionalTrigger("Q103", lambda u: _get(u, "mep.solar_provision") not in (None, "none"),
                        "Solar provision requested in Q87"),
    ConditionalTrigger("Q104", lambda u: (_get(u, "building.floor_count") or 0) >= 3,
                        "G+2 or higher (floor_count >= 3)"),
    ConditionalTrigger("Q105", lambda u: _get(u, "parking.type") == "basement",
                        "Basement parking selected in Q43"),
    ConditionalTrigger("Q106", lambda u: _get(u, "plot.flood_risk") is True,
                        "Flood-prone plot confirmed in Q30"),
    ConditionalTrigger("Q107", lambda u: _get(u, "plot.adjacent_structures") == "shares_wall",
                        "Shared wall with neighbour confirmed in Q27"),
]


def get_dotted(upp: dict, dotted: str):
    """Public wrapper — conversation_engine.py uses this to check
    whether a question's target field is already answered."""
    return _get(upp, dotted)


# ---------------------------------------------------------------------------
# Generation note: this file's QUESTION_BANK list was generated by
# parsing Ch5_Question_Bank.docx's table rows programmatically (not
# hand-typed), to guarantee accuracy across 107 entries. If the source
# document is ever revised, regenerate via the same approach rather
# than hand-editing entries here, to avoid silent drift from the
# source of truth.
# ---------------------------------------------------------------------------
