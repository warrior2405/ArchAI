"""
Phase 0 schema — projects, conversation_sessions, conversation_messages,
and a minimal users table.

Deliberately excluded from this build (per the locked "set aside" list
in the build plan, Section 9): payment tables, notification tables,
admin/advisory-rule tables, supplier catalogue tables. None of that
gets modeled until those tracks are actually revisited.

Design notes:
- UPP lives as a single JSONB column on `projects`. Every track (A, B,
  future C/D) reads from this one object — nothing gets duplicated into
  separate relational columns except the two fields below that are
  genuinely worth indexing on directly.
- `plot_area_sqm` and `budget_inr` are PostgreSQL STORED generated
  columns, computed from the UPP JSONB. This lets queries like "all
  projects under 50 lakh" use a plain indexed numeric column instead of
  a JSONB path expression every time, without duplicating the value by
  hand anywhere in application code.
- A GIN index on the `upp` column (jsonb_path_ops) supports containment
  queries (e.g. "find projects where upp @> '{"vastu": {"strict": true}}'")
  if that's ever needed for admin/debugging use, without needing to
  design for it now.
"""
import uuid
from datetime import datetime

from sqlalchemy import (
    Column, String, Text, DateTime, ForeignKey, Float, Index, func
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from sqlalchemy.schema import Computed

from app.database import Base


class CountryStandards(Base):
    """
    Ahmedabad-only for this build (build plan Section 3) — one row.
    These are the ~30-50 constants Track A needs, per Phase 1 of the
    build plan, pulled directly from Ch8's tables rather than scraped
    or estimated.

    Deliberately city-level only. The row-per-locality granularity some
    source chapters gesture at (different setback rules per ward, etc.)
    is out of scope until multi-city expansion is ever revisited — one
    row is all Ahmedabad-only needs.

    Note what's NOT modeled here: the universal IS-code engineering
    constants (max span 6.0m, column spacing, slab L/d ratios, beam
    sizing rules, foundation soil-type selection) live in
    `app/structural_constants.py` instead, as plain Python — not DB
    rows. Those aren't city data, they're fixed national code values
    that never vary per project; putting them in the DB would just be
    an editable-looking wrapper around numbers nobody should be editing
    without amending actual engineering practice.
    """
    __tablename__ = "country_standards"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    city = Column(String(60), unique=True, nullable=False, index=True)
    state = Column(String(60), nullable=False)
    country = Column(String(60), nullable=False, server_default="India")
    jurisdiction = Column(String(30), nullable=False)  # e.g. 'AUDA'

    seismic_zone = Column(String(5), nullable=False)   # 'III'
    wind_speed_ms = Column(Float, nullable=False)

    fsi_base = Column(Float, nullable=False)
    front_setback_m = Column(Float, nullable=False)
    side_setback_m = Column(Float, nullable=False)
    rear_setback_m = Column(Float, nullable=False)
    max_height_m = Column(Float, nullable=False)

    drawing_standard = Column(String(20), nullable=False, server_default="IS_962")
    currency = Column(String(5), nullable=False, server_default="INR")

    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)


class BoqRate(Base):
    """
    Structural BOQ unit rates, per Ch8.8.1 ('CountryStandards.
    standards_boq_rates'). See app/engine/boq.py's module docstring for
    why these are a small, hand-curated illustrative set (~15 rows)
    rather than the 200+-row, SOR-plus-market-scraped table Ch8/the
    Research Study Map originally envisioned — consistent with the
    locked "no scraping" decision (build plan Section 3.4).
    """
    __tablename__ = "boq_rates"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    city = Column(String(60), nullable=False, index=True)
    item_code = Column(String(40), nullable=False)
    description = Column(String(120), nullable=False)
    unit = Column(String(10), nullable=False)
    rate_inr = Column(Float, nullable=False)

    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    __table_args__ = (
        Index("ix_boq_rates_city_item", "city", "item_code", unique=True),
    )


class User(Base):
    """
    Minimal — mock OTP auth per the build plan (Phase 2), so this table
    only needs to exist, not do anything clever yet.
    """
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    phone = Column(String(15), unique=True, nullable=False, index=True)
    name = Column(String(120), nullable=True)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)

    projects = relationship("Project", back_populates="user")


