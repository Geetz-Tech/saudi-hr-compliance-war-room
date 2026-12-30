from dataclasses import dataclass, field
from datetime import date


@dataclass
class Branch:
    name: str
    city: str
    saudization_target: float  # e.g. 0.35 = 35%


@dataclass
class Document:
    kind: str  # iqama | passport | insurance | health_card
    expires_on: date


@dataclass
class Employee:
    employee_id: str
    name: str
    nationality: str  # "SA" for Saudi, else ISO code
    branch: str
    documents: list[Document] = field(default_factory=list)
    weekly_hours: float = 0.0
    overtime_hours: float = 0.0
    attendance_hours: float = 0.0
    payroll_hours: float = 0.0

    @property
    def is_saudi(self) -> bool:
        return self.nationality == "SA"
