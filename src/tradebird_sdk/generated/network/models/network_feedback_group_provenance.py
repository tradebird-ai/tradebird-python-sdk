from enum import StrEnum


class NetworkFeedbackGroupProvenance(StrEnum):
    ANONYMOUS = "anonymous"
    AUTHENTICATED = "authenticated"

    def __str__(self) -> str:
        return str(self.value)
