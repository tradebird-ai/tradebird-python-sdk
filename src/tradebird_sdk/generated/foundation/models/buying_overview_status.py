from enum import StrEnum


class BuyingOverviewStatus(StrEnum):
    APPLIED = "applied"
    BLOCKED = "blocked"
    FAILED = "failed"
    PENDING = "pending"
    RUNNING = "running"
    SUPERSEDED = "superseded"

    def __str__(self) -> str:
        return str(self.value)
