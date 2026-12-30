from datetime import date

from .models import Branch, Employee

EXPIRY_WINDOWS = (7, 30, 60, 90)
MAX_WEEKLY_HOURS = 48.0
MAX_OVERTIME_HOURS = 12.0
PAYROLL_TOLERANCE_HOURS = 1.0


def expiry_alerts(employees: list[Employee], today: date) -> list[dict]:
    """Flag documents expiring inside 90/60/30/7-day windows, with the rule shown."""
    alerts = []
    for emp in employees:
        for doc in emp.documents:
            days_left = (doc.expires_on - today).days
            window = next((w for w in EXPIRY_WINDOWS if days_left <= w), None)
            if days_left < 0 or window is not None:
                alerts.append({
                    "employee_id": emp.employee_id,
                    "branch": emp.branch,
                    "document": doc.kind,
                    "expires_on": doc.expires_on.isoformat(),
                    "days_left": days_left,
                    "severity": "expired" if days_left < 0 else f"{window}d",
                    "rule": "Document must be renewed before expiry; HR confirms renewal.",
                })
    return sorted(alerts, key=lambda a: a["days_left"])


def saudization_ratio(employees: list[Employee], branch: str) -> float:
    staff = [e for e in employees if e.branch == branch]
    if not staff:
        return 0.0
    return sum(1 for e in staff if e.is_saudi) / len(staff)


def ratio_alerts(employees: list[Employee], branches: list[Branch]) -> list[dict]:
    alerts = []
    for branch in branches:
        ratio = saudization_ratio(employees, branch.name)
        if ratio < branch.saudization_target:
            alerts.append({
                "branch": branch.name,
                "city": branch.city,
                "ratio": round(ratio, 3),
                "target": branch.saudization_target,
                "rule": "Branch Saudization ratio below internal target; review hiring/transfer plan.",
            })
    return alerts


def shift_alerts(employees: list[Employee]) -> list[dict]:
    alerts = []
    for emp in employees:
        if emp.weekly_hours > MAX_WEEKLY_HOURS:
            alerts.append({"employee_id": emp.employee_id, "flag": "weekly_hours",
                           "value": emp.weekly_hours, "limit": MAX_WEEKLY_HOURS})
        if emp.overtime_hours > MAX_OVERTIME_HOURS:
            alerts.append({"employee_id": emp.employee_id, "flag": "overtime",
                           "value": emp.overtime_hours, "limit": MAX_OVERTIME_HOURS})
    return alerts


def payroll_mismatches(employees: list[Employee]) -> list[dict]:
    """Attendance vs payroll hours — a list for human review, never an auto-deduction."""
    return [
        {"employee_id": e.employee_id, "branch": e.branch,
         "attendance_hours": e.attendance_hours, "payroll_hours": e.payroll_hours,
         "difference": round(e.attendance_hours - e.payroll_hours, 2)}
        for e in employees
        if abs(e.attendance_hours - e.payroll_hours) > PAYROLL_TOLERANCE_HOURS
    ]
