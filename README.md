# ArchAI

![tests](https://github.com/warrior2405/ArchAI/actions/workflows/tests.yml/badge.svg)
**[Try the live demo](https://https://dashboard.render.com/web/srv-dcoitknlk1mc73f2i0u0/deploys/dep-dcoiue59fdbs738tl1h0?r=2026-12-27%4015%3A30%3A04%7E2026-12-27%4015%3A32%3A56)** (free hosting, so the first load can take about a minute)

Enter a plot size and room count, and get floor plans and a preliminary structural bill of quantities (BOQ) for a two-floor house with stilt parking in Ahmedabad.

![ArchAI demo](docs/screenshot.png)

> Preliminary estimate only. The rates are illustrative and unverified, and the drawings are not for construction. A licensed architect and structural engineer must design any real building.

## What works

- Site, ground floor, first floor and foundation drawings (SVG)
- Column grid, footing, slab, beam and staircase sizing
- 16-item structural BOQ with an estimated cost
- A warning, with the estimate hidden, when rooms do not fit

## Run it

Windows PowerShell, with Python 3.13:

```powershell
cd archai_slab_beam_port\backend
py -3.13 -m venv .venv
.venv\Scripts\activate
pip install httpx fastapi uvicorn pydantic pydantic-settings sqlalchemy psycopg2-binary pytest requests
uvicorn demo_api:app --reload
```

Open http://127.0.0.1:8000. The demo needs no database server or login.

## Test

```powershell
python -m pytest tests/test_boq.py tests/test_demo_api.py -q
```

## How it works

`demo.html` sends the inputs to `demo_api.py` (FastAPI), which calls the calculation pipeline in `app/engine/`: column grid, room layout, structural sizing, checks, drawings and BOQ.

## Limitations

- Structural sizes use one representative span, not every element.
- Internal wall lengths are estimated from room sizes.
- Openings are a flat 15% deduction from wall area.
- Setbacks, soil capacity and seismic zone are fixed in the demo.
- Very small plots cannot fit all rooms.

## Planned

Conversational requirement gathering, saved projects, PDF reports, vendor integrations and a completed C++ engine. These are not part of the current demo.
