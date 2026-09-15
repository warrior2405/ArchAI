"""
The core conversation endpoint.

What's real in this phase: message storage, conversation-session
lifecycle (create-if-none-active, track last_active_at), and the
request/response contract that Phase 3 (state machine) and Phase 4
(Ollama extraction) will plug into.

What's a placeholder: `assistant_message`'s content. Right now it's a
fixed echo, not a real reply — there's no question bank walk-through
and no extraction yet. That's Phase 3 and Phase 4's job. Building this
endpoint now, with the placeholder clearly marked, means the frontend
(and this router's own tests) can be built against a stable contract
instead of waiting for those phases to exist first.
"""
import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Project, ConversationSession, ConversationMessage
from app.schemas import MessageIn, ConversationTurnOut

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
        db.flush()  # get session.id without a full commit yet
    return session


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
        # question_code, extracted_data, extraction_confidence stay
        # null here — Phase 3 sets question_code, Phase 4 sets the rest.
    )
    db.add(user_msg)

    # --- PLACEHOLDER: Phase 3 (state machine) decides the next question
    # to ask and Phase 4 (Ollama) extracts from body.content into
    # project.upp before this reply gets generated. For now: fixed echo.
    assistant_msg = ConversationMessage(
        session_id=session.id,
        project_id=project.id,
        role="assistant",
        content=f"(placeholder reply — Phase 3/4 not built yet) Got it: \"{body.content}\"",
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
