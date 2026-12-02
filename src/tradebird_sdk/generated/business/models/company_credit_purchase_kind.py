from enum import StrEnum


class CompanyCreditPurchaseKind(StrEnum):
    AUTOMATIC = "automatic"
    SUBSCRIPTION = "subscription"
    TOP_UP = "top_up"

    def __str__(self) -> str:
        return str(self.value)
