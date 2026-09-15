"""
Project creation, retrieval, and guest -> account attachment.

Guest-session model (build plan Phase 0 note, restated here since it
governs this router's shape): a project row can exist with
`user_id = null` from the moment a conversation starts. There's no
separate guest-session table to migrate from — attaching an account
later is just an UPDATE on the same row.
"""
import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user_id
from app.models import Project
from app.schemas import ProjectCreate, ProjectOut

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("", response_model=ProjectOut, status_code=201)
def create_project(
    body: ProjectCreate,
    db: Session = Depends(get_db),
    user_id: uuid.UUID | None = Depends(get_current_user_id),
):
    """Works for both a guest (no X-User-Id header) and a logged-in
    user. Ahmedabad-only per the locked scope — a non-Ahmedabad city
    is rejected now rather than silently accepted and failing later
    in Track A."""
    if body.city != "Ahmedabad":
        raise HTTPException(
            status_code=400,
            detail="Only Ahmedabad is in scope for this build (build plan Section 3).",
        )
    project = Project(city=body.city, user_id=user_id, upp={})
    db.add(project)
    db.commit()
    db.refresh(project)
    return project


@router.get("/{project_id}", response_model=ProjectOut)
def get_project(project_id: uuid.UUID, db: Session = Depends(get_db)):
    project = db.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@router.post("/{project_id}/attach-user", response_model=ProjectOut)
def attach_user_to_project(    project_id: uuid.UUID,
    db: Session = Depends(get_db),
    user_id: uuid.UUID | None = Depends(get_current_user_id),
):
    """Called right after verify-otp succeeds, to convert a guest
    project into an account-owned one. Refuses to steal an existing
    guest project that already belongs to someone else."""
    if user_id is None:
        raise HTTPException(status_code=401, detail="X-User-Id header required")
    project = db.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    if project.user_id is not None and project.user_id != user_id:
        raise HTTPException(status_code=403, detail="Project already belongs to another account")
    project.user_id = user_id
    db.commit()
    db.refresh(project)
    return project


@router.get("", response_model=list[ProjectOut])
def list_my_projects(
    db: Session = Depends(get_db),
    user_id: uuid.UUID | None = Depends(get_current_user_id),
):
    if user_id is None:
        raise HTTPException(status_code=401, detail="X-User-Id header required")
    return db.query(Project).filter(Project.user_id == user_id).order_by(Project.created_at.desc()).all()


@router.post("/{project_id}/dev-seed-golden", response_model=ProjectOut)
def dev_seed_golden_project(project_id: uuid.UUID, db: Session = Depends(get_db)):
    """DEV/DEMO CONVENIENCE ONLY — not part of the real product flow.

    Populating a UPP normally takes ~100 real conversation turns
    through Phase 3/4 (the state machine + extraction pipeline). For
    demoing or manually testing the frontend's drawing viewer and BOQ
    display (Step 9) without sitting through that full conversation
    every time, this overwrites a project's UPP directly with the
    golden project fixture (scripts/seed_golden_project.py) — the
    same fixture every phase has been tested against since Phase 0.

    This is NOT how a real user's project ever gets populated, and
    isn't meant to be. If this build ever moves past the college-
    capstone stage (build plan Section 1), this endpoint should be
    removed rather than access-controlled — it has no legitimate
    place in a product where UPP data is supposed to come only from
    a real conversation.
    """
    project = db.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    from scripts.seed_golden_project import GOLDEN_PROJECT_UPP
    project.upp = GOLDEN_PROJECT_UPP
    from sqlalchemy.orm.attributes import flag_modified
    flag_modified(project, "upp")
    db.commit()
    db.refresh(project)
    return project