class Project(Base):
    """
    A project starts the moment a conversation starts — including for a
    guest with no account yet (user_id stays null until they create one).
    This replaces the "guest session in localStorage, migrated to DB
    later" pattern from the source docs: since we're on Postgres from
    the start (build plan 2.1), there's no separate local-storage layer
    to migrate from — the project row IS the guest session.
    """
    __tablename__ = "projects"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True, index=True)

    # Locked to Ahmedabad-only for this build (build plan Section 3),
    # but stored as a column now rather than hardcoded, so the future
    # multi-city expansion (post college-approval) doesn't need a schema
    # change — only new CountryStandards seed rows.
    city = Column(String(60), nullable=False, server_default="Ahmedabad")

    # draft -> confirmed -> generating -> generated -> failed
    status = Column(String(20), nullable=False, server_default="draft", index=True)

    upp = Column(JSONB, nullable=False, server_default="{}")

    plot_area_sqm = Column(
        Float,
        Computed("((upp->'plot'->>'area_sqm')::numeric)", persisted=True),
    )
    budget_inr = Column(
        Float,
        # Path fixed in Phase 5 — this originally read
        # upp->'budget'->>'amount_inr', a guess made before
        # question_bank.py existed. The actual (programmatically
        # parsed, authoritative) source document maps Q44's budget
        # answer to 'project.budget_inr', not 'budget.amount_inr'.
        # The two paths silently diverged since Phase 0: this
        # generated column would have stayed NULL forever for any
        # real conversation-driven project, since nothing ever wrote
        # to 'budget.amount_inr'. Only the golden project fixture
        # "worked," because it was hand-authored to match this
        # column's wrong path rather than the question bank's real
        # one. Caught while building Phase 5's confirmation form,
        # which reads UPP fields by their real question_bank.py paths
        # and found budget silently missing from the golden project's
        # own locked-fields list.
        Computed("((upp->'project'->>'budget_inr')::numeric)", persisted=True),
    )

    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)
    confirmed_at = Column(DateTime, nullable=True)

    user = relationship("User", back_populates="projects")
    conversation_sessions = relationship(
        "ConversationSession", back_populates="project", cascade="all, delete-orphan"
    )
    messages = relationship(
        "ConversationMessage", back_populates="project", cascade="all, delete-orphan"
    )

    __table_args__ = (
        Index("ix_projects_upp_gin", "upp", postgresql_using="gin", postgresql_ops={"upp": "jsonb_path_ops"}),
    )


class ConversationSession(Base):
    """
    One conversation "sitting." A project could in principle span more
    than one session (close the tab, come back later) — this table is
    what makes that resumable without conflating it with the project
    itself.
    """
    __tablename__ = "conversation_sessions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False, index=True)

    # S0 - S8, per the conversation state machine (build plan Phase 3)
    current_phase = Column(String(10), nullable=False, server_default="S0")
    status = Column(String(20), nullable=False, server_default="active")  # active | completed | abandoned

    started_at = Column(DateTime, server_default=func.now(), nullable=False)
    last_active_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    project = relationship("Project", back_populates="conversation_sessions")
    messages = relationship("ConversationMessage", back_populates="session", cascade="all, delete-orphan")


class ConversationMessage(Base):
    """
    Every message, both directions. `extracted_data` and
    `extraction_confidence` stay null for assistant messages — they're
    only populated for user messages once Phase 4 (Ollama extraction)
    exists. Keeping that on the message row (rather than a separate
    extraction-log table) keeps the regression-testing story simple:
    replaying a conversation and diffing `extracted_data` against
    expected values is the whole test.
    """
    __tablename__ = "conversation_messages"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(UUID(as_uuid=True), ForeignKey("conversation_sessions.id"), nullable=False, index=True)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False, index=True)

    role = Column(String(10), nullable=False)  # user | assistant | system
    content = Column(Text, nullable=False)

    # Which row of Ch5_Question_Bank this message is answering, if any.
    # Null for free-form chatter or assistant messages.
    question_code = Column(String(20), nullable=True)

    extracted_data = Column(JSONB, nullable=True)
    extraction_confidence = Column(Float, nullable=True)

    created_at = Column(DateTime, server_default=func.now(), nullable=False)

    session = relationship("ConversationSession", back_populates="messages")
    project = relationship("Project", back_populates="messages")
