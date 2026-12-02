from enum import StrEnum


class WorkHelpRequestStatus(StrEnum):
    CANCELLED = "cancelled"
    EXPIRED = "expired"
    PENDING = "pending"
    RESOLVED = "resolved"
    SUPERSEDED = "superseded"

    def __str__(self) -> str:
        return str(self.value)
