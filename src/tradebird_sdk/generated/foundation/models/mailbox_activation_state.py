from enum import StrEnum


class MailboxActivationState(StrEnum):
    ACTIVE = "active"
    ATTENTION = "attention"
    DISCONNECTED = "disconnected"
    PAUSED = "paused"

    def __str__(self) -> str:
        return str(self.value)
