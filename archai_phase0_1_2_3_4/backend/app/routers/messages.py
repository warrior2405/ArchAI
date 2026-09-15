"""
The core conversation endpoint.

Phase 4 closes the loop Phase 3 left open: the user's answer now
actually gets extracted and written into project.upp (when confidence
is HIGH or MED), which is what makes the state machine stop re-asking
the same question and move on to the next one.

Extraction runs with client=None (forces the regex/keyword fallback
path) rather than a real OllamaClient — this build sandbox has no
network access to a live Ollama instance (see ollama_client.py's
docstring and the build plan's Phase 4 split-of-work note). Wiring in
a real OllamaClient() instead of None is a one-line change once this
runs somewhere with Ollama actually reachable; the pipeline itself
(prompts, parsing, confidence gating, UPP application) is already
built and tested against mocked Ollama-shaped responses.
"""
import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.orm.attributes import flag_modified

from app.database import get_db
from app.models import Project, ConversationSession, ConversationMessage
from app.schemas import MessageIn, ConversationTurnOut
from app.question_bank import ConvState, QUESTION_BY_CODE
from app.conversation_engine import decide_next_step
from app.extraction import extract_answer, apply_extraction_to_upp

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


def _last_asked_question_code(db: Session, session: ConversationSession) -> str | None:
    row = (
        db.query(ConversationMessage.question_code)
        .filter(
            ConversationMessage.session_id == session.id,
            ConversationMessage.role == "assistant",
            ConversationMessage.question_code.isnot(None),
        )
        .order_by(ConversationMessage.created_at.desc())
        .first()
    )
    return row[0] if row else None


@router.post("/{project_id}/messages", response_model=ConversationTurnOut, status_code=201)
def post_message(project_id: uuid.UUID, body: MessageIn, db: Session = Depends(get_db)):
    project = db.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    session = _get_or_create_active_session(db, project)

    # --- Phase 4: extract the answer to whatever was most recently
    # asked in THIS session, before deciding what to ask next.
    pending_code = _last_asked_question_code(db, session)
    extraction_data = None
    extraction_confidence = None

    if pending_code is not None:
        pending_question = QUESTION_BY_CODE.get(pending_code)
        if pending_question is not None:
            result = extract_answer(pending_question, body.content, client=None)
            extraction_data = result.raw
            extraction_confidence = {"HIGH": 1.0, "MED": 0.7, "LOW": 0.3}.get(result.confidence)
            new_upp = apply_extraction_to_upp(project.upp, pending_question, result)
            if new_upp is not project.upp:
                project.upp = new_upp
                flag_modified(project, "upp")  # belt-and-braces alongside the reassignment above

    user_msg = ConversationMessage(
        session_id=session.id,
        project_id=project.id,
        role="user",
        content=body.content,
        question_code=pending_code,
        extracted_data=extraction_data,
        extraction_confidence=extraction_confidence,
    )
    db.add(user_msg)

    state = ConvState(session.current_phase)
    decision = decide_next_step(state, project.upp)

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
