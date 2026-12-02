from enum import StrEnum


class SupplierResearchStatus(StrEnum):
    APPLIED = "applied"
    FAILED = "failed"
    QUEUED = "queued"
    READY = "ready"
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)
