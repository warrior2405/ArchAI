"""Demo API: plot details in, floor plans and structural BOQ out.

No database, login or LLM. Run from the backend folder:
    uvicorn demo_api:app --reload
"""
from dataclasses import asdict
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from app.engine.pipeline import run_track_a_pipeline
from scripts.seed_boq_rates import RATES

app = FastAPI(title="ArchAI demo")


class PlotInput(BaseModel):
    width_m: float = Field(18.0, ge=6, le=40)
    length_m: float = Field(12.0, ge=6, le=40)
    bedrooms: int = Field(3, ge=1, le=5)
    bathrooms: int = Field(2, ge=1, le=4)


@app.get("/")
def page():
    return FileResponse(Path(__file__).with_name("demo.html"))


@app.post("/generate")
def generate(data: PlotInput):
    upp = {
        "plot": {"width_m": data.width_m, "length_m": data.length_m, "sbc_kpa": 150},
        "building": {"floor_count": 2, "provision_extra_floor": True},
        "rooms": {"bedroom_count": data.bedrooms, "bathroom_count": data.bathrooms},
        "parking": {"type": "stilt"},
    }
    result = run_track_a_pipeline(
        upp=upp, city="Ahmedabad",
        front_setback_m=3.0, rear_setback_m=1.5, side_setback_m=1.5,
        fsi_base=1.8, seismic_zone="III", boq_rates=RATES,
    )
    # A cost for a house whose rooms do not fit is meaningless.
    fits = not any("could not place" in w for w in result.warnings)
    return {
        "status": result.status,
        "warnings": result.warnings,
        "checks": [asdict(r) for r in result.rule_results],
        "drawings": result.svg_files,
        "boq": asdict(result.boq) if result.boq and fits else None,
        "note": "Preliminary estimate using illustrative rates. Not for construction.",
    }
