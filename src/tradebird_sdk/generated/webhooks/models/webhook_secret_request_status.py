from enum import StrEnum


class WebhookSecretRequestStatus(StrEnum):
    CLAIMED = "claimed"
    EXPIRED = "expired"
    INVALIDATED = "invalidated"
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
