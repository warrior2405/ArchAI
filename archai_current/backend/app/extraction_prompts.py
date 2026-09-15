"""
Phase 4 — extraction prompts, transcribed exactly from Ch5C (5C.2,
5C.3.1-5C.3.4). Scoped to the F2 subset per Ch5C's own 5C.7 table:
NUM (plot dims, budget, occupants), MCQ (generic fuzzy match), YES/NO,
and style extraction (Q47/Q48). Scale and multi-select extraction are
explicitly deferred by that same table ("manual MCQ/checkbox UI
instead") — not built here.
"""

MASTER_SYSTEM_PROMPT = """You are ArchAI's data extraction agent. Your job is to extract structured information
from a user's conversational message in the context of a home design project.

RULES:
1. Return ONLY valid JSON. Never return prose, explanations, or markdown.
2. For every extracted field, include a confidence score: HIGH (>85%), MED (60-85%), LOW (<60%).
3. If you cannot extract a value with at least LOW confidence, return null for that field.
4. The user may write in English, Hindi, or Gujarati. Handle all three.
5. Indian number formats: 'lakh' = 100,000. '1.5 crore' = 15,000,000. '45L' = 4,500,000.
6. Indian measurement: '1 gaj' = 0.836 sqm. '1 sq yard' = 0.836 sqm. '1 sqft' = 0.0929 sqm.
7. Dimensions in feet: multiply by 0.3048 to get metres.
8. Never invent values. Never guess beyond LOW confidence.
9. If the user expresses uncertainty ('I think', 'maybe', 'not sure'), lower confidence to MED or LOW.
10. Return only the fields relevant to the extraction task specified in the user prompt."""


def build_plot_dimensions_prompt(user_message: str) -> str:
    return f"""TASK: Extract plot length and width from the user's message.
The user may give dimensions in: feet, metres, gaj, sq yards, or as a total area.
If units are ambiguous, flag unit_ambiguous: true.

EXAMPLES:
User: '30 by 45'         -> {{length_raw:30, width_raw:45, unit:'unknown', unit_ambiguous:true, confidence:'LOW'}}
User: '30 x 45 feet'     -> {{length_m:9.14, width_m:13.72, unit:'feet', unit_ambiguous:false, confidence:'HIGH'}}
User: '12 by 18 metre'   -> {{length_m:12, width_m:18, unit:'metres', unit_ambiguous:false, confidence:'HIGH'}}
User: '120 gaj'          -> {{area_sqm:100.3, unit:'gaj', unit_ambiguous:false, shape_unknown:true, confidence:'MED'}}
User: 'teen hazaar sqft' -> {{area_sqft:3000, unit:'sqft', unit_ambiguous:false, shape_unknown:true, confidence:'HIGH'}}

OUTPUT FORMAT:
{{
  "length_m": number | null,
  "width_m": number | null,
  "length_raw": number | null,
  "width_raw": number | null,
  "area_sqm": number | null,
  "area_sqft": number | null,
  "unit": "feet" | "metres" | "gaj" | "sqft" | "unknown",
  "unit_ambiguous": boolean,
  "shape_unknown": boolean,
  "confidence": "HIGH" | "MED" | "LOW"
}}

USER MESSAGE: {user_message}"""


def build_budget_prompt(user_message: str) -> str:
    return f"""TASK: Extract the construction budget from the user's message.
The budget may be expressed in: numbers, lakhs, crores, or a range.

EXAMPLES:
User: '45 lakh'                -> {{amount_inr:4500000, is_range:false, flexibility:null, confidence:'HIGH'}}
User: 'between 40 and 60'      -> {{amount_inr:5000000, range_min:4000000, range_max:6000000, is_range:true, confidence:'HIGH'}}
User: '1.5 crore'              -> {{amount_inr:15000000, is_range:false, confidence:'HIGH'}}
User: '45L'                    -> {{amount_inr:4500000, is_range:false, confidence:'HIGH'}}
User: 'not too much'           -> {{amount_inr:null, is_range:false, confidence:'LOW'}}
User: 'chahiye koi 50-60 lakh' -> {{amount_inr:5500000, range_min:5000000, range_max:6000000, is_range:true, confidence:'HIGH'}}

OUTPUT FORMAT:
{{
  "amount_inr": number | null,
  "range_min": number | null,
  "range_max": number | null,
  "is_range": boolean,
  "flexibility_hint": "strict" | "flexible" | null,
  "confidence": "HIGH" | "MED" | "LOW"
}}

USER MESSAGE: {user_message}"""


