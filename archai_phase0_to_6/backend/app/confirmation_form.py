"""
Phase 5 — the confirmation form assembler and the lock/change-request
mechanism (Ch6A.4-6A.8).

Per the build plan's Section 8.2 resolution: the field classification
(LOCKED/EDITABLE) and sanity checks are fully real. The three-strike
change flow is ALSO implemented for real here — not a static mockup —
with Strike 2's payment mocked the same way OTP auth and the original
payments track are mocked elsewhere in this build ("any confirmation
click approves it"). This went slightly further than the original
"convincing static walkthrough" framing because the actual strike-
tracking logic (increment, log, block at 3) is cheap and testable
once the lock metadata exists, and building it for real is more
valuable than faking it — only the Razorpay integration itself is
mocked, matching Ch6A.10's own F2 note.

Lock metadata storage: see field_lock_rules.py's docstring for why
this deviates from Ch6A.6's literal wrapped-value schema. Metadata
lives at upp['_lock_meta'][field_path], never inline with the field's
actual value.
"""
import copy
from dataclasses import dataclass, field as dc_field
from datetime import datetime, timezone
from typing import Optional

from app.question_bank import QUESTION_BANK, get_dotted
from app.field_lock_rules import FIELD_LOCK_RULES_BY_PATH, MAX_CHANGES
from app.sanity_check import run_all_sanity_checks, SanityFlag


@dataclass(frozen=True)
class ConfirmationField:
    field_path: str
    display_label: str
    value: object
    status: str  # 'LOCKED' | 'EDITABLE'
    change_fee_inr: int
    reason: str


@dataclass(frozen=True)
class ConfirmationView:
    fields: list[ConfirmationField]
    seismic_zone: Optional[str]
    sanity_flags: list[SanityFlag]
    acknowledged_codes: list[str]
    can_confirm: bool


LOCK_META_KEY = "_lock_meta"
ACKNOWLEDGED_KEY = "_acknowledged_sanity_flags"


def _primary_field(question) -> str:
    return question.upp_field.split(",")[0].strip().removesuffix("[]")


def build_confirmation_view(upp: dict, city: str, fsi_base: Optional[float],
                             seismic_zone: Optional[str]) -> ConfirmationView:
    """Builds the form's contents from the current UPP — every
    answered question becomes one row, classified LOCKED (per
    field_lock_rules.py's explicit allow-list) or EDITABLE (the
    default for everything else).

    NOTE on `plot.city`: Q2's question_bank mapping is
    'plot.city, plot.area_locality', but `city` is actually a Project-
    level DB column (Phase 0), set at project creation — before any
    conversation happens — and used directly for CountryStandards
    lookups. Nothing ever writes to upp.plot.city in practice, so it
    would never appear via the generic scan below. This is a real,
    documented duplication between the DB schema and the question
    bank's field mapping, not something silently worked around: the
    caller passes `city` in explicitly (from Project.city, the actual
    source of truth), and it's shown as its own LOCKED row here,
    exactly like `seismic_zone` already is."""
    fields: list[ConfirmationField] = []
    seen_paths: set[str] = set()

    fields.append(ConfirmationField(
        field_path="__project.city", display_label="City / location", value=city,
        status="LOCKED", change_fee_inr=1999,
        reason="Sets seismic zone, wind load, FSI rules, BOQ rates",
    ))
    seen_paths.add("plot.city")  # prevents a redundant row if it's ever also in UPP

    for q in QUESTION_BANK:
        if q.phase == "COND":
            continue
        q_fields = [f.strip().removesuffix("[]") for f in q.upp_field.split(",")]

        # Every field of this question that has its OWN lock rule gets
        # its own row (e.g. Q19 -> plot.length_m AND plot.width_m each
        # have distinct rules and distinct fees — showing only the
        # first would silently hide half of a HIGH-tier locked field).
        for fpath in q_fields:
            if fpath in seen_paths:
                continue
            rule = FIELD_LOCK_RULES_BY_PATH.get(fpath)
            if rule is None:
                continue
            value = get_dotted(upp, fpath)
            if value is None:
                continue
            fields.append(ConfirmationField(
                field_path=fpath, display_label=rule.display_label, value=value,
                status="LOCKED", change_fee_inr=rule.change_fee_inr, reason=rule.reason,
            ))
            seen_paths.add(fpath)

        # If the question's primary field wasn't already shown above
        # (no dedicated lock rule for it), show one EDITABLE row for
        # it using the question's own text as the label.
        primary = q_fields[0]
        if primary in seen_paths:
            continue
        value = get_dotted(upp, primary)
        if value is None:
            continue
        seen_paths.add(primary)
        fields.append(ConfirmationField(
            field_path=primary, display_label=q.text, value=value,
            status="EDITABLE", change_fee_inr=0,
            reason="Preference — can be changed anytime before finalisation",
        ))

    sanity_flags = run_all_sanity_checks(upp, fsi_allowed=fsi_base, city=city, seismic_zone=seismic_zone)
    acknowledged = upp.get(ACKNOWLEDGED_KEY, [])
    can_confirm = all(f.rule_code in acknowledged for f in sanity_flags)

    return ConfirmationView(
        fields=fields, seismic_zone=seismic_zone, sanity_flags=sanity_flags,
        acknowledged_codes=acknowledged, can_confirm=can_confirm,
    )


