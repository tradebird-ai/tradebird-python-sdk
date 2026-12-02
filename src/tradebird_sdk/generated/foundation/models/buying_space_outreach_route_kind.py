from enum import StrEnum


class BuyingSpaceOutreachRouteKind(StrEnum):
    BUSINESS_EMAIL = "business_email"
    RESEARCHING = "researching"
    TRADEBIRD = "tradebird"
    UNAVAILABLE = "unavailable"

    def __str__(self) -> str:
        return str(self.value)
