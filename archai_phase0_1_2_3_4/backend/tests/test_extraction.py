"""
Phase 4 tests — the extraction pipeline.

Includes the build plan's Section 7 regression set: a fixed set of
sample messages with expected extracted values, built from Ch5C's own
canonical examples (the source chapter's documented ground truth, not
invented cases). Run this file against real Ollama output on your own
machine (build plan Section 11's Phase 4 split-of-work note) to check
the model's actual answers match these same expectations — everything
here proves the harness is correct, not that a real model's answers
will be.
"""
import json

import pytest

from app.extraction import extract_answer, apply_extraction_to_upp, parse_json_response, KNOWN_MCQ_OPTIONS
from app.extraction_fallback import fallback_yes_no, fallback_mcq, fallback_plot_dimensions, fallback_budget, fallback_occupants
from app.question_bank import QUESTION_BY_CODE
from app.ollama_client import OllamaUnavailableError


class StubOllamaClient:
    """Returns markdown-fenced JSON, matching how real models often
    respond despite being told not to — the parser has to handle it
    either way."""
    def __init__(self, canned_response: dict):
        self.canned_response = canned_response

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        return "```json\n" + json.dumps(self.canned_response) + "\n```"


class DeadOllamaClient:
    def generate(self, system_prompt: str, user_prompt: str) -> str:
        raise OllamaUnavailableError("simulated timeout")


# ---------------------------------------------------------------------------
# parse_json_response
# ---------------------------------------------------------------------------

def test_parse_strips_markdown_fence():
    raw = '```json\n{"value": true, "confidence": "HIGH"}\n```'
    assert parse_json_response(raw) == {"value": True, "confidence": "HIGH"}


def test_parse_plain_json():
    assert parse_json_response('{"value": 5}') == {"value": 5}


def test_parse_malformed_returns_low_confidence_not_a_crash():
    result = parse_json_response("this is not json at all")
    assert result["confidence"] == "LOW"
    assert result["_parse_error"] is True


# ---------------------------------------------------------------------------
# Section 7 regression set — Ch5C's own canonical examples, fallback path
# ---------------------------------------------------------------------------

PLOT_DIMENSION_CASES = [
    ("30 x 45 feet", {"length_m": 9.14, "width_m": 13.72, "unit": "feet", "confidence": "HIGH"}),
    ("12 by 18 metre", {"length_m": 12.0, "width_m": 18.0, "unit": "metres", "confidence": "HIGH"}),
    ("120 gaj", {"area_sqm": 100.3, "unit": "gaj", "confidence": "MED"}),
]


@pytest.mark.parametrize("message,expected", PLOT_DIMENSION_CASES)
def test_regression_plot_dimensions(message, expected):
    result = fallback_plot_dimensions(message)
    for key, value in expected.items():
        assert result[key] == value, f"{key}: expected {value}, got {result[key]}"


BUDGET_CASES = [
    ("45 lakh", {"amount_inr": 4_500_000, "is_range": False, "confidence": "HIGH"}),
    ("1.5 crore", {"amount_inr": 15_000_000, "is_range": False, "confidence": "HIGH"}),
    ("45L", {"amount_inr": 4_500_000, "is_range": False, "confidence": "HIGH"}),
]


@pytest.mark.parametrize("message,expected", BUDGET_CASES)
def test_regression_budget(message, expected):
    result = fallback_budget(message)
    for key, value in expected.items():
        assert result[key] == value, f"{key}: expected {value}, got {result[key]}"


def test_regression_budget_range():
    result = fallback_budget("chahiye koi 50-60 lakh")
    assert result["is_range"] is True
    assert result["range_min"] == 5_000_000
    assert result["range_max"] == 6_000_000


YES_NO_CASES = [
    ("Yes definitely", True, "HIGH"),
    ("nahi chahiye", False, "HIGH"),
    ("haan, zaroor", True, "HIGH"),
    ("maybe later", None, "MED"),
]


@pytest.mark.parametrize("message,expected_value,expected_confidence", YES_NO_CASES)
def test_regression_yes_no(message, expected_value, expected_confidence):
    result = fallback_yes_no(message)
    assert result["value"] == expected_value
    assert result["confidence"] == expected_confidence


def test_regression_occupants_two_of_us():
    result = fallback_occupants("just the two of us for now")
    assert result["total"] == 2
    assert result["has_elderly"] is False


def test_regression_occupants_with_elderly():
    result = fallback_occupants("We are 4 - me, wife, one kid, mom")
    assert result["total"] == 4
    assert result["has_elderly"] is True
    assert result["has_children"] is True


