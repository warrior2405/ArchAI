"""
Phase 4 — the extraction pipeline. Ties extraction_prompts.py (what to
ask Ollama), ollama_client.py (how to ask it), extraction_fallback.py
(what to do if it doesn't answer), and unit_conversion.py (cleanup)
together into one entry point: extract_answer().

KNOWN GAP, surfaced rather than papered over: Ch5_Question_Bank (the
source table Phase 3 was built from) does not carry a per-question
option list for MCQ questions — Ch5C's own 5C.3.2 table only documents
option lists for 8 of the bank's 56 MCQ questions (Q5, Q21, Q31, Q36,
Q55, Q63, Q70, Q78). The other 48 have no captured option data
anywhere in what's available. MCQ extraction below only works for
those 8; any other MCQ question returns LOW confidence with a
`"reason": "no_option_list_defined"` note rather than silently
guessing at what the options might be. That data — the missing 48
option lists — has to come from somewhere before those questions can
extract for real; it's not something to reconstruct by assumption the
way Ch14 was, since these are meant to be exact, user-facing choice
labels, not inferred behavior.
"""
import json
import re
from dataclasses import dataclass, field
from typing import Optional

from app.question_bank import Question, QType, get_dotted
from app.extraction_prompts import (
    MASTER_SYSTEM_PROMPT,
    build_plot_dimensions_prompt, build_budget_prompt, build_occupants_prompt,
    build_mcq_prompt, build_yes_no_prompt, build_style_prompt,
)
from app.extraction_fallback import (
    fallback_plot_dimensions, fallback_budget, fallback_occupants,
    fallback_yes_no, fallback_mcq,
)
from app.ollama_client import OllamaClientProtocol, OllamaUnavailableError

# The 8 MCQ option lists Ch5C's own table documents. See module
# docstring — this is a known, incomplete subset, not the full 56.
KNOWN_MCQ_OPTIONS: dict[str, list[str]] = {
    "Q5": ["residential", "mixed_use_commercial", "mixed_use_rental", "residential_with_home_office"],
    "Q21": ["north", "south", "east", "west", "not_sure"],
    "Q31": ["G0", "G1", "G2", "G3", "G3_plus", "not_sure"],
    "Q36": ["closed", "open", "semi_open"],
    "Q55": ["open", "closed", "semi_open"],
    "Q63": ["strict", "general", "none"],
    "Q70": ["basic", "mid_range", "premium", "luxury"],
    "Q78": ["warm", "cool", "mixed", "ai_recommended"],
}

# Q47/Q48 are the style-extraction questions per Ch5C 5C.3.4 — the
# only FREE-type questions with a defined non-passthrough extractor.
STYLE_QUESTION_CODES = {"Q47", "Q48"}

# NUM questions with a dedicated, named extractor (Ch5C 5C.3.1).
# Every other NUM question falls through to a generic digit extractor.
PLOT_DIMENSION_QUESTIONS = {"Q19"}
BUDGET_QUESTIONS = {"Q44"}
OCCUPANT_QUESTIONS = {"Q3"}


@dataclass
class ExtractionResult:
    field_path: str
    value: Optional[object]
    confidence: str  # 'HIGH' | 'MED' | 'LOW'
    raw: dict = field(default_factory=dict)
    used_fallback: bool = False
    supported: bool = True


def parse_json_response(raw_text: str) -> dict:
    """Strips markdown code fences if present (models often wrap JSON
    in ```json ... ``` even when told not to), then parses. Returns an
    empty dict with confidence LOW on any parse failure rather than
    raising — a malformed model response should degrade to 'couldn't
    extract', not crash the conversation."""
    text = raw_text.strip()
    fence_match = re.match(r"^```(?:json)?\s*(.*?)\s*```$", text, re.DOTALL)
    if fence_match:
        text = fence_match.group(1).strip()
    try:
        return json.loads(text)
    except (json.JSONDecodeError, ValueError):
        return {"confidence": "LOW", "_parse_error": True}


def _apply_area_conversion(extracted: dict) -> dict:
    """Ch5C's pipeline step 6 — fills area_sqm from area_sqft when the
    model returned the raw sqft figure without converting it itself
    (its own 'teen hazaar sqft' example does exactly this)."""
    if extracted.get("area_sqft") is not None and extracted.get("area_sqm") is None:
        from app.unit_conversion import sqft_to_sqm
        extracted = {**extracted, "area_sqm": sqft_to_sqm(extracted["area_sqft"])}
    return extracted


