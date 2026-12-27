"""Demo API: plot details in, floor plans and structural BOQ out.

No database, login or LLM. Run from the backend folder:
    uvicorn demo_api:app --reload
"""
from dataclasses import asdict
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from app.engine.conflicts import find_conflicts
from app.engine.layout_options import best_layouts
from app.engine.room_layout import MIN_AREA_SQM
from app.engine.pipeline import run_track_a_pipeline
from app.engine.svg_generator import generate_floor_plan, generate_site_plan
from scripts.seed_boq_rates import RATES

app = FastAPI(title="ArchAI demo")


class PlotInput(BaseModel):
    width_m: float = Field(18.0, ge=6, le=40)
    length_m: float = Field(12.0, ge=6, le=40)
    bedrooms: int = Field(3, ge=1, le=5)
    bathrooms: int = Field(2, ge=1, le=4)
    cars: int = Field(1, ge=0, le=2)  # Q43
    outdoor: int = Field(1, ge=1, le=3)  # Q53
    dining: int = Field(1, ge=0, le=1)  # Q37, 1 = separate
    pooja: int = Field(0, ge=0, le=1)  # Q38
    utility: int = Field(0, ge=0, le=1)  # Q39
    study: int = Field(0, ge=0, le=1)  # Q40
    store: int = Field(0, ge=0, le=1)  # Q41
    budget: float = Field(45, gt=0)  # lakh rupees
    people: int = Field(4, ge=1, le=20)  # Q3
    growth: int = Field(1, ge=0, le=1)  # Q7
    road: int = Field(0, ge=0, le=3)  # Q21: N, E, S, W
    open_kitchen: int = Field(0, ge=0, le=1)  # Q36
    daily_cooking: int = Field(0, ge=0, le=1)  # Q51
    vastu: int = Field(1, ge=0, le=2)  # Q63


def front_setback(data: PlotInput) -> float:
    # High garden priority keeps 1.5 m more open at the front (demo assumption).
    return 4.5 if data.outdoor == 3 else 3.0


@app.get("/questions.js")
def questions():
    return FileResponse(Path(__file__).with_name("questions.js"))


@app.get("/editor.js")
def editor():
    return FileResponse(Path(__file__).with_name("editor.js"))


@app.get("/")
def page():
    return FileResponse(Path(__file__).with_name("demo.html"))


def make_upp(data: PlotInput):
    return {
        "plot": {"width_m": data.width_m, "length_m": data.length_m, "sbc_kpa": 150},
        "building": {"floor_count": 2, "provision_extra_floor": True},
        "rooms": {
            "bedroom_count": data.bedrooms, "bathroom_count": data.bathrooms,
            "dining": {"combined_with_living": not data.dining},
            "has_pooja_room": bool(data.pooja), "has_utility": bool(data.utility),
            "has_study": bool(data.study), "has_store": bool(data.store),
        },
        "parking": {"type": "stilt" if data.cars else "none", "car_count": data.cars},
    }


def run(data: PlotInput):
    return run_track_a_pipeline(
        upp=make_upp(data), city="Ahmedabad",
        front_setback_m=front_setback(data), rear_setback_m=1.5, side_setback_m=1.5,
        fsi_base=1.8, seismic_zone="III", boq_rates=RATES,
    )


def rooms_fit(result) -> bool:
    return not any("could not place" in w for w in result.warnings)


def suggest_rooms(data: PlotInput):
    """Largest room count on the same plot that fits, dropping bedrooms first."""
    for bathrooms in range(data.bathrooms, 0, -1):
        for bedrooms in range(data.bedrooms, 0, -1):
            option = data.model_copy(update={"bedrooms": bedrooms, "bathrooms": bathrooms})
            result = run(option)
            if result.status == "success" and rooms_fit(result):
                return {"bedrooms": bedrooms, "bathrooms": bathrooms}
    return None


@app.post("/generate")
def generate(data: PlotInput):
    result = run(data)
    # A cost for a house whose rooms do not fit is meaningless.
    fits = rooms_fit(result)
    options = []
    if fits and result.status == "success" and data.cars:
        for score, layout, checks in best_layouts(result.grid, make_upp(data)):
            name = f"Option {len(options) + 1}"
            svg = generate_floor_plan(result.grid, layout, name, "FP_FF", "ArchAI Project")
            options.append({"name": name, "score": score, "checks": checks, "drawing": svg})
    if "SITE" in result.svg_files:
        result.svg_files["SITE"] = generate_site_plan(
            data.width_m, data.length_m, front_setback(data), 1.5, 1.5, "ArchAI Project",
            garden=data.outdoor > 1, cars=data.cars,
        )
    plan = None
    if result.status == "success" and result.ff_layout:
        g = result.grid
        plan = {"width": g.buildable_w, "length": g.buildable_l, "rooms": [
            {"name": r.room_type, "x": r.x_min - g.origin_x, "y": r.y_min - g.origin_y,
             "w": r.x_max - r.x_min, "h": r.y_max - r.y_min, "min": MIN_AREA_SQM.get(r.room_type, 0)}
            for r in result.ff_layout.assignments]}
    return {
        "plan": plan,
        "options": options,
        "conflicts": find_conflicts(data, result.built_up_area_sqm),
        "suggestion": None if fits else suggest_rooms(data),
        "status": result.status,
        "warnings": result.warnings,
        "checks": [asdict(r) for r in result.rule_results],
        "drawings": result.svg_files,
        "boq": asdict(result.boq) if result.boq and fits else None,
        "note": "Preliminary estimate using illustrative rates. Not for construction.",
    }
