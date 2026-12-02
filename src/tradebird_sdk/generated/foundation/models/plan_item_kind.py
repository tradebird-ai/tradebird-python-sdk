from enum import StrEnum


class PlanItemKind(StrEnum):
    DECISION = "decision"
    QUESTION = "question"
    REVIEW = "review"
    TASK = "task"

    def __str__(self) -> str:
        return str(self.value)
