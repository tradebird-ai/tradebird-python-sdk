from enum import StrEnum


class WorkOperationOutcomeStatus(StrEnum):
    CONFIRMED = "confirmed"
    FAILED = "failed"
    UNCERTAIN = "uncertain"

    def __str__(self) -> str:
        return str(self.value)
