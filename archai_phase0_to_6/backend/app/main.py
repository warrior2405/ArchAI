"""
Phase 2 — FastAPI skeleton.

Deliberately not included, per the build plan's "set aside" list
(Section 9): payments.py, addons.py, admin.py, notifications.py. None
of those tracks are being worked on until this project is past the
college-capstone stage.
"""
from fastapi import FastAPI

from app.routers import auth, projects, messages, confirmation, generation

app = FastAPI(
    title="ArchAI",
    description="B.Tech capstone build — Ahmedabad only. See ArchAI_Build_Plan_v2.md.",
    version="0.6.0",  # Phase 6
)

app.include_router(auth.router)
app.include_router(projects.router)
app.include_router(messages.router)
app.include_router(confirmation.router)
app.include_router(generation.router)


@app.get("/health")
def health():
    return {"status": "ok"}
