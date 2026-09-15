"""
Track B — the AI Design Summary Report orchestrator. Assembles all 8
sections from a confirmed, generated project's UPP + Track A pipeline
output + CountryStandards + the advisory layer.

Per Ch10.7's F2 scope table: S1-S4 are Ollama-generated (with the same
client=None fallback pattern as Phase 4's extraction — this sandbox
has no live Ollama, so the fallback path is what's actually exercised
and tested here; see report_fallback.py and the build plan's Phase 4
split-of-work note). S5-S8 are ALWAYS static templates in F2, per that
same table — not a fallback, the documented real scope.
"""
import datetime
from dataclasses import dataclass, field
from typing import Optional

from app.report_prompts import (
    REPORT_SYSTEM_PROMPT, build_s1_prompt, build_s2_prompt, build_s3_prompt, build_s4_prompt,
)
from app.report_fallback import (
    s1_fallback, s2_fallback, s3_fallback, s4_fallback,
    s5_fallback, s6_fallback, s7_fallback, s8_fallback,
)
from app.advisory_rules import get_applicable_advisories
from app.ollama_client import OllamaClientProtocol, OllamaUnavailableError
from app.engine.pipeline import PipelineResult

FLOOR_COUNT_LABELS = {1: "single-storey", 2: "G+1", 3: "G+2", 4: "G+3"}


def _floor_count_label(floor_count: int) -> str:
    return FLOOR_COUNT_LABELS.get(floor_count, f"G+{floor_count - 1}")


def _bhk_label(bedroom_count: int) -> str:
    return f"{bedroom_count}BHK"


def _room_list_text(room_types: list[str]) -> str:
    display = {
        "master_bedroom": "master bedroom", "bedroom": "bedroom", "kitchen": "kitchen",
        "living": "living room", "dining": "dining area", "bathroom": "bathroom",
        "pooja": "pooja room", "staircase": "staircase", "utility": "utility room",
        "store": "store room", "study": "study",
    }
    names = [display.get(t, t) for t in room_types]
    if not names:
        return "no rooms on this floor"
    if len(names) == 1:
        return names[0]
    return ", ".join(names[:-1]) + ", and " + names[-1]


@dataclass
class ReportSection:
    code: str
    title: str
    body: str
    used_fallback: bool


@dataclass
class Report:
    sections: list[ReportSection] = field(default_factory=list)
    total_word_count: int = 0

    def to_dict(self) -> dict:
        return {
            "sections": [{"code": s.code, "title": s.title, "body": s.body} for s in self.sections],
            "total_word_count": self.total_word_count,
        }


def _try_ollama(client, system_prompt, user_prompt, fallback_fn, *fallback_args) -> tuple[str, bool]:
    if client is not None:
        try:
            text = client.generate(system_prompt, user_prompt)
            return text.strip(), False
        except OllamaUnavailableError:
            pass
    return fallback_fn(*fallback_args), True


