"""
Phase 5 — the Confirmation Form endpoints (Ch6A).

city, fsi_base, and seismic_zone are looked up from CountryStandards
by the project's city, not stored redundantly — same pattern already
used by structural_constants.py's foundation-type selection in
Phase 1.
"""
import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.orm.attributes import flag_modified

from app.database import get_db
from app.models import Project, CountryStandards
from app.schemas import (
    ConfirmationViewOut, AcknowledgeFlagIn, RequestChangeIn, ChangeRecordOut, ProjectOut,
)
from app.confirmation_form import (
    build_confirmation_view, acknowledge_sanity_flag, confirm_project, request_field_change,
    ConfirmationError, ChangeRequestError,
)

router = APIRouter(prefix="/projects", tags=["confirmation"])


def _get_project_and_standards(db: Session, project_id: uuid.UUID) -> tuple[Project, CountryStandards | None]:
    project = db.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    standards = db.query(CountryStandards).filter(CountryStandards.city == project.city).first()
    return project, standards


@router.get("/{project_id}/confirmation", response_model=ConfirmationViewOut)
def get_confirmation_view(project_id: uuid.UUID, db: Session = Depends(get_db)):
    project, standards = _get_project_and_standards(db, project_id)
    view = build_confirmation_view(
        project.upp, city=project.city,
        fsi_base=standards.fsi_base if standards else None,
        seismic_zone=standards.seismic_zone if standards else None,
    )
    return ConfirmationViewOut(
        fields=[f.__dict__ for f in view.fields],
        seismic_zone=view.seismic_zone,
        sanity_flags=[{"rule_code": f.rule_code, "message": f.message, "severity": f.severity}
                       for f in view.sanity_flags],
        acknowledged_codes=view.acknowledged_codes,
        can_confirm=view.can_confirm,
    )


@router.post("/{project_id}/confirmation/acknowledge", response_model=ConfirmationViewOut)
def acknowledge_flag(project_id: uuid.UUID, body: AcknowledgeFlagIn, db: Session = Depends(get_db)):
    project, standards = _get_project_and_standards(db, project_id)
    project.upp = acknowledge_sanity_flag(project.upp, body.rule_code)
    flag_modified(project, "upp")
    db.commit()
    db.refresh(project)

    view = build_confirmation_view(
        project.upp, city=project.city,
        fsi_base=standards.fsi_base if standards else None,
        seismic_zone=standards.seismic_zone if standards else None,
    )
    return ConfirmationViewOut(
        fields=[f.__dict__ for f in view.fields],
        seismic_zone=view.seismic_zone,
        sanity_flags=[{"rule_code": f.rule_code, "message": f.message, "severity": f.severity}
                       for f in view.sanity_flags],
        acknowledged_codes=view.acknowledged_codes,
        can_confirm=view.can_confirm,
    )


@router.post("/{project_id}/confirm", response_model=ProjectOut)
def confirm(project_id: uuid.UUID, db: Session = Depends(get_db)):
    project, standards = _get_project_and_standards(db, project_id)
    try:
        new_upp = confirm_project(
            project.upp, city=project.city,
            fsi_base=standards.fsi_base if standards else None,
            seismic_zone=standards.seismic_zone if standards else None,
        )
    except ConfirmationError as e:
        raise HTTPException(status_code=400, detail={
            "message": "Cannot confirm — sanity flags must be acknowledged first.",
            "unacknowledged": e.unacknowledged,
        })

    project.upp = new_upp
    flag_modified(project, "upp")
    project.status = "confirmed"
    project.confirmed_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(project)
    return project


@router.post("/{project_id}/fields/{field_path:path}/request-change", response_model=ChangeRecordOut)
def request_change(project_id: uuid.UUID, field_path: str, body: RequestChangeIn, db: Session = Depends(get_db)):
    project = db.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    try:
        new_upp, record = request_field_change(
            project.upp, field_path, body.new_value, payment_confirmed=body.payment_confirmed,
        )
    except ChangeRequestError as e:
        status_code = 403 if e.code == "PERMANENTLY_LOCKED" else 400
        raise HTTPException(status_code=status_code, detail={"code": e.code, "message": e.message})

    project.upp = new_upp
    flag_modified(project, "upp")
    db.commit()
    db.refresh(project)
    return record
