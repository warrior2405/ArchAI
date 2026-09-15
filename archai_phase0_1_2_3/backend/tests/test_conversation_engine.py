"""
Phase 3 tests — the state machine, tested in isolation, no HTTP/DB.
"""
from app.question_bank import ConvState, QUESTION_BY_CODE
from app.conversation_engine import (
    get_next_question, is_state_complete, decide_next_step, applicable_questions,
)


def test_empty_upp_asks_q1_first():
    q = get_next_question(ConvState.S1, {}, set())
    assert q.code == "Q1"


def test_s1_completes_after_name_and_city():
    upp = {"user": {"name": "Raju"}, "plot": {"city": "Ahmedabad", "area_locality": "Satellite"}}
    assert is_state_complete(ConvState.S1, upp, set())


def test_s1_incomplete_with_only_name():
    upp = {"user": {"name": "Raju"}}
    assert not is_state_complete(ConvState.S1, upp, set())
    q = get_next_question(ConvState.S1, upp, set())
    assert q.code == "Q2"


def test_skip_rule_q6_removes_q100_from_s7_trigger():
    """No elderly -> Q100 never gets offered, even in S7."""
    upp = {"family": {"has_elderly": False, "has_differently_abled": False}}
    q = get_next_question(ConvState.S7, upp, set())
    # Q100 shouldn't surface since its trigger condition never fires
    # and there's no elderly family member.
    assert q is None or q.code != "Q100"


def test_conditional_q100_triggers_when_elderly_confirmed():
    upp = {"family": {"has_elderly": True}}
    # S7's normal Q70-Q99 aren't in this UPP either, so the first
    # question returned will be an unanswered S7 question, not
    # necessarily Q100 yet — but Q100 must appear once S7's own
    # questions are exhausted.
    applicable = applicable_questions(ConvState.S7, upp)
    # simulate all S7 base questions already asked/answered
    asked = {q.code for q in applicable}
    q = get_next_question(ConvState.S7, upp, asked)
    assert q is not None
    assert q.code == "Q100"


def test_skip_rule_q63_skips_entire_vastu_block():
    upp = {"preferences": {"vastu_compliance_level": "not_important"}}
    applicable = applicable_questions(ConvState.S6, upp)
    codes = {q.code for q in applicable}
    # Q63 itself stays (it's the trigger, must be answered first),
    # but Q64-Q69 should all be filtered out.
    assert "Q63" in codes
    for n in range(64, 70):
        assert f"Q{n}" not in codes


def test_vastu_block_fully_skipped_advances_past_s6():
    """Once Q63 is answered as 'not_important', S6 should have
    nothing left to ask and the engine should advance straight to S7."""
    upp = {"preferences": {"vastu_compliance_level": "not_important"}}
    decision = decide_next_step(ConvState.S6, upp, set())
    assert decision.new_state != ConvState.S6
    assert decision.state_advanced is True


def test_decide_next_step_returns_question_when_available():
    decision = decide_next_step(ConvState.S1, {}, set())
    assert decision.question is not None
    assert decision.question.code == "Q1"
    assert decision.state_advanced is False


def test_fresh_session_at_s0_advances_to_s1_and_asks_q1():
    """Regression test for a real bug: S0 was originally excluded from
    the state-advancement loop, so a session starting at S0 (every
    session's actual starting state, per the DB default) could never
    advance past greeting at all. Caught via the real API, fixed here
    at the engine level too."""
    decision = decide_next_step(ConvState.S0, {}, set())
    assert decision.new_state == ConvState.S1
    assert decision.state_advanced is True
    assert decision.question is not None
    assert decision.question.code == "Q1"


def test_reaches_confirmation_when_everything_answered():
    """A UPP with every non-conditional field populated and every
    question already marked asked should walk all the way to S8
    without asking anything further."""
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
        for field in q.upp_field.split(","):
            field = field.strip()
            if not field or "[]" in field:
                continue
            set_dotted(upp, field, "placeholder")

    # Force every skip-rule trigger condition to actually resolve to
    # "skip" so nothing downstream is left dangling expecting a real
    # value where we set a placeholder string.
    upp["family"]["has_elderly"] = False
    upp["family"]["has_differently_abled"] = False
    upp["preferences"]["vastu_compliance_level"] = "not_important"

    asked_all = {q.code for q in QUESTION_BANK}
    decision = decide_next_step(ConvState.S1, upp, asked_all)
    assert decision.reached_confirmation is True
    assert decision.new_state == ConvState.S8
