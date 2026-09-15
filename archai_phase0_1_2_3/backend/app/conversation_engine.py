"""
Phase 3 — the conversation state machine.

Pure logic, deliberately independent of FastAPI/SQLAlchemy — this
module takes a state, a UPP dict, and a set of already-asked question
codes, and decides what happens next. That separation is what makes it
testable the way structural_constants.py was in Phase 1: no HTTP
request or DB session needed to verify the state machine's decisions
are correct.

What this does NOT do yet:
- No Ollama extraction. The UPP fields this module checks are assumed
  to already be correctly populated — Phase 4's job is putting them
  there from free-text answers. Until Phase 4 exists, whatever calls
  this module (messages.py) has to populate the UPP some other way
  (tests do this directly).
- No sanity-check enforcement. Ch5B lists a 9-rule Ollama sanity check
  as a gate before S7 -> S8. That's Phase 5 territory (the
  Confirmation Form's own open design question) — S7 here completes
  on question-answering alone, with a TODO marking where the gate
  belongs.
"""
from dataclasses import dataclass
from typing import Optional

from app.question_bank import (
    ConvState, Question, QUESTION_BY_CODE,
    questions_for_state, next_state as _next_state,
    SKIP_RULES, CONDITIONAL_TRIGGERS, get_dotted,
)


def question_answered(q: Question, upp: dict) -> bool:
    """A question can map to more than one UPP field (e.g. Q2 ->
    'plot.city, plot.area_locality', Q92 -> an array field written as
    'mep.cctv_positions[]' in the source table). A question counts as
    answered only when every one of its mapped fields is populated —
    a question half-answered (city given, locality not) still needs
    to be asked again, not skipped."""
    for raw_field in q.upp_field.split(","):
        field = raw_field.strip().removesuffix("[]")
        if get_dotted(upp, field) is None:
            return False
    return True


def _skipped_codes_for_state(upp: dict) -> set[str]:
    """Every question code skipped by a fired rule, regardless of
    which state it belongs to — a rule can target a question in a
    different block than its trigger (e.g. Q16 skips Q19-30)."""
    skipped: set[str] = set()
    for rule in SKIP_RULES:
        trigger_q = QUESTION_BY_CODE[rule.trigger_code]
        if get_dotted(upp, trigger_q.upp_field) is not None and rule.condition(upp):
            skipped.update(rule.skip_codes)
    return skipped


def applicable_questions(state: ConvState, upp: dict) -> list[Question]:
    """This state's questions, minus any skipped by a fired rule,
    in source order."""
    skipped = _skipped_codes_for_state(upp)
    return [q for q in questions_for_state(state) if q.code not in skipped]


def get_next_question(state: ConvState, upp: dict, asked_codes: set[str]) -> Optional[Question]:
    """The next question to ask in this state, or None if the state's
    questions are all answered/skipped (state is complete).

    `asked_codes` matters separately from "answered in UPP": a
    conditional question (Q100-107) that's been asked but the user
    hasn't replied to yet shouldn't be re-triggered, even though its
    UPP field is still empty.
    """
    for q in applicable_questions(state, upp):
        if not question_answered(q, upp) and q.code not in asked_codes:
            return q

    if state == ConvState.S7:
        for trig in CONDITIONAL_TRIGGERS:
            if trig.question_code in asked_codes:
                continue
            if trig.condition(upp):
                q = QUESTION_BY_CODE[trig.question_code]
                if not question_answered(q, upp):
                    return q

    return None


def is_state_complete(state: ConvState, upp: dict, asked_codes: set[str]) -> bool:
    return get_next_question(state, upp, asked_codes) is None


@dataclass(frozen=True)
class EngineDecision:
    """What conversation_engine produces for one turn: either a
    question to ask, or a signal that the current state is done and
    the session should advance (possibly all the way through several
    empty states in a row, e.g. S6 fully skipped)."""
    question: Optional[Question]
    new_state: ConvState
    state_advanced: bool
    reached_confirmation: bool


def decide_next_step(current_state: ConvState, upp: dict, asked_codes: set[str]) -> EngineDecision:
    """The single entry point messages.py calls each turn.

    Advances through states automatically when a state turns out to
    have nothing left to ask (e.g. S6 entirely skipped because
    vastu_compliance_level = 'not_important') — a session should never
    get stuck presenting an empty state to the user.
    """
    state = current_state
    advanced = False

    # S0 (greeting) has no question range — questions_for_state(S0)
    # correctly returns [], so including it in this loop just means
    # it falls through to _next_state() on the first iteration and
    # advances straight to S1, which is exactly what should happen.
    # It must NOT be excluded here (an earlier version excluded it,
    # which meant a session starting fresh at S0 could never advance
    # past greeting at all — caught by
    # test_fresh_project_gets_asked_q1_through_real_api).
    while state not in (ConvState.S8, ConvState.LOCKED):
        question = get_next_question(state, upp, asked_codes)
        if question is not None:
            return EngineDecision(question=question, new_state=state,
                                   state_advanced=advanced, reached_confirmation=False)
        state = _next_state(state)
        advanced = True

    if state == ConvState.S8:
        return EngineDecision(question=None, new_state=state,
                               state_advanced=advanced, reached_confirmation=True)

    # LOCKED only — S8 is handled above, and S0 can no longer reach
    # here (it always advances out of the loop on its first pass).
    return EngineDecision(question=None, new_state=state,
                           state_advanced=advanced, reached_confirmation=False)
