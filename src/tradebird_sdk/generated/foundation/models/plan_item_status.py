from enum import StrEnum


class PlanItemStatus(StrEnum):
    BLOCKED = "blocked"
    COMPLETED = "completed"
    FAILED = "failed"
    IN_PROGRESS = "in_progress"
    NEEDS_REVIEW = "needs_review"
    PENDING = "pending"
    SKIPPED = "skipped"

    def __str__(self) -> str:
        return str(self.value)
