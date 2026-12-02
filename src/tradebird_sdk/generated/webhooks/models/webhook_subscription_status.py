from enum import StrEnum


class WebhookSubscriptionStatus(StrEnum):
    ACTIVE = "active"
    PAUSED = "paused"
    REVOKED = "revoked"

    def __str__(self) -> str:
        return str(self.value)
