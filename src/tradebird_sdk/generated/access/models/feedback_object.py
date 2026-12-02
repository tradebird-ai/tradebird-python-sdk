from enum import StrEnum


class FeedbackObject(StrEnum):
    FEEDBACK = "feedback"

    def __str__(self) -> str:
        return str(self.value)
