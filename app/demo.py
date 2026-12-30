from datetime import date, timedelta

from .audit import AuditLog
from .models import Branch, Document, Employee
from .rules import expiry_alerts, payroll_mismatches, ratio_alerts, shift_alerts
from .simulate import simulate_transfer

TODAY = date.today()


def synthetic_staff() -> tuple[list[Employee], list[Branch]]:
    branches = [Branch("Riyadh HQ", "Riyadh", 0.35), Branch("Jeddah Ops", "Jeddah", 0.35)]
    staff = [
        Employee("E001", "Synthetic Saudi 1", "SA", "Riyadh HQ"),
        Employee("E002", "Synthetic Saudi 2", "SA", "Riyadh HQ"),
        Employee("E003", "Synthetic Expat 1", "IN", "Jeddah Ops",
                 [Document("iqama", TODAY + timedelta(days=12))],
                 weekly_hours=52, overtime_hours=14,
                 attendance_hours=176, payroll_hours=168),
        Employee("E004", "Synthetic Expat 2", "PH", "Jeddah Ops",
                 [Document("health_card", TODAY - timedelta(days=2))]),
        Employee("E005", "Synthetic Expat 3", "EG", "Jeddah Ops"),
    ]
    return staff, branches


def main() -> None:
    staff, branches = synthetic_staff()
    audit = AuditLog()
    print("Document expiry alerts:", expiry_alerts(staff, TODAY))
    print("Saudization alerts:", ratio_alerts(staff, branches))
    print("Shift alerts:", shift_alerts(staff))
    print("Payroll mismatches (human review):", payroll_mismatches(staff))
    result = simulate_transfer(staff, ["E003", "E004"], "Riyadh HQ")
    audit.record("hr.manager", "simulate_transfer", str(result))
    print("Transfer simulation:", result)
    print("Audit entries:", len(audit.entries))


if __name__ == "__main__":
    main()
