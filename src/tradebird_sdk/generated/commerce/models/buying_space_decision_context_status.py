from enum import StrEnum


class BuyingSpaceDecisionContextStatus(StrEnum):
    AWARDED = "awarded"
    CANCELLED = "cancelled"
    CLOSED = "closed"
    NONE = "none"
    RECOMMENDED = "recommended"

    def __str__(self) -> str:
        return str(self.value)
