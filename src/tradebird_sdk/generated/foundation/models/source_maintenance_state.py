from enum import StrEnum


class SourceMaintenanceState(StrEnum):
    ACTIVE = "active"
    DISCONNECTED = "disconnected"
    NEEDS_ATTENTION = "needs_attention"
    PAUSED = "paused"
    PENDING = "pending"
    UNAVAILABLE = "unavailable"

    def __str__(self) -> str:
        return str(self.value)