def _extract_via_ollama_or_fallback(
    client: Optional[OllamaClientProtocol],
    build_prompt_fn,
    fallback_fn,
    *prompt_args,
) -> tuple[dict, bool]:
    """Returns (result_dict, used_fallback). Tries Ollama first if a
    client was given; falls back on any failure or if no client was
    provided at all (e.g. tests that want to exercise the fallback
    path directly)."""
    if client is not None:
        try:
            prompt = build_prompt_fn(*prompt_args)
            raw = client.generate(MASTER_SYSTEM_PROMPT, prompt)
            return parse_json_response(raw), False
        except OllamaUnavailableError:
            pass
    return fallback_fn(*prompt_args), True


def extract_answer(
    question: Question,
    user_message: str,
    client: Optional[OllamaClientProtocol] = None,
) -> ExtractionResult:
    """The single entry point messages.py (Phase 4 wiring) calls.
    `client=None` forces the fallback path — used by tests, and by
    messages.py itself whenever Ollama hasn't been configured.

    Named-question routing (plot dims, budget, occupants) is checked
    BEFORE the generic type-based dispatch below, deliberately —
    Ch5_Question_Bank lists Q44 (budget) as type MCQ, but Ch5C built it
    a dedicated numeric extractor (lakh/crore parsing, ranges) with no
    corresponding option list. That's a real inconsistency between the
    two source chapters, same class of issue as the Ch5D conflict-rule-
    count mismatch resolved earlier in this project. Ch5C's dedicated,
    detailed prompt is treated as authoritative for these three
    questions regardless of what QUESTION_BANK's `type` field says."""

    if question.code in PLOT_DIMENSION_QUESTIONS:
        result, used_fb = _extract_via_ollama_or_fallback(
            client, build_plot_dimensions_prompt, fallback_plot_dimensions, user_message
        )
        result = _apply_area_conversion(result)
        return ExtractionResult(question.upp_field, result, result.get("confidence", "LOW"), result, used_fb)

    if question.code in BUDGET_QUESTIONS:
        result, used_fb = _extract_via_ollama_or_fallback(
            client, build_budget_prompt, fallback_budget, user_message
        )
        return ExtractionResult(question.upp_field, result.get("amount_inr"),
                                 result.get("confidence", "LOW"), result, used_fb)

    if question.code in OCCUPANT_QUESTIONS:
        result, used_fb = _extract_via_ollama_or_fallback(
            client, build_occupants_prompt, fallback_occupants, user_message
        )
        return ExtractionResult(question.upp_field, result.get("total"),
                                 result.get("confidence", "LOW"), result, used_fb)

    if question.type == QType.YES_NO:
        result, used_fb = _extract_via_ollama_or_fallback(
            client, build_yes_no_prompt, fallback_yes_no, question.text, user_message
        )
        return ExtractionResult(question.upp_field, result.get("value"),
                                 result.get("confidence", "LOW"), result, used_fb)

    if question.type == QType.MCQ:
        options = KNOWN_MCQ_OPTIONS.get(question.code)
        if options is None:
            return ExtractionResult(question.upp_field, None, "LOW",
                                     {"reason": "no_option_list_defined"}, False, supported=False)
        result, used_fb = _extract_via_ollama_or_fallback(
            client, build_mcq_prompt, fallback_mcq, options, user_message
        )
        return ExtractionResult(question.upp_field, result.get("value"),
                                 result.get("confidence", "LOW"), result, used_fb)

    if question.type == QType.NUM:
        # Generic NUM (e.g. Q33 bedroom count, Q35 bathroom count) —
        # not individually spec'd in Ch5C; a plain digit grab with
        # honest LOW confidence on a miss, same conservative stance
        # as the rest of the fallback module. (Q19/Q44/Q3 are handled
        # above, before this generic type-based branch is ever reached.)
        m = re.search(r"\b(\d{1,2})\b", user_message)
        value = int(m.group(1)) if m else None
        confidence = "MED" if value is not None else "LOW"
        return ExtractionResult(question.upp_field, value, confidence,
                                 {"generic_num": True}, True)

    if question.type == QType.FREE and question.code in STYLE_QUESTION_CODES:
        result, used_fb = _extract_via_ollama_or_fallback(
            client, build_style_prompt, lambda m: {"confidence": "LOW", "archetype": None}, user_message
        )
        return ExtractionResult(question.upp_field, result, result.get("confidence", "LOW"), result, used_fb)

    if question.type == QType.FREE:
        fields = [f.strip() for f in question.upp_field.split(",")]

        if len(fields) > 1:
            # Multi-field FREE question (e.g. Q2 -> 'plot.city,
            # plot.area_locality'). No real NLP available without
            # Ollama, but the common case — a user typing
            # "City, Locality" comma-separated, matching the field
            # count exactly — is cheap to handle honestly rather than
            # leaving the question permanently unanswerable on the
            # fallback path alone (it was, before this: see the git-
            # equivalent history/README note on this exact gap).
            # Anything less tidy than an exact comma-split still
            # correctly falls through to LOW/unsupported below rather
            # than guessing.
            parts = [p.strip() for p in user_message.split(",")]
            if len(parts) == len(fields) and all(parts):
                value = {f.split(".")[-1]: p for f, p in zip(fields, parts)}
                return ExtractionResult(question.upp_field, value, "MED",
                                         {"comma_split_heuristic": True}, True)
            return ExtractionResult(question.upp_field, None, "LOW",
                                     {"reason": "multi_field_free_no_ollama"}, True, supported=False)

        # Single-field factual passthrough (Q1 name, etc.) — no Ollama
        # call needed for something this simple; trimmed raw text at
        # MED confidence, matching the conservative stance used
        # everywhere else in this module.
        value = user_message.strip()
        confidence = "MED" if value else "LOW"
        return ExtractionResult(question.upp_field, value, confidence,
                                 {"passthrough": True}, False)

    # SCALE, MULTI — explicitly deferred per Ch5C 5C.7 ("manual MCQ /
    # checkbox UI instead"). Not attempted here at all.
    return ExtractionResult(question.upp_field, None, "LOW",
                             {"reason": "type_not_supported_in_f2"}, False, supported=False)


