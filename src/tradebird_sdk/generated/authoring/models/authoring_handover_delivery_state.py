from enum import StrEnum


class AuthoringHandoverDeliveryState(StrEnum):
    ACCEPTED = "accepted"
    CANCELLED = "cancelled"
    DELIVERED = "delivered"
    FAILED = "failed"
    QUEUED = "queued"
    SENDING = "sending"
    SKIPPED = "skipped"
    UNCERTAIN = "uncertain"

    def __str__(self) -> str:
        return str(self.value)
