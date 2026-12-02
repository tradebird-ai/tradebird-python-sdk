from enum import StrEnum


class SessionMessageExternalEmailDeliveryStatus(StrEnum):
    DELIVERED = "delivered"
    FAILED = "failed"
    PENDING = "pending"
    PROVIDER_ACCEPTED = "provider_accepted"
    SENDING = "sending"

    def __str__(self) -> str:
        return str(self.value)
