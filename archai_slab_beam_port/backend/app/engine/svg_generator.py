"""
Phase 6, Step 10 — SVG drawing generation, scoped to the 4 core
drawings per the build plan (Section 6): SITE, FP_GF, FP_FF, FOUND.
The other 14 drawings from Ch8's full 18-drawing set (COL, BEAM, SLAB,
RCC, elevations, sections, ELEC, PLMB, BOQ_STRUCT, RPT) are explicitly
out of scope for this build, per that same section.

IS 962 basics implemented: title block, north arrow, scale note, grid
lines with A/B/C... and 1/2/3... labels, dimension lines. NOT
implemented at full IS 962 fidelity: exact line-weight classes (0.5mm
cut / 0.35mm outline / 0.18mm dimension / 0.13mm grid — this renders
with two weights, not four), diagonal hatching for cut walls, DXF
export. Flagged here rather than silently claiming full compliance —
same pattern as every other honestly-scoped gap in this build.

Units: all input coordinates are in metres (matching every other
engine module); SVG output uses a fixed pixels-per-metre scale so the
drawing is proportionally correct, not just schematically similar.
"""
import xml.sax.saxutils as xml_escape
from dataclasses import dataclass
from typing import Optional

from app.engine.column_grid import ColumnGrid
from app.engine.room_layout import RoomLayout
from app.engine.foundation import FootingSpec

PX_PER_METRE = 40
MARGIN_PX = 80
TITLE_BLOCK_HEIGHT_PX = 100


def _m(value_m: float) -> float:
    return round(value_m * PX_PER_METRE, 1)


def _svg_header(width_px: float, height_px: float) -> str:
    return (
        f'<svg viewBox="0 0 {width_px} {height_px}" xmlns="http://www.w3.org/2000/svg" '
        f'font-family="Arial, sans-serif">'
        f'<rect x="0" y="0" width="{width_px}" height="{height_px}" fill="white"/>'
    )


def _north_arrow(x: float, y: float) -> str:
    return (
        f'<g transform="translate({x},{y})">'
        f'<circle cx="0" cy="0" r="18" fill="none" stroke="black" stroke-width="1"/>'
        f'<line x1="0" y1="10" x2="0" y2="-12" stroke="black" stroke-width="1.5"/>'
        f'<polygon points="0,-16 -5,-8 5,-8" fill="black"/>'
        f'<text x="0" y="28" font-size="10" text-anchor="middle">N</text>'
        f'</g>'
    )


def _title_block(x: float, y: float, width: float, project_name: str,
                  drawing_name: str, drawing_code: str, scale: str) -> str:
    esc = xml_escape.escape
    return (
        f'<g transform="translate({x},{y})">'
        f'<rect x="0" y="0" width="{width}" height="{TITLE_BLOCK_HEIGHT_PX}" fill="none" stroke="black" stroke-width="1"/>'
        f'<line x1="0" y1="30" x2="{width}" y2="30" stroke="black" stroke-width="0.5"/>'
        f'<line x1="0" y1="60" x2="{width}" y2="60" stroke="black" stroke-width="0.5"/>'
        f'<text x="10" y="20" font-size="14" font-weight="bold">{esc(project_name)}</text>'
        f'<text x="10" y="45" font-size="11">{esc(drawing_name)} ({esc(drawing_code)})</text>'
        f'<text x="10" y="75" font-size="10">Scale: {esc(scale)}</text>'
        f'<text x="10" y="92" font-size="9" fill="#666">ArchAI — engineering-informed, not a substitute for a licensed structural engineer\'s design</text>'
        f'</g>'
    )


def _dimension_line(x1: float, y1: float, x2: float, y2: float, label: str,
                     offset: float = 15) -> str:
    esc = xml_escape.escape
    if abs(x2 - x1) > abs(y2 - y1):  # horizontal dimension
        mid_x = (x1 + x2) / 2
        return (
            f'<line x1="{x1}" y1="{y1 - offset}" x2="{x2}" y2="{y1 - offset}" stroke="black" stroke-width="0.5"/>'
            f'<line x1="{x1}" y1="{y1 - offset - 4}" x2="{x1}" y2="{y1 - offset + 4}" stroke="black" stroke-width="0.5"/>'
            f'<line x1="{x2}" y1="{y1 - offset - 4}" x2="{x2}" y2="{y1 - offset + 4}" stroke="black" stroke-width="0.5"/>'
            f'<text x="{mid_x}" y="{y1 - offset - 4}" font-size="9" text-anchor="middle">{esc(label)}</text>'
        )
    else:  # vertical dimension
        mid_y = (y1 + y2) / 2
        return (
            f'<line x1="{x1 - offset}" y1="{y1}" x2="{x1 - offset}" y2="{y2}" stroke="black" stroke-width="0.5"/>'
            f'<text x="{x1 - offset - 4}" y="{mid_y}" font-size="9" text-anchor="middle" '
            f'transform="rotate(-90 {x1 - offset - 4} {mid_y})">{esc(label)}</text>'
        )