def set_dotted(upp: dict, dotted_path: str, value) -> dict:
    """Returns a NEW dict with the value set at the given dotted path
    — never mutates the input in place. Callers must reassign
    `project.upp = set_dotted(...)` (not just call this and discard
    the result) for SQLAlchemy to detect the change; see the note in
    messages.py."""
    import copy
    result = copy.deepcopy(upp)
    parts = dotted_path.split(".")
    node = result
    for part in parts[:-1]:
        node = node.setdefault(part, {})
    node[parts[-1]] = value
    return result


def apply_extraction_to_upp(upp: dict, question: Question, result: ExtractionResult) -> dict:
    """Confidence gating, per Ch5C's pipeline step 9:
    HIGH -> apply directly. MED -> apply, but a real UI would mark it
    provisional (we don't have a provisional-flag column yet — noted,
    not built, since nothing downstream reads it yet either).
    LOW -> never applied; the caller (messages.py) is responsible for
    re-asking instead of advancing.

    Handles both single-field questions (most of them) and multi-field
    ones (e.g. Q19 -> 'plot.length_m, plot.width_m') — for multi-field
    questions, `result.value` (or `result.raw` if value isn't a dict)
    must be a dict whose keys match each field's last path component
    ('length_m' for 'plot.length_m'), which is exactly the shape the
    plot-dimensions extractor produces. If no keys match (e.g. Q2's
    'plot.city, plot.area_locality' against a plain passthrough
    string), nothing gets applied — a known, documented gap, not a
    silent wrong write. See the module docstring."""
    if not result.supported or result.value is None or result.confidence not in ("HIGH", "MED"):
        return upp

    fields = [f.strip().removesuffix("[]") for f in question.upp_field.split(",")]

    if len(fields) == 1:
        return set_dotted(upp, fields[0], result.value)

    source = result.value if isinstance(result.value, dict) else result.raw
    updated = upp
    applied_any = False
    for f in fields:
        key = f.split(".")[-1]
        if isinstance(source, dict) and source.get(key) is not None:
            updated = set_dotted(updated, f, source[key])
            applied_any = True
    return updated if applied_any else upp
