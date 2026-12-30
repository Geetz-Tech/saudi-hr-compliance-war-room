from datetime import date, timedelta

from app.demo import synthetic_staff
from app.rules import expiry_alerts, payroll_mismatches, ratio_alerts
from app.simulate import simulate_transfer

TODAY = date.today()


def test_expired_document_is_flagged_first():
    staff, _ = synthetic_staff()
    alerts = expiry_alerts(staff, TODAY)
    assert alerts[0]["severity"] == "expired"
    assert alerts[0]["document"] == "health_card"


def test_branch_below_saudization_target_is_flagged():
    staff, branches = synthetic_staff()
    flagged = {a["branch"] for a in ratio_alerts(staff, branches)}
    assert "Jeddah Ops" in flagged


def test_payroll_mismatch_needs_human_review_not_deduction():
    staff, _ = synthetic_staff()
    mismatches = payroll_mismatches(staff)
    assert mismatches[0]["employee_id"] == "E003"
    assert mismatches[0]["difference"] == 8


def test_transfer_simulation_does_not_change_real_data():
    staff, _ = synthetic_staff()
    result = simulate_transfer(staff, ["E003"], "Riyadh HQ")
    assert result["decision"] == "pending_human_approval"
    assert next(e for e in staff if e.employee_id == "E003").branch == "Jeddah Ops"
