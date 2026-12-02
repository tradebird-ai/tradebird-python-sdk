from enum import StrEnum


class FeedbackTargetKind(StrEnum):
    APP = "app"
    MESSAGE = "message"

    def __str__(self) -> str:
        return str(self.value)