def generate_report(
    upp: dict, city: str, jurisdiction: str, seismic_zone: str,
    front_setback_m: float, side_setback_m: float, rear_setback_m: float,
    pipeline_result: PipelineResult, drawing_codes: list[str],
    client: Optional[OllamaClientProtocol] = None,
) -> Report:
    plot = upp.get("plot", {})
    building = upp.get("building", {})
    rooms = upp.get("rooms", {})
    user = upp.get("user", {})
    project = upp.get("project", {})

    name = user.get("name", "there").strip() or "there"
    total_occupants = upp.get("family", {}).get("total_occupants", 1)
    length_m = plot.get("length_m", 0)
    width_m = plot.get("width_m", 0)
    area_sqm = plot.get("area_sqm", length_m * width_m)
    road_facing = plot.get("road_facing_direction", "north")
    floor_count = building.get("floor_count", 2)
    floor_count_label = _floor_count_label(floor_count)
    bhk_label = _bhk_label(rooms.get("bedroom_count", 1))
    budget_inr = project.get("budget_inr", 0)
    today = datetime.date.today().isoformat()

    sections = []

    # S1 — Welcome
    body, used_fb = _try_ollama(
        client, REPORT_SYSTEM_PROMPT.format(language="English", target_words=200),
        build_s1_prompt(name, total_occupants, city, floor_count_label, bhk_label,
                         f"{budget_inr:,.0f}", len(drawing_codes), today),
        s1_fallback, name, total_occupants, city, plot.get("area_locality", city),
        length_m, width_m, road_facing, floor_count_label, bhk_label, len(drawing_codes),
    )
    sections.append(ReportSection("S1", "Welcome and Project Overview", body, used_fb))

    # S2 — Plot and Location
    buildable_sqm = round(pipeline_result.grid.buildable_w * pipeline_result.grid.buildable_l, 1) if pipeline_result.grid else area_sqm
    body, used_fb = _try_ollama(
        client, REPORT_SYSTEM_PROMPT.format(language="English", target_words=250),
        build_s2_prompt(length_m, width_m, area_sqm, road_facing, city, jurisdiction,
                         seismic_zone, front_setback_m, side_setback_m, rear_setback_m, buildable_sqm),
        s2_fallback, length_m, width_m, area_sqm, road_facing, city, jurisdiction,
        seismic_zone, front_setback_m, side_setback_m, rear_setback_m, buildable_sqm,
    )
    sections.append(ReportSection("S2", "Your Plot and Location", body, used_fb))

    # S3 — Home Design
    gf_rooms = [a.room_type for a in pipeline_result.gf_layout.assignments] if pipeline_result.gf_layout else []
    ff_rooms = [a.room_type for a in pipeline_result.ff_layout.assignments] if pipeline_result.ff_layout else []
    gf_is_parking_only = (upp.get("parking", {}).get("type") == "stilt") and set(gf_rooms) <= {"staircase"}
    staircase = pipeline_result.staircase
    body, used_fb = _try_ollama(
        client, REPORT_SYSTEM_PROMPT.format(language="English", target_words=500),
        build_s3_prompt(floor_count_label, bhk_label, _room_list_text(gf_rooms), _room_list_text(ff_rooms),
                         staircase.step_count if staircase else 0,
                         (staircase.riser_m * 1000) if staircase else 0,
                         (staircase.tread_m * 1000) if staircase else 0, 3.0),
        s3_fallback, floor_count_label, bhk_label, _room_list_text(gf_rooms), _room_list_text(ff_rooms),
        staircase.step_count if staircase else 0,
        (staircase.riser_m * 1000) if staircase else 0,
        (staircase.tread_m * 1000) if staircase else 0, 3.0, gf_is_parking_only,
    )
    sections.append(ReportSection("S3", "Your Home — The Design", body, used_fb))

    # S4 — Foundation and Structure
    footing = pipeline_result.footing
    beam = pipeline_result.beam
    slab = pipeline_result.slab
    column_dims = f"{pipeline_result.grid.columns[0].width_mm}x{pipeline_result.grid.columns[0].depth_mm}" if pipeline_result.grid else "n/a"
    beam_size = f"{beam.width_mm}x{beam.depth_mm}mm" if beam else "n/a"
    body, used_fb = _try_ollama(
        client, REPORT_SYSTEM_PROMPT.format(language="English", target_words=350),
        build_s4_prompt("isolated column footings", footing.size_m if footing else 0,
                         footing.depth_m if footing else 0, column_dims, beam_size,
                         slab.thickness_mm if slab else 0, beam.ductile_applied if beam else False),
        s4_fallback, "isolated column footings", footing.size_m if footing else 0,
        footing.depth_m if footing else 0, column_dims, beam_size,
        slab.thickness_mm if slab else 0, beam.ductile_applied if beam else False,
    )
    sections.append(ReportSection("S4", "Foundation and Structure", body, used_fb))

    # S5 — Budget (always static template, per F2 scope)
    boq = pipeline_result.boq
    if boq is not None and boq.items:
        top_3 = sorted(boq.items, key=lambda i: -i.amount_inr)[:3]
        top_3_pairs = [(i.description, i.amount_inr) for i in top_3]
        floor_area = pipeline_result.grid.buildable_w * pipeline_result.grid.buildable_l * floor_count if pipeline_result.grid else 1
        rate_per_sqft = boq.total_estimate_inr / (floor_area * 10.7639) if floor_area else 0
        body = s5_fallback(boq.total_estimate_inr, budget_inr, city, rate_per_sqft, top_3_pairs)
    else:
        body = "Budget estimate is not available until the structural BOQ has been generated."
    sections.append(ReportSection("S5", "Your Budget Estimate", body, True))

    # S6 — Advisory (always uses real advisory rules woven into template prose)
    advisories = get_applicable_advisories(upp)
    sections.append(ReportSection("S6", "Things Your Architect Would Tell You",
                                   s6_fallback(advisories), True))

    # S7 — Next Steps (always static template)
    sections.append(ReportSection("S7", "Your Next Steps",
                                   s7_fallback(name, soil_test_done=False, approval_required=True), True))

    # S8 — About Your Drawings (always static template)
    sections.append(ReportSection("S8", "About Your Drawings",
                                   s8_fallback(name, drawing_codes), True))

    total_words = sum(len(s.body.split()) for s in sections)
    return Report(sections=sections, total_word_count=total_words)
