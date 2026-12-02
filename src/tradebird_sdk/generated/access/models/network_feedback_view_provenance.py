from enum import StrEnum


class NetworkFeedbackViewProvenance(StrEnum):
    ANONYMOUS = "anonymous"
    AUTHENTICATED = "authenticated"

    def __str__(self) -> str:
        return str(self.value)
