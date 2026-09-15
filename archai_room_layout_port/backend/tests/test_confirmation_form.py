"""Phase 5 tests — confirmation_form.py: field classification, sanity
flag acknowledgement, and the three-strike change policy."""
import pytest

from app.confirmation_form import (
    build_confirmation_view, acknowledge_sanity_flag, confirm_project,
    request_field_change, ConfirmationError, ChangeRequestError,
)
from app.field_lock_rules import FIELD_LOCK_RULES_BY_PATH
from scripts.seed_golden_project import GOLDEN_PROJECT_UPP


def test_golden_project_all_locked_fields_appear_on_form():
    """Regression test: an earlier version only showed a multi-field
    question's FIRST field, silently hiding plot.width_m (Q19's
    second field) from the form entirely."""
    view = build_confirmation_view(GOLDEN_PROJECT_UPP, city="Ahmedabad",
                                    fsi_base=1.8, seismic_zone="III")
    shown = {f.field_path for f in view.fields if f.status == "LOCKED"}
    expected = set(FIELD_LOCK_RULES_BY_PATH.keys()) | {"__project.city"}
    assert expected <= shown


def test_city_shown_from_project_column_not_upp():
    """city lives on the Project DB column, not upp.plot.city (see
    module docstring) -- must still appear on the form."""
    view = build_confirmation_view(GOLDEN_PROJECT_UPP, city="Ahmedabad",
                                    fsi_base=1.8, seismic_zone="III")
    city_field = next(f for f in view.fields if f.field_path == "__project.city")
    assert city_field.value == "Ahmedabad"
    assert city_field.status == "LOCKED"


def test_golden_project_can_confirm_with_no_sanity_flags():
    view = build_confirmation_view(GOLDEN_PROJECT_UPP, city="Ahmedabad",
                                    fsi_base=1.8, seismic_zone="III")
    assert view.sanity_flags == []
    assert view.can_confirm is True


def test_cannot_confirm_with_unacknowledged_flags():
    bad_upp = {**GOLDEN_PROJECT_UPP, "rooms": {**GOLDEN_PROJECT_UPP["rooms"], "bathroom_count": 0}}
    view = build_confirmation_view(bad_upp, city="Ahmedabad", fsi_base=1.8, seismic_zone="III")
    assert any(f.rule_code == "SAN_ROOM_002" for f in view.sanity_flags)
    assert view.can_confirm is False


def test_acknowledging_flag_allows_confirmation():
    bad_upp = {**GOLDEN_PROJECT_UPP, "rooms": {**GOLDEN_PROJECT_UPP["rooms"], "bathroom_count": 0}}
    acked_upp = acknowledge_sanity_flag(bad_upp, "SAN_ROOM_002")
    view = build_confirmation_view(acked_upp, city="Ahmedabad", fsi_base=1.8, seismic_zone="III")
    assert view.can_confirm is True


def test_confirm_project_raises_when_flags_unacknowledged():
    bad_upp = {**GOLDEN_PROJECT_UPP, "rooms": {**GOLDEN_PROJECT_UPP["rooms"], "bathroom_count": 0}}
    with pytest.raises(ConfirmationError) as exc_info:
        confirm_project(bad_upp, city="Ahmedabad", fsi_base=1.8, seismic_zone="III")
    assert "SAN_ROOM_002" in exc_info.value.unacknowledged


def test_confirm_project_locks_every_locked_field():
    new_upp = confirm_project(GOLDEN_PROJECT_UPP, city="Ahmedabad", fsi_base=1.8, seismic_zone="III")
    expected = set(FIELD_LOCK_RULES_BY_PATH.keys()) | {"__project.city"}
    assert expected <= set(new_upp["_lock_meta"].keys())
    for meta in new_upp["_lock_meta"].values():
        assert meta["locked"] is True
        assert meta["change_count"] == 0
        assert meta["max_changes"] == 2


def test_strike_1_is_free_and_applies_immediately():
    confirmed = confirm_project(GOLDEN_PROJECT_UPP, city="Ahmedabad", fsi_base=1.8, seismic_zone="III")
    new_upp, record = request_field_change(confirmed, "plot.length_m", 13.0)
    assert record["fee_charged"] == 0
    assert record["change_number"] == 1
    assert new_upp["plot"]["length_m"] == 13.0
    assert new_upp["_lock_meta"]["plot.length_m"]["change_count"] == 1


def test_strike_2_requires_payment_confirmation():
    confirmed = confirm_project(GOLDEN_PROJECT_UPP, city="Ahmedabad", fsi_base=1.8, seismic_zone="III")
    after_strike1, _ = request_field_change(confirmed, "plot.length_m", 13.0)

    with pytest.raises(ChangeRequestError) as exc_info:
        request_field_change(after_strike1, "plot.length_m", 14.0)
    assert exc_info.value.code == "PAYMENT_REQUIRED"

    # value must NOT have changed
    assert after_strike1["plot"]["length_m"] == 13.0


def test_strike_2_with_payment_applies_and_charges_fee():
    confirmed = confirm_project(GOLDEN_PROJECT_UPP, city="Ahmedabad", fsi_base=1.8, seismic_zone="III")
    after_strike1, _ = request_field_change(confirmed, "plot.length_m", 13.0)
    after_strike2, record = request_field_change(after_strike1, "plot.length_m", 14.0, payment_confirmed=True)
    assert record["fee_charged"] == 1999  # plot.length_m is HIGH tier
    assert after_strike2["plot"]["length_m"] == 14.0
    assert after_strike2["_lock_meta"]["plot.length_m"]["change_count"] == 2


def test_strike_3_always_blocked():
    confirmed = confirm_project(GOLDEN_PROJECT_UPP, city="Ahmedabad", fsi_base=1.8, seismic_zone="III")
    after_1, _ = request_field_change(confirmed, "plot.length_m", 13.0)
    after_2, _ = request_field_change(after_1, "plot.length_m", 14.0, payment_confirmed=True)

    with pytest.raises(ChangeRequestError) as exc_info:
        request_field_change(after_2, "plot.length_m", 15.0, payment_confirmed=True)
    assert exc_info.value.code == "PERMANENTLY_LOCKED"
    # even with payment_confirmed=True — no amount of payment unblocks Strike 3
    assert after_2["plot"]["length_m"] == 14.0


def test_change_request_on_unlocked_field_rejected():
    """Before confirmation, no field has lock_meta at all -- a change
    request against it must fail clearly, not silently no-op."""
    with pytest.raises(ChangeRequestError) as exc_info:
        request_field_change(GOLDEN_PROJECT_UPP, "plot.length_m", 20.0)
    assert exc_info.value.code == "NOT_LOCKED"


def test_change_log_records_full_history():
    confirmed = confirm_project(GOLDEN_PROJECT_UPP, city="Ahmedabad", fsi_base=1.8, seismic_zone="III")
    after_1, _ = request_field_change(confirmed, "plot.length_m", 13.0)
    after_2, _ = request_field_change(after_1, "plot.length_m", 14.0, payment_confirmed=True)
    log = after_2["_lock_meta"]["plot.length_m"]["change_log"]
    assert len(log) == 2
    assert log[0]["old_value"] == 12.0
    assert log[0]["new_value"] == 13.0
    assert log[1]["old_value"] == 13.0
    assert log[1]["new_value"] == 14.0
    assert log[1]["fee_charged"] == 1999