def test_regression_mcq_orientation():
    options = KNOWN_MCQ_OPTIONS["Q21"]
    result = fallback_mcq(options, "the road is in front facing north")
    assert result["value"] == "north"


# ---------------------------------------------------------------------------
# extract_answer — fallback path, full UPP application
# ---------------------------------------------------------------------------

def test_plot_dimensions_applies_to_both_upp_fields():
    q19 = QUESTION_BY_CODE["Q19"]
    result = extract_answer(q19, "12 by 18 metre")
    upp = apply_extraction_to_upp({}, q19, result)
    assert upp["plot"]["length_m"] == 12.0
    assert upp["plot"]["width_m"] == 18.0


def test_plot_dimensions_ambiguous_unit_not_applied():
    q19 = QUESTION_BY_CODE["Q19"]
    result = extract_answer(q19, "30 by 45")
    assert result.confidence == "LOW"
    upp = apply_extraction_to_upp({}, q19, result)
    assert upp == {}


def test_budget_q44_routes_correctly_despite_bank_typing_it_mcq():
    """Q44 is typed MCQ in Ch5_Question_Bank but Ch5C built it a
    dedicated numeric extractor — this is the resolved inconsistency
    documented in extraction.py's docstring."""
    q44 = QUESTION_BY_CODE["Q44"]
    assert q44.type.value == "MCQ"  # confirms the source inconsistency exists
    result = extract_answer(q44, "45 lakh")
    assert result.value == 4_500_000
    assert result.confidence == "HIGH"


def test_occupants_extracts_scalar_not_whole_dict():
    q3 = QUESTION_BY_CODE["Q3"]
    result = extract_answer(q3, "just the two of us for now")
    assert result.value == 2  # not the full {total, age_groups, ...} dict
    upp = apply_extraction_to_upp({}, q3, result)
    assert upp["family"]["total_occupants"] == 2


def test_mcq_without_known_options_is_honestly_unsupported():
    """Confirms the documented gap: Q10 has no captured option list,
    so extraction correctly refuses to guess rather than silently
    returning a wrong answer."""
    q10 = QUESTION_BY_CODE["Q10"]
    assert q10.type.value == "MCQ"
    result = extract_answer(q10, "anything at all")
    assert result.supported is False
    assert result.confidence == "LOW"


def test_multi_field_free_question_comma_split_heuristic():
    """Q2 ('plot.city, plot.area_locality') has no dedicated Ollama
    prompt or real NLP fallback — but a plain comma-separated answer
    matching the field count is common enough to handle honestly."""
    q2 = QUESTION_BY_CODE["Q2"]
    result = extract_answer(q2, "Ahmedabad, Satellite")
    upp = apply_extraction_to_upp({}, q2, result)
    assert upp["plot"]["city"] == "Ahmedabad"
    assert upp["plot"]["area_locality"] == "Satellite"


def test_multi_field_free_question_unstructured_prose_stays_unsupported():
    """Anything less tidy than an exact comma-split must NOT be
    guessed at — this is the regression test for the real bug where
    Q2 used to get silently marked 'done' without ever being
    answered."""
    q2 = QUESTION_BY_CODE["Q2"]
    result = extract_answer(q2, "the plot is in Satellite area of Ahmedabad city")
    assert result.supported is False
    upp = apply_extraction_to_upp({}, q2, result)
    assert upp == {}


# ---------------------------------------------------------------------------
# Ollama path (mocked) and failover
# ---------------------------------------------------------------------------

def test_mocked_ollama_path_used_when_client_succeeds():
    q6 = QUESTION_BY_CODE["Q6"]
    stub = StubOllamaClient({"value": True, "confidence": "HIGH",
                              "needs_clarification": False, "future_possible": False})
    result = extract_answer(q6, "haan, zaroor", client=stub)
    assert result.value is True
    assert result.used_fallback is False


def test_dead_ollama_client_fails_over_to_regex_fallback():
    q44 = QUESTION_BY_CODE["Q44"]
    result = extract_answer(q44, "45 lakh", client=DeadOllamaClient())
    assert result.value == 4_500_000
    assert result.used_fallback is True


def test_scale_and_multi_types_are_explicitly_unsupported():
    """Per Ch5C 5C.7 F2 scope — deferred to manual UI, not attempted."""
    scale_or_multi = [q for q in QUESTION_BY_CODE.values() if q.type.value in ("SCALE", "MULTI")]
    assert len(scale_or_multi) > 0  # sanity check the bank actually has some
    for q in scale_or_multi:
        result = extract_answer(q, "anything")
        assert result.supported is False
