from enum import StrEnum


class BuyingSpaceOutreachStatus(StrEnum):
    APPROVED = "approved"
    COMPLETED = "completed"
    DRAFTED = "drafted"
    FAILED = "failed"
    PAUSED = "paused"
    RUNNING = "running"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