def build_occupants_prompt(user_message: str) -> str:
    return f"""TASK: Extract total occupant count and age group composition.
Age groups: child (under 13), teen (13-17), adult (18-59), elderly (60+).

EXAMPLES:
User: 'We are 4 - me, wife, one kid, mom'
-> {{total:4, age_groups:['adult','adult','child','elderly'], has_elderly:true, confidence:'HIGH'}}

User: 'just the two of us for now'
-> {{total:2, age_groups:['adult','adult'], has_elderly:false, confidence:'HIGH'}}

OUTPUT FORMAT:
{{
  "total": number | null,
  "age_groups": string[],
  "has_elderly": boolean,
  "has_children": boolean,
  "has_teens": boolean,
  "confidence": "HIGH" | "MED" | "LOW"
}}

USER MESSAGE: {user_message}"""


def build_mcq_prompt(option_list: list[str], user_message: str) -> str:
    return f"""TASK: Match the user's message to one of the following options.
Options: {option_list}

RULES:
- Match the INTENT, not the exact words.
- If the user's answer clearly matches one option, return that option with HIGH confidence.
- If it could be two options, return the closer match with MED confidence.
- If the user says 'I don't know' or equivalent, return null with LOW confidence.
- The user may answer in English, Hindi, or Gujarati.

OUTPUT FORMAT:
{{
  "value": string | null,
  "confidence": "HIGH" | "MED" | "LOW",
  "raw_match": string
}}

USER MESSAGE: {user_message}"""


def build_yes_no_prompt(question_text: str, user_message: str) -> str:
    return f"""TASK: Determine if the user's answer is YES or NO to the question: {question_text}

RULES:
- YES includes: yes, yep, yeah, sure, of course, definitely, haan, ha
- NO includes: no, nope, not needed, skip, we don't, nahi, na
- MAYBE/UNCERTAIN: maybe, probably, I think so, I'm not sure -> return null with MED confidence and flag needs_clarification:true
- Future tense ('will get', 'planning to') -> treat as YES
- Negative with exception ('no but we might later') -> return NO with note future_possible:true

OUTPUT FORMAT:
{{
  "value": true | false | null,
  "confidence": "HIGH" | "MED" | "LOW",
  "needs_clarification": boolean,
  "future_possible": boolean
}}

USER MESSAGE: {user_message}
QUESTION: {question_text}"""


STYLE_ARCHETYPES = [
    "warm_contemporary", "modern_minimal", "indian_traditional", "scandinavian",
    "indo_contemporary", "rustic_modern", "colonial", "eclectic",
    "luxury_modern", "budget_neutral",
]


def build_style_prompt(user_message: str) -> str:
    return f"""TASK: Extract interior design style signals from the user's description.

STYLE ARCHETYPES:
  {', '.join(STYLE_ARCHETYPES)}

SIGNAL DIMENSIONS to extract:
  - colour_temperature: warm | cool | neutral | mixed
  - space_feeling: cosy | open | grand | intimate | bright
  - ornamentation: minimal | moderate | heavy | eclectic
  - material_mood: natural | synthetic | mixed | premium | rustic
  - light_preference: bright | moody | balanced

OUTPUT FORMAT:
{{
  "archetype": string,
  "colour_temperature": string,
  "space_feeling": string,
  "ornamentation": string,
  "material_mood": string,
  "light_preference": string,
  "reference_media": string | null,
  "reference_place": string | null,
  "key_words": string[],
  "confidence": "HIGH" | "MED" | "LOW"
}}

USER MESSAGE: {user_message}"""