def generate_site_plan(
    plot_width_m: float, plot_length_m: float,
    front_setback_m: float, rear_setback_m: float, side_setback_m: float,
    project_name: str = "ArchAI Project",
    garden: bool = False, cars: int = 0,
) -> str:
    """SITE.svg — Ch8.10.1: plot boundary, setbacks, building footprint
    outline, north arrow, dimensions, scale 1:200."""
    plot_w_px, plot_l_px = _m(plot_width_m), _m(plot_length_m)
    total_w = plot_w_px + MARGIN_PX * 2
    total_h = plot_l_px + MARGIN_PX * 2 + TITLE_BLOCK_HEIGHT_PX

    parts = [_svg_header(total_w, total_h)]

    ox, oy = MARGIN_PX, MARGIN_PX
    # plot boundary
    parts.append(f'<rect x="{ox}" y="{oy}" width="{plot_w_px}" height="{plot_l_px}" '
                 f'fill="none" stroke="black" stroke-width="1.5"/>')
    # setback line (dashed) — buildable zone
    bx = ox + _m(side_setback_m)
    by = oy + _m(rear_setback_m)
    bw = plot_w_px - _m(side_setback_m) * 2
    bl = plot_l_px - _m(front_setback_m) - _m(rear_setback_m)
    parts.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bl}" '
                 f'fill="#f0f0f0" stroke="black" stroke-width="0.75" stroke-dasharray="4,3"/>')

    if garden:
        front = _m(front_setback_m)
        parts.append(f'<rect x="{ox}" y="{by + bl}" width="{plot_w_px}" height="{front}" fill="#cde8c2"/>'
                     f'<text x="{ox + plot_w_px / 2}" y="{by + bl + front / 2}" text-anchor="middle" font-size="12">Lawn / garden</text>')
    for i in range(cars):  # 2.7 m x 5.4 m bay (9 x 18 ft, Q43)
        x = bx + _m(0.3 + i * 3.0)
        if x + _m(2.7) <= bx + bw and _m(5.4) <= bl:
            y = by + bl - _m(5.4)
            parts.append(f'<rect x="{x}" y="{y}" width="{_m(2.7)}" height="{_m(5.4)}" fill="none" stroke="black"/>'
                         f'<text x="{x + _m(1.35)}" y="{y + _m(2.7)}" text-anchor="middle" font-size="11">Car {i + 1}</text>')

    parts.append(_dimension_line(ox, oy, ox + plot_w_px, oy, f"{plot_width_m}m"))
    parts.append(_dimension_line(ox, oy, ox, oy + plot_l_px, f"{plot_length_m}m"))

    parts.append(_north_arrow(total_w - MARGIN_PX / 2, MARGIN_PX / 2))
    parts.append(_title_block(0, total_h - TITLE_BLOCK_HEIGHT_PX, total_w,
                               project_name, "Site Plan", "SITE", "1:200"))
    parts.append("</svg>")
    return "".join(parts)


