from enum import StrEnum


class WebhookMailboxDataStatus(StrEnum):
    ACTIVE = "active"
    ATTENTION = "attention"
    DISCONNECTED = "disconnected"
    DRAFT_READY = "draft_ready"
    HANDLED = "handled"
    IGNORED = "ignored"
    PAUSED = "paused"
    PENDING = "pending"
    PREPARING = "preparing"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
