from enum import StrEnum


class CompanyLeadState(StrEnum):
    ACTION_REQUIRED = "action_required"
    DISPUTED = "disputed"
    EXISTING = "existing"
    FREE = "free"
    HIDDEN = "hidden"
    PAID = "paid"
    PENDING = "pending"
    REFUNDED = "refunded"
    UNBILLED = "unbilled"
    VOID = "void"

    def __str__(self) -> str:
        return str(self.value)
