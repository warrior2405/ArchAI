"""Try many room orders, score each against the layout rules (Ch 8.5), keep the best."""
import random

from app.engine.pipeline import _build_room_list
from app.engine.room_layout import MIN_AREA_SQM, assign_rooms_to_floor


def _touching(a, b) -> bool:
    """True when two rooms share at least 0.5 m of wall."""
    x = min(a.x_max, b.x_max) - max(a.x_min, b.x_min)
    y = min(a.y_max, b.y_max) - max(a.y_min, b.y_min)
    return (abs(x) < 0.01 and y >= 0.5) or (abs(y) < 0.01 and x >= 0.5)


def check_layout(layout) -> list[dict]:
    rooms = {}
    for room in layout.assignments:
        rooms.setdefault(room.room_type, []).append(room)

    def zone(name, allowed):
        return all(r.zone in allowed for r in rooms.get(name, []))

    def next_to(a, b):
        return any(_touching(x, y) for x in rooms.get(a, []) for y in rooms.get(b, []))

    rules = [
        ("Every room meets its minimum size",
         all(r.area_sqm >= MIN_AREA_SQM.get(r.room_type, 0) - 0.01 for r in layout.assignments)),
        ("Master bedroom in south-west side (Vastu)", zone("master_bedroom", {"SW", "S", "W"})),
        ("Kitchen in south-east side (Vastu)", zone("kitchen", {"SE", "S", "E"})),
        ("Living room in north or east side", zone("living", {"N", "NE", "E"})),
        ("Master bedroom has a bathroom beside it", next_to("master_bedroom", "bathroom")),
        ("Kitchen is beside the dining room", next_to("kitchen", "dining")),
        ("Kitchen is away from the master bedroom", not next_to("kitchen", "master_bedroom")),
        ("Master bedroom is away from the staircase", not next_to("master_bedroom", "staircase")),
    ]
    if "dining" not in rooms:
        rules = [r for r in rules if "dining" not in r[0]]
    if "pooja" in rooms:
        rules.append(("Pooja room in north-east side (Vastu)", zone("pooja", {"NE", "N", "E"})))
    return [{"rule": name, "passed": bool(ok)} for name, ok in rules]


def best_layouts(grid, upp, count=3, tries=400):
    _, rooms = _build_room_list(upp)
    first, rest = rooms[:1], rooms[1:]  # staircase is always placed first
    rng = random.Random(1)  # same inputs give the same options
    found = {}
    for attempt in range(tries):
        order = list(rest)
        if attempt:
            rng.shuffle(order)
        layout = assign_rooms_to_floor(grid, first + order)
        if layout.unassigned_room_types:
            continue
        key = tuple(sorted((r.room_type, r.x_min, r.y_min) for r in layout.assignments))
        checks = check_layout(layout)
        found[key] = (sum(c["passed"] for c in checks), layout, checks)
    return sorted(found.values(), key=lambda item: -item[0])[:count]
