"""
Phase 2 schemas.

Scoped down per the build plan (Section 8.1): only the UPP sub-objects
that phases 3-6 actually populate. `interior`, `mep`, `exterior` are
deliberately absent — those belong to Track C/D, which stay untouched
until this project revisits them.

The UPP itself stays a loose dict at the DB layer (JSONB, no fixed
schema enforced by Postgres) — these Pydantic models are what the API
layer validates against on the way in and out. That split matters: the
conversation engine (Phase 3) will be filling this in field-by-field
over many turns, so nothing here can require all fields up front.
"""
import uuid
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# UPP sub-objects — mirrors Ch7 / the golden project fixture from Ch8
# ---------------------------------------------------------------------------

class PlotInfo(BaseModel):
    length_m: Optional[float] = None
    width_m: Optional[float] = None
    area_sqm: Optional[float] = None
    shape: Optional[str] = None
    road_facing_direction: Optional[str] = None
    soil_type: Optional[str] = None
    sbc_kpa: Optional[float] = None
    seismic_zone: Optional[str] = None
    slope_type: Optional[str] = None
    road_width_m: Optional[float] = None
    flood_risk: Optional[bool] = None
    plinth_height_mm: Optional[float] = None


class BuildingInfo(BaseModel):
    floor_count: Optional[int] = None
    use_type: Optional[str] = None
    provision_extra_floor: Optional[bool] = None
    ceiling_height_preference: Optional[str] = None
    has_usable_terrace: Optional[bool] = None


class RoomsInfo(BaseModel):
    bedroom_count: Optional[int] = None
    bathroom_count: Optional[int] = None
    has_pooja_room: Optional[bool] = None
    has_study: Optional[bool] = None
    has_utility: Optional[bool] = None
    has_store: Optional[bool] = None


class BudgetInfo(BaseModel):
    amount_inr: Optional[float] = None
    flexibility: Optional[str] = None


class PreferencesInfo(BaseModel):
    vastu_compliance_level: Optional[str] = None
    vastu_vs_layout_priority: Optional[str] = None
    auspicious_stair_count: Optional[str] = None


class UPP(BaseModel):
    """Partial by design — every field optional, since this fills in
    incrementally as the conversation (Phase 3) progresses."""
    plot: PlotInfo = Field(default_factory=PlotInfo)
    building: BuildingInfo = Field(default_factory=BuildingInfo)
    rooms: RoomsInfo = Field(default_factory=RoomsInfo)
    budget: BudgetInfo = Field(default_factory=BudgetInfo)
    preferences: PreferencesInfo = Field(default_factory=PreferencesInfo)


# ---------------------------------------------------------------------------
# Projects
# ---------------------------------------------------------------------------

class ProjectCreate(BaseModel):
    """No fields required — a project can start with a blank UPP. City
    defaults to Ahmedabad since that's the only one in scope."""
    city: str = "Ahmedabad"


class ProjectOut(BaseModel):
    id: uuid.UUID
    user_id: Optional[uuid.UUID]
    city: str
    status: str
    upp: dict
    plot_area_sqm: Optional[float]
    budget_inr: Optional[float]
    created_at: datetime
    updated_at: datetime
    confirmed_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# ---------------------------------------------------------------------------
# Conversation messages
# ---------------------------------------------------------------------------

class MessageIn(BaseModel):
    content: str = Field(min_length=1, max_length=2000)


class MessageOut(BaseModel):
    id: uuid.UUID
    role: str
    content: str
    question_code: Optional[str]
    extracted_data: Optional[dict]
    extraction_confidence: Optional[float]
    created_at: datetime

    model_config = {"from_attributes": True}


class ConversationTurnOut(BaseModel):
    """What POST /projects/{id}/messages returns — the user's message as
    stored, plus the assistant's reply, plus the project's UPP as it
    stands after this turn. Phase 3 (state machine) and Phase 4
    (extraction) are what make `assistant_message` and `upp` actually
    meaningful — for now this endpoint stores the message and echoes a
    placeholder so the request/response contract is settled before
    those phases exist."""
    user_message: MessageOut
    assistant_message: MessageOut
    project: ProjectOut


# ---------------------------------------------------------------------------
# Auth — mock OTP, demo scope only
# ---------------------------------------------------------------------------

class OtpRequest(BaseModel):
    phone: str = Field(min_length=10, max_length=15)


class OtpVerify(BaseModel):
    phone: str = Field(min_length=10, max_length=15)
    otp: str = Field(min_length=4, max_length=6)


class UserOut(BaseModel):
    id: uuid.UUID
    phone: str
    name: Optional[str]

    model_config = {"from_attributes": True}


# ---------------------------------------------------------------------------
# Confirmation form (Phase 5)
# ---------------------------------------------------------------------------

class ConfirmationFieldOut(BaseModel):
    field_path: str
    display_label: str
    value: object
    status: str
    change_fee_inr: int
    reason: str


class SanityFlagOut(BaseModel):
    rule_code: str
    message: str
    severity: str


class ConfirmationViewOut(BaseModel):
    fields: list[ConfirmationFieldOut]
    seismic_zone: Optional[str]
    sanity_flags: list[SanityFlagOut]
    acknowledged_codes: list[str]
    can_confirm: bool


class AcknowledgeFlagIn(BaseModel):
    rule_code: str


class RequestChangeIn(BaseModel):
    new_value: object
    payment_confirmed: bool = False


class ChangeRecordOut(BaseModel):
    change_number: int
    changed_at: str
    old_value: object
    new_value: object
    fee_charged: int
