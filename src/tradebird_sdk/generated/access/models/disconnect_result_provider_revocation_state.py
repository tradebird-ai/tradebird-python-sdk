from enum import StrEnum


class DisconnectResultProviderRevocationState(StrEnum):
    COMPLETED = "completed"
    NOT_REQUESTED = "not_requested"
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
