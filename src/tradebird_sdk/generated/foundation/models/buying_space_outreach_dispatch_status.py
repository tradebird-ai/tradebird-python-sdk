from enum import StrEnum


class BuyingSpaceOutreachDispatchStatus(StrEnum):
    CANCELLED = "cancelled"
    DELIVERED = "delivered"
    DELIVERY_FAILED = "delivery_failed"
    DRAFT = "draft"
    JOINED = "joined"
    NEEDS_BUYER = "needs_buyer"
    PREPARING = "preparing"
    QUEUED = "queued"
    REPLIED = "replied"
    SENT = "sent"

    def __str__(self) -> str:
        return str(self.value)
