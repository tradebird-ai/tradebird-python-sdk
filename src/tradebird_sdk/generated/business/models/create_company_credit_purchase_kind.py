from enum import StrEnum


class CreateCompanyCreditPurchaseKind(StrEnum):
    SUBSCRIPTION = "subscription"
    TOP_UP = "top_up"

    def __str__(self) -> str:
        return str(self.value)
