"""
Phase 2 — FastAPI skeleton.

Deliberately not included, per the build plan's "set aside" list
(Section 9): payments.py, addons.py, admin.py, notifications.py. None
of those tracks are being worked on until this project is past the
college-capstone stage.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import auth, projects, messages, confirmation, generation

app = FastAPI(
    title="ArchAI",
    description="B.Tech capstone build — Ahmedabad only. See ArchAI_Build_Plan_v2.md.",
    version="0.6.1",  # Step 9
)

# Wide open for local dev — this is a college-capstone demo served
# from a static file, not a deployed multi-tenant product. Tightening
# this is a real task for whenever this build leaves that context
# (build plan Section 1's "past the college-capstone stage" line).
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(projects.router)
app.include_router(messages.router)
app.include_router(confirmation.router)
app.include_router(generation.router)


@app.get("/health")
def health():
    return {"status": "ok"}
