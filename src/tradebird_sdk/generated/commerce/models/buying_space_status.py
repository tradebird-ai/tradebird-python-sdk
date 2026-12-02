from enum import StrEnum


class BuyingSpaceStatus(StrEnum):
    ACTIVE = "active"
    AWARDED = "awarded"
    CANCELLED = "cancelled"
    CLOSED = "closed"

    def __str__(self) -> str:
        return str(self.value)
