from enum import StrEnum


class ChannelDeliveryStatusState(StrEnum):
    CANCELLED = "cancelled"
    DELIVERED = "delivered"
    QUEUED = "queued"
    SENDING = "sending"
    UNCERTAIN = "uncertain"

    def __str__(self) -> str:
        return str(self.value)
