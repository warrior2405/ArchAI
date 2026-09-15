"""
Phase 3 (state sequencing) + Phase 4 (extraction) — the conversation
state machine.

Pure logic, deliberately independent of FastAPI/SQLAlchemy — this
module takes a state and a UPP dict and decides what happens next. No
HTTP request or DB session needed to verify the state machine's
decisions are correct.

Gating is entirely UPP-driven: a question is "done" exactly when its
mapped UPP field(s) are populated (question_answered()), and "not
done" otherwise — regardless of whether it's been asked before. An
earlier version tracked a separate `asked_codes` set and skipped
re-offering a question once asked, meant to stop a conditional
question from being re-triggered while its answer was still pending.
That turned out to be actively harmful: when extraction genuinely
fails (e.g. the known Q2 multi-field gap — see extraction.py's
docstring), the question would get silently marked "handled" and never
asked again, permanently losing that UPP field for the session with no
error, no follow-up, nothing. question_answered() alone already
produces the correct behavior in both directions — re-ask on failure,
stop once filled — so the redundant tracking was removed rather than
patched. Caught via a live multi-turn run through the real API, not by
a unit test in isolation (same class of bug, same lesson, as the S0
issue from Phase 3: integration runs catch what isolated component
tests structurally cannot).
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


def get_next_question(state: ConvState, upp: dict) -> Optional[Question]:
    """The next unanswered question in this state, or None if the
    state's questions are all answered/skipped (state is complete).
    Purely UPP-driven — see module docstring for why."""
    for q in applicable_questions(state, upp):
        if not question_answered(q, upp):
            return q

    if state == ConvState.S7:
        for trig in CONDITIONAL_TRIGGERS:
            if trig.condition(upp):
                q = QUESTION_BY_CODE[trig.question_code]
                if not question_answered(q, upp):
                    return q

    return None


def is_state_complete(state: ConvState, upp: dict) -> bool:
    return get_next_question(state, upp) is None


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


def decide_next_step(current_state: ConvState, upp: dict) -> EngineDecision:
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
    # It must NOT be excluded here — see the S0 regression test.
    while state not in (ConvState.S8, ConvState.LOCKED):
        question = get_next_question(state, upp)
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