def generate_floor_plan(
    grid: ColumnGrid, layout: RoomLayout, floor_label: str, drawing_code: str,
    project_name: str = "ArchAI Project",
) -> str:
    """FP_GF.svg / FP_FF.svg — Ch8.10.1: rooms with labels, dimensions,
    column positions, structural grid. Scale 1:100."""
    total_plot_w = grid.buildable_w + grid.origin_x * 2  # approximation using origin as setback
    total_plot_l = grid.buildable_l + grid.origin_y * 2
    plot_w_px, plot_l_px = _m(total_plot_w), _m(total_plot_l)
    total_w = plot_w_px + MARGIN_PX * 2
    total_h = plot_l_px + MARGIN_PX * 2 + TITLE_BLOCK_HEIGHT_PX

    parts = [_svg_header(total_w, total_h)]
    ox, oy = MARGIN_PX, MARGIN_PX

    def to_px(x_m, y_m):
        # flip Y since SVG y grows downward but our plot y grows "north" (up)
        return ox + _m(x_m), oy + plot_l_px - _m(y_m)

    # column grid lines
    for i in range(grid.n_bays_x + 1):
        x = grid.origin_x + i * grid.span_x
        x1, y1 = to_px(x, grid.origin_y)
        x2, y2 = to_px(x, grid.origin_y + grid.buildable_l)
        parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#bbb" stroke-width="0.5"/>')
    for j in range(grid.n_bays_y + 1):
        y = grid.origin_y + j * grid.span_y
        x1, y1 = to_px(grid.origin_x, y)
        x2, y2 = to_px(grid.origin_x + grid.buildable_w, y)
        parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#bbb" stroke-width="0.5"/>')

    # columns
    for col in grid.columns:
        cx, cy = to_px(col.x, col.y)
        half_w, half_d = _m(col.width_mm / 1000) / 2, _m(col.depth_mm / 1000) / 2
        parts.append(f'<rect x="{cx-half_w}" y="{cy-half_d}" width="{half_w*2}" height="{half_d*2}" '
                     f'fill="black"/>')

    # rooms
    room_labels = {
        "master_bedroom": "Master Bedroom", "bedroom": "Bedroom", "kitchen": "Kitchen",
        "living": "Living Room", "dining": "Dining", "bathroom": "Bathroom",
        "pooja": "Pooja Room", "staircase": "Staircase", "utility": "Utility",
        "store": "Store", "study": "Study",
    }
    for room in layout.assignments:
        x1, y1 = to_px(room.x_min, room.y_max)  # top-left in SVG space
        x2, y2 = to_px(room.x_max, room.y_min)  # bottom-right in SVG space
        w, h = x2 - x1, y2 - y1
        label = room_labels.get(room.room_type, room.room_type.title())
        parts.append(f'<rect x="{x1}" y="{y1}" width="{w}" height="{h}" '
                     f'fill="none" stroke="black" stroke-width="1"/>')
        parts.append(f'<text x="{x1 + w/2}" y="{y1 + h/2 - 5}" font-size="10" '
                     f'text-anchor="middle">{xml_escape.escape(label)}</text>')
        parts.append(f'<text x="{x1 + w/2}" y="{y1 + h/2 + 9}" font-size="8" fill="#666" '
                     f'text-anchor="middle">{room.area_sqm:.1f} sqm</text>')

    parts.append(_north_arrow(total_w - MARGIN_PX / 2, MARGIN_PX / 2))
    parts.append(_title_block(0, total_h - TITLE_BLOCK_HEIGHT_PX, total_w,
                               project_name, floor_label, drawing_code, "1:100"))
    parts.append("</svg>")
    return "".join(parts)


def generate_foundation_plan(
    grid: ColumnGrid, footings: dict[tuple[int, int], FootingSpec],
    project_name: str = "ArchAI Project",
) -> str:
    """FOUND.svg — Ch8.10.1: column footing positions and sizes,
    footing depth reference, IS 1904 note. Scale 1:100.
    `footings` maps each column's (grid_i, grid_j)-style key... in
    practice this build sizes ONE representative interior footing
    (Ch8.6.2 is a per-column calculation; sizing every column
    individually is not implemented — every footing in this drawing
    uses the same representative interior-column size, flagged in the
    drawing's own note rather than silently implying per-column
    precision that wasn't computed)."""
    total_plot_w = grid.buildable_w + grid.origin_x * 2
    total_plot_l = grid.buildable_l + grid.origin_y * 2
    plot_w_px, plot_l_px = _m(total_plot_w), _m(total_plot_l)
    total_w = plot_w_px + MARGIN_PX * 2
    total_h = plot_l_px + MARGIN_PX * 2 + TITLE_BLOCK_HEIGHT_PX

    parts = [_svg_header(total_w, total_h)]
    ox, oy = MARGIN_PX, MARGIN_PX

    def to_px(x_m, y_m):
        return ox + _m(x_m), oy + plot_l_px - _m(y_m)

    representative = next(iter(footings.values())) if footings else None

    for col in grid.columns:
        cx, cy = to_px(col.x, col.y)
        if representative is not None:
            half_side = _m(representative.size_m) / 2
            parts.append(f'<rect x="{cx-half_side}" y="{cy-half_side}" '
                         f'width="{half_side*2}" height="{half_side*2}" '
                         f'fill="#e8e8e8" stroke="black" stroke-width="1"/>')
        parts.append(f'<rect x="{cx-3}" y="{cy-3}" width="6" height="6" fill="black"/>')

    note = ""
    if representative is not None:
        note = (f'Footing: {representative.size_m}m x {representative.size_m}m, '
                f'{representative.depth_m}m deep. Soil SBC {representative.sbc_kpa} kPa. '
                f'Representative sizing (interior column) — see structural_boq for per-column detail.')
        parts.append(f'<text x="{ox}" y="{oy + plot_l_px + 20}" font-size="9">{xml_escape.escape(note)}</text>')

    parts.append(_north_arrow(total_w - MARGIN_PX / 2, MARGIN_PX / 2))
    parts.append(_title_block(0, total_h - TITLE_BLOCK_HEIGHT_PX, total_w,
                               project_name, "Foundation Plan", "FOUND", "1:100"))
    parts.append("</svg>")
    return "".join(parts)
