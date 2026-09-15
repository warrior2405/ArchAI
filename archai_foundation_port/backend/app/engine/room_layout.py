"""
Phase 6, Step 5 — room layout algorithm. Ch8.5 gives a priority table,
a sizing table, and an adjacency table — but no literal pseudocode the
way the column grid (Ch8.4.2) and foundation sizing (Ch8.6.2) did.
This module is a genuine algorithm design, built to satisfy those
three tables, not a transcription.

DESIGN NOTE, worth stating plainly: an early version of this module
assigned rooms one-per-structural-bay (atomic). For the golden
project's 6-bay grid against 11 rooms, that left 5 rooms permanently
unassigned — not a usable result. Real floor plans routinely put
several rooms inside one large structural bay using internal
(non-load-bearing) partition walls; the STRUCTURAL grid (4.5m spacing,
sized for column efficiency) and ROOM boundaries are different things.
This version fixes that: it treats each bay as a FREE RECTANGLE that
can be split when a room needs less than the bay's full area, rather
than consumed whole — a simple greedy rectangle-splitting/shelf
algorithm, not a bay-atomic assignment.

SIMPLIFICATIONS, stated explicitly rather than silently under-built:
- Zone classification (NE/SW/SE/etc.) assumes a FIXED orientation:
  rear_setback side = South, front_setback side = North, side
  setbacks = West/East. A fully general version would rotate the
  compass mapping based on `plot.road_facing_direction`. Not
  implemented; noted as a known follow-up.
- Adjacency (Ch8.5.3) is NOT solved as a hard constraint-satisfaction
  problem — placement is zone-preference-greedy, which in practice
  satisfies most adjacency preferences by construction (SW master
  bedroom and SE kitchen end up apart), but a real CSP solver for
  adjacency is out of scope for this build.
- Splitting only cuts a rectangle once, along its longer axis — no
  recursive/multi-way subdivision within a single bay.
"""
from dataclasses import dataclass, field
from typing import Optional

from app.engine.column_grid import ColumnGrid

# Ch8.5.2 — minimum and preferred (midpoint of range) areas, sqm
MIN_AREA_SQM = {
    "master_bedroom": 11.0, "bedroom": 9.5, "living": 11.0, "kitchen": 5.0,
    "bathroom": 2.4, "staircase": 3.0, "pooja": 2.5, "study": 5.0,
    "utility": 3.0, "store": 2.0, "dining": 6.0,
}
PREFERRED_AREA_SQM = {
    "master_bedroom": 16.0, "bedroom": 12.5, "living": 21.5, "kitchen": 8.5,
    "bathroom": 4.25, "staircase": 4.0, "pooja": 5.0, "study": 9.5,
    "utility": 5.25, "store": 3.75, "dining": 8.0,
}

ZONE_PREFERENCE = {
    "staircase": ["CENTER", "N", "S", "E", "W"],
    "master_bedroom": ["SW", "S", "W", "CENTER"],
    "kitchen": ["SE", "S", "E", "CENTER"],
    "pooja": ["NE", "N", "E", "CENTER"],
    "living": ["N", "NE", "E", "CENTER"],
    "dining": ["SE", "S", "E", "CENTER"],
    "bedroom": ["S", "SW", "W", "CENTER"],
    "study": ["NW", "W", "N", "CENTER"],
    "utility": ["S", "SW", "SE", "CENTER"],
    "store": ["S", "SW", "SE", "CENTER"],
    "bathroom": ["CENTER", "S", "W", "E", "N"],
}

PERIMETER_REQUIRED = {"master_bedroom", "kitchen"}  # Ch8.5.1: "must be on external wall"
SPLIT_THRESHOLD_FACTOR = 1.4  # only split if the free rect is notably bigger than what's needed


@dataclass
class FreeRect:
    x_min: float
    y_min: float
    x_max: float
    y_max: float

    @property
    def area_sqm(self) -> float:
        return (self.x_max - self.x_min) * (self.y_max - self.y_min)

    @property
    def width(self) -> float:
        return self.x_max - self.x_min

    @property
    def height(self) -> float:
        return self.y_max - self.y_min


def free_rects_from_grid(grid: ColumnGrid) -> list[FreeRect]:
    rects = []
    for i in range(grid.n_bays_x):
        for j in range(grid.n_bays_y):
            x_min = grid.origin_x + i * grid.span_x
            x_max = grid.origin_x + (i + 1) * grid.span_x
            y_min = grid.origin_y + j * grid.span_y
            y_max = grid.origin_y + (j + 1) * grid.span_y
            rects.append(FreeRect(x_min, y_min, x_max, y_max))
    return rects


def _zone_of(rect: FreeRect, grid: ColumnGrid) -> str:
    """Fixed-orientation zone classification — see module docstring."""
    x_frac = ((rect.x_min + rect.x_max) / 2 - grid.origin_x) / grid.buildable_w
    y_frac = ((rect.y_min + rect.y_max) / 2 - grid.origin_y) / grid.buildable_l
    ns = "S" if y_frac < 0.4 else ("N" if y_frac > 0.6 else "")
    ew = "W" if x_frac < 0.4 else ("E" if x_frac > 0.6 else "")
    return (ns + ew) or "CENTER"