def acknowledge_sanity_flag(upp: dict, rule_code: str) -> dict:
    """Returns a NEW upp dict (same immutability convention as
    extraction.py's set_dotted) with the flag added to the
    acknowledged list."""
    result = copy.deepcopy(upp)
    acked = set(result.get(ACKNOWLEDGED_KEY, []))
    acked.add(rule_code)
    result[ACKNOWLEDGED_KEY] = sorted(acked)
    return result


class ConfirmationError(Exception):
    """Raised when CONFIRM PROJECT is attempted with unacknowledged
    sanity flags still outstanding — the router translates this to a
    400 response."""
    def __init__(self, unacknowledged: list[str]):
        self.unacknowledged = unacknowledged
        super().__init__(f"Unacknowledged sanity flags: {unacknowledged}")


def confirm_project(upp: dict, city: str, fsi_base: Optional[float],
                     seismic_zone: Optional[str]) -> dict:
    """Ch6A.8 steps 1-2: validates all sanity flags are acknowledged,
    then writes locked=true metadata for every LOCKED field that has a
    value. Returns a NEW upp dict — caller (the router) is responsible
    for setting project.status='confirmed' and project.confirmed_at,
    since those are Project columns, not UPP content."""
    view = build_confirmation_view(upp, city, fsi_base, seismic_zone)
    if not view.can_confirm:
        unacked = [f.rule_code for f in view.sanity_flags if f.rule_code not in view.acknowledged_codes]
        raise ConfirmationError(unacked)

    result = copy.deepcopy(upp)
    lock_meta = result.setdefault(LOCK_META_KEY, {})
    now = datetime.now(timezone.utc).isoformat()
    for f in view.fields:
        if f.status != "LOCKED":
            continue
        # Use the field's own already-computed impact/fee rather than
        # re-looking up FIELD_LOCK_RULES_BY_PATH — the city field is a
        # special case (see build_confirmation_view) with no entry in
        # that table at all, so a direct re-lookup crashes on it.
        rule = FIELD_LOCK_RULES_BY_PATH.get(f.field_path)
        impact_tier = rule.impact_tier if rule else "HIGH"  # city is HIGH-impact by nature
        lock_meta[f.field_path] = {
            "locked": True,
            "locked_at": now,
            "change_count": 0,
            "max_changes": MAX_CHANGES,
            "impact_tier": impact_tier,
            "change_fee_inr": f.change_fee_inr,
            "change_log": [],
        }
    return result


class ChangeRequestError(Exception):
    """Raised for any invalid change request — not locked, already
    at max changes, or Strike 2 attempted without payment
    confirmation. The router maps this to the appropriate HTTP status."""
    def __init__(self, code: str, message: str):
        self.code = code
        self.message = message
        super().__init__(message)


def request_field_change(upp: dict, field_path: str, new_value,
                          payment_confirmed: bool = False) -> tuple[dict, dict]:
    """Ch6A.4's three-strike policy, for real:
    Strike 1 (change_count 0 -> 1): free, applies immediately.
    Strike 2 (change_count 1 -> 2): requires payment_confirmed=True
      (mocked — see module docstring); if not yet confirmed, raises
      with the fee so the caller can show a payment prompt first.
    Strike 3+ (change_count already 2): always blocked.

    Returns (new_upp, change_record) on success.
    """
    lock_meta_all = upp.get(LOCK_META_KEY, {})
    meta = lock_meta_all.get(field_path)
    if meta is None or not meta.get("locked"):
        raise ChangeRequestError("NOT_LOCKED",
            f"'{field_path}' is not a locked field (or the project isn't confirmed yet) — "
            f"editable fields can be changed directly, no change request needed.")

    change_count = meta["change_count"]
    if change_count >= MAX_CHANGES:
        raise ChangeRequestError("PERMANENTLY_LOCKED",
            "This field has already been changed twice. It cannot be changed again. "
            "If your project requirements have genuinely changed, please start a new project.")

    strike_number = change_count + 1
    fee = 0 if strike_number == 1 else meta["change_fee_inr"]

    if strike_number == 2 and not payment_confirmed:
        raise ChangeRequestError("PAYMENT_REQUIRED",
            f"This is your second change to '{field_path}'. A fee of Rs. {fee} applies. "
            f"Confirm payment to proceed.")

    old_value = get_dotted(upp, field_path)
    result = copy.deepcopy(upp)
    parts = field_path.split(".")
    node = result
    for p in parts[:-1]:
        node = node.setdefault(p, {})
    node[parts[-1]] = new_value

    change_record = {
        "change_number": strike_number,
        "changed_at": datetime.now(timezone.utc).isoformat(),
        "old_value": old_value,
        "new_value": new_value,
        "fee_charged": fee,
    }
    new_meta = dict(meta)
    new_meta["change_count"] = strike_number
    new_meta["change_log"] = meta["change_log"] + [change_record]
    result[LOCK_META_KEY][field_path] = new_meta

    return result, change_record
