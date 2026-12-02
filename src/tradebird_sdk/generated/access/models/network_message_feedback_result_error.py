from enum import StrEnum


class NetworkMessageFeedbackResultError(StrEnum):
    CHANGED = "changed"
    INVALID = "invalid"
    NOT_FOUND = "not_found"
    UNAVAILABLE = "unavailable"

    def __str__(self) -> str:
        return str(self.value)
