from enum import StrEnum


class WorkInputRequestStatus(StrEnum):
    CANCELLED = "cancelled"
    EXPIRED = "expired"
    PENDING = "pending"
    RESOLVED = "resolved"

    def __str__(self) -> str:
        return str(self.value)