def _is_perimeter(rect: FreeRect, grid: ColumnGrid) -> bool:
    eps = 1e-6
    return (abs(rect.x_min - grid.origin_x) < eps
            or abs(rect.x_max - (grid.origin_x + grid.buildable_w)) < eps
            or abs(rect.y_min - grid.origin_y) < eps
            or abs(rect.y_max - (grid.origin_y + grid.buildable_l)) < eps)


def _centroid_distance(rect: FreeRect, grid: ColumnGrid) -> float:
    cx = grid.origin_x + grid.buildable_w / 2
    cy = grid.origin_y + grid.buildable_l / 2
    bx, by = (rect.x_min + rect.x_max) / 2, (rect.y_min + rect.y_max) / 2
    return ((bx - cx) ** 2 + (by - cy) ** 2) ** 0.5


def _split(rect: FreeRect, needed_area: float) -> tuple[FreeRect, Optional[FreeRect]]:
    """Cuts `rect` along its longer axis so the first piece has
    approximately `needed_area`, returns (piece_for_room, leftover_or_None).
    Doesn't split at all if the leftover would be too thin to be a
    usable room (< 1.5m in the cut dimension) — better to give the
    room extra space than produce an unusable sliver."""
    if rect.width >= rect.height:
        cut_width = min(rect.width, max(needed_area / rect.height, 0.1))
        leftover_width = rect.width - cut_width
        if leftover_width < 1.5:
            return rect, None
        piece = FreeRect(rect.x_min, rect.y_min, rect.x_min + cut_width, rect.y_max)
        leftover = FreeRect(rect.x_min + cut_width, rect.y_min, rect.x_max, rect.y_max)
        return piece, leftover
    else:
        cut_height = min(rect.height, max(needed_area / rect.width, 0.1))
        leftover_height = rect.height - cut_height
        if leftover_height < 1.5:
            return rect, None
        piece = FreeRect(rect.x_min, rect.y_min, rect.x_max, rect.y_min + cut_height)
        leftover = FreeRect(rect.x_min, rect.y_min + cut_height, rect.x_max, rect.y_max)
        return piece, leftover


@dataclass(frozen=True)
class RoomAssignment:
    room_type: str
    area_sqm: float
    zone: str
    x_min: float
    y_min: float
    x_max: float
    y_max: float
    below_minimum: bool = False


@dataclass
class RoomLayout:
    assignments: list[RoomAssignment] = field(default_factory=list)
    unassigned_room_types: list[str] = field(default_factory=list)


def assign_rooms_to_floor(grid: ColumnGrid, room_types: list[str]) -> RoomLayout:
    """room_types: an ordered list matching Ch8.5.1's priority order.
    Duplicates (multiple bedrooms/bathrooms) are handled by repeating
    the type — each occurrence placed independently, in order."""
    free_rects = free_rects_from_grid(grid)
    layout = RoomLayout()

    for room_type in room_types:
        min_area = MIN_AREA_SQM.get(room_type, 5.0)
        pref_area = PREFERRED_AREA_SQM.get(room_type, min_area * 1.3)
        preferences = ZONE_PREFERENCE.get(room_type, ["CENTER"])

        candidates = free_rects
        if room_type in PERIMETER_REQUIRED:
            perim = [r for r in candidates if _is_perimeter(r, grid)]
            if perim:
                candidates = perim

        chosen_rect = None
        for zone in preferences:
            zone_rects = [r for r in candidates if _zone_of(r, grid) == zone and r.area_sqm >= min_area]
            if not zone_rects:
                continue
            # best-fit: smallest rect that still satisfies min_area,
            # so larger rects stay available for rooms that need them
            zone_rects.sort(key=lambda r: (r.area_sqm, _centroid_distance(r, grid)))
            chosen_rect = zone_rects[0]
            break

        if chosen_rect is None:
            # no single free rect (in any preferred zone) meets min_area —
            # try the largest available rect regardless of zone
            big_enough = [r for r in candidates if r.area_sqm >= min_area]
            if big_enough:
                big_enough.sort(key=lambda r: (r.area_sqm, _centroid_distance(r, grid)))
                chosen_rect = big_enough[0]

        if chosen_rect is None:
            layout.unassigned_room_types.append(room_type)
            continue

        free_rects.remove(chosen_rect)
        if chosen_rect.area_sqm > pref_area * SPLIT_THRESHOLD_FACTOR:
            piece, leftover = _split(chosen_rect, pref_area)
            if leftover is not None:
                free_rects.append(leftover)
            used_rect = piece
        else:
            used_rect = chosen_rect

        layout.assignments.append(RoomAssignment(
            room_type=room_type, area_sqm=round(used_rect.area_sqm, 2),
            zone=_zone_of(used_rect, grid),
            x_min=round(used_rect.x_min, 3), y_min=round(used_rect.y_min, 3),
            x_max=round(used_rect.x_max, 3), y_max=round(used_rect.y_max, 3),
            below_minimum=used_rect.area_sqm < min_area,
        ))

    return layout
