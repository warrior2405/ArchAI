"""
The core conversation endpoint.

What's real as of Phase 3: which question gets asked next is now
driven by the actual state machine (app/conversation_engine.py) —
walking through S1-S8 in the right order, correctly applying the 8
skip rules and 8 conditional triggers from question_bank.py. This
replaces the Phase 2 fixed-echo placeholder.

What's still a placeholder: the user's answer is stored as raw text
but NOT parsed into the UPP. `extracted_data` and `extraction_
confidence` stay null on every user message. That means the state
machine will keep re-asking the same question turn after turn right
now, since nothing is writing to project.upp yet — that's expected
and correct given what's built so far, not a bug. Phase 4 (Ollama
extraction) is what turns a user's free-text reply into a UPP update;
until then this endpoint proves the question *sequencing* is right,
not the full loop.

The assistant message's `question_code` is set to whichever question
was just asked — this is what Phase 4 will use to know which UPP
field a given user reply is answering.
"""
import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Project, ConversationSession, ConversationMessage
from app.schemas import MessageIn, ConversationTurnOut
from app.question_bank import ConvState
from app.conversation_engine import decide_next_step

router = APIRouter(prefix="/projects", tags=["messages"])


def _get_or_create_active_session(db: Session, project: Project) -> ConversationSession:
    session = (
        db.query(ConversationSession)
        .filter(ConversationSession.project_id == project.id, ConversationSession.status == "active")
        .order_by(ConversationSession.started_at.desc())
        .first()
    )
    if session is None:
        session = ConversationSession(project_id=project.id)
        db.add(session)
        db.flush()
    return session


def _asked_question_codes(db: Session, session: ConversationSession) -> set[str]:
    rows = (
        db.query(ConversationMessage.question_code)
        .filter(
            ConversationMessage.session_id == session.id,
            ConversationMessage.role == "assistant",
            ConversationMessage.question_code.isnot(None),
        )
        .all()
    )
    return {r[0] for r in rows}


@router.post("/{project_id}/messages", response_model=ConversationTurnOut, status_code=201)
def post_message(project_id: uuid.UUID, body: MessageIn, db: Session = Depends(get_db)):
    project = db.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    session = _get_or_create_active_session(db, project)

    user_msg = ConversationMessage(
        session_id=session.id,
        project_id=project.id,
        role="user",
        content=body.content,
        # PLACEHOLDER — Phase 4 (Ollama) fills extracted_data and
        # extraction_confidence, and is what would actually write the
        # answer into project.upp. Neither happens yet.
    )
    db.add(user_msg)

    state = ConvState(session.current_phase)
    asked_codes = _asked_question_codes(db, session)
    decision = decide_next_step(state, project.upp, asked_codes)

    if decision.state_advanced:
        session.current_phase = decision.new_state.value

    if decision.reached_confirmation:
        assistant_content = (
            "I have everything I need to get started on your home layout. "
            "(Confirmation Form itself is Phase 5 — not built yet.)"
        )
        question_code = None
    elif decision.question is not None:
        assistant_content = decision.question.text
        question_code = decision.question.code
    else:
        # S0 with nothing to ask yet, or LOCKED — shouldn't normally
        # surface via this endpoint, but fail safe rather than crash.
        assistant_content = "..."
        question_code = None

    assistant_msg = ConversationMessage(
        session_id=session.id,
        project_id=project.id,
        role="assistant",
        content=assistant_content,
        question_code=question_code,
    )
    db.add(assistant_msg)

    db.commit()
    db.refresh(user_msg)
    db.refresh(assistant_msg)
    db.refresh(project)

    return ConversationTurnOut(
        user_message=user_msg,
        assistant_message=assistant_msg,
        project=project,
    )
