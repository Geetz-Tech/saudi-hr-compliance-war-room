from datetime import datetime, timezone


class AuditLog:
    """Append-only: every flag, simulation and human approval leaves a trace."""

    def __init__(self) -> None:
        self.entries: list[dict] = []

    def record(self, actor: str, action: str, detail: str) -> dict:
        entry = {"at": datetime.now(timezone.utc).isoformat(),
                 "actor": actor, "action": action, "detail": detail}
        self.entries.append(entry)
        return entry
