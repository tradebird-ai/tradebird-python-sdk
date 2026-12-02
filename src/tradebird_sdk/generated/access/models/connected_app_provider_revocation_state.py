from enum import StrEnum


class ConnectedAppProviderRevocationState(StrEnum):
    COMPLETED = "completed"
    NOT_REQUESTED = "not_requested"
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
