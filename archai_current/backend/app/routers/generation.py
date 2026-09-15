"""
Phase 6 — the generation endpoint. Runs the Track A pipeline against a
confirmed project's UPP, using CountryStandards for the setback/FSI/
seismic inputs Track A needs but doesn't own itself (same pattern
already used by confirmation.py and structural_constants.py).

Only runs against CONFIRMED projects — generating drawings for an
unconfirmed project would mean fields could still change out from
under a drawing set that's supposed to be locked. This isn't a new
design decision, it's what Phase 5's whole confirm/lock mechanism was
for.
"""
import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.orm.attributes import flag_modified

from app.database import get_db
from app.models import Project, CountryStandards, BoqRate
from app.engine.pipeline import run_track_a_pipeline
from app.track_b_report import generate_report

router = APIRouter(prefix="/projects", tags=["generation"])


@router.post("/{project_id}/generate")
def generate_drawings(project_id: uuid.UUID, db: Session = Depends(get_db)):
    project = db.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    if project.status != "confirmed":
        raise HTTPException(status_code=400, detail={
            "message": "Project must be confirmed before generation.",
            "current_status": project.status,
        })

    standards = db.query(CountryStandards).filter(CountryStandards.city == project.city).first()
    if standards is None:
        raise HTTPException(status_code=500, detail=f"No CountryStandards seeded for city '{project.city}'.")

    boq_rate_rows = db.query(BoqRate).filter(BoqRate.city == project.city).all()
    boq_rates = {r.item_code: r.rate_inr for r in boq_rate_rows}

    project.status = "generating"
    db.commit()

    try:
        result = run_track_a_pipeline(
            upp=project.upp, city=project.city,
            front_setback_m=standards.front_setback_m, rear_setback_m=standards.rear_setback_m,
            side_setback_m=standards.side_setback_m, fsi_base=standards.fsi_base,
            seismic_zone=standards.seismic_zone,
            project_name=project.upp.get("user", {}).get("name", "ArchAI Project"),
            boq_rates=boq_rates,
        )
    except Exception as e:
        project.status = "failed"
        db.commit()
        raise HTTPException(status_code=500, detail=f"Generation failed unexpectedly: {e}")

    if result.status == "halted":
        project.status = "failed"
        db.commit()
        return {
            "status": "halted",
            "rule_results": [{"rule_code": r.rule_code, "severity": r.severity, "message": r.message}
                              for r in result.rule_results if r.severity == "HALT"],
        }

    project.status = "generated"

    report = generate_report(
        upp=project.upp, city=project.city, jurisdiction=standards.jurisdiction,
        seismic_zone=standards.seismic_zone, front_setback_m=standards.front_setback_m,
        side_setback_m=standards.side_setback_m, rear_setback_m=standards.rear_setback_m,
        pipeline_result=result, drawing_codes=list(result.svg_files.keys()), client=None,
    )

    engine_output = {
        "svg_files": result.svg_files,
        "warnings": result.warnings,
        "built_up_area_sqm": result.built_up_area_sqm,
        "rule_results": [{"rule_code": r.rule_code, "severity": r.severity, "message": r.message}
                          for r in result.rule_results],
        "boq": {
            "items": [{"item_code": i.item_code, "description": i.description, "unit": i.unit,
                       "quantity": i.quantity, "rate_inr": i.rate_inr, "amount_inr": i.amount_inr}
                      for i in result.boq.items],
            "total_estimate_inr": result.boq.total_estimate_inr,
            "missing_rates": result.boq.missing_rates,
        } if result.boq else None,
        "report": report.to_dict(),
    }
    project.upp = {**project.upp, "_engine_output": engine_output}
    flag_modified(project, "upp")
    db.commit()
    db.refresh(project)

    return {
        "status": "success",
        "drawings": list(result.svg_files.keys()),
        "warnings": result.warnings,
        "built_up_area_sqm": result.built_up_area_sqm,
        "boq_total_estimate_inr": result.boq.total_estimate_inr if result.boq else None,
        "report_word_count": report.total_word_count,
    }


@router.get("/{project_id}/boq")
def get_boq(project_id: uuid.UUID, db: Session = Depends(get_db)):
    project = db.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    engine_output = project.upp.get("_engine_output")
    if engine_output is None or engine_output.get("boq") is None:
        raise HTTPException(status_code=404, detail="No BOQ generated for this project yet.")

    return engine_output["boq"]


@router.get("/{project_id}/report")
def get_report(project_id: uuid.UUID, db: Session = Depends(get_db)):
    project = db.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    engine_output = project.upp.get("_engine_output")
    if engine_output is None or engine_output.get("report") is None:
        raise HTTPException(status_code=404, detail="No report generated for this project yet.")

    return engine_output["report"]


@router.get("/{project_id}/report/pdf")
def get_report_pdf(project_id: uuid.UUID, db: Session = Depends(get_db)):
    project = db.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    engine_output = project.upp.get("_engine_output")
    if engine_output is None or engine_output.get("report") is None:
        raise HTTPException(status_code=404, detail="No report generated for this project yet.")

    from app.report_pdf import generate_report_pdf
    from app.track_b_report import Report, ReportSection
    from app.engine.boq import BoqResult, BoqItem

    report_data = engine_output["report"]
    report = Report(
        sections=[ReportSection(s["code"], s["title"], s["body"], False) for s in report_data["sections"]],
        total_word_count=report_data["total_word_count"],
    )

    boq_data = engine_output.get("boq")
    boq = None
    if boq_data:
        boq = BoqResult(
            items=[BoqItem(i["item_code"], i["description"], "", i["quantity"], i["unit"],
                            i["rate_inr"], i["amount_inr"]) for i in boq_data["items"]],
            total_estimate_inr=boq_data["total_estimate_inr"],
            missing_rates=boq_data["missing_rates"],
        )

    project_name = project.upp.get("user", {}).get("name", "ArchAI Project")
    pdf_bytes = generate_report_pdf(report, engine_output["svg_files"], boq, project_name)

    from fastapi.responses import Response
    return Response(
        content=pdf_bytes, media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="ArchAI_Report_{project_id}.pdf"'},
    )


@router.get("/{project_id}/drawings/{drawing_code}")
def get_drawing(project_id: uuid.UUID, drawing_code: str, db: Session = Depends(get_db)):
    """Returns the raw SVG for one drawing, stored on the project's
    UPP by the /generate call above. A GET (not embedding the SVG in
    the /generate response body's own shape) so the frontend can point
    an <img>/<object> tag straight at this URL later, rather than
    parsing SVG out of JSON."""
    project = db.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    engine_output = project.upp.get("_engine_output")
    if engine_output is None:
        raise HTTPException(status_code=404, detail="No drawings generated for this project yet.")

    svg = engine_output.get("svg_files", {}).get(drawing_code)
    if svg is None:
        raise HTTPException(status_code=404, detail=f"Drawing '{drawing_code}' not found.")

    from fastapi.responses import Response
    return Response(content=svg, media_type="image/svg+xml")
