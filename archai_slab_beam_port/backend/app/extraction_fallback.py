"""
Fallback extraction — regex/keyword-based, no LLM involved. Used when
Ollama is unreachable or times out (Ch5C 5C.6: 'fall back to simpler
keyword matching for that field'). Unlike ollama_client.py, this is
fully real and fully tested in this sandbox — no network dependency
at all.

Scoped to exactly the F2 types (Ch5C 5C.7): NUM (plot dims, budget,
occupants), YES/NO, MCQ. No style fallback — style extraction without
an LLM isn't a keyword-matching problem, it's a different problem
entirely; if Ollama is down, a style question just gets LOW confidence
and a follow-up, same as any other genuinely ambiguous answer.

This is deliberately conservative: real user text is messier than any
regex set will fully cover, and returning LOW confidence on a miss is
correct behavior, not a shortcoming to fix by adding more patterns
until it silently guesses wrong instead.
"""
import re

from app.unit_conversion import feet_to_m, gaj_to_sqm, sqft_to_sqm, lakh_to_inr, crore_to_inr

YES_WORDS = {"yes", "yep", "yeah", "sure", "of course", "definitely", "haan", "ha", "hanji"}
NO_WORDS = {"no", "nope", "not needed", "skip", "nahi", "na", "nako"}
MAYBE_WORDS = {"maybe", "probably", "not sure", "i think so", "shayad"}

_NUM_WORDS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
}


def fallback_yes_no(user_message: str) -> dict:
    text = user_message.lower().strip()
    if any(w in text for w in MAYBE_WORDS):
        return {"value": None, "confidence": "MED", "needs_clarification": True, "future_possible": False}
    if any(w in text for w in NO_WORDS):
        future = "later" in text or "not now" in text
        return {"value": False, "confidence": "HIGH", "needs_clarification": False, "future_possible": future}
    if any(w in text for w in YES_WORDS):
        return {"value": True, "confidence": "HIGH", "needs_clarification": False, "future_possible": False}
    return {"value": None, "confidence": "LOW", "needs_clarification": True, "future_possible": False}


def fallback_mcq(option_list: list[str], user_message: str) -> dict:
    text = user_message.lower().strip()
    for option in option_list:
        # match either the raw option token or its words with underscores
        # replaced by spaces (e.g. 'not_important' -> 'not important')
        needle = option.lower().replace("_", " ")
        if needle in text or option.lower() in text:
            return {"value": option, "confidence": "MED", "raw_match": user_message}
    return {"value": None, "confidence": "LOW", "raw_match": user_message}


_DIMENSION_PATTERN = re.compile(
    r"(\d+(?:\.\d+)?)\s*(?:by|x|×)\s*(\d+(?:\.\d+)?)\s*(feet|ft|met(?:re|er)s?|m)?",
    re.IGNORECASE,
)
_AREA_GAJ_PATTERN = re.compile(r"(\d+(?:\.\d+)?)\s*gaj", re.IGNORECASE)
_AREA_SQFT_PATTERN = re.compile(r"(\d+(?:\.\d+)?)\s*(?:sq\s*\.?\s*ft|sqft)", re.IGNORECASE)


