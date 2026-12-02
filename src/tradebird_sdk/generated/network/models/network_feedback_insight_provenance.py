from enum import StrEnum


class NetworkFeedbackInsightProvenance(StrEnum):
    ANONYMOUS = "anonymous"
    AUTHENTICATED = "authenticated"

    def __str__(self) -> str:
        return str(self.value)
