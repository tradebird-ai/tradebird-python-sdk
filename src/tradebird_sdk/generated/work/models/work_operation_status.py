from enum import StrEnum


class WorkOperationStatus(StrEnum):
    APPROVED = "approved"
    AUTHORIZED = "authorized"
    CONFIRMED = "confirmed"
    FAILED = "failed"
    PREPARED = "prepared"
    UNCERTAIN = "uncertain"

    def __str__(self) -> str:
        return str(self.value)
