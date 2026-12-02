from enum import StrEnum


class WebhookBillingDataChange(StrEnum):
    CAP_REACHED = "cap_reached"
    CREDITS_ADDED = "credits_added"
    CREDITS_EXHAUSTED = "credits_exhausted"
    DELETION_NOTICE = "deletion_notice"
    LEAD_BUDGET_CHANGED = "lead_budget_changed"
    LEAD_CAPTURED = "lead_captured"
    LEAD_COLLECTION_CHANGED = "lead_collection_changed"
    LEAD_RELEASED = "lead_released"
    LOW_BALANCE = "low_balance"
    PAYMENT_ATTENTION = "payment_attention"
    PLAN_CHANGED = "plan_changed"
    STORAGE_ARCHIVED = "storage_archived"

    def __str__(self) -> str:
        return str(self.value)