def fallback_plot_dimensions(user_message: str) -> dict:
    text = user_message.strip()

    m = _DIMENSION_PATTERN.search(text)
    if m:
        length_raw, width_raw, unit_token = float(m.group(1)), float(m.group(2)), m.group(3)
        if unit_token and unit_token.lower() in ("feet", "ft"):
            return {"length_m": feet_to_m(length_raw), "width_m": feet_to_m(width_raw),
                     "length_raw": None, "width_raw": None, "area_sqm": None, "area_sqft": None,
                     "unit": "feet", "unit_ambiguous": False, "shape_unknown": False, "confidence": "HIGH"}
        if unit_token and unit_token.lower().startswith(("met", "m")):
            return {"length_m": length_raw, "width_m": width_raw,
                     "length_raw": None, "width_raw": None, "area_sqm": None, "area_sqft": None,
                     "unit": "metres", "unit_ambiguous": False, "shape_unknown": False, "confidence": "HIGH"}
        # numbers given, no recognizable unit — exactly Ch5C's own
        # 'unit_ambiguous' example case
        return {"length_m": None, "width_m": None, "length_raw": length_raw, "width_raw": width_raw,
                 "area_sqm": None, "area_sqft": None, "unit": "unknown", "unit_ambiguous": True,
                 "shape_unknown": False, "confidence": "LOW"}

    m = _AREA_GAJ_PATTERN.search(text)
    if m:
        return {"length_m": None, "width_m": None, "length_raw": None, "width_raw": None,
                 "area_sqm": gaj_to_sqm(float(m.group(1))), "area_sqft": None, "unit": "gaj",
                 "unit_ambiguous": False, "shape_unknown": True, "confidence": "MED"}

    m = _AREA_SQFT_PATTERN.search(text)
    if m:
        area_sqft = float(m.group(1))
        return {"length_m": None, "width_m": None, "length_raw": None, "width_raw": None,
                 "area_sqm": sqft_to_sqm(area_sqft), "area_sqft": area_sqft, "unit": "sqft",
                 "unit_ambiguous": False, "shape_unknown": True, "confidence": "MED"}

    return {"length_m": None, "width_m": None, "length_raw": None, "width_raw": None,
            "area_sqm": None, "area_sqft": None, "unit": "unknown", "unit_ambiguous": True,
            "shape_unknown": True, "confidence": "LOW"}


_LAKH_PATTERN = re.compile(r"(\d+(?:\.\d+)?)\s*(?:lakh|lac|l\b)", re.IGNORECASE)
_CRORE_PATTERN = re.compile(r"(\d+(?:\.\d+)?)\s*(?:crore|cr\b)", re.IGNORECASE)
_RANGE_LAKH_PATTERN = re.compile(
    r"(\d+(?:\.\d+)?)\s*(?:-|to| and )\s*(\d+(?:\.\d+)?)\s*(?:lakh|lac)", re.IGNORECASE
)


def fallback_budget(user_message: str) -> dict:
    text = user_message.strip()

    m = _RANGE_LAKH_PATTERN.search(text)
    if m:
        lo, hi = float(m.group(1)), float(m.group(2))
        mid = (lo + hi) / 2
        return {"amount_inr": lakh_to_inr(mid), "range_min": lakh_to_inr(lo), "range_max": lakh_to_inr(hi),
                "is_range": True, "flexibility_hint": None, "confidence": "HIGH"}

    m = _CRORE_PATTERN.search(text)
    if m:
        return {"amount_inr": crore_to_inr(float(m.group(1))), "range_min": None, "range_max": None,
                "is_range": False, "flexibility_hint": None, "confidence": "HIGH"}

    m = _LAKH_PATTERN.search(text)
    if m:
        return {"amount_inr": lakh_to_inr(float(m.group(1))), "range_min": None, "range_max": None,
                "is_range": False, "flexibility_hint": None, "confidence": "HIGH"}

    return {"amount_inr": None, "range_min": None, "range_max": None,
            "is_range": False, "flexibility_hint": None, "confidence": "LOW"}


_OCCUPANT_DIGIT_PATTERN = re.compile(r"\b(\d{1,2})\b")


def fallback_occupants(user_message: str) -> dict:
    text = user_message.lower().strip()

    if "two of us" in text or "just us" in text:
        return {"total": 2, "age_groups": ["adult", "adult"], "has_elderly": False,
                "has_children": False, "has_teens": False, "confidence": "HIGH"}

    m = _OCCUPANT_DIGIT_PATTERN.search(text)
    total = int(m.group(1)) if m else None
    if total is None:
        for word, n in _NUM_WORDS.items():
            if word in text:
                total = n
                break

    has_elderly = any(w in text for w in ("mom", "dad", "mother", "father", "grandmother",
                                           "grandfather", "elderly", "parents"))
    has_children = any(w in text for w in ("kid", "child", "children", "son", "daughter"))

    if total is None:
        return {"total": None, "age_groups": [], "has_elderly": has_elderly,
                "has_children": has_children, "has_teens": False, "confidence": "LOW"}

    return {"total": total, "age_groups": [], "has_elderly": has_elderly,
            "has_children": has_children, "has_teens": False, "confidence": "MED"}
