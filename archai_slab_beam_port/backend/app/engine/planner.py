"""Floor plans with a central passage: every room opens onto it and no space is left over.

Stilt parking with all rooms upstairs is tried first. If they do not fit,
living areas and a garage go on the ground floor and bedrooms upstairs.
"""
from app.engine.room_layout import MIN_AREA_SQM, PREFERRED_AREA_SQM, RoomAssignment, RoomLayout

PASSAGE, BAY, STAIR_W = 1.2, 2.7, 2.2
MIN_W = {"master_bedroom": 3.0, "bedroom": 2.7, "living": 3.0, "kitchen": 2.1, "dining": 2.4,
         "bathroom": 1.3, "study": 2.0, "pooja": 1.2, "utility": 1.3, "store": 1.2}
# Largest sensible area in sq m; spare width goes to the other rooms
MAX_AREA = {"bathroom": 5.5, "pooja": 4.0, "store": 5.0, "utility": 5.0, "kitchen": 14.0}
GROUND = ("living", "kitchen", "dining", "pooja", "utility", "store")


def _room(name, x, y, w, h, *openings):
    return {"name": name, "x": x, "y": y, "w": w, "h": h, "min": MIN_AREA_SQM.get(name, 0),
            "openings": [{"kind": k, "side": s, "at": a} for k, s, a in openings]}


def _floor(rooms, width, length):
    """Rooms in two rows along a passage, or None if they do not fit."""
    depth = (length - PASSAGE) / 2
    if depth < 2.4 or width < STAIR_W:
        return None
    need = lambda n: max(MIN_W[n], MIN_AREA_SQM[n] / depth)
    rows, used = [["staircase"], []], [STAIR_W, 0.0]  # stair in the same place on both floors
    for name in sorted(rooms, key=need, reverse=True):
        i = 0 if used[0] <= used[1] else 1
        if used[i] + need(name) > width:
            i = 1 - i
        if used[i] + need(name) > width:
            return None
        rows[i].append(name)
        used[i] += need(name)
    out = [_room("passage", 0, depth, width, PASSAGE)]
    for i, row in enumerate(rows):
        grow = [n for n in row if n != "staircase"]
        widths = {n: max(need(n), MAX_AREA[n] / depth) for n in grow if n in MAX_AREA}
        flexible = [n for n in grow if n not in MAX_AREA]
        share = sum(PREFERRED_AREA_SQM[n] for n in flexible)
        spare = width - used[i] - sum(widths[n] - need(n) for n in grow if n in widths)
        if spare < 0:  # not enough room to reach every limit
            widths = {n: need(n) for n in widths}
            spare = width - used[i]
        x, y = 0.0, 0.0 if i == 0 else depth + PASSAGE
        inner, outer = ("bottom", "top") if i == 0 else ("top", "bottom")
        for name in row:
            if name == "staircase":
                w = STAIR_W if grow else width
                out.append(_room(name, x, y, w, depth))
            else:
                w = widths.get(name) or need(name) + spare * PREFERRED_AREA_SQM[name] / share
                out.append(_room(name, x, y, w, depth, ("door", inner, 0.85), ("window", outer, 0.5)))
            x += w
        if width - x > 0.05:  # only small rooms in this row, so leave an open lobby
            out.append(_room("lobby", x, y, width - x, depth))
    return out


def plan_house(rooms, width, length, cars):
    """`rooms` lists every room except the staircase. Returns (floors, stilt) or None."""
    upper = _floor(rooms, width, length)
    if upper and cars and width - STAIR_W >= cars * BAY:
        ground = [_room("staircase", 0, 0, STAIR_W, (length - PASSAGE) / 2),
                  _room("parking", STAIR_W, 0, width - STAIR_W, length)]
        return [("Ground floor", ground), ("First floor", upper)], True

    down = [n for n in rooms if n in GROUND]
    up = [n for n in rooms if n not in GROUND]
    if "bathroom" in up and up.count("bathroom") > 1:  # one bathroom downstairs
        up.remove("bathroom")
        down.append("bathroom")
    garage = cars * BAY
    if cars and length < 5.4:
        return None
    ground, first = _floor(down, width - garage, length), _floor(up, width, length)
    if not ground or not first:
        return None
    ground[0]["openings"] = [{"kind": "door", "side": "left", "at": 0.5}]  # front entrance
    if cars:
        ground.append(_room("garage", width - garage, 0, garage, length,
                            ("door", "left", 0.5), ("window", "bottom", 0.5)))
    return [("Ground floor", ground), ("First floor", first)], False


def as_layout(rooms):
    """The same rooms in the form the BOQ calculation expects."""
    return RoomLayout(assignments=[
        RoomAssignment(r["name"], r["w"] * r["h"], "", r["x"], r["y"], r["x"] + r["w"], r["y"] + r["h"])
        for r in rooms if r["name"] not in ("passage", "parking", "garage", "lobby")])
