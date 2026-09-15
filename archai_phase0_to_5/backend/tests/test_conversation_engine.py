"""
Phase 3 tests — the state machine, tested in isolation, no HTTP/DB.

Gating is purely UPP-driven (see conversation_engine.py's module
docstring for why an earlier asked_codes-based mechanism was removed
after it caused silent data loss) — every test here reflects that.
"""
from app.question_bank import ConvState, QUESTION_BY_CODE
from app.conversation_engine import (
    get_next_question, is_state_complete, decide_next_step, applicable_questions,
)


def test_empty_upp_asks_q1_first():
    q = get_next_question(ConvState.S1, {})
    assert q.code == "Q1"


def test_s1_completes_after_name_and_city():
    upp = {"user": {"name": "Raju"}, "plot": {"city": "Ahmedabad", "area_locality": "Satellite"}}
    assert is_state_complete(ConvState.S1, upp)


def test_s1_incomplete_with_only_name():
    upp = {"user": {"name": "Raju"}}
    assert not is_state_complete(ConvState.S1, upp)
    q = get_next_question(ConvState.S1, upp)
    assert q.code == "Q2"


def test_unanswered_question_is_asked_again_not_silently_skipped():
    """Regression test for the real bug this replaced: a question that
    was previously asked but never got a usable answer (e.g. extraction
    failed) must be offered again, not silently treated as done. Since
    gating is now purely UPP-driven, simply not having a value is
    itself sufficient to keep asking — there's no separate 'already
    asked' state that could mask this."""
    upp = {"user": {"name": "Raju"}}  # Q2 was 'asked' in spirit; never answered
    q = get_next_question(ConvState.S1, upp)
    assert q.code == "Q2"
    q_again = get_next_question(ConvState.S1, upp)  # calling again changes nothing
    assert q_again.code == "Q2"


def test_skip_rule_q6_removes_q100_from_s7_trigger():
    """No elderly -> Q100 never gets offered, even in S7."""
    upp = {"family": {"has_elderly": False, "has_differently_abled": False}}
    q = get_next_question(ConvState.S7, upp)
    assert q is None or q.code != "Q100"


def test_conditional_q100_triggers_when_elderly_confirmed():
    """Once every S7 base question is ANSWERED (not just 'asked'),
    the elderly-triggered conditional Q100 must surface next."""
    upp = {"family": {"has_elderly": True}}
    applicable = applicable_questions(ConvState.S7, upp)

    def set_dotted(d, dotted, value):
        parts = dotted.split(".")
        node = d
        for p in parts[:-1]:
            node = node.setdefault(p, {})
        node[parts[-1]] = value

    for q in applicable:
        for f in q.upp_field.split(","):
            f = f.strip().removesuffix("[]")
            if f:
                set_dotted(upp, f, "placeholder")

    q = get_next_question(ConvState.S7, upp)
    assert q is not None
    assert q.code == "Q100"


def test_skip_rule_q63_skips_entire_vastu_block():
    upp = {"preferences": {"vastu_compliance_level": "not_important"}}
    applicable = applicable_questions(ConvState.S6, upp)
    codes = {q.code for q in applicable}
    assert "Q63" in codes
    for n in range(64, 70):
        assert f"Q{n}" not in codes


def test_vastu_block_fully_skipped_advances_past_s6():
    """Once Q63 is answered as 'not_important', S6 should have
    nothing left to ask and the engine should advance straight to S7."""
    upp = {"preferences": {"vastu_compliance_level": "not_important"}}
    decision = decide_next_step(ConvState.S6, upp)
    assert decision.new_state != ConvState.S6
    assert decision.state_advanced is True


def test_decide_next_step_returns_question_when_available():
    decision = decide_next_step(ConvState.S1, {})
    assert decision.question is not None
    assert decision.question.code == "Q1"
    assert decision.state_advanced is False


def test_fresh_session_at_s0_advances_to_s1_and_asks_q1():
    """Regression test for a real bug: S0 was originally excluded from
    the state-advancement loop, so a session starting at S0 (every
    session's actual starting state, per the DB default) could never
    advance past greeting at all. Caught via the real API, fixed here
    at the engine level too."""
    decision = decide_next_step(ConvState.S0, {})
    assert decision.new_state == ConvState.S1
    assert decision.state_advanced is True
    assert decision.question is not None
    assert decision.question.code == "Q1"


def test_reaches_confirmation_when_everything_answered():
    """A UPP with every non-conditional field populated should walk
    all the way to S8 without asking anything further."""
    from app.question_bank import QUESTION_BANK

    upp = {}
    def set_dotted(d, dotted, value):
        parts = dotted.split(".")
        node = d
        for p in parts[:-1]:
            node = node.setdefault(p, {})
        node[parts[-1]] = value

    for q in QUESTION_BANK:
        if q.phase == "COND":
            continue
        for f in q.upp_field.split(","):
            f = f.strip()
            if not f:
                continue
            is_array = f.endswith("[]")
            f = f.removesuffix("[]")
            set_dotted(upp, f, ["placeholder"] if is_array else "placeholder")

    upp["family"]["has_elderly"] = False
    upp["family"]["has_differently_abled"] = False
    upp["preferences"]["vastu_compliance_level"] = "not_important"
    # Explicitly set every other conditional-trigger field to a value
    # that does NOT fire its trigger, so this really is "everything
    # answered, no conditionals apply" rather than accidentally
    # leaving one triggered (as Q103/solar did on the first pass of
    # writing this fix) or type-mismatched (floor_count as a string
    # would break Q104's `>= 3` comparison).
    upp["lifestyle"]["hobby_spaces"] = []
    upp["mep"]["solar_provision"] = "none"
    upp["building"]["floor_count"] = 2
    upp["parking"]["type"] = "none"
    upp["plot"]["flood_risk"] = False
    upp["plot"]["adjacent_structures"] = "standalone"

    decision = decide_next_step(ConvState.S1, upp)
    assert decision.reached_confirmation is True
    assert decision.new_state == ConvState.S8
