from copy import deepcopy

from .models import Employee
from .rules import saudization_ratio


def simulate_transfer(employees: list[Employee], employee_ids: list[str],
                      to_branch: str) -> dict:
    """What-if: move employees to another branch and show ratio impact BEFORE deciding."""
    before = {b: round(saudization_ratio(employees, b), 3)
              for b in {e.branch for e in employees} | {to_branch}}
    moved = deepcopy(employees)
    for emp in moved:
        if emp.employee_id in employee_ids:
            emp.branch = to_branch
    after = {b: round(saudization_ratio(moved, b), 3) for b in before}
    return {"to_branch": to_branch, "moved": employee_ids,
            "ratio_before": before, "ratio_after": after,
            "decision": "pending_human_approval"}
