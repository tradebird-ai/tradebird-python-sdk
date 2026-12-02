from enum import StrEnum


class CompanyCreditPurchaseState(StrEnum):
    ACTION_REQUIRED = "action_required"
    CANCELLED = "cancelled"
    DISPUTED = "disputed"
    FAILED = "failed"
    PAID = "paid"
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
